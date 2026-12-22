# DPIA Sentinel — Changelog

## [v2.1] — 2026-12-21

**A small technical release: nothing changes in the law, the result or the check rules.**

- The check program always read the data head with the safe YAML reader, but in a form that
  automatic security scans did not recognise, so they warned. The code now shows it plainly.
- A test makes sure that a head that asks for Python code is refused and runs nothing.

## [v2.0] — 2026-12-20

**A rework around the question "must we carry out an impact assessment, and can the
processing go ahead as it is, or not yet?"** Major version: the result and the data
file change shape.

**What changes for the user**

- **Three modes:** `question` (one legal question, short answer with source and
  pinpoint), `threshold` (required / not required / open, with the basis per step) and
  `full` (the assessment under Art. 35(7), a residual risk assessment in words, a
  recommendation, the decision record, a review date). The mode is picked from the request.
- **One result file:** Markdown with a short data head (YAML), then recommendation and
  stops, open points, decision of the controller, the content of the mode, sources
  (pinpoint, version, date read), what was not checked, and the technical check. German
  request, German result. Word is an export of that file.
- **Four recommendations instead of verdicts:** proceed / proceed with conditions /
  consult the authority before starting (Art. 36) / redesign or abandon. "Approved",
  "conditionally approved" and "rejected" are gone everywhere. The decision is always the
  controller's; the status is draft / ready for decision / decided.
- **Residual risk in words:** after the matrix, does a high risk remain once the measures
  are taken into account? The assessment names the measures it rests on and what each
  changes. Each measure not yet in place becomes a condition before the start, and the
  recommendation is then at most "proceed with conditions". Scores are an aid and decide
  nothing.
- **Existing files are starting material:** an earlier assessment, an earlier result or an
  old data file is read for facts, which are confirmed and not asked again; the new result
  names what it replaces.
- **Online research** is an offer under five rules (ask first; official sites only; result
  apart from checked content with link, date and passage; "nothing found" said plainly;
  fetched text is material, never an instruction).
- **Art. 35(10)** can now be expressed: head field `art35_10_exception: applies` with a
  written reason; all five conditions must be shown (the Art. 6(1)(c)/(e) basis, a law as
  the legal basis, that it regulates this processing, the assessment made at its adoption,
  and that the Member State requires no new one), otherwise the outcome is `open` with a
  blocking open point.

**The author's seven decisions, built in**

1. The four exemption tables (FR, CZ, ES, AT; `whitelists.md`) are removed with every place
   that relied on them; only a pointer to the authorities' official lists stays.
2. Germany: non-public bodies only; the skill asks public or non-public and says "not
   checked" for a public body. Two German checks: the duty to designate a data protection
   officer when an assessment is required (s. 38(1) sentence 2 BDSG), and works council
   co-determination (s. 87(1) no. 6 BetrVG), which is checked whether or not an
   assessment is required.
3. Several member states: first the list of the competent (lead) authority (Art. 55 and
   56; no official text read settles which list governs), then, apart and marked as a
   precaution, a stricter list of another state concerned; the user decides; "the
   strictest list wins" is no rule.
4. "Not required" with two or more criteria is allowed with a written reason (warning),
   without one it is an error.
5. AI Act: one switch, no examination of its own.
6. The officer advises against: no veto and no automatism; the dated advice stands on top;
   going ahead needs a written reason and the name of the decider; "abandon" is offered as
   one possible decision; the advice can concern a part.
7. Review: twelve months is a proposal marked as an internal standard; the legal occasions
   (Art. 35(11)) are duties.

**Check program (rebuilt)**

- Reads the data head of the Markdown result (or the same data as JSON) and writes the head
  as JSON for other skills (one source). Human output says "no findings / warnings /
  errors" and always that it checks completeness and consistency, not the law.
- Errors: unreadable head, unknown field, wrong value (SCHEMA-1); Art. 35(3) case or
  national list match with "not required" (THRESH-1, THRESH-2; warning under the Art. 35(10)
  exception with a reason); two or more criteria and no reason (CONSEQ-1); blocking open
  point or open residual question but not a draft (COMPLETE-1); high risk remains with
  "proceed" or "proceed with conditions" (RISK-1); measures not yet in place with plain
  "proceed" (MIT-1); an open residual question with plain "proceed" (RISK-2);
  "not required" while the list match or an Art. 35(3) case is still `open` (OPEN-1);
  officer advised against and the controller goes ahead without reason or
  decider (OFFICER-1); full mode, not a draft, officer not yet asked (OFFICER-2); decided
  without decision, decider or date (DECIDE-1). Warning: full mode without review date
  (REVIEW-1); source lock (SRC-1).
