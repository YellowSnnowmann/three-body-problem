"""Exact checks for the lemma b4-m1-margin-positive-03-tail-pivot.
Group m1-margin; residual m1-margin-r40 (compact-tail spin floor).  Node M1 of
LEAF_B.md outside subtree H, in the S2/M0 compact-tail reading.

This program checks, by exact rational arithmetic only, the parts of the tail
pivot that are algebra:

  A. Homographic gaps scale with the homothety factor rho: positions x_i = rho
     a_i give r_ij = rho |a_i - a_j|.  So the gap floor of a homographic tail is
     (inf rho) times a fixed shape constant phi_min = min |a_i - a_j| (section 3).
  B. The homothetic scale rho is a Kepler conic rho(theta) = p/(1 + e cos theta);
     its periapse is p/(1 + e) and its apoapse p/(1 - e), both positive for e < 1
     (section 3).
  C. The gap floor from a spin floor: gmin >= sigma_0^2 / (2 kappa) with
     kappa = G m_i m_j (m0-pair-floor-from-spin, corrected form), on a tail
     with the pair two-body energy eps <= 0 (section 6).
  D. The Lemma S' isolation arithmetic: a gap below rho/2 forces both other gaps
     above rho/2, since min = max - |diff| and |diff| <= the small gap
     (m0-tail-spin-floor section 5; section 6).
  E. The C4 Euler example's floor 225/226 is a positive rational below 1
     (section 3; quoted from C4, not re-derived).
  F. The Cantor-lemma toy: the ternary Cantor set is closed and nowhere dense,
     yet contains the rational 1/4 = 0.020202..._3.  So no soft (open/closed)
     property of the real fibre decides rational membership (section 5).
  G. Theorem E toy: a continuous lower bound f <= g with g = 0 on Hit is <= 0 on
     closure(Hit); a rational safe start that is a limit of hitting starts gets no
     positive continuous floor (m0-tail-spin-floor Theorem E; section 5).

Named sorries (hand proofs in the md):
  * homographic_reduces_to_a_kepler_conic  (md section 3)
  * c3_star_classification                 (md section 4; the Moeckel-type input)
  * a_floored_start_in_the_stable_set_of_a_floored_set (md section 5)
  * the_pivot_for_rational_starts          (md section 7; THE open core)

No float literal appears.  No source outside the repo is used.
"""

from fractions import Fraction

from chemlean import *

# ==================================================================================================
# A. Homographic gaps scale with rho (section 3, Theorem 1).
# ==================================================================================================


def _dist2(P, Q):
    """Squared distance in the plane, exact for rational coordinate pairs."""
    return sum((p - q) ** 2 for p, q in zip(P, Q, strict=True))


@theorem
def homographic_gaps_scale_with_rho():
    """Positions x_i = rho a_i give r_ij = rho |a_i - a_j| for every pair, so the
    smallest gap is rho times a fixed shape constant phi_min.  Checked exactly for
    the rational shape a = ((0,0),(1,0),(2,3)) and rho = 5/7, all nine pairs."""
    a = [(Fraction(0), Fraction(0)), (Fraction(1), Fraction(0)), (Fraction(2), Fraction(3))]
    rho = Fraction(5, 7)
    x = [(rho * p, rho * q) for (p, q) in a]
    return all(
        _dist2(x[i], x[j]) == rho**2 * _dist2(a[i], a[j]) for i in range(3) for j in range(3)
    )


@theorem
def the_shape_constant_is_the_smallest_pair_distance():
    """phi_min = min over pairs of |a_i - a_j| is rho-free.  For the shape above the
    three squared distances are 1, 13, 10, so phi_min^2 = 1 and phi_min = 1."""
    a = [(Fraction(0), Fraction(0)), (Fraction(1), Fraction(0)), (Fraction(2), Fraction(3))]
    pairs = [(0, 1), (0, 2), (1, 2)]
    d2 = [_dist2(a[i], a[j]) for (i, j) in pairs]
    return d2 == [Fraction(1), Fraction(13), Fraction(10)] and min(d2) == Fraction(1)


# ==================================================================================================
# B. The homothetic scale is a Kepler conic (section 3).
# ==================================================================================================


