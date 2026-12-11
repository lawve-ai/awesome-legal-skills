# Critères de fiabilité des sources et liste noire

Ce fichier complète `sources-associatives.md` (qui liste des sources précises et leur rôle). Ici : les critères pour juger une source rencontrée en cours de recherche mais non répertoriée, et la liste noire des sources à écarter systématiquement. Applicable à toute recherche web_search/web_fetch, en complément des connecteurs MCP.

## Hiérarchie de fiabilité, du plus au moins fiable

1. **Source officielle primaire** — Légifrance, Journal officiel, sites institutionnels des juridictions (conseil-etat.fr, courdecassation.fr, conseil-constitutionnel.fr, curia.europa.eu, hudoc.echr.coe.int), sites des administrations (service-public.fr, ministère de l'Intérieur, DGEF, France Travail, CNAF, CNAM). Valeur normative ou quasi-normative selon le document.
2. **Doctrine associative de référence** — les sources listées dans `sources-associatives.md` (GISTI, La Cimade, ADDE, Défenseur des droits, etc.). Valeur doctrinale forte en pratique contentieuse, jamais normative — toujours la distinguer explicitement d'un texte de loi ou d'une décision de justice dans la rédaction.
3. **Doctrine institutionnelle non associative** — rapports parlementaires, études du Conseil d'État, avis du Défenseur des droits, publications de la DGEF, circulaires opposables. Fiabilité élevée mais à dater précisément (ces documents deviennent obsolètes vite en droit des étrangers).
4. **Presse juridique spécialisée identifiée** — Dalloz actualité, AJDA, Gazette du Palais, Lexbase, La Semaine Juridique — utile pour reconstituer le contexte ou commenter une jurisprudence, jamais comme substitut de la lecture de la décision elle-même. Toujours vérifier la date de l'article face à d'éventuelles évolutions postérieures.
5. **Blog ou site d'avocat individuel** — acceptable uniquement s'il cite lui-même ses sources primaires de façon vérifiable (numéro d'article exact, numéro de décision) ; jamais cité seul comme fondement d'une assertion, toujours en remontant à la source primaire qu'il cite.

Une source de rang inférieur ne peut jamais contredire une source de rang supérieur sans que la contradiction soit signalée explicitement à l'utilisateur.

## Critères pour juger une source non répertoriée

Avant de citer une source non listée dans `sources-associatives.md`, vérifier :
- **Auteur identifiable** : personne physique ou morale nommée, avec qualité vérifiable (avocat inscrit à un barreau, universitaire, association déclarée, administration).
- **Date de publication visible et récente** au regard de la matière (le droit des étrangers change vite — une note de plus de 2-3 ans mérite une vérification de non-obsolescence avant citation).
- **Sourcing interne vérifiable** : la source cite-t-elle elle-même les textes et décisions sur lesquels elle s'appuie, de façon à ce qu'on puisse remonter à la source primaire ?
- **Absence de conflit d'intérêt apparent** non signalé (contenu sponsorisé, plateforme commerciale déguisée en ressource juridique).

Si un doute subsiste sur au moins un de ces critères : ne pas citer la source seule, ou la signaler explicitement comme « source non vérifiée, à confirmer ».

## Liste noire — à écarter systématiquement

- Forums non modérés ou sites de questions-réponses juridiques grand public sans review (Yahoo Questions/Réponses et équivalents, forums généralistes).
- Blogs d'avocats ou de plateformes juridiques sans référence croisée vérifiable à une source officielle.
- Contenus générés par IA non datés ou non signés sur le droit des étrangers — matière trop mouvante pour s'y fier sans vérification de date et de source primaire sous-jacente.
- Sites de plateformes commerciales de « conseil juridique en ligne » dont le contenu n'est pas signé par un professionnel identifiable.
- Agrégateurs de contenu juridique généraliste sans mention d'auteur ni de date de mise à jour.
- Réseaux sociaux (threads Twitter/X, posts LinkedIn) comme source unique, même émanant d'un professionnel identifié — à la rigueur comme point de départ pour identifier une source primaire à vérifier ensuite, jamais comme référence citable en soi.

## Cas particulier — sources en langue étrangère (accords bilatéraux, droit comparé)

Pour les sources non francophones consultées dans le cadre d'un accord bilatéral ou d'un droit étranger comparé (cf. skill `accords-bilateraux`), privilégier systématiquement :
- Le site officiel du gouvernement ou du ministère de la Justice du pays concerné.
- Les bases de données juridiques officielles reconnues (ex. JORADP pour l'Algérie).
- À défaut, signaler explicitement l'absence de source primaire officiellement accessible et basculer sur la méthode de reconstruction par convergence jurisprudentielle (cf. §2 du SKILL.md principal).
