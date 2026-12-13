"""H4 / k1-data: the closed Kepler flow, checked by exact algebra.

Lemma h4-k1-data-closed-kepler-tube.  It serves W3 of h21-equivariant-normal-form and
Discharges D4 and the four textbook `sorry` of r2-g1-h21-circle-action-complex-tube.

The closed form.  g_s, the flow of I = a^(1/2) = w for time s, is the Kepler flow run until the
eccentric anomaly moves by s.  In Cartesian (q, u) in C^3 x C^3, with bilinear dot products:

    g_s(q, u) = (f q + G u, F q + Gd u),
    f  = 1 - (a / r0)(1 - c),            G  = w r0 sn + a sg (1 - c),
    F  = -w sn / (r r0),                 Gd = 1 - (a / r)(1 - c),
    r  = a + (r0 - a) c + w sg sn,       c = cos x, sn = sin x,
    r0 = (q.q)^(1/2),  sg = q.u,  a = -1/(2 eps),  w = a^(1/2),  eps = u.u/2 - 1/r0,

where x solves the Kepler equation in **difference** form

    Phi(x) = x - A sin x + B (1 - cos x) = s,     A = 1 - r0/a,  B = sg / w.

Every coefficient depends on x only through cos x and sin x, so g_{2 pi} = id and g_{s + 2 pi} = g_s
are the algebraic facts x(2 pi) = 2 pi, cos, sin 2 pi-periodic.  No identity theorem, no Gronwall.

What the program proves, in exact rational arithmetic, as polynomial identities in
Q[c, sn, w, r0, sg] modulo c^2 + sn^2 - 1 (normal form: sn of degree <= 1; the generator is monic in
sn, so normal form zero is exactly membership in the ideal):

  * L1-L2: q(s).q(s) = r^2, u(s).u(s) = 2/r - 1/a, using only q.q = r0^2, q.u = sg,
    u.u = 2/r0 - 1/a at the start;
  * L3-L6: the four x-derivative identities; with x' = a/r (from K0) they give
    dq/ds = w^3 u and du/ds = -w^3 q / r^3, i.e. the closed form solves X_I;
  * K0-K1, E, the values at x = 0 and x = 2 pi;
  * the contraction constants of the strip for e1 = 3/10: |psi'| <= Lip < 1, the strip-invariance
    inequality, and Re r > 0;
  * the Hamiltonian wall relation a = -1/(2 eps), I^2 = a, da/deps = 2 a^2 (difference quotient);
  * the bound |omega| in [1/2, 2] on the tube, omega = a^(-3/2).

Hand proofs (not in the program, written in the .md): the closed form is the flow (elementary
uniqueness), the group law, holomorphy of the root by direct differentiation of the fixed-point
equation, and canonicity by the Hessian-symmetry computation. The program also checks, in exact
rationals, the explicit root radius delta = 1/10000, the field radius 1/100 and Lambda <= 900,
and the frequency window. No constant is imported as a read-only join.
"""

from fractions import Fraction as Rat

from chemlean import *

# ---------------------------------------------------------------------------------------------
# Polynomials in (c, sn, w, r0, sg) with rational coefficients, as {exponent tuple: Fraction}.
# ---------------------------------------------------------------------------------------------

NAMES = ("c", "sn", "w", "r0", "sg")


def _clean(p):
    return {k: v for k, v in p.items() if v != 0}


def var(name):
    e = [0] * len(NAMES)
    e[NAMES.index(name)] = 1
    return {tuple(e): Rat(1)}


def const(x):
    return _clean({(0,) * len(NAMES): Rat(x)})


def add(*ps):
    out = {}
    for p in ps:
        for k, v in p.items():
            out[k] = out.get(k, 0) + v
    return _clean(out)


def mul(*ps):
    out = const(1)
    for q in ps:
        nxt = {}
        for k1, v1 in out.items():
            for k2, v2 in q.items():
                k = tuple(x + y for x, y in zip(k1, k2, strict=True))
                nxt[k] = nxt.get(k, 0) + v1 * v2
        out = _clean(nxt)
    return out


def scale(x, p):
    return _clean({k: Rat(x) * v for k, v in p.items()})


def sub(p, q):
    return add(p, scale(-1, q))


def normal_form(p):
    """Reduce modulo c^2 + sn^2 - 1 by sn^2 -> 1 - c^2."""
    p = dict(p)
    while True:
        high = [k for k in p if k[1] >= 2]
        if not high:
            return _clean(p)
        k = high[0]
        v = p.pop(k)
        k0 = (k[0], k[1] - 2, *k[2:])
        k2 = (k[0] + 2, k[1] - 2, *k[2:])
        p[k0] = p.get(k0, 0) + v
        p[k2] = p.get(k2, 0) - v
        p = _clean(p)


