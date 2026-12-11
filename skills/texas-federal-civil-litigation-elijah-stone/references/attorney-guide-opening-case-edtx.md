# EDTX Case-Opening Reference (Civil & Miscellaneous Cases)

Source: U.S. District Court for the Eastern District of Texas, *Attorney Guide for Opening a Civil and Miscellaneous Case — Filing a Complaint or Other Case Initiating Document*, December 1, 2025. Full extracted text at `references/texts/edtx-attorney-guide.txt`.

This reference summarizes the operational steps an EDTX e-filer must take to open a new civil (cv) or miscellaneous (mc) case via CM/ECF and file the initial pleading. Use this when:
- A user asks how to file a complaint in EDTX (Sherman, Marshall, Tyler, Texarkana, Beaumont, or Lufkin division).
- A user asks about the new-case workflow, divisional clerk contacts, summons issuance, or the 24-hour post-shell-creation filing deadline under Local Rule CV-4.
- A user asks how parties must be entered into CM/ECF (Appendix A formatting rules).

## Top-line rules

1. **Open the case yourself.** Counsel (not the clerk) opens the public civil or miscellaneous case in CM/ECF and electronically files the initial pleading. *Sealed* case-initiating documents are submitted in **paper** to the clerk.

2. **Open and file at one time.** Even if you make an error during case opening (e.g., wrong party entry), do not open a second case for the same pleading. Get the case opened, docket the initiating event, and the clerk will correct errors within one business day.

3. **24-hour rule.** Local Rule CV-4 requires attorneys to electronically file the civil complaint within 24 hours of opening the shell civil case in ECF.

4. **No back-button on Pay.gov.** Once redirected to Pay.gov to pay the filing fee, do *not* press the browser back button — you will lose data or be double-billed. If double-billing occurs, email Finance@txed.uscourts.gov with: (1) case number, (2) date, (3) receipt number, (4) amount paid, (5) remitting attorney/firm.

5. **PDFs only**, max 50 MB each.

## Divisional clerk contacts (for emailed summons)

| Division | Email |
|---|---|
| Tyler | newcasetyl@txed.uscourts.gov |
| Beaumont | newcasebmt@txed.uscourts.gov |
| Marshall | newcasemsh@txed.uscourts.gov |
| Lufkin | newcaseluf@txed.uscourts.gov |
| Sherman | newcaseshm@txed.uscourts.gov |
| Texarkana | newcasetxk@txed.uscourts.gov |

## Workflow summary

**Part I — Enter case data (CM/ECF, after PACER login):**

1. Civil → Open a Civil Case under Case Opening.
2. Select case type, click Next through the warning screens.
3. Confirm awareness of Fed. R. Civ. P. 7.1(a)(1)/(2) disclosure-statement requirement.
4. Enter Office (division), Case type (cv or mc), and (for removed cases) the originating state-court name and number. Ignore the Lead case number, Association type, and Related cases boxes.
5. Add parties — one at a time. Always **search first** to avoid creating duplicates. If party doesn't exist, click "Create New Party" and follow Appendix A naming rules.
6. Click "Create Case" → confirm → note the assigned case number.
7. After initiating documents are filed, the Clerk's Office randomly assigns a district judge and magistrate judge.

**Part II — File initiating documents:**

1. Click Docket Lead Event hyperlink.
2. Select event from drop-down → confirm case number.
3. Select filer (party name); link yourself as attorney (set lead/notice options).
4. Select party against whom filed.
5. Upload main PDF (complaint, notice of removal, etc.) and attachments (civil cover sheet for complaints; per Local Rule CV-81 for removals).
6. For removals: enter state-court name and case number on the dedicated screen.
7. Answer IFP and "filed on behalf of USA" prompts.
8. If a fee is required, complete Pay.gov transaction (click Submit only **once**).
9. Review final text → click Next → review Notice of Electronic Filing (NEF).
10. Email proposed summons (AO 440) to the appropriate divisional clerk address.

## In forma pauperis (IFP)

The IFP motion/application is filed as a **separate document** using the appropriate motion event — *not* as an attachment to the case-initiating document.

## Party-name entry rules (Appendix A — selected)

Strict naming conventions to avoid CM/ECF database fragmentation:

| Situation | Last/Business Name field | Notes |
|---|---|---|
| Entity beginning with "The" | "Enrich Company, Inc." (drop "The") | Same for "City of Toledo," "Estate of …" |
| Social Security cases | "Commissioner of Social Security" (regardless of how complaint phrases it) | Catches HHS, Sec. of HHS, etc. |
| John Doe groups | Last: "Doe"; First: "John"; Party text: "I-X" or "Police Officers 1-10" | Never put numbers/letters in the name fields |
| Estates | Use executor as name; create alias for decedent with code "dec" | E.g., Last: "Smith"; Party text: "Executor of the Estate of …" |
| Individual with title | Last: "Haviland"; First: "James"; Party text: "Warden of Allen Correctional Institution" | Title goes in Party text, not name |
| Unknown spouse | Last: "Unknown Spouse, if any, of Kenneth M. Keller" | One-field entry |
| Union | Last: "Local 310 Building Laborers Pension Fund" | Reorder for searchability |

## Filing principles to follow each time

- Use PDF only; cap each file at 50 MB.
- Use search to find the best docket event before filing.
- In multi-defendant criminal cases, spread the entry to all defendants when appropriate.
- Don't open a new case to fix a docketing error if you can still docket the complaint in the existing shell.
- Link related documents.
- Attach a proposed order to every motion.
- Attach the proposed document to a motion for leave to file.
- Check the NEF to determine whether manual service is required.
- If a docketing error occurs, contact the Clerk's Office immediately.

## Cross-reference

- Local Rule CV-4 (Complaint, Summons, and Return) — `references/texts/edtx-local.txt` line 167; sets the 24-hour electronic-filing requirement.
- Local Rule CV-5 (Service and Filing of Pleadings and Other Documents) — `references/texts/edtx-local.txt` line 195; governs e-filing format generally.
- Local Rule CV-81 (Removed Actions) — `references/texts/edtx-local.txt` line 1189; required attachments for notices of removal.
- AO 440 summons template — `references/templates/summons-notes.md`.
- JS 44 civil cover sheet template — `references/templates/civil-cover-sheet-notes.md`.
