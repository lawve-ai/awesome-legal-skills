# EDPB Nine Criteria for "High Risk" — WP 248 rev.01

Central EU-level guidance. EDPB Endorsement 1/2018 confirms WP29 documents remain valid as EDPB Guidelines.

Source: Guidelines on Data Protection Impact Assessment (DPIA) and determining whether processing is "likely to result in a high risk" for the purposes of Regulation 2016/679, WP 248 rev.01 (adopted 4 April 2017, revised 4 October 2017).

Official references: EC Newsroom doc_id=47711, mirrored by UOOU, Datatilsynet, and multiple SAs. The criteria text below was compared with WP 248 rev.01 on 2026-12-20; the examples after each criterion are this skill's own illustrations unless a pinpoint is given.

## Contents
- Art. 35(3): the three cases
- The nine criteria
- Two-criteria rule
- Annex 2 of WP 248 (the four headings)
- Several states (how to use the national lists)

---

## Art. 35(3) — The three cases (check first)

If one of these three cases applies, an assessment is required. No criteria
analysis and no balancing is needed. The one exception is Art. 35(10) (a law
with its own general impact assessment; see `threshold-steps.md` step 3).

**(a) Systematic and extensive evaluation of personal aspects** based on automated processing, including profiling, on which decisions are based that produce legal effects or similarly significantly affect the natural person.
- Credit scoring, e-recruiting, algorithmic insurance pricing, automated loan decisions, AML risk profiling, recidivism prediction.
- "Systematic and extensive" sets a higher bar than simple automated processing. One-off automated checks may not qualify.
- "Legal effects" = denial of citizenship, benefits, border entry, contract termination by algorithm.
- "Similarly significant effects" = credit denial, insurance refusal, algorithmic service access.

**(b) Large-scale processing of special categories of data** (Art. 9(1)) or data relating to criminal convictions and offences (Art. 10).
- Hospital/regional health databases, genetic research repositories, biometric employee identification systems, criminal intelligence databases.
- "Large scale" distinguishes a single doctor's practice (not large scale) from a hospital system (large scale).
- The four factors for "large scale": number of data subjects, volume of data, duration, geographic extent.

**(c) Systematic monitoring of a publicly accessible area on a large scale.**
- City-wide CCTV, drone surveillance, public Wi-Fi/Bluetooth tracking, smart city sensor networks.
- "Publicly accessible" includes privately owned spaces open to the public (shopping malls, train stations).
- "Systematic" = pre-arranged, organized, methodical, continuous or at regular intervals.

---

## The Nine Criteria

### 1. Evaluation or Scoring
Profiling and predicting aspects concerning data subjects: work performance, economic situation, health, personal preferences, interests, reliability, behavior, location, movements.

Indicators: credit scoring agencies, behavioral marketing profiles, employee performance scoring, insurance risk profiling, tenant screening, customer churn prediction, fraud propensity scoring, AI personality/sentiment assessment (e.g., voice analysis in call centers).

### 2. Automated Decision-Making with Legal or Similarly Significant Effect
WP 248 ties this criterion to Art. 35(3)(a): processing that aims at taking decisions producing "legal effects concerning the natural person" or which "similarly significantly affects the natural person". It is related to, but not the same as, Art. 22. Art. 22(1) covers a decision "based solely on automated processing", not a "mostly" automated one. A score handed to a third party can fall under Art. 22 where that party "draws strongly" on it (CJEU, 7 December 2023, C-634/21, para. 73).

Art. 22(2) to (4) (EUR-Lex, ELI 2016/679, read 2026-12-20): paragraph 1 does
not apply if the decision "(a) is necessary for entering into, or performance
of, a contract between the data subject and a data controller; (b) is
authorised by Union or Member State law to which the controller is subject and
which also lays down suitable measures to safeguard the data subject's rights
and freedoms and legitimate interests; or (c) is based on the data subject's
explicit consent" (para. 2). In the cases of points (a) and (c) the controller
"shall implement suitable measures to safeguard the data subject's rights and
freedoms and legitimate interests, at least the right to obtain human
intervention on the part of the controller, to express his or her point of view
and to contest the decision" (para. 3). Such decisions "shall not be based on
special categories of personal data referred to in Article 9(1), unless point
(a) or (g) of Article 9(2) applies and suitable measures to safeguard the data
subject's rights and freedoms and legitimate interests are in place" (para. 4).
Whether an exception applies in the case is not decided here: ask, or write
"not checked".

Indicators: automatic refusal of online credit applications, algorithmic denial of insurance, content moderation bans with significant consequences, automated border control decisions, dynamic pricing excluding individuals from essential goods.

