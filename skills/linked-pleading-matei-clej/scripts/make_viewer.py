#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""make_viewer — turn a compiled pleading + bundle into viewers.

Produces BOTH delivery surfaces:

  1. A local app:  <lbundle>/app/  (index.html + assets + a copy of pleading.json,
     referencing ../bundle.pdf).  Served by serve.py over localhost.
  2. A self-contained HTML:  <lbundle>/<title>.linked.html  with the PDF, the
     compiled pleading, PDF.js and its worker all inlined — portable / archivable,
     opens offline with highlights intact.

Usage:
    python3 make_viewer.py <case.lbundle> [--pleading pleading.json] [--html-out PATH]
"""
from __future__ import annotations

import argparse
import base64
import html
import json
import os
import re
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
VIEWER = os.path.join(HERE, "viewer")
VENDOR_JS = ("pdf.min.mjs", "pdf.worker.min.mjs")
# Image and colour decoders that PDF.js loads on demand.  The self-contained
# build carries the two image decoders; without them scanned pages stored as
# JBIG2 or JPEG 2000 would render blank.
VENDOR_WASM = ("jbig2.wasm", "openjpeg.wasm", "qcms_bg.wasm")
EMBED_WASM = ("jbig2.wasm", "openjpeg.wasm")


def _read(path: str) -> str:
    with open(path, encoding="utf-8") as f:
        return f.read()


def _esc_script(js: str) -> str:
    # Safe to inline JS in <script>: only </script>-like sequences need escaping,
    # and they can only occur inside string/regex/comment, where <\/ is equivalent.
    return re.sub(r"</(script)", r"<\\/\1", js, flags=re.I)


def _json_for_script(obj) -> str:
    """json.dumps that is safe to inline inside a <script> element.

    json.dumps does not escape '<' / '>', so a proposition or quote containing
    the literal '</script>' (or '<!--') would break out of the script context.
    Escaping the angle brackets to \\u00XX keeps the JSON semantically identical
    while making script-context breakout impossible.
    """
    return (json.dumps(obj, ensure_ascii=False)
            .replace("<", "\\u003c").replace(">", "\\u003e"))


def build_local_app(lbundle: str, pleading_json: str, auth_lbundle: str | None = None) -> str:
    app = os.path.join(lbundle, "app")
    # Files are overwritten in place; nothing is deleted.
    os.makedirs(os.path.join(app, "vendor", "wasm"), exist_ok=True)
    for name in ("index.html", "styles.css", "app.js"):
        shutil.copyfile(os.path.join(VIEWER, name), os.path.join(app, name))
    for name in VENDOR_JS + tuple("wasm/" + w for w in VENDOR_WASM):
        shutil.copyfile(os.path.join(VIEWER, "vendor", *name.split("/")),
                        os.path.join(app, "vendor", *name.split("/")))
    shutil.copyfile(pleading_json, os.path.join(app, "pleading.json"))
    # local app references the bundle one level up
    idx = os.path.join(app, "index.html")
    htmltext = _read(idx).replace('getPdf:  async () => "bundle.pdf"',
                                  'getPdf:  async () => "../bundle.pdf"')
    if auth_lbundle:
        # the authorities PDF is copied INTO the main lbundle so serve.py can
        # reach it (it serves only the lbundle directory)
        shutil.copyfile(os.path.join(auth_lbundle, "bundle.pdf"),
                        os.path.join(lbundle, "auth_bundle.pdf"))
        htmltext = htmltext.replace('getAuthPdf: async () => null',
                                    'getAuthPdf: async () => "../auth_bundle.pdf"')
    with open(idx, "w", encoding="utf-8") as f:
        f.write(htmltext)
    return app


def build_self_contained(lbundle: str, pleading_json: str, html_out: str | None,
                         auth_lbundle: str | None = None) -> str:
    data = json.loads(_read(pleading_json))
    pdf_bytes = open(os.path.join(lbundle, "bundle.pdf"), "rb").read()
    pdf_b64 = base64.b64encode(pdf_bytes).decode("ascii")
    auth_b64 = None
    if auth_lbundle:
        auth_b64 = base64.b64encode(
            open(os.path.join(auth_lbundle, "bundle.pdf"), "rb").read()).decode("ascii")
    def _vendor_b64(*parts: str) -> str:
        with open(os.path.join(VIEWER, "vendor", *parts), "rb") as f:
            return base64.b64encode(f.read()).decode("ascii")

    lib_b64 = _vendor_b64("pdf.min.mjs")
    worker_b64 = _vendor_b64("pdf.worker.min.mjs")
    wasm_b64 = {name: _vendor_b64("wasm", name) for name in EMBED_WASM}
    app_js = _esc_script(_read(os.path.join(VIEWER, "app.js")))
    styles = _read(os.path.join(VIEWER, "styles.css"))
    title = data.get("title", "Linked Pleading")

    shell = _read(os.path.join(VIEWER, "index.html"))
    # keep only the <body> markup (drop <head>/<script> tail; we rebuild them)
    body = re.search(r"<body>(.*?)<!-- Host bootstrap", shell, re.S).group(1)

    auth_js = (f'var __LP_AUTH_B64__ = "{auth_b64}";\n'
               'var _lpAuth = async () => _b64ToBytes(__LP_AUTH_B64__);') if auth_b64 else \
              'var _lpAuth = async () => null;'
    bootstrap = f"""
