# Testing — linked-pleading v1.0.0

Figures are from runs on 24 and 25 November 2026 (macOS; Python 3.14.3; PyMuPDF 1.27.2.2; RapidFuzz 3.14.5; Google Chrome, headless). The two test scripts, the smoke test and the viewer checks were run from a fresh unzip of the distributed archive with `HOME` pointed at an empty directory. The scanned-page, citation-class and bundle-builder checks were run on the same Python code before the viewer was moved to PDF.js 6.5.438; that change did not touch them.

## Provenance — `python3 tests/test_provenance.py`

**PASS.** Builds a bundle from two multi-page sources and checks, for each of the five source pages, that (1) `pagemap.json` attributes the bundle page to the right source and source page, (2) a marker sentence written on that source page is located on exactly that bundle page, and (3) the same sentence is located on no other page. Separately checks that the contiguity guard accepts a sound layout and rejects a gap, an overlap and a page-count mismatch.

## Grounding — `python3 tests/test_grounding.py`

**PASS.** Checks that a `page=` hint chooses between occurrences without reordering the page stream (a quote running across a page break is still found when a hint is given), that a quote occurring more than once is reported with its number of occurrences, and that an absent quote stays unlocated.

## Smoke test

```bash
python3 examples/make_sources.py
python3 scripts/linked.py examples/sources examples/sample.lplead --auth examples/auth_sources --no-open
```

Expected grounding report: **10 anchors: 9 located, 0 approx, 1 unlocated; 1 ambiguous.** The unlocated quote (proposition 6) and the ambiguous quote ("personal space", proposition 4) are deliberate.

The sample's expert report is generated as `.docx` and converted by LibreOffice when python-docx and LibreOffice are both present; otherwise it is generated as a PDF. Both routes give the same report.

## Scanned pages and citation classes

An image-only PDF was built into a bundle with OCRmyPDF 17.4.1 installed: `manifest.json` recorded `ocrApplied: true` with no failures, and a quote from the scanned page was located. A `sample.classes.json` sidecar was compiled against the sample: the citation key was written into `pleading.json` and the grounding figures were unchanged.

## Bundle builder

Checked by hand on a 70-source, 143-page bundle: the index ran to three pages with 70 working links, 71 top-level bookmarks, titles with Polish diacritics drawn correctly, and the page stamp placed correctly on a rotated page.

## Viewer

Checked in headless Chrome, driven over the DevTools protocol so that the page was allowed to finish loading before it was inspected:

- **Self-contained HTML, opened from disk (`file://`).** Three panes drawn, the first anchor's page shown with its highlight, header counts matching the report, Next stepping through the propositions. No viewer error.
- **Local app through `serve.py`.** The same result, with the PDF.js worker running and `.mjs` and `.wasm` files served with the right content types.
- **Image decoders.** A test page holding one JBIG2 image and one JPEG 2000 image (both confirmed to keep those encodings in the built bundle) was rendered in both modes; both images were drawn correctly, from the embedded decoders in the self-contained file and from `vendor/wasm/` in the local app.

Chrome will not start a worker from a file opened from disk, so the self-contained HTML reads the PDF on the page's own thread there (PDF.js's built-in fallback). It renders the same pages; on a large bundle, page turns are slower than in the local app.

## Output path guard

`build_lbundle.py --out` was pointed at a directory holding an unrelated file: the build refused and the file was untouched. Pointed at an earlier `.lbundle`, it rewrote the bundle files in place and removed the draft compiled against the earlier bundle.

## Not tested

- Firefox and Safari. The viewer has been run in Chrome only. PDF.js 6 needs a current browser; an old one will show a viewer error.
- Windows and Linux. Paths for LibreOffice are looked up for both, but the package has been run on macOS only.
- Python versions other than 3.14. The code uses nothing later than 3.10 syntax, but no earlier version was run.
- Bundles above a few hundred pages in the self-contained HTML. The whole PDF is embedded as base64; for large bundles use the local app (`serve.py`).
