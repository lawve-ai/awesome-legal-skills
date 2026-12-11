# Third-party notices

## PDF.js (bundled)

`scripts/viewer/vendor/pdf.min.mjs` and `scripts/viewer/vendor/pdf.worker.min.mjs`
are the minified build of **PDF.js 6.5.438**, Copyright Mozilla Foundation,
licensed under the **Apache License, Version 2.0**. They are unmodified: each
matches the SHA-256 of the file published in `pdfjs-dist@6.5.438`
(`pdf.min.mjs` 3a884028…2072440, `pdf.worker.min.mjs` 1e64c824…232d2aa).
Each carries its licence notice at the top, and the full licence text is beside
them in `LICENSE-PDFJS-Apache-2.0.txt`. The project is at
<https://github.com/mozilla/pdf.js>.

`scripts/viewer/vendor/wasm/` holds three WebAssembly decoders from the same
package, also unmodified, which PDF.js loads when a page needs them:

| File | SHA-256 | Decodes | Licence files beside it |
|---|---|---|---|
| `jbig2.wasm` | 466f45c2…08eaab0 | JBIG2 images (common in scanned pages) | `LICENSE_JBIG2` (PDFium, BSD-3-Clause), `LICENSE_PDFJS_JBIG2` (Apache-2.0) |
| `openjpeg.wasm` | 7ea4b2b0…3fc0a46 | JPEG 2000 images | `LICENSE_OPENJPEG` (BSD-2-Clause), `LICENSE_PDFJS_OPENJPEG` (Apache-2.0) |
| `qcms_bg.wasm` | 663d8612…b08800e | ICC colour profiles | `LICENSE_QCMS` (MIT), `LICENSE_PDFJS_QCMS` (Apache-2.0) |

`make_viewer.py` copies these files into every local app it builds. The
self-contained HTML carries the two PDF.js files and the two image decoders as
base64 text, each with its licence notice where the file has one.

Earlier PDF.js builds (before 4.2.67) could be made to run script by a crafted
PDF (CVE-2024-4367). The build shipped here has no `eval` and no `Function`
constructor.

## Not bundled: installed by you

These are prerequisites. None of their code is included in this package.

| Dependency | Licence | Used for |
|---|---|---|
| PyMuPDF (`pymupdf`) | **AGPL-3.0** or Artifex commercial licence | bundle assembly, text-layer geometry |
| RapidFuzz (`rapidfuzz`) | MIT | fuzzy fallback (`approx` matches) |
| LibreOffice (optional) | MPL-2.0 | converting .docx/.rtf/.odt/… sources to PDF |
| OCRmyPDF (optional) | MPL-2.0 | invisible text layer for scanned pages |
| python-docx (optional) | MIT | only the sample generator, to make a .docx |

The code in this package is MIT-licensed. PyMuPDF is not: if you distribute a
product that includes PyMuPDF, or offer it as a network service, its AGPL terms
(or a commercial licence from Artifex) apply to that distribution. Using the
tool on your own machine for your own cases is unaffected.
