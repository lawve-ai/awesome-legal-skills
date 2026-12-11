# Legal Research Protocol (midpage-first)

## Contents

- [0. Source hierarchy](#0-source-hierarchy)
- [1. Bundled text vs. midpage — the judgment call](#1-bundled-text-vs-midpage--the-judgment-call)
- [2. Statutes and regulations — exact sequence](#2-statutes-and-regulations--exact-sequence)
- [3. Case law — exact sequence](#3-case-law--exact-sequence)
- [4. Citation output — two surfaces, two forms](#4-citation-output--two-surfaces-two-forms)
- [5. Verification gates — non-negotiable](#5-verification-gates--non-negotiable)
- [6. Tool boundaries](#6-tool-boundaries)
- [7. Cost discipline](#7-cost-discipline)


> Tool names updated 2026-09-23 to Midpage's MCP **v4**: `analyzeOpinion` and `findInOpinion`
> → `Midpage:analyzeCaseDocument`; `analyzeDocketReport` → `Midpage:analyzeCaseDocket`; `analyzeDocketFiling` →
> `Midpage:analyzeCaseDocument`. Engine detail lives in the `midpage` skill; routing between the firm's six
> engines (and what each costs) lives in `legal-research`. This protocol keeps the substantive
> rules for this practice area.

## 0. Source hierarchy

1. Bundled rule/statute text in this skill — if the question is about a rulebook this skill bundles.
2. **midpage** — everything else that is law.
3. The court's or agency's own site — forms, standing orders, fee schedules, non-law policy.
4. Web search — landscape and commentary only; never for what the law says.

Model memory is not a source. Do not state what a statute, regulation, or case says without a tool
result obtained in this session.

## 1. Bundled text vs. midpage — the judgment call

**Use BUNDLED text; do NOT call midpage** for court-promulgated procedural and evidentiary rules
(TRCP, TRE, FRCP, FRE, NDTX/EDTX Local Civil Rules), pattern jury instructions (5th Cir. PJI), and
official AO/JS forms. These are not codified statutes or agency regulations. midpage's law corpus is
statutes / regulations / constitutions / guidance / executive orders / notices — a `Midpage:searchLaws` query
for "Tex. R. Civ. P. 166a" or "Fed. R. Evid. 803" returns codified lookalikes, not the rule. The
bundles are the official current text, line-indexed, free, and instant.

**Use MIDPAGE; do NOT answer from a bundle or memory** for anything codified — U.S.C., C.F.R.,
Tex. Lab. Code, Tex. Ins. Code, Tex. Civ. Prac. & Rem. Code, Tex. Bus. & Com. Code, Tex. Admin. Code
(28 TAC), other states' codes and regs — and for **all case law, always**. No skill here bundles case
law.

**Use BOTH — bundle first, midpage to confirm** where a bundle contains codified material. Read the
bundle for speed, structure, and cross-references. Then run `Midpage:analyzeLaw` before that language leaves
the session if any of these is true:

- it will be quoted in something filed, served, or sent to a client or adjuster;
- the bundle's stamped effective date is later than, or unclear relative to, the operative event
  (date of injury, date of loss, date of filing);
- the Legislature or the agency has acted in the subject area since the stamped date.

**Currency.** `Midpage:searchLaws`/`Midpage:analyzeLaw` return the law **in force today** by default. For "what
governed on the date of loss / date of filing," pass `currentOnly: false` (searchLaws) or
`includeHistorical: true` (analyzeLaw), and state in the answer which version you used and why.
Bundled files are frozen at their stamped effective date — always name that date when you rely on one.

## 2. Statutes and regulations — exact sequence

1. **`Midpage:searchLaws`** — BM25 keyword, **not semantic**. Query terms of art and statutory language, not
   questions. Always set `states` (`"Texas"` or `"Federal"`); add `collections` when the code is known
   (e.g., `"Texas Administrative Code"`, `"uscode"`, `"cfr"`); add `pathPrefix` to walk a subtree.
   Run it whenever you have (a) a subsection pinpoint, (b) a popular name or source-law alias — "the
   Prompt Pay Act," "HB 1774," "the DTPA," "Chapter 542A" — or (c) only a topic. Never guess a
   codified citation from memory; never silently truncate a pinpoint.
2. **`Midpage:analyzeLaw`** — **REQUIRED before citing or quoting any statute or regulation.** Pass exactly
   one of `id` (preferred; take it from the searchLaws result), `citation`, `path`,
   `registerCitation`. Put the pinpoint in `question` ("What does § 542.060(c) require, and when does
   interest begin to accrue?") so the returned passages focus there. `citation` resolves a *document*,
   not an arbitrary pinpoint — if the reference appends a subsection, route through `Midpage:searchLaws` first.
3. **Never invent subsection path segments.** If the corpus has no subsection-level document, cite the
   section and quote the subsection out of the returned passage.

Skip step 1 only for a clean, section-level canonical citation with no pinpoint (e.g., "42 U.S.C.
§ 1983"); then `Midpage:analyzeLaw` by `citation` directly.

## 3. Case law — exact sequence

1. **`search`** — semantic. Feed it propositions and natural-language issues, not keyword strings.
   Batch up to **4 queries in one call** (e.g., the rule, the counter-rule, the Texas Supreme Court
   framing, the Fifth Circuit framing). Filter with `states` / `circuits` / `courts` / `startDate` /
   `endDate`. Omit `publishStatus` unless the user asks for it, and never when hunting a specific case.
2. **Read `treatment` before spending anything else.** Negative → do not cite without reading why and
   disclosing it. Caution → read before relying. Treatment is **case-level, not proposition-level**: a
   positively-treated case can have your exact pinpoint abrogated.
3. **Triage from the `search` hits** — read each hit's `treatment`, court, date and snippet to
   choose which 2–4 results earn an `Midpage:analyzeCaseDocument` read. Snippets are match previews,
   never quotable text, and there is no separate cheap find-in-opinion tool in Midpage's v4
   server — `Midpage:analyzeCaseDocument` is the read.
4. **`Midpage:analyzeCaseDocument`** — **REQUIRED before citing any case.** Identify by exactly one of `documentId` (preferred — take it from the `search` hit),
   `citation` (a reporter citation, never a Westlaw or LEXIS cite), or `entry {caseId, entryNumber}`
   for a filing. Fetching a filing Midpage does not already hold spends PACER — do not.
5. **Cite from the tool's output, not your own framing.** Use `supportedPropositions[]` — each `proposition` (with its stated qualifications) for what
   the case holds, its `quote` for verbatim language, and its `deeplinkUrl` for the pin — and read
   `doesNotAddress` for what the case does *not* decide; never cite the case for anything listed
   there. `sourceWarnings` flags source-status doubt — verify before asserting a ruling. If `opinionSection` shows a concurrence or dissent, say
   so in the citation; never present it as a holding. **This trap is live in this practice area:** the
   first `Midpage:analyzeCaseDocument` pass on *Menchaca* can return only Justice Green's dissent, because the
   corpus carries several documents for the same date and docket. Check `opinionSection` on every
   proposition and, if it is a separate opinion, re-run against the majority document.

## 4. Citation output — two surfaces, two forms

**Surface A — chat answers, research memos, client emails, internal notes.** Every statute,
regulation, or subsection relied on is a **Markdown link**. Link a passage-specific proposition or
quote to its `deeplinkUrl`; use the document-level `url` only for a general reference. If several
subsections are discussed, link each one. Cases link to the `Midpage:analyzeCaseDocument` `url`.

**Surface B — anything filed or served (petitions, complaints, motions, briefs, § 542A pre-suit
notices, demand letters, .docx deliverables).** Bluebook/Greenbook form only — no Markdown, no URLs.
Instead, append an **Authority Verification Table** after the draft (or deliver it as a separate note):

| Authority as cited in the draft | Verified proposition / quote | Treatment | midpage link |
|---|---|---|---|

One row per authority. The filed document stays clean; the table is the click-through cite-check.

Never let a link stand in for a pin cite, and never let a pin cite come from anywhere but a tool
result.

## 5. Verification gates — non-negotiable

Before any legal proposition leaves this session:

- Statute or regulation cited → `Midpage:analyzeLaw` ran **this session, on this provision**.
- Case cited → `Midpage:analyzeCaseDocument` ran **this session, on this case**, and `treatment` was read.
- Quote used → it came verbatim from `Midpage:analyzeLaw` passages or `Midpage:analyzeCaseDocument` `supportedPropositions[].quote`, or bundled rule text. **`search` `highlights` are match previews, not
  quotable text.**
- The sentence is no broader than `scope` allows. If a rewrite outruns the source, narrow the
  sentence — never stretch the source.
- Anything unverified is labeled unverified or cut. Never paper a gap with a plausible-looking cite.

For federal filings this is the working mechanism for NDTX LR 7.2(f) and EDTX CV-11(g) / AT-3(m): the
lawyer owns AI-assisted citations, and hallucinated ones are sanctionable.

## 6. Tool boundaries

- **midpage = law.** CourtListener / DocketBird / PACER = *what happened in a case* (dockets, filings,
  judges, opposing counsel). Once a filing is in hand, `Midpage:analyzeCaseDocket` reads the docket and `Midpage:analyzeCaseDocument` reads the filing (stored copies only —
  a live PACER pull costs money and needs approval).
- **Web search = landscape only** — trackers, firm alerts, bill counts, agency press releases. Never a
  source for what the law says.
- **midpage does not have:** Texas Pattern Jury Charges (copyrighted), ISO and Texas policy forms
  themselves, TDI bulletins and commissioner's orders, individual judges' standing orders, agency
  forms, non-US law, and possibly municipal codes. Say what is missing and where to get it. Do not
  substitute a near-miss. Policy language comes from the certified policy in the file — never from
  memory of "the standard HO-3."

## 7. Cost discipline

`Midpage:analyzeLaw`, `Midpage:analyzeCaseDocument` and `Midpage:analyzeCaseDocket` are AI calls; `Midpage:searchLaws` and
`search` are cheap. Verify
once at the provision or holding level, record the verified proposition plus deeplink in
`authorities.md`, and reuse it across files. Re-verify when the authority is about to be quoted in a
filing, when treatment could have moved, or when the recorded verification is more than roughly six
months old.