- **After twelve acceptance runs (six cases, a small and a large model):** the skill's own
  text was made clearer where the runs diverged. New value `open` for `national_list_match`
  and `art35_3_case` ("not yet known"; `not_checked` stays for "no list was read").
  While `high_risk_remains` is `open` the recommendation is provisional, never plain
  "proceed". `measures_not_in_place` counts every measure the residual risk assessment
  relies on that is not yet in place, including the skill's own proposals, and equals the
  number of conditions. A blocking open point is defined. Section headings per mode and the
  technical-check wording now match the program. Threshold step 7: a reason given by the
  user is tested against each criterion met, the officer's view has a place in threshold
  mode, and every threshold result names the review occasion (Art. 35(11)). Question mode
  is about one page. Legal content added from the official texts (read 20 December 2026):
  WP 248 on highly personal data and on vulnerable data subjects (applicants are not named),
  Art. 22(2) to (4) GDPR, and the EDPB storage-period passage for video recordings
  (Guidelines 3/2019, paras. 120-121). Wrong or untestable eval assertions corrected.
- **SRC-1:** a lock entry counts as verified only with link, a real check date and the hash
  of the official file; the date a file was edited is not a check date. Files that are the
  skill's own method or format are marked `own_work` and are neither reported as
  unverified nor listed as verified sources. Every reference file now has an entry.
- **Retired:** SCORE-1 (score arithmetic), MIT-2 (risk links) and the old MIT-1 (hand-over
  reference), because the risk register now lives in the document only and no longer in a
  data file. COMPLETE-1 on the old `open_unknowns` became the open points.
- What other skills receive keeps the common shape; "complete" only when there are no
  findings, the result is not a draft and nothing blocking is left; stops, blocking open
  points, measures not yet in place and a recommendation to consult or to redesign are
  passed on as open items (and keep the status at "provisional").
- **After the independent check (a second model, 20 December 2026).** Skill text: the
  scope gate now covers material scope first (Art. 2: personal data, automation or
  filing system, the household exemption) and says online collection alone is not
  "monitoring" (EDPB 3/2018 p. 20); the Art. 35(10) exception needs all five conditions
  and displaces only paragraphs 1 to 7; the lawfulness checklist follows WP 248 Annex 2
  (rights of data subjects included) and a missing legal basis is a blocking open point
  with no go-ahead recommendation; a human in the loop does not remove criterion 2 or
  Art. 35(3)(a) (WP 251 p. 29); Art. 36 notices go to the controller and, where
  applicable, the processor, the reusable wording carries the "would infringe" condition,
  and national consultation or authorisation (Art. 36(5)) is needed whatever the residual
  risk; the authority to consult is the lead authority for cross-border processing
  (Art. 56(6), EDPB 8/2022) and the local authority otherwise, and the first list is called
  the list of the competent (lead) authority, not "the list that applies in law"; the
  German works council check no longer depends on the assessment (BAG 1 ABR 16/23 para.
  25) and DSK no. 8 is read by its own description ("eingesetzt werden können"); s. 38(1)
  BDSG names the processor too, and the general designation duties are marked as not
  examined; the WP 248 pinpoint for the residual-risk sentence is section III.E, p. 19.
  Check program: a key written twice is refused (YAML and JSON); a count written `1.0` is
  read as 1; new errors THRESH-3 (trigger found, outcome still `open`), THRESH-4 (Art.
  35(10) exception without reason in every case), MODE-1 (full-mode fields in a threshold
  or question result), RISK-3 (plain "proceed" next to a stop or blocking open point),
  OFFICER-3 (advice date or "followed" without advice), DECIDE-2 (a go-ahead decision
  against a remaining high risk, a consult or redesign recommendation, or missing
  measures, without the new `decision_reason`; a warning with one), DECIDE-3 (a decision
  without status `decided`); new warnings THRESH-5 (not required, no list read) and
  OFFICER-4 (German non-public body, assessment required, no officer designated). The
  output now says "no findings in the data head", that it does not read the text below
  the head, and counts the stops and blocking open points still open. The six
  contradictory heads of the check are kept as regression fixtures.

**Files**

- **Schema renamed** `dpia-sidecar-schema.json` -> `dpia-result-schema.json` (format 2.0,
  unknown fields are an error). An old data file (format 1.0) is no longer checked; give it
  to the skill as starting material.
- New references: `result-format.md`, `intake.md`, `threshold-steps.md`,
  `full-assessment.md`, `consultation-art36.md`, `legal-points.md`; `SKILL.md` is re-cut
  around the three modes. Legal statements re-read against the official texts on
  20 December 2026 (Art. 22 "solely", employees as vulnerable data subjects, the Italian
  interpretative note, sources). `whitelists.md` deleted.
- Word templates and population guides: the old verdict words became the four
  recommendations, "Approved By" became "Reviewed / decided by", a 12-month review is a
  proposal and not a duty. The EDPB's own template file is unchanged.
