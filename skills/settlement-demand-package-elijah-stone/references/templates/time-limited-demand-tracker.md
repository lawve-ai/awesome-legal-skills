# Time-limited demand tracker

## Contents

- [Register](#register)
- [Per-demand detail sheet](#per-demand-detail-sheet)
- [Standing rules](#standing-rules)


One row per demand or statutory notice, created the day it is sent. This is the firm's calendar of
record for demand deadlines; `backdocket` carries the same dates on the claim, and the two must
agree.

Keep the completed tracker in the matter folder, not in a shared scratch location — rows contain
claim-identifying information.

---

## Register

| # | Matter | Client | Track | Instrument | Recipient(s) | Sent | POD received | Amount demanded | Window closes | Status | Outcome |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | | | A / B / UM-UIM | Stowers demand · 542A notice · 541 notice · DTPA notice · UM/UIM demand | | | | | | Open · Extended · Expired · Accepted · Rejected · Countered | |

**Column notes**

- **Track** — A (third-party *Stowers*), B (first-party statutory notice), or UM-UIM. A UM/UIM demand
  is never Track A; see `references/templates/um-uim-demand-letter.md`.
- **Sent** — the date of actual transmission, per channel.
- **POD received** — date proof of delivery was obtained, and by what channel. The window runs from
  receipt, not from the letter's date.
- **Amount demanded** — on Track B, record the § 542A.003(b)(2) covered-property figure separately
  from the total; that figure is the fee denominator.
- **Window closes** — the stated date **and time**, with the time zone.

---

## Per-demand detail sheet

Copy one block per demand.

```
MATTER / BACKDOCKET CLAIM NO.: ______________________________
CLIENT:                        ______________________________
TRACK:                         A  /  B  /  UM-UIM
INSTRUMENT:                    ______________________________

RECIPIENTS
  Carrier ............... ____________________  addr verified [ ]
  Adjuster (individually) ____________________  addr verified [ ]   (Track B: required
                                                                     if damages sought
                                                                     from the adjuster)
  Insured / defendant ... ____________________  addr verified [ ]   (Track A; only if
                                                                     unrepresented)
  Defense counsel ....... ____________________  addr verified [ ]
  Excess / umbrella ..... ____________________  addr verified [ ]
  Client copy ........... ____________________  sent [ ]            (Track B: required
                                                                     by § 542A.003(c))

TRANSMISSION
  Channel 1 ......... certified mail   no. ______________  sent ____/____/____
  Channel 2 ......... courier          no. ______________  sent ____/____/____
  Channel 3 ......... email                                sent ____/____/____
  Secure link ....... expires ____/____/____  (window close + 30 days minimum)
  Acknowledgment received? ____/____/____   from ______________

PACKAGE
  Bates range .............. BSL-________-______ to ______
  Exhibit count ............ ______     Total pages ______
  Index reconciled? [ ]     Unredacted master retained? [ ]

NUMBERS
  Track A: demand amount ................ $__________  or "applicable policy limits" [ ]
           per-person limit demanded ..... $__________
           per-occurrence limit ........... $__________
           layer (primary / excess) ....... ____________
  Track B: § 542A.003(b)(2) amount ....... $__________   <-- fee denominator
           ch. 541 / ch. 542 / DTPA items . $__________   (stated separately)
           fees incurred to date .......... $__________   hours ______ × $______
           ratio modeled at 3 outcomes? [ ]  worksheet saved at ______________

DATES
  Sent ................................... ____/____/____
  Proof of delivery ...................... ____/____/____
  Window closes .......................... ____/____/____ at ______ CT
  Follow-up (close − 7) .................. ____/____/____
  Extension granted to ................... ____/____/____   (confirmed in writing [ ])
  Day 61 after notice (Track B) .......... ____/____/____
  Limitations ............................ ____/____/____
  Carrier-suit watch ends (Track B) ...... ____/____/____   (§ 542A.003(e))
  Answer filed by def. ___ ............... ____/____/____
  30 days after that answer .............. ____/____/____   (§ 542A.007(d) pleading;
                                                             plea in abatement)
  Entered in backdocket? [ ]  by ______  on ____/____/____

PRE-SEND CHECKS
  [ ] Track confirmed; instrument matches the track
  [ ] Track A: three Garcia elements on the face of the letter
  [ ] Track A: offer unconditional — forbidden-language search run on letter,
      enclosures, AND any draft release
  [ ] Track A: every insured on the policy released; no non-insured released
  [ ] Track A: wrongful-death beneficiaries all joined; survival authority established
  [ ] Track B: all three § 542A.003(b) contents present
  [ ] Track B: client-copy sentence present
  [ ] Track B: send date computed backward from limitations (limitations − abatement − 61)
  [ ] Damages conform to paid-or-incurred
  [ ] Liens disclosed as information, never as a condition
  [ ] Authorities verified this session; Authority Verification Table prepared separately
  [ ] Protagonist Rule applied to every case cited

RESPONSE LOG
  ____/____/____  ______________________________________________________
  ____/____/____  ______________________________________________________
  ____/____/____  ______________________________________________________

CLOSE-OUT
  Outcome ................................ ______________________________
  Closing letter sent (if expired) ....... ____/____/____
  Election letter received (Track B) ..... ____/____/____  conditions? [ ]
  Notice of intent to depose agent served  ____/____/____  (§ 542A.006(d))
  Settlement funded ...................... ____/____/____
  Release executed ....................... ____/____/____
  Court approval, if required ............ ____/____/____
```

---

## Standing rules

1. **The row is created before the demand is sent**, not after. A demand with no row does not go out.
2. **Every date in the detail sheet is duplicated in `backdocket` on the claim** the same day. A
   personal calendar is not the record.
3. **Extensions are written.** An oral extension is entered here and confirmed by email the same day.
4. **On expiration without acceptance, the closing letter goes out that day.**
   `references/transmission-and-proof.md` § 4.
5. **On a Track B file, the § 542A.007(d) and plea-in-abatement windows are calendared the moment
   any defendant answers** — both run 30 days from that answer.
