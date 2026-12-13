"""r2 G2 S6c: the constants of S4a over the family in (E, L). Exact checks on the algebra of the reduction.

What this program checks, in exact rationals (K = 4 so sqrt(K) = 2, rho = 3/2, sample p0):
  * the scaled form of the level set of L: with h' = Y' x V' and s = q x u,
        L = s + (rho/p0) h'   and   ell := h' + (p0/rho) s = (p0/rho) L,
    and on the level set L = (rho sqrt(K)/p0) e3 we get h' = sqrt(K) e3 - (p0/rho) s. The set is
    analytic in p0 through p0 = 0 (no 1/p0 left);
  * rotation about e3 commutes with s, h', ell (cross products are equivariant);
  * on the level set, h' x s = sqrt(K) e3 x s exactly, so the holomorphic slice w_2 = 0, w_1 > 0 for
    w = h' x s is the slice s_1 = 0, s_2 < 0. The slice map pi(xi) = R(xi) xi is invariant under the
    rotation (checked for a rotation with cos = 3/5, sin = 4/5);
  * the clock constant C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H) is, in scaled variables, an analytic
    function of p0 through 0: the numerator identity
        rho^2 (K - |h'|^2) - p0^2 = 2 rho p0 sqrt(K) s_3 - p0^2 (|s|^2 + 1)
    holds on the level set, so C = sqrt(K) s_3/|h'| - p0 (|s|^2+1)/(2 rho |h'|);
  * exponent bookkeeping: the field splits as omega d/dlambda + p^3 X_1 (weights 3, 6, 7 -> 3),
    the E-derivative of the twist, the scaled twist, the loss of the zoom chart, the dimension count.

What it does not check, named by sorry: the induction theorem and its data (D1 to D4), the Cauchy
estimates, the identity theorem on a strip of complex rotation angles, the domain K. No outside source.
"""

from fractions import Fraction as Rat
from math import isqrt

from chemlean import *


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scale(c, a):
    return tuple(c * x for x in a)


def rot(c, sn, v):
    """Rotation about e3 with cos = c, sin = sn."""
    return (c * v[0] - sn * v[1], sn * v[0] + c * v[1], v[2])


RHO = Rat(3, 2)
K = Rat(4)
SK = Rat(2)  # sqrt(K)
E3 = (Rat(0), Rat(0), Rat(1))

Q = (Rat(1, 2), Rat(0), Rat(1))
U = (Rat(5), Rat(-3), Rat(2))  # s = q x u = (3, 4, -3/2), |s_perp| = 5
S = cross(Q, U)
P0S = (Rat(1, 3), Rat(1, 5), Rat(1, 11))


def hprime_on_level_set(p0, s):
    return add(scale(SK, E3), scale(-p0 / RHO, s))


@theorem
def the_slice_data_have_the_expected_values():
    """The sample inner angular momentum is (3, 4, -3/2) with horizontal length 5."""
    return S == (Rat(3), Rat(4), Rat(-3, 2))


@theorem
def the_level_set_of_L_is_analytic_through_p0_equal_zero():
    """With h' = sqrt(K) e3 - (p0/rho) s one gets L = s + (rho/p0) h' = (rho sqrt(K)/p0) e3, and ell = (p0/rho) L."""
    for p0 in P0S:
        h = hprime_on_level_set(p0, S)
        L = add(S, scale(RHO / p0, h))
        if L != scale(RHO * SK / p0, E3):
            return False
        ell = add(h, scale(p0 / RHO, S))
        if ell != scale(SK, E3):
            return False
        if ell != scale(p0 / RHO, L):
            return False
    return True


@theorem
def rotation_about_e3_commutes_with_the_cross_products():
    """R(a x b) = Ra x Rb for the rotation with cos = 3/5, sin = 4/5: s, h', ell are equivariant."""
    c, sn = Rat(3, 5), Rat(4, 5)
    a, b = (Rat(1), Rat(-2), Rat(3)), (Rat(2), Rat(5), Rat(-1, 2))
    return rot(c, sn, cross(a, b)) == cross(rot(c, sn, a), rot(c, sn, b))


@theorem
def on_the_level_set_the_horizontal_vector_w_is_sqrtK_e3_cross_s():
    """w = h' x s = sqrt(K) e3 x s because s x s = 0; so w_2 = sqrt(K) s_1 and w_1 = -sqrt(K) s_2."""
    for p0 in P0S:
        h = hprime_on_level_set(p0, S)
        w = cross(h, S)
        if w != scale(SK, cross(E3, S)):
            return False
        if w[1] != SK * S[0] or w[0] != -SK * S[1] or w[2] != 0:
            return False
        if dot(w, E3) != 0:
            return False
    return True


def slice_rotation(s):
    """R(xi): the rotation about e3 sending (s1, s2) to (0, -|s_perp|). Here |s_perp| is rational."""
    n2 = s[0] * s[0] + s[1] * s[1]
    num, den = n2.numerator, n2.denominator
    r1, r2 = isqrt(num), isqrt(den)
    assert r1 * r1 == num and r2 * r2 == den
    n = Rat(r1, r2)
    return (-s[1] / n, -s[0] / n)  # (cos, sin)


@theorem
def the_slice_map_is_invariant_under_rotation_and_lands_on_s1_zero_s2_negative():
    """pi(s) = R(s) s has first entry 0 and second entry -|s_perp|; the same value after a rotation of s."""
    c0, s0 = slice_rotation(S)
    a = rot(c0, s0, S)
    if a[0] != 0 or a[1] != -5 or a[2] != S[2]:
        return False
    cr, sr = Rat(3, 5), Rat(4, 5)
    S2 = rot(cr, sr, S)
    c1, s1 = slice_rotation(S2)
    b = rot(c1, s1, S2)
    return b == a


