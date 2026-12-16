---
name: linked-pleading
description: "Side-by-side verification viewer for legal drafts. Locks a pleading, skeleton argument, advice or evidence summary to its source bundle: the draft on the left, the real bundle PDF on the right (rendered as it is, never re-typeset), and an optional third pane for the authorities bundle. Every proposition carries a verbatim quote of the source it rests on; the compiler finds each quote in the PDF text layer and reports it located, approx (fuzzy), ambiguous (matches more than one place) or unlocated. Nothing unlocated is ever given a highlight. Prev/Next walks the propositions, jumping the bundle to the cited page and highlighting the exact words. Output is a local app and one self-contained offline HTML file. Use to check a draft against its record before filing, to build an evidence summary pinned line by line to the evidence, or to hand a reviewer a draft they can verify. Triggers: 'side by side', 'linked pleading', 'pin the draft to the bundle', 'verify against the bundle'."
license: MIT
compatibility: "Python 3.10+ with PyMuPDF (AGPL-3.0, installed by the user, not bundled) and rapidfuzz. Optional: LibreOffice for .docx/.rtf/.odt sources, OCRmyPDF for scanned pages. Bundles PDF.js 6.5.438 with its JBIG2, JPEG 2000 and ICC decoders (Apache-2.0, BSD, MIT). Viewer needs a current browser (2024 or later) and works offline."
metadata:
  author: "Matei Clej"
  version: "1.0.0"
---

# Linked pleading: a draft locked to its source bundle

A draft says the report says X. This skill lets the reader see the page where the report says X, with the words highlighted, without leaving the draft.

It has two formats and a viewer.

- **`.lbundle`**: the source documents merged into one indexed, bookmarked, paginated PDF, plus the position of every character on every page.
- **`.lplead`**: the draft, in plain prose, where each proposition ends in an anchor carrying the **verbatim** words of the source it rests on.
- **Viewer**: the draft on the left; the bundle PDF on the right; an optional third pane for an authorities bundle, drawn in purple so a point of law is never mistaken for a point of fact. Prev/Next (or ←/→) walks the anchors. Each step turns the bundle to the cited page, outlines the paragraph and highlights the quoted words.

The full data contract is in `references/FORMAT.md`. Read it before writing an `.lplead`.

## What it guarantees, and what it does not

1. **The bundle is never reconstructed.** The viewer paints the PDF pages with PDF.js. Text is not extracted and re-flowed, so fonts, line breaks and page breaks are the source's own. The build adds an index page at the front and a small "Page X of Y" stamp in the bottom margin of each page (`--no-paginate` leaves the stamp off); it changes nothing else.
2. **Highlights are coordinates, not text.** Each box comes from the PDF's text layer, stored as fractions of the page, and is drawn over the page at any zoom.
3. **Every anchor is verified.** The compiler looks for the quote in the bundle. An exact match (after normalising whitespace, hyphenation, ligatures and quotation marks) is `located`. A high-threshold fuzzy match is `approx` and drawn differently. A quote that occurs in more than one place is `ambiguous` and reported. Anything else is `unlocated`, reported, and given no highlight.

It proves that the quoted words are in the bundle at that place. It does **not** prove that the words support the proposition. That judgment is the lawyer's, and the viewer exists to make it quick.

## Rules for the agent

- **Quote, never paraphrase, inside `q`.** Copy the supporting words exactly from the source opened in the task. Do not write a quote from memory or from a summary.
- **Fix the quote, never the matcher.** An `unlocated` or `approx` anchor means the quote departs from the source. Correct it to the source's words. Do not lower the fuzzy threshold, shorten the quote until something matches, or delete the anchor to clean the report.
- **Resolve every ambiguity.** Lengthen the quote or add `page=` until it matches one place.
- **Report the grounding figures to the user as they are.** If anything is unlocated, say which proposition and why. Do not describe a draft as verified while any anchor is unlocated, approx or ambiguous.
- **Keep the user's files where they are.** The source documents are read, never modified. Give `--out` a new path ending in `.lbundle`, never the user's own folder: the build rewrites an earlier `.lbundle` at that path in place and refuses any other non-empty directory.
- **Confidentiality.** The scripts and the viewer run on the user's machine and make no network calls. Documents the agent opens to write the quotes are sent to the model's provider. The self-contained HTML embeds the whole bundle, so treat that file as you would the bundle itself.

## Prerequisites

```bash
python3 -m pip install pymupdf rapidfuzz      # required
# optional: LibreOffice (for .docx/.rtf/.odt/… sources), ocrmypdf (scanned pages)
```

If LibreOffice is absent, pass PDFs. If `ocrmypdf` is absent, pages without a text layer stay unsearchable: the build records the failure in `manifest.json` and quotes from those pages report `unlocated`. Set `LINKED_PLEADING_SOFFICE` to the `soffice` binary if it is not on the PATH.

## Workflow

Run from the skill folder (or give full paths to the scripts).

