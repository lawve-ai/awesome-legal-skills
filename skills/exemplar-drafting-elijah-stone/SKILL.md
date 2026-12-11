---
name: "exemplar-drafting"
description: "Drafts pleadings and motions from vetted exemplars: finds filings of the same type that actually succeeded, extracts their structure and authorities, tailors the draft to the assigned judge, builds a compliant shell, drafts from the matter's own facts, then audits every fact and citation. Use when asked to draft, outline or plan a complaint, petition, motion, response or brief. Never invents facts and never pays for documents. Does not draft discovery requests; use written-discovery for those."
license: "cc-by-4.0"
metadata:
  author: "Bearstone Law, PLLC"
  license: "cc-by-4.0"
  version: "2026-11-06"
---

# Exemplar-Driven Drafting Lane

Route drafting requests for pleadings and court filings through this
protocol. The premise: somebody has already written a winning version of
almost every filing — find it free, prove it won, harvest the craft, and
draft from OUR facts inside that proven frame.

Apply `firm-core` throughout (approval gates on every write, silent-zero
reporting, privilege/PHI lanes). This skill orchestrates; the jurisdiction
skills (`texas-civil-litigation`, `texas-federal-civil-litigation`) supply
substantive law and templates, `persuasive-legal-writing` supplies craft,
`cite-verify` gates citations. Every output is research/drafting support for
the signing attorney — label drafts **DRAFT — ATTORNEY WORK PRODUCT —
ATTORNEY REVIEW REQUIRED**. Never file, serve, or send anything.

## Requirements

- Network access.
- CourtListener and DocketBird connectors to find exemplars; a citator (CiteLaw) or the cite-verify skill to check authorities. Web search helps for state-court portals.

## Two iron rules

1. **No fiction, ever.** Facts come only from the matter's materials
   (Backdocket, client documents, discovery, intake). Anything the drafter
   does not have is a `[NEEDS FACT: …]` slot, never an invention. Exemplars
   contribute structure, issue-spotting, and authority leads — never their
   facts, parties, or dates. The fact-anchor-auditor enforces this
   mechanically before any draft is delivered.
