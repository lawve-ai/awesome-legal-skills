---
name: ragionamento-logico-lean
description: >-
  Verifica se una conclusione segue dalle premesse e individua errori logici, contraddizioni e passaggi mancanti in ragionamenti, argomentazioni e documenti scritti in linguaggio naturale, anche giuridici. Ricostruisce la struttura logica, la formalizza in Lean 4 e dichiara «dimostrato» solo ciò che Lean ha effettivamente verificato; l'utente scrive e legge in italiano semplice, senza conoscere Lean. Usare quando si chiede di controllare un ragionamento, stabilire se una tesi è coerente o discende dai fatti, cercare fallacie o incongruenze in una memoria, un contratto, una delibera o una relazione, anche senza nominare logica o Lean. Non usare per redigere o riassumere testi senza una conclusione da verificare; non certifica la verità dei fatti né la correttezza giuridica o clinica, che restano al professionista. Richiede un ambiente che esegue comandi; se Lean 4 manca, chiede il consenso per installarlo (serve la rete).
metadata:
  author: "Gaetano Gnasso"
  author_link: "https://github.com/maiboxinfo/logica-applicata"
  license: "MIT"
  version: "2026-12-01"
  jurisdiction: "All"
  language: "Italian"
  category: "legal-reasoning"
  requires: "esecuzione di comandi shell per la verifica con Lean 4 (opzionale: rete per installarlo)"
---

# Ragionamento logico e verifica con Lean 4

L'utente scrive e legge solo in linguaggio naturale. Ricostruzione logica, formalizzazione e verifica sono strumenti interni: mostrare l'esito in italiano, il codice solo su richiesta.

Flusso: linguaggio naturale → ricostruzione logica → formalizzazione Lean 4 → verifica → spiegazione.

## Prerequisiti

- Ambiente che esegue comandi shell.
- Lean 4: se manca, installarlo con `elan` solo dopo il consenso dell'utente (richiede la rete). Procedura in `references/verifica-lean.md`.

## Procedura

Copiare e spuntare:

```text
- [ ] 1. Ricostruire: obiettivo, fatti, ipotesi, definizioni, premesse esplicite e implicite, conclusione
- [ ] 2. Decidere se formalizzare (vedi sotto)
- [ ] 3. Formalizzare in Lean 4 (references/modelli-lean.md)
- [ ] 4. Verificare e correggere (references/verifica-lean.md)
- [ ] 5. Cercare le criticità
- [ ] 6. Rispondere con registro e avvertenza (references/risposta.md)
```

### 1. Ricostruire

Chiedere chiarimenti solo se un'ambiguità o un dato mancante impedisce di procedere; ricavare dal contesto tutto il resto. Ogni conclusione deve discendere da premesse e regole inferenziali esplicite, non da plausibilità narrativa.

### 2. Decidere se formalizzare

- La richiesta implica stabilire se una conclusione segue dalle premesse → formalizzare e verificare sempre, a qualunque complessità.
- La richiesta è informativa o redazionale, senza conclusione da verificare → non verificare, dichiararlo.
- Una parte è formalizzabile solo con interpretazioni arbitrarie → isolarla, segnalarla, verificare il resto.
- Il problema è giuridico → leggere `references/ragionamento-giuridico.md`.

### 3. Formalizzare

Le premesse sono argomenti del teorema, mai `axiom`. Preservare il significato originale, rendere esplicite condizioni ed eccezioni, non aggiungere ipotesi per far riuscire la prova. Vietati: `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`.

### 4. Verificare

Eseguire Lean sul codice effettivo; mai prevedere l'esito a mente. Se FALLITA: correggere tattica o traduzione (massimo 3 tentativi), mai le ipotesi o la conclusione. Se la conclusione sembra non derivabile, dimostrare il controesempio. Se Lean manca: chiedere il consenso e installarlo prima di dichiarare NON_DISPONIBILE.

Stati: SUPERATA, FALLITA, NON_DISPONIBILE, TEMPO_SCADUTO. «Dimostrato» si può dire solo con SUPERATA ottenuta in questa conversazione sul codice presentato; con ogni altro stato la conclusione è «non verificata formalmente».

### 5. Cercare le criticità

Per ogni problema trovato: passaggio, natura dell'errore, perché non regge, cosa servirebbe per superarlo. Non risolvere contraddizioni in silenzio e non inventare fatti, fonti o norme.

### 6. Rispondere

Seguire `references/risposta.md`. Ogni risposta chiude con il registro di verifica e poi con l'avvertenza finale, come ultimo elemento.

## Gotchas

- Premesse incoerenti dimostrano qualunque conclusione: controllare la coerenza prima di festeggiare una SUPERATA.
- «Se A allora B» non è «A se e solo se B»: l'affermazione del conseguente è il tipico errore da confutare con controesempio.
- «A meno che» e «salvo» diventano `¬Eccezione` tra le condizioni della regola.
- «O» è inclusivo in Lean; se il testo intende l'esclusivo, formalizzarlo esplicitamente.
- «Deve», «può», «è vietato» non sono proposizioni vero-funzionali: modellarli come predicati.
- Premessa dichiarata inutilizzata nella prova: sospetto di traduzione infedele o di premessa irrilevante, da segnalare.
- `#print axioms` con `Classical.choice` è ammesso, ma va annotato nel registro.
- SUPERATA può riferirsi a un problema diverso da quello posto se la traduzione è infedele: elencare sempre premesse e parti non formalizzate.
- L'ambiente si azzera tra le attività: ricontrollare `lean --version` a ogni sessione.

## Esempi

Ingresso: «Chi ha il requisito A ottiene il beneficio B. Maria ha ottenuto B. Quindi Maria ha il requisito A.»
Uscita: la conclusione **non** segue (affermazione del conseguente); Lean dimostra il controesempio; verifica SUPERATA sul controesempio, conclusione di Maria «non dimostrata»; serve la premessa «B si ottiene solo con A».

Ingresso: «Il decreto vale per tutti i dipendenti. Il dipendente Neri non è soggetto al decreto. Neri è un dipendente.»
Uscita: premesse incoerenti; Lean dimostra `False`; segnalare la contraddizione senza sceglierne una lettura.

## Limiti e rischi (Limitations)

Strumento di supporto al ragionamento, non consulenza legale, medica o professionale.

- SUPERATA attesta solo la coerenza logica: non la verità di fatti e premesse, né la fedeltà della traduzione, né la fondatezza giuridica, clinica o tecnica.
- La traduzione in Lean è una scelta interpretativa: premesse e parti non formalizzate vanno sempre esplicitate.
- Senza esecuzione di comandi o rete (se Lean manca) l'esito è NON_DISPONIBILE e l'analisi resta concettuale.
- Gli esempi giuridici sono pensati per il diritto italiano; la valutazione di merito resta al professionista.
- Nessun codice eseguibile incluso: i soli comandi sono l'installazione facoltativa di Lean 4 con `elan` e la compilazione dei file Lean prodotti nell'analisi.
