#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["pyyaml", "pdfplumber", "pdf2image"]
# ///
"""
intake_collection.py — Stage 2. Ingest a client collection, normalize it, dedupe it,
thread the messages, and scaffold the coding workbook.

Handles the sources an individual plaintiff actually has:
  * PDFs (text extraction; OCR fallback via tesseract when a page has no text layer)
  * Images (.jpg/.jpeg/.png/.gif/.tif/.tiff/.heic) — EXIF capture dates preserved
  * Email: .eml files and .mbox exports (Gmail Takeout)
  * Texts: iMazing-style CSV exports, SMS Backup & Restore XML, WhatsApp chat .txt
  * Social: Facebook/Instagram "Download Your Information" message JSON
  * Office: .docx (text extraction), .txt/.md
  * Everything else is inventoried as a native (audio/video/etc.) with no text layer

Emits (under --matter-dir):
  work/collection.csv        one row per logical document — the spine of the review
  work/coding.csv            the coding workbook. APPEND-ONLY: existing rows and any
                             attorney coding in them are never touched or regenerated.
  work/threads/<id>.txt      rendered text for message threads and extracted bodies
  collection/inventory-report.md
  collection/provenance-log.csv   skeleton rows to complete per the collection playbook
  production-index.json      created or merged (never overwritten)

Example:
  python3 intake_collection.py --input ./from-client --batch-id COLL-01 \
      --matter-dir ./example-production --config ./example-production/matter-config.yaml

Screen results and codings are attorney work; this script only inventories.
"""

import argparse
import csv
import email
import email.policy
import hashlib
import json
import mailbox
import os
import re
import subprocess
import sys
import tempfile
import zipfile
from collections import Counter, defaultdict
from datetime import datetime, timezone

try:
    import yaml
except ImportError:
    yaml = None

CODING_COLUMNS = [
    "doc_id", "batch_id", "source_id", "doc_type", "date", "date_source",
    "participants", "title", "family_id", "family_role", "hash",
    "text_path", "native_path", "pages_est", "msg_count", "duplicate_of",
    # screen columns (filled by priv_screen.py)
    "priv_hit", "priv_hit_detail", "sensitive_hit_detail",
    # review columns (filled by humans; NEVER written by scripts after creation)
    "resp_status", "responsive_to", "privilege", "priv_action", "log_exempt",
    "sensitive", "designation", "redact_pii", "interpretation_note",
    "coded_by", "coded_date", "second_look_by", "second_look_date",
    # build columns (filled by build_production.py)
    "produce_status", "bates_beg", "bates_end", "volume", "priv_log_no",
    "notes",
]

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".gif", ".tif", ".tiff", ".bmp", ".heic", ".webp"}
AV_EXTS = {".mp4", ".mov", ".avi", ".m4a", ".mp3", ".wav", ".amr", ".3gp", ".aac", ".ogg"}


def sha256_file(path, cap=None):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(1 << 20)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def sha256_text(text):
    return hashlib.sha256(text.encode("utf-8", "replace")).hexdigest()


def norm_date(dt):
    if isinstance(dt, datetime):
        return dt.strftime("%Y-%m-%d %H:%M")
    return str(dt or "")


# ------------------------------------------------------------------ extractors

def extract_pdf(path, ocr_mode):
    """Return (text, pages, date_guess, ocr_used)."""
    text_parts, pages, ocr_used = [], 0, False
    try:
        import pdfplumber
        with pdfplumber.open(path) as pdf:
            pages = len(pdf.pages)
            for pg in pdf.pages:
                t = pg.extract_text() or ""
                text_parts.append(t)
    except Exception as e:
        return f"[pdf extraction error: {e}]", pages or 1, "", False
    text = "\n".join(text_parts).strip()
    if len(text) < 40 and ocr_mode == "auto" and pages:
        ocr = ocr_pdf(path)
        if ocr and len(ocr) > len(text):
            text, ocr_used = ocr, True
    return text, pages, "", ocr_used


