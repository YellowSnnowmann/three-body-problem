"""Contrapositive of note 89 (3), in axis units and physical units (leaf r2-g6a-hit-test-contrapositive).

Round 2. The four sibling lemmas now exist and were read: r2-g6a-kepler-identities (proved),
r2-g6a-tide-bound (proved, hand joins), r2-g6a-bootstrap (proved by hand, scalar steps checked),
r2-g6a-clock-lemma (proved-conditional on the first and third, hand calculus). This file checks
the scalar steps of the assembly and the two Kepler identities it uses, and names as sorries the
steps that are shown by hand in a sibling leaf (one sorry per sibling step, each saying where).

Joins by reading, which no program here checks (listed again in the markdown):
  J1 the bootstrap items 1 to 4 on [0,7] (r2-g6a-bootstrap, sections 2 to 4, by hand there);
  J2 the clock lemma (a) to (d) (r2-g6a-clock-lemma, sections 1 to 6; Duhamel, Fubini and the
     integrals over a turn by hand there);
  J3 the vector facts behind the two identities checked below: Lagrange's identity
     y^2 + |s|^2 = r^2 |u|^2, q.q'' = -1/r + B, and the chain rule d/dtau = r d/dt;
  J4 the polar angle of a point of the unit circle (sorry polar_angle_of_the_minimum);
  J5 the time reversal (r2-g6a-bootstrap section 5, r2-g6a-window-geometry step 3);
  J6 pi < 3.1416 is classical and quoted;
  J7 the physical units of r2-g6a-units-dictionary: |s_phys|^2 = kappa a |s|^2, lengths by a;
  J8 each scalar theorem is composed with the others by substitution of equal quantities.
(Numbering matches the markdown.)
Every real-number step is exact rational arithmetic or a polynomial inequality. No float.
"""

from chemlean import *

LAM_MAX = exact("1/1000")
PI_HI = exact("31416/10000")
C204 = exact("204/100")


# 1. The two Kepler identities used, checked here as polynomial identities (from J3).


@theorem
def amplitude_identity_from_the_inverse_axis():
    """(1 - rho r)^2 + rho y^2 = 1 - rho |s|^2, with rho = 2w - U, r w = 1, y^2 = r^2 U - S.

    U = |u|^2 and S = |s|^2. At rho = 1 it reads (r0 - 1)^2 + y0^2 = 1 - |s0|^2.
    """
    r, w, U, S, Y2 = (unknown(n) for n in ("r", "w", "U", "S", "Y2"))
    with given(r * w == 1, Y2 == r**2 * U - S):
        rho = 2 * w - U
        return show((1 - rho * r) ** 2 + rho * Y2 == 1 - rho * S)


@theorem
def radial_equation_in_the_clock():
    """r_tautau = r (|u|^2 + q.q'') = r U + r (B - w); then r_tautau + r = 1 + (1 - rho) r + r B."""
    r, w, U, B = (unknown(n) for n in ("r", "w", "U", "B"))
    with given(r * w == 1):
        rho = 2 * w - U
        r_tt = r * U + r * (B - w)
        return show(r_tt + r == 1 + (1 - rho) * r + r * B)


# 2. Scalar steps of the clock argument.


@theorem
def forcing_bound_from_the_bootstrap():
    """Bootstrap items 1 to 3 on [0,7]: |1 - rho| <= 15 lambda, 0 < r <= 2.04, |B| <= lambda r^2.

    Then |f| = |(1 - rho) r + r B| <= 39.2 lambda. Shown for the upper side; the lower side is
    the same with signs flipped (next theorem).
    """
    lam, rho, r, B = (unknown(n) for n in ("lam", "rho", "r", "B"))
    with given(lam >= 0, 1 - rho <= 15 * lam, rho - 1 <= 15 * lam, r > 0, r <= C204,
               B <= lam * r**2, -B <= lam * r**2):
        f = (1 - rho) * r + r * B
        return show(f <= exact("392/10") * lam,
                    using=[(15 * lam - (1 - rho)) * r, (C204 - r) * 15 * lam,
                           r * (lam * r**2 - B), lam * (C204 - r) * (C204**2 + C204 * r + r**2)])


