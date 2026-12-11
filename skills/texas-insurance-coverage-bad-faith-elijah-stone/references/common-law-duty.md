# The common-law duty of good faith and fair dealing, and its limits

## Contents

- [1. Origin and the current standard](#1-origin-and-the-current-standard)
- [2. The investigation cases — the plaintiff's best material](#2-the-investigation-cases--the-plaintiffs-best-material)
- [3. The Stoker limit](#3-the-stoker-limit)
- [4. Where the common-law claim adds value over Chapter 541](#4-where-the-common-law-claim-adds-value-over-chapter-541)
- [5. Ruttiger — the workers' compensation carve-out](#5-ruttiger--the-workers-compensation-carve-out)
- [6. Elements to plead](#6-elements-to-plead)
- [7. What to avoid](#7-what-to-avoid)


Verified cases, with midpage links, are in `authorities.md`.

The tort still exists in Texas first-party insurance. It matters less than it did before the Insurance
Code claims matured, but it carries exemplary damages, it survives some statutory defenses, and its
"reasonably clear" standard is the one the statutory claim borrows.

---

## 1. Origin and the current standard

The duty arises from the special relationship created by the insurance contract — the parties'
unequal bargaining power and the nature of insurance contracts, which would otherwise let carriers
take advantage of insureds' misfortunes in bargaining over claims. *Arnold v. National County Mutual
Fire Insurance Co.*, 725 S.W.2d 165 (Tex. 1987), recognized it. (*Arnold* is quoted inside opinions
verified for this skill but was **not independently verified** — run `Midpage:analyzeCaseDocument` before citing
it.)

The operative standard comes from *Universe Life Insurance Co. v. Giles*, 950 S.W.2d 48 (Tex. 1997):

- **An insurer violates the duty by denying or delaying payment of a claim if the insurer knew or
  should have known that it was reasonably clear that the claim was covered.** This replaced the older
  "no reasonable basis" formulation and **unified the common-law and statutory standards**.
- Whether the insurer denied or delayed after liability became reasonably clear is a **question for
  the fact-finder**.
- **An insurer will not escape liability merely by failing to investigate a claim so that it can
  contend liability was never reasonably clear**; an insurer may also breach the duty by **failing to
  reasonably investigate**.
- Exemplary damages require the *Moriel* standard: actual awareness that the conduct involved an
  extreme risk — a high probability of serious harm such as death, grievous physical injury, or
  financial ruin — and conscious indifference to the insured's rights, safety, or welfare.

## 2. The investigation cases — the plaintiff's best material

*State Farm Fire & Casualty Co. v. Simmons*, 963 S.W.2d 42 (Tex. 1998), is the case to build a
claim-handling cross-examination around:

- **"[A]n insurer cannot insulate itself from bad faith liability by investigating a claim in a manner
  calculated to construct a pretextual basis for denial."**
- **"[I]t is the insurer that has the duty to reasonably investigate a claim, not the insured."** The
  Court rejected the carrier's argument that the insureds' bad-faith claim failed because they had not
  identified a particular investigative step that would have made liability reasonably clear, or proved
  that someone else burned their home.
- The obligation to investigate is **not unlimited**; its scope varies with the claim's nature and
  value and the complexity of the factual issues.
- Evidence establishing only a **bona fide coverage dispute** is not bad faith.
- Exemplary damages require evidence the insurer was actually aware its action would probably result
  in extraordinary harm — death, grievous physical injury, or financial ruin.

**Turn *Simmons* into discovery.** A pretextual-investigation theory is proved with documents, not
adjectives: the assignment instructions to the engineer, prior engagements and revenue from this
carrier, draft versions of the report and any peer-review or "quality assurance" edits, the internal
estimate before and after the engineer's report, the claims-manual sections the adjuster skipped, and
the supervisor's file entries. See `../references/templates/claim-file-discovery-checklist.md`.

## 3. The Stoker limit

*Republic Insurance Co. v. Stoker*, 903 S.W.2d 338 (Tex. 1995):

- **"As a general rule there can be no claim for bad faith when an insurer has promptly denied a claim
  that is in fact not covered."** *JAW The Pointe* restates this and applied it to defeat the statutory
  claim once the ACC clause defeated coverage.
- The Court **did not exclude** "the possibility that in denying the claim, the insurer may commit some
  act, so extreme, that would cause injury independent of the policy claim." This is the ancestor of
  the *Menchaca* independent-injury rule.
- The Court **did not retreat** from the established principles regarding an insurer's duty to timely
  investigate.
- **Denial reasons.** Whether a reasonable basis for denial existed is judged **on the facts before the
  insurer at the time the claim was denied**. An insurer's reliance on a different — even erroneous —
  stated reason is not dispositive; what is dispositive is whether, on the facts existing at the time,
  a reasonable insurer would have denied the claim.

That last point cuts both ways and is worth pausing on. A carrier that gave a bad reason can defend on
a good one that existed at the time. Conversely, a carrier that manufactures a *post hoc* reason from
facts it learned later cannot: pin the denial to its date and inventory exactly what was in the file
then. The coverage timeline is the instrument for this.

## 4. Where the common-law claim adds value over Chapter 541

Plead both. The common-law claim earns its place when:

- **Exemplary damages are in play.** Chapter 541's treble-damages remedy is capped at 3x actual
  damages and requires a knowing finding; the common-law claim opens Tex. Civ. Prac. & Rem. Code ch.
  41 exemplary damages on the *Moriel*/*Giles*/*Simmons* standard. (Verify ch. 41's caps and
  exceptions through `Midpage:analyzeLaw` before pleading a number — ch. 41 is not in `authorities.md`.)
- **The limitations analysis differs.** § 541.162's two-year clock with its narrow 180-day extension
  is not the only clock in the case.
- **The conduct is a failure to investigate rather than an enumerated practice.** *Giles* and
  *Simmons* speak directly to it; § 541.060(a)(7) requires a *refusal to pay* without a reasonable
  investigation, which is a narrower trigger.

## 5. Ruttiger — the workers' compensation carve-out

*Texas Mutual Insurance Co. v. Ruttiger*, 381 S.W.3d 430 (Tex. 2012), treatment **Negative**
(read the negative treatment before relying on any part of it):

- The Court **overruled *Aranda*** and held that **an injured employee may not assert a common-law
  claim for breach of the duty of good faith and fair dealing against a workers' compensation
  carrier**, because the Legislature's 1989 restructuring supplied a comprehensive scheme.
- **Claims against comp carriers for unfair settlement practices may not be made under Insurance Code
  § 541.060**, and the general provision in **§ 542.003 supplies no cause of action** against a comp
  carrier.
- **Claims under § 541.061 — misrepresenting provisions of the policy — may still be made** against a
  comp carrier (though on that record there was no evidence of a misrepresentation).

**Scope discipline.** *Ruttiger* is about workers' compensation. It did **not** abolish the
first-party bad-faith tort generally — *Arnold* and *Giles* remain the framework for a homeowner,
commercial-property, UM/UIM, life, health, or disability first-party claim. Do not let a defense brief
extend it. Conversely, if the carrier in the file is a comp carrier, stop and hand off to
`texas-workers-compensation`; the only Insurance Code theory that survives is § 541.061
misrepresentation.

## 6. Elements to plead

1. A contract of insurance creating the special relationship (first-party).
2. The insurer denied or delayed payment of the claim.
3. The insurer knew or should have known that its liability was **reasonably clear** at the time —
   or failed to reasonably investigate, so that liability would have become reasonably clear.
4. Damages proximately caused.
5. For exemplary damages: actual awareness of an extreme risk of serious harm and conscious
   indifference.

Then run the damages theory through *Menchaca* — the five rules govern the common-law claim's damages
as well as the statutory claim's. See `chapter-541-and-menchaca.md`.

## 7. What to avoid

- **Do not plead a third-party bad-faith claim.** Tex. Ins. Code § 541.060(b) forecloses the statutory
  route for a third party asserting claims against a liability insured, and the common-law duty has
  been recognized in the first-party context. Third-party carrier misconduct is a *Stowers* problem,
  handled elsewhere.
- **Do not treat a bona fide coverage dispute as bad faith.** *Simmons*. The bad-faith case needs a
  fact — a pretextual investigation, a manufactured reason, a delay after internal recognition of
  liability — not merely a disagreement the insured won.
- **Do not assume no coverage means no case.** It usually does (*Stoker*, *JAW*), but the extreme-act
  and independent-injury routes exist. Develop them factually before conceding.
