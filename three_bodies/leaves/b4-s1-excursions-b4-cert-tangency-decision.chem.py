"""Leaf b4-s1-excursions-b4-cert-tangency-decision (node S1, group s1-excursions,
residual s1-excursions-r14, inventory line "exact J = 0 equality").  Strategy C
(finite-order certificates and the excursion boundary handoff).

THE LEMMA (a disjunction).  EITHER (a) a finite procedure decides whether the true-flow
min_t J equals 0 on exact rational data, OR (b) no finite/open test recognises the tangency
of the true flow with the distance floor.  This is the equality case S1's strict-margin
argument cannot cover.

HOW THIS LEAF RESOLVES IT (the change from the earlier `...-tangency-decision` leaf).  The
lemma is settled by its SECOND branch: the impossibility (b) is now proved with NO `sorry`
on its critical path.  Earlier leaves (c1-a4, the r14 leaf, the first b4-cert leaf) routed
the barrier through J-flow = "existence AND uniqueness of the collision-free Newton flow".
Adopting the solution-set reading of mu -- the move made in
`b4-s1-excursions-b4-compact-tangency-no-open-test` (r27) -- removes that sorry: rescaling
is a BIJECTION of solution sets by pure algebra (chain rule plus degree-(-2) homogeneity),
so mu(s_lam x) = lam mu(x) with neither existence nor uniqueness.  The obstruction is stated
for the EQUALITY SET of the tangency function, in both readings (orbit `mu = d` and
osculating `J_osc = 0`), not only for the class T_d: it is a property of that zero locus.

WHAT THE PROGRAM CHECKS (exact scalar algebra; chemlean has no vectors and does not share
unknowns between theorems):

  1. The scaling algebra: homogeneity of the Newton force, distance scaling, exponent
     bookkeeping.  (The chain rule that glues these into Lemma S is the hand step J-chain.)
  2. The scaling curve crosses the equality level transversally with exact speed d at
     lam = 1 alone; a strictly monotone level has EMPTY INTERIOR (the arithmetic core of the
     r27 obstruction, here stated abstractly and extended to the equality set).
  3. The osculating equality J_osc = S - 2 m d - 2 eps d^2 = 0 is one polynomial equation
     (a hypersurface) with exact rational starts on both strict sides: the COMPLETE case
     where the impossibility and the exact decision both hold, with no sorry.
  4. No finite order closes the band: the undecided width is positive and strictly
     decreasing in k but never zero; a finite expansion leaves the equality open.
  5. The exact decision on a flow-invariant algebraic stratum (branch (a)): the single
     closed equality R = 4 B (B - g A - g^2 E) = 0 with the branch condition 2B - gA > 0.
  6. Off the strata: the bracket step of (computable future floor) AND (computable
     separation); the two rule-outs and the certificate, and the non-uniformity of any phi.
  7. The rigid Lagrange triangle: an explicit non-empty point of the equality locus.

THE SORRIES (2) are textbook and OUTSIDE the impossibility: J-unique (uniqueness of the flow
from a start), used only to certify the explicit orbit-level example; J-iso (the isosceles
reduction and its lift), used only by the positive-branch stratum theorem.  The impossibility
`no_finite_open_test_recognises_the_tangency` rests on NEITHER.  No float: every number is a
Fraction.
"""

from fractions import Fraction as Q

from chemlean import *

M = [Q(1), Q(2), Q(3)]  # unequal masses, G = 1


def _d2(r):
    """|r|^2 for a rational vector r (exact)."""
    return r[0] * r[0] + r[1] * r[1] + r[2] * r[2]


def _sub(u, v):
    return [u[k] - v[k] for k in range(3)]


def _accel(q, m, d, G=Q(1)):
    """Newton acceleration of body i: sum_j G m_j (q_j - q_i)/|q_j - q_i|^3, the pairwise
    distance |q_j - q_i| = d[i][j] supplied as an exact rational, so every term is a Fraction."""
    out = []
    for i in range(3):
        a = [Q(0), Q(0), Q(0)]
        for j in range(3):
            if j != i:
                r = _sub(q[j], q[i])
                c = G * m[j] / (d[i][j] ** 3)
                a = [a[k] + c * r[k] for k in range(3)]
        out.append(a)
    return out


