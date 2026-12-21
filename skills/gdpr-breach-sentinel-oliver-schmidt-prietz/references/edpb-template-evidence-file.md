# EDPB breach template [2026]: field map

Read this when the user wants the breach record laid out in the field order of the
EDPB notification template, or wants to copy the facts into a national form.

> **Status, read first.** This map was built from the EDPB "Template [2026] for
> personal data breach notification", version 1.0, which was published for public
> consultation (June 2026). The template itself was **not re-read on 21 December
> 2026**, and whether a final version exists was **not checked**. National
> notification forms and portals stay authoritative. Before relying on the field list,
> look at the EDPB website for the current template and say in the file which version
> you used. If you cannot check, write "template version not checked".

## Contents
- Purpose and fill rules
- Section 1 to 7 field lists
- Mapping from the result file to the template
- Output rules

## Purpose

The evidence file turns the assessment into a **single, SA-ready dossier** mirroring the template's numbered structure. Even while the template is in draft, structuring the breach record this way means: (a) every field an SA is likely to ask for is answered or explicitly open; (b) transcribing into any national portal becomes mechanical; (c) the record is defensible — reviewers see legal reasoning, not just a score.

## Fill Rules

1. Emit the evidence file as a **filled document**, never as an empty form. Every field within a presented section gets one of:
   - a substantive answer from the assessment,
   - `[UNKNOWN — investigate]` (plus an entry in section 3 of the result file, Open points), or
   - `[N/A]` with a one-line reason (e.g., integrity fields for a pure confidentiality breach; "reasons for late notification" when filing within 72h).
2. Respect the template's **conditional logic** (noted per field below): where the visibility logic excludes an **entire branch** for this scenario (e.g., the follow-up/withdrawal fields for a new notification; §6.3 for an EEA-established controller), collapse the branch to a single `[N/A — reason]` line instead of listing each excluded field. Rule 1 governs every field inside the branches that ARE presented.
3. Where the template offers an enumerated list, pick from the list verbatim and add free-text detail beneath — that keeps the dossier portal-compatible.
4. The fields marked *(incomplete only)* are options only available when the notification is filed as Incomplete (preliminary, Art. 33(4) phased).
5. At the end write: draft prepared with a tool, date, and the template version used ("EDPB Template [2026] v1.0, consultation draft, final status not checked"). The controller reviews and files it.

---

## §1 Information on the Notification

| Field | Options / Content | Conditions |
|-------|-------------------|------------|
| Type of notification | a) New Notification b) Follow-Up Notification | — |
| Sub-type | a) Complete b) Incomplete (preliminary, to be amended) c) Withdraw | "Withdraw" only for follow-ups (e.g., duplicate; no breach actually occurred, EDPB 9/2022 para. 60; "risk turned out unlikely" is an ordinary follow-up) |
| Reasons for withdrawing | Free text | Only if Follow-Up + Withdraw |
| ID of previously notified breach | SA-issued ID | Only for follow-ups/withdrawals |
| Controller's internal reference number | Optional | — |

**From the result file:** New vs. follow-up from the log; Incomplete whenever the notification is in phases (Art. 33(4)); Withdraw when a follow-up assessment concludes that no breach occurred (use the update in `templates-authority.md`, section 3; the authority decides what it does with it, EDPB 9/2022 para. 60).

## §2 Controller and Reporting Person

| Field | Options / Content | Conditions |
|-------|-------------------|------------|
| **2.1 Controller:** identifier type + identifier (company ID / org number / VAT) | Optional | — |
| Name of the organisation, contact details | Mandatory | — |
| Sector | Private / Public | — |
| Type of organisation | Freelance/Micro · SME · Large · Other | Private only |
| Classification of economic activity | NACE-style sections A–V | Optional |
| Name + contact details of EEA representative | Mandatory | Only if controller not established in the EEA |
| **2.2 Reporting person:** name, contact details, function | DPO / Legal representative / Authorised representative or other | — |
| **2.3 DPO / contact point:** designated? name, contact details | Mandatory if DPO not the reporting person | — |
| Alternative contact point for more information | DPO / reporting person / other | Only if distinct |
| **2.4 Involvement of other parties** | Yes / No; for each: role (Processor / Joint Controller / Other), name, contact details — multiple allowed | — |

