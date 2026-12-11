#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""serve — serve a .lbundle locally and open the linked viewer.

Serves the .lbundle directory with HTTP Range support (so PDF.js can stream
large bundles) and opens /app/index.html in the browser.

Usage:
    python3 serve.py <case.lbundle> [--port 8000] [--no-open]
"""
from __future__ import annotations

import argparse
import functools
import http.server
import os
import socketserver
import threading
import webbrowser


class RangeHandler(http.server.SimpleHTTPRequestHandler):
    """SimpleHTTPRequestHandler + minimal byte-range support for PDF streaming."""

    # Browsers refuse a module script or a WebAssembly file served with the wrong
    # type, and the platform's own table is not always complete.
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".mjs": "text/javascript",
        ".js": "text/javascript",
        ".wasm": "application/wasm",
    }

    def end_headers(self):
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def send_head(self):
        rng = self.headers.get("Range")
        if not rng:
            return super().send_head()
        path = self.translate_path(self.path)
        if not os.path.isfile(path):
            return super().send_head()
        try:
            unit, _, rangespec = rng.partition("=")
            start_s, _, end_s = rangespec.partition("-")
            size = os.path.getsize(path)
            start = int(start_s) if start_s else 0
            end = int(end_s) if end_s else size - 1
            end = min(end, size - 1)
            if unit.strip() != "bytes" or start > end:
                return super().send_head()
        except ValueError:
            return super().send_head()

        f = open(path, "rb")
        f.seek(start)
        self._range = (start, end)
        length = end - start + 1
        self.send_response(206)
        ctype = self.guess_type(path)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.send_header("Content-Length", str(length))
        self.end_headers()
        return _RangeReader(f, length)


class _RangeReader:
    def __init__(self, f, length):
        self.f, self.remaining = f, length

    def read(self, n=-1):
        if self.remaining <= 0:
            return b""
        if n < 0 or n > self.remaining:
            n = self.remaining
        data = self.f.read(n)
        self.remaining -= len(data)
        return data

    def close(self):
        self.f.close()


def serve(lbundle: str, port: int = 8000, open_browser: bool = True):
    lbundle = os.path.abspath(lbundle)
    handler = functools.partial(RangeHandler, directory=lbundle)
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.ThreadingTCPServer(("127.0.0.1", port), handler) as httpd:
        url = f"http://127.0.0.1:{port}/app/index.html"
        print(f"Serving {lbundle}\n  → {url}\n(Ctrl-C to stop)")
        if open_browser:
            threading.Timer(0.6, lambda: webbrowser.open(url)).start()
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nstopped.")


def main():
    ap = argparse.ArgumentParser(description="Serve a .lbundle and open the viewer.")
    ap.add_argument("lbundle")
    ap.add_argument("--port", type=int, default=8000)
    ap.add_argument("--no-open", action="store_true")
    args = ap.parse_args()
    serve(args.lbundle, args.port, not args.no_open)


if __name__ == "__main__":
    main()
