"""R2 G1-H21 (round 2, second attack): the circle action of I = sqrt(a) in closed form.

The new idea. g_s, the flow of I for time s, is the Kepler flow run until the mean anomaly has moved by s.
In Cartesian (q, u) it has the closed form of Lagrange's f and g coefficients:

    g_s(q, u) = (f q + G u, F q + Gd u),
    f  = 1 - (a / r0)(1 - c),            G  = w r0 sn + a sg (1 - c),
    F  = -w sn / (r r0),                 Gd = 1 - (a / r)(1 - c),
    r  = a + (r0 - a) c + w sg sn,       c = cos x, sn = sin x,

with r0 = sqrt(q.q), sg = q.u, a = -1/(2 eps), w = sqrt(a) = I, and x the root of the Kepler equation in
difference form

    Phi(x) = x - A sin x + B (1 - cos x) = s,      A = 1 - r0 / a,  B = sg / w.

Every coefficient depends on x only through cos x and sin x. So g_{2 pi} = id is the algebraic fact
x(2 pi) = 2 pi, c = 1, sn = 0 -> (f, G, F, Gd) = (1, 0, 0, 1), at complex points too. No identity theorem.

What this program checks, all in exact rational arithmetic, as polynomial identities in the ring
Q[c, sn, w, r0, sg] modulo c^2 + sn^2 - 1 (normal form: sn of degree <= 1; a polynomial is in the ideal iff
its normal form is 0, since the generator is monic in sn):

  * L1-L2: q(s).q(s) = r^2 and u(s).u(s) = 2/r - 1/a, using only q.q = r0^2, q.u = sg, u.u = 2/r0 - 1/a;
  * L3-L6: the four derivative identities that make s -> g_s(z) solve dq/ds = w^3 u, du/ds = -w^3 q/r^3;
  * K0-K1: Phi'(x) = r / a, and G = w^3 (s - x + sin x) on the Kepler equation;
  * E: A^2 + B^2 = e^2 = 1 - L^2 / a;
  * the values at x = 0 and at x = 2 pi;
  * the rational constants of the complex Kepler contraction for e <= 1/2 (cosh, sinh of 1/2 bounded by
    Taylor sums with a remainder);
  * (a): dH0/dI = I^-3 at rational points, and the Fourier-mode primitive of the averaging step.

What it does not check, by named sorry: uniqueness of ODE solutions (Picard-Lindelof), Weierstrass and
Cauchy estimates, the existence of a uniform-continuity radius delta, and that Hamiltonian flows are
symplectic. Those are textbook steps; the .md lists them as joins.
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
                k = tuple(x + y for x, y in zip(k1, k2))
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
        k0 = (k[0], k[1] - 2) + k[2:]
        k2 = (k[0] + 2, k[1] - 2) + k[2:]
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
            kk = (k[0] - 1, k[1] + 1) + k[2:]
            out[kk] = out.get(kk, 0) - k[0] * v
        if k[1]:
            kk = (k[0] + 1, k[1] - 1) + k[2:]
            out[kk] = out.get(kk, 0) + k[1] * v
    return _clean(out)


def at(p, cval, snval):
    """Substitute numbers for c and sn; the result is a polynomial in (w, r0, sg)."""
    out = {}
    for k, v in p.items():
        kk = (0, 0) + k[2:]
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
# The Lagrange identities.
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
    # w^3 (1 - A) = w r0 ; w^3 B = a sg.
    k1 = is_zero(sub(add(mul(w, r0, sn), mul(a, sg, omc)), G))
    # a * L^2 = 2 r0 a - r0^2 - a sg^2
    aL2 = sub(sub(scale(2, mul(r0, a)), mul(r0, r0)), mul(a, sg, sg))
    e = is_zero(sub(add(mul(aA, aA), mul(a, sg, sg)), sub(mul(a, a), aL2)))
    return k0 and k1 and e


@theorem
def time_zero_and_time_two_pi_are_the_identity():
    """At x = 0 and at x = 2 pi (c = 1, sn = 0): f = 1, G = 0, F = 0, Gd = 1, r = r0."""
    ok = at(fN, 1, 0) == r0 and at(G, 1, 0) == {} and at(GdN, 1, 0) == at(r, 1, 0)
    ok = ok and at(r, 1, 0) == r0
    # F has numerator -w sn, which is 0 at sn = 0.
    return ok and at(mul(w, sn), 1, 0) == {}


@theorem
def the_identity_checker_is_not_vacuous():
    """Controls: a wrong sign in G, or dropping the energy relation, is detected."""
    g_bad = add(mul(w, r0, sn), scale(-1, mul(a, sg, omc)))
    bad1 = add(mul(r0, a, fN, fN), scale(2, mul(a, sg, fN, g_bad)), mul(g_bad, g_bad, UU))
    bad2 = add(mul(r0, a, fN, fN), scale(2, mul(a, sg, fN, G)), mul(G, G, scale(2, a)))
    return (not is_zero(sub(bad1, mul(r0, a, r, r)))) and (not is_zero(sub(bad2, mul(r0, a, r, r))))


# ---------------------------------------------------------------------------------------------
# Constants of the complex Kepler contraction (section 3 of the .md).
# ---------------------------------------------------------------------------------------------

H = Rat(1, 2)  # half-width of the x-strip
H_S = Rat(1, 20)  # half-width of the s-strip
DELTA_AB = Rat(1, 20)  # complex perturbation of A and B
E1 = Rat(1, 2)  # e <= 1/2 on K_in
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
    """|psi'| <= (e1 + 2 delta) cosh h < 1, and |Im s| + e1 sinh h + delta (1 + 2 cosh h) <= h."""
    return LIP < 1 and H_S + E1 * SH + DELTA_AB * (1 + 2 * CH) <= H


