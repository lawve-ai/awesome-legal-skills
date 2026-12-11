#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["pyyaml", "reportlab", "pypdf"]
# ///
"""
build_production.py — Stage 7. Validate the coding, assemble the volume, stamp the
Bates numbers, and draft the paperwork.

Reads work/coding.csv (attorney decisions) + work/collection.csv + matter-config.yaml.

Validation (always; assembly refuses to run over errors):
  * no needs_attorney residue; responsive rows mapped to request numbers
  * withhold/redact ⇒ privilege asserted AND second look complete
  * sensitive-flagged ⇒ second look complete
  * redact ⇒ a redacted PDF exists at work/redacted/<doc_id>.pdf
  * family completeness — no produced parent with an undispositioned attachment
Assembly:
  * renders/copies each produced document to PDF (threads and text render;
    images convert; A/V and other natives get a Bates'd placeholder sheet
    noting native production on request)
  * stamps Bates (config prefix/digits/position) and confidentiality legends
  * slip sheets for withheld members of produced families
  * burn-in check on redacted documents (text-layer scan for PII patterns)
  * emits productions/<VOL>/: stamped PDFs, manifest.csv (with hashes),
    qc-report.md (door checklist skeleton + automated results), transmittal.md
  * drafts privilege/privilege-log.csv + .md for non-exempt withheld/redacted docs
    (descriptions left for the attorney — they must prove the elements)
  * writes Bates/volume/status back to coding.csv; merges production-index.json

Examples:
  python3 build_production.py --matter-dir ./m-production --config ./m-production/matter-config.yaml \
      --volume VOL001 --dry-run
  python3 build_production.py --matter-dir ./m-production --config ./m-production/matter-config.yaml \
      --volume VOL001

After assembly, run the leak check before anything ships:
  python3 priv_screen.py --matter-dir ./m-production --config ... --leak-check ./m-production/productions/VOL001
"""

import argparse
import csv
import hashlib
import io
import json
import os
import re
import sys
from collections import defaultdict
from datetime import datetime

try:
    import yaml
except ImportError:
    print("PyYAML required", file=sys.stderr)
    sys.exit(2)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ------------------------------------------------------------------ pdf building

def text_to_pdf_bytes(text, title=""):
    from reportlab.lib.pagesizes import letter
    from reportlab.pdfgen import canvas
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=letter)
    width, height = letter
    margin, lh = 54, 11.5
    max_lines = int((height - 2 * margin) / lh)
    wrapped = []
    for raw in ([title, ""] if title else []) + text.splitlines():
        line = raw.replace("\t", "    ")
        while len(line) > 100:
            cut = line.rfind(" ", 0, 100)
            cut = cut if cut > 40 else 100
            wrapped.append(line[:cut])
            line = line[cut:].lstrip()
        wrapped.append(line)
    i = 0
    while i < len(wrapped) or i == 0:
        c.setFont("Courier", 8.5)
        y = height - margin
        for line in wrapped[i:i + max_lines]:
            c.drawString(margin, y, line[:110])
            y -= lh
        c.showPage()
        i += max_lines
        if i >= len(wrapped):
            break
    c.save()
    return buf.getvalue()


def image_to_pdf_bytes(path):
    from PIL import Image
    with Image.open(path) as im:
        if im.mode in ("RGBA", "P", "LA"):
            im = im.convert("RGB")
        buf = io.BytesIO()
        im.save(buf, format="PDF", resolution=150)
        return buf.getvalue()


def placeholder_pdf_bytes(lines):
    from reportlab.lib.pagesizes import letter
    from reportlab.pdfgen import canvas
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=letter)
    width, height = letter
    y = height / 2 + 40
    c.setFont("Helvetica-Bold", 13)
    c.drawCentredString(width / 2, y, lines[0])
    c.setFont("Helvetica", 10.5)
    for line in lines[1:]:
        y -= 20
        c.drawCentredString(width / 2, y, line)
    c.showPage()
    c.save()
    return buf.getvalue()


