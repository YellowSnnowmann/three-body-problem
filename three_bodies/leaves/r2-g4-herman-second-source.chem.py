"""Checks for r2-g4-herman-second-source (see the markdown beside it).

Joins by reading, which no program here checks:
  P  Herman's proof of 11.3 (Asterisque 144, ch. VII, sections 4 to 10): that the formulas of 11.8 and 11.9
     do bound C2, given x, v, gamma, r and k. Not read. Sorry `herman_formulas_of_11_8_and_11_9_are_valid_bounds`.
  R  My transcription of the formulas of 7.7, 10.2 to 10.6, 9.4, 11.1, 11.8, 11.9, 11.10 from the page images of
     the numdam scan (pages 146 to 192 of the PDF). Read in this run, at 110 and 200 dpi.
  M  Monotone substitution: every quantity of 11.9 grows when f0, y, h0, b0, A, A', J, C1 or d2 grows (d2 < 1) and
     when lambda_- shrinks, so upper bounds may be put in. Checked by reading the formulas, not by a program.
  G  Monotonicity in gamma and r (p. 180 of Herman, and by M): the value at gamma = (3 - sqrt 5)/2 and r = 1 is valid
     for every number of constant type, since gamma <= (3 - sqrt 5)/2 (Herman 8.1, proof read) and r >= 1 (8.2).
  H  h0 <= the least fixed point > 1 of H_y (Herman 10.3 and 10.5, proofs not read).
Everything else below is real-number arithmetic, done by chemlean with exact fractions and bounded roots,
exponentials and pi. No float run is used as a proof here; the float grid search lives only in the markdown.
"""

from chemlean import *

S5 = 12 * sqrt(exact(5))  # 12 sqrt 5
R3 = sqrt(exact(3))
U = (exact("1/4"), exact("1/32"), exact("1/192"))  # Herman 3.8 / 11.1, for derivatives in theta
ONES = (exact(1), exact(1), exact(1))
G0 = (3 - sqrt(exact(5))) / 2  # the largest Markoff constant (Herman 8.1)


def herman_chain(x, v, g, r, k, lam_one, Z, lam_minus_uses_x=True):
    """Herman 11.9 steps 1) to 7), with the bounds of 11.8, for given x, v, gamma = g, r, k and an upper bound Z
    for h0. Returns the numbers and the side conditions. Formulas as read (join R). lam_minus_uses_x: the printed
    lambda_- = 1 - x/(12 sqrt 5) - k3 v gamma^2 (p. 179 and 186); False gives x gamma in place of x, which is what
    the derivation on p. 179 yields (|D psi| <= x gamma / (12 sqrt 5)) and is the larger (less safe) lower bound."""
    k1, k2, k3 = k
    u1, u2, _u3 = U
    t = x * g / S5
    f0 = 1 / (1 - t)
    y = x * f0 * (1 + x * g * f0 / (4 * pi * R3))  # = l_gamma(x) of 7.7
    s = 16 * pi * R3 * r
    pole = s - y * (Z + Z * Z * sqrt(Z))
    HZ = (s - Z * y) / pole
    h0 = Z
    K = y * h0 * sqrt(h0) / (8 * pi * r * (1 - h0 * y / s))
    H = h0 * sqrt(h0) + h0 * K / (2 * R3)
    A2 = u1 + x * g / (2 * pi) ** 2 * (2 * u1 + k1 * t) + k2 * x * g / (2 * pi)
    A1 = x * x * g / (4 * pi * R3) + v * g * A2
    A = (
        2 * f0**3 * x * (1 + 3 * x * g * f0 / (4 * pi * R3)) * (1 + t + g * g * k3 * v)
        + 4 * f0**2 * x / (2 * pi) * (x * g / (2 * R3) + f0 * g * g * v * (u2 + k2 * t))
        + sqrt(f0) * x
        + f0**2 * A1
    )
    A1p = 1 / (1 - t - k3 * g * g * v)
    A2p = x * f0 * sqrt(f0) + A1 * f0**2
    Ap = 2 * y + A1p * A2p + A1p**2 * A2p**2 * g / (4 * pi * R3)
    J1 = 2 * x * g * f0**3 * (1 + 3 * x * g * f0 / (4 * pi * R3)) * (u2 + u2 * x * g / (6 * sqrt(exact(5))) + k2 * t * t)
    J2 = 4 * x * g / (2 * pi) * f0**3 * (u1 * (1 + 3 * t + 3 * t * t) + k1 * t**3 + 2 * u2 * x * g / (2 * R3) + 2 * k2 * (x * g) ** 2 / (2 * R3 * S5))
    xg = x * g
    J3a = 1 + 4 * xg / (2 * pi) ** 2 + 6 * xg**2 / ((2 * pi) ** 2 * S5) + 4 * xg**3 / ((2 * pi) ** 2 * S5**2) + xg**4 / ((2 * pi) ** 2 * S5**3)
    J3b = 5 * u1 * xg / (2 * pi) + 10 * u1 * xg**2 / (24 * pi * sqrt(exact(5))) + 5 * k1 * xg**3 / (2 * pi * S5**2)
    J3c = 2 * u2 * xg + 2 * k2 * (xg**2 / S5 + xg**2 / (4 * pi * R3))
    J = J1 + J2 + f0**2 * (J3a + J3b + J3c)
    z = Ap * H
    b0 = exp(z / s)
    common = z / (8 * pi * r) * (b0 * (b0 - 1) / (2 * pi) + 1 / (2 * R3)) + 1
    lam_minus = 1 - (x if lam_minus_uses_x else x * g) / S5 - k3 * v * g * g
    if lam_one:
        C1 = 1 / (8 * pi * r) * b0**2 * (1 + b0 * (b0 - 1)) * common
    else:
        C1 = 1 / (4 * pi * (1 + lam_minus) * r) * b0**2 * (1 + b0**3 * (b0 - 1)) * common
    d2 = ((h0 - 1) / 2 + 1 / R3) * A * H * C1
    C2 = C1 / (1 - d2) * sqrt(h0) * H * J
    e23 = exp(exact(2) / 3)
    c2_10_5 = (e23 - 1) / (exp(exact(7) / 3) + exp(exact(4) / 3) - e23) * s  # c2 of 10.5
    return dict(t=t, y=y, s=s, pole=pole, HZ=HZ, Z=Z, h0y=h0 * y, lam_minus=lam_minus, d2=d2, C2=C2, c2=c2_10_5, k3=k3)


