#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf>=1.24", "rapidfuzz>=3"]
# ///
"""source_walk — a compiled .lplead -> one printable PDF page per citation.

Each page has two parts:

  top third    the draft passage that carries the citation. The words the
               citation supports are in black; the rest of the paragraph and
               its neighbouring sub-paragraphs are in grey, for context.
  lower part   the cited bundle page, cropped round the quoted words, which
               are highlighted from the PDF text layer. A quote that runs
               across a page break shows both pages, one above the other.

The status of every citation is printed on its page. A quote the compiler
could not find gets a page that says so, with no crop and no highlight. An
approximate (fuzzy) match is highlighted in orange and labelled; an ambiguous
quote (one that occurs in more than one place) is labelled with the number of
occurrences. A cover page gives the grounding figures and lists every
citation that is not an exact, unique match.

Usage:
    python3 source_walk.py <draft.lplead> <case.lbundle> <out.pdf>
        [--auth auth.lbundle] [--title "Footer / cover title"] [--no-cover]

Run compile_pleading.py first: the pins are read from <case.lbundle>/pleading.json.
Requires PyMuPDF 1.24 or later.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import sys

import fitz  # PyMuPDF

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from compile_pleading import CITE_RE, _parse_attrs, check_anchors  # noqa: E402  (same grammar as the compiler)

MARK = "\x00"
HEAD_RE = re.compile(r"^#+\s+(.*)$")
NUM_RE = re.compile(r"^(\d+)\.\s+(.*)$", re.S)
LET_RE = re.compile(r"^\(?([a-z]{1,4})[.)]\s+(.*)$", re.S)

A4 = fitz.paper_rect("a4")
W, H = A4.width, A4.height
MM = 72 / 25.4
M = 12 * MM
TOP = fitz.Rect(M, 9 * MM, W - M, H / 3 - 3 * MM)
BOT = fitz.Rect(M, H / 3 + 9 * MM, W - M, H - 11 * MM)
GREY = (0.55, 0.55, 0.55)
CSS = ("body{font-family:serif;font-size:12pt;line-height:1.28;margin:0}"
       ".g{color:#9a9a9a;font-size:9.5pt;margin:0 0 3pt 0}"
       ".s{color:#9a9a9a;font-size:8.5pt;letter-spacing:.4pt;margin:0 0 3pt 0}"
       ".l{color:#8a8a8a;font-size:10pt;font-weight:bold;margin:0 0 4pt 0}"
       ".c{color:#000;margin:3pt 0 5pt 0}")
STATUS_COL = {"located": (0, 0.45, 0), "approx": (0.85, 0.45, 0),
              "ambiguous": (0.75, 0.3, 0), "unlocated": (0.8, 0, 0)}


def ws(t: str) -> str:
    return re.sub(r"\s+", " ", t).strip()


def parse_blocks(text: str):
    """Split the draft into display blocks and classify each.

    Anchors are found in the whole text first (exactly as the compiler finds
    them), so a blank line inside a quoted value cannot split an anchor, and a
    block holding nothing but anchors is joined to the paragraph above it.
    Returns (blocks, anchors): anchors = [(match, block index, k)] in order."""
    matches = list(CITE_RE.finditer(text))
    tok = lambda n: f"\x01{n}\x02"
    prot, last = [], 0
    for n, m in enumerate(matches):
        prot.append(text[last:m.start()]); prot.append(tok(n)); last = m.end()
    prot.append(text[last:])
    prot = "".join(prot)
    TOK = re.compile(r"\x01(\d+)\x02")

    raws = []
    for b in [b.strip() for b in re.split(r"\n\s*\n", prot) if b.strip()]:
        if b.startswith("#") and "\n" in b:  # a heading is one line; what follows is a new block
            head, rest = b.split("\n", 1)
            parts = [head.strip(), rest.strip()]
        else:
            parts = [b]
        for part in parts:
            if not part:
                continue
            if not TOK.sub("", part).strip() and raws and not raws[-1].startswith("#"):
                raws[-1] += " " + part  # anchors alone: they belong to the proposition above
            else:
                raws.append(part)

    blocks, sec, num, lead, plain_n = [], "", "", "", 0
    for raw in raws:
        ids = [int(x) for x in TOK.findall(raw)]
        body = TOK.sub(MARK, raw)
        m = HEAD_RE.match(body)
        if m:
            sec = ws(m.group(1).replace(MARK, ""))
            num, lead = "", ""  # a new section starts its own paragraph context
            blocks.append(dict(kind="head", sec=sec, num="", let="", lead="", body=m.group(1), ids=ids))
            continue
        m = NUM_RE.match(body)
        if m:
            num = m.group(1)
            lead = ws(m.group(2).replace(MARK, ""))
            blocks.append(dict(kind="num", sec=sec, num=num, let="", lead=lead, body=m.group(2), ids=ids))
            continue
        m = LET_RE.match(body)
        if m and num:
            blocks.append(dict(kind="let", sec=sec, num=num, let=m.group(1), lead=lead, body=m.group(2), ids=ids))
            continue
        plain_n += 1
        blocks.append(dict(kind="plain", sec=sec, num="", let="", lead="", body=body, ids=ids, pn=plain_n))
    for b in blocks:
        b["plain"] = ws(b["body"].replace(MARK, ""))
    where = {}
    for bi, b in enumerate(blocks):
        for k, n in enumerate(b["ids"]):
            where[n] = (bi, k)
    return blocks, [(m, *where[n]) for n, m in enumerate(matches)]


def sha(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def label(b: dict) -> str:
    if b["kind"] == "num":
        return f"para {b['num']}"
    if b["kind"] == "let":
        return f"para {b['num']}({b['let']})"
    if b["kind"] == "head":
        return "heading"
    return f"paragraph {b['pn']}"


def prefix(b: dict) -> str:
    return {"num": f"{b['num']}. ", "let": f"({b['let']}) "}.get(b["kind"], "")


def marked(b: dict, k: int) -> str:
    """The block with the words leading up to its k-th citation in bold."""
    parts = [ws(x) for x in b["body"].split(MARK)]
    before, cur, after = " ".join(parts[:k]).strip(), parts[k], " ".join(parts[k + 1:]).strip()
    if not cur:  # a further citation on the same proposition: show the proposition again
        j = k - 1
        while j >= 0 and not parts[j]:
            j -= 1
        cur = parts[j] if j >= 0 else ""
        before = " ".join(parts[:max(j, 0)]).strip()
    if len(before) > 320:
        before = "… " + before[-320:].split(" ", 1)[-1]
    if len(after) > 220:
        after = after[:220].rsplit(" ", 1)[0] + " …"
    g = lambda t: f'<span style="color:#9a9a9a">{html.escape(t)}</span> ' if t else ""
    return (g(before) + f"<b>{html.escape(cur)}</b> " + g(after)).strip()


def short(s: str, n: int = 210) -> str:
    s = html.escape(s)
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + " …"


def status_of(a: dict) -> str:
    if a.get("status") == "located" and (a.get("occurrences") or 0) > 1:
        return "ambiguous"
    return a.get("status") or "unlocated"


def box(pg, rect, h, css, scale_low):
    """Page.insert_htmlbox, but never silently blank: if the text does not fit
    at `scale_low`, shrink it without limit rather than drop it."""
    if pg.insert_htmlbox(rect, h, css=css, scale_low=scale_low)[0] < 0:
        pg.insert_htmlbox(rect, h, css=css, scale_low=0)


def small(pg, rect, h, size):
    """Short line of text; HTML so any script (accents, Polish, Greek) renders."""
    box(pg, rect, h, f"body{{font-family:sans-serif;font-size:{size}pt;margin:0}}p{{margin:0}}", 0.5)


_WORK = {}


def work_page(src, pno: int):
    """A one-page working copy of bundle page `pno` (0-based) with visible
    annotations baked into the page and any /Rotate removed, so the crop shows
    the page as a reader sees it and the text-layer coordinates (fractions of
    the displayed page) land on the right words."""
    key = (id(src), pno)
    if key not in _WORK:
        d = fitz.open()
        d.insert_pdf(src, from_page=pno, to_page=pno)
        try:
            d.bake(annots=True, widgets=True)
        except Exception:  # noqa: BLE001 - a page with a broken annotation still renders
            pass
        if d[0].rotation:
            d[0].remove_rotation()
        _WORK[key] = d
    return _WORK[key]


def draw_crop(pg, rect, src, span, colour):
    """Show the source page cropped round the quoted words inside `rect`.
    The crop always contains every highlighted box: a tall quote is shown at a
    smaller scale rather than cut off."""
    wd = work_page(src, span["page"] - 1)
    r = wd[0].rect
    boxes = span.get("spanBboxes") or []
    ch = min(r.height, r.width * rect.height / rect.width)
    if boxes:
        uy0 = min(q[1] for q in boxes) * r.height
        uy1 = max(q[3] for q in boxes) * r.height
        ch = min(r.height, max(ch, (uy1 - uy0) + 24))
        cy = (uy0 + uy1) / 2
        y0 = cy - ch * 0.42 if (uy1 - uy0) + 24 < ch * 0.84 else cy - ch / 2
    else:
        y0 = 0.3 * r.height - ch * 0.42
    y0 = max(0, min(r.height - ch, y0))
    clip = fitz.Rect(r.x0, r.y0 + y0, r.x1, r.y0 + y0 + ch)
    sc = min(rect.width / r.width, rect.height / ch)
    dest = fitz.Rect(rect.x0, rect.y0, rect.x0 + r.width * sc, rect.y0 + ch * sc)
    pg.show_pdf_page(dest, wd, 0, clip=clip)
    pg.draw_rect(dest, color=(0.7, 0.7, 0.7), width=0.5)
    for q in boxes:
        hr = fitz.Rect(dest.x0 + q[0] * r.width * sc, dest.y0 + (q[1] * r.height - y0) * sc,
                       dest.x0 + q[2] * r.width * sc, dest.y0 + (q[3] * r.height - y0) * sc) + (-1, -1.5, 1, 1.5)
        if hr.y1 > dest.y0 and hr.y0 < dest.y1:
            pg.draw_rect(hr & dest, color=None, fill=colour, fill_opacity=0.38, overlay=True)
            pg.draw_line((hr.x0, min(hr.y1, dest.y1)), (hr.x1, min(hr.y1, dest.y1)), color=(0, 0, 0), width=0.9)
    return dest


def main():
    ap = argparse.ArgumentParser(description="Build a source walk PDF: one page per citation.")
    ap.add_argument("pleading", help="the anchored .lplead (already compiled)")
    ap.add_argument("lbundle", help="the case.lbundle it was compiled against")
    ap.add_argument("out", help="output PDF path")
    ap.add_argument("--auth", default=None, help="authorities .lbundle (for bundle=auth anchors)")
    ap.add_argument("--title", default=None, help="title for the cover page and the page footer")
    ap.add_argument("--no-cover", action="store_true", help="omit the cover page")
    args = ap.parse_args()

    pj = os.path.join(args.lbundle, "pleading.json")
    if not os.path.exists(pj):
        sys.exit(f"{pj} not found: run compile_pleading.py first.")
    P = json.load(open(pj, encoding="utf-8"))
    anchors = [a for p in P["propositions"] for a in p["anchors"]]
    stale = "Run compile_pleading.py again."
    text = open(args.pleading, encoding="utf-8").read()

    # The pins must belong to this draft and these PDFs, or nothing is printed.
    if P.get("draftSha256") and P["draftSha256"] != hashlib.sha256(text.encode("utf-8")).hexdigest():
        sys.exit(f"The draft has changed since it was compiled. {stale}")
    main_pdf = os.path.join(args.lbundle, "bundle.pdf")
    if not os.path.exists(main_pdf):
        sys.exit(f"{main_pdf} not found.")
    if P.get("bundleSha256") and P["bundleSha256"] != sha(main_pdf):
        sys.exit(f"{main_pdf} is not the bundle the draft was compiled against. {stale}")
    docs = {"main": fitz.open(main_pdf), "auth": None}
    needs_auth = any(a.get("bundle") == "auth" and a.get("page") for a in anchors)
    if args.auth:
        auth_pdf = os.path.join(args.auth, "bundle.pdf")
        if not os.path.exists(auth_pdf):
            sys.exit(f"{auth_pdf} not found.")
        if P.get("authSha256") and P["authSha256"] != sha(auth_pdf):
            sys.exit(f"{auth_pdf} is not the authorities bundle the draft was compiled against. {stale}")
        if not P.get("authSha256") and P.get("draftSha256"):
            sys.exit("The draft was compiled without an authorities bundle; do not pass --auth, "
                     f"or compile with --auth. {stale}")
        docs["auth"] = fitz.open(auth_pdf)
    elif needs_auth or P.get("authSha256"):
        sys.exit("The draft was compiled against an authorities bundle: pass the same one with --auth.")

    check_anchors(text)
    blocks, found = parse_blocks(text)
    for n, (m, bi, k) in enumerate(found, 1):
        if not _parse_attrs(m.group(1)).get("q"):
            sys.exit(f"Citation {n} ({label(blocks[bi])}) has no q= value. Every anchor needs the "
                     "verbatim quote; fix the draft and compile again.")
    cites = [(bi, k) for (m, bi, k) in found]
    if len(cites) != len(anchors):
        sys.exit(f"The draft has {len(cites)} citations but pleading.json has {len(anchors)}. {stale}")
    for n, ((m, bi, k), a) in enumerate(zip(found, anchors), 1):
        at = _parse_attrs(m.group(1))
        same = (at.get("q") == a["quote"] and at.get("src") == a.get("src") and at.get("loc") == a.get("loc"))
        if not same:
            sys.exit(f"Citation {n} ({label(blocks[bi])}) does not match pleading.json. {stale}")

    title = args.title or os.path.splitext(os.path.basename(args.pleading))[0]
    counts = {"located": 0, "approx": 0, "ambiguous": 0, "unlocated": 0}
    for a in anchors:
        counts[status_of(a)] += 1

    res = fitz.open()
    toc = []
    off = 0
    if not args.no_cover:
        pg = res.new_page(width=W, height=H)
        rows = "".join(
            f"<tr><td>{n}</td><td>{html.escape(label(blocks[bi]))}</td><td><b>{status_of(a)}</b></td>"
            f"<td>{short(a.get('loc') or a.get('src') or '', 40)}</td><td>{short(a['quote'], 90)}"
            f"{' (' + html.escape(a['reason']) + ')' if a.get('reason') else ''}</td></tr>"
            for n, ((bi, k), a) in enumerate(zip(cites, anchors), 1) if status_of(a) != "located")
        h = (f"<h2>{html.escape(title)}</h2><p>Source walk: one page per citation, "
             f"{len(anchors)} citations.</p>"
             f"<p>Located {counts['located']} · approx {counts['approx']} · "
             f"ambiguous {counts['ambiguous']} · unlocated {counts['unlocated']}</p>")
        h += ("<p>Citations that are not an exact, unique match:</p><table>"
              "<tr><th>#</th><th>Where</th><th>Status</th><th>Label</th><th>Quote</th></tr>" + rows + "</table>"
              if rows else "<p>Every quote was found once, exactly, in the bundle.</p>")
        h += ("<p style='color:#777;font-size:9pt'>A located quote shows that the words are in the bundle "
              "at that place. Whether they support the proposition is for the reader.</p>")
        box(pg, fitz.Rect(M, 15 * MM, W - M, H - 15 * MM), h,
            "body{font-family:sans-serif;font-size:10pt}td,th{padding:2pt 4pt;"
                              "vertical-align:top;font-size:8.5pt;text-align:left}", 0.3)
        toc.append([1, "Grounding summary", 1])
        off = 1

    seen_sec, last_para = set(), None
    for n, ((bi, k), a) in enumerate(zip(cites, anchors), 1):
        b = blocks[bi]
        st = status_of(a)
        pg = res.new_page(width=W, height=H)
        prev = blocks[bi - 1] if b["kind"] == "let" and bi > 0 and blocks[bi - 1]["kind"] == "let" \
            and blocks[bi - 1]["num"] == b["num"] else None
        nxt = blocks[bi + 1] if b["kind"] in ("num", "let") and bi + 1 < len(blocks) \
            and blocks[bi + 1]["kind"] == "let" and blocks[bi + 1]["num"] == b["num"] else None
        h = f'<p class="s">{html.escape(b["sec"])}</p>' if b["sec"] else ""
        if b["kind"] == "let":
            h += f'<p class="l">{b["num"]}. {short(b["lead"], 190)}</p>'
        if prev:
            h += f'<p class="g">({prev["let"]}) {short(prev["plain"])}</p>'
        h += f'<p class="c">{html.escape(prefix(b))}{marked(b, k)}</p>'
        if nxt:
            h += f'<p class="g">({nxt["let"]}) {short(nxt["plain"])}</p>'
        box(pg, TOP, h, CSS, 0.35)

        y = H / 3
        pg.draw_line((M, y), (W - M, y), color=GREY, width=0.7)
        where = "AUTHORITIES" if a.get("bundle") == "auth" else "BUNDLE"
        cap = f"SOURCE: {a.get('loc') or a.get('src') or ''}"
        if a.get("page"):
            cap += f"   ({where.lower()} p. {a['page']})"
        rgb = "#%02x%02x%02x" % tuple(int(c * 255) for c in STATUS_COL[st])
        tag = st.upper()
        if st == "approx":
            tag += f" {a.get('confidence', 0):.0f}%"
        if (a.get("occurrences") or 0) > 1:
            tag += f": found in {a['occurrences']} places, one shown"
        small(pg, fitz.Rect(M, y + 1.2 * MM, W - M - 55 * MM, y + 9.5 * MM),
              f"<b>{html.escape(cap)}</b><br><b style='color:{rgb};font-size:8pt'>{html.escape(tag)}</b>", 9.5)
        small(pg, fitz.Rect(W - M - 55 * MM, y + 1.2 * MM, W - M, y + 6 * MM),
              f"<p style='text-align:right;color:#737373'>{html.escape(label(b))} · citation {n} of {len(anchors)}</p>", 8)

        src = docs["auth" if a.get("bundle") == "auth" else "main"]
        spans = a.get("pageSpans") or ([{"page": a["page"], "spanBboxes": a.get("spanBboxes") or []}]
                                       if a.get("page") else [])
        if st == "unlocated" or not spans or src is None:
            why = a.get("reason") or ("the authorities bundle was not supplied (--auth)" if src is None
                                      else "the quoted words were not found in the bundle")
            box(pg, fitz.Rect(BOT.x0, BOT.y0 + 10 * MM, BOT.x1, BOT.y0 + 80 * MM),
                              f"<p><b>Not located.</b> {html.escape(why[0].upper() + why[1:])}. "
                              "Nothing is highlighted.</p><p>Quoted words:</p>"
                              f"<p><i>{html.escape(a['quote'])}</i></p>",
                              "body{font-family:sans-serif;font-size:11pt;color:#900}", 0.3)
        else:
            colour = (1, 0.55, 0) if st == "approx" else (1, 0.86, 0)
            slot = (BOT.height - 4 * MM * (len(spans) - 1)) / len(spans)
            for i, span in enumerate(spans):
                r = fitz.Rect(BOT.x0, BOT.y0 + i * (slot + 4 * MM), BOT.x1, BOT.y0 + i * (slot + 4 * MM) + slot)
                d = draw_crop(pg, r, src, span, colour)
                if len(spans) > 1:
                    small(pg, fitz.Rect(d.x1 - 40 * MM, d.y0 - 4 * MM, d.x1, d.y0),
                          f"<p style='text-align:right;color:#8c8c8c'>p. {span['page']} "
                          f"(part {i + 1} of {len(spans)})</p>", 7)
        small(pg, fitz.Rect(M, H - 8 * MM, W - M - 25 * MM, H - 3 * MM),
              f"<p style='color:#8c8c8c'>{html.escape(title)}</p>", 7)
        small(pg, fitz.Rect(W - M - 25 * MM, H - 8 * MM, W - M, H - 3 * MM),
              f"<p style='text-align:right;color:#8c8c8c'>{n + off} / {len(anchors) + off}</p>", 7)

        if b["sec"] and b["sec"] not in seen_sec:
            toc.append([1, b["sec"], n + off])
            seen_sec.add(b["sec"])
        para_key = (b["sec"], b["num"]) if b["num"] else (b["sec"], label(b))
        if para_key != last_para:
            lvl = 2 if seen_sec else 1
            name = f"para {b['num']}" if b["num"] else label(b)
            toc.append([lvl, f"{name}  {(b['lead'] or b['plain'])[:60]}", n + off])
            last_para = para_key
    res.set_toc(toc)
    res.save(args.out, garbage=4, deflate=True)
    print(f"built {args.out}: {len(res)} pages ({len(anchors)} citations); "
          f"located {counts['located']}, approx {counts['approx']}, "
          f"ambiguous {counts['ambiguous']}, unlocated {counts['unlocated']}")


if __name__ == "__main__":
    main()
