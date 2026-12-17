# Runbook — how to run every part

All commands run from the repository root. Windows is the home platform
(`boot_daemon.vbs`, `Deploy-Fraynix120B-FDrive.ps1`); Linux/macOS notes are
given where behaviour differs. Nothing here requires network access except
ollama cloud routing, the xAI API, Grok's website, and `git push`.

## 0. Prerequisites

| Component | Needs |
|---|---|
| Python tools, ECS, tests | Python 3.10+ (standard library only; pure-python Ed25519 in `tools/fraymus_v13.py`) |
| Browser seats | `python -m pip install -r ecs/requirements-browser.txt && python -m playwright install chromium`, a graphical desktop |
| Daemon | JDK 17+ (`javac`, `java`), `git` on PATH or `GIT_EXE`, Python on PATH or `PY_EXE` |
| Persona | ollama with cloud auth for `gpt-oss:120b-cloud` (120b tier) or local weights for 8b / 3b tiers |
| Signing | The agent's private key outside the repo (see §6) |

## 1. Orientation and health (no model, no network)

```
python tools/agent_intro.py                                  # print orientation packet
python tools/agent_intro.py --output docs/agent-onboarding/INTRO_PACKET.md   # save it (git-ignored)
python tools/agent_intro.py --json                           # machine-readable checklist
python tools/verify_dream.py --latest                        # signature + negative control + key parity
python -m unittest ecs.test_ecs_orchestrator tools.test_bundle_context tools.test_agent_intro tools.test_keydir
```

The packet's checklist reports PASS/FAIL per invariant (identity files present,
INDEX signed, registry parses and references valid seats/entities, ledger is
well-formed JSONL, `.gitignore` protects profiles/bundles, forged tools are
not executable from the orchestrator path, etc.). Exit code is non-zero when a
check fails, so it can gate automation.

## 2. Persona (ollama)

```
ollama create fraynix-dreamer-ultimate:120b -f FRAYNIX-DREAMER-120B.Modelfile
ollama create fraynix-dreamer-ultimate:8b   -f tiers/Modelfile-windows-8b
ollama create fraynix-dreamer-ultimate:3b   -f tiers/Modelfile-lite-3b
ollama run fraynix-dreamer-ultimate:120b
```

Traps: always stream-parse cloud models; no `PARAMETER stop` on cloud gpt-oss
personas; do not cap `num_predict` small.

## 3. Daemon (port 8080) and portal

```
javac src/FraymusDreamer120BDaemon.java
DREAMER_MODEL=fraynix-dreamer-ultimate:120b java -cp src FraymusDreamer120BDaemon "$(pwd)"
```

The single argument is the agent root (this repository). On Windows the
committed `boot_daemon.cmd` / `boot_daemon.vbs` do this with absolute
`java.exe`, `GIT_EXE` and `PY_EXE` so detached processes resolve their tools.

Then open `Fraymus_Ouroborus_120B_Portal_v3.html` in a browser. The chat dock
posts to `POST /api/dream`; every synthesis is saved, signed, indexed, and
committed by the daemon. Useful endpoints: `GET /api/status`, `/api/selftest`,
`/api/verify`, `/api/files`, `/api/file?name=`, `POST /api/git-sync`.

**Auto-push is by design** on the owner's box. On any other machine, point
`origin` at a fork or leave push credentials unset unless the owner authorizes
publishing.

## 4. ECS Grok council

Registry: `ecs/registry.json` (seats, entities, components, councils).
Protocol the seats speak: `ecs/grok_seat_bootstrap.md`.

```
# API mode
export XAI_API_KEY_SEAT_1=... XAI_API_KEY_SEAT_2=... XAI_API_KEY_SEAT_3=...
python ecs/ecs_orchestrator.py --mode api "Objective"                         # two-phase + quorum (default)
python ecs/ecs_orchestrator.py --mode api --proposer fx-bldr-0003-grok-seat "Objective"
python ecs/ecs_orchestrator.py --mode api --single-phase "Objective"          # parallel, NO vote: mutations ungated

# Copilot mode (local `copilot` CLI under your Copilot membership; run `copilot` once to sign in)
python ecs/ecs_orchestrator.py --mode copilot "Objective"
python ecs/ecs_orchestrator.py --mode copilot --copilot-bin /path/to/copilot "Objective"   # or COPILOT_CLI_PATH
# per-seat model: "copilot_model": "<model>" on a seat in ecs/registry.json; COPILOT_MODEL for all seats.
# The CLI is invoked with -p/-s only, never --allow-all-tools, from an empty scratch cwd (not the repo root):
# seats return text, the orchestrator gates.

# Browser mode (three isolated Chromium profiles, your three Grok web logins)
python ecs/ecs_orchestrator.py --mode browser --login grok_seat_1   # repeat for seats 2 and 3
python ecs/ecs_orchestrator.py --mode browser "Objective"
```

