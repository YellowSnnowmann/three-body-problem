"""Exact parts of lemma r2-g2-joint-regime-d-equals-p-to-s (see the .md beside it), second attempt.

What is checked here is algebra and exponent bookkeeping.  No dynamics is proved here, and no float run was used.

  * Exponent arithmetic of a bound C_N d^(-B_N) p^N with B_N = b0 + b1 N at d = p^s (sections 1, 2 of the .md).
  * The one-step ratio of the explicit averaging lemma in the chi clock: p^3 d^(-3), so b1 = 1, s_max = 1 (section 3).
  * The same lemma in the lambda clock: the ratio is 240 (m+1) n delta, linear in n, with no d (section 4).
    Constants are rechecked with pi at both ends of (3.1415, 3.1416).  Monotonicity in n delta is by hand.
  * The f-module identities: a Lie bracket and a Poisson bracket of two f-multiples is an f-multiple, and a
    shift by an f-multiple changes a function by an f-multiple (polynomial model).  (Section 5.)
  * The exponents of the comparison in the tau clock, and the ceiling s <= 6/5 when the module is not used (section 6).
  * H6 arithmetic (section 8): its smallest d is below every p^s, a (D') bound with b1 > 0 is huge there,
    a remainder exp(-c/sqrt(delta)) is too weak there, and a remainder exp(-c/p^3) is enough when a b < c.

Joins by reading or by hand, not checked here:
  J1  (D') and the bookkeeping n = N + 27, d^(-18) of h41-section-chart-uniform.md section 6 (read).
  J2  The explicit lemma of r2-g2-one-frequency-averaging-explicit.md, sections 1 to 5 (read in full),
      with its three sorries.  Section 4 of the .md reruns its proof with omega = 1 by hand.
  J3  Bounds (i), (ii), (iii) and the chart hypothesis CH of r2-g2-arc-field-bounds-chi-clock.md (read in full).
  J4  The integral of (d + y^2)^(-k) over a period is at most C_k d^(1/2 - k)  (calculus, by hand).
  J5  Note 185 sections 1 to 4 (read): the range exp(-a/p^3) <= d <= d0, formulas (1), (2), (6).
Named sorries (listed by --sorries): CH, AVG, MOD-est, CMP-k, CHART-centering, NF-ham.
"""

from fractions import Fraction as Rat

from chemlean import *

PI_UP = Rat(31416, 10000)
PI_LO = Rat(31415, 10000)


# ---------------------------------------------------------------------------------------------------------
# 1, 2.  Exponent arithmetic of (D').
# ---------------------------------------------------------------------------------------------------------


@theorem
def the_exponent_of_p_in_the_error_is_n_times_one_minus_s_b1_minus_s_b0():
    """B = b0 + b1 N and E = N - s B give E = N (1 - s b1) - s b0."""
    b0, b1, N, s, B, E = (unknown(v) for v in ("b0", "b1", "N", "s", "B", "E"))
    with given(B == b0 + b1 * N, E == N - s * B, example=[b0 == 1, b1 == 1, N == 1, s == 1, B == 2, E == -1]):
        return show(E == N * (1 - s * b1) - s * b0)


@theorem
def the_error_is_small_for_large_n_exactly_when_s_b1_is_below_one():
    """If s b1 < 1 and N (1 - s b1) > s b0 then E > 0."""
    b0, b1, N, s, E = (unknown(v) for v in ("b0", "b1", "N", "s", "E"))
    with given(
        b0 >= 0, b1 >= 0, s > 0, s * b1 < 1, E == N * (1 - s * b1) - s * b0, N * (1 - s * b1) > s * b0,
        example=[b0 == 1, b1 == 1, s == exact("1/2"), N == 4, E == exact("3/2")],
    ):
        return show(E > 0)


