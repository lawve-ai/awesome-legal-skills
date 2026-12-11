# Official journals and notices

Read with the five rules of [SKILL.md](../SKILL.md): a publication is cited only once `get_notice` has returned it, quoted as printed, linked on its `url`.

`search_notices` searches six funds, chosen with `fund`:

- `jo`: 24 official journals and bulletins. The French Journal officiel (`FR.JORF`) and the ministries' bulletins (`FR.BO-…`), the Swiss Recueil officiel (`CH`), the federal, regional and community editions of the Moniteur belge (`BE`, `BE.MB-VLG`…), the journals of Djibouti, Senegal and Tunisia. `jurisdiction` narrows to a country or to one journal.
- `bodacc`: the French companies' notices: creations, sales and transfers, changes, removals, accounts filed, collective proceedings.
- `rne`: the deeds French companies file at the register: statutes, minutes of meetings, appointments of directors, changes of capital. The words of `query` are searched in a deed's label, its types and its text, and a hit lands on the page holding them. A SIREN or a SIRET in `query` keeps that company's deeds, its other words searched within them; alone, it lists them newest filed first.
- `joafe`: the French associations' and corporate foundations' notices: creation, change of name, object or seat, dissolution.
- `marche`: public tenders open for bids (BOAMP, TED, buyers' platforms), filtered by `zone` (a département, `fr`, `eu`), `cpv` division, `nature` and `closing_within_days`. What is open changes every day: say the date you searched.
- `raa`: the French prefectures' recueils des actes administratifs (arrêtés, signature delegations, individual measures), filtered by `zone`, the département of the prefecture's seat (a regional prefecture sits in its seat's: `13`, `69`, `75`). A hit lands on the act holding the query's words, at its page, and an act's number in `query` finds its act. Without a `query`, name the fund.

## Search by words, not by meaning

`query` is a keyword search: every word must appear in the notice, without synonyms. Write the words the journal prints, in its language: the nature and the title of an act as the journal heads it (« décret relatif à », « loi portant »), the name of a company or an association as registered, the name of a person. An empty list means no notice carries all those words, not that nothing was published: drop a word, or change it for the one the journal would use, before concluding.

`date_from` and `date_to` (inclusive, `YYYY-MM-DD`) bound the publication date in every fund, the filing date of a deed.

Several journals searched at once give 5 hits each; one journal named gives up to `limit` (20). Hits come newest first.

## Pin the entity before its history

A name is not an identity: a company's or an association's words also match its namesakes, in other towns or with one word more. Open the notice that matches the user's description (town, form, activity), take the identifier it prints, then search that identifier alone to list every notice of that one entity:

- a company: its SIREN (9 digits) or SIRET, printed in the notice's registration line (« 123 456 789 RCS Paris »);
- an association: its RNA number (`W` and 9 digits).

The `entity` block of `get_notice` names the entity and its LibreJustice page, which `get_entity` reads; `search_entities` finds that page from a name or an identifier ([entities.md](entities.md)). Two entities with near-identical names are two entities: keep their notices apart.

## Read the notice

`get_notice` returns the publication as printed:

- an official journal's act: `visas`, `articles` (each with its `number`), `signatories`, the issue (`issue`), the act's `date` and its `published` date. An individual measure (an appointment, a delegation) is an act like any other.
- a BODACC or JOAFE notice: `fields`, label by label, grouped by `part` (the judgment, the change, the association), and `issuer` (the court or the registry).
- a prefecture's recueil: the act the url's `#page=N` lands on, whole when it fits, else its pages from there; `pages` and `page_count` say which part you read, and the same url with another `#page=` reads another.
- a company's deed: its label, its filing date (`published`) and its company (`entity`), and its text from the url's `#page=N`, read as a recueil is. A scanned deed comes with its `page_count` and no text: name it by its label and date, and say nothing of its content.
- a tender: `buyer`, `lots`, `deadline`, `criteria`, `procedure`, and `platform_url`, the buyer's page where the bid is filed, which no tool opens.

A notice carries several dates: the act's or the judgment's, the declaration's, the publication's. Name each date you give for what it is.

`norm_url` opens the consolidated text with `get_norm`: the version to quote for a provision in force, at the date that governs (read [legal-texts.md](legal-texts.md)). `official_url` is the publication at its official publisher.

## Say for each publication

- what it is and who issued it (the authority, the court, the registry), linked on its `url`;
- its dates, each named;
- what it decides or records, quoted from the fields or articles `get_notice` returned;
- for an entity's history, every notice found for that identifier, oldest to newest, and the search that found them.
