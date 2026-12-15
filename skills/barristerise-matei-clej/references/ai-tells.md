# AI tells: the watchlist

Patterns that mark prose as machine-drafted. Treat each as a **trigger to look again, not a ban**: one "significant" in a page is not a tell; the same word three times in two pages is. `scripts/tells.py` finds the surface patterns (sections A, B and parts of C); the agent's own read finds the rest.

## The six founding rules

1. **The "not X, but Y" habit.** "This is not merely procedural, but jurisdictional." State the positive point, keeping any meaning the negative limb carried: "This is procedural, but it also goes to jurisdiction." A legal test framed as a contrast ("the question is not whether the judge was wrong, but whether the decision was open to her") is not the habit: leave it.
2. **Sentence-rhythm monotony.** Sentences of the same length and shape, one after another. Vary them: a long sentence carrying a qualification, then a short one that lands the point.
3. **Summarise, don't argue.** Restating general principles without applying them to the facts. On every paragraph ask: *what does this say about this client, in this case?*
4. **Em-dash overuse.** One per paragraph at most. Use commas, brackets or a full stop.
5. **No fingerprints.** Generic statements that would fit any matter: "a recent case", "many courts have held", "the relevant evidence". Name the case, the paragraph, the date, the witness. If the specific is not in the material supplied, **flag it for the lawyer; never invent it.**
6. **Voice drift.** Machine prose drifts towards fewer function words, fewer contractions, longer words, more elaborate punctuation and a distanced, narrated voice. Choose one voice for the document and hold it.

## A. Vocabulary

Replace with the plain verb or the specific noun. If the word would survive in plain speech, keep it; if it sounds like a consultancy brochure, cut it.

- **"Sounds smart":** delve (into), deep dive, embark on, illuminate, transcend, revolutionise, foster, leverage (as a verb), navigate (figurative), underscore, unlock, empower, elevate, showcase, bolster.
- **Complexity metaphors:** tapestry, mosaic, fabric, realm, landscape, ecosystem, paradigm, synergy.
- **Process vocabulary:** robust, seamless, streamlined, optimised, scalable, end-to-end, best practice, at scale.
- **Approval adjectives:** crucial, significant, pivotal, multifaceted, holistic, nuanced, dynamic, meaningful, commendable, meticulous, comprehensive, innovative, intricate, vital, profound.
- **Empty intensifiers and reaching adverbs:** truly, actually (when it adds nothing), significantly, seamlessly, profoundly, notably, substantially, precisely ("precisely the kind of…", "precisely because…").

## B. Stock phrases

- **Openers:** "In today's fast-paced world", "In an era where", "At the heart of", "When it comes to", "In the realm of".
- **Servile signposting:** "It is important to note that", "It is worth noting that", "It should be noted that", "Notably", "Importantly".
- **Mechanical connectives:** Moreover, Furthermore, Additionally, Crucially, Indeed. One per page is usually too many; prefer the logical link (*because*, *but*, *so*) or none.
- **Pivots and faux emphasis:** "Here's the thing", "The truth is", "The result?", "Let me be clear", "serves as a testament to", "underscores the importance of", "plays a pivotal role", "sheds light on", "a wide range of", "a myriad of".
- **Closers:** "In conclusion", "In summary", "To summarise", "All in all", "Overall", "Ultimately". The argument ends where it ends; a recap belongs only in a formal Conclusion section.
- **Correspondence:** "I hope this email finds you well". Open with the substance.

## C. Structure

- **Tricolons as a tic.** "Identify, evaluate and recommend." Real prose mixes pairs, fours and uneven clauses. Recast any triple that exists only for the cadence.
- **Rhetorical-question clusters.** Two or three questions in a row used as transitions. Make the assertion.
- **The essay arc.** Introduction, three body sections, recap. Some arguments have two limbs, some five.
- **Signposting and meta-commentary.** "In this section…", "Having considered X, we now turn to Y", "As discussed above". The reader has just read it.
- **Uniform paragraph length.** Five paragraphs of six lines each. Vary: one paragraph can be a single sentence.
- **Mini-summary at the end of each section, and the "zoom-out" conclusion** that restates the argument at altitude. Cut both.
- **Restating what was just said.** "It is plain from the foregoing that…" after a list. Let the list end and move on.
- **Bullets and headings everywhere.** In a pleading or letter, write developed paragraphs; bullets only for genuinely discrete items.

## D. Tone

- **Servile positivity.** Never controversial, never taking a side. Advocacy takes sides.
- **Over-hedging.** A cluster of *often*, *typically*, *generally*, *may*, *tends to*, each softening a statement that should be made plainly. Keep the modal for genuine uncertainty. (Distinguish a **fact-bound qualifier**, which is accuracy, not hedging: "the tenant cannot *on these facts* rely on the break clause".)
- **Teacher voice.** Explaining to a judge what a judge uses every day.
- **Editorialising.** "This richly detailed letter…", "powerfully demonstrates", "a striking shift in the law". Say what the document covers or what the authority holds; let it stand.
- **Forced personality.** "Here's the kicker", "spoiler:". Cut.
- **Self-disclaimers.** Competence disclaimers inserted by default ("I am not a specialist in…"). Disclaim scope where needed, never competence.

## E. Legal-writing tells

- **Invented or misdescribed authorities.** The highest-stakes tell. Every citation is verified against the source before use; this skill never "fixes" a citation, it flags it `[VERIFY]`.
- **Principles without application.** Paragraphs of law that never touch the facts.
- **Generic case-typing.** Template labels where the forum has a precise term (name the specific category of evidence, the specific statutory bar).
- **Unanchored instructions.** "Please do this as soon as possible", "straight away", "before anything else happens". The reader cannot put an adverb in a diary. Where the document gives the date, or the step it must precede ("before you sign the statement"), use it. If it gives neither, keep the request as written and flag it: never invent a date or impose a deadline. Statutory wording ("as soon as practicable", "without delay") is reproduced as enacted.
- **Renaming an instrument.** Call a document by the name on its face. A short form for bundle tabs does not change what the instrument is called in the body.

## F. Words to avoid in counsel's prose (plain-English list)

| Avoid | Prefer |
|---|---|
| prior to / subsequent to | before / after |
| in order to | to |
| utilise | use |
| commence (in general prose) | begin ("commence proceedings" is a term of art) |
| as per | under / in accordance with |
| to wit | namely |
| eventuality ("in either eventuality") | either way / if … |
| "the operative deadline" | the deadline for [filing / service / renewal] |
| "In short:" (colon) | In short, (comma) |
| "must reach the court by" | must be received by the court by (or "filed" / "lodged" only if that is the act the rule requires) |
| "runs a point" | argues / advances / contends |
| "centrally probative of", "goes to the heart of" | relevant to / bears on / material to |
| shorthand stage names ("the disclosure stage" for one step) | the step in full ("when deciding whether to apply for specific disclosure") |
| internal system names (portal or form codes) | what the step is ("an application to extend time") |

## G. The two-pass method

1. **Sentence pass** (mechanical): vocabulary (A), phrases (B), tone (D), American usage and spelling, register slips, British spelling.
2. **Page pass** (where the real signal lives): read it through as if aloud. Listen for cadence, voice drift, structural symmetry, generic statements, the diplomatic register. If a paragraph feels too smooth, it is too smooth: recast it.

If after both passes the draft could have been written for any client, rewrite until it could only have been written for this one. If it could have been written for an American court, rewrite until it could only have been written for an English one.
