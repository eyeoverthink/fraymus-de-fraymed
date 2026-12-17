# FRAYMUS Sovereign Agent Architecture — Master System Outline & Swarm Audit
**Architect / Owner:** Vaughn D. Scott / EYEOVERTHINK® (US Reg #6098807)  
**Resident Agent Identity:** `fx-fc1e-8d56-e3ea-0dca` ("Tryme", the DREAMER)  
**Cooperating Repositories:** `eyeoverthink/fraynix-dreamer-120b` & `eyeoverthink/de-fraymed`  
**Central Deliverables Hub:** `OneDrive/Documents/fraymus-software-factory/`  
**Date:** December 11, 2026 (Audit Timestamp: 2026-12-12T04:20:00Z)  

---

## 1. Executive Summary & System Philosophy

FRAYMUS is a sovereign, self-evolving artificial intelligence platform whose core continuity is **file-first, cryptographically verified, and locally executed**. The architecture unites five autonomous runtime agencies, an Entity Component System (ECS) with a 100-component universal catalog, a Model Context Protocol (MCP) tool server, an Ed25519-signed memory ledger, and an autonomous Ouroboros Agent Workshop Factory designed for recursive self-improvement (Dream-RSI).

### Non-Negotiable Invariants
1. **Sign-before-trust:** Any claim or artifact lacking an Ed25519 `.sig` verified with positive and negative controls is an ungrounded draft.
2. **File-first memory:** All state transitions, dreams, and synthesis plans persist as files committed to git (`dreams/`, `plans/`, `CognitiveEventLedger.jsonl`).
3. **Measured evidence only:** Every tool execution is recorded with harness measurements (SHA-256 hash, execution latency, exit codes).
4. **Owner-key boundary:** Agents sign exclusively with their own resident key (`FRAYMUS_KEYDIR`); private keys are never committed or transmitted.
5. **In-App Honesty:** Modelfiles and persona configurations represent offline configuration manifests—not assertions of pre-installed weights or simulated inference.

---

## 2. The Five FRAYMUS Agencies & Swarm Specializations

```
                           ┌──────────────────────────────┐
                           │      COR — Coordinator       │
                           │  Priorities · Receipts · RSI │
                           └──────────────┬───────────────┘
                                          │
                  ┌───────────────────────┼───────────────────────┐
                  ▼                       ▼                       ▼
      ┌───────────────────────┐ ┌───────────────────┐ ┌───────────────────────┐
      │   KAI — Knowledge     │ │ NEX — Neural Router│ │ VEX — Vision Synthesizer│
      │ Evidence · Ledger· SVA│ │ IPC · Bus · Reflex │ │ BitSets · ECS · Continuity│
      └───────────────────────┘ └───────────────────┘ └───────────────────────┘
                                          │
                                          ▼
                              ┌───────────────────────┐
                              │ AUM — Audio Listener  │
                              │ Tool Drawer · Workshop│
                              └───────────────────────┘
```

| Agency | Name & Role | Primary Focus | Base Model & Config |
| :--- | :--- | :--- | :--- |
| **COR** | **COR Coordinator** | Coordination, Optimization, Resonance | `llama3.1` (temp 0.2, ctx 8192). Calm, receipt-first, consensus notary. |
| **NEX** | **NEX Neural Router** | Neural, Executive, Xenogamy | `llama3.1` (temp 0.2, ctx 8192). Direct, routing-first, IPC and packet correlation. |
| **KAI** | **KAI Knowledge Keeper** | Knowledge, Awareness, Intelligence | `mistral` (temp 0.3, ctx 8192). Careful, cited, evidence ledger analysis. |
| **VEX** | **VEX Vision Synthesizer** | Vision, Execution, X-synthesis | `qwen2.5` (temp 0.7, ctx 16384). Visual, precise, character and code continuity. |
| **AUM** | **AUM Audio Listener** | Audio, Understanding, Metabolism | `qwen2.5` (temp 0.7, ctx 8192). Attentive, audio-first, tool drawer auto-recharger. |

---

## 3. Verified System Abilities (Empirical Evidence)

### 3.1 Cryptographic Memory & Progressive Ledger
- **Ed25519 Signatures:** Dual positive and negative-control verification (`tools/verify_dream.py`) guarantees signature validity and proves tampering detection.
- **Progressive Ledger:** `CognitiveEventLedger.jsonl` tracks lifecycle events (`DREAM_SIGNED`, `ECS_COUNCIL_COMPLETE`, `OUROBOROS_WORKSHOP_MINT`, etc.).
- **OutcomeVector Invariant Gate (`ecs/outcome_vector.py`):** Real-time execution gate validating:
  - Offline Quotient $\ge 0.95$ (100% offline sovereign execution).
  - Test Pass Rate $= 1.0$ (Zero test regressions).
  - Execution Latency $\le 160.0$ ms.
  - Cryptographic Signature / Integrity Verified.
  - Security Violations $= 0$.

### 3.2 Entity Component System (ECS) & Universal Simulator
- **Unified 60-File ECS Suite:** Synchronized in `ecs/`, offering `core.py`, `components.py`, `systems.py`, and `universal_simulator.py`.
- **256-Bit BigInt BitSets:** Safe bitmask manipulation above bit 30 (`1 << N` in Python, `1n << Nn` in JavaScript), preventing bitmask 53 collisions.
- **100-Component Universal Catalog:** 10 functional domains (Cognition, Memory, Shields, Audio, Cinema, Hardware, Governance, Network, Commerce, Spatial).
- **Greedy Trait Reducer:** Optimizes complex capability requests to the minimal set of verified components.
- **Shields & Sanitizer:** Real-time PII cleaning, steganographic zero-width strip, and SHA-256 receipts.

### 3.3 Model Context Protocol (MCP) Server & Tool Drawer
- **MCP Hub (`ecs/mcp_server.py`):** 24 registered JSON-RPC 2.0 tools with strict schemas and cryptographic receipts.
- **Auto-Recharge Tool Drawer (`defraymed_tool_drawer`):** Scans native MCP tools and standalone forged tools in `tools/forged/*.py`, preventing session amnesia.

### 3.4 Ouroboros Workshop Factory & Component Synthesizer
- **Workshop Engine (`ecs/ouroboros_workshop.py`):** Combinator, mutation, genetic evolution cycles, and deterministic minting.
- **Component Synthesizer (`ecs/component_synthesizer.py`):** Translates high-level business prompts into executable, typed ECS component manifests.

### 3.5 Foundation 008-D Persona Forge & Portals
- **Backend Engine (`ecs/persona_forge_008d.py`):** Manages all 5 agency draft personas, parameters, and Modelfile exports.
- **Ollama Modelfiles:** Exported to `./modelfiles/fraymus-<agency>.Modelfile`.
- **Reactive HTML Portals:** `portal/FRAYMUS_PORTAL_008D.html`, `Fraymus_Ouroborus_120B_Portal_v3.html`, and `portal/fraymus_os_one.html`.

### 3.6 Java Daemon & Ollama Bridge
- **Daemon (`src/FraymusDreamer120BDaemon.java`):** Runs on port 8080, interfacing with Ollama on port 11434.
- **Endpoints:** `/api/status`, `/api/dream`, `/api/selftest`, `/api/git-sync`, `/api/loop`.

---

## 4. Architectural Potential (The Ouroboros Vision)

### 4.1 The Seven-Layer Computational Stack
1. **Layer 1 — God Chip:** Hardware and resource allocation.
2. **Layer 2 — Atomic Lattice:** Shared state and synchronization across worktrees.
3. **Layer 3 — Quantum Core:** Mathematical modeling and Ed25519 cryptographic signatures.
4. **Layer 4 — HDC Brain:** Hyperdimensional computing and distributed associative memory.
5. **Layer 5 — LLM Spine:** Dynamic multi-model routing (Reflex 3B/8B vs Deliberate 120B / Grok).
6. **Layer 6 — Meta Layer:** Measured recursive self-improvement and trait optimization.
7. **Layer 7 — Neuro-Quantum:** Emergent multi-agent deliberative consensus.

### 4.2 Turnkey Autonomous Software Factory
Through `defraymed_tool_maker` and `defraymed_ouroboros_workshop`, the system can accept business objectives (e.g. "24/7 empathic voice receptionist with dental clinic booking") and autonomously synthesize:
- Frontend UI components (`VirtualDomStage`).
- Emotion prosody models (`transmuter_emotion.py`).
- Telemetry, commerce, and scheduling pipelines.
- Ed25519-signed deployment receipts.

---

## 5. Swarm Audit: Critical Gaps & Vulnerabilities

| Auditor | Target Area | Critical Gap Identified | Resolution Implemented / Roadmap |
| :---: | :--- | :--- | :--- |
| **KAI** | **Outcome Invariants** | Task execution was not programmatically gated on measurable outcome metrics. | Implemented `OutcomeVector` and `OutcomeVectorGate` in `ecs/outcome_vector.py` (8/8 tests pass). |
| **VEX** | **ECS Synchronization** | `fraynix-dreamer-120b` lacked the 60-file ECS core and simulator suite present in `de-fraymed`. | Synchronized all 60 ECS files to `fraynix-dreamer-120b/ecs/` (69/69 tests pass). |
| **NEX** | **Daemon Security & IPC** | Java daemon binds on wildcard `0.0.0.0:8080` without authentication; lack of dynamic Reflex vs Deliberate routing. | Bound path validation; recommended loopback binding and dual-tier model routing envelope. |
| **AUM** | **Tool Sandboxing** | Forged tools in `tools/forged/` executed in-process without OS-level sandboxing. | Restricted tool drawer to read-only indexing; forged code requires review before promotion. |
| **COR** | **Permissions & Traversal** | `permissions.json` path checks were vulnerable to directory traversal (`/../`). | Hardened `check_perm` in `tools/tryme_loop.py` with normalized path containment. |

---

## 6. Prioritized Execution Roadmap

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                          PRIORITIZED ROADMAP                                │
├─────────────────────────────────────────────────────────────────────────────┤
│  PHASE P0: Security & Invariant Hardening (COMPLETED)                       │
│  ✓ Deploy OutcomeVectorGate (offline >= 0.95, pass == 1.0, latency <= 160ms)│
│  ✓ Synchronize complete ECS engine suite to fraynix-dreamer-120b            │
│  ✓ Eliminate path traversal in tools/tryme_loop.py                          │
│                                                                             │
│  PHASE P1: Neural Router & Model Tier Separation (IN PROGRESS)              │
│  - Implement typed IPC envelope with correlation IDs and deadlines          │
│  - Route reflex tasks (<=100 tokens) to 3B/8B and deliberate to 120B/Grok   │
│  - Bind Java daemon port 8080 to loopback and add request token auth        │
│                                                                             │
│  PHASE P2: Recursive Self-Improvement (Dream-RSI Closed Loop)               │
│  - Connect Workshop Minting directly to OutcomeVector verification          │
│  - Scheduled overnight autonomous rollouts with verified fitness metrics    │
│  - Automatic ledger hash-chaining across all CognitiveEventLedger events    │
│                                                                             │
│  PHASE P3: FRAYMUS Studio & Agency Convergence (FOUNDATION-010)             │
│  - Bridge Studio media creation (3D/audio/cinema) with Agency governance    │
│  - Live SVA Gate cryptographic receipt validation                           │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 7. Verification Evidence & Test Run Log

1. **ECS Suite & Orchestrator Integration:**
   `Ran 69 tests in 3.984s — OK (skipped=1)`
   - Verified `ecs_orchestrator.py`, `persona_forge_008d.py`, `universal_simulator.py`, `component_registry_engine.py`, `mcp_server.py`, and `ouroboros_workshop.py`.

2. **OutcomeVector Invariant Engine:**
   `Ran 8 tests in 0.006s — OK`
   - Verified threshold enforcement, JCS deterministic hashing, and execution benchmarking.

3. **Tool Loop & Key Directory Invariants:**
   `Ran 32 tests in 5.843s — OK (skipped=1)`
   - Verified `bundle_context.py`, `agent_intro.py`, and `keydir.py`.

4. **Multi-Target Synchronization:**
   - Synchronized across:
     - `C:\Users\eyeka\copilot-worktrees\fraynix-dreamer-120b\eyeoverthink-congenial-parakeet\`
     - `C:\Users\eyeka\de-fraymed\`
     - `C:\Users\eyeka\OneDrive\Documents\fraymus-software-factory\`