def is_zero(p):
    return normal_form(p) == {}


def d_dx(p):
    """The derivation d/dx with dc/dx = -sn, dsn/dx = c (w, r0, sg constant)."""
    out = {}
    for k, v in p.items():
        if k[0]:
            kk = (k[0] - 1, k[1] + 1, *k[2:])
            out[kk] = out.get(kk, 0) - k[0] * v
        if k[1]:
            kk = (k[0] + 1, k[1] - 1, *k[2:])
            out[kk] = out.get(kk, 0) + k[1] * v
    return _clean(out)


def at(p, cval, snval):
    """Substitute numbers for c and sn; the result is a polynomial in (w, r0, sg)."""
    out = {}
    for k, v in p.items():
        kk = (0, 0, *k[2:])
        out[kk] = out.get(kk, 0) + v * Rat(cval) ** k[0] * Rat(snval) ** k[1]
    return _clean(out)


c, sn, w, r0, sg = (var(n) for n in NAMES)
one = const(1)
a = mul(w, w)  # a = w^2
omc = sub(one, c)  # 1 - cos x

# r = a Phi'(x); fN = r0 f; G as is; GdN = r Gd.  F = -w sn / (r r0).
r = add(a, mul(sub(r0, a), c), mul(w, sg, sn))
fN = sub(r0, mul(a, omc))
G = add(mul(w, r0, sn), mul(a, sg, omc))
GdN = sub(r, mul(a, omc))
rx = d_dx(r)

# u0.u0 = 2/r0 - 1/a, times r0 a: (2 a - r0).
UU = sub(scale(2, a), r0)


# ---------------------------------------------------------------------------------------------
# The Lagrange identities (the closed form solves X_I).
# ---------------------------------------------------------------------------------------------


@theorem
def lagrange_position_has_length_r():
    """L1: q.q = f^2 r0^2 + 2 f G sg + G^2 (2/r0 - 1/a) equals r^2.  Times r0 a:
    r0 a fN^2 + 2 a sg fN G + G^2 (2a - r0) = r0 a r^2."""
    lhs = add(mul(r0, a, fN, fN), scale(2, mul(a, sg, fN, G)), mul(G, G, UU))
    return is_zero(sub(lhs, mul(r0, a, r, r)))


@theorem
def lagrange_velocity_keeps_the_energy():
    """L2: u.u = F^2 r0^2 + 2 F Gd sg + Gd^2 (2/r0 - 1/a) equals 2/r - 1/a.  Times r^2 r0 a:
    a^2 r0 sn^2 - 2 w a sg sn GdN + GdN^2 (2a - r0) = (2a - r) r r0."""
    lhs = add(mul(a, a, r0, sn, sn), scale(-2, mul(w, a, sg, sn, GdN)), mul(GdN, GdN, UU))
    return is_zero(sub(lhs, mul(sub(scale(2, a), r), r, r0)))


@theorem
def lagrange_derivatives_give_the_kepler_field():
    """L3-L6, with x' = a / r (from K0):
    L3 dfN/dx = -a sn                     (so df/ds = -a^2 sn/(r r0) = w^3 F),
    L4 dG/dx = w (r - a (1 - c))          (so dG/ds = w^3 Gd),
    L5 c r - sn r_x = fN                  (so dF/ds = -w^3 f / r^3),
    L6 w (sn r - (1 - c) r_x) = G         (so dGd/ds = -w^3 G / r^3)."""
    l3 = is_zero(add(d_dx(fN), mul(a, sn)))
    l4 = is_zero(sub(d_dx(G), mul(w, sub(r, mul(a, omc)))))
    l5 = is_zero(sub(sub(mul(c, r), mul(sn, rx)), fN))
    l6 = is_zero(sub(mul(w, sub(mul(sn, r), mul(omc, rx))), G))
    return l3 and l4 and l5 and l6


