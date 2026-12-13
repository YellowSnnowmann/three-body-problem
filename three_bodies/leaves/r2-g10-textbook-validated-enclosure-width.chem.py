"""Lemma r2-g10-textbook-validated-enclosure-width (round 2, second pass).

Status: the literal inequality is REFUTED; the corrected statement is reduced.

What this program shows (exact, no floats; `sqrt` and `exp` below are chemlean's numbers with
rigorous error bounds, compared only where the bounds settle the question):

  A. The counterexample (markdown section 2). f(x, y) = (sqrt(x^2 + y^2), 0), sup norm, L = sqrt 2,
     box [3/4, 5/4]^2 (delta = 1/2), one step h = T = 1/100, any order p >= 1, any interval
     enclosure J(X) of the Jacobian, any C <= 10, any rounding eps <= 1/10000. The mean value
     form gives width >= delta (1 + h c) with c = 10 / sqrt 34 > sqrt 2, and that is more than
     exp(L T)(delta + N eps + C h^p T).
       - `the_corner_slopes_beat_the_lipschitz_constant`: c = 10/sqrt(34) > sqrt(2).
       - `one_step_beats_the_claimed_bound`: the exact numbers, with exp and sqrt bounded.
       - `one_step_beats_the_claimed_bound_symbolically`: the same from c^2 = 50/17, s^2 = 2 and
         the textbook bound exp(x) <= 1 + x + x^2 on [0, 1] (J4), without evaluating exp.
       - `every_small_box_on_the_diagonal_fails_for_small_h`: for a box of any width 2d > 0 on the
         diagonal the same failure happens once h is small: the literal bound fails at every delta.
  B. The corrected theorem (markdown section 4), discrete core:
       - `guarded_gronwall_up_to_n`: w_k <= Q_k (w0 + k b) and Q_k <= E^N, for k <= N.
       - `the_invariant_keeps_the_box_in_the_guard`, `the_guard_gives_the_growth_factor`: the
         keeps at step k give w_k <= rho and so the step factor A + kap w_k <= E.
       - `rounding_alone_forces_n_eps`: n eps must tend to 0 (kept from pass 1).

Joins by reading, checked by no program here (the markdown lists all of them):
- J1. Mean value form width is sum_j mag(J_ij) w_j per row (interval arithmetic, section 1).
- J2. The closed form of the flow of f = (r, 0) and of its Taylor polynomial (section 2).
- J3. S0, S1 of pass 1 (Picard box, integral Taylor remainder), restated in section 3.
- J4. exp facts: 1 + x <= exp(x) <= 1 + x + x^2 for 0 <= x <= 1; exp(a)^N = exp(N a).
- J5. The Jacobian bound |D Phi_p(x)| <= exp(h L)(1 + D h^(p+1)) (section 3, S3).
- J6. Hypothesis H-ext on the interval extension (section 3), an assumption on the method.
- J7. That the real sequence meets the `each` of the induction at step k, given the keeps at
  step k (section 4). The two guard theorems check the arithmetic of this; the order of the
  argument (keeps at k, then S2' at k, then keeps at k+1) is by reading.
- No source was read. Lohner, Makino-Berz, Tucker, Neumaier are recalled from memory, not read.
- No float run is used. The numbers in part A are exact or carry rigorous bounds.
"""

from chemlean import *

# ---------------------------------------------------------------- A. the counterexample

h0 = 1 / 100
delta0 = 1 / 2
c_corner = 10 / sqrt(34)  # x/r at (5/4, 3/4) plus y/r at (3/4, 5/4): 5/sqrt34 + 5/sqrt34
L_sup = sqrt(2)  # the sup-norm Lipschitz constant of (r, 0) on the whole plane


@theorem
def the_corner_slopes_beat_the_lipschitz_constant():
    """mag(J_11) + mag(J_12) >= 1 + h (5/sqrt34 + 5/sqrt34), and 10/sqrt34 > sqrt2 = L."""
    return c_corner > L_sup


@theorem
def one_step_beats_the_claimed_bound():
    """delta (1 + h c) > exp(L h)(delta + eps + C h^2) for C = 10, eps = 1/10000 (worst case)."""
    lower = delta0 * (1 + h0 * c_corner)
    claimed = exp(L_sup * h0) * (delta0 + 1 / 10000 + 10 * h0**2)
    return lower > claimed


c, s, E, C, eps, t = [unknown(x) for x in ("c", "s", "E", "C", "eps", "t")]


@theorem
def the_corner_slope_is_above_171_hundredths():
    """c >= 0 and c^2 >= 50/17 (c = 10/sqrt34 has c^2 = 100/34) give c >= 171/100."""
    with given(c >= 0, c * c >= 50 / 17):
        return show(c >= 171 / 100)


@theorem
def root_two_is_below_283_two_hundredths():
    """s >= 0 and s^2 <= 2 give s <= 283/200 = 1.415."""
    with given(s >= 0, s * s <= 2):
        return show(s <= 283 / 200)


@theorem
def one_step_beats_the_claimed_bound_symbolically():
    """From c >= 1.71, 0 <= s <= 1.415 and E <= 1 + s h + 2 h^2 (J4, x = s h): the claim fails."""
    with given(
        c >= 171 / 100,
        s >= 0,
        s <= 283 / 200,
        E >= 0,
        E <= 1 + s * h0 + 2 * h0**2,
        C >= 0,
        C <= 10,
        eps >= 0,
        eps <= 1 / 10000,
        t >= 0,
        t <= C * h0**2,
    ):
        return show(delta0 * (1 + h0 * c) > E * (delta0 + eps + t))