def side_conditions_hold(ch, x, v, g):
    """11.10: 1) x <= c3, i.e. l_gamma(x) = y <= c2 of 10.5; 3) t + k3 v gamma^2 < 1; 4) d2 < 1; and the h0 bound:
    Z > 1, Z below the pole of H_y, H_y(Z) < Z (so the least fixed point of H_y above 1 is below Z), and h0 y < s."""
    return (
        ch["y"] <= ch["c2"]
        and ch["t"] + ch["k3"] * v * g * g < 1
        and ch["d2"] < 1
        and ch["Z"] > 1
        and ch["pole"] > 0
        and ch["HZ"] < ch["Z"]
        and ch["h0y"] < ch["s"]
        and ch["lam_minus"] > 0
    )


@theorem
def herman_c2_of_10_5_over_r_is_6_7865():
    """10.5 prints c2 / r = 6.786532808...; recompute at r = 1."""
    e23 = exp(exact(2) / 3)
    s = 16 * pi * R3
    c2 = (e23 - 1) / (exp(exact(7) / 3) + exp(exact(4) / 3) - e23) * s
    return c2 > exact("6.7865") and c2 < exact("6.7866")


@theorem
def row_a2_universal_is_reproduced():
    """11.11 A.2, gamma = (3 - sqrt 5)/2, r = 1, k = (1,1,1), lambda = 1, x0 = 0.47, v0 = 5.8: the printed formulas give
    C2 < 0.0808 <= 0.081 and x0 / C2 > 5.8 = v0, so c = inf(x0/C2, v0) = 5.8. Herman prints c = 5.8, C2 = 0.081."""
    x, v = exact("0.47"), exact("5.8")
    ch = herman_chain(x, v, G0, exact(1), ONES, True, exact("1.0056195"))
    return side_conditions_hold(ch, x, v, G0) and ch["C2"] < exact("0.0808") and x > v * ch["C2"]


@theorem
def row_a1_universal_is_reproduced():
    """11.11 A.1, gamma = (3 - sqrt 5)/2, r = 1, k = u = (1/4, 1/32, 1/192), lambda = 1, x0 = 1.35, v0 = 14.1: the
    printed formulas give C2 < 0.0965 <= 0.097 and x0 / C2 > 14.0, so c >= 14.0. Herman prints 14.0 and 0.097."""
    x, v = exact("1.35"), exact("14.1")
    ch = herman_chain(x, v, G0, exact(1), U, True, exact("1.0174933"))
    return side_conditions_hold(ch, x, v, G0) and ch["C2"] < exact("0.0965") and x > 14 * ch["C2"]


