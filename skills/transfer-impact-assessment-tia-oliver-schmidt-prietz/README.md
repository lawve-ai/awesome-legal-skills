# tia — Deployment Guide

> 📄 **[View the interactive skill page →](https://oliverschmidtprietz.github.io/GDPR-Transfer-Impact-Assessment/)**

## Overview

tia helps a data protection lawyer, officer or manager with one question: **may this personal data go to that country, on what basis, and what must be done first?** It writes one result file with a recommendation, stops, open points, the reasons and the sources, so that the exporter can later show what was checked, when and why. The exporter decides; the skill proposes.

### Two modes

| Mode | Use when | Gives |
|---|---|---|
| `question` | one legal question ("is the Brazil decision still valid?") | a short answer with source and pinpoint; no file |
| `assessment` | one transfer: one exporter, one importer, one country | the result file and a JSON copy of its head |

The skill picks the mode from the request and says so. Several transfers: one result file each and a short overview table in the chat.

### The path of an assessment

The first gate that answers the case decides:

1. **Is it a transfer?** The three criteria of EDPB Guidelines 05/2021. No: `no_transfer`, with the reason and the duties that stay.
2. **Adequacy decision for this country and this recipient?** From the list in `references/adequacy.json` (decision, scope in words, expiry, link). Yes: `adequacy`, short, no full assessment. For the US only a recipient on the Data Privacy Framework List; HR data only if the entry covers it.
3. **Is the recipient itself subject to the GDPR for this processing (Art. 3(2), or Art. 3(1) through an establishment in the EU)?** Always asked. It decides which Art. 46 tool fits; the standard contractual clauses of 2021/914 are not made for that case, and the skill says so.
4. **An Art. 46 tool:** `art46`, the full assessment: the transfer, the tool, the law and practice of the country as applied to this transfer, measures, review.
5. **No tool:** Art. 49, `art49`, read restrictively. For an ongoing transfer the skill advises against Art. 49(1)(b), (c) or (e) alone; a professional may decide otherwise and records a departure with name, reason and remaining risk.

### The result

One Markdown file with a short data head (YAML), then twelve sections in a fixed order: recommendation and stops, open points, decision of the exporter, the transfer, basis, law and practice (`art46` only), measures, what else to update (Art. 13(1)(f), 14(1)(f), 15(2), 30, 28(3)(a), 49(6)), review, sources, not checked, technical check. German request, German result. The recommendation is `proceed`, `proceed_with_conditions`, `redesign`, `do_not_transfer`, `not_applicable` or `open`; never "approved".

**A JSON file beside it, in every run.** The check program writes the head as JSON (`--emit-json`), so another program can read the result. It is made from the head, never by hand, so the two cannot differ. The old JSON hand-over file for the record of processing is gone; `ropa` files its own entry.

### What it covers

- Chapter V (Arts 44 to 49), the SCCs of Decision 2021/914 (old sets ended on 27 December 2022), BCR, adequacy decisions of the list (the list was read on 21 December 2026; Brazil is on it).
- EDPB Recommendations 01/2020 (the outcomes of the assessment: nothing impinges, no reason to believe, measures needed, no measure works), 02/2020 (essential guarantees as the yardstick), Guidelines 05/2021 and 2/2018.
- **The US in detail:** what the Commission found in Decision (EU) 2023/1795 on access by public authorities (Section 702 FISA, Executive Order 12333 and 14086, the redress mechanism with the Data Protection Review Court, oversight), by recital number, as the Commission's findings and not as a rating.
- Country sheets (`references/countries/`) for the US, the UK, Brazil, India, China, Russia, Singapore, Türkiye, the UAE, Australia and South Africa; a guide for any other country. A sheet describes what the official texts say. It never says that a tool is effective.

### The check program

`validator/validate.py` reads the **data head** and checks that it is complete and consistent: an adequacy decision of another country or one that has expired, a recipient out of scope, SCCs for an importer under the GDPR without a recorded departure, a set other than 2021/914, Art. 49(1)(b) for an ongoing transfer without a departure, `proceed_with_conditions` without a stop, a recommendation to proceed while the basis is still open or where no measure works, a module that does not fit the roles, a decision against the recommendation without a reason, and more (all rules in `validator/README.md`). A clean run means *no findings in the data head*. **It does not read the text below the head, does not check whether the law was applied correctly, and is no legal approval.** The program also writes the portfolio core artefact for other skills; a decision of the exporter that goes against a recommendation to proceed counts, and conditions, stops and measures not in place are passed on, never dropped. Files built to break a reader (a YAML that refers to itself, extreme nesting, huge numbers) get a clear message, not a crash. Without `uv` or Python the skill says "technical check not run".

### Limits, said plainly

- **Not checked** where a sheet says so: for example the Indian Information Technology Act section 69 and the 2009 interception rules (the official texts could not be opened), the texts of Executive Order 14086 and of FISA themselves (only the Commission's description was read), and the later Munich order of 1 July 2026.
- **Open in the US:** the appeal C-703/25 P against the General Court's judgment, the Supreme Court judgment in Trump v. Slaughter and the EDPB letter on it, and the status of Section 702. The sheet says "check on the day".
- The law was read in the official texts on 21 December 2026 (`references/legal-points.md`, with a note to check again after six months). Anything not read is marked "not checked", never filled in.

## File Structure

```
tia/
├── SKILL.md                              # Main skill instructions (deploy this)
├── CHANGELOG.md                          # Version history
├── README.md                             # This file
├── conformance.json                      # Portfolio standard conformance declaration
├── sources.lock.json                     # Every reference file: official source, check date, hash (or "own work")
├── evals/evals.json                      # Test cases
├── tests/                                # Tests of the check program, the lock and the evals
├── validator/                            # Check program (validate.py, tia_validator/, fixtures/)
└── references/
    ├── result-format.md                  # The result format: data head, sections, examples
    ├── tia-result-schema.json            # Schema of the data head
    ├── legal-points.md                   # Every legal point with pinpoint; what was not checked
    ├── adequacy.json                     # The adequacy list: decision, scope, expiry, link, date checked
    ├── transfer-qualification.md         # Gate 1: the three criteria, examples
    ├── assessment-steps.md               # The six steps, the outcomes, the detailed report
    ├── sccs-and-tools.md                 # SCCs 2021/914, importer under the GDPR, BCR, other tools
    ├── art49.md                          # Derogations, ongoing transfers, the Munich order
    ├── measures.md                       # Measures, data in the clear (use cases 6 and 7)
    ├── web-research.md                   # Outside research: only with consent, official sites
    ├── word-export.md                    # A Word file on request
    └── countries/                        # One sheet per country, generic.md for the rest
```

## Deployment

### Claude.ai (User Skills)

1. Go to **Settings → Profile → Custom Skills** (or equivalent)
2. Upload the entire `tia/` folder
3. The skill triggers on "TIA", "Transfer Impact Assessment", "Schrems II", "SCC", "Standardvertragsklauseln", "Drittlandübermittlung", "Data Privacy Framework", "Angemessenheitsbeschluss", "Art. 49", "cloud outside the EU" or "remote access from India"

### Claude Code

1. Copy the `tia/` folder to your skills directory:
   ```bash
   cp -r tia/ /path/to/your/skills/tia/
   ```
2. The check program needs [`uv`](https://docs.astral.sh/uv/) (it fetches `jsonschema` and `pyyaml` on the first run).

## Usage

### Quick Start

> "Wir wollen den Support-Zugriff eines Dienstleisters in Indien auf unsere Kundendaten freischalten, im Klartext. Wir haben SCCs Modul 2 unterschrieben. Dürfen wir?"

The skill asks the missing facts in one round, writes the result file and the JSON file, and ends with the next steps. To run the check yourself, from the skill folder:

```bash
uv run validator/validate.py path/to/tia-result-2026-12-21-name.md --emit-json path/to/tia-result-2026-12-21-name.json
```

### Trigger Phrases

- "TIA" / "Transfer Impact Assessment" / "Schrems II" / "third country" / "Drittlandübermittlung"
- "SCCs" / "Standardvertragsklauseln" / "Data Privacy Framework" / "Angemessenheitsbeschluss" / "Art. 49"
- "cloud outside the EU" / "remote access from India" / "Übermittlung in die USA"

## Regulatory Basis

| Document | Reference |
|----------|-----------|
| GDPR Chapter V | Arts 44 to 49; Arts 13 to 15, 28, 30 for the duties around a transfer |
| Implementing Decision (EU) 2021/914 | Standard contractual clauses |
| Implementing Decision (EU) 2023/1795 | EU-US Data Privacy Framework (read in full) |
| Implementing Decisions (EU) 2021/1772 and of 19 December 2025; 2026/179 | United Kingdom; Brazil |
| EDPB Recommendations 01/2020 and 02/2020 | Supplementary measures; essential guarantees |
| EDPB Guidelines 05/2021 and 2/2018 | Transfer qualification; derogations |
| EDPB information note on the US decision (July 2023) | US safeguards whatever the tool |
| OLG München, 21 U 3882/25 e (order of 11 May 2026) | Art. 49(1)(b), a tentative contrary view |

Each file's source, check date and hash are in `sources.lock.json`.

## Version History

See [CHANGELOG.md](CHANGELOG.md) for full version history.

## License & Disclaimer

AGPL-3.0. See repository LICENSE.

**This skill provides structured GDPR Chapter V guidance based on the official texts and EDPB documents. It is not legal advice. It gives a recommendation; the decision is always the exporter's, and the data protection officer and qualified legal counsel should be involved. The country sheets describe what the official texts say on the date read; verify current status before formal use. The included check program tests only that the data head of the result is complete and internally consistent. A run without findings does not mean the law has been applied correctly, and it is not a legal approval.**

---

*Created by Oliver Schmidt-Prietz — OneZero Legal*
