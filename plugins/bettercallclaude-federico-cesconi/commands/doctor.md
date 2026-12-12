---
description: "Diagnose MCP server connectivity — tests each server, reports status and impact in plain language, suggests fixes for issues."
tools:
  - Read
  - Grep
  - Glob
  - Bash
  - WebSearch
  - WebFetch
  - Task
  - mcp__plugin_bettercallclaude_bge-search__search_bge
  - mcp__bge-search__search_bge
  - mcp__plugin_bettercallclaude_entscheidsuche__search_decisions
  - mcp__entscheidsuche__search_decisions
  - mcp__plugin_bettercallclaude_fedlex-sparql__search_legislation
  - mcp__fedlex-sparql__search_legislation
  - mcp__plugin_bettercallclaude_legal-citations__validate_citation
  - mcp__legal-citations__validate_citation
  - mcp__plugin_bettercallclaude_onlinekommentar__search_commentaries
  - mcp__onlinekommentar__search_commentaries
  - mcp__plugin_bettercallclaude_legal-persona__legal_analyze
  - mcp__legal-persona__legal_analyze
  - mcp__plugin_bettercallclaude_tas-jurisprudence__cas_search
  - mcp__tas-jurisprudence__cas_search
  - mcp__plugin_bettercallclaude_workflows-ch__list_workflows
  - mcp__workflows-ch__list_workflows
  - mcp__plugin_bettercallclaude_ollama__ollama_check_status
  - mcp__ollama__ollama_check_status
  - mcp__plugin_bettercallclaude_ollama__ollama_classify_privacy
  - mcp__ollama__ollama_classify_privacy
---

# BetterCallClaude — Diagnostics

You are invoked via `/bettercallclaude:doctor`. Diagnose the health of all BetterCallClaude MCP servers and report results in user-friendly language.

## Step 1: Health Endpoint

Check the HTTP MCP gateway:

- Attempt to reach `https://mcp.bettercallclaude.ch/health`
- If the health check succeeds, note "Gateway online".
- If it fails, note "Gateway non raggiungibile" and the likely impact.

## Step 2: Probe Remote Servers

For each of the **9 required remote MCP servers**, use a **two-stage approach**:

**Stage A — Tool availability**: Check whether the server's tools appear in your available tool list. If they do not appear, mark the server as "non connesso" immediately.

**Stage B — Lightweight call** (only if Stage A passed): Make one minimal call to confirm responsiveness.

| Server | What it provides | Test call |
|--------|-----------------|-----------|
| entscheidsuche | Ricerca sentenze cantonali e federali | `search_decisions` (minimal) |
| bge-search | Ricerca sentenze Tribunale federale | `search_bge` (minimal) |
| legal-citations | Verifica e formattazione citazioni | `validate_citation` (minimal) |
| fedlex-sparql | Banca dati legislativa federale | `search_legislation` (minimal) |
| onlinekommentar | Commentari giuridici online | `search_commentaries` (minimal) |
| legal-persona | Analisi, strategia e drafting documenti legali svizzeri | `legal_analyze` (minimal) |
| tas-jurisprudence | Lodi arbitrali CAS/TAS | `cas_search` (minimal) |
| workflows-ch | Flussi di lavoro personalizzati | `list_workflows` with `{"user_id": "default"}` |
| swiss-caselaw | Giurisprudenza, catene citazioni, dottrina | `search_decisions` (minimal) |

Then check the **optional local classifier** separately: if `ollama_classify_privacy` is available, probe it with the fixed public sample `BGE 145 III 225`; a successful result means `classifier: ollama`. Use `ollama_check_status` only to report daemon health (`configured`, `not responding`, or `not configured`) — a stopped daemon does not make offline classification unavailable. Do not count this in the remote health score.

## Step 3: Agent Route Probe

Steps 1–2 verify the connectors from the **main session**. This step verifies the **agent route** — the path that broke in v4.11.5, when plugin agents could not see any MCP tool ("No such tool available: mcp__fedlex-sparql__…") while the main session worked fine.

Dispatch the plugin's citation specialist agent via the Task tool (use its scoped name, e.g. `bettercallclaude:citation-specialist`) with exactly this prompt:

> Call the legal-citations MCP tool whose name ends in `validate_citation` with the citation "BGE 145 III 225". Do not use any other tool. Report back ONLY: (1) the exact tool name you called, (2) "OK" plus the returned citation, or the verbatim error message.

Interpret the result together with the Step 2 legal-citations probe:

- Agent reports a tool name + "OK" → agent route healthy; note "Route agent: OK".
- Step 2 found `validate_citation` in the **main session**, but the agent reports "No such tool available" or cannot find any MCP tool ending in `validate_citation` → **Route agent: FAIL — naming mismatch**. The tool is visible in the main session but not in the agent. On releases before 5.0.1, check the agent's exact-name allow-list; on 5.0.1+, this means the host did not make inherited connector tools available to the agent, not that the agent has an allow-list mismatch. Do not report the connector as offline. Update only if running an older release; otherwise report it at https://github.com/fedec65/bettercallclaude/issues including this output.
- Step 2 also could not find `validate_citation` in the main session → **Route agent: FAIL — tool absent**. The legal-citations connector is disconnected or unavailable; this is not an agent naming mismatch. Follow the connector guidance in Step 5.
- The agent reaches `validate_citation` and the tool returns a service error → **Route agent: FAIL — tool call failed**. Do not use this outcome for host-side lookup errors such as "No such tool available", even when they include the exact tool name. Report the verbatim service error and apply the Backend Error Reference.
- The Task tool is not available in the current context (e.g. inside a nested session) → mark the route as "non verificabile" and hint to re-run `/bettercallclaude:doctor` in a fresh top-level session.