@theorem
def forcing_bound_from_the_bootstrap_lower_side():
    """The same hypotheses give f >= -39.2 lambda."""
    lam, rho, r, B = (unknown(n) for n in ("lam", "rho", "r", "B"))
    with given(lam >= 0, 1 - rho <= 15 * lam, rho - 1 <= 15 * lam, r > 0, r <= C204,
               B <= lam * r**2, -B <= lam * r**2):
        f = (1 - rho) * r + r * B
        return show(-f <= exact("392/10") * lam,
                    using=[(15 * lam - (rho - 1)) * r, (C204 - r) * 15 * lam,
                           r * (lam * r**2 + B), lam * (C204 - r) * (C204**2 + C204 * r + r**2)])


@theorem
def total_time_of_one_turn_is_below_seven():
    """If lambda <= 1/1000 then 2 pi (1 + 39.2 lambda) < 6.53 < 7 (pi < 3.1416)."""
    lam, pi = unknown("lam"), unknown("pi")
    with given(lam >= 0, lam <= LAM_MAX, pi > 0, pi < PI_HI):
        return show(2 * pi * (1 + exact("392/10") * lam) < exact("653/100"), using=[PI_HI - pi])


@theorem
def clock_must_reach_a_full_turn():
    """If tau(7) <= 2 pi, then 7 = t(tau(7)) <= 2 pi (1 + 39.2 lambda) < 7. So tau(7) > 2 pi.

    Scalar step: t7 <= bound and bound < 7 give t7 < 7, so t7 == 7 is impossible.
    """
    t7, bound = unknown("t7"), unknown("bound")
    with given(t7 <= bound, bound < 7, example=[t7 == 6, bound == 6]):
        return show(t7 < 7)


@theorem
def time_error_integral_is_at_most_39_2_lambda_two_pi():
    """|int delta| <= F int_0^tau (1 - cos) = F (tau - sin tau) <= 2 pi F. Scalar: 0 <= K <= 2 pi."""
    f, F, K, pi = (unknown(n) for n in ("f", "F", "K", "pi"))
    with given(f >= 0, f <= F, K >= 0, K <= 2 * pi, pi > 0, F >= 0):
        return show(f * K <= 2 * pi * F, using=[(F - f) * K, F * (2 * pi - K)])


@theorem
def error_of_clock_solution_is_at_most_157_lambda():
    """|r - k| <= 39.2 lambda * int_0^tau |sin| <= 39.2 lambda * 4 = 156.8 lambda <= 157 lambda."""
    lam, E = unknown("lam"), unknown("E")
    with given(lam >= 0, E >= 0, E <= 4 * exact("392/10") * lam):
        return show(E <= 157 * lam, using=[157 * lam - E])


@theorem
def kepler_circle_has_minimum_one_minus_e0():
    """k = 1 + A cos + B sin with A^2 + B^2 = e0^2. At (cos, sin) = -(A, B)/e0 it is 1 - e0.

    Written without division, for e0 > 0: c e0 = -A, s e0 = -B give k e0 = e0 - e0^2.
    (At e0 = 0, A = B = 0 and k = 1.)
    """
    A, B, c, s, e0 = (unknown(n) for n in ("A", "B", "c", "s", "e0"))
    with given(e0 > 0, A**2 + B**2 == e0**2, c * e0 == -A, s * e0 == -B):
        return show((1 + A * c + B * s) * e0 == e0 - e0**2)


