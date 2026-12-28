# Skills from other publishers

`employment-legal` and `corporate-legal` come from Anthropic's [claude-for-legal](https://github.com/anthropics/claude-for-legal), under the Apache 2.0 licence. The [employment](../workflows/employment.md) and [corporate](../workflows/corporate.md) workflows use them. In Claude Code, with the user's agreement:

```text
/plugin marketplace add anthropics/claude-for-legal
/plugin install employment-legal@claude-for-legal
/plugin install corporate-legal@claude-for-legal
```

This installs the publisher's latest version. The version reviewed for this stack is in [components.json](components.json).

## How to use one

1. **Setup.** Each plugin refuses to work until its `cold-start-interview` has recorded how the user's team works. That takes 10 to 15 minutes, once. If the plugin reports that it is not set up, tell the user and offer to run the interview. Do not invent the answers, and do not wait for them: carry on with the workflow's own steps and name the skill as not used.
2. **Law.** The plugins cover any country but are written around United States law. Apply a rule, form of words or threshold only if that law governs. Elsewhere, treat it as a question to answer under the governing law. Do not mark work "attorney work product" outside the United States.
3. **Sources.** The plugins may cite law from memory and tag it `[model knowledge — verify]`. In this stack that is a `Lead to verify`, not support for a statement.
4. **Limits.** The [matter skill](../SKILL.md) decides what needs the user's approval and what must be checked. Where a plugin asks for less, follow the matter skill. Where it asks for more, follow the plugin.
5. **Overlap.** Use **tabular-review** and this stack's own matter record. Do not start the plugins' `tabular-review` or `matter-workspace`.
