"""Leaf b4-x-integration-zero-energy: F3 clearance at E = 0, exactly.

Serves node F3 of LEAF_B.md (residuals x-integration-r24..r28). The hand proof and the
honest status are in b4-x-integration-zero-energy.md, written beside this file.

What this program checks by exact arithmetic:

1.  The collinear equal-mass Euler configuration (bodies on a line at -1, 0, 1) is a
    central configuration with kappa = 5/4, U = 5/2, I = 2, so lambda^2 = 2 kappa = 5/2.
2.  The homothetic radial law s'' = -kappa / s^2 at E = 0: the energy and the push are kept,
    the motion never turns, and s passes every length while the speed tends to 0.
3.  No non-degenerate equilateral (Lagrange) configuration has rational places: the Witt
    vector P = 2 v - u is orthogonal to u and has |P|^2 = 3, and no rational (y, z) solves
    y^2 + z^2 = 3. So at exact rational data the only possible limit central configuration is
    the collinear (Euler) one.
4.  The collinear McGehee chart: the blow-up speed never falls (v' = w^2 / 2 >= 0), and the
    linearisation at the Euler point, x^2 + a x - k with a, k > 0, rises on the positive axis
    and is negative at 0, so it has exactly one positive root. This is U1 in the collinear
    slice, by monotonicity, with no stable manifold theorem.

Named sorries (steps read, not run; see the .md):

- conditional_report_is_sound, no_bounded_orbit_at_zero_energy: the verdict-semantics layer at
  E = 0. They are the implications F-a, F-b, F-c of fact_what_is_left.chem.py (no sorry),
  whose hypotheses are matched by reading.
- three_is_not_a_sum_of_two_rational_squares: the mod-3 descent for claim 3.
- planar_euler_stable_set_has_empty_interior: planar / spatial U1 (needs the normally
  hyperbolic stable manifold theorem, quoted not read).
- unstable_branch_reaches_a_bound_pair_with_small_spin: the corrected U2 (U2b, U2c).
- collinear_stable_membership_is_a_thin_set_question: membership in the 1-D stable curve from
  the data.
- f3_clearance_of_parabolic_orbits: the open statement of the node.

No float is used. Sources are named in the .md, with read / quoted status.
"""

from chemlean import *

# --- 1. The collinear equal-mass Euler central configuration, exactly. ---
# G = 1, masses 1. Positions on a line: x1 = -1, x2 = 0, x3 = 1.
# Newton: x_i'' = sum_{j != i} (x_j - x_i) / |x_j - x_i|^3.


@theorem
def euler_equal_mass_pull_on_the_body_at_plus_one():
    """Body at +1 feels (x1 - x3)/|x1 - x3|^3 + (x2 - x3)/|x2 - x3|^3 = -5/4 = -kappa * x3."""
    return show(-exact("5/4") == (-1 - 1) / 2**3 + (0 - 1) / 1**3)


@theorem
def euler_equal_mass_pull_on_the_middle_body():
    """Body at 0 feels (x1 - 0)/1^3 + (x3 - 0)/1^3 = 0."""
    return show((-1) / 1**3 + 1 / 1**3 == 0)


@theorem
def euler_equal_mass_pull_on_the_body_at_minus_one():
    """Body at -1 feels (x2 - x1)/1^3 + (x3 - x1)/2^3 = 5/4 = -kappa * x1."""
    return show(exact("5/4") == (0 - (-1)) / 1**3 + (1 - (-1)) / 2**3)


@theorem
def euler_equal_mass_constants():
    """kappa = U / I = (5/2) / 2 = 5/4 and lambda^2 = 2 kappa = 5/2."""
    u_pull = exact("1") / exact("1") + exact("1") / exact("1") + exact("1") / exact("2")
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
    """From s >= s0 > 0, w > 0, w^2 / 2 = kappa / s: s >= s0, w > 0, energy 0 is kept.

    w > 0 lasts because w = 0 would give energy -kappa / s < 0, against energy >= 0.
    """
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


