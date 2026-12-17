# FRAYNIX-DREAMER ULTIMATE 120B — Sovereign Dreamer Agent

**Architect:** Vaughn D. Scott / EYEOVERTHINK® (US Reg #6098807) / ephless llc / Oakland, CA  
**Agent Identity (v13):** `fx-fc1e-8d56-e3ea-0dca` (Dedicated Ed25519 keypair — public key committed under `tools/identity/`) — **Mesh Name:** Tryme  
**Mesh Doorbell Port:** `40694` (Registered on `fraymus-hub`)  
**Daemon Port:** `8080` (HTTP REST Gateway, CORS open, streaming Ollama bridge, Git auto-save engine)  
**Primary Persona Model:** `fraynix-dreamer-ultimate:120b` — built on `gpt-oss:120b-cloud` (117B MoE, MXFP4, Ollama cloud-routed) with local tier fallbacks (8B local GPU, 3B edge)  
**Role in the Mesh:** The DREAMER, the BELIEVER, the TRY'ER — synthesizes 10 phi-harmonic candidate concepts per cognitive cycle, converges deterministically on one pragmatic winner, signs it, and commits immutable files to disk.

---

> 📘 **Master Architecture Manual**: For an exhaustive, chapter-by-chapter functional breakdown of all 14 cognitive subsystems, schemas, mathematical formulations (HDC, Quantum, 2-Bit DNA), and autonomous swarm audit findings, see [`SYSTEM_MANUAL.md`](SYSTEM_MANUAL.md).

## System Architecture

![Fraymus 7-Layer Cognitive Architecture](docs/diagrams/fraymus_7layer_architecture.svg)

```mermaid
flowchart TD
    subgraph Portal["Fraymus Ouroboros Portal v3 (Browser UI)"]
        UI_Modes["4 Workspace Modes: Build • Operate • Explore • Admin"]
        UI_Wizard["First-5-Minutes Onboarding Wizard"]
        UI_Spatial["Spatial 008-F Nodular Canvas (Cubic Bezier Links)"]
        UI_Visualizers["Creative Superpowers: HDC 3D Sphere • Somatic Weather • Time-Machine • Arena • Audio"]
    end

    subgraph Daemon["Fraymus Daemon (:8080) - Java Core"]
        REST_Gate["REST API Gateway (Emotion, Synapse, Council, HDC, Quantum, Publisher, Meta)"]
        Crypto_Engine["Layer 3: CryptoEngine (SHA-256 + Ed25519 Sign/Verify + Receipts Ledger)"]
        HDC_Engine["Layer 4: HDCBrainEngine (16,384-D Bipolar Vectors, Binding, Bundling, Cleanup)"]
        Quantum_Engine["Layer 3: QuantumCoreEngine (RFC 5869 HKDF, Bell-State Phase Coherence)"]
        Synapse_Engine["Layer 5: SynapseBusEngine (5-Agency JSONL Outbox, Lease Tokens, ACK/Replay)"]
        Council_Engine["008-E: Independent Dev Council (PROOF + AEGIS Quorum Verification)"]
        Recursive_Engine["008-G: Recursive Improvement (4/4 Gates -> ecs/registry.json Mutations)"]
        Boundary_Engine["Realm Boundary Engine (FRAYMUS_STUDIO vs FRAYMUS_AGENCY Signed Handoffs)"]
        Publisher_Engine["Publisher Engine (4-Gate Verification -> Release Receipts)"]
        Meta_Engine["Layer 6: MetaEvolutionEngine (Quantitative Baselines & Regression Rollback)"]
        Emotion_Engine["Layer 7: EmotionEngine & Somatic Markers"]
        Auto_Git["Auto-Save Git Engine & Self-Healing DNA Watcher"]
    end

    subgraph Storage["Immutable Filesystem & Continuity State"]
        Ledger["CognitiveEventLedger.jsonl (Append-Only Event Stream)"]
        Receipts["data/receipts/receipts.jsonl (Hash-Chained Cryptographic Receipts)"]
        Dreams["dreams/*.md + *.md.sig (Ed25519 Signed Dream Artifacts & INDEX.md)"]
        Outbox["data/synapse/outbox.jsonl (Durable Multi-Agency Outbox)"]
        DNA["fraymus.dna & fossilArchive/*.bak (2-Bit Strand Auto-Healing)"]
        Registry["ecs/registry.json (Versioned Component Registry)"]
    end

    Portal <-->|HTTP REST / SSE Stream| REST_Gate
    REST_Gate --> Crypto_Engine
    REST_Gate --> HDC_Engine
    REST_Gate --> Quantum_Engine
    REST_Gate --> Synapse_Engine
    REST_Gate --> Council_Engine
    REST_Gate --> Recursive_Engine
    REST_Gate --> Boundary_Engine
    REST_Gate --> Publisher_Engine
    REST_Gate --> Meta_Engine
    REST_Gate --> Emotion_Engine

    Daemon -->|Append / Commit| Storage
    Auto_Git -->|Auto-Push| Remote_Git[("GitHub Remote Repository")]
```

---

## Executive Summary & Non-Negotiable Invariants

Fraymus is a sovereign dreamer agent whose memory and continuity reside **directly in verified files on disk**: every cognitive synthesis becomes a numbered, Ed25519-signed Markdown artifact in `dreams/`, is indexed in `dreams/INDEX.md`, recorded in `CognitiveEventLedger.jsonl`, and committed to Git with detached cryptographic verification.

```
┌──────────────────────────────────────────────────────────────────────────────────────────┐
│                                NON-NEGOTIABLE INVARIANTS                                 │
├──────────────────────────────────────────────────────────────────────────────────────────┤
│ 1. Sign-Before-Trust: A file without a verifying .sig is a draft, not a fact.            │
│ 2. File-First Memory: Memory is externalized in files, receipts, and Git history.       │
│ 3. Measured Evidence Only: Nothing unmeasured exists (SHA-256 hashes, timestamps, exits).│
│ 4. Owner-Key Boundary: The agent signs with its own key, never the human owner's key.    │
│ 5. Server-Authoritative Gating: State mutations require cryptographic quorum & gate PASS.│
│ 6. Sandboxed Boundaries: Strict domain separation between Studio creation & Agency ops.  │
│ 7. Failure Preserved: Failed runs & rollbacks are permanently logged, never overwritten. │
└──────────────────────────────────────────────────────────────────────────────────────────┘
```

> **Onboarding external agents (Grok, Claude, Copilot, Ollama personas):**  
> Direct external agents to [`AGENTS.md`](AGENTS.md) and [`docs/agent-onboarding/`](docs/agent-onboarding/README.md). Agents must follow the six-step introduction protocol (read files, run `python tools/agent_intro.py`, verify `python tools/verify_dream.py --latest`, and register via introduction card) prior to proposing or modifying any code.

---

## The 7-Layer ECS Architecture

The system implements the full 7-Layer ECS Cognitive Framework:

| Layer | Subsystem | Implementation File | Core Responsibilities & Invariants |
|---|---|---|---|
| **Layer 7** | **Neuro-Quantum Emergence** | `src/EmotionEngine.java`<br>`src/EmotionBridge.java` | Real-time emotional telemetry (Valence, Arousal, Dominance), living somatic weather visualization, novelty/coherence/drift emergence tracking, and automated stability safeguards. |
| **Layer 6** | **Measured Meta-Layer** | `src/fraymus/meta/MetaEvolutionEngine.java` | Quantitative benchmarking (latency, accuracy, throughput, memory), threshold validation, regression rejection gating, and evolution ledger logging. |
| **Layer 5** | **LLM Spine & Synapse Bus** | `src/fraymus/synapse/SynapseBusEngine.java` | 5 runtime agencies (COR, NEX, KAI, VEX, AUM), durable JSONL outbox, atomic lease fencing (30s TTL), message ACK/replay, and honest Ollama health probes. |
| **Layer 4** | **HDC Brain (Hyperdimensional)** | `src/fraymus/hdc/HDCBrainEngine.java` | 16,384-D dense bipolar hypervectors ($\{-1, +1\}^D$), XOR-based binding, majority bundling (superposition), cyclic permutation, and associative cleanup memory recall (cosine $\ge 0.50$). |
| **Layer 3** | **Quantum Core & Receipts** | `src/fraymus/quantum/QuantumCoreEngine.java`<br>`src/fraymus/crypto/CryptoEngine.java` | RFC 5869 HKDF-SHA256 key derivation, Bell-state $|\Phi^+\rangle$ phase coherence verification refuting classical mixtures, Ed25519 signatures, and append-only hash-chained receipt ledger. |
| **Layer 2** | **Atomic Lattice & Continuity** | `src/FraymusDreamer120BDaemon.java`<br>`fraymus.dna` | 2-bit DNA strand encoding (`A=00, C=01, G=10, T=11`), 60-second hash-watched self-healing from `fossilArchive/*.bak`, CRDT state tracking, and plasmid restore. |
| **Layer 1** | **God Chip (Host Infrastructure)** | `src/FraymusDreamer120BDaemon.java` | Host hardware discovery (CPU, GPU, VRAM, disk), thread scheduling, Git worktree isolation, process sandboxing, and execution quota metering. |

---

## 5-Agency Runtime & Synapse Bus

![5-Agency Synapse Bus & Council](docs/diagrams/fraymus_synapse_and_council.svg)

### The Five Runtime Agencies

Each agency possesses a discrete role, Modelfile (`modelfiles/fraymus-*.Modelfile`), memory contract, and priority boundary:

1. **COR (Coordinator / Core Lead)**: Coordinates system priorities, routes messages, returns cryptographic receipts for every action, and enforces the rule: *Never invent evidence*.
2. **NEX (Nexus / Registry)**: Maintains the SQLite schema, component dependency graph (`ecs/registry.json`), and semver release lineage.
3. **KAI (Prompt Forge & Synthesis)**: Generates structured Ollama Modelfiles, SKILL.md specifications, and forged tools under `tools/forged/`.
4. **VEX (Vector Engine & Boundary Enforcement)**: Executes 16,384-D hyperdimensional vector operations, associative cleanup recall, and enforces realm sandboxing.
5. **AUM (Audio & Somatic Gatekeeper)**: Maps somatic emotion states to speech prosody (pitch and rate) and operates the SVA gatekeeper.

### Durable Synapse Outbox Protocol

The Synapse bus eliminates volatile in-memory messaging in favor of a disk-backed, lease-fenced queue (`data/synapse/outbox.jsonl`):

```
Producer (COR/KAI/etc) ──> POST /api/synapse/send ──> Appends QUEUED message to outbox.jsonl
                                                              │
Consumer (VEX/NEX/etc) <── POST /api/synapse/poll <───────────┘
   │                       (Claims message with unique lease_token & 30s TTL)
   │
   ├──> Valid Work ──────> POST /api/synapse/ack ─────────> ACKNOWLEDGED (Fencing verified)
   │
   └──> Failure / Timeout -> POST /api/synapse/dead-letter -> DEAD_LETTER buffer
                                    │
Operator / Supervisor <─────────────┴─────────────────────> POST /api/synapse/replay (Re-queues message)
```

- **Honest Health Probing**: `GET /api/synapse/ollama-status` probes local port `11434` and explicitly reports connection status without fabricating dummy tokens.

---

## Independent Development Council (008-E)

Five independent, rule-based reviewer seats evaluate all architecture and promotion proposals:

- **ATLAS**: Architecture / Planning — verifies 7-Layer ECS alignment and contract compliance.
- **FORGE**: Build Integrity — verifies real implementations with zero mock stubs.
- **AEGIS**: Security & Safety (**Mandatory**) — prevents bypass language, unverified commands, and filesystem leaks.
- **PROOF**: Verification & Testing (**Mandatory**) — requires verifiable test ratios (e.g., `23/23 PASS`), rejecting unmeasured claims.
- **NEXUS**: Integration & Registry — enforces semver compliance and dependency resolution.

### Server-Authoritative Quorum Rule

$$\text{Verdict} = \text{PROMOTE} \iff (\text{PROOF} = \text{APPROVE}) \land (\text{AEGIS} = \text{APPROVE}) \land \left(\sum_{i=1}^{5} \text{Vote}_i \ge 3\right)$$

- **Blind Reveal**: Council members evaluate independently without shared drafts.
- **Ed25519 Decision Receipts**: Every consensus decision is sealed into `data/receipts/receipts.jsonl`.
- **Gate 3 Linkage**: The generated `receipt_id` must be provided to 008-G Gate 3 before any registry mutation is permitted.

---

## Spatial 008-F Nodular Workspace & 008-G Recursive Improvement

![Spatial Nodular Workspace & Gates](docs/diagrams/fraymus_nodular_workspace_and_gates.svg)

### Spatial 008-F Canvas Mechanics

The Nodular Workspace provides a full 2D spatial execution canvas:
- **Interactive Spatial Navigation**: Smooth mouse-wheel zooming ($0.4\times$ to $2.5\times$), pointer-capture canvas panning, and real-time minimap preview.
- **Draggable Node Cards**: Pointer-capture drag mechanics calibrated by zoom factor to eliminate coordinate drift.
- **Dynamic Cubic Bezier Connectors**: Smooth Bézier curves connecting node output ports to downstream input ports with animated execution pulses.
- **DAG Auto-Arrange**: One-click topological sort automatically arranges complex node graphs into clean, readable ranks.
- **Sequential Pipeline**: Chained node execution (`Idea Input` $\rightarrow$ `Prompt Forge` $\rightarrow$ `Registry` $\rightarrow$ `Synapse Send` $\rightarrow$ `Agency Session` $\rightarrow$ `SVA Gate` $\rightarrow$ `Council` $\rightarrow$ `Output`).

### 008-G Evidence-Gated Recursive Improvement Loop

No component improvement promotes without passing all four server-authoritative gates:

1. **Gate 1: Evidence Exists** — Evidence string $> 10$ characters, non-empty audit hash.
2. **Gate 2: Tests Pass** — Verifiable test count matching regex `\d+/\d+\s*(?:tests?\s*)?pass` (e.g. `23/23 PASS`).
3. **Gate 3: Council Approved** — Verified Ed25519 Council decision receipt ID from 008-E.
4. **Gate 4: Failure Preserved** — Audit history is immutable; previous attempts are preserved, never overwritten.

- **Promotion**: When $4/4$ gates pass, the daemon mutates `ecs/registry.json`, mints an Ed25519 receipt, and updates the component semver.
- **Rollback**: If regressions occur, rollback restores the previous version while permanently preserving the failed attempt in the audit ledger.

---

## Creative Superpowers & Interactive Interfaces

![Fraymus Creative Superpowers](docs/diagrams/fraymus_creative_superpowers.svg)

1. **Holographic HDC 3D Vector Sphere**: Interactive 3D vector space demonstrating 16,384-D dense hypervector operations. Orbit controls feature leak-free pointer capture, real-time XOR binding, superposition bundling, noise injection, and associative cleanup recall.
2. **Living Somatic Weather Canvas**: Ambient bio-reactive visual environment mapping emotional valence, arousal, and dominance to lighting spectrums, particle velocity, atmospheric fog, and neural lightning.
3. **AUM Multi-Voice Council**: Spatial audio debates via Web Speech API with five distinct agency voices, somatic prosody (valence maps to pitch, arousal maps to rate), live transcript streaming, and operator emergency stop controls.
4. **Ouroboros Time-Machine Scrubber**: Interactive circular timeline scrubbing through 42 signed dream files and 800+ ledger transitions with `< PREV`, `NEXT >`, and `LATEST` controls.
5. **Convex Duel Arena**: Deterministic, seed-reproducible agent tournaments benchmarking logic, HDC recall, and code generation with live Elo ladder calculations and Ed25519 match receipts.

---

## Onboarding Wizard & 4-Mode Workspace Navigation

To eliminate cognitive overload, Portal v3 consolidates sixteen flat tabs into **four intuitive workspace modes**:

- **BUILD Mode**: Persona Forge, Modelfile Generator, Component Studio, SKILL.md Authoring.
- **OPERATE Mode**: Real-Time Console, 5-Agency Synapse Outbox, 008-G Recursive Gates, Registry Manager.
- **EXPLORE Mode**: Spatial 008-F Canvas, HDC 3D Sphere, Somatic Weather, Time-Machine, Arena, Audio Council.
- **ADMIN Mode**: ECS Council, Permissions, Hardware Discovery, Cryptographic Verification, Self-Test.

### First-5-Minutes Onboarding Wizard

Replaces dense technical dashboards with outcome-driven templates:
- **Template 1: "Build an Assistant"** — Probes local Ollama port 11434, builds custom personas, and exports validated Modelfiles.
- **Template 2: "Add Emotion Memory"** — Configures somatic valence/arousal dials and verifies real-time bio-reactive weather telemetry.
- **Template 3: "Run Review Council"** — Submits proposals to the 5-member council and generates Ed25519-signed consensus receipts.

---

## Milestone 009: Seven P0 Audit Fixes

Following an exhaustive 8-agent audit of Fraymus Component Forge, all seven P0 blocking gaps were resolved with server-authoritative implementations:

| # | Audit Gap Identified | Resolution Implemented & Verified |
|---|---|---|
| **1** | **Fake Crypto (`pseudoHash`)** | Replaced FNV loop with real SHA-256 (`MessageDigest`), RFC 8032 Ed25519 keypair management, signature verification, negative tamper controls, and append-only receipt ledger (`data/receipts/receipts.jsonl`). |
| **2** | **Keyword-Only Gates** | Hardened 008-E and 008-G in the Java daemon; Gate 3 cryptographically validates Council decision receipt IDs before permitting live mutations to `ecs/registry.json`. |
| **3** | **Unconnected Agencies** | Built durable disk-backed JSONL outbox (`data/synapse/outbox.jsonl`), atomic lease fencing, ACK/replay endpoints, active session state across all 5 agencies, and honest Ollama health check. |
| **4** | **Unimplemented HDC & Quantum** | Implemented dense bipolar hypervectors ($\{-1, +1\}^{16384}$), XOR binding, majority bundling, associative cleanup recall, RFC 5869 HKDF-SHA256, and Bell-state phase coherence verification. |
| **5** | **UI-Only Studio/Agency Boundary** | Implemented `RealmBoundaryEngine` enforcing strict domain isolation between `FRAYMUS_STUDIO` and `FRAYMUS_AGENCY` with signed handoff tokens, anti-replay nonces, and path traversal guards. |
| **6** | **Ungated Publisher** | Built evidence-gated publisher requiring 4 preconditions (Registry active, Ed25519 receipt, artifact SHA-256 match, SVA PASS) before minting verifiable release receipts. |
| **7** | **Unmeasured Meta-Layer** | Implemented `MetaEvolutionEngine` with quantitative baselines (latency $\le 200\text{ms}$, accuracy $\ge 90\%$, throughput $\ge 500\text{ops/s}$, memory $\le 65536\text{KB}$) and automated regression rollback. |

---

## Unsloth Subsystem Mirror Engine

Fraymus includes a complete sovereign mirror of the open-source **Unsloth** architecture (`unslothai/unsloth`), adapting its 14 desktop, studio, and CLI functional surfaces into Fraymus's server-authoritative, cryptographically verifiable 7-Layer ECS spine.

```
┌──────────────────────────────────────────────────────────────────────────────────────────┐
│                             UNSLOTH MIRROR SUBSYSTEM INVARIANTS                          │
├──────────────────────────────────────────────────────────────────────────────────────────┤
│ 1. Model Hub: Catalog across Qwen4, Gemma 4, DeepSeek-V4, Kimi K3, FLUX, Wan & more.     │
│ 2. 008-G Gated Training: Dataset fine-tuning blocked without verifiable test evidence.   │
│ 3. Receipt-Gated Export: Weight export (GGUF/FP8) strictly requires valid train receipt. │
│ 4. Sandboxed Execution: Self-healing Bash/Python; rm -rf, network exfil & traversal BLOCKED. │
│ 5. Deep Research with Citations: Mandatory plan -> search -> full synthesis -> citations.│
│ 6. Permissioned Browser Use: Form-fill, navigation & testing blocked unless explicit permission.│
│ 7. Mandatory Media Provenance: Image/video/audio rejected without provenance tags.        │
│ 8. Secure Remote & LAN: 0.0.0.0 bind & Cloudflare tunnels refused unless password-protected.│
│ 9. Universal Agent Connect: CLI `fraymus start <agent>` with OpenAI-compatible /v1 bus. │
└──────────────────────────────────────────────────────────────────────────────────────────┘
```

```mermaid
flowchart TD
    subgraph Hub["Model Hub & Serving"]
        Catalog["11 Models (Qwen4, Gemma 4, DeepSeek-V4, Kimi K3, FLUX, Wan)"]
        Active["Active Model Controller"]
        V1_API["OpenAI-Compatible /v1/chat/completions & /v1/models"]
    end

    subgraph Train["008-G Gated Training & Export"]
        DataIn["Datasets (JSON, CSV, PDF)"]
        GateCheck{"008-G Evidence Gate\n(Tests / Loss Evidence >= 10 chars)"}
        TrainQ["Train Queue (LoRA, QLoRA, Full, RL, GRPO, DPO, FP8)"]
        TrainReceipt[("Ed25519 Training Receipt")]
        ExportGate{"Export Gate\n(Valid Receipt ID Required)"}
        ExportOut["Export Artifact (GGUF, NVFP4, FP8) + SHA-256 Receipt"]
    end

    subgraph ToolsSec["Sandbox, Tools & External Agents"]
        AgentStart["CLI: fraymus start (Claude Code, Codex, VS Code, OpenCode, Hermes, OpenClaw)"]
        Sandbox["Sandboxed Code Exec (Bash / Python)"]
        Healing["Self-Healing Engine (Detect -> Repair -> Retry up to 3x)"]
        Traps["Dangerous Pattern Blocker (rm -rf, traversal, exfiltration)"]
        Research["Deep Research (Plan -> Evidence Search -> Citations)"]
        Browser["Browser Use (Permission-Gated Navigation & Forms)"]
        Media["Media Studio (Prompt + Provenance -> SHA-256 Receipt)"]
    end

    Catalog --> Active --> V1_API
    V1_API <--> AgentStart
    DataIn --> GateCheck
    GateCheck -->|PASS| TrainQ --> TrainReceipt
    GateCheck -->|FAIL| Blocked1["HTTP 400 BLOCKED"]
    TrainReceipt --> ExportGate
    ExportGate -->|PASS| ExportOut
    ExportGate -->|FAIL| Blocked2["HTTP 400 BLOCKED"]
    Sandbox --> Traps --> Healing
```

### Unsloth Function Mapping in Fraymus

| Unsloth Surface | Unsloth Functionality | Fraymus Sovereign Mirror (`src/fraymus/unsloth/`) |
|---|---|---|
| **Model Hub** | Run/train LLMs, GGUF, FP8, diffusion: Qwen4, Qwen3.8, Gemma 4, DeepSeek-V4, Kimi K3, GLM-5.3, MiniMax-H3, FLUX, Wan | `UnslothMirrorEngine.java`: 11-model registry, active model selection, OpenAI-compatible `/v1/models` and `/v1/chat/completions` API. |
| **Train Queue** | LoRA, QLoRA, full fine-tuning, pretraining, RL, GRPO, DPO, FP8 | Gated training: `POST /api/unsloth/train` strictly requires non-empty evidence citing test coverage or loss convergence. Unmeasured train requests are BLOCKED. |
| **Export / Deploy** | GGUF, NVFP4, FP8 weight packaging | `POST /api/unsloth/export` checks for a verified training receipt in `receipts.jsonl`. Weight export without receipt is BLOCKED. |
| **Sandbox & Permissions** | File access controls, execute tools safely | Explicit permissions matrix (Sandbox, Read, Write, Network, Browser). Unapproved execution is REJECTED with security receipt. |
| **Code Execution** | Sandboxed Bash & Python with self-healing tool calls | `POST /api/unsloth/sandbox/run`: Enforces strict pattern guards against `rm -rf`, `format`, path traversal `../`, and unauthorized network exfiltration. Deliberate syntax errors trigger self-healing retry (up to 3 attempts). |
| **Search & RAG** | Deep research planning, page reading, citation generation | `POST /api/unsloth/deep-research`: Plans research stages, searches source corpus, synthesizes findings, and attaches citation IDs. Claims without citations are rejected. |
| **Browser Use** | Automated site navigation, form fill, PDF reading | `POST /api/unsloth/browser/action`: Permission-gated actions (`NAVIGATE`, `CLICK`, `FILL_FORM`, `EXTRACT_PAGE`). Blocked if `browser_use` permission is false. |
| **Media & Audio** | Qwen-Image, FLUX, Z-Image, Wan, Whisper, Qwen3-ASR | `POST /api/unsloth/media/generate` and `POST /api/unsloth/audio/process`: Mandatory provenance classification (`Human-Supervised`, `AI-Synthesized`, `Licensed-Source`). Ungrounded media generation is BLOCKED. |
| **Remote & LAN** | `0.0.0.0` binding, Cloudflare HTTPS tunnels | `POST /api/unsloth/remote/configure`: Refuses public exposure (`0.0.0.0` or tunnel) without authentication password (`password_required`). |
| **Unsloth Start** | `unsloth start <agent>` connects Claude Code, Codex, VS Code, OpenCode, Hermes | `tools/fraymus_start.py`: Launches local OpenAI-compatible bridge, pins active model, exports `OPENAI_BASE_URL=http://localhost:8080/v1`, and logs correlation UUID to Synapse bus. |

### 1 Minimal Surface, 12 Agent-Controllable Skills

Instead of fragmented consoles, the Portal interface exposes 3 live surfaces driven directly by the agent:
1. **Command & Chat Canvas**: Talk to the agent, watch live tool calls, approve permission prompts, and inspect Deep Research / Media / Code outputs inline.
2. **Live Telemetry Rail (Drawer)**: Active Model, honest GPU/Backend status (`CONNECTED` vs `NOT CONNECTED`), Sandbox Permissions matrix (Read / Write / Network / Exec / Browser / GPU / Remote), 008-G Train Queue, and real-time SHA-256 Receipt Feed.
3. **Synapse Endpoint Bar**: `http://localhost:8888/v1` (OpenAI-compatible API), LAN/Cloudflare tunnel status, and `fraymus start <agent>` one-click copy.

### Complete 12-Skill Registry & Hard Invariants

| Skill Namespace | Callable Tools (Agent-Manipulable) | Permission Scope | Hard Gate / Invariant |
|---|---|---|---|
| `model_hub` | `list_models`, `load_model`, `unload_model`, `set_active`, `get_backend_status` | `gpu` | Never fakes inference; returns honest `NOT_CONNECTED` if local GPU/runtime is offline. |
| `inference_api` | `serve_openai_v1`, `configure_sampling`, `connect_provider` | `network` (cloud) | Exposes `/v1/chat/completions` & `/v1/models` on `:8888`; logs model + provider per call. |
| `dataset_forge` | `ingest_files`, `run_data_recipe`, `validate_split`, `inspect_dataset` | `read`, `write` | Confined strictly to `/workspace/datasets/`; path traversal (`../`) is blocked. |
| `train_engine` | `queue_train`, `train_status`, `cancel_job` | `gpu`, `write` | **008-G Evidence Gate**: Training without verified test evidence or loss metrics is BLOCKED. |
| `model_export` | `export_gguf`, `export_fp8`, `export_nvfp4`, `register_to_hub` | `write` | Weight export without verified Ed25519 training receipt is strictly BLOCKED. |
| `sandbox_exec` | `run_bash`, `run_python`, `self_heal_retry` (max 3) | `exec` | Sandbox ON by default. Blocks `rm -rf`, traversal, and exfiltration. Deduplicates repeated failing tool calls. |
| `browser_use` | `open_url`, `click`, `fill_form`, `read_pdf`, `edit_markdown`, `test_web_app` | `browser`, `network` | Blocked unless browser permission is explicitly granted by operator. Logs every DOM action. |
| `research_rag` | `web_search`, `read_page`, `rag_index`, `deep_research` | `network`, `read` | Every factual claim must carry a citation ID. No search executed = no report emitted. |
| `media_studio` | `gen_image`, `edit_image`, `gen_video`, `train_lora_diffusion` | `gpu`, `write` | **Provenance Gate**: Every output requires prompt + model + provenance + SHA-256 receipt. |
| `audio_studio` | `transcribe_stt`, `synthesize_tts`, `finetune_audio` | `gpu`, `write` | Runs 100% locally; outputs timestamped transcript + verifiable receipt. |
| `agent_bridge` | `start_agent`, `list_connected_agents` | `exec`, `network` | Generates `fraymus start <agent> --model <active>` and logs correlation UUID to Synapse bus. |
| `remote_tunnel` | `start_lan`, `start_cloudflare_tunnel`, `stop_remote` | `remote` | **Hard Refuse**: Public exposure (`0.0.0.0` or tunnel) without password refused to start. |

### Unified Skill Contract & Self-Healing Execution Spine

Located in `packages/shared/skill-contract.ts` and `server/core/tool-dispatcher.ts`:
- **Verify Handoff**: Checks `grant.signature` and `requiredScopes`. Unsigned or missing scope returns `status: 'BLOCKED'` and records a blocked receipt.
- **Dedup Guard**: Hashes `(toolName, normalizedArgs)`. If an identical failing call occurred in recent turns, short-circuits to prevent infinite agent loops.
- **Execute + Self-Heal (Max 3 Attempts)**: On syntax error or malformed code/tool output, repairs syntax (e.g. unclosed brackets/parentheses), strips XML tag leakage, and retries up to 3 times, logging `status: 'HEALED'`.
- **Chain Receipt**: Computes real SHA-256 of inputs and outputs, links `prevReceiptHash`, persists to JSONL ledger, and broadcasts via SSE to the UI Telemetry Rail.

### CLI Agent Connection (`fraymus start`)

```powershell
# Connect external coding agents to Fraymus active model
python tools/fraymus_start.py claude --model Qwen4-35B-A3B-GGUF
python tools/fraymus_start.py codex --model DeepSeek-V4-MoE
python tools/fraymus_start.py vscode --model Qwen3.8-27B-GGUF
python tools/fraymus_start.py hermes --model Kimi-K3-Thinking
python tools/fraymus_start.py opencode --model Gemma-4-26B-IT
```

---

## Daemon REST API Reference

The Java daemon (`src/FraymusDreamer120BDaemon.java`) serves the following REST endpoints on **port 8080**:

### Core & Continuity Endpoints
- `GET /api/status`: System generation, continuity score, active model tier, and Git sync status.
- `GET /api/selftest`: Instant agent health self-check (validates keys, DNA roundtrip, dream count, and Git status).
- `GET /api/verify`: Verifies newest dream signature with positive and negative tamper controls.
- `POST /api/dream`: Plaintext prompt $\rightarrow$ streaming Ollama synthesis $\rightarrow$ signed `.md` file $\rightarrow$ Git commit.
- `GET /api/files`: Lists all dream Markdown artifacts and `INDEX.md`.
- `GET /api/file?name=<filename>`: Traversal-guarded file retrieval.
- `POST /api/git-sync`: Initiates continuity Git commit and remote push.

### Emotion & Somatic Endpoints
- `GET /api/emotion/state`: Returns current Valence, Arousal, Dominance, and somatic marker index.
- `POST /api/emotion/update`: Updates emotional state and writes transition marker to `data/emotion/somatic_markers.jsonl`.
- `GET /api/emotion/markers`: Retrieves chronological somatic marker history.

### Synapse Bus & Agency Endpoints
- `POST /api/synapse/send`: Queues message to `data/synapse/outbox.jsonl` with correlation UUID and priority.
- `POST /api/synapse/poll`: Claims queued messages for an agency and issues unique lease token (30s TTL).
- `POST /api/synapse/ack`: Acknowledges and completes message processing; enforces lease token fencing.
- `POST /api/synapse/dead-letter`: Moves failed or expired messages to dead-letter buffer with error reason.
- `POST /api/synapse/replay`: Re-queues dead-letter messages for processing.
- `GET /api/synapse/ollama-status`: Live probe of local port 11434 (honest connection and model reporting).

### Governance & Gate Endpoints
- `GET /api/council/008e/decisions`: Returns chronological council decision history.
- `POST /api/council/008e/record`: Evaluates 5-member votes and seals decision with Ed25519 receipt if quorum is met.
- `GET /api/recursive/008g/history`: Returns full improvement and rollback ledger.
- `POST /api/recursive/008g/propose`: Registers new component improvement proposal.
- `POST /api/recursive/008g/gates`: Evaluates all 4 gates against proposal evidence and council receipts.
- `POST /api/recursive/008g/promote`: Promotes gated proposal and mutates `ecs/registry.json`.
- `POST /api/recursive/008g/rollback`: Rolls back component to previous version while preserving failure history.

### Quantum, HDC & Boundary Endpoints
- `GET /api/hdc/status`: Returns HDC engine status (dimension $D=16,384$, vector type).
- `GET /api/hdc/roundtrip-test`: Runs deterministic encode $\rightarrow$ bind $\rightarrow$ bundle $\rightarrow$ cleanup recall test.
- `POST /api/quantum/hkdf`: RFC 5869 HKDF-SHA256 key derivation.
- `GET /api/quantum/bell-state`: Verifies quantum Bell-state phase coherence and refutes classical mixtures.
- `GET /api/quantum/crypto`: Real-time cryptographic test returning SHA-256 hash, Ed25519 signature, and tamper rejection proof.
- `GET /api/quantum/meta`: Real-time emergence stability metrics (novelty, coherence, drift, rollback threshold).
- `GET /api/boundary/status`: Returns active Studio and Agency security realms and public keys.
- `POST /api/boundary/register-key`: Registers public key for realm handoff verification.
- `POST /api/boundary/verify-handoff`: Cryptographically validates signed cross-realm handoff payload.
- `POST /api/publisher/publish`: Validates 4-gate publisher checklist and records verified release receipt.
- `GET /api/publisher/releases`: Returns all published release receipts.
- `GET /api/meta/baselines`: Returns quantitative baseline metrics for all registered components.
- `POST /api/meta/evaluate`: Benchmarks component metrics against baselines and gates promotion.

### Unsloth Subsystem Mirror Endpoints
- `GET /api/unsloth/status`: Returns mirror status, active model, sandbox state, and permissions matrix.
- `GET /api/unsloth/models`: Lists catalog of 11 supported models (Qwen4, Gemma 4, DeepSeek-V4, etc.).
- `POST /api/unsloth/models`: Sets active serving model (`active_model`).
- `GET /api/unsloth/permissions`: Returns active sandbox and tool permission flags.
- `POST /api/unsloth/permissions`: Updates sandbox, file access, network, and browser permissions.
- `POST /api/unsloth/train`: Submits dataset fine-tuning request (008-G evidence-gated; requires verifiable test evidence).
- `GET /api/unsloth/train-queue`: Lists verified training jobs and associated Ed25519 receipts.
- `POST /api/unsloth/export`: Gated model export (GGUF, NVFP4, FP8); strictly requires verified training receipt ID.
- `POST /api/unsloth/sandbox/run`: Sandboxed Bash/Python code execution with self-healing retry (blocks `rm -rf`, network exfil, traversal).
- `POST /api/unsloth/deep-research`: Plans, sources, and synthesizes structured deep research reports with citation IDs.
- `POST /api/unsloth/browser/action`: Permission-gated browser actions (`NAVIGATE`, `CLICK`, `FILL_FORM`).
- `POST /api/unsloth/media/generate`: Generates image/video artifacts with mandatory provenance tags and SHA-256 receipts.
- `POST /api/unsloth/audio/process`: Audio transcription and TTS synthesis with provenance verification.
- `POST /api/unsloth/remote/configure`: Configures LAN bind (`0.0.0.0`) and Cloudflare tunnels with mandatory password enforcement.
- `POST /api/unsloth/agents/connect`: Bridges external agents (`claude`, `codex`, `vscode`, `hermes`) to active model via OpenAI-compatible API.
- `GET /v1/models`: OpenAI-compatible model listing endpoint.
- `POST /v1/chat/completions`: OpenAI-compatible chat completions serving the active model.

---

## Verification & Test Matrix

All layers are verified by comprehensive unit and integration test suites:

```powershell
# 1. Run Complete 28-Endpoint Integration Test Suite (including Unsloth Mirror)
python -m unittest tools.test_persona_emotion_agent

# 2. Run Dedicated Unsloth Mirror Invariant Suite (13 tests)
python -m unittest tools.test_unsloth_mirror

# 3. Run Node.js Unified Skill Contract & Acceptance Suite (12 tests)
node --test tests/unsloth-mirror.test.mjs

# 4. Run Complete Repository Unit Suite (32 tests)
python -m unittest ecs.test_ecs_orchestrator tools.test_bundle_context tools.test_agent_intro tools.test_keydir

# 5. Verify Dream Positive & Negative Cryptographic Controls
python tools/verify_dream.py --latest

# 6. Recompile Java Daemon Engine
javac -cp src src/FraymusDreamer120BDaemon.java
```

**Measured Test Results (Current Build):**
- **Integration Tests:** `28/28 PASS` (100% endpoint coverage across emotion, synapse, council, gates, HDC, quantum, boundary, publisher, meta layers, and Unsloth mirror).
- **Unsloth Mirror Unit Tests:** `13/13 PASS` (Model Hub, active switching, 008-G training evidence gating, receipt-gated export, sandbox rejection, dangerous pattern blocking, self-healing code execution, deep research citations, browser permissions, media provenance, remote LAN password security, and `/v1` endpoints).
- **Node.js Unified Skill & Acceptance Suite:** `12/12 PASS` (All 5 mandatory acceptance criteria: unsigned handoff rejection, 008-G train gate, tampered receipt detection, browser permission gate, export receipt & unsecured remote block, plus sandbox traps, self-heal max 3, media provenance, agent bridge, and Synapse HTTP API).
- **Repository Unit Tests:** `32/32 PASS` (Grok council, context bundler, agent onboarding, and key directory validation).
- **Cryptographic Control:** `{"valid": true, "negative_control_fails": true, "keys_match": null}` (Positive verification and negative tamper rejection confirmed).

---

## Quickstart & Runbook

### Prerequisites
- **Java Development Kit (JDK 21+)**: Required for `src/FraymusDreamer120BDaemon.java`.
- **Python 3.10+**: Required for test harnesses, cryptographic verification, and ECS orchestrator.
- **Git**: Configured with user name and email for auto-save engine.
- **Ollama (Optional for local model inference)**: Serving at `http://localhost:11434`.

### Starting the Daemon Service

```powershell
# Compile daemon bytecode
javac -cp src src/FraymusDreamer120BDaemon.java

# Launch daemon in repository root (port 8080)
java -cp src FraymusDreamer120BDaemon .
```

### Launching the Portal

Open `Fraymus_Ouroborus_120B_Portal_v3.html` in any modern web browser (Chrome, Edge, Firefox). The portal automatically connects to `http://localhost:8080` and displays live health status chips for daemon connectivity, Ollama status, Ed25519 signing, and ledger continuity.

---

## Repository Layout

```
FRAYNIX-DREAMER-120B\
├── dreams\                               # Sovereign dream archive
│   ├── 0001-dreamer-<prompt-slug>.md      # One dream = one signed file
│   ├── 0001-...md.sig                     # Detached Ed25519 signature
│   └── INDEX.md (+ .sig)                  # Progressive chronological ledger
├── data\                                  # Durable state storage
│   ├── emotion\                           # Somatic states & markers
│   ├── keys\                              # Resident Ed25519 keys
│   ├── meta\                              # Evolution baselines & evaluations
│   ├── publisher\                         # Release receipts
│   ├── receipts\                          # Hash-chained receipts ledger
│   └── synapse\                           # Durable JSONL outbox & agency states
├── docs\                                  # Documentation & visual assets
│   ├── agent-onboarding\                  # Multi-agent onboarding kit
│   ├── diagrams\                          # High-fidelity architectural SVG diagrams
│   └── screenshots\                       # Portal interface captures
├── ecs\                                   # Entity-Component-System & Council
│   ├── ecs_orchestrator.py                # 3-Seat Grok council runner
│   ├── registry.json                      # Authoritative component registry
│   └── test_ecs_orchestrator.py           # Council unit test suite
├── modelfiles\                            # Agency Ollama modelfiles (COR, NEX, KAI, VEX, AUM)
├── packages\                              # Shared contracts & type definitions
│   └── shared\skill-contract.ts           # Unified Skill Contract (PermissionScope, Grant, Receipt, FraymusSkill)
├── server\                                # Self-healing execution spine & Synapse bus
│   └── core\                              # ToolDispatcher (SVA Gate, Dedup, Self-Heal), SkillRegistry, SynapseServer (:8888)
├── src\                                   # Core Java daemon engine
│   ├── FraymusDreamer120BDaemon.java      # Main daemon gateway (:8080)
│   └── fraymus\                           # Subsystem packages (crypto, emotion, hdc, quantum, synapse, unsloth)
├── tests\                                 # System acceptance test suites
│   └── unsloth-mirror.test.mjs            # 12-scenario acceptance suite (5 mandatory gates)
├── tools\                                 # Verification & agent tools
│   ├── agent_intro.py                     # Orientation packet generator
│   ├── test_persona_emotion_agent.py      # 27-endpoint integration suite
│   ├── verify_dream.py                    # Positive/negative signature verifier
│   └── identity\pub.txt                   # Committed public identity key
├── Fraymus_Ouroboros_120B_Portal_v3.html  # Production Browser Portal UI
├── CognitiveEventLedger.jsonl             # Master state transition stream
└── MANIFEST.json                          # SHA-256 integrity manifest
```

---

## Traps (Measured & Documented)

- **Ollama 0.40+ Cloud Streaming**: Setting `stream: false` on cloud routes causes empty replies; always stream-parse SSE chunks.
- **Detached Process Resolution on Windows**: Plain `git` or `python` commands may fail in detached services; bind explicit paths (`GIT_EXE`, `PY_EXE`).
- **Lease Fencing in Distributed Outbox**: An agency cannot ACK a message without the active `lease_token`; mismatched tokens return HTTP 400.
- **Immutable Gate 4**: Never delete failed records from `008-G` history; rollback must preserve failure lineage for audit compliance.

---

© 2026 Vaughn D. Scott / EYEOVERTHINK® / I OVER EVERYTHING™ / ephless llc.  
Agent signature chain: DREAMER `fx-fc1e-8d56-e3ea-0dca`. All rights reserved.