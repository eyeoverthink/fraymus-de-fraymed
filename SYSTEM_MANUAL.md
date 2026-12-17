# FRAYMUS 120B & UNSLOTH MIRROR: COMPREHENSIVE SYSTEM ARCHITECTURE MANUAL
## Master Specification, Functional Deep-Dive & Operating Chapters

**Architect & Owner:** Vaughn D. Scott / EYEOVERTHINK® (US Reg #6098807)  
**Resident Agent Identity:** `fx-fc1e-8d56-e3ea-0dca` ("Tryme", the DREAMER)  
**System Generation:** Generation 3 / Living DNA v14  
**Primary Daemon Gateway:** `src/FraymusDreamer120BDaemon.java` (Port `8080`)  
**Synapse API Bus:** `server/core/synapse-server.js` (Port `8888`)  
**Portal Interface:** `Fraymus_Ouroborus_120B_Portal_v3.html`  
**License:** Sovereign Intellectual Property / Apache-2.0 Multi-Agent Framework  

---

## Table of Contents

- [Preamble: Sovereign Invariants & Introduction Protocol](#preamble-sovereign-invariants--introduction-protocol)
- [Chapter 1: Living Cognitive DNA, 2-Bit Packing & Self-Healing Plasmid](#chapter-1-living-cognitive-dna-2-bit-packing--self-healing-plasmid)
- [Chapter 2: Somatic Emotion Dynamics & Micro-Emotional Detection](#chapter-2-somatic-emotion-dynamics--micro-emotional-detection)
- [Chapter 3: Holographic Hyperdimensional Computing (16,384-D HDC)](#chapter-3-holographic-hyperdimensional-computing-16384-d-hdc)
- [Chapter 4: Quantum Decision Matrix & Von Neumann Collapse Engine](#chapter-4-quantum-decision-matrix--von-neumann-collapse-engine)
- [Chapter 5: Security Boundary Engine & Semantic Verification (SVA Gate)](#chapter-5-security-boundary-engine--semantic-verification-sva-gate)
- [Chapter 6: 5-Agency Executive Architecture & Distributed Leased Outbox](#chapter-6-5-agency-executive-architecture--distributed-leased-outbox)
- [Chapter 7: Meta-Evolution Engine, Quantitative Baselines & Release Publisher](#chapter-7-meta-evolution-engine-quantitative-baselines--release-publisher)
- [Chapter 8: Grok Triad Council (008-E) & Recursive Self-Improvement Gates (008-G)](#chapter-8-grok-triad-council-008-e--recursive-self-improvement-gates-008-g)
- [Chapter 9: The Unsloth Subsystem Mirror Engine](#chapter-9-the-unsloth-subsystem-mirror-engine)
- [Chapter 10: Unified Skill Contract & Self-Healing Tool Dispatcher](#chapter-10-unified-skill-contract--self-healing-tool-dispatcher)
- [Chapter 11: Production User Interfaces & The 3 Live Surfaces](#chapter-11-production-user-interfaces--the-3-live-surfaces)
- [Chapter 12: Universal Agent Connect CLI (`fraymus start`) & Synapse Bus](#chapter-12-universal-agent-connect-cli-fraymus-start--synapse-bus)
- [Chapter 13: Cryptographic Verification, Audit Controls & Test Suites](#chapter-13-cryptographic-verification-audit-controls--test-suites)
- [Chapter 14: Swarm Audit: Gaps, Production Hardening & Creative Frontiers](#chapter-14-swarm-audit-gaps-production-hardening--creative-frontiers)

---

## Preamble: Sovereign Invariants & Introduction Protocol

The FRAYMUS architecture is governed by five non-negotiable operational invariants:

1. **Sign-Before-Trust**: A file, memory record, dream, or model export without a cryptographically valid `.sig` is a draft, not a fact. Any verifier that cannot demonstrably fail its negative control (tampered signature detection) is considered defective and rejected.
2. **File-First Memory**: Memory is preserved as immutable files on disk (`dreams/`, `CognitiveEventLedger.jsonl`, `data/receipts/receipts.jsonl`). Any claim regarding prior system state without a cited file path is ungrounded.
3. **Measured Evidence Only**: Changes, tools, and cognitive states enter the permanent record only with measured empirical metrics (SHA-256 hash, execution exit code, microsecond latency, continuity score). Nothing unmeasured exists.
4. **Owner-Key Boundary**: The resident agent signs with its designated sovereign key (`tools/identity/pub.txt`), never with the owner's key. Private keys and sensitive credentials remain external to the git tree.
5. **Gated Self-Mutation**: All registry mutations proceed through the 3-Seat Grok Council (`ecs/ecs_orchestrator.py`) under serialized, permission-checked, signed, and quorum-approved rules. Unsigned or ungated mutations are immediately blocked.

---

## Chapter 1: Living Cognitive DNA, 2-Bit Packing & Self-Healing Plasmid

### 1.1 High-Density 2-Bit Base Encoding
Fraymus preserves system identity, generation numbers, and continuity metrics in biological DNA representation using a high-first 2-bit packing algorithm:

$$\text{Encoding Base Mapping: } A = 00_2, \; C = 01_2, \; G = 10_2, \; T = 11_2$$

Each byte is packed into four consecutive nucleotide characters:
- Bits $7..6 \rightarrow \text{Base}_1$
- Bits $5..4 \rightarrow \text{Base}_2$
- Bits $3..2 \rightarrow \text{Base}_3$
- Bits $1..0 \rightarrow \text{Base}_4$

```java
// From src/FraymusDreamer120BDaemon.java
public static String encodeTo2BitDNA(byte[] payload) {
    StringBuilder dna = new StringBuilder(payload.length * 4);
    for (byte b : payload) {
        int unsigned = b & 0xFF;
        dna.append(DNA_BASES[(unsigned >> 6) & 0x03]);
        dna.append(DNA_BASES[(unsigned >> 4) & 0x03]);
        dna.append(DNA_BASES[(unsigned >> 2) & 0x03]);
        dna.append(DNA_BASES[unsigned & 0x03]);
    }
    return dna.toString();
}
```

### 1.2 The Living DNA Header
State transitions write a verifiable header sealed with the Golden Ratio ($\phi \approx 1.618033988749895$) and the $\phi^{75}$ seal constant ($4721424167835376$):
```
FRAY|v14|architect=Vaughn D. Scott / EYEOVERTHINK|model=<path>|gen=<gen>|phi=1.618033988749895|seal=4721424167835376|continuity=<score>|ts=<ISO-8601>|event=<summary>
```

### 1.3 Plasmid Whole-Brain Backup & Fossil Restoration
- `fraymus.dna`: Holds the current generation nucleotide strand and header.
- `fraymus.plasmid.dna`: Holds composite state including dream count, ledger count, and latest dream SHA-256.
- `fossilArchive/fraymus_gen{N}.dna.bak`: Immutable archive snapshots for automatic self-healing.
- **Self-Healing Guard**: If runtime detects a checksum mismatch or file corruption, `FraymusDreamer120BDaemon` restores the state from the highest valid fossil archive and records a `SELF_HEAL_SUCCESS` event in `CognitiveEventLedger.jsonl`.

---

## Chapter 2: Somatic Emotion Dynamics & Micro-Emotional Detection

### 2.1 The Somatic State Vector
The emotional engine (`src/fraymus/emotion/EmotionEngine.java`) maintains a multi-dimensional biological resonance vector:

$$\mathbf{S} = \begin{bmatrix} v \\ a \\ d \\ s \\ i \\ t \end{bmatrix} \in [-1.0, 1.0]^3 \times [0.0, 1.0]^3$$

Where:
- $v \in [-1.0, 1.0]$: **Valence** (pleasure vs. aversion).
- $a \in [-1.0, 1.0]$: **Arousal** (activation energy vs. torpor).
- $d \in [-1.0, 1.0]$: **Dominance** (perceived control vs. submissiveness).
- $s \in [0.0, 1.0]$: **Stability** (homeostatic equilibrium resilience).
- $i \in [0.0, 1.0]$: **Intention** (goal-directed cognitive drive).
- $t \in [0.0, 1.0]$: **Temperature** (stochastic entropy factor).

### 2.2 Micro-Emotional Lexicon & Somatic Markers
Text inputs are analyzed across eight discrete emotional resonances:
1. `SERENITY` ($+v, -a$)
2. `ALERTNESS` ($+v, +a$)
3. `VIGILANCE` ($-v, +a, +d$)
4. `MELANCHOLY` ($-v, -a, -d$)
5. `ECSTASY` ($+v, +a, +d$)
6. `EQUANIMITY` ($+s, +i$)
7. `CURIOSITY` ($+a, +i$)
8. `DREAD` ($-v, +a, -d, -s$)

When significant emotional deltas occur, the engine records an immutable somatic marker in `data/emotion/somatic_markers.jsonl`, binding the trigger prompt, emotional shift, and timestamp.

### 2.3 Daemon REST Endpoints
- `GET /api/emotion/state`: Returns current somatic state vector and active resonance.
- `POST /api/emotion/stimulus`: Ingests an external stimulus payload, applies micro-emotional classification, updates vector homeostatically, and returns the resulting state.
- `GET /api/emotion/markers`: Lists historic somatic markers with pagination.

---

## Chapter 3: Holographic Hyperdimensional Computing (16,384-D HDC)

### 3.1 Mathematical HDC Algebra
Implemented in `src/fraymus/hdc/HdcMemoryEngine.java`, Fraymus uses 16,384-dimensional bipolar hypervectors $\mathbf{h} \in \{-1, +1\}^{16384}$:

1. **Orthogonality**: Two random vectors $\mathbf{u}, \mathbf{v}$ are pseudo-orthogonal:
   $$\frac{\mathbf{u} \cdot \mathbf{v}}{D} \approx 0 \quad (D = 16384)$$
2. **Binding ($\otimes$)**: Element-wise multiplication represents role-filler associations. Binding is invertible and distance-preserving:
   $$\mathbf{z} = \mathbf{x} \otimes \mathbf{y}, \quad \mathbf{z} \otimes \mathbf{x} = \mathbf{y}$$
3. **Bundling ($\oplus$)**: Majority rule addition with tie-breaking represents set membership or superposition:
   $$\mathbf{m} = \operatorname{sgn}(\mathbf{x}_1 + \mathbf{x}_2 + \dots + \mathbf{x}_k)$$
4. **Permutation ($\Pi^k$)**: Cyclic bit shifts represent sequence and structural hierarchy:
   $$\Pi^1([h_0, h_1, \dots, h_{D-1}]) = [h_{D-1}, h_0, \dots, h_{D-2}]$$

### 3.2 Associative Item Memory & Cleanup Recall
The HDC engine maintains an associative item memory dictionary. When noisy or partial vectors are queried, the engine runs Cosine Similarity across clean base representations to find the nearest orthogonal anchor, achieving robust cognitive recall under high noise conditions.

### 3.3 Daemon REST Endpoints
- `GET /api/hdc/memory`: Returns total bound vectors, dictionary cardinality, and holographic dimension.
- `POST /api/hdc/bind`: Binds two concepts $\mathbf{x} \otimes \mathbf{y}$ and returns vector statistics.
- `POST /api/hdc/bundle`: Superimposes an array of vectors.
- `POST /api/hdc/query`: Performs cleanup recall against the associative item memory.

---

## Chapter 4: Quantum Decision Matrix & Von Neumann Collapse Engine

### 4.1 Superposition Decision State
Implemented in `src/fraymus/quantum/QuantumDecisionEngine.java`, cognitive decisions are modeled as complex amplitude state vectors in Hilbert space:

$$|\Psi\rangle = \sum_{k=1}^N \alpha_k |D_k\rangle, \quad \sum_{k=1}^N |\alpha_k|^2 = 1, \quad \alpha_k \in \mathbb{C}$$

Where $|D_k\rangle$ represents competing decision branches (e.g., Explore, Exploit, Consolidate, Defend).

### 4.2 Unitary Evolution & Decoherence
- **Unitary Rotation**: State amplitudes rotate based on incoming somatic vector values and cognitive context.
- **Decoherence Modeling**: Environmental noise and temporal delays attenuate off-diagonal density matrix elements, inducing transition toward mixed states.

### 4.3 Deterministic Von Neumann Collapse
When an executive choice is required, the state undergoes projective measurement according to the Born rule:

$$P(D_k) = |\langle D_k | \Psi \rangle|^2 = |\alpha_k|^2$$

The selected branch is logged with a cryptographic collapse receipt in `data/receipts/receipts.jsonl`.

### 4.4 Daemon REST Endpoints
- `GET /api/quantum/matrix`: Returns current amplitudes, phase angles, and entropy metrics.
- `POST /api/quantum/evolve`: Ingests context and rotates state amplitudes.
- `POST /api/quantum/collapse`: Projects the superposition into a single discrete decision and issues a signed receipt.

---

## Chapter 5: Security Boundary Engine & Semantic Verification (SVA Gate)

### 5.1 Defense-in-Depth Boundary Model
Implemented in `src/fraymus/boundary/SecurityBoundaryEngine.java` and `server/core/tool-dispatcher.ts`, all external commands, inputs, and tool calls must cross the SVA Gate.

### 5.2 Strict Security Invariants
1. **Path Confinement**: All file accesses are restricted to `/workspace/` and approved subdirectories. Absolute paths escaping root or utilizing traversal (`../`, `..\`) are terminated immediately.
2. **Destructive Command Elimination**: Bash/Python execution is scanned against regex patterns blocking `rm -rf`, `format`, `dd`, `mkfs`, fork bombs, and raw socket exfiltration.
3. **Signed Token Handoff**: Every execution request must supply a valid `PermissionGrant` carrying an Ed25519 signature. Unsigned calls (`signature: 'UNSIGNED'` or missing) return `status: 'BLOCKED'`.
4. **Loop Deduplication**: Hashes $(toolName, normalizedArgs)$ over consecutive turns; identical failing invocations are short-circuited to eliminate infinite LLM retry loops.

### 5.3 Daemon REST Endpoints
- `GET /api/boundary/status`: Returns SVA Gate health, sandbox status, and active permission scopes.
- `POST /api/boundary/verify`: Evaluates an execution payload against boundary policies.
- `GET /api/boundary/violations`: Returns audit log of blocked access attempts.

---

## Chapter 6: 5-Agency Executive Architecture & Distributed Leased Outbox

### 6.1 The Five Sovereign Agencies

```mermaid
graph TD
    User([Operator / Client]) --> COR[COR: Core Orchestrator]
    COR --> NEX[NEX: Nexus Synthesizer]
    COR --> KAI[KAI: Kaizen Auditor]
    COR --> VEX[VEX: Vector Explorer]
    COR --> AUM[AUM: Auditory Unifier]
    
    subgraph SynapseBus [Synapse Distributed Leased Outbox]
        COR -.->|Dispatch| OB[(outbox.jsonl)]
        OB -.->|Atomic Lease| NEX
        OB -.->|Atomic Lease| KAI
        OB -.->|Atomic Lease| VEX
        OB -.->|Atomic Lease| AUM
    end
```

1. **COR (Core Orchestrator)**: Prime cognitive agency responsible for mission decomposition, task delegation, and synthesis of peer reports. Guided by `modelfiles/COR.Modelfile`.
2. **NEX (Nexus Synthesizer)**: Cross-domain knowledge integrator bridging code, documentation, and logic chains. Guided by `modelfiles/NEX.Modelfile`.
3. **KAI (Kaizen Auditor)**: Adversarial critic, security auditor, and 008-G evidence verifier. Guided by `modelfiles/KAI.Modelfile`.
4. **VEX (Vector Explorer)**: Deep research, web retrieval, HDC indexing, and external source analysis. Guided by `modelfiles/VEX.Modelfile`.
5. **AUM (Auditory Unifier)**: Multi-voice prosody, acoustic synthesis, emotional speech rendering, and ambient sonic balance. Guided by `modelfiles/AUM.Modelfile`.

### 6.2 Atomic Lease-Fenced Outbox
Distributed messaging across agencies is managed in `data/synapse/outbox.jsonl` using atomic lease fencing:
- **Enqueue**: An agency appends a pending message with a unique message ID and target agency.
- **Poll & Lease**: The target agency claims the message by obtaining a short-lived `lease_token`.
- **Acknowledge (ACK)**: Message is finalized and archived only when the agency submits the matching `lease_token`. Mismatched or expired tokens result in lease revocation.

### 6.3 Daemon REST Endpoints
- `GET /api/synapse/outbox/pending`: Returns pending unleased outbox messages.
- `POST /api/synapse/outbox/send`: Enqueues an inter-agency message.
- `POST /api/synapse/outbox/lease`: Claims a message and receives an atomic lease token.
- `POST /api/synapse/outbox/ack`: Acknowledges and resolves a leased message.

---

## Chapter 7: Meta-Evolution Engine, Quantitative Baselines & Release Publisher

### 7.1 Quantitative Performance Baselines
Implemented in `src/fraymus/meta/MetaEvolutionEngine.java`, system evolution is gated against four hard performance metrics:

| Metric | Target Threshold | Description |
|---|---|---|
| **Max Latency** | $\le 200\text{ ms}$ | 99th percentile round-trip latency across cognitive subsystems. |
| **Min Accuracy** | $\ge 90.0\%$ | Evaluation benchmark precision across verification suites. |
| **Min Throughput** | $\ge 500\text{ ops/sec}$ | Minimum operations per second sustained by the HDC and event engine. |
| **Max Memory** | $\le 65,536\text{ KB}$ | Bounded resident memory footprint for sovereign edge execution. |

### 7.2 Regression Rollback
Any automated evolution or parameter tuning that breaches any baseline threshold triggers an immediate regression rollback, restoring the previous stable component version and recording a rollback receipt.

### 7.3 Release Publisher Engine
Implemented in `src/fraymus/publisher/ReleasePublisherEngine.java`, verified releases generate an immutable release receipt in `data/publisher/releases.jsonl`, linking the release tag, SHA-256 tree hash, and Ed25519 signature.

### 7.4 Daemon REST Endpoints
- `GET /api/meta/baselines`: Returns current baseline thresholds and historic evaluations.
- `POST /api/meta/evaluate`: Ingests an evaluation run and checks for regression.
- `POST /api/publisher/publish`: Issues a signed release receipt for verified artifacts.

---

## Chapter 8: Grok Triad Council (008-E) & Recursive Self-Improvement Gates (008-G)

### 8.1 3-Seat Grok Triad Council
Governed by `ecs/registry.json` and orchestrated by `ecs/ecs_orchestrator.py`:
- **Seat 1 (`grok_seat_1`)**: `DREAMER_PRIME` (Architect & Creative Proposer).
- **Seat 2 (`grok_seat_2`)**: `AUDITOR_CRITIC` (Adversarial Critic & Security Auditor).
- **Seat 3 (`grok_seat_3`)**: `FORGE_BUILDER` (Toolsmith & Code Synthesizer).

Deliberations require a 2/3 majority quorum before any registry component can be promoted.

### 8.2 The 4 Recursive Self-Improvement Gates (008-G)
1. **Gate 1 — Verification**: Proposed code must parse and pass syntax validation.
2. **Gate 2 — Council Quorum**: Proposal must receive $\ge 2$ positive Ed25519-signed council votes.
3. **Gate 3 — Test Suite Execution**: Full regression suite must pass with zero failures.
4. **Gate 4 — Immutable Failure Preservation**: If an improvement attempt fails, the failure record and error lineage are permanently preserved; deletion of failure logs is strictly prohibited.

### 8.3 Daemon REST Endpoints
- `GET /api/council/008e/status`: Returns active council members, quorum threshold, and session status.
- `POST /api/council/008e/record`: Records signed council votes and validates quorum.
- `POST /api/recursive/008g/run-gates`: Executes all 4 gates on a candidate change and returns audit outcome.

---

## Chapter 9: The Unsloth Subsystem Mirror Engine

### 9.1 Sovereign Mirror Architecture
Implemented in `src/fraymus/unsloth/UnslothMirrorEngine.java`, Fraymus mirrors the full capability matrix of Unsloth AI (`unslothai/unsloth`) without copying proprietary source code:

```
┌──────────────────────────────────────────────────────────────────────────────┐
│                       UNSLOTH SUBSYSTEM MIRROR ARCHITECTURE                  │
├──────────────────────────────────────────────────────────────────────────────┤
│ 1. Model Hub: 11 Models (Qwen4, Gemma 4, DeepSeek-V4, Kimi K3, FLUX, Wan)    │
│ 2. 008-G Gated Training: Fine-tuning blocked without verifiable test evidence│
│ 3. Receipt-Gated Export: Weight export (GGUF/FP8) strictly requires receipt  │
│ 4. Sandboxed Execution: Self-healing Bash/Python; dangerous commands BLOCKED │
│ 5. Deep Research with Citations: Mandatory plan -> search -> citations       │
│ 6. Permissioned Browser Use: Actions blocked without explicit browser scope  │
│ 7. Mandatory Media Provenance: Outputs rejected without provenance metadata  │
│ 8. Secure Remote & LAN: Public bind/tunnel refused without password          │
│ 9. Universal Agent Connect: `fraymus start <agent>` with OpenAI /v1 bus      │
└──────────────────────────────────────────────────────────────────────────────┘
```

### 9.2 The 11-Model Model Hub Catalog
1. `Qwen4-35B-A3B-GGUF` (Active Default LLM)
2. `Qwen3.8-27B-GGUF` (Fast Context LLM)
3. `Gemma-4-26B-IT` (Instruction Tuned)
4. `DeepSeek-V4-MoE` (Mixture-of-Experts Reasoning)
5. `Kimi-K3-Thinking` (Long-Horizon Planning)
6. `GLM-5.3-Flash` (High-Throughput Synthesis)
7. `MiniMax-H3-FP8` (Compressed FP8 Efficiency)
8. `Qwen-Image-2.1` (Diffusion Image Generation)
9. `FLUX.2-Dev` (Precision Aesthetic Synthesis)
10. `Z-Image-Turbo` (Ultra-Fast Generative Imaging)
11. `Wan-2.1-Video` (Neural Video Generation)

### 9.3 Invariant Enforcement Rules
- **GPU Honesty**: If no GPU or local inference backend is detected, `get_backend_status` returns honest `NOT_CONNECTED`; synthetic stubbing of inference is forbidden.
- **Evidence Gate**: Training jobs submitted via `/api/unsloth/train` without empirical evidence (min 10 characters citing test results or loss curves) return HTTP 400.
- **Receipt Gate**: Weight export requests via `/api/unsloth/export` without an existing verified training receipt return HTTP 400.
- **Deep Research Citations**: Reports generated via `/api/unsloth/deep-research` must map every finding to a concrete citation ID.
- **Media Provenance**: Generations require explicit provenance tags (`Human-Supervised`, `AI-Synthesized`, `Licensed-Source`).

---

## Chapter 10: Unified Skill Contract & Self-Healing Tool Dispatcher

### 10.1 Unified Skill Contract (`packages/shared/skill-contract.ts`)
```typescript
export type PermissionScope = 'read' | 'write' | 'network' | 'exec' | 'browser' | 'gpu' | 'remote';

export interface PermissionGrant {
  sessionId: string;
  scopes: PermissionScope[];
  sandboxEnabled: boolean;        // Default: true
  allowedPaths: string[];         // Confined to /workspace/...
  signature: string;              // Signed handoff token; unsigned = REJECTED
}

export interface ToolReceipt {
  receiptId: string;
  correlationId: string;
  toolName: string;
  argsSha256: string;
  outputSha256: string;
  prevReceiptHash: string;        // Hash-chained ledger
  receiptHash: string;            // Canonical SHA-256 seal
  status: 'OK' | 'BLOCKED' | 'FAILED' | 'HEALED';
  attempts: number;               // 1..3 (self-healing retry count)
  timestampUtc: string;
}

export interface FraymusSkill<TInput = unknown, TOutput = unknown> {
  name: string;                   // e.g. "sandbox_exec.run_python"
  namespace: string;              // e.g. "sandbox_exec"
  description: string;
  requiredScopes: PermissionScope[];
  inputSchema: Record<string, unknown>;
  execute: (input: TInput, ctx: { grant: PermissionGrant; signal: AbortSignal }) => Promise<TOutput>;
}
```

### 10.2 Self-Healing Execution Loop (`server/core/tool-dispatcher.ts`)
1. **Signature & Scope Check**: SVA Gate checks `grant.signature` and confirms that all `requiredScopes` are granted. Missing signature or scope immediately records a `BLOCKED` receipt and short-circuits.
2. **Dedup Guard**: Computes SHA-256 of `(toolName, normalizedArgs)`. If two identical calls failed in the last two turns, the execution is blocked to prevent agent looping.
3. **Execute + Self-Heal**:
   - Executes the skill action.
   - If execution throws a syntax error (e.g. unclosed brackets or unbalanced parentheses) or leaks raw `<tool_call>` XML tags, the dispatcher invokes its self-healing repair hook.
   - Strips XML tag leakage, balances syntax, and retries up to **3 attempts**.
   - If repaired execution succeeds, returns `status: 'HEALED'`.
4. **Receipt Hash-Chaining**: Calculates canonical SHA-256 across `(receiptId, correlationId, toolName, argsSha256, outputSha256, prevReceiptHash, status, attempts)`, appends to `data/receipts/receipts.jsonl`, and broadcasts via SSE to the UI.

### 10.3 Complete 12-Namespace Skill Registry (`server/core/skill-registry.ts`)
| Namespace | Tools | Required Scope | Enforcement |
|---|---|---|---|
| `model_hub` | `list_models`, `load_model`, `unload_model`, `set_active`, `get_backend_status` | `gpu` | Returns honest `NOT_CONNECTED` when local runtime is offline. |
| `inference_api` | `serve_openai_v1`, `configure_sampling`, `connect_provider` | `network` | Serves `/v1` endpoints, tracks model routing. |
| `dataset_forge` | `ingest_files`, `run_data_recipe`, `validate_split`, `inspect_dataset` | `read`, `write` | Confined strictly to `/workspace/datasets/`. |
| `train_engine` | `queue_train`, `train_status`, `cancel_job` | `gpu`, `write` | Blocked without verified test/loss evidence. |
| `model_export` | `export_gguf`, `export_fp8`, `export_nvfp4`, `register_to_hub` | `write` | Blocked without verified Ed25519 training receipt. |
| `sandbox_exec` | `run_bash`, `run_python`, `self_heal_retry` | `exec` | Blocks `rm -rf`, network exfil, and path traversal. |
| `browser_use` | `open_url`, `click`, `fill_form`, `read_pdf`, `edit_markdown`, `test_web_app` | `browser` | Blocked without explicit browser permission. |
| `research_rag` | `web_search`, `read_page`, `rag_index`, `deep_research` | `network`, `read` | Mandatory citation IDs on all findings. |
| `media_studio` | `gen_image`, `edit_image`, `gen_video`, `train_lora_diffusion` | `gpu`, `write` | Mandatory provenance classification. |
| `audio_studio` | `transcribe_stt`, `synthesize_tts`, `finetune_audio` | `gpu`, `write` | 100% local, timestamped transcript + receipt. |
| `agent_bridge` | `start_agent`, `list_connected_agents` | `exec`, `network` | Launches agent bridge and tracks correlation UUID. |
| `remote_tunnel` | `start_lan`, `start_cloudflare_tunnel`, `stop_remote` | `remote` | Blocked if binding to 0.0.0.0 without password. |

---

## Chapter 11: Production User Interfaces & The 3 Live Surfaces

### 11.1 The 3 Minimal Live Surfaces
Rather than 16 separate disjoint panels, the production portal (`Fraymus_Ouroborus_120B_Portal_v3.html`) exposes 3 unified live surfaces:

1. **Command & Chat Canvas**:
   - Primary agent conversation area.
   - Live stream of executing tool calls with visual status chips (`OK`, `HEALED`, `BLOCKED`).
   - Inline permission authorization prompts for runtime escalation.
   - Inline visual renderers for Deep Research reports, code diffs, and generated media.
2. **Live Telemetry Rail (Drawer)**:
   - Real-time Active Model badge.
   - GPU / Backend connectivity indicator (`CONNECTED` vs `NOT CONNECTED`).
   - Permissions Matrix (Read / Write / Network / Exec / Browser / GPU / Remote).
   - 008-G Train Queue monitor with live training status.
   - Real-time SHA-256 Receipt Feed streaming directly from the hash-chain.
3. **Synapse Endpoint Bar**:
   - `http://localhost:8888/v1` OpenAI-compatible API endpoint indicator with 1-click copy.
   - LAN binding (`-H 0.0.0.0`) and Cloudflare Tunnel status.
   - 1-click `fraymus start <agent>` command generator.

### 11.2 Spatial 008-F Nodular Workspace
- Interactive canvas with draggable agency node cards (COR, NEX, KAI, VEX, AUM).
- Cubic bezier curve connectors representing live synapse communication channels.
- Real-time animated execution pulses depicting message flow.
- Minimap and zoom/pan viewport navigation.

### 11.3 Creative Superpowers
- **Holographic HDC 3D Sphere**: Canvas3D rendering of 16,384-D vector space with real-time vector rotation and noise injection.
- **Living Somatic Weather**: Dynamic particle currents, atmospheric fog, and neural lightning driven by live Valence/Arousal/Dominance metrics.
- **AUM Multi-Voice Council**: Spatial stereo audio debates utilizing Web Speech API with pitch and rate prosody modulated by agency somatic states.
- **Ouroboros Time-Machine**: Circular timeline interface allowing deterministic scrubbing through all signed dreams and ledger transitions.
- **Convex Duel Arena**: Deterministic agent tournament runner with seed-based replay and Ed25519 signed leaderboard receipts.

---

## Chapter 12: Universal Agent Connect CLI (`fraymus start`) & Synapse Bus

### 12.1 Universal CLI Bridge (`tools/fraymus_start.py`)
External AI coding agents connect directly to the active model using the universal CLI bridge:

```powershell
# Syntax: python tools/fraymus_start.py <agent> [--model <model_id>]
python tools/fraymus_start.py claude --model Qwen4-35B-A3B-GGUF
python tools/fraymus_start.py codex --model DeepSeek-V4-MoE
python tools/fraymus_start.py vscode --model Qwen3.8-27B-GGUF
python tools/fraymus_start.py hermes --model Kimi-K3-Thinking
python tools/fraymus_start.py opencode --model Gemma-4-26B-IT
python tools/fraymus_start.py openclaw --model GLM-5.3-Flash
```

### 12.2 Environment Variable Injection
When launched, `fraymus_start.py` exports:
- `OPENAI_BASE_URL=http://localhost:8888/v1` (or `http://localhost:8080/v1`)
- `OPENAI_API_KEY=fraymus-sovereign-session`
- `FRAYMUS_CORRELATION_ID=<uuid>`
- `FRAYMUS_ACTIVE_MODEL=<model_id>`

All agent prompts and tool interactions route through the Synapse Bus, ensuring complete cryptographic receipt logging and SVA Gate protection.

---

## Chapter 13: Cryptographic Verification, Audit Controls & Test Suites

### 13.1 Verification Commands
```powershell
# 1. Complete Integration Test Suite (28 endpoints across all layers)
python -m unittest tools.test_persona_emotion_agent

# 2. Unsloth Mirror Invariant Suite (13 tests)
python -m unittest tools.test_unsloth_mirror

# 3. Node.js Unified Skill Contract & Acceptance Suite (12 tests)
node --test tests/unsloth-mirror.test.mjs

# 4. ECS Council & Context Bundler Suite (32 tests)
python -m unittest ecs.test_ecs_orchestrator tools.test_bundle_context tools.test_agent_intro tools.test_keydir

# 5. Dream Positive and Negative Cryptographic Controls
python tools/verify_dream.py --latest
```

### 13.2 Measured Acceptance Criteria Matrix
- **Test 1 — Unsigned Handoff Rejected**: Tool calls missing valid Ed25519 `PermissionGrant.signature` return `status: 'BLOCKED'`.
- **Test 2 — Train Without Evidence Blocked**: `train_engine.queue_train` without test/loss evidence fails the 008-G gate with HTTP 400.
- **Test 3 — Tampered Receipt Fails**: Any bit flip in a historic receipt invalidates canonical SHA-256 chain verification.
- **Test 4 — Browser Without Permission Blocked**: `browser_use.*` actions without explicit `browser` scope are rejected before DOM initialization.
- **Test 5 — Export & Unsecured Remote Blocked**: Weight export without training receipt is blocked; LAN exposure without password refuses startup.

---

## Chapter 14: Swarm Audit: Gaps, Production Hardening & Creative Frontiers

To continuously advance the Fraymus cognitive platform, an autonomous multi-perspective agent swarm audited the system across four frontier dimensions:

### Perspective 1: Autonomous Cognition & Continuous Memory Synthesis
*Auditor:* Swarm Neural Architect  
- **Identified Gap**: Memory is currently written upon user prompt or explicit dream creation. Background consolidation during idle periods is not yet autonomous.
- **Creative Push**: Implement an **Autonomous Sleep / REM Synthesis Daemon**. When CPU/GPU utilization drops below 15% for over 5 minutes, Fraymus enters autonomous REM mode: it clusters recent HDC memory vectors, synthesizes high-dimensional associations into a new numbered dream in `dreams/`, cryptographically signs it, and updates `dreams/INDEX.md` without requiring operator prompting.
- **Actionable Feature**: `fossilArchive` vector indexing using lightweight FAISS/HNSW alongside HDC associative memory for millisecond semantic lookups across 1,000+ dreams.

### Perspective 2: Developer Ergonomics, Tool Auto-Discovery & MCP Ecosystem
*Auditor:* Swarm Tooling & DX Lead  
- **Identified Gap**: Adding new external tools requires editing `skill-registry.ts`. External Model Context Protocol (MCP) servers must be proxied manually.
- **Creative Push**: Build a **Native MCP Auto-Discovery Bridge** in `server/core/synapse-server.js`. Automatically inspect `.mcp.json` or local MCP servers on stdio/SSE, wrap their tool definitions into the `FraymusSkill` interface with SVA Gate permission wrappers, and expose them seamlessly through the Command & Chat Canvas.
- **Actionable Feature**: A one-line desktop daemon runner (`npm run fraymus:up`) that compiles Java bytecode, launches Synapse on port 8888, starts the daemon on port 8080, and opens `Fraymus_Ouroborus_120B_Portal_v3.html` in the default browser.

### Perspective 3: Creative & Multi-Modal Frontiers
*Auditor:* Swarm Creative Director & Bio-Acoustic Researcher  
- **Identified Gap**: The living somatic weather and 3D HDC sphere render locally in Canvas2D/Canvas3D, but do not yet generate multi-track audio soundscapes or real-time spatial video feeds.
- **Creative Push**: 
  1. **Generative Neural Biome Soundscape**: Utilize Web Audio API synthetic oscillators (binaural beats, pink noise, resonant low-pass filters) tied directly to the live Somatic Weather vector ($v, a, d$). High arousal increases rhythmic pulse; high stability induces resonant harmonic drone.
  2. **Multi-Agent Deliberation Theater**: Enhance the Convex Duel Arena into a live interactive visual theater where COR, NEX, KAI, VEX, and AUM visually debate with real-time text balloons, somatic glow rings, and dynamic consensus gauges.
  3. **Canvas Co-Creation**: Let operators sketch or drop images directly onto the Spatial 008-F Canvas, allowing VEX to analyze them via vision-language models and attach HDC visual vectors.

### Perspective 4: Enterprise Hardening, Edge Execution & Privacy Enclaves
*Auditor:* Swarm Security & Edge Systems Engineer  
- **Identified Gap**: Model Hub relies on local Ollama, vLLM, or llama.cpp daemon running externally. Edge mobile and air-gapped environments without external daemons cannot run local models natively.
- **Creative Push**:
  1. **In-Browser WebGPU / Wasm LLM Fallback**: Integrate WebLLM or Wasm llama.cpp directly into `Fraymus_Ouroborus_120B_Portal_v3.html` for 1B-3B parameter quantized models (e.g. Qwen2.5-0.5B, SmolLM2-1.7B), allowing Fraymus to operate 100% locally in an air-gapped browser tab with zero external processes.
  2. **Hardware Security Module (HSM) Signing**: Support WebAuthn / FIDO2 / YubiKey hardware-backed Ed25519 signing for operator approvals, guaranteeing that high-impact tool executions (e.g., model weight export, git push) cannot be spoofed even if memory is compromised.
  3. **P2P Sovereign Mesh Sync**: Enable decentralized dream replication between Fraymus nodes using WebRTC datachannels, allowing distributed councils to vote and sync ledgers without central servers.

---

### Consolidated Roadmap & Next Milestones

```mermaid
gantt
    title Fraymus Development & Creative Frontier Milestones
    dateFormat  YYYY-MM-DD
    section Autonomous Cognition
    Autonomous REM Sleep & Dream Consolidation     :milestone, m1, 2026-12-15, 1d
    HDC 16,384-D FAISS/HNSW Semantic Memory Index :active, 2026-12-16, 2026-12-24
    section Developer Ergonomics
    Native Stdio/SSE MCP Auto-Discovery Bridge    :active, 2026-12-18, 2026-12-28
    Zero-Config Desktop Launcher (fraymus:up)     :2026-12-22, 2026-12-30
    section Creative Frontiers
    Generative Neural Biome Web Audio Soundscape  :2027-01-02, 2027-01-12
    Interactive Multi-Agent Deliberation Theater   :2027-01-10, 2027-01-22
    section Edge & Security
    WebGPU / Wasm In-Browser Local LLM Engine     :2027-01-15, 2027-02-05
    FIDO2/WebAuthn Hardware Enclave Signing        :2027-02-01, 2027-02-15
```

---

*Manual verified and sealed under resident agent identity `fx-fc1e-8d56-e3ea-0dca` ("Tryme", the DREAMER).*  
*EYEOVERTHINK® / I OVER EVERYTHING™ (US Reg #6098807). All rights reserved.*
