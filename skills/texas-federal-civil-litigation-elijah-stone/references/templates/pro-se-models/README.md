# AOUSC Pro Se Model Complaints

Source: Administrative Office of the United States Courts (AOUSC), *Forms — Pro Se*, Rev. 12/16. Available from `https://www.uscourts.gov/forms/pro-se-forms`. The four model complaint forms in this folder are official, downloadable, fillable PDFs designed for self-represented federal-court litigants.

## When to use these models

These pro se forms are **fallback baselines** — not preferred templates for represented parties. Counsel should default to `references/templates/complaint.md` (the richer attorney-level shell) and `references/templates/complaint-drafting-notes.md` (section-by-section guidance).

Use a pro se model when:

1. **Sanity-checking a stripped-down complaint.** The pro se forms reflect the AOUSC's view of the absolute minimum a federal complaint must contain. If your draft is missing something the pro se form requires, revisit it.
2. **Drafting for a self-represented litigant.** If the user is helping a pro se party (or is one), these are the official forms.
3. **Borrowing boilerplate paragraphs.** The diversity-jurisdiction allegations, amount-in-controversy block, and Rule 11 certification at the end of each form are well-drafted and reusable.
4. **Quick reference for elements.** The breach-of-contract and negligence forms include AOUSC-blessed framing for those claim elements.

## The four models

| Form | Title | Use case | File |
|---|---|---|---|
| Pro Se 1 | Complaint for a Civil Case | General civil case (any cause of action — generic structure) | `form-1-civil-complaint.md` |
| Pro Se 2 | Complaint and Request for Injunction | Suits seeking injunctive relief (TRO / preliminary / permanent injunction); adds venue and TRO/PI sections | `form-2-injunction.md` |
| Pro Se 3 (filename "Pro Se 4" on the form itself) | Complaint for a Civil Case Alleging Breach of Contract | Diversity contract suits | `form-3-breach-of-contract.md` |
| Pro Se 4 (filename "Pro Se 5" on the form itself) | Complaint for a Civil Case Alleging Negligence | Diversity tort suits | `form-4-negligence.md` |

(Note: AOUSC numbers Pro Se forms 1 through 7. Forms 5–7 are for prisoner § 1983 claims and pro se actions against the federal government, which we don't bundle here.)

## Common structure across all four forms

Every pro se complaint form has:

1. **Caption** — court, division, parties, case number, jury-trial checkbox
2. **I. The Parties to This Complaint** — plaintiff and defendant identification with full contact information
3. **II. Basis for Jurisdiction** — federal question vs. diversity; diversity allegations and amount in controversy
4. **III. Statement of Claim** — short and plain statement under Rule 8(a)(2); facts mapped to elements
5. **IV. Relief** — damages, equitable relief, basis for amounts
6. **V. Certification and Closing** — Rule 11 certification, signature block

Forms 2, 3, and 4 deviate from Form 1 only in the Statement-of-Claim section, which adds claim-specific scaffolding (TRO/PI factors; contract elements; negligence elements).

## How these inform the attorney-level template

Compare a pro se form to `references/templates/complaint.md`:

| Pro Se forms | Attorney template (`complaint.md`) |
|---|---|
| Single jurisdictional section combining FQ + diversity | Separate Jurisdiction and Venue sections with full statutory cites |
| No Conditions Precedent section | Has FRCP 9(c) "all conditions precedent" allegation |
| One unstructured "Statement of Claim" | Structured Causes of Action with one count per claim, elements pleaded paragraph by paragraph |
| Generic "Relief" section | Detailed Prayer for Relief with categories (actual, exemplary, statutory penalties, attorney's fees, costs, declaratory, injunctive) |
| No conditions-precedent / statutory-notice subsection | Has separate subsection for DTPA § 17.505 / Insurance Code § 542A.003 / etc. notices |
| Rule 11 certification language as the body of the closing | Rule 11 satisfied via signature block; full bar-number/firm/contact details required by NDTX LR 11.1 / EDTX CV-11(b)(1) |

If you're building a polished complaint for filing in NDTX or EDTX, use the attorney template. Use the pro se forms as supplements — for the diversity-jurisdiction boilerplate, the Rule 11 closing, or to confirm minimum content.

## Raw text

The verbatim extracted text of each form lives alongside its `.md` companion as `*-RAW.txt`. Use the `.md` for drafting; consult the `.txt` to quote the exact form language verbatim.
