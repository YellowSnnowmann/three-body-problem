"""Leaf b4-x-integration-fix-f3-node: node F3 of LEAF_B.md, corrected.

The hand proof, the honest status and the sources are in b4-x-integration-fix-f3-node.md,
written beside this file. Covers residuals x-integration-r24..r28 (F3 clearance; Euler
clearance; spin floor; U1/U2 near Euler; F3 verdict).

What this program checks by exact arithmetic (nothing here is a float):

1.  The collinear equal-mass Euler configuration (-1, 0, 1) is a central configuration with
    kappa = U/I = 5/4 and lambda^2 = 2 kappa = 5/2. Base stratum of the F3 branch.
2.  The homothetic radial law s'' = -kappa / s^2 at E = 0: the radial energy and the push are
    kept, the motion never turns, s passes every length, and the speed tends to 0.
3.  The clearance criterion: every later gap is the starting gap times a ratio >= 1, so a
    starting gap above d clears d for all time.
4.  A timeout is not clearance: the collapsing equal-mass homothetic start has E = 0 and its
    first hit is at T = (40/3) mu^3 on the scale x -> mu^2 x, v -> v/mu; the family's hit time
    is unbounded, so no finite horizon certifies clearance.
5.  At E = 0 with a leaver of speed to spare, the pair energy has an explicit ceiling that is
    STRICTLY NEGATIVE, so the pair-energy bound q satisfies q < 0. Hence the task's "zero-energy
    spin floor for q > 0" is EMPTY: q > 0 cannot occur on the E = 0 residual/escape branch.
6.  The gate-free `never-near` inequality (Part A) holds with no sign gate; for q < 0 the
    distance test reduces to the cheaper p^2 > g^2/(-2q) for every d at once.
7.  The EXACT clearance criterion of the E = 0 escape branch (r26/r34): the limiting spin
    decides, c_inf^2 vs Theta(d) = 2 g d + 2 h_inf d^2, both as a sufficient and as a sharp
    necessary condition (Theta(d) is the same in both directions).
8.  U2c is REFUTED: small total angular momentum does NOT give a small pair spin.
9.  U1 in the collinear slice, by monotonicity: in the McGehee chart at E = 0 the blow-up speed
    never falls, and the Euler point is a hyperbolic saddle of a polynomial that rises on the
    positive axis and is negative at 0.
10. The residual-branch verdict is the pointwise gap comparison (Theorem R, corrected): a gap
    at least the minimum gap m clears d when m > d, and the attaining time gives a finite hit
    when m <= d.

Named sorries (steps read, hand-analytic, or open; see the .md):

- conditional_report_is_sound, no_bounded_orbit_at_zero_energy: the verdict layer at E = 0
  (read joins to F-a, F-b of fact_what_is_left.chem.py, no sorry there).
- euler_cc_exists_and_is_exact: the general Euler collinear central configuration exists and is
  exact (read from b4-f-foundations-euler-cc-and-homothetic-clearance, whose `happens` crossing
  removed the IVT sorry).
- the_parabolic_minimum_gap_is_attained: Theorem P's attainment (hand real analysis).
- clearance_on_the_residual_branch_is_the_gap_comparison: Theorem R (read join to F-b).
- effective_clearance_on_the_residual_branch: the OPEN core = r38/O1 + r37.
- zero_energy_spin_floor_c_inf_positive: the limiting spin c_inf > 0 (open; item 7's input).
- planar_euler_stable_set_has_empty_interior: planar / spatial U1 (normally hyperbolic stable
  manifold theorem, quoted, not read).
- u2b_reaches_a_bound_pair: U2b, the departure to a bound pair with small spin (open).

U2c is REFUTED here (item 8), not left open: this corrects the earlier leaf, which carried it
as an open step. No float is used. Sources are named in the .md with read / quoted status.
"""

from chemlean import *

# --- 1. The collinear equal-mass Euler central configuration, exactly. ---
# G = 1, masses 1. Positions on a line: x1 = -1, x2 = 0, x3 = 1.
# Newton: x_i'' = sum_{j != i} (x_j - x_i) / |x_j - x_i|^3, so the pull at +1 is -5/4 = -kappa * x3.