```bash
# 1. Sources (a folder, one file, or a filelist.txt) -> case.lbundle
python3 scripts/build_lbundle.py <sources> --out case.lbundle [--config bundle.json]

# 2. Write the draft as <name>.lplead: prose, each proposition ending in
#    [[cite: src=<source id> q="verbatim words" loc="para 42"]]

# 3. Ground it. Read the report it prints.
python3 scripts/compile_pleading.py <name>.lplead case.lbundle [--auth auth.lbundle]

# 4. Build both viewers.
python3 scripts/make_viewer.py case.lbundle [--auth auth.lbundle] [--html-out <name>_LINKED.html]
#    -> case.lbundle/app/index.html       local app, for large bundles
#    -> <name>_LINKED.html                one self-contained file, opens offline

# 5. Open the local app (127.0.0.1 only; HTTP Range so large PDFs stream).
python3 scripts/serve.py case.lbundle [--port 8000] [--no-open]

# One shot: build if needed, compile, build the viewer, open it.
python3 scripts/linked.py <sources|case.lbundle> <name>.lplead [--auth <sources|auth.lbundle>] [--no-open]
```

`bundle.json` (optional) gives each source a stable `id`, `label`, `title` and `date`, and sets the heading of the index page (court, case reference, parties, bundle title). Its fields are listed at the top of `scripts/build_lbundle.py`. Without it, sources are taken in filename order and their ids are slugs of the filenames.

### The anchor

```
2. The applicant has served fourteen months of the sentence.[[cite: src=expert
q="has to date served fourteen months of the sentence imposed" loc="para 2"]]
```

| Attribute | Meaning |
|---|---|
| `q` | Required. The verbatim quote. Triple quotes (`q="""…"""`) for quotes containing quotation marks. |
| `src` | Source id, label or part of its title. Restricts the search to that source. |
| `loc` | The label shown to the reader, e.g. `para 42`. |
| `page` | Bundle page hint. Chooses between several matches; never restricts the search. |
| `bundle` | `auth` grounds the anchor against the authorities bundle. Without `--auth` it is reported unlocated. |

Several anchors may follow one proposition. The viewer then shows a progress bar under it and walks each passage in turn.

## Evidence summaries

The same machinery, used the other way round. The agent reads the evidence and writes a summary in which every line ends in an anchor quoting the words it summarises. The reviewer reads the summary alone, then switches the bundle pane on to check any line against its page.

```bash
python3 scripts/build_lbundle.py evidence.pdf --config bundle.json --out evidence.lbundle
python3 scripts/compile_pleading.py summary.lplead evidence.lbundle
python3 scripts/make_viewer.py evidence.lbundle --html-out summary_LINKED.html
```

One fact per proposition. Report allegations as allegations. Every line must come back `located`.

## Retrofitting a finished draft

Given a finished draft and its sources: build the bundle, then for each proposition open the source, copy the supporting words exactly, and add the anchor. Leave a proposition without an anchor where no passage supports it, and tell the user which ones those are. Do not attach the nearest plausible quote.

## Viewer controls

- **Prev / Next**, **← / →**: walk every anchor in order. A proposition with several passages is walked passage by passage before moving on.
- **Tab / Shift+Tab**: cycle the passages of the selected proposition.
- **Chips** under the title: the same anchors, clickable. `·×N` marks an ambiguous anchor; `⚖` marks an authority.
- **Bundle** and **Authorities** buttons: show or hide each PDF pane. Hide both to read the draft alone. A hidden pane is kept on the active page, so it is already in place when shown again.
- Each PDF pane has its own page and zoom controls, and **Fit**. The two PDF panes share a fit scale, so pages of the same size render at the same size.
- Header counts: located, approx, unlocated, ambiguous.

## Optional: colour-coded citation classes

A sidecar `<name>.classes.json` beside the `.lplead` colours each chip by the kind of source it cites (for example: findings in a judgment, our own pleadings, the other side's). It can also flag **repetition**: an anchor that cites a pleading for words that also appear in a primary source, with the primary page to cite instead. See the last section of `references/FORMAT.md`.

## Checks before telling the user it is done

- The grounding report shows no `unlocated`, `approx` or `ambiguous` anchor, or each one is named to the user with its reason.
- `manifest.json` shows no `ocrFailures`, or the user is told which sources could not be searched.
- The self-contained HTML exists at the path given to the user.

## Smoke test and tests

```bash
python3 examples/make_sources.py          # invented sample sources
python3 scripts/linked.py examples/sources examples/sample.lplead --auth examples/auth_sources --no-open
python3 tests/test_provenance.py          # every source page maps to the right bundle page
python3 tests/test_grounding.py           # page hints, ambiguity, absent quotes
```

The sample deliberately contains one unlocated quote and one ambiguous quote, so the expected report is 9 located, 1 unlocated, 1 ambiguous. See `references/TESTING.md`.

## Files

| File | Role |
|---|---|
| `scripts/linked_pleading.py` | Normalisation, text-layer extraction, `locate_quote()` |
| `scripts/bundle_builder.py` | Sources → one indexed, bookmarked, paginated PDF |
| `scripts/build_lbundle.py` | Sources → `case.lbundle` (conversion, OCR, geometry, provenance) |
| `scripts/compile_pleading.py` | `.lplead` + `.lbundle` → `pleading.json` + grounding report |
| `scripts/make_viewer.py` | → local app and self-contained HTML |
| `scripts/linked.py` | One-shot chain of the above |
| `scripts/serve.py` | Localhost server for the local app |
| `scripts/viewer/` | `index.html`, `styles.css`, `app.js`; `vendor/` holds PDF.js and its image decoders |
| `references/TESTING.md` | What was tested, on what, and what was not |
| `tests/` | `test_provenance.py`, `test_grounding.py` |
| `evals/evals.json` | Three evaluation prompts with expectations |
| `references/FORMAT.md` | The `.lbundle` and `.lplead` specification |
| `examples/` | Sample generator and `sample.lplead` |