Key nuance: a human in the loop does not remove this criterion or Art. 35(3)(a). WP 251 rev.01 (section VI, p. 29, read 2026-12-20): "Article 35(3)(a) refers to evaluations including profiling and decisions that are 'based' on automated processing, rather than 'solely' automated processing. We take this to mean that Article 35(3) (a) will apply in the case of decision-making including profiling with legal or similarly significant effects that is not wholly automated, as well as solely automated decision-making defined in Article 22(1)." So test a systematic and extensive evaluation and its consequential decisions even where a person approves them. Art. 22 ("solely" automated) is a separate test: ask for the facts on the person's real discretion and actual reliance on the system, and whether an exception and safeguards apply. How much human involvement takes a decision out of Art. 22 is not settled here: write "not checked" and name the EDPB.

### 3. Systematic Monitoring
Processing used to observe, monitor, or control data subjects. "Systematic" means pre-arranged, organized, methodical, as part of a plan.

Indicators: CCTV (public or workplace), employee email/internet monitoring, DLP systems, fleet management/GPS tracking, smart metering, online behavioral tracking (cookies, fingerprinting, cross-site), location tracking via mobile/IoT, drone surveillance, connected vehicle telemetry.

Data subjects may not be aware of the collection or its extent — this amplifies risk.

### 4. Sensitive Data or Data of a Highly Personal Nature
Art. 9 special categories: racial/ethnic origin, political opinions, religious/philosophical beliefs, trade union membership, genetic data, biometric data processed for the purpose of uniquely identifying a natural person (not every biometric data), health data, sex life/sexual orientation.

Art. 10: criminal convictions and offences. These are **not** Art. 9 data; WP 248 names them next to Art. 9 data under this criterion.

Beyond Art. 9/10 — data of a highly personal nature. WP 248 rev.01 (pp. 9-10,
read 2026-12-20): "Beyond these provisions of the GDPR, some categories of data
can be considered as increasing the possible risk to the rights and freedoms of
individuals. These personal data are considered as sensitive (as this term is
commonly understood) because they are linked to household and private
activities (such as electronic communications whose confidentiality should be
protected), or because they impact the exercise of a fundamental right (such as
location data whose collection questions the freedom of movement) or because
their violation clearly involves serious impacts in the data subject's daily
life (such as financial data that might be used for payment fraud). In this
regard, whether the data has already been made publicly available by the data
subject or by third parties may be relevant." The criterion "may also include
data such as personal documents, emails, diaries, notes from e-readers equipped
with note-taking features, and very personal information contained in
life-logging applications". So location data count where their collection
"questions the freedom of movement"; WP 248 does not say that every location
data is highly personal. Say which of the three reasons applies and on which
fact; if the facts do not show one, write "unknown", not "met".

### 5. Data Processed on a Large Scale
No fixed numerical threshold. Four assessment factors:

| Factor | Indicators of Large Scale |
|--------|--------------------------|
| Number of data subjects | Percentage of relevant population, absolute numbers in thousands+ |
| Volume of data | Comprehensive profiles vs. single data points; range of data items |
| Duration | Continuous/permanent vs. one-time; months or years of retention |
| Geographic extent | Regional, national, multi-country vs. single office/location |

EDPB examples: hospital patient data = large scale. Individual physician = not large scale. Search engine queries = large scale. Small law firm clients = not large scale.

### 6. Matching or Combining Datasets
Data from two or more processing operations performed for different purposes and/or by different controllers, "in a way that would exceed the reasonable expectations of the data subject" (WP 248).

Indicators: data enrichment from third-party sources, cross-service data combination within platform ecosystems, post-merger data integration, open data + personal data for profiling, AI training data from multiple sources, smart city platforms combining CCTV + transport + mobile data.

Core risk: function creep — data collected for one purpose repurposed when combined, undermining purpose limitation (Art. 5(1)(b)).

### 7. Data Concerning Vulnerable Data Subjects
WP 248 rev.01 (p. 10, read 2026-12-20): this is a criterion "because of the
increased power imbalance between the data subjects and the data controller,
meaning the individuals may be unable to easily consent to, or oppose, the
processing of their data, or exercise their rights". Vulnerable data subjects
"may include children (they can be considered as not able to knowingly and
thoughtfully oppose or consent to the processing of their data), employees,
more vulnerable segments of the population requiring special protection
(mentally ill persons, asylum seekers, or the elderly, patients, etc.), and in
any case where an imbalance in the relationship between the position of the
data subject and the controller can be identified."

- WP 248 names **employees**: count this criterion whenever staff are the data subjects.
- WP 248 does **not** name job applicants. Whether they count rests on its last
  words, "any case where an imbalance ... can be identified": name the fact
  that shows the imbalance (for example that the controller alone decides on
  the application) and write "met" on that fact; if no such fact is given,
  write "unknown". Never write that WP 248 names applicants.
