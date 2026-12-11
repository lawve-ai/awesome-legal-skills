# The referential: what is actually inside

Orders of magnitude (November 2026): ~6.3 million articles in force, France's the bulk, then the EU's, and each other country's own. Knowing the map prevents both false confidence (« it must be there ») and false absence (« only French codes »).

## By jurisdiction

Each jurisdiction's texts, their paths and the publisher they come from are in its focus file under [jurisdictions/](jurisdictions/): France's codes, laws, collective agreements and administrative doctrine, the EU's regulations and directives, Switzerland's, Belgium's, Luxembourg's, the Netherlands' and Canada's texts with every dated state their publisher serves, Senegal's, Tunisia's, Djibouti's and Benin's. Treaties (`INTL`, ~6,300 texts) are in [foreign-law.md](foreign-law.md).

## The 58 other countries held

Beyond France, the referential holds texts of these 58 countries and of no other. A country absent from the list has no text here: `search_norms` under its code returns nothing whatever the words, so say the text is not in the referential and go to [external-sources.md](external-sources.md).

- **Every version, from the official publisher**: Switzerland (`CH`), Belgium (`BE`), Luxembourg (`LU`), the Netherlands (`NL`), Canada (`CA`). Their focus files.
- **National collections of laws and codes**: Senegal (`SN`), Benin (`BJ`), Djibouti (`DJ`), Tunisia (`TN`), Morocco (`MA`), Algeria (`DZ`), Mali (`ML`), Mauritania (`MR`), Madagascar (`MG`), Togo (`TG`).
- **Curated codes**, family, nationality, civil status, civil, labour, criminal and procedure, in French: Burkina Faso (`BF`), Burundi (`BI`), DR Congo (`CD`), the Central African Republic (`CF`), Congo (`CG`), Côte d'Ivoire (`CI`), Cameroon (`CM`), Gabon (`GA`), Guinea (`GN`), the Comoros (`KM`), Niger (`NE`), Chad (`TD`), Rwanda (`RW`), Mauritius (`MU`), Haiti (`HT`).
- **In French translation, queried in French** (an Italian, German or Arabic query finds nothing): Germany (`DE`, the BGB, HGB, StGB and Grundgesetz whole); the civil and personal-status codes of Egypt (`EG`), Lebanon (`LB`), Syria (`SY`), Iraq (`IQ`), Jordan (`JO`), Armenia (`AM`), Peru (`PE`) and Vietnam (`VN`); family, divorce, adoption or private international law statutes of Serbia (`RS`), Angola (`AO`), São Tomé and Príncipe (`ST`), Nigeria (`NG`, Lagos State), Venezuela (`VE`) and the Dominican Republic (`DO`); and for Italy (`IT`, with its private international law statute), Spain (`ES`), Portugal (`PT`), Poland (`PL`), Romania (`RO`), Greece (`GR`), Hungary (`HU`), Austria (`AT`), Bulgaria (`BG`), Russia (`RU`), Ukraine (`UA`) and Turkey (`TR`), the constitution and a selection of articles from the civil, family, procedure and criminal codes.
- **Monaco** (`MC`): its private international law statute alone ([monaco.md](jurisdictions/monaco.md)).

A selection holds a few dozen articles (Italy's civil code 111, Spain's 28): an article missing from it is not in the referential, which says nothing of the law. A curated or translated code holds **one version**, `valid_from` empty: check the enactment date stated in the text against the date of the facts yourself.

## Slugs, URLs and keys

`https://librejustice.fr/norm/{juris}/{slug}/{article-key}`, keys lowercase: `1240`, `l761-1`, `r421-1`, `7-bis`. The jurisdiction segment tells apart the texts several countries name alike: `fr/code-civil`, `lu/code-civil`, `ch/code-civil`. Texts without numbered articles (circulaires, instructions, many BOFiP pages) are served as a single pseudo-article whose URL ends with `/`.

## Provenance: the `source` field

Every article carries its source. Official publishers: `legifrance`, `jorf`, `kali`, `bofip`, `eu-law`, `official-fr`, `fedlex` (CH), `lexwork` (Swiss cantons), `legilux` (LU), `justice_laws` (CA), `gesetze-im-internet.de` (DE). Government sites that are official but not always current: `dri.gouv.sn` (SN, a documentation site frozen since 2019), `sgg-mali.ml` (ML). Aggregators and secondary sources: `jafbase` (33,700 family-law articles), `africa-laws.org`, `natlex.ilo.org`, `archive.org`. For a contested point of another country's law, say which source the text comes from; an aggregator or stale government copy may lag a reform ([external-sources.md](external-sources.md)).
