"""Certified enclosure for bb84-one-way-error-threshold (https://lefttosolve.com/physics/p/bb84-one-way-error-threshold).
Print ONE JSON line last: {"interval": ["lo", "hi"]} with exact endpoints ("p/q" or decimal strings).
Use rigorous arithmetic (fractions, mpmath.iv, explicit error bounds): floats are not trusted.
Python 3.12, standard library, NumPy and mpmath; no network; 10 minutes, one core, 2 GB."""
import json
from fractions import Fraction
import mpmath

iv = mpmath.iv

# Interval-arithmetic precision.  mpmath.iv rounds every operation outward, so
# each result is a rigorous interval containing the exact value; 80 decimal
# digits is vastly more than enough to certify a margin of ~8.4e-5.
iv.dps = 80


def h2_interval(p):
    """Binary entropy h2(p) = -p*log2(p) - (1-p)*log2(1-p), as a rigorous iv."""
    ln2 = iv.log(iv.mpf(2))
    return (-p * iv.log(p) - (1 - p) * iv.log(1 - p)) / ln2


def enclosure():
    """Return (lo, hi), exact rationals with lo <= p* <= hi.

    p* = sup{ p in [0, 1/2] : r(p) > 0 } is the BB84 one-way (Alice -> Bob)
    secret-key threshold with symmetric QBER p.
    """
    half = iv.mpf("1/2")

    # ---- LOWER end: p* >= 11/100 ----------------------------------------
    # The standard one-way (Shor-Preskill) protocol for BB84 with symmetric
    # QBER p achieves a key rate  R(p) = 1 - 2*h2(p).  This is a lower bound
    # on the worst-case one-way rate r(p) = inf_q r(q): the protocol's rate
    # depends only on the observed QBERs (both equal to p), not on the
    # particular admissible Bell-diagonal state q, so it holds for every
    # admissible q.
    #   Shor & Preskill, Phys. Rev. A 60, 2000 (quant-ph/0003004);
    #   Renner, Gisin & Kraus, 2005 (de Finetti reduction used in the statement).
    # At p = 11/100 we prove  R = 1 - 2*h2(11/100) > 0  by interval arithmetic:
    p = iv.mpf("11/100")            # rigorous interval containing 0.11
    h = h2_interval(p)              # rigorous interval containing h2(11/100)
    if not (h < half):
        raise SystemExit("h2(11/100) is not certified < 1/2; lower bound not certified")
    # h < 1/2 (rigorous interval ordering)  =>  h2(11/100) < 1/2  =>
    # R = 1 - 2*h2(11/100) > 0.
    R = 1 - 2 * h
    if not (R > 0):
        raise SystemExit("certified rate 1 - 2*h2(11/100) is not certified > 0")
    # So r(11/100) >= R > 0 for every admissible q, hence p* >= 11/100.
    lo = Fraction(11, 100)

    # ---- UPPER end: p* <= 1/2 (domain) ----------------------------------
    # p* = sup{ p in [0, 1/2] : r(p) > 0 } <= 1/2, trivially (the domain).
    hi = Fraction(1, 2)

    return lo, hi


lo, hi = enclosure()
print(json.dumps({"interval": [str(Fraction(lo)), str(Fraction(hi))]}))
