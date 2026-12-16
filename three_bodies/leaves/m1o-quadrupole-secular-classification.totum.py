"""Lemma m1o-quadrupole-secular-classification (node M1, kind textbook).

See m1o-quadrupole-secular-classification.md.  Notation: x = eta^2 = 1 - e^2, h2 = h^2 = Theta
(Theta = (1 - e^2) cos^2 i), s = sin^2(omega), w = 1 - x = e^2.  The averaged potential is
F = -kappa * Phi, with  x * Phi = x (6 x - 5 - 3 h2) + 15 s (1 - x) (x - h2).

Joins by reading (no program checks them):
  J1. Kepler averaging of the tide, and Hamilton's equations in Delaunay variables
      (eta' = eps Phi_omega, omega' = -eps Phi_eta, h and a constant).  Textbook (Kozai 1962,
      Lidov 1962: recalled, NOT read).  Float-checked against the unaveraged flow (evidence only).
  J2. The torque identity  |s|' = kappa Phi_omega  for every state was a computer-algebra identity
      (sympy, run by hand, result 0).  `torque_is_phi_omega` now shows it for every state, with
      unknowns (2026-12-16); it is no longer a join.  What it compares, the torque model of note 105
      and the derivative of the averaged tide, still rests on J1.
  J3. x' ^ 2 = 16 eps^2 R3(x) (sympy identity, run by hand); here R3 is only evaluated.
  J4. A bounded orbit of a one degree of freedom flow that is not an equilibrium is periodic, and
      the period is the integral of dx / |x'| between simple roots of R3.
No float is used as proof below.  Every number is exact rational.
"""

from fractions import Fraction as Q

from totum import *

x, h2, s, g0 = unknown("x"), unknown("h2"), unknown("s"), unknown("gamma")


# ---------------------------------------------------------------------------------------------
# 1.  The averaged torque equals the derivative of the averaged tide (exact samples).
# ---------------------------------------------------------------------------------------------
def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _dot(a, b):
    return sum(p * q for p, q in zip(a, b))


def torque_gdot(e2, ci, si, cw, sw, a2=Q(1)):
    """3 * S . ((M2 N) x N) with N = z, a = 1; the factor 3c/R^3 is stripped. Exact."""
    P = (Q(1), Q(0), Q(0))
    Qv = (Q(0), ci, si)
    S = (Q(0), -si, ci)
    # eccentricity vector b = a e (cos w P + sin w Q); e = sqrt(e2) enters only through b b^T,
    # so write b b^T entries with e2 and the unit direction d = cos w P + sin w Q.
    d = tuple(cw * p + sw * q for p, q in zip(P, Qv))
    M2 = [
        [(a2 * (1 - e2) * ((1 if r == c else 0) - S[r] * S[c]) + 5 * a2 * e2 * d[r] * d[c]) / 2 for c in range(3)]
        for r in range(3)
    ]
    N = (Q(0), Q(0), Q(1))
    MN = tuple(sum(M2[r][c] * N[c] for c in range(3)) for r in range(3))
    return 3 * _dot(S, _cross(MN, N)), 3 * _cross(MN, N)[2]


def phi_omega_quarter(e2, ci, si, cw, sw):
    """(a^2/4) dPhi/domega with Phi_omega = 15 (1-eta^2)(1-h^2/eta^2) sin 2w, h = eta cos i, a = 1."""
    eta2 = 1 - e2
    h2v = eta2 * ci**2
    return Q(1, 4) * 15 * e2 * (1 - h2v / eta2) * 2 * sw * cw


_samples = [
    (Q(1, 4), Q(5, 13), Q(12, 13), Q(4, 5), Q(3, 5)),
    (Q(9, 16), Q(3, 5), Q(4, 5), Q(5, 13), Q(12, 13)),
    (Q(1, 9), Q(8, 17), Q(15, 17), Q(7, 25), Q(24, 25)),
    (Q(4, 25), Q(20, 29), Q(21, 29), Q(-3, 5), Q(4, 5)),
]


