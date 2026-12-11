# The master index (persistence across sessions)

Same constraint and same protocol as the offensive skill: the filesystem resets between sessions, so persistence is **portable files the user keeps** — ideally in a Claude Project alongside the offensive skill's `<matter-slug>-review/` folder.

```
<matter-slug>-production/
├── production-index.json      # machine record — sources, requests, coding rollup, volumes, clocks
├── PRODUCTION-INDEX.md        # human rollup — read this first next session
├── collection/                # source map, provenance log, hold-letter record, inventory reports
├── work/                      # collection.csv, coding.csv (PRECIOUS), priv-queue.csv, threads/
├── privilege/                 # withholding statements, privilege log (+ .csv)
├── responses/                 # served written responses, per set
├── productions/               # outgoing volumes: VOL001/ + manifest + transmittal
├── qc/                        # second-look worksheets, sample results, leak-check reports
├── defensibility-memo.md      # the reasonable-inquiry record. update every stage.
└── supplementation-log.md
```

Every session: hunt for the index before assuming a new matter (uploads, Project knowledge, conversation history); merge, never overwrite; **end by re-emitting the updated index files to the user to save** — skipping that discards the work, say so out loud. Schema in `references/index-schema.md`. Bates numbers and log numbers are permanent; supersede, never renumber.

---
