---
name: barristerise
description: "Rewrite a piece of legal prose so that it (1) carries no marks of AI drafting and (2) reads as English counsel's work, in the register its document type calls for. Strips the AI vocabulary cluster, stock phrases, mechanical connectives, the 'not X, but Y' frame, em-dash overuse, rhetorical-question clusters and uniform paragraphs; replaces American legal terms and spellings; puts submissions in counsel's voice; puts judgment pinpoints in the form [26]; and replaces timing adverbs with dates already in the material. A standard-library Python locator flags the surface patterns, skipping quoted matter; the agent then reads the text through for cadence, voice and generic statements. Never alters quotations, citations or prescribed wording, never invents a fact or a deadline, never changes the legal substance. Returns the rewritten text and a short change log. Use when the user says 'barristerise', 'de-AI this', 'make this sound like a barrister wrote it', 'scrub the AI tells', or 'put this in counsel's voice'."
license: CC-BY-4.0
compatibility: "Python 3.9+ (standard library only) for scripts/tells.py. .docx, .md and .txt read everywhere; .pdf needs pdftotext (poppler); .rtf/.doc need macOS textutil."
metadata:
  author: "Matei Clej"
  version: "1.0.0"
---

# barristerise: remove the AI tells, write in counsel's voice

One focused transform. The input is a piece of prose; the output is the same prose, rewritten so that it carries no marks of machine drafting and reads as the work of English counsel, in the register its document type calls for, with a short account of what changed.

It is a style transform, not a fresh advice. The law, the facts and the force of every submission stay as they were.

## Input

- A **file path** (.docx, .md, .txt; .pdf with pdftotext): read the file and work on its prose.
- **Inline text** pasted by the user: work on it directly.
- Nothing given: ask once, "Paste the text, or give me the file path."

## Reference files (read both at the start of every run)

1. `references/ai-tells.md`: the six founding rules, then the watchlists: vocabulary (A), stock phrases (B), structure (C), tone (D), legal-writing tells (E), plain-English replacements (F), the two-pass method (G).
2. `references/counsel-register.md`: submissions not opinions, the diplomatic scale, parties, roles and courts, American terms and their English equivalents, disposal and reasoning vocabulary, citation form, British spelling, register by document type, advice-writing discipline.

## Process

### Step 1: run the locator

```bash
python3 scripts/tells.py check <file>          # or: check - < text.txt
python3 scripts/tells.py check <file> --json
python3 scripts/tells.py check <file> --type advice   # submission | advice | letter | note
```

Exit 0 = no pattern flags, 1 = flags, 2 = NOT CHECKED (could not read the input, or an unsupported file type; say so and stop). Pass `--type` once the document type is known: in an advice, a letter or a note, first-person opinion is proper and is not flagged.

The locator blanks everything inside quotation marks (straight or curly, double or single, nested, and a quotation running over several paragraphs) before checking. An inch mark (6"), an elided year ('90s) and an apostrophe are not treated as quotation marks. Where the marks in a paragraph do not pair up, it raises one `quotes` flag and checks nothing else in that paragraph: read it by hand. An indented block quotation set out without quotation marks is checked like any other text. **Before acting on any flag, confirm that the flagged words are not quoted matter.**

It finds: AI vocabulary, stock phrases and announced conclusions, mechanical connectives at the start of a sentence, the "not merely X, but Y" and "not about X, but about Y" frames, more than one parenthetical dash in a paragraph, two or more questions in a paragraph, uniform paragraph length, personal-opinion verbs, "eventuality", "the operative deadline", "In short:", "must reach the court", plain-English replacements, timing adverbs with no date, American legal terms, American spellings, "judgement" for a court's decision, and "para 26" or "paragraph 26" written for a paragraph of a judgment. It skips names (Gray's Inn, Foster J, Foster & Co Ltd, Defense Distributed, Department of Defense), fixed terms (power of attorney and the attorney under it, foster carer, private fostering, last will and testament, defence of the realm) and a statement of truth.

**A flag is a trigger, not a verdict.** One "significant" is not a tell; three in a page may be. A word may be right in its context ("the landscape" of a planning appeal). Decide each flag on reading the sentence.

**No flags is not a pass.** The locator cannot hear cadence, voice drift, tricolons, signposting, teacher voice, editorialising, generic statements or the wrong register for the document. Those are found only by reading.

### Step 2: choose the register

Detect the document type and apply the matching register (`counsel-register.md` §8):

| Document | Register |
|---|---|
| Skeleton argument, grounds, speaking note | Full submission register. |
| Statement of case | Formal pleading register; prescribed wording (the statement of truth) verbatim. |
| Written advice | Counsel's own reasoned opinion, in the first person where natural ("In my opinion"); no submission formulas addressed to a court. |
| Attendance note, hearing note | Plain numbered narrative; remove the AI tells hard, no submission language. |
| Letter | Correspondence register: courteous, plain, substance first. |
| Email, internal note | Lightest touch. |

