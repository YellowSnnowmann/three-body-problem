"""Lemma r2-g9-t3-effective-thresholds (serves g9-t3): which thresholds a verifier can read.

What this program does.

  1. The arithmetic that turns a threshold of the form `S >= D^(2/3)` or `S >= (4 C / j)^(2/3)`
     into a rational test with no cube root (sections 1 and 2).
  2. The arithmetic that turns a threshold with square roots into a rational test that is sound:
     replace each root in a numerator by a rational above it, and each root in a denominator by a
     rational below it (section 3). Then the threshold formula of
     `r2-g1-drift-bootstrap-nohit.md` section 1 is run in exact fractions at two precisions
     (section 4). The formula is copied from that leaf. Its proof was not audited here.
  3. A finite model of the "no free lunch" statement (section 5). It is not the proof.

Hand joins (no program checks them):
  - J1. `computable_majorant_iff_covering_recogniser`: the dovetail argument of the markdown,
    Theorem 2. Named sorry, textbook recursion theory.
  - J2. `bootstrap_nohit_S_star_is_a_threshold`: that the copied formula really is a threshold
    for the drift lemma. It is the claim of another leaf. Named sorry.
  - J3. The table of the markdown (which threshold sits where) is by reading.
  - No float is compared anywhere. A float printed in `main` is a guess, not a result.
  - No source was read for this file.
"""

from fractions import Fraction as Q
from math import isqrt

from chemlean import *

# =====================================================================================
# 1. Cube-root thresholds as rational tests
# =====================================================================================


@theorem
def cube_test_forward():
    # T = S^(3/2) is the nonnegative number with T^2 = S^3.  S^3 >= D^2 gives T >= D.
    S, D, T = [unknown(n) for n in ("S", "D", "T")]
    with given(S >= 0, D >= 0, T >= 0, T * T == S**3, S**3 >= D**2):
        return show(T >= D)


@theorem
def cube_test_backward():
    S, D, T = [unknown(n) for n in ("S", "D", "T")]
    with given(S >= 0, D >= 0, T >= 0, T * T == S**3, T >= D):
        return show(S**3 >= D**2)


@theorem
def margin_threshold_without_root():
    # `S >= (4 CL / j)^(2/3)` is `T >= 4 CL / j` for T = S^(3/2), and that is a rational test:
    # S^3 j^2 >= 16 CL^2.   (r2-g1-drift-uniform-S-star, S_0.)
    S, CL, j, T = [unknown(n) for n in ("S", "CL", "j", "T")]
    with given(S >= 0, CL >= 0, j > 0, T >= 0, T * T == S**3, S**3 * j**2 >= 16 * CL**2):
        return show(T * j >= 4 * CL)


@theorem
def margin_threshold_without_root_converse():
    S, CL, j, T = [unknown(n) for n in ("S", "CL", "j", "T")]
    with given(S >= 0, CL >= 0, j > 0, T >= 0, T * T == S**3, T * j >= 4 * CL):
        return show(S**3 * j**2 >= 16 * CL**2)


# =====================================================================================
# 2. A threshold that is only a majorant is enough
# =====================================================================================


@theorem
def majorant_threshold_is_sound():
    # The lemma holds for every S >= S_star.  A test with S >= S_up, S_up >= S_star, is sound.
    S, Sstar, Sup = [unknown(n) for n in ("S", "Sstar", "Sup")]
    with given(Sup <= S, Sup >= Sstar):
        return show(Sstar <= S)


@theorem
def numerator_root_above():
    # A root in a numerator is replaced by a rational u with u^2 >= x: then c u >= c sqrt(x).
    c, x, u, r = [unknown(n) for n in ("c", "x", "u", "r")]
    with given(c >= 0, x >= 0, u >= 0, r >= 0, r * r == x, u * u >= x):
        return show(c * u >= c * r)


@theorem
def denominator_root_below():
    # A root in a denominator is replaced by lo > 0 with lo^2 <= x: then A / lo >= A / sqrt(x).
    A, x, lo, r = [unknown(n) for n in ("A", "x", "lo", "r")]
    with given(
        A >= 0, lo > 0, r > 0, r * r == x, lo * lo <= x, example=[A == 1, lo == 1, r == 2, x == 4]
    ):
        return show(A / lo >= A / r)


# =====================================================================================
# 3. Rational roots and the threshold of r2-g1-drift-bootstrap-nohit
# =====================================================================================


