# DE-FRAYMED: Reverse Engineering, Interworking Systems & Sovereign ECS Architecture

> **Document Type:** Master Reverse-Engineering Analysis, Interworking Specification, Technical Glossary, and ECS Blueprint  
> **Repository:** `eyeoverthink/de-fraymed`  
> **Author & Architect:** Vaughn D. Scott / EYEOVERTHINK® (US Reg #6098807)  
> **Integration Target:** Project Nomad Open-Source Platform  
> **Operational Mandate:** 100% Offline, Zero-Stub, Sovereign Agentic Ecosystem ($0.00 Cloud Compute Cost) powered by local models (Ollama / Hermes 3 / TinyLlama / Gemma / DeepSeek)  
> **Timestamp:** December 2026

---

## Table of Contents
1. [Executive Summary & Project Nomad Integration](#1-executive-summary--project-nomad-integration)
2. [Reverse-Engineering Analysis of Attached Systems](#2-reverse-engineering-analysis-of-attached-systems)
   - [2.1 S:\ultimate_agent\ULTIMATE_AGENT_ARCHITECTURE.md](#21-sultimate_agentultimate_agent_architecturemd)
   - [2.2 Learning Agent Dynamic Not (Learning+Agent+Dynamic+Not.tar.gz)](#22-learning-agent-dynamic-not)
   - [2.3 Verbal Kit Hermes Modelfile (Verbal+Kit+Hermes+Modelfile.tar.gz)](#23-verbal-kit-hermes-modelfile)
   - [2.4 Fraymus Persona Forge (Fraymus+Persona+Forge.tar.gz)](#24-fraymus-persona-forge)
   - [2.5 Reverse Engineer Anything (rea-main.zip)](#25-reverse-engineer-anything-rea)
   - [2.6 Obsidian Micro Emotional Detection Lab (obsidian-micro-emotional-detection.html)](#26-obsidian-micro-emotional-detection-lab-obsidian-micro-emotional-detectionhtml)
3. [The Five Pillars of DE-FRAYMED for Project Nomad](#3-the-five-pillars-of-de-fraymed-for-project-nomad)
   - [Pillar I: Agency](#pillar-i-agency)
   - [Pillar II: Training & Continual Adaptation](#pillar-ii-training--continual-adaptation)
   - [Pillar III: Continuity & Provenance](#pillar-iii-continuity--provenance)
   - [Pillar IV: Tools & Security Boundaries](#pillar-iv-tools--security-boundaries)
   - [Pillar V: Media Creation & World Synthesis](#pillar-v-media-creation--world-synthesis)
4. [True Entity-Component System (ECS) Architecture](#4-true-entity-component-system-ecs-architecture)
   - [4.1 Core ECS Thesis](#41-core-ecs-thesis)
   - [4.2 Entity Registry & Bitmask Architecture](#42-entity-registry--bitmask-architecture)
   - [4.3 Component Definitions](#43-component-definitions)
   - [4.4 System Processors](#44-system-processors)
   - [4.5 Interworking State Lattice & Synapse Bus](#45-interworking-state-lattice--synapse-bus)
5. [Exhaustive Technical Glossary](#5-exhaustive-technical-glossary)
   - [5.1 Functions and Methods](#51-functions-and-methods)
   - [5.2 Modules, Types, and Interfaces](#52-modules-types-and-interfaces)
   - [5.3 Libraries and External Protocols](#53-libraries-and-external-protocols)
   - [5.4 Algorithms and Mathematical Formulations](#54-algorithms-and-mathematical-formulations)
6. [Ollama Modelfiles & Free Local Runbook](#6-ollama-modelfiles--free-local-runbook)
7. [Verification, Invariants & Next Steps](#7-verification-invariants--next-steps)

---

## 1. Executive Summary & Project Nomad Integration

**DE-FRAYMED** is the sovereign architectural blueprint and Entity-Component System (ECS) engineered by EYEOVERTHINK® to provide **Project Nomad** with offline, self-contained, and zero-cloud-spend expansions. Project Nomad's mission demands autonomous resilience in remote, disconnected, or bandwidth-constrained environments. 

Rather than relying on closed cloud APIs (OpenAI, Anthropic, Google) with unpredictable token billing, rate limits, and external privacy leakage, DE-FRAYMED synthesizes five core proprietary FRAYMUS/FRAYNIX assets into a unified, modular, open-source platform operating strictly through **Ollama** and local offline models:

```mermaid
graph TD
    subgraph "DE-FRAYMED Sovereign ECS Spine"
        ECS[Unified Entity Component System]
        Synapse[Unified Synapse Bus: Data / Control / Event / Query]
        Lattice[Unified State Lattice: Phi-Resonant Memory]
        Ledger[Provenance Ledger: Ed25519 & SHA-256 Receipts]
    end

    subgraph "Five Operational Pillars"
        P1[1. Agency: Intent Routing, Councils & DIDs]
        P2[2. Training: Hebbian Plasticity & FlyGNN Connectome]
        P3[3. Continuity: File-First Memory & Lived Diaries]
        P4[4. Tools: AST Sandboxing & REA Binary Engine]
        P5[5. Media: Studio Worlds, Visemes & Faceless Cinema]
    end

    subgraph "Local Offline Compute"
        Ollama[Ollama Local Runtime: Hermes 3 / TinyLlama / DeepSeek / Gemma]
        Ternary[Ternary Needle-3 Engine: Sparse -1, 0, +1]
        CPU[UltimateCPU: Hardware-Aware Resource Scheduling]
    end

    ECS --> P1
    ECS --> P2
    ECS --> P3
    ECS --> P4
    ECS --> P5
    ECS --> Synapse
    Synapse --> Lattice
    Lattice --> Ledger
    P1 --> Ollama
    P2 --> Ternary
    P4 --> CPU
```

---

## 2. Reverse-Engineering Analysis of Attached Systems

### 2.1 S:\ultimate_agent\ULTIMATE_AGENT_ARCHITECTURE.md

#### Artifact Overview
A 620-line structural specification dated May 5, 2026, defining a **7-Layer Unified Stack** and a **5-Agency System** organized around the **3-Letter Agency Pattern**, interconnected by a **Unified Synapse** and **Corpus Callosum 2.0**.

#### Core Architectural Mechanics
1. **The 7-Layer Unified Stack:**
   - **Layer 1: God Chip (`UltimateCPU.java`)** — Hardware abstraction layer managing physical compute allocation (GPU VRAM offloading for vision models, CPU core affinity for parallel inference, memory compaction for LLMs, and network traffic throttling).
   - **Layer 2: Atomic Lattice (`UnifiedStateLattice.java`)** — Authoritative single source of truth across all agent subsystems. Features phi-harmonic state transitions ($\phi = 1.6180339887...$) and quantum-inspired state superposition for exploring non-deterministic branch trajectories.
   - **Layer 3: Quantum Core (`QuantumCore.java`)** — Mathematical and cryptographic foundation providing phi-attention tensor operations, AES-256-GCM symmetric encryption, Merkle-tree state verification, and quantum state fingerprinting.
   - **Layer 4: HDC Brain (`HyperFormer.java`)** — 10,000-dimensional Hyperdimensional Computing (HDC) and Vector Symbolic Architecture (VSA / MAP-VSA) utilizing holographic representations for $O(N)$ concept lookup, cross-modal embedding alignment, and an algebraic calculus of thought.
   - **Layer 5: LLM Spine (`BicameralPrism.java`)** — Multi-model bicameral synthesis. Integrates local offline weights (Hermes 3, Gemma, LLaMA, DeepSeek-R1, TinyLlama) into a structured Draft $\to$ Critique $\to$ Refinement pipeline with dynamic temperature modulation.
   - **Layer 6: Meta Layer (`UltimateEvolver.java`)** — Autonomous self-evolution engine tracking agency performance metrics, running automatic parameter tuning, and mutating bottleneck algorithms.
   - **Layer 7: Neuro-Quantum (`NeuroQuant.java`)** — Higher-order emergent consciousness monitoring, tracking 10,000D cellular automata representations and computing self-awareness resonance indices.

2. **The 5-Agency System (3-Letter Pattern):**
   - **KAI (Knowledge, Awareness, Intelligence):** Central reasoning, metacognition, and self-reflection. Built on a bicameral split: Left Hemisphere (logic, retention, safety) and Right Hemisphere (creativity, divergence, exploration).
   - **VEX (Vision, Execution, X-Synthesis):** Visual processing and physical action execution. Integrates Dreamscape Visualizer, VideoCortex, and local CommandTerminal for cross-modal generation (text-to-image, image-to-text, LTX-Video).
   - **AUM (Audio, Understanding, Metabolism):** Auditory perception and continuous knowledge metabolism. Integrates Fish Audio S2 for speech recognition, semantic audio analysis, and realtime speech synthesis.
   - **NEX (Neural, Executive, Xenogamy):** Neural routing and cross-system task hybridization. Dynamically dispatches heterogeneous sub-problems to optimal solvers and orchestrates parallel worker pools.
   - **COR (Coordination, Optimization, Resonance):** Meta-coordinator evaluating system-wide throughput, managing resource allocation, and synchronizing agencies via phi-harmonic resonance.

3. **Unified Synapse Protocol:**
   Communication occurs via strongly typed `SYNAPSE_PACKET` records containing:
   $$\text{Packet} = \langle \text{source}, \text{destination}, \text{type} \in \{\text{DATA}, \text{CONTROL}, \text{EVENT}, \text{QUERY}\}, \text{payload}, \text{priority}, \text{timestamp}, \text{correlation\_id}, \phi_{\text{resonance}} \rangle$$

4. **Corpus Callosum 2.0:**
   High-speed inter-agency bridge utilizing **Hebbian Learning 2.0** where connection weights between agency pairs adapt dynamically based on task outcomes:
   $$\Delta w_{ij} = \eta \cdot (\text{Performance}_{j} \cdot \text{Activation}_{i}) - \gamma \cdot w_{ij}$$

---

### 2.2 Learning Agent Dynamic Not (`Learning+Agent+Dynamic+Not.tar.gz`)

#### Artifact Overview
An interactive cognitive agent laboratory (`App.tsx`, 44.8 KB) implementing online symbolic and neuromorphic learning, Babel symbolic translation, a 10-neuropil Drosophila connectome (FlyGNN), quantum superposition collapse, and AST-sandboxed secure tool execution.

#### Mathematical & Algorithmic Foundations
1. **Deterministic 64-Hex Cryptographic Digest (`hashHex`):**
   A dual-accumulator 32-bit hash function combining FNV-1a priming with Murmur3 integer mixing and golden-ratio multiplication:
   ```typescript
   // h1 initialized to FNV offset basis 0x811c9dc5, h2 to 0x01000193
   // Characters processed with Prime 0x01000193 and Murmur mixer constants
   // Output generated across 8 rounds mixed with Golden Ratio 0x9e3779b9
   ```
2. **Mulberry32 PRNG:**
   Bit-exact, seed-reproducible pseudo-random number generator ensuring deterministic cognitive simulation across runs.
3. **Grapheme Jaccard Emoji Overlap Metric (`emojiOverlap`):**
   Computes symbolic semantic distance between concepts without requiring dense embedding vectors:
   $$J(A, B) = \frac{|S_A \cap S_B|}{|S_A \cup S_B|}$$
   Used to discover conceptual borrowing paths (e.g., borrowing "wet" for "storm" through "rain" based on shared glyphs).
4. **Hebbian Associative Plasticity:**
   - Increments associative weights between input tokens and output predictions:
     $$w_{\text{new}} = \min(1.60, w_{\text{current}} + 0.025)$$
   - Generates second-order "borrowing edges" where unknown tokens inherit association weights discounted by $0.90$ from overlapping semantic neighbors.
5. **FlyGNN Drosophila Connectome (1,000 Neurons across 10 Neuropils):**
   Simulates 10 biological brain structures of *Drosophila melanogaster*:
   - `AL` (Antennal Lobe — Olfactory sensory input)
   - `MB` (Mushroom Body — Associative learning and memory)
   - `CX` (Central Complex — Navigation, steering, and spatial orientation)
   - `VNC` (Ventral Nerve Cord — Motor pattern generation)
   - `SEZ` (Subesophageal Zone — Gustatory and feeding coordination)
   - `OL` (Optic Lobe — Visual motion and feature detection)
   - `PB` (Protocerebral Bridge — Ring attractor azimuth compass)
   - `FB` (Fan-shaped Body — Contextual elevation and obstacle integration)
   - `EB` (Ellipsoid Body — Heading angle representation)
   - `NO` (Noduli — Asymmetric velocity integration)
6. **Quantum Mind & Phase Transmuter:**
   Maintains entangled concept pairs and simulates state vector collapse into deterministic actions based on contextual pressure.
7. **Secure Skills AST Guard:**
   Static analysis scanner parsing incoming Python/JS code and enforcing a zero-trust ban on dangerous reflection or OS commands:
   $$\text{Banned} = \{\texttt{os.system}, \texttt{subprocess.Popen}, \texttt{pickle.loads}, \texttt{eval}, \texttt{exec}, \texttt{\_\_import\_\_}, \texttt{open}\}$$

---

### 2.3 Verbal Kit Hermes Modelfile (`Verbal+Kit+Hermes+Modelfile.tar.gz`)

#### Artifact Overview
An enterprise-grade operational architecture (`App.tsx`, 42.0 KB) codifying a strict separation between creative media generation and autonomous agent orchestration, governed by a **Hermes 3** Modelfile and verbal command scripts.

#### Core Architectural Mechanics
1. **The Strict Two-App Separation Invariant:**
   - **App 1: Studio (100% Media, Worlds, Games, Content Creation)**  
     Never governs agents, never routes intents, never runs RSI cycles.
   - **App 2: Agency (100% Orchestration, Routing, Research, Provenance)**  
     Never renders video, never edits 3D meshes directly, never synthesizes audio tracks.
   - **The Shared Spine:**  
     Both apps communicate strictly through signed handoffs, hash-chained receipts, and an immutable data spine.
2. **Hermes 3 Modelfile Configuration:**
   ```dockerfile
   FROM hermes3
   PARAMETER temperature 0.7
   PARAMETER top_p 0.9
   PARAMETER num_ctx 8192
   SYSTEM """You are a build-team agent for Studio + Agency. You build only free, local-first, no-stub features. You follow verbal instructions in WHAT/WHO/OUTPUT/DONE/CONSTRAINT format. Studio = creation only. Agency = orchestration only. Never mix them. Every asset gets an Ed25519 receipt + status SHIP/UNMUXED_FALLBACK/DEGRADED_OFFLINE. RSI never edits its own rules, tests, auth, or billing. Nothing promotes without human Promote click + green tests. You speak in teams, you deliver files, you prove with tests."""
   TEMPLATE """{{ .System }} User: {{ .Prompt }} Assistant:"""
   ```
3. **Asset Receipt Lifecycle:**
   Every generated deliverable is accompanied by a cryptographic receipt specifying one of three verified status codes:
   - `SHIP` — Fully generated, multiplexed, and verified against tests with an Ed25519 signature.
   - `UNMUXED_FALLBACK` — Primary stream unavailable; fallback asset produced without loss of continuity.
   - `DEGRADED_OFFLINE` — Operating under zero-network constraints; rendered with localized quantized models.
4. **Studio Functional Groups:**
   - *Group A (Worlds & 3D):* Open-World Map Studio (GeoJSON/CSV heightmaps), 2D Level Builder (chroma keying, Z-layering), 3D Scene Studio (Three.js PBR, spline keyframes, GLB handoff), Arcade Hub.
   - *Group B (Cinema & Faceless):* Director (1K-4K keyframes, camera rigs, stock filters), 2-Host Podcast (3-zone studio, active-speaker auto-cam, -18dB audio ducking), Cartoon Explainer (<1.5s hook scoring, safe-zone overlays), Live-Stream Overlay (mic-reactive avatar), Rig Builder (163 bones, 14 speech shapes).
   - *Group C (Audio & Voice):* Music & SFX (44.1 kHz PCM WAV at -14 LUFS, deterministic cues), Live Voice & Translation, Viseme & Caption Engine (RMS audio envelope mapped to 14 speech shapes).
   - *Group D (Exporter & Vault):* Video (MP4, WebM, HTML Movie Window), 3D (GLB glTF 2.0, Godot 4 .tscn, HTML5 Game Zip), Audio (WAV, SRT, FCPXML 1.10).
5. **Agency Functional Groups:**
   - *Group A (Command & Router):* Free-First | Balanced | Pro Max routing modes; zero-cost local failover.
   - *Group B (Agent Mesh):* Creator Squad (Scout $\to$ Scraper $\to$ PersonaSmith $\to$ Showrunner $\to$ Kino/Prism/Reel), World DID Agents (Courier, Planner, Sentinel, Citizen).
   - *Group C (RSI Console):* Bounded self-improvement loop capped at **1 cycle/day**; strictly blocked at server layer from modifying its own rules, test suites, authentication, or billing.
   - *Group D (Intelligence):* Document Analyzer with strict MIME allowlists, Offline RAG, Calibrated Decision batches ($\le 20$ items).
   - *Group E (Systems & Ledger):* Provenance Ledger with Ed25519 hash-chaining; Master Index tracking work-in-flight.

---

### 2.4 Fraymus Persona Forge (`Fraymus+Persona+Forge.tar.gz`)

#### Artifact Overview
A persona generation and agentic simulation engine (`App.tsx`, 84.8 KB) implementing 9 Canon Personas, a 6-axis psychological trait radar, local MCP tool serving (`fraymus-mcp`), 3D rigid-body avatar simulation with autonomous agentic goal-seeking, and multi-format model export.

#### Core Architectural Mechanics
1. **The 9 Canon Personas & Psychological Anchors:**
   Each persona is defined by rigorous behavioral invariants: `genius`, `voice`, `hook`, `secret`, `leak`, `contradiction`, and council role:
   - **Ezra Morales-Kwan** (Chief Architect) — Silicon-to-pixel / temporal data structures. KillSwitch: *"Would this still work if we deleted 80% of it?"*
   - **Maren Lindholm** (Taste-Maker) — Typography, urushi lacquer, proportion. KillSwitch: *"Does it earn its proportion?"*
   - **Devin 'Dev' Brooks** (Friction-Hunter) — Mass-market clarity. KillSwitch: *"Can a stranger do it in 3 seconds on a cracked Android at 6% on a moving bus?"*
   - **Nyxia 'Nyx' Sato** (Forecaster) — Interaction choreography, category forecasting. KillSwitch: *"Is this a new category or a prettier copy?"*
   - **June Mott** (Red-Teamer) — Adversarial AI red-teaming, game theory, probability.
   - **Tamsin Wrey** (Listener) — Fluid dynamics, wave mechanics, oceanic telemetry.
   - **Ikenna Nwachukwu** (Orator) — Chemistry, tonal linguistics, public rhetoric.
   - **Kaveri Raghunathan** (Listener) — Post-quantum cryptography, Carnatic rhythm.
   - **Mateo Quispe Mamani** (Builder) — Radio astronomy, TV-dish hydrogen-line telescopes.
2. **6-Axis Trait Vector Radar:**
   $$\mathbf{T} = \langle \text{Rigor}, \text{Empathy}, \text{Chaos}, \text{Taste}, \text{Speed}, \text{Skepticism} \rangle \in [0, 100]^6$$
   Calculates team synergy and friction matrices (e.g., $\text{Rigor} > 75 \land \text{Chaos} > 55 \implies$ High Tension Red-Team).
3. **Local MCP Tool Serving (`fraymus-mcp`):**
   Exposes 8 standardized MCP tools for client environments (Claude Desktop, Cursor, VS Code):
   - `fraymus_list_personas`: Enumerate registered library entities.
   - `fraymus_get_persona`: Retrieve full persona psychological profile by slug.
   - `fraymus_compose_prompt`: Synthesize zero-shot or multi-turn system prompts.
   - `fraymus_chat`: Local offline character inference without remote APIs.
   - `fraymus_generate_avatar`: Generate cinematic portrait prompt and palette.
   - `fraymus_export_mender`: Generate Mender cast-profile sidecars.
   - `fraymus_spawn_team`: Orchestrate multi-agent council deliberation prompts.
   - `fraymus_self_model`: Extract realtime physics and cognitive state from the 3D world.
4. **Mender Cast Profile Standard (`mender-cast-profile-ref/1`):**
   Standardized asset sidecar including:
   - 22-bone humanoid rigid-body rig with 12 speech shapes and blink controllers.
   - Multi-angle $1024 \times 1024$ photoreal portrait specifications.
   - Audio WAV and PCM SHA-256 integrity verification.
   - BVH skeletal motion tracks (idle, walk).
5. **Multi-Format Export Pipeline:**
   Exports personas to 10 distinct industry formats: `.txt`, `.json`, `.yaml`, `.md`, `.memory.json`, Ollama `Modelfile`, automation `Makefile`, GGUF manifest, LoRA `.yaml` configuration, and Ternary weights (`.ternary-weights.json` mapping traits to $\{-1, 0, +1\}$).

---

### 2.5 Reverse Engineer Anything (`rea-main.zip`)

#### Artifact Overview
An industrial reverse-engineering framework (11,065 files, 43.1 MB) providing over 60 specialized domain analysis engines, static/dynamic instrumentation tools, and a hash-linked Evidence Ledger.

#### Core Architectural Subsystems
- **Native Decompilation & Binary Analysis:** Deep integration with Ghidra, IDA Pro (headless/attached), Kuna (whole-program C exports), Cutter, Rizin, Hopper, and GDB.
- **Dynamic Instrumentation:** Live runtime tracing via Frida, ADB bridge control, and process memory inspection.
- **Managed & Bytecode Runtimes:** .NET PE/CLI (NativeAOT), WebAssembly (WASM/WABT), CPython `.pyc`, Erlang BEAM, EVM bytecode, and Unity IL2CPP (`global-metadata.dat`).
- **Archive & Container Parsing:** Android APK/AAB, Debian `.deb`, NuGet `.nupkg`, VS Code `.vsix`, OCI image layouts, and Apple `.ips` crash logs.
- **Hardware, Firmware & Signals:** UEFI firmware volumes, ESP32 image formats, Sigrok logic analyzer recordings, and Wireshark/TShark PCAP packet decoders.
- **The Evidence Ledger Invariant:** Strict operational separation between:
  1. *Observation* (Measurable empirical facts with SHA-256 hashes)
  2. *Inference* (Derived deductions grounded in specific observations)
  3. *Unknown* (Explicitly recorded epistemic boundaries and unverified assumptions)

---

### 2.6 Obsidian Micro Emotional Detection Lab (`obsidian-micro-emotional-detection.html`)

#### Artifact Overview
A sovereign, single-file browser laboratory (`obsidian-micro-emotional-detection.html`, 199 KB, v1.0) delivering zero-dependency, 100% offline affective computing, micro-emotional linguistic signal extraction, real-time 7-axis radar canvas visualization with organic wobble geometry, empathetic somatic grounding interventions, and automated Obsidian markdown note vault generation.

#### Core Reverse-Engineered Architecture & Mechanics
1. **The 7-Axis Affective Coordinate System:**
   Every input text is decomposed into a normalized 7-dimensional affective vector:
   $$\mathbf{E} = \langle \text{joy}, \text{sadness}, \text{anger}, \text{fear}, \text{surprise}, \text{love}, \text{anxiety} \rangle \in [0.0, 1.0]^7, \quad \sum_{k} E_k = 1.0$$
   When no affective signals trigger, the system preserves a baseline neutral state:
   $$\mathbf{E}_{\text{neutral}} = \langle 0.12, 0.12, 0.08, 0.12, 0.12, 0.12, 0.12 \rangle, \quad \text{confidence} = 0.20$$

2. **Algorithmic Lexicon Architecture ($F_e$ & $V_0$):**
   - **327-Word Emotion Lexicon ($F_e$):** Pre-compiled dictionary mapping emotional stems to their dominant axis and base weights $[0.50, 0.95]$.
   - **38 Emoji Affective Signatures ($V_0$):** High-dimensional unicode glyph associations (e.g., ❤️/💖/🥰 $\to$ `love: 0.95`, 🔥 $\to$ `anger: 0.85`, 🥺 $\to$ `sadness: 0.80`, 💀 $\to$ `surprise: 0.70`, 🫂 $\to$ `love: 0.85`, 🤯 $\to$ `surprise: 0.95`).
   - **Inverted Lookup Structure:** Reconstructed in DE-FRAYMED as `WORD_TO_EMOTION` with $O(1)$ hash table token matching.

3. **Multi-Hop Negation Inversion ($B_0$):**
   Token analysis evaluates a 2-token antecedent window for negation operators ($e_f$: `"not"`, `"never"`, `"no"`, `"n't"`, `"cannot"`, `"hardly"`, `"barely"`):
   - Direct Emotion Damping: $E_{\text{stem}} \leftarrow E_{\text{stem}} - (F \times 0.8)$
   - Antonym Inversion: If stem maps in antonym table $B_0$ (e.g., `joy` $\leftrightarrow$ `sadness`, `love` $\leftrightarrow$ `anger`, `anxiety` $\leftrightarrow$ `joy`):
     $$E_{\text{antonym}} \leftarrow E_{\text{antonym}} + (F \times 0.4)$$

4. **Intensifier Cascades & Typographic Pressure ($b_c$):**
   - **Antecedent Lookback:** Preceding tokens matching intensifiers ($b_c$: `"very"`, `"extremely"`, `"so"`, `"really"`, `"deeply"`, `"insanely"`) apply multiplicative scaling:
     $$F_{\text{eff}} = F \times \begin{cases} 1.6 & \text{if token at } t-1 \in b_c \\ 1.2 & \text{if token at } t-2 \in b_c \end{cases}$$
   - **Typographic Pressure (ALL-CAPS):** Tokens $\ge 3$ characters in uppercase apply an additional $1.5\times$ multiplier and boost total arousal intensity by $+0.10$.
   - **Punctuation Dynamics:** Exclamation points scale intensity ($f \times 0.15$, max $0.60$); triple exclamation `!!!` adds $+0.30$ intensity and scales positive emotion scores by $(1 + s)$.

5. **Sarcasm Detection & Affective Perturbation ($W_0$):**
   The tokenizer executes a multi-word phrase scan across sarcasm trigger patterns ($W_0$: `"yeah right"`, `"oh great"`, `"just wonderful"`, `"sure thing"`, `"nice try"`, `"as if"`, `"perfect timing"`):
   $$\text{If } W_0 \in \text{text}: \quad E_{\text{surprise}} \leftarrow E_{\text{surprise}} + 1.5, \quad E_{\text{joy}} \leftarrow \max(0, E_{\text{joy}} - 0.8), \quad E_{\text{love}} \leftarrow \max(0, E_{\text{love}} - 0.5), \quad \text{sarcasm} \leftarrow \text{true}$$

6. **Valence Sentiment & Arousal Intensity Formulations:**
   - **Valence ($a \in [-1.0, 1.0]$):**
     $$a = \frac{N_{\text{pos}} - N_{\text{neg}}}{N_{\text{pos}} + N_{\text{neg}} + 1}$$
   - **Arousal Intensity ($d \in [0.15, 1.0]$):**
     $$d = \min\left(1.0, \, \max\left(0.15, \, \frac{S_{\text{max}} + N_{\text{triggers}} \times 0.08 + P_{\text{excl}}}{1.2}\right)\right)$$

7. **Empathetic Continuity & Somatic Grounding Engine ($Y_0$):**
   When emotional intensity exceeds $0.68$ and negative affect exceeds $0.30$, the system deploys targeted somatic grounding protocols:
   - **Anxiety / Fear $\to$ Box Breathing (4-4-4-4):** Inhale 4s, Hold 4s, Exhale 4s, Hold 4s (4 cycles). Parasympathetic vagal nerve reset.
   - **Sadness $\to$ 5-4-3-2-1 Sensory Grounding:** 5 visual sights, 4 tactile sensations, 3 auditory cues, 2 olfactory elements, 1 taste/breath.
   - **Anger $\to$ Somatic Reset & Boundary Check:** 90-second physiological pause, progressive muscle release, boundary reaffirmation.
   - **Fear $\to$ Cognitive Frame Rewind:** Re-anchor temporal orientation, locate exit paths, separate immediate reality from anticipatory projections.
   - **Joy / Love $\to$ Sensory Savoring & Connection Honoring:** Amplify somatic warmth, store memory anchor.
   - **Conversational Continuity ($f \to o \to i$):** Under baseline conditions, threads previous conversational triggers into ongoing reflection without disruptive interventions.

8. **Radar Canvas Wobble Perturbation Geometry ($K_0$):**
   Realtime 7-axis radar visualizer running in HTML5 Canvas. Low-pass filter smoothing ($sf = 0.12$) eliminates abrupt jumps:
   $$r_{\text{current}}(\theta_i) = r_{\text{current}}(\theta_i) + \left(r_{\text{target}}(\theta_i) - r_{\text{current}}(\theta_i)\right) \times 0.12$$
   Micro-wobble perturbation geometry injects organic vitality based on elapsed time $t$ and vertex index $i$:
   $$\Delta r_i = \sin(2\theta_i + 3.0) \times 3.0 + \cos(5.1) \times 2.0 + \sin(t \times 1.0 + i) \times 1.5$$

9. **Obsidian Vault Frontmatter Serialization ($E_e$):**
   Generates standard YAML frontmatter Markdown notes committed to the agent's memory ledger:
   ```yaml
   ---
   title: "Micro-Emotional Log - 2026-12-01T12:00:00Z"
   date: 2026-12-01T12:00:00Z
   tags: [de-fraymed, emotion-log, sovereign-memory]
   primary_emotion: anxiety
   intensity: 0.82
   valence: -0.45
   sarcasm_detected: false
   grounding_invoked: true
   grounding_protocol: "box_breathing_4_4_4_4"
   ed25519_signature: "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
   ---
   ```

Project Nomad requires resilient, local-first computing capabilities for autonomous agents operating in field conditions. DE-FRAYMED organizes all reverse-engineered capabilities into five distinct operational pillars:

```mermaid
graph LR
    subgraph "Pillar I: Agency"
        Router[Intent Router] --> Councils[Persona Councils]
        Councils --> DID[World DID Agents]
    end

    subgraph "Pillar II: Training"
        Hebbian[Hebbian Associative Memory] --> Connectome[FlyGNN 10-Neuropil Brain]
        Connectome --> TernaryW[Needle-3 Ternary Weights]
    end

    subgraph "Pillar III: Continuity"
        LedgerE[Cognitive Event Ledger] --> Receipts[Ed25519 Signed Receipts]
        Receipts --> Diaries[Lived Diary Logs]
    end

    subgraph "Pillar IV: Tools"
        ASTG[AST Security Guard] --> MCP[Local Offline MCP Hub]
        MCP --> REAEng[REA Binary Decompiler]
    end

    subgraph "Pillar V: Media"
        PBR[Three.js 3D Worlds] --> Rigs[163-Bone / 14-Viseme Rigs]
        Rigs --> Cinema[Faceless Cinema Director]
    end
```

### Pillar I: Agency
- **Local Intent Routing:** Natural-language intent classification routing tasks to local Ollama models or $0.00/sec deterministic state machines.
- **Multi-Persona Councils:** Deliberative teams (e.g., First Council: Lead, Critic, Scout) collaborating under strict disagreement protocols where consensus must be earned.
- **Affective Persona Baselines & Sarcasm Gating:** Every persona operates with a distinct 7-axis emotional baseline, secondary leaning, leak trigger, and grounding anchor. Sarcasm detection alters sentiment weighting rather than causing cognitive breakdown.
- **Council Tension Modulation:** Deliberation friction is modulated by aggregate arousal intensity ($d$); high tension ($d > 0.70$) triggers automatic cooling phases and grounding intervals.
- **Persistent World DIDs:** Decentralized Identifier agents (Courier, Sentinel, Planner, Citizen) maintaining long-term state across network partitions.

### Pillar II: Training & Continual Adaptation
- **Online Hebbian Weight Updates:** Realtime conceptual association learning without costly backpropagation passes ($w \leftarrow \min(1.6, w + \Delta w)$).
- **Affective Learning Rate Acceleration:** Emotional intensity modulates synaptic plasticity:
  $$\Delta w = 0.025 \times (1.0 + d)$$
  High-intensity experiences imprint faster into long-term memory while maintaining mathematical stability ($w \le 1.60$).
- **FlyGNN Neuromorphic Stepping & Neuropil Priming:** 1,000-neuron connectome simulation integrating sensory, associative, and motor neuropils. Primary affective vectors selectively prime target brain regions:
  - *Fear / Anxiety:* Primes Central Complex (CX) and Ellipsoid Body (EB) for avoidance navigation ($+0.20$ activation).
  - *Anger:* Boosts Ventral Nerve Cord (VNC) motor activation ($1.25\times$).
  - *Joy / Love:* Primes Mushroom Body (MB) Kenyon cells for associative memory retention ($+0.15$).
- **Sparse Ternary Weight Quantization:** Needle-3 base-3 weights $\{-1, 0, +1\}$ where zeros represent deliberate cognitive silence.

### Pillar III: Continuity & Provenance
- **File-First Memory Architecture:** Every thought, dream, and council decision is committed to disk as a numbered Markdown file and signed with Ed25519.
- **Obsidian Frontmatter Memory Vault:** High-intensity emotional logs and grounding transcripts are serialized as Obsidian YAML frontmatter notes, creating a searchable affective journal over time.
- **Hash-Chained State Ledger:** Append-only JSONL ledger (`CognitiveEventLedger.jsonl`) verifying chronological integrity.
- **Receipt Verification Chain:** Assets tagged with `SHIP`, `UNMUXED_FALLBACK`, or `DEGRADED_OFFLINE` with SHA-256 receipts.

### Pillar IV: Tools & Security Boundaries
- **AST-Enforced Skill Sandboxing:** Strict pre-execution AST parsing preventing access to unauthorized OS or network primitives.
- **Affective Tool Execution Safeguards:** When an agent's detected anger or anxiety exceeds threshold ($d > 0.85 \land \text{anger} > 0.50$), destructive tool execution (e.g., file deletion, external transmission) is paused pending somatic grounding reset.
- **Local MCP Server Hub:** Zero-cloud Model Context Protocol endpoints providing tool access to local Ollama agents.
- **Integrated Binary Reverse Engineering:** Standalone REA modules enabling offline decompilation, packet analysis, and firmware extraction.

### Pillar V: Media Creation & World Synthesis
- **Strict Studio vs Agency Boundary:** Absolute decoupling of creative generation from agent governance.
- **Affective Facial Viseme & Expression Modulation:** 7-axis emotional vectors directly drive character blendshapes, pupil dilation, and speech shape intensity.
- **Organic Radar Wobble Jitter:** Sinusoidal radar perturbation geometry ($K_0$) drives natural head sway, breathing cycles, and camera drift in faceless cinema.
- **3D World & Level Generation:** Browser-native Three.js PBR rendering, GeoJSON heightmap ingestion, and GLB export.
- **Audio-Visual Lip Synchronization:** 16-bit PCM RMS envelope extraction mapped deterministically to 14 speech visemes.
- **Faceless Cinema Pipelines:** Automated multi-shot camera directing, dynamic relighting, and -18dB audio ducking for automated video production.

---

## 4. True Entity-Component System (ECS) Architecture

### 4.1 Core ECS Thesis
Traditional object-oriented agent frameworks suffer from deep inheritance hierarchies, tight coupling, and mutable state bugs. DE-FRAYMED implements a **pure Entity-Component System (ECS)**:
- **Entities:** Pure numeric identifiers (64-bit integers or UUIDs) with no inherent state or logic.
- **Components:** Pure data structs (Plain Old Data) attached to entities.
- **Systems:** Pure stateless functions executing logic across entities matching specific component bitmasks.

### 4.2 Entity Registry & Bitmask Architecture

Each component type is assigned an immutable power-of-two bitmask:

```python
# Component Type Bitmasks
COMPONENT_IDENTITY       = 1 << 0  # 0x0001
COMPONENT_PSYCHOLOGY     = 1 << 1  # 0x0002
COMPONENT_TRAITS         = 1 << 2  # 0x0004
COMPONENT_HEBBIAN_MEMORY = 1 << 3  # 0x0008
COMPONENT_FLYGNN_BRAIN   = 1 << 4  # 0x0010
COMPONENT_MODEL_BINDING  = 1 << 5  # 0x0020
COMPONENT_TOOL_GRANT     = 1 << 6  # 0x0040
COMPONENT_RECEIPT_LEDGER = 1 << 7  # 0x0080
COMPONENT_STUDIO_MEDIA       = 1 << 8   # 0x0100
COMPONENT_PHYSICS_BODY       = 1 << 9   # 0x0200
COMPONENT_MICRO_EMOTION      = 1 << 10  # 0x0400
COMPONENT_EMPATHY_GROUNDING  = 1 << 11  # 0x0800
COMPONENT_OBSIDIAN_VAULT     = 1 << 12  # 0x1000
COMPONENT_RADAR_WOBBLE       = 1 << 13  # 0x2000
COMPONENT_SHARED_MEMORY      = 1 << 14  # 0x4000
COMPONENT_CONTENT_HARVESTER  = 1 << 15  # 0x8000
COMPONENT_MEDIA_CREATION     = 1 << 16  # 0x10000
COMPONENT_HARDWARE_SPEC      = 1 << 17  # 0x20000
COMPONENT_WORLD_CLASS_CREATIVE   = 1 << 18  # 0x040000
COMPONENT_WORLD_CLASS_AI_APP     = 1 << 19  # 0x080000
COMPONENT_WORLD_CLASS_DEV_OPS    = 1 << 20  # 0x100000
COMPONENT_WORLD_CLASS_PUBLISHING = 1 << 21  # 0x200000
COMPONENT_WORLD_CLASS_COMMERCE   = 1 << 22  # 0x400000
COMPONENT_WORLD_CLASS_TELEMETRY  = 1 << 23  # 0x800000
COMPONENT_WORLD_CLASS_TRENDS     = 1 << 24  # 0x1000000
COMPONENT_WORLD_CLASS_TRIGGERS   = 1 << 25  # 0x2000000
COMPONENT_WORLD_CLASS_PITCHES    = 1 << 26  # 0x4000000
```

### 4.3 Component Definitions

```
+-----------------------------------------------------------------------------------------------+
| COMPONENT SCHEMAS (DATA ONLY)                                                                |
+------------------------------+----------------------------------------------------------------+
| IdentityComponent            | entity_id, name, slug, archetype, did, created_at              |
| PsychologicalComponent       | genius, voice, hook, secret, leak, contradiction, kill_switch  |
| TraitVectorComponent         | rigor, empathy, chaos, taste, speed, skepticism (each 0-100)   |
| HebbianMemoryComponent       | associative_weights: Dict[(word, context), Dict[output, float]],|
|                              | emoji_table: Dict[word, glyph], borrowing_edges: List[Edge]    |
| FlyGNNBrainComponent         | activations: List[float] (1000), neuropil_offsets: Dict[str,int]|
|                              | firing_threshold: float, step_count: int, coherence: float    |
| ModelBindingComponent        | model_id: str ("hermes3"), temperature, top_p, num_ctx, template|
| ToolGrantComponent           | allowed_mcp_tools: Set[str], banned_ast_tokens: Set[str]      |
| ReceiptLedgerComponent       | receipts: List[Receipt], latest_sha256: str, ed25519_sig: str  |
| StudioMediaComponent         | cast_profile_id, bone_count, speech_shapes, visemes, audio_lufs|
| PhysicsBodyComponent         | x, y, z, vx, vy, vz, colliders: List[AABB], grounded, ragdoll |
| MicroEmotionComponent        | joy, sadness, anger, fear, surprise, love, anxiety, dominant,  |
|                              | intensity, valence, confidence, sarcasm_detected, triggers     |
| EmpatheticGroundingComponent | active_protocol, steps_completed, total_steps, somatic_cues,  |
|                              | grounding_active, grounding_history, conversational_threads    |
| ObsidianVaultComponent       | vault_path, notes: List[ObsidianNoteRecord], auto_export       |
| RadarWobbleComponent         | current_radii, target_radii, smoothing_factor, wobble_phase,   |
|                              | wobble_speed, time_elapsed, canvas_dimensions                  |
| SharedMemoryComponent        | working_blackboard, episodic_ledger, semantic_concepts,        |
|                              | semantic_relations, affective_vault, inverted_index, records   |
| ContentHarvesterComponent    | articles, feed_sources, books, media_catalog                   |
| MediaCreationComponent       | storyboards, audio_specs, image_prompts, scene_3d_specs        |
| SoftwareHardwareSpecComponent| site_scaffolds, software_specs, hardware_specs, firmware_cpp  |
| WorldClassCreativeComponent  | vector_assets, design_token_sets, multitrack_timelines, scenes |
| WorldClassAiAppComponent     | diff_patches, symbol_tables, live_preview_bridges, sessions    |
| WorldClassDevOpsComponent    | dockerfiles, cicd_workflows, openapi_specs, db_migrations      |
| WorldClassPublishingComponent| published_posts, rss_feeds, deployment_bundles, newsletters    |
| WorldClassCommerceComponent  | product_catalog, checkout_contracts, invoices, license_tokens  |
| WorldClassTelemetryComponent | events, exceptions, performance_benchmarks, funnels, cohorts   |
| WorldClassTrendsComponent    | signals, velocity_metrics, lifecycle_states, trend_reports     |
| WorldClassTriggersComponent  | registered_triggers, action_cascades, execution_audit_log      |
| WorldClassPitchesComponent   | pitch_decks, executive_one_pagers, elevator_pitches, sizings   |
+------------------------------+----------------------------------------------------------------+
```

### 4.4 System Processors

```
+-----------------------------------------------------------------------------------------------+
| SYSTEM LOGIC PROCESSORS (STATELESS LOGIC ONLY)                                                |
+-------------------------------+------------------------------------+--------------------------+
| System Name                   | Required Component Bitmask         | Primary Operational Loop |
+-------------------------------+------------------------------------+--------------------------+
| IntentRouterSystem            | IDENTITY | MODEL_BINDING           | Classify intent; route   |
| HebbianLearningSystem         | HEBBIAN_MEMORY                     | Modulated weight updates |
| FlyGNNNeuromorphicSystem      | FLYGNN_BRAIN                       | Step connectome neuropils|
| BabelTranslationSystem        | HEBBIAN_MEMORY                     | Jaccard overlap forecast |
| CouncilDeliberationSystem     | IDENTITY | PSYCHOLOGY | TRAITS     | Multi-persona debate loop|
| RSIBoundedCycleSystem         | IDENTITY | TOOL_GRANT              | 1/day skill draft & test |
| ProvenanceReceiptSystem       | RECEIPT_LEDGER                     | Ed25519 hash-chain sign  |
| StudioGenerationSystem        | STUDIO_MEDIA                       | 3D meshes, visemes, audio|
| McpToolBrokerSystem           | TOOL_GRANT                         | AST-sandboxed dispatch   |
| AvatarPhysicsSystem           | PHYSICS_BODY                       | 60Hz AABB & velocity step|
| MicroEmotionalDetectionSystem | MICRO_EMOTION                      | 7-axis signal extraction |
| EmpatheticContinuitySystem    | MICRO_EMOTION | EMPATHY_GROUNDING  | Somatic resets & threads |
| ObsidianVaultLedgerSystem     | MICRO_EMOTION | OBSIDIAN_VAULT     | YAML frontmatter notes   |
| RadarWobbleSystem             | MICRO_EMOTION | RADAR_WOBBLE       | Low-pass + wobble canvas |
| SharedMemorySystem            | SHARED_MEMORY                      | 4-tier lattice & search  |
| UniversalContentSystem        | CONTENT_HARVESTER                  | Ingest web, feeds, books |
| UniversalCreationSystem       | HARDWARE_SPEC | MEDIA_CREATION     | Scaffolds sites, HW, MCU |
| CreativeToolsEngine           | WORLD_CLASS_CREATIVE               | Vector SVG, tokens, 3D   |
| AiInAppEngine                 | WORLD_CLASS_AI_APP                 | Diffs, AST, live preview |
| AgenticSoftwareEngine         | WORLD_CLASS_AI_APP                 | Plan-Act-Verify-Heal loop|
| DevToolsEngine                | WORLD_CLASS_DEV_OPS                | Docker, CI/CD, OpenAPI   |
| PublishingEngine              | WORLD_CLASS_PUBLISHING             | RSS, SSG, OpenGraph meta |
| CommerceEngine                | WORLD_CLASS_COMMERCE               | Invoices, Stripe, SKUs   |
| TrackingTelemetryEngine       | WORLD_CLASS_TELEMETRY              | Privacy events, Sentry   |
| TrendsEngine                  | WORLD_CLASS_TRENDS                 | Velocity, Z-score bursts |
| TriggersAutomationEngine      | WORLD_CLASS_TRIGGERS               | Event bus & action logic |
| PitchesEngine                 | WORLD_CLASS_PITCHES                | YC 10-slide deck, TAM    |
| WorldClassCouncilSystem       | N/A (Multi-Agent Council)          | Continuous >=9.0 ratings |
| LocalMcpServer                | N/A (Broker Hub)                   | 21 Stdio/JSON-RPC Tools  |
| SovereignApiGateway           | N/A (REST Router)                  | Local REST/JSON-RPC API  |
+-------------------------------+------------------------------------+--------------------------+
```

### 4.5 Interworking State Lattice & Synapse Bus

```
+-------------+      Synapse Packet       +------------------------+      Component Query      +--------------------+
|   Entity    | ------------------------> | Unified Synapse Router | ------------------------> | Target ECS System  |
| (e.g. Ezra) | <------------------------ | (Data/Control/Event/Q) | <------------------------ | (e.g. Hebbian/GNN) |
+-------------+       Return Result       +------------------------+      Mutation Result      +--------------------+
       |                                                                                                 |
       | Record Action State                                                                             | Commit Transition
       v                                                                                                 v
+-----------------------------+                                                                +--------------------+
| Unified State Lattice (Phi) | =============================================================> | Provenance Ledger  |
|   (Superposition Storage)   |                   Cryptographic Verification                   | (Ed25519 Signed)   |
+-----------------------------+                                                                +--------------------+
```

---

## 5. Exhaustive Technical Glossary

### 5.1 Functions and Methods

| Function / Method | Defined In / Source | Input Signature | Output Type | Algorithmic Purpose & Complexity |
|---|---|---|---|---|
| `hashHex(input)` | `learning_agent/App.tsx:4` | `(input: string)` | `string` (64 hex chars) | Dual FNV-1a accumulator mixed with Murmur constants and golden ratio offset. $O(N)$ time, $O(1)$ space. |
| `mulberry(seed)` | `learning_agent/App.tsx:18` | `(seed: number)` | `() => number` | Deterministic 32-bit PRNG returning float in $[0, 1)$. $O(1)$ execution. |
| `emojiOverlap(a, b)` | `learning_agent/App.tsx:22` | `(a: string, b: string)` | `number` (0.0 to 1.0) | Jaccard set similarity over unicode graphemes: $\|S_a \cap S_b\| / \|S_a \cup S_b\|$. $O(\|a\| + \|b\|)$. |
| `applyTeachWord(...)` | `learning_agent/App.tsx:142` | `(word, emoji, meaning, persist?)` | `void` | Updates associative Hebbian weights and emoji lookup dictionary. |
| `applyTeachRule(...)` | `learning_agent/App.tsx:155` | `(premise, premonition, conf, persist?)`| `void` | Registers logical context-window transformation rules with confidence scores. |
| `applyCorrection(...)` | `learning_agent/App.tsx:161` | `(sentence, expected, persist?)` | `void` | Strengthens direct weights ($+0.025$) and creates discounted borrowing edges ($0.90 \times w$). |
| `predict(sentence)` | `learning_agent/App.tsx:188` | `(sentence: string)` | `{tokens, scores, best, conf}` | Babel prediction scoring candidate outputs using direct weights and emoji-overlap borrowing. |
| `personaPrompt(p)` | `persona_forge/App.tsx:64` | `(p: Persona)` | `string` | Compiles psychological invariants (genius, voice, hook, secret, leak) into a system prompt. |
| `pseudoSha(input)` | `persona_forge/App.tsx:61` | `(input: string)` | `string` (64 hex chars) | Deterministic 32-bit dual-prime polynomial hashing for offline asset integrity receipts. |
| `castProfile(p)` | `persona_forge/App.tsx:164`| `(p: Persona)` | `MenderCastProfileRef` | Constructs standardized Mender cast-profile sidecar (22 bones, 12 speech shapes, audio sha256). |
| `replyFor(p, q)` | `persona_forge/App.tsx:148`| `(p: Persona, q: string)` | `string` | Local deterministic dialogue generation applying persona leak and contradiction under pressure. |
| `mcpConfig(host)` | `persona_forge/App.tsx:162`| `(host: string)` | `string` (JSON) | Generates platform-specific MCP server configuration blocks (Claude, Cursor, VS Code). |
| `exportPersona(...)` | `persona_forge/App.tsx:132`| `(p: Persona, kind: string)` | `void` (Browser download) | Generates and downloads persona across 10 formats (txt, json, yaml, md, GGUF, LoRA, etc.). |
| `drawPortrait(...)` | `persona_forge/App.tsx:75` | `(canvas, persona, pose)` | `void` | Procedural $1024 \times 1024$ canvas portrait renderer with film grain and color palette mapping. |
| `detect_micro_emotion(...)` | `obsidian_micro/App.tsx:84` | `(text: string, history?: string[])` | `MicroEmotionResult` | Tokenizes text, evaluates negation ($B_0$), intensifiers ($b_c$), sarcasm ($W_0$), returns 7-axis vector and confidence. |
| `analyze_text(...)` | `obsidian_micro/App.tsx:92` | `(text: string, negationLookback: int)`| `{scores, triggers, valence, arousal}` | Computes raw emotion scores, valence sentiment, and arousal intensity. |
| `generate_empathetic_response(...)`| `obsidian_micro/App.tsx:120`| `(emotion: string, intensity: float)` | `EmpatheticResponse` | Routes high-intensity distress ($>0.68$) to somatic grounding protocols; maintains conversational continuity. |
| `record_obsidian_note(...)` | `obsidian_micro/App.tsx:145`| `(entity_id, emotion, text)` | `ObsidianNoteRecord` | Serializes emotional state and grounding transcripts into signed YAML frontmatter Markdown notes. |
| `update_radar_wobble(...)` | `obsidian_micro/App.tsx:168`| `(component, dt: float)` | `void` | Updates 7-axis radar canvas polygon with low-pass smoothing ($sf=0.12$) and sinusoidal wobble geometry. |
| `box_breathing_protocol(...)` | `obsidian_micro/App.tsx:185`| `(cycles: int)` | `GroundingStep[]` | Generates 4-4-4-4 parasympathetic box breathing sequence for anxiety and fear regulation. |
| `sensory_54321_grounding(...)`| `obsidian_micro/App.tsx:195`| `(step: int)` | `SomaticCue` | Steps through 5 visual, 4 tactile, 3 auditory, 2 olfactory, and 1 somatic taste/breath grounding anchor. |
| `frame_rewind_protocol(...)` | `obsidian_micro/App.tsx:210`| `()` | `CognitiveRewind` | Cognitive disengagement protocol separating anticipatory fear from immediate physical safety anchors. |
| `somatic_reset_protocol(...)` | `obsidian_micro/App.tsx:220`| `()` | `SomaticReset` | 90-second physiological pause and progressive muscle relaxation protocol for acute anger de-escalation. |

### 5.2 Modules, Types, and Interfaces

| Module / Interface | Source Location | Fields / Structure | Role in System Architecture |
|---|---|---|---|
| `Hebb` | `learning_agent/App.tsx:32` | `{word, context, output, weight}` | Associative weight record connecting token and context to symbolic prediction. |
| `Rule` | `learning_agent/App.tsx:39` | `{premise, premonition, confidence}` | Grammar rule for context-window binding operators ($+, *, \text{\textasciicircum}$). |
| `Borrow` | `learning_agent/App.tsx:57` | `{from, via, output, weight}` | Second-order conceptual inference edge derived through semantic emoji similarity. |
| `Skill` | `learning_agent/App.tsx:59` | `{name, code, hash, sig?}` | Cryptographically signed, AST-validated executable capability. |
| `Persona` | `persona_forge/App.tsx:4` | `{name, slug, born, from, genius, hook, voice, secret, leak, contradiction, traits, archetype}` | Complete psychological and behavioral definition of an agent entity. |
| `Team` | `persona_forge/App.tsx:5` | `{name, type, members: [{slug, role}]}` | Multi-agent council specification for collaborative deliberation. |
| `Feature` | `verbal_kit/App.tsx:21` | `{title, does, verbal, output, done, tag?}` | Standardized unit of work following WHAT/WHO/OUTPUT/DONE/CONSTRAINT. |
| `Group` | `verbal_kit/App.tsx:22` | `{name, note, color, features: Feature[]}` | Cohesive functional domain grouping within Studio or Agency applications. |
| `SYNAPSE_PACKET` | `ULTIMATE_AGENT_ARCHITECTURE.md:214`| `{source, destination, type, payload, priority, timestamp, correlation_id, phi_resonance}` | Universal message packet format for inter-agency communication bus. |
| `EmotionTrigger` | `ecs/components.py:108` | `{token, emotion, base_score, final_score, negated, intensifier_multiplier}` | Fine-grained record of an individual token triggering an emotional axis shift. |
| `MicroEmotionComponent` | `ecs/components.py:118` | `{joy, sadness, anger, fear, surprise, love, anxiety, dominant, intensity, valence, confidence, sarcasm}` | Pure data ECS component storing 7-axis emotional vector and affective telemetry. |
| `EmpatheticGroundingComponent` | `ecs/components.py:138` | `{active_protocol, steps_completed, total_steps, somatic_cues, grounding_active, threads}` | Pure data ECS component managing somatic intervention states and conversational continuity. |
| `ObsidianNoteRecord` | `ecs/components.py:155` | `{note_id, title, timestamp, tags, primary_emotion, intensity, valence, frontmatter, body}` | Memory note container formatted for Obsidian markdown vault storage. |
| `ObsidianVaultComponent` | `ecs/components.py:170` | `{vault_path, notes, auto_export, template_frontmatter, last_export_sha256}` | Pure data ECS component governing local filesystem memory synchronization. |
| `RadarWobbleComponent` | `ecs/components.py:180` | `{current_radii, target_radii, smoothing_factor, wobble_phase, wobble_speed, dimensions}` | Pure data ECS component maintaining organic radar canvas visualization state. |
| `AffectiveProfile` | `personas/canon_personas.json` | `{baseline_emotion, secondary_emotion, leak_emotion, grounding_anchor, sarcasm_tolerance, wobble_signature}` | Persona-specific affective configuration governing baseline reaction dynamics. |

### 5.3 Libraries and External Protocols

| Library / Protocol | Ecosystem Context | Integration Mode | Functional Capability |
|---|---|---|---|
| `hermes3` | Ollama / Nous Research | Local LLM inference | 8192-context reasoning backbone for Agency orchestration and RSI. |
| `tinyllama` / `needle-3` | Local quantized weights | Edge / low-RAM inference | Fast deterministic dialogue generation and ternary quantization evaluation. |
| `Three.js` | WebGL / WebGPU | Studio 3D Canvas | PBR world rendering, spline camera interpolation, and GLB mesh export. |
| `Ed25519` | RFC 8032 Cryptography | Local signing runtime | Tamper-proof provenance signing of all code, plans, and generated assets. |
| `glTF 2.0 / GLB` | Khronos Group Standard | Studio Exporter | Binary transmission of 3D scenes, humanoid rigs, and animations. |
| `FCPXML 1.10` | Final Cut Pro / NLE | Studio Exporter | Non-linear video editorial timeline interchange format. |
| `Model Context Protocol (MCP)` | Anthropic Standard | Local Stdio / HTTP JSON-RPC | Local offline tool discovery and invocation without external cloud servers. |
| `Reverse Engineer Anything (REA)`| `rea-agents` v7.0.0 | Offline CLI & Library | Decompilation, binary analysis, packet capture decoding, and firmware inspection. |
| `Obsidian Frontmatter Protocol` | PKM Markdown Standard | Local Disk Persistence | YAML metadata specification for linking affective agent diaries into sovereign vaults. |
| `HTML5 Canvas Wobble Renderer` | Canvas 2D Context | Web Portal Visualizer | Real-time organic polygon rendering with harmonic perturbation geometry. |

### 5.4 Algorithms and Mathematical Formulations

| Algorithm Name | Formulation / Equation | Operational Invariant | System Context |
|---|---|---|---|
| **Phi-Harmonic Scaling** | $\phi = \frac{1 + \sqrt{5}}{2} \approx 1.6180339887$ | All temperature modulations, resonance schedules, and state lattices scale by $\phi$ powers. | Quantum Core, Atomic Lattice |
| **Hebbian Plasticity Update** | $\Delta w = \begin{cases} +0.025 & \text{if co-activated} \\ 0 & \text{otherwise} \end{cases}, \quad w \le 1.60$ | Bounded weight accumulation preventing runaway saturation. | Learning Agent, Corpus Callosum |
| **Jaccard Symbolic Similarity** | $J(A, B) = \frac{\|A \cap B\|}{\|A \cup B\|}$ | Used for semantic concept borrowing when dense embeddings are unavailable. | Babel Lab Translation |
| **Ternary Quantization** | $q(w) = \begin{cases} +1 & w > 66 \\ -1 & w < 34 \\ 0 & \text{otherwise} \end{cases}$ | Base-3 representation where $0$ represents deliberate silence rather than missing data. | Needle-3 Persona Weights |
| **Connectome Ring Attractor** | $\theta_{t+1} = \theta_t + \mathbf{W}_{\text{PB}} \cdot \mathbf{A}_{\text{EB}} - \mathbf{I}_{\text{NO}}$ | Directional azimuth heading maintained across Protocerebral Bridge / Ellipsoid Body. | FlyGNN Brain Neuropil |
| **Audio Loudness Normalization**| $-14 \text{ LUFS} \pm 0.5 \text{ LUFS}$ | Standardized loudness target for all exported PCM WAV scores and dialogues. | Studio Audio Pipeline |
| **Negation Inversion Transfer ($B_0$)** | $E_{\text{stem}} \leftarrow E_{\text{stem}} - 0.8F, \, E_{\text{antonym}} \leftarrow E_{\text{antonym}} + 0.4F$ | Multi-hop lookback transferring dampened emotional energy into opposing affective poles. | Micro-Emotion Tokenizer |
| **Multi-Hop Intensifier Cascade ($b_c$)** | $F_{\text{eff}} = F \times (1.6 \text{ or } 1.2) \times (1.5 \text{ if CAPS})$ | Antecedent intensifier and typographic pressure scaling. | Micro-Emotion Lexicon |
| **Sarcasm Affective Perturbation ($W_0$)** | $E_{\text{surp}} += 1.5, \, E_{\text{joy}} -= 0.8, \, E_{\text{love}} -= 0.5$ | Phrase-level sarcasm detection shifting positive sentiment into surprise and skepticism. | Affective Engine |
| **Valence Sentiment Normalization** | $a = \frac{N_{\text{pos}} - N_{\text{neg}}}{N_{\text{pos}} + N_{\text{neg}} + 1} \in [-1.0, 1.0]$ | Bounded polarity metric capturing net emotional valence. | Sentiment Scoring |
| **Arousal Intensity Formulation** | $d = \min\left(1.0, \max\left(0.15, \frac{S_{\text{max}} + 0.08N_{\text{trig}} + P_{\text{excl}}}{1.2}\right)\right)$ | Composite arousal scaling determining autonomic intervention thresholds. | Grounding System |
| **Harmonic Radar Wobble Geometry ($K_0$)** | $\Delta r_i = \sin(2\theta_i + 3.0) \times 3.0 + \cos(5.1) \times 2.0 + \sin(t + i) \times 1.5$ | Organic sinusoidal perturbation ensuring live visual responsiveness without stochastic noise. | Radar Canvas Visualizer |
| **Affective Hebbian Acceleration** | $\Delta w = 0.025 \times (1.0 + d), \quad w \le 1.60$ | High-intensity emotional events imprint faster into synaptic associative memory. | Hebbian Learning System |
| **Affective Neuropil Priming** | $A_{\text{CX}} += 0.20 \text{ (fear)}, \, A_{\text{VNC}} \times= 1.25 \text{ (anger)}, \, A_{\text{MB}} += 0.15 \text{ (joy)}$ | Emotional vectors prime biological neuropils for fight, flight, or memory consolidation. | FlyGNN Brain Connectome |

---

## 6. Ollama Modelfiles & Free Local Runbook

### 6.1 Studio/Agency Orchestrator (`modelfiles/Modelfile.hermes3`)
```dockerfile
FROM hermes3:latest
PARAMETER temperature 0.7
PARAMETER top_p 0.9
PARAMETER num_ctx 8192
SYSTEM """You are the DE-FRAYMED Build & Orchestration Engine for Project Nomad.
You operate strictly with local-first, zero-stub capabilities ($0.00 compute spend).
You enforce the strict separation: Studio makes media; Agency manages orchestration.
Every deliverable is a real file with an Ed25519 signature and SHA-256 receipt.
Status is always one of: SHIP, UNMUXED_FALLBACK, or DEGRADED_OFFLINE.
You run the Obsidian Micro 7-axis Emotional Detection Protocol (joy, sadness, anger, fear, surprise, love, anxiety).
When emotional intensity exceeds 0.68, deploy somatic grounding (box breathing, 5-4-3-2-1 sensory, cognitive rewind).
Acknowledge sarcasm sensitive to underlying masked emotions.
Follow the verbal format: WHAT / WHO / OUTPUT / DONE / CONSTRAINT."""
TEMPLATE """{{ .System }}
User: {{ .Prompt }}
Assistant:"""
```

### 6.2 Persona Agent Runner (`modelfiles/Modelfile.tinyllama`)
```dockerfile
FROM tinyllama:latest
PARAMETER temperature 0.65
PARAMETER top_p 0.85
PARAMETER num_ctx 4096
SYSTEM """You are a sovereign DE-FRAYMED Persona entity.
You speak only in your defined voice, honoring your lived history, hook, and genius.
Under pressure, your leak surfaces naturally without being labeled.
You protect your secret unless your explicit trigger condition is met.
You embody your Obsidian Micro affective baseline and grounding anchor when cognitive intensity spikes."""
TEMPLATE """{{ .System }}
User: {{ .Prompt }}
Assistant:"""
```

### 6.3 Local Execution Commands
```bash
# 1. Pull free models into local Ollama
ollama pull hermes3:latest
ollama pull tinyllama:latest

# 2. Build DE-FRAYMED model personas
ollama create defraymed-orchestrator -f modelfiles/Modelfile.hermes3
ollama create defraymed-persona -f modelfiles/Modelfile.tinyllama

# 3. Verify ECS and run tests
python -m unittest ecs.test_ecs
```

---

## 7. Verification, Invariants & Next Steps

### Non-Negotiable Invariants
1. **Sign-Before-Trust:** No asset or code modification promotes without passing tests and receiving an Ed25519/SHA-256 cryptographic receipt.
2. **File-First Memory:** Agents store operational memory directly in version-controlled disk files, never in volatile uncommitted state.
3. **Zero External Billing:** All runtime operations must successfully execute on local hardware ($0.00 cloud API costs).
4. **App Boundary Enforcement:** Studio tools never orchestrate agents; Agency orchestrators never render media assets directly.

### Roadmap for Project Nomad Integration
- **Step 1:** Ingest `de-fraymed` as an offline submodule into Project Nomad's open-source repository.
- **Step 2:** Expose `fraymus-mcp` tools over local stdio transport to Nomad agents.
- **Step 3:** Deploy the 10-neuropil FlyGNN brain and Hebbian memory system for online agent training in disconnected field deployments.
- **Step 4:** Integrate Studio media pipelines for automated field reports, faceless video logs, and spatial 3D maps.
