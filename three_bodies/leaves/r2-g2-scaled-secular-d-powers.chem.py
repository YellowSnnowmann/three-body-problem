"""Scalar checks for lemma r2-g2-scaled-secular-d-powers (see r2-g2-scaled-secular-d-powers.md).

Joins by reading or by hand, not checked here:
  J1  The circle recursion of the md (section 2) is derived by hand from d/dtheta of sin W^(1-j);
      this file checks only its algebra.  J_1 = 2 pi/u is textbook (note 185 s4 gives a proof).
  J2  Note 183 section 3: the forms of F, G, O_0, the rate d log H/dtheta = 3 nu p^4 W x y/2, and
      d(X, Y1)/dtheta = nu p^4 (F, G) + O(p^5).  Read, not rederived.  The zero circle means of F, G
      were also checked by exact symbolic integration (sympy, not kept): evidence, not used as proof
      beyond J2.
  J3  The first-order variation formula and the integrations by parts of md section 4 (calculus by hand).
  J4  Note 185 sections 3 and 4 (read): see the named sorries N185-3, N185-4 below.
Named sorries (unshown, listed by --sorries): N185-3, N185-4, E3-opposition-section.
This file proves no dynamics.  Float runs in the md are evidence, not proof, and are not here.
"""

from chemlean import *


# ---------------------------------------------------------------- the band and the scaling (P3, P4)


@theorem
def the_band_in_s_keeps_e_squared_at_least_one_half():
    """1 - e^2 = 2 d s/(rho K), 1 <= s <= 6, 24 d <= rho K.  Then 1 - e^2 <= 12 d/(rho K) <= 1/2."""
    s, d, rK = (unknown(n) for n in ("s", "d", "rK"))
    with given(d > 0, rK > 0, s >= 1, s <= 6, 24 * d <= rK):
        u2 = 2 * d * s / rK
        return show(u2 <= exact("1/2")) and show(1 - u2 >= exact("1/2")) and show(u2 >= 2 * d / rK)


@theorem
def the_twist_in_s_does_not_depend_on_d():
    """Omega0 = K (rho/(2 d s))^(3/2) means Omega0^2 8 (d s)^3 = K^2 rho^3.
    Then Omega0^2 d^3 = K^2 rho^3/(8 s^3): d^(3/2) Omega0(d s) = phi(s), phi^2 = K^2 rho^3/(8 s^3)."""
    O, K, rho, s, d = (unknown(n) for n in ("O", "K", "rho", "s", "d"))
    with given(d > 0, s > 0, K > 0, rho > 0, O * O * 8 * (d * s) ** 3 == K * K * rho**3, example=[d == 1, s == 1, K == 1, rho == 2, O == 1]):
        return show(O * O * d**3 * 8 * s**3 == K * K * rho**3)


@theorem
def the_s_derivative_of_e_gains_a_factor_d_not_one_over_d():
    """e = (1 - x)^(1/2) with x = 2 d s/(rho K) linear in s, so d^k e/ds^k = (2d/(rho K))^k g^(k)(x).
    On the band 2 d/(rho K) <= 1/12, so the factor is at most 12^(-k): a power of d, not of 1/d."""
    d, rK = unknown("d"), unknown("rK")
    with given(d > 0, rK > 0, 24 * d <= rK):
        r = 2 * d / rK
        return show(r <= exact("1/12")) and show(r * r <= exact("1/144")) and show(r > 0)


@theorem
def a_negative_power_of_s_is_bounded_on_one_to_six():
    """On 1 <= s <= 6, h = s^(-4) (h s^4 = 1) gives 0 < h <= 1.  Its s-derivatives carry no d."""
    h, s = unknown("h"), unknown("s")
    with given(s >= 1, s <= 6, h > 0, h * s**4 == 1, example=[s == 1, h == 1]):
        return show(h <= 1) and show(h > 0)


# ---------------------------------------------------------------- the angular integrals (P2)