@theorem
def e0_from_spin_when_rho_is_one():
    """rho0 = 1: e0^2 = 1 - |s0|^2, e0 >= 0. So e0 <= 1 and p = 1 - e0 obeys p (2 - p) = |s0|^2."""
    e0, S, p = unknown("e0"), unknown("S"), unknown("p")
    with given(e0 >= 0, e0**2 == 1 - S, p == 1 - e0, S >= 0):
        return show(p * (2 - p) == S) and show(e0 <= 1) and show(p >= 0) and show(p <= 1)


# 3. The conclusion, with and without d.


@theorem
def minimum_of_the_gap_within_one_turn():
    """d-free form (3*): at the angle of the minimum, r* = k* + delta* with k* = 1 - e0 and
    |delta*| <= 157 lambda. So r* <= 1 - e0 + 157 lambda. No d appears."""
    rstar, kstar, dstar, e0, lam = (unknown(n) for n in ("rstar", "kstar", "dstar", "e0", "lam"))
    with given(rstar == kstar + dstar, kstar == 1 - e0, dstar <= 157 * lam):
        return show(rstar <= 1 - e0 + 157 * lam)


@theorem
def hit_test_contrapositive_axis_units():
    """No hypothesis on d except d > 0 (no d <= 1/2).

    The gap at the minimizing time is r* >= d, and r* <= (1 - e0) + 157 lambda. Then
    d <= 1 - e0 + 157 lambda = 1 - sqrt(1 - |s0|^2) + 157 lambda.
    """
    d, rstar, e0, lam = (unknown(n) for n in ("d", "rstar", "e0", "lam"))
    with given(d > 0, rstar >= d, rstar <= 1 - e0 + 157 * lam):
        return show(d <= 1 - e0 + 157 * lam)


# 4. Physical units with D = R/(2a).


@theorem
def hypothesis_one_at_half_the_distance():
    """With R' = R/a and D = R'/2: lambda = 2 gamma/D^3 = 16 gamma/R'^3 and
    49(1+gamma)/(2 D^2) = 98(1+gamma)/R'^2. So (1) reads
    R'/2 + 7 min(0,w') - 2.04 c > 98(1+gamma)/R'^2 and 16 gamma/R'^3 <= 1/1000."""
    Rp, g = unknown("Rp"), unknown("g")
    with given(Rp > 0, g >= 0):
        D = Rp / 2
        return show(2 * g / D**3 == 16 * g / Rp**3) and show(
            49 * (1 + g) / (2 * D**2) == 98 * (1 + g) / Rp**2
        )


@theorem
def periapsis_in_physical_units():
    """a(1-e) >= d_phys - 2512 gamma a^4/R^3, with d_phys = a d, lambda = 16 gamma a^3/R^3."""
    a, R, g, d, p = (unknown(n) for n in ("a", "R", "g", "d", "p"))
    with given(a > 0, R > 0, g >= 0, d > 0):
        lam = 16 * g * a**3 / R**3
        with given(d <= p + 157 * lam):
            return show(a * p >= a * d - 2512 * g * a**4 / R**3, using=[a * (p + 157 * lam - d)])


@theorem
def spin_inequality_both_cases():
    """0 <= p <= 1, d > 0, d <= p + c, c >= 0  =>  p(2-p) - d(2-d) >= -2c.

    p(2-p) - d(2-d) = (p-d)(2-p-d). Cases: p >= d (product >= 0); p < d with 2-p-d >= 0
    (product >= -(d-p) 2 >= -2c); p < d with 2-p-d < 0 (both factors negative).
    """
    p, d, c = unknown("p"), unknown("d"), unknown("c")
    with given(p >= 0, p <= 1, d > 0, c >= 0, d <= p + c):
        claim = p * (2 - p) - d * (2 - d) >= -2 * c
        if p >= d:
            return show(claim, using=[(p - d) * (2 - p - d)])
        if 2 - p - d >= 0:
            return show(claim, using=[(d - p) * (p + d), (p + c - d) * 2])
        return show(claim, using=[(d - p) * (p + d - 2)])


@theorem
def spin_inequality_constant_5024():
    """2 * 157 * 16 = 5024 and 157 * 16 = 2512."""
    return 2 * 157 * 16 == 5024 and 157 * 16 == 2512


