"""Exact checks beside b4-p-parabolic-b7-zq-and-rational-points-reduction.md.

The leaf classifies the rational-existence question Z_Q of node P2 by its effective quantifier
complexity, and proves that the H16 structural hypotheses do not determine it.  This program
checks, in exact rational arithmetic, the arithmetic and algebraic parts:

  1. The finite-cover test (upper bound Q1 in Sigma^0_2): a finite rational cover of the
     compact section whose pieces carry rational lower bounds 1/3 and 1/4 on |Delta| has a
     positive least bound 1/4.  So "such a cover exists" is a decidable criterion for
     "Delta != 0 everywhere", the Sigma^0_1 half of the classification.
  2. The under-determination family (Theorem B): with theta' = 11/1000 + (8/1000) theta the
     intercept, the family on the section is v*_theta(d) = theta' + lam (d - d0), lam = 8/1000.
     If it takes a rational value r at a rational d, then theta' = r - lam (d - d0); so with
     lam, d0 rational, v*_theta(d) is rational at every rational d iff theta' is rational, and
     theta' is rational iff theta is (an affine map with rational coefficients).  The whole
     existence question of the family is the rationality of the single real theta.
  3. The rational member (theta = 0) of the family of Theorem B, v*_0(d) = 11/1000 +
     (8/1000) d, takes a rational value at every rational d.
  4. The family is strictly increasing and, at S = 10000, stays inside the H16 bracket for
     every theta in [0, 1]: a member with irrational theta is an admissible H16 graph.
  5. sqrt(2) is not rational: the finite table 2 q^2 is no perfect square for q <= 400, the
     face of the descent (the descent itself is the hand proof in the note).
  6. The half-interval step of the Sigma^0_2-completeness construction: a half of [0, 1]
     excludes a prescribed rational below, above, or at the midpoint.
  7. The Kepler stratum: S = 2 K t^2, v = 1/t gives F(0) = 0 and 2 K S a rational square, a
     rational point of the decoupled system inside the bracket.  Its membership is the
     decidable rational-square condition, the Sigma^0_1 stratum the barrier does not block.
  8. The L5' dimension window (residual r38): with dim M = n - 1 and 2 <= dim V_x <= n - 3,
     the codimension of V_x in M lies in [2, n - 3], nonempty exactly for n >= 5.

Exact rational only; no float.  The named sorries are the interfaces to other leaves and to
the two open questions Q1, Q2; they are listed at the end with their sources.
"""

from fractions import Fraction as Frac
from math import isqrt

from chemlean import *


def must(claim: bool) -> bool:
    """Exact rational claim. `show` ignores a false bool, so fail loudly."""
    if not claim:
        raise AssertionError("exact claim is false")
    return True


# ===================================================== 1. the finite-cover test (upper bound)


@theorem
def a_finite_rational_cover_with_positive_bounds_separates_zero():
    """A finite cover of the compact section by pieces carrying rational lower bounds 1/3
    and 1/4 on |Delta|.  The least bound, 1/4, is positive, so the existence of such a finite
    cover is a decidable (Sigma^0_1) certificate that Delta != 0 on the whole section: the
    arithmetic heart of "Q1 in Sigma^0_2"."""
    bounds = [Frac(1, 3), Frac(1, 4)]
    for b in bounds:
        must(b > 0)
    must(min(bounds) == Frac(1, 4))
    must(min(bounds) > 0)
    return True


# ============================================ 2. the under-determination family (Theorem B)


@theorem
def a_rational_value_is_carried_entirely_by_the_shift():
    """With theta' = 11/1000 + (8/1000) theta the intercept, v*_theta(q) = theta' + lam (q - d0).
    If it equals a rational r, then theta' = r - lam (q - d0).  So with lam, d0, q, r rational,
    a rational value of v*_theta at a rational q exists iff theta' is rational, and theta' is
    rational iff theta is: the family's existence question is the rationality of the single
    computable real theta."""
    theta, lam, d0, q, r = (unknown(n) for n in ("theta", "lam", "d0", "q", "r"))
    with given(theta + lam * (q - d0) == r):
        return show(theta == r - lam * (q - d0))


