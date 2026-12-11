# Deadlines, the request log and the decision worksheet

Sources (binding): Personal Data Protection Law, Art. 21 (EN p. 9, AR p. 9); Implementing Regulation of the PDPL (PDF of July 2025), Art. 3 (EN p. 3, AR p. 3), Art. 4(3) (EN p. 4, AR p. 3), Art. 7 (EN p. 6, AR p. 5), Art. 12(3) (EN p. 8, AR p. 8), Art. 22(2) (EN p. 15, AR p. 13), Art. 28(3)(c) (EN p. 20, AR p. 17), Art. 29(3) (EN p. 21, AR p. 18), Art. 37(1) (EN p. 25, AR p. 21).
Paraphrased for this skill; not SDAIA's text. The log, the worksheet and the way the dates are counted are this skill's method, not forms or rules prescribed by the Law or SDAIA.

## 1. The time limit (IR.3(1)(a))

- [Binding] The controller acts on the request within a period not exceeding 30 days and without delay («خلال مدة لا تتجاوز (ثلاثين) يوماً دون تأخير»).
- [Binding] It may extend by no more than an additional 30 days, if it notifies the data subject **in advance** of the extension and the reasons, where:
  - English: implementation requires disproportionate effort, or the controller receives multiple requests from the data subject;
  - Arabic: implementation requires additional effort that is unexpected or unusual («جهداً إضافياً غير متوقع أو غير معتاد»), or the controller receives multiple requests from the data subject.
  - [Skill method] Work on the narrower Arabic wording of the effort ground, give both readings and put the difference to the reviewer (see "English and Arabic" in `pdpl-basics.md`).
- [Binding] Some actions have their own timing, inside the 30 days: stop advertising or awareness material immediately on request (IR.28(3)(c)); stop processing without undue delay on withdrawal of consent (IR.12(3)) and stop direct marketing without undue delay (IR.29(3)); notify recipients of a correction without delay (IR.7(3), IR.22(2)(b)).
- [Binding, a different clock] Where data was collected from a third party, the IR.4(1) information goes to the data subject within 30 days, without undue delay (IR.4(3)). That is a duty at collection, not a response to a request.

## 2. What the texts used here do not say

| Point | How the skill handles it |
|---|---|
| Whether "days" are calendar days or working days | Count calendar days (the earlier date) and say that the texts used here do not say; put it to the reviewer |
| Which calendar (Gregorian or Hijri) | Count in the calendar the user gives the date in; say so |
| Whether day 1 is the day of receipt or the next day | Count from the day after receipt (received + 30) and say the texts used here do not say; if the user's practice differs, show both dates |
| Whether the clock starts at receipt, at identity verification or when missing information arrives | Count from receipt, the more cautious reading; say the texts used here do not say whether a request for verification or information pauses the period |
| Whether a request received on a weekend or holiday counts from that day | Do not move the start to the next working day: the period still runs from the day after the day received |
| What happens if the controller does not respond in time | The texts used here do not say; the data subject may complain to SDAIA (LAW.34, IR.37(1)). See the pending draft below |

## 3. The arithmetic to show [Skill method]

Always show the dates, so the reviewer can check them:

```text
Received:                <date> (channel: <channel>)
Response due:            <date> + 30 days = <date>      (IR.3(1)(a); calendar days, see note)
Extension notice due:    before <response due date>       (in advance, with reasons: IR.3(1)(a))
Latest if extended:      <response due date> + 30 days = <date>
Days left today:         <n>
Note: the texts used here do not say whether "days" means calendar or working days, or when the count starts.
```

If the user gives no date of receipt, ask for it and do not calculate. If the date is already past the first 30 days and no extension notice was sent in advance, say so plainly: the texts used here allow an extension only with advance notice.

## 4. Request log entry (IR.3(1)(d))

One entry per request, including oral ones. Categories and references only; no copies of identity documents and no more personal data than needed to find the request again.

```markdown
### Request log entry: <internal reference>
| Field | Entry |
|---|---|
| Internal reference | |
| Received (date, time) and channel (IR.10) | |
| Oral request? (IR.3(1)(d)) | |
| Requester's capacity: data subject / legal guardian (IR.3(3), IR.13) / other (texts used here do not say) | |
| Right(s) invoked (R1–R7) and the requester's own words, summarised | |
| Identity verification: method, date, result (IR.3(1)(c)); no copies kept here | |
| Systems and data categories in scope (activity card C6, C9) | |
| Response due / extension notice sent (date, reasons) / latest if extended | |
| Decision: full / partial / refused / information or verification requested | |
| Grounds relied on, with articles | |
| Recipients notified (correction, destruction, withdrawal) and date | |
| Response sent: date, channel, by whom | |
| Reviewed by (qualified person) | |
```

## 5. Decision worksheet

```markdown
### Decision worksheet: <internal reference>
| Step | Finding | Status | Article |
|---|---|---|---|
| Right(s) invoked (R1–R7); anything outside them | | | LAW.4, IR.12, IR.28–IR.29 |
| Requester verified; capacity checked | | | IR.3(1)(c), IR.3(3), IR.13 |
| Data found: systems and categories | | | — |
| Deadline (with the arithmetic) | | | IR.3(1)(a) |
| Extension: ground and advance notice | | | IR.3(1)(a) |
| Access limits: LAW.9(1)(a)–(b), LAW.16(1)–(6); for copies, IR.6 (and LAW.9/LAW.16 only as a reading to confirm); rights of others; other individuals' data | | | LAW.9, IR.5, IR.6 |
| Correction: restriction while checked; documents destroyed after; recipients notified | | | IR.7, IR.22, LAW.17 |
| Destruction: IR.8(1) case; data still needed (LAW.4(5) and IR.8(1)(a): reviewer); LAW.18 retention; recipients and backups | | | LAW.4(5), IR.8, LAW.18 |
| Withdrawal / marketing: stop; recipients notified; other bases | | | IR.12, IR.28(3), IR.29(3) |
| Refusal ground (IR.3(2)) in both language versions, on the Arabic (narrower) reading, with reasons | | | IR.3(2) |
| Draft response type | | | — |
| Qualified reviewer's decision | | | — |
```

Status marks are those in `pdpl-basics.md`: Evidenced / Not evidenced / Unknown / Not applicable.

## 6. Pending draft (not in force)

Where a deadline is calculated: draft Art. 3 (secondary source) would deem a request not fulfilled within 30 days, extendable by 30, to be rejected, so the data subject could then complain to SDAIA. Where the complaint period is mentioned: draft Art. 37 (secondary source) would remove the 90-day limit. See `pending-draft-2026.md`.
