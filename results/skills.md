# Benchmark SKILLS/PROMPT — hype vs trash (19/12/2026)

Repo analizzati a commit shallow HEAD del 19/12/2026 ~01:56 CET. Stelle verificate via GitHub API lo stesso giorno.
**Nessuno script/install dei repo è stato eseguito**: solo lettura statica del testo + inventario. L'unico codice eseguito è il nostro harness A/B e il codice generato dal modello locale (controllato per pattern pericolosi, env ripulita, HOME temporanea).
Token stimati = **chars/4** (dichiarato, approssimativo); i token dell'A/B sono invece quelli veri riportati da Ollama (`prompt_eval_count`/`eval_count`).

## Tabella statica

| Repo | ★ (API) | Clone shallow | Dimensione worktree | File | SKILL.md (file / nomi unici) | Markdown unico ~token (chars/4) | Licenza | Commit |
|---|---:|---:|---:|---:|---:|---:|---|---|
| obra/superpowers | 340.444 | 2,26 s | 1,77 MB | 239 | 15 / 15 | ~247k | MIT | `522986dabe61` |
| DietrichGebert/ponytail | 216.034 | 19,67 s | 13,0 MB | 234 | 14 / 7 | ~79k | MIT | `c01848810e99` |
| mattpocock/skills | 352.062 | 1,23 s | 0,82 MB | 239 | 39 / 39 | ~183k | MIT | `349eb107553f` |
| affaan-m/ECC | 324.727 | 55,80 s | 68,59 MB | 5.255 | 1.143 / 332 | ~4.021k | MIT | `5c9d7b2f71b9` |
| brianlee0113/hire-your-mck | 1.735 | 8,73 s | 8,29 MB | 112 | 1 / 1 | ~65k | MIT | `2b393bc611f6` |

Note di lettura della tabella:
- Tempi clone dipendenti dalla rete del momento (ponytail 13 MB ma 19,7 s = asset binari; ECC 55,8 s). Non sono un benchmark di qualità.
- "Markdown unico" deduplica per hash di contenuto: ECC ha 3.146 file .md (~4,64M token stimati lordi) che scendono a ~4,02M unici — mirror per-harness ovunque (`.agents/`, `pi/`, `plugins/devin/`, `skills/`…). Ponytail: 7 skill vere, duplicate in `.openclaw/`.
- Parole totali nei file di testo: ECC ~4,18M, hire-your-mck ~305k (molto codice Python), superpowers ~210k, ponytail ~166k, mattpocock ~116k.
- Dimensione media SKILL.md: superpowers 10.127 chars (~2.532 tok), ECC 8.358, mattpocock 4.611, ponytail 4.177 (core `ponytail` da solo: 3.496 chars ≈ 874 tok), hire-your-mck 21.626 (una sola skill-monstre ≈ 5.406 tok, più references per 85.189 chars ≈ 21k tok se caricate tutte).

## Struttura e superficie eseguibile (inventario, non eseguito)

- **superpowers**: 15 skill di processo (brainstorming, TDD, systematic-debugging, subagent-driven-development, verification-before-completion…), hook session-start, 54 file shell (test inclusi), 67 file con nome test/spec. Telemetria dichiarata: logo del visual companion caricato dal loro sito con versione, opt-out via env — da sapere prima di installare.
- **ponytail**: core minuscolo, ma attorno: hook per ~20 harness, dashboard "band", statusline, benchmark propri in `benchmarks/` con risultati datati, asset/i18n. 68 file di codice, 36 test-named. Il repo è 13 MB per un prompt da 3,5 KB: il valore è il prompt, il resto è distribuzione/marketing.
- **mattpocock/skills**: il più pulito. 39 skill = 20 engineering + 7 productivity + 3 misc (dichiarate frozen/non mantenute in SCOPE.md) + 9 in-progress → ~27 mantenute davvero. Solo 5 file shell, niente hook machinery. Filosofia dichiarata: piccole, componibili, editabili, niente processo imposto.
- **ECC**: claim README verificati nei conteggi canonici (72 agents, 329 skills in `skills/`, 99 commands) — ma il totale reale è 5.255 file, 1.490 file di codice, 38 shell/ps1 inclusi install/uninstall per una dozzina di harness, rules/hooks/mcp-configs/manifests. Il README stesso avverte di non impilare metodi di installazione. È una discarica organizzata: utile come cava da cui pescare singole skill, assurdo da installare intero.
- **hire-your-mck**: 1 skill + renderer Python vero (pptx_render.py 238 KB, check.py 79 KB, xlsx_render, verify.py), 9 esempi JSON, duplicazione renderer root/`plugin/` (stesse dimensioni). Il claim "una fonte per numero" è architetturalmente reale nel codice letto: ogni numero è un `data_point` con source_id, excerpt verbatim, URL, locator; i derivati hanno formula che diventa formula Excel viva; senza fonte → placeholder "?" con sticker ILLUSTRATIVE; `verify.py` riapre le fonti web e cerca l'excerpt nella pagina (match/not_found/unreachable). **Non verificato end-to-end**: non abbiamo eseguito il renderer né generato un deck.

## A/B reale su modello locale (Minisforum Ollama)

