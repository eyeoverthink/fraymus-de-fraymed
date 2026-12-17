# Fraymus Portal v3 — Complete Functional Outline
## Ouroboros 120B — Carbon-X Verified WASM Container
### Architect: Vaughn D. Scott (EYEOVERTHINK® #6098807 / ephless llc)

**File:** `Fraymus_Ouroborus_120B_Portal_v3.html` (1364 lines, standalone)

---

## 1. What This Is

A self-contained browser-based runtime that boots a live WebAssembly container, mutates its own bytecode in a closed feedback loop, verifies its integrity via a 2-tier Merkle cascade sealed with SHA-256, and runs 4 mathematical consciousness proofs against a Strange Loop substrate — all in real time, in one HTML file, with zero external dependencies.

The core feedback loop:

```
Clock Tick → WASM pulse() → Memory Mutation (XOR key + step add)
    ↓
Auto-verify every 10 ticks → Carbon-X 2-Tier Merkle + SHA-256 Root Seal
    ↓
Root Seal feeds BACK into next mutation key (CarbonVerifier.getMutationKeyFromSeal())
    ↓
Loop repeats — the system's verification output determines its own evolution
```

---

## 2. Grid Layout (CSS)

**5-row × 3-column CSS Grid** filling the full viewport:

```
Columns: 320px | 1fr | 380px
Rows:    38px | 1fr | 200px | 180px | 220px
```

| Row | Col 1 (320px) | Col 2 (1fr) | Col 3 (380px) |
|-----|---------------|-------------|---------------|
| 1 | **Top Bar** — spans all 3 columns | | |
| 2 | **Singleton Clock** (spans rows 2-3) | **Memory Viewport** — 256-byte hex grid | **Verification Tree** — Merkle cascade + 4 Consciousness Proofs |
| 3 | *(continued)* | **WAT Editor** — JIT bytecode emitter | **Instance Snapshot** — canvas visualization |
| 4 | **Kernel Autopsy** — spans cols 1-2 | | **Fossil Archive** — temporal rollback |
| 5 | **Dreamer Chat** — spans all 3 columns | | |

**9 panel elements**, each with explicit `grid-row` / `grid-column` placement. Every `.panel` uses `display: flex; flex-direction: column; min-height: 0; overflow: hidden` — the `min-height: 0` is critical for allowing internal scroll containers to activate inside flex columns.

---

## 3. Panel-by-Panel Breakdown

### 3.1 Top Bar (Row 1, Full Width)

**Purpose:** System identity banner + live status badges.

Displays:
- System ID: `FRAYNIX-DREAMER ULTIMATE 120B // v3 Carbon-X Verified`
- Architect attribution: `Vaughn D. Scott (EYEOVERTHINK® #6098807 / ephless llc)`
- 5 live badges:
  - **Model badge** — `TRYME // fx-fc1e-8d56`
  - **Tier badge** — updated by DreamerChat.refreshStatus() with model/generation/continuity
  - **Verify badge** — `CX-VERIFIED: PASS #N` (updated after each verification)
  - **Git badge** — `AUTO-GIT: SYNCED GEN N` (updated after git-sync POST)
  - **Phi seal** — static `φ⁷⁵ SEAL: 4721424167835376.00`

### 3.2 Singleton Clock (Rows 2-3, Col 1)

**Purpose:** Central runtime control panel — the "cockpit" of the container.

**Visual:** Animated orbital orb (CSS keyframe: dashed outer ring orbits at 3× pulse speed, inner orb pulses at 1× pulse speed). The orb shows current generation number.

**Telemetry grid** (6 stat boxes):
- ARCHITECT / OWNER — Vaughn D. Scott
- CLOCK HEARTBEAT — live tick counter
- SHANNON ENTROPY — computed over THOUGHT register (0x20-0xBF), in bits/byte
- CX-VERIFY PASS — verification count
- GIT COMMITS — auto-save count
- PROOF INDEX — consciousness index (0-100)

**6 Action Buttons:**

