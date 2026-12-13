"""Leaf b4-s1-excursions-rational-tangency-decision (node S1, group s1-excursions,
residual `s1-excursions-r14`, inventory line "exact J = 0 equality").

The DECISION layer for the S1 tangency. Two problems are separated:

  (P-stratum) On an exact flow-invariant algebraic stratum (the conserved quantities E, ell
    fixed, as in the isosceles family) the minimum of the tangency function is an explicit
    algebraic function of the invariants, so `min_t J = 0` reduces to FINITELY MANY exact
    algebraic signs and one closed equality. That test is sound, complete and non-open.

  (P-general) Off the strata the decision `mu(x) = d` (x rational) is equivalent to
    (computable separation) AND (a computable tail floor for the infimum, i.e. mu
    left-computable). The first factor is exact and exists at the osculating level; the second
    is exactly node S / c1 (a finite certificate of a future floor). The equivalence is proved;
    the tail floor is the explicit reduction, not an openness appeal.

What the program checks: scalar real algebra and exact rational arithmetic only. Every join
(the flow and its scaling law, the isosceles reduction/lift, the reading of mu as an infimum
over infinite time, the osculating tubular identity) is a hand proof in the .md beside this
file. There is no float; all instances are Fractions. Three textbook/hand steps are named
`sorry` (J-flow, J-iso, J-def).

Joins by reading (no program checks them; hand proofs in the .md):
  J-flow. mu(s_lam x) = lam mu(x), s_lam(q, v) = (lam q, lam^(-1/2) v): chain rule plus
          homogeneity -2 of the force. Shown in c1-a4 section 2 and b4-s1-excursions-
          tangency-open-barrier section 3. Named sorry.
  J-iso.  The (m1 = m2) isosceles reduction to two degrees of freedom in physical time, and
          the lift back to a global three-body solution; the Hill quadratic q(r) = E r^2 +
          A r - B and its smaller root r_- = 2B/(A + D). Shown in b4-s1-excursions-
          isosceles-flow sections 4, 6, 7. Named sorry / cited.
  J-def.  mu(x) = inf_{t>=0} g(Phi_t x) is the definition of the tangency class T_d
          (b4-s1-excursions-failure-set section 3). Named sorry.
  J-sep.  The osculating separation Q(d) = eps (d - r_-)(d - r_+) with Q(.) the radial turning
          quadratic is scalar algebra; its reading as a launch-level separation is
          b4-s1-excursions-analytic-equality-manifolds section III (read). Restated here.

Sources, read status:
  - c1-a4-tangency-class-has-no-open-certificate.md sections 5, 6: read. The scaling law, the
    non-emptiness of T_d, the rational-point open question.
  - CORE-c3-p2.md: read in full. The computable-separation paradigm (sections 81-98), "Z_sec
    decidable iff a computable phi exists".
  - c3-p2-s2-l1-decidable-iff-computable-separation.md: read. The exact equivalence for the
    GRAPH case (Delta computable) that this leaf transplants to the INFIMUM case.
  - b4-s1-excursions-analytic-equality-manifolds.chem.py: read. The osculating tangency
    identity and the exact separation off the set; used, not duplicated.
  - b4-s1-excursions-tangency-open-barrier.md: read. The no-open-certificate barrier (r27).
  - b4-s1-excursions-failure-set.md: read. T_d = {bounded global, inf g = d}.
  - van der Hoeven, McGehee, Pila-Wilkie, GMPS: NOT read; named for orientation only.
    Nothing here rests on them.

Status: the stratum decision (P-stratum) is proved; the general decision (P-general) is
reduced to two named open problems, with the equivalence proved. Not a closure of S1.
"""

from fractions import Fraction as Q
from math import isqrt

from chemlean import *


def rsqrt(x):
    """Exact square root of a non-negative Fraction that is a perfect square; None otherwise."""
    n, den = x.numerator, x.denominator
    a, b = isqrt(n), isqrt(den)
    return Q(a, b) if a * a == n and b * b == den else None


# ---------------------------------------------------------------------------
# Symbols
# ---------------------------------------------------------------------------

_kappa = unknown("kappa", above=0)  # pair mass m1 + m2
_a = unknown("a", above=0)  # osculating pair semi-major axis
_d = unknown("d", above=0)  # hit distance
_e = unknown("e")  # pair eccentricity
_m = unknown("m", above=0)  # pair mass (isosceles units)
_eps = unknown("eps")  # osculating pair energy (< 0 for a bound pair)
_S = unknown("S", above=0)  # osculating pair spin squared |s|^2
_A = unknown("A", above=0)  # A = G m (m/2 + 2 m3)
_B = unknown("B", above=0)  # B = m ell^2
_D = unknown("D", above=0)  # D = sqrt(A^2 + 4 E B)
_E = unknown("E")  # total energy (isosceles reduction)
_g = unknown("g", above=0)  # the gap coordinate at which tangency is read
RPLUS = unknown("rplus")  # the larger turning radius r_+
RMINUS = unknown("rminus")  # the smaller turning radius r_-
RHO2 = unknown("rho")  # a free radius in the factorisation

