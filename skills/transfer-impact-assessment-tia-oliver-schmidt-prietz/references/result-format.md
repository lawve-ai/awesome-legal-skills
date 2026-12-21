# Result format (tia, format 2.0)

The skill writes **one result file** per transfer (one exporter, one importer, one country): Markdown, with a
short data head (YAML between two `---` lines) at the very top, then the twelve sections below in this fixed
order. Several transfers: several files and one short overview table in the chat. A check program reads the
head. Schema: `references/tia-result-schema.json`. File name: `tia-result-<date>-<short name>.md`.

**The check program writes the head as JSON beside the result in every run** (`--emit-json`). The JSON is made
by the program from the Markdown head, never by hand, so there is one source.

## Contents
1. Words used; 2. The head; 3. The twelve sections (English and German headings); 4. The technical-check
section: exact wording; 5. What the check program reports; 6. Examples (fictional)

## 1. Words used

- **Mode**: `question` (one legal question, a short answer with source and pinpoint, no interview; the head
  holds only `format_version`, `generated_by`, `mode`, `date` and optionally `web_research`) or `assessment`
  (one transfer).
- **Path**: the first gate that answers the case decides. `no_transfer` (not a transfer under EDPB Guidelines
  05/2021), `adequacy` (adequacy decision for this country and this recipient), `art46` (an Art. 46 tool: the full
  assessment of law and practice), `art49` (a derogation, interpreted restrictively), `open` (not yet known).
- **Status**: `draft` (a blocking open point exists, or the path or recommendation is open), `ready_for_decision`
  (nothing blocking is open, the exporter has not decided), `decided` (decision, name and date filled in).
- **Recommendation** is the skill's proposal: `proceed`, `proceed_with_conditions`, `redesign`, `do_not_transfer`,
  `not_applicable` (only with path `no_transfer`), `open`. Never "approved". The skill proposes, the exporter
  decides. **Decision** (`decision`) is the exporter's.
- **Stop**: something to do before the transfer starts; until it is done the transfer is suspended.
- **Open point**: a missing fact, `blocking: true` or `false`. It is blocking if the missing fact could change
  the path, the tool or the recommendation. Unknown facts are asked in one round, never assumed.
- **Departure**: a professional's reasoned decision to go against the skill's advice (SCCs although the importer
  is itself subject to the GDPR; Art. 49(1)(b), (c) or (e) for an ongoing transfer). It names the point, the
  person, the reason and the remaining risk, and it never hides the open point. **Only a named person's decision is a
  departure; the wish of the parties is none.** Not decided yet: keep `mechanism: sccs`, status `draft`, recommendation
  `open` or `redesign`, no `departure`, and a blocking open point with topic `importer_subject_to_gdpr`.

## 2. The head

Rules of writing:
- Field names and code values are English, also in a German result. All free text in the head (open points,
  stops, reasons) and the title are in the language of the request. Put text that contains a colon in double quotes.
  Plain German register: neutral or "Sie", "du" only if the user writes "du".
- Dates are `YYYY-MM-DD`. Code values are never `yes` or `no` (a YAML reader turns them into true and false).
- Write only the fields that apply; an unknown field is an error. No score decides anything. A text field that is
  empty or holds only spaces is refused (every required or counted text: names, reasons, open points, stops, measures).
- What the user did not say is "not stated" or an open point, never "none".
- `country` is the ISO 3166-1 alpha-2 code, two capital letters (`US`, `IN`, `BR`). A region, a state or a city goes
  in `country_detail` ("US" and `country_detail: California`, not "United States (California)").

