# Testing — source-walk v1.0.0

Figures are from runs on 2 December 2026 (macOS; Python, PyMuPDF and RapidFuzz versions: 3.14.3 1.27.2.2 3.14.5). The four test scripts were run from a fresh unzip of the distributed archive with `HOME` pointed at an empty directory.

## Source walk — `python3 scripts/test_source_walk.py`

**PASS.** Generates the invented sample, runs `walk.py` end to end into a temporary folder, and checks the finished PDF:

- one page per citation plus the cover (9 citations, 10 pages);
- the quote that runs across a page break is shown as two crops ("part 2 of 2") and highlighted on both;
- the unlocated citation's page has no highlight and says "Not located";
- on every page whose citation was found, the highlighted words equal the quote, word for word;
- a draft edited after compiling (even with every quote unchanged) is refused; a walk without the authorities bundle the draft was compiled against is refused; an anchor without `q=` is refused, not dropped.

Expected grounding report for the sample: **9 anchors: 7 located, 0 approx, 1 unlocated; 1 ambiguous** (the ambiguous "personal space" and the unlocated paragraph 6 are deliberate).

## Matching — `python3 scripts/test_matching.py`

**PASS.** A quote is not matched across an image-only page; a superscript digit is not matched exactly by an ordinary digit; a source holding only part of the quote is not a fuzzy match; a quote with one typo is still `approx`; body text reading "Page 2 of 2" stays searchable while the builder's own stamp is removed.

## Grounding and provenance — `test_grounding.py`, `test_provenance.py`

**PASS.** Shared with `linked-pleading`: a `page=` hint never reorders the page stream; a quote found in several places is reported with its count; an absent quote stays unlocated; every source page maps to the right bundle page.

## Real-world runs

Run on two private drafts, whose contents are not reproduced here: a 181-citation article against a 30-source bundle (181 pages plus cover; 180 located, 1 ambiguous, 0 unlocated), and a 170-citation speaking note against a hearing bundle and an authorities bundle (an earlier version of the same builder). After both rounds of fixes below, the current 171-citation version of the article, rebuilt from its sources, grounds 171 located, 0 approx (the linked-pleading 1.0.0 compiler: 169 located, 2 approx at page breaks).

## Not tested

Windows and Linux; right-to-left scripts; landscape source pages wider than they are tall (they are scaled to the crop width, so small print stays small).

## Adversarial review, round 1, 2 December 2026

An independent model (OpenAI Codex) was asked where the pack prints a wrong or misleading page and to prove each finding by running it. It reported twelve. All were reproduced and fixed, and each reproduction was rerun against the fixed code:

| Finding | Now |
|---|---|
| Draft edited with quotes unchanged printed against old pins | refused (draft fingerprint) |
| Different or missing authorities bundle at print time | refused (bundle fingerprints) |
| `walk.py --config` built from the config's folder, not the sources | builds from the sources with the config applied |
| A title substring beat an exact source id | exact id, then label, then title; ties refused |
| With no `src=`, a quote stitched from the end of one document and the start of the next | each source searched on its own: unlocated |
| Page-stamp handling dropped body lines reading "Page 2 of 99" and missed a stamp merged into a body line | stamp removed by font, size, text and position at extraction |
| Outputs on top of inputs or of each other | refused before anything is written |
| Rotated page printed sideways, highlight on blank paper | rotation removed in a working copy |
| A tall quote cut off | crop grows to hold every highlighted line |
| Visible annotation missing from the crop | annotations baked in |
| Blank line inside a quote, or anchors on their own line | anchors found before splitting into paragraphs |
| Anchor without `q=` dropped; `]]` inside a quote ended the anchor | refused; quote-aware anchor pattern |

The review also exposed a fuzzy-matching fault: a source shorter than the quote scored 100% on a fragment of it and was reported `approx`. An approximate match must now cover at least 90% of the quote's length and is scored on the whole matched window.

## Adversarial review, round 2, 2 December 2026

The same reviewer was given the fixed pack and the round-1 fixtures and asked for new defects only. It reported ten; all were reproduced, fixed and rerun:

| Finding | Now |
|---|---|
| Output written into a source named only in a config, or inside a generated bundle | config sources counted as inputs; no output inside a `.lbundle` |
| Recompiling after `bundle.pdf` was swapped issued pins from the old geometry | compiler checks `bundle.pdf` against the build manifest |
| A quote matched across an image-only page | runs break at pages with no text layer |
| `q='… q="""X""" …'` parsed as `X`; an unclosed anchor dropped | left-to-right attribute parser; unreadable anchors stop the build |
| `102` matched `10²` exactly | superscripts and subscripts kept |
| Partial quote in sideways text highlighted the whole line | vertical lines keep each character's own box |
| A sub-paragraph in a new section inherited the last section's paragraph | headings reset the paragraph context |
| A real "Page 2 of 2" footer dropped from an unpaginated bundle | stamp removed only when the builder drew one, and only if centred |
| A rejected fuzzy fragment hid a qualifying window | fuzzy search tried per run and per page |
| Walk printed without `--auth` when all authority pins were unlocated | refused whenever the draft was compiled with authorities |