@theorem
def with_s_b1_at_least_one_more_steps_never_help():
    """If s b1 >= 1 then E does not grow with N and E <= -s b0 <= 0: the bound (D') is empty, not false."""
    b0, b1, N, N2, s, E, E2 = (unknown(v) for v in ("b0", "b1", "N", "N2", "s", "E", "E2"))
    with given(
        b0 >= 0, s > 0, s * b1 >= 1, N >= 0, N2 >= N,
        E == N * (1 - s * b1) - s * b0, E2 == N2 * (1 - s * b1) - s * b0,
        example=[b0 == 1, s == 2, b1 == 1, N == 1, N2 == 2, E == -3, E2 == -4],
    ):
        return show(E2 <= E) and show(E <= 0 - s * b0) and show(E <= 0)


@theorem
def with_slope_zero_every_power_regime_is_covered():
    """b1 = 0: E = N - s b0 > 0 as soon as N > s b0.  So every s > 0 is covered by one choice of N."""
    b0, N, s, E = (unknown(v) for v in ("b0", "N", "s", "E"))
    with given(b0 >= 0, s > 0, E == N - s * b0, N > s * b0, example=[b0 == 1, s == 5, N == 6, E == 1]):
        return show(E > 0)


@theorem
def a_larger_d_is_covered_when_d_equal_p_to_the_s_is_covered():
    """d^(-B) decreases in d.  Model B = 5: d >= P > 0 gives d^5 >= P^5."""
    d, P = unknown("d"), unknown("P")
    with given(P > 0, d >= P, example=[P == 1, d == 2]):
        return show(d**5 >= P**5)


@theorem
def the_27_and_18_of_the_bookkeeping_change_b0_and_not_the_slope():
    """B_n = beta0 + beta1 n, n = N + 27, a further d^(-18): B_N = (beta0 + 27 beta1 + 18) + beta1 N."""
    beta0, beta1, n, N, Bn, B = (unknown(v) for v in ("beta0", "beta1", "n", "N", "Bn", "B"))
    with given(
        Bn == beta0 + beta1 * n, n == N + 27, B == Bn + 18,
        example=[beta0 == 1, beta1 == 1, N == 1, n == 28, Bn == 29, B == 47],
    ):
        return show(B == (beta0 + 27 * beta1 + 18) + beta1 * N)


@theorem
def a_ratio_per_step_of_p_to_the_g_over_d_to_the_a_gives_slope_a_over_g():
    """k steps of ratio p^g d^(-a) give p^(g k) d^(-a k).  With N = g k the d-power is (a/g) N.  So b1 = a/g."""
    g, a, k, N, B = (unknown(v) for v in ("g", "a", "k", "N", "B"))
    with given(g > 0, N == g * k, B == a * k, example=[g == 3, a == 3, k == 2, N == 6, B == 6]):
        return show(B * g == a * N)


# ---------------------------------------------------------------------------------------------------------
# 3.  The explicit lemma in the chi clock.
# ---------------------------------------------------------------------------------------------------------


@theorem
def in_the_chi_clock_the_explicit_lemma_has_ratio_p_cubed_over_d_cubed():
    """Lemma data in the chi clock (arc-field (i), (iii); averaging J7): omega0 = c1/p^3, sup omega = C/(p^3 d^2),
    so L = sup/inf = cL/d^2; the drift theta' = 1 gives M = 1; the x-strip of omega has width sigma = s0 d.
    delta = M/(omega0 sigma) and Theta = k L delta (k = 9000 m^2 n^2/tau).  Then Theta d^3 = k cL p^3/(c1 s0):
    ratio p^3 d^(-3), (g, a) = (3, 3), b1 = 1, s_max = 1."""
    p, d, L, cL, om0, c1, sig, s0, dl, Th, k = (
        unknown(v) for v in ("p", "d", "L", "cL", "om0", "c1", "sig", "s0", "dl", "Th", "k")
    )
    with given(
        p > 0, d > 0, c1 > 0, s0 > 0,
        L * d**2 == cL, om0 * p**3 == c1, sig == s0 * d, dl * om0 * sig == 1, Th == k * L * dl,
        example=[p == 1, d == 1, c1 == 1, s0 == 1, cL == 1, L == 1, om0 == 1, sig == 1, dl == 1, k == 1, Th == 1],
    ):
        return show(Th * d**3 * c1 * s0 == k * cL * p**3)