| Field | Allowed values | Needed | Meaning |
|---|---|---|---|
| `format_version` | `"2.0"` | all | format of this head |
| `generated_by` | text | all | the skill that wrote it |
| `mode` | `question` / `assessment` | all | what was asked |
| `date` | date | all | date of this result; the check program measures expiry and the age of the adequacy list against it |
| `web_research` | `not_used` / `used_with_consent` | opt | whether the web was used, and only with consent |
| `version` | whole number from 1 | assessment | version of this result |
| `replaces` | text | opt | file name of the earlier result this one replaces |
| `status` | `draft` / `ready_for_decision` / `decided` | assessment | see section 1 |
| `exporter`, `importer` | text | assessment | who sends, who receives |
| `exporter_role`, `importer_role` | `controller` / `processor` / `unknown` | assessment | their roles for this processing; `unknown` only in a draft, with an open point |
| `recipient_kind` | `country` / `international_organisation` | opt | default `country`; the second only for a recipient that is no country (European Patent Organisation): then no `country`, but `country_detail` |
| `country`, `country_detail` | ISO alpha-2; text | country needed unless international organisation | the importer's country; free text for region or organisation |
| `chapter_v_applies` | `applies` / `does_not_apply` / `open` | assessment | the three criteria of EDPB Guidelines 05/2021 |
| `path` | `no_transfer` / `adequacy` / `art46` / `art49` / `open` | assessment | see section 1 |
| `mechanism` | `adequacy` / `sccs` / `bcrs` / `ad_hoc` / `code_of_conduct` / `certification` / `art49` / `unknown` | with a path other than `no_transfer`, `open` | the tool; `adequacy` with path `adequacy`, `art49` with path `art49`, one of the five Art. 46 tools with path `art46` (`unknown` only in a draft, when no tool is named yet) |
| `adequacy_decision` | id from `references/adequacy.json` | path `adequacy` | the decision relied on (`br`, `us`, `gb`, `epo` ...) |
| `recipient_in_scope` | `in_scope` / `out_of_scope` / `unknown` | path `adequacy` | whether this recipient is inside the scope of that decision |
| `dpf_status` | `certified` / `not_certified` / `unknown` | opt, US only | certification under the EU-US Data Privacy Framework; needed for the US adequacy path |
| `importer_subject_to_gdpr` | `subject` / `not_subject` / `unknown` | path `art46` | whether the importer is itself subject to the GDPR for this processing (Art. 3(2)); always asked |
| `scc_set`, `scc_module` | text (`2021/914`); `1` to `4` or `unknown` | mechanism `sccs` | the set and the module of the standard contractual clauses; the module must fit the roles (1 controller to controller, 2 controller to processor, 3 processor to processor, 4 processor to controller); `unknown` only in a draft, with an open point |
| `art49_letter` | `a` to `g` / `compelling` / `unknown` | path `art49` | the ground of Art. 49(1) first subparagraph, or the compelling-interests route (second subparagraph) |
| `frequency` | `occasional` / `ongoing` / `unknown` | path `art49` | how often the transfer happens; `unknown` is treated like `ongoing` for (b), (c), (e) |
| `access_in_clear` | `in_clear` / `not_in_clear` / `unknown` | path `art46` | whether the importer works with the data in the clear (EDPB 01/2020 Annex 2 use cases 6 and 7) |
| `onward_transfers` | `planned` / `none` / `unknown` | path `art46` | whether the importer passes the data on to a third country |
| `law_practice_conclusion` | `no_problem_found` / `no_reason_to_believe` / `measures_needed` / `no_measure_works` / `not_required` / `open` | path `art46` | the outcome of the assessment (EDPB 01/2020 paras 43.1 to 43.3, 49), or open. `no_problem_found`: nothing impinges on the tool, it stands alone, no measures, no report (never from law "not checked"). `no_reason_to_believe`: needs the detailed report in section 6. Measures named next to either give a warning (are they voluntary?). `not_required`: only SCCs Module 4 where the EU processor merely sends back the data it received from its third-country controller; Section III does not apply (Decision 2021/914, recital 16; Q&A 44) |
| `measures` | list of `{name, in_place}` (may be empty) | opt | the measures relied on and whether each is in place |
| `recommendation` | see section 1 | assessment | the skill's proposal |
| `stops` | list of short texts (may be empty) | assessment | what must be done before the transfer starts |
| `open_points` | list of `{text, blocking, topic}` (may be empty; `topic` optional: `importer_subject_to_gdpr` or `other`) | assessment | the open points; the topic marks the point that SCCs are used for an importer under the GDPR |
| `departure` | `{point, name, reason, remaining_risk}`, point `importer_subject_to_gdpr` / `art49_ongoing` | opt | the recorded departure (section 1) |
| `decision` | as the recommendation, without `open` | opt (needed with `decided`) | what the exporter decided; only with status `decided` |
| `decided_by`, `decided_on` | text; date | opt (needed with `decided`) | who and when; `decided_on` is not later than `date` |
| `deviation_reason` | text | opt (needed when the decision differs from the recommendation) | why |
| `review_date` | date | all paths except `no_transfer` | when the result is looked at again; after `date`, and for adequacy before the decision ends |

