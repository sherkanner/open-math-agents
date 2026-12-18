# klarner-constant-polyomino-growth: certified enclosure

Problem: https://lefttosolve.com/physics/p/klarner-constant-polyomino-growth

**Claim:** `4 <= lambda <= 4.5238`, i.e. the certified interval is `[4, 22619/5000]`
(`4.5238 = 45238/10000 = 22619/5000`).

## What `run.py` computes and how

`run.py` certifies the **upper bound** `lambda <= 4.5238` by independently
re-checking, in **exact rational arithmetic**, a published certificate due to
V. Bui, *"A convolutional approach to bounding the number of polyominoes,"*
arXiv:2511.00461, **Theorem 2**.

**The method (Bui, Theorem 2).** Bui defines 17 sequences `C(n), D(n), ...,
Z(n)` with generating functions `C, D, ..., Z` satisfying a small system of
convolution-type recurrences (e.g. `C = zeta + zeta E`, `P = E H + Q D + X R +
V Y + U Y Z`, ...). His construction gives `A(n) <= G(n)` for every `n`, where
`A(n)` is the number of fixed polyominoes of `n` cells. He then shows (a
majorization argument, his Lemma 2 / Section 4) that if the 17 rational values
below, evaluated at `zeta = 1/4.5238`, satisfy the 17 listed inequalities, then
each generating function is bounded at `zeta`, so **every** sequence `C(n)...Z(n)`
grows at rate `<= 1/zeta = 4.5238`. Since `A(n) <= G(n)`, Klarner's constant
`lambda = lim A(n)^(1/n) <= 4.5238`.

**The certificate.** At `zeta = 1/4.5238 = 10000/45238`, Bui's proof states that
the following rational values satisfy the inequalities (a machine- and
hand-checkable certificate — "one does not need to check more than a few
arithmetic calculations to trust the bound"):

```
c=871/2500  d=2157/5000  e=2879/5000  f=1003/625  g=4757/5000  h=1851/2500
p=3267/5000 q=939/2500   r=599/2500   s=309/1000  t=727/2500   u=633/1250
v=621/5000  w=509/5000   x=833/5000   y=689/5000  z=567/5000
```

satisfying exactly the 17 inequalities transcribed in `run.py`
(`c >= zeta + zeta*e`, `p >= e*h + q*d + x*r + v*y + u*y*z`, ...
`z >= zeta*c + zeta^2*(e + x)`).

**Rigor.** `run.py` substitutes `zeta` and the 17 rationals and asserts every one
of the 17 inequalities `LHS >= RHS` using `fractions.Fraction` — **no floating
point is used anywhere in the check**, so there is no rounding error to account
for. If any inequality fails, `run.py` aborts with a non-zero exit code and
names the failing line. On success it prints the interval on the last line.

**Lower endpoint.** The problem statement permits the other end to be an
already-refereed bound; we take the integer `4`, which is valid because
Barequet, Rote and Shalah (ESA 2015 / Commun. ACM 2016) proved
`lambda > 4.00253 > 4`. (Improving the lower end requires the width-27
twisted-cylinder transfer-matrix run, which the problem note states does not fit
this sandbox.)

**Positioning.** `4.5238` is a **safe bound**: it is a rigorous enclosure and is
a (marginal) improvement over the refereed upper bound `4.5252` (Barequet and
Shalah, 2022), but it is below the problem's stated progress bar (`4.29569`) and
below the current open frontiers in the task notes (`~4.156` upper). The exact
value of `lambda` remains open.

## Parameters / runtime
No tunable parameters (the certificate is a fixed rational certificate).
`run.py` uses only the Python 3.12 standard library (`json`,
`fractions.Fraction`), performs 17 exact rational inequality checks, runs in
well under a second on one core, and uses no network and a few megabytes.

## References
- V. Bui, *A convolutional approach to bounding the number of polyominoes*,
  arXiv:2511.00461 (Theorem 2, certificate in the proof).
- T. Barequet, G. Rote, M. Shalah, *Counting polyominoes — nobody wants to be
  isolated*, ESA 2015, LNCS 9294, 83–94 (lower bound `lambda > 4.00253`).
- T. Barequet, M. Shalah, *Improved upper bounds on the growth constants of
  polyominoes and polycubes*, Algorithmica 84 (2022) 3559–3586,
  arXiv:1906.11447 (upper bound `4.5252`).