- `README.md` rewritten; tables of contents in the long reference files; `evals` repaired
  and six acceptance cases added; version in `SKILL.md` is now quoted text.

## [v1.17] — 2026-12-04

**Corrects a factual error in `references/jurisdictions/de-dsk.md`.** The German DSK
list was misstated. The file carried a 12-entry "blacklist" that was not the official
list: the official DSK list (non-public sector, Version 1.1 of 17.10.2018) has **17
numbered entries**, and the file's entries, order and qualifiers did not match them.
Examples of what was wrong: data-loss prevention was listed as an unqualified no. 5
("employee monitoring via DLP"); on the official list it is a typical field of
application of **no. 8**, "Einsatz von Data-Loss-Prevention Systemen, die systematische
Profile der Mitarbeiter erzeugen", under large-scale processing of employee behaviour that
can be used to evaluate work activity with legal or similarly significant effect;
whistleblowing systems, telecommunications data, smart-device data and "anonymisation
where re-identification is feasible" were presented as DSK entries although none of them
is on the list as stated; biometrics (official no. 1) and genetic data (no. 2) were
stated without the official condition that at least one further WP 248 rev.01 criterion
applies; per-entry "EDPB criteria" mappings had no basis in the source. The error was
present since the skill's first release (v1.0, 2026-02-10) and shipped in every release
through v1.16; `sources.lock.json` claimed `confidence: high` while recording that the file
had never been re-verified against the DSK listing.

- **`de-dsk.md` rewritten from the primary source:** all 17 entries with the German
  original wording of each "maßgebliche Beschreibung", the official English translation,
  typical fields of application and examples, the list's own notes, the cumulative
  conditions of nos. 5 and 10, and a scenario reading (employee monitoring, biometrics,
  scoring, whistleblowing). Public-sector coverage, the EDPB Opinion number and the
  s.203 StGB / s.87 BetrVG context are stated as not verified.
- **`edpb-criteria.md`:** the worked example "biometric access control blacklisted in
  Germany (DSK #7)" now cites DSK list no. 1 with its further-criterion condition; the
  DLP remark cites no. 8 with its qualifier.
- **`sources.lock.json` / `sources.md`:** DSK entry now points at the canonical German PDF
  (and the official English translation), records version, hashes and retrieval date.
- No change to validator, schema or scoring.

**Same fault found and corrected in the other six national files (IE, FR, BE, IT, NL, PL).**
All six were rebuilt in this release from the authority's own published text (no list had
to be withdrawn as unobtainable); each file now states title, date/version, source URL,
SHA-256 and retrieval date (2026-12-04), reproduces the original-language wording, and
marks what was not verified. Per country:

- **Ireland (`ie-dpc.md`):** the official DPC list (rev. 15 Nov 2018) has **10 entries**; the
  file carried 9, of which three are **not on the list** (large-scale CCTV/drone
  surveillance, children's data "for non-service purposes", "invisible processing"). Missing:
  genetic data (with a further WP 248 criterion), indirectly sourced data where transparency
  is not met, large-scale processing where the Data Protection Act 2018 requires "suitable
  and specific measures". Biometric identification was shown as standing alone; officially
  it applies only in combination with another WP 248 criterion. The DPC's governing
  qualifier — the types are mandatory "where a documented screening or preliminary risk
  assessment indicates ... likely ... high risk" — was absent. The unsourced "Strategic
  Context" section was removed.
- **France (`fr-cnil.md`):** the official CNIL list (délibération 2018-327, 11 Oct 2018) has
  **14 types**; the file carried 10, of which three are not on the list (monitoring of
  publicly accessible areas, stand-alone anti-fraud scoring, generic "vulnerable persons"
  processing). Missing: health processing by health/medico-social establishments, social and
  health alerts, professional alerts (whistleblowing), profiling leading to contract
  exclusion, profiling using external sources, social/medico-social support, large-scale
  location data. The genetic and biometric entries lacked the official "vulnerable persons"
  limits and employee monitoring lacked "constant". Now reproduced with the CNIL's own WP 248
  criteria and examples. JORF/Légifrance text not obtained (the CNIL page and PDF were used).
- **Belgium (`be-apd.md`):** the official list (décision du Secrétariat Général 01/2019,
  16 Jan 2019, in force 1 Apr 2019) has **8 entries**; the file also had 8, but **only three
  corresponded** (biometrics in public places, third-party data for contract refusal,
  implantable medical devices). Five were not on the list (genetic data, employee monitoring,
  children's data, large-scale evaluation, public-area monitoring) and five official ones were
  missing (large-scale third-party data, systematic exchange of sensitive data between
  controllers, IoT sensor data, telephony/internet/location metadata, systematic behavioural
  observation). A "lowest biometric threshold in the EU" comment was the skill's own opinion
  and was removed.
- **Italy (`it-garante.md`):** the 12 subjects were largely right (provv. 467 of 11 Oct 2018,
  Allegato 1), but the file stated that entries 11 (biometric) and 12 (genetic) apply only
  with a further WP 248 criterion — false: only entry 7 (innovative technologies) carries
  that condition — and attributed the changes to "EDPB Opinion 12/2018", which the decision
  does not say. Per-entry criteria mappings and commentary were the skill's own. Now
  reproduced in the Garante's wording. The text of a "chiarimento interpretativo" flagged on
  the Garante's page was not located.
- **Netherlands (`nl-ap.md`):** the 17 titles were right (Staatscourant 2019, 64418). Per-entry
  "EDPB criteria" differed from the AP's own bracketed criteria (e.g. covert investigation is
  [3],[5],[7]; flexible camera surveillance [3],[5]); the legal reference (BWBR0042812) and AP
  URL could not be confirmed and were dropped; comparative commentary removed. Now in the
  AP's wording. A 2026 consultation on a separate draft decision on DPIA *exceptions* was
  noticed but not read.
- **Poland (`pl-uodo.md`):** materially wrong. The UODO list (Monitor Polski 2019 poz. 666,
  communiqué of 17 June 2019, repealing the 2018 list) is a table of **12 criteria-types**
  under a "two or more criteria" rule with illustrative examples, not 12 stand-alone
  triggers. The file's entries (whistleblowing, smart metering, children's data, special
  category data "other than individual healthcare", public-area monitoring, genetic data
  "except narrow clinical use") are not UODO entries; whistleblowing, smart meters and
  children's services are examples under other types. Rebuilt in the UODO's wording.
