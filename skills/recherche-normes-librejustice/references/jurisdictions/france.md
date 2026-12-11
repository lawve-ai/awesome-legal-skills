# France

## Courts and their paths

Every French seat is rooted at `FR`, then the court type, then the court, then its chamber or room. Never pass a bare court type: `CA` is Canada's root, so a French cour d'appel searched under `CA` returns Canadian courts or nothing; write `FR.CA`, `FR.CC.SOCIALE`.

- Cour de cassation, by chamber: `FR.CC.C1_CIVILE`, `FR.CC.C2_CIVILE`, `FR.CC.C3_CIVILE`, `FR.CC.COMMERCIALE`, `FR.CC.SOCIALE`, `FR.CC.CRIMINELLE`, `FR.CC.CHAMBRE_MIXTE`, `FR.CC.ASSEMBLEE_PLENIERE`.
- Courts of appeal: `FR.CA.<CITY>`, the city in capitals with underscores (`FR.CA.PARIS`, `FR.CA.AIX_EN_PROVENCE`, `FR.CA.BASSE_TERRE`, `FR.CA.SAINT_DENIS_DE_LA_REUNION`), then the chamber (`FR.CA.PARIS.P5.C6`, `FR.CA.SAINT_DENIS_DE_LA_REUNION.SOCIALE`).
- First instance: `FR.TJ.<CITY>` and its rooms (`FR.TJ.PARIS.REFERES`), the commercial courts `FR.TCOM`, the labour courts `FR.CPH`.
- Conseil d'État: `FR.CE.C1` to `FR.CE.C11` (its chambers), `FR.CE.SECTION_CONTENTIEUX`, `FR.CE.ASSEMBLEE`, `FR.CE.AVIS`. Administrative courts of appeal: `FR.CAA.BORDEAUX`, `FR.CAA.DOUAI`, `FR.CAA.LYON`, `FR.CAA.MARSEILLE`, `FR.CAA.NANCY`, `FR.CAA.NANTES`, `FR.CAA.PARIS`, `FR.CAA.TOULOUSE`, `FR.CAA.VERSAILLES`. Administrative courts `FR.TA.<CITY>` (`FR.TA.CERGY_PONTOISE`).
- Beside them: `FR.CONSTIT`, `FR.TC`, `FR.CNDA` (asylum), and the authorities `FR.CNIL`, `FR.DDD`, `FR.ADLC` (competition), `FR.AMF`.

A path the base does not hold errors back with the paths under its parent. Decisions are in French.

`publication` reads the Cour de cassation's own grading (`PUBLIE_RAPPORT`, the strongest, `PUBLIE_BULLETIN`, `LETTRE_CHAMBRE`, `COMMUNIQUE`, `INEDIT_BULLETIN`) and the Conseil d'État's (`PUBLIE_LEBON`, `MENTIONNE_LEBON`, `INEDIT_LEBON`); lower courts carry none.

## Judges, compositions and tracks

A judge sitting by function and a composition of the bench are `formation` paths, under the court type: take them from `facets.formation`. A track has no axis of its own: a kind of référé, a QPC, an avis or a referral is reached by the article that founds it, with `legal_article`. Cross the two when both matter, for instance `formation: ["FR.TA.JUGE_REFERES"]` with `legal_article: ["code-de-justice-administrative|L521-2"]`.

- Juge des référés: `"FR.TA.JUGE_REFERES"`, `"FR.CAA.JUGE_REFERES"`, `"FR.CE.JUGE_REFERES"`, `"FR.TJ.JUGE_REFERES"`, `"FR.TCOM.JUGE_REFERES"`, `"FR.CPH.JUGE_REFERES"`.
- JEX, JAF, JLD, JCP, juge des enfants: `"FR.TJ.JEX"`, `"FR.TJ.JAF"`, `"FR.TJ.JLD"`, `"FR.TJ.JCP"`, `"FR.TJ.JUGE_ENFANTS"`.
- Juge or conseiller de la mise en état: `"FR.TJ.MISE_EN_ETAT"`, `"FR.CA.MISE_EN_ETAT"`.
- Premier président, delegates included: `"FR.CA.PREMIER_PRESIDENT"`, `"FR.CC.PREMIER_PRESIDENT"`. The JLD's rétention and psychiatric-care orders are appealed to the premier président of the cour d'appel.
- Cour de cassation, by the code its decisions print: `"FR.CC.RESTREINTE"` (F), `"FR.CC.SECTION"` (FS), `"FR.CC.PLENIERE"` (FP).
- Single judge, three or five judges: `"FR.TA.JUGE_UNIQUE"`, `"FR.TA.A_TROIS"`, `"FR.CAA.A_CINQ"`, and so on under each court type. A court type alone (`"FR.TJ"`) matches every formation under it.

Tracks, by `legal_article`:

