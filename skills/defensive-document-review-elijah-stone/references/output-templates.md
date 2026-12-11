# Output Templates

## Contents

- [1. Client hold letter (Stage 1, day one)](#1-client-hold-letter-stage-1-day-one)
- [2. Source-map interview record (Stage 1)](#2-source-map-interview-record-stage-1)
- [3. Response map (Stage 0)](#3-response-map-stage-0)
- [4. Written responses & objections (Stage 6)](#4-written-responses--objections-stage-6)
- [5. Withholding statement (Texas, Stage 6)](#5-withholding-statement-texas-stage-6)
- [6. Privilege log (service copy, Stage 6)](#6-privilege-log-service-copy-stage-6)
- [7. Production transmittal (Stage 7 — served; house style)](#7-production-transmittal-stage-7--served-house-style)
- [8. Volume QC report (Stage 7, internal)](#8-volume-qc-report-stage-7-internal)
- [9. Sensitive-document memo (Stage 5, internal — attorney eyes)](#9-sensitive-document-memo-stage-5-internal--attorney-eyes)
- [10. Defensibility memo (running, internal)](#10-defensibility-memo-running-internal)
- [11. Supplementation log](#11-supplementation-log)
- [12. Session-close summary (every session, chat deliverable)](#12-session-close-summary-every-session-chat-deliverable)


Deliverables by stage. Adapt; don't pad. Internal artifacts get the work-product header; served documents follow the Bearstone house style in `texas-federal-civil-litigation/references/bearstone-style-guide.md` and the forum's formatting rules (pull caption blocks and certificates from the litigation skills).

**Work-product header — on every internal artifact:**

```
ATTORNEY WORK PRODUCT — PRIVILEGED AND CONFIDENTIAL
Prepared at the direction of counsel in anticipation of litigation.
AI-ASSISTED DRAFT. Codings and screen results are leads requiring attorney verification.
Matter: <caption> · Cause No. <no.> · Prepared: <date>
```

Contents: 1 Hold letter · 2 Source map · 3 Response map · 4 Written responses (TX / Fed) · 5 Withholding statement · 6 Privilege log · 7 Production transmittal · 8 QC report · 9 Sensitive-document memo · 10 Defensibility memo · 11 Supplementation log · 12 Session-close summary

---

## 1. Client hold letter (Stage 1, day one)

Plain English at an eighth-grade register; signature line; keep the signed copy in `collection/`.

```markdown
# Keeping Your Evidence Safe — What You Must Do Starting Today

Dear <client>,

Your case depends partly on messages, photos, and records that exist right now on your
phone and accounts. Courts punish people — sometimes by throwing out parts of their case —
when this material is deleted, even accidentally. From today until your case fully ends:

**Do these today (we'll help at your appointment):**
1. iPhone: Settings → Apps → Messages → Keep Messages → set to **Forever**.
2. If any app deletes messages automatically (Snapchat, Signal's disappearing messages,
   WhatsApp timers), turn that off for conversations about your <incident/job/injuries>.

**Do not do these — even if a post feels embarrassing or private:**
3. Do not delete ANY texts, emails, photos, videos, voicemails, posts, or comments.
4. Do not delete, deactivate, or "clean up" any social media account. (Making an account
   private going forward is OK. Deleting old content is not.)
5. Do not trade in, reset, or throw away your phone — or any OLD phone in a drawer. Tell
   us about old phones; we may collect from them.
6. Do not delete any app.

**Also:**
7. Save voicemails about the case now (we'll show you how) — phone companies erase them.
8. Keep paying for / logging into your email and storage accounts so they don't lapse.
9. When in doubt, keep it and call us. Keeping too much is free. Deleting the wrong thing
   can badly damage your case.

I have read this letter, I understand it, and I will follow it.

Signed: _______________  Date: _______
```

## 2. Source-map interview record (Stage 1)

One row per source; this document is the coverage baseline for the whole review.

```markdown
# Source Map — <client> · <matter-slug>
[work-product header]
Interviewed: <date> · By: <initials> · Method: <in person / video, recorded? y/n>

| # | Source | Custodian | Date range | Auto-delete risk | Collection method | Status |
|---|---|---|---|---|---|---|
| S-01 | iPhone 14 (current) — texts | Client | 2023-01 → | Keep Messages was 30 DAYS — fixed 7/10, noted | Encrypted backup + iMazing export | Collected 7/10 |
| S-02 | iPhone 8 (drawer phone) | Client | 2019–2023 | Powered off | Hold in office; collect if period relevant | Mapped — decision pending |
| S-03 | Gmail (personal) | Client | all | none | Takeout → MBOX, label-filtered | Collected 7/11 |
| S-04 | Facebook + Messenger | Client | all | none | DYI export, JSON, full range | Collected 7/11 |
| S-05 | Spouse's phone — thread w/ client re incident | Spouse | 2024-03 → | UNKNOWN — hold letter sent to spouse 7/09 | Targeted thread export | Pending |
| S-06 | MyChart (Memorial) | Client | 2020 → | n/a | Portal download + records request | Requested 7/12 |

**Declined / not collected (with reason):** S-07 employer email — client has no lawful access
post-termination; employer-side ESI via discovery (noted in defensibility memo).
```

## 3. Response map (Stage 0)

```markdown
# Response Map — <set_id> · due <date>
[work-product header]

| No. | Request (gist) | Interpretation to state | Objections (with reasons) | Withholding on objection? | Expected sources |
|---|---|---|---|---|---|
| 1 | All communications w/ any Kwik-E-Mart rep | none needed | none | n/a | S-01 texts, S-03 email |
| 2 | "All documents relevant to the incident" | — | Overbroad as a matter of law (Loftin v. Martin); will produce docs re <specific topics> | Yes — beyond stated scope | all |
| 3 | All medical records 10 yrs | Records for injuries in issue (lumbar, right knee) + 5-yr same-part history | Overbroad as to time/condition (K Mart v. Sanderson); production limited accordingly | Yes — unrelated conditions | S-06 |
| 4 | Complete download of phone | Responsive threads per Nos. 1, 5–6 | Disproportionate / intrusive (Weekley Homes; 192.4); targeted export offered | Yes — non-responsive contents | S-01 |
```

## 4. Written responses & objections (Stage 6)

Texas skeleton (federal: swap the rule cites, add the 34(b)(2)(C) sentence to every objection, state the ESI form under 34(b)(2)(D); pull caption/certificate from the litigation skills):

```markdown
PLAINTIFF'S RESPONSES TO DEFENDANT'S FIRST REQUESTS FOR PRODUCTION

REQUEST FOR PRODUCTION NO. 3: [verbatim request]

RESPONSE: Plaintiff objects to this request as overbroad as to time and scope because it
seeks ten years of medical records without limitation to the conditions in issue; requests
for a plaintiff's entire medical history exceed permissible scope. K Mart Corp. v.
Sanderson, 937 S.W.2d 429 (Tex. 1996). Plaintiff interprets this request to seek records
relating to the injuries in issue (lumbar spine, right knee) and, for those body parts,
the five years preceding the incident, and responds on that basis. Responsive materials
outside that scope are being withheld on this objection. Subject to the stated
interpretation, produced: SIMPSON-000201–000388, designated CONFIDENTIAL under the
Protective Order. Plaintiff has withheld privileged material; see the Withholding
Statement served herewith pursuant to Tex. R. Civ. P. 193.3(a).
```

Rules embedded in the skeleton: objection + reason + scope of refusal in one breath; interpretation stated; partial compliance delivered; withholding disclosed; no general objections; "subject to and without waiving" never appears.

## 5. Withholding statement (Texas, Stage 6)

```markdown
PLAINTIFF'S WITHHOLDING STATEMENT (Tex. R. Civ. P. 193.3(a))

Plaintiff has withheld information and material responsive to the following requests, on
the following privileges:

| Request | Privilege(s) asserted |
|---|---|
| RFP Nos. 1, 5 | Attorney-client privilege (Tex. R. Evid. 503); work product (Tex. R. Civ. P. 192.5) |
| RFP No. 8 | Marital communications (Tex. R. Evid. 504) |

This statement does not extend to privileged communications and materials exempt from
disclosure under Tex. R. Civ. P. 193.3(c). Plaintiff will identify the withheld material
as provided by Rule 193.3(b) upon request.
```

## 6. Privilege log (service copy, Stage 6)

```markdown
PLAINTIFF'S PRIVILEGE LOG — served <date> (response to Rule 193.3(b) request of <date>)
Convention: email threads are logged at the most-inclusive message. * = attorney or
attorney's representative (key below).

| No. | Date | Author | Recipients (cc) | Type | Privilege | Description |
|---|---|---|---|---|---|---|
| PRIV-001 | 2024-04-02 | H. Simpson | L. Hutz* (—) | Text thread (14 msgs) | AC | Client communication with prior consulted counsel seeking legal advice regarding the incident, before retention of current counsel |
| PRIV-002 | 2024-03-20 | H. Simpson | (none) | Handwritten notes, 3 pp. | WP | Chronology of incident prepared by client at the direction of counsel in anticipation of litigation |
| PRIV-003 | 2024-05-11 | H. Simpson | M. Simpson (—) | Text thread (6 msgs) | Marital | Confidential communications between spouses concerning the litigation |

Key: L. Hutz — attorney, Hutz Law PLLC (consulted March–April 2024).
Redacted productions: SIMPSON-000412 (PRIV-004 basis; redaction of legal-advice content
within otherwise responsive email).
```

## 7. Production transmittal (Stage 7 — served; house style)

```markdown
Re: <caption> — Plaintiff's Production, Volume VOL001

Counsel:

Enclosed via <secure link, expires <date>> is Plaintiff's first production volume:

- Bates range: SIMPSON-000001–001206 (422 documents)
- Responsive to: Plaintiff's Responses to Defendant's First RFPs, served herewith
- Organization: organized and labeled to correspond to the requests — see the enclosed
  correspondence index mapping Bates ranges to request numbers
- Form: text-searchable PDF, family relationships intact; natives preserved and available
  on reasonable request
- Designations: 210 documents CONFIDENTIAL under the Protective Order § <x>
- A Withholding Statement under Rule 193.3(a) accompanies the responses

Please confirm receipt and successful download.
```

## 8. Volume QC report (Stage 7, internal)

The ten door-checklist lines from `qc-and-production.md` §5, each with pass/fail, evidence one-liner, and initials — plus the funnel: `collected → deduped → responsive → privileged (exempt/logged) → produced (Bates range)`. Filed in `productions/VOL00N/`.

## 9. Sensitive-document memo (Stage 5, internal — attorney eyes)

```markdown
# Sensitive Documents Going Out — VOL001
[work-product header]
Read before: mediation <date>, client deposition <date>.

### SD-01 · CL-000871 → SIMPSON-000634 · text thread w/ B. Ortiz, 2024-03-19
**What it says:** "honestly my knee was already messed up from the gym thing last year"
**Why it matters:** Pre-existing-condition ammunition; contradicts interrogatory answer no. 9
  as currently drafted — RECONCILE BEFORE SERVING the rog responses.
**Handling:** Produce (responsive to RFP 6; no privilege). CONFIDENTIAL designation.
  Deposition prep topic. Flag to offensive review: their IME report may open the door on X.
**Attorney read:** <initials> <date>
```

## 10. Defensibility memo (running, internal)

Sections: Sources & coverage (map + reconciliation + declines with reasons) · Preservation (hold sent/signed/reconfirmed dates) · Collection methods per source · Screen configuration (config hash, validation notes) · Search terms (versions, hit reports, samples) · Review protocol (who coded what, when; second-look completion) · Sampling results (size, method, hits, disposition) · Decision log (close calls, one paragraph each) · Productions (volumes, dates, ranges) · Incidents (snap-back events, corrections) — each entry dated. This is the 191.3(c)/26(g) "reasonable inquiry," written down as it happens.

## 11. Supplementation log

```markdown
| # | Trigger (what changed) | Logged | Affects | Action | Due / done |
|---|---|---|---|---|---|
| SUP-01 | New provider: Dr. Hibbert, started 2026-08-02 | 2026-08-05 | RFP-1 no. 4; 194.2(b)(10) | Collect records + bills; supplement + produce | 2026-08-25 |
| SUP-02 | Client returned to part-time work 2026-08-15 | 2026-08-18 | RFP-1 no. 11 (wage docs) | Paystubs from new employer; supplement | 2026-09-01 |
```

## 12. Session-close summary (every session, chat deliverable)

Funnel math + clocks + what moved + what's blocked + the re-emitted index files with the save-these-back instruction. Lead with any (−)-flavored news: a screen hit released, a snap-back event, a clock inside 14 days.
