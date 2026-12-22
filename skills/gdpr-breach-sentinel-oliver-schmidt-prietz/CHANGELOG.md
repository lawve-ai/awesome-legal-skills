# Changelog — breach-sentinel

All notable changes to this skill are documented here.

Format: `## [vX.Y] — YYYY-MM-DD`

---

## [v4.2] — 2026-12-21

**A small technical release: nothing changes in the law, the result or the check rules.**

- The check program always read the data head with the safe YAML reader, but in a form that
  automatic security scans did not recognise, so they warned. The code now shows it plainly.
- A test makes sure that a head that asks for Python code is refused and runs nothing.
- The message for missing time zone data now names the Python package `tzdata` instead of
  giving an install command: the skill never installs anything itself.

## [v4.1] — 2026-12-21

**The JSON file is back, and now comes with every result.** v4.0 could write it
(`--emit-json`), but the instructions did not call for it, so no run produced it. Up to v3.8
it was optional.

- Step 9 now runs the check program with `--emit-json`: every result file gets a JSON file
  with the same data beside it. It is made from the data head, never by hand, so the two
  cannot differ. If the program cannot run, the skill says that there is no JSON file.
- A test makes sure that the instructions keep calling for it.
- Nothing changes in the law, the result format (still format 4.0) or the check rules.

## [v4.0] — 2026-12-21

**A rework around the question "is it a breach, by when must we notify, do we tell the
people, and who decided what and when?"** Major version: the result, the main file and
the check program change shape. The law was re-read in the official texts on 21 December
2026; every legal sentence with a pinpoint now sits in `references/legal-points.md`.

**What changes for the user**

- **Three modes** (`question`, `emergency`, `full`); the skill picks the mode from the
  request and says so. The old Guided / Fast Path menu is gone. If an organisation is
  controller for some data and processor for other data, it gets two result files.
- **One result file:** Markdown with a short data head, then nine sections in a fixed order
  (recommendation and clock, next steps, open points, decision of the controller,
  assessment, log, sources, not checked, technical check). German request, German result.
  It replaces the three old outputs (chat dashboard, up to ten documents, JSON sidecar).
- **A check program** reads the head (contradictions such as "no breach" next to a
  recommendation to notify, a due time later than 72 hours or before awareness, a decision
  against the recommendation without a reason, "not required" next to a blocking open point,
  a status "ready" or "decided" with the recommendation still open, a public communication
  without exception (c), an ENISA sum that does not add up). Lawful heads pass: an own earlier
  due time, "not required" without a due time, plain dates across time zones, a notification
  followed by "not a breach". It is no legal
  approval and says so. The old data file (format 1.0) is not checked; it can be given to the
  skill as starting material.
- **Two small programs:** `scripts/deadline.py` counts the 72 hours in absolute hours (clock
  change, time zone, weekend note) and `scripts/enisa.py` does the ENISA arithmetic. The
  model no longer counts by hand. If a program cannot run, the skill says so.
- **The controller decides.** The skill writes a recommendation (`authority`, `people`) and
  the controller's decision is recorded apart, with name, date and a reason for any
  deviation. A provisional notification in a draft is allowed (Art. 33(4)); a decision not to
  notify is not allowed while the risk or the breach question is open.
- **UK gate** restored in short form: three questions (UK GDPR Art. 3(1), 3(2)(a),
  3(2)(b)); all no means the UK GDPR does not apply, with a reason; one yes means a separate
  notification under UK GDPR Art. 33(1), 72 hours, to "the Commission" in addition to the EU
  authority. UK guidance and the UK portal are not checked.
- **Germany, a small block:** BDSG ss. 42(4) and 43(4) (a notification under Art. 33 and a
  communication under Art. 34(1) may be used against the notifier only with consent). Whether
  s. 43(4) applies to the fine proceeding under Art. 83 is **not decided**: s. 41 refers it to
  the OWiG, which may speak for it; Art. 83(2)(h) makes the way the authority learned of the
  infringement a factor, which may speak against; case law and the position of companies not
  checked; do not rely on it as a shield, and it is no reason not to notify. TKG s. 169
  (providers of public telecoms services notify the Bundesnetzagentur and the BfDI, read with
  GDPR Art. 95 and EDPB 9/2022 para. 75; sentence 3 with sentence 4 concerns telling the
  people; both are notified). Which state authority, portals and addresses: not checked.
