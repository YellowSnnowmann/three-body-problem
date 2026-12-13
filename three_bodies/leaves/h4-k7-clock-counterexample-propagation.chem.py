"""Scalar checks for lemma h4-k7-clock-counterexample-propagation
(see h4-k7-clock-counterexample-propagation.md).

It carries the apoapsis counterexample through to its consumers h14 and h311 and
settles one question: **is their window clause necessary, or only where one proof
stopped?**  Answer: necessary.  This pass exhibits TWO one-parameter RATIONAL
families of states, both with e = |b| = 3/5 exactly and p -> 0, and both the
family and p under the state's control:

  PART 2 (the band family, section 2 below; parameter n >= 1000):
    masses m1 = m2 = 1/2, m3 = 1;   q = (0, 8/5),  u = (1/2, 0);
    Y = (n**3, 0),  V = (0, (5n+4)/(10 n**3)).
    Then L = n, p**2 = 8/n**2, x = -rho B/p**2 = (400n**3 - 25n**2 - 40n - 16)/(800 n**4),
    and with d := x the band (H) holds (d <= x <= 6d, kappa1 p**4 <= d, |Delta| <= d)
    while 15 d p**2 and 50 d p**2 both go to 0.  Because n is free, this holds for
    EVERY bound p <= p1 and EVERY constant C: the single-state version of the
    previous pass had one fixed p = sqrt(2)/200 and so could not meet the
    quantifier "for every p1 > 0" in h14/h311.  This family can.  It also meets
    h311's extra condition p**4 <= d/C for every C (see the h311 ceiling theorem).

  PART 1 (the unconditional family, section 3 below; parameter u, rational c):
    the same inner state; Y = (c u**2, 0), V = (0, 1/(c u)).  Then
    x -> (4c-1)/(2c**2), which can be put anywhere in (0, 2) = (0, lambda/2),
    so for 0 < b0 < min(eta, lambda/2) the h12 data (-rho B >= b0 p**2,
    |E+1/2| <= eta p**2) hold with p -> 0 while e = 3/5: the unconditional
    form e <= C_e p**2 is false, with NO Gronwall step and NO distance bootstrap
    (those were how the r3 family reached the same end).

Because every state is explicit and the parameter is rational, the only inputs are
the note-95 definitions, the existence of a safe prefix through the state
(continuity), the two consumer statements, the consumer survey, and one elementary
density step (the choice of a rational c).  All arithmetic is exact rational; no float
is used.
"""

from chemlean import *

N0 = 1000  # the band family's safe floor (exact)
KAPPA1 = exact("1516544")  # h14's kappa1 = gamma (1024 S_0^2 + 1286144), gamma = 1, S_0 = 15

# ------------------------------------------------------------ the inner state (both families)

QX, QY = exact("0"), exact("8/5")  # q
UX, UY = exact("1/2"), exact("0")  # u


@theorem
def the_inner_state_is_a_kepler_ellipse_of_axis_one_and_eccentricity_three_fifths():
    """q = (0,8/5), u = (1/2,0): r = 8/5, |u|**2 = 1/4, eps = |u|**2/2 - 1/r = -1/2 (a = 1),
    s = q x u = -4/5, and e**2 = 1 + 2 eps |s|**2 = 1 - 16/25 = 9/25, so e = |b| = 3/5
    exactly (the identity e**2 = 1 + 2 eps |s|**2 is h311 section 1(a))."""
    r = exact("8/5")
    u2 = UX**2 + UY**2
    s = QX * UY - QY * UX
    eps = u2 / 2 - 1 / r
    e2 = 1 + 2 * eps * s**2
    return (
        show(r * r == QX**2 + QY**2)
        and show(u2 == exact("1/4"))
        and show(eps == exact("-1/2"))
        and show(s == exact("-4/5"))
        and show(e2 == exact("9/25"))
        and show(exact("9/25") == exact("3/5") ** 2)
    )


