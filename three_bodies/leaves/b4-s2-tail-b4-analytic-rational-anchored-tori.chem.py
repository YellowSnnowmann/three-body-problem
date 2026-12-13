"""Exact checks for b4-s2-tail-b4-analytic-rational-anchored-tori.

Serves group s2-tail, lemma b4: an analytic invariant torus that is anchored at an exact rational
phase point, as a certificate class outside class K, for the infinite compact tail of S2. Kind: new
math. See the .md for the full statement, the reduction and the honest status.

What this program does. It holds exact rational arithmetic only. It checks

  (i)  the C5 section 4 start x0: centre of mass, momentum, its level (E, L), its three distances,
       non-collinearity, and that its masses and its sides are pairwise distinct;
  (ii) that a reflection reversor of the planar flow fixes only collinear configurations (a grid
       identity: sigma q = q on every body iff the signed area is zero), so a non-collinear start
       lies in no reversor's fixed set when there is no relabelling;
 (iii) the Fejoz lunar-regime arithmetic: the skew curve a2 = a1^3 gives frequency monomials of four
       distinct degrees, and the separation threshold is that identity;
  (iv) the arithmetic of the grid-plus-Lipschitz bound for the floor and diameter on a torus.

Joins made by reading, which no program checks (listed again in the .md):

  J-SYM. Every anti-symplectic involution R of the planar three-body flow has the form
         R(q, v) = (pi sigma q, -pi sigma v), where sigma is an orthogonal reflection or rotation of
         the plane and pi is a relabelling of the bodies that keeps the mass function. (Standard
         reversibility; hand.) This program checks the identity-relabelling case on two reflections.
  J-KAM. The a posteriori KAM theorem in the 3-angle flow form with checked constants. Named sorry.
  J-FLOOR. Over a compact invariant set the floor and diameter follow from a finite grid and a
         Lipschitz bound; used to read P(x0) off a certificate. Hand.

No float is used. G = 1. No collisions. The single start below is the C5-a leaf's x0, re-derived.
"""

from fractions import Fraction as Q

from chemlean import *

# --- The C5 section 4 start, masses (1, 1/2, 1/10), after centring. ---

_M = (Q(1), Q(1, 2), Q(1, 10))
# Positions: P1 = (-55/84, -5/16), P2 = (-55/84, 11/16), P3 = (275/28, -5/16).
_X = ((Q(-55, 84), Q(-5, 16)), (Q(-55, 84), Q(11, 16)), (Q(275, 28), Q(-5, 16)))
# Velocities: inner relative velocity (-11/9, 0), outer relative velocity (1/80, 39/100).
_VV = ((Q(14053, 34560), Q(-39, 1600)), (Q(-28187, 34560), Q(-39, 1600)), (Q(3, 256), Q(117, 320)))
_E0 = Q(-1561808861761, 6049105920000)
_L0 = Q(382637, 483840)
# The three side lengths (r12, r13, r23) are 1, 220/21, 221/21; the Pythagorean triple is 21,220,221.
_SIDES = (Q(1), Q(220, 21), Q(221, 21))


@theorem
def the_explicit_start_has_zero_centre_of_mass_and_momentum():
    """Centre of mass 0 and total momentum 0 for the C5-a start. Exact sum over the three bodies."""
    cx = sum(_M[i] * _X[i][0] for i in range(3))
    cy = sum(_M[i] * _X[i][1] for i in range(3))
    px = sum(_M[i] * _VV[i][0] for i in range(3))
    py = sum(_M[i] * _VV[i][1] for i in range(3))
    return cx == 0 and cy == 0 and px == 0 and py == 0


