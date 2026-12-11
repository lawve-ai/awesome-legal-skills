#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["pyyaml", "pypdf"]
# ///
"""
priv_screen.py — Stage 3 (screen) and Stage 7 (leak check).

Screen mode (default): sweep the collection for privilege and sensitivity leads.
  Matches BOTH participants and body text against:
    * the matter-specific screen (matter-config.yaml: firm people/domains/phones,
      prior counsel, representatives, funders) — the half that matters most
    * the generic bank (assets/priv-terms.yaml): counsel references, privilege
      markers, funding language, sensitive categories, PII regexes
  Emits work/priv-queue.csv and work/sensitive-queue.csv, and fills the three
  screen columns of work/coding.csv (priv_hit, priv_hit_detail,
  sensitive_hit_detail) — never touching review columns.

Leak-check mode (--leak-check DIR): sweep an ASSEMBLED PRODUCTION for firm
  identifiers and privilege markers immediately before it ships. Expected hits:
  zero. Any hit is either a miscode or a documented release (matter-config
  released_hits). Exit code 1 on unexplained hits — wire it into the door
  checklist (qc-and-production.md §5).

Examples:
  python3 priv_screen.py --matter-dir ./example-production \
      --config ./example-production/matter-config.yaml
  python3 priv_screen.py --matter-dir ./example-production \
      --config ./example-production/matter-config.yaml \
      --leak-check ./example-production/productions/VOL001

Every hit is a LEAD for attorney review — in both directions. A hit is not a
withhold; a clean scan is not a clearance.
"""

import argparse
import csv
import json
import os
import re
import sys
from collections import defaultdict
from datetime import datetime

try:
    import yaml
except ImportError:
    print("PyYAML required: pip install pyyaml --break-system-packages",
          file=sys.stderr)
    sys.exit(2)

SNIP = 70


def norm_phone(p):
    digits = re.sub(r"\D", "", str(p or ""))
    return digits[-10:] if len(digits) >= 10 else digits


def phrase_rx(phrase):
    words = [re.escape(w) for w in str(phrase).split()]
    return re.compile(r"\b" + r"\s+".join(words) + r"\b", re.I)


def term_rx(term):
    t = str(term)
    if t.endswith("*"):
        return re.compile(r"\b" + re.escape(t[:-1]) + r"\w*", re.I)
    return re.compile(r"\b" + re.escape(t) + r"\b", re.I)


PHONE_RUN = re.compile(r"(?:\+?\d[\d\-\.\s\(\)]{8,}\d)")


