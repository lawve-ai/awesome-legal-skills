# DPIA Risk Scoring Methodology

5×5 semi-quantitative risk assessment matrix. Risks are assessed from the **data subject's perspective** per Art. 35(1) and (7)(c) GDPR, EDPB Guidelines WP 248 rev.01, and the EDPB DPIA Template v1.0 (March 2026).

**The matrix is a working aid. A score never decides whether a high risk remains or whether the authority is consulted.** That decision is made in words, after the matrix: see "Residual risk assessment in words" below.

## Contents
- Likelihood and severity scales
- Risk level matrix and thresholds
- Modulating factors, the two tracks, the register format
- Recommendation (four values)
- Residual risk assessment in words
- Scoring discipline

---

## Likelihood Scale

| Score | Level | Anchor Description |
|-------|-------|--------------------|
| 1 | **Negligible** | Theoretically possible but no realistic scenario under current conditions. Extensive, proven safeguards in place. No known precedent in similar contexts. Would require extraordinary and unlikely combination of failures. |
| 2 | **Limited** | Unlikely under normal operating conditions. Would require an unusual combination of failures or deliberate, sophisticated attack. Safeguards exist but are not foolproof. Rare precedent in the sector. |
| 3 | **Moderate** | Could occur in foreseeable circumstances. Some precedent exists in similar processing contexts. Safeguards reduce but do not eliminate the possibility. Requires attention but not an immediate concern. |
| 4 | **Significant** | Likely to occur without additional safeguards. Has occurred in comparable contexts or organizations. Current controls are insufficient. Active threat vectors exist. |
| 5 | **Maximum** | Almost certain to occur or is inherent in the processing design. Would require affirmative countermeasures to prevent. Known, active exploitation in the sector. |

### Factors increasing likelihood
- Processing at scale (larger attack surface)
- Internet-connected systems vs. air-gapped
- Multiple data recipients, complex processor chains
- Novel technology with unproven security posture
- Weak or absent access controls / encryption
- Inadequate staff training or awareness
- History of incidents in the sector or organization
- High attractiveness of data to malicious actors
- Regulatory enforcement trend in this area

### Factors reducing likelihood (through mitigations)
- Strong encryption at rest and in transit with sound key management
- Effective pseudonymization with technically separated keys (EDPB 2025 Guidelines)
- Edge/local processing instead of cloud transmission (EDPB 1/2020)
- Robust access controls (RBAC/ABAC, MFA, privileged access management)
- Regular security testing, penetration testing, red teaming
- Staff training and security awareness programs
- Incident detection and response capabilities (SIEM, SOC)
- Data minimization practiced in reality, not just in policy

---

## Severity Scale (Impact on Data Subject)

| Score | Level | Anchor Description |
|-------|-------|--------------------|
| 1 | **Negligible** | Minor inconvenience the data subject can easily overcome. No lasting effect. Example: receiving unwanted marketing email, minor administrative annoyance. |
| 2 | **Limited** | Temporary difficulties the data subject can overcome with some effort. No permanent damage. Example: need to re-register for a service, minor financial cost (< €100), temporary anxiety. |
| 3 | **Significant** | Serious difficulties that can be overcome but with real effort, time, or cost. Example: blacklisting requiring dispute, financial cost (€100–€10,000), health concern requiring medical attention, employment difficulty. |
| 4 | **High** | Serious consequences that may be irreversible or very difficult to overcome. Example: long-term financial damage, job loss, health deterioration, relationship breakdown, significant psychological harm. |
| 5 | **Maximum** | Devastating, potentially irreversible consequences. Example: endangerment of life or physical safety, permanent financial ruin, severe discrimination with lasting social exclusion, loss of liberty. |

### Factors increasing severity
- Sensitivity of data (Art. 9 > financial > behavioral > basic contact)
- Vulnerability of data subjects (children, employees, patients)
- Irreversibility of harm (genetic disclosure, reputational damage)
- Power imbalance between controller and data subject
- Essential nature of affected service (banking, healthcare, housing, employment)
- Number of individuals affected (wider impact = higher aggregate severity)
- Difficulty of remediation for the individual
- Cascading effects (one harm enabling further harms)

### Factors reducing severity (through mitigations)
- Data minimization limits scope of potential harm
- Pseudonymization reduces identifiability
- Transparency enables informed decisions and protective action
- Effective rights mechanisms enable remediation
- Rapid breach notification enables protective measures
- Human oversight of automated decisions reduces error persistence
- Compensation or insurance mechanisms for financial harm

---

## Risk Level Matrix

Risk Score = Likelihood × Severity

