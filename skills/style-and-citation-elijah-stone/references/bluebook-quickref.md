# Citation quick reference — Bluebook + Texas Greenbook

## Contents

- [Case citations](#case-citations)
- [Short forms](#short-forms)
- [Signals](#signals)
- [Parentheticals](#parentheticals)
- [Quotations](#quotations)
- [Statutes and codes](#statutes-and-codes)
- [Rules](#rules)
- [Record and appendix citations](#record-and-appendix-citations)
- [Recurring errors](#recurring-errors)


Bluebook governs generally; the **Texas Greenbook** governs Texas-specific forms where they diverge.
Confirm the current Bluebook edition before relying on any rule number — edition numbers change and
this file deliberately does not pin one.

**Every citation in a filed document must be verified through midpage first** (`Midpage:analyzeLaw` for
statutes and rules, `Midpage:analyzeCaseDocument` for cases and their verbatim quotations).

## Case citations

**Anatomy:** *Case Name*, Volume Reporter First-Page, Pincite (Court Year, Subsequent History).

Texas Supreme Court
> *Tex. Mut. Ins. Co. v. Ruttiger*, 381 S.W.3d 430, 451 (Tex. 2012).

Texas court of appeals — **city and pet. history are mandatory**
> *Doe v. Roe*, 123 S.W.3d 456, 460 (Tex. App.—Dallas 2015, pet. denied).

Note the em dash in `Tex. App.—Dallas`, not a hyphen. Omitting the deciding city or the
subsequent-history parenthetical is the most common local error and immediately marks a brief as
non-Texan.

**Subsequent-history notations (civil):** `pet. denied` · `pet. ref'd` · `no pet.` ·
`pet. dism'd w.o.j.` · `pet. granted`. For civil cases decided **before September 1, 1997**, the
writ-era notations apply instead: `writ ref'd` · `writ ref'd n.r.e.` · `writ denied` · `no writ`.
Using a pet. form on a writ-era case (or the reverse) is a dating error a Texas judge will notice.

Federal
> *Hamilton v. Dallas County*, 79 F.4th 494, 502 (5th Cir. 2023) (en banc).
> *Bell Atl. Corp. v. Twombly*, 550 U.S. 544, 570 (2007).
> *Smith v. Acme Ins. Co.*, 123 F. Supp. 3d 456, 462 (N.D. Tex. 2024).

## Short forms

- **`Id.`** — immediately preceding authority only, nothing intervening. `Id. at 462.`
- **Short case cite** — after a full cite: *Ruttiger*, 381 S.W.3d at 451. Use the distinctive party
  name; never a party name shared with another cited case in the same document.
- **`supra`** — not used for cases, statutes, or rules. Reserve it for secondary authority.
- **`hereinafter`** — only where a source name is unwieldy and recurs.

Do not let a short form carry across a heading into a new section where the antecedent is unclear.

## Signals

In order of strength: *[no signal]* · `e.g.,` · `accord` · `see` · `see also` · `cf.` ·
`compare … with …` · `but see` · `but cf.` · `see generally`.

- **No signal** — the authority directly states the proposition. Preferred; use it whenever true.
- **`See`** — the proposition follows from the authority by a short inferential step.
- **`Cf.`** — analogous support. Requires a parenthetical explaining the analogy; without one it
  reads as padding.
- **`But see`** — contrary authority. Under the Protagonist Rule this appears only for authority
  opposing counsel raised or that candor requires disclosing.

Order within a signal: constitutions, statutes, rules, cases (by court hierarchy, then reverse
chronological), then secondary. Separate authorities with semicolons.

**Fewer, better cites.** One on-point case with an outcome parenthetical beats a five-case string.
String cites invite the reader to check them.

## Parentheticals

Required whenever the relevance is not obvious from the proposition — which is most of the time.
Per the Protagonist Rule, **parentheticals state the outcome**, not just the reasoning. Begin with a
present participle:

> *(reversing summary judgment for the insurer where the adjuster never inspected the property)*

Not *(discussing adjuster duties)* — that conceals who won.

## Quotations

- **Under 50 words:** run into the text in quotation marks.
- **50 words or more:** `Block Quote` style — indented, single-spaced, **no quotation marks**.
- **Alterations:** brackets. `[T]he insurer must …`
- **Omissions:** ellipsis with spaces. Never omit anything that changes meaning.
- **Emphasis:** `(emphasis added)`. If the original had it, `(emphasis in original)`.
- **`(cleaned up)`** — acceptable in this firm's filings for removing internal quotation marks,
  brackets, and citations from a quotation whose substance is unchanged. Do not use it to mask an
  alteration of meaning.
- **Every quotation is pulled verbatim from midpage `Midpage:analyzeCaseDocument`'s returned `quote` (or Descrybe `Descrybe:verify_quote`).** Never quote from memory, from
  a search snippet, or from another brief. This is the single highest-risk error in AI-assisted
  drafting and it is professionally fatal.

## Statutes and codes

Texas — name the code; be consistent about the publisher parenthetical across the document:
> Tex. Civ. Prac. & Rem. Code § 16.003(a).
> Tex. Ins. Code § 541.060(a)(2).
> Tex. Lab. Code § 21.202.

Federal:
> 28 U.S.C. § 1447(c). · 42 U.S.C. § 1983.

Cite the **section actually relied on**, down to the subsection. A bare chapter cite where a
subsection controls is an invitation to be corrected.

## Rules

> *Tex. R. Civ. P.* 166a(c) · *Tex. R. Evid.* 803(6) · *Tex. R. App. P.* 33.1
> *Fed. R. Civ. P.* 12(b)(6) · *Fed. R. Evid.* 702
> *N.D. Tex. Loc. Civ. R.* 7.2(c) · *E.D. Tex. Loc. Civ. R.* CV-7(a)

Informal "TRCP 166a" is fine in internal notes and correspondence; filings use the full italicized
form. Pull rule *text* from `texas-civil-litigation` / `texas-federal-civil-litigation`, never memory.

## Record and appendix citations

Be consistent within a document and follow any local convention:

- Texas state: (CR 45); (RR 3:112); (Supp. CR 12).
- Federal: (ECF No. 23 at 4); (App. 118); (Dkt. 14-2 at 7).
- Deposition: (Jones Dep. 45:3–12).
- Exhibits: (Ex. C at 2).

Pincite to the page **and** line where the medium supports it. Every record citation must point to a
page that actually contains the asserted fact — a wrong record cite costs more credibility than a
wrong case cite because it is trivially checkable.

## Recurring errors

| Error | Correction |
|---|---|
| Missing city / pet. history in a Texas court-of-appeals cite | Always include both |
| Hyphen instead of em dash in `Tex. App.—Dallas` | Em dash |
| `Id.` after an intervening citation | Use a short cite |
| Pincite to the first page of the opinion | Pincite the page the proposition is on |
| Parenthetical describing reasoning only | State the outcome |
| Quotation from memory or a snippet | `Midpage:analyzeCaseDocument` (the returned `quote`) |
| Writ-era notation on a post-1997 case | Use pet. forms |
| String cite of five cases for an uncontested point | One good case |
| Case cited without checking the citator | Run treatment before filing |