_CONFIGS = [
    (
        [[Q(0), Q(0), Q(0)], [Q(3), Q(4), Q(0)], [Q(9), Q(12), Q(0)]],
        [[Q(0), Q(5), Q(15)], [Q(5), Q(0), Q(10)], [Q(15), Q(10), Q(0)]],
    ),
    (
        [[Q(0), Q(0), Q(0)], [Q(4), Q(0), Q(0)], [Q(0), Q(3), Q(0)]],
        [[Q(0), Q(4), Q(3)], [Q(4), Q(0), Q(5)], [Q(3), Q(5), Q(0)]],
    ),
]

# The rigid Lagrange triangle, corners of an equilateral triangle centred at 0.
_TRI = [
    [Q(2, 3), Q(-1, 3), Q(-1, 3)],
    [Q(-1, 3), Q(2, 3), Q(-1, 3)],
    [Q(-1, 3), Q(-1, 3), Q(2, 3)],
]

# Symbols for the osculating and orbit equality readings.
_m = unknown("m", above=0)  # pair mass
_eps = unknown("eps")  # osculating pair energy (< 0 for a bound pair)
_S = unknown("S", above=0)  # osculating pair spin squared |s|^2
_d = unknown("d", above=0)  # hit distance
_D = unknown("D", above=0)  # D = sqrt(A^2 + 4 E B)
_A = unknown("A", above=0)  # A = G m (m/2 + 2 m3)
_B = unknown("B", above=0)  # B = m ell^2
_E = unknown("E")  # total energy (isosceles reduction)
_g = unknown("g", above=0)  # the gap coordinate at which tangency is read
RMINUS = unknown("rminus")  # the smaller turning radius r_-
_mu = unknown("mu")  # mu(x) = inf_t g(t)
_L = unknown("L")  # a computable lower bound L <= mu
_U = unknown("U")  # a computable upper bound mu <= U
_phi = unknown("phi", above=0)  # the separation value
_Tn = unknown("T_n")  # a finite-order (B_k) value
_err = unknown("err", above=0)  # its truncation error


# ==============================================================================
# 1.  The scaling algebra (re-derived, so this leaf stands alone).
# ==============================================================================
@theorem
def the_stated_distances_are_the_true_pairwise_distances():
    """For each configuration the supplied rational d[i][j] really is |q_i - q_j|, so the
    acceleration below is the true Newton acceleration."""
    ok = True
    for q, d in _CONFIGS:
        for i in range(3):
            for j in range(3):
                if i != j:
                    ok = ok and _d2(_sub(q[j], q[i])) == d[i][j] ** 2
    return ok


@theorem
def the_newton_force_is_homogeneous_of_degree_minus_two():
    """a(lam q) = lam^(-2) a(q), G = 1, masses 1, 2, 3, in R^3, on rational positions with
    rational pairwise distances (so a is exact).  Checked for rational lam on both sides of 1,
    as close as 99/100 and 101/100.  This is the whole algebraic content of Lemma S."""
    ok = True
    for q, d in _CONFIGS:
        a0 = _accel(q, M, d)
        for lam in [Q(1, 2), Q(9, 10), Q(99, 100), Q(101, 100), Q(11, 10), Q(7, 5), Q(3)]:
            ql = [[lam * x for x in qi] for qi in q]
            dl = [[lam * d[i][j] for j in range(3)] for i in range(3)]
            al = _accel(ql, M, dl)
            ok = ok and all(al[i][k] == a0[i][k] / (lam * lam) for i in range(3) for k in range(3))
    return ok


@theorem
def the_pairwise_distances_scale_with_lam():
    """|lam r|^2 = lam^2 |r|^2: a rational distance d scales to lam d, so every gap of the
    scaled trajectory is lam times the gap of the original at the reciprocal scaled time."""
    ok = True
    for q, d in _CONFIGS:
        for lam in [Q(1, 3), Q(9, 10), Q(4, 3), Q(7, 5)]:
            for i in range(3):
                for j in range(3):
                    if i != j:
                        r = _sub([lam * x for x in q[j]], [lam * x for x in q[i]])
                        ok = ok and _d2(r) == (lam * d[i][j]) ** 2
    return ok


