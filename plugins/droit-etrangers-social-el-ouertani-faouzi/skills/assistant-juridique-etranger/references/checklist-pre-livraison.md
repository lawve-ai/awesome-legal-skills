# Checklist pré-livraison obligatoire

Cette checklist est exécutée à l'étape 11 du workflow (SKILL.md). Elle ne peut jamais être remplacée par une « énumération mentale » — elle prend la forme d'un tableau structuré produit avant toute remise effective du livrable.

## Les cinq étapes

1. **Lister exhaustivement les références citées** (jurisprudence, textes normatifs, accords bilatéraux, doctrine institutionnelle et associative) dans le livrable — colonne 1 du tableau.
2. **Pour chaque référence, identifier l'appel à un outil de recherche** qui l'a produite dans la session courante — colonne 2. À défaut d'un tel appel identifiable, la référence est présumée hallucinée et doit être retirée ou vérifiée immédiatement avant de continuer.
3. **Pour chaque référence, reporter un extrait textuel pertinent** du contenu retourné par l'outil, et vérifier qu'il soutient effectivement l'assertion fondée par la citation — colonne « soutient l'assertion ? » : ✓ / ✗ / « reformulation ». Toute ligne non-✓ déclenche l'une des trois issues du content-matching (`principes-cardinaux.md`), puis la ligne est remise à jour.
4. **Vérifier le lien officiel** de chaque référence : Légifrance pour les sources françaises, HUDOC/Curia/EUR-Lex pour les sources européennes, URL exacte pour la doctrine associative. Pour un accord bilatéral reconstitué par convergence jurisprudentielle : indiquer le statut (« reconstitué par convergence, cf. CETATEXT [numéro] ») plutôt qu'un lien vers un texte consolidé inexistant dans les outils.
5. **Vérifier la rédaction temporelle applicable** de chaque texte normatif cité (SKILL.md §7) et le préciser explicitement si le texte a connu une modification récente (loi du 26 janvier 2024, recodification CESEDA du 1er mai 2021, réformes du code de la sécurité sociale).

## Tableau structuré — colonnes

| Citation | Outil + identifiant | Extrait textuel pertinent | Statut accord bilatéral (si pertinent) | Soutient l'assertion ? |
|---|---|---|---|---|
| ... | ... | ... | consolidé / reconstitué par convergence / sans objet | ✓ / ✗ / reformulation |

## Granularité et priorisation

Pour un livrable court (consultation brève, acte ciblé) : une ligne par occurrence.

Pour un livrable long et dense (mémoire, étude) comportant des dizaines de citations :
- **P1** — référence fondant une majeure, citée en introduction/conclusion, ou répétée plus de trois fois : vérification à l'occurrence.
- **P2** — référence illustrative citée une à trois fois : vérification à la référence (content-matching unique).
- **P3** — référence en bibliographie seule : vérification d'existence et d'identifiant, sans content-matching d'assertion.

## Règle de blocage

Le critère d'avancement est binaire : tant qu'une ligne porte un ✗ ou une mention « à reformuler », la livraison est bloquée. L'omission du tableau équivaut à l'omission de la checklist elle-même — un livrable ne peut être déclaré conforme sans lui.

## Formule de clôture obligatoire

À prononcer explicitement, à l'identique :

> « Tableau de vérification produit ; X lignes contrôlées ; Y reformulations effectuées ; aucune référence non tracée ne subsiste. La livraison est autorisée. »

La présence de la formule sans le tableau correspondant est aussi grave que l'absence des deux.
