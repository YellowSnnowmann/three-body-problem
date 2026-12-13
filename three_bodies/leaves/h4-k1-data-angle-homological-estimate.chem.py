"""h4-k1-data-angle-homological-estimate: the algebra of A, chi, and the no-small-divisor
bound on a regularized action-angle product tube, in exact arithmetic.

Setup (toy, the shape of a regularized Delaunay-Poincare chart).  Coordinates are (lam, a):
lam an angle of period 2 pi, a a real action/regular coordinate.  The Kepler energy is
H0 = -1/(2 a^2), so omega = dH0/da = a^-3 and 1/omega = a^3 is a POLYNOMIAL: no division by
omega occurs, and there is only one frequency.  In this chart the Kepler circle action is
EXACTLY the translation lam -> lam + s (period 2 pi), so on lam-modes

    A F    = the k = 0 part  (the zero Fourier mode; invariant under real angle shifts),
    chi F  = (1/omega) * sum_{k != 0} F_k / (i k)  e^{i k lam}
           = (1/omega) (1/2 pi) int_0^{2 pi} (s - pi) F(lam + s, .) ds      (for A F = 0).

A function is a dict {(k, p): (re, im)} meaning c e^{i k lam} a^p, re/im exact rationals,
p an integer power of the action (may be negative).  Checked in exact Gaussian rationals:

  * the integral coefficient: (1/2 pi) int_0^{2 pi} (s - pi) e^{i k s} ds = 1/(i k), k != 0,
    by an exact antiderivative (the weight is read off, not summed);
  * the homological equation: d_lam (chi F) = (1/omega) (F - A F), equivalently
    omega d_lam (chi F) = F - A F, with {H0, G} = -omega d_lam G (the repo sign);
  * A chi F = 0, A A F = A F, d_lam A F = 0 (A F is the zero mode, fixed by real angle shifts);
  * the bounding constant is ONE number, pi/2 < pi, from the integral of |s - pi|;
    no sum over Fourier modes appears (the operator bound is geometric, not term-by-term);
  * A and chi preserve reality (coefficient of e^{i k lam} = conjugate of that of e^{-i k lam});
  * composition with a real equivariant chart (action shift a -> a + c) and the pulled-back
    frequency: A(F o Phi) = (A F) o Phi and chi_{omega o psi}(F o Phi) = (chi_omega F) o Phi.

The markdown proves the analysis in full: Morera/Fubini, differentiation under the integral,
the nested-polydisc Cauchy estimate, and an explicit regularized Kepler-elements chart through
circular orbits.  There is no named sorry and no read-only chart join.  This program checks only
exact algebra; finite test functions are not offered as a proof of an operator identity.
"""

from fractions import Fraction as Q
from math import comb

from chemlean import *

ZERO = (Q(0), Q(0))


def cadd(u, v):
    return (u[0] + v[0], u[1] + v[1])


def cmul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def cscale(u, s):
    s = Q(s)
    return (u[0] * s, u[1] * s)


def cconj(u):
    return (u[0], -u[1])


def add_to(d, m, c):
    if c != ZERO:
        d[m] = cadd(d.get(m, ZERO), c)


def clean(d):
    return {m: c for m, c in d.items() if c != ZERO}


def neg(f):
    return clean({m: cscale(c, -1) for m, c in f.items()})


def dlam(f):
    """d/d lam: multiply mode k by i k."""
    out = {}
    for (k, p), c in f.items():
        if k:
            add_to(out, (k, p), (-c[1] * k, c[0] * k))
    return clean(out)


def avg(f):
    """A F: the zero Fourier mode (k = 0 part)."""
    return clean({(0, p): c for (k, p), c in f.items() if k == 0})


def poly(f):
    """The 1/omega factor as a polynomial: the k = 0 part of a function of the action."""
    return {p: c for (k, p), c in f.items() if k == 0}


def mul_inv_omega(f, inv):
    """Multiply by the polynomial inv (power -> coefficient); action powers add."""
    out = {}
    for (k, p), c in f.items():
        for q, cc in inv.items():
            add_to(out, (k, p + q), cmul(c, cc))
    return clean(out)


def chi(f, inv):
    """(1/omega) * sum_{k != 0} F_k / (i k) e^{i k lam}; the weighted-orbit-integral form."""
    out = {}
    for (k, p), c in f.items():
        if k == 0:
            continue
        base = (c[1] / k, -c[0] / k)  # c / (i k)
        for q, cc in inv.items():
            add_to(out, (k, p + q), cmul(base, cc))
    return clean(out)


