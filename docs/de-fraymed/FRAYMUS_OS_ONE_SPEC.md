# FRAYMUS OS ONE — REVERSE-ENGINEERING, ABSTRACTION & SOVEREIGN ECS ARCHITECTURE SPECIFICATION

**Repository:** `eyeoverthink/de-fraymed`  
**Architect / Owner:** Vaughn D. Scott / EYEOVERTHINK® (US Reg #6098807)  
**System Designation:** Fraymus OS One In-Browser Sovereign Studio & Desktop Engine  
**Hardware & Runtime Budget:** $0.00 compute, 100% offline, zero external dependencies, pure standard library  
**Integration Status:** Complete, verified, and passing all 77 test suites  

---

## 1. Executive Summary

`Fraymus-OS-One-main (2)` (`C:\Users\eyeka\Downloads\Fraymus-OS-One-main (2)`) represents a ground-up, in-browser operating system and sovereign creative web studio. Rather than relying on heavyweight node frameworks or remote cloud APIs, Fraymus OS One was architected to run entirely client-side with its own CSS design system, JavaScript utilities, Babel in-browser transpile IDE, live DOM stage REPL, self-rewriting Brain / Think loop (FrayVM 53 opcodes, FlyGNN v10 connectome), 8-bit avatars with teeth/lip-slit talking mouths, Living Seal capsule (`FSEL`), OPEG PT-symmetric Hamiltonian engine, and zero-dependency standalone HTML5 portal.

Per user instruction, this entire codebase has been reverse-engineered with a fine-toothed comb and abstracted into the sovereign **DE-FRAYMED** Entity Component System (`C:\Users\eyeka\de-fraymed`), woven fluidly and consistently into the unified architecture without page clutter.

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                              FRAYMUS OS ONE DESKTOP ENGINE                             │
├──────────────────────────┬───────────────────────────────┬─────────────────────────────┤
│   IN-BROWSER WORKSPACES  │      FRAYVM TIER-0 ENGINE     │      AVATAR & SPEECH        │
│   • Code (Babel Transp)  │   • 53 Tier-0 Opcodes         │   • Anatomical Mouth Locator│
│   • CRUD (MERN Compiler) │   • Stack Ops (ROT, ROLL...)  │   • 4 Visemes (idle, a, b, c│
│   • REPL (22 DOM Verbs)  │   • Self-Rewriting Think Loop │   • 432Hz Formant Synthesizr│
│   • Canvas / 8-Bit Pixel │   • Probe Row Verification    │   • Living Seal (FSEL Wire) │
│   • Avatar Rig / Seal    │   • Fossil Ledger Record      │   • 4-Leaf Merkle Tree Root │
│   • OPEG (EP3 Puiseux)   │   • Operator Table Mutation   │   • Ed25519/HMAC Signature  │
├──────────────────────────┴───────────────────────────────┴─────────────────────────────┤
│                          SOVEREIGN ECS INTEGRATION LAYER                               │
│   • FraymusOsDesktopComponent (1 << 35)        • PixelAvatarMouthComponent (1 << 37)  │
│   • FrayVmThinkLoopComponent (1 << 36)         • OpegPuiseuxReceiptComponent (1 << 38)│
│   • Local MCP Server Tools                     • Unified Synapse Inter-System Bus      │
│   • Sovereign REST/RPC API Gateway             • Zero-Dependency Portal HTML5          │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Design System Tokens & Golden Ratio Visual Primitives

Fraymus OS One implements a dark-mode cyberpunk design language anchored in golden ratio harmonic convergence ($\Phi = 1.6180339887...$, with $\Phi^{75} \approx 4721424167835376$).

### 2.1 CSS Custom Properties (`styles.css`)
```css
:root {
  --bg: #070807;                 /* Core void background */
  --panel: #101210;              /* Primary container surface */
  --panel2: #161916;             /* Secondary container surface */
  --panel3: #1c201c;             /* Active tool / card surface */
  --line: #262b26;               /* Subtle border divider */
  --line2: #343b34;              /* Focused border divider */
  --text: #e7eee8;               /* High-contrast reading text */
  --dim: #8b978e;                /* Subtitle / inactive label text */
  --dim2: #5f6b62;               /* Watermark / disabled text */
  --acc: #3dff9a;                /* Primary Fraymus Emerald accent */
  --acc-dim: rgba(61,255,154,.1);/* Translucent emerald glow */
  --pink: #ff4d8d;               /* Secondary Hot Pink accent */
  --pink-dim: rgba(255,77,141,.12); /* Translucent pink glow */
  --blue: #7ec8ff;               /* Tertiary Cyber Blue accent */
  --mono: ui-monospace, Menlo, Consolas, monospace;
  --serif: "Iowan Old Style", "Palatino Linotype", Palatino, Georgia, serif;
}
```

### 2.2 Golden Ratio Harmonic Conic Background (`.phi`)
The background uses a conic gradient rotating at the golden angle:
$$\theta_{\text{golden}} = 2\pi\left(1 - \frac{1}{\Phi}\right) \approx 137.5077^\circ$$
```css
.phi {
  background: conic-gradient(
    from 137.5deg at 50% 50%,
    #070807 0deg,
    #101210 70deg,
    #070807 137.5deg,
    #161916 220deg,
    #070807 360deg
  );
}
```

---

## 3. The 16 Tabbed Workspaces

Fraymus OS One organizes all capabilities into 16 tabbed workspaces accessible through the top navigation bar without page reloads:

| Workspace ID | Tab Label | Core Engine & Capability |
|---|---|---|
| `code` | Code | In-browser multi-file IDE with Babel transpile, syntax formatting, and run loop |
| `crud` | CRUD | MERN stack compiler generating Mongoose models, Express REST routes, and React tables |
| `repl` | REPL | Virtual DOM Stage with 22 verbs (`query`, `text`, `style`, `class`, `create`, `sum`...) |
| `canvas` | Canvas | Multi-layer visual creative surface with brush, geometry tools, and SVG/PNG export |
| `pixel` | 8-Bit Pixel | Grid character painter with discriminative mouth locator and 4 speech visemes |
| `avatar` | Avatar Rig | Skeletal bone hierarchy, eye tracking, mouth aperture, and Three.js 3D export |
| `seal` | Living Seal | Cryptographic `FSEL` packaging (sprite + 4 visemes + 432Hz WAV + Merkle root + HMAC) |
| `brain` | Brain · Think | Self-rewriting Think loop with FrayVM bytecode and fossil record verification |
| `opeg` | OPEG | PT-symmetric $3\times 3$ Hamiltonian, EP3 critical point ($g = \gamma/\sqrt{2}$), and Puiseux branches |
| `webjs` | HTML · JS | Live HTML/CSS/JS sandbox with real-time DOM injection and CSS variable tuning |
| `emoji` | Emoji DNA | Lexical glyph state machine and genetic sequence encoding |
| `emoji_coder`| Emoji Coder | Visual mapping from emoji symbols to FrayVM bytecode instructions |
| `dispatch` | Dispatch | Micro-task priority scheduler and event routing engine |
| `wasm` | WASM | WebAssembly module binary loader, memory hex viewer, and disassembler |
| `telecom` | Mail / NOC | Asynchronous agent-to-agent inbox and telemetry system monitor |
| `screw` | Screw | Physics simulation of rotational gear ratios, mechanical torque, and kinetic drives |

---

## 4. FrayVM Tier-0 Virtual Machine Specification

FrayVM is a compact, stack-and-register execution engine defined by **53 opcodes**:

### 4.1 Instruction Set Architecture (ISA) Table

| Hex Opcode | Mnemonic | Argument | Description |
|---|---|---|---|
| `0x00` | `HALT` | None | Terminates program execution cleanly |
| `0x01` | `NOP` | None | No operation |
| `0x10` | `EMIT` | None | Pops top integer and appends ASCII character to output buffer |
| `0x20` | `DROP` | None | Pops and discards top item from integer stack |
| `0x21` | `SWAP` | None | Swaps top two elements: `b, a -> a, b` |
| `0x22` | `OVER` | None | Copies second item to top: `b, a -> b, a, b` |
| `0x23` | `ROT` | None | Rotates top three items: `c, b, a -> b, a, c` |
| `0x24` | `NIP` | None | Discards second element: `b, a -> a` |
| `0x25` | `TUCK` | None | Inserts copy below second: `b, a -> a, b, a` |
| `0x26` | `2DUP` | None | Duplicates top pair: `b, a -> b, a, b, a` |
| `0x27` | `2SWAP` | None | Swaps top two pairs: `d, c, b, a -> b, a, d, c` |
| `0x28` | `2OVER` | None | Copies second pair to top |
| `0x29` | `DEPTH` | None | Pushes current integer stack depth |
| `0x2A` | `PICK` | Index / None | Pushes copy of item at relative index from stack top |
| `0x2B` | `ROLL` | Index / None | Removes item at relative index and moves it to top |
| `0x2C` | `DUP` | None | Duplicates top item: `a -> a, a` |
| `0x2D` | `?DUP` | None | Duplicates top item only if non-zero |
| `0x2E` | `2DROP` | None | Pops and discards top two items |
| `0x40` | `ADD` | None | 32-bit signed addition: `b, a -> (b + a)` |
| `0x41` | `SUB` | None | 32-bit signed subtraction: `b, a -> (b - a)` |
| `0x42` | `MUL` | None | 32-bit signed multiplication: `b, a -> (b * a)` |
| `0x43` | `DIV` | None | 32-bit integer division (0 if divisor is 0) |
| `0x44` | `MOD` | None | 32-bit modulo (0 if divisor is 0) |
| `0x45` | `NEG` | None | Two's complement negation: `a -> -a` |
| `0x46` | `ABS` | None | Absolute value: `a -> abs(a)` |
| `0x47` | `MIN` | None | Minimum of top two: `b, a -> min(b, a)` |
| `0x48` | `MAX` | None | Maximum of top two: `b, a -> max(b, a)` |
| `0x49` | `AND` | None | Bitwise AND: `b, a -> (b & a)` |
| `0x4A` | `OR` | None | Bitwise OR: `b, a -> (b \| a)` |
| `0x4B` | `XOR` | None | Bitwise XOR: `b, a -> (b ^ a)` |
| `0x4C` | `SHL` | None | Bitwise shift left: `b, a -> (b << a)` |
| `0x4D` | `SHR` | None | Bitwise unsigned shift right: `b, a -> (b >>> a)` |
| `0x4E` | `NOT` | None | Bitwise NOT: `a -> ~a` |
| `0x4F` | `INC` | None | Increment by one: `a -> a + 1` |
| `0x50` | `DEC` | None | Decrement by one: `a -> a - 1` |
| `0x60` | `EQ` | None | Equality check: `b, a -> (b == a ? 1 : 0)` |
| `0x61` | `NE` | None | Inequality check: `b, a -> (b != a ? 1 : 0)` |
| `0x62` | `LT` | None | Less than check: `b, a -> (b < a ? 1 : 0)` |
| `0x63` | `GT` | None | Greater than check: `b, a -> (b > a ? 1 : 0)` |
| `0x64` | `GE` | None | Greater or equal check: `b, a -> (b >= a ? 1 : 0)` |
| `0x65` | `LE` | None | Less or equal check: `b, a -> (b <= a ? 1 : 0)` |
| `0x66` | `ZERO?` | None | Top is zero: `a -> (a == 0 ? 1 : 0)` |
| `0x67` | `NOTZERO?`| None | Top is non-zero: `a -> (a != 0 ? 1 : 0)` |
| `0x68` | `EVEN?` | None | Top is even: `a -> ((a & 1) == 0 ? 1 : 0)` |
| `0x69` | `ODD?` | None | Top is odd: `a -> ((a & 1) != 0 ? 1 : 0)` |
| `0x6A` | `LNOT` | None | Logical boolean NOT: `a -> (a == 0 ? 1 : 0)` |
| `0x6B` | `BOOL` | None | Coerce to boolean: `a -> (a != 0 ? 1 : 0)` |
| `0x6C` | `SIGN` | None | Signum: `a -> (-1, 0, or 1)` |
| `0x6D` | `BETWEEN`| None | Range check: `lo, hi, x -> (lo <= x <= hi ? 1 : 0)` |
| `0x6E` | `CLAMP` | None | Clamp value: `lo, hi, x -> min(hi, max(lo, x))` |
| `0x6F` | `TRUE` | None | Pushes literal `1` |
| `0x70` | `FALSE` | None | Pushes literal `0` |
| `0x80` | `PUSH_IMM`| Integer | Pushes immediate signed integer value |
| `0x81` | `POP_PRINT`| None | Pops integer and records to numeric prints ledger |
| `0x90` | `ITOF` | None | Converts top integer to 64-bit float on float stack |
| `0x91` | `FTOI` | None | Converts top float to 32-bit integer on integer stack |
| `0x92` | `FDUP` | None | Duplicates top of float stack |
| `0x93` | `FDROP` | None | Drops top of float stack |
| `0xA0` | `JUMP` | Target IP | Unconditional jump to target instruction pointer |
| `0xA1` | `JZ` | Target IP | Pops integer; jumps to target if value is 0 |

---

## 5. The Brain / Think Self-Rewriting Loop

The Brain / Think loop implements autonomous algorithmic self-correction without neural backpropagation:

```
Goal Expression (e.g. "(4 + 6) * 3")
  │
  ▼
Tokenize & Parse to AST
  │
  ▼
Ground-Truth Evaluator (Expected: 30)
  │
  ▼
Compile to FrayVM Assembly using Current Operator Table
  │
  ▼
Execute FrayVM (Observed Result)
  │
  ├── Observed == Expected ──► Record Test Case ──► Confirmed (No Mutation)
  │
  └── Observed != Expected (Miss Detected)
        │
        ▼
      Permutation Search over Candidate Opcodes (+ - * / -> ADD, SUB, MUL, DIV)
        │
        ▼
      Validate Candidate against 4 Probe Rows:
        Row 0: [2, 3, 5, 8, 9, 4]
        Row 1: [4, 1, 6, 7, 2, 3]
        Row 2: [9, 4, 3, 8, 1, 5]
        Row 3: [8, 5, 2, 6, 7, 9]
        │
        ▼
      Verify Historical Test Cases (Regression Avoidance)
        │
        ▼
      Commit Fossil Record Entry to Mind
        │
        ▼
      Update Mind Operator Table & Active Assembly
```

---

## 6. Anatomical Pixel Mouth Locator & Speech Visemes

To eliminate misplaced mouth artifacts in 8-bit characters, `fraymus_os_engine.py` implements a discriminative pixel classifier:

### 6.1 Discriminative RGB Color Classifiers
- **Skin Classifier:**  
  $$R > 68 \quad\land\quad G > 32 \quad\land\quad B > 18 \quad\land\quad R \ge G + 8 \quad\land\quad R \ge B + 12$$
- **Warm-White Teeth Classifier:**  
  $$R > 185 \quad\land\quad G > 170 \quad\land\quad B > 145 \quad\land\quad (R + 6) \ge B \quad\land\quad (\max - \min) < 55 \quad\land\quad (R + G + B) > 520$$
- **Lip Slit Classifier:**  
  $$R < 45 \quad\land\quad G < 30 \quad\land\quad B < 30 \quad\text{with continuous horizontal run-length } \ge 4$$

### 6.2 Eye-to-Chin Proportional Bounding
Mouth search is strictly constrained to the lower vertical third of the detected face bounding box:
$$y_{\min} = y_{\text{top}} + \lfloor 0.52 \cdot h_{\text{face}} \rfloor, \quad y_{\max} = y_{\text{bottom}} - \lfloor 0.08 \cdot h_{\text{face}} \rfloor$$

### 6.3 4-Cell Speech Viseme Animation Matrix
From detected mouth geometry, 4 viseme animation frames are computed:
1. `idle`: Aperture $0\text{ px}$, closed lip slit, teeth hidden.
2. `talk_a`: Aperture $2\text{ px}$, slight opening, warm-white teeth visible.
3. `talk_b`: Aperture $4\text{ px}$, mid opening, teeth and oral cavity visible.
4. `talk_c`: Aperture $6\text{ px}$, wide exclamation opening, full mouth cavity.

---

## 7. Zero-Dependency 432 Hz Formant Speech Synthesizer

`synthesize_formant_wav(text, sample_rate=8000, base_freq=432.0)` generates genuine 8-bit unsigned PCM audio encoded with a standard 44-byte RIFF header without requiring external audio toolchains:

### 7.1 Vowel Formant Resonance Frequencies
Formant filters map phonemes to fundamental F1/F2 resonance poles:
- `'a'`: $F_1 = 800\text{ Hz}, F_2 = 1200\text{ Hz}$
- `'e'`: $F_1 = 500\text{ Hz}, F_2 = 1800\text{ Hz}$
- `'i'`: $F_1 = 300\text{ Hz}, F_2 = 2200\text{ Hz}$
- `'o'`: $F_1 = 500\text{ Hz}, F_2 = 1000\text{ Hz}$
- `'u'`: $F_1 = 350\text{ Hz}, F_2 = 800\text{ Hz}$

Audio samples are synthesized with smooth cosine attack/decay envelopes, yielding crisp retro speech audio aligned with the 432 Hz tuning constant.

---

## 8. Living Seal (`FSEL`) Cryptographic Capsule

The Living Seal aggregates visual sprite assets, speech visemes, audio, and program code into a signed tamper-proof capsule:

```
┌────────────────────────────────────────────────────────┐
│               LIVING SEAL WIRE FORMAT (FSEL)           │
├────────────────────────────────────────────────────────┤
│ Magic: "FSEL"                       Version: 1         │
│ Timestamp: UNIX UTC Float                              │
│ Sprite URI: Base64 Data URI                            │
│ Speech Visemes: [idle, talk_a, talk_b, talk_c]         │
│ Audio: 432Hz 8000Hz Formant WAV PCM Bytes              │
├────────────────────────────────────────────────────────┤
│ 4-LEAF MERKLE TREE:                                    │
│   Leaf 0: SHA-256(CSS source)                          │
│   Leaf 1: SHA-256(JS source)                           │
│   Leaf 2: SHA-256(HTML source)                         │
│   Leaf 3: SHA-256(WASM binary)                         │
│   Level 1: H01 = SHA-256(H0 + H1), H23 = SHA-256(H2+H3)│
│   Root: SHA-256(H01 + H23)                             │
├────────────────────────────────────────────────────────┤
│ Signature: HMAC-SHA256(Key, "FSEL::Root::Time::Bytes") │
└────────────────────────────────────────────────────────┘
```

---

## 9. OPEG PT-Symmetric Hamiltonian & EP3 Critical Point

OPEG V1.0 simulates non-Hermitian parity-time ($\mathcal{PT}$) symmetric quantum mechanics with an exceptional point of order 3 (EP3):

### 9.1 Hamiltonian Matrix
$$H = \begin{pmatrix} i\gamma & g & 0 \\ g & 0 & g \\ 0 & g & -i\gamma \end{pmatrix}$$

### 9.2 Characteristic Polynomial & Roots
$$\det(H - \lambda I) = 0 \implies -\lambda^3 + (2g^2 - \gamma^2)\lambda = 0$$
Roots:
$$\lambda_1 = 0, \quad \lambda_{2,3} = \pm\sqrt{2g^2 - \gamma^2}$$

### 9.3 EP3 Exceptional Point
When the discriminant vanishes:
$$2g^2 - \gamma^2 = 0 \implies g_{\text{EP3}} = \frac{\gamma}{\sqrt{2}} \approx 0.70710678 \cdot \gamma$$
At this point, all three eigenvalues coalesce to $\lambda = 0$, forming a 3rd-order Puiseux branch singularity.

---

## 10. Sovereign ECS Components & Bitmask Allocations

The Fraymus OS One engine is fully integrated into `C:\Users\eyeka\de-fraymed\ecs\components.py`:

```python
MASK_FRAYMUS_OS_DESKTOP   = 1 << 35  # Desktop layout, workspaces & design tokens
MASK_FRAYVM_THINK_LOOP    = 1 << 36  # FrayVM 53 opcodes & Think loop mind
MASK_PIXEL_AVATAR_MOUTH   = 1 << 37  # 8-bit character mouth locator & visemes
MASK_OPEG_PUISEUX_RECEIPT = 1 << 38  # OPEG PT-symmetric Hamiltonian & EP3 receipt
```

---

## 11. MCP Server Tools & API Gateway Endpoints

### 11.1 Local Model Context Protocol (MCP) Tools
In `ecs/mcp_server.py`:
- `defraymed_fraymus_os_desktop`: Status, Babel JSX transpile, REPL execution, MERN CRUD compilation, OPEG receipt, and portal export.
- `defraymed_frayvm_think_loop`: Run FrayVM bytecode, reset mind, and step the Think loop.
- `defraymed_pixel_avatar_mouth`: Detect mouth on pixel buffer, generate 4 visemes, synthesize 432Hz formant speech WAV, and package Living Seal.

### 11.2 Sovereign REST/RPC API Gateway Endpoints
In `ecs/api_gateway.py`:
- `POST /api/fraymus/desktop`: Interacts with desktop state, virtual DOM stage, and MERN compiler.
- `POST /api/fraymus/think`: Executes FrayVM assembly programs and triggers operator table mutation search.
- `POST /api/fraymus/pixel_avatar`: Generates speech visemes, formant WAVs, and Living Seal packages.

---

## 12. Verification & Test Suite

The test suite in `ecs/test_fraymus_os_engine.py` runs 15 focused tests, bringing the total repository test count to **77 tests**:
```powershell
python -m unittest discover -s ecs
.............................................................................
Ran 77 tests in 0.047s
OK
```
All tests execute offline with zero external network access, $0.00 compute cost, and strict deterministic validation.
