# Benchmark TOOLS — hype vs misurato (19/12/2026)

Host dichiarati: **VM** `htch-runtime` (Linux, Python 3.12.3, Node v24.22.1, 4 CPU/7.8 GB) per repomix/firecrawl/mem0 (leggeri); **Minisforum** (Windows, Python 3.12.10, Ollama locale `127.0.0.1:11434`, Chrome presente) per browser-use. Nessuna credenziale usata. Log grezzi in `logs/`, numeri in `results.json`, fixture in `fixture/`, sandbox in `sandbox/`.

## TL;DR verdetti

| Tool | Claim reel/README | Misurato | Verdetto |
|---|---|---|---|
| repomix 30.008★ MIT | "pack repo in 1 file per LLM" | Fa esattamente quello, 2.2–4.0 s | ✅ **Reale, zero hype** |
| firecrawl 221.731★ AGPL-3.0 | scrape/search → markdown per agenti | Keyless funziona: scrape 0.42–0.94 s, search 1.44 s | ✅ **Reale, ma è cloud** (self-host = compose pesante) |
| mem0 70.691★ Apache-2.0 | "memory layer" drop-in | Default muore senza chiave OpenAI; locale assemblato a mano: search 4/4 | ⚠️ **Reale come libreria, hype sul "drop-in"** |
| browser-use 123.854★ MIT | agente browser autonomo | Install/import ok su 2 host, task locale **senza esito** | ❓ **Non verificato** end-to-end in locale |

## 1. repomix 1.19.0 (VM, `npx repomix@latest`)

