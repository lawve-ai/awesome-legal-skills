# The European Union and the Council of Europe

## The Court of Justice of the European Union

`EU.CJUE` holds the Court of Justice and the General Court, `EU.COMEU` the European Commission's decisions. Formations under `facets.formation` (`EU.CJUE.A_CINQ`, `EU.CJUE.JUGE_UNIQUE`). A judgment exists in the language of the case and in French and English: query in French, then in English.

The Advocate General's opinion decides nothing (`search_in: ["conclusions"]` reaches it, apart from the judgment). In a preliminary ruling the Court answers the questions the national court referred, and its operative part (« Par ces motifs, la Cour dit pour droit » / "On those grounds, the Court hereby rules") is the holding; the national court applies it to the case.

Cited by date, name, case number and ECLI: « CJUE, <date>, <name>, C-<n>/<yy>, EU:C:<yyyy>:<n> »; a General Court case is `T-<n>/<yy>`. A case number goes in the query bare.

## EU law

`jurisdiction: "EU"` (`EU.REGULATION`, `EU.DIRECTIVE`): regulations and directives, article by article (`directive-2008-115-ce-retour-des-ressortissants-en-sejour-irregulier`), with their visas (`visas`) and each recital (`considerant-18`), all the recitals at once under `considerants`. The treaties sit under the `eu` segment: `/norm/eu/traite-sur-le-fonctionnement-de-l-union-europeenne/267`, and so does the Charter of Fundamental Rights (`charte-des-droits-fondamentaux-de-l-union-europeenne`). A CELEX number or an act's number with its nature as the query (« 32016R0679 », « règlement (UE) 2016/679 ») returns the act itself. `source_url` is EUR-Lex.

EU law primes national law in its field: when a national provision implements a directive or sits in a field a regulation governs, fetch the EU text too, and search the CJUE's case law on it with `legal_article` (`"directive-2008-115-ce-retour-des-ressortissants-en-sejour-irregulier|15"`).

## The European Court of Human Rights

`INTL.CEDH` holds the Court's judgments and decisions since 1960, in French or English, many in English alone: every sweep runs in both. `ruling` gives the Court's word (Violation, Non-violation, Irrecevabilité…).

The Court reasons under « En droit » / "The law" and rules under « Par ces motifs » / "For these reasons"; the separate opinions annexed decide nothing. The Government's and the applicant's submissions are set out before the Court's assessment (« Appréciation de la Cour » / "The Court's assessment"): only the assessment is the Court's.

Cited by name, application number, date and paragraph: « CEDH, <date>, <X> c. <État>, n° <n>/<yy>, § <n> », "<X> v. <State>, no. <n>/<yy>, § <n>, <date>". An application number goes in the query bare.

## The Convention

The Convention de sauvegarde des droits de l'homme et des libertés fondamentales is named by that official name in `code`, « CEDH » and « Convention européenne des droits de l'homme » failing there: `/norm/intl/convention-de-sauvegarde-des-droits-de-l-homme-et-des-libertes-fondamentales/6`. Its protocols are their own texts under `INTL`. It binds every state that ratified it, and each national court applies it: in `search_decisions`, `legal_article: ["convention-de-sauvegarde-des-droits-de-l-homme-et-des-libertes-fondamentales|8"]` with that state's `seat` finds them.