@theorem
def the_radius_has_positive_real_part():
    """Re((1 + eta)(1 + psi')) >= 1 - eta - LIP (1 + eta) > 0, so Re r > 0 and sqrt(r^2) = r."""
    return 1 - ETA - LIP * (1 + ETA) > 0


# ---------------------------------------------------------------------------------------------
# (a) and the averaging primitive (kept from the first attack).
# ---------------------------------------------------------------------------------------------

SAMPLES = [Rat(1, 2), Rat(1), Rat(3, 2), Rat(2), Rat(7, 3)]


@theorem
def h0_is_a_function_of_i_with_derivative_i_cubed_inverse():
    """H0 = -1/(2 I^2): dH0/dI = I^-3, checked against a difference quotient identity
    (H0(I+t) - H0(I)) = t (2I + t) / (2 I^2 (I+t)^2), whose t -> 0 limit is I^-3."""

    def h0(i):
        return -1 / (2 * i**2)

    for i in SAMPLES:
        for t in (Rat(1, 7), Rat(-1, 11)):
            if h0(i + t) - h0(i) != t * (2 * i + t) / (2 * i**2 * (i + t) ** 2):
                return False
        if (2 * i) / (2 * i**2 * i**2) != 1 / i**3:
            return False
    return True


@theorem
def the_primitive_of_a_mode_solves_the_homological_equation():
    """For Y = e^{iks}, k != 0: (1/2pi) int_0^{2pi} s e^{iks} ds = 1/(ik) (the e^{iks}/k^2 term vanishes
    over a period), so chi = -(1/2pi) int s Y(g_s) ds has mode -Y_k/(ik) and d chi/ds = -Y.
    Checked: ik * (-i/k) = 1 as Gaussian rationals."""
    for k in (-3, -2, -1, 1, 2, 5):
        re, im = Rat(0), Rat(-1, k)  # 1/(ik) = -i/k
        if (0 * re - k * im, 0 * im + k * re) != (1, 0):
            return False
    return True


# ---------------------------------------------------------------------------------------------
# The assembled claim (corrected statement of the .md, section 2).
# ---------------------------------------------------------------------------------------------


@theorem
def circle_action_complex_tube():
    """(a), (b), (c) of the corrected statement."""
    algebra = (
        lagrange_position_has_length_r()
        and lagrange_velocity_keeps_the_energy()
        and lagrange_derivatives_give_the_kepler_field()
        and kepler_equation_and_eccentricity()
        and time_zero_and_time_two_pi_are_the_identity()
        and the_identity_checker_is_not_vacuous()
    )
    constants = (
        the_tail_bound_is_valid()
        and kepler_map_is_a_contraction_of_the_strip()
        and the_radius_has_positive_real_part()
    )
    rest = (
        h0_is_a_function_of_i_with_derivative_i_cubed_inverse()
        and the_primitive_of_a_mode_solves_the_homological_equation()
    )
    return (
        algebra
        and constants
        and rest
        and sorry(
            "uniqueness of solutions of dz/ds = X(z) for X holomorphic (so locally Lipschitz) on an open set "
            "of C^6, real time s (Picard-Lindelof): identifies the closed form with the flow g_s of X_I, and "
            "gives the group law g_t o g_s = g_{t+s} wherever both sides are given by the closed form"
        )
        and sorry(
            "Weierstrass: a locally uniform limit of holomorphic functions is holomorphic (for the root "
            "x(s, A, B) of Phi(x) = s as the limit of the iterates x_{n+1} = s - psi(x_n)); and Cauchy "
            "estimates on polydiscs, for derivatives of order <= m of g_s on N_delta, from a bound M on N_{3 delta/2}, polydisc radius delta/(2 sqrt 6)"
        )
        and sorry(
            "existence of delta > 0: A, B, a, q.q, q.u are holomorphic near the compact K_in, so uniformly "
            "continuous on a compact neighbourhood; pick delta with |A - A_r|, |B - B_r| <= 1/20, "
            "|a - a_r| <= a_r/10, q.q off (-inf, 0] and eps off [0, inf) within distance 2 delta of a real point z_r of K_in"
        )
        and sorry(
            "a Hamiltonian flow (real, or holomorphic for a holomorphic Hamiltonian) preserves the symplectic form"
        )
    )


# Prints:
#
#     g_{2pi} = id: (f, G, F, Gd) at x = 2 pi is (1, 0, 0, 1); Kepler contraction constant < 0.68
#
@main
def report():
    print(
        "g_{2pi} = id: (f, G, F, Gd) at x = 2 pi is (1, 0, 0, 1); Kepler contraction constant "
        + ("< 0.68" if LIP < Rat(68, 100) else ">= 0.68")
    )