d, g, h, dl = [unknown(x) for x in ("d", "g", "h", "dl")]


@theorem
def the_diagonal_box_has_slope_above_sqrt2():
    """Box [1-d, 1+d]^2, 0 < d < 1: c(d) = 2 (1+d)/sqrt(2 (1 + d^2)), and c(d)^2 > 2."""
    with given(d > 0, d < 1, c >= 0, c * c * (2 * (1 + d * d)) == 4 * (1 + d) ** 2, example=[d == 1 / 7, c == 8 / 5]):
        return show(c * c > 2)


@theorem
def every_small_box_on_the_diagonal_fails_for_small_h():
    """With c >= s + g, g > 0 and h small against g delta, delta (1 + h c) > E (delta + eps + C h^2)."""
    with given(
        s >= 0,
        s <= 3 / 2,
        g > 0,
        c >= s + g,
        dl > 0,
        h > 0,
        h <= 1 / 10,
        C >= 0,
        eps >= 0,
        eps <= h * h,
        t >= 0,
        t <= C * h * h,
        E >= 0,
        E <= 1 + s * h + 2 * h * h,
        h * (2 * dl + 2 * (1 + C)) < g * dl,
        example=[s == 1, g == 1, c == 2, dl == 1, h == 1 / 100, C == 0, eps == 0, t == 0, E == 1],
    ):
        return show(dl * (1 + h * c) > E * (dl + eps + t))


# ---------------------------------------------------------------- B. the corrected theorem

w, w0, b, A, kap, rho = [unknown(x) for x in ("w", "w0", "b", "A", "kap", "rho")]
Q, R, R1, QN, n, N, sl, G = [unknown(x) for x in ("Q", "R", "R1", "QN", "n", "N", "sl", "G")]


@theorem
def the_invariant_keeps_the_box_in_the_guard():
    """Keeps at step k (w_k <= Q_k (w0 + k b), Q_k <= QN, k <= N) give w_k <= rho."""
    with given(
        b >= 0,
        w0 >= 0,
        Q >= 0,
        n >= 0,
        N >= 0,
        n <= N,
        Q <= QN,
        w <= Q * (w0 + n * b),
        QN * (w0 + N * b) <= rho,
    ):
        return show(
            w <= rho,
            using=[Q * (w0 + n * b) <= Q * (w0 + N * b), Q * (w0 + N * b) <= QN * (w0 + N * b)],
        )


@theorem
def the_guard_gives_the_growth_factor():
    """w_k <= rho gives G_k = A + kap w_k <= E: the step factor of S2' is at most E."""
    with given(kap >= 0, w >= 0, w <= rho, E >= A + kap * rho):
        return show(A + kap * w <= E)


@theorem
def guarded_gronwall_up_to_n():
    """w' = G w + b - sl with 0 <= G <= E, 0 <= sl <= G w + b, for k < N: w_k <= Q_k (w0 + k b).

    Q_k = E^k, R_k = E^(N-k), Q_k R_k = QN = E^N, and Q_k <= QN. With the two theorems above,
    the keeps at step k give the `each` at step k (J7), so the guard is not assumed.
    """
    with given(b >= 0, w0 >= 0, rho >= 0, E >= 1, QN >= 1, N >= 0, QN * (w0 + N * b) <= rho):
        return repeats(
            [(w, G * w + b - sl), (Q, E * Q), (R, R1), (n, n + 1)],
            start=[(w, w0), (Q, 1), (R, QN), (n, 0)],
            keeps=[
                w >= 0,
                Q >= 1,
                R >= 1,
                Q * R == QN,
                n >= 0,
                n <= N,
                Q <= QN,
                w <= Q * (w0 + n * b),
            ],
            new=[sl, R1, G],
            each=[G >= 0, G <= E, sl >= 0, sl <= G * w + b, n + 1 <= N, R1 >= 1, E * R1 == R],
            example=[b == 0, w0 == 0, rho == 0, E == 1, QN == 1, N == 1]
            + [w == 0, Q == 1, R == 1, n == 0, sl == 0, R1 == 1, G == 1],
        )


e, wn = unknown("e"), unknown("wn")


@theorem
def rounding_alone_forces_n_eps():
    """If every step widens by at least e >= 0, then wn >= w0 + n e: n eps must tend to 0."""
    with given(e >= 0, w0 >= 0):
        return repeats(
            [(wn, wn + e + sl), (n, n + 1)],
            start=[(wn, w0), (n, 0)],
            keeps=[wn >= w0 + n * e],
            new=[sl],
            each=[sl >= 0],
        )


# ---------------------------------------------------------------- unshown steps


@theorem
def jacobian_of_the_taylor_map_is_near_the_flow():
    """S3 (J5): |D Phi_p(x)| <= exp(h L)(1 + D h^(p+1)), D = sup |D f^[p+1]|. Hand proof in md."""
    return sorry("jacobian_of_the_taylor_map_is_near_the_flow")


@theorem
def a_priori_enclosure_and_taylor_remainder():
    """S0 + S1 (J3): Picard box for h M <= r/2, and the remainder in h^(p+1) hull f^[p+1]. Textbook."""
    return sorry("a_priori_enclosure_and_taylor_remainder")


@theorem
def exp_facts():
    """J4: 1 + x <= exp(x) <= 1 + x + x^2 on [0, 1], and exp(a)^N = exp(N a). Textbook."""
    return sorry("exp_facts")
