# Méthode de vérification des accords bilatéraux franco-étrangers

La France a une soixantaine d'accords bilatéraux en vigueur régissant la circulation, l'emploi et le séjour de ressortissants étrangers (source DGEF/ministère de l'Intérieur) — pas seulement les accords franco-algérien, franco-marocain et franco-tunisien, les plus fréquemment rencontrés en pratique. La liste inclut notamment 12 pays d'Afrique subsaharienne (Bénin, Burkina Faso, Cameroun, RCA, Congo-Brazzaville, Côte d'Ivoire, Gabon, Mali, Mauritanie, Niger, Sénégal, Togo) et divers accords de mobilité professionnelle (Maurice, Cap-Vert, Russie, Géorgie, Inde, Équateur, Monténégro, Serbie, Bosnie-Herzégovine).

**Un accord bilatéral peut exister même sans fiche rédigée dans ce document.** Vérifier systématiquement l'existence d'un accord applicable à la nationalité en cause avant d'appliquer le CESEDA de droit commun — la page DGEF est le point de vérification systématique.

## Étape 1 — Vérifier l'existence et la portée de l'accord

1. Identifier la nationalité du ressortissant concerné.
2. Vérifier l'existence d'un accord bilatéral applicable (liste DGEF, ou web_search « accord bilatéral France [pays] séjour circulation emploi »).
3. Si un accord existe, identifier sa clause de renvoi éventuelle au droit commun (déterminante pour la portée de l'exclusion du CESEDA — cf. SKILL.md §8) :
   - **Franco-algérien (27 décembre 1968, modifié par avenants 1985, 1994, 2001)** : aucune clause de renvoi identifiée à ce jour → régit la matière de façon complète, exclusion totale du CESEDA sur les points qu'il couvre.
   - **Franco-marocain (9 octobre 1987)** : clause de renvoi à l'art. 9 → exclusion partielle (le volet salarié est exclu, mais le volet vie privée et familiale reste invocable sous L.435-1 car l'accord ne le traite pas — CAA Toulouse 16/07/2025 n°23TL03060 pt 7).
   - **Franco-tunisien (17 mars 1988, modifié 2008)** : clause de renvoi à l'art. 11 → portée à clarifier au cas par cas (l'art. 7 quater traite de la VPF, mais les cours continuent d'examiner le volet VPF de L.435-1 — incertitude à exploiter en faveur du demandeur selon le sens du dossier).

## Étape 2 — Rechercher le texte consolidé

Les outils de recherche par mots-clés échouent structurellement sur les accords bilatéraux : pas de LEGIARTI stable unique, modifiés par plusieurs avenants successifs, texte consolidé accessible en pratique uniquement par consultation directe de la fiche Légifrance dédiée.

- Tenter `OpenLegi:rechercher_dans_texte_legal` avec le nom exact de l'accord.
- Tenter `Legal Data Hunter:resolve_reference` — **échec confirmé en pratique** sur ce type de requête (accord franco-algérien testé, `resolved: false`), ne pas s'y fier en priorité.
- Tenter web_fetch direct sur la fiche Légifrance consolidée si l'URL est connue ou trouvable par web_search.

## Étape 3 — Si le texte consolidé n'est pas directement accessible : reconstitution par convergence jurisprudentielle

Méthode validée sur deux cas réels (accord franco-algérien, accord franco-tunisien) : quand le texte source n'est pas indexé directement, la jurisprudence CAA/CE qui le cite et l'applique de façon répétée et concordante permet de reconstituer fidèlement le texte et sa portée.

1. Rechercher via `OpenLegi:rechercher_jurisprudence_administrative` des décisions CAA/CE citant l'article de l'accord en cause.
2. Réunir plusieurs décisions (idéalement 3 ou plus) citant le même texte.
3. Vérifier la concordance textuelle exacte entre les décisions — si le texte cité est identique mot pour mot dans plusieurs arrêts indépendants, la reconstitution est fiable.
4. Citer l'article reconstitué en précisant la source de la reconstitution (numéro CETATEXT de la décision la plus autoritative ou la plus récente) et en signalant explicitement dans le livrable que le texte est reconstitué par convergence jurisprudentielle plutôt que lu directement dans le texte consolidé.
5. Si une seule décision isolée cite l'article, sans concordance vérifiable : confiance faible (§10 SKILL.md), le signaler explicitement et chercher une décision supplémentaire avant de trancher.

## Étape 4 — Vérifier le niveau de preuve exigé (le cas échéant)

Les arrêts récents servant à la reconstitution donnent souvent aussi une indication sur le niveau de preuve exigé pour la disposition en cause (ex. justification de continuité de séjour, preuve matérielle vs attestations informelles) — l'extraire et l'intégrer à la stratégie contentieuse le cas échéant.

## Exemples de reconstitution déjà réalisée (à réutiliser comme précédent, pas comme vérité figée — revérifier si le dossier diffère)

- **Accord franco-algérien, art. 6** : titre VPF de plein droit, texte identique confirmé dans 5+ arrêts CAA 2015-2026.
- **Accord franco-algérien, art. 7 bis a)** : CR 10 ans après 3 ans de résidence, confirmé CAA Versailles 09/07/2020 (CETATEXT000042147496).
- **Accord franco-tunisien, art. 3** : titre salarié 1 an renouvelable, aucune clause de continuité automatique en cas de perte d'emploi (contrairement à L.313-10 CESEDA, inapplicable aux Tunisiens) — confirmé CAA Versailles 2021, CAA Marseille 2015.
- **Accord franco-tunisien, art. 10 f)** : titre 10 ans de plein droit après 10 ans de séjour régulier CONTINU (hors période étudiant) — CAA Marseille 28/04/2026 (CETATEXT000054036786), arrêt le plus récent et le plus précis sur le test de continuité.

**Avertissement de maintenance** : ces reconstitutions doivent être revérifiées si le dossier traité soulève une question non couverte par les précédents ci-dessus, ou si une réforme législative/un avenant récent est susceptible d'avoir modifié le texte. Ne jamais les recopier sans un nouveau contrôle de recherche si le contexte du dossier diffère sensiblement.