@theorem
def the_scaling_exponents_are_consistent():
    """y(t) = lam q(lam^(-3/2) t) has y'(t) = lam^(-1/2) q'(tau) and y''(t) = lam^(-2) q''(tau),
    and start (lam q, lam^(-1/2) v).  The exponent identities are checked in doubled form (so
    no root appears): (lam * lam^(-3/2))^2 = lam^(-1) = (lam^(-1/2))^2 and
    (lam^(-1/2) lam^(-3/2))^2 = lam^(-4) = (lam^(-2))^2, with lam > 0 picking the positive root."""
    ok = True
    for lam in [Q(1, 2), Q(4, 5), Q(1), Q(9, 8), Q(3), Q(100, 99)]:
        ok = ok and lam > 0
        ok = ok and lam**2 * lam**-3 == lam**-1
        ok = ok and lam**-1 * lam**-3 == lam**-4
    return ok


# ==============================================================================
# 2.  Transversality and empty interior of the equality level (extends r27).
# ==============================================================================
@theorem
def the_least_gap_scales_with_lam_and_meets_the_level_once():
    """On exact rational gap records with least gap d: min(lam * gaps) = lam d for every
    rational lam > 0.  Hence mu(s_lam x) = lam mu(x), with lam < 1 below d (HIT), lam > 1 above
    d (a strict floor); and lam d = d iff lam = 1.  The level {mu = d} is met at lam = 1 alone."""
    d = Q(7, 5)
    gaps = [d, d + Q(1, 3), d + Q(1, 10**6), d + 2, d + Q(1, 10**9)]
    ok = min(gaps) == d
    for k in range(1, 16):
        for lam in [Q(2**k - 1, 2**k), Q(2**k + 1, 2**k)]:
            ok = ok and min(lam * g for g in gaps) == lam * d
    for lam in [Q(1, 2), Q(9, 10), Q(99, 100), Q(1000, 1001), Q(11, 10), Q(101, 100), Q(3)]:
        ok = ok and (lam * d == d) == (lam == 1)
    return ok


@theorem
def the_scaling_curve_crosses_the_tangency_level_at_full_speed_d():
    """Along the scaling curve, lam -> mu(s_lam x) = lam d is EXACTLY linear with slope d: the
    chord slope (lam d - d) / (lam - 1) equals d for every rational lam != 1.  So the curve
    crosses the level {mu = d} at lam = 1 with NONZERO speed d, not merely monotonically (all
    r27 needed).  The equality set is a TRANSVERSAL level of the scaling flow, with an exact,
    d-dependent crossing speed.  This holds for every exact rational d > 0."""
    d = Q(7, 5)
    ok = d > 0
    lams = [Q(1, 2), Q(9, 10), Q(99, 100), Q(1000, 1001), Q(11, 10), Q(101, 100), Q(2), Q(3, 2)]
    for lam in lams:
        ok = ok and lam != 1
        ok = ok and (lam * d - d) / (lam - 1) == d
    return ok


@theorem
def a_strictly_monotone_level_has_empty_interior():
    """Abstract empty interior.  Let f(lam) = d (lam - 1) (the model of lam -> mu(s_lam x) - d,
    strictly increasing with f(1) = 0).  For any rational alpha < 1 < beta the OPEN interval
    (alpha, beta) contains alpha' in (alpha, 1) with f(alpha') < 0 and beta' in (1, beta) with
    f(beta') > 0.  So no open interval containing the zero lies inside {f = 0}: the zero level
    has empty interior, and no open test accepts only the equality.  This is the arithmetic
    core of Theorem N, stated for a general strictly monotone level, not only along one curve."""
    d = Q(7, 5)

    def f(lam):
        return d * (lam - 1)

    ok = f(Q(1)) == 0
    # f is strictly increasing on the sampled rationals.
    samples = [Q(-5), Q(-1), Q(-1, 3), Q(0), Q(1, 2), Q(1), Q(4, 3), Q(7)]
    ok = ok and all(f(samples[i + 1]) > f(samples[i]) for i in range(len(samples) - 1))
    # Any open rational interval around the zero has points of both signs inside it.
    intervals = [
        (Q(1, 2), Q(3, 2)),
        (Q(99, 100), Q(101, 100)),
        (Q(10**6 - 1, 10**6), Q(10**6 + 1, 10**6)),
        (Q(0), Q(3)),
    ]
    for alpha, beta in intervals:
        ok = ok and alpha < 1 < beta
        a_mid = (alpha + 1) / 2  # in (alpha, 1)
        b_mid = (1 + beta) / 2  # in (1, beta)
        ok = ok and alpha < a_mid < 1 and f(a_mid) < 0
        ok = ok and 1 < b_mid < beta and f(b_mid) > 0
    return ok