@theorem
def the_pair_is_perpendicular_to_the_outer_body_for_every_outer_radius():
    """q = (0,8/5) and Y = (R,0) for any R > 0: q . Y = 0 and each of |Y + beta q|,
    |Y - alpha q| has square R**2 + 16/25 > R**2, so both exceed R and
    Psi = 4 [ 1/sqrt(R**2 + 16/25) - 1/R ] < 0, for both families at once."""
    R = unknown("R")
    with given(R > 0, example=[R == 1]):
        off = (QY / 2) ** 2
        return (
            show(QX * R + QY * exact("0") == 0)
            and show(off == exact("16/25"))
            and show(R**2 + off > R**2)
        )


@theorem
def the_tide_of_a_perpendicular_state_is_at_most_the_const_over_R_cubed():
    """q perpendicular to Y: |Psi| = 4 (1/R - 1/sqrt(R**2 + c)) with c = 16/25, and
    4 (1/R - 1/sqrt(R**2 + c)) <= 2 c / R**3 = 32/(25 R**3).  (So |Psi| = O(R**-3);
    this is the exact form, not the general Taylor bound of r3 section 3.)"""
    R, c = unknown("R"), unknown("c")
    with given(R > 0, c > 0, example=[R == 2, c == 1]):
        return show(4 * (1 / R - 1 / sqrt(R**2 + c)) <= 2 * c / R**3)


@theorem
def the_delta_is_within_the_band():
    """Delta = -x - psi with psi < 0 and |psi| < x gives |Delta| < x = d."""
    Delta, d, psi = unknown("Delta"), unknown("d"), unknown("psi")
    with given(
        d > 0, psi < 0, psi > -2 * d, Delta == -d - psi, example=[d == 1, psi == -1, Delta == 0]
    ):
        return show(Delta < d) and show(Delta > -d)


# ============================================================ PART 2: the band family (n)


def xf(n):
    """x = -rho B / p**2 for the band family, as a rational function of n."""
    return (400 * n**3 - 25 * n**2 - 40 * n - 16) / (800 * n**4)


def p2f(n):
    """p**2 = rho**2 K / L**2 for the band family, L = n."""
    return 8 / n**2


@theorem
def the_band_family_outer_state_gives_L_equal_to_n_and_p_squared_8_over_n_squared():
    """Y = (n**3, 0), V = (0, (5n+4)/(10 n**3)): h = Y x V = (5n+4)/10, so
    L = s + rho h = -4/5 + 2 (5n+4)/10 = n, and p**2 = rho**2 K / L**2 = 8/n**2."""
    n = unknown("n")
    with given(n > 0, example=[n == N0]):
        R = n**3
        w = (5 * n + 4) / (10 * n**3)
        h = R * w
        L = exact("-4/5") + 2 * h
        return show(h == (5 * n + 4) / 10) and show(n == L) and show(8 / n**2 == 4 * 2 / L**2)


@theorem
def the_band_family_binding_and_its_band_placement():
    """B = w**2/2 - K/R = w**2/2 - 2/n**3, so x = -rho B/p**2 = (4/n**3 - w**2)(n**2/8)
    = (400n**3 - 25n**2 - 40n - 16)/(800 n**4); and with d := x and n >= 1000:
    0 < x <= 1/60 and kappa1 p**4 <= x."""
    n = unknown("n")
    with given(n >= N0, example=[n == N0]):
        w = (5 * n + 4) / (10 * n**3)
        B = w**2 / 2 - 2 / n**3
        x = -2 * B / p2f(n)
        return (
            show(x == xf(n))
            and show(xf(n) > 0)
            and show(xf(n) <= exact("1/60"))
            and show(KAPPA1 * p2f(n) ** 2 <= xf(n))
        )