@theorem
def the_circle_recursion_for_negative_powers_of_w_is_linear_algebra():
    """W = 1 + e x, x^2 + y^2 = 1.  Then e x = W - 1, e^2 y^2 = e^2 - (W-1)^2, and the cleared integrand
    (W-1) W + n (e^2 - (W-1)^2) = n (e^2 - 1) + 2 n W + (1 - n) W^2 - W   (n = j - 1)."""
    e, x, y, W, n = (unknown(v) for v in ("e", "x", "y", "W", "n"))
    with given(W == 1 + e * x, x * x + y * y == 1, example=[e == 0, x == 1, y == 0, W == 1, n == 1]):
        return (
            show(e * x == W - 1)
            and show(e * e * y * y == e * e - (W - 1) ** 2)
            and show((W - 1) * W + n * (e * e - (W - 1) ** 2) == n * (e * e - 1) + 2 * n * W + (1 - n) * W * W - W)
        )


@theorem
def the_integrated_identity_gives_the_three_term_recursion():
    """a = J_(j-2), b = J_(j-1), c = J_j, n = j-1, u2 = 1 - e^2:  (a - b) + n (2 b - a - u2 c) = 0
    gives n u2 c = (2 n - 1) b - (n - 1) a."""
    a, b, c, n, u2 = (unknown(v) for v in ("a", "b", "c", "n", "u2"))
    with given((a - b) + n * (2 * b - a - u2 * c) == 0, example=[a == 1, b == 1, c == 1, n == 1, u2 == 1]):
        return show(n * u2 * c == (2 * n - 1) * b - (n - 1) * a)


@theorem
def the_recursion_gives_j_three():
    """Units of pi, w = 1/u: J_1 = 2 w, J_2 = 2 w^3, 2 u2 J_3 = 3 J_2 - J_1, so J_3 = w^5 (2 + e^2)."""
    w, u2, e = (unknown(v) for v in ("w", "u2", "e"))
    with given(u2 * w * w == 1, u2 == 1 - e * e, example=[u2 == 1, w == 1, e == 0]):
        return show((3 * w**3 - w) == w**3 * (3 - u2)) and show(3 - u2 == 2 + e * e)


@theorem
def the_leading_coefficient_never_vanishes():
    """c_1 = c_2 = 1, c_j = (2j-3) c_(j-1)/(j-1): 1, 1, 3/2, 5/2, 35/8, all positive."""
    c1, c2, c3, c4, c5 = (unknown(v) for v in ("c1", "c2", "c3", "c4", "c5"))
    with given(c1 == 1, c2 == c1, c3 * 2 == 3 * c2, c4 * 3 == 5 * c3, c5 * 4 == 7 * c4, example=[c1 == 1, c2 == 1, c3 == exact("3/2"), c4 == exact("5/2"), c5 == exact("35/8")]):
        return show(c3 == exact("3/2")) and show(c4 == exact("5/2")) and show(c5 == exact("35/8")) and show(c5 > 0)


# ---------------------------------------------------------------- E1 and E2: the drift of |A| is slaved to energy


