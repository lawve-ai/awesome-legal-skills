# Le référentiel LibreJustice — ce qu'il contient réellement

Ordres de grandeur (juillet 2026) : ~230 000 textes, ~2,1 millions d'articles. Connaître la carte évite la fausse confiance (« ça doit forcément y être ») et la fausse absence (« il n'y a que les codes français »).

## France (`jurisdiction: FR` — 202 500 textes)

- **112 codes**, versionnés article par article (chaque version avec sa fenêtre de validité, y compris à travers les recodifications).
- Lois (3 781), ordonnances, décrets (60 861), arrêtés (87 272), décrets-lois, Constitution et lois organiques.
- **Circulaires et instructions** (40 470) — la lecture de l'administration, jamais à confondre avec la norme elle-même.
- **BOFiP** (6 288) — doctrine fiscale opposable (art. L.80 A LPF) ; slugs du type `bic-provisions-sort-et-surveillance-des-provisions`.
- **Conventions collectives** (420, source `kali`) — filtrer avec le nom exact de la convention dans `code`.

## Union européenne (`jurisdiction: UE` — 3 748 textes, 67 400 articles)

Règlements et directives, article par article (ex. `directive-2008-115-ce-retour-des-ressortissants-en-sejour-irregulier`).

## International (`jurisdiction: INTL` — 9 254 textes)

Conventions multilatérales (Convention de sauvegarde des droits de l'homme et des libertés fondamentales et ses protocoles, sous leur nom **officiel**) et accords bilatéraux — certains sous leur nom usuel (`accord-franco-algerien-du-27-decembre-1968`, avenants inclus comme versions), la plupart sous le décret qui les a publiés (« décret n° XX portant publication de l'accord… »).

## Droit étranger (codes ISO — 59 pays)

Codes ciblés sur ce dont le contentieux français a besoin : famille, nationalité, état civil, civil, procédure. Plus gros volumes (articles) : BE 10 035, GN 4 649, MA 4 486, DJ 4 409, DE 4 324, CM 4 176, TG 3 965, BJ 3 661, CH 3 561, SN 3 484 — ainsi que DZ, TN, ML, CI, CD, CG, BF, KM, MR, NE, EG… Les slugs portent un suffixe pays : `code-de-la-famille-sen`, `code-etat-civil-sen`.

Les textes étrangers **ne sont pas versionnés** : une seule version curatée, `dateDebut` vide. Vérifier soi-même la date d'entrée en vigueur mentionnée dans le texte face à la date des faits.

## Provenance — le champ `source`

Chaque article porte sa source. Éditeurs officiels : `legifrance`, `jorf`, `kali`, `bofip`, `eu-law`, `official-fr`, `gesetze-im-internet.de` (DE), `fedlex` (CH), `legilux` (LU). Sites gouvernementaux officiels mais pas toujours à jour : `dri.gouv.sn` (SN — site de documentation, pas le JO), `sgg-mali.ml` (ML). Agrégateurs et sources secondaires : `jafbase` (33 700 articles de droit de la famille étranger), `africa-laws.org`, `natlex.ilo.org`, `archive.org`. Pour un point contesté de droit étranger, préciser de quelle source vient le texte — un agrégateur ou une copie gouvernementale ancienne peut être en retard sur une réforme.

## Forme des URL et des clés

`https://librejustice.fr/texte/{slug}/{clé-article}` — clés en minuscules : `1240`, `l761-1`, `r421-1`, `7-bis`. Les textes sans articles numérotés (circulaires, instructions, beaucoup de pages BOFiP) sont servis comme un pseudo-article unique dont l'URL se termine par `/`.
