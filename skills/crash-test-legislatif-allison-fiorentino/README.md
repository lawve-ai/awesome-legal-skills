# crash-test-legislatif

Un skill Claude qui éprouve un texte normatif comme on teste un logiciel : il lui envoie des scénarios de fait adverses, repère où il casse, vérifie chaque difficulté sur les sources réelles, propose une réécriture elle-même testée, et remet le tout dans un rapport d'essai.

## À quoi il sert

- Préparer une note critique, un amendement ou une contribution doctrinale sur un texte.
- Anticiper le contentieux d'une réforme, du côté du demandeur comme du défendeur.
- Blinder un projet de texte (loi, décret, accord collectif, clause type) avant son adoption.
- Construire un support de TD à partir des failles d'un texte.

## Comment il fonctionne

1. **Banc d'essai.** Le skill récupère la lettre officielle du texte, sa version antérieure s'il est modificatif, ses travaux préparatoires et son voisinage : normes supérieures, articles liés, décrets d'application, accords collectifs. Il recherche systématiquement les « répliques », c'est-à-dire les textes qui répètent encore une règle que la loi a modifiée.
2. **Anatomie.** Le texte est décomposé en propositions normatives (si, alors, pour qui, dans quel délai, sous quelle sanction), avec ses seuils, ses durées, ses termes flous et ses silences.
3. **Batterie d'attaques.** Neuf familles : vides, frontières, collisions, contournements, effets pervers, indéterminations, temps, preuve et sanction, effectivité. Chaque difficulté est démontrée par un petit cas pratique daté et chiffré, où une seule condition fait défaut ; les dates sont calculées par script.
4. **Contre-épreuve.** Chaque difficulté est confrontée à la jurisprudence, au droit de la non-discrimination, au droit de l'Union, aux principes généraux et à la doctrine administrative. Les décisions sont lues et pesées selon leur autorité (arrêt publié, inédit, cour d'appel). Une difficulté neutralisée par une source sort du rapport pour l'annexe des fausses alertes ; un choix délibéré du législateur est signalé à part.
5. **Qualification.** Nature (discordance certaine, incertitude, risque, hypothèse empirique), gravité de 1 à 4, exposition contentieuse justifiée en une ligne, puis ordre des corrections.
6. **Réparations.** Réécriture rédigée comme un amendement ou une modification réglementaire, avec son coût et sa propre contre-épreuve (renvois, non-régression, scénarios adverses).
7. **Contre-expertise.** Relecture critique du rapport avant livraison, consignée dans un journal.

## Ce qu'il produit

Un rapport rédigé qui s'ouvre sur un mode d'emploi (codes, familles, étoiles), puis : fiche d'identité du texte, verdict en cinq lignes, tableau de qualification, bulletin de résistance par famille, anatomie, fiches de difficulté, réparations, et quatre annexes (fausses alertes, vérification des sources avec ce qui a été lu, grille des étoiles, journal de contre-expertise).

Formats : **rapport complet** (par défaut), **flash** (les cinq difficultés majeures, dans la conversation), **ré-essai** (retester une version corrigée).
Points de vue : **neutre et symétrique** (par défaut), **rédacteur**, **contentieux**, **doctrine**, **pédagogie**.

## Exemples de demandes

- « Fais passer le crash-test à l'article L. 1321-4 du code du travail. »
- « Crash-test flash de cet amendement, point de vue contentieux. »
- « Teste cette clause de mobilité avant que je l'insère dans l'accord d'entreprise. »
- « Ré-essai : voici la version corrigée, compare avec le premier rapport. »

Premier essai réalisé : l'article L. 1321-4 du code du travail, dans sa rédaction issue de la loi n° 2026-403 du 26 mai 2026. Le skill a relevé douze difficultés, dont une discordance certaine : les articles R. 1321-2, R. 1321-3 et R. 1323-1 maintiennent le dépôt au greffe que la loi a supprimé.

## Domaines du droit

La méthode vaut pour tout texte normatif, quelle que soit la matière. Les exemples intégrés au skill sont pris en droit du travail, terrain riche en seuils et en intérêts opposés, mais rien ne l'y cantonne. La qualité du résultat dépend surtout de l'accès aux sources de la matière concernée.

## Prérequis

**Connecteurs recommandés**

| Besoin | Connecteurs |
|---|---|
| Textes officiels, à date | LibreJustice, OpenLegi (Légifrance), GoodLegal |
| Jurisprudence en texte intégral | LibreJustice, GoodLegal ; Judilibre en complément |
| Droit de l'Union et droits étrangers | Legal Data Hunter |

**Capacités à activer dans Claude** : recherche web (travaux préparatoires, amendements, rapports) et exécution de code (calcul des dates des scénarios).

Sans connecteur, le skill se rabat sur la recherche web : il fonctionne, mais le résultat est moins fiable et le tableau de vérification le signale.

**Complément facultatif** : le skill `travaux-preparatoires`, s'il est installé, est mobilisé pour l'étude des travaux parlementaires.

## Installation

1. Télécharger le skill depuis Lawve.
2. L'importer dans Claude : Personnaliser > Compétences > Ajouter.
3. Connecter au moins un connecteur de textes officiels et un connecteur de jurisprudence, puis activer la recherche web et l'exécution de code.

## Limites

- Le skill ne voit que ce que ses sources lui donnent. Il indique le périmètre balayé et ne proclame jamais l'exhaustivité.
- Il mesure la robustesse technique d'un texte au regard de l'objectif que lui assignent ses auteurs, non son opportunité politique.
- Les étoiles et l'exposition contentieuse sont des repères indicatifs, non des mesures.
- Un rapport complet demande de nombreuses recherches et prend du temps ; le mode flash est plus rapide.
- Il ne remplace pas la relecture d'un juriste. Il la rend plus rapide et vérifiable : chaque source citée figure dans un tableau indiquant ce qui en a été lu (texte intégral ou sommaire).

## Contenu du dossier

```
crash-test-legislatif/
├── SKILL.md                         méthode complète, en huit étapes
├── README.md                        ce fichier
└── references/
    ├── familles-d-attaques.md       questions génératrices et modèles de scénarios pour les neuf familles
    └── rapport-type.md              plan du rapport, mode d'emploi et grille des étoiles
```

## Fiche de dépôt Lawve

| Champ | Proposition |
|---|---|
| Titre | crash-test-legislatif |
| Description courte | Éprouve un texte normatif (loi, décret, amendement, accord collectif, clause) par des scénarios adverses : failles vérifiées sur la jurisprudence réelle, qualifiées, réparées par une réécriture testée, remises en rapport. |
| Catégorie | legal-research |
| Juridiction | FR |
| Langue | fr |
| Licence | AGPL-3.0, comme les précédents skills de l'autrice (à confirmer) |

## Autrice

Allison Fiorentino, Maître de Conférences HDR en droit privé, Université de Rouen Normandie, membre du CUREJ (UR 4703).

## Avertissement

Ce skill est un outil d'aide à l'analyse. Ses résultats doivent être vérifiés par un juriste avant toute utilisation. Il n'a aucun lien avec les éditeurs des bases et des connecteurs qu'il interroge.