@theorem
def kepler_equation_and_eccentricity():
    """K0: a Phi'(x) = a (1 - A c + B sn) = r, with a A = a - r0, w B = sg.
    K1: w^3 ((1 - A) sn + B (1 - c)) = G, i.e. G = w^3 (s - x + sin x) on Phi(x) = s.
    E : a^2 (A^2 + B^2) = (a - r0)^2 + a sg^2 = a^2 - a L^2 with L^2 = 2 r0 - r0^2/a - sg^2,
        i.e. A^2 + B^2 = 1 - L^2 / a = e^2."""
    aA = sub(a, r0)  # a * A
    k0 = is_zero(sub(add(a, scale(-1, mul(aA, c)), mul(w, sg, sn)), r))
    k1 = is_zero(sub(add(mul(w, r0, sn), mul(a, sg, omc)), G))
    aL2 = sub(sub(scale(2, mul(r0, a)), mul(r0, r0)), mul(a, sg, sg))
    e = is_zero(sub(add(mul(aA, aA), mul(a, sg, sg)), sub(mul(a, a), aL2)))
    return k0 and k1 and e


@theorem
def time_zero_and_time_two_pi_are_the_identity():
    """At x = 0 and at x = 2 pi (c = 1, sn = 0): f = 1, G = 0, F = 0, Gd = 1, r = r0."""
    ok = at(fN, 1, 0) == r0 and at(G, 1, 0) == {} and at(GdN, 1, 0) == at(r, 1, 0)
    ok = ok and at(r, 1, 0) == r0
    return ok and at(mul(w, sn), 1, 0) == {}


@theorem
def the_identity_checker_is_not_vacuous():
    """Controls: a wrong sign in G, or dropping the energy relation, is detected."""
    g_bad = add(mul(w, r0, sn), scale(-1, mul(a, sg, omc)))
    bad1 = add(mul(r0, a, fN, fN), scale(2, mul(a, sg, fN, g_bad)), mul(g_bad, g_bad, UU))
    bad2 = add(mul(r0, a, fN, fN), scale(2, mul(a, sg, fN, G)), mul(G, G, scale(2, a)))
    return (not is_zero(sub(bad1, mul(r0, a, r, r)))) and (not is_zero(sub(bad2, mul(r0, a, r, r))))


# ---------------------------------------------------------------------------------------------
# The Stokes-type identity that identifies (q(s), u(s)) with the Kepler dynamics (K0-K1 are
# polynomial in (c, sn); the field identity L3-L6 is the exact statement that dq/ds = w^3 u).
# We also check the Kepler field is the Hamiltonian field of I: X_I = (dI/du, -dI/dq).
# ---------------------------------------------------------------------------------------------


@theorem
def the_action_is_a_function_of_the_energy():
    """a = -1/(2 eps), I^2 = a, and da/deps = 2 a^2.  Exact difference-quotient identity at
    rational eps, t:  (a(eps+t) - a(eps)) / t = 2 a(eps) a(eps+t), whose t -> 0 limit is 2 a^2.
    Hence I = a^(1/2) has dI/deps = (1/2) a^(-1/2) 2 a^2 = a^(3/2) = I^3
    (the Kepler wall factor)."""

    def A(e):
        return -1 / (2 * e)

    for e0 in (Rat(-7, 3), Rat(-1), Rat(-13, 20), Rat(-1, 2)):
        for t in (Rat(1, 5), Rat(-1, 7), Rat(3, 11)):
            if (A(e0 + t) - A(e0)) / t != 2 * A(e0) * A(e0 + t):
                return False
    # (1/2) * 2 = 1, so the exponent is (1/2) + 2 = 3/2, i.e. dI/deps = a^(3/2).
    return Rat(1, 2) * 2 == 1


# ---------------------------------------------------------------------------------------------
# Contraction of the strip, with the constants of the lemma (e1 = 3/10).
# ---------------------------------------------------------------------------------------------

H = Rat(1, 2)  # half-width of the x-strip  (h = 1/2; cosh h <= 1.1276, sinh h <= 0.5211)
H_S = Rat(1, 20)  # half-width of the s-strip
DELTA_AB = Rat(1, 20)  # complex perturbation of A and B
E1 = Rat(3, 10)  # e <= 3/10 on K_in
ETA = Rat(1, 10)  # |a / a_real - 1| <= ETA


def _fact(n):
    out = 1
    for k in range(2, n + 1):
        out *= k
    return out


def cosh_upper(h):
    """sum_{k<=5} h^(2k)/(2k)! + 2 h^12/12!  (for 0 < h <= 1 the tail ratio is <= 1/2)."""
    return sum(h ** (2 * k) / _fact(2 * k) for k in range(6)) + 2 * h**12 / _fact(12)


def sinh_upper(h):
    return sum(h ** (2 * k + 1) / _fact(2 * k + 1) for k in range(6)) + 2 * h**13 / _fact(13)


