# barristerise

Remove the marks of AI drafting from legal prose and put it in English counsel's voice, as an agent skill.

Machine-drafted legal writing is recognisable: *delve*, *robust*, *pivotal*; "It is important to note that"; "not merely procedural, but jurisdictional"; three em-dashes in a paragraph; "Moreover" at the head of every other sentence; "I think the trial court erred". `barristerise` rewrites the text so that none of that is left, in the register its document type calls for (skeleton argument, advice, attendance note, letter or email), and reports briefly what changed.

## What it does

- **Removes AI tells:** the vocabulary cluster, stock phrases and announced conclusions, mechanical connectives, the "not X, but Y" frame, em-dash overuse, rhetorical-question clusters, uniform paragraphs, signposting and recaps, editorialising, over-hedging.
- **Writes in counsel's voice:** submissions rather than opinions, the graduated "with respect" scale, English terms for parties, courts and disposals, `[26]` pinpoints, British spelling, *judgment*.
- **Plain English and dated timing:** *before* not *prior to*; a date already in the material, not "as soon as possible" (never an invented one).
- **Hard rails:** the agent is instructed to leave quotations, citations and prescribed wording (a statement of truth) as they are, to mark a doubtful citation `[VERIFY]` rather than correct it, to invent no facts (a generic passage is flagged for the lawyer to anchor), and to preserve the legal substance and every qualifier. These are instructions to a model, not guarantees: see **Limits**.

`scripts/tells.py` is a single Python 3 file using the standard library only. It blanks quoted matter, then flags the surface patterns paragraph by paragraph. It is a locator, not a verdict: the agent decides each flag in context and reads the whole text for what patterns cannot see. The watchlists the agent works from are in `references/`. The script runs on your own computer and makes no network calls. The rewrite is done by whichever model runs the skill; with a hosted model such as Claude, the text is sent to that model's provider.

## Limits

The script and the rewrite are different things, and only the script is enforced in code.

- **Enforced in code:** `scripts/tells.py` blanks quoted matter before it checks anything, so it never flags words inside a quotation. The tests in `scripts/tests/` and the mutation run in `references/TESTING.md` show that it does this. The script reads and reports; it never edits your text.
- **Instructed, not guaranteed:** the rewrite is done by the model running the skill. No model can be guaranteed not to alter a quotation, misstate a citation or introduce an error. The hard rails reduce that risk; they do not remove it.
- **The lawyer remains responsible.** Check every quotation, citation and authority in the output against the source before the document is used, as you would for any AI-assisted work.

## Install

Copy the folder into your skills directory, e.g. `~/.claude/skills/barristerise/`. Nothing else is needed for `.docx`, `.md` and `.txt`. PDFs need `pdftotext` (poppler); `.rtf` and `.doc` need macOS `textutil`.

```bash
python3 scripts/tells.py check draft.docx          # 0 = no flags, 1 = flags, 2 = not read
python3 scripts/tells.py check draft.docx --json
python3 scripts/tells.py check advice.docx --type advice   # submission | advice | letter | note
python3 scripts/tells.py check - < draft.txt
python3 scripts/tells.py selftest
```

## Example

> Moreover, I think the trial court erred. It is important to note that the defense was not merely procedural, but went to jurisdiction — a pivotal point — as the judge accepted at para 26. Please confirm your instructions as soon as possible.

becomes, in submission register:

> It is submitted that the judge below erred. The defence was procedural, but it also went to jurisdiction, as the judge accepted at [26]. Please confirm your instructions as soon as possible.

"Not merely procedural" carried meaning (the defence was both), so it is kept in plain form. The change log notes that the text gives no date for the instructions, so none was invented and the urgency stays.

## Tests

```bash
python3 scripts/tests/test_tells.py
```

See `references/TESTING.md`.

## Licence

CC BY 4.0. See `LICENSE`.
