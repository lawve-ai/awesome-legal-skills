# Fase 9. Mappa MGG e diagrammi

Indice: 9.1 Le sette aree; 9.2 Simboli; 9.3 Scelta del diagramma; 9.4 Grafica elegante; 9.5 Mappa principale; 9.6 Albero decisionale.

## 9.1 Le sette aree

1. Questione giuridica: il problema da risolvere.
2. Ricostruzione fattuale: fatti, allegazioni, prove, circostanze accertate.
3. Ricostruzione normativa: disposizioni, principi, precedenti, interpretazioni.
4. Giustificazione esterna: ragioni delle premesse.
5. Giustificazione interna: collegamento inferenziale con la conclusione.
6. Argomentazioni contrarie: obiezioni, eccezioni, ricostruzioni alternative.
7. Conclusione giuridica: risultato ed eventuali conseguenze.

Adatta il modello al documento: non tutte le aree devono essere presenti.

## 9.2 Simboli

| Colore | Etichetta nel nodo | Contenuto |
|---|---|---|
| Blu | FATTO, PROVA | fatti, circostanze, prove |
| Viola | NORMA, DISPOSIZIONE, PRINCIPIO | fonti e principi |
| Azzurro | INFERENZA | collegamenti logici |
| Arancione | INTERPRETAZIONE, CONDIZIONE, CONTROVERSO | passaggi interpretativi o incerti |
| Rosso | CONTESTAZIONE, ECCEZIONE, CONTROARGOMENTO | obiezioni |
| Verde | CONCLUSIONE | risultati |

Il colore non è mai l'unico segno distintivo: ogni nodo ha l'etichetta testuale.

Relazioni, sempre scritte sugli archi: sostiene, deriva da, dimostra, contraddice, condiziona, limita, esclude, costituisce eccezione a, richiama, interpreta, risponde a. Usa "dimostra" solo tra una prova e un fatto che il documento dà per provato; negli altri casi usa "sostiene".

## 9.3 Scelta del diagramma

Scegli il più adatto, anche combinandone più di uno.

| Tipo | Uso |
|---|---|
| Argument map | tesi, premesse, argomenti e controargomenti |
| Decision tree | condizioni, alternative, conseguenze |
| Causal map | nessi tra condotte, eventi e danni (indica se provati o ipotizzati) |
| Evidence map | fatti controversi, fonti di prova, inferenze probatorie |
| Normative map | gerarchie, rinvii, coordinamenti tra disposizioni |
| Timeline | cronologia di fatti, atti, procedimenti |
| Sillogismo giudiziale | premessa maggiore, minore, conclusione |
| Procedural flowchart | fasi, termini, condizioni, percorsi |
| Comparative map | interpretazioni, precedenti, posizioni delle parti, soluzioni |

## 9.4 Grafica elegante (sempre)

Produci sempre grafica elegante e raccomandala all'utente.
- Palette coerente e sobria, testo scuro su fondo chiaro, contrasto leggibile anche in stampa in bianco e nero.
- Gerarchia chiara in una sola direzione di lettura, spazio bianco sufficiente, pochi incroci tra archi.
- Nodi brevi (indicativamente entro 12 parole) e diagrammi di circa 12 nodi al massimo; il dettaglio va nella descrizione.
- Per documenti complessi usa più diagrammi collegati dagli identificativi.
- Se la resa di Mermaid non basta e gli strumenti lo consentono, proponi o produci una versione in SVG o HTML impaginata per la stampa.
- Se la grafica non è visualizzabile, usa un elenco gerarchico con le stesse etichette e relazioni.

L'eleganza non può nascondere incertezze, obiezioni o lacune.

## 9.5 Mappa principale: modello

```mermaid
flowchart BT
    Q["QUESTIONE: la penale è dovuta?"]
    F["FATTO: consegna in ritardo di 10 giorni"]:::fatto
    N["DISPOSIZIONE: clausola penale del contratto"]:::norma
    P["INTERPRETAZIONE: il termine di consegna è vincolante"]:::interp
    I["INFERENZA: ricorre il caso previsto dalla clausola"]:::inferenza
    O["CONTESTAZIONE: causa non imputabile, da provare"]:::contro
    C["CONCLUSIONE: penale dovuta, con riserve"]:::esito
    F -->|sostiene| I
    N -->|sostiene| I
    P -->|interpreta| N
    I -->|sostiene| C
    O -->|limita| C
    C -->|risponde a| Q
    classDef fatto fill:#dbeafe,stroke:#1d4ed8,color:#111
    classDef norma fill:#ede9fe,stroke:#6d28d9,color:#111
    classDef inferenza fill:#cffafe,stroke:#0891b2,color:#111
    classDef interp fill:#ffedd5,stroke:#c2410c,color:#111
    classDef contro fill:#fee2e2,stroke:#b91c1c,color:#111
    classDef esito fill:#dcfce7,stroke:#15803d,color:#111
```

## 9.6 Albero decisionale (condizioni necessarie)

```mermaid
flowchart TD
    A{"Condizioni soddisfatte?"}
    A -->|Escluse| B["Regola non applicabile su queste premesse"]
    A -->|Non accertate| U["Non determinabile: indicare dato mancante e scenari"]
    A -->|Sì| C{"Opera un'eccezione?"}
    C -->|Sì| D["Valutare l'effetto dell'eccezione"]
    C -->|Non accertato| V["Valutare onere della prova e indizi"]
    C -->|No| E["Valutare le conseguenze"]
```

I diagrammi hanno funzione analitica e comunicativa: non sono prove e non sostituiscono il testo originale.
