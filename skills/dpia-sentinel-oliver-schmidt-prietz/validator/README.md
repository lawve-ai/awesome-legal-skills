# dpia-sentinel check program

A small deterministic program that reads the **data head** of a dpia-sentinel
result file and checks that it is complete and consistent. It never says what
the law requires in a case and is no legal approval; its human output always
says so. The result format is defined in `references/result-format.md`, the
schema in `references/dpia-result-schema.json`.

Structure mirrors `skills/toms-art32/validator/`: a frozen `Finding`, a
`@rule` registry, a runner that never lets a rule crash the run, and the
portfolio findings report 2.0, core artefact and conformance file
(`docs/standards/PORTFOLIO-STANDARD.md`).

## Quick start

Run from this skill's root (`skills/dpia-sentinel/` in the monorepo):

```bash
# Check a result (Markdown with a YAML head, or the same data as JSON)
uv run validator/validate.py path/to/result.md

# Also write the head data as JSON (one source: the Markdown head)
uv run validator/validate.py path/to/result.md --emit-json path/to/result.json

# Findings report 2.0 as JSON; core artefact for other skills
uv run validator/validate.py path/to/result.md --format json --emit-core-artefact /tmp/core.json

# Tests
uv run --with pytest --with jsonschema --with pyyaml python -m pytest tests -q
```

Flags: `--mode internal|submission` (accepted and echoed; no rule reads it),
`--format human|json`, `--references-dir`, `--schema-path`, `--emit-json`,
`--emit-core-artefact`. Exit code 0 = no errors, 1 = at least one error.

Human output starts with `Technical check: no findings in the data head` or
`Technical check: N warning(s) | N error(s)`, then the sentence that it checks
the data head only, for completeness and consistency, not the text below it
and not the law, and is no legal approval. If the head holds stops or blocking
open points, a third line counts them ("Still open in the head: ..."); "no
findings" never removes them. The JSON report
keeps the portfolio status words (`passed`, `passed_with_warnings`, `failed`);
the human output never uses them as a verdict.

A version 1.0 data file (the old sidecar) is not checked: the program says it
is the old format and that it can be given to the skill as starting material.

## Rules

Errors stop the result from being handed over; warnings do not. Messages say
what is inconsistent and what to do.

