# Testing — 5wh v1.1.0

Figures are from runs of this package on 9 December 2026 (macOS).

## Regression suite — `python3 scripts/tests/test_fivewh.py`

**54 passed, 0 failed** on Python 3.14.3 and 3.11.

- **Axes.** Every check has a test that it fires and a matching test that it stays quiet on a properly anchored sentence. Examples: a passive with and without an agent, a vague time with and without a date, a characterisation with and without its authority, knowledge with and without a source, an unnamed and a named place.
- **False-clear cases from review.** A bare year, a statute year, a neutral citation year and `[B/2012]` are not dates. Text between two short quoted terms is still checked. Short body lines, sub-paragraphs ending in a comma and an all-capitals sentence with a full stop are checked; only real headings are skipped. "By post" and "by noon" are not agents. "The Court" and "The Crown" are not places.
- **Prior reference.** A dated first mention carries forward, and the same paragraph without it flags. A definition carries forward, works within its own paragraph, and does not cure an earlier use, even in the same paragraph. Definitions are recognised in straight, curly and single curly quotes, with "hereafter", and as multi-word terms, and are matched as whole words.
- **Reading .docx.** Another namespace prefix, UTF-16, newlines inside tags, tabs and line breaks between words, a text box inside a paragraph, a nested field whose instruction holds a date, a heading style, footnotes, and `&amp;`.
- **Command line.** Exit 0 says it is a locator, not a pass. Exit 1 with parseable `--json`, exit 1 for an open `[5WH: …]` marker, standard input. **Exit 2, "NOT CHECKED", for an empty file, a corrupt PDF, a non-zip .docx, a truncated .docx, a .pages file and a missing file**, and for a converter that fails while still printing text.

## Mutation check

26 deliberate bugs were planted in a copy of `scripts/fivewh.py`, one at a time: each rule switched off, heading detection forced on or off, only the first paragraph read, definitions registered early, converter errors ignored, field instructions read as text, footnotes dropped, the zero-paragraph guard removed, and others. **All 26 were caught by the suite.**

## Selftest — `python3 scripts/fivewh.py selftest`

A ten-paragraph fictitious sample. The selftest requires the **exact** set of expected flags, so an extra or missing flag fails it. **PASS.**

## Changes in 1.1.0 (after independent code reviews)

Two independent reviews found that 1.0.0 could report a clean result on documents that fail the rule. Fixed:

- Unreadable input now exits 2 instead of printing a clean result.
- The .docx reader uses a real XML parser (namespaces, encodings, fields, text boxes, tabs, breaks, footnotes).
- Bare years no longer count as dates; dates, places, agents, sources and reasons are matched per sentence rather than anywhere in the paragraph.
- Quotation marks are paired in order; single curly quotations are skipped; definitions are read before quotations are blanked.
- Headings are recognised by style or form, not by shortness.
- Open `[5WH: …]` markers are counted and keep the exit status at 1.
- The clean message says it is a locator, not a pass. SKILL.md now asks for a disposition on every flag instead of "re-run until clear".
- `.pages` support was dropped (textutil cannot read Pages files).
