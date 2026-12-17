# FRAYMUS Logic Chain — Runnable Workspace v0.1

**A sequential 8-provider × 2-pass logic-abstraction engine.** Each stage receives the original request and the accumulated structured ledger, contributes a JSON *delta*, and passes the updated ledger onward. The application records provenance and can export a candidate skill specification.

> **Honest scope:** This version is a functioning orchestration prototype, not an automatic universal tool recreator. The included demo uses eight **synthetic** provider fixtures; it does not call real AI until configured. It does **not** autonomously generate runnable source code, execute generated code, prove research claims, reverse-engineer paid services, or validate skills. Exported skills are explicitly marked `candidate_unverified`.

## Start in under a minute

Requires **Python 3.10+**, no pip packages, no build step.

```bash
cd FRAYMUS-Logic-Chain
python3 run.py
```

Open **http://127.0.0.1:8765** and click **Run double-pass chain**. On Windows, use `py run.py` if `python3` is not recognized. The demo builds sixteen stages, saves a run JSON file, and enables candidate skill export.

From the command line:

```bash
python3 -m unittest discover -s tests -v
```

## How your exact concept works

1. A user submits one original technical request.
2. Stage 1 receives that request and the empty ledger.
3. The model returns structured *new logic*, refinements, contradictions, implementation steps, tests, unsupported claims, and dependencies. Generic conversational filler is excluded by prompt and schema.
4. A deterministic merger deduplicates exact normalized strings and preserves source-stage provenance.
5. Stage 2 receives the **original request plus the accumulated ledger**. This repeats in order through stage 8.
6. A second pass goes through the same eight slots, now tasked with refinement, contradiction detection, implementable structure, and tests.
7. Each stage is logged in `runs/<id>.json`, including raw textual output or errors. The UI shows all sixteen stages and the accumulated ledger.
8. Export a **candidate** reusable skill manifest in `skills/candidate-<id>.json`; implementation and genuine validation are future release work.

The engine keeps material caveats such as unproven claims, legal restrictions, missing prerequisites and safety limitations rather than removing them as "noise." The original request remains visible at every stage, reducing drift.

## Directory map

```text
FRAYMUS-Logic-Chain/
├── README.md                         You are here
├── run.py                            Local server launcher
├── .env.example                      Credential variable names (not auto-loaded)
├── .gitignore                        Ignore secrets and runtime artifacts
├── app/
│   ├── __init__.py
│   ├── engine.py                     16 stages, delta parsing, merge, export
│   ├── providers.py                  Demo, OpenAI-compatible, Anthropic, Gemini, Ollama
│   ├── server.py                     Local web server and JSON API
│   ├── index.html                    Dashboard structure
│   ├── style.css                     Dashboard styles
│   └── app.js                        Live run inspector and archive
├── config/
│   ├── providers.json                Default eight synthetic slots
│   └── providers.real.example.json   Eight real/provider-compatible slot examples
├── docs/
│   ├── ARCHITECTURE.md               Full detailed architecture and roadmap
│   └── API.md                        HTTP routes and examples
├── tests/test_engine.py              Unit/integration tests with synthetic models
├── runs/                             Stage histories saved here
└── skills/                           Candidate skill manifests saved here
```

## Connecting actual providers

1. Copy `config/providers.real.example.json` to `config/providers.json`.
2. Set each model to a model **actually available** on your account or local Ollama installation. Sample names beginning with `YOUR_` are placeholders.
3. Set credential environment variables in the terminal from which you start Python. `.env.example` is documentation only; the app does not auto-load `.env`.
4. Set `"allow_remote": true` in `config/providers.json` if you have remote providers.
5. In the dashboard, explicitly tick the remote-provider authorization checkbox for **each run**. Your request and accumulated extracted logic will be transmitted to the configured cloud providers in sequence.
6. **Costs can be significant: up to 16 billable calls per run.** Set rate, token, and time constraints appropriate to your accounts. The time budget is a guard checked *between stages*, not a hard kill of requests already in progress.

