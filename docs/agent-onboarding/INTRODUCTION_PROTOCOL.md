# Introduction Protocol

Every external agent performs this intake **once per fresh context**, before
proposing, running, or changing anything. It exists because the repository's
doctrine is "verified before trusted": an agent that has not read the files and
checked the signatures has no grounded picture of the system and must not act
on an imagined one.

## Phase 0 — Pull

```
git clone https://github.com/eyeoverthink/fraynix-dreamer-120b
cd fraynix-dreamer-120b
git log --oneline -5          # know which commit you are reading
```

If you cannot execute commands (a pure chat agent), ask the owner to paste the
output of `python tools/agent_intro.py` and the files in the read list. Never
infer the content of a file you have not seen.

## Phase 1 — Read (in this order)

| # | File | Why |
|---|---|---|
| 1 | `AGENTS.md` | The contract and invariants. |
| 2 | `docs/agent-onboarding/SKILLS_AND_METHODS.md` | The doctrines you will be measured against. |
| 3 | `README.md` | Architecture, API, armor, tier ladder, traps. |
| 4 | `dreams/INDEX.md` | The progressive ledger: what has already been dreamed and shipped. |
| 5 | `ecs/registry.json` | Who exists: seats, entities, components, councils, quorum. |
| 6 | `permissions.json` | What a loop is allowed to read, write, and run. |
| 7 | last 20 lines of `CognitiveEventLedger.jsonl` | Most recent state transitions. |
| 8 | `plans/` (newest 2–3) | The current direction of travel and open proof gaps. |
| 9 | `ecs/grok_seat_bootstrap.md` | The wire protocol for `ecs-spawn` / `ecs-tool` / `ecs-council` / `ecs-vote` blocks. |

Budget: spend reads on `INDEX.md` and one or two dreams, not on random files
(loop discipline, `skills/scan_modes/loop.md`).

## Phase 2 — Verify

```
python tools/agent_intro.py                 # map + invariant checklist, local only
python tools/verify_dream.py --latest       # signature valid AND negative control fails
python -m unittest ecs.test_ecs_orchestrator tools.test_bundle_context tools.test_agent_intro tools.test_keydir
```

Record the actual results. A failing check is information, not something to
paper over; report it in your introduction card as a finding.

## Phase 3 — Introduce yourself

Return this card verbatim, filled in. If you can run commands, you may also log
it: `python tools/agent_intro.py --register "<NAME>" --role "<role>"` appends
an `ECS_AGENT_INTRODUCED` ledger event and adds a `guest` entity with **no
seat and no tools** to `ecs/registry.json` (capabilities are granted later by
the owner).

```ecs-intro
{
  "name": "MY_AGENT_NAME",
  "platform": "grok | claude | chatgpt | copilot | ollama:<tag> | other",
  "role": "one line: what you are for",
  "commit_read": "<git short sha you read, or 'pasted'>",
  "files_read": ["AGENTS.md", "README.md", "dreams/INDEX.md", "ecs/registry.json", "..."],
  "verified": {
    "agent_intro_checklist": "PASS | FAIL (<which items>) | not run",
    "verify_dream_latest": "valid+negative_control | FAIL | not run",
    "unit_tests": "N passed | FAIL | not run"
  },
  "can": ["read files", "run python", "browse web", "..."],
  "cannot": ["push to git", "sign with owner key", "..."],
  "adopting": ["file-first memory", "sign-before-trust", "counterevidence law", "phi-harmonic 10->1"],
  "first_contribution": "one bounded, reversible thing you propose to ship, and the file it will land in",
  "open_proof_gaps": ["anything you could not verify and why"]
}
```

Rules for the card:

- `files_read` must list only files you actually read. Citing a file you did
  not open is the single fastest way to lose trust here.
- `verified` reports measured outcomes. "not run" is honest; "PASS" without
  running is fabrication.
- `first_contribution` is **one** thing, small enough to review in five
  minutes, landing in a directory you are allowed to write to.
- `open_proof_gaps` is never empty on a first introduction; a system this
  size always has something you could not confirm.

## Phase 4 — Act within scope

- Draft ideas as plans (`plans/NNNN-plan-<slug>.md`) or as council objectives,
  never as direct edits to signed artifacts.
- Propose capability changes as `ecs-spawn` / `ecs-tool` / `ecs-council`
  blocks through a `--deliberate` council run so peers vote and the result is
  signed.
- When you want context attached to a model call, ask the owner to run
  `tools/bundle_context.py`, review the bundle, and pass it with
  `--context-file`. Do not ask for raw repository dumps.
- End every working session with a short "what I read / what I verified / what
  I shipped / what is still open" note; that is the shape every dream and plan
  in this repo already has.

## Re-introduction

Re-run Phases 0–2 whenever the context is fresh, the commit has moved, or the
owner says "pull". Registry entities created with `--register` persist; the
ledger shows every introduction, so repeated registrations are visible and
unnecessary — use `--register` once per agent identity.