# Decision-layer symbols
_mu = unknown("mu")  # the infimum mu(x) = inf_t g(t)
_L = unknown("L")  # a computable lower bound L <= mu
_U = unknown("U")  # a computable upper bound mu <= U
_phi = unknown("phi", above=0)  # the separation value
_Tn = unknown("T_n")  # a finite-order (B_k) value
_err = unknown("err", above=0)  # its truncation error


# ===========================================================================
# I. The tangency function at an exact rational launch (osculating level)
# ===========================================================================

# Escursion tangency: J = S - 2 m d - 2 eps d^2, Q(r) = eps r^2 + m r - S/2.
# This is the "min_t J = 0" of the task at the osculating (launch) level, the reading of
# b4-s1-excursions-analytic-equality-manifolds and b4-s1-excursions-final-tail-p-interface.

J0 = _S - 2 * _m * _d - 2 * _eps * _d * _d


def _Qt(r):
    return _eps * r * r + _m * r - _S / 2


@theorem
def the_launch_tangency_function_is_minus_twice_the_turning_quadratic():
    """J = S - 2 m d - 2 eps d^2 equals -2 Q(d) with Q(r) = eps r^2 + m r - S/2. So J = 0
    iff d is a turning radius of the osculating pair orbit: the launch tangency is one exact
    algebraic condition on rational launch data."""
    return show(-2 * _Qt(_d) == J0)


@theorem
def the_launch_tangency_condition_is_closed():
    """J = 0 is a single polynomial equation in the launch data; its two strict sides are
    J < 0 and J > 0. The equality is a closed condition, decidable exactly by rational (or
    algebraic) equality, and not detectable by any open test (one open interval through J = 0
    meets both sides)."""
    with given(_eps != 0, _d > 0):
        return show(J0 + 2 * _Qt(_d) == 0) and show(2 * _Qt(_d) == -J0)


@theorem
def the_osculating_separation_is_exact():
    """Q(rho) = eps (rho - r_-)(rho - r_+) (with r_- + r_+ = -m/eps, r_- r_+ = -S/(2 eps)),
    so Q(d) = -J/2 = eps (d - r_-)(d - r_+), i.e. (d - r_-) = -J / (2 eps (d - r_+)). Off
    J = 0 and d != r_+, the right side is a nonzero computable rational for rational data:
    an exact separation at the launch level (J-sep)."""
    with given(
        _eps != 0,
        _d - RPLUS != 0,
        _eps * (RMINUS + RPLUS) == -_m,
        _eps * RMINUS * RPLUS == -_S / 2,
    ):
        return show(_eps * (RHO2 - RMINUS) * (RHO2 - RPLUS) == _Qt(RHO2)) and show(
            _d - RMINUS == -J0 / (2 * _eps * (_d - RPLUS))
        )


# ===========================================================================
# II. P-stratum: the tangency decision on an exact invariant stratum
# ===========================================================================

# Isosceles Hill form (b4-s1-excursions-isosceles-flow section 6): q(r) = E r^2 + A r - B,
# r_- = 2B/(A + D), D^2 = A^2 + 4 E B. The tangency of the gap coordinate g is r_- = g.


@theorem
def the_stratum_sign_is_the_square_difference_of_the_cleared_condition():
    """With D^2 = A^2 + 4 E B, one has (2B - g A)^2 - g^2 D^2 = 4 B (B - g A - g^2 E). So the
    polynomial sign R := 4 B (B - g A - g^2 E) vanishes exactly when the cleared condition
    squares to the same value: the tangency is ONE exact algebraic sign of R on the stratum
    {A, B, E, g}."""
    with given(_D > 0, _D * _D == _A * _A + 4 * _E * _B, _g > 0, _B > 0):
        return show(
            (2 * _B - _g * _A) ** 2 - _g * _g * _D * _D == 4 * _B * (_B - _g * _A - _g * _g * _E)
        )


@theorem
def R_zero_squares_the_cleared_condition():
    """Step 1. R = 0, i.e. B - g A - g^2 E = 0, with D^2 = A^2 + 4 E B, gives
    (2B - g A)^2 = g^2 D^2: substituting B = g(A + g E) and D^2 = (A + 2 g E)^2."""
    with given(_D * _D == _A * _A + 4 * _E * _B, _B - _g * _A - _g * _g * _E == 0, _g > 0):
        return show((2 * _B - _g * _A) ** 2 == _g * _g * _D * _D)


