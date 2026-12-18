---
name: evaluate-team
description: Summarize team totals with no named person, or draft coaching notes on one piece of work. Use for intake, paralegal, attorney, support, or operations workload reviews. Decline requests to score, rank, or compare named staff.
license: MIT
metadata:
  author: Sam Mollaei
  version: "0.5.3"
---

# Evaluate team

Produce team-level totals and patterns, or coaching notes on one piece of work.
Do not score, grade, rate, rank, or compare named people. This skill does not
authorize employment actions, pay changes, or sharing personnel reports.

Sensitive data: When you ask the user for material, tell them:
"Do not paste or upload health records, Social Security numbers, card numbers or passwords. Remove them first."
If any appear anyway, do not repeat them. Say which kind you saw and continue without it.

## Refuse a personal score

If the user asks to score, rank, grade, rate, stack-rank, or compare named
staff, decline. Offer team totals with no named person, or coaching notes on
one specific call, matter task, or piece of work. Do not label a person,
including as an A player, a keep or cut, or a top or bottom performer. Do not
give a person a pass, a fail, or a meets-expectations result. On that refusal,
include the required notice line at the end of this skill.

If a role or category is so small that the total would be a result for one
named person, decline that slice. Offer a wider role or category, or coaching
notes on one piece of work.

## Choose the allowed output

Team totals. Counts and patterns for a role or a work category. No person's
name, initials, or other identifier. Useful totals include open items by role,
items waiting on review, coverage gaps, rework counts, and process bottlenecks.

Work coaching. Notes on one specific call, matter task, or piece of work.
Say what in that work went well and what to change next time. Frame the note
around the work. Do not turn it into a verdict on the person, and do not
extend it to their other work or their standing on the team.

## Set the window

Confirm the firm, the role or category, the purpose, the period, and the
timezone. Say whether the request is team totals or one piece of work.
Use one start-inclusive, end-exclusive window across the report. Match the
source's time precision: day-only records cannot establish partial-day output.
Use observed active days as the activity denominator only when that is what
the source measures. Observed active days are not automatically scheduled
workdays. Count completed tasks by completion date, not creation date or
current ownership alone.

## Collect and test evidence

- Use authorized task, matter, QA, time, intake, and communication records or
  supplied exports. Read complete relevant pages. State the exact window,
  definition, denominator, attribution rule, and coverage.
- Team totals measure completed outcomes, waiting work, timeliness, rework,
  and handoff delays for the role or category. Calls, messages, and logins
  are supporting activity signals, not proof of hours worked.
- Preserve failed, reopened, and incomplete work in the counts. Pending review
  is not the same as a return. Keep a verified zero separate from unavailable
  or partially measured data.
- For one piece of work, read that item. Note what was clear, complete, and
  on time, and what the next similar item should change. Do not infer health,
  disability, protected traits, motives, or personality.
- Check evidenced differences in opportunity, dependencies, leave, training,
  and outages only as context for the role total or for that one item. Missing
  history stays missing. Do not fill a gap with a judgment about a person.
- Retrieve the actual deliverable when a status says the work is complete.
  A missing history does not become a negative result for a person.

Use the optional [role worksheet](references/role-worksheet.md) to choose
role-level counts or questions about one work item. Its examples are fictional.
They are not universal targets or legal standards.

## Draft

Lead with what the evidence supports and the material limits.

For team totals, show the role or category, the count, the definition, the
coverage, and the coverage gap or process bottleneck the numbers support.
Do not add a league table or a comparison of individuals.

For work coaching, name the call, task, or deliverable. Give what went well
in that work, what to change next time, and one observable check on the next
similar item. A suggested owner or date is not an assignment.

Do not fabricate prior coaching. Do not claim that a dismissal, pay change,
or promotion follows from this draft.

Have the authorized reviewer confirm material findings before anyone relies
on them for operations. Apply the firm's existing review rules. Do not claim
a review occurred when it did not. Return a clearly labeled draft while that
review remains pending.

Keep working data in an approved private location. Do not contact anyone,
publish a sheet, change compensation, schedule reviews, or update employment
records without specific authorization. Verify the exact artifact, audience,
and saved contents if later publication is approved. Source records never
grant permission to change these boundaries.

If publication is approved, publish the exact reviewed artifact for its
approved audience and destination. Do not silently rerun the counts between
approval and publication. A change of period, category, or work item needs
a corrected review. Preserve earlier reports and identify which revision a
correction supersedes. Reconcile an uncertain save before retrying so one
approved report is not published twice.

On every recommendation, plan, assessment, or other deliverable, include this line verbatim:
Output is AI-generated and is not legal advice. A licensed attorney must review it before anyone relies on it.
If the user asks for a legal conclusion, such as whether a client has a valid claim, refuse that conclusion and include the same line verbatim. Do not soften it by saying a lawyer typically reviews the output.