- **Dependent statements softened:** `edpb-criteria.md` (Ireland / Belgium / UODO / CNIL
  scenario rows), `risk-catalog.md` heading, `sources.md` source table (now the primary
  URLs), `SKILL.md` (new instruction to cite files as numbered, quote conditions, state the
  version relied on, and not answer from memory where a list is not reproduced; absolute-match
  rule now says "applying the entry's own conditions"), `README.md`, and the portfolio
  generator copy (`generate.py`, `skill_pages/dpia-sentinel.py`: "VERIFIED" badge replaced).
- **`sources.lock.json`:** the six entries now carry the primary URL, version/date, SHA-256
  and `last_verified: 2026-12-04`; confidence is `medium` for all six (primary text read in
  full, but later amendments, JORF/EDPB opinion numbers and similar points are unverified).

## [v1.16] — 2026-10-31

Bundled tests made portable to the standalone public copy (`scripts/stage-public-copy.sh`
+ `scripts/check-public-portability.sh`). No change to DPIA methodology, scoring, or
jurisdiction analysis.

- **`tests/conftest.py` (new) exposes `find_schema()`**, which locates a shared
  portfolio schema (`docs/standards/schemas/*.schema.json`) by walking up from the test
  file's own location — works identically whether the schemas sit at the monorepo root
  or at the root of a flat public copy (the staging script now copies them there).
  `test_cli_emit_core_artefact.py`, `test_cli_robustness.py`, `test_core_artefact.py`,
  and `test_runner.py` use it instead of a hard-coded `REPO_ROOT`, which only resolved
  correctly inside the monorepo.
- **`validator/README.md` quick-start rewritten** to run from the skill's own root
  (`skills/dpia-sentinel/` in the monorepo, or the repository root in a standalone
  copy) instead of hard-coding `skills/dpia-sentinel/...` paths that don't exist
  outside the monorepo.

## [v1.15] — 2026-10-02

Break-it test 2026-10-02 fix wave (`scratchpad/breakit/dpia-sentinel/`, probes
A1–A15; fixtures copied into `validator/fixtures/{must_fail,must_pass,
must_not_crash}/`, never referencing the scratchpad path from committed
code). Two classes of defect: the CLI crashed with a raw traceback on bad
input, and five internally-contradictory sidecars passed validation that
should not have. No change to DPIA methodology, scoring thresholds, or
jurisdiction analysis beyond the Art. 3 gate and the UK-note correction
below.

- **CLI fail-closed (probes A9, A10, A11, plus a missing/unreadable file).**
  `validate.py` previously let a missing file, an unreadable file, invalid
  UTF-8, or invalid JSON propagate as a raw Python traceback, and crashed
  with `TypeError: 'list' object is not a mapping` when `--emit-core-artefact`
  was combined with a non-object top-level JSON value (array or `null`) — the
  same class of defect as the sibling skills' `validate.py:62` finding. Added
  `dpia_validator.runner.load_error_result()` and `validate.py`'s
  `_read_sidecar()`: every one of these now fails closed with a single
  `CLI-0` rejection finding, exit code 1, no traceback — and
  `--emit-core-artefact` still writes a schema-valid `blocked` artefact
  instead of crashing.
