# tia check program

A small deterministic program that reads the **data head** of a tia result file and checks that it is
complete and consistent. It never says what the law requires in a case and is no legal approval; its
human output always says so. The result format is defined in `references/result-format.md`, the schema
in `references/tia-result-schema.json`, the list of adequacy decisions in `references/adequacy.json`.

Structure mirrors `skills/breach-sentinel/validator/` and `skills/dpia-sentinel/validator/`: a frozen
`Finding`, a `@rule` registry, a runner that never lets a rule crash the run, and the portfolio findings
report 2.0, core artefact and conformance file (`docs/standards/PORTFOLIO-STANDARD.md`). Tier: structural.

## Quick start

Run from this skill's root (`skills/tia/` in the monorepo):

```bash
# Check a result (Markdown with a YAML head, or the same data as JSON) and write the head as JSON beside it
uv run validator/validate.py path/to/tia-result-2026-12-21-name.md --emit-json path/to/tia-result-2026-12-21-name.json

# Findings report 2.0 as JSON; core artefact for other skills
uv run validator/validate.py path/to/result.md --format json --emit-core-artefact /tmp/core.json

# Tests
uv run --with pytest --with jsonschema --with pyyaml python -m pytest tests -q
```

Flags: `--mode internal|submission` (accepted and echoed; no rule reads it), `--format human|json`,
`--references-dir`, `--schema-path`, `--emit-json`, `--emit-core-artefact`. Exit code 0 = no errors,
1 = at least one error. The old sidecar path and the `--delta` file are gone.

Human output starts with `Technical check: no findings in the data head` or `Technical check: N
warning(s) | N error(s)`, then the sentence that it checks the data head only, for completeness and
consistency, not the text below it and not the law, and is no legal approval. If the head holds blocking
open points, stops or an open recommendation, a third line says so ("Still open in the head: ...");
"no findings" never removes them. The JSON report keeps the portfolio status words (`passed`,
`passed_with_warnings`, `failed`); the human output never uses them as a verdict.

A version 1.x data file (the old sidecar, key `tia_schema_version`) is not checked: the program says it
is the old format and that it can be given to the skill as starting material.

Dates are measured against the **date of the result** (`date` in the head), never against the clock of the
computer, so a result checked next year gives the same answer as on the day it was written. Expiry (ADEQ-2)
counts from the expiry date itself: on that day the decision no longer carries the transfer.

## Rules

Errors stop the result from being handed over; warnings do not. Messages say what is inconsistent and what
to do. All of them are about the head, not about the law of the case.

