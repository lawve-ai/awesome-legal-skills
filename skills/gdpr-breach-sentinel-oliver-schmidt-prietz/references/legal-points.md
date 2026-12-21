# Legal points (breach notification)

Read this file whenever you write a legal sentence in a result, and when a rule in
`SKILL.md` needs its source. Every point below was read in the official text on
**21 December 2026**. Nothing here comes from memory. A point marked "not checked"
was not read: say so in the result (section "Not checked"), do not fill the gap.

**Check again if you rely on this file later than six months after 21 December 2026**
(after 21 June 2027), and at once if a new EDPB text, a Council or Parliament act
or a German amendment is announced. Law, guidance and the German pages change.

Texts read: GDPR (Reg. 2016/679); EDPB Guidelines 9/2022 v2.0 on breach
notification ("EDPB 9/2022"); EDPB Guidelines 01/2021 v2.0 ("EDPB 01/2021", the
18 examples, see `edpb-cases.md`); Reg. 1182/71; BDSG ss. 41, 42, 43; TKG s. 169; UK GDPR Arts. 3, 33, 34 (legislation.gov.uk, revised text);
NIS2 (Dir. 2022/2555); BSIG ss. 28, 32; CRA (Reg. 2024/2847) Arts. 2, 14, 69, 71; DORA (Reg. 2022/2554) and Del. Reg. 2025/301 Art. 5; MDR (Reg. 2017/745) Art. 87; eIDAS (Reg. 910/2014) and the
amending Reg. 2024/1183; AI Act (Reg. 2024/1689) and Reg. 2026/1744; the ENISA
paper (see `enisa-methodology.md`); the Council's press release of 21 October 2026 on
its Digital Omnibus mandate (section 3). "Para." = paragraph number of the EDPB text.

## Contents
1. Is it a personal data breach
2. When the organisation is "aware"
3. Counting the 72 hours
4. Risk, and the rule for doubt
5. Encryption, backups, trusted recipients
6. Processors
7. Phased and late notification; content of the notification
8. Telling the people (Art. 34)
9. Documentation
10. Which authority; cross-border
11. Fine
12. Germany (Deutschland)
13. Other regimes: pointers only
14. UK GDPR: the gate
15. Not checked

## 1. Is it a personal data breach

- Art. 4(12): "a breach of security leading to the accidental or unlawful
  destruction, loss, alteration, unauthorised disclosure of, or access to,
  personal data transmitted, stored or otherwise processed".
- Three types, which can combine: confidentiality, integrity, availability
  (EDPB 9/2022 paras 17, 18). Permanent loss or destruction is always an
  availability breach (para. 19). A security incident that makes data unavailable
  for a time is also a breach; planned maintenance is not (para. 21). Ransomware
  is the standard example (para. 23).
- No personal data affected: Arts. 33 and 34 are not triggered. Still write down
  why, and say that other regimes may apply (section 13).
- A breach that later turns out not to be one: the authority can be told and the
  record changed (EDPB 9/2022 para. 60).

## 2. When the organisation is "aware"

- EDPB 9/2022 para. 31: aware when the controller has "a reasonable degree of
  certainty that a security incident has occurred that has led to personal data
  being compromised".
- Para. 34: after a first alert the controller may run "a short period of
  investigation"; during it the controller "may not be regarded as being 'aware'".
  The investigation must begin as soon as possible (para. 34), preliminary
  actions should be done soon after the alert, longer only in exceptional cases
  (para. 36), and there is "an obligation on the controller to act on any initial
  alert" (para. 40). If the controller fails to act in time, that "could be
  considered as a failure to notify" (para. 40).
- Example (para. 33): a lost USB key with unencrypted data. Even if nobody can say
  whether anyone read it, there is reasonable certainty of an availability breach;
  the controller is aware when it realises the key is lost.
- **The text sets no limit in hours for the short investigation.** The only number
  is an example in Annex B, example v: "a short investigation (i.e. completed within
  24 hours)". It is an example, not a limit; do not use it as one and do not invent one.
- The first alert is not awareness by itself, and neither is the time a wrong mail
  was sent (para. 34): awareness is the time of reasonable certainty (para. 31).
  When the facts give that time, `aware_at` is that time. A message or
  alert that sat unread: `aware_at` is when it was read and understood; count a second,
  cautious clock from its arrival and aim for that one (own working rule), because of
  para. 40: a controller that does not act on an alert risks a finding of failure to
  notify.
