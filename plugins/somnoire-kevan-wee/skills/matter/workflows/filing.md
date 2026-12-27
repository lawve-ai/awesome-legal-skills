# Filing

Outcome: a document set that a lawyer can sign and file.

1. Confirm the court, the case number, the document to be filed and the applicable directions. Compute the last filing date through [deadline](deadline.md). Log `date-computed`.
2. Use **citecheck** on the final text, including footnotes. Each authority must exist, support its proposition at the pinpoint, and have its later treatment considered. Log `citations-verified` with `--covers` naming the submission.
3. Compare every statement of fact with the chronology or the evidence cited.
4. Use **bundlebuild** to check, correct and build the bundle. Open the result and test the index and page numbers. Log `bundle-preflight`.
5. Read each document for personal data, including identity numbers, addresses, contact details and account numbers. Ask the lawyer about anything private, privileged or subject to a sealing order. Log `personal-data-scan`.
6. If the submission changes, repeat step 2.
7. Follow [hand-over](hand-over.md). Do not file or serve.

**Reply:** whether anything prevents filing, the last filing date, unresolved citations, the bundle location, and matters the signing lawyer must confirm personally.