def stamp_pdf(src_bytes, out_path, bates_iter, prefix, digits, legend,
              stamp_pos="bottom-right", legend_pos="bottom-left"):
    """Stamp every page; return (bates_beg, bates_end, n_pages)."""
    import pypdf
    from reportlab.pdfgen import canvas
    rd = pypdf.PdfReader(io.BytesIO(src_bytes))
    wr = pypdf.PdfWriter()
    beg = end = None
    for page in rd.pages:
        no = next(bates_iter)
        label = f"{prefix}-{no:0{digits}d}"
        beg = beg or label
        end = label
        w = float(page.mediabox.width)
        h = float(page.mediabox.height)
        buf = io.BytesIO()
        c = canvas.Canvas(buf, pagesize=(w, h))
        c.setFont("Helvetica-Bold", 9)
        bx = w - 18 if "right" in stamp_pos else 18
        by = 14 if "bottom" in stamp_pos else h - 22
        (c.drawRightString if "right" in stamp_pos else c.drawString)(bx, by, label)
        if legend:
            c.setFont("Helvetica-Bold", 8)
            lx = 18 if "left" in legend_pos else w - 18
            ly = 14 if "bottom" in legend_pos else h - 22
            (c.drawString if "left" in legend_pos else c.drawRightString)(lx, ly, legend)
        c.showPage()
        c.save()
        buf.seek(0)
        overlay = pypdf.PdfReader(buf).pages[0]
        page.merge_page(overlay)
        wr.add_page(page)
    with open(out_path, "wb") as f:
        wr.write(f)
    return beg, end, len(rd.pages)


PII_PATTERNS = [
    ("ssn", re.compile(r"\b\d{3}-\d{2}-\d{4}\b")),
    ("acct", re.compile(r"\b(?:acct|account)\s*(?:#|no\.?|number)?\s*[:\-]?\s*\d{6,17}\b", re.I)),
    ("dob", re.compile(r"\b(?:DOB|date of birth)\D{0,4}\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b", re.I)),
]


def burn_in_check(pdf_path, extra_patterns=()):
    """Scan a (redacted) PDF's text layer for PII/redaction-target patterns."""
    import pypdf
    findings = []
    try:
        rd = pypdf.PdfReader(pdf_path)
        for i, pg in enumerate(rd.pages, 1):
            text = pg.extract_text() or ""
            for name, rx in list(PII_PATTERNS) + list(extra_patterns):
                if rx.search(text):
                    findings.append(f"p.{i}: pattern '{name}' present in text layer")
    except Exception as e:
        findings.append(f"read error: {e}")
    return findings


# ------------------------------------------------------------------ main

