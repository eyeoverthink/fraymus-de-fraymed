# FRAYMUS — 3-Layer ECS Component Specification

**Standard:** FRAYMUS ECS Contract v1.0.0  
**JSON Schema:** Draft 2020-12 Compatible  
**Authoritative Store:** `fraymus-registry/registry.sqlite3`  
**Portable Interop:** `ecs/registry.json`  

---

## 1. The Three-Layer Component Standard

Every component manufactured in the FRAYMUS Software Factory must provide complete specifications across three distinct layers:

```
┌─────────────────────────────────────────────────────────────┐
│                 LAYER 1: ECS COMPONENT                      │
│  - Identity & Release Version                               │
│  - Component Lifecycle (draft, verified, deprecated)        │
│  - Input / Output Schemas (Draft 2020-12)                   │
│  - Dependencies, Cycles & Permission Scope                  │
│  - SHA-256 Deliverable Hash                                 │
├─────────────────────────────────────────────────────────────┤
│                 LAYER 2: MCP TOOL MANIFEST                  │
│  - Server Identity & Version                                │
│  - Tool Name & Semantic Description                         │
│  - Input / Output Property Definitions                      │
│  - Transport Protocol (stdio / SSE / in-proc)               │
│  - Tool Annotations (read-only, side-effecting, privileged) │
├─────────────────────────────────────────────────────────────┤
│                 LAYER 3: CRYPTOGRAPHIC VERIFICATION         │
│  - Ed25519 Public Key Reference                             │
│  - Detached Signature (.sig)                                │
│  - ISO-8601 UTC Timestamp                                   │
│  - Execution Evidence Reference (test logs, SHA-256)        │
│  - Independent Verification Status (PASS / FAIL)            │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Invariant Rules & Validation Pipeline

1. **Cycle Detection**: No component release may introduce circular dependencies.
2. **Permission Boundary**: A component may only request permissions granted to its parent agency; escalation triggers immediate SVA rejection.
3. **Sign-Before-Trust**: Unsigned components are flagged as `DRAFT` and cannot be invoked by the Ouroboros loop in production modes.
4. **Negative Control Law**: Verification tests must confirm that perturbing the signature or deliverable hash causes verifier rejection.

---

## 3. Reference Verification Commands

```bash
# Verify component files against authoritative SQLite registry
python fraymus-registry/registry.py --db fraymus-registry/registry.sqlite3 verify-files <component_id> <target_dir>

# Export SQLite to interoperable JSON contract
python ecs/export_registry.py --db fraymus-registry/registry.sqlite3 --out ecs/registry.json

# Run contract regression suite (16 tests)
python ecs/test_contract.py

# Verify latest dream and negative control invariant
python tools/verify_dream.py --latest
```