- **A quick screen for other duties in every case:** one question, and a table with the
  clocks: NIS2 (Germany: BSIG s. 32) and the Cyber Resilience Act (Art. 14, in force since
  11 September 2026) 24 hours, DORA 4 to 24 hours, medical devices, AI Act, telecoms, trust
  services. Named, not worked out. The Cyber Resilience Act was missing before.
- **Reform status:** the Commission's Digital Omnibus proposal would extend the notification
  period; the Council agreed its mandate on 21 October 2026 and backs the extension;
  negotiations start after the Parliament has its position. Not law: 72 hours apply. The
  proposal text itself was not read.
- **Outside research** only with the user's consent, on official sites, with no terms that
  identify the case.
- **Smaller main file:** 632 lines and about 50 KB became about 280 lines and 18 KB; the
  letters moved into three template files; every file over 100 lines has a table of contents.
- **Source lock complete:** every reference file has link, check date and hash of the
  official file, or is marked as own work. The ENISA entry now points to the 2013 severity
  paper itself. The check program no longer warns about the lock for a normal result.

**Claims of earlier versions that are withdrawn**

**If you used v3.8 or earlier on a real case, check the result again against this list**,
above all the EDPB examples, encryption, the start of the processor clock and the press release.

- **Ten of the 18 EDPB examples** had wrong facts or a wrong outcome (cases 02, 04 to 09 and
  14 to 16 at least). All 18 were rebuilt from the official text, with the outcome read
  from the "Actions necessary" boxes.
- **The severity-to-notification mapping** (low = log, medium = authority, high = authority
  and people, very high = public) was attributed to the ENISA paper; it is not in it. The paper
  says its scores carry no legal consequence. The mapping, the "presumptive action" and the
  validator rules that enforced it are gone; the ENISA score is an aid and decides nothing.
- **"Encryption only potentially exempts from telling the people":** EDPB 9/2022 paras 78 and
  79 say properly encrypted data with a safe key and a backup may need no notification to the
  authority either. Corrected, with the cases where it does not hold.
- **"The controller's clock starts when it confirms receipt"** (processor template): the
  information from the processor starts it (EDPB 9/2022 para. 44).
- **A press release as an equally effective way to tell the people:** a notification only in
  a press release or corporate blog is not effective (para. 90).
- **The 24-hour and 48-hour thresholds** for the gap before awareness and "start the clock
  anyway" were the skill's own heuristics presented as rules; the text sets no limit in hours
  for the short first investigation (paras 31, 34, 40); the only number is an example in
  Annex B, example v. Awareness is the time of reasonable certainty; the first alert and the
  time a wrong mail was sent are not awareness by themselves; only when that time cannot be
  fixed does the skill plan with the earliest plausible time, as caution and not as a finding.
  With little time left it says "notify today" and does not concede that the notification is
  late.
- **"Telling the authority first and the people next is fine"** (Art. 34 timing): the people
  are told on their own clock; with an immediate threat of identity theft or special
  categories disclosed online, even before the authority (EDPB 9/2022 para. 59).
- **"A withdrawal ends the notification":** the template is now an update (para. 60: no
  breach occurred, or a duplicate; the authority decides what it does with it); a risk that
  turned out unlikely is an ordinary follow-up.
- **Processor duties on Art. 33(4) and 33(5):** those bind the controller; the processor's
  phased information and help rest on Art. 28(3)(f) and EDPB 9/2022 paras 43 to 45.
- **"An e-mail sent to the wrong person is not covered":** EDPB cases 09, 14 and 15 are
  e-mail cases.
- **Fine:** the underlying infringements (for example Art. 5(1)(f)) can be fined separately
  under Art. 83(5)(a), up to 20,000,000 EUR or 4 %.