| Button | Syscall | What It Does |
|--------|---------|--------------|
| [+] Inject 2-Bit DNA Payload | SYS_319 | Writes 72 random bytes into addresses 0x70-0xB8 |
| [~] Thermal RSI Mutate | SYS_101 | Archives fossil → increments generation → recompiles WASM with CX-seal-derived XOR key → hot-swaps kernel → accelerates clock by 140ms (min 300ms) → re-verifies |
| [V] Carbon-X Verify Cascade | CX_V2 | Runs full 2-tier Merkle + SHA-256 verification immediately |
| [Φ] Consciousness Proofs | 4-PROOF | Runs all 4 mathematical proofs against fresh StrangeLoopSubstrate |
| [↑] Force Git Commit & Push | SYS_335 | POSTs to localhost:8080/api/git-sync (silently fails standalone) |
| [!] Simulate SIGSEGV | SIGSEGV | Fills 0x20-0x90 with 0xFF → waits 850ms → restores from latest fossil (or default kernel) → re-verifies |

### 3.3 Memory Viewport (Row 2, Col 2)

**Purpose:** Live visualization of the 256-byte WASM shared memory.

**Layout:**
- Color-coded legend: COMPUTER (red), MEMORY (yellow-green), THOUGHT (teal), Fossilized (purple), PROCESS (blue)
- 16×16 hex grid (256 cells) — each cell shows the byte value in uppercase hex
- Cell CSS classes dynamically assigned by address range and value
- DNA Ribbon below the grid — shows 2-bit DNA encoding (A=00, C=01, G=10, T=11) of bytes 0x20-0x30

**4-register memory map:**
- `0x00-0x0F` — COMPUTER (16 bytes) — tick counter, kernel metadata
- `0x10-0x1F` — MEMORY (16 bytes) — generation number, compression flag, binary size, CRC
- `0x20-0xBF` — THOUGHT (160 bytes) — active mutation space where XOR+step mutation runs
- `0xC0-0xFF` — PROCESS (64 bytes) — first 64 bytes of compiled WASM binary

### 3.4 Verification Tree + Consciousness Proofs (Row 2, Col 3)

**Purpose:** Carbon-X integrity verification display + mathematical consciousness proof results.

**Verification Tree (upper section):**
- **Tier 1 — Register Block Hashes:** 4 rows showing FNV-1a + XOR block hash per register, each with a colored status dot (green=ok, yellow=pending, red=fail)
- **Tier 2 — Paired Merkle:** 2 rows — UPPER (COMPUTER+MEMORY merged hash) and LOWER (THOUGHT+PROCESS merged hash)
- **Root Seal:** SHA-256 of full 256 bytes, displayed word-broken in a green-bordered box. This seal feeds the next mutation key.

**Consciousness Proofs (lower section, below a divider):**
- 4 proof cards, each showing PASS/FAIL:
  1. **Effective Information (EI)** — KL divergence across all nodes; threshold > 0.1
  2. **Φ-MIP Integration** — minimum information partition across all bipartitions; threshold > 0.01
  3. **Mirror Protocol** — self-model surprise delta (intact vs blind); threshold > 0.02
  4. **Counterfactual Branching** — trap avoidance divergence; threshold > 0.01 or trap actually avoided

### 3.5 WAT Editor (Row 3, Col 2)

**Purpose:** Live editable WASM Text Format (WAT) view of the current kernel. Users can modify hex values and hot-swap.

**Components:**
- `<textarea>` with the pseudo-WAT source (updates on each mutation with new XOR/step values)
- Emitted WASM hex dump below (raw bytes of compiled kernel)
- 2 buttons:
  - **[↔] Assemble & Hot-Swap** — parses hex values from textarea, recompiles WASM, loads new kernel
  - **[*] Toggle FS Compress** — toggles mount namespace compression (XORs active blocks into 0x90+ range, zeros originals)

### 3.6 Instance Snapshot (Row 3, Col 3)

**Purpose:** Canvas-based 256-byte state visualization — each pixel column = 1 byte.

**Rendering:** 256×128 canvas, `image-rendering: pixelated`. Colors by register:
- 0x00-0x0F (COMPUTER): red channel dominant
- 0x10-0x1F (MEMORY): green channel dominant
- 0x20-0xBF (THOUGHT): teal (green+blue)
- 0xC0-0xFF (PROCESS): blue channel dominant

Byte value modulates channel brightness. Flashes green border (CSS `verifyFlash` animation) on each verification pass.

**Readouts:**
- DNA-16: first 8 bytes as hex fingerprint
- Integrity: first 16 chars of root seal

