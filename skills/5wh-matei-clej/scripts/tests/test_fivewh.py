#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""Regression tests for fivewh.py (standard library only).

    python3 scripts/tests/test_fivewh.py

Each "flags" test has a matching "clear" test, so a rule that is switched off
or that fires on everything fails at least one of them.
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "fivewh.py")
sys.path.insert(0, os.path.join(HERE, ".."))
import fivewh  # noqa: E402

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def axes(text):
    flags, _, _ = fivewh.check(text.split("\n"))
    return {(f["block"], f["axis"]) for f in flags}


def run(*args, stdin=None):
    return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True, input=stdin)


def para(text, style=None):
    ppr = f'<w:pPr><w:pStyle w:val="{style}"/></w:pPr>' if style else ""
    esc = text.replace("&", "&amp;").replace("<", "&lt;")
    return f'<w:p>{ppr}<w:r><w:t xml:space="preserve">{esc}</w:t></w:r></w:p>'


def make_docx(path, body_xml, prefix="w", encoding="utf-8", footnotes=None):
    doc = (f'<?xml version="1.0" encoding="{encoding.upper()}" standalone="yes"?>'
           f'<{prefix}:document xmlns:{prefix}="{W_NS}"><{prefix}:body>{body_xml}</{prefix}:body></{prefix}:document>')
    if prefix != "w":
        doc = doc.replace("<w:", f"<{prefix}:").replace("</w:", f"</{prefix}:").replace(" w:", f" {prefix}:")
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("[Content_Types].xml", "<Types/>")
        z.writestr("word/document.xml", doc.encode(encoding))
        if footnotes:
            z.writestr("word/footnotes.xml", f'<w:footnotes xmlns:w="{W_NS}">{footnotes}</w:footnotes>')