@theorem
def the_eccentricity_rate_of_note_183_is_an_exact_derivative_plus_a_spin_term():
    """With note 183 section 3 (J2): W = 1 + X x + Y y, O_0 = -3 W x^2/4, T1 = (15x^2-9)x, T2 = (15x^2-3)y,
    F = (W^2 T2 + 6 W x y (X + x))/4 + O_0 Y,  G = (-W^2 T1 + 6 W x y (Y + y))/4 - O_0 X.
    d/dtheta acts by x' = -y, y' = x, so W' = -X y + Y x and
    d/dtheta [W^3 (3x^2 - 1)] = 3 W^2 W' (3x^2 - 1) - 6 W^3 x y.
    Claim, as a polynomial identity:
      X F + Y G + (1/4) d/dtheta[W^3 (3x^2-1)] + (3/2)(1 - X^2 - Y^2) W x y = -(3/2) Y x W^2 (x^2 + y^2 - 1).
    On the circle the right side is 0.  So (1/2) d(e^2)/dtheta = nu p^4 (X F + Y G) is the derivative of
    -(nu p^4/4) W^3 (3x^2-1) minus (3/2) nu p^4 (1-e^2) W x y: first-order energy conservation."""
    X, Y, x, y = (unknown(v) for v in ("X", "Y", "x", "y"))
    W = 1 + X * x + Y * y
    Wp = -X * y + Y * x
    O0 = exact("-3/4") * W * x**2
    T1 = (15 * x**2 - 9) * x
    T2 = (15 * x**2 - 3) * y
    F = (W**2 * T2 + 6 * W * x * y * (X + x)) / 4 + O0 * Y
    G = (-(W**2) * T1 + 6 * W * x * y * (Y + y)) / 4 - O0 * X
    dpot = 3 * W**2 * Wp * (3 * x**2 - 1) - 6 * W**3 * x * y
    lhs = X * F + Y * G + dpot / 4 + exact("3/2") * (1 - X * X - Y * Y) * W * x * y
    return show(lhs == exact("-3/2") * Y * x * W**2 * (x * x + y * y - 1))


@theorem
def the_frame_terms_drop_out_of_the_eccentricity_rate():
    """X (O_0 Y) + Y (-O_0 X) = 0: the moving-frame terms of F, G do not change |A|."""
    X, Y, O = (unknown(v) for v in ("X", "Y", "O"))
    return show(X * (O * Y) + Y * (-O * X) == 0)


@theorem
def the_pericentre_to_apocentre_jump_of_e_is_four_at_phi_zero():
    """At X = 1, Y = 0: W = 1 + x and F = W^2 y (15x^2 + 6x - 3)/4 (an identity).  With c = cos theta,
    int_0^pi F dtheta = int_(-1)^1 (1+c)^2 (15c^2 + 6c - 3)/4 dc, and the polynomial is
    15c^4/4 + 9c^3 + 6c^2 - 3/4.  Its integral over [-1, 1] keeps the even part:
    (15/4)(2/5) + 6 (2/3) - (3/4) 2 = 4."""
    x, y, c = (unknown(v) for v in ("x", "y", "c"))
    W = 1 + x
    F = (W**2 * (15 * x**2 - 3) * y + 6 * W * x * y * (1 + x)) / 4
    return (
        show(F == W**2 * y * (15 * x**2 + 6 * x - 3) / 4)
        and show((1 + c) ** 2 * (15 * c**2 + 6 * c - 3) / 4 == exact("15/4") * c**4 + 9 * c**3 + 6 * c**2 - exact("3/4"))
        and show(exact("15/4") * exact("2/5") + 6 * exact("2/3") - exact("3/4") * 2 == 4)
    )


@theorem
def the_jump_agrees_with_the_energy_identity():
    """From the identity: e de = (1/4)[W^3(3x^2-1)] at theta = 0 minus at theta, up to (1-e^2) terms.
    At phi = 0, e = 1: theta = 0 has W = 2, x = 1, so (1/4)(8)(2) = 4; theta = pi has W = 0.  Same 4."""
    W0, x0 = unknown("W0"), unknown("x0")
    with given(W0 == 2, x0 == 1):
        return show(W0**3 * (3 * x0 * x0 - 1) / 4 == 4)


@theorem
def the_osculating_chart_term_is_three_pi_w0_cubed():
    """Units of pi.  e de = W0^3/2 is the constant part of the first-order drift (W0 = 1 + e cos phi,
    x = 1 at theta = 0).  dJ_2/de = 6 e u^-5.  The product is 3 W0^3 u^-5: the leading term of I_1.
    At phi = 0, e -> 1: 3 * 8 = 24, i.e. 24 pi = 75.40, the float value of the first attempt."""
    e, de, W0 = (unknown(v) for v in ("e", "de", "W0"))
    with given(e > 0, 2 * e * de == W0**3, example=[e == 1, W0 == 2, de == 4]):
        return show(6 * e * de == 3 * W0**3)


