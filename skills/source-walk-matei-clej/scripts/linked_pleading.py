# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf>=1.24", "rapidfuzz>=3"]
# ///
"""linked_pleading — shared library for the Linked Pleading skill.

This module is the accuracy core. It provides:

  * extract_textlayer(pdf)   -> faithful per-character geometry from the FINAL
                                bundle PDF (PyMuPDF rawdict), normalised to
                                fractions of the *displayed* page (rotation
                                applied), so any renderer places overlays
                                identically.
  * normalize_with_map(s)    -> aggressive, reversible-ish normalisation of a
                                text stream with an index map back to source
                                offsets (ligatures, smart quotes, dashes,
                                de-hyphenation across line breaks, whitespace
                                collapse, case-fold).
  * locate_quote(...)        -> find a verbatim quote inside a source's pages,
                                returning the exact span bboxes (bright) and the
                                enclosing block bbox (faint).  Exact match first,
                                high-threshold fuzzy fallback, else UNLOCATED.

Nothing here ever fabricates a location: a quote that cannot be matched is
reported as ``unlocated`` rather than approximated.  That is the whole point.
"""
from __future__ import annotations

import unicodedata
from dataclasses import dataclass, field

import fitz  # PyMuPDF

FORMAT_VERSION = "lp/1.0"

# --------------------------------------------------------------------------- #
# Normalisation                                                               #
# --------------------------------------------------------------------------- #

_LIGATURES = {
    "ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl",
    "ﬃ": "ffi", "ﬄ": "ffl", "ﬅ": "st", "ﬆ": "st",
}
_DASHES = "‐‑‒–—―−"  # ‐‑‒–—―−
_SQUOTES = "‘’‚‛′`´"  # ‘’‚‛′ ` ´
_DQUOTES = "“”„‟″«»"  # “”„‟″ « »
_SPACES = "           　\t"


def _fold_char(ch: str) -> str:
    """Map a single character to its normalised (possibly multi-char) form."""
    if ch in _LIGATURES:
        return _LIGATURES[ch]
    if ch in _DASHES:
        return "-"
    if ch in _SQUOTES:
        return "'"
    if ch in _DQUOTES:
        return '"'
    if ch in _SPACES:
        return " "
    # Superscript and subscript characters change meaning (10² is not 102):
    # keep them as they are rather than folding them to ordinary digits.
    if unicodedata.decomposition(ch).startswith(("<super>", "<sub>")):
        return ch
    # decompose accents (é -> e) but keep base letter
    decomposed = unicodedata.normalize("NFKD", ch)
    decomposed = "".join(c for c in decomposed if not unicodedata.combining(c))
    return (decomposed or ch).lower()


def normalize_with_map(s: str):
    """Normalise ``s`` and return (norm_str, idx_map).

    ``idx_map[j]`` is the index into the *original* ``s`` that produced
    ``norm_str[j]``.  Handles ligatures, quote/dash unification, de-hyphenation
    across line breaks, whitespace collapse and case-folding, all char-aware so
    matched ranges can be projected back to source character bboxes.
    """
    out_chars: list[str] = []
    out_map: list[int] = []
    n = len(s)
    i = 0
    prev_was_space = True  # so leading whitespace is dropped
    while i < n:
        ch = s[i]
        # De-hyphenation: a hyphen immediately before a line break joins the word.
        if ch in ("-",) or ch in _DASHES:
            j = i + 1
            saw_newline = False
            while j < n and (s[j] in " \t\r " or s[j] == "\n"):
                if s[j] == "\n":
                    saw_newline = True
                j += 1
            if saw_newline:
                i = j  # drop hyphen + the whitespace/newline run entirely
                continue
        if ch in "\n\r" or ch in _SPACES or ch in (" ", "\t"):
            if not prev_was_space:
                out_chars.append(" ")
                out_map.append(i)
                prev_was_space = True
            i += 1
            continue
        folded = _fold_char(ch)
        for fc in folded:
            out_chars.append(fc)
            out_map.append(i)
        prev_was_space = False
        i += 1
    # strip a single trailing space
    while out_chars and out_chars[-1] == " ":
        out_chars.pop()
        out_map.pop()
    return "".join(out_chars), out_map


def normalize(s: str) -> str:
    return normalize_with_map(s)[0]


# --------------------------------------------------------------------------- #
# Text-layer extraction (faithful geometry from the FINAL bundle PDF)         #
# --------------------------------------------------------------------------- #

def _round(x: float) -> float:
    return round(float(x), 5)


