# Switzerland

## Courts and their paths

`CH.COUR_SUPREME` is the Federal Court (Bundesgericht, Tribunal fédéral). Each canton's higher court sits under `CH.COUR_APPEL`, one segment per canton: `CH.COUR_APPEL.ZURICH`, `CH.COUR_APPEL.BERNE`, `CH.COUR_APPEL.GENEVE`, `CH.COUR_APPEL.VAUD`, `CH.COUR_APPEL.TESSIN_CIVIL`… Beside them `CH.TRIBUNAL_ADMINISTRATIF` (administrative courts), `CH.TRIBUNAL_PREMIERE_INSTANCE`, `CH.TRIBUNAL_COMMERCE`. Read the cantons from `facets.seat` under `CH.COUR_APPEL`.

## Language

Each court writes in its canton's language: German in most cantons (Zurich, Bern, Basel, Aargau, St. Gallen, Lucerne…), French in Geneva, Vaud, Neuchâtel and Jura, French or German in Fribourg and Valais, Italian in Ticino. The Federal Court writes in the language of the case. A query finds only the decisions in its own language: a Federal Court sweep runs in German and in French, and in Italian for a Ticino matter; a cantonal sweep in the canton's language.

## Who speaks

The « Sachverhalt » / « Faits » lays out the facts, the decision under appeal and the parties' submissions: none of it is the court's reasoning. The court reasons in the « Erwägungen » / « Considérant en droit », numbered (E. 3.2, consid. 3.2), and rules in the « Dispositiv » after « Demnach erkennt das Bundesgericht » / « Par ces motifs ». A published Federal Court judgment carries a Regeste, the Court's own summary, never the reasoning itself.

## Citing

A Federal Court judgment by its docket and date: « BGer 4A_379/2021 vom <Datum> », « TF, arrêt 4A_379/2021 du <date> », with the considérant: « E. 3.2 », « consid. 3.2 ». The docket's prefix names the division: 4A civil law I, 5A civil law II, 6B criminal law, 1C and 2C public law, 8C and 9C social law; before 2007 a dot replaced the underscore (`4C.123/2002`). A judgment published in the official collection is cited by volume, part and page, BGE in German, ATF in French, DTF in Italian: « BGE 142 III 579 E. 4.2 », part III being civil law. A docket goes in the query bare.

## Texts

- **Federal acts and ordinances** (`jurisdiction: "CH"`, `CH.LAW`, `CH.ORDINANCE`), read from Fedlex with every version, titled in French with their RS number: « Code des obligations (Suisse), RS 220 ». `search_norms` also matches their German words, but `get_norm` serves the French text, which is the one to quote; the German and Italian texts, equally authentic, are at `source_url` with `/de` or `/it` in place of `/fr`: link them, and quote a German wording only from a text a tool returned.
- **Cantonal law** under each canton's code (`CH.ZH`, `CH.VD`, `CH.GE`, `CH.BS`…), in the canton's language.
- A slug several countries share (`code-civil`, `code-des-obligations`, `code-penal`) needs `jurisdiction: "CH"` in `search_norms`, and the `/norm/ch/` segment in a URL: `/norm/ch/code-des-obligations/41`. In `search_decisions`, under `seat: ["CH"]`, the shared slug names the Swiss text.
- The treaties in force for Switzerland (RS 0) hang on the `INTL` records, beside the other states' ([foreign-law.md](../foreign-law.md)).

## Journals

The federal Recueil officiel, `search_notices` with `fund: ["jo"]` and `jurisdiction: "CH.RO"`: its titles are held in French, so query it in French (« ordonnance », « loi fédérale »).

## Another country's law before a Swiss court

Article 16 of the LDIP (`/norm/ch/loi-droit-international-prive-ldip/16`): the court establishes the content of the foreign law of its own motion, may require the parties' cooperation, and applies Swiss law when that content cannot be established. Quote it from `get_norm`.
