#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf>=1.24", "rapidfuzz>=3"]
# ///
"""Matching regressions found in adversarial review.

Usage: python3 scripts/test_matching.py   (no arguments; exits non-zero on failure)

1. A quote is never matched across a page with no text layer (a scan).
2. A superscript digit is not an ordinary digit: "102" is not exactly "10²".
3. A short source that holds only part of the quote is not a fuzzy match.
4. A genuine near miss (one typo) is still reported approx.
5. Body text reading "Page 2 of 2" stays searchable; only the builder's own stamp is removed.
"""
import os
import sys
import tempfile

import fitz

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from linked_pleading import extract_textlayer, locate_quote  # noqa: E402


def pdf(pages, stamp=False):
    d = fitz.open()
    for t in pages:
        p = d.new_page()
        if t:
            p.insert_textbox(fitz.Rect(60, 70, 535, 760), t, fontsize=12, fontname="times-roman")
        else:
            p.insert_image(fitz.Rect(60, 70, 300, 200), pixmap=fitz.Pixmap(fitz.csRGB, fitz.IRect(0, 0, 20, 20), 1))
    if stamp:
        for i, p in enumerate(d):
            t = f"Page {i + 1} of {len(d)}"
            w = fitz.get_text_length(t, fontname="helv", fontsize=8)
            p.insert_text(((p.rect.width - w) / 2, p.rect.height - 16), t, fontsize=8, fontname="helv")
    f = tempfile.mktemp(suffix=".pdf")
    d.save(f)
    return f


def pages(f, stamped=False):
    return extract_textlayer(f, stamped=stamped)["pages"]


def main():
    p = pages(pdf(["The application was", "", "granted by the appellate court."]))
    assert locate_quote(p, "The application was granted by the appellate court").status == "unlocated", "joined across a scan"
    p = pages(pdf(["The application was", "granted by the appellate court."]))
    assert locate_quote(p, "The application was granted by the appellate court").status == "located", "page break"

    p = pages(pdf(["Dose: 10² mg per day."]))
    assert locate_quote(p, "Dose: 102 mg per day.").status != "located", "superscript folded"
    assert locate_quote(p, "Dose: 10² mg per day.").status == "located", "superscript quote"

    p = pages(pdf(["The application was refused"]))
    assert locate_quote(p, "The application was refused and that decision was later overturned on appeal "
                           "by a unanimous court").status == "unlocated", "fragment taken as approx"
    p = pages(pdf(["The applicant has to date served fourteen months of the sentence imposed by the court."]))
    assert locate_quote(p, "served fourteen months of the sentense imposed by the court").status == "approx"

    p = pages(pdf(["Exhibit footer reads Page 2 of 2 in the original.", "second"], stamp=True), stamped=True)
    assert locate_quote(p, "footer reads Page 2 of 2 in the original").status == "located", "body text removed"
    assert locate_quote(p, "Page 1 of 2").status == "unlocated", "stamp left in the text layer"
    print("Matching test: PASS — no join across a scan; superscripts kept; fragments refused; "
          "near misses approx; only the builder's stamp removed.")


if __name__ == "__main__":
    main()
