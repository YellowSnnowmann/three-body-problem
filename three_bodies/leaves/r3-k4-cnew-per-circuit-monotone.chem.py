"""Lemma r3-k4-cnew-per-circuit-monotone: v_new is monotone per circuit away from X Y1 = 0.

What this program checks: the elementary inequalities only.
  1. rows with remainder M p^3, and |Lambda s| >= 2 M p, give the sign and half the size
     of the increment D (s stands for X Y1);
  2. X Y1 = |A|^2 sin(phi) cos(phi) and, near pi Z, |X Y1| >= |A|^2 |delta| / 2,
     so the threshold on |delta| is 4 M p / (Lambda |A|^2), with |A|^2 and not |A|;
  3. the contrast: with a second term p^2 J of size up to J0, the increment of v_old
     takes both signs whenever Lambda |s| < J0 (up to the remainder).
It does NOT check: the rows (hypothesis, not a leaf in this tree), Jordan's inequality
(shown by hand in the markdown, concavity of sin), and the size and phase freedom of J
(that is R1 of r2-g5-source-ledger, a hand join).
Joins made by reading are listed at the top of the markdown file.
"""

from chemlean import *


@theorem
def product_of_nonnegatives_is_nonnegative():
    """The one nonlinear step used below: a >= 0 and b >= 0 give a b >= 0."""
    a, b = unknown("a"), unknown("b")
    with given(a >= 0, b >= 0):
        return show(a * b >= 0)


@theorem
def increment_has_the_sign_of_Lambda_s_above_the_threshold():
    """L > 0, |D - p^2 t| <= M p^3 with t = L s >= 2 M p: D >= p^2 t / 2 > 0."""
    t, M, p, D = unknown("t"), unknown("M"), unknown("p"), unknown("D")
    with given(p > 0, M > 0, D - p**2 * t >= -M * p**3, t >= 2 * M * p):
        # p^2 (t/2 - M p) >= 0, i.e. M p^3 <= p^2 t / 2
        step = show(p**2 * (t / 2 - M * p) >= 0)
        return step and show(D >= p**2 * t / 2) and show(D > 0)


@theorem
def increment_has_the_sign_of_Lambda_s_below_minus_threshold():
    """Same with t <= -2 M p: D <= p^2 t / 2 < 0."""
    t, M, p, D = unknown("t"), unknown("M"), unknown("p"), unknown("D")
    with given(p > 0, M > 0, D - p**2 * t <= M * p**3, t <= -2 * M * p):
        step = show(p**2 * (-t / 2 - M * p) >= 0)
        return step and show(D <= p**2 * t / 2) and show(D < 0)


@theorem
def X_Y1_is_A_squared_sin_cos():
    """X = r cos(phi), Y1 = r sin(phi), c^2 + s^2 = 1: X Y1 = r^2 c s and X^2 + Y1^2 = r^2."""
    r, c, s = unknown("r"), unknown("c"), unknown("s")
    with given(c**2 + s**2 == 1):
        X, Y = r * c, r * s
        return show(X * Y == r**2 * c * s) and show(X**2 + Y**2 == r**2)


@theorem
def threshold_on_phase_distance_gives_threshold_on_X_Y1():
    """|X Y1| >= r2 d / 2 and d >= 4 M p / (L r2) give L |X Y1| >= 2 M p (r2 = |A|^2, d = |phi - pi n|)."""
    L, r2, d, M, p, a = unknown("L"), unknown("r2"), unknown("d"), unknown("M"), unknown("p"), unknown("a")
    with given(L > 0, r2 > 0, d > 0, M > 0, p > 0, a >= r2 * d / 2, L * r2 * d >= 4 * M * p):
        return show(L * a >= 2 * M * p)


@theorem
def with_A_in_place_of_A_squared_the_threshold_is_too_weak():
    """Counter-check of the stated K p /(L |A|): at |A| = 1/2, d = K p/(L |A|) = 2 K p / L but needs 4 K p / L."""
    K, L, p = unknown("K"), unknown("L"), unknown("p")
    with given(K > 0, L > 0, p > 0):
        a = exact("1/2")
        d_stated = K * p / (L * a)
        d_needed = K * p / (L * a**2)
        return show(d_needed == 2 * d_stated) and show(d_needed > d_stated)


@theorem
def the_old_variable_takes_both_signs_when_J_beats_Lambda_s():
    """D_old = p^2 (t + J) + e, |e| <= M p^3, t = L s. If J0 > |t| + M p, then J = +J0 gives D > 0, J = -J0 gives D < 0."""
    t, J0, M, p = unknown("t"), unknown("J0"), unknown("M"), unknown("p")
    D_plus, D_minus = unknown("Dp"), unknown("Dm")
    with given(
        p > 0,
        M > 0,
        J0 + t - M * p > 0,
        J0 - t - M * p > 0,
        D_plus - p**2 * (t + J0) >= -M * p**3,
        D_minus - p**2 * (t - J0) <= M * p**3,
    ):
        up = show(p**2 * (J0 + t - M * p) > 0)
        down = show(p**2 * (J0 - t - M * p) > 0)
        return up and down and show(D_plus > 0) and show(D_minus < 0)


@theorem
def sum_of_circuits_of_the_J_terms_telescopes():
    """sum_n [d(n+1) - d(n)] = d(N) - d(0): the J terms add up to the end values."""
    d0, d1, d2, d3 = unknown("d0"), unknown("d1"), unknown("d2"), unknown("d3")
    return show((d1 - d0) + (d2 - d1) + (d3 - d2) == d3 - d0)


@main
def report():
    print("Per-circuit monotonicity of v_new: inequalities checked; rows and R1 are hypotheses.")
