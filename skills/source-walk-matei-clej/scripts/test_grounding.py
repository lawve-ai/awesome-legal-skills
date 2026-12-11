#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf>=1.24", "rapidfuzz>=3"]
# ///
"""Grounding regression test — page-hint ordering and ambiguity surfacing.

Usage: python3 scripts/test_grounding.py   (no arguments; exits non-zero on failure)

Two invariants of locate_quote():

  1. The page= hint biases WHICH exact occurrence wins; it must never reorder
     the page stream.  (A hint used to sort candidate pages by distance, which
     destroyed reading-order adjacency and silently broke cross-page matching
     whenever a hint was given.)
  2. A quote that matches more than one place is still located (first
     occurrence, or the one nearest the hint) but carries occurrences > 1 so
     the compiler can flag it — never a silent first-match.
"""
import os
import sys
import tempfile

import fitz

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "scripts"))

from linked_pleading import extract_textlayer, locate_quote  # noqa: E402


def _fail(msg):
    print(f"FAIL — {msg}")
    sys.exit(1)


def main():
    # Two-page PDF: a repeated sentence on both pages, and a sentence that
    # wraps the page break (last line of p.1 continues on the first line of p.2).
    with tempfile.TemporaryDirectory(prefix="lp_grounding_") as tmp:
        pdf_path = os.path.join(tmp, "two_page.pdf")
        doc = fitz.open()
        p1 = doc.new_page()
        p1.insert_text((72, 100), "Alpha bravo charlie delta echo.", fontsize=11)
        p1.insert_text((72, 130), "The repeated sentence is here.", fontsize=11)
        p1.insert_text((72, 700), "tail of page one runs to the", fontsize=11)
        p2 = doc.new_page()
        p2.insert_text((72, 80), "very end of the quote.", fontsize=11)
        p2.insert_text((72, 110), "The repeated sentence is here.", fontsize=11)
        doc.save(pdf_path)
        doc.close()
        pages = extract_textlayer(pdf_path)["pages"]

    # 1) unique quote: located, unambiguous
    m = locate_quote(pages, "Alpha bravo charlie")
    if not (m.status == "located" and m.occurrences == 1 and m.page == 1):
        _fail(f"unique quote: {m.status}, occ={m.occurrences}, page={m.page}")

    # 2) ambiguous quote, no hint: first occurrence wins, ambiguity surfaced
    m = locate_quote(pages, "The repeated sentence is here")
    if not (m.status == "located" and m.occurrences == 2 and m.page == 1):
        _fail(f"ambiguous/no-hint: {m.status}, occ={m.occurrences}, page={m.page}")

    # 3) ambiguous quote, hint p.2: nearest-to-hint occurrence wins
    m = locate_quote(pages, "The repeated sentence is here", page_hint=2)
    if not (m.status == "located" and m.occurrences == 2 and m.page == 2):
        _fail(f"ambiguous/hint=2: {m.status}, occ={m.occurrences}, page={m.page}")

    # 4) REGRESSION: cross-page quote WITH a page hint must still match.
    #    (Hint-sorting the pages put p.2 before p.1 in the stream and broke this.)
    m = locate_quote(pages, "runs to the very end of the quote", page_hint=2)
    span_pages = [ps["page"] for ps in m.page_spans]
    if not (m.status == "located" and span_pages == [1, 2]):
        _fail(f"cross-page with hint: {m.status}, span pages={span_pages}")

    # 5) absent quote: unlocated, never faked
    m = locate_quote(pages, "completely absent words that match nothing", page_hint=1)
    if m.status != "unlocated":
        _fail(f"absent quote resolved as {m.status}")

    print("Grounding test: PASS — hint never reorders the stream (cross-page match "
          "survives a hint), ambiguity is surfaced (occurrences), absent stays unlocated.")


if __name__ == "__main__":
    main()
