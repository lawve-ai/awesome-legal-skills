# Result format (dpia-sentinel, format 2.0)

The skill writes **one result file** per run: Markdown, with a short data head
(YAML between two `---` lines) at the very top, then the sections below in
this fixed order. A check program reads the head. Schema:
`references/dpia-result-schema.json`.

## Contents
1. Words used; 2. The head; 3. The sections (English and German headings);
4. The technical-check section: exact wording; 5. What the check program
reports; 6. Example (fictional)

## 1. Words used

- **Recommendation**, four values: `proceed`, `proceed_with_conditions`,
  `consult_authority` (consult before starting, Art. 36), `redesign_or_abandon`.
  Never write "approved" or "rejected".
- **Status**, three values. `draft`: a blocking open point exists, or whether a
  high risk remains is still open (the recommendation is then provisional,
  never plain `proceed`). `ready_for_decision`: nothing blocking is open; the
  controller has not decided. `decided`: the controller has decided (decision,
  name, date filled in). The decision is always the controller's (Art. 24(1),
  35(1)), never the skill's.
- **Stop**: something to be done or decided before the processing starts. A
  stop does not by itself make the status `draft`.
- **Open point**: a missing fact or document, marked `blocking: true` or
  `false`. One blocking open point makes the status `draft`. It is blocking if
  the missing fact could change the threshold outcome, the answer to whether a
  high risk remains, or the recommendation.

## 2. The head

Rules of writing:
- Field names and code values are English, also in a German result. Free text
  (names, reasons, stops, open points) is in the language of the request.
- Dates are `YYYY-MM-DD`. Country codes are two capitals in quotes: `["DE", "NO"]`.
  Put text that contains a colon in double quotes.
- Write only the fields that apply; an unknown field is an error. No scores,
  risk table or legal reasoning in the head; they belong in the sections.

Required: `all` = every mode; `T+F` = threshold and full; `F` = full only;
`opt` = optional. Modes: `question`, `threshold`, `full`.

| Field | Allowed values | Req. | Meaning |
|---|---|---|---|
| `format_version` | `"2.0"` | all | format of this head |
| `generated_by` | text, e.g. `dpia-sentinel` | all | the skill that wrote it |
| `mode` | `question` / `threshold` / `full` | all | what was asked |
| `date` | date | all | date of this result |
| `organisation` | text | T+F | the controller |
| `processing` | text | T+F | short name of the processing |
| `version` | whole number from 1 | T+F | version of this result |
| `replaces` | text | opt | earlier result or document this one replaces |
| `status` | `draft` / `ready_for_decision` / `decided` | T+F | see section 1 |
| `body_type` | `non_public` / `public` | T+F | the controller is a public body or not |
| `countries` | list of two-letter codes | T+F | member states concerned |
| `assessment_required` | `required` / `not_required` / `open` | T+F | outcome of the threshold check |
| `art35_3_case` | `applies` / `does_not_apply` / `open` | T+F | one of the cases listed in Art. 35(3); `open` if a case cannot yet be excluded |
| `national_list_match` | `match` / `no_match` / `open` / `not_checked` | T+F | match on the list of the competent (lead) authority; `open` if the list was read but whether an entry matches depends on a missing fact or on the entry's own conditions that are not confirmed; `not_checked` only if no list was read (e.g. a public body, or no file for that country) |
| `criteria_met` | list of: `evaluation_scoring`, `automated_decision`, `systematic_monitoring`, `sensitive_data`, `large_scale`, `dataset_matching`, `vulnerable_subjects`, `innovative_tech`, `rights_restriction` (may be empty) | T+F | the nine criteria that are met |
| `art35_10_exception` | `applies` | opt | set only when the Art. 35(10) exception is relied on, all five conditions shown (`threshold-steps.md` step 3); always needs `no_reason` |
| `no_reason` | text | opt | written reason for `not_required` when two or more criteria are met; always needed with `art35_10_exception` (law, provision, adoption assessment) |
| `stops` | list of short texts (may be empty) | T+F | the stops |
| `open_points` | list of `{text: ..., blocking: true or false}` (may be empty) | T+F | the open points |
| `high_risk_remains` | `remains` / `does_not_remain` / `open` | F | whether a high risk remains once the measures are taken into account |
| `measures_not_in_place` | whole number, 0 or more | F | every measure the residual risk assessment relies on that is not yet in place, including measures the skill itself proposes as conditions; 0 if it relies on none. It equals the number of conditions in the text. |
| `officer_advice` | `none_designated` / `not_asked` / `in_favour` / `with_conditions` / `against_whole` / `against_part` | F (opt in threshold) | advice of the data protection officer |
| `officer_advice_date` | date | opt | date of that advice (also in threshold mode) |
| `officer_advice_followed` | `followed` / `not_followed` / `not_applicable` | opt | whether the controller followed it |
| `recommendation` | the four values of section 1 | F | the skill's proposal |
| `decision` | `open` / `proceed` / `proceed_with_conditions` / `consult_authority` / `redesign_or_abandon` | F | what the controller decided; `open` until then |
| `decided_by` | text | opt | who decided (name and role) |
| `decided_on` | date | opt | when |
| `deviation_reason` | text | opt | written reason when the controller goes ahead against the officer's advice (or otherwise departs from the recommendation) |
| `decision_reason` | text | opt | written reason when the decision goes ahead although a high risk remains, against a recommendation to consult or redesign, or as plain `proceed` with measures missing; the conflict stays visible |
| `review_date` | date | opt | proposed review date (twelve months is a proposal) |
| `review_is_internal_standard` | `true` / `false` | opt | `true` if the date is only the organisation's own standard, not a legal occasion |