@theorem
def the_band_family_tide_is_below_the_binding_for_every_n_ge_1000():
    """|psi| = |Psi|/p**2 <= (32/(25 n**9)) (n**2/8) = 4/(25 n**7), and 4/(25 n**7) < x
    for n >= 1000.  So |Delta| = |-x - psi| < x = d."""
    n = unknown("n")
    with given(n >= N0, example=[n == N0]):
        return show(exact("4") / (25 * n**7) < xf(n))


@theorem
def the_band_family_satisfies_h14s_section_three_and_four_conditions_for_every_n_ge_1000():
    """h14's j4/hypothesis conditions, in p**2 = 8/n**2: p**2 <= 1/120 (section 3),
    p**2 <= 841/2812500 (the binding section-3 condition p <= 0.29 rho sqrt(K)/S,
    S = 15 sqrt(10)), n**2/128 - 112/n - 51/25 > 0 (section 4, i.e.
    1/(16p**2) - 28 sqrt(K) p - 2.04 > 0 with sqrt(K) p = 4/n), 6272(1+gamma)p**4 < 1/1000
    and 8192 gamma p**6 < 1/1000 (gamma = 1).  All hold for n >= 1000, so p <= p1."""
    n = unknown("n")
    with given(n >= N0, example=[n == N0]):
        return (
            show(p2f(n) <= exact("1/120"))
            and show(p2f(n) <= exact("841/2812500"))
            and show(n**2 / 128 - 112 / n - exact("51/25") > 0)
            and show(6272 * 2 * p2f(n) ** 2 < exact("1/1000"))
            and show(8192 * p2f(n) ** 3 < exact("1/1000"))
        )


@theorem
def the_band_family_gaps_are_safe_for_every_n_ge_1000():
    """r = 8/5 > 1; the other two gaps have square R**2 + 16/25 = n**6 + 16/25 > 1;
    and R = n**3 > 8/5.  So pair 12 is closest and all gaps exceed one, with room."""
    n = unknown("n")
    with given(n >= N0, example=[n == N0]):
        return (
            show(exact("8/5") > 1)
            and show(n**6 + exact("16/25") > 1)
            and show(n**3 > exact("8/5"))
            and show(n**6 + exact("16/25") > n**6)
        )


@theorem
def the_band_family_conclusion_of_h14_and_h311_fails_for_every_n_ge_1000():
    """e = 3/5 while 15 d p**2 = 15 x p**2 and 50 d p**2, and both are below 3/5 for
    n >= 1000.  So h14's |b| <= 15 d p**2 and h311's e <= 50 d p**2 fail at a state that
    satisfies every other hypothesis: both statements are false without the window."""
    n = unknown("n")
    with given(n >= N0, example=[n == N0]):
        dp2 = xf(n) * p2f(n)
        return (
            show(exact("3/5") > 15 * dp2)
            and show(exact("3/5") > 50 * dp2)
            and show(dp2 < exact("4") / n**3)
        )


@theorem
def no_constant_whatsoever_bounds_the_band_family_eccentricity_without_a_window():
    """For every C > 0 there is n with 20 C <= 3 n**3 (e.g. any n >= (20C/3)^(1/3) that is
    also >= 1000), and at that n e = 3/5 > C d p**2 since d p**2 < 4/n**3 <= 3/(5C).
    So the UNWINDOWED band statement e <= C d p**2 is false for every constant C, not
    only for h14's 15 and h311's 50."""
    n, C = unknown("n"), unknown("C")
    with given(n >= N0, C > 0, 3 * n**3 >= 20 * C, example=[n == N0, C == 1]):
        return show(exact("3/5") > C * xf(n) * p2f(n))


@theorem
def the_band_family_meets_every_p_ceiling_p1():
    """p**2 = 8/n**2.  For every p1 > 0, n**2 p1**2 >= 8 gives p**2 <= p1**2, i.e. p <= p1.
    So for each p1 the family has a member below it: the family refutes h14-without-J4 and
    h311-without-J3 as universally quantified lemmas over (d, p), which the single-state
    version (one fixed p) could not do."""
    n, p1 = unknown("n"), unknown("p1")
    with given(n >= N0, p1 > 0, n**2 * p1**2 >= 8, example=[n == N0, p1 == 1]):
        return show(p2f(n) <= p1**2)


