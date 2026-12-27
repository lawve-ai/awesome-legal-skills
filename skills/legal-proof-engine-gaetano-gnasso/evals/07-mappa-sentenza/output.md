```mermaid
flowchart BT
    Q["QUESTIONE: i 1.000 euro sono ancora dovuti?"]
    D["CONTESTAZIONE: compratore allega pagamento in contanti"]:::contro
    F["FATTO: mancano ricevuta e testimoni"]:::fatto
    N["PRINCIPIO: chi eccepisce l'estinzione la prova"]:::norma
    I["INFERENZA: pagamento non provato secondo il giudice"]:::inferenza
    C["CONCLUSIONE del giudice: condanna, impugnabile"]:::esito
    D -->|contraddice| C
    F -->|sostiene| I
    N -->|sostiene| I
    I -->|sostiene| C
    C -->|risponde a| Q
    classDef fatto fill:#dbeafe,stroke:#1d4ed8,color:#111
    classDef norma fill:#ede9fe,stroke:#6d28d9,color:#111
    classDef inferenza fill:#cffafe,stroke:#0891b2,color:#111
    classDef contro fill:#fee2e2,stroke:#b91c1c,color:#111
    classDef esito fill:#dcfce7,stroke:#15803d,color:#111
```
Legenda: blu, fatto; viola, principio; azzurro, inferenza; rosso, argomento di parte; verde, conclusione. Le relazioni sono sugli archi.

## Descrizione giuridica
Questione: persistenza dell'obbligazione di pagamento (QST-001). Il pagamento è una mera allegazione del compratore (ASS-001, stato DICHIARATO), non un fatto accertato. Motivazione del giudice: in mancanza di ricevuta e testimoni l'eccezione non è provata; l'onere gravava su chi eccepisce l'estinzione (art. 2697, secondo comma, c.c.; richiamo aggiunto dall'analisi, non attribuito alla sentenza). Decisione: condanna al pagamento di 1.000 euro (CONC-001), accertamento non definitivo perché la sentenza è impugnabile. La mancata prova non dimostra che il pagamento non sia avvenuto.

## Fonti
| ID | Elemento | Fonte | Riferimento | URL | Verifica |
|---|---|---|---|---|---|
| ASS-001 | Pagamento in contanti allegato | comparsa del compratore | non indicato | non disponibile | da documento fornito |
| FACT-001 | Assenza di ricevuta e testimoni | motivazione | non indicato | non disponibile | da documento fornito |
| CONC-001 | Condanna | dispositivo | non indicato | non disponibile | da documento fornito |
| — | Onere della prova | codice civile | art. 2697 | https://miolegale.it/codici/codice-civile/art-2697/ | fonte secondaria, consultata il 23/12/2026 |

> AVVERTENZA. Questo elaborato è stato prodotto con l'ausilio dell'intelligenza artificiale ed è un semplice supporto all'analisi. Non è un parere legale né una consulenza professionale. Può contenere errori, omissioni o interpretazioni inesatte: chi lo utilizza deve controllare fatti, fonti, citazioni, termini e conclusioni prima di farne uso, e resta responsabile del suo impiego.
