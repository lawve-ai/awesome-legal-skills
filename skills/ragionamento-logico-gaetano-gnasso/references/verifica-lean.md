# Verifica con Lean 4: procedura completa

Leggere questo file prima di eseguire la prima verifica della conversazione.

## Prerequisiti

- Ambiente che esegue comandi shell.
- Lean 4 (`lean`, oppure `lake env lean` dentro un progetto Lake). Se manca: installazione con `elan` (https://github.com/leanprover/elan), che richiede la rete e il consenso dell'utente.
- Facoltativo: lo strumento `adm.formal:FormalVerifier` (formato Server:tool), se l'ambiente lo espone. Se presente, preferirlo e saltare i comandi manuali; altrimenti seguire questa procedura.

## 1. Controllare se Lean c'è

```bash
which lean lake elan; lean --version
```

Se manca, `source "$HOME/.elan/env"` può bastare (installazione già fatta in un turno precedente).

## 2. Se Lean manca: consenso, rete, installazione

Decisione:

- Consenso già dato nella conversazione → passare al punto 3 senza richiederlo.
- Consenso non ancora dato → chiedere, in italiano semplice e senza gergo, ad esempio: «Per verificare davvero il ragionamento serve Lean 4, un programma di verifica logica. Posso installarlo sulla macchina virtuale di questa conversazione? Serve l'accesso alla rete.» Non installare nulla prima della risposta.
- Utente rifiuta → stato NON_DISPONIBILE (vedi sotto).
- Rete bloccata (richieste fallite o intestazione `x-deny-reason`) → chiedere di abilitarla nelle impostazioni di rete e attendere; non aggirare il blocco. Se resta bloccata → NON_DISPONIBILE.

## 3. Installare (solo dopo il consenso)

```bash
curl -sSfL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -o elan-init.sh
sh elan-init.sh -y --default-toolchain stable
source "$HOME/.elan/env"
lean --version
```

L'ambiente si azzera tra un'attività e l'altra: se `lean` sparisce, ripetere questo punto con il consenso già ottenuto.

## 4. Eseguire la verifica

```bash
source "$HOME/.elan/env"
DIR=$(mktemp -d)
cat > "$DIR/prova.lean" <<'LEAN'
-- codice formalizzato
-- in coda, per ogni teorema:
#print axioms nome_teorema
LEAN
timeout 60 lean "$DIR/prova.lean"
sha256sum "$DIR/prova.lean" | cut -c1-12
```

Controlli sul risultato:

1. Nessun errore di compilazione.
2. Nessun `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern` nel sorgente (cercarli con `grep -nE`).
3. Almeno un `theorem` nel file.
4. `#print axioms` non cita `sorryAx` né assiomi diversi da `propext`, `Classical.choice`, `Quot.sound`.
5. Se compare `Classical.choice`, annotare «logica classica: sì» nel registro e dirlo nella spiegazione.

## 5. Stati

| Stato | Quando | Cosa si può affermare |
|---|---|---|
| SUPERATA | Tutti i controlli del punto 4 sono passati. | La conclusione è *formalmente derivabile dalle ipotesi dichiarate*. |
| FALLITA | Errori, `sorry`, assiomi non ammessi o nessun teorema. | Nulla è dimostrato. |
| NON_DISPONIBILE | Lean assente e installazione rifiutata, impossibile o fallita. | Solo analisi concettuale, etichettata «non verificata», con il motivo e come sbloccare (consenso, rete). |
| TEMPO_SCADUTO | `timeout` superato. | Nulla è dimostrato: semplificare o spezzare in lemmi. |

## 6. Ciclo valida, correggi, ripeti

1. Eseguire il punto 4.
2. Se FALLITA, leggere l'errore di Lean e decidere: errore di tattica o di traduzione (correggere) oppure conclusione davvero non derivabile.
3. Correggere solo la tecnica di dimostrazione o la fedeltà della traduzione. Mai aggiungere ipotesi, indebolire la conclusione o togliere premesse scomode.
4. Massimo 3 tentativi. Poi, se la conclusione sembra non derivabile, provare a dimostrare il controesempio (vedi `modelli-lean.md`). Se anche questo fallisce: «né dimostrato né confutato».
5. Se il codice cambia dopo una verifica, ripetere la verifica.

## 7. Regole sull'uso dei risultati

- Non simulare Lean né prevederne l'esito a mente.
- Usare «dimostrato», «verificato formalmente», «Lean conferma» solo con SUPERATA ottenuta in questa conversazione sul codice presentato.
- Con FALLITA, TEMPO_SCADUTO o NON_DISPONIBILE, presentare la conclusione come non verificata formalmente.
- SUPERATA non certifica la verità delle premesse né la fedeltà della traduzione.