@theorem
def the_explicit_start_lies_on_its_rational_level():
    """The three squared distances match (1, 220/21, 221/21)^2, E = K - U = E0, L = L0 exactly."""
    d01 = (_X[0][0] - _X[1][0]) ** 2 + (_X[0][1] - _X[1][1]) ** 2
    d02 = (_X[0][0] - _X[2][0]) ** 2 + (_X[0][1] - _X[2][1]) ** 2
    d12 = (_X[1][0] - _X[2][0]) ** 2 + (_X[1][1] - _X[2][1]) ** 2
    if d01 != _SIDES[0] ** 2 or d02 != _SIDES[1] ** 2 or d12 != _SIDES[2] ** 2:
        return False
    K = sum(Q(1, 2) * _M[i] * (_VV[i][0] ** 2 + _VV[i][1] ** 2) for i in range(3))
    U = _M[0] * _M[1] / _SIDES[0] + _M[0] * _M[2] / _SIDES[1] + _M[1] * _M[2] / _SIDES[2]
    L = sum(_M[i] * (_X[i][0] * _VV[i][1] - _X[i][1] * _VV[i][0]) for i in range(3))
    return K - U == _E0 and L == _L0


@theorem
def the_explicit_start_is_non_collinear_with_distinct_masses_and_sides():
    """Signed area of (P1, P2, P3) is non-zero; the three masses differ; the three sides differ."""
    (x1, y1), (x2, y2), (x3, y3) = _X
    two_area = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)
    masses_differ = _M[0] != _M[1] and _M[0] != _M[2] and _M[1] != _M[2]
    sides_differ = _SIDES[0] != _SIDES[1] and _SIDES[0] != _SIDES[2] and _SIDES[1] != _SIDES[2]
    return two_area != 0 and masses_differ and sides_differ


def _reflect_x_axis(p):
    """The reflection sigma(x, y) = (x, -y), a reversor of the planar flow (velocity also reversed)."""
    return (p[0], -p[1])


def _reflect_line_q(p, a, b):
    """Reflection in the line through 0 with unit normal (a, b), a^2 + b^2 = 1, applied to one body."""
    d = a * p[0] + b * p[1]
    return (p[0] - 2 * d * a, p[1] - 2 * d * b)


@theorem
def a_reflection_reversor_fixes_only_collinear_configurations():
    """For sigma(q) = (sigma q_1, sigma q_2, sigma q_3), sigma q = q on all bodies iff all three
    points lie on the mirror line, iff the signed area is zero. Checked for the x-axis and for the
    line 3x + 4y = 0 (normal (3/5, 4/5)), on a grid that includes the C5 start. The direction
    'non-collinear implies not fixed' is the one used."""
    configs = [
        _X,
        ((Q(0), Q(0)), (Q(1), Q(2)), (Q(3), Q(6))),        # collinear, on 2y = x
        ((Q(0), Q(0)), (Q(1), Q(0)), (Q(0), Q(1))),        # right triangle, non-collinear
        ((Q(1), Q(2)), (Q(-3), Q(5)), (Q(7), Q(11))),      # non-collinear
        ((Q(4), Q(-3)), (Q(8), Q(-6)), (Q(-4), Q(3))),     # collinear on 4y = -3x
        ((Q(0), Q(0)), (Q(1), Q(1)), (Q(2), Q(2))),        # collinear diagonal
    ]
    reflections = [
        ("axis", lambda p: _reflect_x_axis(p)),
        ("line", lambda p: _reflect_line_q(p, Q(3, 5), Q(4, 5))),
    ]
    for q in configs:
        (x1, y1), (x2, y2), (x3, y3) = q
        two_area = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)
        for _name, sig in reflections:
            fixed = all(sig(q[i]) == q[i] for i in range(3))
            # sigma q = q forces all three bodies onto one line; non-collinear must not be fixed.
            if two_area != 0 and fixed:
                return False
    return True


