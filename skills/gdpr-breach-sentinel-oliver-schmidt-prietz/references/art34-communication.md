# Art. 34: telling the people affected

Read this when the result must say whether the people are told, or when the user
asks about an Art. 34(3) exception. Art. 34 is its own decision, separate from Art. 33.
The wording of the letters is in `templates-people.md`; the sources are in
`legal-points.md` sections 4, 5 and 8.

## Contents
1. The test
2. Timing
3. The three exceptions, in this order
4. What the message must contain
5. How to tell them
6. If the controller does not tell them
7. What goes in the result file

## 1. The test

Art. 34(1): tell the people without undue delay when the breach "is likely to result
in a high risk to the rights and freedoms of natural persons". High risk is a higher
bar than the "risk" of Art. 33(1); every Art. 34 case is also an Art. 33 case
(EDPB 9/2022 para. 82). Write the conclusion in words from the facts: what data, which
people, what could happen to them, how likely. Factors the EDPB lists (paras 105 to
118): type of breach, sensitivity and volume of data, ease of identification, severity
of consequences, vulnerable people, number of people. One person can be enough
(para. 118). An ENISA score is only an aid (`enisa-methodology.md`); it creates no
presumption either way. If in doubt, take the cautious side (para. 119).

## 2. Timing

"Without undue delay" means as soon as possible; the aim is that people can protect
themselves (EDPB 9/2022 para. 83). There is no hour limit. The people are told on their
own clock: not "after the authority", and not on the day the 72 hours end. Do not wait for
a complete investigation to start. EDPB 9/2022 para. 59: with an immediate threat of
identity theft, or special categories of data disclosed online, contain the breach and
tell the people without undue delay; "in exceptional circumstances, this might even take
place before notifying the supervisory authority". Notifying the authority is no reason
to hold back a message that is required.

Law enforcement can justify a delay of the message to **the people only** (not of the
notification to the authority), on its advice, and it ends when the reason ends: then the
people must be told promptly (para. 95). Write down who asked and when.

## 3. The three exceptions (Art. 34(3)): check all three, in order

Not required if any one is met:

- **(a) Protection applied before.** Measures that make the data unintelligible to
  unauthorised people, for example encryption. It must really work and the key must be
  safe (EDPB 9/2022 paras 77 to 80; `legal-points.md` section 5). Compromised key, no
  backup, weak or standby encryption: not available.
- **(b) Later measures.** Measures taken afterwards ensure the high risk "is no longer
  likely to materialise". "Reduced" is not enough. Write down the measure, the evidence
  that it worked, and why the risk is no longer likely. If you cannot yet confirm it
  (for example a remote wipe not acknowledged by the device), the exception is not yet
  available: keep the decision open and check again (para. 98).
- **(c) Disproportionate effort.** Then "there shall instead be a public communication
  or similar measure whereby the data subjects are informed in an equally effective
  manner". The duty stays; only the form changes. Cost alone rarely makes effort
  disproportionate if contact data exist (own working view; the text gives no test).

The EDPB lists the same three conditions (para. 97). Whoever relies on an exception
must be able to show it later (para. 98). Whether the controller says so or not, the
authority can decide that a condition is met, or require the message (para. 99).

## 4. What the message must contain

Art. 34(2): clear and plain language; the nature of the breach; and at least the
contact point (Art. 33(3)(b)), the likely consequences (c) and the measures taken or
proposed, including to reduce harm (d). Plus advice on how to protect themselves
(EDPB 9/2022 paras 85 to 87). Drafts: `templates-people.md`.

## 5. How to tell them

Directly, in a dedicated message (paras 88, 89). A notice only in a press release or
corporate blog is not effective (para. 90). Use the languages of the people, and accessible formats where needed (para. 91);
not a channel the attacker may control (para. 92). With too little contact data, tell
people when it becomes possible (para. 96). Own working points: warn them that
criminals may use the incident for fake messages; have a contact line ready; start with
those most at risk.

## 6. If the controller does not tell them

Art. 34(4): the authority may require it, or decide that an exception is met
(EDPB 9/2022 para. 99). A weak exception claim invites an order. Notifying the
authority also lets the controller ask for advice on whether and how to tell people
(paras 58, 94).

## 7. What goes in the result file

Section 5: the high-risk reasoning, each exception with its reasons and evidence, the
timing. In the head: `people: inform|public_communication|not_required|open`.
The controller's decision goes in `decision_people` and section 4. "Not required" needs
a written reason (EDPB 9/2022 para. 125).
