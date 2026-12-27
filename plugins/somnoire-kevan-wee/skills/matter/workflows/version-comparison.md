# Version comparison

Outcome: what changed, what it means for our side, and whether each change was disclosed.

1. Confirm which version came first, who prepared each and whether tracked changes are present. Log `source-identified`.
2. Compare the two texts in full, clause by clause, with a text comparison command rather than by eye. Log `comparison-run`.
   - If a Word file has tracked changes, use **word-redline**. List every change, then compare the file with the version we sent to find changes made without tracking. If the skill is missing, say that neither was checked.
   - Use **licence-diff** as well, when intellectual property rights changed.
   - Use **obligation-extraction** in amendment mode as well, when a signed contract with an existing register is amended.
3. Separate changes of substance from changes of form. For each change of substance, explain the effect on our side. Compare against any cover email or summary, and list changes it did not mention. Judge each change by its words, not by the other side's comment on it. With tracked changes, group them and run the skill's `account` check until none is unaccounted for.
4. Use **knock-on** for changed definitions, dates and numbers.
5. Compare your explanation of each change with the text of both versions. Log `changes-explained`.
6. Follow [hand-over](hand-over.md).

**Reply:** changes made without tracking, changes of substance in order of consequence, undisclosed changes, the count of tracked changes and how many are unaccounted for, changes to accept or resist, and parts the comparison could not read, such as tables, headers or images.
