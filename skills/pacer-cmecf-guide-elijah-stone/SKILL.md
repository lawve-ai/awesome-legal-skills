---
name: "pacer-ecf"
description: "Explains PACER and CM/ECF, the federal courts' records and e-filing systems: account types, fees and caps, multifactor authentication, case-number formats, docket reports, filing redaction rules, court lookup data and the PACER API. Use for any question about federal e-filing, PACER fees or accounts, or finding a federal court's CM/ECF site. Does not cover state e-filing systems such as eFileTexas."
license: "cc-by-4.0"
metadata:
  author: "Bearstone Law, PLLC"
  license: "cc-by-4.0"
  version: "2026-11-06"
---

# PACER / CM/ECF — How-To and Technical Reference

## Requirements

- Python 3.9 or later for `scripts/lookup_court.py` (standard library only).
- A PACER account for anything beyond reading this guide.

## What PACER and CM/ECF are, and why the distinction matters

These are two systems that share an account but do different things, and almost every operational question turns on knowing which is which:

- **PACER** (Public Access to Court Electronic Records) is the **read** side: searching cases, viewing dockets, downloading filed documents, and billing. Run by the PACER Service Center (PSC) at the Administrative Office of the U.S. Courts.
- **CM/ECF** (Case Management / Electronic Case Files) is the **write** side: each individual federal court runs its own CM/ECF instance for accepting electronic filings, generating Notices of Electronic Filing (NEFs), and managing the docket.
- A single **PACER account** authenticates against both — but e-filing privileges in any given court must be requested separately and approved by that court.

"NextGen CM/ECF" is the current generation; on NextGen courts the same PACER login works for filing. Older "legacy" accounts existed before this and required separate per-court credentials. All appellate courts are on NextGen; district and bankruptcy courts have largely converted but each is independent. To check a specific court, look it up in the bundled lookup data (see *Looking up a specific court* below).

## How to use this skill

The skill is organized so the SKILL.md can answer most direct questions; for deeper material, read the relevant reference file. Pull in references on demand — don't load all of them up front.

| If the user is asking about… | Read |
|---|---|
| API calls, auth tokens, X-NEXT-GEN-CSO, JSON/XML payloads, batch jobs, error codes | `references/api.md` |
| Court IDs, NOS codes, bankruptcy chapters, case types, regions, sortable fields | `references/codes.md` |
| Registration, login, MFA enrollment, Manage My Account, PAA admin, Maintenance tab | `references/ui-workflows.md` |
| Fees, the $30 waiver, page caps, client codes, billing cycles, payment | `references/fees-and-billing.md` |
| A specific federal court (login URL, software version, flag translations, locations) | `references/court-cmecf-lookup-data.json` via `scripts/lookup_court.py` — see below |

## Account types — pick the right one before doing anything else

PACER offers four registration paths and the right one depends on what the user actually needs to do. Mismatched accounts are the most common point of friction.

- **Case Search Only** — read-only access to dockets and documents. No filing privileges. Most common choice. If a credit card is supplied at registration, search is active immediately; otherwise an authentication token arrives by U.S. mail in 7–10 business days.
- **Attorney Filer** — required to e-file as counsel. Done through the nationwide centralized attorney admissions/e-file registration on `pacer.uscourts.gov`, but admission/registration must still be processed by *each court* individually.
- **Non-Attorney Filer** — for pro se filers, court reporters, filing agents, creditors, trustees, etc. Not all courts accept all non-attorney filer types; the court determines eligibility.
- **PACER Administrative Account (PAA)** — billing-and-management account for firms/organizations. Does *not* itself search or file; it consolidates billing and lets an admin add/remove sub-users, set client-code policy, and pull usage reports. E-filing fees go to the *individual's* card, not the PAA — the PAA only manages PACER usage charges. See `references/ui-workflows.md` for full PAA workflow.

When unsure which account someone needs, point them to the **Registration Wizard** at `pacer.uscourts.gov`.

## Reading a federal case number

Federal case numbers encode several fields. The full form is `o:yy-tp-nnnnn`:

- `o` — divisional office (1 digit; courts with multiple divisions assign codes 1, 2, 3, …)
- `yy` — last two digits of filing year (4-digit year is also accepted in API calls)
- `tp` — case type code (`cv` civil, `cr` criminal, `bk` bankruptcy, `ap` appellate/adversary depending on context, `mj` magistrate, `md` multidistrict, etc.)
- `nnnnn` — five-digit sequence number

Example: `1:05-cv-06794` — office 1, filed 2005, civil, sequence 6794. Bankruptcy: `1:05-bk-06794`. Appellate cases use a 4-digit Nature-of-Suit code where the leading digit indicates posture (1=USA plaintiff, 2=USA defendant, 3=private, 4=diversity, 5=local/state issue); district and bankruptcy use 3-digit NOS codes.

