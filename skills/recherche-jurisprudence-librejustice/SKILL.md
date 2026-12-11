---
name: legal-research
description: "Research the law with the LibreJustice MCP tools: the case law, legal texts and official journals of European (France, Switzerland, Belgium, Luxembourg, the Netherlands, Monaco), African (Senegal, Morocco, Tunisia, Benin…) and Canadian law, the European Union, OHADA and the CEDH. Use whenever the user asks how courts rule on an issue or needs authorities for a brief, an appeal or an opinion (Cour de cassation, Conseil d'État, Bundesgericht, Hoge Raad, Supreme Court of Canada, courts of appeal); asks what a code, statute, treaty or collective agreement says or said at a given date, which version or which text applies, or which laws were enacted over a period; looks for a publication: a decree or an appointment in the Journal officiel, the Moniteur belge or the Swiss Recueil officiel, a prefecture's order, a BODACC or JOAFE notice, a company's deed, a public tender; or looks up a French company or association, its officers or the decisions naming it. Even if they never mention LibreJustice."
---

# Legal research (LibreJustice)

The user needs the law as a court will read it: the decisions whose reasoning states the proposition at hand, the provision in the version in force at the legally relevant date, the publication as its journal printed it, each linked and quoted verbatim. A paraphrase from memory is not a deliverable: models misremember article numbers, invent holdings and miss amendments.

The tools come from the LibreJustice MCP server; if `search_decisions` is missing from your session, connect it first: [references/install-mcp.md](references/install-mcp.md).

## Your first tool call: read the method and the jurisdiction

This page holds the rules every source shares. How to search, read and present each family of sources is in a method file, and what each jurisdiction does its own way (its courts and their paths, the language they write in, how a judgment shows who speaks, its texts and journals, how its lawyers cite) is in a focus file. **Your first tool call after loading this skill reads, with your file-reading tool, the method file of each family the question needs and the focus file of each jurisdiction it concerns**, and no LibreJustice call comes before them: the rules on this page are not enough to search, read or present any source. A dispute usually needs the decisions and the texts they apply: read both method files. A jurisdiction the research reaches later (the treaty or the EU law a court applies, the country whose law it applies) has its focus file read before its first call.

| The user needs | Tools | Method |
| --- | --- | --- |
| Court decisions: how courts rule, authorities, a line of case law, counts | `search_decisions`, `get_decision` | [references/case-law.md](references/case-law.md) |
| A legal text: an article at a date, which text applies, the laws of a period, a treaty, another country's code | `search_norms`, `get_norm` | [references/legal-texts.md](references/legal-texts.md) |
| A publication: an official journal's act or appointment, a prefecture's act, a company's or an association's notice, a company's deed, a public tender | `search_notices`, `get_notice` | [references/notices.md](references/notices.md) |
| A French company, public body or association: its identity, officers and accounts, the decisions and notices naming it | `search_entities`, `get_entity` | [references/entities.md](references/entities.md) |

| The question concerns | Focus |
| --- | --- |
| France | [references/jurisdictions/france.md](references/jurisdictions/france.md) |
| Switzerland, the Confederation or a canton | [references/jurisdictions/switzerland.md](references/jurisdictions/switzerland.md) |
| Belgium, the federal state, a region or a community | [references/jurisdictions/belgium.md](references/jurisdictions/belgium.md) |
| Luxembourg | [references/jurisdictions/luxembourg.md](references/jurisdictions/luxembourg.md) |
| The Netherlands | [references/jurisdictions/netherlands.md](references/jurisdictions/netherlands.md) |
| Monaco | [references/jurisdictions/monaco.md](references/jurisdictions/monaco.md) |
| Canada, the federation or a province | [references/jurisdictions/canada.md](references/jurisdictions/canada.md) |
| The European Union, the CJUE, the CEDH and the Convention | [references/jurisdictions/europe.md](references/jurisdictions/europe.md) |
| OHADA and its member states (Senegal, Côte d'Ivoire, Benin, Mali, Burkina Faso, Niger, Togo, Cameroon, Gabon, Congo…), the UEMOA, CEDEAO and CEMAC courts, the African Court on Human and Peoples' Rights | [references/jurisdictions/ohada.md](references/jurisdictions/ohada.md) |
| Morocco, Tunisia, Algeria, Mauritania, Egypt, Lebanon | [references/jurisdictions/maghreb-mashreq.md](references/jurisdictions/maghreb-mashreq.md) |
| Madagascar, Djibouti, the Comoros, Haiti and the other states with a few decisions | [references/jurisdictions/other-states.md](references/jurisdictions/other-states.md) |

A court applying another country's law, or a treaty, is in [references/foreign-law.md](references/foreign-law.md); which countries' texts are held, and in which language, is in [references/corpus.md](references/corpus.md).

## Five rules for every source

1. **Nothing appears in the answer unless you read its full text in this session**: a decision with `get_decision`, a provision with `get_norm`, a publication with `get_notice`, an entity's page with `get_entity`. This holds for support, contrary authority, analogy and lead alike. A hit's `ai_summary`, `court_summary`, `snippet`, `description` or preview is not reading.
2. **Quotation marks quote a text you fetched, nothing else.** Every quoted string is copied character for character from a `get_decision`, `get_norm` or `get_notice` text of this session: not opened means not quotable. A quotation is **one continuous span of one single text**, cuts marked […]: merging passages, or sources, into one pair of quotation marks is fabrication; two passages are two quotes. A sentence reporting a source in your own voice (« la cour retient que… », "the court found that…", „das Gericht hielt fest…") is prose, never a quotation. A quotation stays in the language of the text it copies; a translation goes beside it, outside the quotation marks, as yours.
3. **Every decision, provision and publication named anywhere is a markdown link** to its `url` verbatim: `[Cass. (Belgique), 31 octobre 2024, C.18.0113.F](https://librejustice.fr/decision/…)`, `[Article 162, Burgerlijk Wetboek Boek 6](https://librejustice.fr/norm/nl/…)`. Never reconstruct or shorten a URL. `official_url` and `source_url` give the official publisher's page when the user wants it.
4. **Date first.** Identify the legally relevant date before the first call (the facts, the contract, the attacked decision) and pass it as `as_of` to `get_norm` and `search_norms`: the version in force today is the wrong one for most disputes. Say which version you quote and why it governs.
5. **Query each source in its own language.** Decisions and journals are found by the words their authors wrote, and each focus file says which language that is, court by court. A court or a legislature working in several languages gets every sweep once per language.

Cite only what the tools returned.

## The answer

The shape is the user's: the format they asked for, or the one their earlier answers were in, in the language they write in. The method files say what the answer has to carry for each family, the focus files how each jurisdiction's sources are cited; none of it is wording to reproduce.

Before sending, check every link against a call of this session, every quoted string as one continuous block of a fetched text, and every date against the version or the publication it belongs to. Fix rather than flag: what you cannot point at is opened now or deleted, along with every claim resting on it.