class Axes(unittest.TestCase):
    def assertFlags(self, text, block, axis):
        self.assertIn((block, axis), axes(text), text)

    def assertNoFlag(self, text, block, axis):
        self.assertNotIn((block, axis), axes(text), text)

    # --- selftest
    def test_selftest_passes(self):
        r = run("selftest")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("SELFTEST PASS", r.stdout)

    # --- WHEN/WHAT: first mentions
    def test_unanchored_event(self):
        self.assertFlags("The Applicant did not attend the hearing.", 1, "WHEN/WHAT")

    def test_anchored_event(self):
        self.assertEqual(axes("On 3 May 2026 the Applicant attended the hearing at Testtown Magistrates' Court."), set())

    def test_bare_year_is_not_a_date(self):
        self.assertFlags("The Applicant, who was born in 1990, disputes the letter.", 1, "WHEN/WHAT")
        self.assertFlags("The Applicant relies on the letter, as in [2020] EWCA Civ 9.", 1, "WHEN/WHAT")
        self.assertFlags("The Applicant was refused bail at the hearing, contrary to the Bail Act 1976.", 1, "WHEN/WHAT")

    def test_bundle_pin_is_not_an_anchor(self):
        self.assertFlags("The Applicant disputes the statement [B/2012] in its entirety.", 1, "WHEN/WHAT")
        self.assertFlags("The Applicant disputes the statement [B/12] in its entirety.", 1, "WHEN/WHAT")

    def test_date_must_be_in_the_same_sentence(self):
        a = axes("On 3 May 2026 PC Alpha stopped the Applicant in Testtown. The Applicant disputes the letter.")
        self.assertIn((1, "WHEN/WHAT"), a)

    def test_prior_reference_carries_forward(self):
        a = axes("1. On 3 May 2026 the hearing took place at Testtown Crown Court.\n"
                 "2. The Applicant gave evidence at the hearing for two hours.")
        self.assertNotIn((2, "WHEN/WHAT"), a)
        self.assertEqual(len(a), 0)
        # and without the first paragraph, the second one does flag
        self.assertIn((1, "WHEN/WHAT"), axes("2. The Applicant gave evidence at the hearing for two hours."))

    def test_indefinite_dated_mention_introduces(self):
        a = axes("1. PC Alpha conducted an interview with the Applicant on 4 May 2026.\n"
                 "2. The interview lasted twenty minutes.")
        self.assertNotIn((2, "WHEN/WHAT"), a)

    def test_interview_record_is_its_own_noun(self):
        a = axes("1. On 4 May 2026 PC Alpha conducted the interview at Testtown Police Station.\n"
                 "2. The interview record has no signature.")
        self.assertIn((2, "WHEN/WHAT"), a)

    def test_lowercase_noun_before_capital_is_still_checked(self):
        self.assertFlags("The Applicant challenges the decision District Judge Example made.", 1, "WHEN/WHAT")

    # --- WHAT: defined terms
    def test_later_definition_does_not_cure_earlier_use(self):
        a = axes('1. The Warrant is defective in form for want of a signature.\n'
                 '2. A warrant was issued by the District Court of Exampleton on 3 May 2026 (the "Warrant").')
        self.assertIn((1, "WHAT"), a)
        self.assertNotIn((2, "WHAT"), a)

    def test_use_before_definition_in_same_paragraph(self):
        self.assertFlags('The Warrant is unsigned; it was issued on 3 May 2026 in Exampleton (the "Warrant").', 1, "WHAT")

    def test_definition_carries_forward(self):
        a = axes('1. A warrant was issued by the District Court of Exampleton on 3 May 2026 (the "Warrant").\n'
                 '2. The Warrant names the Applicant as the person sought for trial.')
        self.assertEqual({x for x in a if x[0] == 2}, set())
        self.assertIn((1, "WHAT"), axes('The Warrant names the Applicant as the person sought for trial.'))

    def test_definition_and_use_in_same_paragraph(self):
        self.assertEqual(axes('Judge Hale issued a warrant in York on 3 May 2026 (the “Warrant”). '
                              'The Warrant names the Applicant.'), set())

    def test_definition_forms(self):
        for d in ('(the ‘Warrant’)', '(the "Warrant")', '(the “Warrant”)', '(hereafter "the Warrant")',
                  '(the “Exampleton Warrant”)'):
            t = f"1. A warrant was issued by the District Court of Exampleton on 3 May 2026 {d}.\n2. The Warrant is valid."
            self.assertNotIn((2, "WHAT"), axes(t), d)

    def test_definition_is_whole_word(self):
        a = axes('1. The disorder in Testtown on 3 May 2026 (the "Disorder") lasted an hour.\n2. The Order is invalid.')
        self.assertIn((2, "WHAT"), a)

    def test_multiword_capitalised_term(self):
        self.assertFlags("The Decision Letter lacks a signature.", 1, "WHAT")

    # --- WHO: pronouns and passives
    def test_pronoun_openers(self):
        for t in ("He left the country.", "4. He left the country.", "2.1 He left.", "(a) They left.", "(4) He left."):
            self.assertFlags(t, 1, "WHO")

    def test_pronoun_not_flagged_for_submission_formula(self):
        self.assertNoFlag("It is submitted that PC Hale had no power of arrest on 3 May 2026.", 1, "WHO")

    def test_agentless_passive(self):
        for t in ("On 3 May 2026 the Applicant was arrested at Testtown Police Station.",
                  "The Applicant was not informed of his rights.", "The Applicant was summarily arrested.",
                  "The Applicant was convicted.", "The claim form was sent by post.", "The Applicant was arrested by noon."):
            self.assertFlags(t, 1, "WHO")

    def test_passive_with_agent(self):
        for t in ("On 3 May 2026 the Applicant was arrested by PC Alpha at Testtown Police Station.",
                  "The Applicant was arrested at 10.30 a.m. by PC Hale.",
                  "The Applicant was arrested by officers of the Metropolitan Police."):
            self.assertNoFlag(t, 1, "WHO")

    # --- WHEN
    def test_vague_time_without_date(self):
        self.assertFlags("Subsequently the Applicant moved to a new address with the children.", 1, "WHEN")
        self.assertFlags("The Applicant was born in 1985. Recently PC Hale moved to Leeds.", 1, "WHEN")

    def test_vague_time_with_date(self):
        self.assertNoFlag("Subsequently, on 9 June 2026, the Applicant moved to Testtown.", 1, "WHEN")

    # --- WHERE
    def test_unnamed_place(self):
        self.assertFlags("On 3 May 2026 officers attended the premises and knocked loudly.", 1, "WHERE")
        self.assertFlags("The Crown says that officers attended the property.", 1, "WHERE")
        self.assertFlags("The Court inspected the premises.", 1, "WHERE")

    def test_named_place(self):
        self.assertNoFlag("PC Hale searched the premises at 7 Market Square, York.", 1, "WHERE")

    # --- HOW
    def test_knowledge_without_source(self):
        self.assertFlags("On 3 May 2026 the Applicant became aware of the proceedings in Exampleton.", 1, "HOW")
        self.assertFlags("The Applicant became aware of the proceedings when he got home.", 1, "HOW")

    def test_knowledge_with_source(self):
        self.assertNoFlag("On reading PC Hale's letter, the Applicant became aware of the proceedings.", 1, "HOW")
        self.assertNoFlag("The Applicant became aware of the proceedings from a text sent by his sister.", 1, "HOW")

    # --- WHY
    def test_characterisation_without_reason(self):
        self.assertFlags("On 3 May 2026 the refusal of bail at Testtown Crown Court was unlawful.", 1, "WHY")
        self.assertFlags("PC Hale acted unlawfully. The Applicant waited under a bridge.", 1, "WHY")
        self.assertFlags("PC Hale acted unlawfully. Later PC Alpha relied on section 4 of the Example Act 2020.", 1, "WHY")

    def test_characterisation_with_reason(self):
        for t in ("The detention was unlawful under section 4 of the Example Act 2020.",
                  "The detention was irrational: [2020] EWHC 1 (Admin).",
                  "The refusal was unlawful because no reasons were given."):
            self.assertNoFlag(t, 1, "WHY")

    # --- deictic and extraneous
    def test_deictic(self):
        self.assertFlags("The Applicant relies on the said material in full support.", 1, "WHAT")

    def test_not_deictic(self):
        self.assertEqual(axes("PC Alpha and PC Beta arrived at the same time."), set())

    def test_extraneous(self):
        self.assertFlags("As set out in correspondence, the Applicant disputes the claim entirely.", 1, "EXTRANEOUS")
        self.assertFlags("The Respondent’s case is unchanged.", 1, "EXTRANEOUS")

    def test_internal_cross_reference_is_not_extraneous(self):
        self.assertNoFlag("As stated in paragraph 1 above, PC Hale arrested the Applicant at York Police Station "
                          "on 3 May 2026.", 1, "EXTRANEOUS")

    # --- quotations and headings
    def test_quoted_matter_is_not_checked(self):
        for q in ('"He was arrested and the documents were seized."', '“He was arrested and the documents were seized.”',
                  '‘He was arrested and the documents were seized.’'):
            self.assertEqual(axes(f"On 3 May 2026 PC Alpha said at Testtown Police Station: {q}"), set(), q)

    def test_short_quotes_do_not_blank_the_text_between(self):
        self.assertFlags('PC Hale said "Yes" and the Applicant was arrested after PC Hale said "No".', 1, "WHO")
        self.assertFlags('The "Warrant" was flawed and he was arrested subsequently under the "Notice".', 1, "WHO")

    def test_headings_skipped(self):
        # each of these would flag if it were checked as body text
        for h in ("THE DECISION", "# The decision", "The Decision Under Appeal"):
            self.assertEqual(axes(h), set(), h)
            self.assertTrue(axes(h.lstrip("# ").lower().capitalize() + " was unlawful."), h)

    def test_short_body_lines_are_checked(self):
        for t in ("He was arrested", "The decision was unlawful [B/12]", "(a) the documents were seized, and",
                  "THE APPLICANT WAS ARRESTED."):
            self.assertTrue(axes(t), t)

    # --- markers
    def test_marker_counts_as_open_and_suppresses_its_axis(self):
        flags, markers, _ = fivewh.check(["Subsequently [5WH: when? (not in evidence)] the Applicant moved to Testtown."])
        self.assertEqual(len(markers), 1)
        self.assertNotIn("WHEN", {f["axis"] for f in flags})


