# Exemplar Playbook — sources, verification, and output formats

## Contents

- [Free-source catalog (scouts and verifiers)](#free-source-catalog-scouts-and-verifiers)
- [Outcome verification tradecraft (verifier)](#outcome-verification-tradecraft-verifier)
- [The sliding scale, restated for rulers-of-close-calls](#the-sliding-scale-restated-for-rulers-of-close-calls)
- [Bench memo format (phase 3 deliverable)](#bench-memo-format-phase-3-deliverable)
- [Master blueprint format (phase 4–5 deliverable)](#master-blueprint-format-phase-45-deliverable)
- [Review packet (phase 8 deliverable)](#review-packet-phase-8-deliverable)


Reference for the exemplar-drafting lane. The SKILL.md carries the protocol;
this file carries the field guide.

## Free-source catalog (scouts and verifiers)

**Never spend money.** No PACER logins, no paid retrievals, no transcript
purchases. Everything below is free.

### Federal filings

- **CourtListener / RECAP** — the largest free mirror of PACER documents.
  `search` on the RECAP collection full-texts filings; anything any RECAP
  user ever purchased is free here. Restrict `fields` aggressively. Docket
  sheets show what exists even when a document itself was never uploaded —
  that is how you find the ECF number to flag as paywalled.
- **DocketBird** — reads only (the firm's seat; every response carries `remaining_today`, never `DocketBird:track_case`): `search_documents` full-text across filings,
  `DocketBird:get_docket_sheet`, `DocketBird:get_document_text`; case results carry the
  complaint's document ID directly. Daily limits exist (~100 searches / 50
  documents) — batch thoughtfully, and report hitting a limit as a source
  failure, not an empty result.
- **Court websites** — judges' pages publish standing orders and sometimes
  notable opinions; district sites publish local rules and forms.
- **Free written opinions** — federal courts' written-opinion documents are
  fee-exempt and widely mirrored; an opinion deciding the exemplar motion is
  often free even when the motion itself is not.

### Texas state filings

- **re:SearchTX (research.txcourts.gov)** — statewide portal; public case
  information and many documents are viewable without charge depending on
  county and case type. Read-only browsing via WebFetch.
- **Texas appellate courts (txcourts.gov and each COA's site)** — appellate
  briefs and records are posted free on case pages; a merits brief that won
  is a first-rate exemplar, and the COA opinion confirms the outcome in the
  same place.
- **County/district clerk portals** — several large counties expose document
  images free or index them publicly (coverage varies; treat per-county).

### Brief banks and repositories (verify everything against a docket)

- State AG and DOJ websites (briefs and model complaints), agency
  enforcement complaints (FTC, SEC, EEOC — quality pleading exemplars).
- Law-school clinic and litigation-tracker repositories (e.g., civil-rights
  and consumer-law clearinghouses) that post filings with docket context.
- Bar-association and CLE materials found on the open web.
- General web search: search the way filings are titled, in quotes, plus the
  issue and "filetype:pdf" where useful. A snippet is not a source — open
  the document.

### What "paywalled — flag only" looks like

Report: case, court, docket number, ECF/document number, what the document
is, and the PACER estimate ($0.10/page, $3.00 cap for most documents; free
if a written opinion). The attorney decides; the `pacer-ecf` skill covers
retrieval mechanics and fee waivers ($30/quarter threshold).

## Outcome verification tradecraft (verifier)

Cheapest evidence first:

1. **The ruling itself, free** — RECAP order, published opinion, minute
   entry text on the docket sheet ("granted", "denied as moot", "granted in
   part").
2. **Docket trajectory inference** (LIKELY-WIN at best, never CONFIRMED):
   - MTD filed → no dismissal order → answer filed = complaint survived.
   - Motion to compel → order → production deadline/supplemental responses
     on the docket = likely granted.
   - MSJ → case proceeds to pretrial order/trial = denied at least in part.
   - Voluntary dismissal or settlement shortly after a motion = outcome
     ambiguous — do not spin it as a win.
3. **Appellate confirmation** — an appeal affirming judgment tells you who
   won below; appellate dockets and opinions are free.
4. **Secondary sources** — firm write-ups, news, verdict reporters:
   corroboration only, always checked against the docket.

Characterize precisely: granted-in-part is granted-in-part; with-leave-to-
amend matters; a survival on one claim of five is reported claim-by-claim
when the exemplar's value turns on it.

## The sliding scale, restated for rulers-of-close-calls

The scale trades verification effort against exemplar supply:

- Rare, exceptional exemplar on a niche issue → carry it UNCONFIRMED if
  nothing confirmed rivals it. Flag is mandatory, rank below confirmed, and
  say what would confirm it.
- Decent exemplar with many peers → confirmation is cheap selectivity: keep
  only confirmed winners.
- Never rank an UNCONFIRMED above a CONFIRMED-WIN of comparable quality.
- LOST exemplars never make the bench; their why-they-lost line feeds
  issue-spotting.

## Bench memo format (phase 3 deliverable)

Per exemplar, one block:

```
#N — [Case name], [court], [filed date] — [doc type]
Outcome: [tier] — [one-sentence resolution + evidence locator]
   [⚠ UNCONFIRMED flag line, when applicable, with what would confirm]
Fit: [jurisdiction fit / claim fit / posture fit — one line]
Why it's good: [two lines max]
Source: [free link, verbatim]
```

Then, always: **What I did not find** (dry searches, thin venues), **Source
failures** (named, with what is therefore missing), **Paywalled leads**
(flag-only list).

## Master blueprint format (phase 4–5 deliverable)

1. **Architecture** — consensus skeleton with variations noted; recommended
   structure for OUR draft with reasons.
2. **Per-claim checklists** — for each claim/ground: elements, the
   allegation/argument set the winners used per element, marked ☐ have-fact
   / ☐ NEEDS FACT / ☐ verify-applies for the present matter.
3. **Issues to anticipate** — union across exemplars, each tagged with which
   exemplar handled it and "verify against our facts".
4. **Authority map** — the authority-mapper table verbatim (controlling here
   / persuasive / not-law-here / gap-fill), plus the open research questions
   routed to `legal-research`.
5. **Craft notes** — transferable moves with exemplar-attributed examples.
6. **Transfer warnings** — what must NOT be transplanted.

## Review packet (phase 8 deliverable)

Draft (docx, house style) + fact-anchor verdict table + rules-compliance
table + style edit log + cite-verify table + a plain-language cover note:
what is resolved, what remains open (every surviving `[NEEDS FACT]`,
accepted-risk items), and the reminder that the signing attorney's review is
the final gate. Nothing in the packet is filed, served, sent, or saved to a
firm system without a fresh, specific approval.
