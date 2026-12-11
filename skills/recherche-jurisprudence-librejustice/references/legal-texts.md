# Legal texts

Read with the five rules of [SKILL.md](../SKILL.md): never quote a provision from memory, quote what `get_norm` returned, link the article on its `url`, the date first, each text queried in its language.

The referential holds each jurisdiction's texts side by side: the versioned codes, statutes and regulations of France, Switzerland, Belgium, Luxembourg, the Netherlands and Canada, EU law, international treaties (including bilateral accords), the texts of 58 other countries, collective agreements, administrative guidance. Each jurisdiction's texts, their paths, their language and their publisher: its focus file under [jurisdictions/](jurisdictions/). Map, the list of the countries held and provenance: [corpus.md](corpus.md); a country absent from that list has no text here. Observed failure modes: [traps.md](traps.md). A court applying another country's law, and treaties: [foreign-law.md](foreign-law.md). Sources outside LibreJustice, when the referential lacks a text: [external-sources.md](external-sources.md).

## Two rules

1. **Date before text.** Identify the legally relevant date first (the attacked decision, the facts, the contract), pass it as `as_of` (both `get_norm` and `search_norms` take it; the search then matches the versions valid at that date), and say which version you quote (its validity window is in the response). The version in force today is the wrong one for most litigation.
2. **Name texts by their official name, under their country.** The `code` filter resolves slugs and exact official names, not usual names: « CEDH » and « Convention européenne des droits de l'homme » fail where « Convention de sauvegarde des droits de l'homme et des libertés fondamentales » works. A slug several countries share (`code-civil`, `code-des-obligations`, `code-du-travail`) names France's text unless `jurisdiction` names the country: pass both. When unsure, recover the slug from `facets.code` or from an inline `/norm/` link in a decision.

A `get_norm` response may also carry `commentaries`, outbound links (`url`) to doctrine anchored on the article. Context, never the norm: only the article text quotes as the provision.

## Three access paths, cheapest first

`get_norm` takes an article's or a text's `url`, or `code` with `article` (`code: "code-civil", article: "1240"`), and nothing else: no `query`, no `id`, and `text_id` only for a Légifrance or a BOFiP id. A slug several countries share, passed as `code`, reads France's text: for another country's, pass the `url`.

1. **Text and article known**: compose the URL directly, `https://librejustice.fr/norm/{juris}/{code-slug}/{article-key}` (`fr/code-civil`/`47`, `ch/code-des-obligations`/`337`, `sn/code-de-la-famille`/`40`, `intl/accord-franco-algerien-du-27-decembre-1968`/`7-bis`; `{juris}` is the enacting jurisdiction in lowercase, `fr`, `eu`, `intl` or an ISO country code; keys are lowercase, `l761-1` for L. 761-1). A wrong slug errors back with the closest ones: guessing then correcting is one call, a search is two. The root `/norm/{juris}/{code-slug}`, with no key, always answers and never carries `number`: a text with no articles (circulaire, publication decree) comes back whole, one with articles comes back as its table of contents in `articles`, bodies joined when the text is short. On a text you do not know, read the root first. **To read a chapter, fetch the division, not its articles.** Table of contents entries with `kind: "section"` carry the url of the division, the path of its segments (`/norm/fr/code-civil/livre-i/titre-v`), that `get_norm` takes: it returns every article of that division with its body, where walking them one by one costs one call each. Past the inline reading budget the bodies drop out, `omitted` says how many, and each entry `url` still fetches its own article. An article carries its `section` too, the division enclosing it: its `url` reads the neighbouring articles in one call. A Légifrance id or permalink (LEGIARTI, LEGITEXT, LEGISCTA, JORFARTI…) goes in `text_id` as is, and so does a BOFiP id (`BOI-…`), with `article` for one paragraph.
2. **Text known, article unknown**: `search_norms` with the `code` filter (slug or exact name), its `jurisdiction`, and a descriptive query on the subject in the text's language; a text its country enacts in several languages (Switzerland, Belgium, Canada) answers in any of them. Within one named text, ranking is reliable. When the relevant date is known, pass `as_of` here too: hits are the versions valid at that date, not today's.
3. **Text unknown**: descriptive query plus the `jurisdiction` filter (`FR`, `EU`, `INTL`, or an ISO country code `SN`, `DZ`, `BE`…), then read `facets.code` to see which texts concentrate the matches and re-query with the winner. With no `jurisdiction`, ranking puts French, EU and treaty law first, above every other country's texts: for another country's law, set `jurisdiction` from the first query, or name the country in the query (« divorce au sénégal »), which scopes it to that country's law. A query that IS a text's name, official or usual (« code civil du sénégal »), or its number with its nature, NOR or CELEX (« décret n° 2026-929 », « 32016R0679 »), returns the text itself as a num-less first hit whose `url` is the `/norm/{juris}/{slug}` entry point: the cheapest way to recover a slug. Still **don't trust a bare descriptive search beyond its top hits**: the corpus is millions of articles dominated by circulars and orders, the `total` is OR-matched noise, and body-text sources keep crowding treaty searches: the `jurisdiction` and `code` filters remain the robust path.