- Référé-suspension, référé-liberté, référé mesures utiles: `"code-de-justice-administrative|L521-1"`, `"code-de-justice-administrative|L521-2"`, `"code-de-justice-administrative|L521-3"`.
- Référé précontractuel and contractuel: `"code-de-justice-administrative|L551-1"`, `"code-de-justice-administrative|L551-13"`.
- Référé-provision, référé-expertise, référé-constat: `"code-de-justice-administrative|R541-1"`, `"code-de-justice-administrative|R532-1"`, `"code-de-justice-administrative|R531-1"`.
- Civil référé, for urgency or a manifestly unlawful disturbance: `"code-de-procedure-civile|834"`, `"code-de-procedure-civile|835"`; at the tribunal des activités économiques, `"code-de-procedure-civile|872"`, `"code-de-procedure-civile|873"`.
- Mesure d'instruction in futurum: `"code-de-procedure-civile|145"`.
- QPC: `"constitution-du-4-octobre-1958|61-1"`. By stage, ordonnance 58-1067 art. 23-1 (raised before a trial court), 23-2 (its transmission) and 23-5 (raised before the Conseil d'État or the Cour de cassation), as `"ordonnance-n-58-1067-du-7-novembre-1958-portant-loi-organique-sur-le-conseil|23-5"`. A Cour de cassation decision on a QPC cites the provision under review rather than these: there, put the words in the query, `question prioritaire de constitutionnalité` with `renvoyer` or `transmettre`, under `seat: ["FR.CC"]`.
- Avis: Cour de cassation `"code-de-l-organisation-judiciaire|L441-1"`, Conseil d'État `"code-de-justice-administrative|L113-1"`.
- Non-admission of a pourvoi at the Conseil d'État: `"code-de-justice-administrative|L822-1"`.
- Preliminary reference to the CJUE: `"traite-sur-le-fonctionnement-de-l-union-europeenne|267"`.

## Who speaks

At the Cour de cassation the ground of appeal (« moyen », « alors que… ») is the appellant's text even when it reads like a holding; the Cour answers under « Mais attendu » or « Réponse de la Cour ». The moyens annexés reproduce the loser's grounds, and with them the reasons of the court below: « par les motifs reproduits au moyen » attributes those motifs to the court below, never to the Cour. A cour d'appel names the judgment it reviews under « Décision déférée » and sets out the parties' claims before its « Motifs ». At the Conseil d'État the rapporteur public's conclusions (`search_in: ["conclusions"]`) decide nothing.

## Citing

The court and its chamber, the date, the number, then the publication: « Cass. 1re civ., <date>, n° <pourvoi>, publié au Bulletin », « CE, 13 juill. 2016, n° 387763, Lebon », « CA Paris, <date>, n° <RG> »; `get_decision` serves it composed as `citation`. Docket shapes: `19-20.682` at the Cour de cassation, `21/22203` at a cour d'appel, `387763` at the Conseil d'État, `21PA01295` at a CAA or a TA.

## Texts

`jurisdiction: "FR"`, read from Légifrance with every version:

- **99 codes**, versioned article by article back through recodifications. A recodification renumbers: query both numbers ([traps.md](../traps.md)).
- Lois and ordonnances (~17,500), décrets (~234,000), arrêtés (~732,000), décrets-lois, the Constitution and lois organiques, each Journal officiel publication linked to what it amends or repeals. Paths `FR.LOI`, `FR.LOI.ORGANIQUE`, `FR.ORDONNANCE`, `FR.DECRET`, `FR.ARRETE`, `FR.CODE`.
- **Conventions collectives** (~1,400, source `kali`): filter with the exact convention name in `code`.
- **Circulaires and instructions** (~44,000), the administration's reading, never the norm itself.
- **BOFiP** (6,288), the tax administration's doctrine, opposable under LPF art. L. 80 A; a `BOI-…` id goes in `text_id`.
- **Service-Public sheets** (~3,700, source `fiche_pratique`), information for the public, each linked to the articles it cites, never the norm.

A Légifrance id or permalink (LEGIARTI, LEGITEXT, LEGISCTA, JORFARTI…) goes in `text_id` as is. A slug several countries share (`code-civil`, `code-du-travail`) names France's text when no jurisdiction is set.

## Journals

`search_notices`: the Journal officiel (`FR.JORF`) and the ministries' bulletins (`FR.BO-…`) under `fund: ["jo"]`, the BODACC (`bodacc`), the JOAFE (`joafe`), public tenders (`marche`): [notices.md](../notices.md).

## Another country's law before a French court

Points of method the answer should reflect, each verified in current case law before building on a formulation:

- Since the twin arrêts of 28 June 2005, the French judge who declares a foreign law applicable must seek its content (of their own motion or at a party's request), with the parties' cooperation and personally if needed, and give the dispute a solution conforming to the foreign positive law. Where the content genuinely cannot be established, French law applies subsidiarily.
- The Cour de cassation controls only dénaturation of the foreign law, not its interpretation, which makes the documents placed before the judge decisive.
- The **certificat de coutume** (a written consultation on the foreign rule by any qualified jurist) is private evidence, weighed freely. A dated, sourced quotation of the foreign text is often stronger.
- For foreign **civil-status acts**, article 47 of the Code civil presumes their probative force, rebuttable when other documents, external data or the act itself establish irregularity, falsification or untruth. Légalisation or apostille conditions the act's effect in France, and an act drawn under a foreign judgment (jugement supplétif) is inseparable from that judgment, whose international regularity is controlled.
- A bilateral accord derogates from the general statute in its scope: the accord franco-algérien du 27 décembre 1968 governs Algerian nationals' residence in France, the CESEDA applying only where the accord is silent or refers back. Treaties France published hang on `INTL` records, many under the décret that published them.
- Outside the referential: JaFBase for family-law conventions and foreign family law before the JAF, the MEAE treaty base for every treaty France concluded ([external-sources.md](../external-sources.md)).
