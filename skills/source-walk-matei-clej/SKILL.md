---
name: source-walk
description: "Printable source check for a legal draft: one A4 page per citation. The top third shows the passage of the draft carrying the citation, the cited words in black and the rest in grey; the lower two-thirds show the cited page of the source bundle itself, cropped round the quoted words, which are highlighted from the PDF text layer. A quote across a page break is shown on both pages. Every quote is first checked against the bundle and reported located, approx, ambiguous or unlocated; an unlocated quote gets a page saying so and no highlight, and a cover page lists every citation that is not an exact, unique match. For reading a skeleton, speaking note, advice, evidence summary or article on paper or an e-ink tablet, or handing a reviewer a draft to check page by page. Triggers: 'source walk', 'one page per citation', 'print the note with its sources', 'check every quote against the bundle'."
license: MIT
compatibility: "Python 3.10+ with PyMuPDF 1.24 or later (AGPL-3.0, installed by the user, not bundled) and rapidfuzz. Optional: LibreOffice for .docx/.rtf/.odt sources, OCRmyPDF for scanned pages. No browser, no network."
metadata:
  author: "Matei Clej"
  version: "1.0.0"
---

# Source walk: a draft, one citation per page, each beside its source

A draft says the report says X. The source walk prints that sentence at the top of a page and the page of the report where it says X underneath, with the words highlighted. It does this for every citation in the draft, in order, so the reader can walk the whole document against its sources without a screen, a viewer or a second window.

## What a page looks like

- **Top third:** the section heading in small grey type; for a sub-paragraph, the lead-in of its parent paragraph; the sub-paragraphs either side in grey; the current passage with the words the citation supports in **bold black** and the rest of the paragraph in grey.
- **Divider and caption:** `SOURCE:` and the citation's label (e.g. `Expert §4`), the bundle page, and its status in colour: `LOCATED`, `APPROX 93%`, `AMBIGUOUS: found in 2 places, one shown`, or `UNLOCATED`. On the right: the paragraph and `citation n of N`.
- **Lower two-thirds:** the bundle page as it is (rendered from the PDF, never re-typeset), cropped round the quote, with each quoted line highlighted and underlined. A quote that crosses a page break shows both pages, one above the other. An authorities anchor (`bundle=auth`) shows the authorities bundle page.
- **Footer:** the title given with `--title`, and the page number.
- **Cover page:** the grounding figures and a table of every citation that is not an exact, unique match. `--no-cover` leaves it out.

## What it guarantees, and what it does not

1. **The source is never reconstructed.** The crop is the bundle page itself, so fonts, line breaks and page breaks are the source's own. Visible annotations (sticky notes, typed corrections, stamps) are baked in, and a page carrying a `/Rotate` is shown the way a reader sees it.
2. **Highlights are coordinates from the text layer**, not a search on the rendered image. The crop is always large enough to hold every highlighted line; a long quote is shown smaller rather than cut off. The test suite reads the words under the highlights back out of the finished PDF and checks they are the quote, word for word.
3. **Nothing is highlighted that was not found.** An unlocated quote gets a page that says "Not located", with the quoted words and the reason, and no crop. Each source is searched on its own, and a quote may cross a page break only between consecutive pages that both carry text, so a quote is never stitched together across two documents or across a scanned page that cannot be read. An approximate match must cover the whole quote, not a fragment of it. Superscript and subscript characters are kept as they are, so `102` never matches `10²` exactly.
4. **The pins must belong to this draft and these PDFs.** The compiler records a fingerprint (SHA-256) of the draft, the bundle and the authorities bundle. If any of them has changed since compiling, or the authorities bundle is missing, the build stops and says so, rather than printing a source under the wrong passage. The compiler also checks that `bundle.pdf` is the PDF the bundle was built from. An anchor without `q=`, or one that is not closed or cannot be read, stops the build too; it is never dropped silently.
5. **Outputs never overwrite inputs.** `scripts/walk.py` refuses, before writing anything, an output path that is a source, the draft, or another output.

It shows that the quoted words are in the bundle at that place. It does **not** show that they support the proposition. That is the reader's judgment, and the walk exists to make it quick.

## Rules for the agent

- **Quote, never paraphrase, inside `q`.** Copy the supporting words exactly from the source opened in the task. Never write a quote from memory or from a summary.
- **Fix the quote, never the matcher.** An `unlocated` or `approx` anchor means the quote departs from the source. Correct it to the source's words. Do not shorten it until something matches, and do not delete the anchor to clean the report.
- **Resolve every ambiguity.** Lengthen the quote, or add `page=`, until it matches one place.
- **Report the grounding figures to the user as they are.** Name every unlocated, approx or ambiguous citation and its paragraph. Do not describe a draft as checked while any remains.
- **Never attach the nearest plausible quote.** Where no passage supports a proposition, leave it without an anchor and tell the user which propositions those are.
- **Keep the user's files where they are.** Sources are read, never modified. Give `--lbundle-out` a new path ending in `.lbundle`, never the user's own folder.
- **Confidentiality.** The scripts run locally and make no network calls. Documents the agent opens to write the quotes are sent to the model's provider. The walk reproduces pages of the bundle, so treat it as you would the bundle itself (privilege, anonymity of children and complainants, reporting restrictions).

## Prerequisites

