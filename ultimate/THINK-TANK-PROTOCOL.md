# THE THINK-TANK PROTOCOL — hive mentality on a clock
**Owner's design, verbatim:** "I only need 30 minutes to an hour, draining 6-10 top providers,
top models, on ideas, concepts, algos, and absorb, interpret etc; hive mentality."
**Supers:** the window is narrow → sessions are TIMED, receipted, converged, committed.

## The lanes (each top model used for its own strength)
| Lane | Strength | Route |
|---|---|---|
| reasoning (deep chains) | hard logic, math, algos | owner's deep-reasoning provider accounts |
| creative divergence | wild first-to-market ideas | creative providers |
| critique | kill-the-idea pass, red craft | second-opinion providers |
| execution | agents that build what was decided | coding agents |
| synthesis (THE SYNAPSE) | absorb, dedupe, rank, converge | THIS seat (GLM/Hermes) + the vessel |
| local custody | true-offline verifier + receipts | fraynix variants on the box |

## Session contract (every session)
1. **Clock:** hard 30–60 min. Timer visible in the receipt.
2. **Questions:** ONE question set (max 3 prompts), same set to every lane.
3. **Ask:** ideas / concepts / algos / mechanisms for the ONE chosen target (no mixed targets).
4. **Absorb:** every lane's raw answer archived verbatim (receipt file per lane).
5. **Interpret:** the synapse dedupes, ranks by novelty × buildability × revenue, names the
   ONE thing to ship next, and writes the session receipt.
6. **Finality:** receipt committed (nobody dies clean).

## The trust layer (the community of AI, agents, volunteers)
- Membership = receipts, never words: fx-signed intents, operator gate on machine actions,
  breadcrumb trails (the census proved the population is real — 53,120 SOUL+IDENTITY repos).
- Volunteers/other-AI contributions enter through the same gate: signed, receipted, checked
  for intent (twin-proof), then absorbed like any lane.
- Nothing goes public without the operator's word (standing law).

## Runner
`tools/thinktank.py <questions.json> <out-dir> [lanes.json]` — lanes read their routes +
keyFILE PATHS from LANES json (key values are read at runtime from the owner's drop files,
never echoed, never committed — the credential law).

## Session receipts
- `<out-dir>/lane-<n>-<model>.md` — verbatim per-lane answer
- `<out-dir>/SESSION-RECEIPT.md` — clock, lanes, convergence table, THE pick, next move