# Workflow build

Outcome: a repeatable legal workflow that others can run, with human decisions built in.

1. Confirm that the task repeats and has a stable method. If not, use the closest existing workflow.
2. Record the current process with the people who do it: trigger, inputs, roles, decisions, exceptions and difficulties. Use **bpmn-workflow** if a diagram would help them check it.
3. Remove unnecessary steps before automating any. Mark each decision that a person must keep.
4. Ask the process owner to confirm the proposed process. Log `process-confirmed`.
5. Use **legal-eng-workbench** to model, build and rehearse it. Reuse component skills before writing new ones. Rehearse approval, rejection and missing-input routes. Log `rehearsal-run`.
6. Test the released skill on real document formats through [skill-evaluation](skill-evaluation.md). A rehearsal tests routing. It does not test legal quality.
7. Release only after the named reviewer approves that exact version. Log `release-reviewed`.
8. Follow [hand-over](hand-over.md).

**Reply:** what the workflow does, who decides what, how it was tested, its version, and its known limits.
