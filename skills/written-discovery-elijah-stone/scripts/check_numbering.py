#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""Validate numbering continuity in a written-discovery document (draft requests or responses).

Scans a .docx, .md, or .txt file for request lead-ins (INTERROGATORY NO. X,
REQUEST FOR PRODUCTION NO. X, REQUEST FOR ADMISSION NO. X / REQUEST NO. X)
and reports, per device: count found, expected range, gaps, duplicates, and
out-of-order numbers. Exit code 1 if any problem is found.

Usage:
  python3 check_numbering.py FILE [--expect-rfa 137] [--expect-rog 20] [--expect-rfp 31]
"""
import argparse
import re
import sys
import zipfile
from xml.etree import ElementTree as ET

PATTERNS = {
    "Interrogatories": re.compile(r"INTERROGATOR(?:Y|IES)\s+NO\.?\s*(\d+)", re.I),
    "Requests for Production": re.compile(r"REQUEST\s+FOR\s+PRODUCTION\s+NO\.?\s*(\d+)", re.I),
    "Requests for Admission": re.compile(r"REQUEST\s+(?:FOR\s+ADMISSION\s+)?NO\.?\s*(\d+)", re.I),
}
W_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def extract_text(path: str) -> str:
    if path.lower().endswith(".docx"):
        with zipfile.ZipFile(path) as z:
            xml = z.read("word/document.xml")
        root = ET.fromstring(xml)
        parts = []
        for p in root.iter(f"{W_NS}p"):
            parts.append("".join(t.text or "" for t in p.iter(f"{W_NS}t")))
        return "\n".join(parts)
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def analyze(nums, expected):
    problems = []
    if not nums:
        return ["none found"] if expected else []
    dupes = sorted({n for n in nums if nums.count(n) > 1})
    hi = expected or max(nums)
    gaps = sorted(set(range(1, hi + 1)) - set(nums))
    if dupes:
        problems.append(f"duplicates: {dupes}")
    if gaps:
        problems.append(f"missing: {gaps}")
    if expected and max(nums) > expected:
        problems.append(f"numbers above expected max {expected}: {sorted(n for n in set(nums) if n > expected)}")
    if nums != sorted(nums):
        problems.append("out of order")
    return problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--expect-rog", type=int, default=None)
    ap.add_argument("--expect-rfp", type=int, default=None)
    ap.add_argument("--expect-rfa", type=int, default=None)
    a = ap.parse_args()
    text = extract_text(a.file)

    # RFP pattern must win over the generic RFA "REQUEST NO." pattern.
    rfp_spans = [(m.start(), int(m.group(1))) for m in PATTERNS["Requests for Production"].finditer(text)]
    rog_spans = [(m.start(), int(m.group(1))) for m in PATTERNS["Interrogatories"].finditer(text)]
    rfp_starts = {s for s, _ in rfp_spans}
    rfa_spans = [
        (m.start(), int(m.group(1)))
        for m in PATTERNS["Requests for Admission"].finditer(text)
        if m.start() not in rfp_starts
    ]

    expected = {
        "Interrogatories": a.expect_rog,
        "Requests for Production": a.expect_rfp,
        "Requests for Admission": a.expect_rfa,
    }
    found = {
        "Interrogatories": [n for _, n in rog_spans],
        "Requests for Production": [n for _, n in rfp_spans],
        "Requests for Admission": [n for _, n in rfa_spans],
    }
    bad = False
    for device, nums in found.items():
        exp = expected[device]
        if not nums and exp is None:
            continue
        problems = analyze(nums, exp)
        status = "OK" if not problems else "PROBLEM"
        bad = bad or bool(problems)
        rng = f"1–{max(nums)}" if nums else "—"
        print(f"{device}: found {len(nums)} (range {rng}, expected {exp if exp else 'n/a'}) — {status}")
        for p in problems:
            print(f"    !! {p}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
