# Word export (only on request)

The result file is Markdown with a data head. A Word file is **only an export of that Markdown**, made when the user asks
for one (for example to circulate for signature). It is never a second source: if the content changes, change the Markdown,
run the check program, and export again. The JSON file is made by the check program, never from the Word file.

## How

1. Finish the Markdown result and run the check program (`SKILL.md`, step on the check program) first.
2. Make the Word file from the Markdown. If the environment has a Word skill, use it; or `pandoc <result>.md -o <result>.docx`
   if `pandoc` is installed. If neither exists, say so and give the Markdown.
3. Take the twelve sections in their fixed order as headings. Leave out the data head or show it as a short table of the
   fields (exporter, importer, country, path, tool, recommendation, review date); do not reword values.
4. Keep section 12 (technical check) word for word, with the sentence that it is no legal approval.
5. Name the three files at hand-over: Markdown, JSON, Word.

## What an export may add (own layout, no law)

These are working aids from the old template, never legal requirements:
- A **sign-off block** at the end: role (assessor, data protection officer, legal review if any), name, date, signature.
  Fill it only with what the user gives; never with a name or date of your own. The sign-off is not the decision in
  section 3 and does not replace it.
- An **action plan table** from the stops and the "what else to update" items: action, owner, due date, status. Owners and
  dates are asked, never invented.
- A **review triggers** list under section 9: the review date; an event that brings it forward (a new law on access to
  data in the country, an authority's action, a government request to the importer, a change of the adequacy decision, a
  court decision on it). Mark them as suggestions.

## What an export never does

- Show "approved", "passed" or "freigegeben", or a checked box that looks like an approval.
- Drop open points, stops or the "not checked" section to make the document look finished.
- Keep a Word file as the master and let the Markdown go stale.