The AI tells, American usage and British spelling are fixed whatever the type; only the strength of the counsel's-voice changes varies. If the type is unclear, choose and say which in one line of the change log.

### Step 3: rewrite in two passes

1. **Sentence pass:** every locator flag, decided one by one; vocabulary, phrases, tone, American usage, register slips, spelling.
2. **Page pass:** read the whole text through as if aloud. Cadence, voice drift, structural symmetry, signposting and recaps, generic statements, the diplomatic register. If a paragraph is too smooth, recast it.

Then run the locator again on the rewrite and decide anything it still flags.

## Hard rails (these override the urge to remove the AI tells)

- **Never touch quoted matter or citations.** Quotations stay verbatim; case names, neutral citations, pinpoints and statutory references are reproduced exactly. Work on the prose around a quotation, never inside it. If a citation looks wrong, mark it `[VERIFY]`; never silently correct it. The one permitted change is the form of a **judgment** pinpoint written "para 26", which may become "[26]" (same paragraph, different notation). "Para 4" of a Schedule, Practice Direction, statement or pleading stays as it is.
- **Never invent a detail.** Rule 5 asks for specifics (the named witness, the dated event, the paragraph of the order). If the text is generic because the specific is missing, **flag it in the change log** ("paragraph 3 is generic: add the date of the order"); do not supply a fact the user has not given.
- **Preserve meaning and legal substance.** Do not change a submission, drop a qualifier, weaken or strengthen a modal verb, or move the legal position. A fact-bound qualifier ("on the present facts") is accuracy, not hedging: keep it. If a style fix would change the substance, leave the substance and note the tension.
- **Never alter prescribed wording.** A statement of truth, wording set by a rule, practice direction or statutory form, and model wording required by a regulator are reproduced exactly, whatever the locator flags.
- **Do not impose deadlines.** Replacing "as soon as possible" with a date means carrying across a date that exists in the material, or naming the step it must precede. If neither exists, keep the request as written (its urgency is part of its meaning) and flag it; do not make a date up.
- **British English throughout.** *judgment* for a court's decision.
- **Professional conduct.** Nothing in the rewrite may mislead a court or a reader, or reveal confidential material the original did not.

## Output

1. **The rewritten text**, ready to paste. If the input was a file and the user asks for it saved, write the cleaned copy beside the original with the suffix ` (barristerised)`; otherwise return it inline.
2. **A short change log**, grouped and not exhaustive. Lead with the register applied:

```
Register: full submission register (skeleton argument).

- AI tells cut: "delve into", "underscores the importance of", three "not X, but Y" frames, six em-dashes reduced to one.
- American usage: "I argue" to "it is submitted" (x2); "the trial court" to "the court below"; "plaintiff" to "claimant".
- Register: "I think" to "it is submitted"; "with respect" added to the criticism of the judge at paragraph 5.
- Spelling: defense to defence; judgement to judgment.
- Pinpoints: "para 26" to "[26]" (x3).
- Flagged for you: paragraph 3 is generic (add the date of the order); "[2024] EWHC 999" not checked [VERIFY].
```

Do not reproduce the watchlists or lecture. The user wants clean text and a quick account of what moved.

When the user asks for the text only (for example, when the pass runs as the last step of another drafting task), return the rewritten text without the change log. The hard rails apply the same way.

## Learning from the user's edits

If the user edits your rewrite to remove a habit you left in, or gives a rule ("never write 'operative deadline'"), offer to add it to the right reference file: a pattern to `references/ai-tells.md`, a register rule to `references/counsel-register.md`, and, where it is a fixed word or phrase, a pattern to `RULES` in `scripts/tells.py` with a test. Do not edit the files unasked.

## Limits

- **The locator works on surface patterns.** It misses tricolons, signposting, editorialising, teacher voice, generic statements and voice drift; the agent's read is the check, not the script's exit code.
- **It can flag legitimate uses**: a "landscape" in a planning case, a "paradigm case", a door that was "unlocked", "plaintiff" when describing American proceedings, a block quotation set out without quotation marks. It skips a capitalised word followed by another capitalised word as a likely name, so "Attorney Smith" or "the Defense Statement" can be missed; and it can miss an American term it does not list (it does not flag "discovery", "brief" or "holding", which have ordinary English senses).
- **Spelling rules are British (Oxford -ise usage is not flagged either way).** A document deliberately in American English is the wrong input.
- **It does not verify authorities.** Use a citation-checking tool or the primary source.
- **English and Welsh conventions.** Scottish, Northern Irish and other common-law usages differ in places (party names, court names, forms of address).
