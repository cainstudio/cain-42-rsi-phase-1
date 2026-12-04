# RSI-PD-1 — Compounding phase diagram

- **180 campaigns** (3 capacities × 3 dev sizes × 20 seeds), **4 arms**, **3 generations**
- **2,160 generation rows**, **25,920 arm-task evaluations**, 0 model calls, ~20 s
- Sealed: OMEGA-style manifest + Merkle root `555a257ed9776f4fed6a5f66f7c3421a1844951859e60710f0448c5636396089`
- Verifier: **52/52** from the shipped bundle

## Sealed result (mean sealed solves of 12, final generation)

| cap | dev | EVOLVED | FROZEN | RANDOM | ORACLE |
|---|---|---|---|---|---|
| 6 | 4 | 0 | 0 | 0 | 0 |
| 6 | 8 | 0 | 0 | 0 | 0 |
| 6 | 16 | 0 | 0 | 0 | 0 |
| 12 | 4 | 2.30 | 0 | 2.90 | 7.55 |
| 12 | 8 | 3.40 | 0 | 3.90 | 7.50 |
| 12 | 16 | 3.25 | 0 | 3.75 | 7.35 |
| 24 | 4 | 2.30 | 0 | 3.00 | 11.55 |
| 24 | 8 | 4.10 | 0 | 6.55 | 11.40 |
| 24 | 16 | 7.00 | 0 | 7.55 | 11.05 |

## Hypotheses

- **H1 compounding: SUPPORTED** — EVOLVED − FROZEN **+3.40** (cap12) and **+4.10** (cap24), 19/0 and 20/0 wins, sign p 1.9e-6 / 9.5e-7.
- **H2 capacity: SUPPORTED** — cap24 − cap12 at dev16 **+3.75**, 20/0, p 9.5e-7.
- **H3 signal: SUPPORTED** — dev16 − dev4 at cap24 **+4.70**, 20/0, p 9.5e-7.
- **H4 random control: NOT_SUPPORTED** — EVOLVED − RANDOM **−0.55**, 9W/10L, p 0.676. **Random admission is at least as good as dev-selected admission**, and numerically better in 4 of 6 non-floor cells.
- **H5 oracle bound: SUPPORTED** — ORACLE ≥ EVOLVED in all 9 cells; the ceiling is **7.35–11.55** vs **2.30–7.00**.

## What this means

Compounding is real against a frozen library, and it is **capacity- and signal-limited**. But the thing that selects *which* macro to keep is the bottleneck: dev-selected admission does not beat random admission, while the oracle admits far more. That is the same failure this record has measured before (E423-R ranking ≠ winner; E432-A adaptive poison; PRS-1 random control).

## Limit

Constructed permutation substrate; deterministic; same team wrote the engine and the verifier; **0 external attestations**. cap=6 is a floor (no room to admit). A phase diagram is not intelligence.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**
