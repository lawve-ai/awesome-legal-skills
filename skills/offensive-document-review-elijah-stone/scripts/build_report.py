#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["openpyxl"]
# ///
"""
build_report.py — regenerate the human-readable artifacts from the JSON record.

Reads:   master-index.json, hot-docs/hot-docs.json (optional), work/queue.csv (optional)
Writes:  MASTER-INDEX.md          the session-start briefing — open deadlines first
         hot-docs/HOT-DOC-LOG.md  (−) first, then heat-descending
         review-workbook.xlsx     productions / hot docs / deficiencies / issues / queue

Run at the end of every session, then hand the files back to the user to save. If they
aren't saved back to the matter folder or the Project, the next session starts from zero.

  python3 build_report.py --dir .
"""

import argparse
import csv
import json
import os
from datetime import datetime, date

HEAT = {3: "🔥🔥🔥 CRITICAL", 2: "🔥🔥 HOT", 1: "🔥 WARM", 0: "❄️ COLD"}
DIRN = {"+": "(+) helps us", "-": "(−) HURTS US", "±": "(±) both ways"}
HDR = [
    "ATTORNEY WORK PRODUCT — PRIVILEGED AND CONFIDENTIAL",
    "Prepared at the direction of counsel in anticipation of litigation.",
    "AI-ASSISTED. Findings are leads requiring attorney verification against the source documents.",
]


def load(p, default=None):
    if os.path.exists(p):
        with open(p, "r", encoding="utf-8") as f:
            return json.load(f)
    return default


def days_until(s):
    try:
        d = datetime.strptime(s, "%Y-%m-%d").date()
        return (d - date.today()).days
    except (ValueError, TypeError):
        return None


def header(lines, matter):
    lines.append("```")
    lines += HDR
    cap = matter.get("caption") or matter.get("slug", "")
    lines.append(f"Matter: {cap}  ·  Cause No. {matter.get('cause_no') or '—'}"
                 f"  ·  {matter.get('court') or '—'}")
    lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    lines.append("```")
    lines.append("")


