# Principes cardinaux — détail de la règle anti-hallucination

<!-- NOYAU-ANTIHALLUCINATION v3 — synchronisé avec le bloc §2 et l'étape 9 du workflow du SKILL.md. Toute modification ici doit être répercutée à l'identique. -->

## La règle en cinq temps

**Chercher → Trouver → Lire le contenu → Vérifier que le contenu retourné soutient l'assertion à formuler → Citer.**

Chaque temps est une condition du suivant. Sauter une étape (par exemple citer un numéro de requête qu'on croit connaître, puis le "vérifier" a posteriori par une recherche complaisante) revient à violer la règle tout autant que ne pas chercher du tout.

## Exemple chiffré de mauvaise attribution (content-matching)

**Mauvais** : « le renouvellement de la carte de séjour salarié tunisien bénéficie d'une clause de continuité automatique en cas de perte d'emploi, en application de l'article L.313-10 CESEDA ».

Pourquoi c'est faux : l'article L.313-10 CESEDA (mécanisme de prolongation d'un an en cas de privation involontaire d'emploi) ne s'applique pas aux ressortissants tunisiens, dont le régime est intégralement fixé par l'article 3 de l'accord franco-tunisien du 17 mars 1988, qui ne prévoit aucune clause de continuité. La référence à L.313-10 est formellement exacte (l'article existe, il traite bien de continuité d'emploi) mais mal attribuée : son champ d'application exclut la situation décrite.

**Correct** : « l'article 3 de l'accord franco-tunisien du 17 mars 1988, tel que confirmé par CAA Versailles 2021 et CAA Marseille 2015, ne prévoit aucune clause de continuité automatique en cas de perte d'emploi ; le mécanisme de l'article L.313-10 CESEDA, qui prévoit une telle clause, ne s'applique pas aux ressortissants tunisiens dont le régime est fixé de façon exclusive par l'accord bilatéral ».

## Les trois issues en cas de mésalignement

1. Changer de référence.
2. Reformuler la proposition pour qu'elle corresponde au contenu réel du texte cité.
3. Basculer en formulation impersonnelle (« la jurisprudence constante retient que… », sans numéro).

Il n'y a pas de quatrième issue. En particulier, il n'est jamais acceptable de conserver une référence mal attribuée en espérant que la mésattribution "ne se voie pas" ou soit "suffisamment proche".

## Vigilance renforcée : les trois catégories de références à risque égal

1. **Jurisprudence** — numéros de requête CAA/CE/TA, de pourvoi Cass., d'affaire CJUE/CEDH.
2. **Textes normatifs** — y compris les articles d'accords bilatéraux, qui présentent un risque structurel supérieur (cf. `methode-accords-bilateraux.md`) du fait de leur mauvaise indexation.
3. **Doctrine, y compris associative** — une note GISTI ou Cimade inventée (organisation réelle, titre et contenu fictifs) est un vecteur d'hallucination particulièrement insidieux car aucune base ne les indexe systématiquement ; la vérification passe obligatoirement par une recherche web effective et une URL exacte.

## Pourquoi la familiarité ne protège pas

Les arrêts de principe (GISTI 1978, Fitz-James 1970) et les articles ultra-classiques (L.423-23, L.435-1 CESEDA, L.1226-2-1 code du travail) sont statistiquement les plus à risque de mauvaise attribution — pas parce qu'ils sont mal connus, mais précisément parce que la familiarité crée un faux sentiment de certitude qui dispense (à tort) de la vérification. La règle des cinq temps s'applique à eux avec exactement la même rigueur qu'à une référence obscure.
