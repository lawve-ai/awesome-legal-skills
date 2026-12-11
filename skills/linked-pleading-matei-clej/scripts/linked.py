#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf>=1.24", "rapidfuzz>=3"]
# ///
"""linked — one-shot: sources + an anchored .lplead -> open the linked viewer.

Chains build_lbundle -> compile_pleading -> make_viewer and opens the
self-contained HTML.  The pleading must already carry [[cite: ...]] anchors
(that anchoring is the analytical step; ask the agent to produce the .lplead from a
finished draft + its sources).

Usage:
    python3 linked.py <sources> <pleading.lplead> [--out DIR] [--config cfg.json] [--no-open]

<sources> may be:
    • a folder of source files,
    • a filelist .txt (one path per line),
    • a bundle config .json (with explicit ids), or
    • an already-built  case.lbundle  directory (build is skipped).
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def _run(*args):
    r = subprocess.run([sys.executable, *args])
    if r.returncode != 0:
        sys.exit(r.returncode)


def _resolve_bundle(src: str, out: str | None, default_out: str) -> str:
    """Reuse an existing .lbundle, else build one from sources/filelist/config."""
    if os.path.isdir(src) and os.path.exists(os.path.join(src, "bundle.pdf")):
        return src
    lbundle = os.path.abspath(out) if out else default_out
    if src.endswith(".json"):
        _run(os.path.join(HERE, "build_lbundle.py"),
             os.path.dirname(src) or ".", "--config", src, "--out", lbundle)
    else:
        _run(os.path.join(HERE, "build_lbundle.py"), src, "--out", lbundle)
    return lbundle


def main():
    ap = argparse.ArgumentParser(description="Build + compile + open a linked pleading viewer.")
    ap.add_argument("sources", help="sources folder / filelist.txt / config.json / case.lbundle")
    ap.add_argument("pleading", help="anchored .lplead file")
    ap.add_argument("--out", default=None, help="output .lbundle dir (default: <pleading>.lbundle)")
    ap.add_argument("--config", default=None, help="bundle config json (ids/title/parties)")
    ap.add_argument("--auth", default=None,
                    help="authorities: sources folder / filelist.txt / config.json / .lbundle "
                         "(adds the authorities pane; bundle=auth anchors ground against it)")
    ap.add_argument("--auth-out", default=None, help="output authorities .lbundle dir")
    ap.add_argument("--no-open", action="store_true")
    args = ap.parse_args()

    src = os.path.abspath(args.sources)
    pleading = os.path.abspath(args.pleading)

    # 1) Bundles: reuse existing .lbundles, else build them.
    cfg = args.config or (src if src.endswith(".json") else None)
    lbundle = _resolve_bundle(cfg or src, args.out,
                              os.path.splitext(pleading)[0] + ".lbundle")
    auth_lbundle = None
    if args.auth:
        auth_lbundle = _resolve_bundle(os.path.abspath(args.auth), args.auth_out,
                                       os.path.splitext(pleading)[0] + "_auth.lbundle")

    # 2) Ground the pleading (prints the located / unlocated report).
    compile_args = [os.path.join(HERE, "compile_pleading.py"), pleading, lbundle]
    if auth_lbundle:
        compile_args += ["--auth", auth_lbundle]
    _run(*compile_args)

    # 3) Build the self-contained viewer next to the pleading.
    html_out = os.path.splitext(pleading)[0] + "_LINKED.html"
    viewer_args = [os.path.join(HERE, "make_viewer.py"), lbundle, "--html-out", html_out]
    if auth_lbundle:
        viewer_args += ["--auth", auth_lbundle]
    _run(*viewer_args)

    print(f"\n✓ Viewer: {html_out}")
    if not args.no_open:
        opener = "open" if sys.platform == "darwin" else "xdg-open"
        subprocess.run([opener, html_out], check=False)


if __name__ == "__main__":
    main()