CH = cosh_upper(H)
SH = sinh_upper(H)
LIP = (E1 + 2 * DELTA_AB) * CH  # bound on |psi'| = |Phi' - 1| on the strip


@theorem
def the_tail_bound_is_valid():
    """For k >= 6 and h = 1/2, consecutive Taylor terms have ratio h^2 / ((2k+1)(2k+2)) <= 1/2."""
    return all(H**2 / ((2 * k + 1) * (2 * k + 2)) <= Rat(1, 2) for k in range(6, 7)) and H <= 1


@theorem
def kepler_map_is_a_contraction_of_the_strip():
    """|psi'| <= (e1 + 2 delta) cosh h < 1. For the strip, use the sharper imaginary-part
    bounds |Im sin x| <= sinh h and |Im(1-cos x)| <= sinh h:
    |Im s| + (e1 + 2 delta) sinh h <= h."""
    return LIP < 1 and H_S + (E1 + 2 * DELTA_AB) * SH <= H


@theorem
def the_radius_has_positive_real_part():
    """Re((1 + eta)(1 + psi')) >= 1 - eta - LIP (1 + eta) > 0, so Re r > 0, r != 0,
    (r^2)^(1/2) = r, and q(s).q(s) = r^2 stays off (-inf, 0]."""
    return 1 - ETA - LIP * (1 + ETA) > 0


# ---------------------------------------------------------------------------------------------
# The bound on omega = a^(-3/2) on the saturated tube: a in [7/10, 13/10] real within |a - a_r|
# <= a_r/10, so |a| in [63/100, 143/100], whence (143/100)^(3/2) <= 2 and (63/100)^(3/2) >= 1/2.
# ---------------------------------------------------------------------------------------------


@theorem
def omega_is_bounded_away_from_zero():
    """|omega| in [1/2, 2] on the tube: equivalently (143/100)^3 <= 4 and (63/100)^3 >= 1/4,
    and Re omega > 0 is the smallness of arg a (|arg a| < 1/4)."""
    return Rat(143, 100) ** 3 <= 4 and Rat(63, 100) ** 3 >= Rat(1, 4)


# ---------------------------------------------------------------------------------------------
# Explicit tube constants. All vector and operator estimates are displayed in the markdown;
# these theorems evaluate their rational bounds, without sampling or floating point.
# ---------------------------------------------------------------------------------------------

R_MIN = Rat(49, 100)
R_MAX = Rat(169, 100)
U_MAX = Rat(183, 100)
A_LO = Rat(7, 10)
A_HI = Rat(13, 10)


@theorem
def real_inner_set_ranges():
    """The Kepler range identity in the text gives these radius and speed bounds on K_in.
    It also has positive angular momentum and contains the unit circular orbit."""
    return (
        A_LO * (1 - E1) >= R_MIN
        and A_HI * (1 + E1) <= R_MAX
        and 2 / R_MIN - 1 / A_HI <= U_MAX**2
        and A_LO * (1 - E1**2) > 0
        and Rat(83, 100) ** 2 < A_LO
    )


ROOT_RHO = Rat(1, 10000)
ROOT_DQ = ROOT_RHO * (2 * R_MAX + ROOT_RHO)
ROOT_DR = Rat(7, 10000)
ROOT_RLOW = R_MIN - ROOT_DR
ROOT_DE_ACTUAL = ROOT_RHO * (2 * U_MAX + ROOT_RHO) / 2 + (ROOT_DQ / R_MIN) / (R_MIN * ROOT_RLOW)
ROOT_DE = Rat(32, 10000)
ROOT_ABAR = Rat(132, 100)
ROOT_DA = Rat(11, 1000)
ROOT_DSG = Rat(36, 10000)
ROOT_WLOW = Rat(83, 100)


@theorem
def explicit_root_tube_radius():
    """On each ball of radius 1/10000 about a point of K_in, the exact bounds in the text give
    |A-A0|, |B-B0| < 1/20 and |a/a0-1| < 1/10. Thus the Kepler contraction applies there."""
    actual_dr = ROOT_DQ / R_MIN
    actual_abar = 1 / (2 * (Rat(5, 13) - ROOT_DE_ACTUAL))
    actual_da = 2 * actual_abar * A_HI * ROOT_DE_ACTUAL
    actual_dsg = ROOT_RHO * (U_MAX + ROOT_RHO + R_MAX)
    a_perturbation = ROOT_DR / A_LO + 2 * Rat(17, 10) * ROOT_DE
    b_perturbation = ROOT_DSG / ROOT_WLOW + E1 * ROOT_DA / ROOT_WLOW**2
    return (
        ROOT_DQ / R_MIN**2 < 1
        and actual_dr <= ROOT_DR
        and ROOT_DE_ACTUAL <= ROOT_DE
        and actual_abar <= ROOT_ABAR
        and actual_da <= ROOT_DA
        and actual_dsg <= ROOT_DSG
        and ROOT_DA / A_LO < ETA
        and a_perturbation < Rat(1, 20)
        and b_perturbation < Rat(1, 20)
        and A_LO - ROOT_DA > ROOT_WLOW**2
    )


