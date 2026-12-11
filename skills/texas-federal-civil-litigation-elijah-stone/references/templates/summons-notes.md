# AO 440 Summons in a Civil Action — Field-by-Field Notes

## Contents

- [Page 1 of the form](#page-1-of-the-form)
- [Page 2 — "Proof of Service"](#page-2--proof-of-service)
- [Service mechanics](#service-mechanics)
- [Common pitfalls](#common-pitfalls)
- [Quick checklist before submitting to the clerk](#quick-checklist-before-submitting-to-the-clerk)


The AO 440 ("Summons in a Civil Action") is the Administrative Office of U.S. Courts' standard summons form. It is a fillable PDF: https://www.uscourts.gov/forms/notice-lawsuit-summons-subpoena/summons-civil-action.

A summons is required for every defendant being served, unless service of summons is waived under Fed. R. Civ. P. 4(d). Plaintiff prepares one summons per defendant. The clerk of court issues each summons by signing and sealing it. Fed. R. Civ. P. 4(b).

In EDTX, the plaintiff submits each prepared summons through CM/ECF using the "Request for Clerk to Issue Document" event. *E.D. Tex. Loc. Civ. R.* CV-4(a). The clerk returns the issued summons by NEF; the plaintiff is then responsible for service. NDTX has parallel procedures; see the case-opening instructions on the NDTX website.

---

## Page 1 of the form

### Caption block

| Field | What goes here |
|---|---|
| United States District Court for the [_______ District of _______] | "Eastern" or "Northern" District of Texas. |
| Plaintiff(s) | Plaintiff name(s) — exactly as in the complaint, with accurate capitalization and spacing. *E.D. Tex. Loc. Civ. R.* CV-4(c). |
| Defendant(s) | Defendant name(s) — exactly as in the complaint. |
| Civil Action No. | Leave blank when first preparing; the clerk fills it in or you populate it after the complaint is filed and a number is assigned. |

When there are multiple defendants, prepare a separate summons for each defendant. The "Defendant(s)" caption block can list all defendants ("v. ABC Co. and XYZ Inc.") OR just the one being served. Both formats are accepted; per-defendant captioning is cleaner.

### "TO: (Defendant's name and address)" block

Enter the defendant's full legal name and the address at which the summons + complaint will be served. For an entity served through a registered agent, enter the entity's name on the first line and the registered agent's name and address below — for example:

> Acme Insurance Company
> c/o CT Corporation System, Registered Agent
> 1999 Bryan Street, Suite 900
> Dallas, TX 75201

For service on a foreign corporation through the Texas Secretary of State (Tex. Civ. Prac. & Rem. Code § 17.044), the address must include the Secretary of State's office and the defendant's last known address.

For an individual served personally, the home address is conventional; for an individual served at work, the work address is acceptable if the process server can effect service there.

### Body text — pre-printed; no editing

The form's body says, in substance: "A lawsuit has been filed against you. Within 21 days after service of this summons on you (not counting the day you received it) — or 60 days if you are the United States or a United States agency, or an officer or employee of the United States described in Fed. R. Civ. P. 12(a)(2) or (3) — you must serve on the plaintiff an answer to the attached complaint or a motion under Rule 12 of the Federal Rules of Civil Procedure. The answer or motion must be served on the plaintiff or plaintiff's attorney, whose name and address are: ___."

Do not edit this text.

### "whose name and address are" block

Plaintiff's attorney's name, firm, address, and telephone. Use the same contact information as the signature block of the complaint. Email is optional on the AO 440 (the form does not have an email field), but most attorneys add it.

### Date / Clerk of Court / Signature

Leave the date and the Clerk's signature lines blank — the clerk fills these in upon issuance.

---

## Page 2 — "Proof of Service"

The second page is the proof of service that the process server completes. The plaintiff does not fill this in before service. The process server completes:

- Civil Action No. (filled in after issuance).
- "This summons for (name of individual and title, if any)" — name of the person actually served.
- Date, time, and method of service (one of):
  - "I personally served the summons on the individual at (place) on (date); or"
  - "I left the summons at the individual's residence or usual place of abode with (name), a person of suitable age and discretion who resides there, on (date), and mailed a copy to the individual's last known address; or"
  - "I served the summons on (name of individual), who is designated by law to accept service of process on behalf of (name of organization) on (date); or"
  - "I returned the summons unexecuted because: ___; or"
  - "Other (specify): ___."
- Server's fees: "My fees are $___ for travel and $___ for services, for a total of $___."
- Server's signature.
- Server's printed name and title.
- Server's address.
- "Additional information regarding attempted service, etc."

For service in a foreign country, additional information is required under Fed. R. Civ. P. 4(l)(2). Fed. R. Civ. P. 4(l)(2) requires the affidavit of the foreign authority or signed receipt for service abroad.

---

## Service mechanics

### Time to serve
- Fed. R. Civ. P. 4(m): summons + complaint must be served within **90 days** after the complaint is filed, or the court must dismiss the action without prejudice or order service within a specified time. The court may extend if good cause is shown.
- Time to answer: 21 days after service (Fed. R. Civ. P. 12(a)(1)(A)(i)); 60 days if the United States is the defendant.

### Who may serve
- Fed. R. Civ. P. 4(c)(2): any person who is at least 18 years old and not a party may serve. Plaintiff cannot serve.
- Fed. R. Civ. P. 4(c)(3): plaintiff may request service by U.S. Marshals (in cases proceeding in forma pauperis or where ordered by the court), but otherwise the U.S. Marshals will not serve civil process. *E.D. Tex. Loc. Civ. R.* CV-4(d) confirms this.
- Most plaintiffs use a private process server.

### Mode of service
- Individual: Fed. R. Civ. P. 4(e). Personally; at the dwelling with a person of suitable age and discretion who resides there; on an authorized agent; or per the law of the state where the district court is located (Texas — Tex. R. Civ. P. 106) or where service is made.
- Corporation, partnership, association: Fed. R. Civ. P. 4(h). On an officer, managing or general agent, or any other agent authorized by appointment or by law to receive service of process; OR per state-law rules.
- Foreign defendant: Fed. R. Civ. P. 4(f). Methods include the Hague Convention, internationally agreed letters rogatory, etc.
- Waiver of service: Fed. R. Civ. P. 4(d). Written request; defendant has 30 days to return the waiver (60 if outside the United States); answer due in 60 days from the request (90 if outside the United States) instead of 21.

### Filing proof of service
- Fed. R. Civ. P. 4(l)(1): the server's affidavit of service (the completed page 2 of the AO 440) must be filed with the court.
- File via CM/ECF as a separate event ("Summons Returned Executed").
- Failure to file proof does not affect the validity of service. Fed. R. Civ. P. 4(l)(3).

---

## Common pitfalls

- **Service in 90 days.** Calendar Fed. R. Civ. P. 4(m) the moment the complaint is filed. A common malpractice trap.
- **Wrong agent for service.** For Texas corporations, check the Secretary of State's website (or the SOSDirect database) for the current registered agent before delivering process to the server.
- **Foreign corporation with no registered agent.** Use the Texas long-arm statute (Tex. Civ. Prac. & Rem. Code § 17.044) — serve through the Secretary of State, who in turn forwards to the defendant. Build in lead time.
- **Pro hac vice attorney as the contact.** Fed. R. Civ. P. 4 expects the attorney's name and address on the summons. If the lead lawyer is admitted PHV with a sponsoring local lawyer, both attorneys' contact info typically appears.
- **Service-of-process company name vs. individual.** When CT Corporation, CSC, or a similar service company is the registered agent, name the company as the agent ("c/o CT Corporation System, Registered Agent") — do not name an individual employee of the agent.
- **Issuance vs. service.** The clerk *issues* the summons (signs and seals it). Issuance is not service. Service is what the process server does after issuance.
- **Multiple defendants.** One summons per defendant. Reuse the same form, change the "TO" block.
- **Answer date math.** "Within 21 days after service" — count from the day after service, exclusive; weekends and holidays count; if the deadline falls on a weekend or holiday, extend to the next business day. Fed. R. Civ. P. 6(a).

---

## Quick checklist before submitting to the clerk

- [ ] Court name, district, and division correct
- [ ] Plaintiff and defendant names match the complaint exactly (capitalization and spacing)
- [ ] Civil Action No. — left blank for clerk; or populate with the assigned number after filing the complaint
- [ ] "TO" block has defendant's correct name and the address where service will be made
- [ ] Plaintiff's attorney name, firm, address, and telephone correct
- [ ] One summons per defendant
- [ ] Form is the current revision (check the AOUSC website)
- [ ] Saved as a fillable PDF (not flattened, not scanned)
