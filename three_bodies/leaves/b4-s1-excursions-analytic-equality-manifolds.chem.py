"""Leaf b4-s1-excursions-analytic-equality-manifolds (node S1, group s1-excursions,
residuals s1-excursions-r10 and s1-excursions-r14). Kind: new-math (exact strata).

The excursion-tangency set, in exact arithmetic, and one exact rational grazing point.

The claim proved here, in symbols for all data:
  (I)   The periapse-grazing (tangency) function J = S - 2 m d - 2 eps d^2, built from the
        pair energy eps and the pair spin squared S, equals -2 Q(d) where Q(rho) = eps rho^2
        + m rho - S/2 is the radial turning quadratic. Hence J = 0 iff d is a turning radius
        of the osculating pair orbit. This is the exact closed condition of the excursion
        tangency, and it is the same J that s1-far-gaps-and-pair-identity and
        b4-s1-excursions-final-tail-p-interface use (there J = |s|^2 - kappa d (2 - d/a)).
  (II)  The same set in the isosceles Hill form (c1-b2, b4-s1-excursions-isosceles-flow):
        with q(rho) = E rho^2 + A rho - B the smaller root is r_- = 2B/(A + sqrt(A^2+4EB)),
        and r_- = g iff R := 4 B (B - g A - g^2 E) = 0 (given 2B - gA > 0). So the tangency
        set is the affine rational stratum E = (B - g A)/g^2 in the plane (B, E) = (m ell^2, E).
  (III) The separation is exact: Q(d) = eps (d - r_-)(d - r_+), so off the tangency set
        |r_- - d| = |J| / (2 |eps| |d - r_+|) is a computable rational lower bound (rational
        data in, rational bound out, denominators bounded by the box).
  (IV)  One exact rational grazing point, non-degenerate: pair mass m = 1, hit distance
        d = 1/10, relative state q = (1/10, 0), u = (0, 4). Then eps = -2, s = 2/5,
        S = 4/25, a = 1/4, e = 3/5, periapse = a(1-e) = 1/10 = d, and J = 0 exactly.
        This is a rational equality point with an exact manifold certificate.

Nothing here is a float. Every number is a Fraction, and every symbolic identity is checked
over unknowns by `show`, not at sample points. No `sorry` is used.

Joins by reading (no program checks them; the hand proofs are in the .md):
  J1. The turning quadratic Q(rho) = eps rho^2 + m rho - S/2 is the radial energy balance
      |u|^2/2 - m/r = eps with |u|^2 = |u_perp|^2 = S/r^2 at a turning point r' = 0 (read:
      p3-limit-periapse-equality section 2, equation (4.1)/(4.2)).
  J2. "Periapse" is the smaller of the two turning radii, i.e. the smaller root of Q; this
      needs e > 0 (read: p3 sections 1 and 4).
  J3. The identification J = |s|^2 - kappa d (2 - d/a) with a = m/(2|eps|) is the convention
      of s1-far-gaps-and-pair-identity and b4-s1-excursions-final-tail-p-interface section 5;
      restated here as scalar algebra.
  J4. The isosceles Hill quadratic and its root r_- = 2B/(A + D) are taken from
      b4-s1-excursions-isosceles-flow section 6 (read); the tangency reading r_- = g is mine.

Sources, read status:
  - p3-limit-periapse-equality.md sections 1 to 5: read. The turning equation (4.2) and the
    periapse-as-smaller-root convention are used (J1, J2).
  - b4-s1-excursions-final-tail-p-interface.md sections 3, 5: read. The J factorisation and
    the J_infinity = 0 identity p_infinity = d.
  - b4-s1-excursions-isosceles-flow.md section 6: read. The Hill quadratic and the two-sign test.
  - c1-a4-tangency-class-has-no-open-certificate.md: read. The tangency class T_d and its
    scaling structure.
  - CORE-c3-p2.md sections 1, 2, 4: read. The P2 equality problem, Sigma = {Delta = 0}, and
    the no-robust-verifier / computable-separation barrier.
  - McGehee, BFM, Pila-Wilkie, GMPS: NOT read. Named in the .md only for orientation. Nothing
    in this program or proof rests on them.

Status: the excursion-tangency half (I, II, III, IV) is proved. The parabolic-stable-set half
is reduced in the .md to a closed analytic condition plus the open computable separation
(CORE-c3-p2). This file does not prove the parabolic half and does not close S1.
"""

from fractions import Fraction as Q
from math import isqrt

