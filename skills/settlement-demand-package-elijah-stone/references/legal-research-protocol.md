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
   **This skill bundles none**, so this level is always empty here; it exists so the hierarchy reads
   the same across the firm's legal skills.
2. **midpage** — everything else that is law.
3. The court's or agency's own site — forms, standing orders, fee schedules, non-law policy.
4. Web search — landscape and commentary only; never for what the law says.

Model memory is not a source. Do not state what a statute, regulation, or case says without a tool
result obtained in this session.

## 1. Bundled text vs. midpage — the judgment call

**Use BUNDLED text; do NOT call midpage** for court-promulgated procedural and evidentiary rules
(TRCP, TRE, FRCP, FRE, NDTX/EDTX Local Civil Rules), pattern jury instructions, and official AO/JS
forms. These are not codified statutes or agency regulations. midpage's law corpus is statutes /
regulations / constitutions / guidance / executive orders / notices — a `Midpage:searchLaws` query for
"Tex. R. Civ. P. 202" or "Tex. R. Evid. 902" returns codified lookalikes, not the rule. The sibling
skills `texas-civil-litigation` and `texas-federal-civil-litigation` carry the official current
text, line-indexed, free, and instant.

This distinction bites in this skill specifically. A demand package routinely touches:

- **Rules — from the sibling bundles, never midpage:** Tex. R. Evid. 902(10) business-records
  affidavits, Tex. R. Civ. P. 202 pre-suit depositions, Tex. R. Civ. P. 192.3(f) discovery of
  insurance agreements, Tex. R. Civ. P. 11 agreements, Tex. Disciplinary R. Prof'l Conduct 1.06 /
  1.08(f) (published by the Supreme Court of Texas in the Government Code appendix as rules — treat
  them as rule text and confirm from the State Bar's published version, not from memory).
- **Statutes — midpage, always:** Tex. Ins. Code chs. 541, 542, 542A; Tex. Civ. Prac. & Rem. Code
  §§ 18.001–18.002, 33.011–33.017, 41.0105, 71.002–71.021; Tex. Fin. Code ch. 304; Tex. Bus. & Com.
  Code § 17.505; Tex. Prop. Code ch. 55; Tex. Lab. Code § 417.

**Currency.** `Midpage:searchLaws`/`Midpage:analyzeLaw` return the law **in force today** by default. For "what
governed on the date of loss / date of the wreck / date of filing," pass `currentOnly: false`
(searchLaws) or `includeHistorical: true` (analyzeLaw), and state which version you used and why.
Section 18.001 in particular was substantially rewritten effective September 1, 2019; a file with an
older answer date can be governed by the prior version.

## 2. Statutes and regulations — exact sequence

1. **`Midpage:searchLaws`** — BM25 keyword, **not semantic**. Query terms of art and statutory language, not
   questions. Always set `states: ["Texas"]`; add `collections: ["tx-codes"]`; add `pathPrefix` to
   walk a subtree (e.g., `tx_codes.in.t5.stC.c542A` for all of Chapter 542A). Run it whenever you
   have (a) a subsection pinpoint, (b) a popular name or source-law alias — "the Prompt Pay Act,"
   "HB 1774," "the DTPA," "the paid-or-incurred statute," "the 18.001 affidavit" — or (c) only a
   topic. Never guess a codified citation from memory; never silently truncate a pinpoint.
2. **`Midpage:analyzeLaw`** — **REQUIRED before citing or quoting any statute.** Pass exactly one of `id`
   (preferred; take it from the searchLaws result), `citation`, `path`, `registerCitation`. Put the
   pinpoint in `question` ("What must a § 542A.003(b) notice contain?") so the returned passages
   focus there. `citation` resolves a *document*, not an arbitrary pinpoint — if the reference
   appends a subsection, route through `Midpage:searchLaws` first. Note that `&` in a `citation` string must
   be a literal ampersand; an HTML-escaped `&amp;` will fail to match.
3. **Never invent subsection path segments.** If the corpus has no subsection-level document, cite
   the section and quote the subsection out of the returned passage.

## 3. Case law — exact sequence

1. **`search`** — semantic. Feed it propositions and natural-language issues, not keyword strings.
   Batch up to **4 queries in one call** (e.g., the rule, the counter-rule, the Texas Supreme Court
   framing, the Fifth Circuit framing). Filter with `states: ["Texas"]` and
   `jurisdiction: "state"` for Texas doctrine. Omit `publishStatus` unless the user asks for it,
   and never when hunting a specific case.
2. **Read `treatment` before spending anything else.** Negative → do not cite without reading why and
   disclosing it. Caution → read before relying. Treatment is **case-level, not
   proposition-level**: a positively-treated case can have your exact pinpoint abrogated. Nearly
   every foundational Texas insurance case in this area carries Caution — that reflects decades of
   distinguishing, not that the case is bad. Read the reason.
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
   so; never present it as a holding. **This trap is live here:** an `Midpage:analyzeCaseDocument` pass on
   *Garcia* returns a Hightower dissent proposition alongside the majority's; the corpus also carries
   several documents for the same appellate case under different ids. Check `opinionSection` on every
   proposition before it becomes a cite.

## 4. Citation output — two surfaces, two forms

**Surface A — chat answers, research memos, client emails, internal notes.** Every statute or
subsection relied on is a **Markdown link** to its `deeplinkUrl`; use the document-level `url` only
for a general reference. Cases link to the `Midpage:analyzeCaseDocument` `url`.

**Surface B — anything served or filed. A demand letter and a § 542A pre-suit notice are Surface B.**
They are served, they are admissible (Tex. Ins. Code § 542A.003(g)), and they get read by opposing
counsel and eventually by a judge. Bluebook/Greenbook form only — no Markdown, no URLs. Deliver an
**Authority Verification Table** alongside the draft:

| Authority as cited in the draft | Verified proposition / quote | Treatment | midpage link |
|---|---|---|---|

One row per authority. The served document stays clean; the table is the click-through cite-check.

Never let a link stand in for a pin cite, and never let a pin cite come from anywhere but a tool
result.

## 5. Verification gates — non-negotiable

Before any legal proposition leaves this session:

- Statute cited → `Midpage:analyzeLaw` ran **this session, on this provision**.
- Case cited → `Midpage:analyzeCaseDocument` ran **this session, on this case**, and `treatment` was read.
- Quote used → it came verbatim from `Midpage:analyzeLaw` passages or `Midpage:analyzeCaseDocument` `supportedPropositions[].quote`. **`search` `highlights` are match previews, not quotable text.**
- The sentence is no broader than `scope` allows. If a rewrite outruns the source, narrow the
  sentence — never stretch the source.
- Anything unverified is labeled unverified or cut. Never paper a gap with a plausible-looking cite.

A demand letter is not a brief, and the temptation to cite loosely because "it is only a letter" is
exactly backwards: the letter is the document opposing counsel will quote back when moving to
dismiss the *Stowers* claim or to strike the fee request.

## 6. Tool boundaries

- **midpage = law.** CourtListener / DocketBird / PACER = *what happened in a case* (dockets,
  filings, judges, opposing counsel — including how a given carrier's counsel has litigated demand
  sufficiency before). Once a filing is in hand, `Midpage:analyzeCaseDocket` reads the docket and `Midpage:analyzeCaseDocument` reads the filing (stored copies only —
  a live PACER pull costs money and needs approval).
- **Web search = landscape only.** Never a source for what the law says.
- **midpage does not have:** Texas Pattern Jury Charges (copyrighted), ISO and Texas policy forms,
  TDI bulletins, individual judges' standing orders, agency forms, the Texas Disciplinary Rules as a
  searchable rulebook, hospital chargemasters, or lien-holder policy manuals. Say what is missing and
  where to get it. Policy language comes from the certified policy in the file — never from memory of
  "the standard auto policy."

## 7. Cost discipline

`Midpage:analyzeLaw`, `Midpage:analyzeCaseDocument` and `Midpage:analyzeCaseDocket` are AI calls; `Midpage:searchLaws` and
`search` are cheap. Verify
once at the provision or holding level, record the verified proposition plus deeplink in
`authorities.md`, and reuse it across files — the *Stowers* elements do not change between demands.
Re-verify when the authority is about to be quoted in something served, when treatment could have
moved, or when the recorded verification is more than roughly six months old.