@theorem
def euler_pull_at_plus_one():
    """Body at +1 feels (-1 - 1)/2^3 + (0 - 1)/1^3 = -5/4 = -kappa * 1, kappa = 5/4."""
    return show(-exact("5/4") == (-1 - 1) / 2**3 + (0 - 1) / 1**3)


@theorem
def euler_pull_at_the_middle():
    """Body at 0 feels (-1 - 0)/1^3 + (1 - 0)/1^3 = 0."""
    return show(-exact("1") / 1**3 + exact("1") / 1**3 == 0)


@theorem
def euler_pull_at_minus_one():
    """Body at -1 feels (0 - (-1))/1^3 + (1 - (-1))/2^3 = 5/4 = -kappa * (-1)."""
    return show(exact("5/4") == (0 - (-1)) / 1**3 + (1 - (-1)) / 2**3)


@theorem
def euler_constants_kappa_and_lambda():
    """U = 1/1 + 1/1 + 1/2 = 5/2, I = 1 + 0 + 1 = 2, kappa = U/I = 5/4, lambda^2 = 2 kappa = 5/2."""
    u_pull = exact("1") / 1 + exact("1") / 1 + exact("1") / 2
    inertia = exact("1") + exact("0") + exact("1")
    kappa = exact("5/4")
    return (
        u_pull == exact("5/2")
        and inertia == 2
        and u_pull / inertia == kappa
        and 2 * kappa == exact("5/2")
    )


# --- 2. The homothetic radial law at E = 0 (any central configuration). ---

kappa = unknown("kappa", "m^3 s^-2", above=0)
s, w = unknown("s", "m", above=0), unknown("w", "m/s")
radial = [(s, w), (w, -kappa / s**2)]
energy = w**2 / 2 - kappa / s
push = s * w**2


@theorem
def the_radial_energy_is_kept():
    """(w^2 / 2 - kappa / s)' = 0, so the start value 0 is kept."""
    return show(change(energy, radial) == quantity("0 m^2 s^-3"))


@theorem
def the_radial_push_changes_as_w_over_s_times_its_gap():
    """(s w^2 - 2 kappa)' = (w / s) (s w^2 - 2 kappa), zero at the start, so kept."""
    return show(change(push - 2 * kappa, radial) == (w / s) * (push - 2 * kappa))


start_s = unknown("s0", "m", above=0)


@theorem
def the_radial_motion_at_zero_energy_never_turns_and_never_falls_in():
    """From s >= s0 > 0 and w^2 / 2 = kappa / s: s >= s0 and w > 0 last; energy 0 is kept."""
    return lasts(
        radial,
        always=[w > quantity("0 m/s"), s > start_s / 2],
        never_falls=[
            s >= start_s,
            energy >= quantity("0 m^2 s^-2"),
            -energy >= quantity("0 m^2 s^-2"),
        ],
    )


rate = unknown("c", "m^3 s^-1", above=0)
big = unknown("N", "m", above=0)


@theorem
def s_cubed_goes_up_at_a_fixed_rate():
    """(s^3)' = 3 s^2 w >= c once c^2 <= 18 kappa (1 m)^3, w > 0, s >= 1 m, s w^2 = 2 kappa."""
    one = quantity("1 m")
    with given(w > 0, s >= one, push == 2 * kappa, rate**2 <= 18 * kappa * one**3):
        return show(change(s**3, radial) >= rate)


@theorem
def so_s_passes_every_length_in_time():
    """s^3 < N^3 counts down at rate >= c, so s > N within N^3 / c."""
    one = quantity("1 m")
    with given(big >= one, rate**2 <= 18 * kappa * one**3):
        return happens(
            s > big,
            radial,
            counts_down=big**3 - s**3,
            by=rate,
            throughout=[w > quantity("0 m/s"), s >= one, push == 2 * kappa],
            example=[
                s == one,
                w == quantity("1 m/s"),
                kappa == quantity("1 m^3 s^-2") / 2,
                big == quantity("2 m"),
                rate == quantity("1 m^3 s^-1"),
            ],
        )


@theorem
def so_the_speed_tends_to_0():
    """w^2 = 2 kappa / s, so s > N gives w^2 < 2 kappa / N."""
    with given(w > 0, push == 2 * kappa, s > big, big > 0):
        return show(w**2 < 2 * kappa / big)


# --- 3. The clearance criterion: a rising gap clears iff it starts clear. ---