def ocr_pdf(path, max_pages=25):
    try:
        from pdf2image import convert_from_path  # optional
        images = convert_from_path(path, dpi=200, last_page=max_pages)
    except Exception:
        images = None
    texts = []
    try:
        if images is None:
            # fall back to pdftoppm CLI if available
            with tempfile.TemporaryDirectory() as td:
                r = subprocess.run(["pdftoppm", "-png", "-r", "150", "-l", str(max_pages),
                                    path, os.path.join(td, "p")],
                                   capture_output=True, timeout=300)
                if r.returncode != 0:
                    return ""
                for fn in sorted(os.listdir(td)):
                    out = subprocess.run(["tesseract", os.path.join(td, fn), "stdout"],
                                         capture_output=True, timeout=120)
                    texts.append(out.stdout.decode("utf-8", "replace"))
        else:
            for im in images:
                with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tf:
                    im.save(tf.name)
                    out = subprocess.run(["tesseract", tf.name, "stdout"],
                                         capture_output=True, timeout=120)
                    texts.append(out.stdout.decode("utf-8", "replace"))
                os.unlink(tf.name)
    except Exception:
        return ""
    return "\n".join(texts).strip()


def extract_image_date(path):
    try:
        from PIL import Image
        from PIL.ExifTags import TAGS
        with Image.open(path) as im:
            exif = im.getexif()
            if not exif:
                return "", "no-exif"
            tagged = {TAGS.get(k, k): v for k, v in exif.items()}
            for key in ("DateTimeOriginal", "DateTime", "DateTimeDigitized"):
                raw = tagged.get(key)
                if raw:
                    try:
                        dt = datetime.strptime(str(raw)[:19], "%Y:%m:%d %H:%M:%S")
                        return dt.strftime("%Y-%m-%d %H:%M"), "exif"
                    except ValueError:
                        continue
    except Exception:
        pass
    return "", "no-exif"


def extract_eml(path):
    with open(path, "rb") as f:
        msg = email.message_from_binary_file(f, policy=email.policy.default)
    return parse_email_message(msg)


def parse_email_message(msg):
    def clean(v):
        return re.sub(r"\s+", " ", str(v or "")).strip()
    parts = []
    attach_names = []
    try:
        body = msg.get_body(preferencelist=("plain", "html"))
        if body is not None:
            content = body.get_content()
            if body.get_content_type() == "text/html":
                content = re.sub(r"<[^>]+>", " ", content)
            parts.append(content)
        for part in msg.iter_attachments():
            attach_names.append(part.get_filename() or "unnamed")
    except Exception:
        try:
            parts.append(msg.get_payload(decode=True).decode("utf-8", "replace"))
        except Exception:
            pass
    date = ""
    try:
        d = email.utils.parsedate_to_datetime(msg.get("Date"))
        date = d.strftime("%Y-%m-%d %H:%M")
    except Exception:
        pass
    participants = "; ".join(x for x in [clean(msg.get("From")), clean(msg.get("To")),
                                         clean(msg.get("Cc"))] if x)
    header = (f"From: {clean(msg.get('From'))}\nTo: {clean(msg.get('To'))}\n"
              f"Cc: {clean(msg.get('Cc'))}\nDate: {clean(msg.get('Date'))}\n"
              f"Subject: {clean(msg.get('Subject'))}\n"
              + (f"Attachments: {', '.join(attach_names)}\n" if attach_names else "") + "\n")
    return {
        "text": header + "\n".join(parts).strip(),
        "date": date,
        "participants": participants,
        "title": clean(msg.get("Subject")) or "(no subject)",
        "attachments": attach_names,
    }


def parse_mbox(path):
    out = []
    try:
        mb = mailbox.mbox(path)
    except Exception as e:
        return out, f"mbox open failed: {e}"
    for i, raw in enumerate(mb):
        try:
            msg = email.message_from_bytes(bytes(raw), policy=email.policy.default)
            out.append(parse_email_message(msg))
        except Exception as e:
            out.append({"text": f"[message {i} parse error: {e}]", "date": "",
                        "participants": "", "title": f"(unparseable message {i})",
                        "attachments": []})
    return out, ""


WHATSAPP_RE = re.compile(
    r"^\[?(\d{1,2}/\d{1,2}/\d{2,4}),?\s+(\d{1,2}:\d{2}(?::\d{2})?\s*(?:[AaPp][Mm])?)\]?\s*[-–]?\s*"
    r"([^:]{1,60}):\s(.*)$")