@theorem
def a_slope_of_one_gives_s_max_one():
    """g = a = 3: b1 = a/g = 1, and s b1 < 1 iff s < 1."""
    s = unknown("s")
    with given(s > 0, s < 1, example=[s == exact("1/2")]):
        return show(s * 3 / 3 < 1)


# ---------------------------------------------------------------------------------------------------------
# 4.  The explicit lemma in the lambda clock: omega = 1, v = 0, ratio linear in n, no d.
# ---------------------------------------------------------------------------------------------------------


@theorem
def in_the_lambda_clock_the_one_step_ratio_is_240_m_plus_1_n_delta():
    """kappa <= 128 pi^2 x^2 + 16 pi (m+1) x with x = n delta (omega0 = 1, M/d = 4 x, q0 = 8 pi x).
    Under 240 (m+1) x <= 1/32 (that is (m+1) x <= 1/7680):  kappa <= 52 (m+1) x, so 4 kappa <= 240 (m+1) x;
    N q0 = (m+1) 8 pi x <= 1/2; q0 <= 1/2; 4.2 kappa <= 1.  Every term increases with x (positive coefficients),
    so checking at the largest x = 1/(7680 (m+1)) suffices.  Checked for 1 <= m <= 30 and both ends of pi."""
    for pi_ in (PI_LO, PI_UP):
        for m in range(1, 31):
            x = Rat(1, 7680 * (m + 1))
            if not 240 * (m + 1) * x <= Rat(1, 32):
                return False
            kappa = 128 * pi_**2 * x**2 + 16 * pi_ * (m + 1) * x
            if not kappa <= 52 * (m + 1) * x:
                return False
            if not 4 * 52 <= 240:
                return False
            q0 = 8 * pi_ * x
            if not ((m + 1) * q0 <= Rat(1, 2) and q0 <= Rat(1, 2)):
                return False
            if not Rat(42, 10) * kappa <= 1:
                return False
    return True


@theorem
def in_the_lambda_clock_the_lambda_row_stays_one():
    """omega = 1, g1 = 0: S = Omega_y u = 0, so v = K(0)/1 = 0; T^mu = 0; Q^mu = 0; D Phi = [[1, 0], [u_mu, 1 + u_y]];
    the lambda component of (D Phi)^(-1) Q is Q^mu = 0.  Checked for one slow variable."""
    umu, uy, Qmu, Qy, E0, E1 = (unknown(v) for v in ("umu", "uy", "Qmu", "Qy", "E0", "E1"))
    with given(
        Qmu == 0, E0 == Qmu, (1 + uy) * E1 + umu * E0 == Qy,
        example=[Qmu == 0, E0 == 0, uy == 0, umu == 1, E1 == 1, Qy == 1],
    ):
        return show(E0 == 0)


@theorem
def the_lambda_clock_data_give_a_ratio_free_of_d():
    """Lambda clock: G = f Ghat with |f| <= cf p^3, |Ghat| <= 2, all on a strip of width s0 (arc-field CH).
    M = 2 cf p^3, delta = M/s0, Theta = 240 (m+1) n delta = 480 (m+1) n cf p^3 / s0.  No d appears."""
    p, cf, s0, M, dl, Th, m, n = (unknown(v) for v in ("p", "cf", "s0", "M", "dl", "Th", "m", "n"))
    with given(
        s0 > 0, M == 2 * cf * p**3, dl * s0 == M, Th == 240 * (m + 1) * n * dl,
        example=[s0 == 1, cf == 1, p == 1, M == 2, dl == 2, m == 1, n == 1, Th == 960],
    ):
        return show(Th * s0 == 480 * (m + 1) * n * cf * p**3)