def _is_page_stamp(span: dict, pno: int, count: int, rmat, dw: float, dh: float) -> bool:
    """True only for the stamp bundle_builder adds: Helvetica 8 pt, the exact
    text "Page <this page> of <page count>", on the bottom line of the
    displayed page. Body text that happens to read "Page 2 of 99" is kept."""
    text = "".join(c["c"] for c in span.get("chars", [])).strip()
    if text != f"Page {pno} of {count}":
        return False
    if abs(span.get("size", 0) - 8) > 0.3 or "helv" not in span.get("font", "").lower():
        return False
    r = fitz.Rect(span["bbox"]) * rmat
    return r.y1 > dh - 24 and abs((r.x0 + r.x1) / 2 - dw / 2) < 3  # centred, as the builder places it


def extract_textlayer(pdf_path: str, stamped: bool = False) -> dict:
    """Extract per-character geometry from every page of ``pdf_path``.

    Coordinates are normalised to fractions (0..1) of the *displayed* page
    (page rotation applied), with a top-left origin — the same coordinate
    convention the browser viewer uses, so overlays line up exactly.

    Returns::

        {"pages": [
            {"page": 1, "width": W, "height": H, "rotation": r,
             "blocks": [
                 {"bbox": [x0,y0,x1,y1],
                  "lines": [
                      {"bbox": [x0,y0,x1,y1],
                       "chars": [["H", x0, x1], ...]}  # x normalised; y = line bbox
                  ]}
             ]}
        ]}
    """
    doc = fitz.open(pdf_path)
    pages = []
    try:
        for pno in range(doc.page_count):
            page = doc.load_page(pno)
            rot = page.rotation or 0
            rect = page.rect  # already reflects rotation
            dw, dh = rect.width, rect.height
            # Matrix mapping unrotated text coords -> displayed coords.
            rmat = page.rotation_matrix

            raw = page.get_text("rawdict")
            out_blocks = []
            for blk in raw.get("blocks", []):
                if blk.get("type", 0) != 0:
                    continue  # skip image blocks (no text to match)
                out_lines = []
                bx0 = by0 = float("inf")
                bx1 = by1 = float("-inf")
                for line in blk.get("lines", []):
                    chars = []
                    lx0 = ly0 = float("inf")
                    lx1 = ly1 = float("-inf")
                    for span in line.get("spans", []):
                        if stamped and _is_page_stamp(span, pno + 1, doc.page_count, rmat, dw, dh):
                            continue  # the bundle's own "Page X of Y" stamp: not source text
                        for chrec in span.get("chars", []):
                            c = chrec["c"]
                            x0, y0, x1, y1 = chrec["bbox"]
                            # apply rotation -> displayed space
                            p0 = fitz.Point(x0, y0) * rmat
                            p1 = fitz.Point(x1, y1) * rmat
                            cx0, cx1 = sorted((p0.x, p1.x))
                            cy0, cy1 = sorted((p0.y, p1.y))
                            chars.append((c, cx0, cx1, cy0, cy1))
                            lx0, ly0 = min(lx0, cx0), min(ly0, cy0)
                            lx1, ly1 = max(lx1, cx1), max(ly1, cy1)
                    if not chars:
                        continue
                    # normalise: x fractions, y from line bbox
                    # Characters stacked down the page (vertical or sideways
                    # text) keep their own y extent, so a partial quote is
                    # highlighted on its own characters, not the whole line.
                    vertical = len(chars) > 1 and (max(c[3] for c in chars) - min(c[3] for c in chars)
                                                   > max(c[1] for c in chars) - min(c[1] for c in chars))
                    nchars = []
                    for (c, cx0, cx1, cy0, cy1) in chars:
                        e = [c, _round(cx0 / dw), _round(cx1 / dw)]
                        if vertical:
                            e += [_round(cy0 / dh), _round(cy1 / dh)]
                        nchars.append(e)
                    out_lines.append({
                        "bbox": [_round(lx0 / dw), _round(ly0 / dh),
                                 _round(lx1 / dw), _round(ly1 / dh)],
                        "chars": nchars,
                    })
                    bx0, by0 = min(bx0, lx0), min(by0, ly0)
                    bx1, by1 = max(bx1, lx1), max(by1, ly1)
                if out_lines:
                    out_blocks.append({
                        "bbox": [_round(bx0 / dw), _round(by0 / dh),
                                 _round(bx1 / dw), _round(by1 / dh)],
                        "lines": out_lines,
                    })
            pages.append({
                "page": pno + 1,
                "width": _round(dw),
                "height": _round(dh),
                "rotation": rot,
                "blocks": out_blocks,
            })
    finally:
        doc.close()
    return {"formatVersion": FORMAT_VERSION, "pages": pages}