def parse_whatsapp_txt(path):
    msgs = []
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            m = WHATSAPP_RE.match(line.strip("‎‏ \n"))
            if m:
                d, t, sender, body = m.groups()
                msgs.append({"date": parse_slash_date(d, t), "sender": sender.strip(),
                             "body": body})
            elif msgs:
                msgs[-1]["body"] += "\n" + line.rstrip()
    return msgs


def parse_slash_date(d, t):
    for fmt in ("%m/%d/%y %I:%M %p", "%m/%d/%Y %I:%M %p", "%m/%d/%y %H:%M",
                "%m/%d/%Y %H:%M", "%d/%m/%y %H:%M", "%m/%d/%y %I:%M:%S %p",
                "%m/%d/%Y %I:%M:%S %p"):
        try:
            return datetime.strptime(f"{d} {t.upper().replace('  ', ' ')}", fmt)\
                .strftime("%Y-%m-%d %H:%M")
        except ValueError:
            continue
    return f"{d} {t}"


def parse_sms_xml(path):
    """SMS Backup & Restore format: <smses><sms address= date= type= body= .../>"""
    import xml.etree.ElementTree as ET
    threads = defaultdict(list)
    try:
        root = ET.parse(path).getroot()
    except Exception as e:
        return {}, f"xml parse failed: {e}"
    for el in root.iter():
        if el.tag not in ("sms", "mms"):
            continue
        addr = el.get("address", "unknown")
        try:
            dt = datetime.fromtimestamp(int(el.get("date", "0")) / 1000, tz=timezone.utc)
            date = dt.strftime("%Y-%m-%d %H:%M")
        except Exception:
            date = el.get("readable_date", "")
        direction = "sent" if el.get("type") == "2" else "received"
        body = el.get("body") or ""
        if el.tag == "mms":
            texts = [p.get("text") for p in el.iter("part") if p.get("text")]
            body = " ".join(texts) or "[MMS media]"
        contact = el.get("contact_name") or addr
        threads[(addr, contact)].append({"date": date, "sender":
                                         ("Client" if direction == "sent" else contact),
                                         "body": body})
    return threads, ""


def detect_message_csv(path):
    """iMazing-and-friends: any CSV with a date-ish column and a text/body column."""
    with open(path, "r", encoding="utf-8-sig", errors="replace") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            return None
        low = {c.lower().strip(): c for c in reader.fieldnames}
        date_col = next((low[k] for k in low if "date" in k or "time" in k), None)
        text_col = next((low[k] for k in low if k in ("text", "body", "message", "content")
                         or "message" in k), None)
        sender_col = next((low[k] for k in low if "sender" in k or "from" in k
                           or "type" in k), None)
        chat_col = next((low[k] for k in low if "chat" in k or "contact" in k
                         or "name" in k or "number" in k or "phone" in k), None)
        if not (date_col and text_col):
            return None
        threads = defaultdict(list)
        for row in reader:
            chat = (row.get(chat_col) or "unknown").strip() if chat_col else "export"
            sender = (row.get(sender_col) or "").strip() if sender_col else ""
            threads[chat].append({"date": (row.get(date_col) or "").strip(),
                                  "sender": sender or "unknown",
                                  "body": (row.get(text_col) or "").strip()})
        return threads


def parse_dyi_json(path):
    """Facebook/Instagram DYI message_1.json shape."""
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            data = json.load(f)
    except Exception:
        return None
    if not isinstance(data, dict) or "messages" not in data:
        return None
    title = data.get("title") or "DYI thread"
    participants = "; ".join(p.get("name", "") for p in data.get("participants", []))
    msgs = []
    for m in data.get("messages", []):
        try:
            date = datetime.fromtimestamp(m.get("timestamp_ms", 0) / 1000,
                                          tz=timezone.utc).strftime("%Y-%m-%d %H:%M")
        except Exception:
            date = ""
        body = m.get("content") or ""
        for key in ("photos", "videos", "audio_files"):
            if m.get(key):
                body += f" [{key}: {len(m[key])}]"
        msgs.append({"date": date, "sender": m.get("sender_name", "unknown"),
                     "body": body})
    msgs.reverse()  # DYI is newest-first
    return {"title": title, "participants": participants, "messages": msgs}