def build_master(idx, hot, outpath):
    m = idx.get("matter", {})
    L = []
    A = L.append
    A(f"# Master Production Index — {m.get('caption') or m.get('slug','')}")
    A("")
    header(L, m)

    # deadlines first — this is what the next session must see before anything else
    clocks = []
    for label, key in (("Amend pleadings", "amend_deadline"),
                       ("Discovery cutoff", "discovery_cutoff"),
                       ("Expert designation", "expert_deadline")):
        v = m.get(key)
        if v:
            clocks.append((label, v, days_until(v)))
    lim = m.get("limitations") or {}
    if lim.get("expires"):
        clocks.append(("Limitations", lim["expires"], days_until(lim["expires"])))
    if clocks:
        A("## ⏱ Clocks")
        A("")
        A("| | Date | Days |")
        A("|---|---|---:|")
        for label, v, d in clocks:
            flag = ""
            if d is not None:
                flag = " 🚨 **RUN**" if d < 0 else (" ⚠️" if d < 45 else "")
            A(f"| {label} | {v} | {d if d is not None else '—'}{flag} |")
        A("")

    open_iss = [i for i in idx.get("issues", []) if i.get("status") == "OPEN"]
    if open_iss:
        A("## 🔺 Open issues — attorney decision required")
        A("")
        A("| ID | Type | Summary | Deadline |")
        A("|---|---|---|---|")
        for i in open_iss:
            d = days_until(i.get("deadline", ""))
            dl = f"{i.get('deadline','—')}" + (f" ({d}d)" if d is not None else "")
            if d is not None and d < 0:
                dl += " 🚨"
            A(f"| {i['id']} | {i.get('type','')} | {i.get('summary','')} | {dl} |")
        A("")

    c = idx.get("counters", {})
    A("## Where we are")
    A("")
    A("| | |")
    A("|---|---:|")
    for k, label in (("productions", "Productions received"),
                     ("docs_indexed", "Documents indexed"),
                     ("hot_docs", "Hot documents"),
                     ("open_deficiencies", "Open deficiencies"),
                     ("open_issues", "Open issues")):
        if k in c:
            A(f"| {label} | {c[k]:,} |")
    A("")

    fn = idx.get("funnel", [])
    if fn:
        A("### Funnel — and what was never looked at")
        A("")
        A("| Production | Indexed | After cull | Queued | Reviewed | Hot | **Unreviewed** |")
        A("|---|---:|---:|---:|---:|---:|---:|")
        ti = tr = th = 0
        for f in fn:
            ind = f.get("indexed") or 0
            rev = f.get("reviewed") or 0
            ti += ind
            tr += rev
            th += f.get("hot") or 0
            A(f"| {f['prod_id']} | {ind:,} | {f.get('after_cull') or '—'} | "
              f"{f.get('queued') or '—'} | {rev:,} | {f.get('hot') or 0} | **{ind-rev:,}** |")
        A(f"| **Total** | **{ti:,}** | | | **{tr:,}** | **{th}** | **{ti-tr:,}** |")
        A("")
        A(f"> Residual risk lives in the **{ti-tr:,} unreviewed documents**. Say so in any "
          "memo — a bare hot-doc count hides it.")
        A("")

    prods = idx.get("productions", [])
    if prods:
        A("## Productions")
        A("")
        A("| ID | Party | Vol | Received | Bates | Docs | Format | Status | Audit flags |")
        A("|---|---|---|---|---|---:|---|---|---|")
        for p in prods:
            a = p.get("audit", {})
            flags = []
            g = len([x for x in a.get("bates_gaps", []) if not x.get("overlap")])
            if g:
                flags.append(f"{g} gap(s)")
            if a.get("family_breaks"):
                flags.append(f"{len(a['family_breaks'])} family break(s)")
            if a.get("custodian_cliffs"):
                flags.append(f"{len(a['custodian_cliffs'])} cliff(s)")
            if (a.get("date_anomalies") or {}).get("M1_created_clustered"):
                flags.append("metadata⚠")
            if p.get("ocr_derived"):
                flags.append("OCR")
            A(f"| {p['prod_id']} | {p.get('producing_party','')} | {p.get('volume','')} | "
              f"{p.get('received_date','')} | {p.get('bates_start','')}–{p.get('bates_end','')} | "
              f"{p.get('doc_count',0):,} | {p.get('format','')} | {p.get('status','')} | "
              f"{', '.join(flags) or '—'} |")
        A("")

    th = idx.get("theory", {})
    if th.get("claims") or th.get("defenses"):
        A("## Element map")
        A("")
        sym = {"supported": "✅ supported", "refuted": "✅ refuted", "partial": "🟡 partial",
               "gap": "⛔ **GAP**", "open": "🔴 open — theirs", "contested": "🟠 contested"}
        if th.get("claims"):
            A("### Claims")
            A("")
            A("| Claim | Element | Status | Evidence |")
            A("|---|---|---|---|")
            for cl in th["claims"]:
                for i, el in enumerate(cl.get("elements", [])):
                    A(f"| {cl['claim'] if i == 0 else ''} | {el.get('text','')} | "
                      f"{sym.get(el.get('status',''), el.get('status',''))} | "
                      f"{', '.join(el.get('docs') or []) or '—'} |")
            A("")
        if th.get("defenses"):
            A("### Defenses")
            A("")
            A("| Defense | Status | Evidence | Note |")
            A("|---|---|---|---|")
            for d in th["defenses"]:
                A(f"| {d.get('defense','')} | {sym.get(d.get('status',''), d.get('status',''))} | "
                  f"{', '.join(d.get('docs') or []) or '—'} | {d.get('note','')} |")
            A("")
        A("> **The gaps are the assignment.** An element map whose value is only in the ✅ "
          "column isn't doing its job.")
        A("")

    hd = (hot or {}).get("hot_docs", [])
    if hd:
        adverse = [h for h in hd if h.get("direction") == "-"]
        if adverse:
            A("## ⚠ Adverse documents — read first")
            A("")
            A("| ID | Heat | Bates | Date | Why |")
            A("|---|---|---|---|---|")
            for h in sorted(adverse, key=lambda x: -x.get("heat", 0)):
                A(f"| {h['id']} | {HEAT.get(h.get('heat',0),'')} | {h.get('beg_bates','')} | "
                  f"{(h.get('date') or '')[:10]} | {(h.get('why_hot') or '')[:90]} |")
            A("")
        A("## Hot documents")
        A("")
        A("| ID | Heat | Dir | Bates | Date | Author | Maps to | Verified |")
        A("|---|---|---|---|---|---|---|---|")
        for h in sorted(hd, key=lambda x: (-x.get("heat", 0), x.get("id", ""))):
            A(f"| {h['id']} | {HEAT.get(h.get('heat',0),'')} | {h.get('direction','')} | "
              f"{h.get('beg_bates','')} | {(h.get('date') or '')[:10]} | "
              f"{h.get('author','')} | {', '.join(h.get('maps_to') or [])} | "
              f"{'✅' if h.get('attorney_verified') else '⬜ **pending**'} |")
        A("")
        unver = sum(1 for h in hd if not h.get("attorney_verified"))
        if unver:
            A(f"> **{unver} of {len(hd)} hot documents are not attorney-verified.** Every quote "
              "requires confirmation against the source before use in any filing or deposition.")
            A("")

    defs_ = [d for d in idx.get("deficiencies", []) if d.get("status") == "open"]
    if defs_:
        A("## Open deficiencies")
        A("")
        A("| ID | Production | Category | Description | Raised | Hook |")
        A("|---|---|---|---|---|---|")
        for d in defs_:
            A(f"| {d['id']} | {d.get('prod_id','')} | {d.get('category','')} | "
              f"{(d.get('description','') or '')[:80]} | {d.get('raised_date') or '**not yet**'} | "
              f"{d.get('hook','')} |")
        A("")
        unraised = sum(1 for d in defs_ if not d.get("raised_date"))
        if unraised:
            A(f"> **{unraised} deficiencies have not been raised with opposing counsel.** "
              "A completeness assessment on day 1 is a meet-and-confer on day 3 and a motion "
              "on day 30. Sitting on it invites a waiver argument.")
            A("")

    cust = idx.get("custodians", [])
    if cust:
        A("## Custodians")
        A("")
        A("| Name | Role | DM | Docs | Productions | Gaps |")
        A("|---|---|---|---:|---|---|")
        for c in sorted(cust, key=lambda x: -x.get("doc_count", 0)):
            gaps = "; ".join(f"{g.get('start','')}–{g.get('end','')}"
                             for g in c.get("coverage_gaps", []))
            A(f"| {c['name']} | {c.get('role','')} | {'★' if c.get('decisionmaker') else ''} | "
              f"{c.get('doc_count',0):,} | {', '.join(c.get('productions') or [])} | "
              f"{gaps or '—'} |")
        A("")

    rl = idx.get("review_log", [])
    if rl:
        A("## Review log")
        A("")
        A("| Date | Reviewer | Pass | Scope | Not reviewed |")
        A("|---|---|---|---|---|")
        for r in rl:
            A(f"| {r.get('date','')} | {r.get('reviewer','')} | {r.get('pass','')} | "
              f"{r.get('scope','')} | {r.get('not_reviewed','')} |")
        A("")

    A("---")
    A(f"*Index last updated: {idx.get('last_updated') or '—'}*")
    A("")
    A("**Save these files back to the matter folder — or upload `master-index.json` to the "
      "Claude Project — or the next session starts from zero.**")
    with open(outpath, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    return outpath


def build_hot_log(idx, hot, outpath):
    hd = (hot or {}).get("hot_docs", [])
    if not hd:
        return None
    m = idx.get("matter", {})
    L = []
    A = L.append
    A("# Hot Document Log")
    A("")
    header(L, m)
    order = {"-": 0, "±": 1, "+": 2}
    hd = sorted(hd, key=lambda h: (order.get(h.get("direction", "+"), 3), -h.get("heat", 0)))
    cur = None
    for h in hd:
        d = h.get("direction", "+")
        if d != cur:
            cur = d
            A(f"## {DIRN.get(d, d)}")
            A("")
            if d == "-":
                A("*Bad news has the shorter fuse. These are first for a reason.*")
                A("")
        A(f"### {h['id']} · {HEAT.get(h.get('heat',0),'')} · {DIRN.get(d,d)} · "
          f"{h.get('beg_bates','')}" + (f"–{h.get('end_bates')}" if h.get("end_bates") and
                                        h.get("end_bates") != h.get("beg_bates") else ""))
        A("")
        A(f"**Date:** {h.get('date','—')}  ")
        A(f"**Author → Recipients:** {h.get('author','—')}"
          + (f" ({h['author_role']})" if h.get("author_role") else "")
          + f" → {', '.join(h.get('recipients') or []) or '—'}"
          + (f"; cc: {', '.join(h.get('cc'))}" if h.get("cc") else "") + "  ")
        A(f"**Type / Source:** {h.get('doc_type','—')} · Custodian: {h.get('custodian','—')} "
          f"· {h.get('prod_id','—')}  ")
        A("")
        if h.get("quote"):
            A(f"> {h['quote']}")
            A("")
            if not h.get("quote_verified"):
                A("*⬜ Quote not verified against the native/image.*")
                A("")
        else:
            A("*No reliable quote extracted — verify against the source image.*")
            A("")
        A(f"**Why it's hot:** {h.get('why_hot','')}")
        A("")
        maps = ", ".join(h.get("maps_to") or [])
        if not maps:
            maps = ("⚠ **UNMAPPED** — this belongs in the Unmapped Interest bucket "
                    "(issue-spotting Engine 1), not in the hot-doc log")
        A(f"**Maps to:** {maps}")
        A("")
        if h.get("cuts_against"):
            A(f"**Cuts against us:** {h['cuts_against']}")
            A("")
        if h.get("admissibility"):
            A(f"**Admissibility route:** {h['admissibility']}")
            A("")
        if h.get("use"):
            A(f"**Use:** {', '.join(h['use'])}")
            A("")
        if h.get("follow_up"):
            A("**Follow-up:**")
            for x in h["follow_up"]:
                A(f"- [ ] {x}")
            A("")
        A(f"<sub>signals: `{', '.join(h.get('signals') or [])}` · score {h.get('score','—')} "
          f"· reviewed {h.get('reviewed_date','—')} by {h.get('reviewed_by','—')} · "
          f"attorney-verified: {'yes' if h.get('attorney_verified') else '**NO**'}</sub>")
        A("")
        A("---")
        A("")
    with open(outpath, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    return outpath


def build_xlsx(idx, hot, workdir, outpath):
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Font, PatternFill, Alignment
        from openpyxl.utils import get_column_letter
    except ImportError:
        return None
    wb = Workbook()
    hf = Font(bold=True, color="FFFFFF")
    hfill = PatternFill("solid", fgColor="1F3864")

    def sheet(title, headers, rows, widths=None):
        ws = wb.create_sheet(title)
        ws.append(headers)
        for c in ws[1]:
            c.font = hf
            c.fill = hfill
            c.alignment = Alignment(vertical="center")
        for r in rows:
            ws.append(r)
        ws.freeze_panes = "A2"
        for i, h in enumerate(headers, 1):
            ws.column_dimensions[get_column_letter(i)].width = (
                widths[i-1] if widths and i <= len(widths) else max(12, min(46, len(str(h)) + 8)))
        if rows:
            ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{len(rows)+1}"
        return ws

    sheet("Productions",
          ["ID", "Party", "Vol", "Received", "Bates start", "Bates end", "Docs", "Pages",
           "Format", "OCR", "Status", "Gaps", "Family breaks", "Cliffs"],
          [[p.get("prod_id"), p.get("producing_party"), p.get("volume"), p.get("received_date"),
            p.get("bates_start"), p.get("bates_end"), p.get("doc_count"), p.get("page_count"),
            p.get("format"), "YES" if p.get("ocr_derived") else "", p.get("status"),
            len([g for g in p.get("audit", {}).get("bates_gaps", []) if not g.get("overlap")]),
            len(p.get("audit", {}).get("family_breaks", [])),
            len(p.get("audit", {}).get("custodian_cliffs", []))]
           for p in idx.get("productions", [])])

    hd = (hot or {}).get("hot_docs", [])
    if hd:
        red = PatternFill("solid", fgColor="FFC7CE")
        ws = sheet("Hot Docs",
                   ["ID", "Heat", "Dir", "Beg Bates", "End Bates", "Date", "Author", "Role",
                    "Quote", "Why hot", "Maps to", "Cuts against", "Admissibility", "Use",
                    "Verified"],
                   [[h.get("id"), h.get("heat"), h.get("direction"), h.get("beg_bates"),
                     h.get("end_bates"), h.get("date"), h.get("author"), h.get("author_role"),
                     h.get("quote"), h.get("why_hot"), ", ".join(h.get("maps_to") or []),
                     h.get("cuts_against"), h.get("admissibility"), ", ".join(h.get("use") or []),
                     "YES" if h.get("attorney_verified") else "NO"]
                    for h in sorted(hd, key=lambda x: (-x.get("heat", 0), x.get("id", "")))],
                   widths=[8, 6, 5, 16, 16, 12, 18, 14, 60, 60, 22, 40, 40, 24, 10])
        for row in ws.iter_rows(min_row=2):
            if row[2].value == "-":
                for c in row:
                    c.fill = red
            row[8].alignment = Alignment(wrap_text=True, vertical="top")
            row[9].alignment = Alignment(wrap_text=True, vertical="top")

    sheet("Deficiencies",
          ["ID", "Production", "Category", "Description", "Raised", "Status", "Hook"],
          [[d.get("id"), d.get("prod_id"), d.get("category"), d.get("description"),
            d.get("raised_date") or "NOT RAISED", d.get("status"), d.get("hook")]
           for d in idx.get("deficiencies", [])],
          widths=[8, 14, 16, 70, 12, 10, 34])

    sheet("Issues",
          ["ID", "Type", "Status", "Deadline", "Summary"],
          [[i.get("id"), i.get("type"), i.get("status"), i.get("deadline"), i.get("summary")]
           for i in idx.get("issues", [])],
          widths=[8, 16, 10, 12, 80])

    sheet("Custodians",
          ["Name", "Role", "Decisionmaker", "Docs", "Productions", "Coverage gaps"],
          [[c.get("name"), c.get("role"), "YES" if c.get("decisionmaker") else "",
            c.get("doc_count"), ", ".join(c.get("productions") or []),
            "; ".join(f"{g.get('start')}–{g.get('end')}" for g in c.get("coverage_gaps", []))]
           for c in sorted(idx.get("custodians", []), key=lambda x: -x.get("doc_count", 0))])

    q = os.path.join(workdir, "work", "queue.csv")
    if os.path.exists(q):
        with open(q, "r", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))[:1000]
        if rows:
            cols = ["score", "beg_bates", "date", "author", "subject", "tiers_hit",
                    "cooccurrence", "signals"]
            sheet("Queue", cols, [[r.get(c, "") for c in cols] for r in rows],
                  widths=[8, 16, 12, 22, 44, 30, 14, 60])

    if "Sheet" in wb.sheetnames:
        del wb["Sheet"]
    wb.save(outpath)
    return outpath


def main():
    ap = argparse.ArgumentParser(description="Regenerate the human-readable index artifacts.")
    ap.add_argument("--dir", default=".", help="Matter review directory")
    args = ap.parse_args()
    d = os.path.abspath(args.dir)

    idx = load(os.path.join(d, "master-index.json"))
    if not idx:
        print("ERROR: master-index.json not found. Run intake_production.py first.")
        raise SystemExit(2)
    hot = load(os.path.join(d, "hot-docs", "hot-docs.json"), {"hot_docs": []})

    # Recompute every counter from the live arrays. Counters written at intake time go stale
    # the moment an issue or hot doc is added by hand, and a rollup that contradicts the
    # section below it is worse than no rollup.
    idx.setdefault("counters", {}).update({
        "productions": len(idx.get("productions", [])),
        "docs_indexed": sum(p.get("doc_count", 0) for p in idx.get("productions", [])),
        "hot_docs": len(hot.get("hot_docs", [])),
        "open_deficiencies": sum(1 for d in idx.get("deficiencies", [])
                                 if d.get("status") == "open"),
        "open_issues": sum(1 for i in idx.get("issues", []) if i.get("status") == "OPEN"),
    })

    os.makedirs(os.path.join(d, "hot-docs"), exist_ok=True)
    outs = [build_master(idx, hot, os.path.join(d, "MASTER-INDEX.md"))]
    h = build_hot_log(idx, hot, os.path.join(d, "hot-docs", "HOT-DOC-LOG.md"))
    if h:
        outs.append(h)
    x = build_xlsx(idx, hot, d, os.path.join(d, "review-workbook.xlsx"))
    if x:
        outs.append(x)

    print("=" * 68)
    print("REPORTS REGENERATED")
    print("=" * 68)
    for o in outs:
        print(f"  {o}")
    print()
    print("  Hand these to the user and tell them to save them back to the matter folder")
    print("  (or upload master-index.json to the Project). Otherwise the work is lost.")


if __name__ == "__main__":
    main()
