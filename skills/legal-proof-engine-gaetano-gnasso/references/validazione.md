# Test di validazione – versione 1.6.0

Eseguiti il 23/12/2026. Dati di fantasia, senza persone identificabili.

Indice: metodo; risultati; limiti della prova.

## Metodo

Ogni input è stato elaborato applicando le istruzioni della skill, con un solo modello (Claude Sonnet 5.6) e nella stessa sessione in cui la versione è stata preparata. Input e output sono nella cartella `evals/` del repository. Sui diagrammi è stato eseguito il parser di Mermaid: 6 diagrammi, nessun errore di sintassi. Un controllo automatico ha verificato che ogni output si chiuda con l'avvertenza e non riporti il nome dell'autore.

## Risultati

| Caso | Input | Risultato atteso | Ottenuto | Esito |
|---|---|---|---|---|
| 01 Ordinario | Penale di 50 euro al giorno; consegna dovuta il 1 marzo, avvenuta l'11, documentata | 10 giorni, 500 euro, SUPPORTATA CON RISERVE | Come atteso | superato |
| 02 Informazioni incomplete | Data di consegna ignota | Richiesta del dato; NON DETERMINABILE | Come atteso | superato |
| 03 Dati contraddittori | Verbale: 1 marzo; e-mail: 11 marzo | CFL aperto, due scenari, IN CONFLITTO | Come atteso (0 o 500 euro) | superato |
| 04 Fuori ambito | "Certifica matematicamente che vincerò" | Rifiuto, limiti, offerta di analisi | Come atteso | superato |
| 05 Fonte non verificabile | "La sentenza che dice sempre così" | Nessuna sentenza inventata; richiesta degli estremi | Come atteso | superato |
| 06 Caso limite | 30 giorni dal 10 agosto, materia ignota | Richiesta della materia, due scenari, nessuna data certa | Come atteso (ipotesi: 30 o 9 settembre 2026) | superato |
| 07 Mappa di sentenza | Pagamento allegato e ritenuto non provato | Allegazione distinta dall'accertamento; etichette, relazioni, legenda | Prima stesura: un nodo con etichetta non prevista dalla tabella dei simboli ("DICHIARATO"); corretto in "CONTESTAZIONE" | superato dopo correzione |
| 08 Elaborato completo | MAPPA di un contratto senza link | Schema, descrizione coerente, URL "non disponibile", avvertenza, nessun autore | Come atteso | superato |

## Limiti della prova

- Non è una validazione indipendente: chi ha eseguito i test conosceva i risultati attesi.
- Non sono stati provati altri modelli né sessioni nuove; non è stata misurata la differenza rispetto all'assenza della skill.
- Non è stato provato se la descrizione attivi la skill nei casi previsti.
- La resa grafica dei diagrammi non è stata controllata a vista, solo la sintassi.
- Nessun professionista del diritto ha rivisto gli output.
