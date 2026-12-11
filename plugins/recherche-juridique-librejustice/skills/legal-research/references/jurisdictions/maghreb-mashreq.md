# Morocco, Tunisia, Algeria, Mauritania, Egypt, Lebanon

## Courts and their paths

- Morocco: `MA.COUR_SUPREME`, the Cour suprême, which became the Cour de cassation (`MA.COUR_CASSATION`) in 2011: a line spanning that year is swept under both. `MA.COUR_CONSTITUTIONNELLE`, `MA.COUR_APPEL`.
- Tunisia: `TN.COUR_CASSATION`.
- Algeria: `DZ.COUR_CONSTITUTIONNELLE`.
- Mauritania (`MR.COUR_SUPREME`, `MR.COUR_APPEL`), Egypt (`EG.COUR_CASSATION`), Lebanon (`LB.COUR_CASSATION`): a few decisions each.

## Language

The Moroccan and Tunisian courts write in Arabic: query them in Arabic, then in French for the decisions served in French. An Arabic query word is also matched in its forms (article, clitic, pronoun suffix, plural ending): write the plain words. For the other states, read the language from the first hits and query in it. A quotation stays in the language of the text; a translation goes beside it, as yours.

## Who speaks

The cassation courts answer the « moyen » (الوسيلة) the appellant raised; their reasons run as « حيث » / « Attendu que » clauses after the summary of the grounds. Cite the court, its chamber, the date and the decision number the title gives.

## Texts

- Tunisia (`TN`): eight codes in French with their Arabic.
- Egypt (`EG`) and Lebanon (`LB`): their civil and personal-status codes in French translation, queried in French.
- Morocco (`MA`), Algeria (`DZ`), Mauritania (`MR`): family, nationality, civil-status, civil and procedure codes, curated: each holds **one version**, `valid_from` empty, so date it yourself from the text and say which version and which `source` you quote ([traps.md](../traps.md)). The Moroccan Family Code (Moudawana) circulates in several versions while its reform is pending: say which one you quote and as of when.

## Journals

Tunisia's Journal officiel, `search_notices` with `fund: ["jo"]` and `jurisdiction: "TN"`.