@theorem
def the_band_family_meets_every_h311_p4_over_d_ceiling():
    """h311's lemma also asks for p**4 <= d/C with C depending only on the masses, not on d.
    Here p**4 / d = 51200/(400 n**3 - 25 n**2 - 40 n - 16) <= 129/n**3, so every C > 0 is met
    once n**3 >= 129 C (take n above both that and 1000).  So the family also satisfies
    h311's p, d smallness conditions, not only h14's."""
    n, C = unknown("n"), unknown("C")
    with given(n >= N0, C > 0, n**3 >= 129 * C, example=[n == N0, C == 1]):
        return show(C * p2f(n) ** 2 <= xf(n))


@theorem
def the_band_family_at_n_equal_1000_shows_the_numbers():
    """The member n = 1000, exact: R = 10**9, w = 501/10**9, L = 1000, p**2 = 8/10**6,
    x = 399974959984/(8*10**14), so 15 x p**2 < 6*10**-7 and e = 3/5."""
    return (
        show(exact("1000") ** 3 == 10**9)
        and show((5 * exact("1000") + 4) / (10 * exact("1000") ** 3) == exact("1251") / 2500000000)
        and show(p2f(exact("1000")) == exact("8") / 10**6)
        and show(xf(exact("1000")) == exact("399974959984") / (8 * 10**14))
        and show(15 * xf(exact("1000")) * p2f(exact("1000")) < exact("6") / 10**7)
    )


# ============================================================ PART 1: the h12-data family


def xcf(u, c):
    """x = -rho B / p**2 for the outer-family state Y = (c u**2, 0), V = (0, 1/(c u))."""
    return (4 * c - 1) * (2 * u - 4 / 5) ** 2 / (8 * c**2 * u**2)


def xinf(c):
    """The limit of xcf(u, c) as u -> infinity."""
    return (4 * c - 1) / (2 * c**2)


def p2cf(u):
    """p**2 = rho**2 K / L**2 for the outer family, L = s + rho h = 2u - 4/5."""
    return 8 / (2 * u - 4 / 5) ** 2


@theorem
def the_unconditional_family_outer_state_gives_L_and_p_squared():
    """Y = (c u**2, 0), V = (0, 1/(c u)): h = Y x V = u, so L = s + rho h = 2u - 4/5,
    p**2 = rho**2 K / L**2 = 8/(2u - 4/5)**2."""
    u, c = unknown("u"), unknown("c")
    with given(u > 1, c > 0, example=[u == 10, c == 1]):
        h = (c * u**2) * (1 / (c * u))
        L = exact("-4/5") + 2 * h
        return show(h == u) and show(2 * u - 4 / 5 == L) and show(p2cf(u) == 4 * 2 / L**2)


@theorem
def the_unconditional_family_binding_tends_to_xinf():
    """B = 1/(2 c**2 u**2) - 2/(c u**2) = (1 - 4c)/(2 c**2 u**2), so
    x = -rho B/p**2 = xcf(u, c) = xinf(c) * (1 - 2/(5u))**2.  With c > 1/2, xinf(c) is in
    (0, 2) = (0, lambda/2), and x increases to xinf(c) as u increases."""
    u, c = unknown("u"), unknown("c")
    with given(u > 1, c > exact("1/2"), example=[u == 10, c == 1]):
        w = 1 / (c * u)
        B = w**2 / 2 - 2 / (c * u**2)
        x = -2 * B / p2cf(u)
        return (
            show(x == xcf(u, c))
            and show(xcf(u, c) == xinf(c) * (1 - 2 / (5 * u)) ** 2)
            and show(xcf(u, c) < xinf(c))
        )