|  | **Sev. 1** | **Sev. 2** | **Sev. 3** | **Sev. 4** | **Sev. 5** |
|---|:---:|:---:|:---:|:---:|:---:|
| **Lik. 5** | 5 Med | 10 High | 15 VHigh | 20 VHigh | 25 VHigh |
| **Lik. 4** | 4 Med | 8 High | 12 High | 16 VHigh | 20 VHigh |
| **Lik. 3** | 3 Low | 6 Med | 9 High | 12 High | 15 VHigh |
| **Lik. 2** | 2 Low | 4 Med | 6 Med | 8 High | 10 High |
| **Lik. 1** | 1 Low | 2 Low | 3 Low | 4 Med | 5 Med |

### Risk Level Thresholds

| Score Range | Level | Implication |
|-------------|-------|-------------|
| **1–3** | **Low** | Document and monitor. No specific action beyond existing safeguards. |
| **4–6** | **Medium** | Action recommended. Implement additional safeguards. Monitor effectiveness. |
| **7–12** | **High** | Action required. Mitigation needed before the processing starts. The residual risk assessment in words (below) still has to be made: "High" is covered by it. |
| **13–25** | **Very High** | Fundamental redesign likely needed. The residual risk assessment in words (below) still has to be made: "Very High" is covered by it, not settled by it. |

These level names and ranges are this skill's own working scale. They are not
legal terms and do not map one to one onto the "high risk" of Art. 35(1) and
Art. 36(1); no official text defines such a mapping.

**Acceptability caveat (EDPB 2026, fn. 9):** A risk may be deemed non-acceptable even at low likelihood if the potential severity is very high. Extremely serious consequences for data subjects can make a risk unacceptable regardless of how rarely the event is expected to occur.

---

## Modulating Factors

Modulating factors are characteristics that increase or decrease the likelihood or severity of a risk **without being the primary source of the corresponding threat** (EDPB Template 2026, §37). They adjust the baseline L×S score to reflect real-world context.

**Mechanism:** A modulating factor can shift the final risk level ±1 tier from the raw L×S score. This is not a formula multiplier — it is a documented, justified contextual adjustment.

### Aggravating factors (upward)
- Very large number of affected data subjects
- High data sensitivity (Art. 9 categories, financial, biometric)
- Data subjects in dependency or vulnerability (children, patients, workers, migrants)
- High exposure to external adversaries (public-facing systems, high-value targets)
- Cross-border processing increasing jurisdictional complexity

### Mitigating factors (downward)
- Effective design choices from Section 2.3 measures (encryption, access controls, pseudonymization)
- Narrow scope limiting blast radius
- Strong operational controls with demonstrated effectiveness
- Low attractiveness of data to adversaries

### Application
For each risk in the register, document applicable modulating factors and whether they warrant an adjustment. Most risks will not be adjusted — modulating factors are the exception, not the rule. Always justify: "Adjusted from High to Very High because data subjects are children in a dependency relationship with the controller."

---

## Two Risk Tracks

The EDPB 2026 template distinguishes two categories of risk. Both are assessed using the same L×S + modulating factors methodology and appear together in the risk register.

### Track A — Inherent-by-Design Risks

Risks that exist **when everything works exactly as designed and all actors follow the rules**. These flow from the personal data processed, the purpose, and the nature/scope/context of the processing.

Sources: data types collected, retention periods, scope of profiling, breadth of sharing, use of unique identifiers, algorithmic design choices.

Examples: linking risk from combining datasets, identification risk from data granularity, profiling bias inherent to algorithm design, disclosure risk from data sharing arrangements, inaccuracy from processing scope.

Maps to: EDPB Template Section 3.1 and most entries in `risk-catalog.md`.

### Track B — Operational Risks

Risks from **non-default, accidental, unlawful, or abnormal events** — when something deviates from the intended, compliant state.

Must identify at minimum three standard threat vectors:
1. **Illegitimate access** — unauthorized disclosure, exfiltration, insider abuse
2. **Undesired modification** — data corruption, injection, accidental overwrite
3. **Data disappearance** — deletion, ransomware, system failure, retention expiry error

Sources: software bugs, misconfigurations, wrong access rights, operational errors (wrong recipient, wrong dataset, forgotten de-provisioning), unpatched vulnerabilities, insider abuse, external attacks (phishing, ransomware).

Maps to: EDPB Template Section 4.1.a and Track B entries in `risk-catalog.md`.

### Combined Assessment

Both tracks feed into a single inherent risk assessment table (EDPB Section 4.1.c). Track labels in the risk register enable reviewers to distinguish design-inherent concerns from security/operational ones.

---

## Risk Register Format

| Risk ID | Track | Description | Rights Category | L | S | Score | Modulating Factors | Adjusted Level | Status |
|---------|-------|-------------|-----------------|---|---|-------|--------------------|----------------|--------|