@theorem
def a_ratio_linear_in_n_gives_an_exponentially_small_remainder():
    """Take n with 7680 (m+1) n delta <= 1 < 7680 (m+1) (n+1) delta.  Then Theta <= 1/32 and R_n <= 2 M 32^(-n),
    with n > 1/(7680 (m+1) delta) - 1.  Here 1/delta = s0/(2 cf p^3): the remainder is exp(-c/p^3), c free of d."""
    n, m, dl, Th = (unknown(v) for v in ("n", "m", "dl", "Th"))
    with given(
        dl > 0, m >= 1, n >= 1, 7680 * (m + 1) * n * dl <= 1, Th == 240 * (m + 1) * n * dl,
        example=[dl == Rat(1, 30720), m == 1, n == 1, Th == Rat(1, 64)],
    ):
        return show(Th <= Rat(1, 32))


@theorem
def a_ratio_quadratic_in_n_is_too_weak_for_the_smallest_d_of_h6():
    """With Theta ~ n^2 delta the best remainder is exp(-c delta^(-1/2)) = exp(-c' q^(3/2)), q = 1/p.  Against
    d^(-b) = exp(a b q^3) it loses once q^(3/2) > c'/(a b): put r = q^(3/2), then c' r < a b r^2."""
    r, c, a, b = (unknown(v) for v in ("r", "c", "a", "b"))
    with given(a > 0, b > 0, c > 0, r > 0, r * a * b > c, example=[a == 1, b == 1, c == 1, r == 2]):
        return show(c * r < a * b * r * r)


# ---------------------------------------------------------------------------------------------------------
# 5.  The f-module.
# ---------------------------------------------------------------------------------------------------------


@theorem
def a_lie_bracket_of_two_f_multiples_is_an_f_multiple():
    """At a point in two variables: [X, Y]^i = X^j d_j Y^i - Y^j d_j X^i.  With X = f A, Y = f B,
    d_j (f A^i) = f_j A^i + f A^i_j.  Then [fA, fB] = f (f [A, B] + A(f) B - B(f) A)."""
    f, f1, f2 = unknown("f"), unknown("f1"), unknown("f2")
    a1, a2, b1, b2 = (unknown(v) for v in ("a1", "a2", "b1", "b2"))
    a11, a12, a21, a22 = (unknown(v) for v in ("a11", "a12", "a21", "a22"))  # a_ij = d_j A^i
    b11, b12, b21, b22 = (unknown(v) for v in ("b11", "b12", "b21", "b22"))
    fj = (f1, f2)
    A, B = (a1, a2), (b1, b2)
    dA = ((a11, a12), (a21, a22))
    dB = ((b11, b12), (b21, b22))
    ok = True
    for i in range(2):
        lhs = sum(f * A[j] * (fj[j] * B[i] + f * dB[i][j]) - f * B[j] * (fj[j] * A[i] + f * dA[i][j]) for j in range(2))
        br = sum(A[j] * dB[i][j] - B[j] * dA[i][j] for j in range(2))
        Af = sum(A[j] * fj[j] for j in range(2))
        Bf = sum(B[j] * fj[j] for j in range(2))
        ok = ok and show(lhs == f * (f * br + Af * B[i] - Bf * A[i]))
    return ok


@theorem
def a_poisson_bracket_of_two_f_multiples_is_an_f_multiple():
    """One degree of freedom: {g, h} = g_x h_y - g_y h_x.  {f A, f B} = f (f {A, B} + A {f, B} + B {A, f})."""
    f, fx, fy, A, Ax, Ay, B, Bx, By = (unknown(v) for v in ("f", "fx", "fy", "A", "Ax", "Ay", "B", "Bx", "By"))
    gx, gy = fx * A + f * Ax, fy * A + f * Ay
    hx, hy = fx * B + f * Bx, fy * B + f * By
    lhs = gx * hy - gy * hx
    rhs = f * (f * (Ax * By - Ay * Bx) + A * (fx * By - fy * Bx) + B * (Ax * fy - Ay * fx))
    return show(lhs == rhs)


