# `bearstone-med-chrono` — real interface

## Contents

- [Scripts](#scripts)
- [Environment variables](#environment-variables)
- [Input contract](#input-contract)
- [Output contract](#output-contract)
- [How it works, in one paragraph](#how-it-works-in-one-paragraph)
- [Cost](#cost)
- [The eight ways it silently produces an incomplete or wrong chronology](#the-eight-ways-it-silently-produces-an-incomplete-or-wrong-chronology)
- [Operating notes](#operating-notes)


Repo: the firm's private `bearstone-med-chrono` repository (not distributed with this plugin)
TypeScript, ESM, **Node >= 22**. Extraction runs through the Anthropic Messages API with forced tool
use; results are validated with Zod. Documented against the repo as of 2026-07-25 — re-read
`src/config.ts` and `package.json` if behavior surprises you.

## Scripts

| Command | What it does |
|---|---|
| `npm install` | First run only. |
| `npm run sample` | Sets `USE_SAMPLE=true` and runs on `fixtures/sample-record.txt`. Synthetic, no PHI. Use to smoke-test credentials and to see the output shape. |
| `npm run dev` | Runs the real pipeline on `INPUT_DIR` (via `tsx src/index.ts`). This is the normal case command. |
| `npm run build` | `tsc` compile to check the project builds. |
| `npm run typecheck` | Type check without emitting. |

Setup is `cp .env.example .env`, then fill in the backend. There is no CLI flag layer — **everything
is configured through environment variables**, so per-case switches are edits to `.env` or a
per-invocation env prefix.

## Environment variables

| Var | Default | Meaning |
|---|---|---|
| `USE_BEDROCK` | `false` | Route inference through Amazon Bedrock (`AnthropicBedrock`) instead of the first-party API. **Set `true` for real client records.** |
| `ANTHROPIC_API_KEY` | — | Required when `USE_BEDROCK` is false; the client throws on startup if it is missing. |
| `ANTHROPIC_MODEL` | `claude-sonnet-4-6` | Extraction model. Use an Opus model for hard handwriting and imaging. |
| `AWS_REGION` | `us-east-1` | Bedrock region. |
| `INPUT_DIR` | `input` | Where the case's records live. |
| `GAP_DAYS` | `45` | Treatment-gap threshold, in days. |
| `USE_SAMPLE` | `false` | Read `fixtures/` instead of `INPUT_DIR`. |

Booleans accept `1|true|yes|on` (case-insensitive). `resolveModel()` adds or strips the `anthropic.`
prefix automatically depending on the backend, so the same model id works either way.

**PHI routing is the one setting that is not a preference.** `USE_BEDROCK=true` keeps inference inside
the firm's AWS account and region. Make the data-retention decision for the account *before* the first
real run, not after.

## Input contract

Accepted extensions: `.pdf`, `.png`, `.jpg`/`.jpeg`, `.gif`, `.webp`, `.txt`, `.md`. Anything else in
the directory is silently ignored — including `.tif`/`.tiff`, which records vendors still ship.
Convert those first.

The directory is read **flat**. Subdirectories are not walked, so a per-provider folder tree produces
zero files and the run reports "no records found."

PDFs and images are sent as base64 document/image blocks. Text files are inlined **truncated to the
first 60,000 characters** with no warning.

## Output contract

Written to `out/run-<ISO timestamp>/` under the current working directory:

- **`chronology.md`** — header block (date range, encounter count, significant count, undated count,
  gap count, total specials), a standing AI-draft warning, a provider billing table, then the
  timeline. Significant events are starred; a gap prints as a callout **immediately before the
  encounter that ends the gap**, worded "Treatment gap: N days before the next visit."
- **`events.csv`** — `date, type, provider, summary, diagnoses, procedures, significant, gapDays,
  gapFlag, sourceFile`.
- **`bills.csv`** — `provider, dateOfService, description, amount, sourceFile`.

`out/` and `input/` are gitignored. Never commit either.

## How it works, in one paragraph

`src/index.ts` lists the source directory, and for each file calls `extractDocument()`
(`src/extract.ts`), which sends one Messages request per file with `tool_choice` forced to the
`record_medical_document` tool, `max_tokens: 4096`, and thinking disabled. The tool input is parsed
through the Zod `DocSchema` into `{documentType, primaryProvider, events[], bills[]}`.
`buildChronology()` (`src/chronology.ts`) flattens every event with its source file, sorts dated
events ascending and pushes undated events to the end, computes `gapDays` between consecutive **dated**
events and sets `gapFlag` when the interval is **strictly greater than** `GAP_DAYS`, then sums bill
amounts overall and per provider. `writeReport()` (`src/report.ts`) emits the three files.

## Cost

`src/index.ts` prints a per-run token count and an estimated dollar figure from a small hardcoded
price table keyed on `claude-opus-4-8`, `claude-sonnet-4-6`, and `claude-haiku-4-5`. **Any other model
id prices at $0.00** — the cost line is then meaningless, not free. Cost scales with pages, because
every page of every PDF is vision input.

## The eight ways it silently produces an incomplete or wrong chronology

Check each of these on every run. Most are invisible in `chronology.md`.

1. **Skipped failures.** A file whose extraction throws is logged `[extract] <file> FAILED: …` and the
   run *continues*. The report never mentions it. Count the `[extract]` success lines against the file
   count in `input/` before trusting anything.
2. **Token-ceiling truncation.** `max_tokens` is 4096. A 400-page hospital admission with dozens of
   encounters can exhaust the budget mid-JSON; the tool input is then unparseable and the file fails
   per (1). Split large PDFs by episode of care and re-run.
3. **Text truncation at 60,000 characters.** Only for `.txt`/`.md` inputs, and completely silent.
4. **No cross-file deduplication.** The same encounter produced twice — the provider's own production
   plus the defendant's subpoena return — yields two timeline entries, and its charges are counted
   twice in `totalSpecials`. Deduplicate by (date, provider, charge) during QA.
5. **Undated encounters fall out of the arithmetic.** They sort to the bottom, never receive
   `gapDays`, and are excluded from the reported date range. An entire episode can sit below the
   timeline, unnoticed, while the gap math above it silently overstates continuity.
6. **`totalSpecials` is a sum of *charges*.** There is no adjusted or paid field anywhere in the
   schema. This number is not the recoverable figure under Texas law — see
   `billing-and-damages.md`.
7. **Gap arithmetic is encounter-to-encounter, not treatment-to-treatment.** A single records review,
   a refill, or a no-charge phone note extracted as an "encounter" resets the clock and erases a real
   gap. Conversely a genuine course of prescribed home exercise reads as a gap.
8. **No page or Bates citation.** The only provenance is `sourceFile`. Nothing in the output can be
   cited to a page, so the attorney verification pass has to map each entry back by hand. Build the
   page reference into the verification worksheet, not afterwards.

## Operating notes

- **Run from the repo root.** Both `INPUT_DIR` and `out/` resolve from `process.cwd()`.
- **`INPUT_DIR` must be a relative path.** It is joined to the current working directory, and Node's
  `path.join` does not treat an absolute second segment specially on Windows — `INPUT_DIR=D:\cases\smith`
  becomes `C:\...\bearstone-med-chrono\D:\cases\smith` and the run fails with "cannot read". Use
  `INPUT_DIR=input/smith-2026`.
- **One case per run.** There is no case-id concept; the run folder is a timestamp. Rename the run
  folder to the matter immediately, or file the outputs to the matter in Backdocket (see the
  `backdocket` skill) so the run is attributable a year from now.
- **Re-run cost is real.** Prefer fixing one bad file and re-running that file's directory to
  re-running a 3,000-page production.
- The pipeline is deliberately additive — the sensible extensions (per-page citations, a damages
  export, feeding a demand drafter) are listed in the repo's `CLAUDE.md`. Do not bolt legal logic into
  the tool; the legal layer lives in this skill.