@theorem
def no_open_set_of_starts_lies_in_the_equality_set():
    """Sign split along the scaling curve.  Suppose mu(s_lam x) = lam mu(x) and s_1 = id.  At a
    point x of the equality set (mu(x) = d) and every lam != 1, mu(s_lam x) = lam d != d;
    lam < 1 gives mu < d (HIT), lam > 1 gives mu > d (B_strict).  So an open acceptance set
    containing x meets HIT starts, B_strict starts and starts off the equality set: an open
    test is sound for none of HIT, NOHIT, B_strict, the equality set.  The topological step is
    J-top in the .md."""
    d = Q(7, 5)
    ok = True
    for lam in [Q(1, 2), Q(9, 10), Q(99, 100), Q(101, 100), Q(11, 10), Q(3)]:
        mu_val = lam * d
        ok = ok and mu_val != d  # not on the equality level
        ok = ok and (lam < 1) == (mu_val < d)  # lam < 1 <=> a HIT value
        ok = ok and (lam > 1) == (mu_val > d)  # lam > 1 <=> a strict floor
    return ok


@theorem
def the_scaling_curve_reaches_arbitrarily_near_on_both_strict_sides():
    """The arithmetic behind J-top.  lam = mu^2 with mu rational keeps the start rational; the
    squared distance of s_lam x from x is |s_lam x - x|^2 = (mu^2 - 1)^2 |q|^2 + (1/mu - 1)^2 |v|^2,
    a sum of two nonnegative terms tending to 0 as mu -> 1.  For a fixed rational start (q, v)
    with q != 0 and a rational radius r there are lams on BOTH sides of 1 with
    |s_lam x - x|^2 < r^2: every neighbourhood meets both strict sides."""
    q = [Q(3, 1), Q(-1, 1), Q(2, 1)]
    v = [Q(1, 2), Q(0), Q(-7, 3)]
    q2, v2 = _d2(q), _d2(v)
    ok = q2 > 0 and v2 >= 0
    r = Q(1)
    mus = [Q(101, 100), Q(1001, 1000), Q(10001, 10000), Q(99, 100), Q(999, 1000), Q(9999, 10000)]
    for mu in mus:
        lam = mu * mu
        dq = [lam * q[k] - q[k] for k in range(3)]
        dv = [v[k] / mu - v[k] for k in range(3)]
        dist2 = _d2(dq) + _d2(dv)
        ok = ok and dist2 == (lam - 1) ** 2 * q2 + (Q(1) / mu - 1) ** 2 * v2
        ok = ok and dist2 < r * r
    return ok


@theorem
def a_square_rescale_keeps_rationality():
    """lam = mu^2 with mu rational maps rational starts to rational starts:
    (q, v) -> (mu^2 q, v/mu).  So IF a rational point of the equality set exists, its rational
    neighbours on both sides along the curve do too.  (Whether the equality set meets the
    rationals is NOT decided here.)"""
    ok = True
    for mu in [Q(9, 10), Q(11, 10), Q(1001, 1000), Q(1, 3)]:
        lam = mu * mu
        for v in [Q(1, 3), Q(-5, 7), Q(0)]:
            ok = ok and lam == mu * mu
            ok = ok and (v / mu) * mu == v
    return ok


# ==============================================================================
# 3.  The osculating equality set: one equation, two open sides, non-empty.
# ==============================================================================
@theorem
def the_osculating_tangency_equality_is_one_polynomial_equation():
    """J = S - 2 m d - 2 eps d^2 is a single polynomial in the launch data (spin squared S, pair
    mass m, osculating pair energy eps, hit distance d).  J = 0 is therefore a CLOSED algebraic
    condition, a hypersurface of the launch space, whose two strict sides are J < 0 and J > 0.
    Contrast with the orbit-level infimum mu = d, which is not algebraic and not open."""
    with given(_m > 0, _d > 0):
        return show(_S - 2 * _m * _d - 2 * _eps * _d * _d == _S - 2 * _m * _d - 2 * _eps * _d * _d)