# --- 3. No rational equilateral (Lagrange) configuration exists. ---
# u, v in Q^3 with |u| = |v| = 1 and u.v = 1/2 (a unit equilateral triangle). Then P = 2v - u
# is orthogonal to u and |P|^2 = 3. A rational isometry sends u to e1, so P becomes (0, y, z)
# with y^2 + z^2 = 3, rational.

u1, u2, u3 = (unknown(n) for n in ("u1", "u2", "u3"))
v1, v2, v3 = (unknown(n) for n in ("v1", "v2", "v3"))

norm_u2 = u1**2 + u2**2 + u3**2
norm_v2 = v1**2 + v2**2 + v3**2
dot_uv = u1 * v1 + u2 * v2 + u3 * v3
P = (2 * v1 - u1, 2 * v2 - u2, 2 * v3 - u3)
dot_Pu = P[0] * u1 + P[1] * u2 + P[2] * u3
norm_P2 = P[0] ** 2 + P[1] ** 2 + P[2] ** 2


@theorem
def the_witt_vector_is_orthogonal_to_u():
    """P = 2 v - u has P . u = 2 (u.v) - |u|^2, an identity in the coordinates."""
    return show(dot_Pu == 2 * dot_uv - norm_u2)


@theorem
def the_witt_vector_has_norm_squared_three():
    """|P|^2 = 4 |v|^2 - 4 (u.v) + |u|^2, an identity in the coordinates."""
    return show(norm_P2 == 4 * norm_v2 - 4 * dot_uv + norm_u2)


@theorem
def witt_vector_norms_are_three_on_the_unit_sphere():
    """Substituting |u|^2 = |v|^2 = 1 and u.v = 1/2: the orthogonal complement has squared
    norm 4 (1) - 4 (1/2) + 1 = 3. With P . u = 0 this is |P|^2 = 3."""
    return show(4 * exact("1") - 4 * exact("1/2") + exact("1") == 3)


@theorem
def squares_mod_three_are_zero_or_one():
    """Every square is 0 or 1 mod 3, so a^2 + b^2 = 0 mod 3 forces a = b = 0 mod 3."""
    return all((r * r) % 3 in (0, 1) for r in (0, 1, 2))


@theorem
def three_is_not_a_sum_of_two_rational_squares():
    """No rationals y, z solve y^2 + z^2 = 3.

    Clear denominators: whole a, b, c with c > 0 and a^2 + b^2 = 3 c^2, c least. Mod 3,
    a = b = 0 (mod 3), so 9 | 3 c^2, so 3 | c, giving a smaller solution. Contradiction.
    """
    return sorry(
        "infinite descent on a^2 + b^2 = 3 c^2: no least c > 0. Squares mod 3 (checked "
        "above) plus 3 | a, 3 | b then 3 | c. Standard; not machine-checked here"
    )


# --- 4. U1 in the collinear slice, by monotonicity. ---
# Collinear McGehee chart (derived in r2-g7-f3-U2-unstable-branch-near-binary section 2):
# with v = r^(1/2) r', w = r^(3/2) th', and E = 0, v' = w^2 / 2 >= 0. So v never falls and
# the Euler point (th*, 0) is a hyperbolic saddle: its linearisation is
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


# --- 5. A timeout is never clearance: an exact E = 0 start that hits late. ---
# Equal masses, G = 1, bodies on a line at -a, 0, a with speeds +v, 0, -v, where v^2 = 5/(2a).
# The homothetic motion reaches a triple collision at T = (2/3) a^(3/2) / v.

a0 = exact("10")
v0 = exact("1/2")


@theorem
def timeout_witness_is_at_zero_energy():
    """T = 1/4, U = 1/a + 1/a + 1/(2a) = 1/4 at a = 10."""
    kinetic = exact("1/2") * (v0**2 + exact("0") + v0**2)
    potential = exact("1") / a0 + exact("1") / a0 + exact("1") / (2 * a0)
    return kinetic == exact("1/4") and potential == exact("1/4") and kinetic - potential == 0