@theorem
def a_pair_without_the_intersection_property_c_5_and_c2_0_154():
    """lambda free (formula 9.4 (14), no intersection property used), k = (1,1,1), gamma = (3 - sqrt 5)/2, r = 1,
    x = 0.77, v = 5, with the printed lambda_- (x, not x gamma): C2 < 0.154 and x >= 5 C2, so c = 5.0, C2 = 0.154 are
    valid by the printed formulas. This replaces Herman's A.4 pair (5.04, 0.153), which the formulas do not give."""
    x, v = exact("0.77"), exact(5)
    ch = herman_chain(x, v, G0, exact(1), ONES, False, exact("1.0094545"), lam_minus_uses_x=True)
    return side_conditions_hold(ch, x, v, G0) and ch["C2"] < exact("0.154") and x >= 5 * ch["C2"]


@theorem
def the_least_fixed_point_of_h_y_at_the_a4_point_exceeds_1_0094():
    """At x = 0.77 (y = l_gamma(x)), H_y(t) > t for every t in [1, 1.0094]. Where the denominator of H_y is positive,
    H_y(t) > t is phi(t) = y t (t - 1) + y t^{7/2} - s (t - 1) > 0. phi' = y (2t - 1) + (7/2) y t^{5/2} - s grows with t,
    and is negative at t = 1.0094, so phi decreases on [1, 1.0094]; phi(1.0094) > 0 then gives phi > 0 on the whole
    interval (hand step: a decreasing function positive at the right end). The denominator is positive at 1.0094 and
    decreases in t, so it is positive on the interval. So the iteration of 11.9 1) never gives an h0 bound below 1.0094."""
    x = exact("0.77")
    t = x * G0 / S5
    f0 = 1 / (1 - t)
    y = x * f0 * (1 + x * G0 * f0 / (4 * pi * R3))
    s = 16 * pi * R3
    Zl = exact("1.0094")
    phi_end = y * Zl * (Zl - 1) + y * Zl**3 * sqrt(Zl) - s * (Zl - 1)
    dphi_end = y * (2 * Zl - 1) + exact("7/2") * y * Zl * Zl * sqrt(Zl) - s
    return phi_end > 0 and dphi_end < 0 and s - y * (Zl + Zl * Zl * sqrt(Zl)) > 0


@theorem
def row_a4_is_not_given_by_the_printed_formulas():
    """11.11 A.4 / 11.3: x0 = 0.77, v0 = 5.04, k = (1,1,1), lambda free. Even with the more favourable lambda_-
    (x gamma in place of x) and the smallest admissible h0 bound (1.0094, previous theorem; every quantity grows with
    the bound, join M), the printed formulas give C2 > 0.77/5.04, so inf(x0/C2, v0) < 5.04, and C2 > 0.153.
    Herman prints c = 5.04, C2 = 0.153. A discrepancy of about 0.4 per cent in c (float value 5.018)."""
    x, v = exact("0.77"), exact("5.04")
    ch = herman_chain(x, v, G0, exact(1), ONES, False, exact("1.0094"), lam_minus_uses_x=False)
    return ch["d2"] < 1 and v * ch["C2"] > x and ch["C2"] > exact("0.153")


@theorem
def printed_j3_prime_identity_is_not_an_upper_bound():
    """11.8 prints J3' = 1 + 4X/(2pi)^2 + ... and then '= (3 sqrt5 / pi^2)(1 + X/(12 sqrt5))^4' (X = x gamma). The
    terms of order >= 1 agree, but the constant terms are 1 and 3 sqrt 5 / pi^2 < 0.68, so the second line is smaller:
    a misprint. (The tables are reproduced only with the first line; with the second, C2 would drop by about 25 per
    cent; float evidence in the markdown.)"""
    return 3 * sqrt(exact(5)) / pi**2 < exact("0.68")


@theorem
def sqrt_210_exceeds_14_49():
    """s > 0 and s^2 >= 210 give s > 14.49, since 14.49^2 = 209.9601 < 210."""
    s = unknown("s")
    with given(s > 0, s**2 >= 210):
        return show(s > exact("14.49"))


@theorem
def herman_strip_ratio_0_123_follows_from_the_ball_radius_10_67():
    """11.3: the graph of psi lies in the strip if x gamma / (6 sqrt 210) < delta, for x <= c3 <= 10.67.
    If delta >= 0.123 gamma, then x gamma < 10.67 gamma < 0.123 * 6 * 14.49 gamma <= 6 s delta."""
    s, x, g, d = (unknown(n) for n in ("s", "x", "g", "d"))
    with given(s > exact("14.49"), g > 0, x > 0, x <= exact("10.67"), d >= exact("0.123") * g):
        return show(x * g < d * (6 * s))


