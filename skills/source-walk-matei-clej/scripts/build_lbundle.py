#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf>=1.24", "rapidfuzz>=3"]
# ///
"""build_lbundle — assemble source documents into a faithful `.lbundle`.

A `.lbundle` is a directory:

    case.lbundle/
        bundle.pdf      faithful, paginated, bookmarked PDF (index, bookmarks, Page X of Y)
        sources.json    provenance per source
        pagemap.json    bundle-page -> source
        textlayer.json  per-page character geometry (fractions, rotation applied)
        manifest.json   format version + build params + bundle.pdf sha256

Fidelity rules:
  * native PDFs are copied unchanged;
  * .docx/.rtf/.doc/.odt/.html/.txt/... are rendered by LibreOffice;
  * images become single-page PDFs;
  * any page lacking a text layer is OCR'd in place by ocrmypdf (image untouched,
    invisible text added) so quotes remain locatable without altering appearance.

Text-layer geometry is extracted from the FINAL bundle.pdf, so page indices and
coordinates match exactly what the viewer renders.

Usage:
    python3 build_lbundle.py <sources_dir | filelist.txt> [--out case.lbundle]
            [--config bundle.json] [--no-ocr] [--no-paginate]

`bundle.json` (optional) sets the heading of the index page and the source
order (every heading field is optional; give each source an `id` to cite it by):
    {
      "bundle_title": "BUNDLE OF SOURCE MATERIAL",
      "bundle_date": "7 June 2026",
      "court_lines": ["IN THE HIGH COURT OF JUSTICE", "ADMINISTRATIVE COURT"],
      "case_ref": "CO/1234/2026",
      "parties": [["JOHN SMITH", "Applicant"], ["GOVERNMENT OF X", "Respondent"]],
      "sources": [
        {"file": "report.pdf", "id": "expert", "label": "1",
         "title": "Expert Report", "date": "1 May 2026"}
      ]
    }
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

import fitz  # PyMuPDF

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import bundle_builder as bh  # noqa: E402
from linked_pleading import extract_textlayer, FORMAT_VERSION  # noqa: E402

OFFICE_EXTS = {".docx", ".doc", ".rtf", ".odt", ".ppt", ".pptx",
               ".xls", ".xlsx", ".ods", ".odp", ".html", ".htm", ".txt", ".md"}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp", ".gif", ".webp"}

# Per-build OCR outcome tracking (reset at the start of every build_lbundle run).
_OCR_APPLIED = False     # at least one file actually OCR'd successfully
_OCR_FAILURES: list[str] = []  # basenames whose OCR was requested but failed


def _sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def _page_has_text(pdf_path: str) -> list[bool]:
    doc = fitz.open(pdf_path)
    flags = [bool(doc.load_page(i).get_text("text").strip()) for i in range(doc.page_count)]
    doc.close()
    return flags


def _ocr(pdf_path: str, outdir: str) -> str:
    """Run ocrmypdf --skip-text so only text-less pages get an invisible layer."""
    global _OCR_APPLIED
    out = os.path.join(outdir, "ocr_" + os.path.basename(pdf_path))
    try:
        subprocess.run(
            ["ocrmypdf", "--skip-text", "--quiet", pdf_path, out],
            check=True, capture_output=True,
        )
        _OCR_APPLIED = True
        return out
    except Exception as e:  # noqa: BLE001 — degrade gracefully, never block the build
        # Record the failure so the manifest doesn't claim a text layer that
        # isn't there: those pages' quotes will report unlocated for a reason.
        _OCR_FAILURES.append(os.path.basename(pdf_path))
        sys.stderr.write(f"  ! OCR FAILED for {os.path.basename(pdf_path)}: {e}\n")
        return pdf_path


def _to_pdf(src: str, workdir: str, *, ocr: bool) -> str:
    """Normalise any supported source into a PDF with a text layer where possible."""
    ext = os.path.splitext(src)[1].lower()
    if ext == ".pdf":
        pdf = src
    elif ext in IMAGE_EXTS:
        pdf = os.path.join(workdir, os.path.splitext(os.path.basename(src))[0] + ".pdf")
        img = fitz.open(src)
        with open(pdf, "wb") as f:
            f.write(img.convert_to_pdf())
        img.close()
    elif ext in OFFICE_EXTS:
        pdf = bh.office_to_pdf(src, workdir)  # headless LibreOffice
    else:
        raise ValueError(f"Unsupported source type: {src}")

    if ocr and any(not t for t in _page_has_text(pdf)):
        pdf = _ocr(pdf, workdir)
    return pdf


def _discover_sources(target: str) -> list[dict]:
    """Return ordered [{file, label, title, date}] from a dir, a single source
    file, or a filelist."""
    files: list[str] = []
    ext = os.path.splitext(target)[1].lower()
    if os.path.isdir(target):
        for name in sorted(os.listdir(target)):
            p = os.path.join(target, name)
            e = os.path.splitext(name)[1].lower()
            if os.path.isfile(p) and (e == ".pdf" or e in OFFICE_EXTS or e in IMAGE_EXTS):
                files.append(p)
    elif os.path.isfile(target) and (ext == ".pdf" or ext in OFFICE_EXTS or ext in IMAGE_EXTS):
        # A single evidence document — the common case for an evidence summary.
        files = [target]
    else:  # filelist: one path per line
        with open(target) as f:
            files = [ln.strip() for ln in f if ln.strip() and not ln.startswith("#")]
    out = []
    for i, p in enumerate(files, 1):
        stem = os.path.splitext(os.path.basename(p))[0]
        out.append({"file": p, "label": str(i),
                    "title": stem.replace("_", " ").strip(), "date": None})
    return out


def build_lbundle(target: str, out_path: str, config: dict, *, ocr: bool = True,
                  paginate: bool = True) -> str:
    global _OCR_APPLIED
    _OCR_APPLIED = False
    _OCR_FAILURES.clear()
    # The working directory is removed when the block ends, however it ends.
    with tempfile.TemporaryDirectory(prefix="lbundle_") as workdir:
        return _build(target, out_path, config, workdir, ocr=ocr, paginate=paginate)


def _build(target: str, out_path: str, config: dict, workdir: str, *, ocr: bool,
           paginate: bool) -> str:
    global _OCR_APPLIED
    src_specs = config.get("sources") or _discover_sources(target)
    if not src_specs:
        raise SystemExit(f"No supported source files found in {target!r}")

    # Resolve relative source paths against the target dir.
    base = target if os.path.isdir(target) else os.path.dirname(os.path.abspath(target))
    for s in src_specs:
        if not os.path.isabs(s["file"]):
            cand = os.path.join(base, s["file"])
            s["file"] = cand if os.path.exists(cand) else s["file"]

    # 1) Normalise every source to a text-bearing PDF.
    items: list[bh.BundleItem] = []
    norm_pdfs: list[str] = []
    print(f"Normalising {len(src_specs)} source(s)…")
    for s in src_specs:
        print(f"  · {os.path.basename(s['file'])}")
        pdf = _to_pdf(s["file"], workdir, ocr=ocr)
        norm_pdfs.append(pdf)
        items.append(bh.BundleItem(
            label=s.get("label", "?"), title=s.get("title") or os.path.basename(s["file"]),
            date=s.get("date"), source=pdf,
        ))

    # 2) Build the bundle (index / bookmarks / pagination).
    tmp_bundle = os.path.join(workdir, "bundle.pdf")
    bh.build_bundle(
        tmp_bundle, items,
        bundle_title=config.get("bundle_title", "BUNDLE OF SOURCE MATERIAL"),
        bundle_date=config.get("bundle_date", ""),
        court_lines=config.get("court_lines", []),
        case_ref=config.get("case_ref", ""),
        parties=[tuple(p) for p in config.get("parties", [])],
        paginate=paginate,
    )

    # 3) Assemble the .lbundle directory.
    if os.path.isdir(out_path):
        # Write only into an earlier .lbundle (or an empty directory), never into
        # a folder that holds anything else.  Nothing is deleted: the five bundle
        # files are rewritten in place below.
        is_lbundle = (os.path.exists(os.path.join(out_path, "manifest.json"))
                      and os.path.exists(os.path.join(out_path, "bundle.pdf")))
        if os.listdir(out_path) and not is_lbundle:
            raise SystemExit(
                f"Refusing to overwrite {out_path!r}: it is not empty and is not a "
                ".lbundle. Give --out a new path, e.g. case.lbundle."
            )
    elif os.path.exists(out_path):
        raise SystemExit(f"Refusing to overwrite the file {out_path!r}; give --out a new path.")
    os.makedirs(out_path, exist_ok=True)
    # A draft compiled against the earlier bundle would now point at the wrong
    # places, so those two files (and only those) are removed until recompiled.
    for stale in ("pleading.json", os.path.join("app", "pleading.json")):
        stale_path = os.path.join(out_path, stale)
        if os.path.isfile(stale_path):
            os.remove(stale_path)
    final_pdf = os.path.join(out_path, "bundle.pdf")
    shutil.copyfile(tmp_bundle, final_pdf)

    # 4) Extract text-layer geometry from the FINAL bundle.
    print("Extracting text-layer geometry from final bundle…")
    textlayer = extract_textlayer(final_pdf, stamped=paginate)

    # 5) Provenance + page map (page ranges from item.start_page).
    page_counts = []
    for p in norm_pdfs:
        with fitz.open(p) as d:
            page_counts.append(d.page_count)
    sources_json, pagemap = [], {}
    for idx, (s, it, n) in enumerate(zip(src_specs, items, page_counts)):
        start = it.start_page
        end = start + n - 1
        sources_json.append({
            "id": _src_id(s, idx), "label": it.label, "title": it.title,
            "date": it.date, "origFile": os.path.basename(s["file"]),
            "format": os.path.splitext(s["file"])[1].lower().lstrip("."),
            "sha256": _sha256(s["file"]) if os.path.exists(s["file"]) else None,
            "startPage": start, "endPage": end,
        })
        for pg in range(start, end + 1):
            pagemap[str(pg)] = {"sourceId": _src_id(s, idx),
                                "sourcePageIndex": pg - start,
                                "pageLabel": f"{it.label}/{pg - start + 1}"}

    # Source ids must be unique, else src= resolution and pagemap provenance are
    # ambiguous (a src= would silently resolve to the first match only).
    seen_ids: dict[str, int] = {}
    for s in sources_json:
        seen_ids[s["id"]] = seen_ids.get(s["id"], 0) + 1
    dupes = sorted(i for i, n in seen_ids.items() if n > 1)
    if dupes:
        raise SystemExit(
            "Duplicate source id(s): " + ", ".join(dupes)
            + ". Give each source a distinct `id` in bundle.json (filenames that "
              "slug to the same value collide)."
        )

    # Provenance sanity: the page ranges in sources.json are derived from
    # build_bundle's contiguous layout (front matter, then each source's pages
    # back to back, no divider pages).  Assert that the ranges actually tile the
    # bundle — if build_bundle ever inserts section/divider pages or
    # re-paginates, the ranges (and the compile-time page= search restriction)
    # would silently point at the wrong pages.  Fail the build instead.
    err = check_provenance_tiling(sources_json, textlayer_page_count(textlayer))
    if err:
        raise SystemExit(err)

    manifest = {
        "formatVersion": FORMAT_VERSION,
        "bundleTitle": config.get("bundle_title", "BUNDLE OF SOURCE MATERIAL"),
        "bundleDate": config.get("bundle_date", ""),
        "caseRef": config.get("case_ref", ""),
        "pageCount": textlayer_page_count(textlayer),
        "ocr": ocr,
        "ocrApplied": ocr and bool(_OCR_APPLIED),
        "ocrFailures": sorted(_OCR_FAILURES),
        "bundleSha256": _sha256(final_pdf),
        "paginated": paginate,
    }

    _dump(os.path.join(out_path, "sources.json"), sources_json)
    _dump(os.path.join(out_path, "pagemap.json"), pagemap)
    _dump(os.path.join(out_path, "textlayer.json"), textlayer)
    _dump(os.path.join(out_path, "manifest.json"), manifest)

    print(f"✓ Built {out_path}  ({manifest['pageCount']} pages, {len(sources_json)} sources)")
    return out_path


def _src_id(spec: dict, idx: int) -> str:
    if spec.get("id"):
        return spec["id"]
    stem = os.path.splitext(os.path.basename(spec["file"]))[0]
    slug = "".join(ch.lower() if ch.isalnum() else "-" for ch in stem).strip("-")
    return slug or f"src{idx + 1}"


def textlayer_page_count(tl: dict) -> int:
    return len(tl.get("pages", []))


def check_provenance_tiling(sources_json: list, total_pages: int) -> str | None:
    """Return an error string if the source page ranges don't tile the bundle.

    The ranges must run contiguously from after the front matter (cover/index)
    to the last page, with no gaps or overlaps — anything else means the
    derived provenance cannot be trusted (e.g. divider pages or re-pagination
    in build_bundle).  Returns None when the tiling is sound.
    """
    if not sources_json:
        return "No sources — cannot validate provenance."
    ranges = sorted((s["startPage"], s["endPage"], s["id"]) for s in sources_json)
    frontmatter = ranges[0][0] - 1            # cover / index pages
    expect = frontmatter + 1
    for lo, hi, sid in ranges:
        if hi < lo:
            return f"Invalid page range {lo}-{hi} for source '{sid}'."
        if lo != expect:
            return (f"Provenance gap/overlap before source '{sid}': expected it to start at "
                    f"page {expect}, got {lo}. build_bundle layout is no longer contiguous; "
                    "source page ranges cannot be trusted.")
        expect = hi + 1
    covered = expect - 1
    if covered != total_pages:
        return (f"Provenance/page-count mismatch: sources cover up to page {covered} but the "
                f"bundle has {total_pages} pages (front matter = {frontmatter}). Likely divider "
                "pages or re-pagination in build_bundle — page ranges would be wrong.")
    return None


def _dump(path: str, obj) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))


def main() -> None:
    ap = argparse.ArgumentParser(description="Build a .lbundle from source documents.")
    ap.add_argument("target", help="sources directory, a single source file, OR a filelist.txt")
    ap.add_argument("--out", default=None, help="output .lbundle path")
    ap.add_argument("--config", default=None, help="bundle.json config")
    ap.add_argument("--no-ocr", action="store_true", help="disable OCR of text-less pages")
    ap.add_argument("--no-paginate", action="store_true",
                    help="do not stamp 'Page X of Y' on the bundle pages")
    args = ap.parse_args()

    config = {}
    cfg_path = args.config
    if not cfg_path and os.path.isdir(args.target):
        cand = os.path.join(args.target, "bundle.json")
        if os.path.exists(cand):
            cfg_path = cand
    if cfg_path:
        with open(cfg_path) as f:
            config = json.load(f)

    out = args.out or (os.path.splitext(os.path.basename(args.target.rstrip("/")))[0] + ".lbundle")
    out = os.path.abspath(out)
    build_lbundle(args.target, out, config, ocr=not args.no_ocr,
                  paginate=not args.no_paginate)


if __name__ == "__main__":
    main()