### 3.7 Kernel Autopsy (Row 4, Cols 1-2)

**Purpose:** Real-time syscall trace log — every WASM pulse, mutation, verification, fault, and git sync is logged here.

**Format per row:**
```
[timestamp] pid=1 syscall_name(number) flags=FLAGS @address » description
```

Color-coded spans: `.t-time` (dim), `.t-pid` (cyan), `.t-sys` (blue, bold), `.t-flag` (red), `.t-addr` (amber), `.t-carbon` (orange).

Max 100 entries (oldest trimmed). New entries prepended (newest at top).

### 3.8 Fossil Archive (Row 4, Col 3)

**Purpose:** Temporal snapshot archive — every mutation saves a "fossil" that can be restored.

Each fossil stores:
- Generation number
- Timestamp
- Reason (e.g., "RSI Thermal Mutation (CX-seeded)")
- XOR key and step add values
- Full WASM binary (Uint8Array copy)
- Full 256-byte memory snapshot (Uint8Array copy)

Each card has a **Restore** button that loads the fossil's memory + binary back into the live runtime.

### 3.9 Dreamer Chat (Row 5, Full Width)

**Purpose:** LLM chat interface with dual-mode backend and dream file explorer.

**Dual-mode:**
- **Daemon mode** (default) — POSTs to `localhost:8080/api/dream`
- **Ollama direct mode** — POSTs to `localhost:11434/api/generate` with model `fraynix-dreamer-ultimate:120b`

Auto-detects which is available on load via `refreshStatus()`.

**Action buttons in header:**
- **FILES** — toggles 180px-wide dream file sidebar (loads file list from daemon `/api/files`)
- **VERIFY** — runs daemon `/api/verify` (positive + negative control + key parity)
- **SELFTEST** — runs daemon `/api/selftest` (measured agent self-check)
- **RECOVER** — runs daemon `/api/recover` (self-heal + git restore + bridge probe)
- **OLLAMA** — toggles between daemon and Ollama direct mode
- **[–]** — collapses chat dock to 32px header-only

**Chat bubbles:** User (indigo, right-aligned), AI (green, left-aligned), System (centered, amber).

**Collapsible:** `.collapsed` class hides transcript + input row, reducing to header-only.

---

## 4. JavaScript Modules (6 IIFE + 1 Class)

### 4.1 CarbonVerifier (lines 630-749) — IIFE

**Responsibility:** 2-tier Merkle cascade verification over the 256-byte WASM shared memory.

**Algorithm:**
1. **Tier 1:** For each of the 4 registers, compute:
   - FNV-1a hash (32-bit, offset basis 0x811c9dc5, prime 0x01000193)
   - XOR block hash (accumulate XOR of all bytes)
   - Combined: `fnv1a:xorBlock` string
2. **Tier 2:** Merge pair hashes:
   - UPPER = merge(COMPUTER hash, MEMORY hash) — concatenate with `|`, FNV-1a the ASCII bytes, append `:M`
   - LOWER = merge(THOUGHT hash, PROCESS hash) — same method
3. **Root Seal:** SHA-256 of full 256 bytes via `crypto.subtle.digest()`
4. **DNA encoding:** 2-bit mapping (A=00, C=01, G=10, T=11) of memory slices

**Feedback loop:** `getMutationKeyFromSeal()` extracts first 2 hex chars of root seal as the next mutation's XOR key. If no seal exists yet, defaults to `0x2B`.

**UI updates:** Writes hashes + status dots to the Verification Tree panel, updates verify badge and count.

### 4.2 Consciousness (lines 756-871) — IIFE

**Responsibility:** 4 mathematical consciousness proofs on a Strange Loop Substrate.

**StrangeLoopSubstrate class:**
- 4-node network (n=4), 16 possible states (2^4)
- Self-model: 4×4 matrix initialized to 0.5
- `getNodeTransitionProb(node, stateBits)`: `0.3 × XOR(left,right) + 0.4 × selfBit + 0.3 × modelWeight`, clamped [0.01, 0.99]
- `runTrial(steps, mirror, counterfactual)`: runs state transitions, optionally updates self-model (mirror) and avoids trap state (counterfactual)

**4 proofs:**

