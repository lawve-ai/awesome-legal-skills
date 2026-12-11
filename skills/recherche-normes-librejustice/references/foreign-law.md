# Another country's law, and treaties

Why it matters: nationality, filiation, civil status, family, succession and personal-status disputes are routinely governed by another country's law under the forum's conflict-of-laws rules, and residence litigation by bilateral accords. The court applies the foreign or treaty rule: the brief that quotes it exactly, dated and sourced, wins the point. Read the focus file of the forum and the focus file of the country whose law it applies.

## Working the corpus

- **Find a country's texts**: `search_norms` with `jurisdiction` set to the ISO code (`SN`, `DZ`, `MA`, `CM`, `CD`…), query in the language of its texts. The countries held, and how (official publisher with every version, national collection, curated code, French translation), are listed in [corpus.md](corpus.md): a country absent from that list has no text here, so say so and go to [external-sources.md](external-sources.md) rather than retry under other words. A code held in French translation is queried in French.
- **Find a treaty** (`jurisdiction: "INTL"`, ~6,300 texts): multilateral conventions under their **official** names, and bilateral accords. A treaty is one record whichever state publishes it: Switzerland's treaties in force (RS 0) and the Netherlands' hang on the same records as France's. Some carry their usual name (`accord-franco-algerien-du-27-decembre-1968`, with its avenants as versions), many the French décret that published them: « décret portant publication de l'accord… » with the country and the subject in the query finds them. Pass `as_of` to get the state applicable to your case.
- **From a decision**: decisions applying another country's law usually quote or reproduce it, with inline `/norm/` links when the cited text is in the corpus. The reverse chain finds the case law applying a provision: `search_decisions` with `legal_instrument: ["Code de la famille sénégalais"]` or `legal_article: ["Code de la famille sénégalais|166"]`, the text's exact title, and `seat` on the forum's courts.

## When the corpus does not have the text

Do not improvise from memory. In order:

1. Search the decisions: courts ruling on the point often reproduce the provision in their reasons. Quote it as « tel que cité par [decision, linked] » (as cited in), which is also how the court will receive it.
2. Go outside: the vetted external sources, their reflex chain and their own pitfalls are in [external-sources.md](external-sources.md). Say plainly that the text comes from outside the referential and from which source.

## How the forum receives another country's law

Each forum has its own rule on who establishes the content of foreign law and what happens when it cannot be established, given in its focus file: fetch it under the forum's jurisdiction and quote it, as for any provision. For a civil-status act drawn abroad, add the forum's rule on its probative force and the légalisation or apostille it requires.

## Hierarchy and lex specialis

- A bilateral accord derogates from the general statute in its scope: check the accord first, the code second.
- EU law primes national law in its field; the Convention de sauvegarde binds every state that ratified it ([europe.md](jurisdictions/europe.md)). When quoting a national provision in a field occupied by EU law, fetch the directive or regulation too.
- Older bilateral conventions (establishment, movement, social security) still bite: when the person is a national of a country with a convention with the forum state, search `INTL` for that country before concluding from the code alone.
