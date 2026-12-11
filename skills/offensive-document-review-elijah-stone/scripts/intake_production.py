#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["pdfplumber", "pytesseract"]
# ///
"""
intake_production.py — Pass 0. Ingest a document production, audit it, merge it into the
master index.

Handles both worlds:
  * Load-file productions  (.dat/.opt/.lfp/.dii + natives/images/text)
  * Bates-stamped PDF stacks with no load file  (the small-firm reality)

Emits:
  work/documents.csv   normalized, one row per document — the input to every later pass
  work/entities.csv    entity roster (new-name detection, issue-spotting Engine 2)
  productions/<PROD>-receipt.md   the day-one completeness assessment
  master-index.json    created or merged (never overwritten)

Examples:
  python3 intake_production.py --input ./VOL002 --prod-id DEF-VOL002 \\
      --party "Kwik-E-Mart Inc." --volume 2 --received 2026-07-14 --matter-slug simpson-v-kwik-e-mart

  python3 intake_production.py --input ./defendant_production.pdf --mode pdf \\
      --prod-id DEF-VOL001 --party "Kwik-E-Mart Inc." --ocr auto

Findings are LEADS requiring attorney verification. Inferred document boundaries are marked
inferred; OCR-derived text is marked ocr_derived and every quote from it needs checking
against the image.
"""

import argparse
import csv
import json
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone

# ---------------------------------------------------------------- field aliases

FIELD_ALIASES = {
    "beg_bates": ["BEGDOC", "BEGBATES", "PRODBEG", "BATESBEGIN", "BEGNO", "STARTBATES",
                  "DOCID", "BATES BEGIN", "BEGINNING BATES", "PRODBEGBATES", "BEG_BATES",
                  "CONTROL NUMBER", "CONTROLNUMBER", "DOC ID", "BEGINBATES"],
    "end_bates": ["ENDDOC", "ENDBATES", "PRODEND", "BATESEND", "ENDNO", "BATES END",
                  "ENDING BATES", "PRODENDBATES", "END_BATES"],
    "beg_attach": ["BEGATTACH", "ATTRANGE", "BEGFAMILY", "ATTACHRANGE", "BEGATT",
                   "ATTACH RANGE", "FAMILYBEG", "PARENTID", "PARENT ID"],
    "end_attach": ["ENDATTACH", "ENDFAMILY", "ENDATT", "FAMILYEND"],
    "custodian": ["CUSTODIAN", "CUSTODIANS", "SOURCE", "OWNER", "ALLCUSTODIANS",
                  "CUSTODIAN NAME", "ALL CUSTODIANS"],
    "author": ["AUTHOR", "FROM", "EMAIL FROM", "SENDER", "DOCAUTHOR", "EMAILFROM",
               "FROM_", "CREATEDBY", "CREATED BY"],
    "recipients": ["TO", "EMAIL TO", "RECIPIENT", "RECIPIENTS", "EMAILTO", "TO_"],
    "cc": ["CC", "EMAIL CC", "EMAILCC", "CC_"],
    "bcc": ["BCC", "EMAIL BCC", "EMAILBCC", "BCC_"],
    "date_sent": ["DATESENT", "SENTDATE", "DATE SENT", "SENT", "EMAILDATESENT", "SENTON"],
    "date_received": ["DATERCVD", "DATERECEIVED", "DATE RECEIVED", "RECEIVEDDATE"],
    "date_created": ["DATECREATED", "CREATEDATE", "DOCDATE", "DATE", "CREATED",
                     "DATE CREATED", "FILECREATED"],
    "date_modified": ["DATELASTMOD", "LASTMODIFIED", "DATEMOD", "MODDATE", "DATE MODIFIED",
                      "DATELASTMODIFIED", "LASTMODDATE"],
    "subject": ["SUBJECT", "EMAIL SUBJECT", "TITLE", "DOCTITLE", "EMAILSUBJECT", "DOC TITLE"],
    "filename": ["FILENAME", "FILE NAME", "DOCFILENAME", "NATIVEFILENAME", "FILE_NAME"],
    "file_ext": ["FILEEXT", "EXTENSION", "FILETYPE", "DOCEXT", "FILE EXTENSION", "FILE TYPE"],
    "page_count": ["PGCOUNT", "PAGES", "PAGECOUNT", "NUMPAGES", "PAGE COUNT"],
    "md5": ["MD5HASH", "HASH", "MD5", "SHA1", "SHA256", "HASHVALUE"],
    "native_path": ["NATIVELINK", "NATIVEPATH", "LINK", "FILEPATH", "NATIVE PATH",
                    "NATIVEFILE", "NATIVE LINK"],
    "text_path": ["TEXTPATH", "TEXTLINK", "OCRPATH", "EXTRACTEDTEXT", "TEXT PATH", "OCR PATH"],
    "confidentiality": ["CONFIDENTIALITY", "DESIGNATION", "CONFDESIGNATION", "CONFIDENTIAL",
                        "PRODUCTION DESIGNATION", "CONF DESIGNATION"],
    "redacted": ["REDACTED", "REDACTION", "HASREDACTIONS", "REDACTIONS"],
    "doc_type": ["DOCTYPE", "RECORDTYPE", "DOC TYPE", "TYPE"],
}
_ALIAS_LOOKUP = {}
for canon, alts in FIELD_ALIASES.items():
    for a in alts:
        _ALIAS_LOOKUP[re.sub(r"[^A-Z0-9]", "", a.upper())] = canon

# Concordance delimiters
CONC_FIELD, CONC_QUOTE, CONC_NEWLINE = "\x14", "\xfe", "\xae"

BATES_RE = re.compile(r"\b([A-Z][A-Z0-9]{0,14}[\s._-]?)(\d{3,10})\b")
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
DATE_FORMATS = ["%m/%d/%Y %H:%M:%S", "%m/%d/%Y %H:%M", "%m/%d/%Y", "%Y-%m-%d %H:%M:%S",
                "%Y-%m-%d %H:%M", "%Y-%m-%d", "%Y%m%d", "%m-%d-%Y", "%d-%b-%Y",
                "%m/%d/%y", "%Y/%m/%d", "%b %d, %Y", "%d/%m/%Y"]