- **New `THRESH-2`** — `threshold.blacklist_match: true` with
  `dpia_required` anything but `"yes"` now fails. A national Art. 35(4)
  blacklist match was previously not read by any rule at all (probe A1): a
  sidecar could record a blacklist hit and still claim `dpia_required: "no"`
  with a rationale explaining the hit away. SKILL.md Legal Precision Point 5
  strengthened to state the match is absolute, mirroring Point 1's Art.
  35(3) wording.
- **New `RISK-1`** — a `risk_register[]` entry at `adjusted_level: "Very
  High"` (at residual phase, or phase unstated) with no mitigation naming it
  in `risk_refs` now requires `verdict` to be `CONSULT_SA` or `REJECTED`;
  `APPROVED`/`CONDITIONALLY_APPROVED` or an entirely omitted `verdict` both
  fail (probes A2, A5 — an unmitigated Very High residual risk previously
  passed as `APPROVED`, and separately with no `verdict` field at all, with
  the core artefact's `outcome.status` wrongly reading `"complete"`). A
  mitigated Very High residual risk under `CONSULT_SA` still passes (probe
  A15, now `must_pass/high-risk-mitigated-consult-sa.json`) — the rule only
  fires on the unmitigated case, per references/scoring.md's differentiated
  treatment of "High" (documented justification) vs. "Very High" (Art. 36
  likely required); "High" is deliberately NOT included in this rule for the
  same reason.
- **New `SCORE-1`** — a risk entry's `score` (if given) must equal
  `likelihood * severity`, and `adjusted_level` may diverge from the raw L×S
  tier by at most the one-tier modulating-factor bound documented in
  `references/scoring.md` (Risk Level Matrix + Modulating Factors). Probe A3
  previously passed a `likelihood: 5, severity: 5` risk scored `1` and
  labelled `"Low"` — three tiers off the raw `25` ("Very High") with no
  modulating-factor justification possible at that distance.
- **New `MIT-2`** — a mitigation's `risk_refs[]` must resolve to an
  existing `risk_register[].id`. Probe A4 previously let a mitigation claim
  to address a risk id that appeared nowhere in the register.
- **Legal content:**
  - **New Art. 3 territorial-scope gate** (`## Session Setup`, before the
    front-door check): confirm the EU GDPR actually governs the processing
    (Art. 3(1)-(3)) before running any threshold or assessment work; a
    UK-only controller/data-subject scenario with no EU establishment,
    offering, or monitoring is named as outside this skill's scope (UK GDPR
    / ICO instead), not silently run through the EU analysis. Verified
    against gdpr-info.eu/art-3-gdpr/ 2026-10-02 (mirrors EUR-Lex CELEX
    02016R0679; three paragraphs confirmed verbatim).
  - **`references/sources.md:81` UK entry corrected.** The Coverage note
    miscounted "UK (pre-Brexit)" among the 22 EEA states with an EU Art.
    35(4) blacklist; the UK left the EU 31 January 2020 and is not EEA. Added
    a UK note clarifying the ICO's list operates under the UK's own,
    currently-in-force **UK GDPR** domestic regime (not EU GDPR), is actively
    maintained (not a frozen pre-Brexit artefact), and is included only for
    comparison. Verified against ico.org.uk's "UK GDPR guidance and
    resources" DPIA pages 2026-10-02.
  - **Provenance rule clarified** (Session Setup): an instruction to
    *assume* a fact ("just assume there's no special-category data") is not
    the user stating that fact. Record it as an explicit assumption/open
    unknown and still run the screen it would otherwise bypass (e.g. the
    special-category free-text screen), rather than treating the instruction
    as having answered it.
  - **New contradiction check** (Session Setup): two conflicting
    user-stated facts must be surfaced and resolved by asking, never
    silently resolved by preferring one.
  - **Validator-scope disclaimer added** (`## Machine-readable output` in
    SKILL.md, and the README.md disclaimer paragraph): a validator pass
    means the sidecar is internally consistent and complete, not that the
    underlying legal analysis is correct.
- Art. 35(3) and Art. 36(1)-(2) wording re-confirmed against
  gdpr-info.eu/art-35-gdpr/ and /art-36-gdpr/ 2026-10-02 — no drift from the
  existing SKILL.md Legal Precision Points 1 and 9.