If only `yy-nnnnn` is given (e.g., `05-06794`), all matching cases across types and offices come back. The PCL API accepts most format variants — see `references/api.md`.

## Two distinct ways to get case information

People sometimes blur these together; clarify which one they want before answering operational questions.

**1. PACER Case Locator (PCL)** — the *nationwide* index. Use when the location of the case is unknown, or you want to find every case a party is in across federal courts. Data is loaded nightly from the courts. Search by case number, party name, SSN/EIN (bankruptcy only), date range, NOS, etc. UI at `pcl.uscourts.gov`; programmatic access via the PCL API (`references/api.md`). Results link out to each court's CM/ECF.

**2. CM/ECF query at the specific court** — use when you already know the court. UI is at the court's CM/ECF site (e.g., `https://ecf.txnd.uscourts.gov` for Texas Northern District). Login uses the same PACER credentials. The Query screen offers richer per-court search, including Deadlines/Hearings, Docket Report, Cause of Action, party-type filters, Associated Cases, and the docket-text "silver bullet" expansion. Once authenticated at one court, you can navigate to other courts' CM/ECF without re-logging-in within the session.

PCL is for **discovery across courts**. CM/ECF is for **deep work within a court**.

## What's in a docket report

A typical CM/ECF Docket Report shows the civil/criminal cover-sheet info, every docket entry, deadlines/hearings, and (where present) a clickable link or icon next to each entry pointing to the filed document. **No icon means the document is not available through PACER** — you have to order it from the clerk's office. The "View Multiple Documents" feature lets you check off entries and download in one bundle, capped at 10 MB. Going over 10 MB throws an error and you have to split the request.

The Reports menu offers Docket Activity (date-range across one or many cases), various report types, and Utilities. Hundreds of new documents are filed daily at each court, so date-range queries without a case number can return very large result sets — and those report-menu reports are *not* capped at 30 pages or $3.

## Fees in one paragraph (full detail in `references/fees-and-billing.md`)

PACER charges $0.10 per page (HTML reports, PDFs, and PCL results all bill differently — see reference). Audio files are $2.40 each. Single-document charges cap at $3 / 30 pages — but that cap **does not apply** to transcripts of proceedings, new-case reports, or other non-case-specific reports from the Reports menu. Quarterly usage of $30 or less is **waived**. Billing cycles run January, April, July, October. PSC contact: **800-676-6856** or `pacer@psc.uscourts.gov`, 7am–6pm CT Mon–Fri.

## Multifactor authentication (MFA)

MFA is **required** for users with filing or any CM/ECF-level access; PACER-only (search-only) users may opt in. Two methods:

- **Authentication app** (recommended) — TOTP-based (Authy, Duo, Google Authenticator, Microsoft Authenticator, FreeOTP, etc.). Up to 5 apps per account, useful for shared/paralegal access.
- **Backup codes** — 10 single-use codes; less ideal because they get lost. Tip: use the *last* backup code to generate a new set, otherwise you'll have to use the email-based one-time-passcode recovery flow.

Lost-device recovery: at the PACER login, click "Click here if you need a one-time passcode" — answer the security question, get a code by email, log in, and re-enroll. Full step-by-step in `references/ui-workflows.md`.

For programmatic auth with MFA: the OTP can be supplied in the `otpCode` field of the auth request, and can be generated programmatically from the secret key (visible in Manage My Account) using any TOTP library — 6 digits, 30-second window. See `references/api.md` for the auth flow and a Java TOTP example.

## Looking up a specific federal court (bundled data)

The skill bundles `references/court-cmecf-lookup-data.json`, which is the official PACER court-CMECF lookup feed (210 records: 96 district, 94 bankruptcy, 16 appeals, 4 national). Each record includes:

- `court_id` (e.g., `TXNDC`, `AKBK`), `type`, `circuit`, `software_version`, `go_live_date`
- `web_url` — the court's public website (informational pages, local rules)
- `login_url` — the CM/ECF login URL (this is the URL that matters for filing/querying)
- `merge_doc_size` — max merged-document size for that court
- `counties`, `locations` (clerk offices with address/phone/hours/email), `help_desk` phone numbers
- `flags` — bankruptcy/case flag codes with translations (each court defines its own; this is the authoritative per-court list)

To answer per-court questions, use the bundled helper:

```bash
python3 scripts/lookup_court.py court TXNDC          # full record by court_id
python3 scripts/lookup_court.py court "Texas Northern District"   # by title
python3 scripts/lookup_court.py search texas         # all matching courts
python3 scripts/lookup_court.py flag CLOSED txnbk    # translate a flag code at a court
python3 scripts/lookup_court.py flag CLOSED          # translate a flag code anywhere it appears
python3 scripts/lookup_court.py login txndc          # just the login URL
```