@theorem
def torque_is_phi_omega():
    """|s|' / (3c/R^3) = (a^2/12) Phi_omega, and the z part of the torque is zero.

    Exact at four rational states, and shown for every (e, i, omega): e2 = e^2 in [0, 1),
    (ci, si) = (cos i, sin i) and (cw, sw) = (cos omega, sin omega) on the unit circle, and every
    a2 = a^2 > 0, where the a = 1 form of `phi_omega_quarter` is scaled by a2.  This replaces
    the sympy run of J2 by a proof.
    """
    ok = all(torque_gdot(*st)[0] == phi_omega_quarter(*st) and torque_gdot(*st)[1] == 0 for st in _samples)
    e2, ci, si, cw, sw, a2 = (unknown(n) for n in ("e2", "ci", "si", "cw", "sw", "a2"))
    with given(e2 >= 0, e2 < 1, ci**2 + si**2 == 1, cw**2 + sw**2 == 1, a2 > 0):
        spin_rate, z_part = torque_gdot(e2, ci, si, cw, sw, a2)
        general = show(spin_rate == a2 * phi_omega_quarter(e2, ci, si, cw, sw)) and show(z_part == 0)
    return ok and general


# ---------------------------------------------------------------------------------------------
# 2.  Algebra of the reduced flow Phi(x, s; h2).
# ---------------------------------------------------------------------------------------------
# w = 1 - x.  Write  xD := x (Phi_s - Phi) = (1 - x)(6 x - 15 s (x - h2)),  Phi_s = 1 - 3 h2.
# g := 2 x^2 + 5 s (h2 - x^2)   (so that dPhi/deta = 6 g / eta^3).
def xD():
    return (1 - x) * (6 * x - 15 * s * (x - h2))


def gg():
    return 2 * x**2 + 5 * s * (h2 - x**2)


@theorem
def saddle_level_identity():
    """x (Phi - Phi_s) = -(1-x)(6x - 15 s (x-h2)): Phi and Phi_s as polynomials."""
    xphi = x * (6 * x - 5 - 3 * h2) + 15 * s * (1 - x) * (x - h2)
    return xphi - x * (1 - 3 * h2) == -xD()


@theorem
def g_splits_into_two_sides():
    """g = 2 x^2 (1-s) + s (5 h2 - 3 x^2): g is linear in s."""
    return gg() == 2 * x**2 * (1 - s) + s * (5 * h2 - 3 * x**2)


@theorem
def kozai_point_is_where_g_vanishes_at_s_one():
    """At omega = pi/2 (s = 1): g = 5 h2 - 3 x^2, zero exactly at 3 x^2 = 5 h2."""
    return 2 * x**2 + 5 * (h2 - x**2) == 5 * h2 - 3 * x**2


@theorem
def kozai_point_energy_gap():
    """At the Kozai point (3 x^2 = 5 h2, s = 1): Phi_K - Phi_s = 9 (1-x)^2 >= 0.

    Cleared of the factor x: x (Phi_K - Phi_s) = 9 x (1-x)^2, i.e. -xD at s=1 equals 9 x (1-x)^2.
    """
    with given(3 * x**2 == 5 * h2):
        lhs = -((1 - x) * (6 * x - 15 * (x - h2)))
        return show(lhs == 9 * x * (1 - x) ** 2)


@theorem
def turning_curve_lies_in_the_lobes():
    """If g = 0 (omega' = 0) then (x^2 - h2) x (Phi - Phi_s) = 6 h2 x (1-x)^2.

    So Phi >= Phi_s where x^2 > h2: the turning curve is inside the closure of the lobes.
    """
    with given(5 * s * (x**2 - h2) == 2 * x**2):
        lhs = -(x**2 - h2) * xD()
        return show(lhs == 6 * h2 * x * (1 - x) ** 2)


