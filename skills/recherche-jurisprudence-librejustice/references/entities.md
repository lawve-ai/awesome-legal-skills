# Companies, public bodies and associations

Read with the five rules of [SKILL.md](../SKILL.md): an entity's facts are given once `get_entity` has returned its page, linked on its `url`, and a decision or a notice the page lists is cited once read with `get_decision` or `get_notice`.

## Find the entity

`search_entities` searches the French directory. `query` takes one of:

- its name from its first word (« Société générale »), or a former name whole;
- an identifier: a SIREN (9 digits), a SIRET (14), a French VAT number, an RNA (`W` and 9 digits).

`category` keeps one kind: `company` (sole traders included), `public_body`, `association`, `law_firm`.

An identifier names one entity. A name also matches its namesakes: the entities that bore that exact name come first, then those whose name starts with it, those named in decisions before the others. Keep the hit that matches the user's description (form, town, activity) by its `siren` or `rna`, and when several fit, say which one you read.

## Read its page

`get_entity` takes a hit's `url` (`/entity/fr/…`) and returns the page:

- the identity: `name`, `name_history` with its dates, `legal_form`, `active`, `siren` or `rna`, the head office's `siret`, `vat_numbers`, `address`, `activity`, `created`, `workforce`, `establishments` and `open_establishments`;
- `officers` and published `accounts`, as the register lists them;
- the decisions linked to it: `decision_count`, `as_applicant` and `as_defendant`, `by_court`, `by_year`, and `decisions`, the 20 newest, each with the entity's `role` and the court's `ruling`; `next_page` is the url of the next 20, which `get_entity` reads;
- `notices`, each group with its `total` and its 10 latest.

## Go further

- A decision of the list is read with `get_decision` before anything is said of it ([case-law.md](case-law.md)): its `role` and `ruling` only orient.
- Its decisions on one issue, and those naming it when its page links few or none: `search_decisions` with its name quoted beside the issue's words (`"Société générale" devoir de mise en garde`). Decisions have no party filter.
- Every BODACC notice and every deed of a company: `search_notices` with its SIREN as `query`, under `fund: ["bodacc"]` or `["rne"]`; every JOAFE notice of an association, with its RNA ([notices.md](notices.md)).

## Say for each entity

- its name and its identifier, linked on its `url`, and the former name the user knew it by;
- the registry facts the question needs, as the page gives them;
- for its litigation, the decisions you read and the page's counts, given as the decisions linked to it, never the list alone; say it was never a party only once `search_decisions` on its name finds nothing.