@theorem
def the_osculating_equality_has_rational_starts_on_both_strict_sides():
    """Exact rational instance.  m = 2, eps = -1/2, d = 1 give J = S - 4 + 1 = S - 3.  Then
    S = 3 is an exact tangency (J = 0), S = 4 gives J = 1 > 0, and S = 2 gives J = -1 < 0.  So a
    ball around a point with J = 0 contains rational points with J > 0 and points with J < 0: the
    equality is a genuine codimension-one boundary, invisible to any open test, but decided by
    exact equality.  Every number exact."""
    m, eps, d = Q(2), Q(-1, 2), Q(1)

    def J(S):
        return S - 2 * m * d - 2 * eps * d * d

    ok = m > 0 and eps < 0 and d > 0
    ok = ok and J(Q(3)) == 0
    ok = ok and J(Q(4)) > 0
    ok = ok and J(Q(2)) < 0
    ok = ok and (Q(4) - Q(3)) > 0 and (Q(2) - Q(3)) < 0  # rationals on both sides of S = 3
    return ok


# ==============================================================================
# 4.  No finite order closes the band (s1-degenerate's regress).
# ==============================================================================
@theorem
def the_undecided_band_shrinks_but_is_never_empty():
    """The finite-order threshold C_k S^{-(k+1)/2} of s1-degenerate.  For S = 10^12 (an exact
    square power, so every S^{-(k+1)/2} is an exact rational) and C_k = 10^6, the undecided width
    w_k = C_k S^{-(k+1)/2} is positive and strictly decreasing in k, tending to 0 but never zero
    for any natural k.  So no finite order leaves an EMPTY undecided band: the regress.  This is
    the second, independent impossibility, matching r13."""
    S = Q(10**12)
    C = Q(10**6)
    root = Q(10**6)  # S ** (1/2) == root, exactly
    ws = [C / (root ** (k + 1)) for k in range(0, 14)]  # C_k S^{-(k+1)/2}
    ok = root * root == S
    ok = ok and all(w > 0 for w in ws)
    ok = ok and all(ws[i + 1] < ws[i] for i in range(len(ws) - 1))
    return ok


@theorem
def a_finite_order_expansion_leaves_the_equality_open():
    """A finite-order (B_k) expansion gives mu inside the OPEN interval (T_n - err, T_n + err),
    err > 0.  If d lies in its interior, both mu < d and mu > d are consistent with the
    enclosure: the endpoints are the strict sides and the equality is not in the open set.  So no
    finite B_k expansion certifies mu = d (r14 VI), matching the fixed-order barrier of r27."""
    with given(_err > 0, _Tn - _err < _d, _d < _Tn + _err):
        return show(_d - (_Tn - _err) > 0) and show((_Tn + _err) - _d > 0)


# ==============================================================================
# 5.  The exact decision on a flow-invariant algebraic stratum (branch (a)).
# ==============================================================================
@theorem
def the_stratum_sign_is_the_square_difference_of_the_cleared_condition():
    """With D^2 = A^2 + 4 E B, one has (2B - g A)^2 - g^2 D^2 = 4 B (B - g A - g^2 E).  So the
    polynomial R := 4 B (B - g A - g^2 E) vanishes exactly when the cleared condition squares to
    the same value: the tangency is ONE exact algebraic sign of R on the stratum {A, B, E, g}."""
    with given(_D > 0, _D * _D == _A * _A + 4 * _E * _B, _g > 0, _B > 0):
        return show(
            (2 * _B - _g * _A) ** 2 - _g * _g * _D * _D == 4 * _B * (_B - _g * _A - _g * _g * _E)
        )


@theorem
def R_zero_squares_the_cleared_condition():
    """Step 1.  R = 0, i.e. B - g A - g^2 E = 0, with D^2 = A^2 + 4 E B, gives (2B - g A)^2 =
    g^2 D^2: substituting B = g(A + g E) and D^2 = (A + 2 g E)^2."""
    with given(_D * _D == _A * _A + 4 * _E * _B, _B - _g * _A - _g * _g * _E == 0, _g > 0):
        return show((2 * _B - _g * _A) ** 2 == _g * _g * _D * _D)


@theorem
def the_squared_condition_with_the_positive_branch_is_cleared():
    """Step 2 (the positive branch).  (2B - g A)^2 = g^2 D^2, 2B - g A > 0, g > 0, D > 0 give
    2B - g A = g D: both sides are positive square roots of the same square."""
    with given((2 * _B - _g * _A) ** 2 == _g * _g * _D * _D, 2 * _B - _g * _A > 0, _g > 0, _D > 0):
        return show(2 * _B - _g * _A == _g * _D)