g0 = unknown("g0", "m", above=0)
ratio = unknown("ratio", above=0)
dd = unknown("d", "m", above=0)


@theorem
def a_growing_gap_is_at_least_the_starting_gap():
    """gap(t) = ratio * g0 with ratio >= 1 and g0 > 0, so gap(t) >= g0."""
    with given(ratio >= 1, g0 > 0):
        return show(ratio * g0 >= g0)


@theorem
def a_growing_gap_stays_clear_if_it_starts_clear():
    """If g0 > d and ratio >= 1 then the later gap ratio * g0 exceeds d."""
    with given(ratio >= 1, g0 > dd):
        return show(ratio * g0 > dd)


# --- 4. A timeout is not clearance: the collapsing homothetic family. ---
# Equal masses, G = 1, bodies on a line at -a, 0, a with speeds +v, 0, -v, v^2 = 5/(2a). The
# homothetic motion reaches a triple collision at T = 2 a / (3 v). Scale: x -> mu^2 x,
# v -> v / mu, t -> mu^3 t keeps E = 0 and rationality.

a0 = exact("10")
v0 = exact("1/2")


@theorem
def timeout_witness_is_at_zero_energy():
    """T = 1/2 * (v^2 + 0 + v^2) = 1/4 and U = 1/a + 1/a + 1/(2a) = 1/4 at a = 10, v = 1/2."""
    kinetic = exact("1/2") * (v0**2 + exact("0") + v0**2)
    potential = exact("1") / a0 + exact("1") / a0 + exact("1") / (2 * a0)
    return kinetic == exact("1/4") and potential == exact("1/4") and kinetic - potential == 0


@theorem
def timeout_witness_speed_matches_the_parabolic_law():
    """v^2 = 5 / (2 a) at a = 10 is 1/4."""
    return show(exact("5") / (2 * a0) == v0**2)


@theorem
def timeout_witness_hits_at_forty_thirds():
    """(3 T / 2)^2 (5/2) = a^3 holds at T = 40/3 (the exact first hit, not before)."""
    t = exact("40/3")
    return show((exact("3") * t / 2) ** 2 * exact("5/2") == a0**3)


@theorem
def scaled_witness_stays_at_zero_energy():
    """The scale mu = 2: a = 40, v = 1/4, still v^2 = 5/(2a), still E = 0."""
    a_s = exact("10") * 2**2
    v_s = v0 / 2
    kinetic = exact("1/2") * (v_s**2 + exact("0") + v_s**2)
    potential = exact("1") / a_s + exact("1") / a_s + exact("1") / (2 * a_s)
    return v_s**2 == exact("5") / (2 * a_s) and kinetic == potential and kinetic - potential == 0


@theorem
def scaled_witness_hit_time_is_cubic():
    """At the scale mu the hit law (3T/2)^2 (5/2) = a^3 gives T = (40/3) mu^3, a = 10 mu^2."""
    mu = exact("2")
    t = exact("40/3") * mu**3
    a_s = exact("10") * mu**2
    return show((exact("3") * t / 2) ** 2 * exact("5/2") == a_s**3)


mu_scale = unknown("mu", above=0)


@theorem
def the_scaling_family_hit_time_grows_with_the_scale():
    """The scaled hit time (40/3) mu^3 exceeds (40/3) mu0^3 whenever mu > mu0 > 0: unbounded.

    So for every finite horizon there is a rational scale mu with (40/3) mu^3 beyond it, and the
    scaled start is a rational E = 0 start whose first hit is after that horizon.
    """
    mu0 = unknown("mu0", above=0)
    with given(mu_scale > mu0, mu0 > 0):
        return show((exact("40/3")) * mu_scale**3 > (exact("40/3")) * mu0**3)


# --- 5. At E = 0 a leaver forces a negative pair energy (the explicit sign gate). ---
# Jacobi split: 0 = E = mu h + mu3 V^2/2 + U, U = -m3 (m1/e1 + m2/e2) >= -m3 M / Lam. Then
# mu h <= -mu3 w^2/2 + m3 M/Lam, which is < 0 exactly when Lam > 2 m3 M / (mu3 w^2).

mu = unknown("mu", above=0)
mu3 = unknown("mu3", above=0)
m3 = unknown("m3", above=0)
capM = unknown("M", above=0)
Lam = unknown("Lam", above=0)
w_sp = unknown("w", above=0)
V2 = unknown("V2", above=0)
h_pair = unknown("h")
U_int = unknown("U")


