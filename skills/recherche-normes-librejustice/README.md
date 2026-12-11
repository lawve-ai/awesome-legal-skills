# Recherche de normes

**Cette compétence trouve la bonne version du bon texte, à la date qui compte.**

L'assistant doit citer la disposition exacte, dans sa version en vigueur à la date juridiquement pertinente, mot pour mot et avec un lien. Une paraphrase de mémoire ne suffit pas, car les modèles se trompent de numéro d'article et manquent les modifications.

## Trois règles qu'elle applique pour vous

- **Elle ne cite aucune disposition de mémoire.** Chaque article est récupéré, cité mot pour mot et lié à sa page.
- **Elle établit la date avant de chercher le texte.** Elle identifie d'abord la date qui compte : celle de la décision attaquée, des faits ou du contrat. Puis elle cite la version en vigueur à cette date, avec ses dates de validité, et précise laquelle c'est. Dans la plupart des litiges, la version d'aujourd'hui n'est pas la bonne.
- **Elle nomme les textes par leur nom officiel, sous leur pays.** « CEDH » échoue là où « Convention de sauvegarde des droits de l'homme et des libertés fondamentales » aboutit. Un code civil ou un code du travail existe dans plusieurs pays : elle dit lequel elle lit.

## Les articles renumérotés

Un article renuméroté vit sous deux clés, avec deux chronologies : [L. 313-11](https://librejustice.fr/norm/fr/code-de-l-entree-et-du-sejour-des-etrangers-et-du-droit-d-asile/l313-11) du CESEDA jusqu'à son abrogation, puis [L. 423-23](https://librejustice.fr/norm/fr/code-de-l-entree-et-du-sejour-des-etrangers-et-du-droit-d-asile/l423-23) depuis le 26 août 2021. Une recherche sur le seul numéro actuel manque toutes les décisions rendues sous l'ancien. La compétence travaille donc les deux numéros, récupère les deux chronologies et lance la recherche de jurisprudence sous les deux clés.

Un « non trouvé » avec une date signifie qu'aucune version n'était en vigueur à cette date. La compétence relance alors la recherche sans date et lit la chronologie complète avant de conclure.

## Couverture

La compétence couvre les textes consolidés et versionnés de chaque juridiction que réunit LibreJustice : les codes et lois français avec le Journal officiel, les bulletins des ministères, les conventions collectives, le BOFiP, les circulaires et les fiches pratiques de Service-Public ; le droit fédéral et cantonal suisse ; le droit belge, néerlandais, luxembourgeois, canadien et québécois ; les textes et journaux de pays africains (Tunisie, Djibouti, Mali, Algérie, Madagascar, Maroc…) ; le droit de l'Union et les traités, consolidés avenant par avenant. S'y ajoutent les codes de 58 pays (famille, état des personnes, civil…), beaucoup en traduction française, pour les contentieux où un juge applique la loi d'un autre pays : asile, nationalité, famille internationale.

Elle interroge chaque texte dans la langue où il est servi : le néerlandais pour une loi des Pays-Bas, le français pour un code traduit. Sur [librejustice.fr](https://librejustice.fr), cela représente ~6,3 millions d'articles en vigueur. Le corpus est resynchronisé quotidiennement.

## Prérequis

Elle s'installe sous le nom `legal-research` et s'utilise avec le [connecteur LibreJustice](https://lawve.ai/@librejustice/connector/librejustice), dont elle explique l'installation s'il manque. Le connecteur est gratuit. Sur ChatGPT, l'[application LibreJustice](https://chatgpt.com/plugins/plugin_asdk_app_6a053194fe5c81918e1a3b98ab1f4d63) contient déjà le connecteur et la compétence. Ailleurs, le [guide d'installation](https://librejustice.fr/mcp-guide) décrit la connexion pas à pas pour chaque client.

Elle cherche aussi la jurisprudence et les journaux officiels. La fiche [recherche-jurisprudence](https://lawve.ai/@librejustice/skill/recherche-jurisprudence) installe la même compétence.