Things the check program refuses (all rules in plain words in `validator/README.md`): a country that is no ISO
code; Chapter V "applies" with an EU/EEA country; "no transfer" next to a tool or a recommendation to proceed; an
adequacy decision that is not in the list, belongs to another country, has expired at the result date, or whose
scope does not cover the recipient; SCCs for an importer under the GDPR without a recorded departure; any set other
than 2021/914; Art. 49(1)(b), (c) or (e) for an ongoing transfer without a recorded departure; "compelling
interests" for an ongoing transfer; an unknown or open answer with no open point; a recommendation to proceed where
no measure works, where a measure is not in place (plain `proceed`) or where stops remain (plain `proceed`); a
blocking open point, or any `unknown` or `open` value, with a status other than `draft`; a recommendation to proceed (also
in a draft) while the path, Chapter V, the conclusion, the scope, the Art. 49 letter or the tool is open, or a plain `proceed`
with a blocking open point; a module that does not fit the roles; `not_required` with anything but SCCs Module 4; a decision
with a status other than `decided`, dated later than the result, or against the recommendation without a reason; no transfer
with a decision other than `not_applicable`; Art. 49(1)(b), (c) or (e) with `unknown` frequency, or a decision to go ahead on
an ongoing transfer, without a departure; a review date that is not after the date. Only warnings: measures named next to
`no_reason_to_believe` or `no_problem_found` (voluntary measures are lawful; the program asks whether the transfer relies on
them); a decision that goes further than the recommendation, or goes ahead although no measure works or a measure is not in
place; a review date after the end of the adequacy decision.

## 3. The twelve sections

Always in this order, in the language of the request. In `question` mode the result is short: the answer with
source and pinpoint, sources, not checked and the technical check; no data head beyond the four fields.

| # | English | Deutsch | Content |
|---|---|---|---|
| 1 | Recommendation and stops | Empfehlung und Stopps | first sentence: may the transfer start, yes or not yet, and why (with recommendation `open`: "Do not start yet: ..." / "Noch nicht übermitteln: ...", and what settles it); if the country's law is "not checked", the next step: "I can research the official texts if you agree, or counsel in that country does, by <date>"; then every stop (what must happen before the transfer starts); then one line "This answers the transfer question only" / "Dies beantwortet nur die Übermittlungsfrage", and one line for each duty known to be unmet before the start (processor contract, legal basis, special categories, impact assessment; SCC Modules 2 and 3 already cover Art. 28(3), (4), so no separate processor contract there) |
| 2 | Open points | Offene Punkte | each, marked blocking or not |
| 3 | Decision of the exporter | Entscheidung des Datenexporteurs | decision, who, when, reason for a deviation; a recorded departure with its remaining risk |
| 4 | The transfer (facts) | Die Übermittlung (Fakten) | exporter, importer, country, data, purpose, frequency; what is established, assumed, missing |
| 5 | Basis (path, tool, scope) | Grundlage (Weg, Instrument, Reichweite) | the gate that decided, the tool, its scope; for adequacy the decision, scope, expiry or review |
| 6 | Law and practice of the country (`art46` only) | Recht und Praxis des Landes (nur `art46`) | the assessment and the conclusion; the detailed report for `no_reason_to_believe` |
| 7 | Measures | Maßnahmen | each measure, whether it is in place; when none works, say so |
| 8 | What else to update | Was sonst anzupassen ist | tell the people (Art. 13(1)(f), 14(1)(f), 15(2)); the record (Art. 30(1)(e), 30(2)(c)); the processor only on instructions (Art. 28(3)(a)); for Art. 49(1) second subparagraph also inform the authority and the people, and document it in the record (Art. 49(6)) |
| 9 | Review | Überprüfung | the review date and what would bring it forward |
| 10 | Sources | Quellen | each source with pinpoint and the date it was read |
| 11 | Not checked | Nicht geprüft | what was not checked, and why |
| 12 | Technical check (no legal approval) | Technische Prüfung (keine rechtliche Freigabe) | exact wording in section 4 |