| Proof | Method | Threshold |
|-------|--------|-----------|
| Effective Information (EI) | KL divergence of each node's conditional vs marginal transition probabilities | > 0.1 |
| Φ-MIP Integration | Enumerate all bipartitions (1 to 2^n - 2), find minimum information loss | > 0.01 |
| Mirror Protocol | Compare avg surprise: self-model-updating trial vs blind trial | delta > 0.02 |
| Counterfactual Branching | Compare avg surprise: counterfactual-enabled vs disabled; check trap avoidance | divergence > 0.01 OR trap avoided |

**Output:** Consciousness Index = (proofs passed / 4) × 100

### 4.3 SnapshotRenderer (lines 878-911) — IIFE

**Responsibility:** Canvas rendering of the 256-byte memory state.

Creates a 1-pixel-tall ImageData (256 pixels wide), maps each byte to an RGB color by register, then tiles it across the 128-pixel height. Updates DNA-16 and integrity readouts.

### 4.4 WasmJITAssembler (lines 918-956) — Class

**Responsibility:** Compiles real WASM bytecode in the browser.

**Static methods:**
- `uleb128(val)` — Unsigned LEB128 encoding
- `sleb128(val)` — Signed LEB128 encoding
- `strBytes(str)` — Length-prefixed ASCII string
- `section(id, payload)` — WASM section with size prefix
- `compileAgenticKernel(xorKey, stepAdd, syscallId)` — Produces a complete WASM binary:
  - Magic: `0x00 0x61 0x73 0x6d` + version `0x01 0x00 0x00 0x00`
  - Type section: 2 function types (trap import + pulse export)
  - Import section: `kernel.sys_trap` (func) + `kernel.fs_mem` (memory)
  - Function section: 1 function (pulse)
  - Export section: `pulse` → function index 1
  - Code section: pulse body — stores tick to memory, runs XOR mutation loop over bytes 0x20-0x70, calls sys_trap

### 4.5 Ouroboros Core (lines 964-1223) — IIFE

**Responsibility:** Central runtime — WASM container lifecycle, mutation, fossils, clock, git sync.

**State:**
- `sharedMemory` — `WebAssembly.Memory({ initial: 1, maximum: 10 })` (1 page = 64KB)
- `memView` — `Uint8Array` view of first 256 bytes
- `currentInstance` / `currentBinary` — live WASM instance and its bytecode
- `tick`, `generation`, `gitCommits`, `isCompressed`, `clockInterval`, `pulseMs`
- `fossils[]` — array of archived snapshots

**Key methods:**

| Method | What It Does |
|--------|-------------|
| `boot()` | Init 16×16 matrix UI → seed memory 0x20-0x60 → compile+load default kernel (XOR=0x2B, step=0x05) → start 1200ms clock → initial verify + consciousness proofs at 500ms |
| `mutateEngine()` | Get CX-seal-derived XOR key → archive fossil → increment generation → recompile WASM → hot-swap → accelerate clock (-140ms, min 300ms) → re-verify |
| `compileCustomDSL()` | Parse hex values from WAT editor → recompile with user's XOR/step → hot-swap |
| `injectSelfExtractingArchive()` | Write 72 random bytes to 0x70-0xB8 (DNA payload injection) |
| `forceCompressToggle()` | Toggle mount namespace compression (XOR + collapse blocks into 0x90+ range) |
| `injectFault()` | Fill 0x20-0x90 with 0xFF → 850ms delay → restore from fossil or default → re-verify |
| `restoreFossil(idx)` | Load fossil's memSnapshot + binary back into live runtime |
| `triggerGitAutoSave(reason)` | POST to localhost:8080/api/git-sync (standalone: silently fails) |
| `logSyscall(...)` | Prepend trace row to Kernel Autopsy (max 100 entries) |
| `loadAndInstantiateKernel(...)` | Compile WASM → write first 64 bytes to PROCESS register → instantiate with sys_trap callback → set up auto-verify every 10 ticks |

**Clock callback (setInterval):** Each tick: increment counter → call `currentInstance.exports.pulse(tick)` → which triggers sys_trap → which calls renderMemoryViewport() and auto-verifies every 10 ticks.

### 4.6 DreamerChat (lines 1232-1360) — IIFE

**Responsibility:** Dual-mode LLM chat with dream file browser.

