# Notice and incident record templates

Sources: Implementing Regulation of the PDPL (PDF of July 2025), Art. 24(1)–(5) (EN pp. 16–17, AR p. 14); SDAIA Personal Data Breach Incidents Procedural Guide (G-BRE), Issue 1.0, October 2024, pp. 5–7.
Paraphrased for this skill; not SDAIA's text. The templates' wording is this skill's draft; the required contents come from IR.24. SDAIA's notification service has its own form; map these contents to it.

## A. Notice to SDAIA (IR.24(1)(a)–(e))

```markdown
### Draft notice to SDAIA — personal data breach
Deadline: <awareness time + 72 h, with time zone> · Channel: SDAIA breach notification service on the national data governance platform (G-BRE p. 5); if the controller is not registered, see "Not defined in the texts" in `breach-rules.md`

(a) Description of the incident — IR.24(1)(a)
- What happened and how:
- Date and time the incident occurred (or best estimate, marked as estimate):
- Date and time the controller became aware, and how:
(b) Data and data subjects — IR.24(1)(b)
- Categories of data subjects:
- Actual or approximate number:
- Types of personal data (mark sensitive data):
(c) Risks and measures — IR.24(1)(c)
- Actual or potential impact on the data and the data subjects:
- Measures taken to prevent or limit the impact:
- Future measures to prevent recurrence:
(d) Data subject notification — IR.24(1)(d)
- Data subjects notified / will be notified on <date> / not notified because <reason>:
(e) Contact — IR.24(1)(e)
- Controller, DPO (if any) or other official with information on the incident: <role and contact channel>

Information still to come (IR.24(2)): <item> — expected <date> — reason for delay: <reason>
```

## B. Notice to data subjects (IR.24(5)(a)–(d)), English

Plain, clear language. No legal jargon. Do not minimise or speculate.

```markdown
Subject: Important: an incident involving your personal data

Dear <name or "customer">,

We are writing to inform you of an incident involving your personal data that we hold. [Optional, for the reviewer to decide: We apologise for any concern this may cause.]

What happened: On <date> we found that <plain description>. [IR.24(5)(a)]

What this could mean for you: <potential risks, e.g. phishing messages or attempted fraud>. [IR.24(5)(b)]

What we have done: <measures taken to stop it and limit the effects>. [IR.24(5)(b)]

What you can do: <specific advice, e.g. change your password, watch for messages asking for codes, contact your bank>. [IR.24(5)(d)]

Contact us: <controller name>, <DPO if any>, <channel>. [IR.24(5)(c)]

Yours sincerely,

<controller name>
```

## C. Notice to data subjects, Arabic

```markdown
الموضوع: إشعار مهم بشأن حادثة تتعلق ببياناتكم الشخصية

السيد/السيدة <الاسم> المحترم/المحترمة،

السلام عليكم ورحمة الله وبركاته، وبعد،

نود إحاطتكم بحادثة تتعلق ببياناتكم الشخصية لدينا. [اختياري، يقرره المراجع: ونعتذر عمّا قد تسببه من قلق.]

ما الذي حدث: في تاريخ <التاريخ> تبيّن لنا أن <وصف مبسط للحادثة>. [م 24(5)(أ) من اللائحة]

المخاطر المحتملة عليكم: <وصف المخاطر المحتملة، مثل رسائل احتيالية>. [م 24(5)(ب)]

الإجراءات التي اتخذناها: <التدابير المتخذة لمنع المخاطر أو الحد منها وتخفيف آثارها>. [م 24(5)(ب)]

ما ننصحكم به: <توصيات محددة، مثل تغيير كلمة المرور وعدم مشاركة رموز التحقق>. [م 24(5)(د)]

للتواصل معنا: <اسم جهة التحكم>، <مسؤول حماية البيانات الشخصية إن وجد>، <وسيلة التواصل>. [م 24(5)(ج)]

وتفضلوا بقبول خالص التحية،

<اسم جهة التحكم>
```

Remove the bracketed article references before sending; they are for the reviewer. The two language versions must say the same: if the reviewer keeps or drops the optional apology, do the same in both.

## D. Incident record

Keep for every incident, including ones judged not notifiable (IR.24(3), G-BRE p. 7; recording no-notice decisions is recommended good practice, not a stated requirement).

| Field | Entry |
|---|---|
| Incident reference | |
| Date and time occurred (or estimate) | |
| Date and time of awareness, by whom, how | |
| 72-hour deadline (awareness + 72 h) | |
| Description and cause | |
| Data subjects: categories, number | |
| Personal data types; sensitive data yes/no | |
| Processor involved; when it told the controller (the processor agreement must oblige it to notify without undue delay, IR.17(1)(d)) | |
| Harm assessment: answers and reasoning | |
| Decision on SDAIA notice, by whom, when, reasoning | |
| SDAIA notice sent: date, time, reference | |
| Decision on data subject notice, reasoning | |
| Data subject notice sent: date, means, number | |
| Other notifications, IR.24(4): for each regulator, the body, basis, deadline as worded, date and time sent, reference, follow-up reports due (see `sector-reporting.md`) | |
| Containment and corrective measures (G-BRE Stage Two) | |
| Late information sent under IR.24(2), with reasons | |
| Lessons learned and follow-up actions, owners, dates | |
| Qualified reviewer and date | |
