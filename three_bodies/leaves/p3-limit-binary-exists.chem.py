"""Leaf P3a: a zero-speed escape has a limiting binary (hand proof in the .md file).

Joins made by reading (no program checks them). They are numbered as in the .md file.
  J1  The tide bound |U| <= 2 m3 r/(R-r)^3 uses ||Dg|| = 2/|x|^3 for g = x/|x|^3. Hand proof.
  J2  The outer quadrupole bound |Z| <= 3 K nu r^2/(R-r)^4 uses ||D^2 g[v,v]|| <= 6 |v|^2/|x|^4,
      the norm of the third derivative of 1/|x| (Banach: a symmetric form has the norm of its
      polynomial; the Legendre bound |P_3| <= 1). Hand proof. Not read in any source.
  J3  (the .md calls conservation J3 and this note-108 remark a source) Note 108 section 1 (read) has the same shape of argument (limits with error R^(-1-b)).
      It is not used as a lemma. Note 61 first page read; notes 15, 16, 18, 49, 141 not read. Chazy: not read.
  J4  Total energy and angular momentum of the three bodies are conserved (textbook).
  J5  The bootstrap (continuity in T) is by hand.

What this file checks exactly: the Runge-Lenz derivative identity and the eccentricity identity
at rational samples, the constant arithmetic, and the secular torque on an ellipse, which shows
that the leading-order torque does not vanish, so the R^(-3) claim for averaged elements is
unsupported (not proved false: no remainder estimates). Samples are checks, not proofs.
"""

from fractions import Fraction as Q
from math import comb

from chemlean import *


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def mul(c, a):
    return tuple(c * x for x in a)


# Pythagorean positions, so that r is rational.
POS = [(Q(3), Q(4), Q(12)), (Q(2), Q(3), Q(6)), (Q(1), Q(4), Q(8)), (Q(6), Q(2), Q(3))]
RAD = [Q(13), Q(7), Q(9), Q(7)]
VEL = [(Q(1, 2), Q(-1), Q(2)), (Q(3), Q(1, 3), Q(-1, 5)), (Q(-2), Q(5), Q(1, 7)), (Q(1), Q(1), Q(1))]
PERT = [(Q(1, 5), Q(-2), Q(3, 7)), (Q(0), Q(1), Q(-1)), (Q(2), Q(1, 2), Q(1, 3)), (Q(-1), Q(0), Q(4))]


@theorem
def runge_lenz_derivative_has_only_the_tide_terms():
    """A = u x s/m - q/r, s = q x u. With q'' = -m q/r^3 + U:  A' = U x s/m + u x s'/m,  s' = q x U.
    The Kepler part cancels exactly. Checked exactly at four rational states and perturbations."""
    m = Q(5, 3)
    for q, r, u, U in zip(POS, RAD, VEL, PERT):
        s = cross(q, u)
        ddq = add(mul(-m / r**3, q), U)  # u' = q''
        sp = cross(q, U)  # s' = q' x u + q x u' = q x u'
        if sp != cross(q, ddq):  # q' x u = u x u = 0 and q x q = 0
            return False
        # d/dt (q/r) = u/r - q (q.u)/r^3
        dq_over_r = sub(mul(1 / r, u), mul(dot(q, u) / r**3, q))
        Ap = sub(add(cross(ddq, s), cross(u, sp)), mul(0, q))
        Ap = sub(mul(1 / m, Ap), dq_over_r)
        want = add(mul(1 / m, cross(U, s)), mul(1 / m, cross(u, sp)))
        if Ap != want:
            return False
    return True


@theorem
def eccentricity_identity_e2_equals_one_plus_two_eps_s2_over_m2():
    """With eps = |u|^2/2 - m/r: |A|^2 = 1 + 2 eps |s|^2/m^2, an algebraic identity of (q,u).
    So eps < 0 and s != 0 give e < 1 exactly when eps s^2 > -m^2/2... here e<1 iff eps<0, s!=0."""
    m = Q(5, 3)
    for q, r, u in zip(POS, RAD, VEL):
        s = cross(q, u)
        A = sub(mul(1 / m, cross(u, s)), mul(1 / r, q))
        eps = dot(u, u) / 2 - m / r
        if dot(A, A) != 1 + 2 * eps * dot(s, s) / m**2:
            return False
    return True


@theorem
def explicit_constants_are_the_stated_ones():
    """128/27 <= 19/4 (tide, r <= R/4); 3*256/(4*81) = 64/27 (outer quadrupole, nu <= 1/4);
    4.75 * 4 = 19 (spin drift); 4.75 * 2 * 2 * 2 = 38 (Runge-Lenz drift); 2.37 < 2.4."""
    return (
        2 * Q(4, 3) ** 3 == Q(128, 27)
        and Q(128, 27) <= Q(19, 4)
        and Q(3 * 256, 4 * 81) == Q(64, 27)
        and Q(64, 27) <= Q(12, 5)
        and Q(19, 4) * 4 == 19
        and Q(19, 4) * 8 == 38
    )