| ID | Severity | Checks |
|---|---|---|
| SCHEMA-1 | error | The head matches the schema: no unknown field, no wrong value, every field the mode needs is present |
| THRESH-1 | error / warning | A case listed in Art. 35(3) is marked, but the assessment is `not_required`. With `art35_10_exception: applies` and a written `no_reason`: warning |
| THRESH-2 | error / warning | A match on the national list is marked, but the assessment is `not_required`. With `art35_10_exception: applies` and a written `no_reason`: warning |
| OPEN-1 | error / warning | `not_required` while `national_list_match` or `art35_3_case` is still `open`: until the point is settled the outcome is `open` or `required`. With `art35_10_exception: applies` and a written `no_reason`: warning |
| CONSEQ-1 | error / warning | `not_required` with two or more criteria met: error without `no_reason`, warning with one (also under the Art. 35(10) exception: without `no_reason` it stays an error) |
| THRESH-3 | error | `art35_3_case: applies` or `national_list_match: match`, the exception not relied on, but `assessment_required: open`: it must be `required` |
| THRESH-4 | error | `art35_10_exception: applies` without a non-blank `no_reason`, in every case |
| THRESH-5 | warning | `not_required` while `national_list_match: not_checked` (no list was read) |
| MODE-1 | error | A `question` or `threshold` result carries a field of the full mode: `recommendation`, `decision`, `high_risk_remains`, `measures_not_in_place`, `decided_by`, `decided_on`, `deviation_reason`, `decision_reason` |
| COMPLETE-1 | error | A blocking open point, or `high_risk_remains: open`, but the status is not `draft` |
| RISK-1 | error | `high_risk_remains: remains`, but the recommendation is `proceed` or `proceed_with_conditions` |
| RISK-2 | error | `high_risk_remains: open`, but the recommendation is plain `proceed` (while the question is open the result is a draft and the recommendation is provisional) |
| RISK-3 | error | The recommendation is plain `proceed` next to a stop or a blocking open point |
| MIT-1 | error | `measures_not_in_place` above 0 (a whole number written `1.0` counts as 1), but the recommendation is plain `proceed` |
| OFFICER-1 | error | The officer advised against (whole or part), the controller goes ahead, and `deviation_reason` or `decided_by` is missing |
| OFFICER-2 | error | Full mode, status not `draft`, but the officer's advice is `not_asked` |
| OFFICER-3 | error | `officer_advice` is `none_designated` or `not_asked`, but `officer_advice_date` or `officer_advice_followed` is set |
| OFFICER-4 | warning | Germany concerned, non-public body, assessment `required`, `officer_advice: none_designated`: check the duty to designate (s. 38(1) sentence 2 BDSG) |
| DECIDE-1 | error | Status `decided`, but the decision is `open`, or `decided_by` or `decided_on` is missing |
| DECIDE-2 | error / warning | The decision is `proceed` or `proceed_with_conditions` while `high_risk_remains: remains`, or while the recommendation is `consult_authority` or `redesign_or_abandon`, or (plain `proceed`) while `measures_not_in_place` is above 0: error without `decision_reason`; with one, a warning that keeps the conflict visible |
| DECIDE-3 | error | A decision other than `open` is recorded, but the status is not `decided` |
| REVIEW-1 | warning | Full mode without `review_date` |
| SRC-1 | warning | Source lock: an entry counts as verified only with link (`url`), a real check date (`last_verified`) and hash (`sha256`), and every extra source in `also` with link and hash; older than 12 months, or no entry for a reference file, is reported too. The date a file was last edited is not a check date. A file marked `"kind": "own_work"` (the skill's own method or format, nothing official reproduced) needs a one-line `notes` instead; it is not reported as unverified and is never listed as a verified source |
| RUNNER-0 | error | Guard: an empty rule registry fails closed |
| CLI-0 | error | Guard (in `validate.py` and the loader): the file cannot be read, has no data head, is not valid YAML or JSON, is the old data file format, or writes a key twice in one mapping (YAML or JSON, at any depth; the message names the key) |

Retired with this format: the old checks on a risk register inside the data
file (SCORE-1 score arithmetic, MIT-2 risk links, the old MIT-1 handoff
reference) because the register now lives in the document only, and COMPLETE-1
on `open_unknowns`, which became the open points.

Rule modules: `rules/schema_conformance.py` (SCHEMA-1), `rules/consistency.py`
(all consistency rules), `rules/sources.py` (SRC-1); `loader.py` reads the file;
`core_artefact.py` is the projection for other skills.

## Core artefact

`outcome.status`: `blocked` on errors; `complete` only with no findings, a
status other than `draft` and nothing blocking left (no stop, no blocking open
point, no measure not in place, no recommendation to consult or to
redesign/abandon); otherwise `provisional`. Stops, open points
(blocking as marked), measures not yet in place and a recommendation to consult
or to redesign/abandon travel as `unknowns[]` (the standard has no field of its
own for them); measures not yet in place also give a `toms-art32` hand-over.
`sources[]` lists only reference files whose lock entry counts as verified.

## Fixtures

All organisations and names are fictional. `fixtures/must_pass/` (clean
results, one with an expected warning), `fixtures/must_fail/<RULE-ID>__<what>`
(each one violates exactly the named rule; `.json` and `.md`),
`fixtures/must_not_crash/` (wrong types, unicode, prompt-injection text, broken
YAML). The six probe heads of the independent check of 2026-12-20 are kept as
`must_fail` fixtures (one per probe: `CLI-0__duplicate-key.md`,
`DECIDE-2__...md`, `RISK-3__...md`, `THRESH-4__...md`, `OFFICER-3__...md`,
`THRESH-3__...md`); each must give an error. `must_pass/full-draft-with-stops.md` is the example in the format
reference; a test keeps the two identical.