Supported adapter kinds:

| `kind` | Purpose | Required settings |
| --- | --- | --- |
| `demo` | Synthetic offline fixture | `name`, optional `model` |
| `ollama` | Local Ollama REST chat | `model`; optional `url` |
| `openai` | OpenAI Chat Completions | `model`, `key_env` |
| `openai_compatible` | Other compatible endpoint, including xAI or self-hosted gateways | `model`, `url`, optional `key_env` |
| `anthropic` | Claude Messages API | `model`, `key_env` |
| `gemini` | Gemini generateContent | `model`, `key_env` |

**Important:** API shapes and model names can change; confirm the chosen provider supports the selected endpoint. `openai` uses Chat Completions, not the newer Responses API. Some models will require adapter changes. Cloud responses have **not** been verified by these local demo tests.

### Ollama-only example

Install/start Ollama separately; run `ollama list` to see installed models. Change **all eight** slots to `kind: "ollama"` and use an installed model name in each slot, e.g.:

```json
{"name":"Local 1","kind":"ollama","model":"YOUR_INSTALLED_MODEL","url":"http://127.0.0.1:11434/api/chat"}
```

No cloud API keys needed. Eight slots may point to the same model; the chain still runs sixteen sequential interactions, but it does not yield eight independent intelligences.

## Security and privacy

- Server binds to `127.0.0.1` (not the public network). Do **not** expose it directly through a reverse proxy.
- API keys are environment variables, read server-side; no keys are sent to the UI. The optional `FRAYMUS_SERVER_TOKEN` protects API routes and is requested in the UI if configured; HTTPS is required if you ever deploy off-host.
- Avoid sending sensitive input to remote providers without rights and user consent. Remote calls require both server config opt-in and per-run approval.
- `runs/` records the **original prompt, all stage output and errors in plaintext**. Keep workspace access restricted, avoid inserting credentials into prompts, and set your own retention policy.
- The application does not run provider-produced commands or code. It does not expose arbitrary URLs to user input; endpoint URLs are administrator-configured.
- Prompt instructions do not guarantee semantic truth or protect perfectly from prompt injection. Treat all generated logic as untrusted until separately tested.
- There is no true sandbox, formal correctness validator, implementation generator, or provider-usage quota manager in this release.

## Limits and decisions

- Exactly 8 slots × exactly 2 sequential passes; failures are logged and the rest of the chain continues using the last valid ledger.
- Each model receives **the original request and the full accumulated ledger**, not just the preceding raw response.
- Deduplication is exact normalized text only, **not** semantic equivalence.
- JSON parsing is strict enough to fail malformed stage outputs; no automatic retries in v0.1.
- Run execution is synchronous. For slow cloud models, the browser waits for the entire chain; there is no SSE/progress stream or background job queue yet. Each stage *is saved as it completes*, so the `runs/` record survives interrupted requests.
- Long ledgers are truncated in the provider prompt at 90,000 characters; the full saved ledger remains intact. A later release should use bounded summaries instead of blind truncation.
- The five-hour objective is a **benchmark target**, not a promise. Set `max_elapsed_seconds` to 18000 by default.

## Next releases

**v0.2:** SSE or WebSocket progress; cancel/resume; retries; bounded semantic context; token/cost measurement; model-specific structured-output enforcement.

**v0.3:** Implementation generator, source artifact writer, static analysis, tests in an isolated, resource-capped sandbox with human approval and clear artifact provenance.

**v0.4:** Candidate skill installer, permissioned execution runtime, reproducibility tests, semantic skill matching, registry search, version tracking and rollback.

**v0.5:** MCP tool-discovery bridge, permission scopes, plugin registry, evidence scorecards, comparative evaluation of one-pass vs two-pass runs, provider ordering optimization.

See `docs/ARCHITECTURE.md` for the full specification.
