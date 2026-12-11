# [LibreJustice](https://librejustice.fr)

**Le plugin installe en une fois le connecteur LibreJustice et la compétence `legal-research`. Votre agent accède à la jurisprudence et aux textes, et suit une méthode pour les citer sans erreur.**

Le connecteur répond déjà seul. La compétence décide de ce que l'agent en fait : ce qu'il lit avant de citer, à quelle date il lit un texte et ce qu'il vérifie avant de présenter une décision comme une autorité.

## Ce que le plugin installe

| Composant | Rôle |
| -- | -- |
| Le [connecteur](https://lawve.ai/@librejustice/connector/librejustice) | Il donne accès à ~5,9 millions de décisions, reliées article par article à ~6,3 millions d'articles en vigueur et à leurs versions antérieures. Il compte six outils, dont deux pour les journaux officiels. |
| La compétence `legal-research`, sur les fiches [recherche-jurisprudence](https://lawve.ai/@librejustice/skill/recherche-jurisprudence) et [recherche-normes](https://lawve.ai/@librejustice/skill/recherche-normes) | Aucune décision n'entre dans la réponse sans avoir été lue en entier. Les citations sont reprises mot pour mot avec un lien, et le sort de la décision en appel ou en cassation est vérifié avant qu'elle serve d'autorité. Pour un texte, elle établit d'abord la date qui compte, puis cite la version en vigueur à cette date. Chaque juridiction a ses repères : ses tribunaux, la langue de ses juges, la façon d'y citer. |

## Le fonds

La jurisprudence couvre l'ordre administratif (tribunaux administratifs, cours administratives d'appel, Conseil d'État) et l'ordre judiciaire (Cour de cassation, cours d'appel, tribunaux judiciaires et de commerce, conseils de prud'hommes). S'y ajoutent le Conseil constitutionnel, le Tribunal des conflits, le Défenseur des droits, la CNIL, l'Autorité de la concurrence, l'AMF, la CEDH depuis 1960, la CJUE et la CNDA (seulement les décisions publiques). La jurisprudence d'autres pays européens (Suisse, Belgique, Luxembourg, Pays-Bas, Monaco), de 26 États africains (Sénégal, Maroc, Tunisie, Mali…), des cours de l'OHADA et du Canada se cherche dans le même moteur.

Les textes comprennent les codes et les lois, le Journal officiel relié à ce que chaque parution modifie ou abroge, les conventions collectives de la base KALI, les circulaires, le BOFiP, les fiches pratiques de Service-Public, le droit de l'Union et les traités et accords bilatéraux consolidés avenant par avenant. S'y ajoutent le droit fédéral et cantonal suisse, le droit belge, néerlandais, luxembourgeois, canadien et québécois, et les textes et journaux de pays africains (Tunisie, Djibouti, Mali…). Les codes de 58 pays, beaucoup en traduction française, servent aux contentieux où un juge applique la loi d'un autre pays.

Le connecteur cherche aussi dans 24 journaux officiels, dont le Journal officiel, les bulletins des ministères, le Recueil officiel suisse et les éditions régionales et communautaires du Moniteur belge. Il couvre les marchés publics ouverts et les annonces des entreprises (BODACC) et des associations (JOAFE).

Les textes se lisent tels qu'ils étaient en vigueur à la date choisie, avec l'historique de leurs versions, et se cherchent à cette date. Les citations se suivent dans les deux sens, d'une décision vers les articles qu'elle cite et d'un article vers les décisions qui le citent. Chaque décision et chaque article renvoient à leur source officielle. Le corpus est resynchronisé quotidiennement. Les volumes détaillés figurent sur la [fiche du connecteur](https://lawve.ai/@librejustice/connector/librejustice).

## Installation

**ChatGPT et Codex** : installez [LibreJustice](https://chatgpt.com/plugins/plugin_asdk_app_6a053194fe5c81918e1a3b98ab1f4d63) depuis le répertoire d'applications. L'application contient le connecteur et la compétence, et le forfait gratuit suffit. Codex la reprend seul, car les deux clients partagent le même compte.

**Claude** : installez [LibreJustice](https://claude.ai/directory/connectors/librejustice) depuis l'annuaire des connecteurs. La compétence s'ajoute séparément.

**Claude Code et Codex hors répertoire** : ajoutez le dépôt comme source, puis installez le plugin.

```
/plugin marketplace add librejustice/librejustice
/plugin install librejustice@librejustice
```

```
codex plugin marketplace add librejustice/librejustice
codex plugin add librejustice@librejustice
```

**Ailleurs (Le Chat, Perplexity…)** : ajoutez un connecteur MCP personnalisé à l'adresse `https://librejustice.fr/mcp/`, en streamable HTTP avec la méthode OAuth.

Au premier usage, l'agent ouvre le navigateur pour connecter un compte librejustice.fr ou en créer un. Le compte est gratuit.

Le [guide d'installation](https://librejustice.fr/mcp-guide) décrit chaque client pas à pas, avec le forfait qu'il demande.

## Accès

LibreJustice est gratuit et open source, sous licence [Apache-2.0](https://github.com/librejustice/librejustice). Un compte gratuit suffit pour le connecteur, et la consultation de [librejustice.fr](https://librejustice.fr) ne demande aucune inscription.