**From the result file:** `role` (controller or processor; two files if both) feeds 2.4; a breach that began at a processor is recorded here by the controller with the processor named.

## §3 Initial Information on the Breach

### 3.1 Timeline

| Field | Options / Content | Conditions |
|-------|-------------------|------------|
| When did the breach occur? | a) specific day b) date range c) ongoing since date d) cannot be determined e) to be determined *(incomplete only)* | — |
| Only estimated dates | Checkbox — explain estimation method in the timeline comments | — |
| Beginning / ending date & time | Timestamps | Per occurrence type |
| **Date & time of controller awareness** | `aware_at` from the head of the result file | Mandatory |
| **Reasons for late notification** | Free text | Visible when awareness + 72h has passed at filing — use template 4 in `templates-authority.md` |
| How was the breach discovered? | a) controller detection b) processor detection & communication c) data subject d) external party e) press f) other | — |
| Further description of discovery | e.g., IDS/EDR alert, coordinated vulnerability disclosure | — |
| Date of notification by other party | Approximate if unknown | Only if discovered via b)–f) — for processor discovery this is the date the processor informed the controller |
| Further timeline comments | Duration of C/I/A impacts, **the processor's own awareness time**, estimation methods | — |

**From the result file:** `aware_at`, `aware_basis` and (processor cases) `controller_informed_at` fill this section. Always record both times when a processor was involved.

### 3.2 Nature, Circumstances, Summary

| Field | Options / Content |
|-------|-------------------|
| Nature of the breach | Confidentiality / Integrity / Availability (multi-select) |
| Type of confidentiality breach | a) exfiltrated/disclosed b) likely exfiltrated/disclosed (no evidence) c) NOT exfiltrated/disclosed (reasonable evidence) d) not possible to assess e) to be determined *(incomplete only)* |
| Data unintelligible / individuals not identifiable? | a) yes, protection intact (e.g., secure encryption) b) protective measures likely subvertible (e.g., key exposure, technical weakness) c) no d) not possible to assess e) to be determined *(incomplete only)* — **this is the Art. 34(3)(a) screen; see `legal-points.md` section 5 and `art34-communication.md`** |
| Type of integrity breach | a) altered, no evidence of wrong use b) altered + wrong use, recoverable c) altered + wrong use, NOT recoverable |
| Type of availability breach | a) temporary b) permanent c) not determined — assess from the data subject's perspective |
| **Nature of the incident** (taxonomy, pick all that fit) | a) abuse of access privileges by employee · b) encrypted device / ransomware · c) hacking / malware · d) phishing / social engineering · e) security vulnerability exploited (CVE / zero day) · f) unauthorised access in IT systems · g) data exfiltration · h) wrong data subject's data shown (record mix-up) · i) device lost or stolen · j) e-waste (data on obsolete device) · k) incorrect paper disposal · l) mail lost or opened / misdelivery (post/email) · m) misconfiguration · n) incorrect access permissions (cloud storage, shared folder) · o) paper lost/stolen/insecure · p) data deleted/destroyed · q) data displayed to wrong recipient · r) data sent by mistake (post/email) · s) email to multiple recipients without BCC / open distribution list · t) technical malfunction · u) unauthorised data modification · v) unintended publication (public link / website / shared drive) · w) verbal unauthorised disclosure · x) to be determined · y) other |
| Cause of the breach | a) internal non-malicious b) internal malicious c) external non-malicious d) external malicious e) to be determined *(incomplete only)* f) unknown — **maps to the CB malicious-intent factor** |
| Further description of the nature | Detection, awareness, cause, root cause if known, and the facts grounding each conclusion |
| Systems / software / services / infrastructure involved | Group semantically (production DBs, test infrastructure, software, services) with location |

