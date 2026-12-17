# FRAYMUS — Unified Agent Architecture Blueprint

**Architect:** Vaughn D. Scott / EYEOVERTHINK® (US Reg #6098807)  
**System Specification:** FRAYMUS Unified Agent Architecture (Foundation 001–010)  
**Classification:** Core System Architecture & Agency Integration Contract  

---

## 1. Dual-Council Structure: Runtime Agencies vs. Development Roles

FRAYMUS distinguishes between the **Five Runtime Agencies** executing live workloads and the **Five Development & Auditing Roles** governing system evolution:

```
┌─────────────────────────────────────────────────────────────┐
│                 FRAYMUS UNIFIED SYSTEM                      │
├──────────────────────────────┬──────────────────────────────┤
│    5 RUNTIME AGENCIES        │    5 DEVELOPMENT ROLES       │
│    (Workload Execution)      │    (Evolution & Governance)  │
├──────────────────────────────┼──────────────────────────────┤
│  KAI  Knowledge/Awareness    │  ATLAS  Architecture/Map     │
│  VEX  Vision/Execution       │  FORGE  Component Creator    │
│  AUM  Audio/Metabolism       │  AEGIS  Security/Invariants  │
│  NEX  Neural Router          │  PROOF  Negative Control     │
│  COR  Coordinator/Resonance  │  NEXUS  Integration/Sync     │
└──────────────────────────────┴──────────────────────────────┘
```

### The Five Runtime Agencies
1. **KAI (Knowledge, Awareness, Intelligence)**:
   - Primary repository ingestion, semantic indexing, and Hebbian memory retrieval.
   - Monitors internal state continuity and exteroceptive inputs.
2. **VEX (Vision, Execution, X-Synthesis)**:
   - Tool execution engine, code generation, and multimodal synthesis.
   - Handles physical and virtual execution side-effects under capability limits.
3. **AUM (Audio, Understanding, Metabolism)**:
   - Resource budget enforcement, token consumption tracking, and emotional interoception.
   - Translates raw feedback into chemical/emotional dial updates.
4. **NEX (Neural, Executive, Xenogamy)**:
   - Cross-model routing between Ollama 120B local persona, Grok seats, Claude, and external APIs.
   - Ensures semantic compatibility between heterogeneous agent outputs.
5. **COR (Coordination, Optimization, Resonance)**:
   - Unified Synapse message bus master, priority scheduler, and task convergence leader.
   - Enforces Phi-harmonic convergence (10 ideas $\to$ 1 shipped artifact).

---

## 2. The Seven Computational Layers

```
Layer 7: Neuro-Quantum       [Emergent behavior & strange loop feedback]
Layer 6: Meta Layer          [Measured self-evolution, registry mutation, fitness ranking]
Layer 5: LLM Spine           [Ollama 120B, multi-model routing, prompt modulation]
Layer 4: HDC Brain           [Hyperdimensional associative memory, Hebbian weights]
Layer 3: Quantum Core        [Ed25519 signing, SHA-256 seals, verification primitives]
Layer 2: Atomic Lattice      [SQLite state, Synapse queue, cognitive event ledger]
Layer 1: God Chip            [Hardware governance, memory limits, process isolation]
```

1. **God Chip**: Hardware resource bounds, thread allocations, and timeout guarantees.
2. **Atomic Lattice**: Persistent transactional stores (`CognitiveEventLedger.jsonl`, `registry.sqlite3`).
3. **Quantum Core**: Cryptographic verification; enforces that every artifact has an Ed25519 `.sig` verified against trusted keys.
4. **HDC Brain**: Associative knowledge structures, premise-premonition rule networks, and somatic markers.
5. **LLM Spine**: Model routing layer incorporating persona voice, modelfiles, and dynamic temperature/top_p.
6. **Meta Layer**: Evolutionary governance; validates component performance before registry promotion.
7. **Neuro-Quantum**: High-order Strange Loops, consciousness continuity metrics, and recursive dreamer syntheses.

---

## 3. Boundary Discipline: Studio vs. Agency

FRAYMUS maintains strict operational boundaries between creative and governance environments:

| Boundary | Environment | Primary Focus | Output Artifacts |
|---|---|---|---|
| **FRAYMUS Studio** | Creative Sandbox | Media, worlds, characters, 3D, audio, interactive rendering | Visual assets, audio tracks, scene graphs, persona drafts |
| **FRAYMUS Agency** | Governance & Ops | Orchestration, reverse engineering (REA), tool development, ECS registry | Verified code, signed tools, SVA receipts, audit events |
| **Shared Spine** | Foundation Layer | ECS Contract, Synapse Bus, Ed25519 identity, disk ledger | Progressive ledger, verified releases, signed handoffs |

---

## 4. The Unified Synapse Message Bus

The **Unified Synapse** (`rea.unified_synapse@1.0.0`) connects all agencies via structured packets:
- **DATA**: Asynchronous state payloads and telemetry.
- **QUERY / REPLY**: Atomic request-response pairs with lease expiry and rollback protection.
- **EVENT**: Fan-out broadcasts for somatic marker shifts and cognitive milestone triggers.
- **CONTROL**: Priority-scheduled coordination packets with correlation UUIDs and deduplication.
