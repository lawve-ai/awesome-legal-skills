#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf>=1.24"]
# ///
"""bundle_builder — merge source PDFs into one indexed, bookmarked, paginated bundle.

Self-contained (PyMuPDF only).  The layout is deliberately simple and strictly
contiguous, because the provenance in `sources.json` is derived from it:

    page 1..k     index (hyperlinked; spills to further pages when long)
    then          every source, back to back, in order, no divider pages

Source pages are copied as they are.  The only mark added to them is a small
"Page X of Y" stamp in the bottom margin (switch it off with paginate=False).

Bookmarks: "Index", then one top-level bookmark per source, with the source's
own outline (if it has one) nested beneath it.
"""
from __future__ import annotations

import glob
import os
import shutil
import subprocess
from dataclasses import dataclass

import fitz  # PyMuPDF

A4_W, A4_H = 595.28, 841.89
MARGIN = 62.0
ROW_GAP = 7.0

# Fonts tried, in order, when the built-in Times cannot draw a character in the
# index (e.g. "ł", Cyrillic).  First existing file that has the glyphs wins.
_FONT_FALLBACKS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    "/usr/share/fonts/dejavu/DejaVuSerif.ttf",
    "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf",
    "/System/Library/Fonts/Supplemental/Times New Roman.ttf",
    "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
    "/Library/Fonts/Arial Unicode.ttf",
    "C:/Windows/Fonts/times.ttf",
    "C:/Windows/Fonts/arial.ttf",
]


@dataclass
class BundleItem:
    """One source document in the bundle."""

    label: str            # index label, e.g. "1", "A"
    title: str
    date: str | None
    source: str           # path to a PDF
    start_page: int = 0   # 1-indexed bundle page; filled at build time


# --------------------------------------------------------------------------- #
# Office documents -> PDF                                                     #
# --------------------------------------------------------------------------- #

def find_soffice() -> str | None:
    """Locate the LibreOffice binary (override with LINKED_PLEADING_SOFFICE)."""
    env = os.environ.get("LINKED_PLEADING_SOFFICE")
    if env and os.path.exists(env):
        return env
    for name in ("soffice", "libreoffice"):
        hit = shutil.which(name)
        if hit:
            return hit
    candidates = [
        "/Applications/LibreOffice.app/Contents/MacOS/soffice",
        "/usr/lib/libreoffice/program/soffice",
        "/opt/libreoffice/program/soffice",
    ] + glob.glob("C:/Program Files*/LibreOffice/program/soffice.exe")
    for c in candidates:
        if os.path.exists(c):
            return c
    return None


def office_to_pdf(src: str, outdir: str) -> str:
    """Convert .docx/.rtf/.odt/… to PDF with headless LibreOffice."""
    soffice = find_soffice()
    if not soffice:
        raise SystemExit(
            f"LibreOffice is needed to convert {os.path.basename(src)!r} to PDF and was "
            "not found. Install it, set LINKED_PLEADING_SOFFICE to the soffice binary, "
            "or convert the document to PDF yourself and pass the PDF."
        )
    subprocess.run(
        [soffice, "--headless", "--convert-to", "pdf", "--outdir", outdir, src],
        check=True, capture_output=True,
    )
    out = os.path.join(outdir, os.path.splitext(os.path.basename(src))[0] + ".pdf")
    if not os.path.exists(out):
        raise SystemExit(f"LibreOffice produced no PDF for {src!r}.")
    return out


# --------------------------------------------------------------------------- #
# Index page(s)                                                               #
# --------------------------------------------------------------------------- #

def _pick_fonts(texts: list[str]) -> tuple[fitz.Font, fitz.Font]:
    """Return (regular, bold) fonts able to draw every character in `texts`."""
    needed = {ord(ch) for t in texts for ch in t if not ch.isspace()}
    regular, bold = fitz.Font("tiro"), fitz.Font("tibo")
    if all(regular.has_glyph(cp) for cp in needed):
        return regular, bold
    for path in _FONT_FALLBACKS:
        if not os.path.exists(path):
            continue
        try:
            f = fitz.Font(fontfile=path)
        except Exception:  # noqa: BLE001 — unreadable font file: try the next
            continue
        if all(f.has_glyph(cp) for cp in needed):
            return f, f
    return regular, bold  # unknown glyphs are drawn as "?" by _clean()


def _clean(text: str, font: fitz.Font) -> str:
    return "".join(ch if ch.isspace() or font.has_glyph(ord(ch)) else "?" for ch in text)


def _wrap(text: str, font: fitz.Font, size: float, width: float) -> list[str]:
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if cur and font.text_length(trial, fontsize=size) > width:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    return lines + [cur] if cur else (lines or [""])