def log(msg):
    print(f"  {msg}", file=sys.stderr)


def parse_date(s):
    if not s or not str(s).strip():
        return None
    s = str(s).strip()
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            continue
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", s)
    if m:
        try:
            return datetime(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            pass
    return None


def normalize_header(h):
    key = re.sub(r"[^A-Z0-9]", "", (h or "").upper())
    return _ALIAS_LOOKUP.get(key)


def split_bates(b):
    """'DEF-0004412' -> ('DEF-', 4412, 7). Returns (None, None, None) on failure."""
    if not b:
        return None, None, None
    b = str(b).strip()
    m = re.match(r"^(.*?)(\d+)$", b)
    if not m:
        return None, None, None
    prefix, digits = m.group(1), m.group(2)
    try:
        return prefix, int(digits), len(digits)
    except ValueError:
        return None, None, None


def fmt_bates(prefix, num, pad):
    return f"{prefix}{str(num).zfill(pad)}"


# ---------------------------------------------------------------- load file mode

def sniff_delimiters(raw):
    if CONC_FIELD in raw:
        return CONC_FIELD, (CONC_QUOTE if CONC_QUOTE in raw else None)
    first = raw.split("\n", 1)[0]
    if first.count("\t") > first.count(","):
        return "\t", '"'
    return ",", '"'


def parse_dat(path):
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        raw = f.read()
    field_d, quote_d = sniff_delimiters(raw)
    log(f"delimiter: {'ASCII-20 (Concordance)' if field_d == CONC_FIELD else repr(field_d)}")

    raw = raw.replace(CONC_NEWLINE, "\n")
    lines = [ln for ln in raw.split("\n") if ln.strip()]
    if not lines:
        return [], []

    def split_line(ln):
        parts = ln.split(field_d)
        out = []
        for p in parts:
            p = p.strip()
            if quote_d and len(p) >= 2 and p.startswith(quote_d) and p.endswith(quote_d):
                p = p[1:-1]
            elif quote_d == '"' and len(p) >= 2 and p[0] == '"' and p[-1] == '"':
                p = p[1:-1]
            out.append(p.strip())
        return out

    if field_d == "," and quote_d == '"':
        rdr = csv.reader(lines)
        rows = list(rdr)
        headers_raw = rows[0]
        data_rows = rows[1:]
    else:
        headers_raw = split_line(lines[0])
        data_rows = [split_line(ln) for ln in lines[1:]]

    mapping, unmapped = {}, []
    for i, h in enumerate(headers_raw):
        canon = normalize_header(h)
        if canon and canon not in mapping.values():
            mapping[i] = canon
        else:
            unmapped.append((i, h))

    docs = []
    for r in data_rows:
        d, extra = {}, {}
        for i, val in enumerate(r):
            if i in mapping:
                d[mapping[i]] = val
            elif i < len(headers_raw) and headers_raw[i].strip():
                extra[headers_raw[i].strip()] = val
        if extra:
            d["extra"] = extra
        if d.get("beg_bates"):
            docs.append(d)
    log(f"parsed {len(docs)} rows; mapped {len(mapping)} fields; "
        f"{len(unmapped)} unmapped (preserved under 'extra')")
    return docs, [h for _, h in unmapped]


def parse_opt(path):
    """Opticon: Bates,Volume,ImagePath,DocBreak,PageCount,,"""
    breaks, pages = [], 0
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for ln in f:
            parts = ln.strip().split(",")
            if len(parts) < 4 or not parts[0]:
                continue
            pages += 1
            if parts[3].strip().upper() == "Y":
                breaks.append(parts[0].strip())
    return breaks, pages


def find_loadfiles(root):
    found = {"dat": [], "opt": [], "lfp": [], "dii": [], "csv": []}
    for dirpath, _, files in os.walk(root):
        for fn in files:
            ext = fn.rsplit(".", 1)[-1].lower() if "." in fn else ""
            if ext in found:
                found[ext].append(os.path.join(dirpath, fn))
    return found


# ---------------------------------------------------------------- pdf stack mode

def extract_pdf_pages(pdf_path, ocr_mode="auto", max_pages=None):
    import pdfplumber
    pages, ocr_used = [], False
    with pdfplumber.open(pdf_path) as pdf:
        total = len(pdf.pages)
        limit = min(total, max_pages) if max_pages else total
        log(f"PDF: {total} pages (processing {limit})")
        for i in range(limit):
            page = pdf.pages[i]
            txt = page.extract_text() or ""
            if len(txt.strip()) < 20 and ocr_mode in ("auto", "force"):
                try:
                    import pytesseract
                    im = page.to_image(resolution=200).original
                    txt = pytesseract.image_to_string(im) or ""
                    ocr_used = True
                except Exception as e:
                    log(f"  OCR failed p{i+1}: {e}")
            pages.append({"page_no": i + 1, "text": txt})
            if (i + 1) % 50 == 0:
                log(f"  ...{i+1}/{limit}")
    return pages, ocr_used, total


def detect_bates_pattern(pages):
    """Find the dominant Bates prefix by sampling stamps across the corpus."""
    cand = Counter()
    for p in pages:
        tail = p["text"][-350:] if len(p["text"]) > 350 else p["text"]
        head = p["text"][:200]
        for zone in (tail, head):
            for m in BATES_RE.finditer(zone.upper()):
                prefix, digits = m.group(1), m.group(2)
                if len(digits) >= 4:
                    cand[(prefix, len(digits))] += 1
    if not cand:
        return None, None
    (prefix, pad), hits = cand.most_common(1)[0]
    log(f"Bates pattern: prefix={prefix!r} pad={pad} ({hits} hits)")
    return prefix, pad


def bates_on_page(text, prefix, pad):
    if not prefix:
        return None
    esc = re.escape(prefix.strip())
    pat = re.compile(rf"\b{esc}[\s._-]?(\d{{{pad}}})\b", re.I)
    tail = text[-350:] if len(text) > 350 else text
    for zone in (tail, text):
        m = pat.search(zone.upper())
        if m:
            return f"{prefix}{m.group(1)}"
    return None


PAGE1_MARKERS = [
    # An email header block is the strongest single marker.
    re.compile(r"^\s*from\s*:", re.I | re.M),
    re.compile(r"^\s*to\s*:", re.I | re.M),
    re.compile(r"^\s*subject\s*:", re.I | re.M),
    re.compile(r"^\s*(sent|date)\s*:", re.I | re.M),
    # Explicit pagination.
    re.compile(r"page\s+1\s+(of|/)\s+\d+", re.I),
    # Form / report / correspondence titles. Deliberately broad — a false split is cheap
    # (two adjacent ranges), a missed split is expensive (one exhibit citing four documents).
    re.compile(r"^\s*(memorandum|memo|invoice|purchase order|work order|statement|report|"
               r"agreement|contract|letter|notice|policy|certificate|affidavit|declaration|"
               r"summary|minutes|agenda|log|checklist|form|receipt|estimate|quote|"
               r"bill of lading|manifest|inspection|incident|claim|application)\b",
               re.I | re.M),
]

# A centered/left ALL-CAPS title line near the top of a page — the near-universal shape of a
# form, report, or letterhead first page.
CAPS_TITLE = re.compile(r"^[ \t]*[A-Z][A-Z0-9 ,.\-/&'()]{7,}$", re.M)
# The previous page ending in a signature block implies the next page starts something new.
SIG_TAIL = re.compile(r"(sincerely|regards|signature|signed|/s/|thank you)\b[\s\S]{0,80}$", re.I)
# Explicit continuation. Overrides every soft split — a report whose page 2 repeats the title
# in caps looks exactly like a new document, and isn't. Only a Bates jump beats this.
CONTINUATION = [
    re.compile(r"\(\s*cont(inued)?\.?\s*\)", re.I),
    re.compile(r"\bcont(inued|'d|\.)\b", re.I),
    re.compile(r"page\s+(?!1\b)\d+\s+(of|/)\s+\d+", re.I),
]


def infer_boundaries(pages, prefix, pad, mode="auto"):
    """Return per-page document assignment.

    mode="page"   every page is its own document. Safest for citation — a Bates-stamped page
                  is always correctly cited by its own number. Grouping is a convenience.
    mode="bates"  split only on Bates discontinuity. Correct when the producer numbered by
                  document, useless on a continuously numbered stack.
    mode="auto"   Bates jumps (hard) + structural markers (soft). Marks its own confidence.

    A missed split is far worse than a spurious one: it produces an exhibit whose Bates range
    spans four unrelated documents. So auto errs toward splitting and reports the rate.
    """
    doc_idx, cur, prev_num = [], 0, None
    for i, p in enumerate(pages):
        b = bates_on_page(p["text"], prefix, pad)
        _, num, _ = split_bates(b) if b else (None, None, None)
        new_doc, confidence = False, "continuation"

        if i == 0:
            new_doc, confidence = True, "first"
        elif mode == "page":
            new_doc, confidence = True, "page_mode"
        elif num is not None and prev_num is not None and num != prev_num + 1:
            new_doc, confidence = True, "bates_jump"      # hard signal, any mode
        elif mode == "auto":
            head = p["text"][:600]
            if any(r.search(head) for r in CONTINUATION):
                confidence = "continuation_marker"   # explicit "(cont.)" / "page 3 of 7"
            else:
                hits = sum(1 for r in PAGE1_MARKERS if r.search(head))
                top = "\n".join(p["text"].split("\n")[:6])
                caps = bool(CAPS_TITLE.search(top))
                prev_sig = bool(SIG_TAIL.search(pages[i - 1]["text"][-200:]))
                # An email header block: From: plus any second header field.
                email_hdr = (re.search(r"^\s*from\s*:", head, re.I | re.M) and hits >= 2)
                if email_hdr:
                    new_doc, confidence = True, "email_header"
                elif caps and hits >= 1:
                    new_doc, confidence = True, "caps_title+marker"
                elif caps and prev_sig:
                    new_doc, confidence = True, "caps_title+prev_sig"
                elif hits >= 2:
                    new_doc, confidence = True, "markers"
                elif caps:
                    new_doc, confidence = True, "caps_title_only"   # weakest — flag it

        if new_doc and i > 0:
            cur += 1
        doc_idx.append({"doc": cur, "bates": b, "num": num, "confidence": confidence})
        if num is not None:
            prev_num = num
    return doc_idx


EMAIL_HDR = {
    "author": re.compile(r"^\s*from\s*:\s*(.+)$", re.I | re.M),
    "recipients": re.compile(r"^\s*to\s*:\s*(.+)$", re.I | re.M),
    "cc": re.compile(r"^\s*cc\s*:\s*(.+)$", re.I | re.M),
    "bcc": re.compile(r"^\s*bcc\s*:\s*(.+)$", re.I | re.M),
    "date_sent": re.compile(r"^\s*(?:sent|date)\s*:\s*(.+)$", re.I | re.M),
    "subject": re.compile(r"^\s*subject\s*:\s*(.+)$", re.I | re.M),
}


def build_pdf_docs(pages, doc_idx, prefix, pad, ocr_used):
    groups = defaultdict(list)
    for i, meta in enumerate(doc_idx):
        groups[meta["doc"]].append((pages[i], meta))
    docs = []
    for gi in sorted(groups):
        members = groups[gi]
        texts = [m[0]["text"] for m in members]
        full = "\n".join(texts)
        bates_nums = [m[1]["bates"] for m in members if m[1]["bates"]]
        d = {
            "beg_bates": bates_nums[0] if bates_nums else f"NOBATES-{gi+1:06d}",
            "end_bates": bates_nums[-1] if bates_nums else f"NOBATES-{gi+1:06d}",
            "page_count": str(len(members)),
            "_pages": [m[0]["page_no"] for m in members],
            "_text": full,
            "boundary_confidence": members[0][1]["confidence"],
            "ocr_derived": "true" if ocr_used else "false",
            "file_ext": "pdf",
        }
        head = full[:1500]
        for canon, rx in EMAIL_HDR.items():
            m = rx.search(head)
            if m:
                d[canon] = m.group(1).strip()
        if d.get("author") or d.get("subject"):
            d["doc_type"] = "email"
        docs.append(d)
    return docs


# ---------------------------------------------------------------- audit

def audit_bates(docs):
    seq = []
    for d in docs:
        p, n, pad = split_bates(d.get("beg_bates"))
        pe, ne, _ = split_bates(d.get("end_bates") or d.get("beg_bates"))
        if p is None:
            continue
        seq.append({"prefix": p, "beg": n, "end": ne if ne is not None else n, "pad": pad,
                    "doc": d.get("beg_bates")})
    gaps = []
    by_prefix = defaultdict(list)
    for s in seq:
        by_prefix[s["prefix"]].append(s)
    for prefix, items in by_prefix.items():
        items.sort(key=lambda x: x["beg"])
        for a, b in zip(items, items[1:]):
            expected = a["end"] + 1
            if b["beg"] > expected:
                gaps.append({
                    "after": fmt_bates(prefix, a["end"], a["pad"]),
                    "before": fmt_bates(prefix, b["beg"], b["pad"]),
                    "missing_pages": b["beg"] - expected,
                    "on_priv_log": None,
                    "status": "open",
                })
            elif b["beg"] <= a["end"]:
                gaps.append({
                    "after": fmt_bates(prefix, a["beg"], a["pad"]),
                    "before": fmt_bates(prefix, b["beg"], b["pad"]),
                    "missing_pages": 0,
                    "overlap": True,
                    "on_priv_log": None,
                    "status": "open",
                })
    return gaps, by_prefix


def audit_families(docs):
    known = set()
    for d in docs:
        p, n, pad = split_bates(d.get("beg_bates"))
        pe, ne, _ = split_bates(d.get("end_bates") or d.get("beg_bates"))
        if p is None:
            continue
        for i in range(n, (ne if ne is not None else n) + 1):
            known.add(fmt_bates(p, i, pad))
    breaks = []
    for d in docs:
        ba = (d.get("beg_attach") or "").strip()
        if ba and ba not in known:
            breaks.append({"parent": d.get("beg_bates"), "missing_attach": ba})
    return breaks


def audit_dates(docs, received_date=None):
    created, modified, sent = [], [], []
    for d in docs:
        c = parse_date(d.get("date_created"))
        m = parse_date(d.get("date_modified"))
        s = parse_date(d.get("date_sent"))
        if c:
            created.append(c)
        if m:
            modified.append(m)
        if s:
            sent.append(s)
    out = {"created_count": len(created), "modified_count": len(modified),
           "sent_count": len(sent)}
    if created:
        daycount = Counter(c.date() for c in created)
        top_day, top_n = daycount.most_common(1)[0]
        pct = top_n / len(created)
        out["created_top_day"] = str(top_day)
        out["created_top_day_pct"] = round(pct, 3)
        if pct > 0.5:
            out["M1_created_clustered"] = (
                f"{pct:.0%} of date_created values fall on {top_day} — consistent with "
                f"metadata NOT PRESERVED (dates reflect collection/processing, not authorship)."
            )
    all_dates = sent or created
    if all_dates:
        out["date_range"] = [str(min(all_dates).date()), str(max(all_dates).date())]
    return out


def histograms(docs):
    def norm_ext(d):
        e = (d.get("file_ext") or "").strip().lower().lstrip(".")
        if not e and d.get("filename"):
            fn = d["filename"]
            e = fn.rsplit(".", 1)[-1].lower() if "." in fn else ""
        return e or "unknown"
    cust = Counter((d.get("custodian") or "UNSPECIFIED").strip() for d in docs)
    ext = Counter(norm_ext(d) for d in docs)
    conf = Counter((d.get("confidentiality") or "none").strip() or "none" for d in docs)
    months = Counter()
    for d in docs:
        dt = parse_date(d.get("date_sent")) or parse_date(d.get("date_created"))
        if dt:
            months[dt.strftime("%Y-%m")] += 1
    return {"custodian": dict(cust.most_common()), "file_ext": dict(ext.most_common()),
            "confidentiality": dict(conf.most_common()), "by_month": dict(sorted(months.items()))}


def custodian_coverage(docs, windows):
    """Volume-cliff detection: a custodian with a hole in the only week that matters."""
    per = defaultdict(list)
    for d in docs:
        dt = parse_date(d.get("date_sent")) or parse_date(d.get("date_created"))
        if dt:
            per[(d.get("custodian") or "UNSPECIFIED").strip()].append(dt)
    findings = []
    for cust, dates in per.items():
        if len(dates) < 10:
            continue
        for w in windows or []:
            try:
                ws = datetime.strptime(w["start"], "%Y-%m-%d")
                we = datetime.strptime(w["end"], "%Y-%m-%d")
            except (KeyError, ValueError):
                continue
            span_days = max((we - ws).days, 1)
            inside = sum(1 for d in dates if ws <= d <= we)
            lo, hi = min(dates), max(dates)
            total_days = max((hi - lo).days, 1)
            expected = len(dates) * (span_days / total_days)
            if expected >= 2 and inside < expected * 0.25:
                findings.append({
                    "custodian": cust, "window": w.get("label", f"{w['start']}..{w['end']}"),
                    "start": w["start"], "end": w["end"],
                    "docs_in_window": inside, "expected_approx": round(expected, 1),
                    "note": "VOLUME CLIFF — far below this custodian's own baseline. "
                            "Collection gap or withholding.",
                })
    return findings


def entity_roster(docs, known_names=None):
    known = {k.strip().lower() for k in (known_names or []) if k.strip()}
    ent = defaultdict(lambda: {"count": 0, "docs": [], "first": None, "last": None,
                               "fields": set()})
    for d in docs:
        dt = parse_date(d.get("date_sent")) or parse_date(d.get("date_created"))
        for field in ("author", "recipients", "cc", "bcc"):
            val = d.get(field) or ""
            for piece in re.split(r"[;,]|\band\b", val):
                piece = piece.strip().strip('"<>')
                if not piece or len(piece) < 3:
                    continue
                e = ent[piece.lower()]
                e["count"] += 1
                e["fields"].add(field)
                if len(e["docs"]) < 8:
                    e["docs"].append(d.get("beg_bates"))
                if dt:
                    e["first"] = min(e["first"], dt) if e["first"] else dt
                    e["last"] = max(e["last"], dt) if e["last"] else dt
        for m in EMAIL_RE.finditer(d.get("_text", "")[:4000]):
            piece = m.group(0).lower()
            e = ent[piece]
            e["count"] += 1
            e["fields"].add("text")
            if len(e["docs"]) < 8:
                e["docs"].append(d.get("beg_bates"))
    rows = []
    for name, e in ent.items():
        rows.append({
            "entity": name, "count": e["count"],
            "fields": "|".join(sorted(e["fields"])),
            "first_seen": str(e["first"].date()) if e["first"] else "",
            "last_seen": str(e["last"].date()) if e["last"] else "",
            "sample_bates": "|".join(x for x in e["docs"] if x),
            "known": "yes" if any(k in name for k in known) else "NO — LEAD",
        })
    rows.sort(key=lambda r: -r["count"])
    return rows


# ---------------------------------------------------------------- index merge

def load_index(path):
    if path and os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return None


def blank_index(slug):
    return {
        "schema_version": "1.0",
        "matter": {"slug": slug, "caption": "", "court": "", "cause_no": "", "client": "",
                   "role": "plaintiff", "incident_date": "", "key_windows": []},
        "theory": {"claims": [], "defenses": []},
        "productions": [], "custodians": [], "issues": [], "deficiencies": [],
        "counters": {}, "funnel": [], "review_log": [],
        "last_updated": None,
    }


def merge_production(index, prod):
    existing = next((p for p in index["productions"] if p["prod_id"] == prod["prod_id"]), None)
    if existing:
        existing.update(prod)
        log(f"merged (updated) production {prod['prod_id']}")
    else:
        index["productions"].append(prod)
        log(f"merged (new) production {prod['prod_id']}")
    return index


def next_def_id(index):
    n = 0
    for d in index.get("deficiencies", []):
        m = re.match(r"D-(\d+)", d.get("id", ""))
        if m:
            n = max(n, int(m.group(1)))
    return n + 1


# ---------------------------------------------------------------- receipt memo

def write_receipt(prod, hist, dates, cliffs, out_path, args, unmapped, doc_count):
    audit = prod["audit"]
    L = []
    A = L.append
    A(f"# Production Receipt & Completeness Assessment — {prod['prod_id']}")
    A("")
    A("```")
    A("ATTORNEY WORK PRODUCT — PRIVILEGED AND CONFIDENTIAL")
    A("Prepared at the direction of counsel in anticipation of litigation.")
    A("AI-ASSISTED DRAFT. Findings are leads requiring attorney verification against the source documents.")
    A(f"Prepared: {datetime.now().strftime('%Y-%m-%d')}")
    A("```")
    A("")
    A("## What arrived")
    A("| | |")
    A("|---|---|")
    A(f"| Producing party | {prod.get('producing_party') or '—'} |")
    A(f"| Volume | {prod.get('volume') or '—'} |")
    A(f"| Bates range | {prod.get('bates_start') or '—'} – {prod.get('bates_end') or '—'} |")
    A(f"| Received | {prod.get('received_date') or '—'} |")
    A(f"| Format | {prod.get('format')} |")
    A(f"| Documents | {doc_count:,} |")
    A(f"| Pages | {prod.get('page_count') or '—'} |")
    if prod.get("ocr_derived"):
        A("| OCR | **YES — every quote from this volume must be verified against the image** |")
    A("")
    if hist["confidentiality"]:
        A("**Designations:** " + " · ".join(f"{k} {v}" for k, v in hist["confidentiality"].items()))
        A("")

    A("## Completeness findings")
    A("")
    rows = []
    for g in audit.get("bates_gaps", []):
        if g.get("overlap"):
            rows.append(("Bates overlap", f"{g['after']} / {g['before']} overlap",
                         "Numbering error or duplicate production — ask.", "Clarify"))
        else:
            rows.append(("Bates gap",
                         f"{g['after']} → {g['before']} ({g['missing_pages']} pages absent)",
                         "Unexplained withholding until proven otherwise. **Check the privilege log for a corresponding entry.**",
                         "Produce or log"))
    for fb in audit.get("family_breaks", []):
        rows.append(("Family break", f"Parent {fb['parent']}; attachment {fb['missing_attach']} not produced",
                     "Missing attachment — often hotter than the parent.", "Produce attachment"))
    if dates.get("M1_created_clustered"):
        rows.append(("Metadata", dates["M1_created_clustered"],
                     "Per EDRM: may result in failure to produce relevant data, calls the entire "
                     "collection/processing/review into question, and may support spoliation allegations.",
                     "Confirm methodology; re-collect with metadata intact"))
    for c in cliffs:
        rows.append(("Coverage cliff",
                     f"Custodian **{c['custodian']}**: {c['docs_in_window']} docs in {c['window']} "
                     f"({c['start']}–{c['end']}); ~{c['expected_approx']} expected from their own baseline",
                     "Collection gap or withholding at the window that matters.",
                     "Confirm collection scope; explain"))
    missing_fields = audit.get("metadata_fields_missing", [])
    if missing_fields:
        rows.append(("Metadata fields", "Absent: " + ", ".join(missing_fields),
                     "Limits searching, sorting, family reconstruction, and date analysis.",
                     "Produce full field set per ESI protocol"))
    if rows:
        A("| # | Finding | Detail | Significance | Ask |")
        A("|---|---|---|---|---|")
        for i, (kind, detail, sig, ask) in enumerate(rows, 1):
            A(f"| D-{i:02d} | {kind} | {detail} | {sig} | {ask} |")
    else:
        A("No structural deficiencies detected by automated audit. **This is not a completeness "
          "opinion** — it means the mechanical checks passed. Substantive completeness requires "
          "the negative-space pass (see issue-spotting.md).")
    A("")

    A("## Coverage snapshot")
    A("")
    A(f"**Custodians ({len(hist['custodian'])}):** " +
      ", ".join(f"{k} ({v})" for k, v in list(hist["custodian"].items())[:15]))
    if dates.get("date_range"):
        A("")
        A(f"**Date range:** {dates['date_range'][0]} → {dates['date_range'][1]}  "
          f"— *compare against the date range the RFPs demanded.*")
    A("")
    A("**File types:** " + ", ".join(f"{k} {v}" for k, v in list(hist["file_ext"].items())[:12]))
    A("")
    if hist["by_month"]:
        A("**Volume by month:**")
        A("")
        A("| Month | Docs | |")
        A("|---|---:|---|")
        mx = max(hist["by_month"].values())
        for m, n in hist["by_month"].items():
            A(f"| {m} | {n} | {'█' * max(1, int(28 * n / mx))} |")
        A("")
        A("*Look for cliffs. A month that collapses is either a quiet month or a hole.*")
    A("")
    if unmapped:
        A("## Unmapped load-file fields")
        A("")
        A("Preserved under `extra` — nothing dropped. Add to `FIELD_ALIASES` if recurring:")
        A("")
        A("`" + "`, `".join(unmapped[:30]) + "`")
        A("")

    A("## Recommended next steps")
    A("")
    A("1. **Deficiency letter today.** Lead with whichever finding unlocks the most — usually "
      "metadata or a missing custodian, not the easiest to win.")
    A("2. Preserve the delivered package and hashes before any transfer link expires.")
    A("3. Proceed to Pass 1–2 on what's here. **Do not wait on the letter.**")
    A("4. Compare against the privilege log; every Bates gap needs a log entry or an explanation.")
    A("")
    A("## Not assessed")
    A("")
    A("- Substantive completeness (requires the negative-space pass)")
    A("- Privilege log adequacy (if not yet served)")
    A("- Whether documents responsive to each RFP are actually present")
    A("")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    return out_path


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description="Pass 0 — ingest, audit, and index a production.")
    ap.add_argument("--input", required=True, help="Production dir, .dat/.csv load file, or PDF")
    ap.add_argument("--mode", default="auto", choices=["auto", "loadfile", "pdf"])
    ap.add_argument("--prod-id", required=True)
    ap.add_argument("--party", default="")
    ap.add_argument("--volume", default="")
    ap.add_argument("--received", default="")
    ap.add_argument("--responds-to", default="", help='e.g. "RFP 1-9, 14"')
    ap.add_argument("--matter-slug", default="matter")
    ap.add_argument("--index", default=None, help="master-index.json (created if absent)")
    ap.add_argument("--outdir", default=".")
    ap.add_argument("--ocr", default="auto", choices=["auto", "force", "off"])
    ap.add_argument("--max-pages", type=int, default=None)
    ap.add_argument("--boundary", default="auto", choices=["auto", "page", "bates"],
                    help="PDF-stack document boundaries. auto=infer (default); page=every page "
                         "is its own document (SAFEST for citation — a Bates-stamped page is "
                         "always correctly cited by its own number); bates=split only on Bates "
                         "jumps (only correct if the producer numbered by document).")
    ap.add_argument("--known-names", default="", help="Comma-separated known parties/witnesses")
    ap.add_argument("--window", action="append", default=[],
                    help='Key window "label:YYYY-MM-DD:YYYY-MM-DD" (repeatable)')
    args = ap.parse_args()

    outdir = os.path.abspath(args.outdir)
    for sub in ("work", "productions", "hot-docs", "issues", "deficiencies"):
        os.makedirs(os.path.join(outdir, sub), exist_ok=True)
    index_path = args.index or os.path.join(outdir, "master-index.json")

    windows = []
    for w in args.window:
        parts = w.split(":")
        if len(parts) == 3:
            windows.append({"label": parts[0], "start": parts[1], "end": parts[2]})

    mode = args.mode
    if mode == "auto":
        if os.path.isfile(args.input) and args.input.lower().endswith(".pdf"):
            mode = "pdf"
        elif os.path.isfile(args.input) and args.input.lower().endswith((".dat", ".csv", ".txt")):
            mode = "loadfile"
        elif os.path.isdir(args.input):
            lf = find_loadfiles(args.input)
            mode = "loadfile" if (lf["dat"] or lf["dii"]) else "pdf"
        else:
            mode = "loadfile"
    log(f"mode: {mode}")

    docs, unmapped, ocr_used, page_total = [], [], False, 0
    opt_breaks = []

    if mode == "loadfile":
        dat_path = args.input
        if os.path.isdir(args.input):
            lf = find_loadfiles(args.input)
            if not lf["dat"] and not lf["csv"]:
                print("ERROR: no .dat/.csv load file found. Try --mode pdf.", file=sys.stderr)
                sys.exit(2)
            dat_path = (lf["dat"] or lf["csv"])[0]
            if lf["opt"]:
                opt_breaks, page_total = parse_opt(lf["opt"][0])
                log(f"OPT: {len(opt_breaks)} document breaks, {page_total} pages")
        log(f"load file: {dat_path}")
        docs, unmapped = parse_dat(dat_path)
        for d in docs:
            tp = d.get("text_path")
            if tp:
                cand = tp if os.path.isabs(tp) else os.path.join(
                    args.input if os.path.isdir(args.input) else os.path.dirname(args.input),
                    tp.replace("\\", os.sep))
                if os.path.exists(cand):
                    try:
                        with open(cand, "r", encoding="utf-8", errors="replace") as f:
                            d["_text"] = f.read()
                    except OSError:
                        pass

    else:  # pdf
        pdfs = []
        if os.path.isfile(args.input):
            pdfs = [args.input]
        else:
            for dp, _, fs in os.walk(args.input):
                pdfs += [os.path.join(dp, f) for f in sorted(fs) if f.lower().endswith(".pdf")]
        if not pdfs:
            print("ERROR: no PDFs found.", file=sys.stderr)
            sys.exit(2)
        log(f"{len(pdfs)} PDF file(s)")
        all_pages = []
        for p in pdfs:
            pages, ocr, tot = extract_pdf_pages(p, args.ocr, args.max_pages)
            ocr_used = ocr_used or ocr
            page_total += tot
            for pg in pages:
                pg["src"] = os.path.basename(p)
            all_pages += pages
        prefix, pad = detect_bates_pattern(all_pages)
        if not prefix:
            log("WARNING: no Bates stamps detected. Using internal control numbers "
                "(BSL-CTRL-*) — say so in any exhibit reference.")
        idx = infer_boundaries(all_pages, prefix, pad, args.boundary)
        docs = build_pdf_docs(all_pages, idx, prefix, pad, ocr_used)
        if not prefix:
            for i, d in enumerate(docs, 1):
                d["beg_bates"] = f"BSL-CTRL-{i:06d}"
                d["end_bates"] = f"BSL-CTRL-{i:06d}"
        conf = Counter(d.get("boundary_confidence") for d in docs)
        hard = conf.get("bates_jump", 0) + conf.get("first", 0) + conf.get("page_mode", 0)
        soft = len(docs) - hard
        log(f"{len(docs)} documents from {len(all_pages)} pages "
            f"[boundaries: {dict(conf)}]")
        if args.boundary == "auto" and soft:
            log(f"** {soft} of {len(docs)} boundaries are INFERRED, not read from a load file.")
            log("** A wrong boundary = a wrong Bates range on an exhibit. Verify before citing,")
            log("** or re-run with --boundary page to cite page-by-page with certainty.")
        weak = conf.get("caps_title_only", 0)
        if weak:
            log(f"** {weak} boundaries rest on a single weak signal (caps title only) — check these first.")

    if not docs:
        print("ERROR: no documents parsed.", file=sys.stderr)
        sys.exit(2)

    # ---- audit
    log("auditing...")
    gaps, by_prefix = audit_bates(docs)
    breaks = audit_families(docs)
    dates = audit_dates(docs, args.received)
    hist = histograms(docs)
    cliffs = custodian_coverage(docs, windows)
    known = [x for x in args.known_names.split(",") if x.strip()]
    ents = entity_roster(docs, known)

    present = sorted({k for d in docs for k in d if not k.startswith("_") and d[k]})
    core = ["beg_bates", "end_bates", "custodian", "author", "recipients", "date_sent",
            "date_created", "date_modified", "subject", "filename", "file_ext",
            "page_count", "md5", "beg_attach", "cc"]
    missing = [c for c in core if c not in present]

    all_bates = [split_bates(d.get("beg_bates")) for d in docs]
    nums = [(p, n, pd) for p, n, pd in all_bates if n is not None]
    b_start = fmt_bates(*min(nums, key=lambda x: x[1])) if nums else ""
    b_end = fmt_bates(*max(nums, key=lambda x: x[1])) if nums else ""

    prod = {
        "prod_id": args.prod_id,
        "producing_party": args.party,
        "volume": args.volume,
        "received_date": args.received,
        "responds_to": [s.strip() for s in args.responds_to.split(",") if s.strip()],
        "bates_prefix": nums[0][0] if nums else "",
        "bates_start": b_start,
        "bates_end": b_end,
        "doc_count": len(docs),
        "page_count": page_total or sum(int(d.get("page_count") or 0) for d in docs),
        "format": "load_file" if mode == "loadfile" else "pdf_stack",
        "ocr_derived": ocr_used,
        "confidentiality": hist["confidentiality"],
        "audit": {
            "bates_gaps": gaps,
            "family_breaks": breaks,
            "metadata_fields_present": [p for p in present if p in core],
            "metadata_fields_missing": missing,
            "date_anomalies": dates,
            "custodian_cliffs": cliffs,
            "opt_doc_breaks": len(opt_breaks) if opt_breaks else None,
            "dat_vs_opt_mismatch": (bool(opt_breaks) and len(opt_breaks) != len(docs)),
        },
        "status": "intake",
    }

    # ---- write work products
    work = os.path.join(outdir, "work")
    doc_csv = os.path.join(work, "documents.csv")
    cols = ["prod_id", "beg_bates", "end_bates", "beg_attach", "end_attach", "custodian",
            "author", "recipients", "cc", "bcc", "date_sent", "date_created", "date_modified",
            "subject", "filename", "file_ext", "page_count", "md5", "confidentiality",
            "doc_type", "boundary_confidence", "ocr_derived", "text_path", "native_path"]
    existing_rows = []
    if os.path.exists(doc_csv):
        with open(doc_csv, "r", encoding="utf-8") as f:
            existing_rows = [r for r in csv.DictReader(f) if r.get("prod_id") != args.prod_id]
    with open(doc_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in existing_rows:
            w.writerow(r)
        for d in docs:
            row = {k: d.get(k, "") for k in cols}
            row["prod_id"] = args.prod_id
            w.writerow(row)

    txtdir = os.path.join(work, "text", args.prod_id)
    os.makedirs(txtdir, exist_ok=True)
    n_txt = 0
    for d in docs:
        if d.get("_text"):
            safe = re.sub(r"[^A-Za-z0-9_.-]", "_", d["beg_bates"])
            with open(os.path.join(txtdir, safe + ".txt"), "w", encoding="utf-8") as f:
                f.write(d["_text"])
            n_txt += 1
    if n_txt:
        log(f"extracted text for {n_txt} docs → work/text/{args.prod_id}/")

    ent_csv = os.path.join(work, "entities.csv")
    with open(ent_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["entity", "count", "fields", "first_seen",
                                          "last_seen", "sample_bates", "known"])
        w.writeheader()
        w.writerows(ents)

    index = load_index(index_path) or blank_index(args.matter_slug)
    if windows and not index["matter"].get("key_windows"):
        index["matter"]["key_windows"] = windows
    index = merge_production(index, prod)

    dstart = next_def_id(index)
    new_defs = []
    for g in gaps:
        if not g.get("overlap"):
            new_defs.append({"id": f"D-{dstart+len(new_defs):02d}", "prod_id": args.prod_id,
                             "category": "bates_gap",
                             "description": f"{g['after']} → {g['before']}: {g['missing_pages']} pages absent; privilege log correspondence UNVERIFIED",
                             "raised_date": None, "status": "open",
                             "hook": "Fed. R. Civ. P. 34(b)(2)(E) / ESI protocol"})
    for fb in breaks:
        new_defs.append({"id": f"D-{dstart+len(new_defs):02d}", "prod_id": args.prod_id,
                         "category": "family_break",
                         "description": f"Parent {fb['parent']} produced; attachment {fb['missing_attach']} absent",
                         "raised_date": None, "status": "open",
                         "hook": "Family integrity; ESI protocol"})
    if dates.get("M1_created_clustered"):
        new_defs.append({"id": f"D-{dstart+len(new_defs):02d}", "prod_id": args.prod_id,
                         "category": "metadata",
                         "description": dates["M1_created_clustered"],
                         "raised_date": None, "status": "open",
                         "hook": "Fed. R. Civ. P. 34(b)(2)(E)(ii); ESI protocol; EDRM Production Guide"})
    for c in cliffs:
        new_defs.append({"id": f"D-{dstart+len(new_defs):02d}", "prod_id": args.prod_id,
                         "category": "coverage_cliff",
                         "description": f"Custodian {c['custodian']}: {c['docs_in_window']} docs in {c['window']} vs ~{c['expected_approx']} expected",
                         "raised_date": None, "status": "open",
                         "hook": "Collection scope; Fed. R. Civ. P. 26(g)"})
    existing_ids = {d["id"] for d in index.get("deficiencies", [])}
    index.setdefault("deficiencies", []).extend(
        [d for d in new_defs if d["id"] not in existing_ids])

    cust_index = {c["name"]: c for c in index.get("custodians", [])}
    for name, n in hist["custodian"].items():
        c = cust_index.get(name) or {"name": name, "role": "", "decisionmaker": False,
                                     "productions": [], "doc_count": 0, "coverage_gaps": []}
        if args.prod_id not in c["productions"]:
            c["productions"].append(args.prod_id)
            c["doc_count"] = c.get("doc_count", 0) + n
        cust_index[name] = c
    for c in cliffs:
        tgt = cust_index.get(c["custodian"])
        if tgt is not None:
            tgt.setdefault("coverage_gaps", []).append(
                {"start": c["start"], "end": c["end"], "note": c["note"]})
    index["custodians"] = list(cust_index.values())

    index.setdefault("funnel", [])
    index["funnel"] = [f for f in index["funnel"] if f.get("prod_id") != args.prod_id]
    index["funnel"].append({"prod_id": args.prod_id, "indexed": len(docs),
                            "after_cull": None, "queued": None, "reviewed": 0, "hot": 0})
    index["counters"] = {
        "docs_indexed": sum(p.get("doc_count", 0) for p in index["productions"]),
        "productions": len(index["productions"]),
        "hot_docs": index.get("counters", {}).get("hot_docs", 0),
        "open_deficiencies": sum(1 for d in index.get("deficiencies", []) if d.get("status") == "open"),
        "open_issues": sum(1 for i in index.get("issues", []) if i.get("status") == "OPEN"),
    }
    index["last_updated"] = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
    with open(index_path, "w", encoding="utf-8") as f:
        json.dump(index, f, indent=2)

    receipt = os.path.join(outdir, "productions", f"{args.prod_id}-receipt.md")
    write_receipt(prod, hist, dates, cliffs, receipt, args, unmapped, len(docs))

    print()
    print("=" * 68)
    print(f"INTAKE COMPLETE — {args.prod_id}")
    print("=" * 68)
    print(f"  documents           {len(docs):,}")
    print(f"  pages               {prod['page_count']:,}")
    print(f"  Bates               {b_start} – {b_end}")
    print(f"  custodians          {len(hist['custodian'])}")
    print(f"  OCR-derived         {'YES — verify quotes vs. image' if ocr_used else 'no'}")
    print()
    print(f"  ** Bates gaps       {len([g for g in gaps if not g.get('overlap')])}")
    print(f"  ** family breaks    {len(breaks)}")
    print(f"  ** coverage cliffs  {len(cliffs)}")
    print(f"  ** missing fields   {len(missing)}  {missing if missing else ''}")
    if dates.get("M1_created_clustered"):
        print(f"  ** METADATA         {dates['M1_created_clustered']}")
    new_leads = sum(1 for e in ents if e['known'].startswith('NO'))
    print(f"  ** entity leads     {new_leads} names not on the known list")
    print()
    print(f"  receipt memo        {receipt}")
    print(f"  master index        {index_path}")
    print(f"  documents.csv       {doc_csv}")
    print(f"  entities.csv        {ent_csv}")
    print()
    print("  Next: scan_hot_terms.py → Pass 2")
    print("  Findings are LEADS. Attorney verification required.")


if __name__ == "__main__":
    main()
