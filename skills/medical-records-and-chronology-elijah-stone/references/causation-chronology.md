# Building the chronology for causation

## Contents

- [1. The five-part spine](#1-the-five-part-spine)
- [2. Pre-existing conditions — delineate affirmatively](#2-pre-existing-conditions--delineate-affirmatively)
- [3. The expert-required line](#3-the-expert-required-line)
- [4. Treatment gaps](#4-treatment-gaps)
- [5. Cross-checks that catch the real problems](#5-cross-checks-that-catch-the-real-problems)


The tool produces a chronology sorted by date. A chronology sorted by date is a fact index. What wins
or loses the case is a chronology **built around the causal question**, and that is an attorney
product assembled after verification.

The organizing insight: § 18.001 affidavits prove reasonableness and necessity and, by the statute's
own terms, are "not evidence of and [do] not support a finding of the causation element." Causation
comes from the records themselves, from the treating physicians, and from the shape of the timeline.
So the chronology has to be built to carry causation, because nothing else in the damages package
will.

---

## 1. The five-part spine

Rebuild the verified timeline into these blocks. Keep the flat date-sorted `events.csv` as the
appendix; the spine is what a reader actually uses.

**(a) Pre-incident baseline.** Everything before the occurrence, treated as its own section. Include
the negatives: the last time the client saw a doctor for this body part, the absence of prior imaging,
a no-records affidavit from the pre-incident PCP. Explicit absence is stronger than silence, and it is
admissible — Tex. R. Evid. 803(7); see `records-acquisition.md` § 6.

**(b) Mechanism.** What the body did in the occurrence, sourced to the EMS run sheet, the ER triage
note, and the client's contemporaneous account. Tie the mechanism to the anatomy: a rear-impact
flexion-extension mechanism and a C5-6 disc; a fall on an outstretched hand and a distal radius. This
is where a *general* cause statement from the patient is admissible under Tex. R. Evid. 803(4) —
statements made for and reasonably pertinent to diagnosis or treatment, describing history, symptoms,
their inception, or their **general** cause.

**(c) First documented complaint.** The earliest chart entry naming the complained-of body part, with
the date and the page. If the first complaint is days or weeks out, say why in the chronology itself —
adrenaline masking, a distracting injury treated first, an ER that documented only the chief
complaint. A three-week delay explained in the chronology is a fact. A three-week delay discovered by
the defense in the chart is an argument.

**(d) Escalation to objective findings.** The path from subjective pain, to conservative care, to
imaging, to a positive read, to injection, to surgical consult, to surgery. Mark each transition and
what triggered it. Juries follow escalation; they distrust flat, undifferentiated treatment.

**(e) Endpoint.** Maximum medical improvement, permanent impairment, recommended future care, and the
provider and date of each recommendation. Future care is a separate proof problem — reasonable
probability, reasonable cost — and it needs a named provider's recommendation in the record before it
appears in any number.

---

## 2. Pre-existing conditions — delineate affirmatively

Never let the defense introduce the pre-existing condition. Put it in the chronology, characterized.

The Texas doctrinal frame:

- The defendant takes the plaintiff as found; **aggravation of a pre-existing condition is
  compensable**. The Texas Pattern Jury Charge instruction on aggravation is the standard vehicle
  (PJC is copyrighted and is not in midpage — pull the current instruction from the Texas Pattern Jury
  Charges volume, and verify any supporting case through midpage `Midpage:analyzeCaseDocument`).
- But the plaintiff carries the burden of **segregating** what the occurrence caused from what pre-
  existed. Where differentiation is possible, expenses must be shown to have been made necessary by
  the defendant's conduct. Before relying on any authority for this proposition in a filing, run
  midpage `search` → `Midpage:analyzeCaseDocument` and read `treatment` — the intermediate-court authority in this
  area is uneven and several of the leading cases run against plaintiffs.

The practical delineation, done in the chronology:

| Column | What goes in it |
|---|---|
| Condition | The pre-existing diagnosis, in the provider's words |
| Pre-incident evidence | Every chart entry, imaging study, and complaint about it, with dates and pages |
| Pre-incident functional level | Work status, activity level, medication, treatment frequency in the 12–24 months before |
| Post-incident change | The specific delta — new radicular symptoms, new level of disc involvement, frequency of care, new work restriction |
| Who says so | The treating provider and the page where the provider says it |

The last row is the one that matters. "Aggravation" asserted by counsel is argument; aggravation
stated by the treating orthopedist in a chart note is evidence. If no provider has said it, the
chronology should flag it as an open item for the treating-physician deposition or an expert, not
paper over it.

**Degenerative changes are not a pre-existing condition unless they were symptomatic.** Nearly every
adult spine MRI reports degenerative change. The delineation to build is asymptomatic degeneration
made symptomatic by the occurrence — which requires the pre-incident baseline in § 1(a) to be
genuinely complete, including the negatives.

---

## 3. The expert-required line

*Guevara v. Ferrer*, 247 S.W.3d 662 (Tex. 2007) (Caution; plaintiff lost most of the verdict), holds
that "expert medical evidence is required to prove causation unless competent evidence supports a
finding that the conditions in question, the causal relationship between the conditions and the
accident, and the necessity of the particular medical treatments for the conditions are within the
common knowledge and experience of laypersons." Lay evidence suffices only in limited circumstances,
for basic physical conditions that (1) are within lay common knowledge and experience, (2) did not
exist before the accident, (3) appeared after and close in time to the accident, and (4) are within
lay knowledge as conditions caused by such accidents.

And the sentence to keep taped to the monitor: **temporal proximity alone is not enough.** *Guevara*
says evidence of an event followed closely by treatment for conditions that did not appear before
"raises suspicion," but "suspicion has not been and is not legally sufficient to support a finding of
legal causation" — no more than a scintilla. Temporal proximity is probative only **combined with
other causation evidence**.

**Use this as a triage rule while building the chronology.** For each claimed condition, ask: is this
within lay common knowledge, or does it need a physician to connect it? Lacerations, fractures, and
the immediate ER presentation usually clear. Disc herniation attributed to a low-speed impact, CRPS,
TBI, aggravation of degenerative disease, and anything requiring differential diagnosis do not. Every
condition in the second bucket gets an entry in the chronology naming **which provider will supply the
causal opinion and where in the record the foundation for it sits**. That list becomes the expert
designation and the treating-physician deposition outline.

---

## 4. Treatment gaps

`GAP_DAYS` defaults to 45. The tool flags an interval strictly greater than the threshold between
consecutive **dated** encounters, and prints the callout immediately before the encounter that closes
the gap. Two structural cautions from `tool-interface.md`: undated encounters carry no gap arithmetic
at all, and any extracted "encounter" — including a records review or a refill — resets the clock and
can erase a real gap.

**Tune the threshold to the treatment, not to the default.** Post-operative follow-up is routinely
scheduled at 6 weeks and 12 weeks; a 45-day threshold flags normal post-op care as a gap. Physical
therapy is 2–3 times weekly; a 21-day threshold surfaces real abandonment. Run the tool twice at
different `GAP_DAYS` values rather than arguing with a single number.

**The defense argument the gap invites**, in the order it is actually made:

1. *Failure to mitigate* — the plaintiff's own conduct increased the damages.
2. *The injury resolved and something else caused the later treatment* — the gap is the break in the
   causal chain, and the post-gap treatment is attributed to an intervening event, a new accident, or
   degeneration.
3. *Litigation-driven treatment* — care resumed when counsel was retained, near a mediation, or before
   a demand, which under *Guevara* is exactly the temporal-proximity-without-more the defense wants
   the jury to distrust.
4. *The § 18.001 necessity attack* — if the plaintiff stopped for four months and was fine, the
   post-gap care was not necessary.

**Rebuild every gap into a fact before the deposition.** The gap taxonomy, with the proof each one
needs:

| Gap type | Proof to put in the file |
|---|---|
| No insurance / could not pay | Denial letters, the provider's self-pay quote, the date coverage lapsed |
| Provider waitlist or referral lag | The referral order date vs. the first available appointment; scheduling records |
| Work or caregiving conflict | Employment records, shift schedules, school or childcare records |
| Prescribed home program | The discharge instruction or home-exercise plan in the chart — this is *compliance*, not a gap |
| Improvement then relapse | The discharge note recording improvement, and the re-presentation note recording recurrence |
| Intervening event | Identify it, date it, and segregate it — do not hide it |
| Genuine noncompliance | Say so internally, value it, and prepare the client. Do not let it surface first in cross |

Each explained gap goes into the chronology **as a narrative line at the gap**, not in a separate memo.
The reader who encounters the gap should encounter the explanation in the same breath.

---

## 5. Cross-checks that catch the real problems

- **Client narrative vs. chart.** Interview the client from the chronology, not from memory. Every
  divergence is a deposition exhibit waiting to happen.
- **Interrogatory answers vs. productions.** A provider named in discovery with no production, or a
  production from a provider never disclosed, is a problem to fix now.
- **Prior claims.** A prior injury claim to the same body part will surface — through an index bureau
  search, a prior lawsuit, or a comp file. Find it first.
- **Work status slips against the wage-loss claim.** These are the most commonly contradictory
  documents in the file.
- **Imaging report vs. imaging date vs. the ordering note.** A positive MRI dated before the ordering
  visit means a mis-transcribed date — or a second study nobody accounted for.
- **Every condition claimed in the pleading appears in the chronology, and vice versa.** A condition
  in the petition with no chart support, or a significant diagnosis in the chart never pleaded, are
  both live problems.