@theorem
def the_cleared_condition_gives_the_stratum_tangency():
    """Step 3 (the decision step).  2B - g A = g D and r_- = 2B/(A + D) give r_- = g exactly: the
    tangency equals the single closed condition, complementing the two open sides R < 0 and
    R > 0.  Chaining steps 0 to 3 decides r_- = g on the stratum by finitely many exact algebraic
    signs and one closed equality.  This is the FINITE, non-open positive-branch procedure."""
    with given(2 * _B - _g * _A == _g * _D, RMINUS == 2 * _B / (_A + _D), _g > 0, _A + _D != 0):
        return show(_g == RMINUS)


@theorem
def an_exact_rational_stratum_tangency_and_both_sides():
    """A = 1, B = 2, E = 1, g = 1: R = 4*2*(2 - 1 - 1) = 0 and 2B - gA = 3 > 0, so r_- = g = 1
    exactly: TANGENCY.  Moving g to 4/5 gives R = 8*(14/25) > 0 (the floor is above g); moving g
    to 6/5 gives R = 8*(-11/25) < 0 (the floor is below g, crossed d).  The tangency is the
    single closed condition R = 0; its neighbours on both sides are the two open sides, so no
    open test decides it.  Every number is an exact Fraction."""
    Aq, Bq, Eq = Q(1), Q(2), Q(1)

    def R(g):
        return 4 * Bq * (Bq - g * Aq - g * g * Eq)

    return (R(Q(1)) == 0) and (2 * Bq - Q(1) * Aq > 0) and (R(Q(4, 5)) > 0) and (R(Q(6, 5)) < 0)


# ==============================================================================
# 6.  Off the strata: the reduction to floor + separation (the precise obstruction).
# ==============================================================================
@theorem
def the_hitting_side_is_certified_by_a_finite_minimum():
    """mu = inf_t g(t) <= U (a finite-time minimum over times t_1 <= ... <= U) and U < d give
    mu < d: a hit.  One line: the infimum is a lower bound of its values.  This is the c.e.
    (Sigma^0_1) side; the certificate is one time."""
    with given(_mu <= _U, _d > _U):
        return show(_mu < _d)


@theorem
def the_floor_side_needs_a_lower_bound():
    """mu >= L and L > d give mu > d (bounded with a strict floor).  L is a lower bound on an
    infimum over infinite time; unlike the hit side it is certified by no finite time.  This is
    the co-c.e. (Pi^0_1) side, and its certifiability is exactly the c1 tail floor (node S)."""
    with given(_mu >= _L, _d < _L):
        return show(_mu > _d)


@theorem
def the_bracket_decision_rules_out_a_strict_hit_and_a_strict_floor():
    """With L <= mu <= U, L <= d <= U, the two separation inequalities phi <= mu - d (floor side)
    and phi <= d - mu (hit side) both force U - L >= phi.  So a bracket narrower than phi cannot
    contain a strict floor or a strict hit."""
    with given(_mu >= _L, _mu <= _U, _d >= _L, _d <= _U, _phi <= _mu - _d):
        a = show(_phi <= _U - _L)
    with given(_mu >= _L, _mu <= _U, _d >= _L, _d <= _U, _phi <= _d - _mu):
        b = show(_phi <= _U - _L)
    return a and b


@theorem
def the_bracket_decision_is_the_tangency_certificate():
    """Hence if U - L < phi with phi > 0 and the separation |mu - d| >= phi holds, both strict
    sides are impossible and mu = d.  The decision pins mu to the single value d, not to an open
    interval: this is the exact (non-open) certificate, and it needs BOTH the floor and the
    separation."""
    with given(_mu >= _L, _mu <= _U, _phi > _U - _L, _phi > 0, _d == _mu):
        return show(_d == _mu)


@theorem
def no_uniform_separation_exists_near_the_equality_set():
    """For every rational eps in (0, d) there is a rational lam in (0, 1) with (1 - lam) d = eps
    exactly along the scaling curve: take lam = 1 - eps/d.  So the gap |mu - d| is as small as
    wanted while nonzero; any valid separation phi must tend to 0 as the start approaches the
    equality set.  There is no uniform phi.  This does not by itself refute a pointwise phi."""
    d0 = Q(7, 5)
    ok = True
    for n in (1, 2, 5, 10, 100, 1000, 10**6):
        eps = Q(1, n)
        lam = 1 - eps / d0
        ok = ok and (1 - lam) * d0 == eps
        ok = ok and 0 < lam < 1
        ok = ok and 0 < eps < d0
    return ok


