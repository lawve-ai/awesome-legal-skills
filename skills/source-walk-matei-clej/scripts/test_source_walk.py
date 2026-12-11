#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf>=1.24", "rapidfuzz>=3"]
# ///
"""Source-walk test: builds the invented sample and checks the PDF.

Usage: python3 scripts/test_source_walk.py   (no arguments; exits non-zero on failure)

1. One page per citation, plus the cover page.
2. On every page whose citation is located, the words under the yellow
   highlights, read back from the finished PDF, are the quoted words.
3. The quote that runs across a page break shows two crops, and is highlighted
   on both.
4. The unlocated citation's page carries no highlight and says "Not located".
5. A draft edited after compiling is refused, not misaligned.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

import fitz

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SAMPLE = os.path.join(ROOT, "assets", "sample")
norm = lambda t: re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()


def run(*a, ok=True):
    r = subprocess.run([sys.executable, *a], capture_output=True, text=True)
    if ok and r.returncode:
        sys.exit(r.stdout + r.stderr)
    return r


def highlighted_words(page):
    rects = [d["rect"] for d in page.get_drawings()
             if d.get("fill") and d["fill"][0] > 0.99 and d["fill"][2] < 0.05]
    words = page.get_text("words")
    out = [w for w in words if any(fitz.Rect(w[:4]).intersect(r).get_area() > 0.5 * fitz.Rect(w[:4]).get_area()
                                   for r in rects)]
    out.sort(key=lambda w: (w[1] > page.rect.height * 0.62, round(w[1]), w[0]))
    return rects, " ".join(w[4] for w in out)


def main():
    tmp = tempfile.mkdtemp(prefix="sw_test_")
    try:
        run(os.path.join(HERE, "make_sample.py"))
        lp = os.path.join(tmp, "sample.lplead")
        shutil.copy(os.path.join(SAMPLE, "sample.lplead"), lp)
        out = os.path.join(tmp, "walk.pdf")
        run(os.path.join(HERE, "walk.py"), os.path.join(SAMPLE, "sources"), lp,
            "--auth", os.path.join(SAMPLE, "auth_sources"), "--out", out)
        P = json.load(open(os.path.join(tmp, "sample.lbundle", "pleading.json")))
        anchors = [a for p in P["propositions"] for a in p["anchors"]]
        d = fitz.open(out)
        assert len(d) == len(anchors) + 1, (len(d), len(anchors))
        cross = 0
        for i, a in enumerate(anchors, 1):
            pg = d[i]
            rects, text = highlighted_words(pg)
            if a["status"] == "unlocated":
                assert not rects, f"citation {i}: unlocated but highlighted"
                assert "Not located" in pg.get_text(), f"citation {i}: no 'Not located' notice"
                continue
            assert rects, f"citation {i}: located but nothing highlighted"
            assert norm(text) == norm(a["quote"]), f"citation {i}: highlight reads {text!r}"
            if len(a.get("pageSpans") or []) > 1:
                cross += 1
                assert "part 2 of 2" in pg.get_text(), f"citation {i}: second page of the quote not shown"
        assert cross == 1, f"expected one cross-page quote, found {cross}"

        lb = os.path.join(tmp, "sample.lbundle")
        walk = lambda *x: run(os.path.join(HERE, "source_walk.py"), lp, lb, os.path.join(tmp, "x.pdf"), *x, ok=False)
        # an edit that leaves every quote unchanged must still be refused
        orig = open(lp, encoding="utf-8").read()
        open(lp, "w", encoding="utf-8").write(orig.replace("resists surrender", "opposes surrender"))
        r = walk("--auth", os.path.join(tmp, "sample_auth.lbundle"))
        assert r.returncode and "Run compile_pleading.py again" in r.stdout + r.stderr, "edited draft accepted"
        open(lp, "w", encoding="utf-8").write(orig)
        # authorities pins without the authorities bundle must be refused
        r = walk()
        assert r.returncode and "--auth" in r.stdout + r.stderr, "missing authorities bundle accepted"
        # an anchor without q= must be refused, not dropped
        open(lp, "w", encoding="utf-8").write(orig + '\n\n7. No quote.[[cite: src=expert loc="§1"]]\n')
        run(os.path.join(HERE, "compile_pleading.py"), lp, lb, "--auth", os.path.join(tmp, "sample_auth.lbundle"))
        r = walk("--auth", os.path.join(tmp, "sample_auth.lbundle"))
        assert r.returncode and "has no q=" in r.stdout + r.stderr, "anchor without q dropped silently"
        print(f"Source-walk test: PASS — {len(anchors)} citations, {len(d)} pages; every highlight reads back "
              "as its quote; cross-page quote shown on both pages; unlocated page unhighlighted; edited draft, missing authorities and quote-less anchor refused.")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
