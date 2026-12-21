# United States

Last checked: 21 December 2026. **Check again if older than six months (after 21 June 2027)**, and on the day for the points
marked "check on the day". Read on 21 December 2026: Decision (EU) 2023/1795 (all recitals, Art. 1 to 3, extracts of Annex I),
the EDPB note of July 2023 (`legal-points.md` section 7). This sheet describes what the Commission found. It never says that a
tool is effective or not: that is the assessment (`assessment-steps.md`).

## Two cases, one sheet
**A. The recipient is certified under the EU-US Data Privacy Framework (DPF).** Art. 1 of the decision: the United States ensures
an adequate level of protection for data transferred "to organisations in the United States that are included in the 'Data
Privacy Framework List'" kept by the Department of Commerce (https://www.dataprivacyframework.gov/s/participant-search). Path
`adequacy`, `adequacy_decision: us`, `dpf_status: certified`. Recital 8: no further authorisation needed. EDPB note: no Art. 46
tool and no supplementary measures for those transfers. Check the List for the recipient **and the date**: removal from the List
ends the cover (Annex I, I.3). Exclusion: data collected for journalistic publication or media archives (recital 10).
The decision does not cover exporters outside the EU that are subject to the GDPR under Art. 3(2) (EDPB note, fn. 5).

**HR data.** The decision covers HR data only if the organisation says so: it must indicate this in its self-certification and
commit to cooperate with the EU data protection authorities (Annex I, I.6 and Supplemental Principle 9; recitals 67, 73, 85).
For employee data read what the List entry says about HR data; if it does not cover it, the recipient is out of scope for
that data (`recipient_in_scope: out_of_scope`). What the List shows for a given entry: not checked.

**B. The recipient is not certified.** Art. 1 gives it no cover. Path `art46` (or `art49`). The EDPB note says that the US
safeguards on national security (including the redress mechanism) apply to all data transferred to the US "regardless of the
transfer tool used", and that exporters "should take into account the assessment conducted by the Commission". Use the findings
below, name them as the Commission's. The decision's own conclusion is about certified organisations (201, 203). The open appeal
is a review occasion. An importer itself under the GDPR: `sccs-and-tools.md` section 4.

## What the Commission found on access by US public authorities (recitals 88 to 200)
**Criminal law enforcement (recitals 90 to 118).**
- The Commission found (recital 91) that federal prosecutors and agents get data from US organisations under procedures that
  apply regardless of the nationality or residence of the person.
- Warrant from a judge on probable cause; the holder may challenge it as unduly burdensome (92). Grand jury subpoena and
  administrative subpoenas: information must be relevant and not unreasonable, challengeable by the recipient (93, 94); an
  administrative subpoena needs no prior judicial approval, but is reviewed on challenge or enforcement (94, 112).
- Communications data: pen register order, Stored Communications Act (warrant for content, subpoena for subscriber data, court
  order for other non-content data), wiretap order (95 to 98). A court may bar a provider from telling the customer (97).
- Oversight: privacy officers, Inspectors General, PCLOB, Judiciary Committees (107 to 111). Redress: APA, ECPA, FOIA (113 to 118).

**National security (recitals 119 to 200).**
- The Commission found (121, 122) that access is by statute: FISA (Sections 105, 302, 402, 501 and 702) and National Security
  Letters; outside the US, Executive Order 12333, which may reach data in transit.
- **Executive Order 14086** (7 Oct 2022) supplements Section 702 and EO 12333 and binds the whole Intelligence Community (124 to
  126). Necessity and proportionality: collection only to advance a "validated intelligence priority", "proportionate" to it, with
  less intrusive means first (130, 131, 138); forbidden aims include burdening dissent, disadvantaging people by ethnicity,
  race, gender or religion, and a competitive advantage for US companies (134).
- Collection inside the US "must always be targeted"; bulk collection only outside the US under EO 12333, only if targeted
  collection cannot get the information, and use of bulk data limited to six objectives (140, 141).
- **Section 702 FISA**: targets non-US persons abroad "with the compelled assistance of U.S. electronic communication service
  providers"; annual certifications, targeting, minimisation and querying procedures approved by the FISC (142, 143); targeting
  by selectors, never keywords or names (145). FISC oversight of compliance (173, 174).
- Other FISA bases need an order from the FISC (150 to 152); National Security Letters (FBI, non-content data) may be challenged in
  court (153). Oversight: compliance officers, Inspectors General, Intelligence Oversight Board, PCLOB, Congress (161 to 172).
- **Redress** (175 to 199): a person in the EU complains to the national data protection authority, which sends it on; no need to
  show that data was collected (176 to 178). The ODNI Civil Liberties Protection Officer (CLPO) investigates (179 to 183); the
  **Data Protection Review Court (DPRC)** reviews: at least six judges, panels of three with a special advocate, decision
  "binding and final" (184 to 192). PCLOB reviews the mechanism yearly (194). Also ordinary courts: FISA civil action, APA, FOIA
  (195 to 199). Conclusion (200, 203): access limited to what is "strictly necessary", with effective legal protection.

**Which laws an importer of this kind may fall under, according to the recitals:** search and subpoena powers over any
organisation holding business records (92 to 94); the Stored Communications Act for "internet service providers, telephone
companies, and other third party service providers" (96); Section 702 for "electronic communication service providers" (142);
Section 501 FISA for named categories such as common carriers and storage facilities (152); National Security Letters for
financial, credit and electronic communication providers (153). Which of these an importer is: a fact of the case; ask, do not assume.

## What is open (review occasions)
- **Appeal C-703/25 P (Latombe v Commission)**, lodged 31 October 2025 against T-553/23 of 3 September 2025; OJ C/2025/6610. No
  judgment found on 21 December 2026. Check on the day.
- **Trump v. Slaughter** (29 June 2026, "overruling the Humphrey's Executor case"). EDPB letter of 31 July 2026 asks the Commission
  "to closely assess whether this development affects the functioning of" the decision; it speaks of the FTC, not the PCLOB.
- **PCLOB** board page, 21 December 2026: one member listed; quorum not checked.
- **Section 702**: both chambers passed an extension to 17 June 2027 (S. 1353; House 16 Dec, Senate 20 Dec 2026). Signature not
  confirmed on 21 December 2026: check on the day (congress.gov, S. 1353, All Actions).
- Review: Art. 3(4), recital 211: first review within one year, the later interval set afterwards (no fixed interval in the
  text); the report was not read. Art. 3(5): the Commission may suspend, amend or repeal.

## Not checked
Annexes of the decision beyond the extracts above (Annexes II to VII); the text of Executive Order 14086, of 50 U.S.C. § 1881a and of
EO 12333 themselves (only the Commission's description was read); the CLOUD Act (not named in the recitals); the Commission's
review report; what the List shows for a given organisation.