@theorem
def conic_periapse_and_apoapse_are_positive():
    """rho(theta) = p/(1 + e cos theta) has periapse p/(1 + e) at theta = pi and
    apoapse p/(1 - e) at theta = 0.  With p > 0, 0 <= e < 1 both are positive and
    finite, so a bounded homographic tail has a positive gap floor.  Checked exactly
    for p = 3/2, e = 1/2: periapse 1, apoapse 3."""
    p, e = Fraction(3, 2), Fraction(1, 2)
    rmin = p / (1 + e)
    rmax = p / (1 - e)
    return rmin == Fraction(1) and rmax == Fraction(3) and rmin > 0 and rmax > rmin


@theorem
def a_negative_energy_conic_has_eccentricity_below_one():
    """For a Kepler conic, e^2 = 1 + 2 E_rho j^2 / mu^2.  With E_rho < 0 the
    eccentricity satisfies 0 <= e < 1 (ellipse) precisely when the radial energy is
    negative; the branch condition is exactly E_rho < 0.  Exact exponent check on the
    discriminant: the periapse formula p/(1+e) is finite iff e != -1, i.e. always for
    e < 1.  p = j^2/mu > 0 needs j != 0, the L != 0 hypothesis."""
    j2, mu = Fraction(9, 4), Fraction(3)
    p = j2 / mu
    E_rho = Fraction(-1, 8)
    disc = 1 + 2 * E_rho * j2 / mu**2
    return p == Fraction(3, 4) and 0 < disc < 1


# ==================================================================================================
# C. Gap floor from a spin floor (section 6).  kappa = G m_i m_j.
# ==================================================================================================


@theorem
def gap_floor_from_spin_floor():
    """On a tail with the pair two-body energy eps <= 0 and specific pair spin
    |s| >= sigma_0, the pair gap obeys g_P >= sigma_0^2 / (2 kappa) with
    kappa = G m_i m_j (m0-pair-floor-from-spin, corrected form).  Exact check at
    the m0 example: sigma_0 = 1/5, kappa = 1 gives floor 1/50, below d = 1/10."""
    sigma0, kappa = Fraction(1, 5), Fraction(1)
    floor = sigma0**2 / (2 * kappa)
    return floor == Fraction(1, 50) and floor < Fraction(1, 10)


@theorem
def the_spin_floor_from_the_tide_can_be_negative():
    """The tide bounds |s'| <= M with M = 16 a^2 / S^3, so the floor sigma = |s0| - M T
    is positive only when |s0| > M T.  From s0 = 0 the tide creates no floor.  Exact
    check: s0 = 0, M = 1/1000, T = 5 gives sigma = -1/200 < 0, so no floor."""
    s0, M, T = Fraction(0), Fraction(1, 1000), Fraction(5)
    sigma = s0 - M * T
    return sigma == Fraction(-1, 200) and sigma <= 0


# ==================================================================================================
# D. Lemma S' isolation arithmetic (section 6).  min(a, b) = max(a, b) - |a - b|.
# ==================================================================================================


@theorem
def min_equals_max_minus_the_gap():
    """For any reals a, b: min(a, b) = max(a, b) - |a - b|.  Exact on a rational pair."""
    a, b = Fraction(7, 3), Fraction(5, 4)
    return min(a, b) == max(a, b) - abs(a - b)


@theorem
def a_gap_below_rho_over_two_isolates_both_other_gaps():
    """If r_ij <= rho/2, r_max >= rho, and |r_ik - r_jk| <= r_ij (triangle), then
    min(r_ik, r_jk) = r_max - |r_ik - r_jk| >= rho - rho/2 = rho/2.  Exact instance:
    rho = 1, r_ij = 1/3 <= 1/2, r_ik = 5/4, r_jk = 1, so |diff| = 1/4 <= 1/3 and
    min = 1 >= 1/2."""
    rho = Fraction(1)
    rij = Fraction(1, 3)
    rik, rjk = Fraction(5, 4), Fraction(1)
    return (
        rij <= rho / 2
        and max(rik, rjk) >= rho
        and abs(rik - rjk) <= rij
        and min(rik, rjk) >= rho / 2
        and min(rik, rjk) == max(rik, rjk) - abs(rik - rjk)
    )


# ==================================================================================================
# E. The C4 Euler example floor (section 3; quoted, not re-derived).
# ==================================================================================================


@theorem
def the_c4_euler_floor_is_a_positive_rational_below_one():
    """C4 gives an exact Euler start, masses (19, 38, 230), with three different
    masses, no symmetry, an all-time gap floor 225/226 and a class-K certificate at
    T = 0.  The floor is a positive rational below 1.  Quoted from C4 Theorem 2
    Corollary 3; the masses are used only as data."""
    floor = Fraction(225, 226)
    masses = (Fraction(19), Fraction(38), Fraction(230))
    return floor == 1 - Fraction(1, 226) and 0 < floor < 1 and len(set(masses)) == 3


