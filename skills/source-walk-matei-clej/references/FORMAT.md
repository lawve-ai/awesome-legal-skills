# Linked Pleading — format specification (`lp/1.0`)

Two formats lock a pleading to its source bundle: **`.lbundle`** (the faithful
source bundle + geometry) and **`.lplead`** (the pleading + verbatim source
pins). Any drafting skill can target the `.lplead` authoring format; the viewer
and compiler own everything else.

`FORMAT_VERSION = "lp/1.0"` — stamped into `manifest.json`, `textlayer.json`
(`formatVersion`) and the compiled `pleading.json`. Bump on any breaking change
to the field shapes below.

All bounding boxes are **`[x0, y0, x1, y1]` as fractions 0..1 of the displayed
page** (top-left origin, page rotation already applied). This makes overlays
renderer-independent: multiply by the rendered page's pixel width/height and the
box lands on the exact words at any zoom.

---

> In this pack the same files feed `source_walk.py`. Where this specification mentions "the viewer", it means the side-by-side viewer of the companion `linked-pleading` skill, which is not included here; the source walk reads `pleading.json`, `bundle.pdf` and the geometry in the same way. This pack's compiler also writes `draftSha256`, `bundleSha256` and `authSha256` into `pleading.json`; `source_walk.py` refuses to print when they do not match the files it is given. In `textlayer.json`, a character on a vertical or sideways line carries its own y extent as two further numbers (`[c, x0, x1, y0, y1]`); `manifest.json` records `paginated`.

## Contents

