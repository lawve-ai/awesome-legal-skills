# Result format (breach-sentinel, format 4.0)

The skill writes **one result file** per run and per role: Markdown, with a
short data head (YAML between two `---` lines) at the very top, then the
sections below in this fixed order. A check program reads the head. Schema:
`references/breach-result-schema.json`. If the organisation is controller for
some data and processor for other data, write two result files, never one.

## Contents
1. Words used; 2. The head; 3. The sections (English and German headings);
4. The technical-check section: exact wording; 5. What the check program
reports; 6. Examples (fictional)

## 1. Words used

- **Mode**: `question` (a short legal answer with source), `emergency` (little
  time or thin facts: one page, clock, what to do now, provisional notification
  under Art. 33(4), what is missing; the same legal test as `full`, no default
  scores), `full` (the whole assessment).
- **Role**: `controller` or `processor`. The processor informs the controller
  (Art. 33(2)); it does not assess the risk and does not notify the authority
  for itself.
- **Status**: `draft` (a blocking open point exists, or the risk or the breach
  question is open), `ready_for_decision` (nothing blocking is open, the
  controller has not decided), `decided` (decision, name and date filled in).
  The decision is always the controller's, never the skill's. A decision to
  notify may be taken in a draft (provisional notification, Art. 33(4)); a
  decision not to notify may not.
- **Open point**: a missing fact, marked `blocking: true` or `false`. It is
  blocking if the missing fact could change whether it is a breach, the risk, or
  the recommendation.
- **Recommendation** (`authority`, `people`) is the skill's proposal;
  **decision** (`decision_authority`, `decision_people`) is the controller's.

## 2. The head

Rules of writing:
- Field names and code values are English, also in a German result. All free text
  in the head (`aware_basis`, open points, next steps, reasons) and the title of the
  result are in the language of the request; section 9 too. Put text that contains a
  colon in double quotes. Plain German register: neutral or "Sie", "du" only if the user
  writes "du".
- Times are ISO with offset, in quotes: `"2026-12-18T17:40+01:00"`. A time without
  offset is an error (TIME-1). Dates are `YYYY-MM-DD`.
- Code values are never `yes` or `no` (a YAML reader turns them into true and
  false): the breach question uses `confirmed` / `not_a_breach` / `open`.
- Write only the fields that apply; an unknown field is an error. No score
  decides anything; the ENISA numbers are an aid and sit in `enisa`.

Columns: `all` = every mode; `E+F` = emergency and full; `C` = controller only,
`P` = processor only; `req.` = required, `opt` = optional. Fields marked `C`
and `P` are not allowed in the other role. `question` mode takes only the four
fields marked `all` and the optional fields at the end.

