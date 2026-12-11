# Modelli Lean 4

Modelli **adattabili**: cambiare nomi e struttura per rispettare il significato delle premesse. Restano invece **rigide** le regole: premesse come argomenti del teorema, nessun `axiom`, solo il nucleo di Lean 4 (Prop, tipi, quantificatori, tattiche core).

## Derivabilità

```lean
theorem conclusione (P Q : Prop)
    (premessa1 : P → Q)
    (premessa2 : P) : Q :=
  premessa1 premessa2
```

## Regola con eccezione

```lean
theorem con_eccezione (Requisito Eccezione Effetto : Prop)
    (regola : Requisito → ¬Eccezione → Effetto)
    (r : Requisito) (e : ¬Eccezione) : Effetto :=
  regola r e
```

## Quantificatori su un dominio

```lean
theorem per_ogni (Soggetto : Type) (Requisito Diritto : Soggetto → Prop)
    (regola : ∀ x, Requisito x → Diritto x)
    (mario : Soggetto) (h : Requisito mario) : Diritto mario :=
  regola mario h
```

## Non derivabilità (errore logico)

Va dimostrata con un controesempio, non asserita. Affermazione del conseguente:

```lean
theorem non_derivabile : ¬ (∀ P Q : Prop, (P → Q) → Q → P) := by
  intro h
  exact h False True (fun _ => trivial) trivial
```

## Incoerenza tra premesse

```lean
theorem incoerenti (P : Prop) (a : P) (b : ¬P) : False := b a
```

Se le premesse sono incoerenti, qualunque conclusione "segue": segnalarlo come criticità invece di presentare il risultato come successo.

## Controllo di coerenza delle premesse

Prima di dimostrare, provare a dimostrare `False` dalle sole premesse con `omega`, `simp_all` o `contradiction`. Se riesce, le premesse sono incoerenti.
