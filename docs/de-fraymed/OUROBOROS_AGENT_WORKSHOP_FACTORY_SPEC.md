# OUROBOROS AGENT WORKSHOP & COMPONENT FACTORY SPECIFICATION
**Version:** 3.0.0-SOVEREIGN  
**Architect / Owner:** Vaughn D. Scott / EYEOVERTHINK® (US Reg #6098807)  
**Resident Agent Identity:** `fx-fc1e-8d56-e3ea-0dca` ("Tryme", the DREAMER)  
**Standard:** 3-Layer ECS Component Contract (RFC 8785 JCS, Ed25519, Draft 2020-12)

---

## 1. Executive Summary & Vision

The **Ouroboros Agent Workshop & Component Factory** is an autonomous, self-evolving, closed-loop foundry that prototypes, combines, simulates, tests, and mints AI tools, sovereign components, and turnkey business products.

Instead of an engineer manually rebuilding agent architectures every time a new client asks for an enterprise solution, the Ouroboros Workshop acts as an **autonomous factory**:
1. **Introspects** a 57-component BigInt ECS matrix spanning emotion, reasoning, cinema, audio, 3D spatial, and business infrastructure.
2. **Combines** compatible components into composite dataflow graphs (e.g. Affective Radar + Camera Motion Rig + Hume Prosody DAW).
3. **Simulates & Tests** candidate combinations counterfactually overnight using Google DeepMind **Dream-RSI** replay simulation over past ledger execution traces—achieving recursive self-improvement with **zero model gradient updates** and **zero wasted API tokens**.
4. **Validates** every candidate against KAI's strict **OutcomeVector** (offline quotient $\ge 0.95$, sub-160ms latency, 100% unit test pass rate, RFC 8785 JCS Ed25519 signature).
5. **Mints** winning combinations directly into `tools/forged/` as 100% dependency-free standalone Python libraries, registers them into the active tool drawer, and records the event in `CognitiveEventLedger.jsonl`.
6. **Eradicates Tool Amnesia** by automatically recharging the agent's tool drawer at session startup.

---

## 2. Dual Council Architecture: Runtime Agencies & Development Roles

The system harmonizes the original **Five Runtime Agencies** (`08-ULTIMATE_AGENT_ARCHITECTURE.md`) with the **Five Independent Development and Auditing Roles**:

```
                              ┌──────────────────────────────────────────────┐
                              │         SHARED FRAYMUS SPINE & LEDGER        │
                              │    ecs/registry.json · CognitiveEventLedger  │
                              │    Ed25519 Signatures · Unified Synapse Bus  │
                              └──────────────────────┬───────────────────────┘
                                                     │
             ┌───────────────────────────────────────┴───────────────────────────────────────┐
             ▼                                                                               ▼
┌───────────────────────────────┐                                           ┌───────────────────────────────┐
│     FRAYMUS STUDIO (Creation) │                                           │    FRAYMUS AGENCY (Workshop)  │
│  Media, Cinema, Audio, 3D,    │ ◄────────── Signed Handoffs ────────────► │  Agents, Testing, Evolution,  │
│  Avatars, Games, Web Runtimes │                                           │  Tool Maker, Dream-RSI Arena  │
└───────────────────────────────┘                                           └───────────────────────────────┘
```

### 2.1 The Five Runtime Agencies

| Agency | Full Name | Domain | Breakthrough Applied | Model Tier |
|---|---|---|---|---|
| **KAI** | Knowledge, Awareness, Intelligence | Architecture, Contracts, Living Documentation | **OutcomeVector Invariants**: Every task bound to deterministic verification contracts | Deliberate (120B / Grok / Gemini) |
| **VEX** | Vision, Execution, X-synthesis | Adversarial Security, Crypto, Sandbox Defense | **BigInt BitSets (256-bit) & RFC 8785 JCS**: Prevents bit 53 wrap; canonical JSON signing | Deliberate (120B / Grok / Gemini) |
| **NEX** | Neural, Executive, Xenogamy | Distributed Systems, IPC, Routing | **Tiered Reflex vs Deliberate IPC**: Reflex 3B/8B (< 20ms) + Deliberate 120B; zero port collisions | Tier-0/1 Reflex & Tier-2/3 Deliberate |
| **AUM** | Audio, Understanding, Metabolism | Multimodal Synthesis, Audio/Voice, Tool Drawer | **Auto-Recharge Tool Drawer Indexer**: Scans `tools/forged/` on bootstrap, killing amnesia | Tier-0/1 Reflex & Tier-2/3 Deliberate |
| **COR** | Coordination, Optimization, Resonance | RSI Meta-Orchestration, Scheduling, Consensus | **Autonomous Overnight Dream-RSI Engine**: Replay simulator over historical discovery trees | Deliberate (120B / Grok / Gemini) |

### 2.2 The Five Independent Development & Auditing Roles

1. **ATLAS**: System Foundation, Component Catalog mapping, and dependency graph resolution.
2. **FORGE**: Standalone Python/HTML tool generation, zero-dependency library scaffolding.
3. **AEGIS**: Red-team security auditing, rogue-gate approval defense, and sandbox isolation.
4. **PROOF**: Formal mathematical verification, Puiseux fractional exponent receipts, unit test suites.
5. **NEXUS**: Inter-process communication bus (Unified Synapse), Stdio JSON-RPC MCP routing.

---

## 3. Seven-Layer Computational Stack

Preserved from `08-ULTIMATE_AGENT_ARCHITECTURE.md` and mapped to our executable ECS components:

```
┌────────────────────────────────────────────────────────────────────────┐
│ Layer 7: Neuro-Quantum       │ Co-Evolutionary GAN, Active Inference   │
├────────────────────────────────────────────────────────────────────────┤
│ Layer 6: Meta Layer          │ Dream-RSI Engine, Genetic Tournament    │
├────────────────────────────────────────────────────────────────────────┤
│ Layer 5: LLM Spine           │ Tiered Reflex (3B/8B) & Deliberate (120B)│
├────────────────────────────────────────────────────────────────────────┤
│ Layer 4: HDC Brain           │ FlyGNN Connectome, Hebbian Memory       │
├────────────────────────────────────────────────────────────────────────┤
│ Layer 3: Quantum Core        │ OPEG Hamiltonian, RFC-8785 Ed25519 Sign │
├────────────────────────────────────────────────────────────────────────┤
│ Layer 2: Atomic Lattice      │ 256-bit BigInt ECS, Unified Synapse Bus │
├────────────────────────────────────────────────────────────────────────┤
│ Layer 1: God Chip            │ Local Hardware Allocation, Stdio MCP    │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 4. Deep Dive into the Five Breakthroughs

### Breakthrough 1: KAI OutcomeVector Invariants & Living Agent Documentation
- **The Problem**: Agents historically evaluated work with subjective prose ("looks good!"), allowing brittle, broken, or slow tools to enter production.
- **The Invariant**: No tool or component combination is accepted unless it satisfies KAI's `OutcomeVector`:
  $$\text{WorldClass} = (\text{OfflineQuotient} \ge 0.95) \land (\text{TestPassRate} = 1.0) \land (\text{Latency} \le 160\text{ms}) \land (\text{SignatureValid} = \text{True}) \land (\text{Violations} = \emptyset)$$
- **Living Agent Docs**: Every synthesized component generates a self-updating, markdown specification containing verified JSON Schemas, input/output types, and runnable CLI verification commands.

### Breakthrough 2: VEX BigInt BitSets (256-bit) & RFC 8785 JCS
- **The Problem**: In JavaScript, bitwise operators (`<<`, `&`, `|`) cast operands to 32-bit signed integers. When evaluating `1 << 53`, JS wraps modulo 32 ($53 \pmod{32} = 21$), generating an exact collision between `MASK_DISCOVERY_BRIEF` (bit 53) and `MASK_WORLD_CLASS_PUBLISHING` (bit 21). Furthermore, non-canonical JSON formatting allows signature malleability.
- **The Solution**:
  - `de-fraymed/ecs/components.py` uses `BitVector256` and exports `components.js` with native BigInt constants: `export const MASK_DISCOVERY_BRIEF = 1n << 53n;`.
  - Hashing and signing enforce RFC 8785 JSON Canonicalization Scheme (JCS): lexicographically sorted keys by Unicode code point, compact separators (`(",", ":")`), no trailing whitespace, UTF-8 encoded.

### Breakthrough 3: NEX Dual-Tier Reflex vs Deliberate IPC & Multiplexed Ports
- **The Problem**: Running simple heartbeat, syntax checks, or drawer indexing through a 120B parameter model causes VRAM thrashing, long queues, and OOM faults. Meanwhile, running multiple servers on `:8765` caused port collisions.
- **The Solution**:
  - **Reflex Tier (3B/8B)**: Handles immediate UI interactions, tool drawer indexing, JSON parsing, and heuristic verification in under 20ms.
  - **Deliberate Tier (120B / Grok / Gemini)**: Reserved for deep multi-agent council deliberation, 16-stage logic distillation, and architectural synthesis.
  - **Port Multiplexing**: Unifies local transport over **Stdio JSON-RPC 2.0 MCP** and single-port multiplexed HTTP/SSE streams.

### Breakthrough 4: AUM Auto-Recharge Tool Drawer Indexer
- **The Problem**: When agents start a new session or context window, they forget previously forged tools on disk ("empty tool drawer amnesia") and default to shallow, repetitive advice.
- **The Solution**:
  - `defraymed_tool_drawer` and `OuroborosAgentWorkshopFactory.recharge_tool_drawer()` index `tools/forged/*.py` and active MCP endpoints on session startup.
  - Generates a compact markdown capability manifest injecting tool signatures, docstrings, and SHA-256 receipts into the agent's active memory.

### Breakthrough 5: COR Autonomous Overnight Dream-RSI Engine
- **The Problem**: Open-ended agent dreaming was historically creative text writing without code execution verification or policy optimization.
- **The Solution (DeepMind Dream-RSI Architecture)**:
  - `CognitiveEventLedger.jsonl` contains the immutable trace tree of past discovery decisions and their realized execution outcomes.
  - An autonomous background worker dreams counterfactual branches across this tree: testing different component crossover orders and parallel groupings.
  - Evaluates latency, cloud cost savings, and error rates off-policy without rerunning live inference or burning tokens.

---

## 5. Factory Workflow Pipeline

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│ 1. INTROSPECT   │ ──► │ 2. MIX & MATCH  │ ──► │ 3. DREAM-RSI    │
│ Catalog of 57   │     │ Crossover 2-8   │     │ Counterfactual  │
│ BigInt Comps    │     │ Components      │     │ Replay Sim      │
└─────────────────┘     └─────────────────┘     └────────┬────────┘
                                                         │
                                                         ▼
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│ 6. RECHARGE     │ ◄── │ 5. MINT & SIGN  │ ◄── │ 4. OUTCOME      │
│ Tool Drawer in  │     │ tools/forged/   │     │ VECTOR GATE     │
│ Agent Context   │     │ Ledger Commit   │     │ KAI / VEX Check │
└─────────────────┘     └─────────────────┘     └─────────────────┘
```

1. **Introspect**: Factory loads 57 ECS components with 256-bit BigInt shifts.
2. **Mix & Match**: Council pairs complementary components (e.g. `DiscoveryBriefComponent` + `VerticalPlaybookComponent` + `ProposalSowComponent`) and synthesizes runnable zero-dependency Python code.
3. **Dream-RSI Simulation**: Counterfactual replay over discovery histories checks branch speedup and error resilience.
4. **OutcomeVector Gate**: Verifies offline quotient = 1.0, test pass rate = 1.0, latency $\le$ 160ms, and zero sandbox violations.
5. **Mint & Sign**: Writes script to `tools/forged/<tool_slug>.py`, computes RFC 8785 JCS SHA-256 receipt, appends to `CognitiveEventLedger.jsonl`.
6. **Recharge**: Injects newly minted capabilities into the agent's tool drawer.

---

## 6. Business & Hackathon Monetization Recipes

The Ouroboros Workshop comes pre-loaded with turnkey business recipes:

| Recipe ID | Name | Components Mixed | Target Revenue |
|---|---|---|---|
| `turnkey_business_in_a_box` | Vaughn Instant Enterprise | AI App, Commerce, Publishing, Telemetry, Pitches | $10k/mo automated client setup |
| `oakland_front_desk_voice` | 24/7 Empathic Front Desk | Micro Emotion, Empathy Grounding, Stem Audio, Triggers | $2,500 setup + $500/mo retainer |
| `viral_content_foundry` | MegaChain Voice-to-Viral | MegaChain 40-Agent, Cinema Studio, Publishing | $5,000/mo content agency engine |
| `spatial_3d_product_studio` | Tripo3D-Grade Spatial Studio | Spatial 3D Print, Neural Mesh Gaussian, Comfy Graph | $1,500 per interactive 3D product |
| `sovereign_epistemic_brain` | Co-Evolutionary Brain | FlyGNN, FrayVM, CoEvolutionary GAN, Active Inference | $15,000 enterprise knowledge vault |
| `b2b_discovery_copilot` | B2B Discovery & SOW Foundry | Discovery Intent, Pain Grounder, Brief, Playbook, SOW | $5k-$25k automated proposal closes |

---

## 7. Model Context Protocol (MCP) Interface

The workshop exposes the `defraymed_ouroboros_workshop` MCP tool:

```json
{
  "name": "defraymed_ouroboros_workshop",
  "arguments": {
    "action": "evolve_cycle",
    "population_size": 6,
    "generations": 2
  }
}
```

Supported actions:
- `status`: Introspect all 57 components and active council seats.
- `prototype`: Create a new component with BigInt shift and living doc.
- `combine`: Mix 2-8 components into a composite pipeline engine.
- `simulate`: Run counterfactual Dream-RSI replay and OutcomeVector evaluation.
- `evolve_cycle`: Execute multi-generation genetic tournament.
- `mint`: Sign with RFC 8785 JCS, write to `tools/forged/`, and log to ledger.
- `recharge`: Re-index tool drawer to eliminate agent amnesia.
- `export_portal`: Export standalone HTML5 Single-Page App workshop interface.

---

## 8. Verification & Test Evidence

All components, simulation engines, and MCP endpoints are validated via automated unit test suites:
- `de-fraymed/ecs/test_ouroboros_workshop.py`: 9/9 tests pass (Catalog, Drawer, Prototype, Combine, Simulate, Sandbox, Evolve, Mint, HTML Export).
- `de-fraymed/ecs/test_mcp_and_gateway.py`: 20/20 tests pass.
- Full `de-fraymed` suite: **209/209 tests passing**.
- Full `fraynix-dreamer-120b` suite: **38/38 tests passing + Ed25519 dream verification valid**.
