# Art. 49: derogations for specific situations

Sources, read on 21 December 2026: GDPR Arts 4(11), 7, 49 and recitals 111, 113, 115 (OJ L 119, 4.5.2016); Commission Q&A
on the SCCs, question 23; EDPB Guidelines 2/2018
on derogations of Article 49 (they have **no numbered paragraphs**: cite section headings and the passage);
OLG München, Hinweisbeschluss of 11 May 2026, 21 U 3882/25 e. Check again if older than six months (after 21 June
2027). Art. 49 comes after the other gates: no adequacy decision for this recipient, and no Art. 46 tool.

## Contents
1. The rule
2. The grounds, (a) to (g)
3. The second subparagraph: compelling interests
4. Art. 49(2), (3), (6)
5. The ongoing transfer, and what the Munich order is
6. What the result says and what is open

## 1. The rule

Art. 49(1), first words: "In the absence of an adequacy decision ... or of appropriate safeguards ... a transfer or a
set of transfers ... shall take place **only** on one of the following conditions." EDPB 2/2018: the derogations "must be
interpreted restrictively so that the exception does not become the rule". They are no cheap replacement for a tool.
Ask first whether a tool exists; many cases that look like Art. 49 have one (the question in `sccs-and-tools.md`).

## 2. The grounds, (a) to (g)

| Letter | Text, shortened | Points to watch |
|---|---|---|
| (a) | explicit consent to the proposed transfer, **after being informed of the possible risks** due to the absence of an adequacy decision and safeguards | consent must be freely given, specific, informed and unambiguous (Art. 4(11)) and can be withdrawn at any time (Art. 7(3)); tell the person the recipients, the countries, that consent is the ground and the concrete risks (EDPB 2/2018, 2.1.1 to 2.1.3) |
| (b) | necessary for a contract between the person and the controller, or for pre-contractual steps at the person's request | the person is the party; "necessary", not "useful"; recital 111: **occasional**; check only the data needed for the booking or contract, other data need another tool (EDPB 2/2018, 2.2) |
| (c) | necessary for a contract in the person's interest between the controller and another | recital 111: **occasional** |
| (d) | important reasons of public interest | "necessary" (EDPB 2/2018, necessity test); recognised in Union law or the law of the Member State the controller is subject to (Art. 49(4)); EDPB: not "large scale and systematic" even though not limited to "occasional" |
| (e) | establishment, exercise or defence of legal claims | "necessary" (same test); recital 111: **occasional**, also administrative and out-of-court procedures |
| (f) | vital interests, person physically or legally unable to consent | "necessary" (same test) |
| (g) | transfer from a public register open to the public or to persons with a legitimate interest | Art. 49(2): not the entirety of the data or whole categories; if the register is for persons with a legitimate interest, only on their request or if they are the recipients |

EDPB 2/2018 applies the necessity test to (b), (c), (d), (e) and (f) ("Necessity test", section 1). On "occasional": such transfers "may happen more than once, but not regularly"; "a data transfer that
occurs regularly within a stable relationship between the data exporter and a certain data importer can basically be
deemed as systematic and repeated"; granting the importer direct access to a database on a general basis is generally
not occasional. Recital 111 limits only (b), (c) and (e) to occasional transfers. The EDPB adds that the other
derogations too must not contradict the nature of an exception.

## 3. The second subparagraph: compelling interests

Only where a transfer cannot be based on Art. 45 or 46 **and none of (a) to (g) applies**: the transfer must be
- **not repetitive**, and concern only a **limited number** of data subjects;
- **necessary for compelling legitimate interests** of the controller that the person's interests do not override;
- after the controller **assessed all circumstances** (recital 113: nature of the data, purpose and duration, the
  situation in the country of origin, the third country and the country of final destination) and **provided suitable
  safeguards**.
The controller **informs the supervisory authority** of the transfer, and informs the person of the transfer and of the
compelling interests, in addition to Arts 13 and 14. Recital 113: "only in residual cases". EDPB 2/2018, section on the
second subparagraph (2.8): "a last resort". **"Last resort" is the EDPB's word for this provision only**, not for Art. 49
as a whole. EDPB 2/2018, 2.8: the exporter must be able to demonstrate that it was neither possible to use an Art. 46
safeguard nor one of the derogations in the first subparagraph, "serious attempts" (for example whether explicit
consent under (a) could be had). Record in section 5 what was tried. Head value `art49_letter: compelling`; `compelling` with `ongoing` is an error.