`question` mode needs only the four fields marked `all`. `threshold` mode
needs `all` and `T+F` (the officer fields may be added); `full` needs all three
groups. Fields marked `F` and the decision record are not allowed in `question`
or `threshold`.

## 3. The sections

Always in this order, in the language of the request, same structure in both.
In `question` mode the result is short, about one page: head, sections 1 to 3
as the one line "Not applicable in question mode." / "Entfällt im Fragemodus.",
the answer, sources, not checked, technical check. The scope gate (Arts. 2 and
3) and the fact interview run only if the question describes a concrete
processing.

| # | English | Deutsch | Content |
|---|---|---|---|
| 1 | Recommendation and stops | Empfehlung und Stopps | threshold: the outcome and the duties that follow; full: the recommendation. The officer's advice with its date stands here, on top. Then the stops. |
| 2 | Open points | Offene Punkte | each open point, marked blocking or not |
| 3 | Decision of the controller | Entscheidung des Verantwortlichen | decision, who, when, reason for any deviation, review date (marked internal standard if so) |
| 4 | `question`: Answer; `threshold`: Threshold check; `full`: Impact assessment (Art. 35(7)) | `question`: Antwort; `threshold`: Schwellenprüfung; `full`: Folgenabschätzung (Art. 35 Abs. 7) | `question`: short answer with source and pinpoint, and what the skill does not cover. `threshold`: reason per step. `full`: the assessment under Art. 35(7), the residual risk assessment in words (naming the measures it rests on and what each changes), the risk table (scores are an aid and decide nothing), the Art. 36(3) package if the recommendation is to consult |
| 5 | Sources | Quellen | each source with pinpoint, version and the date it was read |
| 6 | Not checked | Nicht geprüft | what was not checked, and why |
| 7 | Technical check (no legal approval) | Technische Prüfung (keine rechtliche Freigabe) | exact wording in section 4 |

## 4. The technical-check section: exact wording

Run the check program, then copy its lines (German in a German result, same
shape), the first line character for character:

- No findings: `Technical check: no findings in the data head` / `Technische
  Prüfung: keine Befunde im Datenkopf`, then `It checks the data head only, for
  completeness and consistency, not the text below it and not the law. It is no
  legal approval.` / `Sie prüft nur den Datenkopf auf Vollständigkeit und
  Widerspruchsfreiheit, nicht den Text darunter und nicht das Recht. Sie ist
  keine rechtliche Freigabe.`
- Findings: `Technical check: N warning(s) | N error(s)` / `Technische Prüfung:
  N Warnung(en) | N Fehler`, plus the same second sentence, then one line per
  finding. Fix errors and run again before you hand over the result.
- If the head holds stops or blocking open points, the program adds a line that
  counts them: `Still open in the head: N stop(s) and N blocking open point(s).
  A technical check does not settle them.` / `Im Datenkopf noch offen: N
  Stopp(s) und N blockierende offene Punkt(e). Eine technische Prüfung klärt
  sie nicht.` Copy it too.
- Program could not run: `Technical check not run: <reason>. The result has
  not been checked for completeness and consistency. This is no legal
  approval.` / `Technische Prüfung nicht durchgeführt: <Grund>. ...`

Never write "approved", "passed" or "freigegeben" in this section.

## 5. What the check program reports

It checks that the head is complete and consistent, never what the law
requires, and it does not read the text below the head. Errors are
contradictions in the head (for example a key written twice, or plain `proceed`
next to a stop); warnings are softer. All rules: `validator/README.md`.

## 6. Example (fictional organisation; values are illustrative, not findings)

```markdown
---
format_version: "2.0"
generated_by: dpia-sentinel
mode: full
date: 2026-12-18
organisation: Nordkai Logistik GmbH
processing: Staff cameras in the warehouse
version: 1
status: draft
body_type: non_public
countries: ["DE"]
assessment_required: required
art35_3_case: does_not_apply
national_list_match: no_match
criteria_met: [systematic_monitoring, vulnerable_subjects]
high_risk_remains: does_not_remain
measures_not_in_place: 2
officer_advice: against_part
officer_advice_date: 2026-12-10
recommendation: proceed_with_conditions
stops:
  - "Works council agreement signed before the cameras are switched on"
  - "Camera in the break room removed (the officer advises against this part)"
open_points:
  - {text: "Retention period of the recordings not yet given by the site manager", blocking: true}
  - {text: "Copy of the works council's draft agreement", blocking: false}
decision: open
review_date: 2027-12-18
review_is_internal_standard: true
---

# DPIA: staff cameras in the warehouse, Nordkai Logistik GmbH

## 1. Recommendation and stops
Recommendation: proceed with conditions. Officer's advice (10 Dec 2026):
against the camera in the break room; not against the rest.
Stops: (1) works council agreement ... (2) break-room camera removed ...

## 2. Open points
- Blocking: retention period of the recordings.
- Not blocking: copy of the works council's draft agreement.

## 3. Decision of the controller
Open. The controller has not decided yet.
Review: 18 Dec 2027 (internal standard, not a legal deadline).

## 4. Impact assessment (Art. 35(7))
(a) Description ... (b) Necessity and proportionality ... (c) Risks ...
(risk table; scores are an aid) (d) Measures: two are not yet in place and are
conditions before the start. Residual risk in words: ...

## 5. Sources
EU: GDPR Art. 35(7), read in the official text, 18 Dec 2026. ...

## 6. Not checked
Works council law was not checked beyond the pointer in the skill. ...

## 7. Technical check (no legal approval)
Technical check: no findings in the data head
It checks the data head only, for completeness and consistency, not the text below it and not the law. It is no legal approval.
Still open in the head: 2 stop(s) and 1 blocking open point(s). A technical check does not settle them.
```
