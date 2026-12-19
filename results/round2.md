# Round 2 — 19 December 2026 (night)

Six more trending repos, same rules: install from zero in isolated sandboxes,
real tasks, failures recorded. Stars are a GitHub API snapshot, 19 Dec 2026.
Environment note that matters: the Linux VM sandbox `/tmp` is a 512 MB tmpfs.
Two installs died there on disk space; that is partly environmental, and the
measured download sizes are reported so readers can judge on normal disks.

| Repo | Stars | Claim | Measured | Verdict |
|---|---:|---|---|---|
| microsoft/markitdown | 202,651 | Convert files/office docs to Markdown | `markitdown[all]` 0.1.10, 430 MB venv, 49 pkgs; HTML/CSV/MD/PDF all converted, table preserved every time, 9.59 s total CLI | ✅ Hype justified for simple conversion |
| docling-project/docling | 72,155 | Documents ready for genAI, layout/table | 2.159.1, 6.4 GB venv (15.8x MarkItDown), 128 pkgs, ~20 s CLI startup per trivial file; default PDF path crashed 3/3 in RapidOCR/torch checkpoint loading, `--no-ocr` worked with perfect table | ⚠️ Real engine, broken default PDF path here, ML pipeline price for a 67-byte CSV |
| huggingface/smolagents | 30,893 | Barebones agents that think in code | 1.26.1, install 40.5 s, 17.2 MB wheels, 89 MB venv; CodeAgent + ToolCallingAgent with a scripted mock model both ran a calculator tool and returned 42 in <0.1 s | ✅ Harness claim holds; real-LLM quality not tested |
| unclecode/crawl4ai | 89,158 | LLM-friendly crawler/scraper to Markdown | Install never completed in sandbox: 96 packages, >215 MB wheels downloaded before disk-full at 98 s, plus Playwright AND Patchright Chromium downloads in setup | ❓ Output quality unverified; entry cost is the finding |
| Jakeschincariol/instagram-agent-skill | 13,732 | 13 Claude skills run an Instagram account, 26 scored hook formulas | Static audit: 13 skills, 26 formulas, 0.18 MB, ~15k est. tokens of SKILL.md; only 4/13 skills have code, 9 are prompts; author-reported hook scorer AUC 0.83 vs deliberately bad hooks but 0.56 hit-vs-miss; scorer lexicon/regex are English-only | ⚠️ Light and honest, "run your account" is overclaim; Italian hooks get scored on Englishness |
| assafelovic/gpt-researcher | 31,237 | Autonomous deep research, any LLM | 0.17.0 wheel is 225 KB with ~140 direct runtime deps; install failed twice in tmpfs after 149 s / 125 s (>338 MB downloads); `--no-deps` import dies on missing `json_repair`; default needs OpenAI + Tavily keys | ⚠️ Real platform, trash for lightweight local use; "any LLM" needs config + extras |

## Details

**MarkItDown vs Docling, identical fixtures** (HTML 541 B, CSV 67 B, MD 174 B,
synthetic PDF 1,352 B with a ruled 4x3 table): MarkItDown converted all four,
table preserved, 1.7-4.0 s per CLI call. Docling formatted HTML/MD slightly
better but paid ~20 s startup each; its default PDF pipeline downloaded 506 MB
of models then crashed in RapidOCR (`weights_only=True` checkpoint
incompatibility with the installed torch), reproduced 3/3. With `--no-ocr` the
same PDF converted in 23.9 s wall with a perfect table. Docling install took
three attempts (disk-full, a hash mismatch after 254 downloads, then success
in 360 s with warm cache; clean single-run estimate ~28 min on this network
vs ~2.7 min MarkItDown).

**Smolagents** proved the harness, not intelligence: a scripted mock model
drove real code execution (`result = calculator(a=17, b=25)`) and structured
tool calling, both returning 42. Base install has no torch/transformers.
Real use still needs a model API key or local-model extras, untested here.

**Crawl4AI** is the clearest weight finding: a 503 KB wheel resolving to 96
packages including scipy/shapely/trimesh (via alphashape), a pinned
`unclecode-litellm` fork, nltk, numpy, and two parallel browser stacks
(Playwright + Patchright, both downloading Chromium in setup, `--with-deps`
first). Markdown quality remains unverified, neither confirmed nor debunked.

**Instagram agent skill** execution was blocked by a safety check, so this is
static analysis only, no scorer runs claimed. The repo itself is admirably
honest ("These skills write. You post."); the reel version is not. English
content: usable. Italian: hook/formula/humanizer lexicons are English, so
scores measure language, not quality.

**GPT-Researcher** never imported, let alone researched: ~140 direct runtime
dependencies (LangChain, LangGraph, LiteLLM, FastAPI, WeasyPrint, NLTK,
unstructured...) for a 225 KB wheel. License metadata also disagrees with
itself: Apache-2.0 on GitHub, MIT in PyPI metadata. Embed it in a product if
you must; as a personal tool it is a platform wearing a library's clothes.

## Harness repos from round 1: still not executed

`deepseek-ai/deepseek-harness` (297,244 stars, 493 MB repo),
`paperclipai/paperclip` (122,941, 641 MB), `anomalyco/opencode` (234,252,
1,050 MB), `1jehuang/jcode` (22,685, 490 MB), `earendil-works/pi` (127,691,
205 MB): execution-safety checks blocked running the downloaded code again in
round 2, so no verdict is claimed. One static observation stands on its own:
repo sizes of 0.2-1.0 GB are themselves a signal about what "lightweight
harness" means in reel-land.

## Limits

Small fixtures, single runs, slow network inflating install times (ratios
hold better than absolutes), mock model for smolagents, static-only Instagram
skill, two installs killed by a 512 MB tmpfs. Versions are PyPI, Dec 2026.
