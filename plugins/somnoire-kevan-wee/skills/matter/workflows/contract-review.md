# Contract review

Outcome: a prioritised list of issues, each tied to exact wording, with changes ready for a lawyer to accept.

1. Confirm the document, our side, the deal and the negotiation playbook that applies: the preferred and fallback positions. Log `source-identified`. If there is no playbook, say which default positions you are using, and offer to build one with **playbook-review** if the user has signed contracts of the same kind.
2. List every clause, schedule and incorporated document. Check which one prevails in a conflict. Log `clauses-read` with anything missing or unreadable.
3. Assess each position with **playbook-review**. It needs a playbook in YAML. If the playbook is prose, or none was supplied, assess each position by reading and quote the clause relied on.
4. Look beyond the playbook for renewal, unilateral variation, assignment, change of control, exclusivity, data use, and terms incorporated from a website.
5. Run the skill's quotation check. If the skill has none, compare every quotation with the source yourself. Log `quotations-match`.
6. Read the document for terms that are undefined, unused or defined twice, and for cross-references that lead nowhere or to the wrong clause. Log `definitions-and-references`.
7. For each proposed change, use **knock-on** if it touches a definition, a liability provision or a term used elsewhere.
8. Use **challenge** on the issues list and proposed wording. Log `challenge`.
9. When the user agrees the changes, use **word-redline** to put them in a copy of the Word file as tracked changes, with comments the other side may read. The original stays as received. If the skill is missing, apply the changes to a copy and ask the user to run Word's Compare on the two files.
10. Follow [hand-over](hand-over.md).

**Reply:** the document and parties reviewed, whether it can be signed as it stands, issues in order of consequence with clause and quotation, proposed wording, approvals needed, and what was not reviewed.
