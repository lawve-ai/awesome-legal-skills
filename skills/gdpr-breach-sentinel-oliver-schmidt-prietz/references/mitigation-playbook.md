# Action plan after the assessment

Read this when the user asks what to do now, or when the result's section 2 (Next
steps) needs a list for IT and management. Build the plan for this case from the facts;
do not hand out a generic checklist.

## Rules

1. **Start with what stops the harm for this incident.** If the attacker is gone and
   the data have left, isolating the network matters less than finding out what was
   taken and who is at risk.
2. **Be specific.** Not "review access"; write which accounts, which system, what to
   do. Add one line on why it matters in this case.
3. **Order and dependencies.** Say what must come first (for example save evidence
   before reinstalling) and what can run in parallel (drafting the notification while
   containing).
4. **Each action: owner (a role), time relative to the awareness time, status.**
   Use the result file's section 2 and the log in section 6 for this; do not create
   a second tracking document.
5. **Think of what the authority will ask:** what was done at once, what was not done
   and why, what changes to prevent it happening again (documented under Art. 33(5);
   `legal-points.md` section 9).
6. Do not invent technical facts (which system, which version, which logs exist). Ask,
   or list as open.

## Areas to draw from (only what applies)

- Containment and evidence: isolate, revoke credentials, keep logs and images, check how
  it got in, check for other affected systems.
- Scope: what data, which people, how many; what could follow (fraud, phishing,
  discrimination, blackmail).
- Notifications: authority, people, other regimes (`parallel-regimes.md`), police,
  insurer, customers under contract.
- Communication: staff, works council or staff representatives, customers, a contact line
  for the people affected, press line if needed.
- Repair: close the hole, tighten access, add monitoring, test recovery.
- Afterwards: root cause, update of the processing record and risk assessments, training,
  lessons learned.

## Handing over to the security-measures skill

After a breach, the Art. 32 measures should be looked at again. If the `toms-art32`
skill is available, hand it the result file and say what failed. That skill assesses
the measures that existed at the time on their own merits; a breach alone does not
prove them inadequate, and no breach does not prove them adequate. Do not make that
judgement here.