@theorem
def a_shift_by_an_f_multiple_changes_a_function_by_an_f_multiple():
    """Model: g(y) = g0 + g1 y + g2 y^2, shift u = f w.  g(y + f w) - g(y) = f (g1 w + 2 g2 y w + g2 f w^2).
    And the second-order Taylor rest g(y+fw) - g(y) - g'(y) f w = f (g2 f w^2) is again an f-multiple."""
    g0, g1, g2, y, f, w = (unknown(v) for v in ("g0", "g1", "g2", "y", "f", "w"))

    def g(z):
        return g0 + g1 * z + g2 * z * z

    first = show(g(y + f * w) - g(y) == f * (g1 * w + 2 * g2 * y * w + g2 * f * w * w))
    second = show(g(y + f * w) - g(y) - (g1 + 2 * g2 * y) * f * w == f * (g2 * f * w * w))
    return first and second


@theorem
def the_first_mean_is_an_f_multiple_because_f_does_not_depend_on_lambda():
    """<f Ghat> = f <Ghat> since f is constant in lambda.  Model: the mean of two samples."""
    f, g, h = unknown("f"), unknown("g"), unknown("h")
    return show((f * g + f * h) / 2 == f * ((g + h) / 2))


# ---------------------------------------------------------------------------------------------------------
# 6.  The comparison in the tau clock.
# ---------------------------------------------------------------------------------------------------------


@theorem
def the_integral_of_u_to_the_minus_k_scales_as_d_to_the_half_minus_k():
    """u >= c (d + y^2).  Substituting y = sqrt(d) z: int (d + y^2)^(-k) dy = d^(1/2 - k) int (1 + z^2)^(-k) dz.
    Exponent check: (1/2) - k from sqrt(d) / d^k.  For k = 2: -3/2 (lambda time of one arc, p^-3 d^(-3/2));
    for k = 3: -5/2 (first x-derivative of 1/f); for k = 3 + j: -5/2 - j."""
    k, e = unknown("k"), unknown("e")
    with given(e == Rat(1, 2) - k, example=[k == 3, e == Rat(-5, 2)]):
        return show(e + k == Rat(1, 2))


@theorem
def the_lambda_row_error_has_a_d_power_that_does_not_grow_with_n():
    """|D^j delta x| <= C p^(3n) (module, d-free).  The lambda row: int |D^(k+1)(1/f)| ~ p^-3 d^(-5/2-k).
    Error in C^k: p^(3n-3) d^(-5/2-k).  With d = p^s the exponent of p is 3n - 3 - s (5/2 + k), positive for
    3n > 3 + s (5/2 + k).  For k = 8: d^(-21/2), b0 = 21/2, b1 = 0."""
    n, s, k, E = (unknown(v) for v in ("n", "s", "k", "E"))
    with given(
        s > 0, k >= 0, E == 3 * n - 3 - s * (Rat(5, 2) + k), 3 * n > 3 + s * (Rat(5, 2) + k),
        example=[s == 1, k == 8, n == 5, E == Rat(3, 2)],
    ):
        return show(E > 0) and show(Rat(5, 2) + 8 == Rat(21, 2))


@theorem
def without_the_module_the_gronwall_exponent_is_bounded_only_for_s_up_to_six_fifths():
    """Without the module, F_n = f F1hat + E_n with |E_n| <= C n p^6 (d-free).  In the tau clock E_n/f has
    x-Lipschitz constant ~ n p^3 u^(-3), whose integral over one arc is ~ n p^3 d^(-5/2).  With d = p^s it is
    n p^(3 - 5 s/2): bounded for small p iff 3 - 5 s/2 >= 0 iff s <= 6/5."""
    s = unknown("s")
    with given(s > 0, s <= Rat(6, 5), example=[s == 1]):
        return show(3 - 5 * s / 2 >= 0)


