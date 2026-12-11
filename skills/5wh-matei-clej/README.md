# 5wh

A reference gate for pleadings, as an agent skill.

Every person, event, document, place, decision and characterisation in a court document must have its **WHO, WHAT, WHEN, WHERE, WHY and HOW** clear on the face of the document: stated in that sentence, or introduced in full earlier. A later definition does not cure an earlier use. Nothing may depend on material the reader is expected to have read elsewhere; a bundle reference is a pin, never the content.

## What it does

`scripts/fivewh.py` is a single Python 3 file using the standard library only. It reads the document paragraph by paragraph (in a .docx, footnotes and endnotes too), keeps track of what has been introduced, and flags:

- first mentions of listed events, documents and places with nothing identifying them;
- capitalised event and document terms used before they are defined;
- paragraphs that open on a pronoun;
- "the said", "the above", "the same";
- relative time ("subsequently", "that night") with no date;
- passives with no agent ("was arrested": by whom?);
- knowledge or possession with no source ("became aware");
- characterisations ("unlawful", "failed to") with no reason or authority;
- reliance on outside material ("as set out in the letter", "the Respondent's case").

It is a locator, not a pass: "no pattern flags" does not mean the document is clear. The agent reads every paragraph itself, gives every flag a disposition (filled from a named source, marked for the lawyer, or a false flag with its reason), and never invents a date, actor or place. Open `[5WH: …]` markers keep the exit status at 1 until the lawyer answers them.

## Install

Copy the folder into your skills directory, e.g. `~/.claude/skills/5wh/`. Nothing else is needed for `.docx`, `.md` and `.txt`. PDFs need `pdftotext` (poppler); `.rtf` and `.doc` need macOS `textutil`. Export Pages files to .docx.

```bash
python3 scripts/fivewh.py check my-skeleton.docx   # 0 = no flags, 1 = flags or open markers, 2 = not read
python3 scripts/fivewh.py check my-skeleton.docx --json
python3 scripts/fivewh.py selftest
```

The limits (what the patterns cannot see) are listed at the end of `SKILL.md`.

## Tests

```bash
python3 scripts/tests/test_fivewh.py
```

See `references/TESTING.md`.

## Licence

Creative Commons Attribution 4.0 International (CC BY 4.0). You may share and adapt this work, including commercially, if you give appropriate credit to Matei Clej, link to the licence and indicate if changes were made. See `LICENSE`.