- Where vulnerability exists, "consent" as legal basis is generally unreliable
  (the skill's own reading): consider other bases and stronger safeguards.

### 8. Innovative Use or Application of New Technological or Organizational Solutions
Novel technology or existing technology in novel application where personal/social consequences are not yet fully understood.

Current examples: generative AI/LLMs (EDPB Opinion 28/2024), facial recognition (especially real-time public), brain-computer interfaces, IoT ecosystems (EDPB Guidelines 1/2020), blockchain for personal data (immutability vs. erasure), emotion/sentiment AI, digital twins, synthetic data from personal data, biometric payment systems.

The risk lies in unknown consequences, not novelty per se. A new technology with well-understood privacy implications may score lower than familiar technology in genuinely novel context.

### 9. Processing that Prevents Exercising a Right or Using a Service or Contract
Processing aimed at allowing, modifying, or refusing data subject's access to a service or entry into a contract.

Indicators: bank screening against blacklists to deny accounts, algorithmic service access determination, credit bureau checks blocking loans, insurance refusals on automated assessment, platform bans from content moderation, shared industry blacklists (non-paying tenants, fraudulent customers), insolvency registers for exclusionary purposes.

This is about the **effect** on the data subject's ability to act, not mere data collection.

---

## Two-Criteria Rule — Application

Source: WP 248 rev.01, section III.B.a and b (pp. 11-12, read 2026-12-20).

**Two or more criteria met:** "In most cases" an assessment is required. The
controller may still conclude "not required", but then "should justify and
document the reasons for not carrying out a DPIA, and include/record the views
of the data protection officer". Write the reason in the result (`no_reason`);
the check program reports an error without it.

**One criterion met:** WP 248 says an assessment can still be required "in some
cases". Weigh how strongly the criterion applies, how serious the possible
harm is, and whether an entry of the list of the competent authority matches.

**No criterion met:** an assessment is probably not required. Still check the
list of the competent authority and write down the analysis.

**Best practice:** when in doubt, carry out the assessment. A missing one can
cost, under Art. 83(4)(a) (read 2026-12-20), administrative fines "up to
10 000 000 EUR, or in the case of an undertaking, up to 2 % of the total
worldwide annual turnover of the preceding financial year, whichever is
higher".

---

## Annex 2 of WP 248 — Criteria for an acceptable DPIA

WP 248 rev.01, Annex 2, p. 22 (read 2026-12-20). The Working Party proposes
these criteria to assess whether a DPIA, or a methodology to carry one out, is
sufficiently comprehensive. Four headings:

1. "a systematic description of the processing is provided (Article 35(7)(a))":
   nature, scope, context and purposes; personal data, recipients and storage
   period; a functional description; the assets; compliance with approved codes
   of conduct (Article 35(8)).
2. "necessity and proportionality are assessed (Article 35(7)(b))": the measures
   envisaged to comply with the Regulation, taking into account "measures
   contributing to the proportionality and the necessity of the processing"
   (purposes, lawfulness under Article 6, data minimisation, limited storage)
   and "measures contributing to the rights of the data subjects" (information;
   access and portability; rectification and erasure; objection and
   restriction; processors; international transfers; prior consultation). The
   full list with pinpoints is in `full-assessment.md` section 2.
3. "risks to the rights and freedoms of data subjects are managed (Article
   35(7)(c))": origin, nature, particularity and severity; risk sources;
   impacts; threats; likelihood and severity; measures to treat the risks.
4. "interested parties are involved": "the advice of the DPO is sought (Article
   35(2))" and "the views of data subjects or their representatives are sought,
   where appropriate (Article 35(9))".

These map to Art. 35(7)(a) to (d) and Art. 35(2), (8), (9).

---

## Several states: how to use the national lists

The earlier rules of this file on several states ("check every list where
servers or data subjects are", "the strictest list wins", "the one-stop-shop does
not limit which lists apply", "consult the lead authority in every case") had no
official source and are withdrawn. What the official texts say:

- Each authority makes its own list (Art. 35(4)) and is competent on its own
  territory (Art. 55(1)); the authority of the main or single establishment is
  lead authority for cross-border processing (Art. 56(1)); Art. 55(2) applies
  to public-task bases and excludes Art. 56 there.
- No official text read says which Member State's list governs when one
  processing touches several states, or that the strictest list wins.

So, for threshold step 5 (`threshold-steps.md`): check **first** the list of the
competent (lead) authority and put the result in `national_list_match`; say plainly
that no official text read settles which list governs; show **apart**, marked as a
precaution, a stricter list of another state concerned where a country file
exists; for a state without a file write "not reproduced here" and name the
authority. The user decides on the precaution, and the result records the
choice and the reason.

In the result, a short table helps: state, why it is concerned (establishment,
data subjects), list checked (version, date), entry, match or no match, and
whether it is "list of the competent (lead) authority" or "precaution".

For Art. 36 with several states: Art. 56(6) makes the lead authority "the sole
interlocutor of the controller or processor for the cross-border processing";
EDPB Guidelines 8/2022 para. 21 (read 2026-12-20) names "consulting for a risky
processing activity" among the duties for which the lead authority matters. So
for cross-border processing with a lead authority, consult it; for local
processing or Art. 55(2) cases, the local authority (`consultation-art36.md`
section 1). Let the user confirm with the authority.