@theorem
def pole_hessian_exact_remainder():
    """Near e = 0 put x = 1 - W, W = X^2 + Y^2 (X = e cos w, Y = e sin w), so s W = Y^2. Then

        x (Phi_s - Phi) = 6 W (1 - W) - 15 Y^2 (1 - h2 - W)

    and therefore Phi = Phi_s - 6 X^2 + (9 - 15 h2) Y^2 - 15 h2 W Y^2 / (1 - W) exactly.
    """
    W = unknown("W")
    xd_at = (1 - (1 - W)) * (6 * (1 - W) - 15 * s * ((1 - W) - h2))
    return xd_at == 6 * W * (1 - W) - 15 * (s * W) * (1 - h2 - W)


@theorem
def pole_quartic_remainder_identity():
    """(1-W)(Phi_s - Phi) - (1-W)(6 W - 15 (1-h2) Y^2) = +15 h2 W Y^2 (with Y^2 = s W)."""
    W = unknown("W")
    xd_at = W * (6 * (1 - W) - 15 * s * (1 - W - h2))
    return xd_at - (1 - W) * (6 * W - 15 * (1 - h2) * s * W) == 15 * h2 * W * (s * W)


@theorem
def coplanar_pole_is_a_nondegenerate_minimum():
    """At x = h2 (i = 0 or pi): g = 2 h2^2 + 5 s h2 (1 - h2) > 0 for 0 < h2 < 1, 0 <= s <= 1."""
    with given(h2 > 0, h2 < 1, s >= 0, s <= 1):
        return show(2 * h2**2 + 5 * s * (h2 - h2**2) > 0)


@theorem
def no_stop_in_omega_when_theta_exceeds_three_fifths():
    """5 h2 > 3, h2 <= x <= 1, 0 <= s <= 1:  g >= (1-s) 2 h2^2 + s (5 h2 - 3) > 0."""
    with given(5 * h2 > 3, h2 <= x, x <= 1, h2 <= 1, s >= 0, s <= 1):
        a = 2 * x**2 * (1 - s) >= 2 * h2**2 * (1 - s)
        b = s * (5 * h2 - 3 * x**2) >= s * (5 * h2 - 3)
        return show(gg() >= 2 * h2**2 * (1 - s) + s * (5 * h2 - 3), using=[a, b])


@theorem
def torque_free_rate_identity():
    """3 w (x - h2) x g = x (xD) (x^2 - h2) + 6 x^2 w^2 h2,  w = 1 - x.  A polynomial identity."""
    w = 1 - x
    return 3 * w * (x - h2) * x * gg() == x * xD() * (x**2 - h2) + 6 * x**2 * w**2 * h2


@theorem
def gap_forces_e_squared_large():
    """x D >= gamma x with x > 0 gives e^2 = 1 - x >= gamma / 6 (since (x - h2) s >= 0)."""
    with given(h2 >= 0, h2 <= x, x > 0, x <= 1, s >= 0, s <= 1, g0 > 0, xD() >= g0 * x):
        t1 = s * (x - h2) >= 0
        t2 = (1 - x) * s * (x - h2) >= 0
        return show((1 - x) * 6 * x >= g0 * x, using=[t1, t2])


_ua, _ub = unknown("ua"), unknown("ub")


@theorem
def product_of_nonnegatives():
    """ua >= 0 and ub >= 0 give ua * ub >= 0."""
    with given(_ua >= 0, _ub >= 0):
        return show(_ua * _ub >= 0)


@theorem
def cancel_positive_factor():
    """p > 0 and p (u - v) >= 0 give u >= v."""
    p, u, v = unknown("p"), unknown("u"), unknown("v")
    with given(p > 0, p * (u - v) >= 0):
        return show(u >= v)


@theorem
def gap_case_x2_at_least_h2():
    """If x^2 >= h2 then x (xD) (x^2 - h2) >= 0, so  3 w (x-h2) x g >= 6 x^2 w^2 h2."""
    with given(x > 0, g0 > 0, xD() >= g0 * x, x**2 >= h2):
        p = g0 * x > 0
        nonneg = show(xD() >= 0, using=[p])
        q = show(x * xD() >= 0, using=[nonneg])
        return show(x * xD() * (x**2 - h2) >= 0, using=[q])