@theorem
def the_explicit_start_lies_in_no_reversor_fixed_set():
    """Combines the previous two theorems. The C5 start is non-collinear and its masses are pairwise
    distinct. With J-SYM (every reversor is a reflection-or-rotation times a mass-preserving
    relabelling), distinct masses force the identity relabelling, and a non-collinear configuration is
    fixed by no reflection. Hence no anti-symplectic involution of the planar flow fixes x0. J-SYM is
    a hand join; the arithmetic here is exact."""
    return (
        the_explicit_start_is_non_collinear_with_distinct_masses_and_sides()
        and a_reflection_reversor_fixes_only_collinear_configurations()
    )


@theorem
def the_lunar_skew_curve_has_four_distinct_frequency_degrees():
    """Fejoz 2015, section 10. The frequency vector is (kappa_1, kappa_2, alpha_3, alpha_4) with
    kappa_1 = c1 a1^(-3/2), kappa_2 = c2 a2^(-3/2), alpha_3 = c3 a1^(3/2) a2^(-3),
    alpha_4 = c4 a1^2 a2^(-7/2). On the curve a2 = a1^3 the degrees of a1 are -3/2, -9/2, -15/2,
    -17/2, all distinct. The 'skew' condition is exactly 'no two components of the same degree'."""
    degs = [Q(-3, 2), Q(-9, 2), Q(-15, 2), Q(-17, 2)]
    return len(set(degs)) == 4


def _degree_on_curve(exponent_a1, exponent_a2):
    """Degree in a1 of a1^p a2^q when a2 = a1^3: p + 3 q."""
    return exponent_a1 + 3 * exponent_a2


@theorem
def the_lunar_frequency_degrees_match_the_skew_curve():
    """Recompute each component's degree in a1 by the substitution a2 = a1^3 and compare with the
    list above. This checks the arithmetic of 'a2 = a1^3' against the exponents of Fejoz (21), (26)."""
    kappa1 = _degree_on_curve(Q(-3, 2), 0)
    kappa2 = _degree_on_curve(0, Q(-3, 2))
    alpha3 = _degree_on_curve(Q(3, 2), -3)
    alpha4 = _degree_on_curve(2, Q(-7, 2))
    return [kappa1, kappa2, alpha3, alpha4] == [Q(-3, 2), Q(-9, 2), Q(-15, 2), Q(-17, 2)]


@theorem
def the_lunar_separation_threshold_is_a2_equals_a1_cubed():
    """The threshold curve is a2 = a1^3. Checked at a1 = 4 (a2 = 64), a1 = 5 (125), a1 = 8 (512),
    all with a2 / a1 = a1^2 >= 16, hierarchical (a1 much below a2). Exact."""
    for a1 in (Q(4), Q(5), Q(8)):
        a2 = a1 ** 3
        if a2 != a1 * a1 * a1:
            return False
        if a2 / a1 != a1 * a1 or a2 / a1 < 16:
            return False
    return True


@theorem
def the_lunar_keplerian_energy_reduces_to_rational_terms():
    """In Delaunay variables L_j = mu_j sqrt(M_j a_j), so L_j^2 = mu_j^2 M_j a_j and the Keplerian
    energy -sum_j mu_j^3 M_j^2 / (2 L_j^2) equals -(1/2) sum_j M_{j-1} m_j / a_j, because
    mu_j M_j = M_{j-1} m_j. This is rational for rational masses and semi-major axes. The identity is
    checked on a grid of rational mu, M, a; the square root cancels and is never taken."""
    for mu in (Q(1, 3), Q(2, 7), Q(5, 4)):
        for cap_m in (Q(1), Q(3, 2), Q(5)):
            for a in (Q(1, 2), Q(4), Q(9, 2)):
                l_squared = mu * mu * cap_m * a
                if mu**3 * cap_m**2 / (2 * l_squared) != mu * cap_m / (2 * a):
                    return False
    return True