@theorem
def the_energy_anchor_moves_e_by_the_same_amount():
    """Energy (note 185 (3), with U = gamma (3x^2-1)/(4 R^3), xi = W/q0, rho K = gamma/nu, q0 = 1):
    e_start^2 = e0^2 - (nu/2) p^4 W0^3 (3 - 1) at the section.  So (e0 - e_start)(e0 + e_start) = nu p^4 W0^3,
    which at first order (e0 + e_start = 2 e) is e (e0 - e_start) = nu p^4 W0^3/2: the same shift as above."""
    e0, es, k, W0 = (unknown(v) for v in ("e0", "es", "k", "W0"))
    with given(es * es == e0 * e0 - (k / 2) * W0**3 * 2, example=[e0 == 1, es == 0, k == 1, W0 == 1]):
        return show((e0 - es) * (e0 + es) == k * W0**3)


# ---------------------------------------------------------------- lemma R: relative perturbation in the s chart


@theorem
def the_denominator_is_at_least_half_of_one_minus_e_squared():
    """W_f = 1 + e c with -1 <= c <= 1, 0 <= e <= 1:  W_f >= 1 - e >= (1 - e^2)/2."""
    e, c = unknown("e"), unknown("c")
    with given(e >= 0, e <= 1, c >= -1, c <= 1):
        return show(1 + e * c >= 1 - e) and show(1 - e >= (1 - e * e) / 2)


@theorem
def a_numerator_of_order_d_over_w_is_bounded():
    """If |n| <= M d and W >= c0 d (c0 > 0), then c0 |n| <= M W.  Used for (e0 - e_f)/W_f with M = C p^4,
    and for W_f'/W_f with M = C_1 (each s-derivative of W_f is O(d))."""
    n, M, d, W, c0 = (unknown(v) for v in ("n", "M", "d", "W", "c0"))
    with given(d > 0, c0 > 0, M >= 0, n <= M * d, -n <= M * d, W >= c0 * d, example=[d == 1, c0 == 1, M == 1, n == 0, W == 1]):
        return show(c0 * n <= M * W) and show(-c0 * n <= M * W)


@theorem
def the_scale_one_minus_e_squared_is_order_d():
    """1 - e_f^2 = (2/(rho K)) q_f D = a d s kappa with 1 <= s <= 6, 1/2 <= kappa <= 2, a > 0.
    So a d/2 <= 1 - e_f^2 <= 12 a d.  The constant c0 of the previous theorem is a/4."""
    a, d, s, kap = (unknown(v) for v in ("a", "d", "s", "kap"))
    with given(a > 0, d > 0, s >= 1, s <= 6, kap >= exact("1/2"), kap <= 2):
        u2 = a * d * s * kap
        return show(u2 >= a * d / 2) and show(u2 <= 12 * a * d)


@theorem
def joins_of_the_remaining_steps():
    """The steps that are not shown here, named so --sorries lists them."""
    return (
        sorry(
            "N185-3: note 185 section 3, read not rederived: with F omitted, at fixed true anomaly psi the slow "
            "variables (q0, z) along a circuit are smooth in the section data (t, z) with bounded t-derivatives "
            "through t = 0; q0 - q_f = O(p^4), d psi/d chi = 1 + O(p^4), and the inner longitude rate in the "
            "spin frame is 1/(2 pi I^3) + O(p^6 xi^3), all with any fixed number of derivatives; t is constant"
        )
        and sorry(
            "N185-4: note 185 (3)-(4), read not rederived: e - e0 = p^4 W^3 g with g smooth and bounded with its "
            "derivatives, where e0 = sqrt(1 - 2 q0 D(t)/(rho K)); the first order of this is checked here"
        )
        and sorry(
            "E3-opposition-section: with the section theta = 0 used near phi = pi (h41 chart), the cut lies at "
            "apocentre; the net p^5 rotation of phi then adds W0^(-2) p^5 ~ p^5 d^(-2) to the twist and each "
            "phi-derivative costs d^(-1/2); hand estimate only.  Note 185's section theta = pi avoids it"
        )
    )
