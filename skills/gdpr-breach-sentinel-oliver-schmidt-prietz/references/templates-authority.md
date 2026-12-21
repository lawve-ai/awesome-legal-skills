# Letters to authorities and to controllers

Read this when the result file says "notify the authority", when a first
notification must be followed up, corrected or explained as late, when a processor
must inform its controllers, or when several authorities or countries are involved.
The people letters are in `templates-people.md`; internal notes in
`templates-internal.md`.

These are drafts. The controller decides, signs, and sends. Fill only what is
known; write "not yet known, will follow" for the rest. Never invent a number, a
time or a cause. Translate into the language of the authority or the user.

## Contents
1. Notification to the supervisory authority (Art. 33)
2. Follow-up notification (Art. 33(4))
3. Update: no breach occurred, or a duplicate
4. Reasons for a notification after 72 hours
5. Processor to controller: notice (Art. 33(2))
6. Processor to controller: information package
7. Affected people by country
8. Other authorities and bodies
9. Attachment list

## 1. Notification to the supervisory authority (Art. 33)

Art. 33(3) says what it must contain at least: (a) to (d). The numbering below
follows it. If the authority has its own form or portal, use that and copy these
contents into it (which authority and which form: `legal-points.md` section 10).

```
PERSONAL DATA BREACH NOTIFICATION (Art. 33 GDPR)
[First notification / Notification in phases, no. __]

Controller: [name, address]
Reference of the controller: [internal reference]

(b) Contact point: [name of the data protection officer or other contact, e-mail,
    telephone, hours reachable]

(a) Nature of the breach
    What happened: [short, factual]
    Type: [confidentiality / integrity / availability, one or more]
    Became aware: [date and time with offset]; breach happened: [date and time, or
    "not yet known"]
    Categories of people affected: [e.g. customers, employees]; approximate number: [n,
    or "estimate n, basis ..."]
    Categories of data: [list]; approximate number of records: [n, or estimate]

(c) Likely consequences
    [what could happen to the people, in the controller's own assessment, in words]

(d) Measures taken or proposed
    Taken: [containment, recovery]
    Proposed: [next measures]; to reduce harm to people: [measures]

People informed (Art. 34): [yes, on ... / planned for ... / not required, because ...
    / decision still open]
Other countries or authorities concerned: [list, or "none known"]
Information to follow: [what is still open and when it is expected]
[If later than 72 hours after awareness: reasons for the delay: see template 4]
```

If you notify before the facts are complete, say so: Art. 33(4) allows phases
"without undue further delay".

## 2. Follow-up notification (Art. 33(4))

```
FOLLOW-UP TO BREACH NOTIFICATION
Reference given by the authority: [ref]   Our reference: [ref]   Date: [date]

1. What changed since the last message: [itemised]
2. Corrected or completed information:
   | Item | Said before | Now | Basis |
3. Risk in the controller's assessment, if it changed: [in words]
4. Measures since the last message: [list]
5. Still open: [item, expected date]  /  This closes the notification: [yes/no]
6. If this phase comes later than 72 hours after awareness: reasons for the delay: [why
   this information was not available earlier] (EDPB 9/2022 para. 57)
```

## 3. Update: no breach occurred, or a duplicate

After a first notification, follow-up work may show that the incident was contained
and no breach actually occurred, or that the notification was a duplicate. Send an
update to the information already given and ask the authority to amend the
notification (EDPB 9/2022 para. 60). There is no penalty for reporting an incident that
turns out not to be a breach (para. 60). The authority decides what it does with it.

```
UPDATE TO BREACH NOTIFICATION
Reference given by the authority: [ref]   Our reference: [ref]   Date: [date]

New facts: [what the follow-up investigation found, with dates]
Result: [on investigation no personal data breach occurred / this is a duplicate of
[ref]]
Request: please amend the notification accordingly.
The internal record under Art. 33(5) stays and covers this update.
```

That the risk turned out to be unlikely is an ordinary follow-up (template 2), not a
reason to ask for an amendment: the breach still occurred. The duty to document stays.

