#!/usr/bin/env python3
"""tells.py — locator for the barristerise skill.

Reads a document paragraph by paragraph and flags the surface marks of AI-drafted
prose and of American or non-legal register in English legal writing: the AI
vocabulary cluster, stock phrases, mechanical connectives, the "not X, but Y"
frame, em-dash overuse, rhetorical-question clusters, uniform paragraph length,
personal-opinion verbs in submissions, American legal terms and spellings,
"para 26" pinpoints, and timing words that give the reader no date.

Quoted matter is never flagged: anything between quotation marks is blanked
before checking, because verbatim quotations are reproduced exactly. Where the
marks in a paragraph do not pair up, that paragraph gets one "quotes" flag and
no pattern flags.

It is a LOCATOR, not a verdict. A flag is a trigger to look again, not a ban:
one "significant" is not a tell, three in a page may be. "No flags" does not
mean the text reads as a person wrote it; the agent still reads every paragraph.

    python3 tells.py check FILE [--json] [--type submission|advice|letter|note]
                                            # .docx .md .txt (.pdf needs pdftotext)
    python3 tells.py check - < text.txt
    python3 tells.py selftest

Exit status: 0 no flags, 1 flags, 2 not read (NOT CHECKED).
Standard library only; no network; writes nothing.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET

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
    except Exception as e:  # corrupt member, unknown encoding, nesting too deep
        raise ReadError(f"{name} could not be read ({type(e).__name__})")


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
            for name in sorted(z.namelist()):
                if re.fullmatch(r"word/(?:header|footer)\d*\.xml", name):
                    root = _docx_part(z, name)
                    if root is not None:
                        parts.append((root, False))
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
        return _blocks(_decode(sys.stdin.buffer.read()))
    if not os.path.isfile(path):
        raise ReadError(f"no such file: {path}")
    ext = os.path.splitext(path)[1].lower()
    if ext in (".docx", ".docm", ".dotx", ".dotm"):
        return _docx_paragraphs(path)
    if ext == ".pdf":
        return _blocks(_run(["pdftotext", "-layout", path, "-"], path))
    if ext in (".rtf", ".doc"):
        return _blocks(_run(["textutil", "-convert", "txt", "-noload", "-nostore", "-stdout", path], path))
    if ext == ".pages":
        raise ReadError("Pages files cannot be read; export to .docx first")
    if ext not in TEXT_EXT:
        raise ReadError(f"{ext or 'files without an extension'} not supported; "
                        "save the document as .docx, .md or .txt")
    with open(path, "rb") as f:
        return _blocks(_decode(f.read()))


TEXT_EXT = (".txt", ".md", ".markdown", ".text")


def _decode(raw):
    """Bytes to text. UTF-16 is read by its byte-order mark; anything that is not
    clean UTF-8 is refused rather than checked as garbage."""
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        text = raw.decode("utf-16")
    else:
        try:
            text = raw.decode("utf-8-sig")
        except UnicodeDecodeError:
            raise ReadError("the text is not UTF-8; save it as UTF-8 text or .docx")
    if "\x00" in text:
        raise ReadError("the text contains NUL bytes (wrong encoding?); save it as UTF-8 text or .docx")
    return text




# ---------------------------------------------------------------- rules
def W_(words):
    """Alternation of whole words/phrases, case-insensitive."""
    return re.compile(r"(?<![\w-])(?:" + "|".join(words) + r")(?![\w-])", re.I)


# (id, category, pattern, advice). Patterns run on quote-masked text.
RULES = [
    # --- AI vocabulary (triggers for a second look, not bans)
    ("vocab", "ai-vocabulary", W_([
        r"delv(?:e|es|ed|ing)(?: into)?", r"deep[- ]dive", r"embark(?:s|ed|ing)? on", r"tapestry", r"mosaic",
        r"realm", r"landscape", r"ecosystem", r"paradigm", r"synerg(?:y|ies)", r"leverag(?:e|es|ed|ing)",
        r"navigat(?:e|es|ed|ing) (?:the|this|these|a|an)", r"underscor(?:e|es|ed|ing)", r"foster(?:s|ed|ing)?",
        r"unlock(?:s|ed|ing)?", r"elevat(?:e|es|ed|ing)", r"illuminat(?:e|es|ed|ing)",
        r"robust(?:ly|ness)?", r"seamless(?:ly)?", r"streamlined", r"holistic", r"multifaceted", r"nuanced", r"pivotal",
        r"meticulous(?:ly)?", r"commendabl[ey]", r"testament", r"game[- ]changer",
        r"intricate", r"intricacies", r"showcas(?:e|es|ed|ing)", r"bolster(?:s|ed|ing)?",
        r"vital(?:ly)?", r"crucial(?:ly)?", r"profound(?:ly)?", r"precisely",
        r"truly"]),
     "AI-vocabulary word: use the plain word or name the specific thing, or cut it"),
    # --- stock phrases
    ("phrase", "ai-phrase", W_([
        r"it is (?:important|worth|crucial|essential) to (?:note|emphasise|emphasize|stress|highlight|bear in mind)",
        r"it should be noted", r"it is worth noting", r"it bears (?:noting|emphasis|repeating)",
        r"in today['’]?s [\w-]+ world", r"in an era (?:of|where)", r"at the heart of", r"plays? a (?:key|vital|crucial|pivotal|significant) role",
        r"serves? as a testament", r"(?:underscores|highlights|demonstrates) the (?:importance|need|critical nature)",
        r"here['’]?s the thing", r"the truth is", r"the result\?", r"let me be (?:clear|blunt)",
        r"i hope this (?:email|letter|message) finds you well", r"needless to say",
        r"a (?:wide|broad|diverse) (?:range|array|spectrum) of", r"in the (?:realm|world|sphere) of",
        r"when it comes to", r"(?:shed|sheds|shedding) light on", r"a (?:myriad|plethora) of"]),
     "Stock phrase: cut it, or say the specific thing it stands in for"),
    ("closer", "ai-phrase", re.compile(r"\b(?:In conclusion|In summary|To summari[sz]e|All in all,|Overall,|Ultimately,)"),
     "Announced conclusion: end where the argument ends; recap only in a formal Conclusion section"),
    ("connective", "ai-structure", re.compile(r"\b(?:Moreover|Furthermore|Additionally|Crucially|Notably|Importantly|Indeed|Interestingly)\b,?"),
     "Mechanical connective: prefer the logical link (because, but, so) or none"),
    ("notxbuty", "ai-structure", re.compile(
        r"\b(?:(?:is|was|are|were|it'?s|this is|that is)\s+)?not\s+(?:just|only|merely|simply)\s+[^.;:!?]{1,80}?,?\s+but\s+(?:also\s+)?|"
        r"\bnot\s+about\s+[^.;:!?,]{1,50},?\s+but\s+(?:rather\s+)?about\b", re.I),
     "'Not X, but Y' frame: consider stating the positive point directly, but keep the negative limb if it "
     "carries meaning (a legal test, a concession, a contrast the court must see)"),
    # --- counsel's register
    ("opinion", "register", re.compile(r"\b(?:I|we)\s+(?:think|believe|feel|argue|reckon)\b|\bin my (?:personal )?opinion\b|\bit is my (?:view|opinion|belief) that\b", re.I),
     "Personal opinion: in submissions to a court use 'it is submitted that' or 'the Appellant submits'; "
     "in a written advice or a letter, first-person opinion is proper. Never alter prescribed wording "
     "(a statement of truth, a statutory form)"),
    ("eventuality", "plain-english", W_([r"(?:in (?:either|that|the) )?eventuality"]), "Pompous: 'if …', 'either way', 'in that situation'"),
    ("operative", "plain-english", re.compile(r"\bthe operative (?:deadline|date|time limit)\b", re.I),
     "Name what the deadline is for, from the document itself: 'the deadline for filing is …'"),
    ("adverbcolon", "plain-english", re.compile(r"\b(?:In short|In sum|In brief|Put simply|Simply put):"),
     "Journalistic colon after an introductory adverbial: use a comma"),
    ("reach", "plain-english", re.compile(r"\b(?:must|should|shall|will|needs? to|has to|have to|is to|are to)\s+reach\s+(?:the\s+)?(?:court|tribunal|registry|judge|respondent|claimant|defendant|other side)\b", re.I),
     "Filing is not 'reaching': 'be received by' keeps the same act; 'filed', 'served' or 'lodged' only if that "
     "is the act the rule requires"),
    ("plain", "plain-english", W_([r"prior to", r"subsequent to", r"in order to", r"utili[sz](?:e|es|ed|ing|ation)",
                                   r"as per", r"to wit", r"in respect of which"]),
     "Plainer word available: before, after, to, use, begin, under/per, namely"),
    # --- timing words that give the reader no date
    ("timing", "timing", W_([r"as soon as possible", r"asap", r"straight away",
                             r"as a matter of urgency", r"at your earliest convenience"]),
     "Unanchored timing: if the document or the instructions give a date or a step it must precede, use it; "
     "otherwise leave the request as it is. Never supply a date or impose a deadline"),
    # --- American legal terms
    ("us-term", "americanism", W_([
        r"plaintiffs?", r"attorneys?(?![- ]general)", r"counselors?", r"the trial court", r"file[sd]? a motion", r"motions? (?:for|to)",
        r"appellees?", r"pled guilty", r"preponderance of (?:the )?evidence", r"with(?:out)? prejudice(?= to (?:re-?filing|refil))",
        r"dismiss(?:ed)? with prejudice", r"interrogator(?:y|ies)",
        r"render(?:s|ed)? (?:a |its )?(?:decision|judgment|verdict)",
        r"revers(?:e|es|ed|ing) and remand(?:s|ed|ing)?", r"affirm(?:s|ed|ing)? the (?:conviction|judgment) (?:below|of the (?:trial|district) court)",
        r"remand(?:s|ed|ing)? (?:the (?:case|matter)|it) (?:back )?to", r"mistrial", r"judgment[- ]proof",
        r"sentencing memorandum", r"due process", r"pretrial", r"(?:of|to|by|from|with|against|under|for|in|on) said (?:agreement|contract|party|parties|property|document|defendant|claimant|premises)"]),
     "American legal term: use the English equivalent (claimant, solicitor/counsel, the court below, application, "
     "disclosure, request for further information, respondent, pleaded guilty, allow the appeal and remit, give judgment)"),
    # --- spelling
    ("us-spelling", "spelling", W_([
        r"defenses?", r"offenses?", r"(?:a|the|his|her|their|its|driving|operating|premises) license", r"licenses?(?= (?:holder|fee|condition))",
        r"color(?:s|ed|ful|able)?", r"favor(?:s|ed|ing|able|ite)?", r"honor(?:s|ed|ing|able)?", r"behavior(?:s|al)?",
        r"labor(?! party)", r"center(?:s|d)?", r"gotten", r"traveled", r"traveling", r"modeled", r"modeling",
        r"gray", r"practiced", r"analyze[sd]?", r"analyzing", r"catalog(?:s|ed)?", r"fulfills?", r"fulfillment",
        r"enrollment"]),
     "American spelling: use the British form (defence, offence, licence (noun), colour, favour, honour, behaviour, "
     "centre, got, travelled, modelled, grey, practised, analyse, fulfil)"),
    ("judgment", "spelling", re.compile(r"\b(?:(?:the|this|that|its|a|reserved|written|extempore|ex tempore)\s+judgement(?=\s+(?:of the (?:court|judge|tribunal)|was (?:handed down|delivered|given)|handed down|below))|judgement\s+(?:was\s+)?handed down)", re.I),
     "In law a court's decision is spelt 'judgment'; 'judgement' is right only for ordinary discernment"),
    # --- citation form
    ("pinpoint", "citation", re.compile(r"\b(?:at\s+)?(?:paras?\.?|paragraphs?)\s*\d+(?:\.\d+)*(?:\([a-z0-9]+\))*(?![\d.]\d)", re.I),
     "Judgment pinpoint: a paragraph of a judgment is written in square brackets, e.g. 'at [26]'. Change it only if "
     "the paragraph is of a judgment; 'para 4' stays for a Schedule, Practice Direction, statement or pleading"),
]

# A paragraph reference is a judgment pinpoint (to be written [26]) only in a judgment context:
# a neutral citation, "judgment", "v", a judge named by title, or "the judge/court said|held" just before it,
# or "of the judgment" after it. A bare "court" or "judge" nearby is not enough.
JUDGMENT_BEFORE = re.compile(
    r"(?:\[\d{4}\][^.;]{0,40}"
    r"|\bjudgments?\b[^.;]{0,40}"
    r"|\b(?:judge|court|tribunal|Lord|Lady|Lords|Justices?|LJ|J|JSC|MR|CJ|P)\s+(?:\w+\s+){0,2}(?:said|held|found|observed|noted|stated|explained|accepted|rejected|concluded|considered|referred)\b[^.;]{0,15}"
    r"|\bv\b[^.;]{0,60}"
    r"|\b(?:LJ|J|JSC|MR|CJ|P)\b[^.;]{0,10})$")
NON_JUDGMENT = (r"Schedule|Sch\b|Practice Direction|PD\b|Annex|Appendix|(?:witness\s+)?statement|particulars|defence|"
                r"claim|reply|order|application|skeleton|grounds|report|letter|contract|agreement|Act\b|Rules?\b|"
                r"Regulations?\b|Order\b|Code\b|Guidance|Handbook|Convention|Directive|Protocol|lease|deed|will\b|policy")
NOT_JUDGMENT_AFTER = re.compile(   # case-sensitive: the [A-Z] group must mean a capitalised name
    r"^\s*(?:\(\w+\)\s*)?(?i:of|to|in)\s+(?i:the\s+|his\s+|her\s+|their\s+|its\s+|my\s+|this\s+|that\s+)?"
    r"(?:[A-Z][\w.]*\s+){0,3}(?:[\w]+['’]s?\s+)?(?:[a-z]+\s+)?(?i:" + NON_JUDGMENT + r")")
JUDGMENT_AFTER = re.compile(r"^\s*of\s+(?:the|his|her|their|that|this)\s+(?:\w+\s+){0,2}(?:judgment|decision|reasons)", re.I)

# A capitalised match is skipped as a proper noun only on positive evidence of a name:
# "v" (case name), "& Co", "Ltd", "'s" + capital (Gray's Inn), a judicial title (Foster J),
# an adjoining capitalised word inside the sentence (Defense Distributed), or "of" + name
# (Department of Defense). Capitalisation alone is not evidence: "The Plaintiff" is still checked.
PROPER_SKIP = {"vocab", "us-spelling", "us-term"}
NAME_AFTER = re.compile(r"\s+v\.?\s|\s*&\s|\s+(?:Co|Ltd|LLP|plc|Inc|LLC|Corp|Group|Limited)\b|['’]s\s+[A-Z]|"
                        r"\s+(?:J|LJ|KC|QC|MR|JSC)\b|\s+[A-Z][a-z]")
NAME_BEFORE = re.compile(r"(?:[A-Z][\w'’]*\s+of\s+|(?<![.!?]\s)\b(?!The\b|A\b|An\b|This\b|That\b|His\b|Her\b|Its\b|Their\b|Our\b|My\b)[A-Z][a-z][\w'’]*\s+)$")
NEVER_NAME = re.compile(r"plaintiff|appellee|motion|interrogator", re.I)
EXEMPT = {
    "vocab": re.compile(r"foster(?:ed|ing)?\s+(?:carers?|parents?|care|child(?:ren)?|famil(?:y|ies)|placements?|home|arrangements?)|"
                        r"private\s+fostering|defence\s+of\s+the\s+realm|"
                        r"(?:will|wills)\s+and\s+testament|testamentary|\bvital\s+interests?", re.I),
    "us-term": re.compile(r"(?:power|powers|letter|letters|lasting power|enduring power)\s+of\s+attorney|patent\s+attorneys?|"
                          r"trade\s*mark\s+attorneys?|attorneys?[- ]general", re.I),
}
# whole-paragraph context that makes "attorney" English usage (the donee of a power)
ATTORNEY_CONTEXT = re.compile(r"\b(?:lasting|enduring)\s+power|power\s+of\s+attorney|\bdonor\b|\bCourt of Protection\b", re.I)
# prescribed wording that must never be rewritten
STATEMENT_OF_TRUTH = re.compile(r"\b(?:I|we|the \w+)\s+believes?\s+that\s+the\s+facts\s+stated\s+in\s+th", re.I)
SENTENCE_START = {"closer", "connective", "adverbcolon"}


def _sentence_initial(text, i):
    j = i - 1
    while j >= 0 and text[j] in " \t":
        j -= 1
    return j < 0 or text[j] in ".!?:;\"“”‘’'(\n—–-•*#0123456789)"


def _keep(rid, text, m, doc_type=None):
    """Decide whether a pattern match is a real flag."""
    g = m.group(0)
    if rid in SENTENCE_START and not _sentence_initial(text, m.start()):
        return False
    if rid == "opinion":
        if doc_type in ("advice", "letter", "note"):
            return False
        if STATEMENT_OF_TRUTH.match(text, m.start()):
            return False
    if rid in EXEMPT:
        lo, hi = max(0, m.start() - 30), min(len(text), m.end() + 30)
        for e in EXEMPT[rid].finditer(text, lo, hi):
            if e.start() <= m.start() and e.end() >= m.end() - 1:
                return False
            if e.start() <= m.start() < e.end():
                return False
    if rid == "us-term" and g.lower().startswith("attorney") and ATTORNEY_CONTEXT.search(text):
        return False
    if rid in PROPER_SKIP and g[:1].isupper() and not g.isupper() and not NEVER_NAME.match(g):
        after, before = text[m.end():m.end() + 12], text[max(0, m.start() - 40):m.start()]
        if NAME_AFTER.match(after) and not re.match(r"\s+[A-Z][a-z]+\s+(?:to|for)\b", after):
            return False
        if not _sentence_initial(text, m.start()) and NAME_BEFORE.search(before):
            return False
    if rid == "pinpoint":
        before, after = text[max(0, m.start() - 80):m.start()], text[m.end():m.end() + 60]
        if NOT_JUDGMENT_AFTER.match(after) and not JUDGMENT_AFTER.match(after):
            return False
        return bool(JUDGMENT_BEFORE.search(before) or JUDGMENT_AFTER.match(after))
    return True


DOC_TYPES = ("submission", "advice", "letter", "note")
EM_DASH_LIMIT = 1        # per paragraph
QUESTION_LIMIT = 2       # questions per paragraph before it reads as a rhetorical cluster
UNIFORM_MIN_PARAS = 5    # paragraphs needed before uniform length is judged


OPEN_CLOSE = {"“": "”\"", "‘": "’'", "«": "»", '"': '"', "'": "'"}
CURLY_OPEN = "“‘«"


def mask_quotes(p, carry=None):
    """Blank everything between quotation marks: quoted matter is reproduced verbatim
    and never flagged. Returns (masked, ambiguous, carry_out).
    carry: an opening mark left open at the end of the previous paragraph (a quotation
    running over paragraphs); this paragraph is masked up to its closing mark.
    ambiguous: the marks do not pair up, so no reliable masking is possible."""
    n, out, i, ambiguous = len(p), [], 0, False
    no_closer = set()   # closer characters known to have no valid occurrence further on

    def find_close(opener, j):
        """Index of the mark that closes `opener` (searching from j), honouring nesting,
        apostrophes inside the quotation and quoted plural possessives; -1 if none."""
        closers, depth = OPEN_CLOSE[opener], 0
        if closers in no_closer:
            return -1
        cand = -1
        while j < n:
            c = p[j]
            if opener in CURLY_OPEN and c == opener and (j == 0 or not p[j - 1].isalnum()):
                depth += 1
            elif c in closers and not (opener in "\"'" and c == opener and j + 1 < n and p[j + 1].isalnum() and not p[j - 1].isalnum()):
                if c in "’'" and j + 1 < n and p[j + 1].isalpha():
                    j += 1
                    continue                    # apostrophe inside the quotation
                if depth:
                    depth -= 1
                    j += 1
                    continue
                if c in "’'" and p[j - 1:j] == "s" and re.match(r"\s+[a-z]", p[j + 1:j + 4]) and cand == -1:
                    cand = j                    # maybe a plural possessive: prefer a later closer
                    j += 1
                    continue
                return j
            j += 1
        if cand == -1:
            no_closer.add(closers)
        return cand

    if carry:
        if p.lstrip()[:1] in CURLY_OPEN + "\"'":
            pass                                # the quotation re-opens with its own mark
        else:
            j = find_close(carry, 0)
            if j == -1:
                return " " * n, False, carry    # the whole paragraph is inside the quotation
            out.append(" " * j + p[j])
            i = j + 1
    carry_out = None
    while i < n:
        c = p[i]
        if c not in OPEN_CLOSE:
            if not carry and (c in "”»" or (c == "’" and (i == 0 or not p[i - 1].isalnum()) and not p[i + 1:i + 2].isalnum())):
                ambiguous = True                # a closing mark with nothing open: mis-paired marks
            out.append(c); i += 1
            continue
        prev, nxt = (p[i - 1] if i else " "), (p[i + 1] if i + 1 < n else " ")
        if c == "'" and (prev.isalnum() or nxt.isdigit() or not nxt.strip()):
            out.append(c); i += 1               # apostrophe (claimant's, '90s) or a stray mark
            continue
        if c == '"' and prev.isdigit():
            out.append(c); i += 1               # inch mark: 6" pipe
            continue
        if c in "‘“" and not nxt.strip():
            out.append(c); i += 1
            continue
        if c == "‘" and nxt.isdigit():
            out.append(c); i += 1               # elided year set with the wrong curly mark: ‘90s
            continue
        j = find_close(c, i + 1)
        if j == -1:
            if c in CURLY_OPEN:                 # open to the end: a quotation continuing in the next paragraph
                out.append(c + " " * (n - i - 1))
                carry_out = c
                break
            ambiguous = True
            out.append(c); i += 1
            continue
        out.append(c + " " * (j - i - 1) + p[j])
        i = j + 1
    return "".join(out), ambiguous, carry_out


CARRY_LIMIT = 5   # paragraphs a quotation may run over before an unclosed mark is treated as an error


def mask_document(texts):
    """Mask every paragraph, letting a quotation run over paragraphs only if it is
    closed (or re-opened, paragraph by paragraph) within CARRY_LIMIT paragraphs.
    An opening mark that is never resolved is not allowed to blank the rest of the
    document: its paragraph is marked ambiguous and checking resumes after it."""
    out, carry, k = [], None, 0
    while k < len(texts):
        masked, amb, new_carry = mask_quotes(texts[k], carry)
        if new_carry and not carry:              # a quotation opens here and does not close
            c, j, resolved = new_carry, k + 1, False
            while j < len(texts) and j <= k + CARRY_LIMIT:
                _, _, c = mask_quotes(texts[j], c)
                if not c:
                    resolved = True
                    break
                j += 1
            if not resolved:
                out.append((masked, True))
                carry, k = None, k + 1
                continue
        out.append((masked, amb))
        carry, k = new_carry, k + 1
    return out


def mask_all_quotes(p):
    return mask_quotes(p)[0]


def is_heading(p, styled=False):
    s = p.strip()
    if styled or s.startswith("#"):
        return True
    if not s or re.search(r"[.;:,?!]$", s):
        return False
    words = re.findall(r"[A-Za-z][\w'’-]*", s)
    return 0 < len(words) <= 10 and (s.upper() == s or all(w[0].isupper() or len(w) <= 3 for w in words))


def check(paras, doc_type=None):
    """paras: strings or (text, is_heading) pairs. Returns (flags, checked)."""
    flags, lengths, checked = [], [], 0
    items = [(n, *(item if isinstance(item, tuple) else (item, False))) for n, item in enumerate(paras, 1)]
    items = [it for it in items if it[1].strip()]
    masks = mask_document([it[1] for it in items])
    for (n, text, styled), (m_text, ambiguous) in zip(items, masks):
        checked += 1
        heading = is_heading(text, styled)
        if ambiguous:
            flags.append(dict(para=n, rule="quotes", category="quotation", text="quotation marks do not pair up",
                              advice="Quotation marks do not pair up, so quoted matter cannot be told apart: no pattern "
                                     "flags for this paragraph. Read it by hand and change nothing inside quotation marks"))
            continue
        for rid, cat, pat, advice in RULES:
            for m in pat.finditer(m_text):
                if rid == "closer" and heading:
                    continue
                if not _keep(rid, m_text, m, doc_type):
                    continue
                flags.append(dict(para=n, rule=rid, category=cat, text=m.group(0).strip(), advice=advice))
        if heading:
            continue
        dashes = m_text.count("—") + len(re.findall(r"\s–\s", m_text))
        if dashes > EM_DASH_LIMIT:
            flags.append(dict(para=n, rule="emdash", category="ai-structure", text=f"{dashes} dashes",
                              advice="Dash overuse: one parenthetical dash per paragraph at most; use commas, brackets or a full stop"))
        qs = len(re.findall(r"\?(?=\s|$)", m_text))
        if qs >= QUESTION_LIMIT:
            flags.append(dict(para=n, rule="questions", category="ai-structure", text=f"{qs} questions",
                              advice="Question cluster: if the questions are rhetorical, make the assertion instead"))
        words = len(text.split())
        if words >= 25:
            lengths.append(words)
    if len(lengths) >= UNIFORM_MIN_PARAS:
        mean = sum(lengths) / len(lengths)
        sd = (sum((x - mean) ** 2 for x in lengths) / len(lengths)) ** 0.5
        if mean and sd / mean < 0.15:
            flags.append(dict(para=0, rule="uniform", category="ai-structure",
                              text=f"{len(lengths)} paragraphs of {min(lengths)}–{max(lengths)} words",
                              advice="Uniform paragraph length: vary it; one paragraph may be a single sentence"))
    return flags, checked


def report(flags, checked, as_json=False):
    if as_json:
        print(json.dumps({"checked_paragraphs": checked, "flags": flags}, indent=1, ensure_ascii=False))
        return
    if not flags:
        print(f"No pattern flags in {checked} paragraphs. This is a locator, not a pass: "
              "read the text through for cadence, voice drift and generic statements.")
        return
    by_rule = {}
    for f in flags:
        by_rule.setdefault((f["category"], f["rule"]), []).append(f)
    print(f"{len(flags)} flags in {checked} paragraphs (triggers to look again, not bans):\n")
    for (cat, rule) in sorted(by_rule):
        items = by_rule[(cat, rule)]
        print(f"{cat} / {rule} ({len(items)}): {items[0]['advice']}")
        for f in items:
            where = f"para {f['para']}" if f["para"] else "document"
            print(f"  {where}: {f['text']}")
        print()


# ---------------------------------------------------------------- selftest
SAMPLE = """1. It is important to note that the Appellant's case is robust.
2. Moreover, I think the trial court erred and the plaintiff's motion to strike should have been refused.
3. The defense was "crucial, robust and pivotal", as the judge accepted at para 26.
4. The point is not merely procedural, but goes to jurisdiction — it is fundamental — and must be decided.
5. Please send the signed statement as soon as possible.
6. The Respondent served its skeleton argument on 3 May 2026. The appeal should be allowed for the reasons at [26]–[30]."""

SAMPLE_EXPECTED = {
    (1, "phrase"), (1, "vocab"),
    (2, "connective"), (2, "opinion"), (2, "us-term"),
    (3, "us-spelling"), (3, "pinpoint"),
    (4, "notxbuty"), (4, "emdash"),
    (5, "timing"),
}


def selftest():
    flags, _ = check(_blocks(SAMPLE))
    got = {(f["para"], f["rule"]) for f in flags}
    # paragraph 2 has two American terms (trial court, plaintiff, motion): count once per rule
    missing, extra = SAMPLE_EXPECTED - got, got - SAMPLE_EXPECTED
    quoted_flagged = [f for f in flags if f["para"] == 3 and f["rule"] == "vocab"]
    ok = not missing and not extra and not quoted_flagged
    print("selftest:", "PASS" if ok else "FAIL")
    if missing: print("  missing:", sorted(missing))
    if extra: print("  unexpected:", sorted(extra))
    if quoted_flagged: print("  quoted matter was flagged:", quoted_flagged)
    return 0 if ok else 1


def main(argv):
    if len(argv) >= 1 and argv[0] == "selftest":
        return selftest()
    if len(argv) < 2 or argv[0] != "check":
        print(__doc__.strip().split("\n\n")[-2], file=sys.stderr)
        return 2
    path, as_json = argv[1], "--json" in argv[2:]
    doc_type = None
    if "--type" in argv[2:]:
        k = argv.index("--type")
        doc_type = argv[k + 1] if k + 1 < len(argv) else ""
        if doc_type not in DOC_TYPES:
            print(f"--type must be one of: {', '.join(DOC_TYPES)}", file=sys.stderr)
            return 2
    try:
        paras = read_text(path)
    except ReadError as e:
        print(f"NOT CHECKED: {e}", file=sys.stderr)
        return 2
    except Exception as e:  # anything unexpected while reading is "not checked", never "flags"
        print(f"NOT CHECKED: {type(e).__name__}: {e}", file=sys.stderr)
        return 2
    try:
        flags, checked = check(paras, doc_type)
    except Exception as e:
        print(f"NOT CHECKED: checker error {type(e).__name__}: {e}", file=sys.stderr)
        return 2
    if checked == 0:
        print("NOT CHECKED: no readable text", file=sys.stderr)
        return 2
    report(flags, checked, as_json)
    return 1 if flags else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
