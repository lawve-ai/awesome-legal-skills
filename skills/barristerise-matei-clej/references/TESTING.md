# Testing: barristerise v1.0.0

Figures are from runs of this package on 13 December 2026 (macOS). Before release the package was attacked by two independent AI review agents (OpenAI Codex, reviewing the code, and a Claude model reading as an English barrister would); every failing input they found is now a test.

## Regression suite: `python3 scripts/tests/test_tells.py`

**202 passed, 0 failed** on Python 3.14.3, 3.11.17 and 3.9.6.

- **Every rule fires and stays quiet.** Each rule has a sentence that should flag and its corrected form, which should not.
- **Legitimate English usage is not flagged.** A statement of truth; "In my opinion" in an advice (`--type advice`); a legal test framed as "not whether …, but whether …"; plain negation ("did not attend, but sent a letter"); "the court held that"; "para 4.2 of Schedule 1", "para 3.1 of Practice Direction 32", "para 12 of Mr Khan's witness statement"; 28 USC §1782; "spelled"; "an error of judgement"; the attorney under a lasting power; a dissenting opinion of an international court; a deposition under CPR 34.8; "the said agreement"; "He said property was missing"; "empowers the court", "genuinely believed", "defence of the realm", "private fostering"; "reached the Court of Appeal"; "as soon as practicable", "at once"; "Overall responsibility"; names (Gray's Inn, Foster J, Foster & Co Ltd, Defense Distributed, Department of Defense).
- **American usage is still caught when capitalised.** "The Plaintiff's Motion to Dismiss", "the Defense was served late", offenses, defenses, colorable, pled guilty, appellee; "paragraph 26 of the judgment"; "Lord Bingham said at para 26".
- **Quoted matter.** Straight and curly, double and single, nested quotations, a quotation running over two paragraphs, a curly opening mark closed by a straight one, a quoted plural possessive. An inch mark (6") and an elided year ('90s) do not open a quotation. Unpaired marks produce one `quotes` flag and suppress pattern flags for that paragraph.
- **Sentence starts.** Connectives after two spaces, after a list number and after a closing quotation mark are caught; a capitalised word mid-sentence is not.
- **Paragraph-level checks.** Two em-dashes, spaced en-dashes, exactly two questions, near-uniform paragraphs (within 8%) flagged; 19% variation not.
- **Reading.** Markdown; a .docx split across runs; footnotes, endnotes and headers read; tracked deletions and field instructions not read; .docm read as Word; UTF-16 by byte-order mark; UTF-8 byte-order mark removed; hard-wrapped lines joined.
- **Exit 2, "NOT CHECKED", never a clean result:** a missing, empty or unsupported file (.odt, .pages), a non-zip .docx, a Word part with an unknown XML encoding, non-UTF-8 text, empty standard input, a bad `--type`.
- **Speed.** 40,000 unclosed quotation marks are checked in well under a second (previously 46 seconds).

## Mutation check

42 deliberate bugs were planted in a copy of `scripts/tells.py`, one at a time, including the 12 the reviewers tried: the question limit raised; the Schedule/Practice Direction exemption, the judgment-context test and each proper-noun check removed or loosened; tracked deletions and field instructions made visible; endnotes and headers dropped; the byte-order-mark and UTF-16 handling removed; wrapped lines not joined; the uniform-length threshold tightened or loosened; empty input reported as checked; a PDF read as empty; the read-error catch-all and the extension whitelist removed; each quotation-masking rule (curly single quotations, nesting, carry-over and its limit, inch mark, elided years, plural possessive, unpaired and stray marks, the speed memo) switched off; the sentence-start, statement-of-truth, `--type`, attorney and fixed-term exemptions switched off; en-dashes not counted; headings treated as closers. A bug counts as caught only when a test fails (a crash of the suite does not count). **41 were caught.** The one survivor removes an inner error handler whose job the outer catch-all also does (the result is still exit 2), so it cannot change behaviour.

## Selftest: `python3 scripts/tells.py selftest`

A six-paragraph invented sample, including a quoted passage full of AI vocabulary that must not be flagged. The selftest requires the **exact** set of expected flags, so an extra or missing flag fails it. **PASS** on all three Python versions, also with `python3 -I`, an empty HOME and a minimal PATH.

## What the tests do not cover

The rewrite itself is the agent's work, not the script's. `evals/evals.json` holds eight prompts and expectations for it: the hard rails (quotations, citations, prescribed wording, invented facts, substance, deadlines) and the register choice (submission, advice, letter, attendance note). The .pdf path is tested only for an unreadable file (exit 2); the .rtf/.doc path (macOS textutil) is not tested.
