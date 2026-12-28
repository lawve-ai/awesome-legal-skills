---
name: visual-brief
description: Turn finished legal analysis into a page a lawyer can see at a glance, with a breakdown of issues, side-by-side comparison tables, decision diagrams and timelines, each tied to exact quotations. Use for "show me", "visualise this", "put it in a table", "compare these side by side", "draw how this clause works", "draw the process", any request for a diagram or table of a legal document, or when a result has many issues, versions, steps or dates that would be hard to follow as text.
---

# Visual brief

Show the analysis. Do not add to it. The page is one HTML file that opens in any browser, prints, and works offline. It contains no scripts and sends nothing out, so it can hold client material.

## When to make one

Make a page without being asked when a finished result has any of these:

- four or more issues with different levels of risk;
- two or more versions or documents compared on three or more terms;
- a process or legal test with a branch;
- five or more dated events.

Otherwise answer in text. A short answer does not need a page. If the user has said they prefer text, do not make one.

## Steps

1. Finish the analysis and its checks first. The page must not be where a conclusion appears for the first time.
2. Choose the fewest sections that answer the user's question. One is often enough.

   | The lawyer needs to see | Section |
   |---|---|
   | What matters most, and why | `findings` |
   | How versions or positions differ | `comparison` |
   | What happens next, or how a test applies | `flow` |
   | What happened, and what is disputed | `timeline` |

3. Write the content as JSON in the matter folder, using [the format](references/content.md). Put the answer in `conclusion`. Copy each quotation from the source. List everything unread or uncertain in `not_checked`.
4. Build it:

   ```sh
   python "<this skill>/scripts/build_brief.py" brief.json --out brief.html
   ```

   If a quotation is refused, open the source and correct the quotation. Never remove the quotation to make the error go away, and never write the HTML yourself.
5. Compare the page's content with the analysis. Every rating, effect and comment must match it. A diagram must show each exception that the text relies on.

Do not upload or publish the page unless the user asks.

**Reply:** the conclusion in one or two sentences, a link to the page, what the lawyer must decide, and what was not checked. Do not repeat the page.