- **"2 August 2027"** for the AI Act: wrong. Reg. 2026/1744 sets 2 December 2027 (Annex III)
  and 2 August 2028 (Annex I) for the high-risk rules; Art. 75(1a) is new.
- **eIDAS Art. 19** as the trust-service breach rule: deleted from 18 October 2024; qualified
  providers now report under Art. 24(2)(fb), others under Art. 19a, 24 hours.
- Art. 9 and 10 data (EDPB 9/2022 para. 102: damage "should be considered likely"), the limit
  of pseudonymisation (para. 112), Art. 4(23)(b) "or is likely to substantially affect", the
  accessible formats (para. 91), the end of a law-enforcement delay (para. 95), reasons for a
  late phase (para. 57) and the full ENISA e-mail levels were missing or incomplete.
- Weekends and holidays count for the 72 hours (Reg. 1182/71 Art. 3(3), (4)); the fine under
  Art. 83(4)(a) is up to 10,000,000 EUR or 2 % of turnover, whichever is higher; TKG s. 169
  names two authorities, not one. All three were missing or incomplete.

**Fixes after the small-model runs and the independent check:** `deadline.py` is always run
with `--now` (the time the user states, else the computer clock, and it says which); the
free text of the result is in the language of the request; "cross-border" follows Art. 4(23),
not where a wrong recipient lives; `uk_gdpr` is written only with a UK link; an emergency
result is about 400 to 600 words with at most seven next steps. The check program gained
rules for the contradictions found in the probes and accepts the lawful heads it wrongly
refused; `deadline.py` stops with exit 2 and a message on bad offsets, nan, infinite or huge
hours and year overflow, and accepts fractional seconds and `z`; `enisa.py` refuses
`--people` below 1.

**Fixes after a second independent look:** exception (c) of Art. 34(3) no longer passes
together with a decision not to tell the people; an unread message gives a second, cautious
clock from its arrival; in immediate danger the people are told today, not when the hole is
closed; trust services also tell the people affected within 24 hours, DORA starts at 4 hours.

**Not checked** (said in the skill): UK guidance and portal; the proposal text of the Digital
Omnibus; the competent German state authority and portals; whether a company can rely on BDSG
ss. 42(4), 43(4); whether another regime applies in a case; the final EDPB breach template.

## [v3.8] — 2026-10-31

Bundled tests made portable to the standalone public copy (`scripts/stage-public-copy.sh`
+ `scripts/check-public-portability.sh`). No change to the qualification gate, ENISA
formula, or document templates.

- **`tests/conftest.py` (new) and `validator/breach_validator/_schema_paths.py` (new)
  both expose `find_schema()`**, which locates a shared portfolio schema
  (`docs/standards/schemas/*.schema.json`) by walking up from the file's own
  location — works identically whether the schemas sit at the monorepo root or at the
  root of a flat public copy (the staging script now copies them there).
  `tests/test_cli_fails_closed_on_bad_input.py`, `tests/test_emit_core_artefact.py`,
  `validator/breach_validator/test_core_artefact.py`, and
  `validator/breach_validator/test_runner.py` use it instead of a hard-coded
  `REPO_ROOT`, which only resolved correctly inside the monorepo.
- **`validator/README.md` quick-start rewritten** to run from the skill's own root
  (`skills/breach-sentinel/` in the monorepo, or the repository root in a standalone
  copy) instead of hard-coding `skills/breach-sentinel/...` paths that don't exist
  outside the monorepo.

## [v3.7] — 2026-10-02

Fixes from break-it test 2026-10-02 (adversarial validator + legal-content
review, probes P1-P16). No change to the qualification gate, ENISA formula,
or document templates beyond the gates described below.

**Validator — closed holes (all `rejection`-severity, new rules):**

- **SEV-1** — `severity.se` must equal `(dpc x ei) + cb` (float tolerance),
  and `severity.level` must match the fixed SE thresholds in SKILL.md's
  Severity Verdicts table. Previously a fabricated `se`/`level` pair (e.g.
  Art. 9 health data scored as SE=1.0 LOW) passed cleanly.
