# breach-sentinel check program

A small deterministic program that reads the **data head** of a breach-sentinel
result file and checks that it is complete and consistent. It never says what
the law requires in a case and is no legal approval; its human output always
says so. The result format is defined in `references/result-format.md`, the
schema in `references/breach-result-schema.json`.

Structure mirrors `skills/dpia-sentinel/validator/`: a frozen `Finding`, a
`@rule` registry, a runner that never lets a rule crash the run, and the
portfolio findings report 2.0, core artefact and conformance file
(`docs/standards/PORTFOLIO-STANDARD.md`). Tier: structural.

## Quick start

Run from this skill's root (`skills/breach-sentinel/` in the monorepo):

```bash
# Check a result (Markdown with a YAML head, or the same data as JSON)
uv run validator/validate.py path/to/result.md

# Also write the head data as JSON (one source: the Markdown head)
uv run validator/validate.py path/to/result.md --emit-json path/to/result.json

# Findings report 2.0 as JSON; core artefact for other skills
uv run validator/validate.py path/to/result.md --format json --emit-core-artefact /tmp/core.json

# Tests (the check program, the two calculators, the fixtures)
uv run --with pytest --with jsonschema --with pyyaml python -m pytest tests -q
```

Flags: `--mode internal|submission` (accepted and echoed; no rule reads it),
`--format human|json`, `--references-dir`, `--schema-path`, `--emit-json`,
`--emit-core-artefact`. Exit code 0 = no errors, 1 = at least one error.