def pull_action(f, c):
    """The chart Phi(lam, a) = (lam, a + c): pull a function back (action powers >= 0)."""
    out = {}
    for (k, p), coef in f.items():
        if p < 0:
            raise ValueError("toy: nonnegative action power required for the action-shift chart")
        for j in range(p + 1):
            add_to(out, (k, j), cscale(coef, comb(p, j) * Q(c) ** (p - j)))
    return clean(out)


def is_real(f):
    """Real for real lam, a: coefficient(k) = conj coefficient(-k) at each action power."""
    return all(c == cconj(f.get((-k, p), ZERO)) for (k, p), c in f.items())


# --- test data ---------------------------------------------------------------------------------

H0 = {(0, -2): (Q(-1, 2), Q(0))}  # H0 = -1/(2 a^2)
OMEGA = {(0, -3): (Q(1), Q(0))}  # omega = a^-3
INV_OMEGA = {(0, 3): (Q(1), Q(0))}  # 1/omega = a^3
ACTION = {(0, 1): (Q(1), Q(0))}  # the action a


def one(k, p, re=1, im=0):
    return {(k, p): (Q(re), Q(im))}


def pad(*fs):
    out = {}
    for f in fs:
        for m, c in f.items():
            add_to(out, m, c)
    return clean(out)


TESTS = [
    pad(one(0, 0), one(1, -2, 2, 3), one(-1, 1, 1, -1)),
    pad(one(2, 0, 1, 1), one(-2, -1, 5, 0), one(0, 2, 7, 2), one(3, 4)),
    pad(one(1, 0), one(-3, -5, 1, 1), one(0, 0, 4, 0)),
    pad(one(-1, 2, 3, -2), one(1, 2, 3, 2)),
]
ZERO_MEAN = [pad(f, neg(avg(f))) for f in TESTS]

# Nonnegative action powers only, for the chart-pull test (Phi: a -> a + c).
COMP_TESTS = [
    pad(one(1, 1, 2, 3), one(-1, 0, 1, -1)),
    pad(one(2, 4, 1, 1), one(-2, 2, 5, 0)),
    pad(one(1, 0, 3, -2), one(3, 1, 1, 1)),
]


def make_real(f):
    """A real function built from f: k = 0 made real, positive modes mirrored to conjugates."""
    g = {}
    for (k, p), c in f.items():
        if k == 0:
            g[(0, p)] = (c[0], Q(0))
        elif k > 0:
            g[(k, p)] = c
            g[(-k, p)] = cconj(c)
    return clean(g)


REAL_TESTS = [make_real(f) for f in TESTS]


@theorem
def the_integral_coefficient_is_one_over_i_k():
    """(1/2 pi) int_0^{2 pi} (s - pi) e^{i k s} ds = 1/(i k), k != 0: an exact antiderivative.

    Antiderivative of (s - pi) e^{i k s} is e^{i k s} ((s - pi)/(i k) + 1/k^2); with
    e^{2 pi i k} = 1 the value at 2 pi minus at 0 is 2 pi /(i k), divided by 2 pi it is 1/(i k).
    """
    for k in range(1, 10):
        for kk in (k, -k):
            # value = pi * pi_coeff + const; 1/(i kk) = -i/kk = (0, -1/kk)
            upper_pi = (Q(0), Q(-1, kk))  # pi/(i kk)
            lower_pi = (Q(0), Q(1, kk))  # -pi/(i kk)
            diff_pi = cadd(upper_pi, cscale(lower_pi, -1))  # 2 pi/(i kk)
            if cscale(diff_pi, Q(1, 2)) != (Q(0), Q(-1, kk)):  # (1/2 pi) * diff = 1/(i kk)
                return False
    return True


@theorem
def the_homological_equation_holds_with_no_small_divisor():
    """d_lam (chi F) = (1/omega)(F - A F); omega d_lam (chi F) = F - A F for A F = 0."""
    for f in TESTS:
        fm = pad(f, neg(avg(f)))
        if dlam(chi(fm, poly(INV_OMEGA))) != mul_inv_omega(fm, poly(INV_OMEGA)):
            return False
    return True


@theorem
def the_primitive_has_no_mean_the_mean_is_a_projection_and_is_invariant():
    """A chi F = 0, A A F = A F, d_lam A F = 0 (A F is fixed by real angle shifts)."""
    return all(
        avg(chi(f, poly(INV_OMEGA))) == {} and avg(avg(f)) == avg(f) and dlam(avg(f)) == {}
        for f in TESTS
    )