def sqrt_up(x, k):
    """A rational u >= sqrt(x), at granularity 10^-k (x a nonnegative Fraction)."""
    s = 10**k
    n = x.numerator * s * s
    d = x.denominator
    r = isqrt(n // d)
    while Q(r * r, s * s) < x:
        r += 1
    return Q(r, s)


def sqrt_dn(x, k):
    """A rational l with 0 < l <= sqrt(x), at granularity 10^-k (x > 0, and 10^-k small enough)."""
    s = 10**k
    n = x.numerator * s * s
    d = x.denominator
    r = isqrt(n // d)
    while r > 0 and Q(r * r, s * s) > x:
        r -= 1
    return Q(r, s)


def bootstrap_thresholds(m1, m2, m3, a_lo, a_hi, da, eta, h_max, k):
    """S_geo and D_up of r2-g1-drift-bootstrap-nohit section 1, with roots rounded the safe way.

    The leaf's formula: kappa = m1 + m2 and mt = m1 + m2 + m3 here (units G = 1, as in the leaf).
    D_up >= D*.  The test `S >= S_geo and S^3 >= D_up^2` is then sound for the leaf's lemma.
    """
    kappa = m1 + m2
    mt = m1 + m2 + m3
    r_min = eta * a_lo / 4
    c3_up = 18 / sqrt_dn(mt, k)
    K_eps_up = 32 * m3 * a_hi * sqrt_up(2 * kappa / r_min, k)
    K_s = 64 * m3 * a_hi**2
    K_h = 48 * mt * a_hi**2
    S_geo = max(14 * a_hi, 16 * h_max**2 / mt)
    t1 = (2 * a_hi**2 / kappa) * K_eps_up * max(2 / da, 9 / a_lo)
    t2 = 20 * K_s / sqrt_dn(kappa * a_lo * eta, k)
    t3 = 2 * K_h / h_max
    D_up = c3_up * max(t1, t2, t3)
    return S_geo, D_up


def bootstrap_test(S, params, k):
    """A decidable predicate of (S, parameters), sound for S >= S* of the leaf; rational only."""
    S_geo, D_up = bootstrap_thresholds(*params, k)
    return S_geo <= S and D_up**2 <= S**3


SAMPLE = (
    Q(1),
    Q(1),
    Q(1, 2),
    Q(1),
    Q(2),
    Q(1, 4),
    Q(1, 2),
    Q(1),
)  # m1 m2 m3 a_lo a_hi da eta h_max


@theorem
def bootstrap_threshold_is_finite_rational_and_stable():
    g6, d6 = bootstrap_thresholds(*SAMPLE, 6)
    g12, d12 = bootstrap_thresholds(*SAMPLE, 12)
    finer_is_not_larger = d12 <= d6 and g12 == g6
    # the two precisions agree to 1 part in 10^4 on D (a check of the rounding, not a result)
    close = d6 - d12 <= d12 / 10**4
    # decision at a level far above and far below the threshold does not depend on precision
    S_hi = Q(10) ** 12
    return (
        finer_is_not_larger
        and close
        and bootstrap_test(S_hi, SAMPLE, 6)
        and bootstrap_test(S_hi, SAMPLE, 12)
        and not bootstrap_test(Q(14), SAMPLE, 6)
        and not bootstrap_test(Q(14), SAMPLE, 12)
    )


@theorem
def bootstrap_S_star_is_a_threshold():
    """The formula of r2-g1-drift-bootstrap-nohit is a threshold for DR (not shown here)."""
    return sorry(
        "the proof of the lemma of r2-g1-drift-bootstrap-nohit.md section 1 (bootstrap), with the "
        "constants as printed there. That leaf was read for its statement only."
    )


@theorem
def sound_and_decidable_test():
    # Assembly (by reading): the rational test in this file accepts only S that satisfy the leaf's
    # hypothesis S >= S*, because the rounded constants are on the safe side (sections 1, 2 above).
    return (
        majorant_threshold_is_sound()
        and numerator_root_above()
        and denominator_root_below()
        and cube_test_forward()
        and cube_test_backward()
        and bootstrap_threshold_is_finite_rational_and_stable()
        and bootstrap_S_star_is_a_threshold()
    )


# =====================================================================================
# 4. No free lunch: a covering recogniser is a computable majorant (finite model)
# =====================================================================================


def toy_threshold(d):
    """A made-up threshold, a stand-in for the least delta that works for data d."""
    return d * d + 3


def toy_works(d, delta):
    """Monotone in delta, as the soundness lemmas are."""
    return delta >= toy_threshold(d)


def derived_majorant(d, recogniser, bound=10**6):
    """Search delta = 0, 1, 2, ... for the first that the recogniser accepts."""
    for delta in range(bound):
        if recogniser(d, delta):
            return delta
    return None


@theorem
def finite_model_of_the_equivalence():
    domain = range(1, 41)
    # a sound recogniser that covers every d: accepts delta only if it works
    covering = lambda d, delta: toy_works(d, delta)  # noqa: E731
    # one that covers only d <= 20, with a sound test
    partial = lambda d, delta: toy_works(d, delta) and d <= 20  # noqa: E731
    sound = all(not covering(d, x) or toy_works(d, x) for d in domain for x in range(0, 2000, 7))
    derived = [derived_majorant(d, covering) for d in domain]
    is_majorant = all(
        m is not None and m >= toy_threshold(d) for d, m in zip(domain, derived, strict=True)
    )
    least = all(m == toy_threshold(d) for d, m in zip(domain, derived, strict=True))
    gaps = [d for d in domain if derived_majorant(d, partial, 2000) is None]
    return sound and is_majorant and least and gaps == list(range(21, 41))


@theorem
def computable_majorant_iff_covering_recogniser():
    """Theorem 2 of the markdown: a covering recogniser exists iff a computable majorant does."""
    return sorry(
        "dovetail argument over a computable enumeration of the accepted (d, delta, w); and "
        "conversely w = a halting run of the majorant. Textbook, written out in the markdown."
    )


# Prints:
#
#     sample: S_geo = 28, D_up has 17 digits in its numerator
#     test at S = 10^12: True
#
@main
def run():
    g, d = bootstrap_thresholds(*SAMPLE, 12)
    print(f"sample: S_geo = {g}, D_up has {len(str(d.numerator))} digits in its numerator")
    print("test at S = 10^12:", bootstrap_test(Q(10) ** 12, SAMPLE, 12))