- Only when the time of certainty **cannot be fixed**: plan with the earliest
  plausible time and write that this is caution (own working rule), not a finding
  and not a concession. If only the day is known, plan from the start of that day.
  Record the basis in `aware_basis`.
- If little or nothing of the 72 hours is left on that cautious clock: check at
  once, notify today with what is known, and state the facts with their times and the
  reasons. Do not write that the notification **is** late and do not concede a
  violation; whether it was late stays open.

## 3. Counting the 72 hours

- Art. 33(1): "without undue delay and, where feasible, not later than 72 hours
  after having become aware". An earlier target is lawful; a later notification
  needs reasons, sent with it ("accompanied by reasons for the delay"). 72 hours
  is a limit, not a goal.
- Weekends and public holidays count. EDPB 9/2022 para. 40, footnote 27, points
  to Reg. 1182/71. Read there: Art. 3(3) periods include public holidays,
  Saturdays and Sundays; Art. 3(4) the move to the next working day applies only
  to periods "expressed otherwise than in hours", so not to 72 hours; Art. 3(1)
  the hour in which the event occurs is not counted; Art. 3(2)(a) a period in
  hours ends with the expiry of the last hour; Art. 3(5) a period of two days or
  more includes at least two working days.
- Art. 1 of Reg. 1182/71 says it applies to acts of the Council or Commission.
  The EDPB points to it for the GDPR; no more was read.
- **Plan with awareness time + 72 hours exactly**, counted in absolute hours
  (`scripts/deadline.py` does this and survives a change of the clock). Whether
  Art. 3(1) or 3(5) would give more time for 72 hours is **not checked**; at most
  they could give more time, never less, and you never plan with it.
- **Reform status: not law, 72 hours apply.** The Commission's Digital Omnibus
  proposal (COM(2025) 837 of 19 November 2025) would extend the notification period.
  The Council agreed its mandate on 21 October 2026 (document ST 14756/2026) and
  "backs the Commission proposal to extend the deadline"; negotiations start once the
  European Parliament has its position (Council press release, last reviewed 28
  October 2026). The figure of 96 hours appears in secondary sources; the proposal text
  itself was **not read**, and the press release gives no figure. Use Art. 33(1) as
  it stands (`strategic-advisory.md` section 4).

## 4. Risk, and the rule for doubt

- Art. 33(1): notify unless the breach is "unlikely to result in a risk to the
  rights and freedoms of natural persons". Art. 34(1): tell the people when it is
  "likely to result in a high risk". High risk is a higher bar; every Art. 34 case
  is also an Art. 33 case (EDPB 9/2022 paras 82, 100).
- Assess the risk at once, not after the forensic report (EDPB 9/2022 para. 101;
  EDPB 01/2021 para. 9). Likelihood and severity both count (para. 103, recitals
  75 and 76); it is about the actual breach, not the hypothetical one of a DPIA
  (para. 104).
- EDPB 9/2022 para. 102: when the breach involves data revealing racial or ethnic
  origin, political opinion, religion or philosophical beliefs, or trade union
  membership, or includes genetic data, data concerning health or sex life, or
  "criminal convictions and offences or related security measures", "such damage should
  be considered likely to occur" (damage means for example discrimination, identity
  theft or fraud, financial loss, damage to reputation).
- EDPB 01/2021 para. 115: for health data "it is usually assumed that the
  breach is likely to result in a high risk"; case 15 shows that this is not automatic.
- Criteria (EDPB 9/2022 paras 105 to 118): type of breach; nature, sensitivity and
  volume of the data; ease of identification; severity of consequences; special
  characteristics of the person (children, vulnerable); of the controller; number
  of people. One person can be enough (para. 118).
- **Para. 119: "If in doubt, the controller should err on the side of caution and
  notify."** This is the rule for an open risk.
- The ENISA 2013 score is an aid and decides nothing: `enisa-methodology.md`.
  EDPB 9/2022 para. 120 says controllers "may find [it] useful".

## 5. Encryption, backups, trusted recipients

- EDPB 9/2022 para. 78: if the data are unintelligible to unauthorised people and
  a copy or backup exists, a confidentiality breach with properly encrypted data
  "may not need to be notified to the supervisory authority" (so not to the
  people either). Re-evaluate later: a compromised key or a found weakness in the
  encryption software can change it (para. 78).