from chemlean import *

# ---------------------------------------------------------------------------
# Exact helper: square root of a non-negative Fraction that is a perfect square.
# ---------------------------------------------------------------------------


def rsqrt(x):
    n, den = x.numerator, x.denominator
    a, b = isqrt(n), isqrt(den)
    return Q(a, b) if a * a == n and b * b == den else None


# ---------------------------------------------------------------------------
# I. The tangency function J and the turning quadratic Q (symbols).
# ---------------------------------------------------------------------------

m = unknown("m", above=0)  # pair mass m1 + m2
eps = unknown("eps")  # pair energy (eps < 0 for a bound pair)
S = unknown("S", above=0)  # pair spin squared |s|^2
d = unknown("d", above=0)  # hit distance


def Qturn(r):
    """The radial turning quadratic Q(r) = eps r^2 + m r - S/2."""
    return eps * r * r + m * r - S / 2


@theorem
def the_tangency_function_is_minus_twice_the_turning_quadratic_at_d():
    """With J = S - 2 m d - 2 eps d^2 and Q(rho) = eps rho^2 + m rho - S/2, one has
    J = -2 Q(d). So J = 0 iff d is a turning radius of the osculating pair orbit."""
    Jexpr = S - 2 * m * d - 2 * eps * d * d
    return show(Jexpr == -2 * Qturn(d))


@theorem
def J_zero_iff_d_is_a_turning_radius():
    """The tangency condition J = 0 is equivalent to Q(d) = 0: the radius d is a radial
    turning point. Stated as the same polynomial identity from both sides."""
    Jexpr = S - 2 * m * d - 2 * eps * d * d
    qd = Qturn(d)
    return show(Jexpr + 2 * qd == 0) and show(2 * qd == -Jexpr)


@theorem
def the_turning_quadratic_factors_over_its_two_roots():
    """If r_- and r_+ are the two turning radii, then r_- + r_+ = -m/eps and r_- r_+ = -S/(2 eps)
    (coefficient matching), and Q(rho) = eps (rho - r_-)(rho - r_+) for every rho."""
    rminus = unknown("rminus")
    rplus = unknown("rplus")
    rho2 = unknown("rho2")
    with given(eps * (rminus + rplus) == -m, eps * rminus * rplus == -S / 2):
        return show(eps * (rho2 - rminus) * (rho2 - rplus) == Qturn(rho2))


# ---------------------------------------------------------------------------
# III. The exact separation: Q(d) = eps (d - r_-)(d - r_+), so
#      (d - r_-) = -J / (2 eps (d - r_+)); a computable rational lower bound off the set.
# ---------------------------------------------------------------------------


@theorem
def the_separation_identity_off_the_tangency_set():
    """Q(d) = eps (d - r_-)(d - r_+), and with Q(d) = -J/2 this reads
    (d - r_-) = -J / (2 eps (d - r_+)). Off the tangency set (J != 0) and with rational data
    and d != r_+, this is a nonzero computable rational: an exact separation."""
    rminus = unknown("rminus")
    rplus = unknown("rplus")
    Jexpr = S - 2 * m * d - 2 * eps * d * d
    with given(
        eps != 0,
        d - rplus != 0,
        eps * (rminus + rplus) == -m,
        eps * rminus * rplus == -S / 2,
    ):
        return show(eps * (d - rminus) * (d - rplus) == -Jexpr / 2) and show(
            d - rminus == -Jexpr / (2 * eps * (d - rplus))
        )


# ---------------------------------------------------------------------------
# II. The same set in the isosceles Hill form, and the affine rational stratum.
# ---------------------------------------------------------------------------

E = unknown("E")  # total energy in the isosceles reduction
A = unknown("A", above=0)  # A = G m (m/2 + 2 m3)
B = unknown("B", above=0)  # B = m ell^2
D = unknown("D", above=0)  # D = sqrt(A^2 + 4 E B)
g = unknown("g", above=0)  # the chosen gap coordinate


@theorem
def the_isosceles_tangency_stratum_is_affine_in_E_and_B():
    """With r_- = 2B/(A + D), D^2 = A^2 + 4 E B: (2B - g A)^2 - g^2 D^2 = 4 B (B - g A - g^2 E).
    So r_- = g iff the stratum function R := 4 B (B - g A - g^2 E) = 0 (given 2B - g A > 0),
    i.e. the tangency set is the affine line E = (B - g A)/g^2 in the plane (B, E)."""
    with given(D > 0, D * D == A * A + 4 * E * B, g > 0, B > 0):
        return show((2 * B - g * A) ** 2 - g * g * D * D == 4 * B * (B - g * A - g * g * E))


