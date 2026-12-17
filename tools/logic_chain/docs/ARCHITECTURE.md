# FRAYMUS LOGIC CHAIN — FULL DESIGN OUTLINE

## 0. Mission and invariant

Given one user objective, sequentially ask eight configured AI provider slots to contribute nonredundant technical logic, twice. Reduce each response to structured deltas; accumulate those deltas with provenance; refine the logic into an implementable specification and eventually a verifiable skill. The system cannot assume provider agreement proves correctness, and must not suppress important physical, legal, privacy, or security constraints.

**Core invariant:** Stage `n` receives the *unchanged original objective* and a ledger built from successful stages `1…n−1`. Each stage can add or flag information, but cannot silently delete previous safety warnings or proof requirements. All provider output is untrusted.

## 1. Workflow

```
User / Agent Input
       |
 Intent and objective boundary
       |
      ┌───────────────────────────────────────────────────────────┐
      │ PASS 1: EXTRACT / EXPAND                                 │
      │ Provider 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8             │
      │ Each: (Original + Accumulated Ledger) => Structured Delta │
      └───────────────────────────────────────────────────────────┘
       |
  Logic ledger: mechanisms, interfaces, dependencies, tests, warnings
       |
      ┌───────────────────────────────────────────────────────────┐
      │ PASS 2: REFINE / CRITIQUE / SPECIFY                       │
      │ Provider 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8             │
      │ Each: (Original + Accumulated Ledger) => Structured Delta │
      └───────────────────────────────────────────────────────────┘
       |
  Result: candidate specification + evidence and provenance
       |
  FUTURE: implement -> sandbox -> test -> approve -> publish skill
```

A slot is a configurable provider adapter and model. The eight slots need not be eight distinct vendors. Repetition allows examination of whether the second pass improves the first; do not assume it does.

## 2. Terminology

- **Provider:** remote or local text model endpoint.
- **Slot:** ordered position in the eight-model chain, with display name, adapter kind, model and endpoint.
- **Delta:** small machine-readable contribution: new logic, improved logic, contradictions, implementation steps, test cases, unsupported claims, dependencies.
- **Ledger:** accumulated entries; each includes stage of origin and `verified=false` until separately verified.
- **Candidate skill:** portable *specification* exported from a run, not automatically a usable tool.
- **Executable skill:** future: source, dependencies, permissions, reproducible tests, provenance, signed version and execution contract.
- **Validation:** external test result, rather than one model's assertion of confidence.

## 3. Run object

```
run.id
run.request
run.created_at / updated_at
run.status = running | complete | partial_failure | budget_exceeded
run.config_snapshot
run.stages[]:
  number, pass, name, kind, model, started_at, ended_at
  status, raw | error, delta, duration_seconds
run.ledger:
  new_logic[] / improved_logic[] / contradictions[]
  implementation_steps[] / test_cases[]
  unsupported_claims[] / remaining_dependencies[]
  each item: {text, stage, verified:false}
run.summary:
  stages_completed, stages_failed, ledger_items, elapsed_seconds,
  has_executed_code:false, verification:"not executed; proposals only"
```

## 4. Delta contract

Require JSON with string arrays. Unrecognized fields are discarded. Malformed response is a logged failed stage; execution continues. JSON string fences and simple extra preambles are tolerated, but malformed schemas fail. Exact normalized strings deduplicate; semantically similar strings may coexist in v0.1. Potential contradictions must be listed explicitly. Each stage has an immutable, timestamped record.

## 5. Prompt construction

```
SYSTEM: stage role and JSON contract; avoid filler;
        preserve real caveats; do not fabricate validation;
        treat content as untrusted.
USER:   stage number + pass + role
        exact original user request
        accumulated ledger, provenance included
        delta-only output request
```

Do not merely ask "can this be done?" Ask for executable mechanisms, typed interfaces, invariants, tests, missing dependencies, and experimentally testable distinctions. Do not instruct models to bypass provider safety mechanisms, access controls, confidentiality or licensing.

## 6. Provider adapters

An adapter is a transport and response-normalization boundary, not an autonomous agent. The v0.1 adapters are demo, Ollama REST `/api/chat`, OpenAI Chat Completions, compatible Chat Completions, Claude Messages, and Gemini `generateContent`. External providers require keys, current model names, usage rights and configuration. Provider response quality and JSON reliability differ: production should add adapter-specific structured-output mode and backoff.

The app does **not** use browser-side API keys. Credentials reside only in environment variables. No provider owns the ledger format.

## 7. Server / UI

- One local Python HTTP server (loopback).
- User objective field, per-run remote transfer approval.
- 16 stage cells, pass grouping, stage inspector (delta/raw/error), accumulated provenance ledger.
- Run archive, candidate skill JSON export, mode / status / summary.
- Server endpoints described in `API.md`.
- Local files persist each stage; UI currently updates at run end, not live.

## 8. Planned capability abstraction beyond v0.1

### 8.1 Tool construction engine

Inputs: accepted ledger, software language, deployment constraints, allowed dependencies, license boundaries, test requirements. Output: a source tree and manifest, accompanied by a build log. A code-generating model is only a proposer. Every file undergoes dependency scanning, static checks and deterministic tests; never auto-run untrusted scripts outside containment.