@theorem
def the_rational_member_hits_every_rational_section_state():
    """theta = 0, lam = 8/1000, d0 = 0 gives v*_0(d) = 11/1000 + (8/1000) d, rational at every
    rational d in K = [0, 1]: d = 0 -> 11/1000, 1/2 -> 3/200, 3/4 -> 17/1000, 1 -> 19/1000.  So
    the theta = 0 member meets the rational points and its Z_sec is nonempty."""
    lam, d0, lo = Frac(8, 1000), Frac(0), Frac(11, 1000)
    want = {
        Frac(0): Frac(11, 1000),
        Frac(1, 2): Frac(3, 200),
        Frac(3, 4): Frac(17, 1000),
        Frac(1): Frac(19, 1000),
    }
    for d, v in want.items():
        must(lo + lam * (d - d0) == v)
    return True


@theorem
def the_family_is_strictly_increasing_and_inside_the_bracket():
    """lam > 0 makes v*_theta strictly increasing in d.  At S = 10000 the H16 bracket in v^2
    is (1/S, 9/S) = (1/10000, 9/10000).  The member v*(d) = 11/1000 + (8/1000) theta +
    (8/1000)(d - d0) has v* in [11/1000, 27/1000] for every theta in [0, 1] and d in [0, 1],
    and v*^2 in [121/10^6, 729/10^6] inside the bracket.  So a member with any theta in
    [0, 1], rational or not, is an admissible H16 graph: the structure is the same for all."""
    lo = Frac(11, 1000)
    hi = Frac(11, 1000) + Frac(8, 1000) + Frac(8, 1000)
    must(hi == Frac(27, 1000))
    must(lo < hi)
    must(Frac(1, 10000) < lo * lo)
    must(hi * hi < Frac(9, 10000))
    d1, d2 = Frac(0), Frac(1)
    must(Frac(8, 1000) * (d1 - 0) < Frac(8, 1000) * (d2 - 0))
    return True


@theorem
def two_q_squared_is_never_a_square_for_q_up_to_400():
    """2 q^2 is no perfect square for 1 <= q <= 400.  This is the finite face of the descent
    that closes sqrt(2) irrational; the descent itself is the hand proof in the note (p^2 =
    2 q^2 forces p even, then q even, endlessly)."""
    for q in range(1, 401):
        n = 2 * q * q
        r = isqrt(n)
        must(r * r != n)
    return True


# ========================================= 3. the Sigma^0_2-completeness construction (Thm C)


@theorem
def a_half_interval_avoids_a_prescribed_rational():
    """[a, b] = [0, 1] has midpoint 1/2.  A rational below the midpoint (1/3) is excluded by
    the right half [1/2, 1]; one above (2/3) by the left half [0, 1/2]; the midpoint itself
    (1/2) by a half of a half, [3/4, 1].  Each step at most halves the width, and the new
    midpoint is a fresh candidate.  This finite nesting is the step that carves a prescribed
    rational out of a shrinking interval."""
    cases = (
        (Frac(1, 3), (Frac(1, 2), Frac(1)), Frac(1, 2)),
        (Frac(2, 3), (Frac(0), Frac(1, 2)), Frac(1, 2)),
        (Frac(1, 2), (Frac(3, 4), Frac(1)), Frac(1, 4)),
    )
    for q, half, width in cases:
        lo, hi = half
        must(lo < hi)
        must(not (lo <= q <= hi))
        must((hi - lo) == width)
        must(width <= Frac(1, 2))
    return True


# ===================================================== 4. the easy Kepler stratum (Sigma^0_1)


@theorem
def the_kepler_family_has_zero_outer_energy():
    """S = 2 K t^2, v = 1/t gives v^2 = 1/t^2 = 2K/(2K t^2) = 2K/S, for K, t > 0."""
    K, t = unknown("K", above=0), unknown("t", above=0)
    S = 2 * K * t**2
    with given(t > 0):
        return show((2 * K * t) ** 2 == 2 * K * S) and show(1 / t**2 == 2 * K / S)