def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--matter-dir", required=True)
    ap.add_argument("--config", required=True)
    ap.add_argument("--volume", required=True, help="e.g. VOL001")
    ap.add_argument("--dry-run", action="store_true",
                    help="validate + plan only; write nothing")
    args = ap.parse_args()
    md = args.matter_dir

    with open(args.config) as f:
        cfg = yaml.safe_load(f) or {}
    bates_cfg = cfg.get("bates", {})
    prefix = bates_cfg.get("prefix", "PROD")
    digits = int(bates_cfg.get("digits", 6))
    stamp_pos = bates_cfg.get("stamp_position", "bottom-right")
    legend_pos = bates_cfg.get("legend_position", "bottom-left")
    desig_text = cfg.get("designations", {}) or {}

    idx_path = os.path.join(md, "production-index.json")
    idx = {}
    if os.path.exists(idx_path):
        with open(idx_path) as f:
            idx = json.load(f)
    next_bates = int(idx.get("matter", {}).get("next_bates",
                                               bates_cfg.get("next", 1)))
    next_priv = int(idx.get("matter", {}).get("next_priv_no", 1))

    coding_path = os.path.join(md, "work", "coding.csv")
    with open(coding_path, newline="", encoding="utf-8") as f:
        rdr = csv.DictReader(f)
        cols = rdr.fieldnames
        rows = list(rdr)
    by_id = {r["doc_id"]: r for r in rows}

    # ---------------- validation
    errors, warnings = [], []
    fam = defaultdict(list)
    for r in rows:
        fam[r.get("family_id") or r["doc_id"]].append(r)

    candidates, withheld = [], []
    for r in rows:
        did = r["doc_id"]
        rs = (r.get("resp_status") or "").strip()
        pa = (r.get("priv_action") or "").strip()
        if rs == "needs_attorney":
            errors.append(f"{did}: needs_attorney — resolve before production")
            continue
        if rs == "responsive" and not (r.get("responsive_to") or "").strip():
            errors.append(f"{did}: responsive but responsive_to is empty")
        if pa in ("withhold", "redact"):
            if (r.get("privilege") or "none").strip() in ("", "none"):
                errors.append(f"{did}: {pa} without a privilege asserted")
            if not (r.get("second_look_by") or "").strip():
                errors.append(f"{did}: {pa} without second look "
                              f"(qc-and-production.md §1a)")
        if (r.get("sensitive") or "").strip() and pa != "withhold" \
                and not (r.get("second_look_by") or "").strip():
            errors.append(f"{did}: sensitive-flagged without attorney second look "
                          f"(§1b)")
        needs_redaction = pa == "redact" or (r.get("redact_pii") or "").strip()
        if needs_redaction:
            rp = os.path.join(md, "work", "redacted", f"{did}.pdf")
            if not os.path.exists(rp):
                errors.append(f"{did}: redaction coded ({pa or 'PII: ' + r.get('redact_pii', '')}) "
                              f"but work/redacted/{did}.pdf not found — apply redactions first")
        if pa == "withhold":
            withheld.append(r)
        elif rs == "responsive" and (r.get("produce_status") or "pending") in \
                ("", "pending"):
            candidates.append(r)
        if rs == "responsive" and (r.get("duplicate_of") or "").strip():
            warnings.append(f"{did}: duplicate of {r['duplicate_of']} coded "
                            f"responsive — producing both?")

    for fid, members in fam.items():
        stats = {(m.get("resp_status") or "", m.get("priv_action") or "")
                 for m in members}
        producing = any(m in candidates for m in members)
        if producing:
            for m in members:
                if not (m.get("resp_status") or "").strip():
                    errors.append(f"{m['doc_id']}: uncoded member of producing "
                                  f"family {fid} — families travel together "
                                  f"(privilege-review.md §5)")

    print(f"[build] validation: {len(errors)} errors, {len(warnings)} warnings")
    for e in errors:
        print(f"  ERROR  {e}")
    for w in warnings:
        print(f"  warn   {w}")
    plan_produced = len(candidates)
    slip_docs = [r for r in withheld
                 if any(m in candidates for m in fam[r.get('family_id') or
                                                     r['doc_id']] if m is not r)]
    log_docs = [r for r in withheld + [r for r in candidates
                                       if (r.get("priv_action") or "") == "redact"]
                if not (r.get("log_exempt") or "").strip()]
    print(f"[build] plan: {plan_produced} documents to produce, "
          f"{len(withheld)} withheld ({len(log_docs)} for the log, "
          f"{len(withheld) + len([r for r in candidates if r.get('priv_action')=='redact']) - len(log_docs)} exempt), "
          f"{len(slip_docs)} slip sheets, starting at {prefix}-{next_bates:0{digits}d}")
    if errors:
        print("[build] REFUSING to assemble over validation errors.", file=sys.stderr)
        sys.exit(1)
    if args.dry_run:
        print("[build] dry run — nothing written.")
        return

    # ---------------- assembly
    vol_dir = os.path.join(md, "productions", args.volume)
    os.makedirs(vol_dir, exist_ok=True)
    bates_counter = iter(range(next_bates, 10 ** digits))
    manifest = []

    def desig_legend(r):
        d = (r.get("designation") or "").strip().upper()
        if d == "CONFIDENTIAL":
            return desig_text.get("confidential", "CONFIDENTIAL")
        if d == "AEO":
            return desig_text.get("aeo", "CONFIDENTIAL — ATTORNEYS' EYES ONLY")
        return ""

    def sort_key(r):
        req = (r.get("responsive_to") or "zz").split(";")[0]
        m = re.search(r"(\d+)\s*$", req)
        return (req.split(":")[0], int(m.group(1)) if m else 999,
                r.get("date") or "9999")

    candidates.sort(key=sort_key)
    produced_count = 0
    for r in candidates:
        did = r["doc_id"]
        src_bytes, note = None, ""
        redacted = ((r.get("priv_action") or "") == "redact" or
                    (r.get("redact_pii") or "").strip() != "")
        native = r.get("native_path") or ""
        native_abs = os.path.join(md, native) if native and not \
            os.path.isabs(native) else native
        text_abs = os.path.join(md, r.get("text_path")) if r.get("text_path") else ""
        try:
            if redacted:
                with open(os.path.join(md, "work", "redacted", f"{did}.pdf"),
                          "rb") as f:
                    src_bytes = f.read()
                note = "redacted version"
            elif native_abs and native_abs.lower().endswith(".pdf") and \
                    os.path.exists(native_abs):
                with open(native_abs, "rb") as f:
                    src_bytes = f.read()
            elif (r.get("doc_type") == "photo" and native_abs and
                  os.path.exists(native_abs)):
                src_bytes = image_to_pdf_bytes(native_abs)
                note = "image rendered to PDF; native preserved"
            elif text_abs and os.path.exists(text_abs):
                with open(text_abs, "r", encoding="utf-8", errors="replace") as f:
                    src_bytes = text_to_pdf_bytes(
                        f.read(), title=f"{r.get('title','')}")
                note = "rendered from export; export file preserved"
            else:
                src_bytes = placeholder_pdf_bytes([
                    "DOCUMENT PRODUCED IN NATIVE FORMAT",
                    f"Control ID: {did} · {r.get('title', '')[:70]}",
                    "Native file available and will be produced on reasonable "
                    "request in the form maintained.",
                ])
                note = "native placeholder"
        except Exception as e:
            print(f"  ERROR building {did}: {e} — placeholder inserted",
                  file=sys.stderr)
            src_bytes = placeholder_pdf_bytes([
                "PROCESSING EXCEPTION — DOCUMENT TO BE PRODUCED SEPARATELY",
                f"Control ID: {did}", str(e)[:90]])
            note = f"BUILD ERROR: {e}"

        tmp_out = os.path.join(vol_dir, f"__tmp_{did}.pdf")
        beg, end, npages = stamp_pdf(src_bytes, tmp_out, bates_counter, prefix,
                                     digits, desig_legend(r), stamp_pos, legend_pos)
        final = os.path.join(vol_dir, f"{beg}.pdf")
        os.replace(tmp_out, final)
        if redacted:
            findings = burn_in_check(final)
            if findings:
                note += " · BURN-IN FAILURES: " + "; ".join(findings)
                print(f"  BURN-IN WARNING {did}: {'; '.join(findings)}",
                      file=sys.stderr)
        r["produce_status"] = "produced"
        r["bates_beg"], r["bates_end"], r["volume"] = beg, end, args.volume
        manifest.append({"bates_beg": beg, "bates_end": end, "pages": npages,
                         "doc_id": did, "title": (r.get("title") or "")[:120],
                         "doc_type": r.get("doc_type", ""),
                         "date": r.get("date", ""),
                         "designation": (r.get("designation") or ""),
                         "requests": r.get("responsive_to", ""),
                         "redacted": "yes" if redacted else "",
                         "note": note, "sha256": sha256_file(final)})
        produced_count += 1

    # slip sheets for withheld members of produced families
    for r in slip_docs:
        did = r["doc_id"]
        basis = (f"privilege log entry {r.get('priv_log_no') or '[pending]'}"
                 if not (r.get("log_exempt") or "").strip()
                 else f"Tex. R. Civ. P. 193.3(c) exempt privileged material"
                 if r.get("log_exempt") == "193.3(c)"
                 else "the parties' privilege-log protocol")
        src = placeholder_pdf_bytes([
            "DOCUMENT WITHHELD",
            f"A family member of the preceding document has been withheld as "
            f"privileged.",
            f"See {basis}.",
        ])
        tmp_out = os.path.join(vol_dir, f"__tmp_slip_{did}.pdf")
        beg, end, npages = stamp_pdf(src, tmp_out, bates_counter, prefix, digits,
                                     "", stamp_pos, legend_pos)
        os.replace(tmp_out, os.path.join(vol_dir, f"{beg}.pdf"))
        manifest.append({"bates_beg": beg, "bates_end": end, "pages": 1,
                         "doc_id": did, "title": "[slip sheet — withheld]",
                         "doc_type": "slip-sheet", "date": r.get("date", ""),
                         "designation": "", "requests": r.get("responsive_to", ""),
                         "redacted": "", "note": "slip sheet",
                         "sha256": ""})

    # privilege log numbers + drafts
    log_rows = []
    for r in sorted(log_docs, key=lambda r: r.get("date") or "9999"):
        if not (r.get("priv_log_no") or "").strip():
            r["priv_log_no"] = f"PRIV-{next_priv:03d}"
            next_priv += 1
        parts = r.get("participants", "")
        log_rows.append({
            "priv_log_no": r["priv_log_no"], "doc_id": r["doc_id"],
            "date": r.get("date", ""), "author": "",
            "recipients": parts, "cc": "",
            "doc_type": r.get("doc_type", ""),
            "privilege": r.get("privilege", ""),
            "description": "[ATTORNEY: draft description proving the elements — "
                           "privilege-review.md §6]",
            "redacted_bates": r.get("bates_beg", "") if
                              (r.get("priv_action") == "redact") else "",
            "request_refs": r.get("responsive_to", ""),
            "prepared_date": datetime.now().strftime("%Y-%m-%d"),
        })
        if r.get("priv_action") == "withhold":
            r["produce_status"] = "withheld"
    for r in withheld:
        if (r.get("log_exempt") or "").strip():
            r["produce_status"] = "withheld"

    priv_dir = os.path.join(md, "privilege")
    os.makedirs(priv_dir, exist_ok=True)
    log_csv = os.path.join(priv_dir, "privilege-log.csv")
    existing_log = []
    if os.path.exists(log_csv):
        with open(log_csv, newline="", encoding="utf-8") as f:
            existing_log = list(csv.DictReader(f))
    known = {e["priv_log_no"] for e in existing_log}
    log_cols = ["priv_log_no", "doc_id", "date", "author", "recipients", "cc",
                "doc_type", "privilege", "description", "redacted_bates",
                "request_refs", "prepared_date"]
    with open(log_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=log_cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(existing_log)
        w.writerows([lr for lr in log_rows if lr["priv_log_no"] not in known])
    all_log = existing_log + [lr for lr in log_rows if lr["priv_log_no"] not in known]
    with open(os.path.join(priv_dir, "privilege-log.md"), "w", encoding="utf-8") as f:
        f.write("# Privilege Log — DRAFT (internal until served)\n\n"
                "Convention: email threads logged at the most-inclusive message. "
                "* marks counsel/representatives.\n\n"
                "| No. | Date | Author | Recipients (cc) | Type | Privilege | "
                "Description |\n|---|---|---|---|---|---|---|\n")
        for e in all_log:
            f.write(f"| {e['priv_log_no']} | {e['date']} | {e['author']} | "
                    f"{e['recipients']} | {e['doc_type']} | {e['privilege']} | "
                    f"{e['description']} |\n")

    # manifest
    man_path = os.path.join(vol_dir, "manifest.csv")
    with open(man_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(manifest[0].keys()) if manifest else
                           ["bates_beg"], extrasaction="ignore")
        w.writeheader()
        w.writerows(manifest)

    # continuity check
    nums = []
    for m in manifest:
        b = int(m["bates_beg"].rsplit("-", 1)[1])
        e = int(m["bates_end"].rsplit("-", 1)[1])
        nums.extend(range(b, e + 1))
    continuity = (nums == list(range(min(nums), max(nums) + 1))) if nums else True

    last_bates = max(nums) if nums else next_bates - 1
    total_pages = sum(m["pages"] for m in manifest)
    desig_counts = defaultdict(int)
    for m in manifest:
        if m["designation"]:
            desig_counts[m["designation"]] += 1
    burn_fail = [m for m in manifest if "BURN-IN" in (m.get("note") or "")]

    qc_path = os.path.join(vol_dir, "qc-report.md")
    with open(qc_path, "w", encoding="utf-8") as f:
        f.write(f"""# QC Report — {args.volume}

ATTORNEY WORK PRODUCT · Generated {datetime.now().strftime('%Y-%m-%d %H:%M')}

Funnel: {len(rows)} coded → {produced_count} produced (+{len(slip_docs)} slip sheets) ·
{len(withheld)} withheld ({len(all_log)} logged, {len(withheld) - len([r for r in withheld if not (r.get('log_exempt') or '').strip()])} exempt) · Bates {prefix}-{next_bates:0{digits}d}–{prefix}-{last_bates:0{digits}d} · {total_pages} pages

## Door checklist (qc-and-production.md §5) — initial every line

| # | Check | Automated result | Pass | Initials |
|---|---|---|---|---|
| 1 | Validation clean | {len(errors)} errors, {len(warnings)} warnings at build | | |
| 2 | Bates continuity | {"UNBROKEN" if continuity else "**GAP DETECTED — investigate**"} | | |
| 3 | Family completeness | {len(slip_docs)} slip sheets inserted; verify against coding | | |
| 4 | Redactions burned | {"**" + str(len(burn_fail)) + " BURN-IN FAILURES — see manifest notes**" if burn_fail else f"{len([m for m in manifest if m['redacted']])} redacted docs, text-layer scan clean"} | | |
| 5 | Leak check | RUN NOW: priv_screen.py --leak-check {vol_dir} | | |
| 6 | Designations | {dict(desig_counts) or 'none designated'} — spot-check legends | | |
| 7 | Manifest | {len(manifest)} entries, hashes recorded | | |
| 8 | Withholding paperwork | {len(all_log)} log entries drafted — DESCRIPTIONS NEED ATTORNEY | | |
| 9 | Transfer package | human check — open and read the file list before sending | | |
| 10 | Certification review | counsel signs off per 191.3(c)/26(g) | | |
""")

    trans_path = os.path.join(vol_dir, "transmittal.md")
    with open(trans_path, "w", encoding="utf-8") as f:
        f.write(f"""[DRAFT — Bearstone house style per texas-federal-civil-litigation]

Re: {idx.get('matter', {}).get('caption', '<caption>')} — Plaintiff's Production, {args.volume}

Counsel:

Enclosed is Plaintiff's production, {args.volume}:

- Bates range: {prefix}-{next_bates:0{digits}d} – {prefix}-{last_bates:0{digits}d} ({produced_count} documents, {total_pages} pages)
- Organization: organized and labeled to correspond to the requests — see enclosed index
- Form: text-searchable PDF; message threads rendered from preserved exports; natives
  preserved and available on reasonable request
- Designations under the Protective Order: {dict(desig_counts) or 'none'}
{"- A Withholding Statement under Tex. R. Civ. P. 193.3(a) accompanies the responses" if (idx.get('matter', {}).get('forum_rules', 'texas') == 'texas') else "- Privileged materials withheld per Fed. R. Civ. P. 26(b)(5)(A) and the parties' protocol"}

Please confirm receipt.
""")

    # write coding.csv back
    with open(coding_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    # index merge
    idx.setdefault("matter", {})["next_bates"] = last_bates + 1
    idx["matter"]["next_priv_no"] = next_priv
    idx.setdefault("volumes", [])
    idx["volumes"] = [v for v in idx["volumes"] if v.get("vol_id") != args.volume]
    idx["volumes"].append({
        "vol_id": args.volume, "produced": datetime.now().strftime("%Y-%m-%d"),
        "bates": f"{prefix}-{next_bates:0{digits}d}-{prefix}-{last_bates:0{digits}d}",
        "docs": produced_count, "pages": total_pages,
        "designations": dict(desig_counts),
        "manifest": f"productions/{args.volume}/manifest.csv", "qc_passed": False,
    })
    rollup = defaultdict(int)
    for r in rows:
        rollup["total"] += 1
        rs = (r.get("resp_status") or "").strip()
        if rs:
            rollup[rs if rs in ("responsive", "not_responsive", "needs_attorney")
                   else "other"] += 1
        if (r.get("priv_action") or "") == "withhold":
            rollup["privileged_withheld"] += 1
            if (r.get("log_exempt") or "").strip():
                rollup["log_exempt"] += 1
        if (r.get("priv_action") or "") == "redact":
            rollup["redacted"] += 1
        if (r.get("sensitive") or "").strip():
            rollup["sensitive_flagged"] += 1
    idx["coding_rollup"] = dict(rollup)
    idx.setdefault("session_log", []).append({
        "date": datetime.now().strftime("%Y-%m-%d"),
        "did": f"Assembled {args.volume}: {produced_count} docs, "
               f"{prefix}-{next_bates:0{digits}d}–{prefix}-{last_bates:0{digits}d}"})
    with open(idx_path, "w") as f:
        json.dump(idx, f, indent=2)

    print(f"[build] {args.volume}: {produced_count} documents + {len(slip_docs)} "
          f"slip sheets · {prefix}-{next_bates:0{digits}d}–"
          f"{prefix}-{last_bates:0{digits}d} · {total_pages} pages")
    print(f"[build] privilege log: {len(all_log)} entries "
          f"(descriptions need attorney) · qc-report.md + transmittal.md drafted")
    if burn_fail:
        print(f"[build] *** {len(burn_fail)} BURN-IN FAILURES — do not ship ***",
              file=sys.stderr)
    print(f"[build] NEXT: priv_screen.py --leak-check {vol_dir} — then the door "
          f"checklist, then counsel review.")


if __name__ == "__main__":
    main()