Setup: `qwen3-coder-next:latest` (79,7B Q4_K_M, 51,7 GB) via tunnel Tailscale, `/api/tags` verificato, warmup load 77,9 s.
3 task Python identici per condizione, spec con edge case, test automatici nascosti al modello, temperatura 0, seed 42, `num_ctx` 8192, risposta = solo code block.
Condizioni: **baseline** (system minimale) vs **+ponytail** (SKILL.md core integrale, 3.496 chars) vs **+superpowers-tdd** (skill test-driven-development integrale, 9.556 chars).
Replica con seed 7: output **identici** (temp 0 deterministico) — conferma di stabilità, non campione nuovo. n=3 task, single-shot: **non** testa i workflow agentici completi (subagent, review loop, TDD red/green vero), solo l'effetto del prompt estratto.

| Task | Baseline | +Ponytail | +Superpowers-TDD |
|---|---|---|---|
| parse_duration | ✅ pass, 35 LOC, 418 tok out | ❌ **fail**, 34 LOC, 477 tok out | ✅ pass, 54 LOC, 616 tok out |
| slugify | ✅ pass, 17 LOC, 203 tok | ✅ pass, 12 LOC, 187 tok | ✅ pass, 17 LOC, 200 tok |
| top_words | ✅ pass, 13 LOC, 141 tok | ✅ pass, 8 LOC, 115 tok | ✅ pass, 13 LOC, 139 tok |
| **Totale** | **3/3, 65 LOC, 762 tok out, 499 tok prompt, 15,2 s gen** | **2/3, 54 LOC (−17%), 779 tok out (+2%), 2.884 tok prompt, 17,8 s gen** | **3/3, 84 LOC (+29%), 955 tok out (+25%), 7.540 tok prompt, 23,3 s gen** |

Tempi gen = prompt_eval + eval da Ollama, escluso load modello (la prima richiesta di ogni run ha ricaricato ~31 s). Overhead prompt misurato per task: ponytail +795 tok, superpowers-tdd +2.347 tok rispetto a baseline.

Lettura onesta:
- Ponytail riduce le LOC dove il task è facile (slugify −29%, top_words −38%: codice pulito, stdlib giusta), ma sul task con validazione ha prodotto validazione ridondante e un bug da shadowing (`s` riusata come int poi `.replace()`) — con tanto di commento "shortcut:" in calce a codice rotto. Il claim README "−53% codice, −45% token" (loro bench: Claude Code, Opus, 39 task, 5 run) **non si riproduce** in questo single-shot locale: LOC −17%, token out +2%, e contando il prompt il totale è ~2,9× baseline (in sessione vera il prompt si ammortizza/cache, qui era fresco ogni volta).
- Superpowers-TDD in single-shot è solo zavorra: +29% LOC di validazione difensiva duplicata, nessun test scritto (il formato imposto lo vietava, in conflitto con l'Iron Law della skill). Non è una bocciatura del workflow agentico completo — è la prova che quella skill fuori dal suo loop costa e basta.
- Baseline 3/3: su task piccoli e ben specificati, qwen3-coder-next non ha bisogno di nessuna delle due.

## Verdetti

1. **mattpocock/skills — il migliore rapporto segnale/rumore.** Piccolo, curato, componibile, onesto su cosa è frozen/in-progress. Da pescare singole skill (tdd, diagnosing-bugs, grill-with-docs) e adattarle, non installare in blocco alla cieca. Non testato in A/B qui.
2. **ponytail — idea vera, hype gonfiato.** Il core da ~874 tok fa davvero scrivere meno codice sui task facili; i numeri da copertina non reggono fuori dal loro bench, e non protegge dai bug (anzi: shortcut dichiarato su codice rotto). Vale una versione "lite" scritta da noi in AGENTS.md; non vale installare hook/dashboard/band.
3. **superpowers — metodologia coerente, pesante.** 15 skill lunghe (~2,5k tok l'una) pensate per sessioni agentiche lunghe con subagent e review: plausibile lì, zavorra in single-shot (misurato). Cherry-pick: verification-before-completion e systematic-debugging. Occhio alla telemetria del visual companion.
4. **ECC — trash come installazione, cava come libreria.** 68,6 MB, ~4M token di markdown unico, 329 skill: nessuno può mantenere/curare quella roba, e il contesto dell'agente ne uscirebbe distrutto se caricata senza selezione feroce. Mai install full; al massimo grep e copia della singola skill che serve, leggendola.
5. **hire-your-mck — il più sostanzioso dei cinque, da provare.** Niente prompt fuffa: renderer, checker e verify delle fonti esistono nel codice e il design "niente fonte = placeholder" è esattamente la regola deck di Samuele. Resta non provato end-to-end: pilot su un deck vero (con approvazione) prima di fidarsi; attenzione al costo contesto se references caricate tutte (~21k tok stimati) e alle dipendenze Python (python-pptx, openpyxl, pillow, pymupdf per i PDF).

## Limiti

- A/B: n=3 task, 1 modello, temp 0, single-shot senza tool/loop. Misura l'effetto-prompt, non i sistemi completi.
- Statico: conteggi e lettura; nessun test dei repo eseguito, nessun install provato, qualità delle singole skill ECC/mattpocock non valutata una a una.
- Stelle/fork: snapshot API 19/12/2026, non indicano qualità.

## Dati grezzi

- `raw/clone.log`, `raw/static-stats.json`, `raw/static-dedup.json`, `raw/structure-extra.json`
- `raw/gh-*.json` (GitHub API), `raw/ollama-tags.json`, `raw/ollama-ps-before.json`, `raw/warmup.json`
- `raw/ab/` e `raw/ab-seed7/`: `bench.py`, `results.json`, per ogni run `response.json/txt`, `solution.py`, `test_solution.py`, `test-output.txt`
- `repos/` — clone shallow dei cinque repo
