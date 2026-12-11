---
name: "written-discovery"
description: "Drafts and answers written discovery in federal civil cases in the Northern and Eastern Districts of Texas: interrogatories, requests for production and requests for admission, with specific objections, Rule 34 withholding statements, client verifications, deficiency letters, and the local-rule conference before any motion. Use when serving, answering or challenging written discovery. Does not review documents for production; use defensive-document-review or offensive-document-review for that."
license: "cc-by-4.0"
metadata:
  author: "Bearstone Law, PLLC"
  license: "cc-by-4.0"
  version: "2026-11-06"
---

# Written Discovery (NDTX & EDTX Federal)

Drafting and responding to interrogatories, requests for production, and requests for admission in federal civil cases in the Northern and Eastern Districts of Texas.

**Companion skills.** Rule and local-rule text and citation conventions live in `texas-federal-civil-litigation`. The mandatory Bearstone house style is the `style-and-citation` skill (the style-and-citation skill's word styles file — Montserrat 13, a named Word style on every paragraph; served discovery uses the *correspondence* spacing profile, 1.5 lines with 12 pt after, because it is served, not filed) — read it before generating any deliverable, and run its the style-and-citation skill's style audit file on the result. Collecting, screening, and producing the client's own documents is `defensive-document-review`. Reviewing what the other side produces is `offensive-document-review`. State-court discovery is `texas-civil-litigation`. Verify every case citation through `cite-verify` before anything leaves the firm.

## Requirements

- Python 3.9 or later for `scripts/check_numbering.py` (standard library only).

## First move: which task is this?

| User's situation | Workflow | Read |
|---|---|---|
| Opposing party served discovery; client must respond | **Responding** (below) | `references/responding.md`, `references/objection-library.md`, `references/shells.md` |
| We are propounding discovery | **Drafting** (below) | `references/drafting.md` |
| Deadline question, missed deadline, deemed-admission triage, extension | — | `references/deadlines.md` |
| Their responses are deficient | Follow-up section of `references/drafting.md` (deficiency letter → CV-7(h) conference → chambers call → motion) | `references/drafting.md` |

## Workflow — RESPONDING to served discovery

### Step 1 — Calendar the deadline before anything else

Compute the due date the moment the sets arrive; do not wait for the drafting session. 30 days after service for all three devices (Rules 33(b)(2), 34(b)(2)(A), 36(a)(3)), computed under Rule 6(a); electronic service adds **nothing** (Rule 6(d) excludes Rule 5(b)(2)(E)). Weekend/holiday endings roll to the next business day. Full walkthroughs, the deemed-admission alarm, and extension mechanics (Rule 29(b) written stipulation): `references/deadlines.md`.

**RFAs are the emergency.** Under Rule 36(a)(3) every unanswered request is *automatically admitted* on day 31 — no motion, no order — and a deemed admission is "conclusively established" unless the court permits withdrawal under Rule 36(b). A set containing "admit you committed fraud" answered one day late is a case-ending event. If the deadline is at risk, secure a written Rule 29 stipulation NOW.

### Step 2 — Inventory the sets

Count everything and record it: number of interrogatories **including discrete subparts** (a mirror interrogatory demanding the basis for every non-admitted RFA counts roughly one subpart per RFA — *Safeco* rule, see `references/responding.md`), number of RFAs, number of RFPs. Note the propounder's definitions (misdefined parties and copy-paste errors from other cases are common and objectionable), any instructions that exceed the rules, and every named document, date, and Bates cite — each is a fact the drafter thinks matters.

### Step 3 — Ground the answers in the record

Before drafting, assemble: the live pleadings (requests quoting complaint paragraphs must be checked against the actual text), the client's prior sworn statements (proofs of loss, recorded statements, affidavits, prior discovery responses — consistency is everything), the document production to date, and the disclosure positions already taken (e.g., garden-variety mental anguish, no CV-34 authorization). Every answer is a future exhibit; every inconsistency is a future cross-examination.

### Step 4 — Objection discipline

Objections must be stated **with specificity** (Rules 33(b)(4), 34(b)(2)(B)); grounds not timely stated are waived. An RFP objection must state **whether responsive materials are being withheld** on its basis (Rule 34(b)(2)(C)). General objections, boilerplate, "to the extent" objections, and "subject to and without waiving" responses that hide what was withheld are all condemned in this circuit's district courts (*Heller v. City of Dallas*, 303 F.R.D. 466 (N.D. Tex. 2014)). Every response is a Rule 26(g) certification signed by counsel. Model language for every recurring objection, and the anti-pattern list: `references/objection-library.md`.

### Step 5 — Draft device-by-device

Per-device law and tactics — interrogatory answering (33(d) business-records option, contention timing, subpart math), RFP responses (production statements, ESI form, privilege logs, possession/custody/control including agents), and RFA answering (the Rule 36(a)(4) fair-response ladder: admit / specific denial / qualified answer / reasonable-inquiry inability; handling fraud-themed and legal-conclusion requests): `references/responding.md`. Document skeletons in house style: `references/shells.md`.

Flag every answer that needs client input as **[CONFIRM WITH CLIENT: …]** and compile those flags into a client-conference checklist delivered with the draft.

### Step 6 — Verification, signature, service

Interrogatory answers are signed **under oath by the client** (Rule 33(b)(3), (b)(5)); use the 28 U.S.C. § 1746 declaration in `references/shells.md`. Counsel signs all objections, RFA answers, and RFP responses. Serve by the ECF-noticed email addresses per Rule 5(b)(2)(E) and the parties' 26(f) agreement; discovery itself is served, not filed (EDTX Loc. R. CV-26 practice; file only certificates where required). Run `scripts/check_numbering.py` on the final draft to catch numbering gaps before service.

### Step 7 — Supplement

Rule 26(e) requires timely supplementation of interrogatory answers and RFP responses when materially incomplete or incorrect. Calendar a supplementation review at expert-disclosure time and again before the discovery cutoff.

## Workflow — DRAFTING discovery requests

1. **Build from the jury charge backward.** List each element you must prove and each affirmative defense to defuse; every request should be traceable to one. Mine the "negative space" of the opponent's production — what an honest file would contain but theirs doesn't.
2. **Budget the limits.** 25 interrogatories including discrete subparts per party (Rule 33(a)(1)) unless the scheduling order says otherwise; no federal numeric cap on RFPs or RFAs, but check the scheduling order and any 26(f)-report agreements. Spend interrogatories on identification and contention targets that documents can't answer.
3. **Definitions hygiene.** Define "You," "Document" (cross-referencing Rules 26(b)/34(a)), "Communication," and case-specific terms; verify defined entities are the actual parties. Overreaching instructions draw objections that swallow the set.
4. **Timing.** No discovery before the Rule 26(f) conference (Rule 26(d)(1)) except early Rule 34 requests delivered under Rule 26(d)(2) (deemed served at the conference). Contention interrogatories may be deferred under Rule 33(a)(2); serve them once the record supports meaningful answers, and early enough that answers are due before the dispositive-motion deadline.
5. **Follow-up.** Deficiency letter → EDTX Local Rule CV-7(h) personal conference (letters alone do not satisfy it) → where the presiding judge's Order Governing Proceedings requires it, call chambers for a telephone conference before ANY motion to compel or protective order (Order Governing Proceedings) → discovery hotline (903) 590-1198 under Local Rule CV-26(e) for on-the-spot rulings → Rule 37(a) motion with certificate of conference. RFA follow-through: Rule 37(c)(2) fee-shifting for unjustified failures to admit, proved at trial.

Full drafting guide with request patterns: `references/drafting.md`.

## Bundled references

| File | Read when |
|---|---|
| `references/responding.md` | Any response project — per-device law, answer forms, tactics |
| `references/objection-library.md` | Writing any objection — model language + anti-patterns |
| `references/shells.md` | Formatting the response documents, verification, certificates, extension stipulation |
| `references/deadlines.md` | Computing any deadline; missed-deadline triage; Rule 29 stipulations |
| `references/drafting.md` | Propounding requests; deficiency/meet-and-confer/motion follow-up |
| `scripts/check_numbering.py` | Before serving — validates response numbering continuity against expected counts |

## Gotchas: non-negotiables
- Never let an RFA deadline pass silently. Deemed admission is automatic and conclusive (Rule 36(a)(3), (b); *Carney v. IRS*, 258 F.3d 415 (5th Cir. 2001)).
- Never serve a general objection, a bare "to the extent" objection, or an objection-plus-answer that conceals whether anything was withheld (*Heller*; Rule 34(b)(2)(C)).
- Never serve interrogatory answers without the client's signed verification, and never let counsel "verify" facts for the client.
- Every legal citation in any deliverable passes through `cite-verify` first.
- Every deliverable follows the Bearstone house style in `style-and-citation` (the style-and-citation skill's word styles file; the federal pointer page is the texas-federal-civil-litigation skill's bearstone style guide file); court rules override style.

## Companion skills

This skill mentions other skills from the same author (Bearstone Law, published separately on Lawve). Each is optional: if one is not installed, skip the step that names it or use what you have.

- `cite-verify`: Cite-Verify: Pre-Filing Citation Gate
- `style-and-citation`: Litigation House Style & Word Styles System
- `texas-civil-litigation`: Texas Civil Procedure & Evidence (TRCP/TRE)
- `texas-federal-civil-litigation`: Texas Federal Court Practice (NDTX/EDTX)
- `offensive-document-review`: Offensive Document Review: Find the Hot Docs
- `defensive-document-review`: Defensive Document Review & Production

## Other supporting files

- License, attribution and disclaimer: load only when asked about reuse: `references/notice.md`.

## Old patterns and dated facts

Figures and states of the world below were true when this skill was written. Re-check them before relying on them.

- Step 4 — Objection discipline (the 2015-amendment rules)