# --------------------------------------------------------------------------- #
# Char stream + quote location                                                #
# --------------------------------------------------------------------------- #

@dataclass
class _CharRef:
    page: int       # 1-indexed bundle page
    block: int
    line: int
    cidx: int       # char index within the line


def _build_page_stream(page: dict):
    """Concatenate a page's characters into a raw string with parallel refs.

    Line breaks insert "\n" (ref None) so de-hyphenation can fire; block breaks
    insert "\n\n".
    """
    raw_chars: list[str] = []
    refs: list[_CharRef | None] = []
    pno = page["page"]
    for bi, blk in enumerate(page["blocks"]):
        for li, line in enumerate(blk["lines"]):
            for ci, ch in enumerate(line["chars"]):
                raw_chars.append(ch[0])
                refs.append(_CharRef(pno, bi, li, ci))
            raw_chars.append("\n")
            refs.append(None)
        raw_chars.append("\n")
        refs.append(None)
    return "".join(raw_chars), refs


@dataclass
class QuoteMatch:
    status: str               # "located" | "approx" | "unlocated"
    confidence: float
    page: int | None = None                           # primary (first) page of the match
    span_bboxes: list = field(default_factory=list)   # primary page's [[x0,y0,x1,y1], ...]
    block_bbox: list | None = None                    # primary page's faint outline
    page_spans: list = field(default_factory=list)    # [{page, spanBboxes, blockBbox}, ...]
    matched_text: str | None = None
    occurrences: int = 0      # exact matches found in the candidate range; >1 = ambiguous


def _char_bbox(page: dict, ref: _CharRef):
    line = page["blocks"][ref.block]["lines"][ref.line]
    c = line["chars"][ref.cidx]
    if len(c) >= 5:  # vertical line: the character's own y extent
        return c[1], c[3], c[2], c[4]
    ly0, ly1 = line["bbox"][1], line["bbox"][3]
    return c[1], ly0, c[2], ly1  # x0, y0, x1, y1


def _build_stream(pages: list[dict]):
    """Concatenate ALL candidate pages into one raw string + parallel refs.

    Each page stream already ends with a block break ("\\n\\n"), so a quote that
    wraps a page boundary — including a word hyphenated across the break —
    matches against the combined stream.  Refs carry their page, so matched
    characters resolve back to per-page bboxes.
    """
    raw_parts: list[str] = []
    refs: list[_CharRef | None] = []
    for page in pages:
        r, rf = _build_page_stream(page)
        raw_parts.append(r)
        refs.extend(rf)
    return "".join(raw_parts), refs


def _resolve_pagespans(pages_by_no: dict, refs: list[_CharRef]) -> list:
    """Resolve matched char refs (which may span pages) into per-page spans.

    Returns ``[{"page": n, "spanBboxes": [...], "blockBbox": [...]}, ...]`` in
    reading order (first matched page first).  Each page's bboxes are computed
    only from that page's own geometry, so a cross-page match is never drawn on
    the wrong page.
    """
    order: list[int] = []
    by_page: dict[int, list[_CharRef]] = {}
    for r in refs:
        if r.page not in by_page:
            by_page[r.page] = []
            order.append(r.page)
        by_page[r.page].append(r)

    page_spans = []
    for pno in order:
        page = pages_by_no[pno]
        rs = by_page[pno]
        by_line: dict[tuple[int, int], list[_CharRef]] = {}
        for r in rs:
            by_line.setdefault((r.block, r.line), []).append(r)
        span_bboxes = []
        for _key, lr in by_line.items():
            xs0 = min(_char_bbox(page, r)[0] for r in lr)
            ys0 = min(_char_bbox(page, r)[1] for r in lr)
            xs1 = max(_char_bbox(page, r)[2] for r in lr)
            ys1 = max(_char_bbox(page, r)[3] for r in lr)
            span_bboxes.append([_round(xs0), _round(ys0), _round(xs1), _round(ys1)])
        blocks = [page["blocks"][b]["bbox"] for b in sorted({r.block for r in rs})]
        block_bbox = [
            _round(min(bb[0] for bb in blocks)), _round(min(bb[1] for bb in blocks)),
            _round(max(bb[2] for bb in blocks)), _round(max(bb[3] for bb in blocks)),
        ]
        page_spans.append({"page": pno, "spanBboxes": span_bboxes, "blockBbox": block_bbox})
    return page_spans