## Texts of a period or of a type

`jurisdiction` takes a dotted path to one type of text, in its publisher's terms: `FR.LOI` (every law, organic ones also under `FR.LOI.ORGANIQUE`), `FR.DECRET`, `CH.LAW`, `CH.ORDINANCE`, `BE.DECREE`, `NL.LAW`, `CA.REGULATION`, `EU.DIRECTIVE`, `INTL.TREATY`; a region or a canton sits under its country (`CH.VD`, `BE.VLG`, `CA.QC`). `facets.jurisdiction` lists the paths present with their counts.

`valid_from` is the earliest entry into force of the versions served, which are those in force at `as_of`, else today. A text's publication counts as its first version: a new law falls in the window of its publication and of its entry into force, a code in the window where one of its articles changed. Each hit carries the `valid_from` of the version it serves, and its `valid_to` once that version has ended.

With no `query`, `search_norms` lists whole texts, the most recently changed first: the French laws of the last twelve months are `jurisdiction: "FR.LOI"` and `valid_from` a year back. Older laws amended in the window list too: the laws enacted in it are those whose title is dated inside it. A `query` with the same bounds keeps the articles on a subject that changed in the window. Past 20 texts, set `as_of` to the `valid_from` of the last hit and deduplicate by `url`.

## Official journals

A text's publication in an official journal, an individual measure such as an appointment, and the journals of other countries are searched with `search_notices`: read [notices.md](notices.md) first.

`fund: ["raa"]` searches the prefectures' recueils des actes administratifs, where signature delegations and prefectoral orders are published; `zone` takes the département (`["51"]`), `date_from` and `date_to` the publication dates. A hit is the act holding the words, and `get_notice` opens its `url` on that act; an act's number (`51-2026-11-19-00002`) finds it. To reach another act of a long recueil, search again with narrower words rather than reading the recueil through.

## Versions, renumbering, silence

- The response carries the full version timeline. When a text was recodified or an article renumbered (the French CESEDA in 2021: L. 313-11 → L. 423-23), **query both numbers**: each key has its own timeline and the decisive one depends on your date.
- « Not found » with an `as_of` means no version in force at that date under that key, not that the rule did not exist. Re-fetch without `as_of` to see the timeline, then chase the earlier numbering.
- Repealed texts stay served: the code de la nationalité française or an old CESEDA article at its date is one `as_of` away.
- Hits may repeat one article once per version: deduplicate by URL.

## Legal orders and hierarchy

State which legal order a provision belongs to, and flag the hierarchy when orders collide: a bilateral accord is lex specialis (the accord franco-algérien governs Algerian residence permits in France and derogates from the CESEDA), EU law primes national law in its field, a federal law primes a canton's or a province's within its field, and the Convention de sauvegarde binds every state that ratified it. When the question spans orders, fetch the provisions on each side.

## Chain with case law

Both directions, and always both in a dispute:

- Text → decisions: `search_decisions` with `legal_instrument` (any slug: a code, a treaty, a statute) or `legal_article` (`accord-franco-algerien-du-27-decembre-1968|7-bis`) finds the decisions applying the provision, with `seat` on the country whose courts you want, then read [case-law.md](case-law.md) before the first decision search.
- Decision → texts: decision full texts carry inline `/norm/` links on every cited provision; open them with `get_norm` rather than searching again.

## Present each provision

Things to say, not wording to reproduce: say them in the language the user writes in, under whatever headings that language calls for.

- Cite the provision with the official text name and article number, linking it on the `url` verbatim.
- Say which version you quote, its validity dates, and why that version governs the case (rule 1 above).
- Quote it verbatim, never truncating a sentence in a way that drops a condition or a negation.
- Give `source_url` when the user wants the official link: the article at its official publisher (Légifrance at the date served for French law, Fedlex, Justel, the BWB, Justice Laws…).
- Say where the text comes from when reliability matters: each hit carries a `source` field (official publishers like legifrance, eur-lex, fedlex, justice_laws vs aggregators like jafbase or archive.org, see corpus.md).

## Don't waste calls

- Known article → compose the URL, skip the search.
- The version timeline arrives with every fetch: no second call to ask « since when ».
- One search with the right filter beats five filterless reformulations; after two queries with no new candidate, change the filter (code, jurisdiction), not the synonyms.