| Field | Allowed values | Req. | Meaning |
|---|---|---|---|
| `format_version` | `"4.0"` | all | format of this head |
| `generated_by` | text | all | the skill that wrote it |
| `mode` | `question` / `emergency` / `full` | all | what was asked |
| `date` | date | all | date of this result |
| `organisation`, `incident` | text | E+F | who, and a short name of the incident |
| `version` | whole number from 1 | E+F | version of this result |
| `replaces` | text | opt | earlier result this one replaces |
| `status` | `draft` / `ready_for_decision` / `decided` | E+F | see section 1 |
| `role` | `controller` / `processor` | E+F | role for the data of this result |
| `personal_data_breach` | `confirmed` / `not_a_breach` / `open` | E+F | Art. 4(12) |
| `aware_at` | time with offset, or `unknown` | E+F | when the organisation became aware (EDPB 9/2022 para. 31) |
| `aware_basis` | text | E+F | why this time counts |
| `open_points` | list of `{text, blocking}` (may be empty) | E+F | the open points |
| `next_steps` | list of short texts (may be empty) | E+F | what must be done now, with who and when if known |
| `notification_due` | time with offset | C req.** | latest time for the authority; at most `aware_at` + 72 hours counted in absolute hours, and not before `aware_at`; earlier is fine |
| `risk` | `unlikely` / `risk` / `high_risk` / `open` | C req.* | Art. 33(1) and 34(1) |
| `authority` | `notify` / `not_required` / `open` | C req.* | recommendation, Art. 33(1). `not_required` only when no blocking open point is left: until then `open` (or `notify` in doubt), with the sentence what would settle it |
| `people` | `inform` / `public_communication` / `not_required` / `open` | C req.* | recommendation, Art. 34 |
| `no_notification_reason` | text | C, needed with `authority: not_required` | the reason (Art. 33(5)) |
| `art34_3_exception`, `art34_3_reason` | `a` / `b` / `c`, text | C opt | exception relied on; always with a reason. `a` or `b` go with `not_required`; `c` goes with `public_communication`, or with `inform` when some people are told directly and the unreachable rest publicly. `public_communication` always needs `c` |
| `authority_name` | text or `not_checked` | C req.* | the authority concerned |
| `cross_border` | `cross_border` / `national_only` / `open` | C req.* | Art. 4(23): establishments in several Member States, or people substantially affected in several; where a wrong recipient lives does not matter |
| `notified_at`, `people_informed_at` | time with offset | C opt | when it happened |
| `delay_reason` | text | C opt | reason for a notification later than `aware_at` + 72 hours |
| `decision_authority` | `open` / `notify` / `not_notify` | C req.* | what the controller decided |
| `decision_people` | `open` / `inform` / `public_communication` / `not_inform` | C req.* | what the controller decided |
| `decided_by`, `decided_on` | text, date or time | C opt (needed for a decision) | who and when |
| `deviation_reason` | text | C opt | needed when the decision departs from the recommendation |
| `controller_informed_at` | time with offset, or `not_yet` | P req.* | when the processor informed the controller |
| `controllers_affected` | whole number from 1, or `unknown` | P req.* | how many controllers |
| `contract_deadline` | time with offset | P opt | deadline in the contract, if any |
| `enisa` | `{dpc, ei, cb, se, level}`, level `low` / `medium` / `high` / `very_high` | opt | ENISA 2013 aid; `scripts/enisa.py` computes it |
| `uk_gdpr` | `applies` / `does_not_apply` / `open` / `not_checked` | opt | UK GDPR; write it only when there is a UK link (people or an establishment in the UK), otherwise leave it out |
| `other_regimes_to_check` | list of `telecoms`, `nis2`, `cra`, `dora`, `eidas`, `ai_act`, `other` | opt | other reporting duties still to check |
| `web_research` | `not_used` / `used_with_consent` | opt | |

`req.*` = required unless `personal_data_breach: not_a_breach`. `req.**` = the
same, absent while `aware_at` is `unknown`, and not needed with `authority:
not_required`.

Things the check program refuses (in plain words, all rules in `validator/README.md`):
a recommendation `not_required` next to a blocking open point or an open question; status
`ready_for_decision` or `decided` while `authority` or `people` is still `open`; both
decisions filled but status `ready_for_decision`; a time of notifying next to a decision
not to notify; `public_communication` without exception `c`; a due time before awareness;
an impossible date; a processor `decided` while the controller is `not_yet` informed.

## 3. The sections

Always in this order, in the language of the request. In `question` mode the
result is short: sections 1 to 4 as the one line "Not applicable in question
mode." / "Entfällt im Fragemodus.", then the answer, sources, not checked,
technical check. In `emergency` mode every section is a few lines: about 400 to 600 words below the head,
at most seven next steps, one short line each, most urgent first; section 2 repeats the
head's next steps and never says "see head"; do not advise what the user says is already
done; a plausible regime with a clock shorter than 72 hours stands at the top of section 1.

| # | English | Deutsch | Content |
|---|---|---|---|
| 1 | Recommendation and clock | Empfehlung und Frist | the recommendation, the latest time (`scripts/deadline.py`), weekends and holidays count |
| 2 | Next steps | Nächste Schritte | what must be done now |
| 3 | Open points | Offene Punkte | each, marked blocking or not |
| 4 | Decision of the controller (processor: Information of the controller) | Entscheidung des Verantwortlichen (Auftragsverarbeiter: Information des Verantwortlichen) | decision, who, when, reason for any deviation |
| 5 | `question`: Answer; else Assessment | `question`: Antwort; sonst Bewertung | what happened (established / assumed / missing), is it a breach, risk in words at Art. 33(1), high risk at Art. 34(1), EDPB example if one fits, ENISA aid (marked as an aid), other regimes |
| 6 | Log | Verlauf | when, who, what: every step with its time (controller: the record under Art. 33(5); a processor writes "Log" only, because Art. 33(5) binds the controller) |
| 7 | Sources | Quellen | each source with pinpoint and the date it was read |
| 8 | Not checked | Nicht geprüft | what was not checked, and why |
| 9 | Technical check (no legal approval) | Technische Prüfung (keine rechtliche Freigabe) | exact wording in section 4 |

## 4. The technical-check section: exact wording