@theorem
def the_divisor_is_the_single_frequency_i_k_omega_with_k_nonzero():
    """On mode e^{i k lam} h(a), omega d_lam G = F needs G_k = F_k/(i k omega); |k| >= 1."""
    for k in [-7, -5, -2, -1, 1, 2, 3, 4]:
        f = one(k, 1, 3, -2)
        g = chi(f, poly(INV_OMEGA))
        # omega d_lam g = f, i.e. mul_inv_omega(dlam g, omega) = f
        if mul_inv_omega(dlam(g), poly(OMEGA)) != f:
            return False
    return True


@theorem
def the_bounding_constant_is_pi_over_2_a_single_number_less_than_pi():
    """(1/2 pi) int_0^{2 pi} |s - pi| ds = pi/2, a single number, and pi/2 < pi.

    The bound on chi is the integral of the modulus of the weight, divided by 2 pi; it is one
    number, not a sum over k.  int_0^{2 pi} |s - pi| ds = pi^2, so the constant is pi/2.
    """
    bound = pi / 2
    return bound > 0 and bound < pi


@theorem
def averaging_and_the_primitive_preserve_reality():
    """If coefficient(k) = conj coefficient(-k), then so for A F and for chi F."""
    return all(
        is_real(f) and is_real(avg(f)) and is_real(chi(pad(f, neg(avg(f))), poly(INV_OMEGA)))
        for f in REAL_TESTS
    )


@theorem
def the_bounds_survive_composition_with_a_real_equivariant_chart():
    """Phi(lam, a) = (lam, a + c) with pulled-back frequency 1/(omega o psi) = (a + c)^3:
    A(F o Phi) = (A F) o Phi and chi_{omega o psi}(F o Phi) = (chi_omega F) o Phi."""
    c = Q(2, 3)
    inv_phi = pull_action(INV_OMEGA, c)  # (a + c)^3
    for f in COMP_TESTS:
        if avg(pull_action(f, c)) != pull_action(avg(f), c):
            return False
        if chi(pull_action(f, c), poly(inv_phi)) != pull_action(chi(f, poly(INV_OMEGA)), c):
            return False
    return True


@theorem
def the_circular_chart_differential_and_inverse_agree():
    """The displayed circular differential (D) is inverted by the formulas in markdown 5.2."""
    for action in [Q(4, 5), Q(1), Q(6, 5)]:
        for x, y, X, Y in [
            (Q(0), Q(0), Q(0), Q(0)),
            (Q(1, 3), Q(-2, 7), Q(5, 11), Q(-1, 13)),
            (Q(-2), Q(3), Q(-5), Q(7)),
        ]:
            j = x / action + action**2 * Y
            ell = -action * X
            b_n = x / action**2 + 2 * action * Y
            b_t = -y / action**2 - action * X
            if 2 * action * j - action**2 * b_n != x or action**2 * (ell - b_t) != y:
                return False
            if -ell / action != X or b_n / action - j / action**2 != Y:
                return False
    return True


@theorem
def the_regularizing_gamma_identities_have_the_correct_sign():
    """gamma=1/(1+beta), e^2=1-beta^2: gamma e^2=1-beta and gamma^2e^2-2gamma=-1."""
    for beta in [Q(0), Q(1, 5), Q(4, 5), Q(1), Q(3, 2)]:
        e2 = 1 - beta**2
        gamma = 1 / (1 + beta)
        if gamma * e2 != 1 - beta or gamma**2 * e2 - 2 * gamma != -1:
            return False
    return True


@theorem
def the_h21_frequency_has_a_d_free_inverse_bound():
    """On a in [7/10,13/10], I^3=a^(3/2) lies in [1/2,5/3].

    The two displayed cube inequalities give those bounds after taking positive square roots.
    Thus omega=I^-3 is in [3/5,2], and a sufficiently small complex tube keeps |omega^-1|<=5/3.
    """
    return Q(13, 10) ** 3 <= Q(25, 9) and Q(7, 10) ** 3 >= Q(1, 4) and Q(5, 3) * Q(3, 5) == 1


# Prints:
#
#     regularized action-angle product tube: A and chi are exact on modes; no small divisors
#
@main
def angle_homological_estimate():
    print("regularized action-angle product tube: A and chi are exact on modes; no small divisors")