@theorem
def the_kepler_stratum_has_a_decidable_rational_point():
    """K = 3, t = 2: S = 24, v = 1/2, F(0) = v^2 - 2K/S = 0, 2 K S = (2 K t)^2 a rational
    square (the F = 0 exception), the point rational and inside the bracket.  Its membership
    is the decidable rational-square condition 2KS = square, a Sigma^0_1 fact: this stratum
    the complexity barrier does not block."""
    Kc, tc = Frac(3), Frac(2)
    Sc, vc = 2 * Kc * tc**2, 1 / tc
    must(Sc == 24 and vc == Frac(1, 2))
    must(vc * vc == 2 * Kc / Sc)
    must((2 * Kc * tc) ** 2 == 2 * Kc * Sc)
    must(Frac(1, 24) < vc * vc < Frac(9, 24))
    return True


# ============================================= 5. the L5' dimension window (residual r38)


@theorem
def the_L5prime_dimension_window_has_codimension_two_to_n_minus_three():
    """M is the level of all classical integrals, dim M = n - 1.  r2-g9-t3 Theorem 5 gives
    dim V_x >= 2 and r2-g9-t3 Theorem 4 (with Corollary 5.1) gives dim V_x <= n - 3 for any
    finite P witness.  So the codimension of V_x in M, (n - 1) - dim V_x, lies in [2, n - 3]."""
    for n in (5, 6, 7, 8):
        dimM = n - 1
        dim_low, dim_high = 2, n - 3
        must(dimM - dim_high == 2)
        must(dimM - dim_low == n - 3)
        must(dim_low <= dim_high)
    return True


@theorem
def the_L5prime_window_is_empty_below_n_five():
    """n - 3 < 2 iff n < 5: no finite P witness for n <= 4, and the window is nonempty for
    n >= 5.  (The planar count of M is a hand count and is not used.)"""
    for n in (2, 3, 4):
        must(n - 3 < 2)
    return True


# ---------------------------------------------------------- interfaces, not shown here


@theorem
def delta_is_a_computable_real_on_the_rational_section_states():
    """Delta(x) = v - v*(d; S) is a computable real, uniformly on the rational states of the
    H16 family (c3-p2-s2-l1 Step A, on r2-g5-p2-open-searches-halt-off-sigma H16(a+), H16(c),
    J1, J3, J5).  The upper bound Q1 in Sigma^0_2 uses it."""
    return sorry("Delta uniformly computable on the rational section states (s2-l1 Step A)")


@theorem
def sigma_is_a_c1_graph_in_the_H16_family():
    """H16 (note 16) and Theorem C1 of p2-equality-is-stable-manifold: Sigma = {Delta = 0}
    is the graph of a C^1 function v*(.; S) in [1/sqrt S, 3/sqrt S).  A hand proof under
    review.  The H16 structural hypotheses used by Theorem B are these plus s2-l3's push."""
    return sorry("H16 (note 16) and C1 of p2-equality-is-stable-manifold")


@theorem
def a_rational_start_of_kind_P_exists():
    """Q1 of r2-g9-t3: open.  Theorem C shows it is Sigma^0_2-complete within the class
    satisfying the H16 structural hypotheses (so not settled by any finite certificate, nor
    by any Delta^0_2 procedure, uniformly over that class), but it neither proves nor
    refutes it for the true v*."""
    return sorry("open: whether kind P has a rational start (Q1)")


@theorem
def every_rational_P_start_has_dim_V_le_n_minus_three():
    """Q2 of r2-g9-t3 (= L5'): open.  Residual r38; untouched here, see the window [2, n-3]
    of the v1 leaf, Theorem 5.1."""
    return sorry("open: dimension bound for a rational P start (Q2 / L5')")


# Prints nothing; all claims are checked when the file is run.
@main
def checks():
    return "ok"