- **CONSEQ-2** — the Art. 34 analogue of CONSEQ-1: `notify_subjects.required
  == false` at `HIGH`/`VERY_HIGH` severity with no
  `notify_subjects.exception` recorded is now a rejection, mirroring
  CONSEQ-1's Art. 33(1) treatment. Previously a VERY_HIGH-severity breach
  with no subject notification and no exception passed.
- **T0-1** — `incident.t0` must be an ISO-8601 date-time with an explicit
  UTC offset. A naive local time or free text (e.g. "sometime last week,
  not sure") previously passed, because `format: date-time` in the schema
  is an annotation only under this repo's plain `jsonschema` (no
  `rfc3339-validator` extra) — this rule does the real parsing.
- **CHRON-1** — timeline chronology: `notify_sa.deadline` must fall after
  `t0` (and equal `t0 + 72h` for a controller-owned duty); `generated_at`
  must not precede `t0`. Previously an assessment could claim to be
  generated before the incident occurred, or set an SA deadline before
  awareness, with no finding. A non-ISO deadline placeholder (Track B's
  "downstream controller duty" string) and non-controller owners are
  correctly skipped, not misread — proven by
  `fixtures/must_pass/dst-edge-case-72h.json` (DST-safe, absolute-instant
  comparison) and `fixtures/must_pass/track-ab-hybrid-processor-owner.json`.
- Existing fixture `must_fail/CONSEQ-1__notify-sa-false-severity-high.json`
  corrected to an internally-consistent SE/level pair and a documented Art.
  34(3) exception, so it again isolates exactly CONSEQ-1 now that SEV-1 and
  CONSEQ-2 also run against it.

**Validator — cross-cutting crash fix:**

- `validate.py`'s file-read/parse step (new `LOAD-1` CLI-level guard) now
  fails closed with a clean one-line message — never a Python traceback —
  on a missing file, a directory passed as the sidecar path, invalid UTF-8,
  invalid JSON, and non-object top-level JSON (which previously reached the
  `--emit-core-artefact` dict-spread and raised `TypeError`). Exit code 1,
  `status: "failed"`, one rejection finding; `--emit-core-artefact` still
  writes a schema-valid `blocked` artefact. No `--mode internal|submission`
  change (that dead flag is left as-is, as instructed).

**Validator — documentation honesty:**

- `validator/README.md` now states plainly that a passing run certifies
  internal consistency and completeness only, never the correctness of the
  ENISA score or the Art. 33/34 legal conclusion — same addition to the
  root `README.md`'s disclaimer.
- `validator/README.md` now discloses, rather than silently omits, that
  cross-border / lead-SA determination (Art. 4(23), one-stop-shop) is
  **not** checked by this validator — a deliberate scope decision, not an
  oversight.
- `references/breach-sentinel-sidecar-schema.json`'s `incident.t0` now
  carries `format: date-time` plus an explicit note that this is an
  annotation only (not actually asserted without the `rfc3339-validator`
  extra) and that T0-1 does the real check.

**SKILL.md — legal-content fixes:**

- Closed the skip-the-assessment route to **Document 7 (Non-Notification
  Justification)**: it may now only be produced once the ENISA calculation
  and the written Art. 33/34 Legal Bridge exist for the incident; a request
  to jump straight to it now runs the assessment first.
- Replaced the dead reference to `ai-act-high-risk/references/ai-omnibus-timeline-postponements.md`
  (not bundled in the public standalone repo) with a self-contained
  statement of the same dates plus a "verify current status on EUR-Lex"
  caveat, citing the Digital Omnibus on AI (Regulation (EU) 2026/1744, in
  force 27 July 2026, amending Regulation (EU) 2024/1689) — verified
  against the EUR-Lex OJ entry for that regulation.
- Added an explicit **reconcile-contradictions-before-scoring** step to the
  intake confirmation flow (Guided and Fast Path): a conflict between two
  answers must be surfaced and resolved, or recorded as a material unknown
  with conservative (worst-case) scoring, never silently picked or averaged.
