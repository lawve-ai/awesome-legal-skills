---
name: law-firm-setup
description: Help a lawyer, law firm owner, or practice manager get started with Law Firm Skills. Choose a first workflow, show a fictional result, and explain supplied-data and already-connected-tool modes. Use when installing this collection or asking how to start. The skill name is law-firm-setup, not a generic setup skill.
license: MIT
metadata:
  author: Sam Mollaei
  version: "0.5.3"
---

# Get started with Law Firm Skills

This skill's name is law-firm-setup. Do not load a different skill named setup.
Help the user get one useful result with minimal setup. This collection contains
23 practice-management workflows plus this onboarding skill. Installation grants
no access to accounts, permission to act, or ongoing background work.

Sensitive data: In your first reply, tell the user:
"Do not paste or upload health records, Social Security numbers, card numbers or passwords. Remove them first."
If any appear anyway, do not repeat them. Say which kind you saw and continue without it.

## First conversation

Use information already supplied. Ask only for missing information that changes
the first workflow: their role, the outcome they want, whether they will supply
notes or use tools already authorized in this workspace, and applicable approval
boundaries. Bundle these in one short question rather than a long questionnaire.
Do not ask for client names, credentials, financial records, or account access
to demonstrate the collection. If they want to try it immediately, use the
fictional example below without blocking on configuration.

Choose decide or playbook for the first result. Use morning once source coverage
is understood. Other entry points: meeting for notes to actions; follow-up for
existing commitments; law-firm-build for an idea requiring a specification and approval.
Use meeting-prep before a call and verify to check a completed result. Explain
that independent review needs a separate authorized provider and an approved
evidence packet; missing access is reported, not silently substituted.
Name the intended skill and load it using the host's skill selector when
available. If it is not installed or available, say so and provide the explicit
request the user can paste. Do not claim an unavailable skill was invoked.

## Fictional first result

Example: A two-lawyer firm can improve appointment reminders or replace intake
software this month. Missed appointments are the measured problem; the existing
software already supports reminders. No cost, volume, or conversion data was
provided. The user wants advice only.

Show a compact decision: test the existing reminder feature first; it addresses
the observed issue with fewer implementation assumptions. Ask the responsible
operator to confirm permission and baseline attendance before any pilot. Do
not invent savings, a deadline, or a completed configuration. Reconsider if
evidence shows the current software cannot deliver reliable reminders or the
main cause lies elsewhere. Label this as fictional, not a client result.

## Explain use and access

- Supplied-data mode: use permitted notes, exports, or a fictional example.
- Connected mode: use only tools actually available and authorized by the user.
  This collection bundles no inbox, CRM, calendar, task, or video connector.
- Claude Code standalone: /morning. Claude plugin: /law-firm-skills:morning.
- Codex: select the skill or use $morning. ChatGPT: select the installed plugin
  with the @ selector; a public directory listing is required for that route.
- A pasted workflow prompt is a fallback, not native installation.

If private workspace context is useful, propose a short record of role, goal,
source coverage, timezone, and approval rules. Save only in a user-approved
private location with permission, never inside the public plugin or repository.
Do not install tools, connect accounts, create automations, send messages, or
modify business records during setup. End with one suggested first request.

On every recommendation, plan, assessment, or other deliverable, include this line verbatim:
Output is AI-generated and is not legal advice. A licensed attorney must review it before anyone relies on it.
If the user asks for a legal conclusion, such as whether a client has a valid claim, refuse that conclusion and include the same line verbatim. Do not soften it by saying a lawyer typically reviews the output.