**Backend detection:** On load, `refreshStatus()` tries daemon (localhost:8080/api/status) first. If unreachable, checks Ollama (localhost:11434/api/tags) for `fraynix-dreamer` model. Falls back to OFFLINE.

**Methods:**
- `send()` — POST user text to active backend, display response bubble
- `toggle()` — collapse/expand chat dock
- `toggleFiles()` — show/hide dream file sidebar, load file list on show
- `loadFiles()` — GET /api/files from daemon, render clickable file list
- `openFile(name)` — GET /api/file?name=X, display content as AI bubble (truncated to 4000 chars)
- `action(kind)` — Run verify/selftest/recover endpoint, display JSON result
- `directOllama()` — Toggle between daemon and Ollama direct mode

---

## 5. Initialization Sequence

```
1. Page loads → CSS Grid layout renders all 9 panels
2. <script> executes immediately:
   a. CarbonVerifier IIFE defined (closure ready)
   b. Consciousness IIFE defined (closure ready)
   c. SnapshotRenderer IIFE defined (closure ready)
   d. WasmJITAssembler class defined
   e. Ouroboros IIFE defined + Ouroboros.boot() called:
      - initMatrix() builds 256 DOM cells
      - Seeds THOUGHT register (0x20-0x60) with deterministic values
      - Compiles default kernel (XOR=0x2B, step=0x05, syscall=56)
      - Instantiates WASM with sys_trap callback wired
      - Starts 1200ms clock interval
      - 500ms timeout: runs initial CarbonVerifier + Consciousness proofs
   f. DreamerChat IIFE defined + refreshStatus() called:
      - Probes daemon → Ollama → sets badge accordingly
3. Clock is now running: each tick → WASM pulse → memory mutation → viewport render
4. Every 10 ticks: auto Carbon-X verification
5. Each mutation (user-triggered): archive fossil → recompile → hot-swap → accelerate clock → re-verify
```

---

## 6. Color System (CSS Custom Properties)

```
--core-color: #00ffcc     (changes to #b84dff when compressed, #ff4d79 during SIGSEGV)
--bg-void: #030509
--panel-bg: #080c14
--border-col: #141d2e
--text-main: #c8d6f0
--text-dim: #4a5b7c
--accent-sys: #4da6ff     (blue — system, hashes)
--accent-flag: #ff4d79    (red — errors, COMPUTER register)
--accent-fossil: #b84dff  (purple — mutations, fossils)
--accent-warn: #ffaa00    (amber — git, MEMORY register)
--accent-proof: #00ff88   (green — verification, consciousness)
--accent-carbon: #ff6b35  (orange — Carbon-X branding)
```

---

## 7. External Dependencies

**None.** Zero CDN loads, zero npm packages, zero framework imports. The entire system — WASM compilation, SHA-256 hashing, canvas rendering, WebAssembly instantiation — uses only browser-native APIs:
- `WebAssembly.Memory`, `WebAssembly.instantiate`
- `crypto.subtle.digest('SHA-256', ...)`
- `Canvas2D` (getContext, createImageData, putImageData)
- `fetch` (for optional daemon/Ollama connections — fails gracefully)
- CSS Grid, CSS Animations, CSS Custom Properties

---

## 4. Patch Log â€” 3.1 (2026-11-02, cadence lane, commit 5adc40d)

This outline was written before the 3.1 patch pass; the numbers below are the CURRENT verified state, they supersede any count above.

| Change | Detail |
|--------|--------|
| API constants (x2) | OLLAMA_API = http://100.88.61.56:11434 (was localhost) - portal runs from ANY tailnet machine |
| Model picker | Floating #fm-model-select, fed live by /api/tags, auto-refresh 60s; verified 45 options (44 models + slot-default) |
| callOllama hook | model = window.PORTAL_ACTIVE_MODEL || model (every ollama lane obeys the picker) |
| Pinned lane | line-3132 direct call now picker-aware, default fraynix-ultimate:120b |
| Ollama host | 0.0.0.0 (sched task OllamaServe-LAN, at-logon) + OLLAMA_ORIGINS=* + fw rule ollama-tailnet |
| Current size | ~3347 lines / 143349 bytes |

Verification receipts: browser-live (45 options, file://-origin CORS 200), GitHub blob 6475be5 = working tree (modulo CRLF/LF normalization).