## 4. Art. 49(2), (3), (6)

- Art. 49(3): (a), (b), (c) and the second subparagraph do **not** apply to public authorities acting in the exercise of
  their public powers.
- Art. 49(4): the public interest in (d) must be recognised in Union law or in the law of the Member State to which the
  controller is subject.
- Art. 49(6): the controller or processor **documents the assessment and the suitable safeguards** (second
  subparagraph) in the Art. 30 record. Art. 30(1)(e) and 30(2)(c) name that documentation.
- Art. 49(5): Union or Member State law may, for important reasons of public interest, set limits to the transfer of
  specific categories of data in the absence of an adequacy decision.

## 5. The ongoing transfer, and what the Munich order is

**The skill's advice.** Do not rest an ongoing transfer on Art. 49(1)(b), (c) or (e) alone. Reasons: recital 111
("occasional"), and EDPB 2/2018 (regular transfers within a stable relationship are systematic and repeated). Look
for a tool first (adequacy, SCCs, BCR). If there is none, say that the case is a poor fit for Art. 49.

**The first route to offer for hotels and similar partners: SCCs, Module 1** (controller to controller), if the partner
is not itself subject to the GDPR. The Commission's Q&A (question 23, the example before question 24): a travel
agency in Thailand, itself under the GDPR by Art. 3(2), has "an ongoing arrangement with a local hotel" and "may use
the SCCs (Module 1)" to share the data of European tourists with the hotel. In that example the agency is outside the
EU; the Q&A gives no example with an EU agency. The roles and the Art. 1(1) test are the same (`sccs-and-tools.md`).

**A professional may decide otherwise.** Record it as a `departure` (point `art49_ongoing`, name, reason, remaining
risk). The check program then gives a warning, not an error. Without it, `ongoing` or `unknown` frequency with
(b), (c) or (e) and a recommendation or a decision to proceed is an error.

**The Munich order, named as a tentative contrary view.** OLG München, 11 May 2026, 21 U 3882/25 e, a
*Hinweisbeschluss*: a notice that the court intends to dismiss the appeal (§ 522(2) ZPO), not a judgment.
- Rn. 12: "Zudem dürfte sich die Beklagte ... auch auf" Art. 49(1) first subparagraph (b) "stützen können": an
  additional ("Zudem"), tentative ("dürfte") point.
- Rn. 13 and 14: necessity is affirmed on the parties' submissions; the defendant's submission on its global services
  was not substantively contested and is taken as admitted (§ 138(3) ZPO).
- The main reasoning (Rn. 7 to 11) is Art. 46 and the SCCs, with additional measures; Rn. 15 adds that since the DPF
  decision of 10 July 2023 the transfer is anyway lawful (Art. 45(1)).
- The order does not discuss "occasional" or EDPB 2/2018. It does not test whether the measures it names were effective.
- A later order of 1 July 2026 (same number) is listed on the court page; its text was not found: not checked.
Weight: a possible argument in one case, on its facts. It does not change the advice above. Do not write that German
courts accept Art. 49(1)(b) for routine transfers.

## 6. What the result says and what is open

- Section 5: the letter, why the ground fits, frequency; section 6 stays empty (Art. 49 has no law-and-practice step);
  the second subparagraph also needs the assessment and safeguards written down in the result.
- Section 8: the duties of `art49` (Arts 13(1)(f), 14(1)(f), 15(2); 30(1)(e), 30(2)(c)); for the second subparagraph
  also inform the authority and the people, and document under Art. 49(6).
- Open and blocking: frequency unknown; whether a tool exists; the information given for (a); the data subject's
  contract party status for (b).
- Art. 49(1) first subparagraph has no step on the country's law. For the second subparagraph, recital 113 asks the
  controller to consider the situation in the country of origin, the third country and the country of final
  destination: use the country sheet for that.