@theorem
def case_a_step_one():
    """From x xD (x^2 - h2) >= 0 and the identity: P g >= 6 x^2 w^2 h2, with P = 3 w (x-h2) x."""
    w = 1 - x
    P = 3 * w * (x - h2) * x
    with given(x * xD() * (x**2 - h2) >= 0):
        return show(P * gg() >= 6 * x**2 * w**2 * h2)


@theorem
def case_a_step_two():
    """6 x w >= gamma x and 0 < h2 < 1, h2 < x give  6 x w - (x - h2) gamma h2 >= 0."""
    w = 1 - x
    with given(h2 > 0, h2 < 1, h2 < x, x < 1, g0 > 0, w * 6 * x >= g0 * x):
        u1 = g0 * (x - h2) * (1 - h2) >= 0
        return show(6 * x * w - (x - h2) * g0 * h2 >= 0, using=[u1])


@theorem
def case_a_step_three():
    """With b = 6 x w - (x-h2) gamma h2 >= 0:  6 x^2 w^2 h2 - P gamma h2^2 / 3 = (w x h2) b >= 0."""
    w = 1 - x
    P = 3 * w * (x - h2) * x
    b = 6 * x * w - (x - h2) * g0 * h2
    with given(b >= 0, w * x * h2 >= 0):
        lem = product_of_nonnegatives.where([(_ua, w * x * h2), (_ub, b)])
        return show(6 * x**2 * w**2 * h2 - P * (g0 * h2**2 / 3) >= 0, using=[lem])


@theorem
def gap_case_b_lower_bound():
    """If x^2 < h2 and h2 <= x: g = 2 x^2 + 5 s (h2 - x^2) >= 2 x^2 >= 2 h2^2 (>= gamma h2^2 / 3 as gamma <= 6)."""
    with given(h2 > 0, h2 <= x, x**2 < h2, s >= 0, s <= 1):
        u = s * (h2 - x**2) >= 0
        v = x**2 >= h2**2
        return show(gg() >= 2 * h2**2, using=[u, v])


@theorem
def gap_is_at_most_six():
    """xD >= gamma x with x > 0, x <= 1, h2 <= x, s in [0,1] forces gamma <= 6 (xD <= 6 x w <= 6 x)."""
    with given(h2 >= 0, h2 <= x, x > 0, x <= 1, s >= 0, s <= 1, g0 > 0, xD() >= g0 * x):
        t1 = (1 - x) * s * (x - h2) >= 0
        t2 = (1 - x) * x >= 0
        return show(6 * x >= g0 * x, using=[t1, t2])


@theorem
def separatrix_curve():
    """Phi = Phi_s off x = 1 is x (5 s - 2) = 5 h2 s: x D = (1-x)(-3 x (5 s - 2) + 15 s h2)."""
    return xD() == (1 - x) * (-3 * x * (5 * s - 2) + 15 * s * h2)


@theorem
def separatrix_is_on_the_curve():
    """If x (5 s - 2) = 5 h2 s then x D = 0 (and x = 1 gives s = 2 / (5 (1 - h2)), the exit angle)."""
    with given(x * (5 * s - 2) == 5 * h2 * s):
        return show(xD() == 0)


@theorem
def no_equilibrium_at_s_zero():
    """At omega = 0 or pi (s = 0): g = 2 x^2 > 0 for x > 0.  The only critical points have s = 1."""
    with given(x > 0):
        return show(2 * x**2 + 5 * 0 * (h2 - x**2) > 0)


# ---------------------------------------------------------------------------------------------
# 3.  The cubic R3(x), x'^2 = 16 eps^2 R3(x), and the period bound.
# ---------------------------------------------------------------------------------------------
F0 = unknown("F")  # the value of Phi on the orbit


def _A():
    return x * (F0 + 5 + 3 * h2 - 6 * x)


def _B():
    return 15 * (1 - x) * (x - h2)


def _R3():
    return (F0 + 5 + 3 * h2 - 6 * x) * (_B() - _A())