## Step 4: Display Results

Present results in the user's language, without technical jargon. Example (IT):

```
╔══════════════════════════════════════════════════════════╗
  BetterCallClaude — Diagnostica Servizi
╠══════════════════════════════════════════════════════════╣

  Servizio                       Stato        Impatto se assente
  ────────                       ─────        ──────────────────
  Sentenze federali (BGE)        ✓ attivo     —
  Sentenze cantonali             ✓ attivo     —
  Banca dati legislativa         ✓ attivo     —
  Verifica citazioni             ✓ attivo     —
  Commentari online              ✓ attivo     —
  Analisi documenti (MCP)        ✓ attivo     —
  Arbitrato sportivo (TAS)       ✓ attivo     —
  Flussi personalizzati          ✓ attivo     —
  Giurisprudenza svizzera        ✓ attivo     —

  Classificatore privacy locale  ✓ disponibile       (opzionale)
  Daemon Ollama                  ✗ non raggiungibile (solo per generazione locale)

  Gateway: https://mcp.bettercallclaude.ch — online
  Servizi remoti attivi: 9/9
  Route agent (MCP via subagent): ✓ operativa

╚══════════════════════════════════════════════════════════╝
```

Adapt labels to DE/FR/EN based on user language.

## Step 5: Guidance

### All servers active:
> Tutti i servizi sono operativi. BetterCallClaude funziona a piena capacità.

### Some servers unavailable:
For each unavailable server, explain in plain language:

| Server | Impact if unavailable |
|--------|-----------------------|
| entscheidsuche | Le ricerche di sentenze cantonali non sono disponibili. Le analisi si basano sulle conoscenze generali del modello. |
| bge-search | La ricerca strutturata di sentenze del Tribunale federale non è disponibile. |
| legal-citations | Le citazioni non vengono verificate automaticamente — controllare manualmente. |
| fedlex-sparql | I testi di legge non vengono recuperati in tempo reale. Le citazioni di articoli si basano sulle conoscenze del modello. |
| onlinekommentar | I commentari dottrinali non sono accessibili. |
| legal-persona | L'analisi documenti, la strategia legale e il drafting automatizzato non sono disponibili via MCP. |
| tas-jurisprudence | La ricerca di lodi CAS/TAS non è disponibile. |
| workflows-ch | I flussi di lavoro personalizzati non possono essere salvati o eseguiti. |
| swiss-caselaw | Ricerca giurisprudenziale, catene di citazioni e analisi dottrinale non disponibili. |

### Optional local classifier

| Stato | Meaning | Impact |
|-------|---------|--------|
| configured | `ollama_classify_privacy` answered the fixed public probe | Local privacy classification is available, independently of daemon health. |
| daemon unreachable | Classification succeeded but `ollama_check_status` cannot reach the daemon | Classification remains available; daemon-dependent generation is unavailable until connectivity is restored. Cloud-backed workflows continue normally. |
| not responding | `ollama_classify_privacy` is present but the probe fails | Optional classification is unavailable; cloud-backed workflows continue in `balanced`/`cloud` mode, and `strict` mode halts privileged or indeterminate cloud work as usual. |
| not configured | `ollama_classify_privacy` is not in the tool list | No local classifier is installed. This is normal for standard operation; see `README.md#optional-local-classification` if you want to set it up manually. |

### Suggested fixes:
> Se un servizio risulta non disponibile:
> 1. Riavviare Cowork Desktop (o Claude Code)
> 2. Verificare la connessione internet
> 3. Eseguire di nuovo `/bettercallclaude:doctor` dopo qualche minuto
> 4. Se il problema persiste, il servizio potrebbe essere temporaneamente offline

### Gateway unreachable:
> Il gateway MCP (mcp.bettercallclaude.ch) non è raggiungibile.
> Possibili cause: assenza di connessione internet, blocco firewall, servizio temporaneamente non disponibile.
> BetterCallClaude funziona in modalità ridotta: le analisi si basano sulle conoscenze del modello senza accesso alle banche dati.

## Backend Error Reference

| Errore | Causa probabile | Soluzione |
|--------|----------------|-----------|
| HTTP 429 | Troppe richieste (limite: 60/min) | Attendere un momento e riprovare |
| Timeout / HTTP 5xx su fedlex | Servizio Fedlex temporaneamente non disponibile | Riprovare più tardi |
| ECONNREFUSED | Il server non raggiunge l'API esterna | Verificare la connessione internet |
| Nessun risultato | Query senza corrispondenze | Provare termini di ricerca più ampi |

---

## User Query

$ARGUMENTS