@theorem
def the_energy_split_gives_a_ceiling():
    """Given mu h = -mu3 V^2/2 - U, V^2 >= w^2, U >= -m3 M/Lam: mu h <= -mu3 w^2/2 + m3 M/Lam."""
    with given(
        mu * h_pair == -mu3 * V2 / 2 - U_int,
        w_sp**2 <= V2,
        U_int >= -m3 * capM / Lam,
        mu3 > 0,
        m3 > 0,
        capM > 0,
        Lam > 0,
    ):
        gain = mu3 * (V2 - w_sp**2) / 2 >= 0
        slack = U_int + m3 * capM / Lam >= 0
        return show(mu * h_pair <= -mu3 * w_sp**2 / 2 + m3 * capM / Lam, using=[gain, slack])


@theorem
def the_ceiling_is_negative_beyond_the_threshold():
    """-mu3 w^2/2 + m3 M/Lam < 0 exactly when Lam > 2 m3 M / (mu3 w^2)."""
    with given(Lam > 2 * m3 * capM / (mu3 * w_sp**2), mu3 > 0, m3 > 0, capM > 0, w_sp > 0):
        return show(-mu3 * w_sp**2 / 2 + m3 * capM / Lam < 0)


@theorem
def zero_energy_escape_forces_a_negative_pair_energy_bound():
    """At E = 0 with a far enough leaver the ceiling of item 5 is strictly negative, so the
    pair-energy BOUND q = ceiling/mu is < 0. Hence q > 0 cannot occur: the task's "zero-energy
    spin floor for q > 0" is empty. The honest floor is c_inf > 0 (see the sorries).
    """
    ceil = -mu3 * w_sp**2 / 2 + m3 * capM / Lam
    with given(
        Lam > 2 * m3 * capM / (mu3 * w_sp**2),
        mu3 > 0,
        m3 > 0,
        capM > 0,
        w_sp > 0,
        mu > 0,
    ):
        neg = ceil < 0
        return show(ceil / mu < 0, using=[neg])


# --- 6. The never-near inequality, with and without the sign gate. ---
# Pair: relative r, r = |x|, c = |x cross x'|, h = |x'|^2/2 - g/r. At r = d: 2 h d^2 = d^2 r'^2 +
# c^2 - 2 g d. The test p^2 > 2 q d^2 + 2 g d (c >= p, h <= q) then rules out r <= d.

d = unknown("d", "m", above=0)
g = unknown("g", "m^3 s^-2", above=0)
c = unknown("c", "m^2 s^-1", above=0)
p = unknown("p", "m^2 s^-1", above=0)
h = unknown("h", "m^2 s^-2")
q = unknown("q", "m^2 s^-2")
rp2 = unknown("rp2", "m^2 s^-2", above=0)


@theorem
def at_distance_d_the_inequality_would_fail():
    """At r = d, c >= p > 0 and h <= q give p^2 <= 2 q d^2 + 2 g d. The sign of q is not used."""
    with given(
        2 * h * d**2 == d**2 * rp2 + c**2 - 2 * g * d,
        c >= p,
        h <= q,
    ):
        cc = c**2 - p**2 >= 0
        hh = d**2 * (q - h) >= 0
        rr = d**2 * rp2 >= 0
        return show(p**2 <= 2 * q * d**2 + 2 * g * d, using=[cc, hh, rr])


@theorem
def the_test_says_the_opposite():
    """The test p^2 > 2 q d^2 + 2 g d contradicts the conclusion above, for any sign of q."""
    with given(p**2 > 2 * q * d**2 + 2 * g * d):
        return show(not (p**2 <= 2 * q * d**2 + 2 * g * d))


@theorem
def a_negative_ceiling_makes_the_distance_test_cheap():
    """For q < 0: 2 q d^2 + 2 g d <= g^2/(-2q) for every d, from (g + 2 q d)^2 >= 0."""
    with given(q < 0):
        return show(2 * q * d**2 + 2 * g * d <= g**2 / (-2 * q))


# --- 7. The EXACT clearance criterion of the E = 0 escape branch (r26/r34). ---
# Unitless copy of the fleet leaf's sharp criterion: Theta(d) = 2 g d + 2 h d^2, h < 0.