- Not when the key is compromised, there is no backup, or the data are unavailable
  for long: no backup means an availability breach (para. 79); even with a backup,
  loss of encrypted data can still be reportable depending on the time to restore
  and the effect on people (para. 79). Encryption must really work: standby mode,
  default keys, outdated algorithms (para. 80).
- Hashed and salted passwords: para. 77 (keyed hash, key not compromised).
- Pseudonymisation alone does not make the data unintelligible (para. 112): it can
  lower the likelihood of identification, but encryption is what makes data
  unintelligible.
- Trusted recipient (para. 114): data sent in error to a recipient the controller
  can trust (professional secrecy, ongoing relationship, return or destruction
  confirmed) may remove the likelihood of risk. It is still a breach, still
  documented.

## 6. Processors

- Art. 33(2): the processor notifies the controller "without undue delay after
  becoming aware". It does not assess the risk first (EDPB 9/2022 para. 44). The
  Regulation sets **no fixed number of hours** for the processor (para. 45); the
  contract may (para. 46). The processor does not notify the authority for itself.
- **The controller's clock:** "in principle" the controller is aware once the
  processor has informed it (para. 44). The information starts it, not an
  acknowledgement. If the controller itself already knew earlier, its own
  awareness (section 2) counts (own reading of para. 31).
- Several controllers hit by one incident: the processor reports to each (para. 47).
- With the controller's authorisation and a contract clause, the processor may
  file for the controller; responsibility stays with the controller (para. 48).
- Phased information and help after the first message rest on Art. 28(3)(f) (the
  processor assists the controller with the duties in Arts. 32 to 36) and on EDPB
  9/2022 paras 43 to 45 (promptly, further details in phases), **not** on Art. 33(4)
  and 33(5): those bind the controller.
- UK processors: UK GDPR Art. 33(2) says the same as the EU text (the processor notifies
  the controller without undue delay after becoming aware).
- Joint controllers settle who leads (Art. 26; para. 42).

## 7. Phased and late notification; content

- Art. 33(4): information may be given in phases "without undue further delay"
  (para. 56). Do not wait for full facts (paras 57, 58). A first notification with
  gaps is allowed; say so in it.
- Late: reasons with the notification (Art. 33(1); para. 62). A later phase of the
  information after the 72 hours also goes with reasons for the delay (para. 57). Bundling similar
  breaches: paras 63 to 65 (not for different data or different ways).
- Content, Art. 33(3), at least: (a) nature of the breach, with categories and
  approximate number of people and of records where possible; (b) name and contact
  of the data protection officer or other contact point; (c) likely consequences;
  (d) measures taken or proposed, including to reduce harm.

## 8. Telling the people (Art. 34)

- Art. 34(1): without undue delay when high risk is likely. The people are told on
  their own clock, not after the authority and not on the day the 72 hours end. EDPB
  9/2022 para. 59: with an immediate threat of identity theft, or special categories of
  data disclosed online, the controller should act without undue delay to contain the
  breach and to tell the people; "in exceptional circumstances, this might even take
  place before notifying the supervisory authority". Notifying the authority is no
  reason to hold back a message that is required. (2): clear and plain
  language, the nature of the breach, and at least the information in Art. 33(3)(b),
  (c) and (d). Plain content: EDPB 9/2022 paras 85 to 87 (also advice to protect
  themselves).
- Art. 34(3): not required if **(a)** protection measures were applied to the
  data before (for example encryption), **(b)** later measures mean the high risk
  "is no longer likely to materialise", or **(c)** it would involve disproportionate
  effort, "in such a case, there shall instead be a public communication or similar
  measure whereby the data subjects are informed in an equally effective manner".
  EDPB 9/2022 para. 97 lists the three; para. 98: be able to show it, and re-evaluate.
- Directly, in principle (para. 88). Dedicated message, not mixed with newsletters
  (para. 89). Methods (para. 90): direct message, prominent website banner, post,
  prominent print advertisement. **"A notification solely confined within a press
  release or corporate blog would not be an effective means"** (para. 90). Right
  language and format (para. 91); beware a channel the attackers may use (para. 92).
- Accessible formats and the right languages: para. 91.
- Law enforcement can justify a delay of the message to the people (not of the
  notification to the authority), on its advice and only until the investigation would
  no longer be prejudiced; then the people must be informed promptly (para. 95). If there is not enough
  data to reach people, inform them as soon as feasible (para. 96). The authority
  can be asked for advice on the message (para. 94).
- Art. 34(4): if the controller has not told them, the authority "may require it
  to do so or may decide that any of the conditions ... are met". Para. 99.