| ID | Severity | Checks |
|---|---|---|
| SCHEMA-1 | error | The head matches the schema: no unknown field, no wrong value (a YAML yes or no is none), every field the mode and path need is present, no field of another mode, path or mechanism; no required or counted text field that is empty or only spaces; `country` is an assigned ISO 3166-1 alpha-2 code (the message says: use `US` and put California in `country_detail`) |
| SCOPE-1 | error | `chapter_v_applies: applies` with a country in the EU/EEA |
| TRANSFER-1 | error | Path `no_transfer` with a recommendation other than `not_applicable`, or with Chapter V "applies"; `not_applicable` with another path; a tool or derogation path with Chapter V "does not apply"; path `no_transfer` with a decision other than `not_applicable` |
| ADEQ-1 | error | Adequacy path: the decision is not in `references/adequacy.json`, or belongs to another country than the importer's (the message names the right id if the list has one), or the adequacy list cannot be read |
| ADEQ-2 | error | Adequacy path: the decision's expiry date is on or before the date of the result |
| ADEQ-3 | error | Adequacy path: `recipient_in_scope: out_of_scope`; `unknown` with a status other than `draft`; the US decision (its id read without surrounding spaces) with a recipient in scope but `dpf_status` not `certified`; `dpf_status` with a country other than US |
| ADEQ-4 | warning | The adequacy list was checked more than 30 days before the date of the result (look at the Commission page today) |
| GDPR-1 | error | Art. 46 path, `importer_subject_to_gdpr: unknown`, and no blocking open point with topic `importer_subject_to_gdpr` |
| SCC-1 | error / warning | Mechanism `sccs`, importer subject to the GDPR: without a `departure` of point `importer_subject_to_gdpr` an error; with it a warning, and an error if the open point with topic `importer_subject_to_gdpr` is missing. Not decided yet (status `draft`, no recommendation or decision to proceed, a blocking open point with that topic): a warning |
| SCC-2 | error | Mechanism `sccs` with a set other than `2021/914` |
| SCC-3 | error | The module does not fit the roles: 1 controller to controller, 2 controller to processor, 3 processor to processor, 4 processor to controller (headings of the modules in Decision 2021/914). A role or module that is `unknown` is no error here |
| SCC-4 | error | `law_practice_conclusion: not_required` (the pure return under Module 4, where Section III does not apply) with anything other than `mechanism: sccs` and `scc_module: 4` |
| A49-1 | error / warning | Art. 49 path: letter `unknown` unless status `draft` with a blocking open point; letter b, c or e with `frequency: ongoing` or `unknown` (unknown is treated like ongoing) and a recommendation or a decision to proceed (`proceed`, `proceed_with_conditions`): an error without a `departure` of point `art49_ongoing`, a warning with it. A decision to go ahead counts also when the recommendation was against it |
| A49-2 | error | Art. 49 letter `compelling` with `frequency: ongoing` |
| OPEN-1 | error | A field says `unknown` or `open` (`exporter_role`, `importer_role`, `scc_module`, `chapter_v_applies`, `importer_subject_to_gdpr`, `recipient_in_scope`, `dpf_status`, `art49_letter`, `frequency`, `access_in_clear`, `onward_transfers`, `law_practice_conclusion`, `path`, `recommendation`, `mechanism`) and the head lists no open point |
| CONCL-1 | error / warning | Conclusion `measures_needed` with no measure named (error); conclusion `open` with a status other than `draft` (error); `no_reason_to_believe` or `no_problem_found` with measures named (warning: voluntary measures are lawful, the message asks whether the transfer relies on them; if it does, the conclusion is `measures_needed`) |
| MEAS-1 | error | Conclusion `no_measure_works` with a recommendation `proceed` or `proceed_with_conditions`; a plain `proceed` while a measure is not in place or while stops remain; `proceed_with_conditions` with no stop (conditions are stops) |
| REC-1 | error | A recommendation `proceed` or `proceed_with_conditions` (also in a draft) while the path or Chapter V answer is `open`, the conclusion is `open`, `recipient_in_scope` or `art49_letter` is `unknown`, or the tool (`mechanism`) is `unknown`; a plain `proceed` also with any blocking open point |
| STATE-1 | error | A blocking open point, or any `unknown` or `open` value (the list of OPEN-1, also the roles and the module), with a status other than `draft` |
| DECIDE-1 | error | Status `decided` without `decision`, `decided_by` and `decided_on`; a `decision` with a status other than `decided` |
| DECIDE-3 | error | `decided_on` is later than `date` |
| DECIDE-2 | error | The decision differs from the recommendation and `deviation_reason` is missing |
| DECIDE-4 | warning | The `decision` goes further than the recommendation (order: `do_not_transfer`, `redesign`, `proceed_with_conditions`, `proceed`); a decision to go ahead although the conclusion is `no_measure_works`; a plain `proceed` decision while a measure is not in place |
| REVIEW-1 | warning | No `review_date` (every path except `no_transfer`) |
| REVIEW-2 | error | `review_date` is not after `date` |
| REVIEW-3 | warning | Adequacy path: `review_date` is after the expiry of the decision (the list has one) |
| SRC-1 | warning | Source lock: an entry counts as verified only with link (`url`), a real check date (`last_verified`) and hash (`sha256`); older than 12 months, or no entry for a reference file (also the files in `references/countries/`), is reported too. A file marked `"kind": "own_work"` needs a one-line `notes` instead. `hash_of` says whether the hash is of the official file or of the passage read. A clean head gives no warning from the live lock |
| RUNNER-0 | error | Guard: an empty rule registry fails closed |
| CLI-0 | error | Guard (in `validate.py` and the loader): the file cannot be read, has no data head, is not valid YAML or JSON, is the old data file format, writes a key twice in one mapping (the message names the key), uses a YAML alias (`*name`, so a head cannot refer to itself), is nested deeper than 40 levels, or holds a number or date that cannot be read (for example a number of 5,000 digits). The message says what is wrong; with `--emit-core-artefact` the artefact is `blocked`; no traceback |

Rule modules: `rules/schema_conformance.py` (SCHEMA-1), `rules/consistency.py` (all other rules except
SRC-1), `rules/sources.py` (SRC-1); `loader.py` reads the file; `adequacy.py` reads the list; `iso.py` holds
the two fixed lists (ISO codes, EU/EEA); `core_artefact.py` is the projection for other skills.

Not checked by any rule, by design: whether the facts are true, whether the law of the country was assessed
correctly, and whether the detailed report that `no_reason_to_believe` needs exists in the text. The old
guarantee ratings (essential guarantees) are no longer in the head, so a "conclusion against ratings" check
has nothing to read.

## Core artefact

The **effective outcome** is the exporter's `decision` when one is present, the recommendation otherwise.
`outcome.status`: `blocked` on errors; `complete` only with no findings, a status other than `draft`, an
effective outcome of `proceed` or `not_applicable`, and nothing blocking left (no blocking open point, no
stop, no measure not in place, no `proceed_with_conditions`, `redesign`, `do_not_transfer` or `open` as
recommendation or decision); otherwise `provisional`. All of those travel as `unknowns[]` with their text,
never dropped. A decision that goes against the recommendation leaves the recommendation's item in place,
and `outcome.summary` names `decision=` and `deviation_reason=`, so another skill reading only the short
form sees both. `sources[]` lists only reference files whose lock entry counts as verified. `handoffs[]` is
empty: the delta file for `ropa` is gone; `ropa` files the envelope itself.

## Fixtures

All organisations and names are fictional. `fixtures/must_pass/` (clean results; three with an expected
warning; the two examples of the format reference), `fixtures/must_fail/<RULE-ID>__<what>` (each one
violates the named rule; `.json` and `.md`), `fixtures/must_not_crash/` (wrong types, unicode,
prompt-injection text, a Python tag in the YAML). Every probe a to f10 of the look-and-law run is a fixture
with its right outcome (see `tests/test_fixtures.py`); the probes of the independent look (DESIGN.md section 11) are there too; the lawful edge cases are `must_pass/`: a pure return under Module 4 (`not_required`), `no_problem_found`, roles and module `unknown` in a draft, an importer
under the GDPR with SCCs and a recorded departure (warning only), no reason to believe with voluntary measures (warning only), Art. 49(1)(b) occasional, Brazil under the
LGPD, the UK before 27 Dec 2031, the US with and without DPF certification and with it unknown in a draft,
the European Patent Organisation, and no transfer.
