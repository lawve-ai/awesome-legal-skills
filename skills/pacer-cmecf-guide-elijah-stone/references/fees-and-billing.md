# PACER Fees and Billing

## Contents

- [The headline numbers](#the-headline-numbers)
- [What's actually billable](#whats-actually-billable)
- [How pages are counted](#how-pages-are-counted)
- [The $3 / 30-page cap — and what it doesn't apply to](#the-3--30-page-cap--and-what-it-doesnt-apply-to)
- [Note on printed pages vs. billed pages](#note-on-printed-pages-vs-billed-pages)
- [The $30 quarterly waiver](#the-30-quarterly-waiver)
- [Audio files](#audio-files)
- [Client codes](#client-codes)
- [Looking up usage and billing](#looking-up-usage-and-billing)
- [Paying](#paying)
- [What e-filing fees are NOT](#what-e-filing-fees-are-not)
- [Billing errors](#billing-errors)
- [Quick guidance to give users](#quick-guidance-to-give-users)


PACER is funded by user fees, not by appropriations. Almost everything billable is priced at $0.10 per page, with several exceptions and caps that determine whether a user actually pays.

For policy specifics that may have changed since this skill was written, point users at `https://pacer.uscourts.gov/policy-procedures` — significant changes are posted there and account holders are deemed to agree once posted.

---

## The headline numbers

- **$0.10** per billable page (standard)
- **$2.40** per audio file
- **$3.00 / 30 pages** — cap per single document
- **$30 / quarter** — fee waiver threshold (charges below this in a quarter are waived)
- Billing cycles: **January, April, July, October**

A "page" is computed differently depending on what's being charged — see *How pages are counted* below.

---

## What's actually billable

PACER searches, including those that return no results. The fact that a search returns zero hits does not make it free. This includes:

- Case Locator searches (PCL UI and PCL API)
- CM/ECF queries at any court
- Docket reports
- Filed documents (PDFs)
- Audio files
- Most reports from the Reports menu in CM/ECF

Both views and downloads bill the same. There is no way to view billable content without incurring the fee.

---

## How pages are counted

Three different counting schemes are in use depending on what you're fetching. This is the single most confusing part of PACER billing — keep it straight when explaining costs.

| Content | Page-count rule |
|---|---|
| HTML-formatted reports generally | A formula determines the page count |
| Docket reports, case reports, and search results from a court | Byte-count based: **4,320 bytes = 1 billable page** (computed before the docket sheet is reformatted as a webpage) |
| PDF documents (filed papers) | Actual PDF page count: **1 PDF page = 1 billable page** |
| PCL (PACER Case Locator) results | **54 lines = 1 billable page** |
| Audio files | Flat **$2.40 per file** (not per page) |

So a 10-line PCL result and a 50-line PCL result are both 1 page; an 80-page filed-PDF is 80 pages but capped at 30 (see below); and a docket-report at the court that extracts to 8,640 bytes is 2 pages.

---

## The $3 / 30-page cap — and what it doesn't apply to

Single-document fetches are capped at **$3.00 (30 pages)**. So requesting an 80-page PDF of a single filing costs $3, not $8.

The cap **does NOT apply to**:

- Transcripts of federal court proceedings
- New case reports
- Other non-case-specific reports or searches (most things in the **Reports** menu — Docket Activity by date range, Cause of Action reports, etc.)
- The PCL itself (PCL searches that yield large result sets aren't capped at 30 pages)

If a user is generating Docket Activity reports across a date range without specifying a case number, costs can be substantial — there's no $3 cap, and hundreds of new documents are filed daily at each court. With a specific case number, however, that report behaves like a single docket and the $3 cap applies.

Worth flagging when users ask: "Will this be capped?" Answer is *yes* for an individual case docket or filed document; *no* for cross-case reports and transcripts.

---

## Note on printed pages vs. billed pages

The number of pages that come out of a printer rarely matches the billed count, because of margins, font scaling, browser settings, and so on. **All users are billed equally for the same content** regardless of their print or display configuration.

---

## The $30 quarterly waiver

If your total accrued PACER charges in a calendar quarter are **$30 or less**, those fees are waived — you don't owe anything. Most casual or read-light users never pay anything because of this. The waiver applies to:

- Individual PACER accounts standing alone.
- A PAA — the *combined* total across all sub-users of the PAA must be ≤$30 for the PAA to qualify. So a firm's PAA hits the $30 threshold quickly; an individual at home rarely does.

The waiver is automatic. There's no opt-in.

---

## Audio files

$2.40 per file (flat). Not $0.10/page — a single audio file is its own line item.

---

## Client codes

Optional free-text tags attached to billable transactions. Useful for client billing pass-through and matter tracking. Behavior to know:

- The code is set per session/transaction. **It only appears in the detailed transaction history if it was entered before the transaction.** You can't retroactively tag a search.
- The PAA admin can **mandate** client codes — set in Settings → **Set PACER Billing Preferences**. Format/length can be enforced; a hint can be displayed; an admin can use **Check Client Code** to test sample values against the configured format.
- If client code is required and the user doesn't enter one, they can still log in but **cannot search** until they do.
- The Client Code Format field **does not accept spaces or commas** in the client code value.
- In the PCL UI, change the active client code via **Settings → Change Client Code**.
- In the PCL/Authentication APIs, supply via the `clientCode` field (auth) and the `X-CLIENT-CODE` header (PCL search calls).

---

## Looking up usage and billing

### As an individual user

`pacer.uscourts.gov` → log in to **Manage My Account** → **Usage** tab.

- **View Quarterly Invoice / Statement of Account** — the formal billing record.
- **View Detailed Transactions** — searchable by date, court, and client code. The single best place to audit charges. Each court site also offers a transaction receipt at the bottom of result pages.

### As a PAA admin

Manage My Account (with PAA login) → **Usage** → **View Detailed Transactions**. Filter by Sub User (one or All), Court, Client Code, Date Range, Transaction Type. Default view is itemized; switch to **Summary** or **Summary Details** for rollups. **Download Results** exports the data — tick the box before submitting and pick a file format.

### Sorting search results re-runs the search (and re-bills)

In the PCL, **sorting prompts a new search** and that new search is billable. The UI shows a fee notice asking you to confirm before proceeding. The same is true via the PCL API. If you can sort client-side after one fetch, do so; if you must sort server-side, build the sort into the original query rather than re-sorting after.

### Batch results bill once

In the PCL API, batch jobs (`/cases/download` or `/parties/download`) bill *only when the results are actually downloaded*, not when started or polled. Status checks and listing batch jobs are free. Each batch can be downloaded once and then deleted.

---

## Paying

**Online:** Manage My Account → Payments → Make One-Time PACER Fee Payment. Or store a default card via Manage My Stored Payment Information for automatic billing of PACER fees.

**By phone:** PACER Service Center, 800-676-6856 — VISA, MasterCard, Discover, or American Express.

**By check:** include your account number with the check (or the payment can be misapplied). Send to:

```
U.S. Courts: PACER
P.O. Box 5208
Portland, OR 97208-5208
```

The Payments tab is hidden until your account is activated.

---

## What e-filing fees are NOT

E-filing and attorney-admissions fees paid to a court (e.g., the filing fee for opening a civil case) are **not** PACER charges. They are court fees and are charged to the **individual's stored payment** at the court's CM/ECF, not to the PAA. The PAA only handles PACER usage.

This trips up new PAA admins regularly — the firm's PAA card pays for searches and docket views, but each attorney's individual card pays for filings.

---

## Billing errors

If a charge appears wrong: submit a **Credit Request Form** to the PSC. Forms can be faxed to **210-301-6441**. **Never include your password** with any correspondence to PSC, including credit-request forms. A PSC representative will contact the account holder during the review process.

---

## Quick guidance to give users

- "Will I be charged for this?" — Almost always yes if it's PACER (search, docket, document). The exceptions are batch *status* checks and batch *job listings* on the PCL API.
- "Why was I charged for a search that returned nothing?" — Searches bill regardless of results.
- "Is there a free way to learn?" — Yes:
  - QA environment: `qa-pacer.uscourts.gov` (separate account, no charges)
  - Demo CM/ECF training site (real NY Western District data from 1/1/2007–7/1/2007)
- "Why is my PCL bill so high?" — Most often: paged through many results, re-sorted (which re-runs the search), or downloaded a wide batch. The detailed-transactions view will show exactly what was billed.
- "I'm under the $30 waiver, so why was I billed?" — On a PAA, the threshold is the *aggregate* across all attached accounts.
- "Can I get a 30-page cap on a Docket Activity report?" — Yes, *if* you specify a case number. Without one, the cap doesn't apply.