## 9. Documentation

- Art. 33(5): document **every** breach: the facts, its effects, the remedial
  action; the record must let the authority verify compliance. Also when nothing is
  notified (EDPB 9/2022 para. 121; EDPB 01/2021 para. 15).
- If not notified, write down why; if an Art. 34(3) exception is relied on, keep
  the evidence (para. 125). A late notification needs documented reasons (para. 126).
  No retention period is set (para. 124). Poor documentation can lead to
  corrective powers and fines (para. 129).

## 10. Which authority; cross-border

- Art. 33(1): the authority competent under Art. 55. Cross-border processing:
  Art. 4(23)(a) establishments in more than one Member State, or (b) one
  establishment but processing that "substantially affects or is likely to
  substantially affect" people in more than one. Not just "people live in several
  states", and where a wrong recipient lives does not matter.
- Cross-border: notify the lead authority (EDPB 9/2022 para. 69). **If in doubt
  about the lead authority: "at a minimum, notify the local supervisory authority
  where the breach has taken place"** (para. 69).
- No establishment in the EU, but Art. 3(2) or 3(3) applies: Arts. 33 and 34 still
  bind it (para. 72). A representative in one state does not start the one-stop-shop;
  notify **every** authority whose Member State has affected people living in it
  (para. 73).
- Which authority is competent in a given Land or country, and its portal, form and
  address: **not checked**. Write `authority_name: not_checked` and tell the user to
  ask the authority or read its own page. Never give a portal link or address from
  memory.

## 11. Fine

Art. 83(4)(a): infringements of the obligations of the controller and processor
under Arts. 8, 11, 25 to 39 (which includes Arts. 33 and 34), 42 and 43: fines up
to 10,000,000 EUR "or, in the case of an undertaking, up to 2 % of the total
worldwide annual turnover of the preceding financial year, **whichever is higher**".
EDPB 9/2022 para. 28 gives the same figures and says that failing to notify and the
absence of adequate security measures (Art. 32) are "two separate infringements", both
open to sanction. The underlying infringements can be fined **separately**: for example
Art. 5(1)(f) (security of processing) falls under Art. 83(5)(a), up to 20,000,000 EUR
or, for an undertaking, 4 % of worldwide annual turnover, whichever is higher. Art. 83(2)(h) makes "the manner in
which the infringement became known to the supervisory authority, in particular whether,
and if so to what extent, the controller or processor notified the infringement" one
factor for the amount; it is neutral, a notification does not automatically count in
favour.

## 12. Germany (Deutschland)

Gelesen im amtlichen Text (gesetze-im-internet.de), Stand 21. Dezember 2026.

- **BDSG § 42 Abs. 4** (Strafverfahren) und **§ 43 Abs. 4** (Verfahren nach dem
  Ordnungswidrigkeitengesetz): Eine Meldung nach Art. 33 DSGVO oder eine Benachrichtigung
  nach Art. 34 Abs. 1 DSGVO darf in einem solchen Verfahren gegen den Meldepflichtigen
  oder Benachrichtigenden oder seine in § 52 Abs. 1 StPO bezeichneten Angehörigen
  nur mit Zustimmung des Meldepflichtigen oder Benachrichtigenden verwendet
  werden. Das ist ein Verwendungsverbot für die Meldung selbst, kein Grund, nicht zu
  melden.
- **Ob § 43 Abs. 4 im Bußgeldverfahren nach Art. 83 DSGVO gilt: nicht entschieden.**
  § 41 Abs. 1 verweist für Verstöße nach Art. 83 Abs. 4 bis 6 DSGVO auf das OWiG
  "sinngemäß"; das kann dafür sprechen, dass § 43 Abs. 4 gilt. Art. 83 Abs. 2
  Buchst. h DSGVO macht die Art, wie die Aufsichtsbehörde von dem Verstoß erfahren hat,
  insbesondere ob und inwieweit gemeldet wurde, zu einem Zumessungsfaktor; das kann
  dagegen sprechen. **Nicht geprüft:** Rechtsprechung; ob sich ein Unternehmen (nicht nur
  eine natürliche Person) darauf berufen kann; wer bei einer Gesellschaft der
  "Meldepflichtige" ist. **Rat:** Nicht darauf verlassen wie auf ein Schutzschild;
  es ist kein Grund, nicht zu melden. Die Verstöße dahinter (etwa Art. 5 Abs. 1
  Buchst. f, Art. 32) können eigens geahndet werden (Abschnitt 11).
