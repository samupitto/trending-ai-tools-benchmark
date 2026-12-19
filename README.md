# Trending AI Tools: Hype vs Trash — measured, not reposted

Instagram reels and GitHub trending pages promote a new "game-changing" AI repo every day.
This repo checks a sample of them the boring way: clone them, install them from zero,
run real tasks, and publish what actually happened — including the failures.

**Round 1 — 19 December 2026.** 14 repos selected from Instagram reels, saved posts and
GitHub trending. 9 measured, 5 harness repos not executed (see "Not tested" — the reason
is documented, not hidden).

## Verdicts at a glance

| Repo | Stars* | Reel / trending claim | Measured | Verdict |
|---|---:|---|---|---|
| [mattpocock/skills](https://github.com/mattpocock/skills) | 352k | 27 engineering skills | 39 skills (~27 maintained), 0.82 MB, cleanest structure of the set | ✅ Best signal/noise. Cherry-pick single skills |
| [obra/superpowers](https://github.com/obra/superpowers) | 340k | Development method as skills | Single-shot A/B: +29% LOC, +25% output tokens, 3/3 pass (same as baseline) | ⚠️ Coherent methodology, heavy outside its loop |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | 325k | Harness performance system | 5,255 files, 68.6 MB, ~4.0M unique markdown tokens, 329 skills | 🗑️ Trash as an install, useful as a quarry |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 216k | "−53% code, −45% tokens" | Local A/B: −17% LOC, +2% output tokens, 2/3 pass vs baseline 3/3 | ⚠️ Real idea, inflated numbers |
| [browser-use/browser-use](https://github.com/browser-use/browser-use) | 124k | Autonomous browser agent | Install/import clean on 2 hosts; local-model task produced no result | ❓ Unverified locally |
| [mem0ai/mem0](https://github.com/mem0ai/mem0) | 71k | Drop-in memory layer | Default dies without OpenAI key; hand-assembled local config: search 4/4 | ⚠️ Real library, "drop-in" is hype |
| [yamadashy/repomix](https://github.com/yamadashy/repomix) | 30k | Pack a repo into one file | Exactly that, 2.2–4.0 s, secrets excluded, `--compress` −38.6% tokens on real code | ✅ Real, zero hype |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | 222k | Scrape/search → markdown | Keyless tier works: scrape 0.42–0.94 s, search 1.44 s | ✅ Real, but it's their cloud |
| [brianlee0113/hire-your-mck](https://github.com/brianlee0113/hire-your-mck) | 1.7k | McKinsey deck, a source for every number | Renderer + source verifier exist in code; not run end-to-end | 🔬 Most substantial small repo, needs a pilot |

\* GitHub API snapshot, 19 Dec 2026. Stars measure distribution, not quality — that is
roughly the point of this repo.

## Where the candidates came from

Reels (creator → claim), saved posts, and GitHub trending lists, cross-checked against
the real repos (stars, license, last push):

- @ariacodez, @contentlab.cc, @sneakylarper — DeepSeek Harness "broke GitHub records,
  replaces Claude Code" → `deepseek-ai/deepseek-harness` (297k★, MIT)
- @aimortal.ig, @decodingai.vs, @abhijayarora_ — Paperclip "build a software company
  of AI employees" → `paperclipai/paperclip` (123k★, MIT)
- @mahanaicoach — ECC harness performance system → `affaan-m/ECC`
- @cinderandcrown — Repomix "pack a whole repo into one file" → `yamadashy/repomix`
- @sahni.ai — browser-use among "free alternatives to paid agent platforms"
- @aiwithbibek (saved) — hire-your-mck, ex-McKinsey deck skill with sourced numbers
- Saved posts — `1jehuang/jcode`; trending lists — superpowers, ponytail,
  mattpocock/skills, opencode, pi, firecrawl, mem0

## Methodology

- **Hardware**: home cluster — Minisforum (Ryzen AI MAX+ 395, 128 GB, Ollama local
  models), Beelink SER4 4800U/32 GB, AceMagic 7840HS/32 GB, plus a Linux VM
  (4 CPU / 7.8 GB) for lightweight tools. Host is declared per result.
- **Local model**: `qwen3-coder-next` (79.7B Q4_K_M, 51.7 GB) on the Minisforum via
  Ollama; `qwen3:14b` where noted. Temperature 0, fixed seeds.
- **Skills A/B**: 3 identical Python tasks with hidden automated tests, three
  conditions — baseline, +ponytail core skill, +superpowers TDD skill. Pass/LOC/tokens
  measured from Ollama counters. Script: [`scripts/skills-ab-bench.py`](scripts/skills-ab-bench.py).
- **Tools**: install from zero in isolated venv/sandbox, timed; one real task each
  (pack a fixture repo, scrape/search live pages, add/search memories, browser task).
- **Rules**: no credentials, no paid tiers, code read before executing installers,
  failures recorded as failures. Token estimates from text use chars/4 and are
  labelled as estimates; A/B tokens are real counters.

Full per-category reports: [`results/skills.md`](results/skills.md) ·
[`results/tools.md`](results/tools.md) · [`results/harness.md`](results/harness.md) ·
[`results/github-meta.json`](results/github-meta.json)

## Key measured results

**Skills A/B (3 tasks, local model, single-shot):** baseline 3/3 pass, 65 LOC,
762 output tokens. +Ponytail 2/3, 54 LOC (−17%), 779 tokens (+2%) — less code on easy
tasks, a shadowing bug on the validation-heavy one, with a `shortcut:` comment on
broken code. +Superpowers-TDD 3/3, 84 LOC (+29%), 955 tokens (+25%) — defensive
duplication, no tests written. On small well-specified tasks the local model needed
neither. This measures prompt effect, not full agentic workflows.

**Repomix** does exactly what the reel says. Default mode is a well-behaved `cat`
(+3.6% overhead vs gitignore-aware concatenation, secrets/`node_modules` excluded);
`--compress` cut tokens 38.6% on real code, lossily.

**Firecrawl** keyless tier is real and fast (0.42 s scrape), but the product is their
cloud; self-hosting means a Docker Compose stack (Redis/Postgres/browser) under
AGPL-3.0 and was not tested here.

**Mem0** out of the box requires an OpenAI key. A fully local config (fastembed +
embedded Qdrant + Ollama) took extra dependencies and manual assembly; then search
was top-1 correct 4/4 at 0.01–0.05 s. The LLM fact-extraction path was not verified.

**Browser-use** installed and imported cleanly on Windows and Linux; the local-model
browser task never produced an observed result (SSH drop, then no output within the
observation window, with two large models contending for memory). Unverified, not
debunked.

**ECC** is the clearest hype case: 329 skills and ~4M tokens of unique markdown.
Nobody maintains that; loading it wholesale would destroy an agent's context.
Grep it and steal single skills instead.

## Round 2 — six more, same night

Full report: [`results/round2.md`](results/round2.md)

| Repo | Stars* | Claim | Measured | Verdict |
|---|---:|---|---|---|
| microsoft/markitdown | 202,651 | Files/office to Markdown | All 4 fixtures converted, table preserved, 9.59 s total, 430 MB venv | ✅ Hype justified |
| docling-project/docling | 72,155 | Layout/table-ready documents | 6.4 GB venv, ~20 s startup/file, default PDF crashed 3/3 (RapidOCR/torch), `--no-ocr` fine | ⚠️ Real engine, broken default here |
| huggingface/smolagents | 30,893 | Barebones code agents | 17 MB wheels; CodeAgent+ToolCallingAgent ran tool with mock model, 42 in <0.1 s | ✅ Harness holds |
| unclecode/crawl4ai | 89,158 | LLM-friendly crawler | Install died: 96 pkgs, >215 MB wheels, 2 Chromium stacks | ❓ Output unverified, weight is the finding |
| Jakeschincariol/instagram-agent-skill | 13,732 | 13 skills run your Instagram | 13 skills/26 formulas real, 9/13 prompt-only, scorer English-only (static audit) | ⚠️ Overclaim, honest repo |
| assafelovic/gpt-researcher | 31,237 | Autonomous deep research, any LLM | 225 KB wheel, ~140 direct deps, install failed in sandbox, needs OpenAI+Tavily by default | ⚠️ Platform, not a library |

The five round-1 harness repos were blocked by execution-safety checks again;
still no verdict claimed for them. Details and limits in round2.md.

## Round 3 — agent frameworks

Full report: [`results/round3.md`](results/round3.md)

| Repo | Stars* | Claim | Measured | Verdict |
|---|---:|---|---|---|
| pydantic/pydantic-ai | 21,785 | Typed end to end | TestModel tool+structured output offline, ~10 ms/run; full pkg 287 MB/95 pkgs | ✅ Use slim |
| langchain-ai/langgraph | 46,497 | Resilient agents | State/checkpoint/streaming verified, ~4 ms/invoke, 92 MB | ✅ State machine, no magic |
| crewAIInc/crewAI | 62,026 | Production multi-agent | 682 MB venv, keyless build ok, kickoff fail-fast clear, implicit OpenAI default | ⚠️ Works, fat |
| microsoft/graphrag | 37,140 | Graph RAG | 1.1 GB, init interactive, index keyless hangs silently; maintenance mode per README | 🗑️ Research artifact |

## Not tested — and why

Five harness repos (`deepseek-ai/deepseek-harness`, `paperclipai/paperclip`,
`anomalyco/opencode`, `1jehuang/jcode`, `earendil-works/pi`) were **not executed**
in round 1: an execution-safety check flagged the downloaded third-party code, and
the run was stopped rather than forced. Clone/recon data and the exact blocker are
in [`results/harness.md`](results/harness.md). No verdict is claimed for them.
Round 2 will run them in a disposable sandbox or not at all.

Also not verified: hire-your-mck end-to-end deck generation, mem0 LLM extraction
on-host, firecrawl self-host and JS-heavy/bot-walled pages, browser-use with a
cloud model.

## Limits

Small n everywhere (3 A/B tasks, 5 memories, 2 scrapes + 1 search). One local model
family. Install times include network conditions. Stars are a 19 Dec 2026 snapshot.
Verdicts are for a home-cluster, local-first workflow; your mileage will differ.

## License

MIT for the scripts and write-ups in this repo. Tested repos keep their own licenses
(mostly MIT; mem0 Apache-2.0; firecrawl AGPL-3.0).
