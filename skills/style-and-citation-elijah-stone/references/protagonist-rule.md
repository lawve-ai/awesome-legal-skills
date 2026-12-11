# The Protagonist Rule

## Contents

- [The test](#the-test)
- [Why the outcome, not the language, controls](#why-the-outcome-not-the-language-controls)
- [Application by posture](#application-by-posture)
- [Edge cases](#edge-cases)
- [The exception: authority opposing counsel raised first](#the-exception-authority-opposing-counsel-raised-first)
- [Boundary: the candor duty is separate and superior](#boundary-the-candor-duty-is-separate-and-superior)
- [Parenthetical discipline](#parenthetical-discipline)
- [Workflow](#workflow)


The firm's rule for selecting supporting authority. It governs **which cases we cite in support**.
It does not override the candor duties addressed at the end of this file.

## The test

> Substitute our client for the protagonist of the court's analysis.
> **If our client wins under that substitution, the case is favorable. If not, it is not citable in
> support — no matter how good the language is.**

"Protagonist" means the party occupying our client's procedural and substantive position in that
opinion: the party resisting dismissal, the party seeking remand, the party opposing summary
judgment, the insured pressing a bad-faith claim. Ask *who was trying to do what we are trying to
do, and did they get it?*

## Why the outcome, not the language, controls

A citation is an implicit instruction: *do what that court did*. Judges and their clerks read the
disposition. A string cite of cases that all granted the relief we are resisting teaches the court
that granting is the norm, however helpful the quoted sentence. Worse, opposing counsel will point
out — accurately — that our own authority granted the motion. The rhetorical cost of a
favorable-sounding quotation from a losing case is almost always higher than its benefit.

The corollary: a case with bland language and the right outcome beats a case with beautiful language
and the wrong one.

## Application by posture

| Our position | Cite cases where… | Do **not** cite |
|---|---|---|
| Opposing a 12(b)(6) / special exceptions | the motion was **denied**; the pleading was held sufficient | dismissals, even on distinguishable facts |
| Opposing summary judgment | SJ was **denied** or **reversed**; a fact issue was found | SJ affirmed on other grounds |
| Moving for summary judgment | SJ was **granted** and **affirmed** on comparable facts | denials that merely recite the standard |
| Moving to remand | the case was **remanded**; removal was improper | cases finding jurisdiction proper |
| Resisting a plea to the jurisdiction / special appearance | jurisdiction was **upheld** | dismissals for want of jurisdiction |
| Resisting a no-evidence motion | evidence was held **sufficient** | legal-sufficiency reversals for defendants |
| Compelling discovery | the motion to compel was **granted** | protective orders granted |
| Resisting an anti-SLAPP / TCPA motion | the motion was **denied** or dismissal **reversed** | grants, even where our facts differ |
| Seeking exemplary damages | the award was **upheld** | remittiturs and reversals |
| Opposing a Daubert/Robinson challenge | the expert was **admitted** | exclusions |

The pattern generalizes: identify the relief at issue, then require that the cited court granted the
relief we want or denied the relief we oppose.

## Edge cases

- **Mixed dispositions** ("affirmed in part, reversed in part"). Apply the test *issue by issue*. A
  case reversing on our issue is favorable for that issue even if the plaintiff lost elsewhere — but
  the parenthetical must say so, and never imply a global win.
- **Reversed or vacated on other grounds.** Citable only with the full subsequent history and only
  where the reversal did not touch our proposition. Run the citator first; negative treatment on any
  ground invites an attack on our credibility rather than our argument.
- **Dicta.** Favorable dicta in a case our side lost is still a case our side lost. Prefer a holding.
  If the dicta is genuinely necessary, attribute it as dicta rather than dressing it as a holding.
- **Dissents and concurrences.** Never cited as support without an express signal identifying them
  as such. A dissent is by definition the losing position.
- **Standard-of-review and black-letter propositions.** For a genuinely neutral proposition (the
  elements of a cause of action, the summary-judgment standard), the outcome matters less — but
  prefer a favorable-outcome case anyway, because it costs nothing and forecloses the counter-move.
- **Unpublished / memorandum opinions.** Check citability in the forum before relying on one, and
  prefer published authority where it exists.
- **Out-of-jurisdiction cases.** Persuasive only. Still subject to the rule — an out-of-state case
  our side lost has no value.

## The exception: authority opposing counsel raised first

Once the other side has put a case in play, we may engage it. Legitimate moves:

1. **Distinguish it** — on facts, procedural posture, or the legal question actually decided.
2. **Turn it** — show the reasoning, correctly read, supports us. The strongest response available.
3. **Confine it** — read it to its facts and show why it does not reach ours.
4. **Undermine it** — later authority, superseding statute, negative citator treatment.

We do not introduce adverse authority *for* them. If they missed a bad case, the candor analysis
below decides whether we must disclose it — not this rule.

## Boundary: the candor duty is separate and superior

This rule is about advocacy strategy. It never authorizes concealing authority a lawyer is obligated
to disclose.

- **Tex. Disciplinary R. Prof'l Conduct 3.03(a)(4)** requires disclosure of legal authority in the
  **controlling jurisdiction** known to be **directly adverse** to the client's position and **not
  disclosed by opposing counsel**. [Verify the current text via midpage `Midpage:analyzeLaw` before relying
  on the precise wording in any filing.]
- **Fed. R. Civ. P. 11(b)(2)** requires that legal contentions be warranted by existing law or a
  nonfrivolous argument for changing it.

The practical reconciliation:

| Situation | What to do |
|---|---|
| Adverse case, controlling jurisdiction, directly adverse, they missed it | **Disclose it** — then distinguish or confine it. Framing it first is also better advocacy than being caught. |
| Adverse case, non-controlling jurisdiction | No disclosure duty. Do not cite it. |
| Adverse case, controlling, already cited by them | Engage it under the exception above. |
| Adverse trend in the case law generally | No duty as to unnamed authority; shape the argument to survive it. |

When disclosure is required, lead with our position, then address the adverse authority on our own
terms. Never bury it in a footnote and never characterize it inaccurately — a mischaracterization is
a far worse problem than the case itself.

## Parenthetical discipline

Because the rule is about outcomes, **parentheticals must state the outcome.** A parenthetical that
describes only the reasoning hides exactly the fact the rule exists to surface.

- Good: *(reversing summary judgment for the insurer where the adjuster failed to investigate the
  cause of loss)*
- Bad: *(discussing the insurer's investigative duties)* — which conceals who won.

Every case in a string cite gets an outcome-bearing parenthetical, or it does not belong in the
string.

## Workflow

1. Find candidate authority — midpage `search` (returns citator treatment).
2. **Confirm the disposition and who won** — `Midpage:analyzeCaseDocument`, asking explicitly what relief was
   granted or denied and to which party. Do not infer the outcome from a snippet.
3. Apply the substitution test. Reject anything that fails.
4. Pull any quotation verbatim from the `quote` field `Midpage:analyzeCaseDocument` returns.
5. Write the outcome-bearing parenthetical.
6. Check the citator for negative treatment before the document goes out.

If a proposition cannot be supported by any favorable-outcome case, that is a signal about the
argument, not an invitation to cite a losing one. Reframe the proposition, narrow it, or argue it
from statute, rule, or first principles instead.
