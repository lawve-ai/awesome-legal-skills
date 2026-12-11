#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""fivewh.py — the 5WH reference locator for pleadings.

Every reference in a pleading must make WHO, WHAT, WHEN, WHERE, WHY and HOW
clear at the point it is made, BY PRIOR REFERENCE IN THE DOCUMENT ONLY: either
the sentence itself states it, or an EARLIER passage introduced it in full
(a defined term, or a first mention carrying its date). Nothing may depend on
material outside the document; a bundle reference is a pin, never the content.
A later definition does not cure an earlier use.

This is a LOCATOR. It flags references whose 5WH is not on the face of the
text; it never supplies the missing fact, and "no flags" is not a finding that
the document passes. The fix comes from the evidence or from the lawyer.

  fivewh.py check <file.docx|.md|.txt|.pdf|.rtf|.doc|-> [--json]
  fivewh.py selftest

Exit status: 0 = no flags and no open [5WH: …] markers; 1 = flags or open
markers; 2 = the document could not be read (nothing was checked).
"""
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET

# ---------------------------------------------------------------- patterns
MONTHS = (r"(?:January|February|March|April|May|June|July|August|September|October|November|December"
          r"|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)")
YEAR = r"(?:19|20)\d{2}"
# A date is a day/month/year, a month and year, a numeric date, or a bracket of
# years. A bare year is NOT a date: it is usually a statute or a citation.
DATE = re.compile(
    rf"\b\d{{1,2}}(?:st|nd|rd|th)?\s+(?:of\s+)?{MONTHS}\.?,?\s+{YEAR}\b"
    rf"|\b{MONTHS}\.?\s+\d{{1,2}}(?:st|nd|rd|th)?,?\s+{YEAR}\b"
    rf"|\b{MONTHS}\.?\s+{YEAR}\b"
    rf"|\b\d{{1,2}}[./-]\d{{1,2}}[./-](?:\d{{4}}|\d{{2}})\b"
    rf"|\bbetween\s+{YEAR}\s+and\s+{YEAR}\b")
NOT_FIRST = r"(?!(?:The|A|An|This|That|These|Those|Such|His|Her|Their|Its|Our|My|Your)\b)"
PLACE = re.compile(
    r"\b[A-Z]{1,2}\d[A-Z\d]?\s*\d[A-Z]{2}\b"                                   # postcode
    rf"|\b{NOT_FIRST}[A-Z][\w'’.-]*(?:\s+[A-Z][\w'’.-]*)*\s+(?:Magistrates['’]?\s+Court|Crown\s+Court|County\s+Court"
    r"|Youth\s+Court|Family\s+Court|Police\s+Station|Prison|Street|Road|Avenue|Lane|Square|Close|Drive|Place"
    r"|Station|Tribunal|Court|Centre|Hospital|Airport)\b"
    r"|\bHMP\s+[A-Z]\w+|\bHigh\s+Court\b|\bRoyal\s+Courts\s+of\s+Justice\b|\bCourt\s+of\s+Appeal\b"
    r"|\bSupreme\s+Court\b|\bDistrict\s+Court\s+(?:of|in)\s+[A-Z]\w+"
    rf"|\b(?:at|in)\s+(?:\d+[A-Za-z]?\s+)?(?!(?:{MONTHS}|Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday"
    r"|English|Court|Chambers|Appendix|Annex|Schedule|Part|Section|Article|Paragraph|Exhibit|Tab|Bundle)\b)[A-Z][a-z]{2,}")
EVENTS = ("interview record|incident|hearing|interview|meeting|arrest|search|stop|call|visit|trial|conviction|"
          "sentence|offence|offending|altercation|assault|attack|journey|transaction|payment|transfer|raid|seizure|"
          "charge|caution|application|appeal|decision|refusal|order|judgment|ruling|letter|email|e-mail|message|text|"
          "statement|report|documents|document|warrant|notice|disclosure|exchange|conversation|agreement|contract|"
          "footage|recording|photographs|photograph")
EVENT = re.compile(rf"\b([Tt]he|[Aa]n?)\s+((?i:{EVENTS}))\b((?:\s+[A-Z][\w'’-]+)*)")
PLACE_NP = re.compile(r"\b[Tt]he\s+((?i:property|premises|address|flat|house|home|station|prison|scene|location|area|"
                      r"shop|store|vehicle|car|venue|office))\b")
OPEN_PRON = re.compile(r"^\s*(?:(?:\d+(?:\.\d+)*[.)]?|\((?:[a-z]{1,4}|\d+)\)|[a-z][.)])\s+)?"
                       r"(He|She|They|It|This|That|These|Those|The latter|The former|The same|Such)\b"
                       r"(?!\s+is\s+(?:submitted|said|accepted|denied|averred|contended|common ground|agreed|"
                       r"respectfully submitted|not in dispute)\b)")
DEICTIC = re.compile(r"\b(the said|(?<!at )the same(?! time)|aforementioned|aforesaid|above-mentioned|the above"
                     r"|as stated above|as set out above|as above|the relevant(?! time| date| period))\b", re.I)
VAGUE_TIME = re.compile(r"\b(recently|some time (?:ago|later|earlier)|at some point|at the material time|"
                        r"at the relevant time|around that time|at that time|shortly (?:after|before|thereafter)|"
                        r"subsequently|previously|later that|earlier that|the following (?:day|week|month)|"
                        r"the next (?:day|week|month)|that (?:day|night|evening|morning))\b", re.I)
PARTICIPLES = ("arrested|served|sent|told|informed|advised|decided|found|refused|granted|charged|interviewed|"
               "searched|seized|stopped|detained|released|bailed|issued|made|given|received|disclosed|notified|"
               "warned|threatened|assaulted|attacked|instructed|asked|required|ordered|directed|recorded|"
               "identified|seen|observed|reported|convicted|sentenced|taken|held|remanded|dismissed|adjourned|"
               "executed|extradited|removed|deported|cautioned|questioned|summonsed|prosecuted|imprisoned|"
               "transferred|revoked|cancelled|shown|handed|collected|returned|forfeited|terminated|evicted|sanctioned")
PASSIVE = re.compile(rf"\b(?:was|were|has been|have been|had been|is|are|being|be)\s+(?:(?:not|never|also|then|"
                     rf"later|subsequently|\w+ly)\s+)*({PARTICIPLES})\b", re.I)
AGENT = re.compile(r"\bby\s+(?!the\s+time\b|the\s+end\b|the\s+date\b)(?:(?:the|a|an|his|her|their|its)\s+)?"
                   r"(?:[A-Z]|(?:officers?|police|court|judge|magistrates?|respondent|prosecution|claimant|"
                   r"defendant|applicant|authorit\w*|bailiffs?|council|department|agency)\b)")
KNOWLEDGE = re.compile(r"\b(became aware|was aware|knew|learnt|learned|discovered|obtained|came into (?:his|her|their)"
                       r" possession|acquired|found out|realised|realized|was informed)\b", re.I)
SOURCE = re.compile(r"\b(from|through|via|on reading|on receiving|on being (?:told|shown|served)|upon (?:reading|"
                    r"receiving)|in the course of|having (?:read|received|been told)|when (?:\w+\s+){1,3}?"
                    r"(?:read|received|was (?:served|told|shown|informed)|opened|saw))\b", re.I)
EXTRANEOUS = re.compile(
    r"\b(as set out in(?! paragraph| para| section| part \w+ (?:above|below)| this)|as stated in(?! paragraph| para)"
    r"|as explained in(?! paragraph| para)|as appears from|as (?:is )?apparent from|see (?:the|his|her|their)"
    r"|referred to in(?! paragraph| para)|contained in|for the reasons (?:given|set out|stated) (?:in|by)"
    r"|the reasons given|as the (?:court|tribunal|judge|bench|respondent|prosecution) (?:will be|is) (?:aware|familiar)"
    r"|as (?:previously|already) (?:stated|indicated|explained|raised|set out|mentioned)"
    r"|in (?:previous|earlier|prior) correspondence|as discussed|as agreed|the matters (?:raised|identified|set out)"
    r"|the issues (?:raised|identified)|the points (?:raised|made)"
    r"|the (?:prosecution|respondent|crown|cps|defence|claimant|applicant)'s case"
    r"|the (?:usual|standard) (?:grounds|reasons|position)|which speaks for itself|self-explanatory)\b", re.I)
EVALUATIVE = re.compile(r"\b(unlawful(?:ly)?|unreasonabl[ey]|irrational|disproportionate|unfair(?:ly)?|oppressive|"
                        r"an abuse|in breach|wrong(?:ly)?|erred|fail(?:ed|s)? to|inadequate|insufficient|unreliable|"
                        r"inconsistent)\b", re.I)
BECAUSE = re.compile(
    r"\b(?:because|as a result of|by reason of|given that|in that|for the reason|for that reason|which (?:shows|means|"
    r"demonstrates)|that is why|in light of|having regard to|contrary to|pursuant to"
    r"|under\s+(?:s\.|section|article|art\.|rule|r\.|reg|regulation|paragraph|para|the\s+[A-Z]|[A-Z])"
    r"|s\.\s*\d+|section\s+\d+|art(?:icle)?\.?\s*\d+|r\.\s*\d|reg(?:ulation)?\.?\s*\d+)"
    r"|\[(?:19|20)\d{2}\]|\b\w+\s+v\.?\s+[A-Z]")
MARKER = re.compile(r"\[5WH:([^\]]*)\]", re.I)
DEF_PAREN = re.compile(r"\(([^()]{0,200})\)")
DEF_INTRO = re.compile(r"^\s*(?:together\s+|jointly\s+|collectively\s+)?(?:hereafter|hereinafter|referred to as|"
                       r"called)?\s*,?\s*(?:the\s+|an?\s+)?[\"“‘']", re.I)
DEF_TERM = re.compile(r"[\"“‘']\s*(?:the\s+)?([A-Z][\w'’ -]{0,40}?)\s*[\"”’']")
SENT_SPLIT = re.compile(r"(?<=[.!?;])\s+(?=[(\[“\"‘']?[A-Z0-9])")
NUMBERING = re.compile(r"^\s*(?:\d+(?:\.\d+)*[.)]|\((?:[a-z]{1,4}|\d+)\)|[a-z][.)]|[-*•])\s")


# ---------------------------------------------------------------- reading
class ReadError(Exception):
    pass


W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def _docx_part(z, name):
    try:
        return ET.fromstring(z.read(name))
    except KeyError:
        return None
    except ET.ParseError as e:
        raise ReadError(f"{name} is not well-formed XML ({e})")


def _para_text(p):
    """Visible text of one w:p: field instructions skipped, nested paragraphs excluded."""
    out, fields = [], []

    def walk(el):
        for ch in el:
            tag = ch.tag
            if tag in (W + "p", W + "txbxContent", W + "footnoteReference", W + "endnoteReference"):
                continue  # nested paragraphs are read separately
            if tag == W + "fldChar":
                kind = ch.get(W + "fldCharType")
                if kind == "begin":
                    fields.append("instr")
                elif kind == "separate" and fields:
                    fields[-1] = "result"
                elif kind == "end" and fields:
                    fields.pop()
                continue
            visible = all(f == "result" for f in fields)
            if tag == W + "t" and visible:
                out.append(ch.text or "")
            elif tag == W + "tab" and visible:
                out.append("\t")
            elif tag in (W + "br", W + "cr") and visible:
                out.append(" ")
            elif tag in (W + "instrText", W + "delText"):
                continue
            else:
                walk(ch)

    walk(p)
    return "".join(out)


def _is_heading_style(p):
    ppr = p.find(W + "pPr")
    if ppr is None:
        return False
    st = ppr.find(W + "pStyle")
    val = (st.get(W + "val") if st is not None else "") or ""
    return bool(re.match(r"(heading|title|subtitle|toc)", val, re.I))


def _docx_paragraphs(path):
    """Paragraphs of a .docx in document order, read with the standard library only.
    Returns (text, is_heading) pairs. Footnotes and endnotes follow the body."""
    try:
        with zipfile.ZipFile(path) as z:
            body = _docx_part(z, "word/document.xml")
            if body is None:
                raise ReadError("no word/document.xml (not a Word document)")
            parts = [(body, False)]
            for extra in ("word/footnotes.xml", "word/endnotes.xml"):
                root = _docx_part(z, extra)
                if root is not None:
                    parts.append((root, True))
    except zipfile.BadZipFile:
        raise ReadError("not a .docx (not a zip file)")
    paras = []
    for root, is_notes in parts:
        if is_notes:
            # each note in turn; Word's separator notes carry a w:type and are skipped
            notes = [n for n in root if n.get(W + "type") is None]
        else:
            notes = [root]
        for note in notes:
            for p in note.iter(W + "p"):
                paras.append((_para_text(p), _is_heading_style(p)))
    return paras


def _run(cmd, path):
    if not shutil.which(cmd[0]):
        raise ReadError(f"reading {os.path.basename(path)} needs '{cmd[0]}', which is not installed; "
                        "save the document as .docx, .md or .txt")
    r = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if r.returncode != 0:
        raise ReadError(f"'{cmd[0]}' could not read {os.path.basename(path)}: {(r.stderr or '').strip()[:200]}")
    return r.stdout


def _blocks(text):
    """Plain text to paragraphs. Blank lines separate paragraphs; hard-wrapped
    lines are joined; a numbered or bulleted line starts a new paragraph."""
    paras, cur = [], []
    for line in text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        if not line.strip():
            if cur:
                paras.append(" ".join(cur)); cur = []
            continue
        if cur and (NUMBERING.match(line) or line.lstrip().startswith("#")):
            paras.append(" ".join(cur)); cur = []
        cur.append(line.strip())
        if line.lstrip().startswith("#"):
            paras.append(" ".join(cur)); cur = []
    if cur:
        paras.append(" ".join(cur))
    return paras


def read_text(path):
    """Return a list of paragraphs: plain strings, or (text, is_heading) pairs from .docx."""
    if path == "-":
        return _blocks(sys.stdin.read())
    if not os.path.isfile(path):
        raise ReadError(f"no such file: {path}")
    ext = os.path.splitext(path)[1].lower()
    if ext == ".docx":
        return _docx_paragraphs(path)
    if ext == ".pdf":
        return _blocks(_run(["pdftotext", "-layout", path, "-"], path))
    if ext in (".rtf", ".doc"):
        return _blocks(_run(["textutil", "-convert", "txt", "-noload", "-nostore", "-stdout", path], path))
    if ext == ".pages":
        raise ReadError("Pages files cannot be read; export to .docx first")
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        return _blocks(f.read())


# ---------------------------------------------------------------- checking
def is_heading(p, styled=False):
    s = p.strip()
    if styled or s.startswith("#"):
        return True
    if not s or NUMBERING.match(s + " ") or re.search(r"[.;:,]$", s):
        return False
    words = re.findall(r"[A-Za-z][\w'’-]*", s)
    if not words or len(words) > 12:
        return False
    if s.upper() == s:
        return True
    small = {"of", "and", "the", "to", "in", "on", "for", "a", "an", "by", "at", "or", "v", "under"}
    return all(w[0].isupper() or w.lower() in small for w in words) and words[0][0].isupper()


def mask_quotes(p):
    """Blank quoted matter of 12+ characters, pairing quotation marks left to right.
    Straight double quotes pair in order; curly single quotes close only on a ’
    not followed by a letter (so apostrophes are left alone)."""
    out, i, n = [], 0, len(p)
    while i < n:
        c = p[i]
        close = None
        if c == "“":
            j = p.find("”", i + 1); close = j if j != -1 else None
        elif c == '"':
            j = p.find('"', i + 1); close = j if j != -1 else None
        elif c == "‘":
            j = i + 1
            while True:
                j = p.find("’", j)
                if j == -1 or j + 1 >= n or not p[j + 1].isalpha():
                    break
                j += 1
            close = j if j != -1 else None
        if close is not None:
            inner = p[i + 1:close]
            out.append("“…”" if len(inner) >= 12 else p[i:close + 1])
            i = close + 1
            continue
        out.append(c)
        i += 1
    return "".join(out)


def definitions(raw):
    """(position, term) for each definition in the paragraph, e.g. (the “Warrant”)."""
    found = []
    for m in DEF_PAREN.finditer(raw):
        inner = m.group(1)
        if DEF_INTRO.match(inner) or re.search(r"\b(hereafter|hereinafter|referred to as)\b", inner, re.I):
            for t in DEF_TERM.finditer(inner):
                found.append((m.start(), t.group(1).strip().lower()))
    return found


def sentences(p):
    pos, out = 0, []
    for part in SENT_SPLIT.split(p):
        start = p.find(part, pos)
        out.append((start, part))
        pos = start + len(part)
    return out


def check(paras):
    """paras: strings, or (text, is_heading) pairs. Returns (flags, markers, checked)."""
    defined, introduced = set(), set()
    flags, markers = [], []
    block = checked = 0

    def is_defined(term, here_defs, pos):
        t = term.lower()
        pool = set(defined) | {d for (dp, d) in here_defs if dp < pos}
        return any(d == t or d.endswith(" " + t) or t.endswith(" " + d) for d in pool)

    for item in paras:
        raw, styled = (item if isinstance(item, tuple) else (item, False))
        raw = (raw or "").replace("\t", " ").strip()
        if not raw:
            continue
        block += 1
        if is_heading(raw, styled):
            continue
        checked += 1
        here_defs = definitions(raw)
        marker_axes = set()
        for m in MARKER.finditer(raw):
            markers.append({"block": block, "marker": m.group(0)})
            marker_axes |= {a.upper() for a in re.findall(r"who|what|when|where|why|how", m.group(1), re.I)}
        p = MARKER.sub(" ", raw)
        p = mask_quotes(p)
        if not p.strip("“…” "):
            continue
        norm = p.replace("’", "'")
        hits = []
        for s_start, s in sentences(p):
            s_date, s_place = bool(DATE.search(s)), bool(PLACE.search(s))
            for m in EVENT.finditer(s):
                det, w, tail = m.group(1), m.group(2), m.group(3) or ""
                pos = s_start + m.start()
                if det.lower() != "the":
                    if s_date:
                        introduced.add(w.lower())
                    continue
                if w[0].isupper():
                    term = (w + tail).strip()
                    if not (is_defined(term, here_defs, pos) or is_defined(w, here_defs, pos)):
                        hits.append(("WHAT", f"{det} {term}", "Capitalised as a defined term, but never defined "
                                     "EARLIER in the document — define it at its first use."))
                    continue
                if is_defined(w, here_defs, pos) or w.lower() in introduced:
                    continue
                if s_date:
                    introduced.add(w.lower()); continue
                hits.append(("WHEN/WHAT", f"{det} {w}", f"First mention of “{w}” with nothing earlier in the "
                             f"document identifying it — state which {w}, by whom, and its date here "
                             f"(a bundle reference alone does not do it)."))
            for m in PLACE_NP.finditer(s):
                w = m.group(1)
                if is_defined(w, here_defs, s_start + m.start()) or w.lower() in introduced:
                    continue
                if s_place:
                    introduced.add(w.lower()); continue
                hits.append(("WHERE", m.group(0), f"Which {w}? Not identified earlier in the document — name it "
                             "(address / court / station) here."))
            for m in VAGUE_TIME.finditer(s):
                if not s_date:
                    hits.append(("WHEN", m.group(0), "Relative time with no date in the sentence — give the date "
                                 "(or the bracket: 'between X and Y')."))
            for m in PASSIVE.finditer(s):
                rest = s[m.end():]
                if not AGENT.search(rest):
                    hits.append(("WHO", m.group(0), "Passive with no agent — by whom?"))
            for m in KNOWLEDGE.finditer(s):
                if not SOURCE.search(s):
                    hits.append(("HOW", m.group(0), "How was this known or obtained — from what source, by what "
                                 "means?"))
            ev = EVALUATIVE.search(s)
            if ev and not BECAUSE.search(s):
                nxt = p[s_start + len(s):].lstrip()[:200]
                if not re.match(r"(?:This is because|That is because|Because|The reason)", nxt):
                    hits.append(("WHY", ev.group(0), "Characterisation without its reason or authority — why "
                                 "(fact, rule, or authority)?"))
        mo = OPEN_PRON.search(p)
        if mo:
            hits.append(("WHO", mo.group(1), "Paragraph opens on a pronoun — name the person or thing; each "
                         "paragraph must stand alone."))
        for m in DEICTIC.finditer(p):
            hits.append(("WHAT", m.group(0), "Points elsewhere instead of naming — name the thing, in the words "
                         "used where the document first introduced it."))
        for m in EXTRANEOUS.finditer(norm):
            hits.append(("EXTRANEOUS", m.group(0), "Relies on material outside the document — state its "
                         "substance here (cite the source as a pin, not as the content)."))
        for _, d in here_defs:
            defined.add(d)
        for axis, trig, q in hits:
            if marker_axes and any(a in marker_axes for a in axis.split("/")):
                continue  # the lawyer has already been asked this, by a [5WH: …] marker
            flags.append({"block": block, "axis": axis, "trigger": trig, "question": q, "text": raw[:160]})
    return flags, markers, checked


def report(flags, markers, checked, as_json=False):
    if as_json:
        print(json.dumps({"checked": checked, "flags": flags, "open_markers": markers}, indent=1,
                         ensure_ascii=False))
        return
    if not flags and not markers:
        print(f"5WH: no pattern flags in {checked} paragraph(s). This is a locator, not a pass: "
              "read every paragraph.")
        return
    by = {}
    for f in flags:
        by.setdefault(f["block"], []).append(f)
    print(f"5WH: {len(flags)} flag(s) in {len(by)} paragraph(s); {len(markers)} open [5WH] marker(s); "
          f"{checked} paragraph(s) checked. Locate each by its text; block numbers count every non-empty "
          "paragraph, headings included.\n")
    for blk, fs in by.items():
        print(f"block {blk}: {fs[0]['text']}")
        for f in fs:
            print(f"   [{f['axis']}] “{f['trigger']}” — {f['question']}")
        print()
    for m in markers:
        print(f"block {m['block']}: open marker {m['marker']} — awaiting the lawyer's answer")


# ---------------------------------------------------------------- selftest
SAMPLE = """1. On 3 May 2026 at Example Road, Testtown the Applicant was stopped by PC Alpha.
2. He was arrested and the documents were seized.
3. The decision was unlawful.
4. Subsequently the Applicant became aware of the warrant.
5. The interview (the "Interview") took place at Testtown Police Station on 4 May 2026.
6. The Interview was conducted without an interpreter, in breach of Code C para 13.2, because the Applicant speaks no English.
7. Officers attended the property.
8. As set out in the CPS letter, the Respondent's case is unchanged.
9. A warrant was executed by PC Beta at 1 Sample Avenue, Testtown on 6 May 2026.
10. The Applicant does not accept the warrant [B/12]."""

SAMPLE_EXPECTED = {
    (2, "WHO"), (2, "WHEN/WHAT"), (3, "WHEN/WHAT"), (3, "WHY"), (4, "WHEN"), (4, "HOW"), (4, "WHEN/WHAT"),
    (7, "WHERE"), (8, "EXTRANEOUS"),
}


def selftest():
    f, mk, n = check(SAMPLE.split("\n"))
    got = {(x["block"], x["axis"]) for x in f}
    report(f, mk, n)
    ok = got == SAMPLE_EXPECTED and n == 10
    if not ok:
        print("missing:", sorted(SAMPLE_EXPECTED - got), "unexpected:", sorted(got - SAMPLE_EXPECTED))
    print("SELFTEST", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__); return 0
    if argv[0] == "selftest":
        return selftest()
    if argv[0] == "check":
        rest = argv[1:]
        as_json = "--json" in rest
        files = [a for a in rest if a != "--json"]
        if len(files) != 1:
            print("fivewh: give exactly one file (or - for standard input)", file=sys.stderr); return 2
        try:
            paras = read_text(files[0])
        except ReadError as e:
            print(f"fivewh: NOT CHECKED — {e}", file=sys.stderr); return 2
        flags, markers, checked = check(paras)
        if checked == 0:
            print("fivewh: NOT CHECKED — no text was read from the document (a scanned PDF needs OCR first)",
                  file=sys.stderr)
            return 2
        report(flags, markers, checked, as_json)
        return 1 if (flags or markers) else 0
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
