#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf>=1.24", "rapidfuzz>=3"]
# ///
"""Provenance test — multi-page sources must map to the right bundle pages.

Usage: python3 scripts/test_provenance.py   (no arguments; exits non-zero on failure)

Builds a `.lbundle` from sources that each span several pages, then proves that
a sentence known to live on source page K is found on exactly the bundle page
that sources.json / pagemap claim — i.e. the page-range provenance (and the
compile-time `src=`/page restriction that rests on it) is accurate for
multi-page sources, not just the single-page smoke sample.

Run:  python3 tests/test_provenance.py
"""
import json
import os
import sys
import tempfile

import fitz  # PyMuPDF

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.join(os.path.dirname(HERE), "scripts")
if SKILL not in sys.path:
    sys.path.insert(0, SKILL)

import build_lbundle as bl                       # noqa: E402
from build_lbundle import check_provenance_tiling  # noqa: E402
from linked_pleading import locate_quote          # noqa: E402


def test_tiling_guard() -> list:
    """The guard must accept a contiguous layout and reject gaps/overlaps/mismatch."""
    fails = []
    ok = [{"startPage": 2, "endPage": 4, "id": "a"},
          {"startPage": 5, "endPage": 6, "id": "b"}]   # cover=1, pages 2..6
    if check_provenance_tiling(ok, 6) is not None:
        fails.append("guard rejected a valid contiguous layout")
    # Divider page inserted between sources (gap at page 5):
    gap = [{"startPage": 2, "endPage": 4, "id": "a"},
           {"startPage": 6, "endPage": 7, "id": "b"}]
    if check_provenance_tiling(gap, 7) is None:
        fails.append("guard MISSED a divider-page gap")
    # Trailing page-count mismatch (e.g. an appended page):
    if check_provenance_tiling(ok, 8) is None:
        fails.append("guard MISSED a trailing page-count mismatch")
    # Overlap:
    ov = [{"startPage": 2, "endPage": 5, "id": "a"},
          {"startPage": 5, "endPage": 6, "id": "b"}]
    if check_provenance_tiling(ov, 6) is None:
        fails.append("guard MISSED an overlap")
    return fails

# Each source is a list of per-page distinctive marker sentences.
SOURCES = {
    "alpha_report.pdf": [
        "ALPHA PAGE ONE the requested person was detained on the fourteenth of March.",
        "ALPHA PAGE TWO prison conditions fall below the Article 3 minimum standard.",
        "ALPHA PAGE THREE the applicant has served fourteen months of the sentence.",
    ],
    "beta_statement.pdf": [
        "BETA PAGE ONE the witness confirms the family circumstances described above.",
        "BETA PAGE TWO no assurance has been provided by the requesting authority.",
    ],
}


def make_pdf(path: str, pages: list[str]) -> None:
    doc = fitz.open()
    for text in pages:
        page = doc.new_page()
        page.insert_text((72, 144), text, fontsize=14)
    doc.save(path)
    doc.close()


def main() -> int:
    guard_fails = test_tiling_guard()

    work = tempfile.mkdtemp(prefix="provtest_")
    src_dir = os.path.join(work, "sources")
    os.makedirs(src_dir)
    for name, pages in SOURCES.items():
        make_pdf(os.path.join(src_dir, name), pages)

    out = os.path.join(work, "case.lbundle")
    # ocr off — these are native-text PDFs; keeps the test fast & deterministic.
    bl.build_lbundle(src_dir, out, {}, ocr=False)

    sources = json.loads(open(os.path.join(out, "sources.json")).read())
    textlayer = json.loads(open(os.path.join(out, "textlayer.json")).read())
    pagemap = json.loads(open(os.path.join(out, "pagemap.json")).read())
    pages_by_no = {p["page"]: p for p in textlayer["pages"]}

    # Map origFile -> its sources.json entry.
    by_file = {s["origFile"]: s for s in sources}

    failures = []
    checks = 0
    for name, page_texts in SOURCES.items():
        s = by_file[name]
        for local_idx, sentence in enumerate(page_texts):
            expected_bundle_page = s["startPage"] + local_idx
            # 1) provenance claims this bundle page belongs to this source page
            pm = pagemap.get(str(expected_bundle_page), {})
            if pm.get("sourceId") != s["id"] or pm.get("sourcePageIndex") != local_idx:
                failures.append(
                    f"{name} p{local_idx+1}: pagemap says bundle p{expected_bundle_page} "
                    f"-> {pm} (expected sourceId={s['id']}, sourcePageIndex={local_idx})"
                )
            # 2) the marker sentence is ACTUALLY found on that bundle page
            page = pages_by_no.get(expected_bundle_page)
            m = locate_quote([page], sentence) if page else None
            checks += 1
            if not m or m.status != "located":
                failures.append(
                    f"{name} p{local_idx+1}: marker not located on claimed bundle "
                    f"page {expected_bundle_page} (status={m.status if m else 'no-page'})"
                )
                continue
            # 3) the SAME sentence must NOT match on any other page (no drift)
            others = [p for n, p in pages_by_no.items() if n != expected_bundle_page]
            stray = locate_quote(others, sentence)
            if stray.status == "located":
                failures.append(
                    f"{name} p{local_idx+1}: marker also located off-page "
                    f"at bundle p{stray.page} — provenance ambiguous"
                )

    print(f"\nTiling guard: {'PASS' if not guard_fails else 'FAIL'} "
          "(accepts contiguous; rejects gap / mismatch / overlap).")
    for f in guard_fails:
        print("  -", f)
    print(f"Provenance test: {checks} page-markers checked across "
          f"{len(SOURCES)} multi-page sources ({sum(len(v) for v in SOURCES.values())} pages).")
    if failures:
        print("FAILURES:")
        for f in failures:
            print("  -", f)
    elif not guard_fails:
        print("PASS — guard fires correctly AND every source page maps to the "
              "right bundle page with no drift.")
    return 1 if (failures or guard_fails) else 0


if __name__ == "__main__":
    raise SystemExit(main())