The script is small and self-contained — read it before invoking if the user wants something it doesn't directly support, then either extend it or write a one-liner against the JSON.

## Pointers worth handing the user verbatim

- PACER homepage: `https://pacer.uscourts.gov`
- PACER Case Locator: `https://pcl.uscourts.gov`
- Court CM/ECF Lookup (the official version of the bundled data): `https://pacer.uscourts.gov/file-case/court-cmecf-lookup`
- QA / training environment: `https://qa-pacer.uscourts.gov` (separate account, no charges)
- Demo CM/ECF training site: populated with real NY Western District data from 1/1/2007–7/1/2007, free
- PSC: 800-676-6856 / `pacer@psc.uscourts.gov`, 7am–6pm CT Mon–Fri
- Civil cover sheet NOS code list: `https://www.uscourts.gov/sites/default/files/js_044_code_descriptions.pdf`

## Gotchas: when to push back
A few situations where the user's premise needs gentle correction before answering:

- **"PACER will let me file"** — no. Filing happens in CM/ECF at a specific court, and only after that court has approved your e-file registration. PACER is the access/billing layer; e-file privileges are granted court-by-court.
- **"I'll just use my PAA to search"** — PAA is admin/billing only. Searching requires an individual PACER account that's attached to the PAA.
- **"I lost my password, send it to me"** — PACER never emails passwords. Password resets go through Manage My Account; never include a password in any correspondence with PSC, including credit-request forms.
- **"I'll bypass PACER fees by hitting the URL directly"** — there's no way to. The 10¢/page rule applies to anything billable whether viewed, printed, or downloaded; PCL counts 54 lines = 1 page; HTML reports use a byte-based formula.
- **"I'll skip MFA, my account is just for searching"** — fine for now if the user is search-only, but the moment they request e-file privileges they'll be required to enroll, and the system will start prompting (3 skips, then enforced).

## Filing redaction — non-negotiable for filers

Every authenticated filing API call requires `redactFlag: "1"`. By setting it, the filer affirms compliance with redacting: SSNs/TINs, dates of birth, names of minor children, financial account numbers, and (in criminal cases) home addresses — per Fed. R. App. P. 25(a)(5), Fed. R. Civ. P. 5.2, Fed. R. Crim. P. 49.1, and Fed. R. Bankr. P. 9037. This applies to documents *and* attachments. If the user is building automation that files, surface this requirement clearly — the auth call will fail without it for filer accounts.

## When the user wants to build automation

Three pieces compose any in-house PACER/CM/ECF automation:

1. **Authentication API** — `POST https://pacer.login.uscourts.gov/services/cso-auth` returns a 128-character `nextGenCSO` token. Reuse the token across calls until it expires; don't re-auth on every search. (`references/api.md` → "Authentication")
2. **PCL API** — REST endpoints under `https://pcl.uscourts.gov/pcl-public-api/rest/` for case and party search, immediate (54-row pages, max 100 pages) or batch (max 108,000 rows, async). Pass the token in the `X-NEXT-GEN-CSO` header. (`references/api.md` → "PCL API")
3. **Per-court CM/ECF** — there is no general public API for filing or for pulling docket reports; CM/ECF is web-based per court. Some courts publish RSS feeds of new docket entries, and the `login_url` in the bundled lookup is where the per-court session lives. For docket-pull/calendaring automation, the typical pattern is: PCL API to discover cases, then per-court CM/ECF page-fetch (with the same auth token) for docket reports. **Always test in QA first** (`https://qa-pacer.uscourts.gov` with a separate QA account) — searches there are free.

For docketing/calendaring in particular: docket reports include Deadlines/Hearings entries that can be parsed for upcoming dates. Each entry's "silver bullet" expansion shows the docket text. NEFs (Notices of Electronic Filing) for cases the user is on are pushed by email — preferences (frequency, format, secondary email for appellate) are set in Manage My Account → Maintenance → "Update E-Filer Email Noticing and Frequency."

## What this skill is not

- Not a substitute for the official PACER documentation when something operational changes — significant policy/procedure changes are posted at `https://pacer.uscourts.gov/policy-procedures` and account holders are deemed to agree to them once posted. When the user asks a fee or policy question that sounds time-sensitive, prefer linking them to the live PACER page over reciting the bundled material.
- Not legal advice. Many user questions blend PACER mechanics with substantive procedure (FRCP, local rules, redaction obligations). Answer the PACER mechanics confidently; the substantive procedural questions belong with the user's own counsel or court rules.
- Not a state-court system. PACER and CM/ECF are federal only. State courts have their own e-filing systems (e.g., Tyler Technologies' eFileTexas).

## Other supporting files

- License, attribution and disclaimer: load only when asked about reuse: `references/notice.md`.