**From the result file:** section 5 (what happened) fills the taxonomy and cause fields.

### 3.3 Data Subjects Concerned

| Field | Options / Content |
|-------|-------------------|
| Categories of data subjects | a) customers (incl. prospects) b) employees (former/current/candidates) c) military or law-enforcement staff d) minors e) patients f) students g) subscribers h) users i) vulnerable individuals (specify why) j) additional (describe) k) not yet known *(incomplete only)* — **categories d/e/i trigger the VULNERABLE flag** |
| Number of data subjects | exact / approximate / cannot be determined / to be determined *(incomplete only)* + the number |

### 3.4 Data Records Concerned

| Field | Options / Content |
|-------|-------------------|
| Type of breached data | a) basic data b) contact details c) biometric d) criminal convictions/offences e) political opinions f) racial or ethnic origin g) religious/philosophical beliefs h) sex life/sexual orientation i) trade-union membership j) genetic k) health l) economic & financial m) employment-related health n) identification data (national ID) o) location p) official documents (scans) q) payment methods r) profile data s) user credentials t) not yet known *(incomplete only)* u) additional — **DPC mapping: c–k and m → 4 (Art. 9/10); l, q → 3; o, r (and similar behavioural data, e.g. purchase/order histories) → typically 2; a, b → 1, subject to contextual adjustments** |
| Number of records | exact / approximate / cannot be determined / to be determined *(incomplete only)* + number. **Distinguish records from persons** — "5 data types about 100 people" ≠ "100 data types about 5 people"; state both dimensions |

### 3.5 Measures in Place When the Breach Occurred

Multi-select + description: a) pseudonymisation · b) backup/recovery plan · c) data encryption · d) DP & infosec policies · e) DP & security training · f) incident log · g) levels of access to data · h) logical access control (e.g., MFA) · i) periodic audits · j) physical access control · k) up-to-date IT systems · l) other. If §3.2 flagged measures as likely subvertible, detail that here.

**From the result file:** the safeguards named in section 5.

## §4 Further Information

| Field | Options / Content |
|-------|-------------------|
| **4.1 Likely consequences** per breach type | Confidentiality: disclosed beyond policy scope / linkable to other data / usable for other or unlawful purposes / other / under assessment *(incomplete only)*. Integrity: invalid data used / validly-modified data misused / other. Availability: inability to access services / service disruption / other |
| Nature of potential impact on data subjects | a) loss of control b) limitation of rights c) discrimination d) identity theft/usurpation e) fraud f) financial loss g) unauthorised reversal of pseudonymisation h) reputational damage i) loss of confidentiality of data under professional secrecy j) disclosure to unauthorised third parties k) significant economic or social disadvantage l) physical or mental harm m) damage to property n) other o) to be determined |
| Severity of potential impacts | Minor / Moderate / Severe / To be determined — select the highest plausible |
| **4.2 Outcome of the risk assessment** | a) **likely to result in a high risk** b) likely to result in a (not high) risk c) **unlikely to result in a risk** d) additional information needed *(incomplete only)* — **this is the Art. 33(1) / Art. 34(1) conclusion in section 5 of the result file** |
| Description of the risk assessment | "Please describe the methodology used and the relevant factors" → state the factors the controller weighed (EDPB 9/2022 paras 105 to 118) and, if used, the ENISA 2013 score marked as an aid — paste the reasoning from section 5 here |
| **4.3 Measures taken** to address/mitigate | From the Mitigation Playbook — state to what extent each measure resolves the issue |
| **4.4 Measures to prevent recurrence** | a) anonymisation b) backup/recovery c) change of processes d) encryption e) policies f) training g) erasure h) incident log i) access levels j) logical access control k) audits l) physical access control m) pseudonymisation n) up-to-date systems o) other + description |

## §5 Communication to Data Subjects