def _result(status, confidence, pages_by_no, matched_refs, quote) -> QuoteMatch:
    page_spans = _resolve_pagespans(pages_by_no, matched_refs)
    if not page_spans:
        return QuoteMatch("unlocated", 0.0)
    first = page_spans[0]
    return QuoteMatch(status, confidence, first["page"],
                      first["spanBboxes"], first["blockBbox"], page_spans, quote)


def _runs(pages: list[dict]) -> list[list[dict]]:
    """Split pages into runs of consecutive pages that carry searchable text.
    A quote may cross a page break inside a run, never a gap: a missing page
    or a page with no text layer (an image-only scan) ends the run."""
    runs, cur = [], []
    for p in pages:
        has_text = any(line["chars"] for b in p["blocks"] for line in b["lines"])
        if not has_text or (cur and p["page"] != cur[-1]["page"] + 1):
            if cur:
                runs.append(cur)
            cur = []
        if has_text:
            cur.append(p)
    if cur:
        runs.append(cur)
    return runs


def _exact_in(run: list[dict], qn: str, quote: str) -> list[QuoteMatch]:
    pages_by_no = {p["page"]: p for p in run}
    raw, refs = _build_stream(run)
    norm, nmap = normalize_with_map(raw)
    out, pos = [], norm.find(qn)
    while pos != -1:
        matched = [r for r in refs[nmap[pos]:nmap[pos + len(qn) - 1] + 1] if r is not None]
        if matched:
            out.append(_result("located", 100.0, pages_by_no, matched, quote))
        pos = norm.find(qn, pos + len(qn))
    return out


def _fuzzy_in(run: list[dict], qn: str, quote: str, threshold: float) -> QuoteMatch | None:
    from rapidfuzz import fuzz
    pages_by_no = {p["page"]: p for p in run}
    raw, refs = _build_stream(run)
    norm, nmap = normalize_with_map(raw)
    if not norm:
        return None
    al = fuzz.partial_ratio_alignment(qn, norm, score_cutoff=threshold)
    if al is None:
        return None
    # partial_ratio aligns the SHORTER string inside the longer one, so a
    # source shorter than the quote scores 100 on a fragment of it. Score the
    # quote against the matched window as a whole, and refuse a window much
    # shorter than the quote.
    window = norm[al.dest_start:al.dest_end]
    score = fuzz.ratio(qn, window)
    if len(window) < 0.9 * len(qn) or score < threshold:
        return None
    end_idx = min(max(al.dest_start, al.dest_end - 1), len(nmap) - 1)  # dest_end is exclusive
    matched = [r for r in refs[nmap[al.dest_start]:nmap[end_idx] + 1] if r is not None]
    return _result("approx", round(score, 1), pages_by_no, matched, quote) if matched else None


def locate_quote(pages: list[dict], quote: str, *,
                 fuzzy_threshold: float = 92.0,
                 page_hint: int | None = None) -> QuoteMatch:
    """Locate ``quote`` in the supplied (candidate) ``pages``.

    Pages are taken in reading order and grouped into runs of consecutive
    searchable pages (see ``_runs``); within a run they form ONE stream, so a
    quote that wraps a page break is found. Exact match first (``located``,
    confidence 100), every occurrence counted; ``occurrences`` > 1 means
    ambiguous, and ``page_hint`` (1-indexed bundle page) picks the occurrence
    nearest the hinted page without reordering anything. Failing that, a fuzzy
    alignment that must cover the whole quote (``approx``), tried over each
    run and each page so a near-miss fragment elsewhere cannot mask a
    qualifying window. Otherwise ``unlocated``: never faked.
    """
    qn, _ = normalize_with_map(quote)
    if not qn or not pages:
        return QuoteMatch("unlocated", 0.0)
    runs = _runs(sorted(pages, key=lambda p: p["page"]))

    hits = [m for run in runs for m in _exact_in(run, qn, quote)]
    if hits:
        chosen = min(hits, key=lambda m: abs(m.page - page_hint)) if page_hint is not None else hits[0]
        chosen.occurrences = len(hits)
        return chosen

    try:
        import rapidfuzz  # noqa: F401
    except ImportError:
        raise SystemExit("The rapidfuzz package is required (see Prerequisites in SKILL.md).") from None
    best = None
    for run in runs:
        for sub in [run] + ([[p] for p in run] if len(run) > 1 else []):
            m = _fuzzy_in(sub, qn, quote, fuzzy_threshold)
            if m and (best is None or m.confidence > best.confidence):
                best = m
    return best or QuoteMatch("unlocated", 0.0)