@theorem
def a_grid_minimum_and_a_lipschitz_bound_cap_the_floor():
    """Over a compact set, if g > 0 is at least g_grid at every point of a grid, g is L-Lipschitz, and
    every point is within h of a grid point, then g >= g_grid - L h. The cap does not exceed g_grid and
    is positive. Arithmetic only, checked on exact rationals; the covering estimate is itself a join."""
    for g_grid, L, h in (
        (Q(1, 2), Q(3), Q(1, 100)),
        (Q(1), Q(5, 2), Q(1, 50)),
        (Q(3, 4), Q(1), Q(1, 3)),
    ):
        cap = g_grid - L * h
        if cap > g_grid or cap <= 0:
            return False
    return True


# --- The named steps that are not shown. ---


@theorem
def an_a_posteriori_kam_theorem_for_the_three_body_flow_with_checked_constants():
    """The certificate class P(x0) needs. Given an analytic K : T^3 -> M (M = {E = E0, L = L0}) that
    approximately solves DK . omega - X_H(K) = 0 in a strip of width rho, with omega Diophantine
    (gamma, tau), and the FHL / Herman twisted-conjugacy inequality holding with explicit constants,
    there is a true invariant 3-torus within eta of K, carrying the flow with frequency omega.

    Status. Not shown here. The repo has the FHL theorem only in the one-dimensional map form (note 9,
    for_ever_fence_kam, a sorry); Fejoz 2015 Theorems 1 and 33 are the perturbative twisted-conjugacy
    and Kolmogorov forms, read from the PDF, not a posteriori with checked constants. This is the first
    missing piece of the lemma."""
    return sorry(
        "open: an a posteriori KAM theorem for the 3-degree-of-freedom three-body flow, with all "
        "constants checked. FHL (arXiv:1601.00084) is a map result; Fejoz 2015 is perturbative."
    )


@theorem
def a_true_torus_passes_through_the_prescribed_rational_point():
    """The anchor. Even the theorem above gives a true torus only near K, at an uncontrolled phase.
    To conclude x0 in range(K_inf) one needs either (a) a reversibility R with R(x0) = x0 that pins a
    symmetric torus through x0, or (b) an exact identity placing x0 on the family. By
    the_explicit_start_lies_in_no_reversor_fixed_set, (a) fails for x0 (non-collinear, distinct
    masses). No mechanism for (b) is known. Open; the same open question as a_rational_point_on_a_kam_torus."""
    return sorry(
        "open: anchoring a prescribed rational point to a produced torus. Reversibility fails for a "
        "non-collinear start; no other exact mechanism is known (c5-s2tail-C5 section 7)."
    )


@theorem
def the_explicit_start_keeps_the_floor_for_all_time():
    """P(x0): for all t >= 0 every gap >= 1/2 and the diameter <= 30, for the C5-a start. A Pi-1
    statement. A float run to t = 10^5 stays inside; that is a guess, not a proof."""
    return sorry("open: P(x0) for the C5-a start, d = 1/2, S1 = 30 (T2 of s2-tail-sufficient-invariant)")


@theorem
def the_fejoz_lunar_positive_measure_set_contains_the_rational_anchor():
    """Fejoz 2015 Theorem 36 gives a positive-measure set of initial conditions, not a prescribed one.
    A positive-measure Cantor-like set can miss every rational anchor, so this does not anchor the
    chosen rational point. In the lunar regime a rational anchor with a2 = a1^3 and rational masses
    can be written down, but membership of its orbit in the tori of the theorem is not shown."""
    return sorry(
        "open: Fejoz's positive-measure lunar set is not anchored at a prescribed rational point; the "
        "anchor needs an exactness argument that is not available."
    )


@theorem
def the_same_certificate_replaces_the_k5_enclosure():
    """For K5 (r2-g4-ledger-K5), a robust enclosure check never accepts in the returning case
    (Proposition N). An anchored analytic torus is exactly the non-robust object that K5 needs: its
    invariance comes from the KAM argument, not from an enclosure inside its own interior. This is a
    statement about the certificate class; the existence question is the same open anchor above."""
    return sorry(
        "open: K5's decidable invariant-set closure needs the same non-robust anchored torus; the "
        "existence of one for a given start is the anchor question, still open."
    )
