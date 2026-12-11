---
name: 5wh
description: "5WH reference gate for pleadings and other court documents. WHO, WHAT, WHEN, WHERE, WHY and HOW must be clear on every line, either in that sentence or from an earlier passage of the same document. Nothing may depend on material outside the document that the reader is expected to have read, and a later definition does not cure an earlier use. A standard-library Python locator flags unanchored first mentions of listed events and documents, capitalised terms used before definition, pronoun openers, 'the said / the above', relative time with no date, passives with no agent, knowledge with no source, characterisations with no reason or authority, and reliance on outside material. The agent then reads every paragraph, fills gaps only from the documents supplied, and leaves a visible marker where they are silent. Use after drafting a skeleton argument, statement of case, grounds, defence statement, submissions or application, or when the user says '5WH' or 'is every reference clear'."
license: CC-BY-4.0
compatibility: "Python 3.9+ (standard library only). .docx, .md and .txt read everywhere; .pdf needs pdftotext (poppler); .rtf/.doc need macOS textutil."
metadata:
  author: "Matei Clej"
  version: "1.1.0"
---

# 5WH: every reference clear on the face of the document

**The rule.** No line of a pleading refers to anything (a person, event, document, place, decision or characterisation) unless its WHO, WHAT, WHEN, WHERE, WHY and HOW, so far as they matter to that reference, are already clear **from the document itself**:

1. **stated in that sentence**, or
2. **introduced in full earlier** in the same document: a defined term (`the warrant issued by the District Court of X on 3 May 2026 (the "Warrant")`), or a first mention carrying its actor, date and place.

**Prior reference only.** A later definition does not cure an earlier use. The first time a thing appears is where it must be identified.

**No outside material.** The reader is never expected to have read anything outside the document. "As set out in the letter", "the reasons given", "the Respondent's case", "as previously indicated", "the matters raised" and "see the statement" all fail. State the substance in the document; the bundle or page reference follows as a **pin**, never as the content. `[B/12]` alone identifies nothing. A cross-reference to an earlier paragraph of the same document is fine.

## The six axes

| Axis | Question every reference must answer on the page |
|---|---|
| WHO | Who did it, said it or decided it? Named: not "he", "they", "officers", and not a bare passive ("was arrested": by whom?) |
| WHAT | Which document, event or decision exactly? Not "the documents", "the above", "the said", "the same" |
| WHEN | A date, or a bracket ("between X and Y"). Not "subsequently", "at the material time", "recently", "that night". A bare year is not a date |
| WHERE | A named place: address, court, station, prison. Not "the property", "the premises", "the scene" |
| WHY | The reason, rule or authority for any characterisation ("unlawful", "disproportionate", "failed to"), in the same sentence |
| HOW | The means and source: how a thing was known, obtained, served or communicated. Not a bare "became aware" or "obtained" |

Only the axes that matter to the reference apply. A judge's name needs no WHY; a submission that a decision was irrational does. This is judgment, not box-ticking, but the default holds: if a reader would have to ask the question, the line fails.

## Step 1: run the locator

```bash
python3 scripts/fivewh.py check "<document.docx|.md|.txt|.pdf|.rtf>"
python3 scripts/fivewh.py check "<document>" --json
python3 scripts/fivewh.py check -            # text on standard input
python3 scripts/fivewh.py selftest
```

Exit status: **0** no flags and no open markers; **1** flags or open `[5WH: …]` markers; **2** the document could not be read, so **nothing was checked**. On exit 2 say so plainly and never report the document as clear. A scanned PDF needs OCR first; a Pages file must be exported to .docx.

The script reads `.docx` body text, footnotes and endnotes. It skips headings (Word heading styles, Markdown `#` lines, and short all-capitals or title-case lines without closing punctuation) and quoted matter of 12 characters or more. Flags are reported by **block** number, which counts every non-empty paragraph including headings, so it will not match the document's own paragraph numbers. Locate each flag by the text quoted with it.

## Step 2: read every paragraph yourself

The script is a **locator**: it finds candidates by pattern. It misses what patterns cannot see, such as a bare "the Applicant's account", an unexplained acronym, a quotation with no speaker or date, or two different letters both called "the letter". Read every paragraph against the six axes whatever the script printed. **"No pattern flags" is not a finding that the document passes**, and must never be reported as one.

## Step 3: deal with every flag

"Evidence" means the documents the lawyer has supplied in this task. If none have been supplied, insert nothing: list the questions instead.

Give every flag one of three dispositions and report them all:

1. **Filled.** Add the missing W from the evidence, and report the source document and page for each date, actor or place inserted. Never infer one. An invented anchor in a document put before a court misleads it.
2. **Marker.** Where the evidence is silent, leave `[5WH: when? (not in evidence)]` (or who, where, why, how, what), highlighted, and put the question to the lawyer. A visible gap beats an invented anchor. The script counts open markers and exits 1 until they are resolved, and it stops flagging the axis a marker already asks about.
3. **False flag.** The reference is already clear, or the pattern misfired. Give the reason in one line.

Rules for the fix:

- Move the full identification to the **first** mention; later mentions use the short form. Do not repeat the full anchor every time.
- Replace "as set out in…" phrasing with what the source says, and put the pin after it.
- **Never** alter quoted matter or citations to clear a flag.
- **Never** add a year, a "by", an "under" or a place name just to silence the script. Each anchor must be true and sourced.

Re-run after the fixes. The goal is that every flag has a disposition, not that the script prints nothing.

## Where it sits

Draft → **5WH** → the usual proofreading, authority checks and citation review. It applies to every pleading. Advices and letters to a court or opponent take the same discipline whenever they state facts.

## Limits

- The checks are English-language patterns. They miss some failures and raise some false flags. Every flag is a question for the reader, not a finding.
- First mentions are checked only for a fixed list of event and document nouns (hearing, letter, warrant, decision, interview and similar). Once a noun is introduced, later uses of the same noun count as introduced: **the script cannot tell two different letters apart.**
- Capitalised terms are checked only where the noun is on that list (for example "the Warrant", "the Decision Letter"). Party labels such as "the Applicant" or "the Lease" are not checked.
- A date anywhere in the sentence anchors every listed noun in that sentence, even if the date belongs to something else.
- Single quotation marks written as straight `'` are not treated as quotations, because they cannot be told apart from apostrophes.
- PDF text is split on blank lines, so columned or hard-wrapped PDFs give rough blocks. Prefer the source `.docx`.
- The script never supplies a missing fact and cannot tell whether an anchor is true.