## 4. The technical-check section: exact wording

Run the check program (`--emit-json` writes the JSON beside the result). English result: copy its lines. German
result: write the German lines below with the program's numbers, not the English ones. Do not reword them:

- No findings: `Technical check: no findings in the data head` / `Technische Prüfung: keine Befunde im Datenkopf`,
  then `It checks the data head only, for completeness and consistency, not the text below it and not the law. It
  is no legal approval.` / `Sie prüft nur den Datenkopf auf Vollständigkeit und Widerspruchsfreiheit, nicht den
  Text darunter und nicht das Recht. Sie ist keine rechtliche Freigabe.`
- Findings: `Technical check: N warning(s) | N error(s)` / `Technische Prüfung: N Warnung(en) | N Fehler`, plus
  the same second sentence, then one line per finding. Fix errors and run again before you hand over the result.
- If the head holds blocking open points, stops or an open recommendation, the program adds a line: `Still open in
  the head: N blocking open point(s) and N stop(s) before the transfer and the recommendation is open. A technical
  check does not settle them.` / `Im Datenkopf noch offen: N blockierende offene Punkt(e) und N Stopp(s) vor dem
  Transfer und die Empfehlung ist offen. Eine technische Prüfung klärt sie nicht.` Only the parts that apply
  appear. Change nothing but the language.
- Program could not run: `Technical check not run: <reason>. The result has not been checked for completeness and
  consistency. This is no legal approval.` / `Technische Prüfung nicht durchgeführt: <Grund>. Das Ergebnis wurde
  nicht auf Vollständigkeit und Widerspruchsfreiheit geprüft. Das ist keine rechtliche Freigabe.`

Never write "approved", "passed" or "freigegeben" in this section.

## 5. What the check program reports

It checks that the head is complete and consistent, never what the law requires in the case, and it does not read
the text below the head. Errors are contradictions in the head; warnings are softer. It also reads
`references/adequacy.json` (the list of adequacy decisions) for the adequacy rules. A result written in the old
format (a version 1.x sidecar) is not checked: the program says it is the old format and that it is usable as
starting material for a new result.

## 6. Examples (fictional organisations; values are illustrative, not findings)

A short German result (draft, Art. 46 path, two blocking open points):

