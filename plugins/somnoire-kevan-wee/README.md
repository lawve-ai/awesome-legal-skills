# Somnoire

A legal engineering stack for coding agents. It turns a rough request into a precise legal instruction, chooses a method, calls specialist skills in the right order, records what was checked, and stops where a lawyer must decide.

[![Watch the 60 second video](https://kevanwee.github.io/somnoire/tour.jpg)](https://kevanwee.github.io/somnoire/tour.mp4)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://kevanwee.github.io/somnoire/diagrams/stack-dark.svg">
  <img alt="Animated walkthrough from a request to the lawyer's decision" src="https://kevanwee.github.io/somnoire/diagrams/stack-light.svg">
</picture>

### How a request is routed

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://kevanwee.github.io/somnoire/diagrams/routing-dark.svg">
  <img alt="Animated walkthrough of how a workflow is chosen and what stops the work" src="https://kevanwee.github.io/somnoire/diagrams/routing-light.svg">
</picture>

## Use it

Start with one of these:

- **`frame-request`** rewrites a rough request. It identifies the jurisdiction, corrects the legal terms and adds the sources and checks the work needs.
- **`matter`** runs work with several steps. It chooses one of eighteen workflows and uses the other skills as needed.

```text
/somnoire:frame-request ex staff took our client list and joined a competitor. can we sue and get discovery? singapore
```

```text
/somnoire:matter Review the attached services agreement for us as customer against our SaaS playbook. Singapore law. We sign on Friday.
```

Type the command. A plain request such as "review this contract" does not reliably start `matter`, because a specialist skill may answer first.

## Install

| Host | Install |
|---|---|
| Claude Code | `/plugin marketplace add kevanwee/somnoire`<br>`/plugin install somnoire@somnoire` |
| OpenAI Codex | `codex plugin marketplace add kevanwee/somnoire`<br>`codex plugin add somnoire@somnoire` |
| GitHub Copilot CLI | `copilot plugin marketplace add kevanwee/somnoire`<br>`copilot plugin install somnoire@somnoire` |
| Cursor and others | `npx skills add kevanwee/somnoire` |

The commands in this README are for Claude Code. In Codex, type `$` and choose the skill instead of `/somnoire:`.

In Claude Code, that one install also brings in all eighteen component plugins, at fixed commits, the commands they run, and a browser for reading Singapore legislation. A command takes a few seconds to set itself up the first time it is used. It is kept in `~/.somnoire/commands/`, apart from your own Python packages. This needs a current version of Claude Code. If you installed Somnoire before version 0.4.1, uninstall it and install it again.

In Codex and Copilot, install the components your work needs from the same marketplace, for example `word-redline@somnoire`. Several also need a command installed with pip there. To see what a workflow uses and what is missing:

```sh
python skills/matter/scripts/matter.py tools contract-review
```

The scripts and commands need Python 3.11 or later.

## Skills

| Skill | Use it to |
|---|---|
| `frame-request` | Turn a rough request into a precise legal instruction |
| `matter` | Run legal work from instruction to hand-over |
| `challenge` | Test finished work by trying to prove it wrong |
| `alternatives` | Compare different structures, arguments or strategies |
| `document-set` | Divide a large collection between reviewers with full coverage |
| `knock-on` | Trace what a change affects elsewhere |
| `trace-position` | Explain from the record why wording is as it is |
| `matter-plan` | Design a method for work no workflow covers |
| `visual-brief` | Show a finished analysis as a page with issues, comparison tables, decision diagrams and timelines |
| `plain-language` | Clarify writing without changing its legal effect |
| `lessons` | Review the whole chat for corrections and preferences, and save the ones you approve |
| `stack-guide` | Choose a skill or fix the setup |

## Your own workflows and house style

Save your own workflows as Markdown files in `~/.somnoire/workflows/`. `matter` looks there first. Ask it to "save this as my own workflow", or write the file yourself using [this format](skills/matter/references/own-workflows.md).

`lessons` saves approved writing preferences in `~/.somnoire/house-style.md`, which `matter` reads at the start of each task. Client names and facts are kept out of both.

## Incoming requests

```text
/somnoire:matter Sort the requests in inbox.md. We are the in-house legal team, Singapore.
```

Paste the messages or name a file. `matter` uses [your intake rules](skills/matter/references/intake-rules.md) to choose the type, owner and route, drafts the questions to send back, and keeps a register of what is open. Save your own copy of the rules as `~/.somnoire/intake-rules.md`.

It works when you run it. It does not watch a mailbox or chat channel, and it sends nothing.

## Tracked changes in Word

```text
/somnoire:matter received.docx is the other side's mark-up of sent.docx. We are the customer. What did they change?
```

With the [`word-redline`](https://github.com/kevanwee/word-redline) component, `matter` puts agreed edits into a copy of the Word file as tracked changes and comments, under the name you choose. When a mark-up comes back, it lists every change, groups them into positions and shows that none is left out. If you give it the version you sent, it also finds changes made without tracking.

## Many contracts at once

```text
/somnoire:matter Make a spreadsheet of governing law, our liability cap and the non-renewal notice for every contract in this folder.
```

The [`tabular-review`](https://github.com/kevanwee/tabular-review) component gives one row for each document, one column for each question, and the exact words and clause behind every answer. [`playbook-as-code`](https://github.com/kevanwee/playbook-as-code) can also draft a negotiation playbook from contracts you have signed. It shows what you accepted before and leaves the limits you would refuse for you to decide.

## Singapore legislation

Singapore Statutes Online opens in a browser but refuses other download tools. In Claude Code, the research component sets up a browser for this. It uses Microsoft's [Playwright](https://github.com/microsoft/playwright-mcp) with Google Chrome, or with Microsoft Edge if Chrome is not installed, and needs Node.js 20 or later. The browser keeps no history or sign-ins between sessions. The skill opens only the provisions a question needs, at reading pace, and stops if the site refuses. You can turn the browser off in `/mcp`.

In other hosts, connect a browser tool yourself. Without one, the skill uses other sources and tells you which provisions to check.

## Employment and company work

The employment and corporate workflows use two plugins from Anthropic's [claude-for-legal](https://github.com/anthropics/claude-for-legal). Each asks for 10 to 15 minutes of setup the first time. Without them, `matter` follows its own steps and says so.

```text
/plugin marketplace add anthropics/claude-for-legal
/plugin install employment-legal@claude-for-legal
/plugin install corporate-legal@claude-for-legal
```

## Controls

- **Evidence.** Findings carry exact quotations. Law carries an authority that was opened.
- **Record.** `matter.py` stores the hash of each source and checked document. If a file changes, its earlier checks no longer count.
- **Authority.** Sending, filing, signing and conceding wait for a lawyer.
- **Disclosure.** Skipped checks appear in the hand-over.

`matter.py ready` shows that the required checks were recorded and are current. It does not show that the legal work is correct. Every result is a draft for a qualified lawyer, not legal advice.

## Documentation

- [Website](https://kevanwee.github.io/somnoire/) and [visual guide](https://kevanwee.github.io/somnoire/guide.html): animated routes, diagrams and searchable tables
- [Design](https://github.com/kevanwee/somnoire/blob/main/docs/design.md): how the parts fit and why
- [Component map](https://github.com/kevanwee/somnoire/blob/main/docs/component-map.md): the specialist skills, where each fits, overlaps and gaps
- [Test results](https://github.com/kevanwee/somnoire/blob/main/docs/test-results.md): test runs and their results

## Development

```sh
python -m pip install -r requirements-dev.txt
python -m tools.check
```

The cases in [evals](evals) test the skills on synthetic requests with `claude plugin eval .`. Each run uses your Claude plan.

## Licence

[MIT](LICENSE). Component plugins have their own licences.

Music in the video: Sascha Ende, [ende.app](https://ende.app) (CC BY 4.0).