@theorem
def cubic_expanded():
    """R3 = 54 x^3 - (3F + 99 h2 + 105) x^2 + (-F^2 + 9 F h2 + 5 F + 36 h2^2 + 180 h2 + 50) x - 15 h2 (F + 3 h2 + 5)."""
    return _R3() == (
        54 * x**3
        - (3 * F0 + 99 * h2 + 105) * x**2
        + (-(F0**2) + 9 * F0 * h2 + 5 * F0 + 36 * h2**2 + 180 * h2 + 50) * x
        - 15 * h2 * (F0 + 3 * h2 + 5)
    )


@theorem
def cubic_at_one_is_minus_gap_squared():
    """R3(1) = -(F - Phi_s)^2: the point x = 1 (e = 0) is never inside the oscillation of x."""
    a1 = F0 + 5 + 3 * h2 - 6  # A(1); and B(1) = 0
    return a1 * (0 - a1) == -((F0 - (1 - 3 * h2)) ** 2)


@theorem
def x_speed_squared_is_the_cubic():
    """On the level A = s B (that is Phi = F):  B^2 s (1 - s) = A (B - A).

    Since (x')^2 = 4 x eps^2 (B / x)^2 4 s (1 - s) = 16 eps^2 B^2 s (1-s) / x and R3 = (A / x)(B - A),
    this is (x')^2 = 16 eps^2 R3.  Here eps^2 is carried by J3.
    """
    with given(_A() == s * _B()):
        return show(_B() ** 2 * s * (1 - s) == _A() * (_B() - _A()))


@theorem
def polar_plane_cubic_factors():
    """h2 = 0 (i = pi/2): R3 = x (F + 5 - 6 x)(10 - F - 9 x).  Roots 0, (F+5)/6, (10-F)/9."""
    lhs = (F0 + 5 - 6 * x) * (15 * (1 - x) * x - x * (F0 + 5 - 6 * x))
    return lhs == x * (F0 + 5 - 6 * x) * (10 - F0 - 9 * x)


@theorem
def root_gap_from_the_pole_gap():
    """R3 = 54 (x-x1)(x-x2)(x-x3) and R3(1) = -D^2 give 54 m p q = D^2 with m = 1-x1, p = 1-x2,
    q = x3-1.  If 0 < m <= 1 then (p + q)^2 >= 2 D^2 / 27, i.e. x3 - x2 >= 2 |D| / sqrt 54."""
    m, p, q, D = unknown("m"), unknown("p"), unknown("q"), unknown("D")
    with given(m > 0, m <= 1, p > 0, q > 0, 54 * m * p * q == D**2, example=[m == 1, p == 2, q == 3, D == 18]):
        pq_big = 54 * p * q >= D**2
        sq = (p - q) ** 2 >= 0
        return show(54 * (p + q) ** 2 >= 4 * D**2, using=[pq_big, sq])


@theorem
def kozai_point_exact_example():
    """h2 = 3/20: x* = 1/2 (3 x^2 = 5 h2).  Then g(s=1) = 0 and Phi_K - Phi_s = 9 (1-x*)^2 = 9/4."""
    xs, hh = Q(1, 2), Q(3, 20)
    g_ok = 2 * xs**2 + 5 * (hh - xs**2) == 0
    # x (Phi_K - Phi_s) = -(1-x)(6x - 15 (x-h2))
    gap_ok = -(1 - xs) * (6 * xs - 15 * (xs - hh)) == 9 * xs * (1 - xs) ** 2
    return g_ok and gap_ok and (9 * (1 - xs) ** 2 == Q(9, 4))


@theorem
def classification_rests_on():
    """What the program does not show.  Each is a named hand join in the .md."""
    return (
        sorry("J1: Kepler averaging and Hamilton's equations in Delaunay variables (textbook, recalled)")
        and sorry("J4: a compact regular level component of a 1-dof Hamiltonian is one periodic orbit; the "
                  "period is the integral of dx/|x'| between simple roots")
        and sorry("J5: for 0<|h|<1 the reduced space is a 2-sphere with (eta, omega) polar at the two poles")
        and sorry("the integral of dx / sqrt((x-x1)(x2-x)) over [x1, x2] equals pi")
    )


@main
def run():
    print("m1o checks run")