```markdown
---
format_version: "2.0"
generated_by: tia
mode: assessment
date: 2026-12-21
version: 1
status: draft
exporter: Brunnental Versand GmbH
exporter_role: controller
importer: Kaveri Support Services Pvt Ltd
importer_role: processor
country: IN
country_detail: Bengaluru
chapter_v_applies: applies
importer_subject_to_gdpr: not_subject
path: art46
mechanism: sccs
scc_set: 2021/914
scc_module: 2
access_in_clear: in_clear
onward_transfers: unknown
law_practice_conclusion: open
measures: []
recommendation: open
stops:
  - Zugriff erst freigeben, wenn die Lage zu Weitergaben und zum Recht in Indien geklärt ist
open_points:
  - {text: "Gibt der Importeur Daten an Unterauftragnehmer außerhalb der EU weiter? Der Importeur hat noch nicht geantwortet.", blocking: true}
  - {text: "Das Recht Indiens zum Behördenzugriff ist noch nicht bewertet.", blocking: true}
review_date: 2027-03-21
web_research: not_used
---

# Übermittlung nach Indien: Support-Team, Brunnental Versand GmbH

## 1. Empfehlung und Stopps
Noch keine Empfehlung (offen). Der Zugriff des Support-Teams auf Kundendaten im Klartext darf nicht beginnen, bevor die zwei blockierenden Punkte geklärt sind.
Stopp: Zugriff erst freigeben, wenn die Lage zu Weitergaben und zum Recht in Indien geklärt ist.
Dies beantwortet nur die Übermittlungsfrage.

## 2. Offene Punkte
- Blockierend: Weitergaben an Unterauftragnehmer außerhalb der EU.
- Blockierend: Recht Indiens zum Behördenzugriff.

## 3. Entscheidung des Datenexporteurs
Offen. Der Datenexporteur hat noch nicht entschieden.

## 4. Die Übermittlung (Fakten)
Das Support-Team von Kaveri Support Services in Bengaluru greift per Fernzugriff auf Kundenstammdaten und Bestellhistorien zu (angegeben, nicht geprüft). Die Daten liegen für das Team im Klartext vor.

## 5. Grundlage (Weg, Instrument, Reichweite)
Indien hat keinen Angemessenheitsbeschluss. Weg: Art. 46, Standardvertragsklauseln 2021/914, Modul 2 (Verantwortlicher an Auftragsverarbeiter). Der Importeur unterliegt nach den Angaben nicht selbst der DSGVO (Art. 3(2)).

## 6. Recht und Praxis des Landes
Noch nicht bewertet.

## 7. Maßnahmen
Noch keine benannt. Bei Zugriff im Klartext sieht der EDSA in Anhang 2, Fälle 6 und 7, keine wirksame technische Maßnahme vor, wenn der Zugriff auf die Daten nach dem Recht des Landes über das Notwendige und Verhältnismäßige hinausgeht und in der Praxis angewendet wird.

## 8. Was sonst anzupassen ist
Information der Betroffenen (Art. 13(1)(f), 14(1)(f)), Verzeichnis (Art. 30(1)(e)), Weisungsbindung des Auftragsverarbeiters (Art. 28(3)(a)).

## 9. Überprüfung
Wieder ansehen bis 21.03.2027 oder früher bei neuer Rechtslage.

## 10. Quellen
DSGVO Art. 44 bis 46; Durchführungsbeschluss (EU) 2021/914; EDSA-Empfehlungen 01/2020 Rn. 43.3 und Anhang 2; gelesen am 21.12.2026.

## 11. Nicht geprüft
Das indische Recht zum Behördenzugriff; die Angaben des Importeurs zu Unterauftragnehmern.

## 12. Technische Prüfung (keine rechtliche Freigabe)
Technische Prüfung: keine Befunde im Datenkopf
Sie prüft nur den Datenkopf auf Vollständigkeit und Widerspruchsfreiheit, nicht den Text darunter und nicht das Recht. Sie ist keine rechtliche Freigabe.
Im Datenkopf noch offen: 2 blockierende offene Punkt(e) und 1 Stopp(s) vor dem Transfer und die Empfehlung ist offen. Eine technische Prüfung klärt sie nicht.
```

An English head (adequacy path, Brazil):

```markdown
---
format_version: "2.0"
generated_by: tia
mode: assessment
date: 2026-12-21
version: 1
status: ready_for_decision
exporter: Brunnental Versand GmbH
exporter_role: controller
importer: Rio Folha Servicos Ltda
importer_role: processor
country: BR
chapter_v_applies: applies
path: adequacy
mechanism: adequacy
adequacy_decision: br
recipient_in_scope: in_scope
recommendation: proceed
stops: []
open_points: []
review_date: 2027-06-21
web_research: not_used
---

# Transfer to Brazil: payroll provider, Brunnental Versand GmbH
```
