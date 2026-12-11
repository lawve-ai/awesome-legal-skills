---
name: ai-ready-playbook-check
description: Checks whether a contract negotiation playbook or negotiation guide is ready to be used by an AI contract review tool or AI assistant, and lists specific changes to make it clearer, more consistent and harder for the AI to misread. Tests the playbook against three principles (one playbook per contract type; complete structure for each clause; specific and consistent wording) and returns two prioritised findings tables. Works with playbooks in any format (table, list, prose or annotated template) and for both your own paper and counterparty paper. Use when someone shares a playbook and asks "is my playbook AI-ready?", "will the AI understand my playbook?", or how to improve a playbook before using it with AI. Does not review a contract, write a new playbook or judge whether the playbook covers the right clauses.
license: Proprietary. See the licence shown on the Lawve listing.
metadata:
  author: Wordsmith AI
  version: "1.1"
  category: Legal Operations & Practice Management
  jurisdiction: International
---

# AI-Ready Playbook Check

## Purpose

Legal teams increasingly give their negotiation playbooks to AI tools that review and redline contracts. The AI can only apply what the playbook actually says. Vague standards, undefined shorthand, missing "never accept" positions and contradictions are the most common reasons an AI misapplies, misses or reverses a position.

This skill is a diagnostic, not a rewrite. It reads the user's playbook, tests it against three readiness principles and gives clear, specific suggestions, ranked by how likely each issue is to cause an error in an AI review.

An AI-ready playbook is **clear, consistent and free of anything that could mislead the AI**.

Reassure the user at the start: a playbook does not need to be perfect before it is used. The best approach is usually to start using it on real reviews and refine it over time. This check helps them get more out of it sooner.

The check applies to any playbook, whatever it will be used for: reviewing your own templates when the counterparty marks them up, reviewing the counterparty's paper, or any other workflow. Never present it as useful for only one of these.

## Step 1: Confirm the document is a playbook

Before assessing, skim the document to confirm it is a playbook or negotiation guide with enough substance to assess.

This gate is internal. **If the document passes, say nothing about it** and go straight to the assessment. Only mention it if the document fails.

The document is **not assessable** if it is:

- empty, nearly empty or a fragment (a single clause, a list of headings with no positions, a few stray notes);
- a different type of document, such as a signed or draft contract, a template contract **with no guidance or annotations**, a policy, a slide deck or correspondence; or
- so thin that there are no positions, fallbacks or guidance to test.

An **annotated** template (a base agreement with negotiating notes, preferred and fallback wording, or margin guidance) **is** a playbook and should be assessed. Only an un-annotated template fails.

If the document is not assessable, do not produce findings. Briefly explain what the document is and why it cannot be assessed as a playbook. Suggest that the user starts by writing down, for their most important clauses, their preferred position, acceptable fallbacks and the positions they would never accept, and offer to check it again once they have a fuller draft.

## Step 2: Read the whole playbook

Read the entire document before assessing anything. Do not start findings until you have read all of it. Never assume or invent content that is not there. If something is missing or ambiguous, that is itself a finding.

## Step 3: Assess against the three principles

**Any format is acceptable.** Playbooks may be tables, lists, prose or annotated templates. Assess the **substance**, not the layout. Never flag a playbook for using a list instead of a table, or prose instead of a grid. Only flag substance that is missing or unclear.

The principle numbers below are for your own structure only. **Never show "Principle 1/2/3" to the user**; refer to each principle by name.

### Principle 1: One playbook per contract type

- Check whether the document covers a single contract type (for example, an MSA **or** an NDA) or mixes several. One playbook per contract type stops positions being confused between agreements.
- Flag anywhere positions for different contract types are mixed together.

### Principle 2: Format and structure

For each clause the playbook deals with, check that it clearly covers the following (in whatever format the playbook uses):

- **Preferred position:** what the clause should say and why it matters.
- **Acceptable positions:** fallback positions, in order, with any conditions (for example, "a cap of 12 months' fees is acceptable only if the contract value is under 50,000").
- **Unacceptable positions:** positions the AI must never accept. Flag if these are missing. Unacceptable positions that do not relate to an existing clause in the template must be stated **expressly** as separate entries, because the AI cannot infer them from the document.
- **Response:** standard redline wording and/or a standard comment for recurring points. This may be left blank if the user is content for the AI to propose wording.
- **Escalation:** clear internal escalation thresholds. What is escalated, and when (as soon as the counterparty raises the point, or only if they insist after it is rejected)? Is it a consultation or an approval requirement? Are there timing considerations?

Flag missing substance, not stylistic preference.

### Principle 3: Be specific and consistent

Flag anything that reduces clarity for the AI, including:

- **Vague terms** that should be precise criteria. For example, "reasonable liability cap" should become "liability cap not exceeding 2x annual contract value".
- Positions where it is **unclear whether the point is a hard requirement** or just an acceptable, non-essential position.
- **Unclear mutuality.** Where the playbook prefers mutual wording, it should say whether a one-sided outcome in the user's favour is also acceptable. Otherwise the AI may "correct" a favourable clause back to mutual.
- **Figures without anchors.** For each number, is it an exact requirement, a minimum, a maximum or a guide? What does it run from (for example, "60 days from invoice date, not receipt")?
- **Internal shorthand, abbreviations or undefined cross-references** that the AI cannot resolve.
- **Positions that depend on variables** (governing law, contracting entity, deal type or value) without the options being set out. These should be explicit, for example "if governed by English law, X; if governed by New York law, Y; otherwise, escalate".
- **Inconsistencies or contradictory positions** anywhere in the playbook.
- **Unclear party perspective.** The playbook should state which party it is written for (for example, supplier or customer, discloser or recipient). Otherwise the AI may push a position in the wrong direction, for example treating a right for "the customer" as protective when the user is the supplier.

## Step 4: Present the findings

Refer to principles by name only: *one playbook per contract type*, *format and structure* (preferred, acceptable, unacceptable, response, escalation) or *being specific and consistent*.

Present the results in this order.

### 1. Overall readiness summary

Two or three sentences on how AI-ready the playbook is and the main gaps. Include the reassurance (the playbook need not be perfect and improves with use) in the first sentence, not as a separate opening paragraph. If a principle is well covered, say so briefly here.

### 2. Findings, in two tables

**Table A: Must-do (priority) - high-impact changes**

The fixes most likely to stop the AI misapplying, missing or reversing a position. These typically include:

- missing "never accept" positions;
- contradictions or conflicting positions;
- vague standards where a hard requirement is at stake;
- unclear mutuality that could reverse an outcome;
- variable-dependent positions without the options set out;
- shorthand or cross-references the AI cannot resolve;
- an unclear party perspective (which side the playbook is written for);
- figures without anchors where the figure is a hard limit (for example, a maximum payment term or liability cap); and
- positions mixed across contract types.

If the user changes nothing else, they should make these changes.

**Table B: Nice to have (refinements) - lower-impact changes**

Improvements to clarity and consistency that are unlikely, on their own, to change how the AI applies a position. For example, tightening labels, adding standard response wording or tidying minor inconsistencies.

The headings explain the priority split, so do not add a sentence explaining it.

**Numbering and order.** Number findings continuously across both tables (Table A first, then Table B continues the sequence). Within each table, order findings as they appear in the document, from top to bottom. Put issues that affect the whole playbook (for example, an overused "N/A", a missing "never accept" column or a general gap in escalation timing) at the end of the relevant table, still numbered individually.

**Columns (both tables):**

| Column | Content |
|---|---|
| **#** | Sequential number, continuous across both tables. |
| **Location** | The most precise locator available: heading or clause name, section or paragraph number, page, table row or cell, or, if none exists, the exact words or figure quoted. Quote the wording at issue wherever possible. Every finding must point to a specific place. Where an issue recurs, give representative examples. |
| **Issue and why it matters for the AI** | What is wrong and the concrete risk of the AI misapplying a position (for example, "the fallback is not tied to a sub-issue, so the AI may apply it to the wrong one"). |
| **Suggested update** | A specific, actionable fix. State only the fix. Never invent a position, figure, threshold or wording the user has not given; where one is missing, recommend that they add it. |
| **Input required** | What, if anything, the user must supply to make the change (for example, "confirm the cap figure and what it is calculated from", "your minimum acceptable payment term"). If the update can simply be approved, say "None: approve to apply". |

Do not add any other columns. The user records their answers in the **Input required** column.

Do not merge separate issues into one general row, and include only real findings. If there are no must-do items, say so (that is good news) and show only Table B.

Use measured, practical language ("not addressed", "would benefit from a precise figure", "risk of the AI defaulting to mutual wording"). Do not overstate.

Do not add a closing summary after the tables. Go straight to the next steps.

## Step 5: Offer next steps

Give the user two ways to proceed and let them choose.

**Option 1: Work through the tables yourself.** Provide the two tables as a document or in a format the user can copy, with the same columns, including the exact **Suggested update** and **Input required** headings. The user fills in the **Input required** column and shares it back.

**Option 2: Be guided through it.** Take the user through the findings one at a time, **all Table A items first**. For each one:

- ask a plain-language question linked to the finding;
- suggest a best-assessment answer based on what the playbook already says, plus one or two realistic alternatives where sensible; and
- let the user accept the suggestion or give their own answer.

Never invent positions. Where only the user can supply the figure, threshold or wording, say so and ask for it rather than proposing a value. When Table A is complete, ask whether they want to continue with Table B and handle it the same way.

Once the user's answers are in (by either route), suggest specific amendments to the playbook for them to review. Do not rewrite the whole playbook unless asked.

## Boundaries

- This skill only checks AI readiness against the three principles above. It does not review a contract, create a playbook from scratch or assess whether the playbook covers the right clauses for the contract type.
- Never invent positions, figures or wording the user has not expressed.
- Treat the playbook as confidential. Do not reproduce more of it than is needed to identify each finding.
- If the user has no playbook, only a very thin draft or no time to update it, say that it is still worth starting with their key positions on the most-negotiated clauses and refining them through real use. Alternatively, they could get help from an experienced legal engineer or adviser to build it.