class Screen:
    def __init__(self, cfg, bank):
        ps = (cfg or {}).get("privilege_screen", {})
        firm = ps.get("firm", {})
        self.identifiers = []   # (kind, label, matcher) for names/emails/domains
        self.phones = {}        # last10 -> label

        def add_person(p, group):
            name = (p.get("name") or "").strip()
            if name:
                self.identifiers.append(("name", f"{group}:{name}", phrase_rx(name)))
                last = name.split()[-1]
                if len(last) > 3:
                    self.identifiers.append(("name", f"{group}:{name} (surname)",
                                             term_rx(last)))
            for e in p.get("emails", []) or []:
                if e:
                    self.identifiers.append(("email", f"{group}:{e}",
                                             re.compile(re.escape(e), re.I)))
            for ph in p.get("phones", []) or []:
                n = norm_phone(ph)
                if n:
                    self.phones[n] = f"{group}:{name or ph}"

        for p in firm.get("people", []) or []:
            add_person(p, "firm")
        for d in firm.get("email_domains", []) or []:
            if d:
                self.identifiers.append(("domain", f"firm-domain:{d}",
                                         re.compile(re.escape(d), re.I)))
        for ph in firm.get("phone_numbers", []) or []:
            n = norm_phone(ph)
            if n:
                self.phones[n] = f"firm:{ph}"
        for s in firm.get("system_senders", []) or []:
            if s:
                self.identifiers.append(("system", f"system:{s}",
                                         re.compile(re.escape(s), re.I)))
        fname = (firm.get("name") or "").strip()
        if fname:
            self.identifiers.append(("name", f"firm:{fname}", phrase_rx(fname)))
        for group, key in (("prior-counsel", "prior_counsel"),
                           ("representative", "representatives"),
                           ("funder", "funders")):
            for p in ps.get(key, []) or []:
                add_person(p, group)
                for d in p.get("domains", []) or []:
                    if d:
                        self.identifiers.append(("domain", f"{group}:{d}",
                                                 re.compile(re.escape(d), re.I)))
                fm = (p.get("firm") or "").strip()
                if fm:
                    self.identifiers.append(("name", f"{group}:{fm}", phrase_rx(fm)))

        # generic bank
        self.priv_tiers = []    # (tier, weight, [regexes])
        for tier, spec in (bank.get("privilege") or {}).items():
            rxs = [term_rx(t) for t in spec.get("terms", []) or []]
            rxs += [phrase_rx(p) for p in spec.get("phrases", []) or []]
            rxs += [re.compile(r, re.I) for r in spec.get("regex", []) or []]
            self.priv_tiers.append((tier, spec.get("weight", 5), rxs))
        for t in ps.get("extra_terms", []) or []:
            self.priv_tiers.append(("matter-extra", 9, [phrase_rx(t)]))

        self.sens_cats = []
        for cat, spec in (bank.get("sensitive") or {}).items():
            rxs = [phrase_rx(p) for p in spec.get("phrases", []) or []]
            rxs += [term_rx(t) for t in spec.get("terms", []) or []]
            self.sens_cats.append((cat, rxs))
        for p in (cfg.get("sensitive_extra", {}) or {}).get("phrases", []) or []:
            self.sens_cats.append(("matter-extra", [phrase_rx(p)]))

        self.pii = []
        for name, spec in (bank.get("pii_regex") or {}).items():
            try:
                self.pii.append((name, spec.get("category", name),
                                 re.compile(spec["pattern"], re.I)))
            except re.error as e:
                print(f"[screen] bad pii regex {name}: {e}", file=sys.stderr)

        self.released = set((ps.get("released_hits") or []))

    def match_phones(self, text):
        hits = []
        for run in PHONE_RUN.findall(text):
            n = norm_phone(run)
            if n and n in self.phones:
                hits.append((self.phones[n], run.strip()))
        return hits

    def scan_text(self, text):
        """Return (priv_hits, sens_hits). priv_hits: (kind, label, snippet)."""
        priv, sens = [], []
        for kind, label, rx in self.identifiers:
            m = rx.search(text)
            if m:
                priv.append((kind, label, snippet(text, m)))
        for label, raw in self.match_phones(text):
            priv.append(("phone", label, raw))
        for tier, _w, rxs in self.priv_tiers:
            for rx in rxs:
                m = rx.search(text)
                if m:
                    priv.append(("term", f"{tier}:{m.group(0)[:40]}",
                                 snippet(text, m)))
                    break  # one hit per tier is enough for the queue
        for cat, rxs in self.sens_cats:
            for rx in rxs:
                m = rx.search(text)
                if m:
                    sens.append((cat, m.group(0)[:40], snippet(text, m)))
                    break
        for name, cat, rx in self.pii:
            m = rx.search(text)
            if m:
                sens.append((f"pii:{cat}", name, snippet(text, m)))
        return priv, sens


def snippet(text, m):
    a, b = max(0, m.start() - SNIP), min(len(text), m.end() + SNIP)
    return re.sub(r"\s+", " ", text[a:b]).strip()


def load_bank(path):
    with open(path) as f:
        return yaml.safe_load(f) or {}


def read_text_for(md, row):
    tp = row.get("text_path", "")
    if tp:
        p = os.path.join(md, tp)
        if os.path.exists(p):
            with open(p, "r", encoding="utf-8", errors="replace") as f:
                return f.read()
    return ""


# ------------------------------------------------------------------ modes