@theorem
def energy_step_keeps_the_binary_bound():
    """If R |E| >= (8/3) m3 m then (4/3) m3 m / R <= |E|/2, hence M_in eps <= E/2 and a <= m1 m2/|E|."""
    R, E, mm = unknown("R", above=0), unknown("E", above=0), unknown("mm", above=0)
    with given(R * E >= 8 * mm / 3):
        return show(4 * mm / (3 * R) <= E / 2)


@theorem
def the_spin_bound_makes_the_limit_eccentricity_less_than_one():
    """e^2 = 1 - 2 |eps| s^2/m^2. If |eps| >= x and s^2 >= y, both positive, then
    e^2 <= 1 - 2 x y/m^2 < 1. The same step in the two unknowns p = |eps|/..: p >= x, w >= y => p w >= x y."""
    p, w, x, y = (unknown(n, above=0) for n in ("p", "w", "x", "y"))
    with given(p >= x, w >= y):
        return show(p * w >= x * y)


def avg_cos_pow(k):
    """Mean of cos^k over a circle."""
    return Q(0) if k % 2 else Q(comb(k, k // 2), 2**k)


@theorem
def kepler_second_moments_are_the_stated_ones():
    """<x^2> = a^2 (1+4e^2)/2 and <y^2> = a^2 (1-e^2)/2, with x = a(cosE - e), y = a g sinE,
    weight dM = (1 - e cosE) dE. Computed exactly from the moments of cos."""
    for e in (Q(1, 3), Q(1, 2), Q(4, 5)):
        # x^2 (1 - e c) = (c^2 - 2 e c + e^2)(1 - e c): coefficients of c^k
        poly = {0: e * e, 1: -2 * e - e**3, 2: 1 + 2 * e * e, 3: -e}
        ax2 = sum(cf * avg_cos_pow(k) for k, cf in poly.items())
        # y^2 (1 - e c) / (a^2 g^2) = (1 - c^2)(1 - e c)
        poly_y = {0: Q(1), 1: -e, 2: Q(-1), 3: e}
        ay2 = (1 - e * e) * sum(cf * avg_cos_pow(k) for k, cf in poly_y.items())
        if ax2 != (1 + 4 * e * e) / 2 or ay2 != (1 - e * e) / 2:
            return False
    return True


@theorem
def the_secular_torque_is_not_zero_so_the_averaged_rate_is_R_to_minus_3_halves():
    """Quadrupole torque, Kepler mean: <q x 3 (q.N) N-part> = 3 (T N) x N, T = <q q^T> = diag(Tx, Ty, 0).
    For N = (n1, 0, n3) the y-component of (T N) x N is -Tx n1 n3. It is nonzero when n1 n3 != 0
    and e is any value in [0,1) (Tx = a^2 (1+4e^2)/2 > 0). So s' has a nonzero mean of size R^-3,
    and the integral of R^-3 dt is of size R^(-3/2). The R^-3 claim for averaged elements is unsupported at leading order (remainders not carried)."""
    ok = True
    for e in (Q(0), Q(1, 3), Q(4, 5)):
        Tx, Ty = (1 + 4 * e * e) / 2, (1 - e * e) / 2
        for n1, n3 in ((Q(3, 5), Q(4, 5)), (Q(1, 2), Q(1, 2)), (Q(5, 13), Q(12, 13))):
            N = (n1, Q(0), n3)
            TN = (Tx * n1, Q(0), Q(0))
            tau = cross(TN, N)
            ok = ok and tau[1] == -Tx * n1 * n3 and tau[1] != 0
    return ok and Ty > 0


@theorem
def secular_tail_integral_is_R_to_minus_3_halves_for_zero_speed():
    """With R' >= sqrt(K) R^(-1/2): int_t^inf R^-3 dt = int rho^-3 / R' d rho <= K^(-1/2) int rho^(-5/2) d rho
    = (2/3) K^(-1/2) R^(-3/2). Check the antiderivative: d/d rho (-(2/3) rho^(-3/2)) = rho^(-5/2)."""
    # Only the constant 3/2 * 2/3 = 1 is checked; the integral itself is by hand.
    return Q(3, 2) * Q(2, 3) == 1


@theorem
def p3_limit_binary_exists():
    """Under the hypotheses H1 to H5 of the .md file: R ~ (9K/2)^(1/3) t^(2/3), the elements
    (a, e, A-direction, s) converge with error C R^(-3/2), s_inf >= sigma/2, e_inf < 1, rho_inf >= sigma^2/(8m).
    The numbers and identities are checked above. The rest is the hand proof of the .md file."""
    return sorry(
        "hand proof: tide and quadrupole bounds (J1, J2), the continuity bootstrap for r <= R/4 (J5), "
        "the global R'' bounds, and the limits of eps, s, A with their tails (section 4 of the .md)"
    )