- Added an **Unknown Subject Count** worst-case-scoring pathway, mirroring
  the existing "Still Under Investigation" unknown-breach-type pathway:
  score the plausible maximum, apply the SCALE flag if warranted, record
  the unknown, use phased notification, and reassess once confirmed.
- Added a UK-connection prompt to intake Question 9 (Cross-Border),
  pointing to the existing UK Territorial-Scope Check, instead of leaving
  the UK screen undiscoverable until a user already suspects it applies.
- Did **not** add Art. 83 fines content (deliberate, known gap — out of
  scope for this skill).

---

## [v3.6] — 2026-09-24

Portfolio standard adoption (structural tier), per
`docs/projects/gdpr-skills-marathon/SIX-SKILL-ADOPTION-BRIEF-2026-09-24.md`.
No change to the qualification gate, ENISA scoring, Art. 33/34 bridge,
deadlines, or document generation.

- **New native sidecar** (`references/breach-sentinel-sidecar-schema.json`):
  one minimal shape covering both operator tracks (`track`: `A`/`B`/`A+B`)
  and both Standard and Emergency Mode (`mode`: `standard`/`emergency`).
  Deliberately does not model the Assessment Dashboard's presentation layer
  — only qualification, ENISA severity, notification duties, and evidence
  posture. A schema conditional requires the severity/notification/evidence
  posture block only for `triage_verdict` values that reach the full
  workflow (`breach_confirmed`, `breach_likely_under_investigation`) — a
  `security_incident_only` verdict validates on its short triage record
  alone, matching "no dashboard, no ENISA run".