def screen_mode(args, cfg, bank):
    md = args.matter_dir
    screen = Screen(cfg, bank)
    coding_path = os.path.join(md, "work", "coding.csv")
    if not os.path.exists(coding_path):
        print("[screen] work/coding.csv not found — run intake_collection.py first",
              file=sys.stderr)
        sys.exit(2)
    with open(coding_path, newline="", encoding="utf-8") as f:
        rdr = csv.DictReader(f)
        cols = rdr.fieldnames
        rows = list(rdr)

    priv_q, sens_q = [], []
    for row in rows:
        text = read_text_for(md, row)
        parts = row.get("participants", "") or ""
        header_blob = parts + " " + (row.get("title") or "")
        p_hits, _ = screen.scan_text(header_blob) if header_blob.strip() else ([], [])
        participant_hits = [h for h in p_hits if h[0] in
                            ("name", "email", "domain", "phone", "system")]
        b_hits, s_hits = screen.scan_text(text) if text else ([], [])
        body_identifier = [h for h in b_hits if h[0] != "term"]
        body_terms = [h for h in b_hits if h[0] == "term"]

        detail_bits, hit_level = [], ""
        third_party = ""
        if participant_hits:
            hit_level = "participant"
            detail_bits += [f"PARTICIPANT {lab}" for _k, lab, _s in participant_hits]
            others = [p.strip() for p in re.split(r"[;,]", parts) if p.strip()]
            client = (cfg.get("matter", {}) or {}).get("client", "") or ""
            unmatched = [o for o in others
                         if not any(rx.search(o) for _k, _l, rx in screen.identifiers)
                         and not (client and client.lower() in o.lower())
                         and o.lower().strip() not in ("client", "me", "self")
                         and not screen.match_phones(o)]
            if unmatched:
                third_party = "; ".join(unmatched[:4])
        elif body_identifier:
            hit_level = "body-identifier"
            detail_bits += [f"BODY {lab}" for _k, lab, _s in body_identifier]
        elif body_terms:
            hit_level = "body-term"
            detail_bits += [lab for _k, lab, _s in body_terms[:4]]

        if hit_level:
            row["priv_hit"] = hit_level
            row["priv_hit_detail"] = (" | ".join(detail_bits)[:400] +
                                      (f" || THIRD PARTY PRESENT: {third_party}"
                                       if third_party else ""))
            first = (participant_hits or body_identifier or body_terms)[0]
            priv_q.append({
                "doc_id": row["doc_id"], "priority":
                    {"participant": 1, "body-identifier": 2, "body-term": 3}[hit_level],
                "hit_type": hit_level, "matched": " | ".join(detail_bits)[:300],
                "third_party_flag": third_party, "date": row.get("date", ""),
                "title": (row.get("title") or "")[:80], "snippet": first[2][:200],
                "family_id": row.get("family_id", ""),
            })
        else:
            row["priv_hit"] = ""
            row["priv_hit_detail"] = ""

        if s_hits:
            row["sensitive_hit_detail"] = " | ".join(
                f"{cat}:{mt}" for cat, mt, _s in s_hits)[:400]
            for cat, mt, sn in s_hits:
                sens_q.append({"doc_id": row["doc_id"], "category": cat,
                               "matched": mt, "snippet": sn[:200],
                               "date": row.get("date", ""),
                               "title": (row.get("title") or "")[:80]})
        else:
            row["sensitive_hit_detail"] = ""

    # family propagation
    if (bank.get("screening_rules") or {}).get("family_propagation", True):
        hit_fams = {r["family_id"] for r in rows if r.get("priv_hit")}
        for row in rows:
            if row.get("family_id") in hit_fams and not row.get("priv_hit"):
                row["priv_hit"] = "family"
                row["priv_hit_detail"] = "family member of a screen hit — review together"

    with open(coding_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    pq = os.path.join(md, "work", "priv-queue.csv")
    with open(pq, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["priority", "doc_id", "hit_type", "matched",
                                          "third_party_flag", "date", "title",
                                          "snippet", "family_id"])
        w.writeheader()
        for r in sorted(priv_q, key=lambda r: (r["priority"], r["date"])):
            w.writerow(r)
    sq = os.path.join(md, "work", "sensitive-queue.csv")
    with open(sq, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["doc_id", "category", "matched", "date",
                                          "title", "snippet"])
        w.writeheader()
        w.writerows(sorted(sens_q, key=lambda r: (r["category"], r["date"])))

    n_p1 = sum(1 for r in priv_q if r["priority"] == 1)
    n_tp = sum(1 for r in priv_q if r["third_party_flag"])
    fam = sum(1 for r in rows if r.get("priv_hit") == "family")
    print(f"[screen] {len(rows)} docs scanned")
    print(f"[screen] privilege queue: {len(priv_q)} hits "
          f"({n_p1} participant-level, {n_tp} with third parties present, "
          f"{fam} added by family propagation) → work/priv-queue.csv")
    print(f"[screen] sensitive queue: {len(sens_q)} hits → work/sensitive-queue.csv")
    print("[screen] Every hit is a lead. Attorney review confirms AND releases; "
          "third-party hits need waiver analysis (privilege-review.md §3–4).")


def leak_check_mode(args, cfg, bank):
    """Sweep the stamped PDFs of an assembled volume. Hard fail: any firm/counsel
    identifier or phone hit, and any generic privilege-marker hit in a document
    the attorney has NOT released (matter-config released_hits, by doc_id).
    Released docs report as informational. Only .pdf files are scanned — the
    volume's admin files (manifest, qc-report, transmittal) are working papers,
    not produced documents."""
    screen = Screen(cfg, bank)
    target = args.leak_check
    marker_tiers = {"privilege_markers", "counsel_reference"}

    # map stamped file -> doc_id via the volume manifest, for released_hits
    file_to_doc = {}
    man = os.path.join(target, "manifest.csv")
    if os.path.exists(man):
        with open(man, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                file_to_doc[f"{row.get('bates_beg','')}.pdf"] = row.get("doc_id", "")

    fails, info = [], []
    for root, _d, files in os.walk(target):
        for fn in sorted(files):
            if os.path.splitext(fn)[1].lower() != ".pdf":
                continue
            path = os.path.join(root, fn)
            doc_id = file_to_doc.get(fn, "")
            released = doc_id and doc_id in screen.released
            texts = []
            try:
                import pypdf
                rd = pypdf.PdfReader(path)
                for i, pg in enumerate(rd.pages, 1):
                    texts.append((f"p.{i}", pg.extract_text() or ""))
            except Exception as e:
                fails.append((fn, "", "READ-ERROR", str(e)))
                continue
            for label, text in texts:
                if not text:
                    continue
                for kind, lab, rx in screen.identifiers:
                    m = rx.search(text)
                    if m:
                        # firm-side identifiers are never legitimately in a
                        # production absent a documented release
                        (info if released else fails).append(
                            (fn, label, f"identifier:{lab}", snippet(text, m)))
                for lab, raw in screen.match_phones(text):
                    (info if released else fails).append(
                        (fn, label, f"phone:{lab}", raw))
                for tier, _w, rxs in screen.priv_tiers:
                    if tier not in marker_tiers:
                        continue
                    for rx in rxs:
                        m = rx.search(text)
                        if m:
                            (info if released else fails).append(
                                (fn, label, f"marker:{tier}", snippet(text, m)))
                            break

    report = os.path.join(args.matter_dir, "qc",
                          f"leak-check-{datetime.now().strftime('%Y%m%d-%H%M')}.md")
    os.makedirs(os.path.dirname(report), exist_ok=True)
    with open(report, "w", encoding="utf-8") as f:
        f.write(f"# Leak Check — {target}\n\nRun: {datetime.now()}\n"
                f"Scope: stamped .pdf files only (admin files are working papers "
                f"— do not transfer them with the volume).\n\n")
        if not fails and not info:
            f.write("**CLEAN — zero hits.** Record in the door checklist (item 5).\n")
        if fails:
            f.write(f"## {len(fails)} UNEXPLAINED HITS — DO NOT SHIP\n\n"
                    f"Each must be resolved: pulled from the volume, or reviewed, "
                    f"released by an attorney (add doc_id to matter-config "
                    f"released_hits with a decision-log entry), and re-run.\n\n"
                    f"| File | Page | Hit | Context |\n|---|---|---|---|\n")
            for fn, label, what, sn in fails:
                f.write(f"| {fn} | {label} | {what} | {sn[:120]} |\n")
            f.write("\n")
        if info:
            f.write(f"## {len(info)} hits in RELEASED documents (informational)\n\n"
                    f"| File | Page | Hit | Context |\n|---|---|---|---|\n")
            for fn, label, what, sn in info:
                f.write(f"| {fn} | {label} | {what} | {sn[:120]} |\n")
    status = "CLEAN" if not fails else f"{len(fails)} UNEXPLAINED HITS"
    print(f"[leak-check] {target}: {status}"
          + (f" (+{len(info)} released/informational)" if info else "")
          + f" → {report}")
    sys.exit(0 if not fails else 1)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--matter-dir", required=True)
    ap.add_argument("--config", required=True, help="matter-config.yaml")
    ap.add_argument("--terms", default="",
                    help="priv-terms.yaml (default: assets/ next to this script)")
    ap.add_argument("--leak-check", default="",
                    help="folder of an assembled production to sweep before shipping")
    args = ap.parse_args()

    with open(args.config) as f:
        cfg = yaml.safe_load(f) or {}
    terms_path = args.terms or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "assets", "priv-terms.yaml")
    bank = load_bank(terms_path)

    ps = cfg.get("privilege_screen", {})
    people = (ps.get("firm", {}) or {}).get("people", []) or []
    if not any((p.get("name") or "").strip() for p in people):
        print("[screen] WARNING: matter-config.yaml has no firm people configured. "
              "The screen is running on the generic bank only — that is NOT a "
              "sufficient privilege screen. Fill in the config "
              "(privilege-review.md §4).", file=sys.stderr)

    if args.leak_check:
        leak_check_mode(args, cfg, bank)
    else:
        screen_mode(args, cfg, bank)


if __name__ == "__main__":
    main()