## 4. Reasons for a notification after 72 hours

Send with the notification (Art. 33(1)).

```
REASONS FOR NOTIFICATION AFTER 72 HOURS (reference [ref])
Aware at: [time]   Notified at: [time]   Hours after awareness: [n]
(use `scripts/deadline.py`)

| From | To | What happened | Why a notification was not yet possible |
Reasons: [concrete; "workload" alone is not a reason]
What was done to protect the people meanwhile: [list]
What changes so it does not happen again: [list]
```

## 5. Processor to controller: notice (Art. 33(2))

Art. 33(2): without undue delay after becoming aware. No fixed hours in the law;
check the contract. Send to each controller affected.

```
NOTICE OF A PERSONAL DATA BREACH
From: [processor]   To: [controller]   Date and time sent: [time with offset]
Contract reference: [contract, clause]   Our reference: [ref]

We became aware at: [time]. What we know so far: [facts, no guesses]
Timeline: [time: first sign] [time: confirmation] [time: containment]
Data and people possibly affected: [categories; approximate numbers; or "not yet known"]
What we did: [measures]
What we can give you: [logs, timeline, help with your notification]
What we still do not know: [list]
Contact (reachable now): [name, telephone, e-mail]

You decide whether to notify the authority and the people. This notice does not
assess the risk for you.
```

The information itself starts the controller's clock: in principle the controller is
aware once the processor has informed it (EDPB 9/2022 para. 44). A confirmation of
receipt does not start it; do not write that the clock starts only when the controller
confirms. Ask for a reply only to know it arrived. UK processors: UK GDPR Art. 33(2) says
the same.
Several controllers affected: send one notice to each (para. 47). If the controller
authorised it in the contract, the processor may file for the controller; the
responsibility stays with the controller (para. 48).

## 6. Processor to controller: information package

Attach to template 5 as soon as it is ready; do not hold the notice back for it. The
phased information and the help rest on Art. 28(3)(f) and EDPB 9/2022 paras 43 to 45
(Art. 33(4) and 33(5) bind the controller, not the processor).

```
INFORMATION PACKAGE (reference [ref])
1. Facts (established or assumed, marked): awareness time and trigger; type; cause;
   systems and places involved
2. Data: categories; categories of people; number of records and people with the
   method of counting; protection in place (encryption and key status,
   pseudonymisation, access control)
3. Evidence: kept (logs, images, with dates and hashes); available on request;
   not yet available (expected date)
4. What you still have to do or decide: assess the risk (we help); decide on the
   authority and on the people; tell us what you need and by when
5. Optional, marked as an aid and not binding: ENISA score from `scripts/enisa.py`
Contacts and availability: [..]
```

## 7. Affected people by country

For cross-border breaches (one table per notification).

```
AFFECTED PEOPLE BY COUNTRY (reference [ref]; as of [date]; counted [exactly / estimate, how])
| Country | People | Authority | Notified how and when |
Lead authority: [name / not known: then notify at least the local authority
(EDPB 9/2022 para. 69)]   No EU establishment: each authority notified directly
(paras 72, 73)
```

## 8. Other authorities and bodies

```
OTHER NOTIFICATIONS (reference [ref])
| Body | Regime | Required / voluntary / not checked | Time limit | Sent (time) | Their reference |
e.g. police (voluntary); the IT-security authority (NIS2 or national law; CRA for makers of products: not checked);
financial supervisor (DORA: not checked); market surveillance (AI Act Art. 73);
insurer (contract)
```

List the regimes from `legal-points.md` section 13 only; for those not checked write
"not checked".

## 9. Attachment list

```
ATTACHMENTS (reference [ref])
| # | Document | Exists | Date | Where |
a communication to the people; b risk assessment; c forensic report; d ransomware
note; e phishing message; f internal breach procedure; g deletion policy;
h message to a wrong recipient; i external message about the breach; j other
```

For phishing, sort the affected messages three ways: the mailbox owner, the recipients
of the phishing mail, the people whose data sat in the mailbox. The matching field
list of the EDPB breach template is in `edpb-template-evidence-file.md`.
