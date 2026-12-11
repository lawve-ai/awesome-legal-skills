# Transmission, proof of delivery, and the response playbook

## Contents

- [1. What has to be provable](#1-what-has-to-be-provable)
- [2. Method — belt and suspenders, always](#2-method--belt-and-suspenders-always)
- [3. Addressing](#3-addressing)
- [4. The acceptance window, mechanically](#4-the-acceptance-window-mechanically)
- [5. Retention](#5-retention)
- [6. Calendar entries — set on the send date](#6-calendar-entries--set-on-the-send-date)
- [7. The response playbook](#7-the-response-playbook)
- [8. Two-minute pre-send check](#8-two-minute-pre-send-check)


A demand the firm cannot prove was delivered, on a date, with specified enclosures, is worth nothing
in the case that follows. On Track A the delivery record is an element of the *Stowers* claim; on
Track B it is the difference between a compliant § 542A.003 notice and a § 542A.007(d) fee sanction.
Treat transmission as part of the drafting, not as clerical follow-up.

## 1. What has to be provable

Six facts, each independently:

1. **What was sent** — the letter *and* every enclosure, as a single fixed artifact.
2. **To whom** — the correct person and entity, at an address tied to them.
3. **When it was received** — not when it was mailed.
4. **That the recipient could open it** — a corrupted or password-protected file that the carrier
   could not read is, on the carrier's telling, a demand it never had a reasonable opportunity to
   evaluate.
5. **When the acceptance window closed**, and that it closed without acceptance.
6. **That the client was copied**, where the statute requires it (Tex. Ins. Code § 542A.003(c)).

## 2. Method — belt and suspenders, always

Send by **at least two channels**, one of which produces third-party proof of delivery.

| Channel | Proves | Use it for |
|---|---|---|
| Certified mail, return receipt requested | Independent, dated delivery record | Always. The primary record. |
| Overnight courier with signature | Fast, dated, signed, trackable | Always, alongside certified. Faster than the certified card. |
| Email with a read receipt and a delivery receipt | Immediate notice; the adjuster's own reply is the best evidence of receipt | Always, as a supplement. Never as the only channel. |
| Secure file-transfer link | Carries a large PHI-bearing package | The exhibits. Set no expiration shorter than the acceptance window plus 30 days. |
| Carrier claim portal upload | Carrier-side timestamp | Where the carrier requires it. Screenshot the confirmation. |
| Fax | A dated confirmation page | Legacy carriers that still insist. Keep the confirmation. |

**Rules:**

- **Never send only a link.** A link that expires, breaks, or is blocked by the carrier's firewall is
  the carrier's argument that it never received the package. Send the letter itself as an attached
  PDF and use the link for the exhibit volume.
- **Send one merged, flattened, Bates-numbered PDF** of the letter plus exhibits where size permits,
  with a second copy split by tab. One artifact is far easier to authenticate than fourteen.
- **Do not password-protect** unless the carrier requires it; if it does, transmit the password by a
  separate channel on the same day and log both.
- **Ask for written acknowledgment of receipt** in the first line of the cover email. Most adjusters
  give it, and an adjuster's "received, thanks" email is better evidence than a signature card.

## 3. Addressing

- **The carrier**, at the claim address and to the named adjuster, plus the claims department at the
  address on the policy or the correspondence.
- **The adjuster individually**, where the adjuster is a target of a Track B notice — Tex. Ins. Code
  § 542A.003(a) requires notice to **each person from whom damages are sought**. Skipping the adjuster
  and then suing the adjuster is a self-inflicted defect.
- **The insured/defendant**, on Track A. This is the step most often skipped and it matters twice:
  the insured is the person whose personal assets are exposed, and the insured's knowledge of the
  demand is part of the story if the carrier later says it evaluated reasonably. Send a plain-language
  cover letter to an **unrepresented** insured; if the insured is represented, send to counsel only.
- **Excess and umbrella carriers**, separately, where they are known. A demand of the primary limit
  does not reach an excess layer.
- **The registered agent**, if the carrier is unresponsive. Look it up on the Texas Secretary of
  State or TDI record; do not guess.
- **Defense counsel**, if counsel has appeared or has written on the claim — and copy the carrier
  anyway.

Verify each address the day of transmission. An address pulled from a six-month-old letter is a
returned envelope.

## 4. The acceptance window, mechanically

- **State a date and a time**, with the time zone. "Through 5:00 p.m. Central on Friday, October 3,
  2026."
- **Set the date from expected receipt**, and build in courier transit. If the demand is delivered
  Friday afternoon, a window ending 30 calendar days later gives the carrier fewer than 20 business
  days.
- **On confirmed receipt, send a one-line confirming email** restating the deadline date. That email
  is the cleanest proof of both receipt and the window.
- **Grant a reasonable, reasoned extension in writing.** It removes the carrier's best argument and
  costs a week. Confirm the new date in writing and update the tracker.
- **On expiration without acceptance, send the closing letter the same day** — short, factual:
  what was sent, when it was received, what the deadline was, that it passed, and that the offer is
  withdrawn. Do not argue in it. That letter, plus the delivery proof, is the exhibit.

## 5. Retention

Into the matter folder and into `backdocket`, the day of transmission:

- The final outgoing PDF (letter + exhibits), exactly as sent, with its hash if the tooling produces
  one.
- The cover email with full headers.
- Certified-mail receipt and, when it arrives, the return card or the USPS tracking record.
- Courier tracking record with the signature image.
- Portal or fax confirmation screenshots.
- Every acknowledgment, extension request, and extension grant.
- The client-copy transmittal on a § 542A.003 notice.
- The closing letter, if the window expires.

Nothing here is a "keep the email in the sent folder" task. If it is not in the matter record, it
does not exist when the case is tried three years later.

## 6. Calendar entries — set on the send date

| Entry | Track | Why |
|---|---|---|
| Demand/notice sent | Both | Anchors everything else |
| Proof of delivery received | Both | Starts the real clock |
| Acceptance deadline | A | The date the offer closes |
| Follow-up at deadline minus 7 | A | Last chance to grant an extension or answer a question |
| Day 61 after notice | B | Earliest permissible filing date |
| Limitations date | Both | The outer bound; the reason for the whole schedule |
| Carrier-filed-suit watch, days 1–61 | B | § 542A.003(e) dismissal window |
| 30 days after each defendant's answer | B | § 542A.007(d) pleading window and any plea in abatement |

Enter them in `backdocket` the same day, on the claim, not in a personal calendar. Log the demand in
`references/templates/time-limited-demand-tracker.md`.

## 7. The response playbook

**No response at all.** Document it and close the window on schedule. On Track A, silence in the face
of a proper demand is the *Stowers* case. Do not extend indefinitely to keep the conversation alive —
an open-ended demand is not a demand.

**"Send us more information."** Distinguish two things. A genuine request for a specific missing
record is worth answering, and a short extension with it. A serial request for information the
package already contains is a delay tactic; answer it once, by Bates cite, in writing, and hold the
deadline.

**A request to inspect (Track B).** Grant it, promptly and in writing. Chapter 542A contemplates the
carrier's reasonable opportunity to inspect and § 542A.005 abatement is available where a requested
inspection was denied. Refusing trades a small tactical gain for an abatement.

**A counteroffer below limits (Track A).** The demand is not accepted. Say so explicitly, in writing,
and state whether the demand remains open and until when. Negotiating past the deadline without
saying what happened to the demand is the fastest way to lose the argument that the demand was ever
refused.

**A conditional or partial acceptance (Track A).** Treat it as a rejection and say so. A carrier that
accepts "subject to" anything has not accepted.

**An election of legal responsibility (Track B).** Read it for conditions immediately — a conditioned
election is ineffective to obtain dismissal under Tex. Ins. Code § 542A.006(e). Then serve a **notice
of intent to take the elected agent's deposition** and calendar the follow-up; § 542A.006(d) switches
off the § 542A.007 fee limits if the carrier cannot produce the agent.
`chapter-542a-notice.md` § 6.

**A suit filed by the carrier before day 61 (Track B).** Move to dismiss without prejudice under
§ 542A.003(e). The standard is "shall."

**Acceptance.** Confirm in writing the same day, restating the amount, the releasing parties, and
that the release is a full and final release of the identified insureds. Do not add a term. Then move
to the funding, release-execution, court-approval-if-required, and lien-resolution sequence —
`stowers-demand.md` § 8 for the capacity issues, and `backdocket` for the settlement record.

## 8. Two-minute pre-send check

- [ ] Letter and every exhibit merged into one Bates-numbered PDF; the PDF opens on a clean machine.
- [ ] Index reconciled against the actual enclosures.
- [ ] Addresses verified today, including the adjuster individually where required.
- [ ] Two channels selected, one with third-party proof of delivery.
- [ ] Acceptance window stated as a date, time, and time zone.
- [ ] Client copy sent and the client-copy sentence present, on a § 542A.003 notice.
- [ ] Calendar entries created in `backdocket`.
- [ ] Tracker row created in `references/templates/time-limited-demand-tracker.md`.
