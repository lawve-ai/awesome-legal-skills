# The exhibit package

## Contents

- [1. Bates convention](#1-bates-convention)
- [2. The standard package](#2-the-standard-package)
- [3. The chronology, not the records](#3-the-chronology-not-the-records)
- [4. Making the bills and records self-proving](#4-making-the-bills-and-records-self-proving)
- [5. Lien disclosure — information, never a condition](#5-lien-disclosure--information-never-a-condition)
- [6. HIPAA and authorization hygiene](#6-hipaa-and-authorization-hygiene)
- [7. Assembly checklist](#7-assembly-checklist)


The demand is the argument; the exhibit set is the proof. An adjuster with settlement authority has
to justify the payment inside the carrier's own file. Everything in the package exists to make that
justification easy to write and hard to attack.

Verified citations are in `authorities.md`. Records ordering, chronology construction, and billing
extraction belong to `medical-records-and-chronology`; this file covers only what the demand package
needs and how it is assembled.

## 1. Bates convention

One continuous range per demand package, applied before anything is sent, never renumbered
afterward.

```
BSL-<MATTER>-000001
```

- `BSL` — firm prefix, constant.
- `<MATTER>` — the Backdocket claim number, so any page can be traced back to the file without the
  cover letter.
- Six digits, zero-padded, continuous across all exhibits in the package.

Rules that matter later:

- **Number before you redact, and keep an unredacted master.** The redacted set is what goes out; the
  master is what proves what the redaction covered.
- **Never reuse or reassign a number.** If a page is added after the package is sent, start a new
  block (e.g., `...-001000` for the supplement) and send a supplemental index.
- **Photographs and video get Bates numbers too** — a still frame per video with the file name,
  duration, and hash recorded in the index.
- **The index must match what was actually enclosed.** An index that lists an exhibit not in the box
  is the adjuster's cheapest excuse for delay and, on Track A, an argument about what the carrier had
  a reasonable opportunity to evaluate.

Build the index from `references/templates/exhibit-index-and-bates-log.md`.

## 2. The standard package

Ordered as an adjuster reads it, not as a lawyer files it.

| Tab | Contents | Notes |
|---|---|---|
| A | Liability proof | Crash/incident report, scene photographs, statements, video, ECM/telematics, inspection reports, citations, prior-incident history |
| B | Treatment chronology | The attorney-verified chronology, not the raw records |
| C | Medical records | Chronological by provider, each provider behind its own sub-tab, with the custodian affidavit in front of that provider's records |
| D | Billing summary and bills | Three-column summary (billed / adjustments / paid or incurred) in front of the bills |
| E | Future care | Physician recommendation or life-care plan, with its author's CV |
| F | Wage and earning-capacity proof | Employer verification, W-2s, returns, economist or vocational report |
| G | Photographs of the client | Pre-injury life, injuries, scars, assistive devices, adaptive changes at home |
| H | Third-party statements | Declarations from family, coworkers, or supervisors on before-and-after |
| I | Lien schedule | Disclosure only — see § 5 |
| J | Legal authority, if any | Clean Bluebook, no URLs; Authority Verification Table delivered separately |

**On a Track B first-party file**, tabs A–H are replaced by: the certified policy and endorsement
schedule; the claim correspondence timeline; the claimant's estimate with the segregated covered
scope; the carrier's estimate and any engineer report; photographs and moisture/inspection data; and
proof of prior payments and the deductible. See `texas-insurance-coverage-and-bad-faith`.

**Do not enclose what you would not produce.** Everything sent is discoverable, quotable, and
permanent. A draft expert report, a client's unfiltered narrative, or an internal valuation memo does
not belong in a demand package.

## 3. The chronology, not the records

A carrier's adjuster will not read 900 pages. The chronology is what converts the record set into an
evaluation.

- **One row per event:** date, provider, complaint, objective finding, treatment, work status, and
  the Bates range.
- **Attorney-verified.** Every date and every dollar checked against the source page before the
  package leaves. The extraction tool is a drafting aid; the attorney is the source of truth.
- **Treatment gaps addressed in the chronology itself.** A gap the defense finds is a credibility
  problem; a gap the demand explains — job loss, insurance lapse, a pandemic closure, a referral
  wait — is a fact.
- **Prior injuries and degenerative findings disclosed.** Surfacing an old L5-S1 finding and
  explaining it is worth far more than having the defense produce it from a records subpoena.

`medical-records-and-chronology` produces the chronology and the billing summary; this package
consumes them.

## 4. Making the bills and records self-proving

Two instruments, and they do different jobs.

**Tex. R. Evid. 902(10) business-records affidavit** — self-authentication of the records themselves.
This is a **rule**; pull the current text, the filing/notice window, and the affidavit form from
`texas-civil-litigation`, not from midpage and not from memory. Get the custodian affidavit with the
records at the time of the initial request; going back for it later costs a second fee and weeks.

**Tex. Civ. Prac. & Rem. Code § 18.001 affidavit** — reasonableness of the amount charged and
necessity of the service. Verified mechanics:

- An uncontroverted affidavit is **sufficient evidence** to support findings that the amount charged
  was reasonable and the service necessary — but it "is not evidence of and does not support a
  finding of the **causation** element." § 18.001(b). Causation still needs a witness.
- **Service of the affidavit:** by the earlier of **90 days after the defendant files an answer**, the
  court-ordered expert-designation date, or the TRCP expert-designation date. § 18.001(d). For a
  provider whose services first begin after the answer, by the earlier of the two designation dates.
  § 18.001(d-1).
- **Notice of service** must be filed with the clerk. The affidavit itself need not be filed before
  trial except as the Rules of Evidence require. § 18.001(d-2).
- **Counteraffidavit:** by the earlier of **120 days after the answer** or the designation dates
  (§ 18.001(e)); if the affidavit came under (d-1), by the **later** of 30 days after service or the
  designation dates (§ 18.001(e-1)). It must give reasonable notice of the basis for controverting,
  be sworn, and be made by a person **qualified by knowledge, skill, experience, training, education,
  or other expertise** to testify in contravention. § 18.001(f).
- The form of affidavit is in § 18.002.
- *Haygood* is the limit: § 18.001 is "purely procedural" and "does not establish that billed charges
  are reasonable and necessary." An 18.001 affidavit on gross charges does not defeat paid-or-incurred.

**Why this belongs in a pre-suit demand package.** The § 18.001 clocks run from the answer, so nothing
is due yet. Enclosing the affidavits anyway signals that the file is trial-ready and removes the
adjuster's easiest reserve-justification ("plaintiff has no proof the charges are reasonable"). Note
that § 18.001 was substantially rewritten effective September 1, 2019; on an older file confirm which
version governs (`legal-research-protocol.md` § 1).

## 5. Lien disclosure — information, never a condition

**The rule this skill enforces:** liens are disclosed as *information* and satisfied out of the
plaintiff's side of the ledger. A demand that carves out a lien, conditions acceptance on lien
resolution, or asks the carrier to issue a joint check to a lienholder is a **conditional** offer and
is not a *Stowers* demand. `stowers-demand.md` § 3.

**What to include (Tab I):**

| Lienholder | Type | Asserted amount | Status | Documentation |
|---|---|---|---|---|

Types to screen for on every file: hospital and EMS liens; health-plan subrogation (self-funded ERISA
vs. insured — a decisive distinction); Medicare conditional payments; Medicaid; TRICARE and FEHBA;
workers' compensation subrogation; child-support liens; and letters of protection.

**How to say it in the demand:**

> Claimant has identified the potential lien and subrogation interests listed at Tab I. Claimant will
> be responsible for satisfying all valid liens and subrogation interests out of any settlement
> proceeds and will indemnify and hold [Insured] harmless as to them. **This offer is not conditioned
> on the resolution of any lien or subrogation interest.**

That paragraph does the carrier's real worry — being sued twice — without creating a condition. It is
the single most important sentence in Tab I.

**What not to do:** do not promise a specific reduction, do not represent that a lien is invalid, and
do not commit to a distribution the client has not approved.

The reduction work itself — Tex. Prop. Code ch. 55 perfection defects, ERISA plan-document requests,
Medicare conditional-payment and procurement-cost math, comp subrogation under Tex. Lab. Code § 417 —
is out of scope here and unverified in this skill. Route comp subrogation to
`texas-workers-compensation`; run the protocol on the rest before asserting anything about a lien's
validity or amount.

## 6. HIPAA and authorization hygiene

- **Use a narrow, purpose-limited authorization.** A blanket authorization handed to a defense
  carrier is an open door to every provider the client has ever seen.
- **Do not send a signed authorization with a pre-suit demand** unless there is a specific reason to.
  The package should contain the records the demand relies on, not a license to collect more.
- **Send PHI by a method that can carry it** — encrypted portal or secure file transfer, not an
  unencrypted attachment to an adjuster's general inbox.
- **Records with third-party PHI get redacted** before Bates numbering, with the unredacted master
  retained.
- **PHI never goes into chat, a scratch directory, or a shared drive that is not the matter folder.**
  Keep working extractions inside the matter's own storage and out of any repository.
- **Log every disclosure** — what was sent, to whom, when, and under what authority — in the matter
  file.

## 7. Assembly checklist

- [ ] Bates numbering applied continuously; redactions done before numbering; unredacted master kept.
- [ ] Index generated from `references/templates/exhibit-index-and-bates-log.md` and reconciled page-by-page against
      what is actually enclosed.
- [ ] Chronology attorney-verified against source pages; every date and dollar checked.
- [ ] Billing summary in three columns; demand figures pulled from the paid-or-incurred column.
- [ ] Custodian affidavits present for each provider's records.
- [ ] § 18.001 affidavits enclosed where available, in § 18.002 form.
- [ ] Future-care and earning-capacity opinions have named authors and attached credentials.
- [ ] Lien schedule complete, with the not-conditioned sentence in the demand body.
- [ ] Nothing enclosed that the firm would not produce in discovery.
- [ ] PHI transmitted by an appropriate method; disclosure logged.
- [ ] Total page count and exhibit count recorded in `references/templates/time-limited-demand-tracker.md`.