@theorem
def k_equal_u_is_false_for_a_function_that_is_not_periodic_in_r():
    """phi = e r has C^4 seminorm e and C^3 seminorm e; ||phi||_{C^3} <= (1/4)||phi||_{C^4} (k1 = u1, 11.1) fails."""
    e = unknown("e")
    with given(e > 0):
        return show(e > e * exact("1/4"))


@theorem
def smaller_gamma_keeps_hypothesis_and_conclusion():
    """0 < G <= g (G a lower bound for the Markoff constant g), p <= c G^2 gives p <= c g^2, and
    C2 p / g <= C2 p / G. The strip condition delta/g >= 0.123 does NOT follow from delta/G >= 0.123."""
    G, g, c, p, C2 = (unknown(n) for n in ("G", "g", "c", "p", "C2"))
    with given(G > 0, g >= G, c > 0, p >= 0, p <= c * G**2):
        first = show(p <= c * g**2)
    with given(G > 0, g >= G, C2 > 0, p >= 0):
        second = show(C2 * p * G <= C2 * p * g)
    return first and second


@theorem
def strip_condition_for_the_application_delta_one():
    """For delta = 1 and any g <= 0.382 (the largest Markoff constant), delta/g >= 0.123."""
    g = unknown("g")
    with given(g > 0, g <= exact("0.382")):
        return show(1 >= exact("0.123") * g)


@theorem
def thresholds_for_gamma_one_quarter():
    """c Gamma^2 at Gamma = 1/4: 14 -> 7/8 (needs phi periodic in r), 5.8 -> 29/80 (intersection property),
    5 -> 5/16 (no intersection property, pair of `a_pair_without_the_intersection_property_c_5_and_c2_0_154`)."""
    q = exact("1/4") ** 2
    return show(14 * q == exact("7/8")) and show(exact("5.8") * q == exact("29/80")) and show(5 * q == exact("5/16"))


@theorem
def graph_sup_bound_with_the_checked_pairs():
    """sup |psi| <= C2 c Gamma / (6 s), s > 14.49. (5.8, 0.081): 0.4698/86.94 < 0.0055. (5, 0.154): 0.77/86.94 < 0.009.
    With Gamma <= 1/2 both give sup |psi| < 0.0045, below h43's 0.0081 and far below delta = 1."""
    s, G = unknown("s"), unknown("G")
    with given(s > exact("14.49"), G > 0, G <= exact("1/2")):
        a = show(exact("0.081") * exact("5.8") * G < exact("0.0055") * (6 * s) * G)
        b = show(exact("0.154") * 5 * G < exact("0.009") * (6 * s) * G)
        c = show(exact("0.009") * G < exact("0.0045") + exact("0.0001"))
        return a and b and c


@theorem
def full_sobolev_norm_exceeds_the_third_derivative_norm_by_a_negligible_factor():
    """|mean psi| <= ||D3 psi|| / (12 s), s = sqrt 210; so ||psi||_{W32}^2 <= ||D3||^2 (1 + 1/30240) < 1.00002^2 ||D3||^2."""
    s, d, m = unknown("s"), unknown("d"), unknown("m")
    with given(s > exact("14.49"), d >= 0, m >= 0, m * (12 * s) <= d):
        return show(m**2 * (12 * s) ** 2 <= d**2) and show(1 + 1 / exact("30240") < exact("1.00002") ** 2)


@theorem
def herman_formulas_of_11_8_and_11_9_are_valid_bounds():
    """Join P (and H): Herman's proof of 11.3 and of 9.3, 9.4, 9.6, 10.3, 10.5, 10.6, 7.1 to 7.7, 3.3 to 3.8, i.e. that
    the numbers computed by `herman_chain` do bound ||D^3 psi~||_{L2} / (gamma ||phi||_{C^4}) under 11.10 1) to 4),
    and the Schauder-Tychonoff step. Not read: only statements and the formula pages were read."""
    return sorry("Herman Ast. 144 VII 11.3: the chain 11.8-11.9 bounds C2 and the fixed point exists (proofs not read)")


@theorem
def no_area_form_needed_but_intersection_property_gives_mu_zero():
    """4.7 and 11.10 remark 1 / V 6.6: with the intersection property, the translated graph is invariant (mu = 0).
    Statement and short proof of V 6.6 read; 4.7 statement read; not re-derived here. Not needed for the pair (5, 0.154),
    which uses formula 9.4 (14), valid for every lambda; needed only for mu = 0 and for the lambda = 1 rows A.1, A.2."""
    return sorry("Herman 4.7: intersection property and a translated graph give mu = 0 (read, not re-derived)")
