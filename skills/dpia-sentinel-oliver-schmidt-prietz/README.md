# DPIA Sentinel — Deployment Guide

> 📄 **[View the interactive skill page →](https://oliverschmidtprietz.github.io/GDPR-DPIA-Sentinel/)**

## Overview

DPIA Sentinel helps a data protection lawyer, officer or compliance person with one question: **must we carry out a data protection impact assessment (Art. 35 GDPR), and can the processing go ahead as it is, or not yet?** It writes one traceable result that says what was checked, when, and on which source. It gives a **recommendation**; the decision is always the controller's.

### Three modes

| Mode | Use when | Gives |
|---|---|---|
| `question` | one legal question | a short answer (about one page) with source and pinpoint, and what the skill does not cover |
| `threshold` | "do I need an assessment?" | required / not required / open, with the basis for each step, the duties that follow and the open points |
| `full` | an assessment is required or wanted | the assessment (Art. 35(7)), a residual risk assessment in words, a recommendation, the decision record and a review date |

An existing assessment, an earlier result or an old data file is used as **starting material**: facts are taken from it and confirmed, not asked again.

### The result

One Markdown file: a short data head (YAML), then the recommendation and stops, the open points, the decision of the controller, the content of the mode, the sources (pinpoint, version, date read), what was not checked, and the technical check. The recommendation is one of four: *proceed*, *proceed with conditions*, *consult the authority before starting* (Art. 36), *redesign or abandon*. The skill never writes "approved" or "rejected". German request, German result; English request, English result.

### What it covers

- The scope gate (Arts. 2 and 3), the exception of Art. 35(10), the three cases of Art. 35(3), the nine criteria of WP 248 rev.01 and the national lists (the competent authority's list first, a stricter list of another state apart as a precaution).
- **National lists for 7 member states** (DE, FR, IE, BE, NL, IT, PL), each reproduced from the authority's published text with source, version and check date. For any other state the skill says "not reproduced here" and names the authority.
- **Germany: non-public bodies only.** For a German public body the skill says "not checked" and names the competent authority. In Germany it adds two checks: the duty to designate a data protection officer when an assessment is required (s. 38(1) sentence 2 BDSG), and works council co-determination (s. 87(1) no. 6 BetrVG), which does not depend on the assessment: it applies where a works council exists and the equipment is objectively suited to monitor behaviour or performance.
- Exemption lists (Art. 35(5)) are not reproduced; the skill points to the authority's official list.
- A 5×5 risk matrix as a working aid (a score decides nothing), a risk catalogue, and a residual risk assessment in words that names the measures it relies on.
- Art. 36 prior consultation: when, what to send, periods, powers of the authority.
- The AI Act as one switch (no examination of its own), and a hand-over to `toms-art32` for security measures.
- **Word as an export** of the Markdown result: the EDPB 2026 template (a consultation text, check for the final version) or the skill's own 12-section report.

### The check program

`validator/validate.py` reads the data head of the result and checks that it is **complete and consistent** (for example: a blocking open point but the status is not draft; a high risk that remains but the recommendation is to proceed; the officer advised against and the controller goes ahead without a reason). A clean run means *no findings in the data head*. It does not read the text below the head. **It does not check whether the law has been applied correctly and is no legal approval.** It also writes the head data as JSON for other skills.

## File Structure

```
dpia-sentinel/
├── SKILL.md                              # Main skill instructions (deploy this)
├── CHANGELOG.md                          # Version history
├── conformance.json                      # Portfolio standard conformance declaration
├── sources.lock.json                     # Every reference file: official source, check date, hash (or "own work")
├── evals/evals.json                      # Test cases
├── tests/                                # Tests of the check program
├── validator/                            # Check program (validate.py, dpia_validator/, fixtures/)
└── references/
    ├── result-format.md                  # The result format: data head, sections, example
    ├── dpia-result-schema.json           # Schema of the data head
    ├── intake.md                         # Facts to ask for, starting material, online research, hand-over
    ├── threshold-steps.md                # The law behind each threshold step
    ├── full-assessment.md                # Full mode: working order and the law behind it
    ├── legal-points.md                   # Legal points models often get wrong
    ├── consultation-art36.md             # Art. 36 prior consultation
    ├── edpb-criteria.md                  # The nine criteria of WP 248 rev.01
    ├── scoring.md                        # 5×5 matrix, residual risk assessment, recommendation
    ├── risk-catalog.md                   # Common risks by processing type
    ├── templates.md                      # Document types for the Word export
    ├── sources.md                        # Official sources
    ├── edpb-2026-template.md             # EDPB 2026 template, field by field
    ├── edpb-2026-explainer.md            # EDPB 2026 explainer, methodology
    ├── edpb-2026-population.md           # How to fill the EDPB template
    ├── edpb-2026-template-v1.docx        # EDPB 2026 template (the EDPB's own file)
    ├── dpia-custom-template-v1.docx      # Own 12-section report template
    ├── dpia-custom-population.md         # How to fill the own template
    ├── edpb-2026-custom-template-v1.docx # Unfinished draft, not used
    └── jurisdictions/                    # de-dsk, fr-cnil, ie-dpc, be-apd, nl-ap, it-garante, pl-uodo
```

## Deployment

### Claude.ai (User Skills)

1. Go to **Settings → Profile → Custom Skills** (or equivalent)
2. Upload the entire `dpia-sentinel/` folder
3. The skill triggers when you mention DPIA, DSFA, Art. 35 or Art. 36, or describe high-risk processing

### Claude Code

1. Copy the `dpia-sentinel/` folder to your skills directory:
   ```bash
   cp -r dpia-sentinel/ /path/to/your/skills/dpia-sentinel/
   ```
2. The check program needs [`uv`](https://docs.astral.sh/uv/) (it fetches `jsonschema` and `pyyaml` on the first run). Without it the skill says "technical check not run" and does not claim a pass.

## Usage

### Quick Start

Just describe your processing activity:

> "We're planning to deploy an AI system that scores job applicants based on their CVs
> and video interviews, used across Germany, France and the Netherlands.
> Do we need a DPIA, and can we go ahead?"

The skill asks for the missing facts (it never assumes them), runs the steps and writes the result file. To run the check program yourself, from the skill folder:

```bash
uv run validator/validate.py path/to/result.md --emit-json path/to/result.json
```

### Trigger Phrases

- "Do I need a DPIA?" / "DSFA" / "Datenschutz-Folgenabschätzung"
- "Art. 35" / "Art. 36" / "prior consultation" / "impact assessment"
- "We want to deploy AI for…" / "profiling" / "monitoring of employees"
- "Prepare the DPIA report" / "Word document"

## Regulatory Basis

| Document | Reference |
|----------|-----------|
| GDPR Articles 35 and 36 | Impact assessment and prior consultation |
| EDPB Guidelines WP 248 rev.01 | DPIA methodology and the nine criteria |
| EDPB DPIA Template and Explainer (2026) | Harmonised structure; consultation text, not yet final |
| EDPB Opinion 28/2024 | AI models and data protection |
| National authority Art. 35(4) lists | 7 member states; source, version and check date recorded per file in `sources.lock.json` |

## Version History

See [CHANGELOG.md](CHANGELOG.md) for full version history.

## License & Disclaimer

This skill provides structured guidance based on publicly available GDPR regulatory materials. It does not constitute legal advice. It gives a recommendation; the decision on the processing is always the controller's, and the data protection officer (Art. 35(2)) and qualified legal counsel should be involved. The included check program tests only that the result is complete and internally consistent. A run without findings does not mean the law has been applied correctly, and it is not a legal approval.

---

*Created by Oliver Schmidt-Prietz — OneZero Legal*