- **Track:** A (inherent-by-design) or B (operational)
- **Modulating Factors:** Brief note of applicable aggravating/mitigating factors, or "—" if none
- **Adjusted Level:** Final risk level after modulating factor adjustment (Low / Medium / High / Very High)
- **Status:** For the residual risk register: implementation status of the corresponding mitigation (Planned / Partially Implemented / Implemented)

---

## Recommendation (four values)

The skill proposes one of four recommendations. The decision is the
controller's (Art. 24(1), 35(1)). Never write "approved" or "rejected".

| Recommendation (`result-format.md` code) | Meaning |
|---|---|
| **Proceed** (`proceed`) | The legal basis is shown (Art. 6, and Art. 9(2) or Art. 10 where needed), no high risk remains once the measures are taken into account, every measure the assessment relies on is in place, no stop or blocking open point is left, and no national law requires consultation or authorisation (Art. 36(5)). |
| **Proceed with conditions** (`proceed_with_conditions`) | The legal basis is shown and no high risk remains if the measures are taken. List each measure not yet in place as a condition before the start, with a reference to the measure. Not while a national law requires consultation or authorisation (Art. 36(5)). |
| **Consult the authority before starting** (`consult_authority`) | A high risk remains, or national law requires consultation or prior authorisation (Art. 36(5)); the latter holds whatever the residual risk. The processing does not start before the controller has consulted (Art. 36(1)), or has the authorisation where one is required; silence of the authority is no approval (`consultation-art36.md`). |
| **Redesign or abandon** (`redesign_or_abandon`) | The risks are not acceptable, a required test cannot be passed, or the controller chooses to stop. |

The advice of the data protection officer does not produce a recommendation by
itself. If the officer advises against the processing, record the advice (date,
whole or part) and what the controller decides on it (`full-assessment.md`
section 3). "Abandon on the officer's advice" may be offered as one possible
decision; the EDPB explainer to its template (para. 49, a consultation text, not
law) lists it among the reasons to abandon.

## Residual risk assessment in words

After the matrix, answer in words: **does a high risk remain once the measures
are taken into account, including a rare but very grave harm?**

1. Name the measures the answer rests on and say in words what each one changes
   (which risk; likelihood, severity or both). A link or code is not enough.
2. Each measure not yet in place, including each one the skill proposes, is a
   **condition before the start**; the recommendation is then at most "proceed
   with conditions". `measures_not_in_place` equals the number of conditions.
3. If a high risk remains: "consult the authority before starting" or "redesign
   or abandon".
4. If this cannot be said yet: `high_risk_remains: open`, status `draft`, the
   recommendation written as provisional and never plain `proceed`.
5. No level name decides: "High" and "Very High" both go through this question.
6. The skill proposes; the user confirms. The skill never certifies that a
   measure is implemented.

Law: Art. 35(7)(d) and Art. 36(1) (read 2026-12-20); WP 248 rev.01, section
III.E, pp. 18-19 (the sentence is on p. 19): "Whenever the data controller cannot find sufficient measures to
reduce the risks to an acceptable level (i.e. the residual risks are still
high), consultation with the supervisory authority is required."

---

## Scoring Discipline

1. **Always justify scores with reference to the anchor descriptions.** "Likelihood 3 because precedent exists in the sector (X incident at comparable organization) and current access controls are standard but not hardened."

2. **Score inherent risk first, then re-score as residual risk after additional mitigations.** This shows the effect of safeguards and makes the DPIA defensible. Inherent risk assumes the baseline set of measures already in place; residual risk reflects the level after additional measures. A measure that is only planned is a condition before the start, not an effect already achieved.

3. **Mitigations primarily reduce likelihood.** Encryption, access controls, and pseudonymization reduce the probability of the risk materializing. They rarely reduce severity — if the risk does materialize despite safeguards, the impact on the data subject is often unchanged. Note: mitigations that are already part of the baseline design are reflected in the inherent risk score; only *additional* mitigations (Section 4.2) affect the residual risk score.

4. **Severity is largely inherent to the data and context.** The sensitivity of data, vulnerability of subjects, and nature of the service determine severity. Mitigations can sometimes reduce severity (e.g., data minimization means less data exposed if breached), but the effect is smaller than on likelihood.

5. **Be honest about uncertainty.** If scoring is genuinely difficult, give a range and explain: "Likelihood is between 2 and 3 depending on whether the cloud provider's supplementary measures are effective against government access requests."

6. **Avoid the "medium-medium" trap.** Untrained assessors default to the center of the matrix. Use the anchor descriptions to force honest calibration. A 3×3 should be justified, not a default.
