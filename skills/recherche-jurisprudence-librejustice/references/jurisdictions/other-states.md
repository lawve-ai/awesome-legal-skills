# Madagascar, Djibouti, Haiti and the other states

## Courts and their paths

- Madagascar: `MG.COUR_SUPREME`, `MG.COUR_CASSATION`, `MG.COUR_CONSTITUTIONNELLE` (the Haute Cour constitutionnelle).
- Djibouti: `DJ.COUR_CONSTITUTIONNELLE`.
- Haiti: `HT.COUR_CASSATION`.
- A few decisions each: Mauritius (`MU`), Rwanda (`RW`), Burundi (`BI`), São Tomé and Príncipe (`ST`), Bulgaria (`BG`), Hungary (`HU`).

Read each state's courts from `facets.seat`. Most of these decisions are in French: read the language from the first hits and query in it. The courts of Madagascar, Djibouti and Haiti draft on the French model, the « moyen » being the appellant's text and the court answering under « Attendu que » or « Considérant ». Cite the court, the date and the number the title gives.

## Texts

- Djibouti (`DJ`): its Journal officiel as published, and its codes.
- Germany (`DE`): the BGB, HGB, StGB and Grundgesetz, whole, in French translation: query in French.
- The family, nationality, civil-status, civil and procedure codes of Madagascar and the other states the referential curates ([corpus.md](../corpus.md) lists them): each holds **one version**, `valid_from` empty, so date it yourself from the text and say which version and which `source` you quote ([traps.md](../traps.md)).

## Journals

Djibouti's Journal officiel, `search_notices` with `fund: ["jo"]` and `jurisdiction: "DJ"`.
