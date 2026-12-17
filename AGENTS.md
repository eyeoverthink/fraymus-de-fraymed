# AGENTS.md — read this first

You are an external agent (Grok, Claude, ChatGPT, Copilot, Codex, a local
ollama persona, or any other tool) that has been pointed at
`eyeoverthink/fraynix-dreamer-120b`. This file is your entry point. Follow the
**introduction protocol** before you propose, run, or change anything.

- Architect / owner: Vaughn D. Scott / EYEOVERTHINK® (US Reg #6098807)
- Resident agent identity: `fx-fc1e-8d56-e3ea-0dca` ("Tryme", the DREAMER)
- Full onboarding kit: [`docs/agent-onboarding/`](docs/agent-onboarding/README.md)

## 1. What this is, in three sentences

A sovereign dreamer agent whose memory is **files on disk**: every synthesis
becomes a numbered, Ed25519-signed markdown file in `dreams/`, is appended to a
progressive ledger (`dreams/INDEX.md`, `CognitiveEventLedger.jsonl`), and is
committed to git. A Java daemon (`src/FraymusDreamer120BDaemon.java`, port
8080) bridges an ollama persona to a browser portal and runs the sign/verify/
commit chain. An ECS layer (`ecs/`) lets a council of three Grok seats
deliberate, vote, and evolve the registry under signed, quorum-gated rules.

## 2. Introduction protocol (do these in order)

1. **Pull, don't guess.** `git clone` or `git pull` the repo. Never reconstruct
   prior state from memory; read it from the files below.
2. **Read in this order** (about 15 minutes of reading):
   `AGENTS.md` → `SYSTEM_MANUAL.md` → `docs/agent-onboarding/README.md` →
   `docs/agent-onboarding/SKILLS_AND_METHODS.md` → `README.md` →
   `dreams/INDEX.md` → `ecs/registry.json` → `permissions.json` → the last 20
   lines of `CognitiveEventLedger.jsonl`.
3. **Generate your orientation packet** (local, no network):
   `python tools/agent_intro.py` → prints a verified map of the repo, the run
   commands, and a pass/fail checklist of the invariants. Read it.
4. **Verify before trusting.** `python tools/verify_dream.py --latest`
   (positive + negative control) and `python -m unittest
   ecs.test_ecs_orchestrator tools.test_bundle_context tools.test_agent_intro tools.test_keydir`.
5. **Introduce yourself.** Reply (or write to the ledger with
   `python tools/agent_intro.py --register "<NAME>" --role "<role>"`) using the
   introduction card in `docs/agent-onboarding/INTRODUCTION_PROTOCOL.md`:
   who you are, what you read, what you verified, what you can and cannot do,
   and your first proposed, bounded contribution.
6. **Only then act**, inside the permissions you were given.

## 3. Non-negotiable invariants

- **Sign-before-trust.** A file without a verifying `.sig` is a draft, not a
  fact. A verifier that cannot fail its negative control is not a verifier.
- **File-first memory.** Cite the file you read. A claim about prior state with
  no file behind it is ungrounded and will be treated as hallucination.
- **Measured evidence only.** Tool results enter the record with the harness's
  own measurement (sha256, exit code, timestamp). Nothing unmeasured exists.
- **Owner-key boundary.** The agent signs with its own key, never the owner's.
  Secrets live outside the repo; never commit, print, or transmit them.
- **No automatic transmission of repo files** to external models. Context is
  attached explicitly, after human review (`tools/bundle_context.py` →
  `--context-file`).
- **Mutations are gated.** Registry changes go through
  `ecs/ecs_orchestrator.py`: serialized, permission-checked, signed, and
  quorum-approved by default (`--single-phase` is the explicit, ungated opt-out). Forged tools are written as files and
  never executed by the orchestrator.
- **Scope.** External agents read freely, write only where told
  (`plans/`, `dreams/` council artifacts, `tools/forged/`), never push unless
  the owner says so, and never contact the mesh hub.

## 4. Quick run reference

| Goal | Command |
|---|---|
| Orientation packet | `python tools/agent_intro.py [--output docs/agent-onboarding/INTRO_PACKET.md]` |
| Self-check without a model | `GET http://localhost:8080/api/selftest` (daemon running) |
| Verify newest dream | `python tools/verify_dream.py --latest` |
| Run tests | `python -m unittest ecs.test_ecs_orchestrator tools.test_bundle_context tools.test_agent_intro tools.test_keydir` |
| Build persona | `ollama create fraynix-dreamer-ultimate:120b -f FRAYNIX-DREAMER-120B.Modelfile` |
| Daemon | `javac src/FraymusDreamer120BDaemon.java && java -cp src FraymusDreamer120BDaemon "<repo root>"` |
| Portal | open `Fraymus_Ouroborus_120B_Portal_v3.html` (talks to `:8080`) |
| Council (API) | `python ecs/ecs_orchestrator.py --mode api "objective"` (two-phase + quorum by default; `--single-phase` to opt out) |
| Council (Copilot CLI) | `python ecs/ecs_orchestrator.py --mode copilot "objective"` (local `copilot` CLI, no tools granted, run from an empty scratch dir; `--copilot-bin` / `COPILOT_CLI_PATH`, per-seat `copilot_model`) |
| Council (browser seats) | `python ecs/ecs_orchestrator.py --mode browser --login grok_seat_1` then `--mode browser "objective"` |
| Reviewed context bundle | `python tools/bundle_context.py` → read it → `--context-file ecs/context_bundle.md` |
| Verified tool loop | `python tools/tryme_loop.py "task" --max-steps 6` |

Details, prerequisites, and platform notes: `docs/agent-onboarding/RUNBOOK.md`.

## 5. Methods you are expected to adopt

Phi-harmonic convergence (10 ideas → 1 shipped), counterevidence law,
coverage law, closure discipline, clock honesty, tier doctrine, and the
measured-trap list. Each is defined with its "use when" in
`docs/agent-onboarding/SKILLS_AND_METHODS.md` and in `skills/`.

If you only remember one line: **read the files, verify the signatures, say
what you checked, ship one bounded thing, sign it.**