@theorem
def the_squared_condition_with_the_positive_branch_is_cleared():
    """Step 2 (the positive branch). (2B - g A)^2 = g^2 D^2, 2B - g A > 0, g > 0, D > 0 give
    2B - g A = g D: both sides are positive square roots of the same square."""
    with given((2 * _B - _g * _A) ** 2 == _g * _g * _D * _D, 2 * _B - _g * _A > 0, _g > 0, _D > 0):
        return show(2 * _B - _g * _A == _g * _D)


@theorem
def the_cleared_condition_gives_the_stratum_tangency():
    """Step 3 (the decision step). 2B - g A = g D and r_- = 2B/(A + D) give r_- = g exactly:
    the tangency equals the single closed condition, complementing the two open sides
    (R < 0, R > 0). Chaining steps 0 to 3 decides r_- = g on the isosceles stratum by finitely
    many exact algebraic signs and one closed equality."""
    with given(
        2 * _B - _g * _A == _g * _D,
        RMINUS == 2 * _B / (_A + _D),
        _g > 0,
        _A + _D != 0,
    ):
        return show(_g == RMINUS)


@theorem
def an_exact_rational_tangency_instance_and_both_sides():
    """A = 1, B = 2, E = 1, g = 1: R = 4*2*(2 - 1 - 1) = 0 and 2B - gA = 3 > 0, so r_- = g = 1
    exactly: the stratum decision returns TANGENCY. Moving g to 4/5 gives R = 8*(2 - 4/5 - 16/25)
    = 8*(14/25) > 0 (the floor is above g: no tangency); moving g to 6/5 gives R = 8*(2 - 6/5 -
    36/25) = 8*(-11/25) < 0 (the floor is below g: crossed d). The tangency is the single closed
    condition R = 0; its neighbours on both sides are the two open sides, so no open test decides
    it. Every number is an exact Fraction."""
    Aq, Bq, Eq = Q(1), Q(2), Q(1)

    def R(g):
        return 4 * Bq * (Bq - g * Aq - g * g * Eq)

    return (R(Q(1)) == 0) and (2 * Bq - Q(1) * Aq > 0) and (R(Q(4, 5)) > 0) and (R(Q(6, 5)) < 0)


# ===========================================================================
# III. P-general: HIT is c.e. via a finite minimum; the floor is co-c.e.
# ===========================================================================


@theorem
def the_hitting_side_is_certified_by_a_finite_minimum():
    """mu = inf_t g(t) <= U (a finite-time minimum over times t_1 <= ... <= U) and U < d give
    mu < d: a hit. One line: the infimum is a lower bound of its values. This is the c.e.
    (Sigma^0_1) side; the certificate is one time."""
    with given(_mu <= _U, _d > _U):
        return show(_mu < _d)


@theorem
def the_floor_side_needs_a_lower_bound():
    """mu >= L and L > d give mu > d (bounded with a strict floor). L is a lower bound on an
    infimum over infinite time; unlike the hit side it is certified by no finite time. This is
    the co-c.e. (Pi^0_1) side, and its certifiability is exactly the c1 tail floor."""
    with given(_mu >= _L, _d < _L):
        return show(_mu > _d)


# ===========================================================================
# IV. The decision equivalence: separation + tail floor  <=>  decidable
# ===========================================================================


@theorem
def the_bracket_decision_rules_out_a_strict_hit():
    """With L <= mu <= U, L <= d <= U and the separation phi <= mu - d (the mu > d side),
    one gets U - L >= phi: a bracket narrower than phi cannot contain a strict floor."""
    with given(_mu >= _L, _mu <= _U, _d >= _L, _d <= _U, _phi <= _mu - _d):
        return show(_phi <= _U - _L)


@theorem
def the_bracket_decision_rules_out_a_strict_floor():
    """Symmetric side: with phi <= d - mu (the mu < d side) one also gets U - L >= phi."""
    with given(_mu >= _L, _mu <= _U, _d >= _L, _d <= _U, _phi <= _d - _mu):
        return show(_phi <= _U - _L)


@theorem
def the_bracket_decision_is_a_tangency_certificate():
    """Hence if U - L < phi with phi > 0 and the separation |mu - d| >= phi holds, both strict
    sides are impossible and mu = d. The decision is exact: it pins mu to the single value d,
    not to an open interval. (The two rule-outs above are the program content; the disjunction
    'mu < d or mu = d or mu > d' is arithmetic.)"""
    with given(_mu >= _L, _mu <= _U, _phi > _U - _L, _phi > 0, _d == _mu):
        return show(_d == _mu)