def extract_docx(path):
    try:
        with zipfile.ZipFile(path) as z:
            xml = z.read("word/document.xml").decode("utf-8", "replace")
        xml = re.sub(r"</w:p>", "\n", xml)
        return re.sub(r"<[^>]+>", "", xml).strip()
    except Exception as e:
        return f"[docx extraction error: {e}]"


def render_thread(msgs, label):
    lines = [f"=== Thread: {label} · {len(msgs)} messages ===", ""]
    for m in msgs:
        lines.append(f"[{m.get('date','')}] {m.get('sender','')}: {m.get('body','')}")
    return "\n".join(lines)


def thread_dates(msgs):
    ds = sorted(d for d in (m.get("date", "")[:10] for m in msgs) if re.match(r"\d{4}-", d))
    if not ds:
        return "", ""
    return ds[0], ds[-1]


# ------------------------------------------------------------------ index I/O

def load_index(matter_dir):
    p = os.path.join(matter_dir, "production-index.json")
    if os.path.exists(p):
        with open(p) as f:
            return json.load(f), False
    return {"schema_version": "1.0", "skill": "defensive-document-review",
            "matter": {}, "request_sets": [], "sources": [], "collections": [],
            "coding_rollup": {}, "volumes": [], "privilege_log": {},
            "clocks": [], "supplementation": [], "snapback_events": [],
            "session_log": [], "next_doc_no": 1}, True


def save_index(matter_dir, idx):
    p = os.path.join(matter_dir, "production-index.json")
    with open(p, "w") as f:
        json.dump(idx, f, indent=2)


# ------------------------------------------------------------------ main