<script type="module">
function _b64ToBytes(b64){{var bin=atob(b64);var a=new Uint8Array(bin.length);
  for(var i=0;i<bin.length;i++)a[i]=bin.charCodeAt(i);return a;}}
function _moduleUrl(b64){{
  return URL.createObjectURL(new Blob([_b64ToBytes(b64)], {{type:"text/javascript"}}));}}
// Start the PDF.js worker from the embedded copy.  A page opened from disk may
// not start a module worker directly, so a one-line classic worker imports the
// module and reports back.  On an error, or silence, the answer is null and
// PDF.js works on the page's own thread instead.
function _startWorker(){{
  return new Promise(function(resolve){{
    var w, done = false;
    function finish(v){{ if(done) return; done = true; if(!v && w) w.terminate(); resolve(v); }}
    try {{
      var boot = "import(" + JSON.stringify(_moduleUrl(__LP_WORKER_B64__)) + ")" +
        ".then(function(){{postMessage({{lpWorker:true}});}}," +
        "function(){{postMessage({{lpWorker:false}});}});";
      w = new Worker(URL.createObjectURL(new Blob([boot], {{type:"text/javascript"}})));
    }} catch (e) {{ return finish(null); }}
    w.addEventListener("error", function(){{ finish(null); }}, {{once:true}});
    w.addEventListener("message", function(e){{
      if (e.data && "lpWorker" in e.data) finish(e.data.lpWorker ? w : null); }}, {{once:true}});
    setTimeout(function(){{ finish(null); }}, 4000);
  }});
}}
var __LP_DATA__ = {_json_for_script(data)};
var __LP_PDF_B64__ = "{pdf_b64}";
var __LP_LIB_B64__ = "{lib_b64}";
var __LP_WORKER_B64__ = "{worker_b64}";
var __LP_WASM_B64__ = {json.dumps(wasm_b64)};
{auth_js}
// PDF.js asks for its image decoders by file name; hand over the embedded
// copies, so nothing is fetched from anywhere.
class _EmbeddedData {{
  async fetch({{kind, filename}}) {{
    var b64 = kind === "wasmUrl" ? __LP_WASM_B64__[filename] : null;
    if (!b64) throw new Error("Not embedded in this file: " + filename);
    return _b64ToBytes(b64);
  }}
}}
window.LP = {{
  ready: import(_moduleUrl(__LP_LIB_B64__)),   // sets globalThis.pdfjsLib
  pdfWorkerSrc: _moduleUrl(__LP_WORKER_B64__),
  pdfWorker: _startWorker,
  pdfOptions: {{ BinaryDataFactory: _EmbeddedData }},
  getData: async () => __LP_DATA__,
  getPdf:  async () => _b64ToBytes(__LP_PDF_B64__),
  getAuthPdf: _lpAuth,
}};
</script>
"""

    out = (
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        f"<title>{html.escape(title)}</title>\n<style>\n{styles}\n</style>\n</head>\n"
        f"<body>{body}\n"
        f"{bootstrap}\n"
        f"<script type=\"module\">\n{app_js}\n</script>\n</body>\n</html>\n"
    )

    html_out = html_out or os.path.join(lbundle, _slug(title) + ".linked.html")
    with open(html_out, "w", encoding="utf-8") as f:
        f.write(out)
    return html_out


def _slug(s: str) -> str:
    return "".join(c.lower() if c.isalnum() else "-" for c in s).strip("-") or "pleading"


def main():
    ap = argparse.ArgumentParser(description="Build linked-pleading viewers.")
    ap.add_argument("lbundle", help="case.lbundle directory")
    ap.add_argument("--pleading", default=None, help="pleading.json (default: <lbundle>/pleading.json)")
    ap.add_argument("--html-out", default=None, help="self-contained HTML output path")
    ap.add_argument("--auth", default=None,
                    help="authorities .lbundle directory (adds the authorities pane)")
    args = ap.parse_args()

    pj = args.pleading or os.path.join(args.lbundle, "pleading.json")
    app = build_local_app(args.lbundle, pj, args.auth)
    html = build_self_contained(args.lbundle, pj, args.html_out, args.auth)
    print(f"✓ Local app:       {app}/index.html  (run serve.py)")
    print(f"✓ Self-contained:  {html}")


if __name__ == "__main__":
    main()
