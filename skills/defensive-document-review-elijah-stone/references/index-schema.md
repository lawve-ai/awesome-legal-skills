# Production Index Schema

## Contents

- [Persistence, honestly](#persistence-honestly)
- [Layout](#layout)
- [production-index.json](#production-indexjson)
- [work/coding.csv — full column set](#workcodingcsv--full-column-set)
- [privilege/privilege-log.csv](#privilegeprivilege-logcsv)


The persistent record for the defensive side. Read before writing `production-index.json` or touching `work/coding.csv`.

## Persistence, honestly

Same constraint as the offensive skill: the filesystem resets between sessions; persistence is **portable files the user keeps and brings back** (best home: a Claude Project holding both this matter's `-review/` and `-production/` folders).

The protocol, every session:

1. **Session start — hunt before assuming new.** the uploaded files for `production-index.json` or a `*-production/` folder; Project knowledge; `conversation_search` for the matter name. Only then conclude it's a new matter, and say so.
2. **Session end — always re-emit** the updated index files with plain instructions to save them back. Skipping this discards the work; say so out loud.
3. **Merge, never overwrite.** New sets and volumes append; rollups recompute; prior entries persist.
4. **Numbers are permanent.** Bates numbers, `CL-` doc ids, `PRIV-` log numbers: assigned once, never reused, never renumbered. Supersede with a pointer if an entry must change.

**`work/coding.csv` is the crown jewel** — it holds attorney decisions that exist nowhere else. Scripts append columns and rows; they never regenerate it. Treat any operation that would rewrite it as destructive and confirm first.

## Layout

```
<matter-slug>-production/
├── production-index.json        # machine record
├── PRODUCTION-INDEX.md          # human rollup — regenerable from the JSON
├── collection/                  # source-map.md, provenance-log.csv, hold-letter record, inventory-report.md
├── work/                        # collection.csv, coding.csv (PRECIOUS), priv-queue.csv,
│                                #   sensitive-queue.csv, threads/ (rendered thread text)
├── privilege/                   # withholding-statement-<set>.md, privilege-log.md + .csv
├── responses/                   # responses-<set>.md as served
├── productions/VOL00N/          # stamped PDFs, manifest.csv, qc-report.md, transmittal.md
├── qc/                          # second-look worksheet, sample results, leak-check reports
├── defensibility-memo.md
└── supplementation-log.md
```

## production-index.json

```jsonc
{
  "schema_version": "1.0",
  "skill": "defensive-document-review",
  "matter": {
    "slug": "simpson-v-kwik-e-mart",             // SHARE the slug with the offensive index
    "caption": "Homer J. Simpson v. Kwik-E-Mart, et al.",
    "court": "E.D. Tex., Sherman Div.",
    "cause_no": "4:99-cv-00123",
    "client": "Homer J. Simpson",
    "role": "plaintiff",
    "forum_rules": "federal",                 // "texas" | "federal" — drives deadline math
    "bates_prefix": "TRAYLOR",
    "next_bates": 1207,                       // integer; next unassigned number
    "next_priv_no": 18,
    "trial_date": "2026-11-30",
    "discovery_cutoff": "2026-10-15"
  },

  "counsel_screen": {                         // mirror of matter-config.yaml, for the record
    "firm": "Bearstone Law, PLLC",
    "config_hash": "sha256:…",                // detect config drift between sessions
    "last_validated": "2026-07-20"
  },

  "request_sets": [
    {
      "set_id": "RFP-1",
      "served": "2026-07-01",
      "response_due": "2026-07-31",
      "responded": "2026-07-30",
      "requests": [
        {
          "no": 1,
          "text_short": "All communications with Kwik-E-Mart re the incident",
          "interpretation": "Communications between Plaintiff and any Kwik-E-Mart representative, 2024-03-01 to present",
          "objections": ["overbroad as to time — limited to 2024-03-01 forward, stated in response"],
          "withholding_on_objection": false,
          "status": "produced",               // pending | objected | produced | partial | none-found
          "bates_ranges": ["SIMPSON-000001-000042"]
        }
      ]
    }
  ],

  "sources": [                                // the source map, machine form
    {
      "source_id": "S-01",
      "label": "Client iPhone 14 — texts",
      "custodian": "Homer J. Simpson",
      "method": "encrypted backup + iMazing CSV export",
      "collected": "2026-07-10",
      "status": "collected",                  // mapped | collected | partial | declined (reason)
      "reason": null
    }
  ],

  "collections": [
    { "batch_id": "COLL-01", "received": "2026-07-10", "items": 1912, "after_dedupe": 1540,
      "doc_ids": "CL-000001–CL-001540", "inventory": "collection/inventory-report.md" }
  ],

  "coding_rollup": {                          // recomputed from coding.csv, never hand-edited
    "total": 1540, "responsive": 483, "not_responsive": 989, "needs_attorney": 0,
    "privileged_withheld": 61, "log_exempt": 57, "logged": 4, "redacted": 12,
    "sensitive_flagged": 9, "second_look_complete": true
  },

  "volumes": [
    { "vol_id": "VOL001", "produced": "2026-07-30", "bates": "SIMPSON-000001-001206",
      "docs": 422, "sets": ["RFP-1"], "designations": {"CONFIDENTIAL": 210, "AEO": 0},
      "manifest": "productions/VOL001/manifest.csv", "qc_passed": true }
  ],

  "privilege_log": {
    "requested": null,                        // date the 193.3(b) request arrived, if ever
    "due": null,                              // requested + 15 days (Texas) or per protocol
    "served": null,
    "entries": 4                              // detail lives in privilege/privilege-log.csv
  },

  "clocks": [                                 // every open deadline, surfaced every session
    { "what": "Supplementation review", "due": "2026-08-30", "basis": "TRCP 193.5 cadence" }
  ],

  "supplementation": [
    { "trigger": "New provider: Dr. Hibbert (started 2026-08-02)", "logged": "2026-08-05",
      "action": "collect records + bills, supplement RFP-1 no. 4", "status": "open" }
  ],

  "snapback_events": [],                      // hopefully forever empty; schema: {date_discovered,
                                              //   what, notice_served, ten_day_date, resolution}
  "session_log": [
    { "date": "2026-07-30", "did": "Coded COLL-01; second look complete; VOL001 assembled and shipped" }
  ]
}
```

## work/coding.csv — full column set

Written by `intake_collection.py` (one row per document, coding columns empty); filled by review; read by `build_production.py`.

| Column | Written by | Notes |
|---|---|---|
| `doc_id` | intake | `CL-######`, permanent |
| `batch_id`, `source_id` | intake | provenance keys |
| `doc_type` | intake | email / text-thread / photo / pdf / record / social / av / other |
| `date`, `date_source` | intake | best date + where it came from (header/exif/filename/mtime) |
| `participants` | intake | `;`-separated, from headers/thread members |
| `title` | intake | subject / filename / thread label |
| `family_id`, `family_role` | intake | parent / attachment / standalone |
| `hash` | intake | sha256 |
| `text_path`, `native_path` | intake | working copies |
| `priv_hit`, `priv_hit_detail` | priv_screen | screen result — lead, not verdict |
| `sensitive_hit_detail` | priv_screen | PII / category hits |
| `resp_status` | review | responsive / not_responsive / needs_attorney |
| `responsive_to` | review | `;`-separated request refs (`RFP-1:2;RFP-1:7`) |
| `privilege` | review | none / ac / wp / ac+wp / spousal / medical / funding / other |
| `priv_action` | review | produce / withhold / redact |
| `log_exempt` | review | `193.3(c)` / `protocol` / empty |
| `sensitive` | review | empty or short reason |
| `designation` | review | empty / CONFIDENTIAL / AEO |
| `redact_pii` | review | `;`-separated categories |
| `interpretation_note` | review | scope call applied to this doc, if any |
| `coded_by`, `coded_date` | review | initials + ISO date |
| `second_look_by`, `second_look_date` | QC | required for withhold/redact/sensitive + sample |
| `produce_status` | build | pending / produced / withheld / supplemental |
| `bates_beg`, `bates_end`, `volume` | build | assigned at assembly |
| `priv_log_no` | build | `PRIV-###` for logged entries |
| `notes` | anyone | free text |

Validation rules `build_production.py` enforces: `priv_action` ∈ {withhold, redact} ⇒ `privilege` ≠ none ∧ (`priv_log_no` present ∨ `log_exempt` present, post-log-generation); `resp_status` = responsive ⇒ `responsive_to` non-empty; `produce_status` = produced ⇒ `resp_status` = responsive ∧ `priv_action` ≠ withhold ∧ family complete; no row ships while `resp_status` = needs_attorney; `sensitive` non-empty ⇒ `second_look_by` non-empty before production.

## privilege/privilege-log.csv

`priv_log_no, doc_id, date, author, recipients, cc, doc_type, privilege, description, redacted_bates (if produced redacted), request_refs, prepared_date`. The `.md` render is the service copy; the `.csv` is the working record. Descriptions are drafted by the reviewer to prove the elements — see `privilege-review.md` §6 — never auto-generated from the subject line (subject lines leak content and flunk the assess-the-claim standard in both directions).