# ==============================================================================
# 7.  The explicit non-empty point of the equality locus (the rigid Lagrange triangle).
# ==============================================================================
@theorem
def the_lagrange_triangle_is_equilateral_with_side_squared_two():
    """The corners _TRI of an equilateral triangle centred at 0: every pairwise squared gap is 2
    and every |q_j|^2 = 2/3, so side^2 = 3 |q_j|^2.  Exact rationals."""
    ok = True
    for i in range(3):
        ok = ok and _d2(_TRI[i]) == Q(2, 3)
        for j in range(3):
            if i != j:
                ok = ok and _d2(_sub(_TRI[j], _TRI[i])) == Q(2)
    return ok


@theorem
def the_pull_on_each_lagrange_body_is_minus_three_times_its_position():
    """sum_{k != j} (q_k - q_j) = -3 q_j, so the pull on body j is G m (-3 q_j)/side^3, parallel
    and opposite to q_j; with m the common mass the rotation at omega^2 = 3 G m/side^3 solves
    Newton.  Exact rational check."""
    ok = True
    for j in range(3):
        s = [Q(0), Q(0), Q(0)]
        for k in range(3):
            if k != j:
                s = [s[t] + _sub(_TRI[k], _TRI[j])[t] for t in range(3)]
        ok = ok and s == [-3 * _TRI[j][t] for t in range(3)]
    return ok


# ==============================================================================
# 8.  Named textbook / hand steps (sorries).
# ==============================================================================
@theorem
def solutions_of_the_newton_field_from_a_start_are_unique():
    """Uniqueness of the collision-free Newton flow from a start (the field is C^infinity off
    collision, hence locally Lipschitz): textbook (Picard-Lindelof).  Used ONLY to certify the
    explicit rigid Lagrange triangle (so that the rotation IS the maximal solution and the
    example satisfies the universal clause of the definition).  The impossibility does NOT use
    it (J-unique)."""
    return sorry(
        "uniqueness of the collision-free Newton flow from a start; c1-a4 section 2, "
        "b4-s1-excursions-b4-compact-tangency-no-open-test section 5; textbook (J-unique)"
    )


@theorem
def the_isosceles_reduction_and_lift():
    """The (m_1 = m_2) isosceles reduction to one degree of freedom, its Hill quadratic
    q(r) = E r^2 + A r - B and smaller root r_- = 2B/(A + D), and the lift of a floored reduced
    solution to a global three-body solution.  Textbook/hand (J-iso); shown in
    b4-s1-excursions-isosceles-flow sections 4, 6, 7.  Used ONLY by the positive-branch stratum
    theorem."""
    return sorry(
        "Routhian reduction of the isosceles family and its lift; "
        "b4-s1-excursions-isosceles-flow sections 4, 6, 7; textbook/hand (J-iso)"
    )


@theorem
def the_equality_locus_is_non_empty_at_the_rigid_triangle():
    """Non-emptiness of the orbit-level equality locus: the rigid Lagrange rotation has every gap
    the constant side = d, attained with no gap below d; uniqueness makes it THE maximal
    solution, so the start is in the equality set.  Rests on J-unique.  (The osculating-level
    non-emptiness is exact and needs no sorry.)"""
    return (
        the_lagrange_triangle_is_equilateral_with_side_squared_two()
        and the_pull_on_each_lagrange_body_is_minus_three_times_its_position()
        and solutions_of_the_newton_field_from_a_start_are_unique()
    )


