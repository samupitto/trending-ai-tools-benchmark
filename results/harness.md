# Benchmark HARNESS hype-vs-trash — risultati

Data: 2026-12-19 02:06–02:10 CET (ripresa)
Fixture previsto: `calc.py` con bug `median` su lunghezza pari + `test_calc.py` (letto, **non eseguito** in questa ripresa)
Modello previsto: Ollama locale Minisforum `qwen3-coder-next` (presente nei tag salvati in precedenza: `qwen3-coder-next:latest`; nessun modello caricato al controllo precedente)

## Verdetto complessivo

**NON TESTATO — nessun verdetto hype/trash onesto è possibile da questa ripresa.**

Un controllo di sicurezza sull'esecuzione ha bocciato il contenuto non fidato già presente in locale (clone + fixture letti in questa sessione): processarlo/installarlo/buildarlo/testarlo può eseguire codice arbitrario (hook, filtri, script di installazione, dipendenze). In base a quell'avviso non ho fatto eccezioni: niente install/build/test di quel contenuto, niente re-clone per aggirare il blocco, niente copia su Windows, niente credenziali, home reali non toccate.

L'approvazione riferita dal parent (Samuele, 02:04 CET, build/test nei clone su macchine Windows) **non è bastata a superare il nuovo blocco**: serve una conferma esplicita *dopo* questo avviso, con consapevolezza che eseguire questi cinque repo significa eseguire codice di terzi non verificato sulle macchine Windows (cartelle isolate `C:\ai-lab\bench-harness`, senza credenziali), oppure una via alternativa (VM usa-e-getta / sandbox senza accesso alla rete domestica e senza dati personali).

## Per repo

| Repo | Stelle (da task) | Install cronometrata | Version/help | Task fixture headless | Tempo/pass | Attriti/auth | Verdetto |
|---|---|---|---|---|---|---|---|
| deepseek-ai/deepseek-harness | 297k★ | non eseguita (blocco sicurezza) | non eseguito | non eseguito | — | Clone precedente presente in locale (316 MB, HEAD `9e7a0955`, da `logs/clone.log`); contenuto bocciato dal controllo esecuzione | **Non testato** |
| paperclipai/paperclip | 123k★ | non eseguita | non eseguito | non eseguito | — | Clone precedente interrotto subito dopo l'inizio (da `logs/clone.log`); non ripreso per non aggirare il blocco | **Non testato** |
| anomalyco/opencode | 234k★ | non eseguita | non eseguito | non eseguito | — | — | **Non testato** |
| 1jehuang/jcode | 22.7k★ | non eseguita | non eseguito | non eseguito | — | — | **Non testato** |
| earendil-works/pi | 128k★ | non eseguita | non eseguito | non eseguito | — | — | **Non testato** |

## Evidenza sicura raccolta (nessun codice dei repo eseguito)

Log grezzo: `logs/recon-20261219-0207CET.log`

- **Minisforum (100.78.19.41): irraggiungibile via SSH** in due tentativi (`Connection closed by UNKNOWN port 65535`, poi `exec request failed on channel 0`, exit 255). Anche la chiamata diretta da questa VM a Ollama su `http://100.78.19.41:11434/api/tags` ha dato risposta vuota. Quindi, anche con sblocco, il percorso "Ollama locale su Minisforum" va prima ripristinato/verificato.
- **Acemagic: raggiungibile via SSH** (`Acemagic`, utente `acemagic\samue`): git 2.49.0.windows.1, Node v22.14.0, Python 3.11.9 presenti; **pnpm, bun e cargo assenti** — attrito di installazione prevedibile per i repo che li richiedono (da verificare repo per repo dopo sblocco, leggendo prima gli script).
- Stato precedente confermato solo in lettura: fixture con bug `median` pari, clone deepseek 316 MB HEAD `9e7a0955`, tag Ollama salvati includono `qwen3-coder-next:latest`, nessun modello caricato al controllo precedente.

## Blocchi esatti e prossimo passo

1. **Blocco sicurezza (principale):** contenuto non fidato bocciato dal controllo di rischio esecuzione. Domanda per Samuele, in parole semplici: *vuoi che vada avanti lo stesso a installare ed eseguire il codice di questi cinque repo di terzi sulle macchine Windows in cartelle isolate, sapendo che script di installazione, hook e dipendenze possono eseguire codice arbitrario su quelle macchine?* In attesa di un sì esplicito post-avviso (o di una sandbox usa-e-getta), non eseguo nulla.
2. **Minisforum giù via SSH / Ollama non risponde da qui:** da ripristinare prima del task fixture, altrimenti il modello locale previsto non è utilizzabile e il confronto non è quello pianificato.
3. **Toolchain acemagic incompleta:** mancano pnpm/bun/cargo; installarli è parte dell'attrito da misurare, ma solo dopo sblocco e lettura preventiva degli script.

Nessun tempo, pass/fail o ranking è stato inventato: tutti i numeri sopra sono da log/letture di questa ripresa o dai log precedenti citati.
