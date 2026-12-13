"""Scalar checks for lemma r3-k3-twist-N185-4-all-orders (see r3-k3-twist-N185-4-all-orders.md).

Joins by reading or by hand, not checked here (each is a named sorry in the last theorem):
  U-A    U = p^6 xi^3 u, u analytic and bounded by a p-free constant on a fixed complex tube
         round the real domain, the tube containing a complex disc round xi = 0.  Read from
         note 52 sections 1, 3, 4 (read in this pass) and note 185 section 2 (read).
  CHART  q0 = p^2 H^2/K is an analytic function of the slow state with q0 = 1 + O(p), and the
         frame of note 183 is analytic in the slow state for |c| <= 1/2.  Read from note 185
         section 3 ("spin triangle") and h62 J3.  Not rederived.
  IFT    the qualitative C^k implicit function theorem (textbook).  The quantitative bound is
         the induction of md section 4, whose one step is checked below.
  FLOW   N185-3 (a): the slow state at fixed psi is C^8 in the entry data (j, z), free of p, d.
         Used only for the circuit form (md section 6), not for the pointwise form.
F is omitted, as the lemma states.  Floats are not used.  This file proves no dynamics.
"""

from chemlean import *


@theorem
def the_conic_identity_gives_the_scaled_outer_energy():
    """In the outer plane, with frame axes, A = (a1, a2), N = (n1, n2), |N| = 1, W = 1 + A.N,
    zeta = sqrt(K/q0) m x (A + N) (a quarter turn of A + N, so |zeta|^2 = (K/q0)|A + N|^2), xi = W/q0.
    Then |zeta|^2/2 - K xi = K (e^2 - 1)/(2 q0) with e^2 = |A|^2.  No division by W anywhere."""
    a1, a2, n1, n2, K, q0 = (unknown(v) for v in ("a1", "a2", "n1", "n2", "K", "q0"))
    with given(n1**2 + n2**2 == 1, q0 > 0, K > 0):
        z2 = (K / q0) * ((a1 + n1) ** 2 + (a2 + n2) ** 2)
        W = 1 + a1 * n1 + a2 * n2
        return show(z2 / 2 - K * W / q0 == K * (a1**2 + a2**2 - 1) / (2 * q0))


@theorem
def the_energy_identity_with_xi_cubed_extracted_is_the_reduced_equation():
    """Energy, F omitted: -p^2 D = rho p^2 Bh + U, Bh = K (e^2 - 1)/(2 q0), U = p^6 (W/q0)^3 u.
    With e0^2 = 1 - 2 q0 D/(rho K) and v = 2 u/(rho K q0^2) this is e^2 - e0^2 + p^4 W^3 v = 0, (R)."""
    rho, K, p, q0, e, e0, D, W, u, Bh = (unknown(n) for n in ("rho", "K", "p", "q0", "e", "e0", "D", "W", "u", "Bh"))
    with given(rho > 0, K > 0, p > 0, q0 > 0):
        with given(
            Bh == K * (e**2 - 1) / (2 * q0),
            -(p**2) * D == rho * p**2 * Bh + p**6 * (W / q0) ** 3 * u,
            e0**2 == 1 - 2 * q0 * D / (rho * K),
            example=[rho == 1, K == 1, p == 1, q0 == 1, e == 1, e0 == 1, D == 0, W == 0, u == 0, Bh == 0],
        ):
            return show(e**2 - e0**2 + p**4 * W**3 * (2 * u / (rho * K * q0**2)) == 0)


@theorem
def the_blown_up_variable_gives_w_equal_w0_times_s():
    """Put delta = p4 W0^3 d1 (d1 is the divided unknown), c = cos psi, S = 1 + p4 W0^2 c d1.
    Then W = W0 + delta c = W0 S, as an identity, with no division."""
    p4, W0, d1, c, S, W = (unknown(v) for v in ("p4", "W0", "d1", "c", "S", "W"))
    with given(
        S == 1 + p4 * W0**2 * c * d1,
        W == W0 + (p4 * W0**3 * d1) * c,
        example=[p4 == 0, W0 == 1, d1 == 0, c == 0, S == 1, W == 1],
    ):
        return show(W == W0 * S) and show(W**3 == W0**3 * S**3)


