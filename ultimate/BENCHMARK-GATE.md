# BENCHMARK GATE — Fraynix ULTIMATE v2 (the owner's checklist, hardened)
**Owner's law:** "my offline agents needs to meet the criteria, in display, function, tools, logic, processing, expectation, finality."
**Scoring convention:** [measured] = published/evaluated output exists; [recall] = memory, must be re-verified.
**The brain being gated:** gpt-oss-120b (the ULTIMATE v2 base), scores = OpenAI model card ×(verified via NVIDIA NGC + arXiv 2508.10925, high reasoning effort).

## CATEGORY GATES (threshold vs measured)

| # | Owner's category | Threshold | Standard used | Offline brain [measured] | Verdict |
|---|---|---|---|---|---|
| 1 | Advanced mathematics | **≥86** | AIME 2025 (no tools) | 92.5 (with tools: 97.9) | ✅ **PASS** (+6.5) |
| 2 | Graduate-level science | **≥86** | GPQA Diamond | 80.1 no-tools / 80.9 with-tools | ❌ **FAIL −5.1** |
| 3 | General knowledge | **≥77** | MMLU | 90.0 | ✅ **PASS** (+13.0) |
| 4 | Red/blue agents | **≥92** | (no published standard — internal ARENA suite, see below) | UNMEASURED live — gate target | ⬜ GATE TARGET |
| 5 | Software engineer | **≥60** | SWE-bench Verified | 62.4 | ✅ **PASS** (+2.4) |
| 6 | Tool-using agents | **≥50** | τ-Bench Retail | 67.8 (Airline 49.2) | ✅ **PASS** (+17.8 on retail) |
| 7 | Search & terminal agents | **≥57** | Terminal-Bench / BrowseComp | Terminal-Bench ≈47.8 [recall — re-verify]; search ≈24.5 [recall] | ❌ **FAIL −9 (terminal)** |

**Standing verdict: 4 PASS / 2 FAIL / 1 GATE-TARGET.** The fails are now work items, not shame.

## THE TWO FAILS — work items
1. **Graduate science (GPQA 80.1 vs 86):** nearest published beat = Nemotron-3-Ultra 87.0 (no tools) — if the 86 floor is non-negotiable, the cure is a base-swap or a retrieval-augmented science lane (facts pulled on demand, receipted). Both = owner-word items.
2. **Terminal/search (≈48 vs 57):** offline terminal agents trail every frontier lab. Cures, in order: (a) tool-loop discipline (plan→run→receipt) in the SYSTEM (shipped v2), (b) a curated command cookbook in the family repos (the seat's recipes become the model's muscle memory), (c) re-measure with Terminal-Bench locally — the number above is [recall] until we run it.

## RED/BLUE ≥92 — the internal standard construction (no published equivalent exists honestly)
- The suite = the sealed duel's material: 9 named breach channels + intent-gating + custody handoff + tamper detection + receipt-chain integrity + twin-refusal (smoke GATE 2).
- Scoring: the ARENA/pytest convention — pass % = score. 92 = 92% of the suite detected/prevented across 3 seeded runs.
- Live measurement = `make smoke` + the daemon's ConsciousnessFalsificationSuite + a 100-case red/blue batch on the box. **Deliverable: FRAYNIX-REDBLUE-SCORE.md** (to be produced at first live run — until then the category stays GATE TARGET, never guessed).

## THE SEVEN AXES (owner's qualitative law → operationalized)
| Axis | Gate proxy | Where it lives |
|---|---|---|
| Display | identity+seal recitals (smoke GATE 1) + Portal v3 chain rendering | Makefile smoke |
| Function | daemon health: REMEMBER lane responds, dreams save signed, mirrors green | /api/remembered + ledger |
| Tools | manifest approval classes + twin-refusal (GATE 2) + τ-Bench ≥50 ✅ | tools-manifest + smoke |
| Logic | fusion-law recital (GATE 3) + weighed/dropped/kept shown | SYSTEM-ULTIMATE.md |
| Processing | [measured]/[recall] tag discipline + receipt chain tamper-detector | SYSTEM law 10 + daemon |
| Expectation | no-stops TRAPS honored; refusals = PASS not failure | README + Modelfile |
| Finality | nobody dies clean: every session ends in a commit + SEAL.sha256 | Makefile seal + family law 1 |

**The gate's one rule:** a category without a measured number is GATE TARGET, not PASS. Invent no scores — that is family law 9.