@theorem
def the_unconditional_family_xinf_stays_below_half_lambda_when_c_exceeds_a_half():
    """c > 1/2 gives xinf(c) = (4c-1)/(2c**2) < 2 = lambda/2, and xinf(c) > 0 for c > 1/4.
    So the h12 binding can be put anywhere in (0, lambda/2)."""
    c = unknown("c")
    with given(c > exact("1/2"), example=[c == 1]):
        return show(xinf(c) > 0) and show(xinf(c) < 2)


@theorem
def the_unconditional_family_meets_the_h12_binding_and_energy_ceilings():
    """Given b0 <= x and x + |psi| <= eta (with |psi| = |Psi|/p**2 the tide over p**2), the
    h12 data hold: -rho B = x p**2 >= b0 p**2, and |E+1/2| = (x + |psi|) p**2 <= eta p**2.
    x < xinf(c) < 2, so for 0 < b0 < min(eta, 2) such b0, eta and u exist (the density
    step E of the proof)."""
    x, b0, p2, psi, eta = (unknown(t) for t in ("x", "b0", "p2", "psi", "eta"))
    with given(
        p2 > 0,
        b0 > 0,
        psi >= 0,
        x >= b0,
        x + psi <= eta,
        example=[x == 1, b0 == exact("1/2"), p2 == 1, psi == 0, eta == 2],
    ):
        return show(x * p2 >= b0 * p2) and show((x + psi) * p2 <= eta * p2)


@theorem
def the_unconditional_form_e_is_false_for_every_C_e():
    """At the outer-family state e = 3/5 exactly and p -> 0, so for every C_e there is u
    with e = 3/5 > C_e p**2 (take p**2 < 3/(5 C_e)).  Hence e <= C_e p**2 is false with no
    window and no band: the unconditional form does not hold."""
    Ce, p2 = unknown("Ce"), unknown("p2")
    with given(Ce > 0, p2 > 0, 5 * Ce * p2 < 3, example=[Ce == 1, p2 == exact("1/10")]):
        return show(exact("3/5") > Ce * p2)


@theorem
def the_unconditional_family_needs_no_band_and_no_gr_on_wall_step():
    """The state lies OUTSIDE h14's band for small d: x -> xinf(c) > b0 > 0 while the band
    wants x <= 6d with d -> 0.  This is why the r3 family refutes only the unconditional
    form and not h14: its x is O(1), not inside [d, 6d].  (No dynamical estimate is used:
    only the state and the definition of x.)"""
    x, b0, c, d = (unknown(t) for t in ("x", "b0", "c", "d"))
    with given(
        x > b0,
        b0 > 6 * d,
        d > 0,
        c > 0,
        example=[x == 2, b0 == 1, d == exact("1/7"), c == 1],
    ):
        return show(x > 6 * d)


# ============================================================ window geometry, rates, units


@theorem
def the_window_of_seven_axis_units_is_seven_a_to_the_three_halves():
    """W(t) = 7 a(t)**(3/2), so W**2 = 49 a**3.  With a <= 2 (h14's eq (5))
    W**2 = 49 a**3 <= 392 < 400 = 20**2, so W < 20; h14's own J4 sentence ('seven axis
    units is at most 7 * 2**(3/2) < 20 physical units') says the same."""
    a = unknown("a")
    with given(a > 0, a <= 2, example=[a == 1]):
        return show(49 * a**3 <= 392) and show(49 * a**3 < 400)


@theorem
def the_window_of_seven_axis_units_is_below_ten_when_the_axis_is_at_most_one_point_two_six():
    """h311's short form: a <= 1.26 gives W**2 = 49 a**3 <= 98.018424 < 100, so W < 10."""
    a = unknown("a")
    with given(a > 0, a <= exact("126/100"), example=[a == 1]):
        return show(49 * a**3 < 100)