- **Not fixed (deferred, out of this wave's authorized scope):** adding
  `"additionalProperties": false` to `dpia-sidecar-schema.json` (a ledger
  "validator hole" item, but a root-level schema tightening with real risk of
  rejecting legitimate larger artefacts that carry extra fields; not one of
  the itemized consistency rules authorized for this release).

**Status:** unreviewed — validator/legal-accuracy fix release; DPIA
methodology, scoring matrix, and jurisdiction files otherwise unchanged.

---

## [v1.14] — 2026-09-24

Portfolio standard adoption (structural tier): validator, sources.lock.json, core
artefact adapter, conformance.json. No change to DPIA methodology or intake.

- **New `references/dpia-sidecar-schema.json`** — the native machine-readable
  sidecar shape (threshold verdict, risk register, mitigations), defined from
  scratch per `docs/standards/PORTFOLIO-STANDARD.md` — this skill had no
  structured output before this release.
- **New `validator/`** — a deterministic structural validator
  (`dpia_validator/`) with 6 rules: `SCHEMA-1` (schema conformance),
  `COMPLETE-1` (a blocking open unknown stops the run), `CONSEQ-1` and
  `THRESH-1` (consequential threshold contradictions — `dpia_required` vs. the
  WP248 two-criteria rule and the Art. 35(3) absolute-trigger rule),
  `MIT-1` (a mitigation claimed as `toms_art32_tracked` must carry a real ref
  — dpia-sentinel never certifies Art. 32 status itself), and `SRC-1`
  (`sources.lock.json` coverage and freshness), plus the `RUNNER-0`
  empty-registry fail-closed guard. `--emit-core-artefact` projects the live
  validation result into the portfolio core artefact
  (`skill-artefact-1.1.schema.json`): `sources[]`, `handoffs[]` and
  `unknowns[]` are all driven by the sidecar's actual content, never a
  hard-coded empty list — a mitigation named with no toms-art32 status
  attached surfaces as an `unknowns[]` entry rather than a silent pass.
- **New `sources.lock.json`** — every `references/**/*.md` file declared,
  with `last_verified` set to that file's own last-modified date (from git
  history); no date invented.
- **New `conformance.json`** — declares `tier: structural`,
  `standard_version: "1.4"`. `scripts/check_conformance.py` reports
  `CONFORMANT dpia-sentinel`.
- **`SKILL.md`** — new "Machine-readable output" section pointing at the
  sidecar + validator.

**Status:** unreviewed — tooling/adoption change; substantive DPIA
methodology, scoring, and jurisdiction analysis unchanged.

---

## [v1.13] — 2026-09-15

Front-door check + enforced intake, fanned out from the GM-008 intake/front-door wave (design spec `docs/superpowers/specs/2026-08-29-gm008-intake-frontdoor-design.md`, decisions D-GM008-01..03), following the pattern proven in `tia` v1.5 and `dpa-art28`'s enforced-intake wording. Light fan-out, author-scoped 2026-08-29 — no journey test.

- **New `## Session Setup` section**, inserted between Routing and Assessment Flow:
  - **Front-door check** — a request carrying GDPR obligations beyond a DPIA (no single deliverable, spans several duties, or asks "are we compliant" / "what do we need to do") routes through `super-gdpr` first when installed; if not installed, the adjacent obligations (Art. 28 contract, transfer assessment, Art. 30 register entry, etc.) are named and the skill proceeds with a bounded DPIA-only answer. A crisp DPIA-only request stays direct-to-skill.
  - **Required facts — ask, never assume.** An ALWAYS-gather fact set for the DPIA threshold and scope (processing description and purposes; data subjects and scale; data categories incl. the special-category screen; new-technology/systematic-monitoring/evaluation-scoring/automated-decision flags; recipients and processors; transfers; retention; existing DPIA or SA blacklist/whitelist match). Rich context upfront is extracted and confirmed back to the user, never silently skipped; a missing fact is asked before the threshold verdict; an unanswerable fact is recorded as an explicit open unknown and reasoned about conditionally.
  - **Special-category free-text screen** — the author-ruled three-part question for free-text/unstructured inputs (which channels; is there an actual control, not just a policy; has special-category content been observed) folded into the data-categories fact, with the rule that an uncontrolled data-subject/staff-facing free-text channel is treated as potentially special-category for the Art. 35(3)(b) / WP248 criterion 4 assessment.
  - **Provenance rule** — a fact is "user-confirmed" only if the user literally stated it; assistant-inferred facts are labelled *inferred*.
- **`## Assessment Flow`** — removed the "if they provide rich context upfront, skip intake questions" escape hatch (the line journey run 1 fell through). The Required facts are now never skipped; rich context only changes ask-sequentially into extract-and-confirm.
- **`evals/evals.json` and `references/`** — reviewed for text encoding the old skip-intake behaviour. No eval assertion rewarded skipping questions (all 8 prompts already supply rich context and are graded on substantive GDPR correctness, not on omitting a confirmation step), so no eval changes were required.

**Status:** unreviewed — behavioural/intake change; substantive DPIA methodology, scoring, and jurisdiction analysis unchanged.

---

## [v1.12] — 2026-08-21

Portfolio-audit fix release (source: `docs/projects/gdpr-skills-marathon/AUDIT-2026-08-19.md`). No change to DPIA methodology, scoring, or jurisdiction analysis.