- **TKG § 169 Abs. 1** (Anbieter öffentlich zugänglicher Telekommunikationsdienste):
  bei einer Verletzung des Schutzes personenbezogener Daten **unverzüglich die
  Bundesnetzagentur und die Bundesbeauftragte oder den Bundesbeauftragten für den
  Datenschutz und die Informationsfreiheit** benachrichtigen: beide, nicht nur eine
  (Satz 1). Ohne Risikoschwelle im Wortlaut. Dazu Art. 95 DSGVO: Die Verordnung erlegt
  keine zusätzlichen Pflichten auf, soweit für öffentlich zugängliche elektronische
  Kommunikationsdienste besondere Pflichten mit demselben Ziel aus der Richtlinie
  2002/58/EG bestehen; und EDPB 9/2022 Rn. 75: nach den Vorschriften für diese Dienste
  sind alle einschlägigen Verletzungen der zuständigen Behörde zu melden, ohne
  Risikoschwelle. Die Betroffenen zusätzlich, wenn anzunehmen ist, dass sie
  schwerwiegend in ihren Rechten oder schutzwürdigen Interessen beeinträchtigt werden
  (Satz 2). Satz 3 (keine Benachrichtigung, wenn im Sicherheitskonzept nachgewiesen ist,
  dass die Daten durch geeignete technische Vorkehrungen, insbesondere ein als sicher
  anerkanntes Verschlüsselungsverfahren, gesichert sind) betrifft zusammen mit Satz 4
  (die Bundesnetzagentur kann die Benachrichtigung der Betroffenen verlangen) die
  Benachrichtigung der **Betroffenen**.
  Die Verweisung auf BDSG § 42 Abs. 4 und § 43 Abs. 4 steht in **Abs. 1 Satz 5**.
  § 169 Abs. 2: Mindestinhalt; Abs. 3: Verzeichnis der Verletzungen, das Verletzungen,
  die mehr als fünf Jahre zurückliegen, nicht berücksichtigen muss. Eine feste Frist in
  Stunden steht dort nicht ("unverzüglich"); die Verordnung (EU) Nr. 611/2013 wurde nicht
  gelesen.
- **Nicht geprüft:** welche Landesbehörde zuständig ist, die Zuständigkeitsregeln
  der Länder (auch die Aufteilung in Bayern), Meldeportale und Adressen: die
  Behörde selbst fragen. Betriebsrat (BetrVG), Versicherung, Vertrag: nicht gelesen.

## 13. Other regimes: pointers only

These duties exist next to the GDPR duties. Name them, do not work them out.

| Regime | What was read | Not checked |
|---|---|---|
| Telecoms (Germany) | TKG s. 169, see section 12 | TDDDG; Reg. 611/2013; other states |
| NIS2, Art. 23(4) | early warning within 24 hours, notification within 72 hours, final report not later than one month after the notification; a trust service provider notifies within 24 hours (to the CSIRT or competent authority) | other national laws |
| NIS2 in Germany, BSIG ss. 28, 32 | s. 32(1): first report within 24 hours, notification within 72 hours after awareness of a significant incident, final report one month after the notification, to the joint reporting office of BSI and BBK; s. 28: sectors in the annexes, size from 50 staff (or turnover **and** balance sheet above 10 million euros), some without size limit | annexes 1 and 2; the exceptions in s. 28(5) to (8) in full |
| CRA, Reg. 2024/2847, Art. 14 | manufacturers of products with digital elements: actively exploited vulnerability (14(1), (2)) or severe incident (14(3) to (5)): 24 hours, 72 hours, final report 14 days after a corrective measure is available or one month after the notification; to CSIRT and ENISA through the single reporting platform (14(7)); inform users (14(8)). Applies from 11 September 2026 (Art. 71(2)), also to products placed on the market before 11 December 2027 (Art. 69(3)) | the rest of the CRA; delegated and implementing acts |
| Medical devices, Reg. 2017/745, Art. 87 | manufacturers: 15 days, 10 days, 2 days (87(3) to (5)) | Reg. 2017/746; national rules for users and hospitals |
| DORA, Art. 19 | Art. 19(1): financial entities report major ICT-related incidents to the competent authority; Art. 19(3): clients informed without undue delay if their financial interests are hit; Art. 19(4): the steps; time limits in Delegated Reg. 2025/301 Art. 5(1): 4 hours after classification as major and no later than 24 hours after awareness; intermediate report within 72 hours of the first; final report one month after the (last) intermediate one | the classification criteria |
| eIDAS | Art. 19 of Reg. 910/2014 was deleted from 18 October 2024 (NIS2 Art. 42). Qualified providers: new point (fb) of Art. 24(2), 24 hours "of the incident" (Reg. 2024/1183). Non-qualified: new Art. 19a(1)(b), 24 hours "of having become aware". Both also to "the identifiable affected individuals" | the consolidated eIDAS text |
| AI Act, Art. 73 | providers of high-risk AI systems report serious incidents (Art. 3(49)) to the market surveillance authority of the Member State where it happened: immediately after a causal link, at the latest 15 days after awareness (73(2)); widespread infringement or critical infrastructure (Art. 3(49)(b)): 2 days (73(3)); death: 10 days (73(4)); an incomplete first report is allowed (73(5)). Deployers: Art. 26(5) says they inform the provider first, then importer or distributor and the authority; if they cannot reach the provider, Art. 73 applies "mutatis mutandis". Reg. 2026/1744 sets 2 December 2027 (Annex III) and 2 August 2028 (Annex I) for Chapter III Sections 1 to 3 of the AI Act, and adds Art. 75(1a): providers of systems under the AI Office report there | from when Art. 73 bites for systems whose Chapter III duties start later (Art. 73 is outside those Sections; the general date in Art. 113 is 2 August 2026). Ask the AI Act skills or counsel |
| Contracts, insurance, works council | not read | everything |
| UK GDPR | Arts. 3, 33, 34 of the UK text, see section 14 | UK guidance; the notification channel; other UK rules |