```bash
python3 -m pip install "pymupdf>=1.24" rapidfuzz      # required
# optional: LibreOffice (for .docx/.rtf/.odt sources), ocrmypdf (scanned pages)
```

If LibreOffice is absent, pass PDFs. If `ocrmypdf` is absent, pages without a text layer stay unsearchable and quotes from them report `unlocated`. Set `LINKED_PLEADING_SOFFICE` to the `soffice` binary if it is not on the PATH.

## Workflow

```bash
# One shot: build the bundle, ground the draft (prints the report), print the walk.
python3 scripts/walk.py <sources|case.lbundle> <draft.lplead> \
    [--auth <auth sources|auth.lbundle>] [--config bundle.json] \
    [--lbundle-out case.lbundle] [--out draft_SOURCE_WALK.pdf] [--title "R v X: skeleton, with sources"]
```

Or step by step:

```bash
python3 scripts/build_lbundle.py <sources> --out case.lbundle [--config bundle.json]
python3 scripts/compile_pleading.py draft.lplead case.lbundle [--auth auth.lbundle]   # read the report
python3 scripts/source_walk.py draft.lplead case.lbundle walk.pdf [--auth auth.lbundle] [--title "..."]
```

`<sources>` is a folder of documents, a `filelist.txt` (one path per line, in bundle order), a `bundle.json` config (stable ids, labels, titles, dates, index heading; fields listed at the top of `scripts/build_lbundle.py`), or a built `.lbundle`. The bundle gets an index page and a "Page X of Y" stamp; the stamp is left out of the text layer (only the stamp the builder drew, identified by its font, size, text and position; the same words in a document are kept, and with `--no-paginate` nothing is removed), so a quote across a page break is still found.

### Writing the draft (`.lplead`)

Plain text. Blank lines separate paragraphs. Each proposition ends in one or more anchors carrying the **verbatim** source words. The full grammar is in `references/FORMAT.md`.

```
# B. Prison conditions

3. The expert evidence on conditions is in two parts.

a. The detainee has about 2.5 square metres of personal space.[[cite: src=expert
q="approximately 2.5 square metres of personal space" loc="Expert §4"]]
```

| Attribute | Meaning |
|---|---|
| `q` | Required. The verbatim quote. Triple quotes (`q="""…"""`) if it contains quotation marks. |
| `src` | Source id, label or part of its title (an exact id wins over a label, a label over a title; a tie is refused). Restricts the search to that source. |
| `loc` | The label printed in the caption, e.g. `para 42`, `HB p.35`. |
| `page` | Bundle page hint. Chooses between several matches; never restricts the search. |
| `bundle` | `auth` grounds the anchor against the authorities bundle (`--auth`). |

How the walk reads the layout: a line starting `#` is a section heading (it becomes a bookmark); `N.` starts a numbered paragraph; `a.` or `(a)` after a numbered paragraph is a sub-paragraph, printed with its parent's lead-in and its neighbours; anything else is a plain paragraph (articles, letters). Several anchors on one proposition each get their own page; the second and later pages repeat the proposition.

## Checks before telling the user it is done

- The grounding report shows no `unlocated`, `approx` or `ambiguous` anchor, or each one is named to the user with its paragraph and reason.
- The walk's page count is the number of citations plus one (the cover), or equal to it with `--no-cover`.
- Look at a few pages (render to PNG) before handing it over: one plain citation, one cross-page quote if any, one authority.
- The PDF exists at the path given to the user.

## Tests

```bash
python3 scripts/test_source_walk.py   # sample end to end; reads every highlight back; stale-draft refusal
python3 scripts/test_matching.py      # scans, superscripts, fragments, near misses, page stamp
python3 scripts/test_grounding.py     # page hints, ambiguity, absent quotes
python3 scripts/test_provenance.py    # every source page maps to the right bundle page
```

The invented sample (`assets/sample/sample.lplead`, sources from `scripts/make_sample.py`) has nine citations: seven located (one wrapped over three lines, one an authority, one across a page break, one in a plain unnumbered paragraph), one ambiguous and one unlocated, both deliberate. See `references/TESTING.md`.

## Files

| File | Role |
|---|---|
| `scripts/walk.py` | One-shot chain: bundle, ground, walk |
| `scripts/source_walk.py` | Compiled draft + bundle → the walk PDF |
| `scripts/compile_pleading.py` | `.lplead` + `.lbundle` → `pleading.json` + grounding report |
| `scripts/build_lbundle.py` | Sources → `case.lbundle` (conversion, OCR, geometry, provenance) |
| `scripts/bundle_builder.py` | Sources → one indexed, bookmarked, paginated PDF |
| `scripts/linked_pleading.py` | Normalisation, text-layer extraction, `locate_quote()` |
| `scripts/test_source_walk.py`, `scripts/test_matching.py`, `scripts/test_grounding.py`, `scripts/test_provenance.py` | Tests |
| `scripts/make_sample.py` | Writes the invented sample sources into `assets/sample/` |
| `assets/sample/sample.lplead` | The invented sample draft |
| `references/FORMAT.md` | The `.lbundle` and `.lplead` specification (shared with `linked-pleading`) |
| `references/TESTING.md` | What was tested, on what |
| `evals/evals.json` | Evaluation prompts with expectations |

The bundle and draft formats are the same as the `linked-pleading` skill's, so one `.lplead` and `.lbundle` serve both: the side-by-side viewer on screen, the source walk on paper.