@theorem
def the_gronwall_exponent_grows_for_s_above_six_fifths():
    """For s > 6/5 the exponent 3 - 5 s/2 is negative: n p^(3 - 5s/2) tends to infinity as p tends to 0."""
    s = unknown("s")
    with given(s > Rat(6, 5), example=[s == 2]):
        return show(3 - 5 * s / 2 < 0)


# ---------------------------------------------------------------------------------------------------------
# 7.  The ceiling from (B).
# ---------------------------------------------------------------------------------------------------------


@theorem
def the_ceiling_from_p_to_the_fourth_below_d_is_s_below_four():
    """(B) of h41: 2 C_B p^4 <= d.  With d = p^s: p^(4 - s) <= c, positive exponent iff s < 4.
    p0 <= c d^(1/4) is the same line."""
    s = unknown("s")
    with given(s < 4, s > 0, example=[s == 1]):
        return show(4 - s > 0) and show(s / 4 < 1)


# ---------------------------------------------------------------------------------------------------------
# 8.  H6.
# ---------------------------------------------------------------------------------------------------------


@theorem
def the_smallest_d_of_h6_is_below_every_power_of_p():
    """q = 1/p, L = log q <= q, log(1/d_min) = a q^3.  If a q^2 > s then a q^3 > s q >= s L: d_min < p^s."""
    a, q, L, s = (unknown(v) for v in ("a", "q", "L", "s"))
    with given(a > 0, q > 0, s > 0, L >= 0, L <= q, a * q * q > s, example=[a == 1, q == 4, L == 1, s == 1]):
        return show(a * q**3 > s * q) and show(a * q**3 > s * L)


@theorem
def a_bound_of_type_D_prime_with_positive_slope_is_huge_at_the_smallest_d_of_h6():
    """log of d^(-B_N) p^N at d = exp(-a q^3) is (b0 + b1 N) a q^3 - N L > 0 for every N >= 0
    when b0, b1 > 0, a b1 q^2 > 1 and L <= q."""
    a, b0, b1, q, L, N = (unknown(v) for v in ("a", "b0", "b1", "q", "L", "N"))
    with given(
        a > 0, b0 > 0, b1 > 0, q > 0, N >= 0, L >= 0, L <= q, a * b1 * q * q > 1,
        example=[a == 1, b0 == 1, b1 == 1, q == 4, L == 1, N == 3],
    ):
        return show(b1 * a * q**3 > q) and show((b0 + b1 * N) * a * q**3 > N * L)


@theorem
def an_exponential_remainder_with_a_d_free_rate_covers_h6_when_a_b_is_below_c():
    """Error <= C p^(-A) d^(-b) exp(-c q^3).  At d >= exp(-a q^3): log of it <= log C + A L + (a b - c) q^3.
    If a b < c and A L <= A q <= ((c - a b)/2) q^3 (true for small p), the log is at most log C - ((c - a b)/2) q^3."""
    a, b, c, A, q, L = (unknown(v) for v in ("a", "b", "c", "A", "q", "L"))
    with given(
        a > 0, b > 0, A >= 0, q > 0, L >= 0, L <= q, a * b < c, 2 * A <= (c - a * b) * q * q,
        example=[a == 1, b == 1, c == 3, A == 1, q == 2, L == 1],
    ):
        return show(A * L <= (c - a * b) / 2 * q**3) and show(A * L + (a * b - c) * q**3 <= -(c - a * b) / 2 * q**3)