- **New structural validator** (`validator/`, module `breach_validator`):
  `SCHEMA-1` (schema conformance), `CONSEQ-1` (the consequential
  invalid-input rule — `notify_sa.required=false` at `HIGH`/`VERY_HIGH`
  severity with no documented Art. 33(1) low-risk exception), `UK-1` (UK
  GDPR Art. 3 territorial-scope consistency — `uk_gdpr_applicable=true`
  requires at least one of the three Art. 3 grounds recorded), `TRACK-1`
  (a Track B sidecar must not carry the SA-notification duty as the
  processor's own), `SRC-1` (`sources.lock.json` coverage/freshness), and
  the `RUNNER-0` empty-registry fail-closed guard. `--emit-core-artefact`
  projects the live validation result into
  `docs/standards/schemas/skill-artefact-1.1.schema.json`, never the
  sidecar's own embedded `validation` block, and still writes a (blocked)
  artefact when validation fails.
- **New `sources.lock.json`** covering all 10 `references/**/*.md` files,
  with each entry's `last_verified` set from this skill's own most recent
  documented touch (CHANGELOG-mined per file) — never invented, and never
  simply defaulted to this release's own date.
- **New `conformance.json`**: `tier: structural`, `standard_version: "1.4"`.
- **Status:** unreviewed (adoption task; no legal-substance change).

---

## [v3.5] — 2026-09-15

Two fixes from external review (2026-09-08) and portfolio-wide intake alignment, both confirmed/ruled by the author 2026-09-15.

- **Finding 8 — UK territorial scope corrected.** The routing table's `🇬🇧 UK SUBJECTS` row treated "UK residents affected" as sufficient to trigger a separate ICO notification. It is not: UK GDPR Art. 3 applies where the controller/processor is established in the UK (Art. 3(1)), or offers goods/services to people in the UK, or monitors their behaviour in the UK (Art. 3(2)) — not on the mere residence or nationality of an affected individual (a UK resident buying from a Germany-only shop is outside scope; a UK-based visitor being monitored there can be inside it). Renamed the flag to `🇬🇧 UK GDPR APPLICABILITY`, rewrote its trigger to the Art. 3 test, and added a **UK Territorial-Scope Check** (three yes/no questions on establishment, goods/services offered in the UK, and behaviour monitored in the UK) that runs before any ICO-notification conclusion. All three "No" → no ICO duty even with UK residents affected, and that reasoning must be recorded, not silently dropped. A UK-established controller notifies both its EU lead/competent SA and the ICO — the UK sits outside the one-stop-shop. Updated the UK GDPR Note and Critical Reminder #11 to match. No UK/ICO-specific eval existed to correct.
- **Portfolio-wide intake addition — free-text/special-category screen.** Added a 12th intake data point (Guided Mode question 12; Fast Path now extracts 12 data points, up from 11) asking what free-text/unstructured inputs the affected system held, whether any control (not merely a policy) actually caught special-category content in them, and whether such content has been observed. New rule: if such channels accepted subject/staff input and no control caught sensitive content, treat the compromised free text as potentially containing special-category data for the Art. 33/34 risk assessment (feeds the DPC score as if Art. 9 data were present) and note observed frequency. Updated `evals/evals.json` eval 4's assertion, which hard-coded "all 11 data points" — its fast-path prompt enumerates only structured CRM fields, so the corrected assertion now expects 11 of 12 to be extracted directly and the 12th (Free-Text/Special-Category Screen) to be asked for.

**Status:** unreviewed. Drift check run: `grep -rn '3\.4' skills/breach-sentinel/ | grep -v CHANGELOG.md` and `grep -rn 'v3\.4\|UK residents' docs/portfolio/generate.py docs/portfolio/skill_pages/breach-sentinel.py` — no stragglers found (see handoff note).

---

## [v3.4] — 2026-08-21

Corrects a stale "ongoing public consultation" framing for the EDPB *Template [2026]* found in the portfolio audit (`AUDIT-2026-08-19.md`, CF-10, CF-11) — the consultation window closed 5 August 2026, and the skill was still asserting it as a present-tense ongoing status in multiple places with no caveat attached at the point of the claim.

- **CF-10:** Reworded every occurrence of the "DRAFT — public consultation until 5 Aug 2026" framing (SKILL.md Critical Reminders, the Version & Regulatory Basis table, the Document Generation section, README.md's feature bullet, feature table, and Regulatory Basis table, and both flagged spots in `references/edpb-template-evidence-file.md`, including the generated-document provenance stamp text) to state plainly: the public consultation window closed 5 August 2026, final adoption status has not yet been re-verified, check the EDPB site before relying on the template, and national SA portals remain authoritative. The caveat is now attached locally at each occurrence, not only in one table.
- **CF-11:** Applied the same wording correction to `docs/portfolio/skill_pages/breach-sentinel.py`'s Regulatory Basis entry for the EDPB Template [2026], which previously carried the stale claim with no refresh instruction at all. The generated `index.html` itself is regenerated from this source in a later step, not hand-patched here.

**Status:** documentation/wording correction only — no change to the qualification gate, ENISA scoring, Art. 33/34 bridge, deadlines, or document generation logic.

---

## [v3.3] — 2026-07-25

Routes Article 32 security-of-processing work to the `toms-art32` skill. Part of the coordinated **sibling-routing pass** (`ropa` v2.15, `dpia-sentinel` v1.11, `dpa-art28` v1.2, `breach-sentinel` v3.3, `tia` v1.3) that closes the toms-art32 portfolio-integration gate recorded as Finding 1 in `docs/projects/gdpr-skills-marathon/ROADMAP-2026-07-25.md`. Routing pointers only — no Article 32 methodology is duplicated into any sibling.

- **New "Article 32 handoff" subsection** under the Mitigation Playbook. Containment and the Art. 33(3)(d) / Art. 34(3)(b) description of measures taken or proposed stay here; the standing security posture — whether the pre-incident measures were appropriate, which controls change permanently, who owns them, what evidence and retest they need, how the TOM annex to controllers/customers is updated — goes to `toms-art32` (post-incident mode).
- **Two handover rules.** (1) Never conclude the pre-incident measures were inadequate merely because the breach occurred — Art. 32 requires measures appropriate to the risk, not measures that guarantee no incident; that reassessment is made on the measures' own merits by `toms-art32`. (2) Hand over only what the Evidence Posture marks as established fact; assumptions and unknowns travel labelled as such.

**Status:** reviewed (carried from v3.2) — routing/documentation only; no change to the qualification gate, ENISA scoring, Art. 33/34 bridge, deadlines or document generation.

---

## [v3.2] — 2026-07-21

Digital Omnibus instrument-citation correction. Legal-accuracy patch; no change to breach method, thresholds or templates.

- **`references/strategic-advisory.md` — wrong instrument corrected.** The Digital Omnibus proposal was cited as *COM(2025) 833 final*. The Digital Omnibus package of 19 November 2025 is **COM(2025) 836** (Digital Omnibus on AI, 2025/0359(COD)), **COM(2025) 837** (Digital Omnibus Regulation — data, privacy and cybersecurity, 2025/0360(COD), carrying the GDPR amendments in **Article 3**) and **COM(2025) 838** (European Business Wallets). **No Commission proposal bears the number COM(2025) 833** — EUR-Lex has no `52025PC0833`. The regulatory-horizon note now cites COM(2025) 837 final, procedure 2025/0360(COD), with the GDPR amendments pinpointed to Article 3, plus an instrument note recording the correction and the primary-source URL.
- **Substance unaffected.** The proposed 72h → 96h Art. 33(1) window and the "high risk" reporting threshold were described correctly; only the document identifier was wrong.
- Verified 2026-07-21 against EUR-Lex (CELEX 52025PC0837) and the European Parliament Legislative Train entry for the digital package; corroborated by `data-subject-rights/sources/verification-log.md` §4.1.

**Status:** reviewed (carried from v3.1).

---

## [v3.1] — 2026-07-07

AI Act Art. 73 date re-sync (Omnibus) + canonical name normalization.

- `SKILL.md` Art. 73 check (step 4) and `parallel-regimes.md`: Annex I product-embedded high-risk date corrected to **2 Aug 2028** (was pre-Omnibus 2 Aug 2027); Annex III postponement to **2 Dec 2027** now stated; both now cite the EU-AI-Act-Suite canonical timeline file as the date source.
- Frontmatter `name:` normalized to **breach-sentinel** (was the lawve.ai slug `gdpr-breach-sentinel-oliver-schmidt-prietz` — the slug is applied at lawve package time, per the pattern used by all sibling skills); `evals/evals.json` skill_name aligned. Sibling cross-references (e.g. privacy-notice-eu) already used `breach-sentinel`.

---

## [v3.0] — 2026-06-11

EDPB-template-aligned evidence file + AI Act correction + legal-threshold hardening. Triggered by the EDPB's adoption of the *Template [2026] for personal data breach notification* (v1.0, plenary 10 June 2026, public consultation until 5 August 2026) and an external legal review of v2.3.

**Legal corrections (publication blockers fixed):**

- **AI Act Art. 62 → Art. 73.** All serious-incident references corrected from the 2021 proposal numbering to the final Regulation (EU) 2024/1689: reporting by providers of high-risk AI systems to the market surveillance authority of the Member State where the incident occurred; deadlines ≤15 days (≤2 days widespread/critical-infrastructure, ≤10 days death); incomplete-then-complete reports allowed; full Art. 3(49) serious-incident definition; applicability from 2 Aug 2026 (Annex I product-embedded: 2 Aug 2027) now stated. Fixed across SKILL.md, README.md, web-research.md, evals, and the product page.
- **ENISA score reframed as decision support.** Score→notification tables renamed to "Presumptive action (subject to Art. 33/34 legal test)"; new mandatory **Legal Bridge** block (score → facts → safeguards → likely impact → Art. 33(1)/34(1) conclusions) in every assessment, with a worked example (`enisa-methodology.md` §4a) and bridge sub-blocks in the Internal Compliance Log and Non-Notification Justification templates.
- **Processor track corrected.** Removed the erroneous "statutory 72h from T0" instruction for processors. Track B now: notify controller **without undue delay** (Art. 33(2)); DPA windows are contractual on top; no direct SA notification; controller deemed aware **when the processor informs it** (Guidelines 9/2022); controller 72h shown as downstream duty only. Track B output spec, hybrid dashboard, and processor notice template aligned; new Processor → Controller Handoff Package.

**New modules:**

- **EDPB Breach Evidence File** (`references/edpb-template-evidence-file.md`): full field map of the Template [2026] (all 7 sections, 126 fields incl. incident taxonomy, conditional logic, attachments inventory), assessment→field mapping table, fill rules (`[UNKNOWN — investigate]` / `[N/A]`), draft-status banner. Verified against the published DOCX.
- **Breach Qualification Gate**: incident-vs-personal-data-breach triage (Art. 4(12)) before intake, with four verdicts; emergency intake gains the triage question as Q0.
- **Art. 34 Decision Module** (`references/art34-communication.md`): high-risk test, all three Art. 34(3) exceptions — (b) subsequent measures and (c) disproportionate effort → public communication were previously uncovered — content requirements, communication strategy, SA backstop (Art. 34(4)), decision memo.
- **Sectoral Parallel-Regime Screen** (`references/parallel-regimes.md`): AI Act Art. 73 in depth + NIS2 (cross-link to `nis2-navigator`), DORA, eIDAS, ePrivacy, criminal, insurance, contractual, works council. Identify-only by default.
- **Confidentiality & Input Hygiene guardrail** at session start; **Evidence Posture block** (facts / assumptions / unknowns / confidence / impact) in every assessment.

**Hardening:**

- Cross-border: one-stop-shop requires genuine cross-border processing (Art. 4(23)) and EU main establishment; non-EU controllers notify every concerned SA (Guidelines 9/2022 v2.0 para 73); no inference from multi-state subject residence alone.
- Web research: source-discipline rules (official sources first, no SEO basis for legal conclusions, access dates, never invent portal links); Germany SA routing moved here.
- EDPB cases: analogy warning (illustrative, not binding; misdirected email only analogised to postal cases — differences must be stated).
- Templates: 8 new (follow-up, withdrawal, late-notification explanation, processor handoff package, Art. 34 decision memo, attachment inventory, country-by-country table, other-authority log) → 17 total.
- Evals: 8 → 13 cases, 73 → 132 assertions (new: Art. 73 death-case deadlines; processor 72h trap; evidence-file completeness; Art. 34(3)(b)/(c); triage gate). Spot-checked, no full benchmark.
- Structure: decision trees and borderline table moved into `enisa-methodology.md`; SKILL.md restructured (~570 lines).

**Status:** reviewed (carried from v2.3; spot-check verification this release).

---

## [v2.3] — 2026-05-31

Regulatory-horizon watch-note (no change to operative guidance).

- **Digital Omnibus (PROPOSED).** `references/strategic-advisory.md` gains a clearly-fenced "Regulatory horizon" section flagging the Commission's Digital Omnibus (COM(2025) 833 final, 19 Nov 2025) breach-notification proposals: Art. 33(1) deadline 72h → 96h, SA-notification threshold raised to "high risk", and a single ENISA-maintained EU reporting entry point. EDPB/EDPS support the change (Joint Opinion 2/2026, 11 Feb 2026). Flagged not-in-force — the 72-hour clock and current thresholds remain operative.

**Status:** reviewed (carried from v2.2).

---

## [v2.2] — 2026-03-12

- Structural refactor: SKILL.md trimmed 670 -> 493 lines by extracting strategic advisory, mitigation playbook, post-notification tracking, and web research to reference files
- Eval infrastructure added: 8 test cases, 73 assertions
- Eval grading tightened: numeric ENISA values, labeled flags, arithmetic consistency checks, 72h clock calculations

## [v2.1] — 2026-02-09

- DPC score capping (bounds enforcement)
- Fast Path expanded to 11 data points
- Emergency Mode DPA deadline question
- Multi-select breach types
- UK GDPR nuances
- "Under Investigation" pathway
- Sub-processor chain guidance
- Two-stage T0 analysis
- Docx skill fallback
- Quick decision tree
- Improved web research queries

## [v2.0] — 2026-02-07

- Fast Path intake
- Strategic Advisory
- Flexible mitigation playbooks
- Dynamic web research
- SA contact lookup
- AI Act integration
- DPA deadline tracking
- .docx generation
- Post-notification tracking
- Borderline score analysis

## [v1.0] — 2026-01-01

- Initial release: ENISA severity assessment, EDPB case matching, document templates
