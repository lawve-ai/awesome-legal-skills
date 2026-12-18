# Law Firm Skills by Sam Mollaei

Practical AI workflows for lawyers and law firm owners.

Review the morning's priorities, turn meetings into completed work, evaluate
ideas, document handoffs, and plan the firm's growth. These 23 skills give an
AI assistant a repeatable method, clear approval boundaries, and a standard
for checking whether the work is actually done.

Created and adapted by [Sam Mollaei](https://github.com/sammollaei).
Free to use, modify, and share commercially under the [MIT License](LICENSE),
with [upstream attribution](THIRD_PARTY_NOTICES.md) preserved.

Output is AI-generated and is not legal advice. A licensed attorney must review it before anyone relies on it.

Published by Sam Mollaei. Law Firm Skills is not a law firm and doesn't provide legal services.

## Start here

Visit the [quick-start website](https://lawfirmskills.com/) for
a simple catalog, a fictional first example, and installation choices. The
collection includes 23 substantive workflows plus an optional law-firm-setup skill.

For the script-free Claude edition, follow the [pinned installation steps](docs/installation.md#install-the-pinned-claude-directory-edition-from-github).

## Install the Claude Code plugin

Run these inside Claude Code:

```text
/plugin marketplace add sammollaei/law-firm-skills
/plugin install law-firm-skills@sam-mollaei
```

Restart, then use `/law-firm-skills:law-firm-setup` or `/law-firm-skills:morning`.
The namespace distinguishes the plugin from a personal skill with the same name.
These commands use this repository's marketplace; directory approval is separate.

The release also includes a root-manifest plugin ZIP for OpenAI's publisher flow.
Listed in the [Claude plugin directory](https://claude.ai/plugins/id/a10bbf08-96a3-4bcc-8512-114e1d37376e%40anthropic-plugin-directory) (community listing, v0.5.8, December 15, 2026).
Listed in the [ChatGPT plugin directory](https://chatgpt.com/plugins/plugins_6ad1533246a0819190283c8bc840e288) (v0.5.3, December 17, 2026).
See [compatibility](docs/compatibility.md) for what was tested.

## Install individual skills in a project

With Node.js 22.20+ installed, open a terminal in the project where you use
Claude Code or Codex and run this tested, version-pinned installer:

```sh
npx --yes skills@1.7.2 add sammollaei/law-firm-skills --skill morning --agent claude-code codex --copy
```

Choose only the host you use if preferred. Restart that host in the same project,
then run `/morning` in Claude Code or `$morning` in Codex. For all workflows plus law-firm-setup,
use the command in [installation](docs/installation.md#one-command-install) that names all 24 skills,
or send `set up https://lawfirmskills.com/SKILL.md` to your agent. Do not use the `'*'` wildcard:
it also installs the site's setup file as a skill. Review any overwrite
prompt if you already have a skill with the same name.

Start with the [fictional morning test](docs/installation.md#test-morning).
Your own approved connectors are needed for live inbox or business-system work.
For ZIP downloads, other platforms, and troubleshooting, see
[installation](docs/installation.md). [Test results](docs/compatibility.md)
separate successful installation from workflow quality and untested integrations.

## Try one

Start with [decide](skills/decide/README.md). It can work from a question and
supplied facts without connecting an inbox or business system:

> Use the decide skill. Our fictional two-lawyer firm can improve appointment
> reminders or replace its intake software this month. Missed appointments are
> the main measured problem; the current software already supports reminders.
> Compare the choices, recommend a first move, and say what would change it.

Choose a skill below, then follow [installation](docs/installation.md).
Every folder includes its instructions, a concrete example, requirements, and
license. Install only what you need. Short names can collide with existing
skills, so check before copying or replacing a folder.

## The collection

| Skill | What it helps you do |
|---|---|
| [ship-or-kill](skills/ship-or-kill/README.md) | Choose which projects to continue, pause or stop using a 90-day review of measured outcomes and current recommendations. |
| [fix](skills/fix/README.md) | Audit a defined project or internal process, verify defects, repair authorized reversible issues and rank the rest for a decision. |
| [weekend](skills/weekend/README.md) | Choose one operational bottleneck for a focused weekend review, check the evidence and prepare a Monday decision brief. |
| [learn-from-the-best](skills/learn-from-the-best/README.md) | Study documented examples of one practice, compare them with the current workflow and propose up to three measurable improvements. |
| [handoff](skills/handoff/README.md) | Give the next session a brief with verified progress and one next action. |
| [morning](skills/morning/README.md) | Review inboxes, messages, tasks, and metrics; finish authorized work and surface owner decisions. |
| [watch](skills/watch/README.md) | Evaluate training videos and demos using transcripts and visual evidence. |
| [verify](skills/verify/README.md) | Check claims against evidence and seek an authorized independent review. |
| [law-firm-build](skills/law-firm-build/README.md) | Turn an idea into an approved specification, then build and verify it. |
| [next](skills/next/README.md) | Choose the next worthwhile action, or decide to wait or stop. |
| [link-review](skills/link-review/README.md) | Decide which articles, tools, posts, and repositories deserve attention. |
| [meeting-prep](skills/meeting-prep/README.md) | Prepare a short brief with verified commitments and decisions to obtain. |
| [meeting](skills/meeting/README.md) | Extract decisions and commitments, reconcile prior work, and execute approved actions. |
| [friday](skills/friday/README.md) | Turn saved resources into a weekly report of useful ideas. |
| [todoist](skills/todoist/README.md) | Work selected tasks, verify completion, and preserve deadlines and recurrence. |
| [blind-spot](skills/blind-spot/README.md) | Find the constraint or assumption preventing progress toward a goal. |
| [decide](skills/decide/README.md) | Compare options fairly and explain the evidence behind a recommendation. |
| [evaluate-team](skills/evaluate-team/README.md) | Count work by role, with no person's name, or note what to change on one piece of work. |
| [email](skills/email/README.md) | Do the authorized work behind an email and prepare a verified response. |
| [profit-plan](skills/profit-plan/README.md) | Separate accounting profit, collected fees, and matter-cohort economics. |
| [follow-up](skills/follow-up/README.md) | Check agreed work and prepare the specific follow-up still needed. |
| [scale-plan](skills/scale-plan/README.md) | Model growth against delivery capacity, cash timing, and owner workload. |
| [playbook](skills/playbook/README.md) | Turn an established process into an SOP with clear exceptions and proof of completion. |

## Choose your platform

The source uses the portable [Agent Skills format](https://agentskills.io/specification).
Setup guides cover Claude Code, Codex, Grok Bot, Grok Build, Cursor, Gemini CLI,
GitHub Copilot, and OpenClaw. Other chat assistants can use the instructions
with supplied inputs. See the [compatibility matrix](docs/compatibility.md) for
the difference between documented setup, local packaging checks, and live testing.

Skills do not create connectors or grant account access. Work involving mail,
tasks, calendars, financial records, or video depends on the host's approved
tools and the access you choose. Without them, the assistant can review supplied
material and must disclose what it could not verify. The watch skill includes
a portable review workflow; a video download/transcription runtime is not bundled.

Only profit-plan and scale-plan include executable helpers. They use Node.js
built-ins, read a supplied JSON file, print calculations, and make no network
calls or writes. Their examples are fictional, not business benchmarks.
The verify workflow
uses an approved evidence packet and a separate reviewer; no automatic provider
launcher or repository-reading agent is bundled.

This plugin declares no MCP servers. With your authorization, workflows may use
your host's existing tools to read sources, write workspace files, update connected
systems, or send approved communications. Those tools and providers handle their
own data; the collection has no author-operated data service. Local calculator
helpers run in the host's permitted execution environment, outside MCP servers.

[Privacy](https://lawfirmskills.com/privacy.html) |
[Support](https://lawfirmskills.com/support.html) |
[Terms](https://lawfirmskills.com/terms.html)

## Make it yours

Keep your firm's goals, systems, working hours, owners, and permission rules in
your own private context. The [configuration guide](docs/configuration.md)
shows the minimum useful information. No actual client, employee, financial,
or internal firm records are included in this collection.

These workflows focus on practice operations and management. They do not
establish current law, calculate legal deadlines, or replace required legal,
financial, or personnel review. Installing a skill does not authorize sending,
spending, filing, hiring, or changing a business system.

## Share a skill

Share the collection's repository page for the full catalog or a skill's folder
page for one workflow. Keep the entire skill folder together when copying it,
including its license and any references. This makes it possible to use one
skill without installing the other 22.

Latest release: **v0.5.3**, with 23 workflows plus law-firm-setup. See the
[release notes](docs/releases.md) and [Claude directory submission guide](internal/claude-submission.md).

For maintainers: [validation and packaging](internal/validation.md),
[contributing](CONTRIBUTING.md), and [license notices](THIRD_PARTY_NOTICES.md).
