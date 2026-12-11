# OHADA, its member states and the regional courts

## OHADA

`OHADA.CCJA`, the Cour commune de justice et d'arbitrage, decides the cassation appeals against the member states' courts on the Uniform Acts, in place of the national supreme courts, and evokes the case on the merits when it quashes. Its law is under `jurisdiction: "OHADA"`: the treaty, the CCJA's rules of procedure and the Uniform Acts, article by article, each revised act its own text (`acte-uniforme-revise-relatif-au-droit-des-societes-commerciales-et-du-groupement`, `acte-uniforme-revise-portant-organisation-des-suretes`, `acte-uniforme-portant-organisation-des-procedures-simplifiees-de-recouvrement-et`…). A question under a Uniform Act is swept at the CCJA and at the national courts that applied it, under `seat: ["OHADA", "<state>"]`.

## The member states' courts

French throughout: query in French. Each state's seat starts at its ISO code, then the court: `SN.COUR_SUPREME`, `SN.COUR_CASSATION`, `CI.COUR_SUPREME`, `CI.COUR_CASSATION`, `CI.COUR_APPEL`, `CI.TRIBUNAL_COMMERCE`, `BJ.COUR_SUPREME`, `BJ.COUR_CONSTITUTIONNELLE`, `ML.COUR_SUPREME`, `BF.COUR_CASSATION`, `NE.COUR_SUPREME`, `NE.COUR_CASSATION`, `TG.COUR_SUPREME`, `CM.COUR_SUPREME`, `GA.COUR_CASSATION`, `CG.COUR_SUPREME`, `CD.COUR_CASSATION`, `GN.COUR_SUPREME`, `TD.COUR_SUPREME`, `CF.COUR_CASSATION`, `KM.COUR_SUPREME`. Read each state's courts from `facets.seat`. A supreme court renamed or split keeps both paths: Senegal's Cour de cassation (`SN.COUR_CASSATION`) gave way to the Cour suprême (`SN.COUR_SUPREME`) in 2008, so a line spanning that date is swept under both.

The courts draft on the French model: the « moyen » is the appellant's text, the court answers under « Mais attendu » or « Sur le moyen… », and the parties' claims come before the « Motifs ». Cite the court, its chamber, the date and the arrêt number the title gives: « Cour suprême (Sénégal), ch. sociale, <date>, arrêt n° <n> », « CCJA, <date>, arrêt n° <n>/<yyyy> ».

## Texts

- Senegal (`SN`): the acts of its Journal officiel since 1960, and its codes.
- Benin (`BJ`): its laws and ordinances.
- The family, nationality, civil-status, labour and procedure codes of the other states, curated: each holds **one version**, `valid_from` empty, so date it yourself from the text and say which version and which `source` you quote ([traps.md](../traps.md)).

A slug several states share (`code-de-la-famille`, `code-du-travail`, `code-penal`) needs the state's `jurisdiction` in `search_norms`, and its `seat` in `search_decisions`; in decision filters, the text's exact title names it (`"Code de la famille sénégalais|166"`).

## Journals

Senegal's Journal officiel, `search_notices` with `fund: ["jo"]` and `jurisdiction: "SN"`.

## The regional courts

`UEMOA.COUR_JUSTICE`, `CEDEAO.COUR_JUSTICE` and `CEMAC.COUR_JUSTICE`, the community courts, in French. `UNIONAFRICAINE.COUR_DROITS_HOMME`, the African Court on Human and Peoples' Rights, in French and English: sweep both. Before the merits it checks its jurisdiction, and an individual application lies only against a state that made the declaration of article 34(6) of the Protocol.
