# After the notification: keeping the case in order

Read this when the user comes back to a case after the first notification, or asks
what is still open. The result file is the record; update it, do not start a new
document.

## What to track (as lines in the log, section 6, and in the head)

- Authority: first notification sent (time, reference given by the authority); the
  authority's questions and our answers (dates); follow-up notifications
  (`templates-authority.md`, templates 2 to 4); an update (no breach occurred, or a duplicate), if any.
- People: letter drafted, sent (date, channel, how many, how many bounced); questions
  received; the Art. 34 decision and its reasons (`art34-communication.md`).
- Other regimes: each notification with date and reference (`parallel-regimes.md`).
- Measures: each action from the plan with the date it was done.
- Records: root cause written down; processing record and risk assessments updated if
  the breach changes them; lessons learned.

## When something changes

If new facts change the risk, the numbers or the awareness time: update the head
(`status`, `risk`, `authority`, `people`), add a log line with the time and the reason,
run the check program again, and decide whether a follow-up notification is due
(Art. 33(4): without undue further delay). Do not overwrite old log lines.

## Closing the case

Close it when the authority has no open questions, the people were told or the reasons
for not telling are written, the measures are done or scheduled with owners, and the
log is complete. Set `status: decided` only when the controller has taken the decisions
(`decision_authority`, `decision_people`).
