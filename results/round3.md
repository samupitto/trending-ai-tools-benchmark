# Round 3 — 19 December 2026 (night, agent frameworks)

Same rules: isolated venvs, no credentials, no real LLM keys. Stars are a
GitHub API snapshot, 19 Dec 2026 ~03:00 CET. Install times include network.

| Repo | Stars | Claim | Measured | Verdict |
|---|---:|---|---|---|
| pydantic/pydantic-ai | 21,785 | Typed end to end, every model | 2.82.0 full pkg: 95.5 s install, 95 pkgs, 287 MB; TestModel agent with tool + structured output validated offline, ~10 ms/run median | ✅ DX real, use `pydantic-ai-slim` not the full meta-package |
| langchain-ai/langgraph | 46,497 | Resilient stateful agents | 1.3.5: 45.5 s, 39 pkgs, 92 MB; 3-node graph with reducer state, checkpoint + streaming verified, ~4 ms/invoke | ✅ Solid state machine, no intelligence included |
| crewAIInc/crewAI | 62,026 | Production-ready multi-agent workflows | 1.15.54: ~99 s, 89 pkgs, 682 MB venv (lancedb+pyarrow 387 MB); Agent/Task/Crew build keyless, kickoff fails fast 0.069 s with clear MissingAPIKeyError; implicit OpenAI default, telemetry opt-out | ⚠️ Works, fat, noisy errors |
| microsoft/graphrag | 37,140 | Graph-based RAG | 3.3.0: ~188 s, 140 pkgs, 1,103 MB venv; `init` interactive (hangs unattended), `index` without key hung >90 s silently, empty log, no preflight; README says maintenance mode, not officially supported | 🗑️ Research artifact, trash as product |

## Details

**Pydantic-ai** is the rare framework whose offline test story is real:
`TestModel` drove a tool loop and validated structured output with zero keys.
Overhead ~10 ms/run is irrelevant next to LLM latency. The full package drags
in every provider SDK plus MCP/Logfire/OTel/uvicorn: 287 MB. Slim + one
provider extra is the sane install (slim itself not measured here).

**LangGraph** verified exactly what it is: typed state with reducers,
checkpointing, streaming, ~4 ms/invoke. Nodes are your code; resilience with
the in-memory checkpointer dies with the process. Justified for branching,
cycles, human-in-the-loop, resume. Overkill for a linear chain.

**CrewAI** builds agents keyless and fails fast and clearly without a key,
which is more than GraphRAG manages. But 682 MB to orchestrate LLM calls,
~2 s import, an implicit `gpt-6-luna` OpenAI default, triple nested
tracebacks, event-bus warnings, a credentials file and sqlite DB created on
the side, anonymous telemetry on by default.

**GraphRAG**: the README is honest (maintenance mode, expensive indexing, not
an official Microsoft offering) and the measurement agrees: 1.1 GB, interactive
init that hangs in automation, indexing without a key that hangs silently
with an empty log instead of saying "key missing". 37k stars are 2024 paper
heritage, not a maintenance signal. Caveat: the hang may be aggravated by this
sandbox's proxy (LiteLLM remote cost-map fetch errors); the missing preflight
and empty log are measured regardless.

## Limits

No real LLM anywhere: framework overhead and failure modes measured, agent
quality/cost not. Single machine, shared CPU, install times network-bound.