@theorem
def a_one_sided_window_of_twenty_contains_the_window_of_W():
    """[t, t + 20] inside [0, T] and 0 <= W <= 20 give [t, t + W] inside [0, T]: so h14's
    J4 window (20 units) contains a W-window of length W = 7 a**(3/2) < 20."""
    t, T, W = unknown("t"), unknown("T"), unknown("W")
    with given(t >= 0, t + 20 <= T, W >= 0, W <= 20, example=[t == 0, T == 20, W == 7]):
        return show(t + W <= T)


@theorem
def a_prefix_shorter_than_one_window_has_no_window():
    """0 <= t <= T < W: then t + W > T and t - W < 0, so neither side fits: no time of the
    prefix has a one-sided window of length W (the band family has a = 1, W = 7,
    one-sided prefix length pi/2 + 3/5 < 7)."""
    t, T, W = unknown("t"), unknown("T"), unknown("W")
    with given(t >= 0, t <= T, T < W, example=[t == 0, T == 4, W == 7]):
        return show(t + W > T) and show(t - W < 0)


@theorem
def no_window_means_inside_the_open_interval():
    """The no-window set is exactly {t : t > T - W and t < W}; it is empty iff T >= 2 W."""
    t, T, W = unknown("t"), unknown("T"), unknown("W")
    with given(t + W > T, t - W < 0, example=[t == 1, T == 5, W == 7]):
        return show(t > T - W) and show(t < W)


@theorem
def inside_the_open_interval_means_no_window():
    """t > T - W and t < W give t + W > T and t - W < 0 (the converse of the last)."""
    t, T, W = unknown("t"), unknown("T"), unknown("W")
    with given(t > T - W, t < W, example=[t == 5, T == 10, W == 7]):
        return show(t + W > T) and show(t - W < 0)


@theorem
def a_traverse_of_two_windows_has_one_side_free():
    """On a traverse [0, L] with 2 W <= L, a point s with 0 <= s < W still has L - s >= W,
    so at least one side carries a window of length W."""
    s, L, W = unknown("s"), unknown("L"), unknown("W")
    with given(s >= 0, 2 * W <= L, s < W, example=[s == 1, L == 20, W == 7]):
        return show(L - s >= W)


@theorem
def the_kepler_arc_with_r_at_least_one_is_shorter_than_the_window():
    """a = 1, e = 3/5: r = 1 - (3/5) cos E >= 1 iff cos E <= 0, so from apoapsis the pair
    reaches r = 1 after pi/2 + 3/5 < 11/7 + 3/5 < 7 inner units (pi < 22/7).  W = 7, so the
    band family's start has no one-sided window of length W: the window clause bites."""
    return show(pi / 2 + exact("3/5") < 7)


@theorem
def the_rate_of_x_is_order_p_to_the_seventh():
    """rho B' = V . grad Psi (h311 J2'), with |V| <= cv p and |grad Psi| <= cg p**8: then
    |dx/dt| = |rho B'|/p**2 <= cv cg p**7.  Same derivation as h15 section 6, h14's J4."""
    W2, V2, g2, cv, cg, p = (unknown(n) for n in ("W2", "V2", "g2", "cv", "cg", "p"))
    with given(
        p > 0,
        cv > 0,
        cg > 0,
        V2 >= 0,
        g2 >= 0,
        cv**2 * p**2 >= V2,
        g2 <= cg**2 * p**16,
        V2 * g2 >= W2,
        example=[W2 == 1, V2 == 1, g2 == 1, cv == 1, cg == 1, p == 1],
    ):
        return (
            show(V2 * g2 <= cv**2 * cg**2 * p**18)
            and show(cv**2 * cg**2 * p**18 >= W2, using=[V2 * g2 - cv**2 * cg**2 * p**18])
            and show(W2 / p**4 <= (cv * cg) ** 2 * p**14)
        )


# ============================================================ read-only inputs (named)


