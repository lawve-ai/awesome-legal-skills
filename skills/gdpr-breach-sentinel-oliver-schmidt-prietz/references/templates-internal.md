# Internal notes

Read this in the first hours of a breach, when you must tell staff or IT what to do,
ask management for a decision, or list what is still open after an emergency
assessment. The decision record, the log and the open points are already sections of
the result file (`result-format.md`); do not copy them into a second document.

## Contents
1. First message to IT and staff (keep the evidence)
2. Request for a decision to management
3. Open items after an emergency result

## 1. First message to IT and staff

```
Subject: Possible personal data breach: do the following now

What we know (one or two sentences, facts only): [..]
Time we became aware: [time with offset]
Please now:
1. Stop further loss: [concrete: disconnect, revoke the access, recall the message]
2. Do not delete, wipe or reinstall anything yet; keep logs, mails and devices as they are
3. Write down what you saw and did, with times
4. Do not discuss it outside the team; do not contact the people affected or the press
5. Send what you know to [name, telephone] at once, also if you are not sure

You are not in trouble for reporting.
```

Point 2 matters: wiping before the facts are saved can destroy the answer to the
question whether data left; logs are the evidence EDPB case 01 relies on.

## 2. Request for a decision to management

```
Subject: Decision needed by [latest time]: possible personal data breach

Short version: [one sentence]
Latest time to notify the authority if this is a reportable breach: [time]
(from `scripts/deadline.py`; weekends and holidays count)
Proposal: [notify / do not notify / still open] and [tell the people / not / open]
Why, in three lines: [..]
What is not known yet: [..]
Decision we need: [who decides, by when]
Attached: the result file (it is a proposal; the decision is the controller's).
```

## 3. Open items after an emergency result

An emergency result is short and rests on thin facts. Afterwards, in this order:

- Replace each assumption with a fact or keep it written as "assumed".
- Re-check the awareness time with documents (alert, ticket, first message).
- Re-check the risk with the real data categories and numbers.
- Decide Art. 34 if it was left open.
- Send a follow-up notification (`templates-authority.md`, template 2) when facts change.
- Update the result file, section 6 (log), and the status in the head.
- Ask counsel for review if the result says "counsel" or "not checked".

If a time limit passes before facts are complete, notify with what you have, in
phases (Art. 33(4)), and give reasons if you are late (Art. 33(1)).
