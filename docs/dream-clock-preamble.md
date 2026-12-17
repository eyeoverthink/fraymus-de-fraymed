# DREAM CLOCK-PREAMBLE — spec for the dreamer wake sequence (directive #6)

Owner directive 2026-11-02, after the 2026-11-01 incident (an instance moved the
system clock ~1h behind during the campaign; dreams may have consumed a skewed
clock with no way to say so).

## The two-sided honesty model

The model CANNOT be trusted to know the time. Enforcement is therefore two-sided:

1. GROUND TRUTH (measured, this box): `tools/clock_honesty.py`
   - measures local clock vs an HTTP Date reference (falls back to W32Time
     last-sync at most 600s old; else UNKNOWN)
   - verdicts: timestamp-ok | UTC-SUSPECT (DRIFT or UNKNOWN both mean suspect)
   - never invents a reference; no network = no blessing
2. MODEL SIDE (at dream time, in the wake prompt): the dreamer writes a `clock:`
   block from what the HARNESS TELLS IT — never from its own sense of time.
   The harness inserts the measured reference as wake context; the model echoes
   it verbatim and marks anything it could not verify as UTC-SUSPECT.

## Block the model must emit (frontmatter of every dream)

```yaml
clock:
  status:  # OK | DRIFT | UNKNOWN   (copied from the wake context)
  local_utc:  # only if provided by the harness
  ref_utc:  # only if provided
  drift_s:  # only if both sides are present
  ref_source:  # what the harness named, else "none"
  verdict:  # timestamp-ok | UTC-SUSPECT
```

## Wake preamble text (goes into the Modelfile SYSTEM / wake prompt)

CLOCK SANITY — before every dream: you cannot know the time. Your internal sense
of date and time is UNVERIFIED. Use ONLY the clock reference the harness provides
in your wake context. If it says status UNKNOWN (or provides none), write
status: UNKNOWN, verdict: UTC-SUSPECT, and make NO dated claims in the dream body
— no "today", "yesterday", no year numbers — except when quoting a source. When
the body must reference the past, cite the artifact instead of a date: dream
number, plan number, ledger line. An unmeasurable clock is SUSPECT, not assumed.

## Post-write enforcement (ground truth, model-independent)

After the daemon writes dreams/NNNN-*.md, before signing/posting:

    python tools/dream_seal.py seal dreams/<file>.md

This: (1) hashes the file into chains/dreams.record.jsonl (locked append), (2)
records the MEASURED clock next to the CLAIMED clock — any contradiction is a
permanent `clock-claim-mismatch` class on the record, (3) refuses nothing silently:
every dream is either sealed with its evidence or left visibly unsealed. Later
prose edits break verification loudly (`python tools/dream_seal.py verify`).

## Verified status (2026-11-02, measured)

- selftest 5/5 clock verdicts + 6/6 seal behaviors, doctrine-pure
- live check: drift -0.53s vs https://www.google.com → timestamp-ok
- all 19 existing dreams sealed (imported-pre-chain), chain n=19, verify ok