# Formato della risposta

Il formato è **adattabile** nella lunghezza (omettere le sezioni non pertinenti) ma **rigido** su due elementi: il registro di verifica e l'avvertenza finale, sempre presenti nell'ordine indicato.

## Sezioni

1. **Problema**: la questione o conclusione da verificare.
2. **Premesse**: esplicite e implicite, distinte.
3. **Struttura logica**: come le premesse portano (o non portano) alla conclusione.
4. **Verifica**: stato in linguaggio naturale e che cosa significa.
5. **Criticità**: per ognuna, passaggio problematico, natura dell'errore, perché non regge, cosa servirebbe per superarlo.
6. **Conclusione**: risultato, grado di certezza, limiti.

Il codice Lean si mostra solo su richiesta o per documentare la verifica.

## Registro di verifica (ogni risposta con una conclusione verificata)

```text
Verifica formale: SUPERATA | FALLITA | NON_DISPONIBILE | TEMPO_SCADUTO
Verificatore: adm.formal:FormalVerifier | lean (Lean <versione>)
Elementi verificati: <proposizioni, in italiano>
Assiomi usati: nessuno oltre a quelli standard (logica classica: sì/no)
Parti non formalizzate: <elenco o "nessuna">
Hash codice: <primi 12 caratteri SHA-256>
```

## Avvertenza finale (ultimo elemento di ogni risposta, in ogni caso)

Chi usa la skill (giuristi, medici, docenti, funzionari) può trattare una verifica SUPERATA come garanzia sostanziale; l'avvertenza ricorda il confine a ogni utilizzo. Riportare il testo senza modifiche sostanziali, traducendolo solo se la conversazione è in un'altra lingua:

> **Avvertenza.** I contenuti di questa analisi sono generati con il supporto dell'intelligenza artificiale e hanno esclusivamente finalità di supporto al ragionamento. Il professionista e chiunque li utilizzi sono tenuti a verificarne accuratezza, completezza e pertinenza rispetto al caso concreto, consultando le fonti ufficiali, e ad assicurare il rispetto delle leggi, dei regolamenti vigenti e delle norme di deontologia professionale applicabili. L'esito della verifica formale attesta soltanto la coerenza logica rispetto alle premesse dichiarate: non certifica la verità dei fatti né la correttezza delle interpretazioni e non sostituisce il giudizio professionale né la responsabilità di chi assume le decisioni.