def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", required=True, help="folder of collected client materials")
    ap.add_argument("--matter-dir", required=True,
                    help="the <matter-slug>-production/ folder (created if absent)")
    ap.add_argument("--batch-id", required=True, help="e.g. COLL-01")
    ap.add_argument("--source-id", default="", help="default source id for this batch")
    ap.add_argument("--config", default="", help="matter-config.yaml (for slug/metadata)")
    ap.add_argument("--ocr", choices=["auto", "off"], default="auto")
    args = ap.parse_args()

    md = args.matter_dir
    for sub in ("work", "work/threads", "collection", "privilege", "responses",
                "productions", "qc"):
        os.makedirs(os.path.join(md, sub), exist_ok=True)

    cfg = {}
    if args.config and yaml and os.path.exists(args.config):
        with open(args.config) as f:
            cfg = yaml.safe_load(f) or {}

    idx, fresh = load_index(md)
    if fresh and cfg.get("matter"):
        idx["matter"] = {k: cfg["matter"].get(k) for k in
                         ("slug", "caption", "cause_no", "court", "client", "role")}
        idx["matter"]["forum_rules"] = cfg["matter"].get("forum_rules", "texas")
        b = cfg.get("bates", {})
        idx["matter"]["bates_prefix"] = b.get("prefix", "PROD")
        idx["matter"]["next_bates"] = int(b.get("next", 1))
        idx["matter"]["next_priv_no"] = 1
    next_no = int(idx.get("next_doc_no", 1))

    coll_path = os.path.join(md, "work", "collection.csv")
    existing_hashes = {}
    existing_rows = []
    if os.path.exists(coll_path):
        with open(coll_path, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                existing_rows.append(row)
                if row.get("hash"):
                    existing_hashes.setdefault(row["hash"], row["doc_id"])

    docs, errors = [], []

    def add_doc(doc_type, title, date, date_source, participants, text, native_path,
                pages_est=1, msg_count="", family_id="", family_role="standalone",
                content_hash=None):
        nonlocal next_no
        h = content_hash or (sha256_text(text) if text else "")
        dup_of = existing_hashes.get(h, "")
        if not dup_of:
            for d in docs:
                if d["hash"] == h:
                    dup_of = d["doc_id"]
                    break
        doc_id = f"CL-{next_no:06d}"
        next_no += 1
        text_path = ""
        if text:
            text_path = os.path.join("work", "threads", f"{doc_id}.txt")
            with open(os.path.join(md, text_path), "w", encoding="utf-8") as f:
                f.write(text)
        docs.append({
            "doc_id": doc_id, "batch_id": args.batch_id,
            "source_id": args.source_id, "doc_type": doc_type,
            "date": date, "date_source": date_source,
            "participants": participants, "title": title,
            "family_id": family_id or doc_id, "family_role": family_role,
            "hash": h, "text_path": text_path,
            "native_path": os.path.relpath(native_path, md) if native_path and
                           os.path.isabs(native_path) else (native_path or ""),
            "pages_est": pages_est, "msg_count": msg_count,
            "duplicate_of": dup_of,
        })
        return doc_id

    for root, _dirs, files in os.walk(args.input):
        for fn in sorted(files):
            path = os.path.join(root, fn)
            ext = os.path.splitext(fn)[1].lower()
            rel = os.path.relpath(path, args.input)
            try:
                if ext == ".pdf":
                    text, pages, _d, ocr_used = extract_pdf(path, args.ocr)
                    note = " [OCR]" if ocr_used else ""
                    mtime = datetime.fromtimestamp(os.path.getmtime(path))\
                        .strftime("%Y-%m-%d")
                    add_doc("pdf", fn + note, mtime, "file-mtime", "", text, path,
                            pages_est=pages, content_hash=sha256_file(path))
                elif ext in IMAGE_EXTS:
                    date, dsrc = extract_image_date(path)
                    if not date:
                        date = datetime.fromtimestamp(os.path.getmtime(path))\
                            .strftime("%Y-%m-%d")
                        dsrc = "file-mtime"
                    add_doc("photo", fn, date, dsrc, "", "", path,
                            content_hash=sha256_file(path))
                elif ext == ".eml":
                    m = extract_eml(path)
                    add_doc("email", m["title"], m["date"], "header",
                            m["participants"], m["text"], path,
                            content_hash=sha256_file(path))
                elif ext == ".mbox":
                    msgs, err = parse_mbox(path)
                    if err:
                        errors.append(f"{rel}: {err}")
                    for m in msgs:
                        add_doc("email", m["title"], m["date"], "header",
                                m["participants"], m["text"], path)
                elif ext == ".xml":
                    threads, err = parse_sms_xml(path)
                    if err or not threads:
                        errors.append(f"{rel}: {err or 'no sms/mms elements found'}")
                        add_doc("other", fn, "", "", "", "", path,
                                content_hash=sha256_file(path))
                    for (addr, contact), msgs in sorted(threads.items()):
                        msgs.sort(key=lambda m: m["date"])
                        beg, end = thread_dates(msgs)
                        label = f"Texts with {contact} ({addr})"
                        add_doc("text-thread", f"{label} · {beg}–{end}", beg,
                                "message-dates", f"Client; {contact} ({addr})",
                                render_thread(msgs, label), path,
                                pages_est=max(1, len(msgs) // 40 + 1),
                                msg_count=len(msgs))
                elif ext == ".csv":
                    threads = detect_message_csv(path)
                    if threads is None:
                        with open(path, "r", encoding="utf-8-sig",
                                  errors="replace") as f:
                            text = f.read()
                        add_doc("record", fn, datetime.fromtimestamp(
                            os.path.getmtime(path)).strftime("%Y-%m-%d"),
                            "file-mtime", "", text, path,
                            content_hash=sha256_file(path))
                    else:
                        for chat, msgs in sorted(threads.items()):
                            beg, end = thread_dates(msgs)
                            senders = "; ".join(sorted({m["sender"] for m in msgs
                                                        if m["sender"]})[:8])
                            label = f"Messages: {chat}"
                            add_doc("text-thread", f"{label} · {beg}–{end}",
                                    beg or "", "message-dates", senders,
                                    render_thread(msgs, label), path,
                                    pages_est=max(1, len(msgs) // 40 + 1),
                                    msg_count=len(msgs))
                elif ext == ".txt":
                    msgs = parse_whatsapp_txt(path)
                    if len(msgs) >= 3:
                        beg, end = thread_dates(msgs)
                        senders = "; ".join(sorted({m["sender"] for m in msgs})[:8])
                        label = f"WhatsApp: {os.path.splitext(fn)[0]}"
                        add_doc("text-thread", f"{label} · {beg}–{end}", beg,
                                "message-dates", senders,
                                render_thread(msgs, label), path,
                                pages_est=max(1, len(msgs) // 40 + 1),
                                msg_count=len(msgs), content_hash=sha256_file(path))
                    else:
                        with open(path, "r", encoding="utf-8", errors="replace") as f:
                            text = f.read()
                        add_doc("other", fn, datetime.fromtimestamp(
                            os.path.getmtime(path)).strftime("%Y-%m-%d"),
                            "file-mtime", "", text, path,
                            content_hash=sha256_file(path))
                elif ext == ".json":
                    parsed = parse_dyi_json(path)
                    if parsed:
                        beg, end = thread_dates(parsed["messages"])
                        add_doc("social", f"{parsed['title']} · {beg}–{end}", beg,
                                "message-dates", parsed["participants"],
                                render_thread(parsed["messages"], parsed["title"]),
                                path, pages_est=max(1, len(parsed["messages"]) // 40 + 1),
                                msg_count=len(parsed["messages"]),
                                content_hash=sha256_file(path))
                    else:
                        add_doc("other", fn, "", "", "",
                                open(path, "r", encoding="utf-8",
                                     errors="replace").read()[:200000], path,
                                content_hash=sha256_file(path))
                elif ext == ".docx":
                    add_doc("record", fn, datetime.fromtimestamp(
                        os.path.getmtime(path)).strftime("%Y-%m-%d"), "file-mtime",
                        "", extract_docx(path), path, content_hash=sha256_file(path))
                elif ext in AV_EXTS:
                    add_doc("av", fn, datetime.fromtimestamp(
                        os.path.getmtime(path)).strftime("%Y-%m-%d"), "file-mtime",
                        "", "", path, content_hash=sha256_file(path))
                else:
                    add_doc("other", fn, datetime.fromtimestamp(
                        os.path.getmtime(path)).strftime("%Y-%m-%d"), "file-mtime",
                        "", "", path, content_hash=sha256_file(path))
            except Exception as e:
                errors.append(f"{rel}: {type(e).__name__}: {e}")

    # ---------------- write collection.csv (merge) and coding.csv (append-only)
    coll_cols = ["doc_id", "batch_id", "source_id", "doc_type", "date", "date_source",
                 "participants", "title", "family_id", "family_role", "hash",
                 "text_path", "native_path", "pages_est", "msg_count", "duplicate_of"]
    with open(coll_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=coll_cols, extrasaction="ignore")
        w.writeheader()
        for row in existing_rows:
            w.writerow(row)
        for d in docs:
            w.writerow(d)

    coding_path = os.path.join(md, "work", "coding.csv")
    existing_ids = set()
    if os.path.exists(coding_path):
        with open(coding_path, newline="", encoding="utf-8") as f:
            rdr = csv.DictReader(f)
            existing_cols = rdr.fieldnames or CODING_COLUMNS
            existing_coding = list(rdr)
            existing_ids = {r["doc_id"] for r in existing_coding}
        missing = [c for c in CODING_COLUMNS if c not in existing_cols]
        cols = list(existing_cols) + missing
        with open(coding_path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
            w.writeheader()
            for r in existing_coding:
                w.writerow(r)
            for d in docs:
                if d["doc_id"] not in existing_ids:
                    row = {c: "" for c in cols}
                    row.update({k: d.get(k, "") for k in coll_cols})
                    row["resp_status"] = ("not_responsive"
                                          if d["duplicate_of"] else "")
                    row["notes"] = (f"exact duplicate of {d['duplicate_of']}"
                                    if d["duplicate_of"] else "")
                    w.writerow(row)
    else:
        with open(coding_path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=CODING_COLUMNS, extrasaction="ignore")
            w.writeheader()
            for d in docs:
                row = {c: "" for c in CODING_COLUMNS}
                row.update({k: d.get(k, "") for k in coll_cols})
                if d["duplicate_of"]:
                    row["resp_status"] = "not_responsive"
                    row["notes"] = f"exact duplicate of {d['duplicate_of']}"
                w.writerow(row)

    # ---------------- provenance skeleton
    prov_path = os.path.join(md, "collection", "provenance-log.csv")
    prov_exists = os.path.exists(prov_path)
    with open(prov_path, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if not prov_exists:
            w.writerow(["batch_id", "source_id", "item", "custodian", "method_tool",
                        "collected_by", "collected_date", "original_location",
                        "hash", "notes"])
        w.writerow([args.batch_id, args.source_id, f"{len(docs)} items from "
                    f"{args.input}", "<custodian>", "<method/tool + version>",
                    "<who>", datetime.now().strftime("%Y-%m-%d"),
                    args.input, "(per-doc hashes in collection.csv)",
                    "COMPLETE THESE FIELDS — collection-playbook.md §5"])

    # ---------------- inventory report
    fresh_docs = [d for d in docs if not d["duplicate_of"]]
    dupes = len(docs) - len(fresh_docs)
    by_type = Counter(d["doc_type"] for d in fresh_docs)
    months = Counter(d["date"][:7] for d in fresh_docs if re.match(r"\d{4}-\d{2}", d["date"]))
    undated = sum(1 for d in fresh_docs if not re.match(r"\d{4}", d["date"]))
    lines = [
        f"# Collection Inventory — {args.batch_id}",
        "",
        "ATTORNEY WORK PRODUCT — PRIVILEGED AND CONFIDENTIAL",
        f"Prepared: {datetime.now().strftime('%Y-%m-%d %H:%M')} · Input: `{args.input}`",
        "",
        f"**Items ingested:** {len(docs)} · **unique:** {len(fresh_docs)} · "
        f"**exact duplicates:** {dupes} (pre-coded not_responsive; verify)",
        "",
        "## By type",
        "",
        "| Type | Count |", "|---|---|",
    ]
    lines += [f"| {t} | {c} |" for t, c in by_type.most_common()]
    lines += ["", "## By month (dated items)", ""]
    if months:
        lines += ["| Month | Docs |", "|---|---|"]
        lines += [f"| {m} | {c} |" for m, c in sorted(months.items())]
    lines += ["", f"Undated items: {undated} — date before coding where possible.", ""]
    if errors:
        lines += ["## Intake errors (resolve or document)", ""]
        lines += [f"- {e}" for e in errors]
        lines += [""]
    lines += [
        "## Next steps",
        "",
        "1. Reconcile against the source map — every mapped source collected or explained"
        " (`collection-playbook.md` §6).",
        "2. Complete the provenance rows in `collection/provenance-log.csv`.",
        "3. Run `priv_screen.py` BEFORE any responsiveness coding.",
    ]
    with open(os.path.join(md, "collection", f"inventory-{args.batch_id}.md"), "w",
              encoding="utf-8") as f:
        f.write("\n".join(lines))

    # ---------------- index merge
    idx["next_doc_no"] = next_no
    idx.setdefault("collections", [])
    idx["collections"] = [c for c in idx["collections"]
                          if c.get("batch_id") != args.batch_id]
    idx["collections"].append({
        "batch_id": args.batch_id, "received": datetime.now().strftime("%Y-%m-%d"),
        "items": len(docs), "after_dedupe": len(fresh_docs),
        "doc_ids": (f"{docs[0]['doc_id']}–{docs[-1]['doc_id']}" if docs else ""),
        "inventory": f"collection/inventory-{args.batch_id}.md",
    })
    idx.setdefault("session_log", []).append({
        "date": datetime.now().strftime("%Y-%m-%d"),
        "did": f"Intake {args.batch_id}: {len(docs)} items ({len(fresh_docs)} unique)"})
    save_index(md, idx)

    print(f"[intake] {len(docs)} items → {len(fresh_docs)} unique "
          f"({dupes} duplicates) · {len(errors)} errors")
    print(f"[intake] collection.csv: {len(existing_rows) + len(docs)} total rows")
    print(f"[intake] coding workbook ready: {coding_path}")
    print(f"[intake] inventory: collection/inventory-{args.batch_id}.md")
    if errors:
        print("[intake] ERRORS:\n  " + "\n  ".join(errors), file=sys.stderr)
    print("[intake] NEXT: run priv_screen.py before any responsiveness coding.")


if __name__ == "__main__":
    main()