@theorem
def the_note_95_definitions_are_the_ones_used():
    """DEF: the maps (q,u,Y,V) -> r,R,s,h,eps,B,Psi,L,p,x,Delta,e are the Jacobi definitions of
    note 95 section 1 (read), the same notation h14 (J2) and h311 (Definitions) use."""
    return sorry("DEF: note 95 section 1 definitions of q, Y, s, h, eps, B, Psi, L, p (read)")


@theorem
def every_family_state_is_a_point_of_a_safe_prefix():
    """SAFE: at every family state r = 8/5 > 1 and the other two gaps have square R**2 + 16/25
    > 1, so all gaps exceed 1 and pair 12 is closest with a positive margin; the smooth
    solution exists and by continuity keeps all gaps >= 1 on a small interval through the
    point.  So the point is a point of a safe prefix.  Elementary (local existence and
    continuity); no dynamical estimate."""
    return sorry(
        "SAFE: each family state is a point of a safe prefix (all gaps > 1; local existence "
        "and continuity), not a program step"
    )


@theorem
def h14_carries_the_window_as_hypothesis_J4():
    """H14: h14-inner-eccentricity-band (read in full): its lemma assumes a safe one-sided
    window of 20 note-95 time units (J4) and concludes |b| <= 15 d p**2, via note 89 (3) on
    that window (its step 3)."""
    return sorry(
        "H14: h14's lemma statement includes J4 (20-unit one-sided window); its |b| <= 15 d p**2 "
        "is step 4 from note 89 (3)'s contrapositive on that window (read in full)"
    )


@theorem
def h311_carries_the_window_as_hypothesis_J3():
    """H311: h311-floor-small-eccentricity (read in full): its lemma assumes the window (J3),
    with '7 inner units' = 7 a**(3/2) physical (its section 4), and concludes e <= 50 d p**2."""
    return sorry(
        "H311: h311's lemma statement includes J3 (the window, 7 inner units = 7 a**(3/2)); its "
        "section 4 says so ('7 inner time units (7 a^(3/2) in physical time)'), read; "
        "e <= 50 d p**2 follows from note 89 (3) on that window"
    )


@theorem
def every_leaf_citing_h14_or_h311_was_read():
    """CONSUMERS: every file in three_bodies/leaves that cites h14 or h311 was checked at its
    citations.  The only uses of the eccentricity bound e <= C d p**2 are h15 (section 6),
    h323 (J5 and section 7), h4-k3-twist-umean-chg-table (via note 185 section 2) and
    h4-k4-cnew-map-h33-transfer (through h323); each supplies a window.  h4-k4-cnew-d-uniform-a1
    reads h311 only for p**4 <= d/C.  The r2-g6a-* and r3-k7-* leaves are sources, and the
    h4-k7-clock-* siblings only cite the counterexample or restate the window clause.  No
    unwindowed use of the eccentricity bound was found."""
    return sorry(
        "CONSUMERS: every leaf file citing h14 or h311 was checked at its citations; h15, h323, "
        "h4-k3-twist-umean-chg-table and h4-k4-cnew-map-h33-transfer supply a window, "
        "h4-k4-cnew-d-uniform-a1 reads only p**4 <= d/C, the rest are sources or citations"
    )


@theorem
def a_rational_outer_ratio_exists_below_min_of_eta_and_half_lambda():
    """E (elementary density): for 0 < b0 < min(eta, lambda/2) = min(eta, 2) there is a
    rational c > 1/2 with b0 < xinf(c) = (4c-1)/(2c**2) < eta.  The map c -> (4c-1)/(2c**2)
    is continuous and strictly decreasing on (1/2, infinity) with range (0, 2); pick the real
    c with value the midpoint of (b0, eta) and a rational c near it.  Elementary, a join by
    reading."""
    return sorry(
        "E: a rational c with b0 < (4c-1)/(2c**2) < eta exists (continuity of the decreasing "
        "map on (1/2, inf) with range (0, 2), and density of the rationals)"
    )