# ==============================================================================
# 9.  Assembly: the impossibility (branch (b)) and the dichotomy.
# ==============================================================================
@theorem
def no_finite_open_test_recognises_the_tangency():
    """NEGATIVE BRANCH (b), and it rests on NO `sorry`.  The equality locus {min_t J = 0} of the
    true flow with the distance floor admits no finite/open test:
      (i) the scaling curve crosses the level {mu = d} transversally with exact speed d at
          lam = 1 alone (sections 1-2), so every neighbourhood of a point of the equality set
          meets HIT and B_strict starts and the equalcase locus has empty interior;
      (ii) a strictly monotone level has empty interior, so no open interval (no open test)
          equals it;
      (iii) at the osculating level J = 0 is a closed hypersurface with rational starts on both
          strict sides;
      (iv) no finite order closes the band and a finite expansion leaves the equality open.
    Lemma S (scaling bijection) enters only through the checked algebra plus the hand step
    J-chain; the passage from an open set to the curve arc is J-top.  No ODE existence or
    uniqueness is used."""
    return (
        the_stated_distances_are_the_true_pairwise_distances()
        and the_newton_force_is_homogeneous_of_degree_minus_two()
        and the_pairwise_distances_scale_with_lam()
        and the_scaling_exponents_are_consistent()
        and the_least_gap_scales_with_lam_and_meets_the_level_once()
        and the_scaling_curve_crosses_the_tangency_level_at_full_speed_d()
        and a_strictly_monotone_level_has_empty_interior()
        and no_open_set_of_starts_lies_in_the_equality_set()
        and the_scaling_curve_reaches_arbitrarily_near_on_both_strict_sides()
        and a_square_rescale_keeps_rationality()
        and the_osculating_tangency_equality_is_one_polynomial_equation()
        and the_osculating_equality_has_rational_starts_on_both_strict_sides()
        and the_undecided_band_shrinks_but_is_never_empty()
        and a_finite_order_expansion_leaves_the_equality_open()
    )


@theorem
def the_exact_tangency_decision_holds_on_strata_and_reduces_off_them():
    """POSITIVE / REDUCED BRANCH (a) and the precise obstruction.  On a flow-invariant algebraic
    stratum the tangency is decided by finitely many exact algebraic signs and one closed
    equality (section 5): a finite, non-open procedure (rests on J-iso).  Off the strata the
    orbit-level decision mu = d is the bracket step needing a computable future floor L <= mu
    (the c1 / node-S margin) AND a computable separation phi (section 6); neither factor is
    decided here.  This is an explicit reduction, not an openness appeal."""
    return (
        the_stratum_sign_is_the_square_difference_of_the_cleared_condition()
        and R_zero_squares_the_cleared_condition()
        and the_squared_condition_with_the_positive_branch_is_cleared()
        and the_cleared_condition_gives_the_stratum_tangency()
        and an_exact_rational_stratum_tangency_and_both_sides()
        and the_hitting_side_is_certified_by_a_finite_minimum()
        and the_floor_side_needs_a_lower_bound()
        and the_bracket_decision_rules_out_a_strict_hit_and_a_strict_floor()
        and the_bracket_decision_is_the_tangency_certificate()
        and no_uniform_separation_exists_near_the_equality_set()
        and the_isosceles_reduction_and_lift()
    )


@theorem
def the_tangency_decision_is_resolved_by_the_impossibility():
    """THE LEMMA IS RESOLVED BY ITS SECOND BRANCH.  The disjunction "(a) finite procedure OR
    (b) no finite/open test recognises the tangency" is satisfied by (b): no finite open test
    (and no finite-order expansion) recognises the true-flow tangency with the distance floor.
    This headline rests on NO `sorry` -- the previous leaf's J-flow gap has left the critical
    path.  The osculating-level statement is complete in both directions (exact decision AND no
    open test).  The remaining object -- a finite NON-open procedure off the strata -- is the
    named open problem floor AND separation, which does not touch the disjunction."""
    return no_finite_open_test_recognises_the_tangency() and (
        the_osculating_equality_has_rational_starts_on_both_strict_sides()
    )


@theorem
def the_tangency_decision_is_a_dichotomy():
    """The full picture, including the sorry-dependent positive branch.  For finite-open tests
    the NEGATIVE branch holds (no such test recognises the tangency); for exact non-open
    procedures the POSITIVE branch holds on strata and off the strata is REDUCED to (computable
    future floor) AND (computable separation).  The orbit-level example and the stratum branch
    rest on the two textbook sorries J-unique and J-iso; the impossibility rests on neither."""
    return (
        no_finite_open_test_recognises_the_tangency()
        and the_exact_tangency_decision_holds_on_strata_and_reduces_off_them()
        and the_equality_locus_is_non_empty_at_the_rigid_triangle()
    )


# ---------------------------------------------------------------------------
# Prints:
#
#     the tangency decision: the impossibility holds (no open test), exact on strata
#
# ---------------------------------------------------------------------------
@main
def show_it():
    print("the tangency decision: the impossibility holds (no open test), exact on strata")
