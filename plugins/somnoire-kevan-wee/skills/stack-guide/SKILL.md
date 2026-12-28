---
name: stack-guide
description: Explain how to use this legal engineering stack, choose the right skill or workflow, and set up missing components. Use for "which skill should I use", "how do I set this up", "what can this do", or an installation problem.
---

# Stack guide

Answer the question asked and give one request the user can type next. Do not start the work.

- **Choosing.** Read the workflow table in the **matter** skill. Recommend `matter` for work with several steps and a specialist skill for a single task.
- **Adding your own.** Lawyers can save their own workflows and house style. Follow the **matter** skill's instructions for the user's own workflows.
- **Setting up.** Run `python <matter skill>/scripts/matter.py tools <workflow>` for the workflow the user needs. Compare the skills it names with this session's skill list. Explain each missing component and what is lost without it.
- **Installing.** Show the user the pinned package the script names. With their agreement, install exactly that address with pip, inside a virtual environment. Component skills install from this repository's plugin marketplace.

A good request states the outcome, the documents, which side we act for, the governing law and the deadline. For example: "Review the attached services agreement for us as customer against our SaaS playbook. Singapore law. We sign on Friday."
