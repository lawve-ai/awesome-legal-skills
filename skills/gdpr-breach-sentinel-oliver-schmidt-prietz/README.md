# Breach Sentinel — Deployment Guide

> 📄 **[View the interactive skill page →](https://oliverschmidtprietz.github.io/GDPR-Breach-Sentinel/)**

## Overview

Breach Sentinel helps a data protection lawyer, officer or manager with one situation: **something went wrong with personal data. Is it a breach, by when must the authority be told, must the people affected be told, and who decided what, when and why?** It writes one result file with a recommendation, the clock, the reasons and the open points. The controller decides; the skill proposes.

### Three modes

| Mode | Use when | Gives |
|---|---|---|
| `question` | one legal question ("must a processor tell the authority?") | a short answer with source and pinpoint |
| `emergency` | little time left, or thin facts | one page: the clock, what to do now, a provisional notification (Art. 33(4)), what is missing; the same legal test as `full`, no default scores |
| `full` | the normal case | the whole assessment: breach or not, role, awareness time, risk, authority, people, other regimes, the log |

The skill picks the mode from the request and says so. If an organisation is controller for some data and processor for other data, it writes two result files.

### The result

One Markdown file: a short data head (YAML), then the recommendation and the clock, next steps, open points, the decision of the controller, the assessment, the log (the record under Art. 33(5)), the sources (pinpoint and date read), what was not checked, and the technical check. German request, German result. Drafts of the notification, the letter to the people and internal notes are offered on top (`references/templates-*.md`).

### What it covers

- Art. 4(12), 33 and 34, the clock of 72 hours (weekends count), the processor's duty (Art. 33(2)), phased and late notification, the three Art. 34(3) exceptions, documentation, the fine under Art. 83(4)(a).
- The EDPB guidelines 9/2022 and the 18 examples of 01/2021, rebuilt from the official text. An example is an analogy, never a rule.
- The ENISA 2013 severity score as an **aid** that decides nothing.
- A **UK gate** (three questions on UK GDPR Art. 3; if it applies, a separate notification under UK GDPR Art. 33).
- **Germany, a small block:** BDSG ss. 41, 42(4), 43(4) and TKG s. 169. The competent state authority, portals and addresses are not given.
- Pointers, not assessments, for telecoms, NIS2, the Cyber Resilience Act, DORA, medical devices, trust services, the AI Act (Art. 73), contracts, insurers and works councils.

### The check program and the two calculators

`validator/validate.py` reads the **data head** of the result and checks that it is complete and consistent. A clean run means *no findings in the data head*. **It does not read the text below the head, does not check whether the law has been applied correctly and is no legal approval.** `scripts/deadline.py` counts the 72 hours in absolute hours (time zone, clock change) and `scripts/enisa.py` does the ENISA arithmetic. Without `uv` or Python the skill says "technical check not run" and does not claim a pass.

### Limits, said plainly

- **Reform proposal, not law:** the Digital Omnibus would extend the notification period; the Council has its mandate, negotiations have not started. 72 hours apply. The proposal text was not read.
- **Not checked:** UK guidance and the UK portal; the competent German authority and portals; whether a company can rely on BDSG ss. 42(4), 43(4); whether another regime applies in the case; the final EDPB breach template (its field map is the skill's own work, from a consultation draft); case law.
- The law was read in the official texts on 21 December 2026 (`references/legal-points.md`, with a note to check again after six months). Anything not read is marked "not checked", never filled in.

## File Structure

```
breach-sentinel/
├── SKILL.md                              # Main skill instructions (deploy this)
├── CHANGELOG.md                          # Version history
├── conformance.json                      # Portfolio standard conformance declaration
├── sources.lock.json                     # Every reference file: official source, check date, hash (or "own work")
├── evals/evals.json                      # Test cases
├── scripts/                              # deadline.py (72 hours), enisa.py (ENISA arithmetic)
├── tests/                                # Tests of the check program and the calculators
├── validator/                            # Check program (validate.py, breach_validator/, fixtures/)
└── references/
    ├── result-format.md                  # The result format: data head, sections, examples
    ├── breach-result-schema.json         # Schema of the data head
    ├── legal-points.md                   # Every legal point with pinpoint; what was not checked
    ├── edpb-cases.md                     # The 18 EDPB examples (outcome table first)
    ├── enisa-methodology.md              # The ENISA 2013 tables, own additions marked
    ├── art34-communication.md            # Telling the people: test, exceptions, how
    ├── parallel-regimes.md               # Other regimes: pointers
    ├── templates-authority.md            # Notification, follow-up, update (no breach), late reasons, processor notice
    ├── templates-people.md               # Letter and public notice to the people
    ├── templates-internal.md             # Notes to IT, staff and management
    ├── mitigation-playbook.md            # Action plan after the assessment
    ├── post-notification-tracking.md     # Keeping the case in order afterwards
    ├── strategic-advisory.md             # Advice beyond the assessment; reform status
    ├── edpb-template-evidence-file.md    # Field order of the EDPB breach template (consultation draft)
    └── web-research.md                   # Outside research: only with consent, official sites
```

## Deployment

### Claude.ai (User Skills)

1. Go to **Settings → Profile → Custom Skills** (or equivalent)
2. Upload the entire `breach-sentinel/` folder
3. The skill triggers when you mention a data breach, Art. 33 or 34, "Datenpanne", "Datenschutzverletzung" or "72 Stunden"

### Claude Code

1. Copy the `breach-sentinel/` folder to your skills directory:
   ```bash
   cp -r breach-sentinel/ /path/to/your/skills/breach-sentinel/
   ```
2. The check program needs [`uv`](https://docs.astral.sh/uv/) (it fetches `jsonschema` and `pyyaml` on the first run).

## Usage

### Quick Start

Just tell Claude what happened:

> "On Friday at 16:20 an employee sent a list with health data of 38 colleagues by e-mail
> to the wrong external address. We are a German company. What do we have to do, and by when?"

The skill asks only for the facts that are missing and matter, runs the clock, and writes the result file. To run the programs yourself, from the skill folder:

```bash
python3 scripts/deadline.py --aware "2026-12-18T17:40" --tz Europe/Berlin
uv run validator/validate.py path/to/result.md --emit-json path/to/result.json
```

### Trigger Phrases

- "Datenpanne" / "Datenschutzverletzung" / "data breach" / "ransomware"
- "Meldung nach Art. 33" / "72 Stunden" / "wrong e-mail recipient" / "lost laptop"
- "We are a processor and our customer's data was hit"

## Regulatory Basis

| Document | Reference |
|----------|-----------|
| GDPR Articles 4(12), 33, 34, 83(4)(a) | Breach, notification, communication, fine |
| EDPB Guidelines 9/2022 v2.0 | Personal data breach notification |
| EDPB Guidelines 01/2021 v2.0 | The 18 examples |
| ENISA, severity methodology, v1.0, December 2013 | An aid, not a legal test |
| Reg. 1182/71 | Counting periods |
| BDSG ss. 41, 42, 43; TKG s. 169 | Germany |
| UK GDPR Arts. 3, 33, 34 | The UK gate |
| NIS2 (Germany: BSIG ss. 28, 32), CRA Art. 14, DORA and Del. Reg. 2025/301, MDR Art. 87, eIDAS, AI Act and Reg. 2026/1744 | Pointers only |

Each file's source, check date and hash are in `sources.lock.json`.

## Version History

See [CHANGELOG.md](CHANGELOG.md) for full version history.

## License & Disclaimer

This skill provides structured guidance based on publicly available regulatory materials. It does not constitute legal advice. It gives a recommendation; the notification and the decision are always the controller's, and the data protection officer and qualified legal counsel should be involved. The included check program tests only that the data head of the result is complete and internally consistent. A run without findings does not mean the law has been applied correctly, and it is not a legal approval.

---

*Created by Oliver Schmidt-Prietz — OneZero Legal*
