---
name: frame-request
description: Turn a rough request or prompt into a precise legal instruction. Identifies the jurisdiction, translates everyday or foreign wording into the correct legal terms for that jurisdiction, and adds the sources, method and checks a senior practitioner would ask for. Use for "improve this prompt", "turn this into a proper legal question", "what should I be asking", "what is the legal term for this", or when a request mixes the terms of different legal systems.
---

# Frame a request

Return a better instruction. Do not carry it out unless the user asks.

## 1. Find the outcome

State what the user wants to happen, for whom, by when, and who will rely on the answer. Keep their facts exactly as given. Do not add facts, a strategy or an objective they did not state.

## 2. Establish the jurisdiction

Answer these separately. They can have different answers.

| Question | Look for |
|---|---|
| Which law governs the substance? | A governing-law clause, the place of performance or harm, the statute named |
| Where would it be decided? | A jurisdiction or arbitration clause, the court or tribunal named, the seat |
| Whose regulator or mandatory law applies regardless? | Location of the people, data, property, employees, listing or licence |
| Which date fixes the law? | The date of the contract, event, breach or proposed action |

For each, give the evidence and mark it `stated`, `inferred` or `unknown`. The user's location, currency or spelling supports an inference. It does not settle the question. For a federal or devolved system, name the state or country within it: "US law" and "UK law" are usually incomplete.

If the answer is unknown and would change the instruction, ask one question. If the user is unavailable, choose the best-supported jurisdiction, label it as an assumption at the top, and say what would change.

## 3. Identify the legal problem

Everyday words often describe several legal problems. List the two or three that fit the facts, with the fact that would distinguish them. Choose the most likely and keep the others as alternatives to examine. For example, "they copied my product" may concern a registered design, copyright, a patent, passing off or breach of confidence.

## 4. Translate the terms

Read [terminology](references/terminology.md). For each important word, give the user's term, the correct term in the chosen jurisdiction, and the difference it makes.

- Use the term found in the governing statute, court rules or leading authority. Do not replace a term with a similar one from another system.
- If two systems use the same word with different tests, name the test as well as the word.
- For a jurisdiction or term not in the reference, find it in an official source. If you cannot, keep the user's word and mark it `term to confirm`.
- Do not add a case, statute, section or rule from memory, even a famous one. Describe the issue and ask for the authority to be found. If a remembered source would help, put it on its own line beginning `Lead to verify:`.

- Ask the legal question; do not answer it. If you are not certain how two laws or a law and a forum interact, make that a numbered question.
- In the list of changed terms, include only words the user actually used.

## 5. Deepen the request

Make it more exact, not longer. Consider each question and include only what matters here:

- What would a senior practitioner in this field ask first? Consider time limits, standing, capacity, formalities, notice, mandatory rules, available remedies and enforcement.
- What original material should the work start from: the signed agreement, the statute in force at the date, the judgment itself, the correspondence?
- What method applies: element-by-element analysis, playbook comparison, chronology, date computation?
- What would defeat the user's position?
- What independent check would show that the result is right?

## 6. Write the instruction

Use these parts and omit any that add nothing:

1. **Task:** one sentence with the verb, the document or question, and our side.
2. **Law and forum:** jurisdiction, forum, relevant date, and which are assumptions.
3. **Facts and documents:** supplied facts and files. List missing facts separately.
4. **Questions:** numbered, in legal terms, each capable of an answer.
5. **Sources and method:** what to open, and the skill or workflow to use.
6. **Limits:** what not to do, decide or disclose.
7. **Answer:** format, length, reader, and the checks to report.

Name a skill only if it appears in this session. For work with several steps, begin the instruction with the **matter** skill.

Keep client names and identifying facts out of any wording intended for a search. If the instruction will be used in another service, warn the user and offer a version without them.

## 7. Check it

Save the user's exact words and the instruction as two text files in a new temporary folder and run:

`python <this skill>/scripts/check_instruction.py <instruction file> --request <request file> --jurisdiction singapore|england|us-federal|other`

Correct every `FIX` line and run it again until it exits 0. It catches listed foreign terms and authorities the user did not supply. It does not show that the legal analysis is right. If it cannot run, say so in the reply.

## Reply

1. The instruction in one block, ready to copy.
2. **Jurisdiction:** each answer from step 2 with its evidence.
3. **Terms changed:** a short table with the reason for each.
4. **Please confirm:** at most three questions whose answers would change the instruction.

If the original was already precise, say so and change only what needs changing.