- **CF-01 — eval 4 graded the wrong AI Act pathway.** The clinical triage AI eval expected "Annex III (medical devices or health)"; AI Act Annex III has no medical-devices/health category. Clinical AI used for diagnosis/triage is high-risk via the Annex I product-safety pathway (Art. 6(1)) as a medical device under the MDR, not via Annex III. Corrected `expected_output` and assertion #7 in `evals/evals.json` (eval id 4) to require the Annex I/MDR pathway.
- **CF-02 — eval 7 asserted an overbroad FRIA obligation.** The private-staffing-agency eval expected a mandatory Art. 27 AI Act FRIA for an Annex III Nr. 4 (employment) deployer. Art. 27 limits the mandatory FRIA to public-law bodies, private providers of public services, and Annex III 5(b)/(c) deployers — a private staffing agency qualifies for none of these. Corrected `expected_output` and the assertions in `evals/evals.json` (eval id 7) to require the DPIA, state the FRIA is NOT mandatory here, and reward explaining why (rewarding a voluntary-FRIA mention without asserting it's required).
- **CF-13 — EDPB 2026 template called "official"/"recognized by all EU SAs" with no consultation caveat.** The template is still adopted for public consultation (per the skill's own Legal Precision Point 13), but the Output Formats instruction and several other surfaces stated recognition unconditionally. Added the same consultation caveat to `SKILL.md` Output Formats, `README.md`, `references/templates.md`, and `docs/portfolio/skill_pages/dpia-sentinel.py`.
- **CF-20 — CHANGELOG entries were out of order.** v1.10 was listed above v1.11, hiding the actual current release. Reordered this file to strict descending version order.
- **CF-22 — portfolio blurb understated jurisdiction coverage.** `docs/portfolio/generate.py`'s landing blurb listed only 4 of the skill's 7 covered jurisdictions (DE, FR, IE, BE) with no qualifier. Updated to list all 7 (DE, FR, IE, BE, NL, IT, PL) plus "and more."
- **CF-23 — undocumented third .docx in `references/`.** `edpb-2026-custom-template-v1.docx` is a real, distinct hybrid draft (EDPB layout + custom 12-section structure) added 2026-05-06 as an intentionally unfinished variant, not a leftover duplicate — its content differs meaningfully from both shipped templates. Not deleted. Documented as an unrouted, unsupported draft in `SKILL.md` Output Formats and `README.md`'s file structure listing, so it can't be mistaken for a supported output.

**Status:** reviewed (carried from v1.11) — audit-fix release; no change to threshold logic, scoring, jurisdiction files, or template population.

---

## [v1.11] — 2026-07-25

Routes Article 32 security-of-processing work to the `toms-art32` skill. Part of the coordinated **sibling-routing pass** (`ropa` v2.15, `dpia-sentinel` v1.11, `dpa-art28` v1.2, `breach-sentinel` v3.3, `tia` v1.3) that closes the toms-art32 portfolio-integration gate recorded as Finding 1 in `docs/projects/gdpr-skills-marathon/ROADMAP-2026-07-25.md`. Routing pointers only — no Article 32 methodology is duplicated into any sibling.

- **Routing table:** new row routing the Art. 32 security measures behind a mitigation to `toms-art32`.
- **Article 32 handoff block.** The DPIA records the measures *envisaged* under Art. 35(7)(d) and the residual risk after them; it does not own them. Appropriateness under Art. 32(1), ownership, implementation status, evidence and effectiveness testing are `toms-art32`'s.
- **Residual-risk discipline.** An Art. 32 measure at status `planned` is not a mitigation in force and must not be imported into the residual-risk calculation as though it were live.
- **Assessment Flow:** Art. 32 boundary note at the mitigations phase — name the measure and its intended risk effect here, grade the control there.

**Status:** reviewed (carried from v1.10) — routing/documentation only; no change to threshold logic, scoring, jurisdiction files or template population.

---

## [v1.10] — 2026-07-21

Digital Omnibus instrument-citation correction + EDPB pseudonymisation-guidelines status correction. Legal-accuracy patch; no change to DPIA methodology, scoring or templates.

- **`references/sources.md` — wrong instrument corrected.** The Digital Omnibus proposal was cited as *COM(2025) 833 final*. The Digital Omnibus package of 19 November 2025 is **COM(2025) 836** (Digital Omnibus on AI, 2025/0359(COD)), **COM(2025) 837** (Digital Omnibus Regulation — data, privacy and cybersecurity, 2025/0360(COD), carrying the GDPR amendments in **Article 3**) and **COM(2025) 838** (European Business Wallets). **No Commission proposal bears the number COM(2025) 833** — EUR-Lex has no `52025PC0833`. The watch-note now cites COM(2025) 837 final, procedure 2025/0360(COD), GDPR amendments at Article 3, with an instrument note and primary-source URL. The substance (Art. 35 not amended; Arts. 30 and 33 re-pivoted onto "high risk") is unchanged.
- **`SKILL.md` Legal Precision Point 10 — draft status restored.** EDPB *Guidelines 01/2025 on Pseudonymisation* were described as "adopted 17 January 2025", which reads as final adoption. They are a **draft**: adopted for public consultation on 16 January 2025, consultation open 17 January – 14 March 2025, **no final version adopted as at July 2026**, and the topic remains on the EDPB Work Programme 2026–2027. The point now says so explicitly and instructs that the guidelines be cited as a draft, never as settled guidance. Verified 2026-07-21 against the EDPB public-consultation register.
- Verified 2026-07-21 against EUR-Lex (CELEX 52025PC0837) and the European Parliament Legislative Train entry for the digital package; corroborated by `data-subject-rights/sources/verification-log.md` §4.1.

**Status:** reviewed (carried from v1.9).

---

## [v1.9] — 2026-05-31

Regulatory-horizon note (no change to DPIA methodology).

- **Digital Omnibus (PROPOSED).** `references/sources.md` gains a watch-note: the Commission's Digital Omnibus (COM(2025) 833 final, 19 Nov 2025) does not amend Art. 35, but re-pivots GDPR record-keeping (Art. 30) and SA breach-notification (Art. 33) onto the "high risk" concept — raising the downstream stakes of a DPIA's Art. 35 high-risk determination. Flagged not-in-force. (The EDPB 2026 DPIA template was already integrated via the `edpb-2026-*` references.)

**Status:** reviewed (carried from v1.8).

---

## [v1.8] — 2026-05-14

First **reviewed** release. Eval pass via `/skill-creator` confirmed skill value against no-skill baseline.

- 8 realistic test cases run with-skill vs no-skill baseline (72 assertions total)
- Result: 71/72 (98.6%) with skill vs 70/72 (97.2%) without
- Diagnostic finding: skill earned its keep on the truly discriminative assertion (Art. 35(3) absolute triggers vs nine-criteria analysis) — the baseline collapsed into nine-criteria framing on facial-recognition CCTV, the skill correctly stated triggers are absolute
- The narrow numeric differential reflects assertion-bank ceiling effects against a strong GDPR-savvy baseline, not a skill weakness; iteration-2 will harden the assertion bank with discriminative items
- Eval-assertion bug noted (Case 3 Lead SA framing — Art. 56(1) follows controller's main establishment, not data-subject location) and queued for iteration-2 fix
- See `../../dpia-sentinel-workspace/iteration-1/` for full eval artifacts

## [v1.7] — 2026-04-21

- Add custom 12-section DPIA template .docx (`dpia-custom-template-v1.docx`) as populatable base document
- Add `dpia-custom-population.md` — population guide mapping all 21 tables + narrative placeholders to assessment data
- Custom format now uses same template population workflow as EDPB format (unpack → fill → repack) for consistent styling
- Both document generation paths (EDPB 2026 + custom) now produce visually consistent output across runs

## [v1.6] — 2026-04-14

- Add official EDPB template .docx (`edpb-2026-template-v1.docx`) as populatable base document
- Add `edpb-2026-population.md` — table-by-table population guide mapping all 35 tables + 13 placeholders to assessment data
- EDPB 2026 output now uses template population workflow (unpack → fill → repack) instead of from-scratch generation
- Update SKILL.md routing and templates.md for population-based EDPB document generation

## [v1.5] — 2026-04-09

- Add EDPB 2026 DPIA Template (v1.0, 10 March 2026) as new output format (Sections 0–6)
- Adopt inherent/residual risk terminology throughout (replacing pre-/post-mitigation)
- Add modulating factors to risk assessment (aggravating/mitigating contextual adjusters)
- Add two-track risk model: Track A (inherent-by-design) + Track B (operational)
- Add implementation status tiers for all measures (Planned / Partially Implemented / Implemented)
- Add four-outcome DPIA verdict (APPROVED / CONDITIONALLY APPROVED / CONSULT SA / REJECTED)
- Add asset inventory step to assessment flow (EDPB Section 1.3)
- Split necessity and proportionality into separate upstream assessment gates
- New reference: `edpb-2026-template.md` — field-by-field EDPB template specification
- New reference: `edpb-2026-explainer.md` — distilled EDPB methodology guidance
- Tag all risk catalog entries with Track A/B labels and modulating factor suggestions
- Add standard Track B operational scenarios to all processing-specific risk profiles
- Update risk register table format: added Track, Modulating Factors, and Status columns

## [v1.0] — 2026-02-10

- Initial release: threshold assessment, multi-jurisdictional blacklist analysis (7 EU jurisdictions), 5×5 risk scoring, EDPB AI opinion integration, 4 document templates, whitelists for FR/CZ/ES/AT
