# Your own workflows

Lawyers can add workflows without changing this plugin. Each one is a Markdown file in `~/.somnoire/workflows/`, which is `C:\Users\<name>\.somnoire\workflows\` on Windows. Plugin updates do not touch it.

The file name is the workflow's name: lower-case words joined by hyphens, such as `tenancy-review.md`. A file with the same name as a built-in workflow replaces it.

## Format

```markdown
# Tenancy review

Use for: residential tenancy agreements where we act for the tenant.

Outcome: a one-page list of terms to raise before signing.

1. Confirm the document, the parties and our side. Log `source-identified`.
2. Read every clause. Compare the deposit, repair, renewal and break terms with our standard positions. Log `clauses-read`.
3. Compare every quotation with the document. Log `quotations-match`.
4. Use **knock-on** for any change to a defined term.
5. Follow the **matter** skill's hand-over.

**Reply:** terms to raise in order of importance, with clause and quotation, and what was not reviewed.
```

- **Use for** tells `matter` when to choose the workflow.
- **Log `check-name`** makes a check required. Hand-over is blocked until it is recorded. A workflow needs at least one.
- Use the name `source-identified` if the work depends on documents. The record then requires them to be listed.
- Put a skill's name in bold to use it.
- Leave out client names and facts. The file is reused on other matters.

A workflow can add steps and checks. It cannot remove the limits in the **matter** skill on sending, filing, signing, conceding or deciding for the lawyer.

## Creating one

1. Ask what the lawyer does now, in what order, what they check and where they decide. Start from a built-in workflow if one is close.
2. Draft the file and show it in full. If it replaces a built-in workflow, list the checks that would be lost.
3. Save it after the lawyer approves it.
4. Run `matter.py workflows`. It must be listed as `OWN` with the checks the lawyer expects.
5. Suggest trying it on a finished matter before relying on it.