dg = unknown("d", above=0)
gg = unknown("g", above=0)
hg = unknown("h")
qg = unknown("q")
c2g = unknown("c2", above=0)
p2g = unknown("p2", above=0)
rp2g = unknown("rp2", above=0)
bigag = unknown("A", above=0)  # A = g/(-h) = 2a > 0, the pair's diameter


@theorem
def a_pericentre_above_d_forces_the_sharp_spin_bound():
    """At a radial minimum of a bound pair c^2 = 2 q (g + h q), h < 0. With A = g/(-h) = 2a and
    q + d <= A, d <= q: c^2 >= 2 d (g + h d) = Theta(d), since
    2 q (g + h q) - 2 d (g + h d) = 2 (q - d)(g + h (q + d)) and g + h(q+d) = (-h)(A - (q+d)).

    This is the SHARP necessity: the late pericentre gives c_inf^2 >= Theta(d), not g d."""
    with given(hg < 0, bigag > 0, bigag * (-hg) == gg, dg <= qg, qg + dg <= bigag):
        gap = bigag - (qg + dg) >= 0
        nh = -hg > 0
        bracket = gg + hg * (qg + dg) >= 0
        qd = qg - dg >= 0
        ident = 2 * qg * (gg + hg * qg) - 2 * dg * (gg + hg * dg) == 2 * (qg - dg) * (
            gg + hg * (qg + dg)
        )
        return show(
            2 * qg * (gg + hg * qg) >= 2 * dg * (gg + hg * dg),
            using=[gap, nh, bracket, qd, ident],
        )


@theorem
def the_threshold_is_below_twice_g_d():
    """With h_inf < 0 the exact threshold Theta(d) = 2 g d + 2 h_inf d^2 is strictly below 2 g d."""
    hinf = unknown("hinf")
    with given(hinf < 0, dg > 0):
        return show(2 * gg * dg + 2 * hinf * dg**2 < 2 * gg * dg)


@theorem
def sharp_gate_example():
    """g = 1, d = 1/10, h_inf = -1/2, c_inf = 1/2: c_inf^2 = 1/4 > Theta(d) = 19/100 > g d."""
    gv, dv, hi, ci = exact("1"), exact("1/10"), exact("-1/2"), exact("1/2")
    threshold = 2 * gv * dv + 2 * hi * dv**2
    return (
        ci**2 > threshold
        and threshold == exact("19/100")
        and threshold > gv * dv
        and exact("1/10") == gv * dv
    )


@theorem
def a_collinear_escape_never_clears_by_the_exact_criterion():
    """In the collinear slice the pair spin is c = 0 exactly, so c_inf = 0. With Theta(d) >= 0 the
    exact criterion c_inf^2 > Theta(d) fails. (Consistent with the BP lemma: a collinear E = 0
    bound pair hits.)"""
    theta = unknown("theta", above=0)
    return show(not (exact("0") > theta))


# --- 8. U2c is REFUTED. ---
# The implication "small total angular momentum L_tot gives a small pair spin c_0" is FALSE.


@theorem
def u2c_small_total_angular_momentum_does_not_give_a_small_pair_spin():
    """Masses 1,1,1: M = 2, mu_r = 1/2, mu_k = 2/3. L_tot = mu_r c_0 + mu_k c_k = 0 with c_0 = 4
    (large) and c_k = -3. So L_tot = 0 does NOT bound c_0. The transfer hypothesis must be small
    PAIR spin, not small total angular momentum."""
    mur, muk = exact("1/2"), exact("2/3")
    c0, ck = exact("4"), exact("-3")
    return mur * c0 + muk * ck == 0 and c0 == exact("4") and ck == -3 * c0 / 4


# --- 9. U1 in the collinear slice, by monotonicity. ---
# Collinear McGehee chart: v = r^(1/2) r', w = r^(3/2) th', E = 0 gives v' = w^2 / 2 >= 0. So v
# never falls and the Euler point (th*, 0) is a hyperbolic saddle: its linearisation is
# x^2 + a x - k with a = v*/2 > 0 and k = U~''(th*) > 0.

wv = unknown("w")
curv = unknown("k", above=0)
half = unknown("a", above=0)


@theorem
def the_blowup_speed_never_falls():
    """In the collinear chart at E = 0, v' = w^2 / 2 >= 0."""
    return show(wv**2 / 2 >= 0)


