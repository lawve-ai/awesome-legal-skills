# Belgium

## Courts and their paths

- `BE.COUR_CASSATION`, the Cour de cassation / Hof van Cassatie.
- `BE.COUR_CONSTITUTIONNELLE`, the Cour constitutionnelle / Grondwettelijk Hof.
- `BE.COUR_ADMINISTRATIVE.CONSEIL_ETAT`, the Conseil d'État / Raad van State.
- `BE.TRIBUNAL_ADMINISTRATIF.CONTENTIEUX_ETRANGERS`, the Conseil du contentieux des étrangers / Raad voor Vreemdelingenbetwistingen.
- `BE.COUR_APPEL`, the cours d'appel / hoven van beroep by seat (`BE.COUR_APPEL.BRUXELLES`, `.LIEGE`, `.MONS`, `.GAND`, `.ANVERS`), and the cours du travail / arbeidshoven under the same seat with `_TRAVAIL` (`BE.COUR_APPEL.BRUXELLES_TRAVAIL`, `.ANVERS_TRAVAIL`).
- `BE.TRIBUNAL_PREMIERE_INSTANCE`, the tribunals by arrondissement, the tribunaux du travail / arbeidsrechtbanken with `_TRAVAIL` (`BE.TRIBUNAL_PREMIERE_INSTANCE.GAND_TRAVAIL`, `.BRUXELLES_NEERLANDOPHONE_TRAVAIL`).

Seat names are French whatever the court's language: read them from `facets.seat`.

## Language

A court writes in the language of its region: Dutch in Flanders, French in Wallonia, French or Dutch in Brussels, German in the German-speaking Community. The Cour de cassation, the Conseil d'État, the Cour constitutionnelle and the Conseil du contentieux des étrangers decide in French or in Dutch, case by case. A query finds only the decisions in its own language: every sweep of a national court runs once in French and once in Dutch, and a Flemish court's sweep in Dutch.

## Who speaks

At the Cour de cassation the « moyen » / « middel » is the appellant's ground, and the Court speaks under « La décision de la Cour » / « Beoordeling »; the advocate general's conclusions, served with some arrêts, decide nothing. A court of appeal sets out the parties' claims before its own reasons (« Motifs » / « Beoordeling »).

## Citing

A Cour de cassation arrêt by date and roll number: « Cass. 31 octobre 2024, C.18.0113.F », « Cass. <datum>, S.<…>.N ». The roll number's first letter names the matter (C civil, P criminal, S social, F tax, D disciplinary) and its last the language of the proceedings (F French, N Dutch, D German): it says which language to quote the arrêt in. Its ECLI reads `ECLI:BE:CASS:…`. The Conseil d'État, the Cour constitutionnelle and the Conseil du contentieux des étrangers are cited by arrêt number and date: « C.E., arrêt n° <…> du <date> », « C. const., arrêt n° <…>/<année> ». A roll number goes in the query bare.

## Texts

`jurisdiction: "BE"`, with every version: federal texts from Justel, the Flemish Codex (`BE.VLG`, in Dutch), Wallex (`BE.WAL`), Brussels (`BE.BRU`) and the French Community (`BE.CFR`). Federal, Walloon, Brussels and French Community texts are held in French and slugged by their French title (`code-judiciaire`): query them in French, whatever the language of the case; Flemish texts in Dutch. The old Civil Code and the new one are two texts: « Code civil belge (Ancien Code civil) » and `code-civil-nouveau-code-civil`. A slug several countries share (`code-civil`, `code-penal`) needs `jurisdiction: "BE"` in `search_norms`; in `search_decisions` filters, write the exact title (`"Code civil belge (Ancien Code civil)|1382"`), or set `seat: ["BE"]`.

## Journals

The Moniteur belge / Belgisch Staatsblad, `search_notices` with `fund: ["jo"]`: the federal edition `BE.MB`, the Flemish `BE.MB-VLG` (in Dutch), the Walloon `BE.MB-WAL`, Brussels' `BE.MB-BRU`, the French Community's `BE.MB-CFR`, the German-speaking Community's `BE.MB-CDE`; `BE` searches them all. Query the Flemish edition in Dutch, the others in French.