@theorem
def the_stratum_function_R_vanishes_forces_the_positive_branch():
    """On the stratum R = 0 the relation (2B - gA)^2 = g^2 D^2 holds (the identity above), and
    with 2B - g A > 0 and D > 0 the positive branch 2B - g A = g D follows: two numbers with
    equal squares and positive sum are equal."""
    with given(D > 0, g > 0, (2 * B - g * A) ** 2 == g * g * D * D, 2 * B - g * A > 0):
        return show(2 * B - g * A == g * D)


@theorem
def r_minus_equals_g_when_the_stratum_function_R_vanishes():
    """If R = 4 B (B - g A - g^2 E) = 0 and 2B - g A > 0 then r_- = 2B/(A + D) = g."""
    rminus = unknown("rminus")
    with given(A + D != 0, rminus == 2 * B / (A + D), 2 * B - g * A == g * D):
        return show(rminus == g)


# ---------------------------------------------------------------------------
# IV. An exact rational grazing point, non-degenerate, with its certificate.
# ---------------------------------------------------------------------------


@theorem
def the_grazing_point_has_periapse_exactly_d():
    """Pair mass m = 1, hit distance d = 1/10, relative state q = (1/10, 0), u = (0, 4).
    Then eps = |u|^2/2 - m/r = 8 - 10 = -2, the spin s = (q x u)_z = (1/10)(4) = 2/5,
    S = s^2 = 4/25, and the separation r = |q| = d = 1/10. All exact rationals."""
    mass = Q(1)
    dd = Q(1, 10)
    qx, qy = Q(1, 10), Q(0)
    ux, uy = Q(0), Q(4)
    r = rsqrt(qx * qx + qy * qy)
    epsv = (ux * ux + uy * uy) / 2 - mass / r
    sv = qx * uy - qy * ux
    Sv = sv * sv
    return (r == dd) and (epsv == Q(-2)) and (sv == Q(2, 5)) and (Sv == Q(4, 25))


@theorem
def the_grazing_point_solves_the_turning_equation_and_vanishes_J():
    """Same point. The turning equation S = 2 m d + 2 eps d^2 holds exactly, i.e.
    J = S - 2 m d - 2 eps d^2 = 0."""
    mass = Q(1)
    dd = Q(1, 10)
    epsv = Q(-2)
    Sv = Q(4, 25)
    Jv = Sv - 2 * mass * dd - 2 * epsv * dd * dd
    return (Sv == 2 * mass * dd + 2 * epsv * dd * dd) and (Jv == 0)


@theorem
def the_grazing_point_has_eccentricity_e_and_semimajor_a():
    """Same point. a = m/(2|eps|) = 1/4, e^2 = 1 + 2 eps S/m^2 = 9/25 so e = 3/5 > 0
    (non-degenerate), and periapse = a(1-e) = (1/4)(2/5) = 1/10 = d, with apoapse
    a(1+e) = (1/4)(8/5) = 2/5 > d."""
    mass = Q(1)
    dd = Q(1, 10)
    epsv = Q(-2)
    Sv = Q(4, 25)
    a = mass / (2 * -epsv)
    e_sq = 1 + 2 * epsv * Sv / (mass * mass)
    e = rsqrt(e_sq)
    periapse = a * (1 - e)
    apoapse = a * (1 + e)
    return (
        (a == Q(1, 4))
        and (e_sq == Q(9, 25))
        and (e == Q(3, 5))
        and (periapse == dd)
        and (apoapse == Q(2, 5))
        and (dd < apoapse)
    )


def _vsub(a, b):
    return [p - q for p, q in zip(a, b, strict=True)]


def _vadd(a, b):
    return [p + q for p, q in zip(a, b, strict=True)]


def _vscale(c, a):
    return [c * p for p in a]


def _accel(Gv, masses, pos):
    """Newton accelerations of three bodies, exactly; every mutual distance must be rational."""
    out = []
    for i in range(3):
        a = [Q(0)] * 3
        for j in range(3):
            if j != i:
                d = rsqrt(sum(t * t for t in _vsub(pos[j], pos[i])))
                a = _vadd(a, _vscale(Gv * masses[j] / d**3, _vsub(pos[j], pos[i])))
        out.append(a)
    return out