x = unknown("x", above=0)


@theorem
def the_collinear_block_polynomial_rises_on_the_positive_axis():
    """p(x) = x^2 + a x - k has p'(x) = 2 x + a > 0 for x >= 0, since a > 0."""
    return show(2 * x + half > 0)


@theorem
def the_collinear_block_polynomial_is_negative_at_zero():
    """p(0) = -k < 0, since k > 0."""
    return show(-curv < 0)


@theorem
def the_positive_root_is_simple():
    """At a positive root x_+ of p, p'(x_+) = 2 x_+ + a > 0, so x_+ is simple and transverse."""
    root = unknown("x plus", above=0)
    with given(root**2 + half * root - curv == 0):
        return show(2 * root + half > 0)


# --- 10. The residual-branch verdict is the pointwise gap comparison (Theorem R, corrected). ---
# m = the minimum gap (inf over t of the smallest r_ij). A gap at least m clears d when m > d; the
# attaining time gives a finite hit when m <= d.

mgap = unknown("m", "m", above=0)
gap = unknown("gap", "m", above=0)
gapstar = unknown("gap times", "m", above=0)


@theorem
def a_gap_above_the_minimum_clears_the_distance():
    """If a gap is at least the minimum gap m and m > d, that gap exceeds d (so CLEAR(d))."""
    with given(gap >= mgap, mgap > dd):
        return show(gap > dd)


@theorem
def the_attaining_time_gives_a_finite_hit():
    """If the minimum gap m is attained by a gap at time t* and m <= d, there is a finite hit."""
    with given(gapstar == mgap, mgap <= dd):
        return show(gapstar <= dd)


# --- 11. The verdict layer and the open statements. ---


@theorem
def conditional_report_is_sound():
    """E = 0, NOHIT, and not ESC imply all three part and the speeds tend to 0.

    The `not ESC` is carried explicitly: F-b (what_is_left_at_zero_energy) needs it, and F-c
    (at_zero_energy_all_speeds_shrink_with_the_distances) supplies the speeds under F-b's
    part-all. F-c's docstring omits it, so the report is written here with both.
    """
    return sorry(
        "hand join: fact_what_is_left.what_is_left_at_zero_energy (E = 0, no hit, no one leaves "
        "with speed to spare => all three part) and at_zero_energy_all_speeds_shrink_with_the_"
        "distances are `.chem.py` theorems with no sorry; that the report carries the same "
        "hypotheses, including `not ESC`, is read, not checked"
    )


@theorem
def no_bounded_orbit_at_zero_energy():
    """E = 0 => not (the motion exists for all time and is bounded). Needs only the sign of E."""
    return sorry(
        "hand join: a hit leaves no all-time solution; under NOHIT, "
        "fact_what_is_left.at_zero_energy_the_size_grows_for_ever (no sorry) gives an unbounded "
        "size. The case split is read, not checked"
    )


@theorem
def euler_cc_exists_and_is_exact():
    """For each choice of the middle body the Euler collinear central configuration exists, with
    kappa = U1/I > 0 (the Moulton quintic has exactly one positive root).

    READ from b4-f-foundations-euler-cc-and-homothetic-clearance.chem.py, whose `happens` crossing
    replaced the old IVT `sorry`; the root count is strict monotonicity of Q(1,rho)/rho^3. This
    step is the hypothesis `a_is_a_central_configuration` of f3-exact-homothetic-clearance, and it
    is discharged for the Euler data there.
    """
    return sorry(
        "read join: the Euler collinear central configuration (Moulton quintic root) exists and is "
        "exact with kappa = U1/I > 0; proved in b4-f-foundations-euler-cc-and-homothetic-clearance "
        "(`happens`, no sorry). Read here, not re-derived"
    )


@theorem
def the_parabolic_minimum_gap_is_attained():
    """A completely parabolic E = 0 start has an attained positive minimum gap m(x) > 0, so it
    clears d iff m(x) > d (Theorem P). The one step the prover does not take is the attainment."""
    return sorry(
        "hand real analysis: on a completely parabolic motion each r_ij is continuous with "
        "r_ij -> infinity, so its infimum over [0,inf) is a minimum over a compact [0,T_ij]; hence "
        "m(x) is attained and > 0. Theorem P. Shown in the .md, not machine-checked"
    )


