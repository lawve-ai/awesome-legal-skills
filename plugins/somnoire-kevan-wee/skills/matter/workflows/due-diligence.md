# Due diligence

Outcome: findings across a document collection, with coverage that can be proved.

If the user wants only a table of terms from a few documents, leave out the report date, the materiality threshold and step 6, and offer them at the end.

1. Confirm the transaction, our side, the materiality threshold, the review questions and the report date.
2. List every document with its identity and whether it can be read. Log `source-identified`. Compare the list with the index supplied and ask for what is missing.
3. Freeze the questions and the answer format, then test them on three different documents before the full review.
4. Use **document-set** to divide the work. Reviewers use **tabular-review** when the same questions go to every document and the result is a table, and **source-span-extraction** when the answers feed another program. Either way each answer carries its quotation. Every document needs a result. Log `all-sources-read`.
5. Open the passage behind every material finding and a sample of the "nothing found" answers. Log `quotations-match`.
6. Read across documents for conflicts, side letters, change-of-control triggers and consents that depend on each other.
7. List missing documents, unanswered questions and unreadable pages. Log `gaps-reported`.
8. Use **challenge** on the material findings. Log `challenge`.
9. Follow [hand-over](hand-over.md).

**Reply:** matters that could stop or reprice the transaction, then conditions and consents, then lesser points, with the coverage table and outstanding requests.