| Field | Options / Content |
|-------|-------------------|
| Communicated? | a) yes b) no, will be on [date] / date TBD c) no, investigation ongoing *(incomplete only)* d) no — not high risk (Art. 34(1) not met) e) no — an **Art. 34(3) condition** is met |
| Date informed / planned date | Per answer above |
| Which Art. 34(3) condition | (a) protection measures applied (e.g., encryption rendering data unintelligible) · (b) subsequent measures ensure high risk no longer likely · (c) disproportionate effort → public communication or equally effective measure instead — + description of why and the measures taken (see [art34-communication.md](art34-communication.md)) |
| All or subset informed | all / not all + reasons per subgroup (unreachable, other laws, phased) |
| Means of communication | individual (letter/email/personal) / public announcement (website/press/social) / other |
| Content of the information sent | Paste the actual text, or provide means for the SA to consult it |

**From the result file:** `decision_people`, `people`, and the Art. 34 reasoning in section 5.

## §6 Other Issues

| Field | Options / Content |
|-------|-------------------|
| **6.1** Reported to police/judicial authorities as criminal offence? | yes / no / unknown |
| Notified to other authorities or bodies under other legislation (e.g., national cyber security centre)? | yes / no / unknown — + which authority and its case ID. **Feed from the Sectoral Parallel-Regime Screen** (NIS2/CSIRT, DORA, eIDAS, AI Act Art. 73, ePrivacy, insurance) |
| **6.2 Cross-border (EEA-established controller):** cross-border processing? | yes / no / unknown — only if controller established in the EEA |
| Lead SA · EEA countries with establishments · EEA countries with affected subjects · **approximate number of data subjects per country** · SAs notified/to be notified | The template carries the full EEA SA list incl. all German federal/Land authorities — use the SA routing from the Cross-Border Rules |
| **6.3 Non-EEA-established controller** (GDPR via Art. 3(2)) | EEA countries with affected subjects · per-country subject counts · **every SA notified or to be notified** (no one-stop-shop — Guidelines 9/2022 v2.0 para 73) |

## §7 Attachments

Inventory — dated copies of: a) communication to data subjects · b) risk assessment · c) research/forensic report (cyber incidents) · d) ransomware note · e) phishing message · f) internal breach-notification procedure · g) internal deletion/destruction policy for outdated data · h) communication to wrong recipients · i) external notification/message of the breach · j) other.

**Phishing note (from the template):** split the affected communications into three categories — the mailbox owner/data subject, data subjects who received a phishing mail, and data subjects whose data was in the compromised mailbox.

**From the result file:** make the attachment list (`templates-authority.md`, template 9) and reconcile it against this list — every claimed attachment must exist and be dated.

---

## Mapping from the result file to the template

| Result file | Template destination |
|---|---|
| `personal_data_breach`, section 5 (type) | 3.2 nature fields |
| `aware_at`, `controller_informed_at`, deadline output | 3.1 timeline (awareness, processor date, reasons for late notification) |
| ENISA score, if used (marked as an aid) | 4.2 description of the method |
| risk reasoning in section 5, `risk` | 4.2 outcome (a, b or c) and description |
| encryption and key facts | 3.2 "unintelligible" field and section 5 |
| number and kind of people, vulnerable people | 3.3 and 3.4 |
| measures (section 2, log) | 4.3 and 4.4 |
| `people`, `decision_people`, Art. 34 reasoning | 5 |
| `other_regimes_to_check` | 6.1 |
| `cross_border`, countries | 6.2, 6.3 |
| open points (section 3) | every `[UNKNOWN - investigate]`; choose "Incomplete" when open points affect mandatory fields or the Art. 33(3) content, and say when you will supplement; small gaps alone do not force it |

## Output rules

1. Offer the layout when the result says the authority is to be notified; on request otherwise.
2. Write it as Markdown. A Word version is possible if the user asks.
3. Put the status note from the top of this file, with the date, at the top of every
   file you emit.
4. If the notification is Incomplete, list the open fields and the date by which you
   will supplement (Art. 33(4)) at the top.
5. For follow-up or withdrawal, give the number of the earlier notification and use
   the letters in `templates-authority.md`.
