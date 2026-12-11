#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf>=1.24", "rapidfuzz>=3"]
# ///
"""walk — one shot: sources + an anchored .lplead -> the source walk PDF.

Chains build_lbundle -> compile_pleading (prints the grounding report) ->
source_walk. Opens nothing.

Usage:
    python3 walk.py <sources|case.lbundle> <draft.lplead> [--out walk.pdf]
        [--auth <sources|auth.lbundle>] [--config bundle.json] [--title "..."]
        [--lbundle-out DIR] [--auth-out DIR] [--no-cover]

<sources> may be a folder of source files, a filelist .txt (one path per line),
a bundle config .json, or an already-built case.lbundle (the build is skipped).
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


def _resolve_bundle(src: str, out: str, config: str | None = None) -> str:
    """Reuse an existing .lbundle, else build one from sources/filelist/config."""
    if os.path.isdir(src) and os.path.exists(os.path.join(src, "bundle.pdf")):
        return src
    if src.endswith(".json"):  # the config itself given as the sources
        _run(os.path.join(HERE, "build_lbundle.py"), os.path.dirname(src) or ".",
             "--config", src, "--out", out)
    else:
        extra = ["--config", config] if config else []
        _run(os.path.join(HERE, "build_lbundle.py"), src, *extra, "--out", out)
    return out


def _inputs(path: str, bases: tuple = ()) -> set[str]:
    """Every file under an input path (a folder, a filelist, or one file)."""
    path = os.path.realpath(path)
    if os.path.isdir(path):
        return {os.path.realpath(os.path.join(d, f)) for d, _, fs in os.walk(path) for f in fs}
    found = {path}
    if path.endswith(".json") and os.path.exists(path):  # a bundle config: the files it names
        import json
        for spec in json.load(open(path, encoding="utf-8")).get("sources") or []:
            f = spec.get("file") if isinstance(spec, dict) else None
            if f:
                for b in (os.path.dirname(path), *bases, os.getcwd()):
                    found.add(os.path.realpath(f if os.path.isabs(f) else os.path.join(b, f)))
    if path.endswith(".txt") and os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            if line.strip():
                found.add(os.path.realpath(os.path.join(os.path.dirname(path), line.strip())))
    return found


def main():
    ap = argparse.ArgumentParser(description="Build, ground and print a source walk.")
    ap.add_argument("sources", help="sources folder / filelist.txt / config.json / case.lbundle")
    ap.add_argument("pleading", help="anchored .lplead file")
    ap.add_argument("--out", default=None, help="output PDF (default: <draft>_SOURCE_WALK.pdf)")
    ap.add_argument("--lbundle-out", default=None, help="output .lbundle dir (default: <draft>.lbundle)")
    ap.add_argument("--config", default=None, help="bundle config json (ids, titles, index heading)")
    ap.add_argument("--auth", default=None, help="authorities: sources folder / filelist / config / .lbundle")
    ap.add_argument("--auth-out", default=None, help="output authorities .lbundle dir")
    ap.add_argument("--title", default=None, help="title for the cover page and footer")
    ap.add_argument("--no-cover", action="store_true")
    args = ap.parse_args()

    src = os.path.abspath(args.sources)
    pleading = os.path.abspath(args.pleading)
    stem = os.path.splitext(pleading)[0]
    cfg = os.path.abspath(args.config) if args.config else None
    out = os.path.abspath(args.out) if args.out else stem + "_SOURCE_WALK.pdf"
    lb_out = os.path.abspath(args.lbundle_out) if args.lbundle_out else stem + ".lbundle"
    auth_src = os.path.abspath(args.auth) if args.auth else None
    auth_out = os.path.abspath(args.auth_out) if args.auth_out else stem + "_auth.lbundle"

    # Refuse, before writing anything, any output that would land on an input
    # or on another output.
    reads = _inputs(src) | {os.path.realpath(pleading)} | (_inputs(cfg, (src if os.path.isdir(src) else os.path.dirname(src),)) if cfg else set())
    if auth_src:
        reads |= _inputs(auth_src)
    built = lambda p: os.path.isdir(p) and os.path.exists(os.path.join(p, "bundle.pdf"))
    outs = {"--out": out}
    if not built(src):
        outs["--lbundle-out"] = lb_out
    if auth_src and not built(auth_src):
        outs["--auth-out"] = auth_out
    real = {k: os.path.realpath(v) for k, v in outs.items()}
    if len(set(real.values())) < len(real):
        sys.exit("Two outputs share a path: give --out, --lbundle-out and --auth-out different paths.")
    for k, v in real.items():
        if v in reads or any(r.startswith(v + os.sep) for r in reads):
            sys.exit(f"{k} {v} would overwrite an input. Give it a new path.")
    dirs = [src if built(src) else lb_out] + ([auth_src if built(auth_src) else auth_out] if auth_src else [])
    for d in dirs:
        for k, v in real.items():
            if v != os.path.realpath(d) and v.startswith(os.path.realpath(d) + os.sep):
                sys.exit(f"{k} must not be inside a .lbundle ({d}).")

    lbundle = _resolve_bundle(src, lb_out, cfg)
    auth = _resolve_bundle(auth_src, auth_out) if auth_src else None

    comp = [os.path.join(HERE, "compile_pleading.py"), pleading, lbundle]
    if auth:
        comp += ["--auth", auth]
    _run(*comp)

    walk = [os.path.join(HERE, "source_walk.py"), pleading, lbundle, out]
    if auth:
        walk += ["--auth", auth]
    if args.title:
        walk += ["--title", args.title]
    if args.no_cover:
        walk.append("--no-cover")
    _run(*walk)
    print(f"\nSource walk: {out}")


if __name__ == "__main__":
    main()