@theorem
def hypothesis_one_gives_the_start_of_the_bootstrap():
    """(1) with min(0,w0) <= 0 and a positive fraction gives R0 > D + 2.04 c. Scalar step."""
    R0, D, c, m, F = (unknown(n) for n in ("R0", "D", "c", "m", "F"))
    with given(m <= 0, F > 0, R0 + 7 * m - C204 * c > D + F):
        return show(R0 > D + C204 * c, using=[-7 * m + F])


@theorem
def size_of_w_covers_both_windows():
    """R0 - 7|w0| - 2.04c > D + F gives (1) with min(0,w0) and with min(0,-w0)."""
    R0, D, c, w, F = (unknown(n) for n in ("R0", "D", "c", "w", "F"))
    with given(R0 - 7 * abs(w) - C204 * c > D + F):
        return show(R0 + 7 * min(0, w) - C204 * c > D + F) and show(
            R0 + 7 * min(0, -w) - C204 * c > D + F
        )


# 5. Named sorries: steps shown by hand in sibling leaves (read), not re-run here.


@theorem
def bootstrap_items_on_the_window():
    """Used: under (1), lambda <= .001, rho0 = 1, and a solution on [0,7]:
    |rho - 1| < 15 lambda, r < 2.04, |T| <= lambda r, |B| <= lambda r^2, R - 2.04 c > D."""
    return sorry("r2-g6a-bootstrap sections 2 to 4: tide Claim A, R'' >= -|Y''|, first exit (hand)")


@theorem
def clock_and_duhamel():
    """Used: tau = int dt/r is a C^1 bijection [0,7] -> [0,T*]; delta = r - k solves
    delta'' + delta = f, delta(0) = delta'(0) = 0; delta = int f(z) sin(tau - z) dz;
    int_0^T delta = int f(z)(1 - cos(T - z)) dz; int_0^{2pi}|sin| = 4; int_0^{2pi} k = 2 pi."""
    return sorry("r2-g6a-clock-lemma sections 3 to 5: Duhamel, Fubini, integrals over a turn (hand)")


@theorem
def polar_angle_of_the_minimum():
    """Used: a point (c, s) of the unit circle is (cos t, sin t) for some t in [0, 2 pi)."""
    return sorry("classical polar angle, r2-g6a-clock-lemma section 2 (hand)")


@theorem
def time_reversal_for_past_window():
    """The window [-7,0] is the window [0,7] of (q, -u, Y, -V); rho, |s|, e0, r, R, gaps kept, w0 -> -w0."""
    return sorry("time reversal, r2-g6a-bootstrap section 5 (hand)")


@theorem
def hit_test_contrapositive_assembled():
    """Every scalar step, together with the named hand steps of the sibling leaves."""
    return (
        amplitude_identity_from_the_inverse_axis()
        and radial_equation_in_the_clock()
        and forcing_bound_from_the_bootstrap()
        and forcing_bound_from_the_bootstrap_lower_side()
        and total_time_of_one_turn_is_below_seven()
        and clock_must_reach_a_full_turn()
        and time_error_integral_is_at_most_39_2_lambda_two_pi()
        and error_of_clock_solution_is_at_most_157_lambda()
        and kepler_circle_has_minimum_one_minus_e0()
        and e0_from_spin_when_rho_is_one()
        and minimum_of_the_gap_within_one_turn()
        and hit_test_contrapositive_axis_units()
        and hypothesis_one_at_half_the_distance()
        and periapsis_in_physical_units()
        and spin_inequality_both_cases()
        and spin_inequality_constant_5024()
        and hypothesis_one_gives_the_start_of_the_bootstrap()
        and size_of_w_covers_both_windows()
        and bootstrap_items_on_the_window()
        and clock_and_duhamel()
        and polar_angle_of_the_minimum()
        and time_reversal_for_past_window()
    )