- [`.lbundle` — Linked Bundle (a directory; zip-able)](#lbundle--linked-bundle-a-directory-zip-able)
  - [`manifest.json`](#manifestjson)
  - [`sources.json` — array, one per source document](#sourcesjson--array-one-per-source-document)
  - [`pagemap.json` — bundle page → source provenance](#pagemapjson--bundle-page--source-provenance)
  - [`textlayer.json` — the accuracy substrate](#textlayerjson--the-accuracy-substrate)
- [`.lplead` — Linked Pleading](#lplead--linked-pleading)
  - [Authoring layer (`*.lplead`)](#authoring-layer-lplead)
  - [Compiled layer (`pleading.json`)](#compiled-layer-pleadingjson)
  - [Matching semantics (`locate_quote`)](#matching-semantics-locate_quote)
- [Invariants (do not break without bumping `FORMAT_VERSION`)](#invariants-do-not-break-without-bumping-format_version)
- [Citation classes (colour coding)](#citation-classes-colour-coding)

## `.lbundle` — Linked Bundle (a directory; zip-able)

```
case.lbundle/
  bundle.pdf       faithful, paginated, bookmarked PDF (index, bookmarks, Page X of Y)
  manifest.json    formatVersion, title, page count, OCR flag, bundle sha256
  sources.json     provenance, one entry per source, with page range in bundle
  pagemap.json     bundle-page (1-indexed) -> {sourceId, sourcePageIndex, label}
  textlayer.json   per-page character geometry (the accuracy substrate)
```

**Fidelity rules baked into `build_lbundle.py`:**

- Native PDFs — pages copied as they are; the only mark added is a small
  "Page X of Y" stamp in the bottom margin (`--no-paginate` leaves it off).
- `.docx` / `.rtf` / `.doc` / `.odt` / … — converted via LibreOffice
  (`office_to_pdf` / `soffice`); that render is canonical.
- Image-only / scanned PDFs — `ocrmypdf` adds an **invisible** text layer; the
  image is untouched (faithful) but spans become locatable. `manifest.ocr=true`
  when any page was OCR'd.
- The final, assembled `bundle.pdf` is the single source of truth: geometry in
  `textlayer.json` is extracted from *it*, after assembly, so page numbers and
  coordinates always agree with what the viewer paints.

### `manifest.json`

```json
{
  "formatVersion": "lp/1.0",
  "bundleTitle": "BUNDLE OF SOURCE MATERIAL",
  "bundleDate": "",
  "caseRef": "",
  "pageCount": 3,
  "ocr": true,            // OCR was REQUESTED for this build
  "ocrApplied": false,    // at least one file was actually OCR'd successfully
  "ocrFailures": [],      // basenames whose OCR was requested but failed
  "bundleSha256": "4c28a8bf…"
}
```

`ocr` records the request; `ocrApplied` / `ocrFailures` record the result. A
file listed in `ocrFailures` has no text layer, so quotes on its pages report
`unlocated` for that reason — not because the quote was wrong. Source `id`s are
validated unique at build time; a collision is a hard build error.

### `sources.json` — array, one per source document

```json
[
  {
    "id": "expert-report",     // stable slug; the `src=` anchor target
    "label": "1",              // tab label in the bundle index
    "title": "expert report",
    "date": null,
    "origFile": "expert_report.docx",
    "format": "docx",
    "sha256": "197d34e6…",     // of the ORIGINAL source file
    "startPage": 3,            // 1-indexed, inclusive, into bundle.pdf
    "endPage": 3
  }
]
```

`src=` in an `.lplead` anchor resolves against a source by, in order: `id`,
`label`, then a substring of `title`. When matched, quote search is restricted to
that source's `[startPage, endPage]` — the main guard against a quote matching
the same words in the wrong document. A `src=` that resolves to **no** source is
**not** widened to the whole bundle (that could highlight the wrong document):
the anchor is forced `unlocated` with a `reason`, so a typo'd `src=` fails loudly
rather than mis-highlighting.

### `pagemap.json` — bundle page → source provenance

```json
{
  "2": {"sourceId": "authority-extract", "sourcePageIndex": 0, "pageLabel": "1/1"},
  "3": {"sourceId": "expert-report",     "sourcePageIndex": 0, "pageLabel": "2/1"}
}
```

Keys are bundle page numbers (1-indexed; page 1 is typically the cover/index).
`sourcePageIndex` is 0-indexed within the source; `pageLabel` is human-facing.

### `textlayer.json` — the accuracy substrate

```json
{
  "formatVersion": "lp/1.0",
  "pages": [
    {
      "page": 1,            // 1-indexed bundle page
      "width": 595.0,       // PDF points, post-rotation
      "height": 842.0,
      "rotation": 0,
      "blocks": [
        {
          "bbox": [x0, y0, x1, y1],     // paragraph box (fractions) -> faint outline
          "lines": [
            { "spans": [
                { "text": "…", "bbox": [x0,y0,x1,y1] }
            ] }
          ]
        }
      ]
    }
  ]
}
```

Produced by `extract_textlayer()` from PyMuPDF `rawdict`, per character, with
rotation applied and coordinates normalised to fractions. The compiler folds this
into a per-page normalised character stream (NFKC, collapsed whitespace,
de-hyphenated line breaks, unified quotes/dashes/ligatures) so a human-typed
quote can match text that wraps lines or uses typographic variants — while the
returned bboxes still point at the original glyphs.

---

## `.lplead` — Linked Pleading

Two layers: an **authoring** layer that drafting skills emit (Markdown-flavoured,
LLM-friendly), and a **compiled** layer (`pleading.json`) the compiler produces.

### Authoring layer (`*.lplead`)

Ordinary prose. A proposition is grounded by appending one or more inline
anchors carrying the **verbatim** supporting words:

```
2. As to time served, the applicant has to date served fourteen months of the
sentence imposed.[[cite: src=expert-report q="The applicant has to date served
fourteen months of the sentence imposed" loc="§42" page=12]]
```

Anchor attributes (inside `[[cite: … ]]`):

| attr   | required | meaning |
|--------|----------|---------|
| `q`    | **yes**  | the verbatim quote — the pin. This is what gets located. |
| `src`  | no       | source `id` / `label` / title-substring; restricts the search. |
| `loc`  | no       | human label shown in the UI (e.g. `§42`, `Smith §18`). |
| `page` | no       | 1-indexed bundle-page hint; when the quote matches more than one place, the occurrence nearest the hinted page wins. Never restricts the search and never reorders pages (cross-page matching depends on reading order). |
| `bundle` | no     | `auth` grounds the anchor against the AUTHORITIES bundle (`compile --auth <auth.lbundle>`); anything else (or absent) means the main bundle. `src=` then resolves against that bundle's sources. `bundle=auth` with no `--auth` supplied is forced `unlocated` with a reason — never silently grounded against the record. |

Values may be `"double"`, `'single'`, or bare-quoted. Multiple `[[cite:]]` may
follow one proposition (separated only by whitespace) — they group into that
proposition's anchor list and render as chips. The proposition's *text* is the
trailing sentence preceding the anchor group (sentence boundaries respect `.;:!?`
and never cross a blank line).

Markdown niceties: a line that is only `#…` heading text renders as a bold
heading; blank lines are paragraph breaks. The compiler also classes paragraphs
for indentation: one starting `N. ` gets `lp-num` (hanging indent — the number
sits at the margin, wrapped lines align under the text) and one starting `a. `
gets `lp-sub` (one level deeper); the leaders sit outside any `prop` span, so
the prefix match never touches anchored text.

**Authoring discipline (this is the contract that makes it accurate):** `q` must
be an exact span of the source. If the source wraps lines, hyphenates, or uses
ligatures/curly quotes, type it naturally — normalisation handles those. But do
**not** paraphrase inside `q`; a paraphrase will come back `unlocated` (correctly)
and must be fixed by quoting the source, not by loosening the matcher.

### Compiled layer (`pleading.json`)

Emitted by `compile_pleading.py`. Read directly by the viewer.

```json
{
  "formatVersion": "lp/1.0",
  "bundleRef": "sample.lbundle",
  "authBundleRef": null,             // basename of the authorities .lbundle, if compiled with --auth
  "title": "sample",
  "html": "<p>…<span class=\"prop\" id=\"prop-0\" data-i=\"0\">…</span><sup class=\"cite\" data-i=\"0\">[§2]</sup>…</p>",
  "propositions": [
    {
      "ordinal": 0,
      "text": "As to time served, …",
      "anchors": [
        {
          "src": "expert-report",
          "quote": "The applicant has to date served fourteen months of the sentence imposed",
          "loc": "§2",
          "page": 3,                 // primary (first) bundle page of the match
          "status": "located",       // located | approx | unlocated
          "confidence": 100.0,       // 100 exact; fuzzy score for approx; 0 unlocated
          "occurrences": 1,          // exact matches in the candidate range; >1 = ambiguous (0 for approx/unlocated)
          "bundle": "main",          // main | auth — which bundle (and viewer pane) the pin lives in
          "spanBboxes": [[x0,y0,x1,y1], …],  // PRIMARY page's bright highlight (one box/line)
          "blockBbox": [x0,y0,x1,y1],        // PRIMARY page's faint outline; null if unlocated
          "pageSpans": [                     // per-page spans, reading order; >1 ⇒ spans a page break
            {"page": 3, "spanBboxes": [[…]], "blockBbox": [x0,y0,x1,y1]}
          ]
        }
      ]
    }
  ],
  "report": {
    "counts": {"located": 4, "approx": 0, "unlocated": 1, "ambiguous": 0},
    "items": [ {"ordinal": 4, "status": "unlocated", "confidence": 0.0,
                "src": "expert", "loc": "§99", "page": null,
                "quote": "first 80 chars of the quote…"} ]
  }
}
```

The left-pane HTML closes each `<span class="prop">` **before** its `<sup
class="cite">` marker (the cite begins exactly where the proposition ends), so
propositions are well-formed and independently selectable. An `unlocated` anchor
carries no `spanBboxes`/`blockBbox` — the viewer selects the proposition but
draws no highlight, and the anchor is listed in `report.items` for the user to
fix. An anchor forced `unlocated` because its `src=` did not resolve also carries
a `reason` string (present on both the anchor and its `report.items` entry).

An `approx` anchor carries `spanBboxes`, but the viewer renders them in a
**distinct dashed/amber style** (not the solid highlight of a `located` pin) — a
fuzzy near-miss must never read as a verified verbatim quote.

### Matching semantics (`locate_quote`)

Candidate pages are concatenated into **one stream** before matching, so a quote
that wraps a page break is found and resolved to a multi-entry `pageSpans`
(each page carrying only its own bboxes — a cross-page match is never drawn on the
wrong page). The viewer jumps to the first page and draws the continuation when
you page forward; the chip shows `pp.X–Y` for a spanning match.

Candidate pages are always streamed in **reading order** — the `page=` hint
never reorders them (it used to, which silently broke cross-page matching
whenever a hint was given).

1. **Exact** match of the normalised quote in the combined candidate stream
   → `status: located`, `confidence: 100`. The exact pass finds **every**
   (non-overlapping) occurrence and records the count as `occurrences`. With
   more than one, the match is **ambiguous**: the occurrence nearest the
   `page=` hint wins (first in reading order if no hint), the anchor is counted
   under `report.counts.ambiguous`, and the report tells the user to add
   `page=` or lengthen the quote — never a silent first-match.
2. Else **fuzzy** partial-ratio over a sliding window; above
   `fuzzy_threshold` (default 92.0) → `status: approx` with the score as
   `confidence`. Treat `approx` as "verify the quote" — it is a near-miss, not a
   guarantee.
3. Else → `status: unlocated`, `confidence: 0`. **No fabricated highlight, ever.**

Matched character refs map back to span bboxes (one per line the quote spans) and
the enclosing block bbox, both as page fractions.

---

## Invariants (do not break without bumping `FORMAT_VERSION`)

- bboxes are page-fraction `[x0,y0,x1,y1]`, rotation applied.
- `textlayer.json` geometry is extracted from the final assembled `bundle.pdf`,
  not from individual sources.
- Source page ranges must tile the bundle contiguously after the front matter
  (no divider pages / re-pagination). The build asserts this and fails loudly if
  the bundle layout ever stops being contiguous, rather than emitting
  provenance that points at the wrong pages. (`tests/test_provenance.py`.)
- An anchor that is not located gets no highlight; it is surfaced in the report.
- `bundle.pdf` is rendered as-is by the viewer; text is never re-typeset.

## Citation classes (colour coding)

Optional sidecar `<pleading stem>.classes.json` beside the `.lplead`. When present, every citation marker is rendered as one coloured chip per anchor, with a "Citation key" legend (with counts) at the top of the left pane.

```json
{"classes": {"finding": {"label": "Judgment findings", "color": "#b3261e", "primary": true},
             "ours": {"label": "Appellant's pleadings", "color": "#7b3fa0"},
             "repetition": {"label": "Repetition — primary source exists", "color": "#c2185b"}},
 "ranges": [{"bundle": "main", "from": 40, "to": 58, "class": "finding", "offset": 1}],
 "repetition": {"class": "repetition", "pleading_classes": ["ours", "theirs"]}}
```

- `ranges` map source page numbers to a class; `offset` converts to viewer pages (e.g. cover page = +1). `bundle` is `main` or `auth`.
- An anchor's own `class=` attribute overrides the map.
- **Repetition check:** an anchor resolved to a page in a `pleading_classes` range, whose quote also occurs on a page of a `primary` class, is re-classed `repetition` and printed in the report with the primary page to cite instead.