2. **Spend nothing.** Exemplar work uses free sources only — CourtListener/
   RECAP, DocketBird reads (within the seat's daily allowance — never `DocketBird:track_case`), court
   websites, state portals, brief banks.
   No PACER purchases, ever; paywalled items are flagged with locator and
   estimated fee for the attorney to decide. (The `pacer-ecf` skill covers
   fees if the attorney chooses to retrieve.)

## Protocol

### 0 · Frame the assignment

Establish: document type · matter (and its facts sources) · court and
jurisdiction · claims or relief sought · assigned judge if known · deadline.
Ask one compact question if any of these is ambiguous. Pull matter context
from Backdocket (read-only) when a matter is named.

### 1 · Scope — ask every time

AskUserQuestion, one question, before running anything:

- **Exemplars only** — the vetted bench memo (phases 2–3).
- **Blueprint** — bench memo + extraction + authority map (phases 2–5); the
  human drafts from it.
- **Full first draft** — everything through the gated draft (phases 2–8).

Offer the optional lanes in the same question when they apply: target finder
(new suit or amending parties), judge tailoring (judge known).

### 2 · Scout (free sources only)

Fan out `exemplar-scout` agents in parallel — one message, multiple Agent
calls, split by venue tier: **home courts first** (matching Texas state
courts, NDTX/EDTX/SDTX/WDTX, Fifth Circuit), widening nationwide only when
home results are thin or the issue is federal-uniform. Give each scout the
frame from phase 0 plus its tier. Search guidance lives in
`references/exemplar-playbook.md`.

### 3 · Verify outcomes — the sliding scale

Send candidates to `exemplar-outcome-verifier` (batch; parallel when many).
A "good" exemplar is one that **won**. Apply the firm's sliding scale to the
returned tiers:

| Exemplar quality | Required outcome confidence |
|---|---|
| Exceptional (rare craft, dead-on point) | May pass **UNCONFIRMED — always flagged as such**, ranked below every confirmed winner |
| Solid / typical | **CONFIRMED-WIN or LIKELY-WIN** required; otherwise drop |
| Ubiquitous (dozens of equivalents exist) | **CONFIRMED-WIN** only — with this many candidates there is no reason to carry doubt |

Prefer confirmed over unconfirmed within reason — an unconfirmed exemplar
survives only when nothing confirmed matches its quality. LOST/ADVERSE
exemplars are dropped from the bench (keep the one-line why-it-lost as
issue-spotting intel). Present the ranked bench (format in the playbook) —
ranked by quality × outcome confidence × jurisdiction fit — with every
outcome labeled and every unconfirmed item visibly flagged. **Exemplars-only
scope delivers here.**

### 4 · Extract

Send each benched exemplar (top 3–5) to `exemplar-analyst`. Merge the
returned blueprints into one master blueprint: consensus architecture,
per-claim allegation/argument checklists, the union of issues anticipated
(each marked "verify against our facts"), craft notes, and transfer warnings.

### 5 · Map authorities

Send the harvested authority leads to `authority-mapper`: dedupe, verify,
treatment-check, sort controlling-here vs. persuasive vs. not-law-here, and
surface gap-fill research needs. Route open substantive questions the
blueprint exposed to the `legal-research` router — do not let borrowed
citations substitute for research on dispositive points. **Blueprint scope
delivers here** (bench memo + master blueprint + authority map + open
research list).

### 6 · Pre-draft intelligence (as scoped)

In parallel where selected: `target-finder` (new suits/amendments — liable
parties and the issues each drags in), `judge-tailoring-scout` (judge known),
and `shell-and-caption-builder` (always, for full drafts). Judge requirements
override local rules where stricter; both override house templates.

### 7 · Draft

Draft in the main session — not in a subagent — inside the shell, following
the master blueprint, applying the jurisdiction skill's templates and
element checklists and `persuasive-legal-writing` craft. Facts only from the
matter's sources, each mentally traceable; unknowns become `[NEEDS FACT]`
slots. Authorities only from the verified map and router research. Never
copy exemplar prose — the blueprint transfers structure and moves, the words
are written fresh for these facts.

### 8 · Gate, then deliver

Run all four gates; the first three can run in parallel as agents:

1. `fact-anchor-auditor` — blocked until CONTAMINATION/CONTRADICTED are
   cleared and every NEEDS FACT is resolved by a human or struck.
2. `rules-compliance-checker` — FAILs fixed or expressly accepted by the
   attorney.
3. `house-style-editor` — apply accepted edits.
4. `cite-verify` — mandatory, in-session, even though authority-mapper
   already verified: the draft's final citation set is what must pass.

Deliver the draft file (docx per the house style guide) with the gate
reports appended as a review packet. State plainly what remains open.
Saving to SharePoint/Backdocket or sending anywhere is a write: gated, one
approval per action.

## Gotchas: silent-zero and honesty rules
A scout or verifier reporting a failed source is reported to the user as a
failed source, never as "no exemplars exist". The bench memo always includes
"what I did not find". Never present an unconfirmed outcome as a win, an
inference as a reading, or a gap-fill authority as settled law.

## Team notes

Any seat may run phases 1–6. Phase 7–8 output goes to the signing attorney;
a paralegal-run session ends by handing the review packet to the attorney,
not by finalizing. PHI encountered in matter materials stays in the records
lane per `firm-core`.

## Subagent briefs

This skill hands parts of its workflow to specialist subagents. Their briefs are in `references/agents/`. In Claude Code, copy them into your project's agents folder to run them as subagents. Anywhere else, follow the relevant brief yourself at the stage that calls for it.

- `references/agents/exemplar-scout.md`
- `references/agents/exemplar-analyst.md`
- `references/agents/exemplar-outcome-verifier.md`
- `references/agents/authority-mapper.md`
- `references/agents/judge-tailoring-scout.md`
- `references/agents/target-finder.md`
- `references/agents/shell-and-caption-builder.md`
- `references/agents/rules-compliance-checker.md`
- `references/agents/fact-anchor-auditor.md`
- `references/agents/house-style-editor.md`

## Companion skills

This skill mentions other skills from the same author (Bearstone Law, published separately on Lawve). Each is optional: if one is not installed, skip the step that names it or use what you have.

- `legal-research`: Legal Research Orchestrator (Six Engines)
- `cite-verify`: Cite-Verify: Pre-Filing Citation Gate
- `texas-civil-litigation`: Texas Civil Procedure & Evidence (TRCP/TRE)
- `texas-federal-civil-litigation`: Texas Federal Court Practice (NDTX/EDTX)
- `pacer-ecf`: PACER & CM/ECF Reference

## Internal tools mentioned

`firm-core` is the author's internal tooling and not published. Skip any step that depends on it, or point it at your own equivalent.

## Other supporting files

- License, attribution and disclaimer: load only when asked about reuse: `references/notice.md`.