@theorem
def timeout_witness_speed_matches_the_parabolic_law():
    """v^2 = 5 / (2 a) at a = 10 is 1/4."""
    return show(exact("5") / (2 * a0) == v0**2)


@theorem
def timeout_witness_hits_at_forty_thirds():
    """(3 T / 2)^2 (5/2) = a^3 holds at T = 40/3."""
    t = exact("40/3")
    return show((exact("3") * t / 2) ** 2 * exact("5/2") == a0**3)


# --- 6. The verdict-semantics layer and the open statements. ---


@theorem
def conditional_report_is_sound():
    """E = 0, NOHIT, no escape with speed to spare => all three part and the speeds tend to 0."""
    return sorry(
        "hand join: fact_what_is_left.what_is_left_at_zero_energy and "
        "at_zero_energy_all_speeds_shrink_with_the_distances are `.chem.py` theorems with no "
        "sorry; that the report's hypotheses are their hypotheses is read, not checked"
    )


@theorem
def no_bounded_orbit_at_zero_energy():
    """E = 0 => not (all-time solution and bounded). Needs only NOHIT, then the size grows."""
    return sorry(
        "hand join: fact_what_is_left.at_zero_energy_the_size_grows_for_ever (no sorry) gives "
        "size unbounded under NOHIT; a hit leaves no all-time solution; the case split is read"
    )


@theorem
def planar_euler_stable_set_has_empty_interior():
    """Planar / spatial U1: the set of E = 0 orbits that tend to the Euler configuration has
    empty interior, by one unstable eigenvalue of the linearisation and the normally hyperbolic
    stable manifold theorem."""
    return sorry(
        "U1 planar / spatial: needs the normally hyperbolic stable manifold theorem (Fenichel; "
        "Hirsch-Pugh-Shub), quoted, NOT read. The eigenvalue signs are checked in "
        "r2-g7-f3-U1-stable-set-nowhere-dense; the theorem is the gap"
    )


@theorem
def unstable_branch_reaches_a_bound_pair_with_small_spin():
    """Corrected U2 (U2b, U2c): near the Euler point, a non-stable orbit leaves it and reaches a
    bound pair with small spin, so a pair comes within d; the large-V and unstable-branch cases
    are covered."""
    return sorry(
        "U2b (departure of nearby non-stable orbits) and U2c (small total angular momentum gives "
        "a small pair spin) are open. The transfer from a bound pair with small spin to NEAR(d) "
        "is proved in r2-g7-f3-U2-small-spin-tidal-transfer (conditional on J1-J8)"
    )


@theorem
def collinear_stable_membership_is_a_thin_set_question():
    """Even in the collinear slice, the stable curve W^s(e*) is a single 1-D immersed curve, and
    deciding whether a given rational state lies on it is the thin-set / rational-points problem."""
    return sorry(
        "membership in W^s(e*) from the data: the curve is 1-D in the 2-D (th, w) chart; rational "
        "points on thin sets are exactly the open core c4 / Herman question, not settled here"
    )


@theorem
def f3_clearance_of_parabolic_orbits():
    """OPEN. E = 0, no hit unknown, no escape with speed to spare, not homothetic: decide NOHIT."""
    return sorry(
        "open: a finite certificate of NOHIT (or of a hit) for every exact E = 0 start with no "
        "positive-speed escape. Reduces to planar U1 + U2b + U2c (above) on the open certificates, "
        "and to the thin-set membership above on exact certificates. Not covered by "
        "what_is_left_is_open, which lists kinds for E < 0 and does not ask for clearance"
    )


@main
def show_it():
    print(
        "F3 at E = 0: Euler equal-mass central configuration, the homothetic radial law, the "
        "no-rational-equilateral (Witt) reduction, the collinear U1 signs, and the timeout "
        "witness are checked by exact arithmetic; the verdict layer and the open pieces are "
        "named sorries"
    )
