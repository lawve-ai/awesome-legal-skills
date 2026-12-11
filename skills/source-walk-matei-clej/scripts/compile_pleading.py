#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf>=1.24", "rapidfuzz>=3"]
# ///
"""compile_pleading — ground an authoring `.lplead` against a `.lbundle`.

Reads the authoring pleading (prose with inline ``[[cite: ...]]`` anchors that
carry the *verbatim* supporting quote), locates each quote inside the bundle's
text layer, and emits:

    pleading.json   compiled propositions with resolved span/block bboxes
    report.txt      grounding report (located / approx / unlocated counts)

A quote that cannot be matched exactly or by high-threshold fuzzy alignment is
reported ``unlocated`` — never given a fabricated highlight.

Authoring anchor syntax (inside the pleading text):

    The applicant has served fourteen months.[[cite: src=expert-report
      q="he has to date served fourteen months" loc="§42" page=12]]

Attributes:  src (source id / label / title substring; optional),
             q   (the verbatim quote — required),
             loc (human label shown in the UI; optional),
             page (1-indexed bundle page hint; optional).

Usage:
    python3 compile_pleading.py <pleading.lplead> <case.lbundle> [--out pleading.json]
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from linked_pleading import locate_quote, QuoteMatch, FORMAT_VERSION  # noqa: E402

# Quote-aware: a "]]" inside a quoted value (e.g. q="""… [[a note]] …""") does
# not end the anchor.
CITE_RE = re.compile(r'\[\[cite:((?:"""[\s\S]*?"""|"[^"]*"|=\s*\'[^\']*\'|[^\]"]|\](?!\]))*?)\]\]')
_SENT_END = re.compile(r"[.;:!?]['\")\]]?\s+")


# --------------------------------------------------------------------------- #
# Parsing the authoring format                                                #
# --------------------------------------------------------------------------- #

_ATTR_RE = re.compile(r'''(\w+)\s*=\s*("""[\s\S]*?"""|"[^"]*"|'[^']*'|[^\s"'][^\s]*)''')


def _parse_attrs(body: str) -> dict:
    """Parse ``src=… q="…" loc="…" page=…`` into a dict, left to right.

    Each value is consumed whole before the next attribute is read, so text
    inside one value (e.g. a single-quoted q containing q=\"\"\"X\"\"\") is never taken for another
    attribute. Value forms: triple-quoted (for quotes containing both kinds of
    quotation mark), double-quoted, single-quoted, or a bare word. Anything
    that is not an attribute raises ValueError.
    """
    attrs: dict[str, str] = {}
    pos, body = 0, body.strip()
    while pos < len(body):
        m = _ATTR_RE.match(body, pos)
        if not m:
            raise ValueError(f"cannot read the anchor from {body[pos:pos + 40]!r}")
        k, v = m.group(1).lower(), m.group(2)
        if v.startswith('"""'):
            v = v[3:-3]
        elif v[0] in "\"'":
            v = v[1:-1]
        attrs.setdefault(k, v.strip())
        pos = m.end()
        while pos < len(body) and body[pos].isspace():
            pos += 1
    return attrs


def check_anchors(text: str) -> None:
    """Refuse a draft with an anchor the parser cannot read, instead of
    dropping it: every "[[cite:" must open a complete, readable anchor."""
    covered = [(m.start(), m.end()) for m in CITE_RE.finditer(text)]
    for o in re.finditer(r"\[\[cite:", text):
        if not any(a <= o.start() < b for a, b in covered):
            line = text.count("\n", 0, o.start()) + 1
            raise SystemExit(f"Line {line}: an anchor is not closed or has an unclosed quotation mark: "
                             f"{text[o.start():o.start() + 60]!r}")
    for m in CITE_RE.finditer(text):
        try:
            _parse_attrs(m.group(1))
        except ValueError as e:
            line = text.count("\n", 0, m.start()) + 1
            raise SystemExit(f"Line {line}: {e}") from None


def _last_sentence(text: str) -> tuple[str, int]:
    """Return (sentence, start_offset) for the trailing sentence of ``text``."""
    stripped = text.rstrip()
    if not stripped:
        return "", len(text)
    # Find the last sentence terminator that is NOT the final char.
    last = 0
    for m in _SENT_END.finditer(stripped):
        last = m.end()
    # Also never cross a blank-line paragraph break.
    para = stripped.rfind("\n\n")
    start = max(last, para + 2 if para != -1 else 0)
    return stripped[start:].strip(), start


def parse_lplead(text: str):
    """Split the document into propositions, grouping consecutive cites.

    Returns (propositions, spans) where:
      propositions = [{ordinal, text, anchors:[{src,quote,loc,page}]}]
      spans        = [(abs_start, abs_end, ordinal)] proposition ranges in `text`
                     and [('cite', abs_start, abs_end, ordinal, label)] cite ranges
    """
    matches = list(CITE_RE.finditer(text))
    # group consecutive cites separated only by whitespace
    groups: list[list[re.Match]] = []
    for m in matches:
        if groups and text[groups[-1][-1].end():m.start()].strip() == "":
            groups[-1].append(m)
        else:
            groups.append([m])

    propositions = []
    prop_spans = []
    cite_spans = []
    last_idx = 0
    for ordinal, grp in enumerate(groups):
        g_start, g_end = grp[0].start(), grp[-1].end()
        preceding = text[last_idx:g_start]
        sent, off = _last_sentence(preceding)
        abs_start = last_idx + off
        anchors = []
        labels = []
        for m in grp:
            a = _parse_attrs(m.group(1))
            if not a.get("q"):
                continue
            anchors.append({
                "src": a.get("src"), "quote": a["q"],
                "loc": a.get("loc"), "page": int(a["page"]) if a.get("page", "").isdigit() else None,
                "bundle": "auth" if a.get("bundle", "").lower() in ("auth", "authorities") else "main",
                "cls": a.get("class") or None,
            })
            labels.append(a.get("loc") or a.get("src") or "src")
        if not anchors:
            last_idx = g_end
            continue
        propositions.append({"ordinal": ordinal, "text": sent, "anchors": anchors})
        prop_spans.append((abs_start, g_start, ordinal))
        cite_spans.append(("cite", g_start, g_end, ordinal, ", ".join(labels)))
        last_idx = g_end
    # renumber ordinals densely
    for i, p in enumerate(propositions):
        p["ordinal"] = i
    for i, s in enumerate(prop_spans):
        prop_spans[i] = (s[0], s[1], i)
    for i, s in enumerate(cite_spans):
        cite_spans[i] = ("cite", s[1], s[2], i, s[4])
    return propositions, prop_spans, cite_spans, text


# --------------------------------------------------------------------------- #
# HTML rendering of the pleading (left pane)                                   #
# --------------------------------------------------------------------------- #

def render_html(text: str, prop_spans, cite_spans) -> str:
    """Render the full pleading to HTML, wrapping propositions and cite markers.

    At any offset, emitted order is: proposition closes, then the cite marker
    (a cite always begins exactly where its proposition ends), then proposition
    opens.  Cite ranges are replaced by a superscript and their source text is
    dropped.
    """
    opens: dict[int, list[int]] = {}
    closes: dict[int, list[int]] = {}
    for (s, e, ordn) in prop_spans:
        opens.setdefault(s, []).append(ordn)
        closes.setdefault(e, []).append(ordn)
    cites: dict[int, tuple[int, int, str]] = {}
    for (_t, s, e, ordn, label) in cite_spans:
        cites[s] = (e, ordn, label)

    out: list[str] = []
    buf: list[str] = []

    def flush():
        if buf:
            esc = html.escape("".join(buf)).replace("\n\n", "</p><p>").replace("\n", "<br>")
            out.append(esc)
            buf.clear()

    i, n = 0, len(text)
    while i <= n:
        if i in closes:
            flush()
            out.extend("</span>" for _ in closes[i])
        if i in cites:
            flush()
            end, ordn, label = cites[i]
            out.append(f'<sup class="cite" data-i="{ordn}" title="{html.escape(label)}">'
                       f'[{html.escape(label)}]</sup>')
            i = end
            continue
        if i in opens:
            flush()
            for ordn in opens[i]:
                out.append(f'<span class="prop" id="prop-{ordn}" data-i="{ordn}">')
        if i < n:
            buf.append(text[i])
        i += 1
    flush()
    html_out = "<p>" + "".join(out) + "</p>"
    # light Markdown: a paragraph that is only a heading line -> bold heading
    html_out = re.sub(r"<p>#{1,6}\s*(.*?)</p>", r'<p class="lp-h">\1</p>', html_out)
    # pleading indentation: numbered paragraphs get a hanging indent, lettered
    # sub-paragraphs a deeper one (leaders sit outside prop spans, so a plain
    # prefix match on the paragraph text is safe)
    html_out = re.sub(r"<p>(\d{1,3}\.\s)", r'<p class="lp-num">\1', html_out)
    html_out = re.sub(r"<p>([a-z]\.\s)", r'<p class="lp-sub">\1', html_out)
    return html_out


# --------------------------------------------------------------------------- #
# Grounding                                                                    #
# --------------------------------------------------------------------------- #

def _candidate_pages(pages, sources, anchor):
    """Restrict search pages by ``src=`` where provided.

    Returns ``(pages, unresolved_src)`` with pages in READING ORDER — cross-page
    matching depends on that order, so the ``page=`` hint must never
    reorder it (it is passed to ``locate_quote`` instead, where it picks among
    multiple exact occurrences).  A ``src=`` that matches no source does NOT
    silently widen the search to the whole bundle — that could highlight the
    same words in the wrong document.  Instead the caller is told the
    restriction was unresolved and forces the anchor ``unlocated``.
    """
    sub = pages
    unresolved_src = False
    src = anchor.get("src")
    if src:
        key = src.strip().lower()
        match = None
        # Exact id first, then exact label, then title substring; a tie at the
        # winning level is refused rather than resolved by bundle order.
        for test in (lambda s: str(s.get("id", "")).lower() == key,
                     lambda s: str(s.get("label", "")).lower() == key,
                     lambda s: key in str(s.get("title", "")).lower()):
            hits = [s for s in sources if test(s)]
            if len(hits) == 1:
                match = hits[0]
                break
            if len(hits) > 1:
                return [], True
        if match:
            lo, hi = match["startPage"], match["endPage"]
            sub = [p for p in pages if lo <= p["page"] <= hi]
        else:
            return [], True
    return sub, unresolved_src


def _sha(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _locate_per_source(pages, sources, quote, hint):
    """With no src=, search each source on its own, so that a quote can cross a
    page break inside one document but is never stitched together from the
    end of one document and the start of the next."""
    exact, approx = [], []
    for s in sources:
        sub = [p for p in pages if s["startPage"] <= p["page"] <= s["endPage"]]
        if not sub:
            continue
        m = locate_quote(sub, quote, page_hint=hint)
        (exact if m.status == "located" else approx if m.status == "approx" else []).append(m)
    pool = exact or approx
    if not pool:
        return QuoteMatch("unlocated", 0.0)
    best = min(pool, key=lambda m: abs(m.page - hint)) if hint else pool[0]
    if exact:
        best.occurrences = sum(max(m.occurrences, 1) for m in exact)
    return best


def _verify_bundle(path: str) -> None:
    """bundle.pdf must be the PDF the geometry was extracted from."""
    man = os.path.join(path, "manifest.json")
    want = json.load(open(man, encoding="utf-8")).get("bundleSha256") if os.path.exists(man) else None
    if want and want != _sha(os.path.join(path, "bundle.pdf")):
        raise SystemExit(f"{path}/bundle.pdf has changed since the bundle was built: rebuild it "
                         "with build_lbundle.py.")


def _load_lbundle(path: str):
    with open(os.path.join(path, "textlayer.json"), encoding="utf-8") as f:
        textlayer = json.load(f)
    with open(os.path.join(path, "sources.json"), encoding="utf-8") as f:
        sources = json.load(f)
    return textlayer["pages"], sources



# --------------------------------------------------------------------------- #
# Citation classes (colour coding)                                             #
# --------------------------------------------------------------------------- #
# Optional sidecar ``<lplead stem>.classes.json``:
#   {"classes": {"key": {"label": "...", "color": "#hex", "primary": true}},
#    "ranges": [{"bundle": "main"|"auth", "src": "hb", "from": 40, "to": 58,
#                "class": "finding", "offset": 1}],   # from/to in source page
#                                                      # numbers; viewer page = n + offset
#    "repetition": {"class": "repetition", "pleading_classes": ["ours", "theirs"]}}
# An anchor's explicit ``class=`` wins.  An anchor resolved to a pleading page
# whose quote also occurs on a page of a ``primary`` class is re-classed
# "repetition" and reported: the proposition should cite the primary source.

def _page_text(p):
    out = []
    for b in p.get("blocks", []):
        for l in b.get("lines", []):
            if "chars" in l:
                out.append("".join(c[0] for c in l["chars"]))
            else:
                out.append("".join(sp.get("text", "") for sp in l.get("spans", [])))
    return _norm_ws(" ".join(out))


def _norm_ws(t):
    t = t.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", "", t).lower()


def _apply_classes(lplead_path, page_html, propositions, pages, report_items):
    side = os.path.splitext(lplead_path)[0] + ".classes.json"
    if not os.path.exists(side):
        return page_html
    with open(side, encoding="utf-8") as f:
        cfg = json.load(f)
    classes = cfg.get("classes", {})
    for k, v in classes.items():
        # keys and colours are written into CSS: accept only plain tokens
        if not re.fullmatch(r"[A-Za-z0-9_-]+", k):
            raise SystemExit(f"classes.json: class key {k!r} must be letters, digits, - or _")
        if not re.fullmatch(r"#[0-9A-Fa-f]{3,8}|[A-Za-z]+", str(v.get("color", "#333"))):
            raise SystemExit(f"classes.json: colour for {k!r} must be a hex value or a colour name")
    ranges = cfg.get("ranges", [])
    rep = cfg.get("repetition") or {}
    rep_cls = rep.get("class")
    pleading_cls = set(rep.get("pleading_classes", []))
    primary = {k for k, v in classes.items() if v.get("primary")}

    def cls_for(bundle, page):
        for r in ranges:
            off = r.get("offset", 0)
            if r.get("bundle", "main") == bundle and page is not None and r["from"] + off <= page <= r["to"] + off:
                return r["class"]
        return None

    texts = None
    for prop in propositions:
        for a in prop["anchors"]:
            if a.get("cls"):
                continue
            c = cls_for(a.get("bundle", "main"), a.get("page"))
            if rep_cls and c in pleading_cls and a.get("bundle", "main") == "main":
                if texts is None:
                    texts = {p["page"]: _page_text(p) for p in pages}
                q = _norm_ws(a["quote"])
                hits = [pg for pg, t in texts.items() if q and q in t and cls_for("main", pg) in primary]
                if hits:
                    a["repeats"] = hits[:5]
                    c = rep_cls
                    print(f"  [repetition] prop {prop['ordinal']}: “{a['quote'][:60]}” cited to a pleading "
                          f"(p.{a.get('page')}); primary source at viewer p.{hits[0]} — cite that instead")
            a["cls"] = c or "unclassed"

    # recolour markers: one chip per anchor
    def chips(m):
        i = int(m.group(1))
        prop = next((p for p in propositions if p["ordinal"] == i), None)
        if not prop:
            return m.group(0)
        out = []
        for k, a in enumerate(prop["anchors"]):
            lab = html.escape(a.get("loc") or a.get("src") or "src")
            cl = classes.get(a["cls"], {}).get("label", a["cls"])
            out.append(f'<sup class="cite cc c-{a["cls"]}" data-i="{i}" data-k="{k}" '
                       f'title="{html.escape(cl)} — {lab}">[{lab}]</sup>')
        return "".join(out)
    page_html = re.sub(r'<sup class="cite" data-i="(\d+)"[^>]*>.*?</sup>', chips, page_html)

    css = [".cc{font-weight:600}", ".c-unclassed{color:#999!important}"]
    legend = []
    for k, v in classes.items():
        col = v.get("color", "#333")
        extra = ";text-decoration:underline wavy" if k == rep_cls else ""
        css.append(f".c-{k}{{color:{col}!important{extra}}}")
        n = sum(1 for p in propositions for a in p["anchors"] if a["cls"] == k)
        legend.append(f'<span style="white-space:nowrap;margin-right:12px"><span style="display:inline-block;'
                      f'width:10px;height:10px;border-radius:2px;background:{col};margin-right:4px"></span>'
                      f'{html.escape(v.get("label", k))} ({n})</span>')
    head = (f'<style>{"".join(css)}</style><div class="cite-legend" style="font:12px system-ui,sans-serif;'
            f'line-height:1.9;padding:6px 8px;margin-bottom:10px;border:1px solid #ddd;border-radius:4px;'
            f'background:#fafaf7"><b>Citation key:</b> {"".join(legend)}</div>')
    for it in report_items:
        pass
    return head + page_html


def compile_pleading(lplead_path: str, lbundle_path: str, out_path: str | None = None,
                     auth_lbundle_path: str | None = None):
    with open(lplead_path, encoding="utf-8") as f:
        text = f.read()
    check_anchors(text)
    for b in filter(None, (lbundle_path, auth_lbundle_path)):
        _verify_bundle(b)
    pages, sources = _load_lbundle(lbundle_path)
    auth_pages, auth_sources = (None, None)
    if auth_lbundle_path:
        auth_pages, auth_sources = _load_lbundle(auth_lbundle_path)

    propositions, prop_spans, cite_spans, raw = parse_lplead(text)
    page_html = render_html(raw, prop_spans, cite_spans)

    report_items = []
    counts = {"located": 0, "approx": 0, "unlocated": 0, "ambiguous": 0}
    for prop in propositions:
        for anchor in prop["anchors"]:
            is_auth = anchor.get("bundle") == "auth"
            reason = None
            if is_auth and auth_pages is None:
                # bundle=auth with no authorities bundle supplied: refuse to
                # fall back to the main bundle (wrong document class entirely).
                m = QuoteMatch("unlocated", 0.0)
                reason = "anchor targets the authorities bundle but none was supplied (--auth)"
                cand, unresolved_src = [], False
            else:
                b_pages = auth_pages if is_auth else pages
                b_sources = auth_sources if is_auth else sources
                cand, unresolved_src = _candidate_pages(b_pages, b_sources, anchor)
            if reason:
                pass
            elif unresolved_src:
                # src= named a source that does not exist — refuse to search the
                # whole bundle (would risk highlighting the wrong document).
                m = QuoteMatch("unlocated", 0.0)
                which = "authorities bundle" if is_auth else "bundle"
                reason = f"src '{anchor.get('src')}' matched no source in the {which}"
            elif anchor.get("src"):
                m = locate_quote(cand, anchor["quote"], page_hint=anchor.get("page"))
            else:
                m = _locate_per_source(cand, auth_sources if is_auth else sources,
                                       anchor["quote"], anchor.get("page"))
            anchor.update({
                "status": m.status, "confidence": m.confidence,
                "page": m.page, "spanBboxes": m.span_bboxes, "blockBbox": m.block_bbox,
                "pageSpans": m.page_spans, "occurrences": m.occurrences,
            })
            if reason:
                anchor["reason"] = reason
            counts[m.status] += 1
            if m.occurrences > 1:
                counts["ambiguous"] += 1
            report_items.append({
                "ordinal": prop["ordinal"], "status": m.status, "confidence": m.confidence,
                "src": anchor.get("src"), "loc": anchor.get("loc"),
                "page": m.page, "quote": anchor["quote"][:80], "reason": reason,
                "occurrences": m.occurrences, "bundle": anchor.get("bundle", "main"),
            })

    page_html = _apply_classes(lplead_path, page_html, propositions, pages, report_items)

    compiled = {
        "formatVersion": FORMAT_VERSION,
        "draftSha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
        "bundleSha256": _sha(os.path.join(lbundle_path, "bundle.pdf")),
        "authSha256": _sha(os.path.join(auth_lbundle_path, "bundle.pdf")) if auth_lbundle_path else None,
        "bundleRef": os.path.basename(lbundle_path),
        "authBundleRef": os.path.basename(auth_lbundle_path.rstrip("/")) if auth_lbundle_path else None,
        "title": os.path.splitext(os.path.basename(lplead_path))[0],
        "html": page_html,
        "propositions": propositions,
        "report": {"counts": counts, "items": report_items},
    }

    out_path = out_path or os.path.join(lbundle_path, "pleading.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(compiled, f, ensure_ascii=False, separators=(",", ":"))

    _print_report(compiled, out_path)
    return compiled


def _print_report(compiled: dict, out_path: str):
    c = compiled["report"]["counts"]
    total = c["located"] + c["approx"] + c["unlocated"]
    print(f"\nGrounding report — {total} anchor(s):")
    print(f"  located   {c['located']}")
    print(f"  approx    {c['approx']}")
    print(f"  unlocated {c['unlocated']}")
    if c.get("ambiguous"):
        print(f"  ambiguous {c['ambiguous']}  (located, but the quote matches >1 place)")
    bad = [i for i in compiled["report"]["items"]
           if i["status"] != "located" or i.get("occurrences", 0) > 1]
    if bad:
        print("\n  Needs attention:")
        for i in bad:
            tag = i["status"] if i["status"] != "located" else "ambiguous"
            tail = f"  — {i['reason']}" if i.get("reason") else ""
            if tag == "ambiguous":
                tail = (f"  — {i['occurrences']} matches; using p.{i['page']}. "
                        "Add page= (or lengthen the quote) to pin the right one.")
            btag = " [auth]" if i.get("bundle") == "auth" else ""
            print(f"    [{tag:9}]{btag} prop {i['ordinal']} "
                  f"(src={i['src']}, conf={i['confidence']}): “{i['quote']}”{tail}")
    print(f"\n✓ Wrote {out_path}")


def main():
    ap = argparse.ArgumentParser(description="Compile an .lplead against an .lbundle.")
    ap.add_argument("pleading", help="authoring .lplead file")
    ap.add_argument("lbundle", help="case.lbundle directory")
    ap.add_argument("--out", default=None, help="output pleading.json path")
    ap.add_argument("--auth", default=None,
                    help="authorities .lbundle directory (grounds bundle=auth anchors)")
    args = ap.parse_args()
    compile_pleading(args.pleading, args.lbundle, args.out, auth_lbundle_path=args.auth)


if __name__ == "__main__":
    main()
