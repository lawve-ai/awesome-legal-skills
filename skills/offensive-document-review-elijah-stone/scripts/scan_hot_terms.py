#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["pyyaml"]
# ///
"""
scan_hot_terms.py — Pass 2. Score documents against the signal bank and emit a ranked
review queue.

Reads:
  work/documents.csv            (from intake_production.py)
  work/text/<PROD>/*.txt        extracted text, keyed by Bates
  assets/hot-terms.yaml         universal signal bank
  case-terms.yaml               (optional, same shape) — ALWAYS worth more than the universal bank

Writes:
  work/queue.csv                ranked queue, one row per scored document, with hit snippets
  work/queue-report.md          the top of the queue, readable

Scoring (see references/hot-doc-signals.md):
  score = Σ(tier_weight × min(hits, cap)) × author_mult × window_mult × channel_mult
          + cooccurrence_bonus + typographic_bonus
          − boilerplate suppression − ubiquity penalty

THE SCORE ORDERS THE QUEUE. IT NEVER DECIDES. A score of 2 on a document a human recognizes
as the whole case beats a score of 90 on a newsletter.

Examples:
  python3 scan_hot_terms.py --workdir . --terms ../assets/hot-terms.yaml
  python3 scan_hot_terms.py --workdir . --case-terms case-terms.yaml \\
      --decisionmakers "W. Smithers,L. Leonard" --window 2024-03-11:2024-03-18 --top 150
"""

import argparse
import csv
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime

try:
    import yaml
except ImportError:
    print("PyYAML required: pip install pyyaml", file=sys.stderr)
    sys.exit(1)

DATE_FORMATS = ["%m/%d/%Y %H:%M:%S", "%m/%d/%Y %H:%M", "%m/%d/%Y", "%Y-%m-%d %H:%M:%S",
                "%Y-%m-%d %H:%M", "%Y-%m-%d", "%Y%m%d", "%m-%d-%Y", "%d-%b-%Y", "%m/%d/%y"]

INFORMAL_HINTS = ["sms", "text", "chat", "slack", "teams", "imessage", "whatsapp", "note",
                  "handwritten", "signal"]