class Reading(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def path(self, name):
        return os.path.join(self.tmp.name, name)

    def docx_flags(self, body, **kw):
        p = self.path("t.docx")
        make_docx(p, body, **kw)
        flags, _, checked = fivewh.check(fivewh.read_text(p))
        return {(f["block"], f["axis"]) for f in flags}, checked

    def test_docx_basic_and_entities(self):
        p = self.path("a.docx")
        make_docx(p, para("GROUNDS") + para("On 3 May 2026 PC Alpha arrested the Applicant at Testtown.")
                  + para("He was charged & bailed."))
        self.assertEqual(fivewh.read_text(p)[2], ("He was charged & bailed.", False))

    def test_docx_other_prefix_and_utf16(self):
        body = para("The Applicant was arrested.")
        self.assertIn((1, "WHO"), self.docx_flags(body, prefix="x")[0])
        self.assertIn((1, "WHO"), self.docx_flags(body, encoding="utf-16")[0])

    def test_docx_attribute_newlines(self):
        body = '<w:p\n w:rsidR="00A1"><w:r><w:t\n xml:space="preserve">The Applicant was arrested.</w:t></w:r></w:p>'
        self.assertIn((1, "WHO"), self.docx_flags(body)[0])

    def test_docx_tab_and_break_separate_words(self):
        body = ('<w:p><w:r><w:t>He</w:t><w:tab/><w:t>was arrested.</w:t></w:r></w:p>'
                '<w:p><w:r><w:t>On 3 May 2026</w:t><w:br/><w:t>the hearing took place in Testtown.</w:t></w:r></w:p>')
        f, _ = self.docx_flags(body)
        self.assertIn((1, "WHO"), f)
        self.assertNotIn((2, "WHEN/WHAT"), f)

    def test_docx_text_box_does_not_swallow_the_rest(self):
        body = ('<w:p><w:r><w:t>On 3 May 2026 PC Hale said: </w:t></w:r><w:r><w:pict><w:txbxContent>'
                + para("Sidebar.") + '</w:txbxContent></w:pict></w:r><w:r><w:t>The Applicant was arrested.</w:t>'
                '</w:r></w:p>')
        f, _ = self.docx_flags(body)
        self.assertTrue(any(a == "WHO" for _, a in f), f)

    def test_docx_field_instruction_is_not_text(self):
        body = ('<w:p><w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText>IF 1 = 1 "</w:instrText></w:r>'
                '<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText>DATE</w:instrText></w:r>'
                '<w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t xml:space="preserve">3 May 2026 </w:t></w:r>'
                '<w:r><w:fldChar w:fldCharType="end"/></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r>'
                '<w:r><w:t>The Applicant disputes the letter.</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>')
        f, _ = self.docx_flags(body)
        self.assertIn((1, "WHEN/WHAT"), f)

    def test_docx_heading_style_skipped_normal_caps_checked(self):
        f, checked = self.docx_flags(para("Procedural background to the decision of the judge", "Heading1")
                                     + para("THE APPLICANT WAS ARRESTED."))
        self.assertEqual(checked, 1)
        self.assertIn((2, "WHO"), f)

    def test_docx_footnotes_are_read(self):
        notes = '<w:footnote w:id="1">' + para("The Applicant was arrested.") + '</w:footnote>'
        f, _ = self.docx_flags(para("On 3 May 2026 PC Alpha stopped the Applicant in Testtown."), footnotes=notes)
        self.assertTrue(any(a == "WHO" for _, a in f), f)

    def test_markdown_hard_wrap_is_joined(self):
        p = self.path("w.md")
        with open(p, "w") as fh:
            fh.write("On 3 May 2026 at York Police Station, PC Hale conducted\nthe interview with the Applicant.\n\n"
                     "1. First item on its own line.\n2. He was arrested.\n")
        paras = fivewh.read_text(p)
        self.assertEqual(paras[0], "On 3 May 2026 at York Police Station, PC Hale conducted the interview with the Applicant.")
        self.assertEqual(len(paras), 3)


class Cli(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def path(self, name, content=None, mode="w"):
        p = os.path.join(self.tmp.name, name)
        if content is not None:
            with open(p, mode) as f:
                f.write(content)
        return p

    def test_clear_exits_0_and_says_locator(self):
        r = run("check", self.path("ok.md", "On 3 May 2026 the Applicant attended the hearing at Testtown Crown Court.\n"))
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("not a pass", r.stdout)

    def test_flagged_exits_1_and_json_parses(self):
        r = run("check", "--json", self.path("bad.txt", "He was arrested and the documents were seized.\n"))
        self.assertEqual(r.returncode, 1)
        data = json.loads(r.stdout)
        self.assertEqual(data["checked"], 1)
        self.assertTrue({"block", "axis", "trigger", "question", "text"} <= set(data["flags"][0]))

    def test_open_marker_exits_1(self):
        r = run("check", self.path("m.txt", "On [5WH: when?] PC Alpha stopped the Applicant in Testtown.\n"))
        self.assertEqual(r.returncode, 1)
        self.assertIn("open marker", r.stdout)

    def test_stdin(self):
        r = run("check", "-", stdin="He was arrested.\n")
        self.assertEqual(r.returncode, 1)

    def test_unreadable_inputs_exit_2(self):
        cases = [self.path("empty.txt", ""), self.path("scan.pdf", "This file is not a PDF."),
                 self.path("x.docx", "not a zip"), self.path("x.pages", "zip"), self.path("nope.docx")]
        bad = self.path("trunc.docx")
        with zipfile.ZipFile(bad, "w") as z:
            z.writestr("word/document.xml", "<w:document xmlns:w='x'><w:body><w:p>")
        cases.append(bad)
        for c in cases:
            r = run("check", c)
            self.assertEqual(r.returncode, 2, (c, r.stdout, r.stderr))
            self.assertIn("NOT CHECKED", r.stderr, c)

    def test_converter_failure_is_an_error_even_with_output(self):
        with self.assertRaises(fivewh.ReadError):
            fivewh._run([sys.executable, "-c", "print('He was arrested.'); raise SystemExit(1)"], "x.pdf")

    def test_help(self):
        r = run("--help")
        self.assertEqual(r.returncode, 0)
        self.assertIn("fivewh.py check", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=1)
