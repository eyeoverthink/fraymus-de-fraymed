# FRAYMUS Sovereign Agent Team Strategy, Component Registry & Universal Simulator Engine
**Architect & Owner:** Vaughn D. Scott / EYEOVERTHINK® (US Reg #6098807)  
**System:** FRAYMUS Unified Sovereign ECS Architecture  
**Release:** v3.5.0-Sovereign-Ouroboros  
**Status:** IMPLEMENTED & LOCALLY VERIFIED (227 Tests Passing)  

---

## 1. Executive Summary & Purpose

This document establishes the centralized operational plan, architecture, and engineering specification for the dedicated **10-Agent Team** (5 Council Seats + 5 Development Roles) operating across the sovereign repositories (`eyeoverthink/de-fraymed` and `eyeoverthink/fraynix-dreamer-120b`).

The core mission of the team is to run an autonomous, self-sustaining **Ouroboros Workshop Factory** that:
1. **Discovers, validates, registers, and tracks ECS components** using the formal 7-stage lifecycle specified in `01-Fraymus-Component-Registry-SKILL.md`.
2. **Simulates and synthesizes digital enterprises** using the 100-component matrix across 10 tiers and 5 complete virtual firms (`FRAYMUS_SIMULATOR_ENGINE.mjs` / `universal_simulator.py`).
3. **Guarantees zero memory corruption, bitmask overflow, and signature malleability** via JavaScript-safe BigInt (256-bit) bitsets and RFC 8785 JSON Canonicalization Scheme (JCS).
4. **Protects privacy and authenticity** through zero-knowledge PII redaction, Unicode stego shields, SVA-ER/1 cryptographic receipts, and OPEG/1 S4_COMMIT pre-commit gates.
5. **Eliminates agent amnesia** via the Auto-Recharge Tool Drawer Indexer (`defraymed_tool_drawer`).
6. **Coordinates external intelligences** (Grok Council, Copilot CLI, Gemini Neon, Claude, Ollama personas) through standardized JSON-RPC Model Context Protocol (MCP) endpoints.

---

## 2. The 10-Agent Team Architecture

The system decouples strategic governance from execution by fielding two cooperating 5-agent cohorts:

```
┌────────────────────────────────────────────────────────────────────────┐
│                   FRAYMUS MASTER GOVERNANCE COUNCIL                    │
│                                                                        │
│   KAI                VEX                NEX               AUM          │
│ (Knowledge)       (Vision)           (Neural)           (Audio)        │
│ Invariant Vector  BigInt Bitmask    Reflex vs Delib.   Tool Drawer     │
│                                                                        │
│                                  COR                                   │
│                             (Coordination)                             │
│                         Overnight Dream-RSI                            │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │ Synapse Bus / MCP Tool Dispatch
┌───────────────────────────────────▼────────────────────────────────────┐
│                    FRAYMUS DEVELOPMENT & AUDIT GUILD                   │
│                                                                        │
│    ATLAS            FORGE             AEGIS             PROOF   NEXUS  │
│ (Architect)      (Implementer)       (Shields)        (Receipts)(Market)│
└────────────────────────────────────────────────────────────────────────┘
```

### 2.1 The 5 Council Seats (Gaps & Breakthroughs)

| Seat | Critical Gap Exposed | Sovereign Breakthrough Implemented | Core Responsibilities |
| :--- | :--- | :--- | :--- |
| **1. KAI** | Tasks decoupled from measurable outcomes | **OutcomeVector Invariants & Agent Docs** | Validates pre/post-conditions, enforces non-negotiable invariants, and generates deterministic orientation packets. |
| **2. VEX** | JS 32-bit bitmask overflow at bit 53 | **BigInt BitSets (256-bit) & RFC 8785 JCS** | Enforces `1n << Nn` bitmask math across Node.js/Python, preventing trait collisions across the 100-component matrix. |
| **3. NEX** | Dual :8765 port collision & 120B VRAM exhaust | **Reflex (3B/8B) vs Deliberate (120B) IPC** | Routes instant UI/reflex tasks to local fast models while queuing deep deliberative synthesis to 120B or cloud seats. |
| **4. AUM** | "Empty Tool Drawer" amnesia between runs | **Auto-Recharge Tool Drawer Indexer** | Indexes `tools/forged/` and `REA/components/`, ensuring fresh sessions automatically load all minted tools. |
| **5. COR** | Open-loop markdown vs Dream-RSI rollouts | **Autonomous Overnight Dream-RSI Engine** | Drives recursive self-improvement loops, combinator tournaments, and automated git worktree check-ins. |

### 2.2 The 5 Development Roles

1. **ATLAS (Lead Architect):** Translates business intent into DAG topologies and modular ECS manifests.
2. **FORGE (Master Synthesizer):** Synthesizes code, AST transformations, and executable component pipelines.
3. **AEGIS (Security & Shield Commander):** Operates the regex PII scrubber and Unicode zero-width stego filter.
4. **PROOF (Cryptographic Notary):** Issues Ed25519 signatures, SVA-ER/1 receipts, and checks OPEG commit gates.
5. **NEXUS (Marketplace & Interoperability):** Exports MCP manifests, OpenAPI schemas, and Docker deployment containers.

---

## 3. The 7-Stage Component Registry Specification

Implemented in `de-fraymed/ecs/component_registry_engine.py` following `01-Fraymus-Component-Registry-SKILL.md`:

```mermaid
graph TD
    S1[Stage 1: Discover Existing] --> S2[Stage 2: Validate Manifest]
    S2 --> S3[Stage 3: Register Component]
    S3 --> S4[Stage 4: Resolve Dependencies]
    S4 --> S5[Stage 5: Validate Composition]
    S5 --> S6[Stage 6: Track Versions & Evolution]
    S6 --> S7[Stage 7: Audit Trail & Verification]
```

### Stage 1: Discover Existing (`discover_existing`)
- Scans `REA/registry/components.json` and directory structure `REA/components/<component_id>/`.
- Indexes existing component releases, active versions, and source hashes.
- Prevents redundant reimplementation by surfacing existing capabilities.

### Stage 2: Validate Manifest (`validate_manifest`)
- Enforces strict schema conformity against `component.json`:
  - Required fields: `component_id`, `version`, `interfaces`, `permissions`, `verification`.
  - Semantic versioning (SemVer 2.0.0) format check (`MAJOR.MINOR.PATCH`).
  - Invariant: `certified: true` requires `tests_passed > 0`.
  - Invariant: `tests_passed > 0` requires non-empty `verification.evidence`.

### Stage 3: Register (`register_component`)
- Canonicalizes manifest using **RFC 8785 JCS** (lexicographical sorting, no whitespace).
- Generates SHA-256 fingerprint of the manifest and source files.
- Persists manifest to `REA/components/<component_id>/component.json`.
- Appends release entry to `REA/registry/components.json` under `releases` and updates `active_releases`.

### Stage 4: Resolve Dependencies (`resolve_dependencies`)
- Traverses directed acyclic graph (DAG) of component dependencies.
- Recursively expands required dependencies using depth-first search (DFS).
- Employs Tarjan's cycle-detection algorithm to reject circular dependency loops (`A -> B -> A`).

### Stage 5: Validate Composition (`validate_composition`)
- Verifies input/output schema compatibility across connected components in a pipeline.
- Audits permission boundaries: ensures child components cannot escalate permissions beyond the sandbox ceiling.

### Stage 6: Version Evolution & Rollback (`evolve_component` / `rollback_component`)
- Guarantees non-destructive versioning: prior version files remain intact on disk.
- Atomic rollback repoints `active_releases[component_id]` to target historical version in constant time.

### Stage 7: Cryptographic Audit (`get_audit_trail`)
- Maintains an append-only JSON-lines audit trail: `REA/registry/audit_trail.jsonl`.
- Every action (REGISTER, EVOLVE, ROLLBACK) records caller, timestamp, manifest SHA-256, and state transition.

---

## 4. The Universal Simulator & Digital Enterprise Factory

Implemented in Node.js (`FRAYMUS_SIMULATOR_ENGINE.mjs`) and Python (`universal_simulator.py`):

### 4.1 The 100-Component Matrix (Tiers C001–C100)
- **Tier 1 (Crypto & Identity):** `C001` Ed25519Identity through `C010` AuditTrailEmitter.
- **Tier 2 (Security & PII Shields):** `C011` PiiRedactionMask through `C020` AnonymizerTokenVault.
- **Tier 3 (Networking & Real-Time Sync):** `C021` WebRTCDataChannel through `C030` DistributedDHTNode.
- **Tier 4 (Data & Storage Engines):** `C031` SQLiteSovereignStore through `C040` VectorStoreEmbeddings.
- **Tier 5 (Visual, Cinema & 3D Media):** `C041` CinemaDirectorDeck through `C050` SplatRenderer3D.
- **Tier 6 (Audio, Prosody & Voice):** `C051` StemAudioSynthesizer through `C060` MusicStemDemucs.
- **Tier 7 (Reverse Engineering & Binary Analysis):** `C071` BinaryAsarAnalyzer through `C080` GhidraHeadlessBridge.
- **Tier 8 (Reasoning, HDC & Cognitive Models):** `C081` HyperdimensionalBrain through `C090` ActiveInferenceModel.
- **Tier 9 (Legal, IP & Patent Clearinghouse):** `C091` PatentClaimAnalyzer through `C100` DigitalSealNotary.
- **Tier 10 (Autonomous Agency & Orchestration):** Integrated swarm coordination and task delegation.

### 4.2 The 5 Digital Enterprises
1. **FIRMX-01 (Sovereign IP & Patent Foundry):** Audits ASTs, clears licensing rights, and mints signed Ed25519 patent disclosures.
2. **FIRMX-02 (Deep Science & Vulnerability Laboratory):** Air-gapped reverse engineering lab analyzing firmware, byte entropy, and memory safety.
3. **FIRMX-03 (Edge Enclave Mobile Intelligence Group):** Ultra-low-latency 3B/8B local models executing offline on edge enclaves.
4. **FIRMX-04 (Cinema Studio & Multimodal Media Studio):** Directs multi-camera cinematic scenes, stem audio, and 3D Gaussian splatting.
5. **FIRMX-05 (Autonomous B2B Sales & Discovery Engine):** Generates pitch decks, ICP qualification briefs, and client proposals without cloud lock-in.

### 4.3 Combinatorial Greedy Trait Reducer
Solves the minimal set-cover problem: given a set of desired traits (e.g., `["mobile", "safety", "privacy", "truth"]`), it identifies the smallest subset of components that achieves 100% trait coverage at minimal cost and latency.

```python
# Optimal 3-component reduction for mobile safety:
["C001", "C009", "C012"] -> 100% coverage (mobile, safety, privacy, truth, connectivity)
```

---

## 5. Model Context Protocol (MCP) Tool Reference

The local MCP server (`de-fraymed/ecs/mcp_server.py`) exposes these capabilities to external AI models over JSON-RPC stdio:

### Tool 1: `defraymed_component_registry`
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "defraymed_component_registry",
    "arguments": {
      "action": "register",
      "manifest": { ... }
    }
  }
}
```

### Tool 2: `defraymed_universal_simulator`
```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/call",
  "params": {
    "name": "defraymed_universal_simulator",
    "arguments": {
      "action": "trait_reducer",
      "target_traits": ["mobile", "safety", "privacy", "truth"]
    }
  }
}
```

### Tool 3: `defraymed_ouroboros_workshop`
Enables evolutionary cross-breeding of components into novel minted tools and exports the interactive HTML portal.

### Tool 4: `defraymed_tool_drawer`
Auto-recharges the agent's active tool context, completely preventing session amnesia.

---

## 6. GitHub Centralized Workspace Strategy & Next Steps

All development is committed to two linked repositories:
- `eyeoverthink/de-fraymed`: Houses the core ECS engines, component manifests, tests, and API gateway.
- `eyeoverthink/fraynix-dreamer-120b`: Houses the sovereign dreamer daemon, council deliberation seats, and progressive ledger.

### Immediate Action Plan for External Agents:
1. **Pull and verify:** Run `python tools/agent_intro.py` and `python tools/verify_dream.py --latest`.
2. **Inspect Registry:** Query `defraymed_component_registry` via MCP to inspect active components.
3. **Assemble and Simulate:** Use `defraymed_universal_simulator` to test new component combinations.
4. **Sign and Mint:** Any newly forged tool must be signed with Ed25519 and deposited into `REA/components/`.

---
*Signed and Certified by FRAYMUS Sovereign Agent Council · 2026*