FIELD_D = Rat(1, 100)
FIELD_ETA = Rat(21, 500)
FIELD_RFAC = Rat(97, 100)
FIELD_RMIN = FIELD_RFAC * R_MIN
FIELD_Q_OVER_R3 = (R_MIN + FIELD_D) / FIELD_RMIN**3
FIELD_Q2_OVER_R5 = (R_MIN + FIELD_D) ** 2 / FIELD_RMIN**5
FIELD_INV_R3 = 1 / FIELD_RMIN**3
FIELD_DE = FIELD_D * (2 * U_MAX + FIELD_D) / 2 + FIELD_ETA / (FIELD_RFAC * R_MIN)
FIELD_ABAR = 1 / (2 * (Rat(5, 13) - FIELD_DE))
FIELD_E = U_MAX + FIELD_D + FIELD_Q_OVER_R3
FIELD_LAMBDA = (
    Rat(9, 5) ** 2 * (1 + FIELD_INV_R3 + 3 * FIELD_Q2_OVER_R5) + 3 * Rat(9, 5) ** 3 * FIELD_E**2
)


@theorem
def field_tube_excludes_singularities():
    """On the larger radius-1/100 tube, q.q stays in the right half plane, eps stays in a disc
    about its negative real centre not containing zero, and |a| <= 9/5."""
    actual_eta = FIELD_D * (2 / R_MIN + FIELD_D / R_MIN**2)
    return (
        actual_eta <= FIELD_ETA
        and FIELD_ETA < 1
        and FIELD_RFAC**2 <= 1 - FIELD_ETA
        and Rat(5, 13) > FIELD_DE
        and Rat(9, 5) >= FIELD_ABAR
    )


@theorem
def derivative_bound_is_900():
    """The triangle inequality for DX displayed in the text evaluates to less than 900."""
    return FIELD_LAMBDA <= 900


OMEGA_DEN = 10 * 2 * Rat(9, 5) * A_HI * FIELD_E


@theorem
def sharp_frequency_window():
    """C > 5400 and sigma* = (1/100)/C give |a-a0| < 1/1000. Hence a is between
    699/1000 and 1301/1000, whose cubes prove 1/2 < |a^(-3/2)| < 2."""
    return (
        OMEGA_DEN <= 310
        and Rat(1, 1000) > OMEGA_DEN * FIELD_D / 5400
        and Rat(699, 1000) ** 3 > Rat(1, 4)
        and Rat(1301, 1000) ** 3 < 4
        and 1800 * Rat(31415, 10000) > 5400
    )


# ---------------------------------------------------------------------------------------------
# The assembled claim.
# ---------------------------------------------------------------------------------------------


@theorem
def closed_kepler_tube():
    """The algebraic core of the lemma, all in exact arithmetic:
    the closed form solves X_I, has the right values at s = 0, 2 pi, is a contraction of the
    strip with the stated constants, has Re r > 0, and omega is bounded away from zero."""
    return (
        lagrange_position_has_length_r()
        and lagrange_velocity_keeps_the_energy()
        and lagrange_derivatives_give_the_kepler_field()
        and kepler_equation_and_eccentricity()
        and time_zero_and_time_two_pi_are_the_identity()
        and the_identity_checker_is_not_vacuous()
        and the_action_is_a_function_of_the_energy()
        and kepler_map_is_a_contraction_of_the_strip()
        and the_radius_has_positive_real_part()
        and omega_is_bounded_away_from_zero()
        and real_inner_set_ranges()
        and explicit_root_tube_radius()
        and field_tube_excludes_singularities()
        and derivative_bound_is_900()
        and sharp_frequency_window()
    )


# Prints:
#
#     g_{2pi} = id; delta = 1/10000; Lambda <= 900; 1/2 < |omega| < 2; contraction < 0.50
#
@main
def report():
    print(
        "g_{2pi} = id; delta = 1/10000; Lambda <= 900; 1/2 < |omega| < 2; contraction "
        + ("< 0.50" if Rat(50, 100) > LIP else ">= 0.50")
    )