@theorem
def note_185_section_5_arithmetic_makes_the_exponential_remainder_small_against_eps_to_the_m():
    """Note 185: a (B+J+10) < b0, m = B + J, log(1/eps) <= L + a q^3, 10 a q^2 >= m, L <= q:
    m log(1/eps) <= a (m+10) q^3 < b0 q^3."""
    a, m, b0, q, L = (unknown(v) for v in ("a", "m", "b0", "q", "L"))
    with given(
        a > 0, m > 0, q > 0, L >= 0, L <= q, 10 * a * q * q >= m, a * (m + 10) < b0,
        example=[a == 1, m == 1, b0 == 12, q == 4, L == 1],
    ):
        return show(m * (L + a * q**3) <= a * (m + 10) * q**3) and show(a * (m + 10) * q**3 < b0 * q**3)


@theorem
def a_gronwall_constant_of_the_form_exp_c_d_to_the_minus_b_prime_defeats_every_power_regime():
    """exp(c Q) with Q = d^(-B') = q^m, m = s B': if r = sqrt(Q) > 2N/(m c) then c Q > N L (log Q = m L <= 2 r)."""
    c, m, N, r, L, Q = (unknown(v) for v in ("c", "m", "N", "r", "L", "Q"))
    with given(
        c > 0, m > 0, N >= 0, r > 0, L >= 0, Q == r * r, m * L <= 2 * r, r * c * m > 2 * N,
        example=[c == 1, m == 1, N == 1, r == 4, L == 1, Q == 16],
    ):
        return show(c * Q * m > N * L * m)


# ---------------------------------------------------------------------------------------------------------
# Steps not shown.
# ---------------------------------------------------------------------------------------------------------


@theorem
def joins_of_the_remaining_steps():
    """Steps that are not shown, named so that --sorries lists them."""
    return (
        sorry(
            "CH: the chart hypothesis of r2-g2-arc-field-bounds-chi-clock (CH_strip, CH_rates, CH_p_analytic): X_x and the "
            "tide part of X_lambda are analytic and bounded on a strip of mass-only width, for every d in (0, d0]. Gives "
            "1/X_lambda = f/(1 + delta/n) with f = K^2 u^2/(H^3 n(a)) free of lambda and Ghat = X_x/(1 + delta/n) d-free."
        )
        and sorry(
            "AVG: the three analytic sorries of r2-g2-one-frequency-averaging-explicit (kernel K, Cauchy and Neumann, "
            "injectivity and composition), used here with omega = 1, g1 = 0, sigma = tau = s0."
        )
        and sorry(
            "MOD-est: in the lambda clock each Newton step keeps P = f Phat and F = f Fhat, and the cofactors obey the "
            "recursion of the lemma with Theta replaced by C_f Theta, C_f a mass constant (sup of f/p^3, its first and "
            "second derivatives on the strip). The algebra is shown; the cofactor estimate is sketched in section 5."
        )
        and sorry(
            "CMP-k: the comparison over one arc in the tau clock (dtau = f dlambda): x-flow d-free with Gronwall factor "
            "exp(C), lambda forced by 1/f; C^k return-map error <= C_{n,k} p^(3n-3) d^(-5/2-k), including the change "
            "of section from Phi_n^(-1){theta = 0} to {theta = 0} and the way back through Phi_n."
        )
        and sorry(
            "CHART-centering: for d < p^4 the band in the physical t_B is narrower than the O(p^4) offset of note 185 (2). "
            "The band and (B) must be stated in the centred action (the normal-form action). Read from note 185, not rederived."
        )
        and sorry(
            "NF-ham: downstream leaves use a normal form with t' = 0. The Newton scheme here need not give it. The same "
            "scheme as a Lie scheme for K = (H - E) f/(1 + delta/n) on {K = 0} would; its f-module identity is shown, "
            "its estimates are not."
        )
    )


# Prints:
#
#     lambda clock: Theta = 240 (m+1) n delta, delta ~ p^3, no d; chi clock: Theta ~ n^2 p^3 d^-3 (b1 = 1)
#
@main
def summary():
    print("lambda clock: Theta = 240 (m+1) n delta, delta ~ p^3, no d; chi clock: Theta ~ n^2 p^3 d^-3 (b1 = 1)")
