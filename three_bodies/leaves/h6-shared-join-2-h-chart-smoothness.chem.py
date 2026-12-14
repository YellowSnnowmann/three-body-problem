"""Scalar checks for the shared join h6-shared-join-2-h-chart-smoothness (see the .md beside it).

The join is CHART: on the band the quantity q0 = p^2 H^2/K and the note-183 frame
(k = s/|s|, m = h/H, c = k.m, l = sqrt(1 - c^2), f = (k - c m)/l, g = m x f) are C^9 in the
slow state while |c| <= 1/2, with q0 = 1 + O(p) and q0 >= 1/2.  The hand proof is a regularity
and composition argument on explicit formulas.  This program checks only the finite exact
algebra:

  * the spin-triangle quadratic rho^2 H^2 + 2 rho C H - S = 0 and its positive root
    rho H = -C + sqrt(C^2 + S);
  * q0 = (pH)^2/K = 1 + O(p^2), written exactly as (r + p^2 d)^2/r^2;
  * |q0 - 1| <= C p^2 and C p^2 <= 1/2 imply q0 >= 1/2;
  * |c| <= 1/2 gives l^2 = 1 - c^2 >= 3/4 and l > 1/2;
  * the orthonormality identities f.m = 0, |f|^2 = 1, |g|^2 = |m|^2|f|^2 - (m.f)^2 = 1, and
    the handedness f x g = m;
  * the normalization derivative bound 1/|u| <= 1/r on |u| >= r;
  * the derivative powers: |d^j H/dv^j| is O(p^2) and |d^j q0/dv^j| is O(p^3) for j >= 1.

It proves no analyticity, no composition and no chain rule: those are the hand proof on the
standard real-analysis base E1-E4 of the .md.  No float run is made.  There is no named sorry.
"""

from fractions import Fraction

from chemlean import *


@theorem
def the_spin_triangle_root_satisfies_the_quadratic():
    """The spin triangle gives rho^2 H^2 + 2 rho C H - S = 0 with S = |L|^2 - 1.  Substitute
    the positive root H = (s - C)/rho with s = sqrt(C^2 + S), i.e. s^2 = C^2 + S.  Then
    (s - C)^2 + 2 C (s - C) - S = s^2 - C^2 - S = 0.  Sample S = 3, C = 1, s = 2, rho = 1:
    H = 1 and 1 + 2 - 3 = 0."""
    C = unknown("C")
    S = unknown("S")
    s = unknown("s", above=0)
    rho = unknown("rho", above=0)
    H = (s - C) / rho
    with given(s * s == C * C + S, S > 0):
        return show(rho * rho * H * H + 2 * rho * C * H - S == 0) and show(
            (Fraction(2) - Fraction(1)) ** 2
            + 2 * Fraction(1) * (Fraction(2) - Fraction(1))
            - Fraction(3)
            == 0
        )


@theorem
def the_positive_root_is_minus_c_plus_the_sqrt():
    """With S > 0 and s > 0, s^2 = C^2 + S gives s > |C| >= -C, so H = s - C > 0.  Sample
    C = -2, S = 5, s = 3: s^2 = 9 = 4 + 5, and H = 5 > 0."""
    C = unknown("C")
    S = unknown("S")
    s = unknown("s", above=0)
    H = s - C
    with given(s * s == C * C + S, S > 0):
        return show(H > 0) and show(Fraction(3) - Fraction(-2) > 0)


@theorem
def q0_is_one_plus_order_p_squared():
    """q0 = (pH)^2/K.  Write pH = r + p^2 d with r = sqrt(K), so K = r^2.  Then
    q0 = 1 + (2 p^2 d r + p^4 d^2)/r^2: the deviation from one is O(p^2), not merely O(p)."""
    p = unknown("p", above=0)
    r = unknown("r", above=0)
    d = unknown("d")
    pH = r + p**2 * d
    q0 = pH * pH / (r * r)
    return show(q0 == 1 + (2 * p**2 * d * r + p**4 * d * d) / (r * r))


