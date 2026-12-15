#!/usr/bin/env python3
"""Regression tests for tells.py. Run: python3 scripts/tests/test_tells.py
Runs the script as a subprocess; fixtures are written only inside a temporary directory."""
import json
import os
import subprocess
import sys
import tempfile
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
TELLS = os.path.join(HERE, "..", "tells.py")
PASSED, FAILED = 0, []


def run(args, stdin=None):
    r = subprocess.run([sys.executable, "-I", TELLS] + args, input=stdin, capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr


def rules(text):
    code, out, _ = run(["check", "-", "--json"], text)
    if code == 2:
        return code, set()
    return code, {f["rule"] for f in json.loads(out)["flags"]}


def t(name, cond):
    global PASSED
    if cond:
        PASSED += 1
    else:
        FAILED.append(name)


def fires(name, text, rule):
    t(f"fires: {name}", rule in rules(text)[1])


def quiet(name, text, rule):
    t(f"quiet: {name}", rule not in rules(text)[1])


# --- each rule fires, and stays quiet on the corrected sentence
PAIRS = [
    ("vocab", "The tribunal will delve into the evidence.", "The tribunal will examine the evidence."),
    ("vocab", "This is a robust framework.", "This framework has three safeguards."),
    ("phrase", "It is important to note that the order was served.", "The order was served on 2 June 2026."),
    ("phrase", "The witness plays a pivotal role here.", "The witness saw the collision."),
    ("closer", "In conclusion, the appeal should be allowed.", "The appeal should be allowed."),
    ("connective", "The order was served. Moreover, it was late.", "The order was served late."),
    ("notxbuty", "The point is not merely procedural, but goes to jurisdiction.", "The point goes to jurisdiction."),
    ("notxbuty", "This is not about money, but about principle.", "The dispute concerns principle."),
    ("opinion", "I think the judge was wrong.", "It is submitted that the judge was wrong."),
    ("opinion", "In my opinion the claim fails.", "The claim fails because the limitation period has expired."),
    ("eventuality", "In either eventuality the hearing proceeds.", "Either way the hearing proceeds."),
    ("operative", "The operative deadline is 4pm on 9 January 2027.", "The deadline for filing is 4pm on 9 January 2027."),
    ("adverbcolon", "In short: the claim fails.", "In short, the claim fails."),
    ("reach", "The notice must reach the Tribunal by 9 March 2027.", "The notice must be received by the Tribunal by 9 March 2027."),
    ("plain", "Prior to the hearing the bundle was filed.", "Before the hearing the bundle was filed."),
    ("plain", "He applied in order to stay the claim.", "He applied to stay the claim."),
    ("timing", "Please sign the statement as soon as possible.", "Please sign the statement and return it to us."),
    ("timing", "Send the documents straight away.", "Send the documents before the hearing on the date in the notice."),
    ("us-term", "The plaintiff appealed.", "The claimant appealed."),
    ("us-term", "The trial court erred.", "The court below erred."),
    ("us-term", "Counsel filed a motion to strike.", "Counsel made an application to strike out."),
    ("us-term", "The appellate court reversed and remanded the case.", "The Court of Appeal allowed the appeal and remitted the case."),
    ("us-term", "The court remanded the case to the trial judge.", "The court remitted the case to the judge."),
    ("us-spelling", "The defense was served late.", "The defence was served late."),
    ("us-spelling", "He held a driving license.", "He held a driving licence."),
    ("judgment", "The judgement of the court was delivered.", "The judgment of the court was delivered."),
    ("us-spelling", "The offenses and defenses failed.", "The offences and defences failed."),
    ("us-spelling", "The claim is colorable.", "The claim is arguable."),
    ("us-term", "He pled guilty.", "He pleaded guilty."),
    ("us-term", "The appellee did not appear.", "The respondent did not appear."),
    ("vocab", "The case was argued robustly.", "The case was argued firmly."),
    ("us-spelling", "The colors were gray.", "The colours were grey."),
    ("pinpoint", "See the judgment at para 26.", "See the judgment at [26]."),
    ("pinpoint", "Smith v Jones [2019] EWCA Civ 1 at para 14 is binding.", "Smith v Jones [2019] EWCA Civ 1 at [14] is binding."),
    ("pinpoint", "The point is made at paragraph 26 of the judgment.", "The point is made at [26] of the judgment."),
    ("pinpoint", "Lord Bingham said at para 26 that delay was fatal.", "Lord Bingham said at [26] that delay was fatal."),
]
for rule, bad, good in PAIRS:
    fires(f"{rule}: {bad}", bad, rule)
    quiet(f"{rule}: {good}", good, rule)

# --- licensing: the British verb 'license' is not flagged
quiet("verb license", "The authority may license the premises.", "us-spelling")
# --- 'judgement' in ordinary prose is not flagged
quiet("ordinary judgement", "It was a matter of judgement for the witness.", "us-spelling")
# --- Attorney General is not an Americanism
quiet("Attorney General", "The Attorney General referred the sentence.", "us-term")
# --- English usage that is not American
quiet("court held that", "The court held that the clause was void.", "us-term")
quiet("headnote Held", "Held, dismissing the appeal, that the clause was void.", "us-term")
quiet("decision reversed", "The decision of the Court of Appeal was reversed.", "us-term")
# --- 'para' outside a judgment is right
quiet("para of a Schedule", "The duty is in para 4 of Schedule 2.", "pinpoint")
quiet("para of a statement", "He says at para 12 of his witness statement that he left.", "pinpoint")
quiet("para of a Practice Direction", "See para 3.1 of Practice Direction 32.", "pinpoint")
quiet("para with no context", "The facts are set out at para 7 below.", "pinpoint")
quiet("§ never converted", "The point is made at §14 of the judgment.", "pinpoint")
quiet("§ of an Act", "See § 21 of the 2003 Act.", "pinpoint")
quiet("decimal para of a Schedule", "The court applied para 4.2 of Schedule 1.", "pinpoint")
quiet("para of a named witness's statement", "The judge was taken to para 12 of Mr Khan's witness statement.", "pinpoint")
quiet("para of PD after 'judge relied'", "The judge relied on para 3.1 of Practice Direction 32.", "pinpoint")
quiet("US Code section", "The judge considered 28 USC §1782.", "pinpoint")
quiet("judgment context before, Schedule after", "In Smith v Jones the court applied para 4 of Schedule 2.", "pinpoint")
fires("judgment context via 'of the judgment'", "This is at para 41 of her judgment.", "pinpoint")
# --- proper nouns and fixed terms
quiet("Gray's Inn", "He was called by Gray's Inn.", "us-spelling")
quiet("Gray v Thames Trains", "The point was decided in Gray v Thames Trains Ltd.", "us-spelling")
quiet("Foster J", "The application came before Foster J.", "vocab")
quiet("foster carer", "The child lives with a foster carer.", "vocab")
quiet("power of attorney", "She signed a lasting power of attorney.", "us-term")
quiet("patent attorney", "He instructed a patent attorney.", "us-term")
quiet("will and testament", "This is the last will and testament of the deceased.", "vocab")
quiet("mid-sentence company name", "The claimant sued Defense Distributed Inc in Texas.", "us-spelling")
quiet("company name with & Co", "Foster & Co Ltd v Reed was cited.", "vocab")
quiet("Department of Defense", "He worked for the Department of Defense.", "us-spelling")
fires("capitalised party designation", "The Plaintiff's Motion to Dismiss was heard.", "us-term")
fires("capitalised Defense mid-sentence", "On 3 May the Defense was served late.", "us-spelling")
quiet("attorney under a lasting power", "The attorney acted outside the lasting power.", "us-term")
quiet("dissenting opinion (ECHR usage)", "The Claimant relies on the joint dissenting opinion of two judges.", "us-term")
quiet("deposition (CPR 34.8)", "The deposition was taken under CPR 34.8.", "us-term")
quiet("spelled is British", "The witness spelled her name.", "us-spelling")
quiet("error of judgement", "It was an error of judgement in the circumstances.", "judgment")
quiet("he said property", "He said property was missing.", "us-term")
fires("of said agreement", "The terms of said agreement were breached.", "us-term")
quiet("the said agreement (English)", "The said agreement was void.", "us-term")
quiet("empowers the court", "Section 37 empowers the court to grant an injunction.", "vocab")
quiet("genuinely believed", "The Defendant genuinely believed that force was necessary.", "vocab")
quiet("defence of the realm", "It is a matter for the defence of the realm.", "vocab")
quiet("private fostering", "The private fostering arrangement ended.", "vocab")
quiet("reached the Court of Appeal", "The dispute reached the Court of Appeal in 2024.", "reach")
quiet("as soon as practicable (statutory)", "The report must be laid as soon as practicable.", "timing")
quiet("at once", "The defendants cannot run both arguments at once.", "timing")
quiet("Overall responsibility", "Overall responsibility lay with the Board.", "closer")
quiet("statement of truth", "I believe that the facts stated in these Particulars of Claim are true.", "opinion")
quiet("legal test not X but Y", "The question is not whether the judge was wrong, but whether the decision was open to her.", "notxbuty")
quiet("plain negation", "The Defendant did not attend the hearing, but sent a letter.", "notxbuty")
quiet("rational kept (public law)", "On any rational view the finding stands.", "rational")
fires("sentence-initial capital still checked", "Robust evidence was called.", "vocab")
# --- straight single quotes
quiet("straight single quotes", "The judge called it 'a robust and pivotal moment'.", "vocab")
fires("straight apostrophe is not a quote", "The claimant's evidence is robust.", "vocab")
# --- section mark before a statute reference is fine
quiet("statute §", "Section 3 (§ 3 of the 1980 Act) applies.", "pinpoint")

# --- paragraph-level checks
fires("two em-dashes", "The order — served late — was void — or so it is said.", "emdash")
quiet("one em-dash", "The order was served late — on 3 June 2026.", "emdash")
fires("spaced en-dashes", "The order – served late – was void – or so it is said – and remains so.", "emdash")
fires("question cluster", "Was the order served? If so, when? By whom?", "questions")
fires("two questions", "Was the order served? If so, when?", "questions")
quiet("one question", "The question is whether the order was served.", "questions")
same = " ".join(["word"] * 40) + "."
fires("uniform length", "\n\n".join([same] * 6), "uniform")
varied = "\n\n".join([" ".join(["word"] * n) + "." for n in (30, 90, 45, 160, 35, 70)])
quiet("varied length", varied, "uniform")
close = "\n\n".join([" ".join(["word"] * n) + "." for n in (40, 46, 40, 46, 40, 46)])
fires("uniform within 8%", close, "uniform")
spread = "\n\n".join([" ".join(["word"] * n) + "." for n in (34, 50, 34, 50, 34, 50)])
quiet("not uniform at 19%", spread, "uniform")

# --- quoted matter is never flagged
quiet("double quotes", 'The witness said "it was a robust and pivotal moment".', "vocab")
quiet("curly quotes", "The judge described it as “a crucial and seamless process”.", "vocab")
quiet("single curly quotes", "The letter said ‘we believe the plaintiff will settle’.", "us-term")
fires("text after a quote still checked", 'He said "yes". Moreover, the claim is robust.', "vocab")
fires("apostrophe is not a quote mark", "The Appellant’s case is that the claimant’s evidence is robust.", "vocab")
quiet("apostrophe inside quote keeps it masked", "The letter called it ‘the claimant’s robust case’.", "vocab")
fires("apostrophe inside quote does not unmask", "It was ‘the claimant’s case’ that the defense failed.", "us-spelling")

fires("nested curly quotation closes on the outer mark", "He said ‘she called it ‘plain’ but robust’. The plaintiff appealed.", "us-term")
quiet("nested curly quotation stays masked", "He said ‘she called it ‘plain’ but robust’.", "vocab")
quiet("quotation over two paragraphs", "‘The witness spoke.\n\nThe evidence was robust.’", "vocab")
quiet("quotation over two paragraphs is not 'unpaired'", "‘The witness spoke.\n\nThe evidence was robust.’", "quotes")
fires("unclosed curly mark does not blank the rest", "In the ‘90s the claim began.\n\nMoreover, the plaintiff filed a robust motion.", "us-term")
fires("never-closed quotation flagged, later text still checked", "He said ‘the claim was late.\n\nA.\n\nB.\n\nC.\n\nD.\n\nE.\n\nF.\n\nThe plaintiff appealed.", "us-term")
fires("never-closed quotation gets a quotes flag", "He said ‘the claim was late.\n\nThe plaintiff appealed.", "quotes")
fires("pinpoint not suppressed by a stray 'order' later in the sentence", "The judge said at para 26 of the judgment that the order stood.", "pinpoint")
quiet("curly ‘90s is not a quotation", "In the ‘90s the claim began.", "quotes")
fires("pinpoint followed by 'in terms … the claim'", "Smith v Jones at para 14 in terms rejected the claim.", "pinpoint")
fires("pinpoint after v with 'claim' later", "In Smith v Jones at para 14 the claim failed.", "pinpoint")
quiet("quotation re-opened in next paragraph", "‘The witness spoke.\n\n‘The evidence was robust.’", "vocab")
fires("inch mark is not a quotation", 'The 6" pipe was robust. He said "the claimant was fine".', "vocab")
quiet("inch mark leaves the real quote masked", 'The 6" pipe was robust. He said "the plaintiff was fine".', "us-term")
fires("elided year is not a quotation", "In the '90s the plaintiff sued; the defendants' reply followed.", "us-term")
quiet("quoted plural possessive stays masked", "The letter said ‘the claimants’ robust case fails’.", "vocab")
quiet("curly open, straight close", "He said “the plaintiff was robust\". Fine.", "us-term")
fires("unpaired straight quote flagged", 'He said "the plaintiff was robust. Then he left.', "quotes")
quiet("unpaired straight quote suppresses pattern flags", 'He said "the plaintiff was robust. Then he left.', "vocab")
fires("stray closing mark flagged", "The plaintiff ” was robust.", "quotes")
fires("curly apostrophe phrase", "Here’s the thing: the claim fails.", "phrase")
fires("connective after two spaces", "The order was served.  Moreover, it was late.", "connective")
fires("connective after list number", "(1) Moreover, it was late.", "connective")
fires("connective after a quotation", 'He said "yes." Moreover, it was late.', "connective")
quiet("connective mid-sentence", "The order, Moreover Ltd says, was late.", "connective")

# --- headings are not treated as closers
quiet("heading Conclusion", "Conclusion\n\nThe appeal is dismissed.", "closer")
quiet("heading In Summary", "In Summary\n\nThe appeal is dismissed.", "closer")
quiet("markdown heading In conclusion", "# In conclusion\n\nThe appeal is dismissed.", "closer")
fires("closer in body", "The facts are agreed. In summary, the appeal fails.", "closer")

# --- command line
code, out, _ = run(["check", "-"], "The appeal is dismissed.")
t("exit 0 on clean text", code == 0 and "locator, not a pass" in out)
code, out, _ = run(["check", "-", "--json"], "The plaintiff appealed.")
t("exit 1 with parseable json", code == 1 and json.loads(out)["flags"][0]["rule"] == "us-term")
code, _, err = run(["check", "/nonexistent/file.txt"])
t("missing file exits 2", code == 2 and "NOT CHECKED" in err)
code, out, _ = run(["check", "-", "--type", "advice"], "In my opinion the appeal has no real prospect of success.")
t("--type advice: first-person opinion is proper", code == 0)
code, out, _ = run(["check", "-"], "In my opinion the appeal has no real prospect of success.")
t("no --type: opinion flagged with conditional advice", code == 1 and "advice or a letter" in out)
code, _, err = run(["check", "-", "--type", "memo"], "Text.")
t("bad --type exits 2", code == 2)
code, _, _ = run(["check", "-"], "")
t("empty stdin exits 2", code == 2)
r = subprocess.run([sys.executable, "-I", TELLS, "check", "-"], input="The plaintiff appealed.".encode("utf-16"), capture_output=True)
t("utf-16 stdin read by BOM", r.returncode == 1 and b"plaintiff" in r.stdout)
r = subprocess.run([sys.executable, "-I", TELLS, "check", "-"], input="The plaintiff appealed caf\xe9.".encode("cp1252"), capture_output=True)
t("non-UTF-8 stdin exits 2", r.returncode == 2)
r = subprocess.run([sys.executable, "-I", TELLS, "check", "-"], input="\ufeffMoreover, the claim fails.".encode("utf-8"), capture_output=True)
t("UTF-8 BOM removed (sentence start still seen)", r.returncode == 1 and b"Moreover" in r.stdout)
code, out, _ = run(["check", "-", "--json"], "The claimant\nappealed against the\nplaintiff's order.\n\nSecond paragraph.")
t("hard-wrapped lines joined into one paragraph", code == 1 and json.loads(out)["checked_paragraphs"] == 2)
code, out, _ = run(["check", "-", "--json"], "The claimant appealed.\nMoreover, it was late.")
t("wrapped connective found once joined", code == 1 and json.loads(out)["flags"][0]["rule"] == "connective")
import time
t0 = time.time(); code, _, _ = run(["check", "-"], "('a " * 40000)
t("unclosed quotes run in linear time", time.time() - t0 < 10 and code in (0, 1))
code, out, _ = run(["selftest"])
t("selftest passes", code == 0 and "PASS" in out)

with tempfile.TemporaryDirectory() as d:
    empty = os.path.join(d, "empty.txt"); open(empty, "w").close()
    code, _, err = run(["check", empty]); t("empty file exits 2", code == 2 and "NOT CHECKED" in err)
    bad = os.path.join(d, "bad.docx"); open(bad, "w").write("not a zip")
    code, _, err = run(["check", bad]); t("non-zip docx exits 2", code == 2 and "NOT CHECKED" in err)
    pages = os.path.join(d, "x.pages"); open(pages, "w").write("x")
    code, _, err = run(["check", pages]); t("pages file exits 2", code == 2)
    md = os.path.join(d, "x.md"); open(md, "w").write("# Heading\n\nThe plaintiff appealed.\n")
    code, out, _ = run(["check", md, "--json"]); t("markdown read", code == 1 and "us-term" in out)
    # a minimal .docx with a footnote
    docx = os.path.join(d, "x.docx")
    W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
    with zipfile.ZipFile(docx, "w") as z:
        z.writestr("word/document.xml", f'<w:document {W}><w:body><w:p><w:r><w:t>The claimant appealed.</w:t></w:r></w:p>'
                   f'<w:p><w:r><w:t xml:space="preserve">Moreover, the </w:t></w:r><w:r><w:t>defense failed.</w:t></w:r></w:p></w:body></w:document>')
        z.writestr("word/footnotes.xml", f'<w:footnotes {W}><w:footnote w:id="1"><w:p><w:r><w:t>See Smith v Jones at para 4.</w:t></w:r></w:p></w:footnote></w:footnotes>')
    code, out, _ = run(["check", docx, "--json"])
    got = {f["rule"] for f in json.loads(out)["flags"]} if code == 1 else set()
    t("docx body runs joined and footnote read", {"connective", "us-spelling", "pinpoint"} <= got)

    def mkdocx(name, body, extra=None):
        path = os.path.join(d, name)
        with zipfile.ZipFile(path, "w") as z:
            z.writestr("word/document.xml", f'<w:document {W}><w:body>{body}</w:body></w:document>')
            for k, v in (extra or {}).items():
                z.writestr(k, v)
        return path

    def rules_of(path):
        code, out, _ = run(["check", path, "--json"])
        return code, ({f["rule"] for f in json.loads(out)["flags"]} if code == 1 else set())

    P = lambda txt: f"<w:p><w:r><w:t>{txt}</w:t></w:r></w:p>"
    code, got = rules_of(mkdocx("en.docx", P("The appeal is dismissed."),
                         {"word/endnotes.xml": f'<w:endnotes {W}><w:endnote w:id="1">{P("The plaintiff appealed.")}</w:endnote></w:endnotes>'}))
    t("docx endnote read", "us-term" in got)
    code, got = rules_of(mkdocx("hd.docx", P("The appeal is dismissed."),
                         {"word/header1.xml": f'<w:hdr {W}>{P("The plaintiff appealed.")}</w:hdr>'}))
    t("docx header read", "us-term" in got)
    code, got = rules_of(mkdocx("del.docx", '<w:p><w:r><w:t>The appeal </w:t></w:r><w:del><w:r><w:delText>plaintiff </w:delText></w:r></w:del><w:r><w:t>is dismissed.</w:t></w:r></w:p>'))
    t("docx tracked deletion not read", code == 0)
    code, got = rules_of(mkdocx("fld.docx", '<w:p><w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText>REF plaintiff</w:instrText></w:r>'
                                '<w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>The appeal is dismissed.</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>'))
    t("docx field instruction not read, result read", code == 0)
    code, got = rules_of(mkdocx("fld2.docx", '<w:p><w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:t xml:space="preserve">The plaintiff </w:t></w:r>'
                                '<w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>The appeal is dismissed.</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>'))
    t("docx text in a field's instruction part not read", code == 0)
    code, got = rules_of(mkdocx("docm.docm", P("The plaintiff appealed.")))
    t(".docm read as Word", "us-term" in got)
    enc = os.path.join(d, "enc.docx")
    with zipfile.ZipFile(enc, "w") as z:
        z.writestr("word/document.xml", '<?xml version="1.0" encoding="nonesuch"?><x/>')
    code, _, err = run(["check", enc]); t("unknown XML encoding exits 2", code == 2 and "NOT CHECKED" in err)
    deep = mkdocx("deep.docx", "<w:p>" + "<w:r>" * 5000 + "</w:r>" * 5000 + "</w:p>")
    code, _, err = run(["check", deep]); t("deeply nested XML exits 2 or reads", code in (0, 2))
    odt = os.path.join(d, "x.odt"); open(odt, "w").write("x")
    code, _, err = run(["check", odt]); t("unsupported extension exits 2", code == 2)
    fakepdf = os.path.join(d, "x.pdf"); open(fakepdf, "w").write("not a pdf")
    code, _, err = run(["check", fakepdf]); t("unreadable or unsupported PDF exits 2", code == 2 and "NOT CHECKED" in err)
    u16 = os.path.join(d, "u16.txt"); open(u16, "wb").write("The plaintiff appealed.".encode("utf-16"))
    code, out, _ = run(["check", u16]); t("utf-16 file read", code == 1 and "plaintiff" in out)

print(f"{PASSED} passed, {len(FAILED)} failed")
for f in FAILED:
    print("  FAIL", f)
sys.exit(1 if FAILED else 0)
