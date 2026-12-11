# The Netherlands

## Courts and their paths

`NL.COUR_SUPREME`, the Hoge Raad; `NL.COUR_APPEL`, the gerechtshoven; `NL.TRIBUNAL_PREMIERE_INSTANCE`, the rechtbanken; `NL.COUR_ADMINISTRATIVE`, the highest administrative courts (the Afdeling bestuursrechtspraak van de Raad van State, the Centrale Raad van Beroep, the College van Beroep voor het bedrijfsleven). Read the courts from `facets.seat`. Decisions are in Dutch: query in Dutch.

## `solution` is not set

Dutch decisions carry no `solution`: a sweep filtered on it returns nothing. Run each sweep without it, and sort the directions by reading each decision's operative part (« De beslissing », the dictum: « verwerpt het beroep », « vernietigt »).

## Who speaks

The Hoge Raad answers the cassation ground (« middel », « onderdeel ») under its « Beoordeling van het middel »; the Advocaat-Generaal's conclusie, often served beside it, decides nothing. A lower court sets out the facts and the parties' positions (« Het geschil », « De standpunten ») before its own reasons under « De beoordeling », and rules under « De beslissing ».

## Citing

The ECLI is the citation: « HR 12 maart 2021, ECLI:NL:HR:2021:<nr> », « Hof Amsterdam <datum>, ECLI:NL:GHAMS:<…> », « Rb. Den Haag 4 maart 2026, ECLI:NL:RBDHA:2026:4761 ». An ECLI goes in the query bare. `official_url` is the decision on rechtspraak.nl.

## Texts

`jurisdiction: "NL"` (`NL.CODE`, `NL.LAW`, `NL.DECREE`, `NL.ORDER`, `NL.REGULATION`, `NL.CIRCULAR`), read from the BWB in Dutch, with every version. Each book of the Burgerlijk Wetboek is its own text: article 6:162 BW is `/norm/nl/burgerlijk-wetboek-boek-6/162`, and in `search_decisions` filters `"burgerlijk-wetboek-boek-6|162"`. The texts whose slug carries `bes` (`burgerlijk-wetboek-bes-boek-6`) are the law of Bonaire, Sint Eustatius and Saba. The treaties in force for the Netherlands hang on the `INTL` records ([foreign-law.md](../foreign-law.md)).