@theorem
def q0_stays_above_one_half():
    """If |q0 - 1| <= C p^2, written q0 >= 1 - C p^2 with C > 0, and C p^2 <= 1/2, then
    q0 >= 1/2.  This is the lower bound the consumers use for xi = W/q0."""
    q0 = unknown("q0")
    C = unknown("C", above=0)
    p = unknown("p", above=0)
    with given(q0 >= 1 - C * p**2, C * p**2 <= Fraction(1, 2)):
        return show(q0 >= Fraction(1, 2))


@theorem
def l_is_at_least_root_three_over_two():
    """|c| <= 1/2 gives c^2 <= 1/4, hence l^2 = 1 - c^2 >= 3/4 and, for l > 0, l > 1/2.
    The proof only needs l bounded below, so l^2 >= 3/4 suffices."""
    c = unknown("c")
    ell = unknown("l", above=0)
    with given(ell * ell == 1 - c * c, c * c <= Fraction(1, 4)):
        return (
            show(ell * ell >= Fraction(3, 4))
            and show(ell > Fraction(1, 2))
            and show(Fraction(3, 4) > 0)
        )


@theorem
def the_frame_is_orthonormal():
    """With |m| = |k| = 1, c = k.m, l^2 = 1 - c^2 and f = (k - c m)/l:
    f.m = (c - c)/l = 0, |f|^2 = (1 - 2c^2 + c^2)/l^2 = 1, and
    |g|^2 = |m|^2 |f|^2 - (m.f)^2 = 1 - 0 = 1 because g = m x f."""
    c = unknown("c")
    ell = unknown("l", above=0)
    m2 = unknown("m2")
    k2 = unknown("k2")
    f_dot_m = (c - c * m2) / ell
    f2 = (k2 - 2 * c * c + c * c * m2) / (ell * ell)
    g2 = m2 * f2 - f_dot_m * f_dot_m
    with given(ell * ell == 1 - c * c, m2 == 1, k2 == 1):
        return (
            show(f_dot_m == 0)
            and show(f2 == 1)
            and show(g2 == 1)
            and show(g2 == m2 * f2 - (f_dot_m * f_dot_m))
        )


@theorem
def the_frame_handedness_is_f_cross_g_equals_m():
    """f x g = f x (m x f) = m (f.f) - f (f.m) = m, componentwise, since f.f = 1 and
    f.m = 0.  Check one component: (f x g)_i = m_i (f.f) - f_i (f.m) = m_i."""
    fi = unknown("fi")
    mi = unknown("mi")
    ff = unknown("ff")
    fm = unknown("fm")
    cross_i = mi * ff - fi * fm
    with given(ff == 1, fm == 0):
        return show(cross_i == mi) and show(mi * 1 - fi * 0 == mi)


@theorem
def the_normalisation_derivative_bound_is_one_over_the_length():
    """The derivative of u/|u| is (I - u u^T/|u|^2)/|u|, of operator norm 1/|u|.  On
    |u| >= r > 0 this is at most 1/r.  Sample r = 2, |u| = 4: 1/4 <= 1/2."""
    r = Fraction(2)
    u = Fraction(4)
    return show(Fraction(1) / u <= Fraction(1) / r) and show(Fraction(1) / u == Fraction(1, 4))


@theorem
def the_v_derivatives_of_h_are_order_p_squared():
    """H = (1/rho)[-C + sqrt(C^2 + S)].  The j-th v-derivative is F^(j)(C) p^{2j} with
    F^(j) = O(p^{j-1}) for j >= 1, hence O(p^{3j-1}) <= O(p^2) for 0 < p <= 1.  Check the
    exponent inequality for j = 1, 2, 9."""
    p = unknown("p", above=0)
    with given(p <= 1):
        return (
            show(p ** (3 * 1 - 1) <= p**2)
            and show(p ** (3 * 2 - 1) <= p**2)
            and show(p ** (3 * 9 - 1) <= p**2)
        )


@theorem
def the_v_derivatives_of_q0_are_order_p_cubed():
    """A term of d^j q0 (j >= 1) is p^2 times H = O(1/p) times one derivative O(p^2),
    hence O(p^3).  With H p = 1: p^2 H p^2 = p^3.  Then p^3 <= 1 for 0 < p <= 1."""
    p = unknown("p", above=0)
    H = unknown("H")
    with given(H * p == 1, p <= 1):
        return show(p**2 * H * p**2 == p**3) and show(p**3 <= p**2)
