"""Scalar steps of the lemma r2-g6a-clock-lemma (see the markdown beside it).

Joins by reading, which no program here checks: (1) the sibling statements S1 (Kepler identities), S2 (tide
bound) and S3 (bootstrap), used as hypotheses; (2) the calculus: Duhamel's formula, the integrated-twice
identity, and the integrals of |sin| and 1 - cos over [0, 2 pi]; these are the named sorries below, shown by
hand in the markdown; (3) pi < 3.1416, classical and quoted. Each theorem checks only a real-number step.
"""

from chemlean import *

LAM = exact("1/1000")


@theorem
def forcing_bound_is_below_39_2_lambda():
    """|f| <= |1-rho| r + r |B| <= 15 lam (2.04) + 2.04 (lam 2.04^2) < 39.2 lam, with r > 0."""
    lam, rho, r, B = (unknown(n) for n in ("lam", "rho", "r", "B"))
    c = exact("204/100")
    with given(
        lam >= 0,
        r > 0,
        r <= c,
        rho - 1 <= 15 * lam,
        1 - rho <= 15 * lam,
        B <= lam * r * r,
        -B <= lam * r * r,
    ):
        f = (1 - rho) * r + r * B
        return (
            show(f <= (15 * c + c**3) * lam)
            and show(-f <= (15 * c + c**3) * lam)
            and 15 * c + c**3 < exact("392/10")
        )


@theorem
def error_bound_is_below_157_lambda():
    """39.2 lam * 4 = 156.8 lam <= 157 lam."""
    lam = unknown("lam")
    with given(lam >= 0):
        return show(4 * exact("392/10") * lam <= 157 * lam)


@theorem
def one_turn_time_is_below_seven():
    """2 pi (1 + 39.2 lam) < 7 for pi < 3.1416, 0 <= lam <= 1/1000 (also with pi < 22/7)."""
    pi, lam = unknown("pi"), unknown("lam")
    with given(pi > 0, pi < exact("31416/10000"), lam >= 0, lam <= LAM):
        return show(2 * pi * (1 + exact("392/10") * lam) < 7)


@theorem
def clock_cannot_stop_short_of_a_turn():
    """If T* < 2 pi then t(T*) = 7; but t(T*) <= 2 pi (1 + 39.2 lam) < 7 (scalar form of the continuation)."""
    t_star, bound = unknown("t_star"), unknown("bound")
    with given(t_star <= bound, bound < 7):
        return show(t_star != 7)


@theorem
def amplitude_is_at_most_one():
    """With rho0 = 1: a^2 + b^2 = 1 - |s0|^2 >= 0 gives e0^2 <= 1, so e0 <= 1 and k >= 1 - e0 >= 0."""
    a, b, s2, e0 = (unknown(n) for n in ("a", "b", "s2", "e0"))
    with given(s2 >= 0, e0 >= 0, e0 * e0 == a * a + b * b, a * a + b * b == 1 - s2):
        return show(e0 * e0 <= 1) and show(e0 <= 1)


@theorem
def a_square_below_a_square_bounds_below():
    """If e0 >= 0 and x^2 <= e0^2 then x >= -e0."""
    x, e0 = unknown("x"), unknown("e0")
    with given(e0 >= 0, x * x <= e0 * e0):
        return show(x >= -e0)


@theorem
def cosine_sine_form_is_at_least_minus_amplitude():
    """a c + b s >= -e0 when c^2 + s^2 = 1, e0 >= 0, e0^2 = a^2 + b^2. Lagrange: (a c + b s)^2 + (a s - b c)^2 = e0^2."""
    a, b, c, s, e0 = (unknown(n) for n in ("a", "b", "c", "s", "e0"))
    with given(c * c + s * s == 1, e0 >= 0, e0 * e0 == a * a + b * b):
        x = a * c + b * s
        return show(x * x + (a * s - b * c) ** 2 == e0 * e0) and show(x * x <= e0 * e0)


@theorem
def minimum_of_k_is_attained_at_the_opposite_phase():
    """With c = -a/e0, s = -b/e0 (e0 > 0): c^2 + s^2 = 1 and a c + b s = -e0."""
    a, b, e0 = unknown("a"), unknown("b"), unknown("e0")
    with given(e0 > 0, e0 * e0 == a * a + b * b):
        c, s = -a / e0, -b / e0
        return show(c * c + s * s == 1) and show(a * c + b * s == -e0)


@theorem
def minimum_value_gives_the_hit_test_bound():
    """r(tau_m) <= k(tau_m) + 157 lam = 1 - e0 + 157 lam."""
    r, k, e0, lam, err = (unknown(n) for n in ("r", "k", "e0", "lam", "err"))
    with given(r - k <= err, err <= 157 * lam, k == 1 - e0):
        return show(r <= 1 - e0 + 157 * lam)


@theorem
def sorry_duhamel():
    """Duhamel for delta'' + delta = f, delta(0) = delta'(0) = 0: delta = int_0^tau f(z) sin(tau - z) dz."""
    return sorry("calculus by hand, markdown section 4 (variation of constants, uniqueness for a linear ODE)")


@theorem
def sorry_integrated_twice():
    """int_0^T delta = int_0^T f(z)(1 - cos(T - z)) dz (Fubini on a triangle)."""
    return sorry("calculus by hand, markdown section 5 (swap the order, int_z^T sin(tau - z) dtau = 1 - cos(T - z))")


@theorem
def sorry_integrals_over_a_turn():
    """int_0^tau |sin| <= 4, int_0^T (1 - cos) <= 2 pi, int_0^{2pi} k = 2 pi, all for tau, T <= 2 pi."""
    return sorry("calculus by hand, markdown sections 4 and 5 (non-negative integrands, extend the range to 2 pi)")
