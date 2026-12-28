# Content format

One JSON file. The tool refuses a field it does not recognise, a missing field and any quotation that is not in its source.

```json
{
  "title": "Tenancy at 12 Orchid Road",
  "prepared_for": "the tenant's solicitor",
  "conclusion": "Do not sign yet. Two terms fall outside the tenant's limits.",
  "decisions": ["Whether to accept a deposit above two months' rent"],
  "not_checked": ["The inventory schedule was not supplied"],
  "sources": {"v1": "draft-1.docx", "v2": "draft-2.docx"},
  "sections": []
}
```

`sources` gives each document a short name. Paths are relative to the JSON file. The tool reads `.docx`, `.txt` and `.md`. It accepts other files, such as PDFs, but cannot confirm quotations from them and says so on the page.

A quotation always has three fields: `"quote"`, `"source"` (the short name) and `"place"` (such as `"clause 4"`). Copy the words exactly. Do not join separate passages with an ellipsis.

## Sections

`findings`: a breakdown of issues. `rating` is `high`, `medium`, `low`, `ok` or `open`. Leave out the quotation only for an inference. The page labels it as one.

```json
{"kind": "findings", "title": "What needs attention", "items": [
  {"rating": "high", "title": "Tenant pays for structural repairs", "explanation": "Cost is unlimited.",
   "action": "Move structural repairs to the landlord", "quote": "The Tenant bears all repairs", "source": "v2", "place": "clause 4"}
]}
```

`comparison`: positions side by side. `effect` is `better`, `worse`, `same` or `unclear` for our side. With two columns that both have quotations, the tool marks the changed words itself.

```json
{"kind": "comparison", "title": "What changed", "columns": ["First draft", "Second draft"], "rows": [
  {"label": "Deposit", "effect": "worse", "comment": "One more month tied up", "cells": [
    {"text": "Two months", "quote": "Deposit. Two months rent", "source": "v1", "place": "clause 3"},
    {"text": "Three months", "quote": "Deposit. Three months rent", "source": "v2", "place": "clause 3"}
  ]}
]}
```

`flow`: a process, test or decision. A step's `kind` is `start`, `step`, `decision`, `stop` or `end`. Every step must be linked. A flow cannot loop: end it in a `stop` step that says where to resume.

```json
{"kind": "flow", "title": "Can the tenant leave early?", "steps": [
  {"id": "a", "kind": "start", "label": "Tenant wants to leave"},
  {"id": "b", "kind": "decision", "label": "12 months passed?", "detail": "clause 2"},
  {"id": "c", "kind": "end", "label": "Give notice"},
  {"id": "d", "kind": "stop", "label": "No right to leave"}
], "links": [{"from": "a", "to": "b"}, {"from": "b", "to": "c", "label": "yes"}, {"from": "b", "to": "d", "label": "no"}]}
```

`timeline`: dated events in order. Add `"disputed": true` where the parties disagree.

```json
{"kind": "timeline", "title": "What happened", "events": [
  {"date": "3 March 2026", "event": "Landlord entered without notice", "quote": "entered the unit", "source": "letter", "place": "paragraph 2", "disputed": true}
]}
```

Any section can have a `"note"` of one or two sentences.