@theorem
def the_clock_constant_C_is_analytic_in_p0_through_zero():
    """rho^2 (K - |h'|^2) - p0^2 = 2 rho p0 sqrt(K) s_3 - p0^2 (|s|^2 + 1) on the level set (exact)."""
    for p0 in P0S:
        h = hprime_on_level_set(p0, S)
        lhs = RHO * RHO * (K - dot(h, h)) - p0 * p0
        rhs = 2 * RHO * p0 * SK * S[2] - p0 * p0 * (dot(S, S) + 1)
        if lhs != rhs:
            return False
        # and C |_(p0 = 0): sqrt(K) s_3 / sqrt(K) = s_3, the inner z angular momentum
    return True


@theorem
def the_same_identity_gives_the_limit_C_equals_s3():
    """Dividing the numerator by 2 rho p0 and letting p0 -> 0 leaves sqrt(K) s_3: the coefficient of p0 is exact."""
    for p0 in P0S:
        h = hprime_on_level_set(p0, S)
        num = RHO * RHO * (K - dot(h, h)) - p0 * p0
        coeff = num / (2 * RHO * p0)  # = sqrt(K) s3 - p0 (|s|^2+1)/(2 rho)
        if coeff != SK * S[2] - p0 * (dot(S, S) + 1) / (2 * RHO):
            return False
    return True


def exponents():
    """Weights of the pieces of the field of E_{p0} in the tau clock (power of p)."""
    return {"H0": 0, "rhoB_outer": 3, "Psi_inner": 6, "Psi_outer": 7}


@theorem
def the_field_is_omega_d_lambda_plus_p_cubed_times_an_analytic_field():
    """Minimum weight of everything but H0 is 3 (outer Kepler flow). After division by p^3 only H0 carries p^-3."""
    w = exponents()
    rest = [v for k, v in w.items() if k != "H0"]
    return min(rest) == 3 and w["H0"] == 0


@theorem
def exponents_of_the_E_direction_and_of_the_zoom_chart():
    """d(pE) = p^2 I^3 d... : d/d(pE) carries p^2 per derivative. Twist ~ p^-3, so d/d(pE) of the twist ~ p^-1.
    Scaled by mu = p^3 d^2 it is p^2 d^2. A complex E-disc of radius r keeps Im(lambda) drift ~ r p^-1 <= sigma,
    so r ~ sigma p. The zoom (kappa, eta, c - sigma p) = p^2 (u1, u2, v) divides the remainder by p^2: n -> n - 2."""
    twist = -3
    per_pE = 2
    scaled = 3 + per_pE + twist  # mu has weight 3, so the scaled twist derivative has weight 3 - 3 + 2 = 2
    drift_weight = per_pE + twist  # Im lambda drift per unit complex pE: weight -1
    radius_weight = -drift_weight  # r ~ sigma p^(+1)
    zoom_loss = 2
    return per_pE + twist == -1 and scaled == 2 and radius_weight == 1 and zoom_loss == 2


@theorem
def the_dimension_count_of_the_reduced_section():
    """12 - 3 (L) - 1 (rotation) = 8; the section theta = 0 gives 7; fixing E gives 6; I is the 7th coordinate."""
    return 12 - 3 - 1 == 8 and 8 - 1 == 7 and 7 - 1 == 6


@theorem
def s6c_constants_do_not_depend_on_E_or_the_direction_of_L():
    """Reduction of S6c to the induction theorem; the induction theorem and the analysis are named sorries."""
    return (
        the_slice_data_have_the_expected_values()
        and the_level_set_of_L_is_analytic_through_p0_equal_zero()
        and rotation_about_e3_commutes_with_the_cross_products()
        and on_the_level_set_the_horizontal_vector_w_is_sqrtK_e3_cross_s()
        and the_slice_map_is_invariant_under_rotation_and_lands_on_s1_zero_s2_negative()
        and the_clock_constant_C_is_analytic_in_p0_through_zero()
        and the_same_identity_gives_the_limit_C_equals_s3()
        and the_field_is_omega_d_lambda_plus_p_cubed_times_an_analytic_field()
        and exponents_of_the_E_direction_and_of_the_zoom_chart()
        and the_dimension_count_of_the_reduced_section()
        and sorry(
            "INDUCTION: the data D1 to D4 of r2-g1-h21-induction-and-p-analyticity (Psi = p^6 psi holomorphic on "
            "T_sigma x P0, rho B = p^2 rho J', bracket inner + (p/rho) outer, p-free circle action) hold on a "
            "tube around the real set K of r2-g2-normal-form-domain-contains-arc with sigma >= sigma0 d^s, and the "
            "n-step theorem then gives Phi_n holomorphic in (xi, p) on T x P_n(d), equal to the identity up to "
            "O(p^6), commuting with rotation, keeping L"
        )
        and sorry(
            "COMPLEX ROTATION: equivariance Phi(R xi) = R Phi(xi) for real rotations extends to the complex angles "
            "|Im theta| <= c sigma by the identity theorem, losing a fixed factor in the tube width; |s_perp| >= c0 on K"
        )
        and sorry(
            "CAUCHY: sup bounds on the tube give C^9 bounds in the trivialising coordinates of Sigma_p on a "
            "smaller tube, constants depending on the width only (textbook, T1)"
        )
    )