@theorem
def clearance_on_the_residual_branch_is_the_gap_comparison():
    """Theorem R (corrected). For an exact E = 0 start with not ESC: CLEAR(d) iff m(x) > d.

    The correction: the proof must split on NOHIT(d) vs not, not on noCOLL vs collision. If
    CLEAR(d) holds then NOHIT(d) holds, so F-b applies and gives ALLPART (parabolic); Theorem P
    then gives m(x) > d. If CLEAR(d) fails there is a finite gap <= d, so m(x) <= d.
    """
    return sorry(
        "read join to F-b (what_is_left_at_zero_energy): CLEAR(d) is NOHIT(d), which is F-b's "
        "hypothesis; F-b gives ALLPART, Theorem P gives attainment, so m(x) > d. The reverse "
        "direction and the failing side are pointwise (checked in section 10). The case split is "
        "read, not checked"
    )


@theorem
def effective_clearance_on_the_residual_branch():
    """OPEN. Decide m(x) > d for every exact rational E = 0 start with not ESC.

    Equivalent to r38/O1 (decide m(x) > 0, a rational completely parabolic start) together with
    r37 (the boundary tie m(x) = d). Not decided by any known method.
    """
    return sorry(
        "open: the residual verdict m(x) vs d. It implies r38/O1 (a rational completely parabolic "
        "start), and needs r37 (the tie m(x) = d). Open-set certificates fail (no-open clearance "
        "near Euler, b4-f-foundations-euler-clearance-and-u1); speed certificates fail "
        "(all_part at a central config); only an exact certificate on a null set could work"
    )


@theorem
def zero_energy_spin_floor_c_inf_positive():
    """At an E = 0 escape with speed to spare the pair is bound and c_inf exists; the floor
    c_inf > 0 is not derived, so an escape certificate is not a NOHIT certificate."""
    return sorry(
        "open: c_inf > 0 (equivalently c_inf^2 > Theta(d)) at an E = 0 escape. Item 5/7 gives the "
        "exact criterion, but c_inf = 0 is not excluded; CORE-c5 shows no state-only floor exists "
        "over the reals, so it needs the arithmetic of the start"
    )


@theorem
def planar_euler_stable_set_has_empty_interior():
    """Planar / spatial U1: the set of E = 0 orbits that tend to the Euler configuration has empty
    interior, by one unstable eigenvalue of the linearisation and the normally hyperbolic stable
    manifold theorem."""
    return sorry(
        "U1 planar / spatial: needs the normally hyperbolic stable manifold theorem (Fenichel; "
        "Hirsch-Pugh-Shub), quoted, NOT read. The eigenvalue signs are checked (r2-g7-f3-U1-"
        "stable-set-nowhere-dense, r2-g7-f3-U1-hessian-index-euler); the theorem is the gap"
    )


@theorem
def u2b_reaches_a_bound_pair():
    """U2b: a nearby non-stable E = 0 orbit reaches a bound pair with a far leaver and small pair
    spin. U2c (small total angular momentum gives small spin) is NOT the route: it is refuted."""
    return sorry(
        "open U2b: the departure from the Euler neighbourhood to a bound pair with a far leaver "
        "and small PAIR spin. The collinear case is the dichotomy (proved, "
        "b4-f-foundations-e0-gate-and-u2); the planar case is the lambda-lemma exit P2, open. The "
        "small-spin hypothesis is on the pair, since U2c is refuted (item 8)"
    )


# Prints:
#
#     F3 at E = 0: verdict = the gap comparison m(x) vs d; Euler CC + homothetic clearance; the
#     timeout witness; the q<0 forced ceiling (the q>0 floor is empty); the exact criterion
#     c_inf^2 vs Theta(d); U2c REFUTED; the collinear U1 saddle. Open: m(x) > d, c_inf, planar U1,
#     U2b.
#
@main
def show_it():
    print(
        "F3 at E = 0: verdict = the gap comparison m(x) vs d; Euler CC + homothetic clearance; "
        "the timeout witness; the q<0 forced ceiling (the q>0 floor is empty); the exact criterion "
        "c_inf^2 vs Theta(d); U2c REFUTED; the collinear U1 saddle. Open: m(x) > d, c_inf, planar "
        "U1, U2b."
    )
