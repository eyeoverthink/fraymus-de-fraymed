# Agent Onboarding Kit

This folder is how **any** existing agent — a Grok bot, a Claude or ChatGPT
session, a Copilot/Codex coding agent, a local ollama persona, or a custom app
— pulls this repository, understands it, learns how to run it, and adopts its
strategies, skills and methods before touching anything.

| File | Use it for |
|---|---|
| [`INTRODUCTION_PROTOCOL.md`](INTRODUCTION_PROTOCOL.md) | The step-by-step intake every agent performs once, and the introduction card it must return. |
| [`PASTE_PROMPT.md`](PASTE_PROMPT.md) | Copy-paste prompts for chat agents (Grok / Claude / ChatGPT / Gemini) and a system prompt for API or ollama agents. |
| [`SKILLS_AND_METHODS.md`](SKILLS_AND_METHODS.md) | The doctrines to adopt: file-first memory, sign-before-trust, counterevidence law, phi-harmonic convergence, clock honesty, tier doctrine, traps. |
| [`RUNBOOK.md`](RUNBOOK.md) | How to run each component: persona, daemon, portal, ECS council, context bundler, verified tool loop, tests. |
| `INTRO_PACKET.md` (generated, git-ignored) | Output of `python tools/agent_intro.py --output docs/agent-onboarding/INTRO_PACKET.md`: a verified, redacted orientation snapshot. |

## The 60-second version

```
git clone https://github.com/eyeoverthink/fraynix-dreamer-120b && cd fraynix-dreamer-120b
cat AGENTS.md                                   # the contract
python tools/agent_intro.py                     # verified map + invariant checklist (local only)
python tools/verify_dream.py --latest           # sign-before-trust
python -m unittest ecs.test_ecs_orchestrator tools.test_bundle_context tools.test_agent_intro tools.test_keydir
python tools/agent_intro.py --register "MY_AGENT" --role "what I do"   # optional: log the introduction
```

Then answer with the introduction card from `INTRODUCTION_PROTOCOL.md`.

## Who may do what

External agents inherit the posture in `permissions.json`: **read** the
continuity freely; **write** only where directed (`plans/`, council artifacts
in `dreams/`, untrusted files in `tools/forged/`); **run** only whitelisted
chains; **never** push, never use the owner's keys, never contact the mesh hub,
never transmit repository files to an external model without the owner
reviewing them first. Capabilities beyond this are granted explicitly by the
owner, usually as an ECS `ToolComponent` on a registered entity.

## Keeping the kit honest

The kit describes measured behaviour, not aspirations. When a command, path,
or invariant changes, update `AGENTS.md`, this folder, and
`tools/agent_intro.py` in the same commit, and re-run
`python -m unittest tools.test_agent_intro`.