# ==================================================================================================
# F. The Cantor-lemma toy (section 5).  A nowhere dense closed set can be dense in
#    the rationals of its convex hull, so no soft property decides rational membership.
# ==================================================================================================


@theorem
def the_ternary_cantor_set_contains_the_rational_one_quarter():
    """1/4 = 0.020202..._3 has no ternary digit 1, so 1/4 lies in the ternary Cantor
    set C.  Partial sum plus geometric tail equals 1/4 exactly."""
    s = sum(Fraction(2, 9 ** (k + 1)) for k in range(60))
    tail = Fraction(1, 4 * 9**60)
    return s + tail == Fraction(1, 4)


@theorem
def cantor_construction_keeps_endpoints_rational():
    """Each Cantor iteration removes open middle thirds with rational endpoints, so
    every stage is a finite union of rational intervals and its complement is open
    with rational endpoints.  Stage 1 of [0, 1] is [0, 1/3] u [2/3, 1]: the removed
    middle third is (1/3, 2/3).  Exact endpoints."""
    left, right = Fraction(1, 3), Fraction(2, 3)
    return 0 < left < right < 1 and right - left == Fraction(1, 3)


# ==================================================================================================
# G. Theorem E toy (section 5).  A continuous floor <= g with g = 0 on Hit is <= 0 on
#    closure(Hit).
# ==================================================================================================


@theorem
def a_continuous_floor_vanishes_on_the_closure_of_hit():
    """If f <= g and g(x) = 0 on Hit, then f <= 0 on closure(Hit).  Toy: g(x) = x,
    Hit = {x <= 0}, f(x) = x/2 <= x; on the rational sequence x_n = 1/n -> 0 the
    values f(x_n) = 1/(2n) -> 0, so limsup f <= 0.  Exact: f(1/10) = 1/20 <= 1/10."""
    f = lambda n: Fraction(1, 2 * n)  # noqa: E731
    g = lambda n: Fraction(1, n)  # noqa: E731
    return (
        all(f(n) <= g(n) for n in range(1, 50))
        and f(10) == Fraction(1, 20)
        and g(10) == Fraction(1, 10)
    )


# ==================================================================================================
# H. What is not shown (named sorries; hand proofs in the md).
# ==================================================================================================


@theorem
def homographic_reduces_to_a_kepler_conic():
    """A homographic motion x_i = rho Q a_i with a a central configuration satisfies
    the Lagrange condition grad_i U(a) = lambda m_i a_i, so the radial equation for
    rho is a Kepler equation rho'' = -G M_tot lambda / rho^2 + j^2 / rho^3 with
    j = L / I_aa, and rho is a conic.  Hand proof, md section 3."""
    return sorry("homographic motion reduces to a Kepler conic for the scale rho; md section 3")


@theorem
def c3_star_classification():
    """C3*: every invariant algebraic subset of the collision-free fibre of dimension
    at most 5 lies in the collinear, mirror-isosceles and homographic families.  It
    contains Moeckel's no-partially-rigid-motion conjecture for unequal masses.  Quoted
    from C5/C4; used only as the reduction hypothesis.  md section 4."""
    return sorry("C3* classification of low-dimensional invariant algebraic sets; md section 4")


@theorem
def a_floored_start_in_the_stable_set_of_a_floored_set():
    """If Lambda is compact, forward invariant, floored (gaps >= d > 0), and x0 lies in
    the forward-asymptotic (stable) set of Lambda, then x0 is floored.  Proof: the orbit
    approaches Lambda, so for large t the gaps are >= d/2; on the compact initial segment
    Painleve gives a positive floor.  Hand proof, md section 5."""
    return sorry("stable set of a floored compact invariant set is floored; md section 5")


@theorem
def the_pivot_for_rational_starts():
    """P: for the fixed data, R(d, S1) n Q^8 is contained in the homographic set H.
    Equivalently every rational non-homographic start of the fibre hits (gap < d) or
    launches (leaves diameter <= S1) in finite time.  OPEN: neither P nor its negation
    is shown here; no rational start is decided.  md section 7."""
    return sorry("the pivot P for rational starts is open; md section 7")


# Prints:
#
#     ok
@main
def run():
    print("ok")