@theorem
def the_divided_equation_implies_the_original_even_at_w0_zero():
    """Original (R): e^2 - e0^2 + p4 W^3 v = 0 with e = e0 + delta.  Divided (D): d1 (2 e0 + delta) + S^3 v = 0.
    Multiplying (D) by p4 W0^3 gives (R), using delta = p4 W0^3 d1 and W^3 = W0^3 S^3.  No division by W0."""
    p4, W0, d1, e0, e, delta, S, W, v = (unknown(x) for x in ("p4", "W0", "d1", "e0", "e", "delta", "S", "W", "v"))
    with given(
        delta == p4 * W0**3 * d1,
        e == e0 + delta,
        W**3 == W0**3 * S**3,
        d1 * (2 * e0 + delta) + S**3 * v == 0,
        example=[p4 == 0, W0 == 0, d1 == 0, e0 == 1, e == 1, delta == 0, S == 1, W == 0, v == 0],
    ):
        return show(e * e - e0 * e0 + p4 * W**3 * v == 0)


@theorem
def the_divided_map_sends_its_ball_into_itself():
    """T = -S^3 v/(2 e0 + delta).  With 0 <= S <= 3/2, |v| <= V, 2 e0 + delta >= 3/2: |T| <= 9 V/4.
    Shown as T * den = -S^3 v with the bounds; the ball |d1| <= 9V/4 is mapped into itself."""
    T, S, v, V, den = (unknown(x) for x in ("T", "S", "v", "V", "den"))
    with given(S >= 0, S <= exact("3/2"), v <= V, v >= -V, den >= exact("3/2"), T * den == -(S**3) * v):
        return show((den * T) ** 2 <= (exact("27/8") * V) ** 2) and show(den**2 >= exact("9/4"))


@theorem
def the_slope_of_the_divided_equation_is_at_least_one():
    """dG/dd1 = 2 e0 + 2 delta + a + b with a = 3 S^2 p4 W0^2 c v and b = S^3 p4 W0^3 v_e.  On the ball each of
    delta, a, b is O(p4); for p small each is at most 1/16 in size.  With e0 >= 7/8 the slope is >= 1."""
    e0, dl, a, b = (unknown(x) for x in ("e0", "dl", "a", "b"))
    one16 = exact("1/16")
    with given(e0 >= exact("7/8"), dl <= one16, dl >= -one16, a <= one16, a >= -one16, b <= one16, b >= -one16):
        return show(2 * e0 + 2 * dl + a + b >= 1)


@theorem
def the_top_derivative_is_the_rest_over_the_slope():
    """One step of the induction of md section 4.  Differentiating G(d1(l), l) = 0 by a multi-index alpha gives
    Gx * y = R, y the alpha-derivative of d1 and R a fixed polynomial in lower derivatives of d1 and partials
    of G.  If Gx >= m > 0 and |R| <= B then |y| <= B/m.  Shown as (m y)^2 <= B^2."""
    Gx, m, y, R, B = (unknown(x) for x in ("Gx", "m", "y", "R", "B"))
    with given(m > 0, Gx >= m, Gx * y == R, R <= B, R >= -B):
        return show((m * y) ** 2 <= B**2)


@theorem
def the_root_in_a_small_ball_is_unique():
    """Two roots e1, e2 >= 1/2 of e^2 + p4 W^3 v = const, with |p4 (W1^3 v1 - W2^3 v2)| <= (1/2)|e1 - e2|.
    Then e1 = e2.  Squared form: s = e1 + e2 >= 1, a = (e1 - e2)^2, X2 = (e1^2 - e2^2)^2 = s^2 a, 4 X2 <= a."""
    s, a, X2 = (unknown(x) for x in ("s", "a", "X2"))
    with given(s >= 1, a >= 0, X2 == s**2 * a, 4 * X2 <= a, example=[s == 1, a == 0, X2 == 0]):
        return show(a == 0)


@theorem
def the_actual_energy_gap_is_small_so_the_actual_root_is_the_constructed_one():
    """From (R) alone: e^2 - e0^2 = -p4 W^3 v.  If e, e0 >= 1/2 then (e - e0)^2 <= (e^2 - e0^2)^2."""
    e, e0, X = (unknown(x) for x in ("e", "e0", "X"))
    with given(e >= exact("1/2"), e0 >= exact("1/2"), X == e * e - e0 * e0, example=[e == 1, e0 == 1, X == 0]):
        return show((e - e0) ** 2 <= X**2)