def parse_date(s):
    if not s or not str(s).strip():
        return None
    s = str(s).strip()
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            continue
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", s)
    if m:
        try:
            return datetime(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            pass
    return None


def term_to_regex(t):
    """Whole-word, '*' = suffix wildcard."""
    t = t.strip()
    if not t:
        return None
    if t.endswith("*"):
        body = re.escape(t[:-1]) + r"\w*"
    else:
        body = re.escape(t)
    body = body.replace(r"\ ", r"\s+")
    return re.compile(r"(?<!\w)" + body + r"(?!\w)", re.I)


def collect_patterns(node, tier, out):
    """Walk a tier's dict and compile every term/phrase/regex list it contains.

    Skips `typographic` — ALL-CAPS detection must be case-SENSITIVE, and everything here
    compiles with re.I. It's handled separately below (typo_rx). Compiling `[A-Z]{4,}` with
    re.I makes it match every document in the corpus, which is worse than useless: it drags
    the ubiquity penalty down onto real signals.
    """
    if isinstance(node, dict):
        for k, v in node.items():
            if k in ("description", "note", "approach", "typographic"):
                continue
            if k == "regex" and isinstance(v, list):
                for r in v:
                    try:
                        out.append((tier, str(r), re.compile(str(r), re.I)))
                    except re.error as e:
                        print(f"  bad regex in {tier}: {r} ({e})", file=sys.stderr)
            elif isinstance(v, list):
                for item in v:
                    if not isinstance(item, str):
                        continue
                    if k in ("profanity_masked",):
                        try:
                            out.append((tier, item, re.compile(item, re.I)))
                        except re.error:
                            pass
                    else:
                        rx = term_to_regex(item)
                        if rx:
                            out.append((tier, item, rx))
            elif isinstance(v, dict):
                collect_patterns(v, tier, out)
    return out


def load_bank(path):
    with open(path, "r", encoding="utf-8") as f:
        bank = yaml.safe_load(f)
    pats = []
    for tier, node in (bank.get("tiers") or {}).items():
        collect_patterns(node, tier, pats)
    # Two kinds of boilerplate, two very different suppression widths.
    #   WIDE  — disclaimer/footer PHRASES. Everything after them is boilerplate. Suppress forward.
    #   LINE  — structural header lines ("From:", "Subject:", "-----Original Message-----").
    #           Suppress ONLY the matched line. Suppressing forward from an email header
    #           swallows the entire body of the email, which silently zeroes out every hit in
    #           every email in the production. (This was a real bug, caught by the PDF test:
    #           the hottest document in the corpus scored 54 instead of 255 because span
    #           (0,424) covered all of it.)
    boiler_wide, boiler_line = [], []
    bz = bank.get("boilerplate_zones") or {}
    for m in bz.get("markers", []) or []:
        boiler_wide.append(re.compile(re.escape(m).replace(r"\ ", r"\s+"), re.I))
    for r in bz.get("regex", []) or []:
        try:
            boiler_line.append(re.compile(r, re.I | re.M))
        except re.error:
            pass
    boiler = (boiler_wide, boiler_line)
    junk = bank.get("junk_doc_patterns") or {}
    adverse = []
    ai = bank.get("adverse_indicators") or {}
    for group, items in ai.items():
        if not isinstance(items, list):
            continue
        for it in items:
            rx = term_to_regex(it)
            if rx:
                adverse.append((group, it, rx))
    return bank, pats, boiler, junk, adverse


def boiler_spans(text, boiler):
    """Character spans to discount.

    boiler is (wide, line):
      wide — disclaimer phrases; suppress from the marker forward (footers run to the end).
      line — structural header lines; suppress ONLY the matched line. Never suppress forward
             from an email header: the body follows it.
    """
    wide, line = boiler
    spans = []
    for rx in wide:
        for m in rx.finditer(text):
            spans.append((m.start(), min(len(text), m.start() + 900)))
    for rx in line:
        for m in rx.finditer(text):
            ls = text.rfind("\n", 0, m.start()) + 1
            le = text.find("\n", m.end())
            spans.append((ls, len(text) if le == -1 else le))
    spans.sort()
    merged = []
    for s, e in spans:
        if merged and s <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], e))
        else:
            merged.append((s, e))
    return merged


def in_spans(pos, spans):
    for s, e in spans:
        if s <= pos < e:
            return True
        if pos < s:
            return False
    return False