## 14. UK GDPR: the gate

The UK GDPR is a separate law with its own scope rule (its Art. 3); the UK is no
Member State. Read on 21 December 2026 at legislation.gov.uk (revised text, Arts. 3,
33, 34). Ask **when people in the UK or a UK establishment are concerned**, three
questions, in this order:

1. **Art. 3(1):** is the processing in the context of the activities of an
   establishment of the controller or processor **in the United Kingdom**, wherever
   the processing takes place?
2. **Art. 3(2)(a):** does a controller or processor not established in the UK offer
   goods or services (payment or not) to people who are **in the UK**?
3. **Art. 3(2)(b):** does it monitor the behaviour of people, as far as the behaviour
   takes place within the UK?

- **All three no:** the UK GDPR does not apply, although UK residents are affected.
  Write `uk_gdpr: does_not_apply` and the reason in the result. Not a finding about
  other UK rules.
- **At least one yes:** write `uk_gdpr: applies`. A **separate notification under UK
  GDPR Art. 33(1)** is due: without undue delay and, where feasible, within **72
  hours** after becoming aware, **unless unlikely to result in a risk**: the same
  test, the same awareness time, reasons if late (Art. 33(1) as in the EU text).
  Art. 33(3) to (5) and Art. 34 read as in the EU text. It goes to "the Commission":
  the text was changed from "the Commissioner" with effect from **30 September 2026**
  (S.I. 2026/386). That this is the **Information Commission, formerly the ICO**, is
  common knowledge, not read in the text. The UK notification is **in addition to**
  the EU one; the UK is outside the EU one-stop-shop (own reading: the EU lead-authority
  rules cover Member States).
- **Facts missing:** write `uk_gdpr: open` with an open point (what is the UK link?).
  Do not guess a link to the UK.
- Art. 3(2A) limits "relevant processing"; Art. 2 of the UK text was not read. Art. 3(3)
  (places where UK law applies by public international law) was not worked out.
- **Not checked:** UK guidance (none was read); the portal, form and channel of the
  Information Commission; other UK duties (for example for telecoms providers); whether
  UK bodies follow EDPB guidelines (they are EU guidance and do not bind in the UK).
  Write `authority_name` for the UK as not checked.

## 15. Not checked (state in every result that touches it)

The recitals other than quoted; Arts. 55, 56, 58 in full; EDPB 9/2022 Annex B and
fn. 37; national law outside section 12; competent German authority and portals;
Reg. 611/2013; TDDDG; the consolidated eIDAS text; whether Reg.
1182/71 Art. 3(1) or 3(5) gives more time for the 72 hours (it could only give more,
never less); any case law
(for example on damages); the EDPB breach template of 2026 (see
`edpb-template-evidence-file.md`); the text of the Digital Omnibus proposal (section 3);
UK guidance and the UK portal (section 14).
