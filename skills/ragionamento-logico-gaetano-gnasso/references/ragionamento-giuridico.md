# Ragionamento giuridico

Leggere questo file quando il problema riguarda norme, atti, contratti, delibere o decisioni.

## Livelli da tenere separati nella ricostruzione

1. Fatti e circostanze (dichiarati, attestati da documento, provati).
2. Disposizioni normative (citate con fonte, non a memoria).
3. Interpretazioni delle disposizioni (controverse o pacifiche).
4. Condizioni di applicazione, eccezioni e deroghe.
5. Inferenze e conclusioni.

## Come tradurre in Lean

- Ogni disposizione diventa una regola `condizioni → effetto`, con le eccezioni come `¬Eccezione` tra le condizioni.
- Un'interpretazione controversa non diventa una premessa certa: formalizzare ogni lettura plausibile come ipotesi distinta e verificare la conclusione per ciascuna.
- Gli operatori deontici («deve», «può», «è vietato») non sono vero-funzionali: modellarli come predicati (`Dovuto x`, `Vietato x`) e non come verità di `Prop` semplici.
- Un fatto «affermato nel documento» è una premessa dichiarata, non un fatto provato: segnalarlo.

## Cosa la verifica non copre

Verità dei fatti, attendibilità delle prove, completezza della documentazione, corretta interpretazione delle norme, fondatezza giuridica complessiva, legittimità della decisione. Indicare nella risposta le questioni che richiedono valutazione giuridica o verifica delle fonti; la valutazione finale spetta al professionista competente.

## Esempio

Testo: «Il bando esclude chi non ha presentato la domanda entro il 30 giugno. Rossi ha presentato la domanda il 2 luglio. Rossi è escluso.»

- Premessa 1: `NonEntroTermine x → Escluso x`.
- Premessa 2: `NonEntroTermine rossi`.
- Conclusione: `Escluso rossi`, derivabile.
- Criticità da segnalare, fuori dalla formalizzazione: data di presentazione provata o solo dichiarata? Esiste una proroga o un'eccezione per forza maggiore?