Human output starts with `Technical check: no findings in the data head` or
`Technical check: N warning(s) | N error(s)`, then the sentence that it checks
the data head only, for completeness and consistency, not the text below it and
not the law, and is no legal approval. If the head holds blocking open points,
an open risk or an open breach question, a third line says so ("Still open in
the head: ..."); "no findings" never removes them. The JSON report keeps the
portfolio status words (`passed`, `passed_with_warnings`, `failed`); the human
output never uses them as a verdict.

A version 1.0 data file (the old sidecar) is not checked: the program says it
is the old format and that it can be given to the skill as starting material.
Times in the head are ISO with offset (`"2026-12-18T17:40+01:00"`); the ENISA
number is read by ENISA-1 and ENISA-2 only, no other rule uses it.

## Rules

Errors stop the result from being handed over; warnings do not. Messages say
what is inconsistent and what to do.

| ID | Severity | Checks |
|---|---|---|
| SCHEMA-1 | error | The head matches the schema: no unknown field, no wrong value, every field the mode and role need is present, no field of the other role (or, in `question` mode, of the longer modes) |
| BREACH-1 | error | `personal_data_breach: not_a_breach` next to a risk (`risk`, `high_risk`), a recommendation to notify or tell people, or a decision to notify or tell people |
| RISK-1 | error / warning | `risk` or `high_risk` with `authority: not_required`; `people: inform` or `public_communication` with `authority: not_required`; `high_risk` with `people: not_required` without exception a or b and its reason. Warning: `unlikely` with `people: inform` or `public_communication` (voluntary) |
| RISK-2 | error | `authority: not_required` while `risk` or `personal_data_breach` is `open`, while a blocking open point stands, or without `no_notification_reason`; `people: not_required` or `decision_people: not_inform` while `risk` or `personal_data_breach` is `open` |
| EXC-1 | error / warning | An Art. 34(3) exception without `art34_3_reason`; `people` or `decision_people: public_communication` without exception `c`; exception `a` or `b` next to `inform` or `public_communication`; exception `c` next to `people: not_required` (`c` is fine with `public_communication` and with `inform`, when some people are unreachable). Warning: an exception while the risk is not `high_risk` |
| TIME-1 | error | A time without offset (or not a real time); an impossible date in `date` or `decided_on` (2026-02-30); `notification_due` later than `aware_at` + 72 hours (absolute, survives a clock change; earlier is fine) or before `aware_at`; `aware_at: unknown` with a due time, or without a blocking open point (not needed for `not_a_breach`) |
| TIME-2 | error / warning | Notified later than `aware_at` + 72 hours without `delay_reason` (measured against awareness + 72 hours, not against an earlier own `notification_due`); `notified_at`, `people_informed_at` or `decided_on` before `aware_at`; the result `date` before the awareness day. A plain date gets one day of tolerance against a time (it carries no time zone). Warning: the result is dated after the 72 hours, `authority: notify`, nothing notified and no `delay_reason` (notify now, with reasons) |
| ROLE-1 | error / warning | Processor: `controller_informed_at` before `aware_at`; status `decided` while `controller_informed_at: not_yet`. Warning: `controller_informed_at: not_yet` (inform the controller without undue delay, Art. 33(2)) |
| COMPLETE-1 | error | A blocking open point, an open risk or an open breach question, but the status is `ready_for_decision` or `decided`; or `decision_authority: not_notify` while any of them is open (`notify` is allowed in a draft: provisional notification, Art. 33(4)); status `ready_for_decision` or `decided` while `authority` or `people` is still `open` |
| DECIDE-1 | error | Controller: `decided` without `decided_by`, `decided_on` and both decisions (the decisions are not needed for `not_a_breach`); a decision filled in without who and when; both decisions filled in but the status is `ready_for_decision`; `notified_at` next to `decision_authority: not_notify`, or `people_informed_at` next to `decision_people: not_inform`. A processor is exempt |
| DECIDE-2 | error / warning | The decision departs from the recommendation (notify against not required, telling people against not telling them, in either direction, or `inform` changed to `public_communication`) without `deviation_reason`. With a reason, a warning stays for `not_notify` against `risk` or `high_risk`, and for `not_inform` against `high_risk` without exception |
| ENISA-1 | error | `enisa.se` is not dpc x ei + cb; the level does not fit (below 2 low, below 3 medium, below 4 high, else very_high); a value off the ENISA scale (DPC 1 to 4, EI 0.25 / 0.5 / 0.75 / 1, CB a sum of 0.25 steps up to 2) |
| ENISA-2 | warning | ENISA level `high` or `very_high` next to `risk: unlikely` |
| SRC-1 | warning | Source lock: an entry counts as verified only with link (`url`), a real check date (`last_verified`) and hash (`sha256`), and every extra source in `also` with link and hash; older than 12 months, or no entry for a reference file, is reported too. A file marked `"kind": "own_work"` needs a one-line `notes` instead and is never listed as a verified source |
| RUNNER-0 | error | Guard: an empty rule registry fails closed |
| CLI-0 | error | Guard (in `validate.py` and the loader): the file cannot be read, has no data head, is not valid YAML or JSON, is the old data file format, or writes a key twice in one mapping (YAML or JSON, at any depth; the message names the key) |

Rule modules: `rules/schema_conformance.py` (SCHEMA-1), `rules/consistency.py`
(all consistency rules), `rules/sources.py` (SRC-1); `loader.py` reads the file;
`timeutil.py` reads times; `core_artefact.py` is the projection for other skills.

## Core artefact

`outcome.status`: `blocked` on errors; `complete` only with no findings, a
status other than `draft` and nothing blocking left (no blocking open point, no
open risk, no open breach question); otherwise `provisional`. Open points
(blocking as marked), an open risk, an open breach question and every regime in
`other_regimes_to_check` travel as `unknowns[]`. `sources[]` lists only
reference files whose lock entry counts as verified
(`references/legal-points.md` always, `enisa-methodology.md` with an `enisa`
block, `parallel-regimes.md` with other regimes to check). `handoffs[]` is empty:
the head carries no hand-over to a sibling skill.

## The two calculators

Not part of the check program, but the same skill: `scripts/deadline.py`
(awareness time + 72 absolute hours, weekend and clock-change notes) and
`scripts/enisa.py` (SE = DPC x EI + CB, level, flags). Standard library only.
Both have `--help`; exit 0 = computed, 2 = the input cannot be used (a bad offset, a
time that does not exist, `nan`, infinite or huge `--hours` (more than one year), a year
beyond 9999, `--people` below 1; message on stderr, never a traceback). `deadline.py` reads
fractional seconds and `z`, shows the hours it was given, and says whether "now" is the time
given with `--now` or the clock of the computer.

## Fixtures

All organisations and names are fictional. `fixtures/must_pass/` (clean
results, one with an expected warning), `fixtures/must_fail/<RULE-ID>__<what>`
(each one violates the named rule; `.json` and `.md`), `fixtures/must_not_crash/`
(wrong types, unicode, prompt-injection text, a Python tag in the YAML). The lawful heads
that an earlier version refused are in `must_pass/` too: an own earlier due time met within 72
hours, "not required" without a due time, a plain date across time zones, exception `c` with
`inform` or `public_communication`, and a notification followed by "not a breach". The two
example heads in the format reference are kept as `must_pass/full-draft-wrong-attachment.md`
and `must_pass/emergency-provisional-notification.md`; a test keeps them identical.
