# Master Index Schema

## Contents

- [Persistence, honestly](#persistence-honestly)
- [Layout](#layout)
- [master-index.json](#master-indexjson)
- [hot-docs.json](#hot-docsjson)


The persistent record. Read before writing to `master-index.json` or `hot-docs.json`.

## Persistence, honestly

This environment's filesystem resets between sessions. There is no server-side database. Persistence works exactly one way: **portable files the user keeps and brings back.**

Which means the protocol is not optional:

1. **Session start — hunt for the index before assuming it's new.**
   - the uploaded files for `master-index.json` or a `*-review/` folder
   - Project knowledge, if this conversation is in a Claude Project (the best home for it — it loads automatically every session)
   - `conversation_search` for the matter name or caption
   - Only then conclude it's a new matter, and say so.
2. **Session end — always re-emit.** Regenerate the index, `present_files` it, and tell the user in plain terms: *save these back to the matter folder, or upload `master-index.json` to the Project, or the next session starts from zero.* Skipping this discards the work. Say that out loud; don't let it be a silent failure.
3. **Merge, never overwrite.** New volumes append. Recompute rollups. Preserve every prior entry.
4. **IDs are permanent.** `HD-001` is `HD-001` forever. Supersede (`superseded_by`), never renumber — a renumbered hot doc breaks every memo, outline, and exhibit list that already cited it.

**Recommended:** keep the matter in a Claude Project and the index in project knowledge. Then it's there every session with no upload step, and this whole problem goes away.

## Layout

```
<matter-slug>-review/
├── master-index.json
├── MASTER-INDEX.md
├── hot-docs/{hot-docs.json, HOT-DOC-LOG.md}
├── productions/<prod_id>-receipt.md
├── issues/issue-register.md
├── deficiencies/deficiency-log.md
├── chronology.md
├── review-log.md
└── work/{documents.csv, entities.csv, queue.csv}   # regenerable; not precious
```

## master-index.json

```jsonc
{
  "schema_version": "1.0",
  "matter": {
    "slug": "simpson-v-kwik-e-mart",
    "caption": "Homer J. Simpson v. Kwik-E-Mart, et al.",
    "court": "E.D. Tex., Sherman Div.",
    "cause_no": "4:99-cv-00123",
    "client": "Homer J. Simpson",
    "role": "plaintiff",
    "incident_date": "2024-03-17",
    "key_windows": [{"label": "incident week", "start": "2024-03-11", "end": "2024-03-18"}],
    "amend_deadline": "2026-09-30",
    "discovery_cutoff": "2026-11-15",
    "limitations": {"accrual": "2024-03-17", "period_years": 2, "expires": "2026-03-17"}
  },

  "theory": {
    "claims": [
      {"id": "C1", "claim": "Negligence", "elements": [
        {"id": "C1.1", "text": "Duty", "status": "supported",  "docs": ["HD-002"]},
        {"id": "C1.2", "text": "Breach", "status": "supported", "docs": ["HD-014"]},
        {"id": "C1.3", "text": "Proximate cause", "status": "gap", "docs": []},
        {"id": "C1.4", "text": "Damages", "status": "partial", "docs": ["HD-008"]}
      ]}
    ],
    "defenses": [
      {"id": "D1", "defense": "Sudden emergency", "status": "refuted",
       "docs": ["HD-014"], "note": "Pre-incident knowledge defeats suddenness"},
      {"id": "D2", "defense": "Comparative fault", "status": "open", "docs": ["HD-021"]}
    ]
  },

  "productions": [{
    "prod_id": "DEF-VOL002",
    "producing_party": "Kwik-E-Mart Inc.",
    "volume": 2,
    "received_date": "2026-07-14",
    "served_via": "SFTP link",
    "cover_letter": "productions/DEF-VOL002-cover.pdf",
    "responds_to": ["RFP 1-9", "RFP 14"],
    "bates_prefix": "DEF-",
    "bates_start": "DEF-0004001",
    "bates_end": "DEF-0006842",
    "doc_count": 1204,
    "page_count": 2842,
    "native_count": 61,
    "format": "load_file",           // load_file | pdf_stack | loose | paper
    "load_files": {"dat": "LOADFILES/VOL2.DAT", "opt": "LOADFILES/VOL2.OPT"},
    "confidentiality": {"CONFIDENTIAL": 340, "AEO": 12, "none": 852},
    "ocr_derived": false,
    "audit": {
      "bates_gaps": [{"after": "DEF-0004421", "before": "DEF-0004500", "missing_pages": 78,
                      "on_priv_log": false, "status": "open", "deficiency_id": "D-07"}],
      "family_breaks": [{"parent": "DEF-0004412", "missing_attach": "DEF-0004416"}],
      "path_failures": 0,
      "metadata_fields_present": ["beg_bates","end_bates","custodian","date_sent","author"],
      "metadata_fields_missing": ["date_created","date_modified","md5","bcc"],
      "date_anomalies": {"created_equals_collection_pct": 0.94, "modified_post_hold": 3},
      "issues": ["Spreadsheets produced as TIFF — formulas stripped; ESI protocol ¶6 requires native"]
    },
    "status": "reviewed"            // intake | triaged | reviewed | closed
  }],

  "custodians": [{
    "name": "W. Smithers", "role": "Ops Manager", "decisionmaker": true,
    "productions": ["DEF-VOL002"], "doc_count": 214,
    "date_range": ["2023-11-02", "2024-06-30"],
    "coverage_gaps": [{"start": "2024-03-12", "end": "2024-03-19",
                       "note": "ZERO docs in incident week — cliff", "deficiency_id": "D-09"}]
  }],

  "counters": {"docs_indexed": 4102, "docs_culled": 2893, "docs_queued": 314,
               "docs_reviewed": 61, "hot_docs": 9, "open_deficiencies": 4, "open_issues": 3},

  "funnel": [{"prod_id":"DEF-VOL002","indexed":1204,"after_cull":389,"queued":112,"reviewed":34,"hot":5}],

  "issues": [{"id":"ISS-004","type":"new_party","status":"OPEN","deadline":"2026-09-30",
              "summary":"Springfield Fleet Services — non-party inspector, 27 hits in window"}],

  "deficiencies": [{"id":"D-07","prod_id":"DEF-VOL002","category":"bates_gap",
                    "description":"DEF-0004422–0004499 absent; no priv log entry",
                    "raised_date":null,"status":"open","hook":"ESI Protocol ¶4; Fed. R. Civ. P. 34(b)(2)(E)"}],

  "review_log": [{"date":"2026-07-15","reviewer":"Claude + ES","pass":"0-2",
                  "scope":"DEF-VOL002 full","not_reviewed":"None","notes":"OCR not required"}],

  "last_updated": "2026-07-15T18:04:00-05:00"
}
```

**Field notes**
- `status` on elements/defenses: `gap` | `partial` | `supported` | `refuted` | `contested`. This array *is* the element map — `build_report.py` renders it.
- `ocr_derived: true` propagates a "verify against image" flag onto every quote from that volume.
- `bates_gaps[].on_priv_log` is the question that turns a gap into a motion. Answer it explicitly; `null` means nobody has checked yet.
- `funnel` preserves the math per volume so `MASTER-INDEX.md` can honestly show how much was never looked at.
- Unknown load-file fields survive under a per-document `extra` object. Never drop data silently.

## hot-docs.json

```jsonc
{
  "schema_version": "1.0",
  "hot_docs": [{
    "id": "HD-014",
    "heat": 3,                       // 3 CRITICAL | 2 HOT | 1 WARM | 0 COLD
    "direction": "-",                // "+" helps | "-" hurts | "±" both
    "beg_bates": "DEF-0004412",
    "end_bates": "DEF-0004415",
    "prod_id": "DEF-VOL002",
    "date": "2024-03-11T09:42:00-06:00",
    "author": "W. Smithers",
    "author_role": "Ops Manager",
    "recipients": ["L. Leonard"],
    "cc": ["C. Carlson"],
    "doc_type": "email+attachment",
    "custodian": "Smithers",
    "quote": "We both know that trailer shouldn't be on the road but we can't eat the downtime this week.",
    "quote_verified": false,         // false → verify against native/image before use
    "why_hot": "Actual knowledge of the defect 6 days pre-incident by the manager with authority to ground the unit.",
    "maps_to": ["C1.2", "C1.3", "GROSS-NEG", "D1"],
    "cuts_against": "DEF-0004420 (Smithers claims he grounded it) — reconcile before use.",
    "admissibility": "Tex. R. Evid. 801(e)(2)(D); self-auth Tex. R. Civ. P. 193.7; attach = 803(6).",
    "use": ["depo:Smithers", "msj_response", "mediation", "trial_exhibit"],
    "follow_up": ["Pull full thread", "Leonard reply not produced → D-07", "30(b)(6) topic"],
    "signals": ["A:knowledge", "D:cost_vs_safety", "B:evasion"],
    "score": 71.5,
    "reviewed_by": "Claude",
    "reviewed_date": "2026-07-15",
    "attorney_verified": false,
    "superseded_by": null
  }]
}
```

**Rules**
- `attorney_verified: false` until a lawyer says otherwise. Every deliverable prints that state — a hot doc log full of unverified entries is a to-do list, and it should look like one.
- `quote` is verbatim and short. If the text layer is unreliable, `quote: null` + `why_hot` describing it, `quote_verified: false`. **Never guess at text.**
- `maps_to` is required. Empty `maps_to` → it belongs in the Unmapped Interest bucket instead (`issues`), not here.
- `signals` records why the sweep surfaced it — that's how the term bank gets tuned, and how precision gets measured.