def snippet(text, pos, width=110):
    s = max(0, pos - width // 2)
    e = min(len(text), pos + width // 2)
    out = text[s:e].replace("\n", " ").replace("\r", " ")
    return re.sub(r"\s+", " ", out).strip()


def is_junk(row, junk):
    subj = (row.get("subject") or "").lower()
    auth = (row.get("author") or "").lower()
    for s in junk.get("subjects", []) or []:
        if s.lower() in subj:
            return True
    for s in junk.get("senders", []) or []:
        if s.lower() in auth:
            return True
    return False


def main():
    ap = argparse.ArgumentParser(description="Pass 2 — signal sweep and ranked queue.")
    ap.add_argument("--workdir", default=".", help="Dir containing work/")
    ap.add_argument("--terms", default=None, help="hot-terms.yaml (default: ../assets/)")
    ap.add_argument("--case-terms", default=None, help="case-terms.yaml (same shape)")
    ap.add_argument("--decisionmakers", default="", help="Comma-separated names → ×1.5")
    ap.add_argument("--window", action="append", default=[], help="YYYY-MM-DD:YYYY-MM-DD → ×1.5")
    ap.add_argument("--prod-id", default=None, help="Limit to one production")
    ap.add_argument("--top", type=int, default=100, help="Rows in the markdown report")
    ap.add_argument("--min-score", type=float, default=0.0)
    ap.add_argument("--topical-floor", type=float, default=25.0,
                    help="Any doc hitting a case-specific term floors at this score, however "
                         "cold. This is how ADVERSE documents surface — they have no heat.")
    ap.add_argument("--include-junk", action="store_true")
    args = ap.parse_args()

    work = os.path.join(args.workdir, "work")
    doc_csv = os.path.join(work, "documents.csv")
    if not os.path.exists(doc_csv):
        print(f"ERROR: {doc_csv} not found. Run intake_production.py first.", file=sys.stderr)
        sys.exit(2)

    terms_path = args.terms or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "assets", "hot-terms.yaml")
    bank, pats, boiler, junk, adverse = load_bank(terms_path)
    print(f"  signal bank: {len(pats)} patterns from {os.path.basename(terms_path)}",
          file=sys.stderr)
    print(f"  adverse:     {len(adverse)} indicators (topic-driven, unranked)", file=sys.stderr)

    case_pats = []
    if args.case_terms and os.path.exists(args.case_terms):
        _, case_pats, _, _, _ = load_bank(args.case_terms)
        print(f"  case bank:   {len(case_pats)} patterns (weighted above universal)",
              file=sys.stderr)

    sc = bank.get("scoring", {})
    tw = sc.get("tier_weights", {})
    mult = sc.get("multipliers", {})
    cap = int(sc.get("hits_cap_per_tier", 4))
    co = sc.get("cooccurrence", {})
    co_window = int(co.get("window_chars", 400))
    co_bonus = float(co.get("bonus", 12))
    co_pairs = [tuple(p) for p in (co.get("pairs") or [])]
    typo_bonus = float(sc.get("typographic_bonus", 4))
    ub = sc.get("ubiquity_penalty", {})
    ub_thresh = float(ub.get("corpus_pct_threshold", 0.20))
    ub_factor = float(ub.get("factor", 0.25))
    CASE_TERM_WEIGHT = 12  # case-specific beats every universal tier, by design

    dms = [d.strip().lower() for d in args.decisionmakers.split(",") if d.strip()]
    windows = []
    for w in args.window:
        try:
            a, b = w.split(":")
            windows.append((datetime.strptime(a, "%Y-%m-%d"), datetime.strptime(b, "%Y-%m-%d")))
        except ValueError:
            print(f"  bad --window {w}, expected YYYY-MM-DD:YYYY-MM-DD", file=sys.stderr)

    with open(doc_csv, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if args.prod_id:
        rows = [r for r in rows if r.get("prod_id") == args.prod_id]
    print(f"  documents:   {len(rows)}", file=sys.stderr)

    # pass 1 — term document-frequency, for the ubiquity penalty
    texts = {}
    for r in rows:
        bates = r.get("beg_bates", "")
        pid = r.get("prod_id", "")
        tp = os.path.join(work, "text", pid, re.sub(r"[^A-Za-z0-9_.-]", "_", bates) + ".txt")
        body = ""
        if os.path.exists(tp):
            try:
                with open(tp, "r", encoding="utf-8", errors="replace") as tf:
                    body = tf.read()
            except OSError:
                pass
        meta = " ".join(filter(None, [r.get("subject"), r.get("filename"),
                                      r.get("author"), r.get("recipients")]))
        texts[bates] = (meta + "\n" + body) if body else meta

    df = Counter()
    for bates, t in texts.items():
        seen = set()
        for tier, label, rx in pats:
            if label in seen:
                continue
            if rx.search(t):
                df[label] += 1
                seen.add(label)
    n_docs = max(len(rows), 1)
    ubiquitous = {lbl for lbl, c in df.items() if c / n_docs > ub_thresh}
    if ubiquitous:
        print(f"  ubiquity:    {len(ubiquitous)} terms in >{ub_thresh:.0%} of the corpus "
              f"→ ×{ub_factor} (this case's wallpaper, not a tell)", file=sys.stderr)
        for lbl in list(ubiquitous)[:8]:
            print(f"               · {lbl} ({df[lbl]}/{n_docs})", file=sys.stderr)

    typo_rx = [re.compile(r"[!]{2,}"), re.compile(r"[?]{2,}"),
               re.compile(r"\b[A-Z]{4,}(\s+[A-Z]{2,}){2,}\b")]

    results = []
    for r in rows:
        bates = r.get("beg_bates", "")
        text = texts.get(bates, "")
        if not text.strip():
            continue
        junky = is_junk(r, junk)   # deferred — an adverse hit overrides the cull

        spans = boiler_spans(text, boiler)
        tier_hits = defaultdict(int)
        tier_pos = defaultdict(list)
        snippets, sig_labels = [], []

        for tier, label, rx in pats:
            for m in rx.finditer(text):
                if in_spans(m.start(), spans):
                    continue
                tier_hits[tier] += 1
                tier_pos[tier].append(m.start())
                if len(snippets) < 6:
                    snippets.append(f"[{tier[:1]}] …{snippet(text, m.start())}…")
                if label not in sig_labels:
                    sig_labels.append(f"{tier[:1]}:{label}")
                break  # one hit per pattern per doc; volume is handled by the cap

        case_hits = 0
        for tier, label, rx in case_pats:
            m = rx.search(text)
            if m and not in_spans(m.start(), spans):
                case_hits += 1
                tier_pos["CASE"].append(m.start())
                if len(snippets) < 8:
                    snippets.append(f"[CASE] …{snippet(text, m.start())}…")
                if f"CASE:{label}" not in sig_labels:
                    sig_labels.append(f"CASE:{label}")

        base = 0.0
        for tier, hits in tier_hits.items():
            w = float(tw.get(tier, 3))
            eff = min(hits, cap)
            penal = 1.0
            base += w * eff * penal
        base += CASE_TERM_WEIGHT * min(case_hits, cap)

        for lbl in sig_labels:
            _, _, term = lbl.partition(":")
            if term in ubiquitous:
                base *= (1 - (1 - ub_factor) * 0.15)

        m_author = 1.0
        auth = (r.get("author") or "").lower()
        if dms and any(d in auth for d in dms):
            m_author = float(mult.get("author_decisionmaker", 1.5))
        m_window = 1.0
        dt = parse_date(r.get("date_sent")) or parse_date(r.get("date_created"))
        if windows and dt and any(a <= dt <= b for a, b in windows):
            m_window = float(mult.get("in_key_window", 1.5))
        m_channel = 1.0
        blob = " ".join(filter(None, [r.get("doc_type"), r.get("file_ext"), r.get("filename")])).lower()
        if any(h in blob for h in INFORMAL_HINTS):
            m_channel = float(mult.get("informal_channel", 1.3))
        subj = (r.get("subject") or "").lower()
        if subj.startswith(("fw:", "fwd:")) and not tier_hits.get("A_consciousness_of_guilt"):
            m_channel *= float(mult.get("forwarded_only", 0.5))

        score = base * m_author * m_window * m_channel

        # --- Adverse detection. Runs on EVERY document, independent of heat.
        adv_hits, adv_groups = [], set()
        for group, label, rx in adverse:
            m = rx.search(text)
            if m and not in_spans(m.start(), spans):
                adv_groups.add(group)
                if len(adv_hits) < 6:
                    adv_hits.append(f"[{group}] …{snippet(text, m.start())}…")

        if junky and not adv_groups and not args.include_junk:
            continue

        # --- Topical floor.
        # The signal bank finds CANDOR. Adverse documents are usually sober and factual — a
        # witness statement supporting comparative fault contains no heat at all and sinks to
        # the bottom of a heat-ranked queue. That is exactly the document you cannot afford
        # to miss. So: any document that touches the case's own vocabulary enters the queue
        # regardless of temperature, flagged TOPICAL, for the separate adverse read.
        topical = False
        if case_hits and score < args.topical_floor:
            score = float(args.topical_floor)
            topical = True

        co_hit = []
        for t1, t2 in co_pairs:
            for p1 in tier_pos.get(t1, []):
                if any(abs(p1 - p2) <= co_window for p2 in tier_pos.get(t2, [])):
                    score += co_bonus
                    co_hit.append(f"{t1[:1]}×{t2[:1]}")
                    break

        typo = 0
        for rx in typo_rx:
            body_only = text
            for m in rx.finditer(body_only):
                if not in_spans(m.start(), spans):
                    typo += 1
                    break
        if typo:
            score += typo_bonus * typo

        if score < args.min_score and not adv_groups:
            continue

        results.append({
            "score": round(score, 1),
            "prod_id": r.get("prod_id", ""),
            "beg_bates": bates,
            "end_bates": r.get("end_bates", ""),
            "date": (dt.strftime("%Y-%m-%d") if dt else ""),
            "author": r.get("author", ""),
            "recipients": (r.get("recipients", "") or "")[:60],
            "subject": (r.get("subject", "") or "")[:80],
            "custodian": r.get("custodian", ""),
            "tiers_hit": "|".join(sorted(tier_hits)),
            "case_hits": case_hits,
            "topical_only": "yes" if topical else "",
            "adverse_groups": "|".join(sorted(adv_groups)),
            "adverse_snippets": " || ".join(adv_hits),
            "cooccurrence": "|".join(co_hit),
            "typographic": typo,
            "mult": f"a{m_author}×w{m_window}×c{round(m_channel,2)}",
            "ocr_derived": r.get("ocr_derived", ""),
            "boundary_confidence": r.get("boundary_confidence", ""),
            "signals": ";".join(sig_labels[:12]),
            "snippets": " || ".join(snippets),
            "junk_flag": "yes" if junky else "",
        })

    results.sort(key=lambda x: -x["score"])

    qcsv = os.path.join(work, "queue.csv")
    if results:
        with open(qcsv, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(results[0].keys()))
            w.writeheader()
            w.writerows(results)

    adverse_rows = [r for r in results if r["adverse_groups"]]
    adverse_rows.sort(key=lambda r: (r["date"] or "9999", r["beg_bates"]))
    acsv = os.path.join(work, "adverse-queue.csv")
    if adverse_rows:
        with open(acsv, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(adverse_rows[0].keys()))
            w.writeheader()
            w.writerows(adverse_rows)

        AL = []
        B = AL.append
        B("# Adverse Sweep — Cold-but-Relevant Queue")
        B("")
        B("```")
        B("ATTORNEY WORK PRODUCT — PRIVILEGED AND CONFIDENTIAL")
        B("AI-ASSISTED. Leads, not findings.")
        B(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        B("```")
        B("")
        B("**This queue is deliberately unranked.** The heat score cannot order it and does not")
        B("try. Documents that hurt us are sober and factual — a witness statement that guts")
        B("causation reads exactly like an invoice. It has no temperature to measure.")
        B("")
        B("**Read every row against the affirmative defenses pled in the answer, one defense at**")
        B("**a time.** Ask of each: *which defense does this feed, and how bad is it?* Sorted by")
        B("date so it reads as a narrative — which is how the other side will use it.")
        B("")
        B(f"**{len(adverse_rows)} documents** hit an adverse indicator.")
        B("")
        gc = Counter()
        for r in adverse_rows:
            for g in r["adverse_groups"].split("|"):
                gc[g] += 1
        B("**By category:** " + " · ".join(f"{k} ({v})" for k, v in gc.most_common()))
        B("")
        B("| Date | Bates | Author | Subject | Adverse category | Heat |")
        B("|---|---|---|---|---|---:|")
        for r in adverse_rows:
            B(f"| {r['date'] or '—'} | {r['beg_bates']} | {(r['author'] or '')[:20]} | "
              f"{(r['subject'] or '')[:38]} | {r['adverse_groups']} | {r['score']} |")
        B("")
        B("*A low heat score in the right-hand column is not reassurance. It is the point.*")
        B("")
        B("## Snippets")
        B("")
        for r in adverse_rows[:30]:
            B(f"### {r['beg_bates']} · {r['date'] or '—'} · {r['author'] or '—'}")
            B(f"*{r['subject'] or '(no subject)'}* — **{r['adverse_groups']}**")
            B("")
            for sn in (r["adverse_snippets"] or "").split(" || "):
                if sn.strip():
                    B(f"- {sn}")
            B("")
        arep = os.path.join(work, "adverse-report.md")
        with open(arep, "w", encoding="utf-8") as f:
            f.write("\n".join(AL))

    rep = os.path.join(work, "queue-report.md")
    L = []
    A = L.append
    A("# Signal Sweep — Ranked Review Queue")
    A("")
    A("```")
    A("ATTORNEY WORK PRODUCT — PRIVILEGED AND CONFIDENTIAL")
    A("AI-ASSISTED. Every hit is a LEAD, not a finding. The score orders the queue; it never decides.")
    A(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    A("```")
    A("")
    A(f"**Scored:** {len(results):,} of {len(rows):,} documents  ·  "
      f"**Patterns:** {len(pats)} universal + {len(case_pats)} case-specific")
    if windows:
        A(f"**Key windows:** " + ", ".join(f"{a.date()}–{b.date()}" for a, b in windows))
    if dms:
        A(f"**Decisionmakers (×1.5):** {', '.join(dms)}")
    A("")
    if results:
        buckets = Counter()
        for r in results:
            s = r["score"]
            buckets["≥60 (review first)" if s >= 60 else
                    "30–59 (review)" if s >= 30 else
                    "15–29 (skim)" if s >= 15 else "<15 (tail)"] += 1
        A("**Distribution:** " + " · ".join(f"{k}: {v}" for k, v in buckets.items()))
        A("")
        A("*Cut the queue where the yield dies, not at a round number. If the top 40 produce "
          "6 hot docs and the next 40 produce 0, the tail is telling you something.*")
        A("")
        n_top = sum(1 for r in results if r["topical_only"])
        if n_top:
            A(f"> **{n_top} documents are flagged `TOPICAL—cold`.** They hit the case vocabulary "
              "but carry no heat, so the score cannot rank them. **This is where adverse documents "
              "live** — a witness statement that guts causation reads as calmly as an invoice. "
              "Read every one of these against the defenses, not against the term bank.")
            A("")
    A(f"## Top {min(args.top, len(results))}")
    A("")
    A("| # | Score | Bates | Date | Author | Subject | Signals | Flags |")
    A("|---|---:|---|---|---|---|---|---|")
    for i, r in enumerate(results[:args.top], 1):
        flags = []
        if r["cooccurrence"]:
            flags.append("⚡" + r["cooccurrence"])
        if r["case_hits"]:
            flags.append(f"CASE×{r['case_hits']}")
        if r["topical_only"]:
            flags.append("TOPICAL—cold")
        if r["typographic"]:
            flags.append("CAPS/!!")
        if r["ocr_derived"] == "true":
            flags.append("OCR—verify")
        if r["boundary_confidence"] in ("inferred", "page1_marker"):
            flags.append("bdry?")
        A(f"| {i} | {r['score']} | {r['beg_bates']} | {r['date']} | "
          f"{(r['author'] or '')[:22]} | {(r['subject'] or '')[:42]} | "
          f"{r['tiers_hit'][:40]} | {' '.join(flags)} |")
    A("")
    A("## Snippets — top 25")
    A("")
    for r in results[:25]:
        A(f"### {r['beg_bates']} · score {r['score']} · {r['date']} · {r['author'] or '—'}")
        A(f"*{r['subject'] or '(no subject)'}*")
        A("")
        for s in r["snippets"].split(" || "):
            if s.strip():
                A(f"- {s}")
        A("")
        A(f"`{r['signals']}`")
        A("")
    with open(rep, "w", encoding="utf-8") as f:
        f.write("\n".join(L))

    print()
    print("=" * 68)
    print("SIGNAL SWEEP COMPLETE")
    print("=" * 68)
    print(f"  scored              {len(results):,} / {len(rows):,} documents")
    if results:
        print(f"  score range         {results[-1]['score']} – {results[0]['score']}")
        print(f"  ≥60                 {sum(1 for r in results if r['score'] >= 60)}")
        print(f"  30–59               {sum(1 for r in results if 30 <= r['score'] < 60)}")
        print(f"  co-occurrence hits  {sum(1 for r in results if r['cooccurrence'])}")
        print(f"  TOPICAL—cold        {sum(1 for r in results if r['topical_only'])}"
              "   <- read these against the DEFENSES; heat cannot rank them")
    print()
    print()
    print(f"  ADVERSE queue       {len(adverse_rows)} documents hit an adverse indicator")
    print("                      (unranked by design — read against the DEFENSES, not the bank)")
    print()
    print(f"  queue.csv           {qcsv}")
    print(f"  queue-report.md     {rep}")
    if adverse_rows:
        print(f"  adverse-queue.csv   {os.path.join(work, 'adverse-queue.csv')}")
        print(f"  adverse-report.md   {os.path.join(work, 'adverse-report.md')}")
    print()
    print("  Next: read the top of the queue (Pass 3). Then expand around every hit (Pass 4).")
    print("  Sample 25 random hits per rule and log the precision before you trust a rule.")


if __name__ == "__main__":
    main()