@theorem
def an_exact_rational_tangency_point_in_the_isosceles_family():
    """An exact rational point of the tangency class T_d in the collinear isosceles sub-family.
    G = 1, m1 = m2 = 1, m3 = 2, x1 = (1/10, 0, 0), x2 = -x1, x3 = (0, 0, 0),
    v1 = (0, 5, 0), v2 = -v1, v3 = 0. The centre of mass and its velocity vanish exactly, the
    accelerations are a1 = (-225, 0, 0), a2 = (225, 0, 0), a3 = 0 (so x3 stays at rest), the gaps
    are d12 = 1/5 and d13 = d23 = 1/10, and the pair is at periapse: rho = 1/10, rho' = 0,
    ell = rho^2 thetadot = 1/2, total energy E = -20; the Hill quadratic -20 rho^2 + (9/2) rho - 1/4
    has roots 1/10 (periapse) and 1/8, so rho oscillates in [1/10, 1/8] and the infimum gap is
    exactly 1/10. So d = 1/10 gives a rational start in T_d with rational masses, positions,
    velocities and gravity. (This start has the third body at the centre, not far, so it is a
    tangency point but not an excursion tangency.)"""
    Gv = Q(1)
    masses = (Q(1), Q(1), Q(2))
    x1 = [Q(1, 10), Q(0), Q(0)]
    x2 = [-Q(1, 10), Q(0), Q(0)]
    x3 = [Q(0), Q(0), Q(0)]
    v1 = [Q(0), Q(5), Q(0)]
    v2 = [Q(0), -Q(5), Q(0)]
    v3 = [Q(0), Q(0), Q(0)]
    pos = [x1, x2, x3]
    com = _vadd(_vadd(_vscale(masses[0], x1), _vscale(masses[1], x2)), _vscale(masses[2], x3))
    com_v = _vadd(_vadd(_vscale(masses[0], v1), _vscale(masses[1], v2)), _vscale(masses[2], v3))
    a = _accel(Gv, masses, pos)
    d12 = rsqrt(sum(t * t for t in _vsub(x2, x1)))
    d13 = rsqrt(sum(t * t for t in _vsub(x3, x1)))
    d23 = rsqrt(sum(t * t for t in _vsub(x3, x2)))

    # periapse check: Hill quadratic -20 rho^2 + 9/2 rho - 1/4 with roots 1/10 and 1/8.
    def hill(r):
        return Q(-20) * r * r + Q(9, 2) * r - Q(1, 4)

    return (
        (com == [Q(0), Q(0), Q(0)])
        and (com_v == [Q(0), Q(0), Q(0)])
        and (a[0] == [Q(-225), Q(0), Q(0)])
        and (a[1] == [Q(225), Q(0), Q(0)])
        and (a[2] == [Q(0), Q(0), Q(0)])
        and (d12 == Q(1, 5))
        and (d13 == Q(1, 10))
        and (d23 == Q(1, 10))
        and (hill(Q(1, 10)) == 0)
        and (hill(Q(1, 8)) == 0)
        and (Q(1, 10) < Q(1, 8))
    )


@theorem
def a_rational_grid_of_tangency_points():
    """Evidence (exhaustive and exact, not a proof of a general statement): for each rational
    pair (d, v) below, the planar state q = (d, 0), u = (0, v) with pair mass m = 1 has
    periapse exactly d whenever |eps| < m/(2d) with eps = v^2/2 - m/d; then J = 0 exactly.
    Every comparison is an exact Fraction comparison. Counts the cases."""
    ok = True
    count = 0
    for dc in (Q(1, 10), Q(1, 5), Q(1, 4), Q(2, 5)):
        for vc in (Q(1), Q(2), Q(3), Q(4), Q(5), Q(7, 2)):
            epsv = vc * vc / 2 - 1 / dc
            if epsv >= 0:
                continue
            a = Q(1) / (2 * -epsv)
            if not (a > dc):  # need d to be the smaller turning radius (periapse)
                continue
            e_sq = 1 + 2 * epsv * (dc * vc) ** 2
            e = rsqrt(e_sq)
            if e is None:
                continue
            count += 1
            if a * (1 - e) != dc:
                ok = False
            Sv = (dc * vc) ** 2
            if Sv - 2 * dc - 2 * epsv * dc * dc != 0:
                ok = False
    return ok and count > 0


@main
def show_it():
    print("the excursion-tangency strata and the rational grazing point checked")