@theorem
def w_keeps_the_sign_of_w0():
    """W = W0 S with S >= 1/2: if W0 >= 0 then W >= 0.  So for t >= 0 (where W0 >= 0 for every psi) the
    construction never evaluates u at negative xi."""
    W0, S, W = unknown("W0"), unknown("S"), unknown("W")
    with given(W0 >= 0, S >= exact("1/2"), W == W0 * S):
        return show(W >= 0) and show(2 * W >= W0)


@theorem
def w_is_nonnegative_on_the_segment_between_two_physical_points():
    """W(e) = 1 + e c is linear in e.  If W(e1) >= 0 and W(e2) >= 0 it is >= 0 between.  So the Lipschitz bound of
    the uniqueness step needs u only where xi >= 0."""
    e1, e2, c, s = (unknown(x) for x in ("e1", "e2", "c", "s"))
    with given(1 + e1 * c >= 0, 1 + e2 * c >= 0, s >= 0, s <= 1):
        return show(1 + (s * e1 + (1 - s) * e2) * c >= 0)


@theorem
def s_is_between_one_half_and_three_halves_for_small_correction():
    """With y = p4 W0^2 c d1 and y^2 <= 1/4: 1/2 <= S = 1 + y <= 3/2."""
    y = unknown("y")
    with given(y**2 <= exact("1/4")):
        return show(1 + y >= exact("1/2")) and show(1 + y <= exact("3/2"))


@theorem
def for_small_negative_t_w0_is_at_least_x():
    """t < 0 small: x = q0 D/(rho K) in [-1/16, 0], e0^2 = 1 - 2x, e0 >= 1, |c| <= 1.  Then W0 = 1 + e0 c >= x.
    So xi = W/q0 stays within O(|t|) of the real set xi >= 0, inside the complex disc of U-A for d0 small."""
    x, e0, c = unknown("x"), unknown("e0"), unknown("c")
    with given(x >= -exact("1/16"), x <= 0, e0 >= 1, e0**2 == 1 - 2 * x, c >= -1, c <= 1):
        return show(1 + e0 * c >= x)


@theorem
def h_is_the_correction_over_p4_w0_squared_times_cos_and_the_converse_needs_cos():
    """W = W0 (1 + p4 W0^2 h) with h = c d1.  The converse, from h to e - e0 = delta, is delta c = p4 W0^3 h,
    so it says nothing about delta where c = 0."""
    p4, W0, d1, c, h, delta = (unknown(x) for x in ("p4", "W0", "d1", "c", "h", "delta"))
    with given(h == c * d1, delta == p4 * W0**3 * d1, example=[p4 == 0, W0 == 0, d1 == 0, c == 0, h == 0, delta == 0]):
        return show(delta * c == p4 * W0**3 * h)


@theorem
def the_band_derivative_in_j_is_d_times_the_t_derivative_and_costs_nothing():
    """t = j d, 0 < d <= d0 <= 1: d/dj = d d/dt, so the i-th j-derivative is d^i times the i-th t-derivative,
    and d^i <= 1.  Shown for i = 1, 2."""
    d, d0 = unknown("d"), unknown("d0")
    with given(d > 0, d0 >= d, d0 <= 1):
        return show(d <= 1) and show(d**2 <= 1)


@theorem
def joins_of_the_remaining_steps():
    """Steps not shown here, named so --sorries lists them."""
    return (
        sorry(
            "U-A: U = p^6 xi^3 u, u analytic with |u| <= C (C free of p, d) on a fixed complex tube round the "
            "real domain, containing a complex disc round xi = 0; read from note 52 s.1, s.3 (2)-(3), s.4 "
            "(t^3 extraction by the maximum principle) and note 185 s.2 (the modified first steps keep xi^3)"
        )
        and sorry(
            "CHART: q0 = p^2 H^2/K is analytic in the slow state with q0 = 1 + O(p), and the frame of note 183 "
            "is analytic in the slow state for |c| <= 1/2; read from note 185 s.3 (spin triangle), not rederived"
        )
        and sorry(
            "IFT: qualitative C^k implicit function theorem for a scalar equation with slope >= 1 (textbook); "
            "the p-free C^8 bound is the induction of md s.4, one step checked by "
            "the_top_derivative_is_the_rest_over_the_slope"
        )
        and sorry(
            "FLOW: N185-3 (a), the slow state at fixed psi is C^8 in the entry data (j, z) with bounds free of "
            "p and d; used only for the circuit form (md s.6), and N185-3 does not use the pointwise result of N185-4 (it takes only U-A and CHART from here)"
        )
    )