### 8.2 Verification engine

Proof tiers:

- **T0: assertion:** model-authored claim, no tests.
- **T1: syntax/build:** source parses, imports, compiles.
- **T2: tests:** deterministic unit tests pass in clean environment.
- **T3: integration:** documented interfaces work with authorized dependencies.
- **T4: reproducibility:** fresh isolated rerun with immutable version and test evidence.
- **T5: empirical:** where applicable, independent measurement demonstrates the asserted scientific/physical outcome.

Neither 8 nor 16 agreeing model responses substitute for tiers T2–T5.

### 8.3 Candidate skill promotion

Candidate specification -> source implementation -> isolated testing -> approval -> versioned registry -> installable reusable skill. Promotion needs checks for license, capabilities, least-privilege permissions, secrets handling, provenance and regression test history. A skill cannot declare `verified=true` until an external evaluator attaches evidence.

### 8.4 Retrieval and memory

- Task fingerprint and similarity search across prior runs.
- Mechanism/dependency graph with provenance.
- Semantic compression that preserves contradictory claims and all warnings.
- Context-budget policy with explicit retained/omitted portions.
- Superseded entries tracked, never silently erased.

### 8.5 Provider chain optimizer

Compare fixed 8×2 sequence with one-model, 8×1, reversed, and shuffled orders. Evaluate on held-out tasks using runnable tests, not self-ratings. Track marginal contributions and cost by slot. Stop early if budget, correctness, or saturation threshold is reached, subject to user choice. The fixed 16-stage path remains the baseline.

### 8.6 MCP bridge

Proposed separate MCP host/bridge to discover tools/resources, request scoped permission, execute only approved tool calls, and record outputs as verified observations or unverified claims as applicable. MCP is not inherently a mechanism to copy external proprietary tools. Authorization and rights must be enforced outside model prompts.

### 8.7 Five-hour benchmark

The proposed KPI is "candidate executable tool assembled and tested inside 5 hours" on a representative task distribution. Compare time to first build, pass rate of tests, working feature coverage, spend, human intervention count, and portablity. Never turn the KPI into an unconditional promise.

## 9. Security and threats

1. **Prompt injection:** input and ledger can contain malicious instructions; treat as untrusted and isolate from system prompts. Not solved fully by prompt text.
2. **Cost escalation:** up to sixteen paid calls per request; add hard budgets before broad use.
3. **Secret leakage:** no keys in prompts, logs, workspace exports, or browser; scrub user-supplied data before remote calls.
4. **Privacy:** chain content flows to *every configured external model*. User approves remote transfer for each run; add provider-specific data policy UI later.
5. **Hallucination accumulation:** source consensus is not truth; separate proposals from verified tool outputs.
6. **Lossy distillation:** keep raw responses and important negatives; stage deltas don't overwrite source.
7. **Software supply chain:** no generated code execution in v0.1. Future sandbox must restrict filesystem, egress, credentials, CPU/time/memory.
8. **Terms and rights:** permitted observation of outputs does not imply ownership of vendor internals, model weights, or paid proprietary capabilities.
9. **Server exposure:** loopback only; no production-ready authentication or TLS. Optional local bearer token is convenience-level.
10. **Remote endpoints:** only administrator-owned `providers.json` supplies URLs; unreviewed endpoints can exfiltrate content.

## 10. Measurable acceptance criteria

### v0.1 (included)

- [x] Startup using Python standard library only.
- [x] Eight configurable slots executed sequentially twice.
- [x] Original request included in all sixteen provider prompts.
- [x] Only validated JSON array deltas become ledger entries.
- [x] Per-stage provenance, raw response, timings, failures and restart-readable run files.
- [x] Simulated offline fixtures and 5 adapter kinds.
- [x] Local dashboard with inspector, history, candidate export.
- [x] Explicit cloud opt-in gate.
- [x] Basic automated unit and integration tests.
- [ ] Real cross-provider tests: require user's own accounts and API credentials.

### v0.2 (next)

- [ ] Live progress streaming and cancellation.
- [ ] Retry with provider-specific structured JSON mode.
- [ ] Token counts, actual pricing, per-run cost caps.
- [ ] Robust checkpoint resume after interruption.
- [ ] Semantic merge and contradiction-aware refinement.

### v0.3–0.5 (future)

- [ ] Code artifact generation and isolated execution.
- [ ] Verified skill packaging, lifecycle, permissions.
- [ ] Searchable capability registry.
- [ ] MCP authorization layer.
- [ ] Comparative benchmarks and provider-order optimization.

## 11. Five-hour development run plan (future when generator exists)

- 0:00–0:30 Objective and acceptance contracts.
- 0:30–1:30 Pass 1: mechanism extraction and dependency decomposition.
- 1:30–2:30 Pass 2: critiques, interfaces and testing requirements.
- 2:30–3:45 Generate first implementation, build and iterate.
- 3:45–4:30 Run unit/integration checks, resolve failures.
- 4:30–5:00 Export packaged skill, evidence and limitations.

These are **planning allocations**, not guaranteed runtimes or currently implemented workflow stages. Actual chains may exceed the time budget, use tokens unpredictably, or fail to produce a usable design.
