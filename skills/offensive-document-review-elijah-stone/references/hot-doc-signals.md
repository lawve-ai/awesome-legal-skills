# Hot Document Signals — Theory, Taxonomy, and Tuning

## Contents

- [The premise](#the-premise)
- [Tier A — Consciousness of guilt](#tier-a--consciousness-of-guilt)
- [Tier B — Evasion and channel-switching](#tier-b--evasion-and-channel-switching)
- [Tier C — Notice and knowledge](#tier-c--notice-and-knowledge)
- [Tier D — Cost-versus-safety tradeoff](#tier-d--cost-versus-safety-tradeoff)
- [Tier E — Emotional temperature](#tier-e--emotional-temperature)
- [Tier F — Deviation from standard](#tier-f--deviation-from-standard)
- [Tier G — Pretext and file-papering](#tier-g--pretext-and-file-papering)
- [Tier H — Structural and metadata signals](#tier-h--structural-and-metadata-signals)
- [Tier I — Affirmative plaintiff signals](#tier-i--affirmative-plaintiff-signals)
- [The false-positive problem](#the-false-positive-problem)
- [Scoring](#scoring)
- [The candor bias — why this bank cannot find what hurts you](#the-candor-bias--why-this-bank-cannot-find-what-hurts-you)
- [Tuning per case](#tuning-per-case)


Companion to `assets/hot-terms.yaml`. The YAML is the *what*; this is the *why*. Read this before running Pass 2 so the score means something.

**Contents**
- [The premise](#the-premise)
- [Tier A — Consciousness of guilt](#tier-a--consciousness-of-guilt)
- [Tier B — Evasion and channel-switching](#tier-b--evasion-and-channel-switching)
- [Tier C — Notice and knowledge](#tier-c--notice-and-knowledge)
- [Tier D — Cost-versus-safety tradeoff](#tier-d--cost-versus-safety-tradeoff)
- [Tier E — Emotional temperature](#tier-e--emotional-temperature)
- [Tier F — Deviation from standard](#tier-f--deviation-from-standard)
- [Tier G — Pretext and file-papering](#tier-g--pretext-and-file-papering)
- [Tier H — Structural and metadata signals](#tier-h--structural-and-metadata-signals)
- [Tier I — Affirmative plaintiff signals](#tier-i--affirmative-plaintiff-signals)
- [The false-positive problem](#the-false-positive-problem)
- [Scoring](#scoring)
- [The candor bias — why this bank cannot find what hurts you](#the-candor-bias--why-this-bank-cannot-find-what-hurts-you)
- [Tuning per case](#tuning-per-case)

---

## The premise

A hot document is almost never a document someone *meant* to be dangerous. It's a document written by someone who forgot it would ever be read by a stranger. Every universal signal below is a proxy for one thing: **the author's guard was down.**

Two corollaries drive the whole method:

1. **Candor correlates with informality.** The polished memo is sanitized. The 9:47 p.m. text, the reply-all sent in anger, the Slack aside, the handwritten margin note — that's where the truth is. Weight informal channels higher than formal ones.
2. **The defense bar teaches people to avoid exactly these words** — which means when the words appear anyway, someone was too rushed, too angry, or too junior to have been trained. Maslon LLP's defense-side guidance for the Association of Corporate Counsel tells clients to avoid "defective," "fault," "unethical," "injury," "risk," "liability," "poor design," "what we did was wrong," "we screwed up," "it costs too much to fix," and "a malfunction", and to avoid racial, ethnic, religious, political, or gender slurs and refrain from using profanity. **Their avoid-list is your search list.** That is not a coincidence to be clever about — it is the single most efficient starting term bank in existence, published by the people trying to prevent you from finding these documents.

The practice of simply searching a production for profanity is long-established in litigation support, not a novelty: practitioners report that a search for a swear word "on a whim" resulted in locating a very important "hot document," and many keep standing term lists drawn from hot documents in prior cases. Some platforms support searching for tonal categories — "angry words" or "fearful words" or "frustrated words" — which is the same instinct, formalized.

---

## Tier A — Consciousness of guilt

The author knows something is wrong. Highest value per hit; rarest.

**Legal awareness in the mouth of a non-lawyer.** A warehouse supervisor who writes "jail" is telling you what he believed at the time. This is the user's own example and it's the right instinct — the words carry outsized weight precisely *because* the speaker had no professional reason to use them.

- jail, prison, indicted, criminal, felony, prosecuted, "go down for this"
- sue, sued, lawsuit, liable, liability, negligent, negligence, "against the law," illegal, unlawful, fraud
- **Why it lands:** a lay employee's use of legal vocabulary shows contemporaneous appreciation of risk. For gross negligence and exemplary damages, the whole fight is subjective awareness (in Texas, Tex. Civ. Prac. & Rem. Code § 41.001(11)(B): actual, subjective awareness of an extreme degree of risk plus conscious indifference). A defendant's own employee writing "someone is going to get killed" *is* that element, in their words.
- Watch the direction: "we could get sued" is Tier A. A lawyer writing "this creates litigation risk" is probably privileged and off-limits.

**Explicit admission.**
- "we screwed up," "we messed up," "our fault," "my fault," "that's on us," "we blew it," "we dropped the ball," "I knew this would happen," "I told them this would happen"
- "what we did was wrong," "shouldn't have," "never should have"

**Self-protection.**
- CYA, "cover our ass," "cover myself," "for the file," "papering this," "plausible deniability," "deniability," "on the record" / "off the record"
- **Why it lands:** protective language proves the author perceived exposure *at the time*, which dates knowledge.

---

## Tier B — Evasion and channel-switching

The highest-signal category in modern practice, and the most underused.

- "don't put this in writing," "not in writing," "nothing in writing"
- "call me," "let's discuss offline," "let's talk," "take this off email," "not on email," "pick up the phone," "better discussed verbally"
- "delete this," "delete after reading," "shred," "get rid of," "don't forward," "don't share," "keep this between us," "eyes only," "burn this"
- "use my personal," "my gmail," "text me," Signal, WhatsApp, Telegram, "my cell"
- Channel-switch *evidence*: a thread that stops mid-decision with "call me," then resumes days later with the decision already made.

**Why it lands, three ways at once:**
1. It's a consciousness-of-guilt admission on its face.
2. It's a **roadmap to the documents you don't have** — "use my personal email" means there is a personal account within the scope of discovery. That's a supplemental RFP, a 30(b)(6) topic, and possibly a motion.
3. It's a **preservation and spoliation flag.** "Delete this" during the retention period is a different lawsuit.

Maslon's guidance again supplies the pattern verbatim: don't document the instinct not to document. Their own example is a manager writing "If we are not comfortable including that in your goals for obvious reasons, let's make sure your team downstream does" — and their lesson is if it is "obvious" you should not be doing something, it is unwise to put it in writing. So search for the tell: **"for obvious reasons," "you know why," "as we discussed," "per our conversation," "as discussed offline."** The euphemism *is* the signal. `as discussed` following a decision with no documented discussion is a hole where a conversation used to be.

---

## Tier C — Notice and knowledge

Usually the element the case turns on. Rarely dramatic; almost always dispositive.

- **Repetition:** "again," "as I mentioned," "as I said," "I've told you," "third time," "keeps happening," "recurring," "ongoing," "still not fixed," "how many times"
- **Warning:** warned, cautioned, flagged, raised, escalated, "heads up," "red flag," "concern," "concerned," "worried"
- **Prior similar:** "last time," "same thing happened," "like the [X] incident," "history of," "known issue," "known problem," "chronic," "repeat"
- **Complaint traffic:** complaint, complained, grievance, "customer called," "another one"

**Why it lands:** repetition converts a mistake into a pattern, and a pattern into notice. "Again" is a small word doing enormous work — it means a prior instance exists, which means a prior document exists, which is a Pass 4 expansion *and* a Pass 5 negative-space question if that prior document wasn't produced.

Notice language also unlocks claims that aren't pled yet: prior similar incidents → negligent hiring/retention/supervision, direct corporate negligence, exemplary damages. See `issue-spotting.md`.

---

## Tier D — Cost-versus-safety tradeoff

The punitive damages document. The Pinto memo's descendants. Rare, enormous.

- "cheaper to," "costs too much," "not worth fixing," "not in the budget," "can't afford," "eat the cost," "eat the downtime"
- "take our chances," "risk it," "roll the dice," "acceptable," "acceptable losses," "cost of doing business," "cheaper than"
- "ship it," "ship it anyway," "good enough," "band-aid," "workaround," "temporary fix," "we'll deal with it later," "kick the can," "cut corners," "value engineer," "expedite"
- Any document putting a **dollar figure next to a hazard**: a repair quote in the same thread as a safety complaint, a downtime estimate next to an inspection failure.

**Why it lands:** it is the jury's story in the defendant's own handwriting. A company that computed the price of a life told the jury what it thinks. Search for the *juxtaposition*, not just the words — proximity of a cost term to a hazard term inside one document is the real query. (`scan_hot_terms.py` scores co-occurrence within a configurable window for exactly this reason.)

---

## Tier E — Emotional temperature

Cheap, noisy, and periodically spectacular. Run it — the expected value is positive even at a 95% false-positive rate, because the 5% is a trial exhibit.

- **Profanity**, full spectrum including l33t/masked forms (f\*ck, f-ing, sh!t, a\$\$). See the `profanity` block in the term bank.
- **Slurs and derogatory terms** — racial, ethnic, religious, gender, disability, age, national origin. Independently dispositive in employment and hostile-environment cases; devastating anywhere as character evidence of the enterprise. Handle with care: quote precisely and clinically, never gratuitously, and flag for the lawyer rather than reproducing at length.
- **Anger:** furious, livid, outraged, disgusted, unacceptable, ridiculous, absurd, insane, "are you kidding," "seriously?", "I can't believe," "what the hell," WTF
- **Alarm:** nightmare, disaster, catastrophe, "train wreck," "dumpster fire," "blowing up," "on fire," "we're screwed," "we're done," "God help us"
- **Typographic heat:** ALL-CAPS runs, `!!!`, `???`, `!?` — these are non-lexical and easy to miss. Scored separately.

**Why it lands:** anger defeats editing. The candid document and the angry document are usually the same document. Also: emotion marks *importance* — people don't get furious about immaterial things, so anger is a relevance detector even when the words themselves are useless.

---

## Tier F — Deviation from standard

The gap between what the manual says and what happened.

- policy, SOP, protocol, procedure, standard, spec, specification, requirement, "per the manual"
- waive, waiver, exception, override, "signed off," "approved anyway," "skip," "bypass," "shortcut," "work around," "not per spec," "out of tolerance," "out of spec"
- inspection, audit, finding, deficiency, non-conformance, "corrective action," CAPA, "root cause," "near miss," "close call," "incident report," "failed"
- training, certification, "not certified," "not trained," "qualified," "signed the wrong," "backdated"

**Why it lands:** the defendant wrote the standard. Their own rule supplies the duty; their own document supplies the breach. This is the cheapest breach evidence available and requires no expert to explain.

**Corollary:** the standard itself is a hot document *category*. Get the manual, the policy, the training curriculum — then search for departures.

---

## Tier G — Pretext and file-papering

Employment, insurance bad faith, wrongful termination.

- "document the file," "paper the file," "build a file," "we need a reason," "need documentation," "get something in writing on him," "start the paper trail," "put him on a PIP"
- Post-hoc timing: performance criticism first appearing *after* protected activity; a written warning created after the complaint but dated before it (metadata catches this; the text never will)
- "for the file," "just so it's documented," "make sure it's in there"
- Insurance: "reserve," "exposure," "we can't pay this," "find a reason," "IME," "look at the prior claims," "surveillance"

**Why it lands:** pretext is a timeline crime, not a word crime. The words above are the entry point; the **metadata is the proof** (Tier H). A performance memo whose text says March and whose `DateCreated` says July is the case.

---

## Tier H — Structural and metadata signals

**No text search finds these.** They're the most overlooked category and often the most valuable, because they're the signals the producing party's own review never had a reason to scrub.

**Continuity**
- **Bates gaps.** DEF-0001–0421, then DEF-0500. What lives at 0422–0499? Withheld without a log? Redacted volume? Clerical? You are entitled to an answer, and the answer is sometimes the case.
- Documents produced late, or only after a motion to compel — a supplemental volume is a confession of the search that should have happened first.

**Family integrity**
- Parent email produced, attachment missing (`BEGATTACH` populated, no corresponding document)
- Attachment produced with no parent — who sent it, and where's the cover?
- "See attached" with no attachment in the family
- Standalone leg of a thread: reply produced, original absent

**Time**
- All `DateCreated` values equal to the collection date → metadata was not preserved. EDRM's Production Guide flags this precisely: if the original metadata was not preserved the data produced may reflect the dates collected, or reviewed, as the creation or modification dates — which not only will be misleading, but may result in the failure to produce relevant data; raise questions about the entire collection, processing, and review process; and might lead to allegations of spoliation. Say that in the deficiency letter, in those terms.
- `DateLastModified` **during the litigation** on a document offered as contemporaneous
- A "contemporaneous" note whose metadata says it was authored months later
- Anything modified after the legal hold should have issued

**People**
- Distribution anomalies: why was the GC copied on a routine ops email? (Possible privilege claim to test — copying counsel doesn't create privilege.) Why the CEO? Escalation *is* the signal.
- BCC — someone was hiding a recipient from another recipient.
- A custodian whose production is one-sided: their sent mail exists, their received mail doesn't (or vice versa).
- A new name appearing repeatedly who is neither party nor witness → `issue-spotting.md`.

**Form**
- Spreadsheets produced as TIFF/PDF images with formulas stripped — the formula is often the fact. EDRM's example is on point: images of spreadsheets may not provide the information required to completely analyze the documents, and a court can order native re-production. Under Fed. R. Civ. P. 34(b)(2)(E)(ii), absent a specified form, ESI must be produced in a form or forms in which it is ordinarily maintained or in a reasonably usable form; Tex. R. Civ. P. 196.4 requires the requesting party to specify the form and the responding party to produce reasonably available data in that form or object.
- Redactions: over-broad, unlogged, or *revealing* (a redaction over a plainly non-privileged business term tells you what the term was worth hiding).
- Text produced without OCR on a scanned stack — unsearchable production is a deficiency, not a fact of life.

**Version drift** (the sleeper)
- Successive drafts of one document, all produced. **Diff them.** The sentence that existed in draft 2 and vanished from the final is the most valuable text in the production, and it comes with a built-in question: *who took it out, and why?*

**Privilege log**
- Read it as a document. Entries describing hot subject matter tell you what's behind the curtain and frame the in-camera fight. Overbroad logs, missing-element logs, and "business advice from counsel" entries are all challengeable — the `litigation-legal` privilege-log approach and the crime-fraud exception both live here.

---

## Tier I — Affirmative plaintiff signals

Tiers A–H mostly find the defendant's sins. These find your client's case.

- **Agency / scope of employment:** dispatch logs, timecards, GPS, schedules, "on the clock," "company vehicle," assignment records → defeats "he was on a frolic"
- **Control** (contractor-defense killer): "we told them how," instructions, checklists, uniforms, required training, right to fire, supervision, "our process"
- **Ratification / vice-principal:** approval by someone with authority *after* the fact → corporate exemplary damages
- **Causation:** maintenance history, prior repair orders, part numbers, recall notices, engineering change orders
- **Damages:** invoices, wage records, benefit statements, comparables, replacement costs, the plaintiff's own performance record pre-incident
- **Corroboration:** any third-party or contemporaneous document that matches the client's account — this is what survives the credibility fight
- **Insurance / indemnity:** certificates, additional-insured endorsements, indemnity agreements, tender letters, reservation-of-rights → new parties, real money, coverage leverage
- **Admissions in the wild:** post-incident emails, internal incident reports, safety-meeting minutes, "lessons learned," root-cause analyses (fight the subsequent-remedial-measures objection under Fed. R. Evid. 407 / Tex. R. Evid. 407(a) on a non-prohibited purpose — feasibility, control, impeachment — and note the route in the entry)

**Admissibility footnote worth internalizing:** in Texas state court, **the production itself does the authenticating work.** Tex. R. Civ. P. 193.7: "A party's production of a document in response to written discovery authenticates the document for use against that party in any pretrial proceeding or at trial" unless the producing party objects within ten days after actual notice of intended use. Federally, there's no equivalent rule — plan authentication through Fed. R. Evid. 901/902(11) or a stipulation. In both systems the defendant's own documents come in as opposing-party statements: Fed. R. Evid. 801(d)(2) / Tex. R. Evid. 801(e)(2). This is why a hot document from *their* production is worth more than the same fact from your own witness.

---

## The false-positive problem

Naive term hits are mostly garbage. The dominant failure mode of an automated sweep is a queue full of:

- **Boilerplate zones** — email footers ("this communication may contain confidential information… no liability is assumed"), legal disclaimers, T&C blocks, privacy policies. `liability`, `risk`, `confidential`, and `negligence` all live here innocently.
- **Signature blocks and letterhead** — firm names, titles.
- **Forwarded junk** — the joke email with profanity, the newsletter with "disaster."
- **Domain vocabulary** — in a construction case "failure" is a load-rating term; in an insurance case "liability" is a coverage line, not an admission. **In a case about a defective product, "defective" is in every non-hot document.** A term's value is inversely proportional to how ordinary it is *in this case's vocabulary*.
- **Legal files themselves** — pleadings, correspondence, and prior litigation records in the production light up every tier and mean nothing.

Countermeasures, in order of power:
1. **Zone suppression** — ignore hits in footers, disclaimers, and signature blocks (scripted).
2. **Author gate** — a hit from a decisionmaker or actor outranks the same hit from a mailing list, by a lot.
3. **Window gate** — hits inside the incident/decision window outrank hits outside it.
4. **Channel gate** — informal beats formal.
5. **Co-occurrence** — a cost term near a hazard term; a Tier B term near a case-specific term. Two weak signals colliding beat one strong signal alone.
6. **Case-vocabulary demotion** — automatically down-weight any universal term that appears in >20% of the corpus. If everyone says it, it isn't a tell.
7. **Sample before you trust.** Pull 25 random hits per rule and eyeball the precision. Log the rate. A rule below ~10% precision needs narrowing or retirement — record the decision so it's defensible later.

---

## Scoring

`scan_hot_terms.py` computes:

```
score = Σ(tier_weight × hits_capped) × author_mult × window_mult × channel_mult
        + cooccurrence_bonus + typographic_bonus
        − boilerplate_penalty − ubiquity_penalty
```

Defaults (tunable in `hot-terms.yaml`):

| Tier | Weight | Rationale |
|---|---|---|
| A Consciousness of guilt | 10 | rarest, highest |
| B Evasion / channel-switch | 9 | admission + roadmap + spoliation |
| D Cost vs. safety | 8 | punitive damages |
| G Pretext | 7 | needs metadata to confirm |
| C Notice / knowledge | 6 | usually the element |
| F Deviation | 5 | duty + breach, cheap |
| I Affirmative | 5 | case-in-chief |
| E Emotional | 3 | noisy but positive EV |

Multipliers: decisionmaker/actor author ×1.5; in-window ×1.5; informal channel ×1.3; forwarded-only ×0.5; boilerplate zone ×0.1.

**The score orders the queue. It never decides.** A score of 2 on a document a human recognizes as the whole case beats a score of 90 on a newsletter.

---

## The candor bias — why this bank cannot find what hurts you

**Read this before trusting any ranked queue.**

Every tier above detects one underlying thing: the author's guard was down. Anger, admission, evasion, the cost-benefit calculation said out loud. That is a real and powerful signal, and it has a systematic bias baked into it:

> **Candid documents are mostly the defendant's sins. The defendant's sins mostly help the plaintiff. So a heat-ranked queue is close to blind to the documents that hurt the plaintiff.**

Documents that hurt you are *sober*. The witness statement that says the other car changed lanes without signaling. The IME finding full range of motion. The prior claim. The gap in treatment. The surveillance log. The claim note recording that your client first reported no pain. None of these contain a single word from any tier above. They are calm, factual, professional, and devastating — and a heat score ranks them next to a parking receipt.

This was confirmed on a test corpus with a planted adverse document: a witness statement supporting comparative fault scored **5.0** against a hot document's **255**. Second from the bottom. The scoring was working exactly as designed, and it was exactly wrong.

**No amount of term tuning fixes this.** Heat is the wrong axis. You cannot detect the absence of temperature.

The fix is a second sweep on a different axis — `adverse_indicators` in the term bank, emitted as `adverse-queue.csv` — that finds documents by **topic and document type** and deliberately **refuses to rank them**:

- **Doc types** where adverse evidence lives by nature: witness/recorded statements, claim files, adjuster notes, activity logs, surveillance, IMEs, police reports, toxicology, phone records
- **Causation attacks**: pre-existing, degenerative, prior injury, gap in treatment, malingering, symptom magnification, no objective findings, returned to work
- **Comparative fault**: contributory, failed to yield, changed lanes, no time to react, assumed the risk, open and obvious, failure to mitigate
- **Credibility attacks**: inconsistent, changed his story, first reported, prior lawsuit, criminal history

Rules for that queue:
1. **Read all of it, not the top of it.** It's small. Finish it.
2. **Read it against the answer**, one affirmative defense at a time. The question is never "is this hot?" It's *"which defense does this feed, and how bad is it?"*
3. **A low heat score is not reassurance.** It's the point.
4. **Sort by date, never by score** — the other side will assemble it as a narrative, so read it as one.

The asymmetry is worth stating plainly, because it's what justifies spending scarce attorney attention on a queue with no exciting documents in it: a bad document found in review is a problem to *manage* — reframe it, contextualize it, price it into the demand, prepare the witness. The identical document surfacing for the first time at mediation, or in a summary-judgment reply, is a valuation event you don't control. Same document. Entirely different cost. The only variable is who found it first.

---

## Tuning per case

The universal bank is 60% of the value. The other 40% is case-specific and must be built by hand at Step 0:

- Party, custodian, and entity names — plus **nicknames, initials, and misspellings** (search `Waylon`, `Smithers`, `WS`, `W.S.` — not just `Waylon Smithers`)
- Product/model/part/lot/VIN/claim/policy/project numbers
- Internal jargon, system names, ticket prefixes, cost codes, plant/route/store identifiers
- The client's own name and how the enterprise referred to them — **including how they referred to the incident**. Organizations name their disasters. Find the internal nickname for the event ("the Tuesday thing," "the Frisco situation") and search that; it will surface candid traffic that "accident" never touches.
- Date anchors: the incident date, the decision date, the complaint date, the hold date, the filing date — ± windows around each
- Opposing counsel's and their expert's names — inadvertent production happens
- **The defendant's own vocabulary from their own documents.** After the first read of any policy manual or safety standard in the production, harvest its terms of art and add them. Their words find their documents.

Relativity's practitioners describe the mature version of this loop: take your existing hot documents and use them as seeds for conceptual expansion, so you find documents about the same idea even when the wording differs — "if the dispute is over a specific deal, contract, or product, a competitor's documents may not say the exact same thing, but the concepts are probably very similar". Without a concept engine, approximate it manually: after each hot doc, harvest its distinctive nouns and verbs and re-run the sweep with them. That's Pass 4 in a nutshell, and it compounds.
