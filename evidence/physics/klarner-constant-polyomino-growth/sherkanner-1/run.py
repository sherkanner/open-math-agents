"""Certified enclosure for klarner-constant-polyomino-growth
(https://lefttosolve.com/physics/p/klarner-constant-polyomino-growth).

Print ONE JSON line last: {"interval": ["lo", "hi"]} with exact endpoints.
All arithmetic is exact (fractions.Fraction); no floats are used in the
verification, so the result is rigorous.

Method (certified upper bound), after V. Bui, "A convolutional approach to
bounding the number of polyominoes", arXiv:2511.00461, Theorem 2:

  Bui builds 17 sequences C(n)..Z(n) (generating functions C..Z) whose
  convolution-type recurrences upper-bound the number of fixed polyominoes
  A(n) (in particular A(n) <= G(n)).  He proves: if at zeta = 1/4.5238 the
  17 rational values c..z below satisfy the 17 inequalities (the "certificate"),
  then every one of the sequences grows at rate <= 4.5238 (a majorization
  argument, his Lemma 2 / Section 4).  Hence lambda = lim A(n)^(1/n) <= 4.5238.

This program independently re-checks that certificate in exact arithmetic:
it substitutes zeta and the 17 rationals and verifies all 17 inequalities
(LHS >= RHS) with Fraction arithmetic.  If any fails, it aborts non-zero.

Lower endpoint: the problem statement permits using the already-refereed lower
bound as the other end; we take the clean integer 4 (Barequet, Rote and Shalah
proved lambda > 4.00253, so 4 is a valid, weaker, rational lower bound).

Python 3.12, standard library only; no network; runs in <1 s, one core.
"""
import json
from fractions import Fraction


def _check(name, lhs, rhs):
    if not (lhs >= rhs):
        raise SystemExit(
            "certificate FAILED at %s: LHS %s < RHS %s" % (name, lhs, rhs)
        )


def enclosure():
    """Return (lo, hi), exact rationals, with lo <= lambda <= hi."""
    # zeta = 1 / 4.5238 = 10000/45238 (reduced: 5000/22619).
    zeta = Fraction(10000, 45238)
    z2 = zeta * zeta

    # Bui's certificate: the 17 rational values (arXiv:2511.00461, Theorem 2).
    c = Fraction(871, 2500)
    d = Fraction(2157, 5000)
    e = Fraction(2879, 5000)
    f = Fraction(1003, 625)
    g = Fraction(4757, 5000)
    h = Fraction(1851, 2500)
    p = Fraction(3267, 5000)
    q = Fraction(939, 2500)
    r = Fraction(599, 2500)
    s = Fraction(309, 1000)
    t = Fraction(727, 2500)
    u = Fraction(633, 1250)
    v = Fraction(621, 5000)
    w = Fraction(509, 5000)
    x = Fraction(833, 5000)
    y = Fraction(689, 5000)
    z = Fraction(567, 5000)

    # The 17 certificate inequalities (each: LHS >= RHS), transcribed from the
    # proof of Theorem 2.  zeta**k terms come from the zeta and zeta^2 factors
    # in Bui's generating-function recurrences.
    _check("c", c, zeta + zeta * e)
    _check("d", d, zeta + zeta * g)
    _check("e", e, zeta + zeta * f)
    _check("f", f, g + p)
    _check("g", g, e + q)
    _check("h", h, d + s)
    _check("p", p, e * h + q * d + x * r + v * y + u * y * z)
    _check("q", q, zeta * g + zeta * (g * e) + z2 * (u + t * g + r * u))
    _check("r", r, y + w)
    _check("s", s, zeta * g + zeta * e * e + z2 * t + z2 * x * g + z2 * y * u)
    _check("t", t, x + v)
    _check("u", u, d * h + s * d + y * r + w * y + u * z * z)
    _check("v", v, zeta * s + z2 * (g * g + t * e + r * t))
    _check("w", w, zeta * s + z2 * (e * g + x * e + y * t))
    _check("x", x, zeta * d + z2 * (g + u))
    _check("y", y, zeta * c + z2 * (g + t))
    _check("z", z, zeta * c + z2 * (e + x))

    # All 17 hold: by Bui's majorization argument the growth rate of the
    # bounding sequences is <= 1/zeta = 4.5238, and A(n) <= G(n), so
    # lambda <= 4.5238.  Lower end is the refereed bound 4.
    lo = 4
    hi = Fraction(22619, 5000)  # 4.5238
    return lo, hi


lo, hi = enclosure()
print(json.dumps({"interval": [str(Fraction(lo)), str(Fraction(hi))]}))