Run the check program. English result: copy its lines. German result: write the German
lines below with the program's numbers, not the English ones. Do not reword them:

- No findings: `Technical check: no findings in the data head` / `Technische
  Prüfung: keine Befunde im Datenkopf`, then `It checks the data head only, for
  completeness and consistency, not the text below it and not the law. It is no
  legal approval.` / `Sie prüft nur den Datenkopf auf Vollständigkeit und
  Widerspruchsfreiheit, nicht den Text darunter und nicht das Recht. Sie ist
  keine rechtliche Freigabe.`
- Findings: `Technical check: N warning(s) | N error(s)` / `Technische Prüfung:
  N Warnung(en) | N Fehler`, plus the same second sentence, then one line per
  finding. Fix errors and run again before you hand over the result.
- If the head holds blocking open points, an open risk or an open breach
  question, the program adds a line: `Still open in the head: N blocking open
  point(s). A technical check does not settle them.` / `Im Datenkopf noch offen:
  N blockierende offene Punkt(e). Eine technische Prüfung klärt sie nicht.`
  An open risk or breach question is named in the same line ("the risk is
  open", "the breach question is open"). Change nothing but the language.
- Program could not run: `Technical check not run: <reason>. The result has
  not been checked for completeness and consistency. This is no legal
  approval.` / `Technische Prüfung nicht durchgeführt: <Grund>. ...`

Never write "approved", "passed" or "freigegeben" in this section.

## 5. What the check program reports

It checks that the head is complete and consistent, never what the law
requires, and it does not read the text below the head. Errors are
contradictions in the head (for example "no breach" next to a recommendation to
notify, or a due time later than 72 hours); warnings are softer. All rules:
`validator/README.md`. The clock and the ENISA arithmetic come from
`scripts/deadline.py` and `scripts/enisa.py`, not from the model.

## 6. Examples (fictional organisations; values are illustrative, not findings)

Full mode, controller, draft:

```markdown
---
format_version: "4.0"
generated_by: breach-sentinel
mode: full
date: 2026-12-19
organisation: Brunnental Versand GmbH
incident: Wrong e-mail attachment with health data
version: 1
status: draft
role: controller
personal_data_breach: confirmed
aware_at: "2026-12-18T17:40+01:00"
aware_basis: "The customer service lead read the recipient's reply on Friday 18 Dec at 17:40; the e-mail itself went out at 15:05, which is not awareness (EDPB 9/2022 para. 34)."
open_points:
  - {text: "The recipient has not yet confirmed that the attachment was deleted unread", blocking: true}
  - {text: "List of the 214 affected customers not yet checked against the attachment", blocking: false}
next_steps:
  - "Ask the recipient in writing to delete the e-mail and confirm (customer service, today)"
  - "Tell the 214 customers now, on their own clock; do not wait for Monday (data protection officer)"
  - "Notify the authority by Monday 21 Dec 17:40 at the latest (data protection officer)"
risk: high_risk
authority: notify
people: inform
authority_name: not_checked
cross_border: national_only
notification_due: "2026-12-21T17:40+01:00"
decision_authority: open
decision_people: open
enisa: {dpc: 4, ei: 0.5, cb: 0.25, se: 2.25, level: medium}
web_research: not_used
---

# Personal data breach: wrong e-mail attachment, Brunnental Versand GmbH

## 1. Recommendation and clock
Recommendation: notify the authority (Art. 33(1)) and tell the 214 customers now
(Art. 34(1)). The 72 hours run out on Monday 21 Dec 2026 at 17:40 (+01:00). Weekends
count. The customers are not told "after the authority": their clock is their own.

## 2. Next steps
1. Written request to the recipient to delete and confirm (customer service, today).
2. Tell the 214 customers now (data protection officer).
3. Notification to the authority, by Monday 21 Dec 17:40 at the latest.

## 3. Open points
- Blocking: the recipient has not confirmed deletion unread.
- Not blocking: the 214 customers are not yet checked against the attachment.

## 4. Decision of the controller
Open. The controller has not decided yet.

## 5. Assessment
Established: a spreadsheet with names and sick-leave notes of 214 customers was
sent to one wrong external address. Assumed: the recipient has not opened it.
Missing: the recipient's confirmation. It is a breach of confidentiality, so a
personal data breach (Art. 4(12)). Health data in the hands of an unknown reader: the
damage is considered likely (EDPB 9/2022 para. 102), so risk and, with the reader
unknown, high risk (Art. 34(1)); in doubt, notify (para. 119). A credible written
confirmation that the file was deleted unread would be a new fact: it could lower the
risk and open the exception in Art. 34(3)(b); until then, tell the people.
ENISA 2013 (an aid, decides nothing): 4 x 0.5 + 0.25 = 2.25, medium.

## 6. Log
- 2026-12-18 15:05 e-mail sent in error (customer service).
- 2026-12-18 17:40 aware (reply from the recipient read by the service lead).
- 2026-12-19 result written; data protection officer informed.

## 7. Sources
GDPR Art. 33, 34 and EDPB Guidelines 9/2022 paras 31, 34, 102, 119, read in the official text, 21 Dec 2026.

## 8. Not checked
Which German state authority is competent was not checked; ask the authority.

## 9. Technical check (no legal approval)
Technical check: no findings in the data head
It checks the data head only, for completeness and consistency, not the text below it and not the law. It is no legal approval.
Still open in the head: 1 blocking open point(s). A technical check does not settle them.
```

Emergency mode, controller, provisional notification:

```markdown
---
format_version: "4.0"
generated_by: breach-sentinel
mode: emergency
date: 2026-12-20
organisation: Seeblick Hotels AG
incident: Ransomware on the booking server
version: 1
status: draft
role: controller
personal_data_breach: confirmed
aware_at: "2026-12-19T08:30+01:00"
aware_basis: "The security team confirmed the attack on 19 Dec at 08:30 (reasonable certainty, EDPB 9/2022 para. 31). The first alert on 18 Dec 09:00 started the check and is not awareness by itself (para. 34)."
open_points:
  - {text: "Which data the attackers copied is not known yet", blocking: true}
next_steps:
  - "Send the provisional notification today (data protection officer)"
  - "Complete it in stages as the forensic report arrives (Art. 33(4))"
risk: open
authority: notify
people: open
authority_name: not_checked
cross_border: open
notification_due: "2026-12-22T08:30+01:00"
notified_at: "2026-12-20T16:10+01:00"
decision_authority: notify
decision_people: open
decided_by: Dr. Lena Vogt, managing director
decided_on: 2026-12-20
---

# Emergency: ransomware on the booking server, Seeblick Hotels AG

## 1. Recommendation and clock
Notify now, provisionally (Art. 33(4)). The 72 hours from 19 Dec 08:30 end on Tuesday
22 Dec 08:30 (+01:00); about 40 hours left at 16:10 on 20 Dec.

## 2. Next steps
1. Provisional notification sent 20 Dec 16:10 (done).
2. Complete it in stages as the forensic report arrives.
3. Decide on the people as soon as it is clear which data was copied.

## 3. Open points
Blocking: which data was copied.

## 4. Decision of the controller
Notify provisionally: decided by Dr. Lena Vogt on 20 Dec. People: open.

## 5. Assessment
Same legal test as the full assessment: a breach of availability and probably confidentiality.
Risk is open until the forensic result; in doubt, notify (EDPB 9/2022, para. 119).

## 6. Log
- 2026-12-18 09:00 first alert; check begins. 2026-12-19 08:30 attack confirmed. 2026-12-20 16:10 provisional notification.

## 7. Sources
GDPR Art. 33(1), 33(4), read in the official text, 21 Dec 2026.

## 8. Not checked
Which authority is competent; whether the case is cross-border.

## 9. Technical check (no legal approval)
Technical check: no findings in the data head
It checks the data head only, for completeness and consistency, not the text below it and not the law. It is no legal approval.
Still open in the head: 1 blocking open point(s) and the risk is open. A technical check does not settle them.
```

A German head, shortened (the free text is in the language of the request; field
names and code values stay English):

```yaml
---
format_version: "4.0"
generated_by: breach-sentinel
mode: full
date: 2026-12-19
organisation: Brunnental Versand GmbH
incident: Falscher E-Mail-Anhang mit Gesundheitsdaten
version: 1
status: draft
role: controller
personal_data_breach: confirmed
aware_at: "2026-12-18T17:40+01:00"
aware_basis: "Die Kundenbetreuung hat die Antwort des Empfängers am Freitag, 18.12., um 17:40 Uhr gelesen; die Mail selbst ging um 15:05 Uhr raus (das ist noch keine Kenntnis)."
open_points:
  - {text: "Der Empfänger hat noch nicht bestätigt, dass er die Datei ungelesen gelöscht hat", blocking: true}
next_steps:
  - "Empfänger schriftlich um Löschung und Bestätigung bitten (Kundenbetreuung, heute)"
---
```