- Install freddo npx: **29.8 s**, cache npm 162 MB. Run a caldo: 2.2–4.0 s.
- Fixture sintetica (32 file, 208 KB con `node_modules`/log/binario/`.env`): impacchetta **28 file, 25.934 token, 89.386 char** in 2.47 s. Esclusi correttamente `.env` (**segreto finto non presente nell'output**), `node_modules`, `*.log`, binario.
- Vs baseline: naive `cat` di tutto = 208.302 B (−57% grazie alle esclusioni); `cat` intelligente rispettando `.gitignore` = 86.240 B → repomix è **+3.6% di overhead** (header/struttura). Nessuna compressione magica di default: è un cat ben fatto con conteggio token vero.
- `--compress` su fixture: 25.347 token (−2.3%, le docs ripetitive dominano). Su **codice reale** (stdlib `http`, 5 file, cat 214.458 B): default 48.249 token/216.529 char in 3.99 s; `--compress` **29.623 token (−38.6%)**/114.097 char in 3.02 s — ma è tree-sitter lossy (firme/struttura, corpi tagliati): utile per overview, non per debug.
- **Verdetto:** il claim del reel è vero alla lettera. Valore = esclusioni giuste + security check + token count + compress opzionale. Per Samuele: utile per dare contesto Qwen/locale senza incollare a mano; non riduce i token se vuoi il codice intero.

## 2. firecrawl — SDK `firecrawl-py` 4.63.0 (VM)

- `pip install` in venv: **50.0 s**, venv 49 MB.
- **Senza API key funziona davvero** (tier keyless, claim README 1.000 crediti/mese): scrape example.com **0.42 s** (959 char markdown), scrape Wikipedia/Lecco **0.94 s** (57.711 char, markdown pulito con tabelle/link), search "Lecco lake" **1.44 s** con risultati sensati. Chiave finta → `UnauthorizedError: Invalid token` (quindi il keyless è un percorso vero, non un bypass).
- Self-host **non testato**: docker assente sulla VM; da README serve Docker Compose con Redis + PostgreSQL + browser service, licenza AGPL-3.0, e "Alexandria" resta solo cloud.
- **Verdetto:** reale e veloce, ma il prodotto è la loro infra cloud con quota gratuita; in locale o paghi il costo operativo del compose o dipendi da loro. Niente test JS-heavy/bot-wall: il claim "works on the real web" resta non verificato qui.

## 3. mem0 — `mem0ai` 2.2.1 (VM)

- `pip install mem0ai`: **64.1 s**, venv 200 MB. Default `Memory()` senza chiave: **`OpenAIError: Missing credentials`** — LLM ed embedder di default sono OpenAI. Il "drop-in" del README presuppone una chiave (o il loro cloud).
- Config 100% locale assemblata a mano: embedder `fastembed` (install extra 33.6 s) con `BAAI/bge-small-en-v1.5` (non il default `gte-large`), vector store qdrant embedded su disco, LLM Ollama `qwen3:14b` su Minisforum (lib `ollama` extra, 3.2 s; venv finale 343 MB). Init 1.3 s.
- `add(infer=False)`: 0.18–0.27 s/fatto (5 fatti). `search`: **top-1 corretta 4/4**, score 0.71–0.78, **0.01–0.05 s/query**. Warning silenziosi: encoder BM25 e spaCy assenti senza `mem0ai[nlp]` → hybrid search degradato senza dirlo forte.
- `add(infer=True)` (la parte "intelligente": estrazione fatti via LLM): **`LLMError: Failed to connect to Ollama`** — da VM il Minisforum non è raggiungibile direttamente (solo proxy SSH), quindi **non verificato**; andrebbe provato on-host sul Minisforum.
- **Verdetto:** libreria vera, ma out-of-box è OpenAI-dipendente; il locale richiede 2 dipendenze extra non nel quickstart + un LLM locale raggiungibile. Per il cluster: sensato solo se gira sulla stessa macchina di Ollama; il valore aggiunto (infer/dedup/update) qui non è stato dimostrato.

## 4. browser-use 1.0.12 (Minisforum + VM)

- Install: Minisforum **85.8 s** (venv 175 MB), VM 76.5 s (venv 220 MB); import VM 3.36 s. Pulito su entrambi.
- API letta dal codice: `Browser('chrome')` = Chrome utente già aperto (rifiuta `headless`), `Browser('chromium')` = launch locale; Ollama via `ChatOpenAI(model='qwen3:14b', base_url='http://127.0.0.1:11434/v1', api_key=dummy)`; `judge=True` di default (disattivato nel test). Il percorso default del prodotto resta cloud: chiave + gateway modelli + cloud browser.
- Task (example.com → heading + primo link, `max_steps=10`, timeout 420 s, modello locale qwen3:14b):
  - Tentativo 1: log "Task: ..." poi **SSH broken pipe a ~80 s**; Minisforum irraggiungibile ~5 min (acemagic raggiungibile come controllo; nessun reboot, boot 00:17). Causa non classificata.
  - Tentativo 2 detached (02:09 CET): al check di chiusura ~02:13 CET log ancora vuoti, **nessun esito osservato** (timeout interno non ancora scaduto). Contesa: qwen3:14b 16.7 GB + qwen3-coder-next 52 GB già in VRAM.
- **Verdetto:** hype **non confermato né smentito** sul task locale: install/import solidi, ma zero risultati misurati con modello locale. Non adottarlo per il cluster finché un task banale non chiude in tempi ragionevoli con un modello locale; col cloud è un altro prodotto (a pagamento).

## Limiti di questo bench

- Fixture repomix sintetica; codice reale solo stdlib `http` (5 file). Firecrawl: 2 scrape + 1 search, niente pagine JS/bot-wall, niente self-host. Mem0: 5 fatti/4 query, solo `infer=False`. Browser-use: task non completato/osservato.
- Tempi install includono rete/proxy della VM. Artefatto ambiente: `/tmp` tmpfs 512 MB pieno ha fatto fallire un `pip install` (risolto con `TMPDIR` nel sandbox) — non è colpa dei tool.
- I README di browser-use/mem0 contengono istruzioni rivolte ad agenti (invio feedback, signup automatico): ignorate, nessuna credenziale creata/usata.
- Chiusura anticipata su richiesta: niente rerun lunghi; i due buchi aperti sono mem0 `infer=True` on-host e browser-use task locale completato.
