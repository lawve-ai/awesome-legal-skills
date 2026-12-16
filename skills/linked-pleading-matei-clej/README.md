# linked-pleading

A side-by-side verification viewer for legal drafts, as an agent skill.

The draft sits on the left. The source bundle sits on the right, as the real PDF. An optional third pane holds the authorities. Every proposition in the draft carries a verbatim quote of the passage it rests on; stepping through the draft turns the bundle to the cited page and highlights the quoted words.

The compiler checks every quote against the bundle's text layer before the viewer is built:

| Status | Meaning |
|---|---|
| `located` | The quoted words are in the bundle, exactly (after normalising whitespace, hyphenation, ligatures and quotation marks). |
| `approx` | A close fuzzy match only. Drawn differently, and reported. |
| `ambiguous` | Located, but the words occur in more than one place. Reported. |
| `unlocated` | Not found. Reported, and given no highlight. |

It shows that the quoted words are where the draft says they are. Whether those words support the proposition is for the lawyer, and the viewer makes that check quick.

Uses: checking a draft against its record before it is filed; an evidence summary pinned line by line to the evidence; a draft handed to a supervisor, client or co-counsel in a form they can verify.

## Install

Copy the folder into your skills directory, e.g. `~/.claude/skills/linked-pleading/`, then:

```bash
python3 -m pip install pymupdf rapidfuzz
```

Optional: LibreOffice (to take `.docx`, `.rtf`, `.odt` and similar as sources) and `ocrmypdf` (to make scanned pages searchable). Python 3.10 or later.

## Try it

```bash
python3 examples/make_sources.py
python3 scripts/linked.py examples/sources examples/sample.lplead --auth examples/auth_sources
```

This builds two small bundles from invented documents, grounds the sample draft and opens `examples/sample_LINKED.html`. The sample contains one quote that is not in the bundle and one that occurs twice, so the report reads 9 located, 1 unlocated, 1 ambiguous.

`SKILL.md` has the full workflow; `references/FORMAT.md` the file formats.

## Tests

```bash
python3 tests/test_provenance.py
python3 tests/test_grounding.py
```

See `references/TESTING.md`.

## Privacy

The scripts and the viewer run locally and make no network calls; `serve.py` binds to `127.0.0.1` only. The agent that writes the quotes reads the source documents through whichever model runs the skill; with a hosted model such as Claude, those documents are sent to the model's provider. The self-contained HTML embeds the whole bundle: handle it as you would the bundle.

## Licence

MIT (see `LICENSE`). The bundled PDF.js is Apache-2.0; its image decoders are BSD and MIT. PyMuPDF, which you install yourself, is AGPL-3.0 or commercial. See `THIRD_PARTY_NOTICES.md`.
