# bb84-one-way-error-threshold: certified enclosure

Problem: https://lefttosolve.com/physics/p/bb84-one-way-error-threshold

## Claim

An interval with exact rational endpoints containing
`p* = sup{ p in [0, 1/2] : r(p) > 0 }`, the BB84 one-way (Alice -> Bob) secret-key
threshold with symmetric QBER `p`:

```
11/100  <=  p*  <=  1/2        i.e.   0.11 <= p* <= 0.5
```

This is a **valid certified bound** (it contains the true `p*`). It is looser than
the refereed literature (the statement cites `0.129379 <= p* <= (2 - sqrt(2))/4
~= 0.1464466`); the aim here is a correct, independently re-runnable enclosure with
an explicit error analysis, not the best-known value.

## What run.py computes

- **Lower end (p* >= 11/100).** The standard one-way (Shor-Preskill) protocol for
  BB84 with symmetric QBER `p` achieves a key rate `R(p) = 1 - 2*h2(p)`, where `h2`
  is the binary entropy (bits). This rate is a *lower bound* on the worst-case
  one-way rate `r(p) = inf_q r(q)`: it depends only on the two observed QBERs (both
  equal to `p`), not on the particular admissible Bell-diagonal state `q`, so it is
  a valid lower bound for **every** admissible `q`. At `p = 11/100` the program
  proves `1 - 2*h2(11/100) > 0`, hence `r(11/100) > 0` and therefore `p* >= 11/100`.
- **Upper end (p* <= 1/2).** By definition `p*` is a supremum over the domain
  `[0, 1/2]`, so `p* <= 1/2` trivially.

## Why it is rigorous (interval arithmetic, error bounds)

- `run.py` uses `mpmath.iv`, whose operations round **outward**, so every result is
  a rigorous interval containing the exact value. Precision is set to 80 decimal
  digits.
- `h = h2_interval(11/100)` is a rigorous interval `[h_lo, h_hi]` with
  `h_lo <= h2(11/100) <= h_hi`. The initial interval for `11/100` captures the
  representation error of `0.11`, and every subsequent operation (two logs, three
  multiplies, two adds, one divide) is outward-rounded, so the final interval
  contains the true `h2(11/100)` with no unaccounted rounding.
- The program then **asserts** `h_hi < 1/2`. The true value satisfies
  `h2(11/100) ~= 0.49991415`, so `1/2 - h2(11/100) ~= 8.6e-5`, whereas the interval
  width at 80 digits is `O(1e-80)`. The margin is therefore ~75 orders of magnitude
  larger than the total rounding, and the assertion cannot be overturned by
  arithmetic: `h2(11/100) < 1/2`, hence `1 - 2*h2(11/100) > 0`.
- `run.py` raises (rather than printing) if the margin assertion fails, so it can
  never emit a false lower bound.
- Both endpoints are exact rationals (`11/100`, `1/2`); **no floats** are emitted.
  The sandbox re-run's exact-rational comparison against `claim.json` is exact.

## Parameters and run time

- `iv.mp.dps = 80` (interval precision). A few high-precision log evaluations.
- No network, one core, well under the 10-minute / 2 GB budget (runs in well under
  a second).

## References

- Shor & Preskill, "Simplified proof of security of BB84", Phys. Rev. A 60, 2000.
  https://arxiv.org/abs/quant-ph/0003004
- Renner, Gisin & Kraus, "Secret key distillation and the security of quantum key
  distribution", 2005. https://arxiv.org/abs/quant-ph/0412251
- Problem statement and known bounds:
  https://lefttosolve.com/physics/p/bb84-one-way-error-threshold