Outcomes: a signed `dreams/council-<id>-<ts>.md`, ledger events
(`ECS_QUORUM_MET` / `ECS_QUORUM_REJECTED` / `ECS_COUNCIL_COMPLETE` …), and —
only after signing and quorum — serialized, permission-checked mutations to
`ecs/registry.json` and new **untrusted** files in `tools/forged/`.

Only one orchestrator runs at a time (`ecs/.orchestrator.lock`).

## 5. Reviewed context for a model call

```
python tools/bundle_context.py                       # -> ecs/context_bundle.md (git-ignored)
python tools/bundle_context.py --files README.md plans/0016-plan-plan-0016-tryme-loop.md --ledger-tail 10 --max-chars 8000
# READ THE BUNDLE, then:
python ecs/ecs_orchestrator.py --mode api --context-file ecs/context_bundle.md "Objective"
```

Local-only; redaction is basic, not a scanner. Nothing is ever sent
automatically.

## 6. Signing

`tools/sign_dream.py <path> | (no arg = newest dream + INDEX)` signs with the
agent's own key and `tools/verify_dream.py <path> | --latest` verifies with
positive and negative control. The key directory is resolved by
`tools/keydir.py`: `$FRAYMUS_KEYDIR` if set, else `~/.fraymus-v13/dreamer`
(`%USERPROFILE%\.fraymus-v13\dreamer` on Windows, unchanged for existing
installs). It holds `secret` and `pub` as hex and lives outside the repo.
Verification always uses the committed `tools/identity/pub.txt`, so it works on
any machine; `keys_match` is `null` when no live key is present, `true`/`false`
when it is (key parity).

Line endings: `.gitattributes` pins `dreams/`, `plans/`, and the ledger to LF
and marks `*.sig` as non-text, so every checkout verifies the same bytes. A
FAIL that reads "signature covers the CRLF rendering" in `agent_intro.py`
means the file was signed in an `autocrlf` checkout before the pin; the content
is intact and only needs re-signing on the key machine after `git pull`:

```
python tools/sign_dream.py --latest                 # newest dream + dreams/INDEX.md + newest plan
python tools/sign_dream.py plans/<NNNN>-....md      # any older artifact with a missing or stale .sig (e.g. plans/0014)
python tools/verify_dream.py --latest && python tools/agent_intro.py
```

## 7. Verified tool loop (local tiers)

```
python tools/tryme_loop.py "task text" --model fraynix-dreamer-ultimate:8b --max-steps 6
```

The model emits tool calls; the harness executes them under
`permissions.json`, seals every result with its own measurement, and writes a
plan to `plans/`. The model never runs anything.

## 8. Minimal VPS lane (3b tier or headless council runner)

1. Clone the repo as a dedicated user; install Python 3.10+, git, optionally
   ollama with `fraynix-dreamer-ultimate:3b`.
2. Export seat keys from a secret store; never write them to disk in the repo.
3. Do **not** copy the owner's private key. If the box must sign, give it its
   own identity (new keypair, new `pub.txt` committed by the owner) — the
   owner-key boundary applies to machines too.
4. Run `python tools/agent_intro.py` and the unit tests; fix any FAIL before
   enabling automation.
5. Schedule `python ecs/ecs_orchestrator.py --mode api "…"` or
   `tools/tryme_loop.py` under a bounded cron/timer; review `dreams/` and
   `tools/forged/` output before trusting it.
6. Push only if the owner has authorized this machine; otherwise leave commits
   local and let the owner pull.

## 9. Tests

```
python -m unittest ecs.test_ecs_orchestrator tools.test_bundle_context tools.test_agent_intro tools.test_keydir
```

The browser fixture test is skipped when Playwright is not installed.