def _make_index(items: list[BundleItem], total_pages: int, *, bundle_title: str,
                bundle_date: str, court_lines: list[str], case_ref: str,
                parties: list[tuple[str, str]]) -> tuple[fitz.Document, list]:
    """Draw the index.  Returns (document, [(index_page_no, rect, item), …])."""
    party_texts = [t for pair in parties for t in pair]
    reg, bold = _pick_fonts([bundle_title, bundle_date, case_ref, *court_lines, *party_texts,
                             *(f"{i.label} {i.title} {i.date or ''}" for i in items)])
    doc = fitz.open()
    links: list = []
    state = {"page": None, "tw": None, "y": 0.0}

    def flush():
        if state["tw"] is not None:
            state["tw"].write_text(state["page"])

    def new_page():
        flush()
        state["page"] = doc.new_page(width=A4_W, height=A4_H)
        state["tw"] = fitz.TextWriter(state["page"].rect)
        state["y"] = MARGIN + 14

    def put(text, x, size, font, *, align="left", width=A4_W - 2 * MARGIN):
        text = _clean(text, font)
        w = font.text_length(text, fontsize=size)
        if align == "centre":
            x = x + (width - w) / 2
        elif align == "right":
            x = x + width - w
        state["tw"].append((x, state["y"]), text, font=font, fontsize=size)

    new_page()
    for line in court_lines:
        put(line, MARGIN, 11, bold)
        state["y"] += 15
    if case_ref:
        put(case_ref, MARGIN, 11, reg, align="right")
        state["y"] += 15
    real_parties = [(n, r) for n, r in parties if n.strip("—- ") or r.strip("—- ")]
    for n, (name, role) in enumerate(real_parties):
        if n:
            state["y"] += 2
            put("and", MARGIN, 11, reg, align="centre")
            state["y"] += 17
        put(name, MARGIN, 11, bold, align="centre")
        put(role, MARGIN, 11, reg, align="right")
        state["y"] += 17
    state["y"] += 16
    for line in _wrap(bundle_title, bold, 14, A4_W - 2 * MARGIN):
        put(line, MARGIN, 14, bold, align="centre")
        state["y"] += 19
    if bundle_date:
        put(bundle_date, MARGIN, 11, reg, align="centre")
        state["y"] += 17
    state["y"] += 14

    col_label, col_title = MARGIN, MARGIN + 44
    col_page_w = 52
    title_w = A4_W - MARGIN - col_page_w - col_title - 10
    put("No.", col_label, 10, bold)
    put("Document", col_title, 10, bold)
    put("Page", MARGIN, 10, bold, align="right")
    state["y"] += 6
    state["page"].draw_line((MARGIN, state["y"]), (A4_W - MARGIN, state["y"]), width=0.6)
    state["y"] += 16

    for it in items:
        text = it.title + (f" ({it.date})" if it.date else "")
        lines = _wrap(text, reg, 11, title_w)
        height = 14 * len(lines)
        if state["y"] + height > A4_H - MARGIN - 20:
            new_page()
        top = state["y"] - 11
        put(it.label, col_label, 11, reg)
        put(str(it.start_page), MARGIN, 11, reg, align="right")
        for line in lines:
            put(line, col_title, 11, reg)
            state["y"] += 14
        links.append((doc.page_count - 1,
                      fitz.Rect(MARGIN, top, A4_W - MARGIN, top + height + 2), it))
        state["y"] += ROW_GAP
    flush()
    return doc, links


# --------------------------------------------------------------------------- #
# Build                                                                       #
# --------------------------------------------------------------------------- #

def build_bundle(out_path: str, items: list[BundleItem], *, bundle_title: str,
                 bundle_date: str = "", court_lines: list[str] | None = None,
                 case_ref: str = "", parties: list[tuple[str, str]] | None = None,
                 paginate: bool = True) -> str:
    """Write the bundle to `out_path`; fills every item's `start_page`."""
    court_lines = court_lines or []
    parties = parties or []
    for it in items:
        if not os.path.exists(it.source):
            raise FileNotFoundError(it.source)
    counts = []
    for it in items:
        with fitz.open(it.source) as d:
            counts.append(d.page_count)

    head = dict(bundle_title=bundle_title, bundle_date=bundle_date,
                court_lines=court_lines, case_ref=case_ref, parties=parties)

    def assign(front: int) -> int:
        cursor = front + 1
        for it, n in zip(items, counts):
            it.start_page = cursor
            cursor += n
        return cursor - 1

    # The index length does not depend on the page numbers printed in it, so one
    # dry run fixes the front-matter page count; the second run prints the truth.
    total = assign(1)
    probe, _ = _make_index(items, total, **head)
    front = probe.page_count
    probe.close()
    total = assign(front)
    out, links = _make_index(items, total, **head)

    toc = [[1, "Index", 1]]
    for it in items:
        src = fitz.open(it.source)
        out.insert_pdf(src, annots=True, links=True)
        toc.append([1, f"{it.label}. {it.title}", it.start_page])
        for lvl, title, page, *_ in src.get_toc(simple=True):
            if page >= 1:
                toc.append([lvl + 1, title, it.start_page + page - 1])
        src.close()

    for index_page, rect, it in links:
        out[index_page].insert_link({"kind": fitz.LINK_GOTO, "from": rect,
                                     "page": it.start_page - 1, "to": fitz.Point(0, 0)})

    try:
        out.set_toc(toc)
    except Exception:  # noqa: BLE001 — a malformed source outline: keep top level only
        out.set_toc([row for row in toc if row[0] == 1])

    if paginate:
        font = fitz.Font("helv")
        n = out.page_count
        for i in range(n):
            page = out[i]
            text = f"Page {i + 1} of {n}"
            w = font.text_length(text, fontsize=8)
            # Work in the page as displayed (rotation applied), then map back.
            vis = page.rect
            pt = fitz.Point((vis.width - w) / 2, vis.height - 16) * page.derotation_matrix
            page.insert_text(pt, text, fontsize=8, fontname="helv",
                             rotate=page.rotation, color=(0.25, 0.25, 0.25), overlay=True)

    out.save(out_path, garbage=3, deflate=True)
    out.close()
    return out_path