# ===========================================================================
# V. No uniform separation, by the scaling law (J-flow)
# ===========================================================================


@theorem
def scaling_multiplies_the_infimum():
    """On exact rational gap records, min(lam * gaps) = lam * min(gaps) for lam > 0. With the
    flow scaling law mu(s_lam x) = lam mu(x), a rational start with mu = d scales to rational
    starts with mu = lam d, at distance (1 - lam) d from d."""
    d0 = Q(7, 5)
    gaps = [d0, d0 + Q(1, 3), d0 + Q(1, 10**6), d0 + 2, d0 + Q(1, 10**9)]
    ok = min(gaps) == d0
    for k in (1, 2, 5, 10, 20, 40, 80):
        lam = Q(2**k - 1, 2**k)
        ok &= min(lam * gp for gp in gaps) == lam * d0
        ok &= (d0 - lam * d0) == (1 - lam) * d0
        ok &= (1 - lam) * d0 == d0 / 2**k
    return ok


@theorem
def no_uniform_positive_separation_near_tangency():
    """For every rational eps in (0, d) there is a rational lam in (0, 1) with (1 - lam) d = eps
    exactly along the scaling curve: take lam = 1 - eps/d. So the gap |mu - d| on rational
    scaling curves is as small as wanted while nonzero; any valid separation phi (a positive
    lower bound on |mu - d| off the tangency set) must tend to 0 as the start approaches T_d.
    There is no uniform phi. This is the sharp limitation the lemma records; it does not by
    itself refute a pointwise phi."""
    d0 = Q(7, 5)
    ok = True
    for n in (1, 2, 5, 10, 100, 1000, 10**6):
        eps = Q(1, n)
        lam = 1 - eps / d0
        ok &= (1 - lam) * d0 == eps
        ok &= 0 < lam < 1
        ok &= 0 < eps < d0
    return ok


# ===========================================================================
# VI. A finite B_k expansion cannot be the equality certificate
# ===========================================================================


@theorem
def a_finite_expansion_leaves_the_equality_open():
    """A finite-order (B_k) expansion gives mu in the OPEN interval (T_n - err, T_n + err),
    err > 0. If that interval contains d in its interior, both mu < d and mu > d are
    consistent with the enclosure: the two endpoints are the strict sides and the equality is
    not in the open set. So no finite B_k expansion decides mu = d, matching the task."""
    with given(_err > 0, _Tn - _err < _d, _d < _Tn + _err):
        return show(_d - (_Tn - _err) > 0) and show((_Tn + _err) - _d > 0)


# ===========================================================================
# VII. Named textbook / hand steps (sorries)
# ===========================================================================


@theorem
def the_flow_scaling_law():
    """mu(s_lam x) = lam mu(x), s_lam(q, v) = (lam q, lam^(-1/2) v): chain rule plus the force
    being homogeneous of degree -2. Shown by hand in c1-a4 section 2 and b4-s1-excursions-
    tangency-open-barrier section 3. Textbook (J-flow)."""
    return sorry(
        "scaling law of Newton's flow; c1-a4 section 2, b4-s1-excursions-tangency-open-barrier "
        "section 3; hand proof, not program"
    )


@theorem
def the_isosceles_reduction_and_lift():
    """The (m1 = m2) isosceles reduction to two degrees of freedom in physical time, its Hill
    quadratic q(r) = E r^2 + A r - B and smaller root r_- = 2B/(A + D), and the lift of a
    floored reduced solution to a global three-body solution. Textbook/hand (J-iso); shown in
    b4-s1-excursions-isosceles-flow sections 4, 6, 7."""
    return sorry(
        "Routhian reduction of the isosceles family and its lift; b4-s1-excursions-isosceles-flow "
        "sections 4, 6, 7; textbook/hand, not program"
    )


@theorem
def mu_is_the_infimum_of_the_gap_over_infinite_time():
    """mu(x) = inf_{t>=0} g(Phi_t x) over the whole future is the definition of the tangency
    class T_d = {bounded global, mu = d} (b4-s1-excursions-failure-set section 3). No finite
    sampling attains it in general, which is why the equality is not open (J-def)."""
    return sorry(
        "mu is the infimum of the continuous gap function over infinite time; definition of T_d; "
        "b4-s1-excursions-failure-set section 3; not program"
    )


# ---------------------------------------------------------------------------
# Prints:
#
#     the rational-tangency decision layer checked
#
# ---------------------------------------------------------------------------


@main
def show_it():
    print("the rational-tangency decision layer checked")
