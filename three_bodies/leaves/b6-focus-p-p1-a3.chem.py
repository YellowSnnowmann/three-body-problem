"""Scalar and algebraic checks for

    b6-focus-p-p1-a3  --  child P1 of node P (independent attempt 3/3)

The markdown proves the following child of node P: for a rational start in the
class P cell (E < 0, NOHIT(d), no positive-speed escape, size S -> infinity),
there is a fixed bound pair p and a fixed far body k with r_p <= C and
R_k -> infinity, and then a transversal outward crossing of a level R_k = L,
L >= S0, whose full past [0, t_c] is certified by the validated prefix and whose
inner state is in the note-16 compact family (so P2 and P3 can be checked).

The new arithmetic checked here is the *stabilization* of the far body from the
energy and the triangle inequality, and the glue that turns it into a crossing
level and an admissible crossing state.  Everything dynamical is hand-proved in
the markdown; no program checks it.

Every theorem is exact rational / polynomial arithmetic.  There is no `sorry`:
the `given(...)` hypotheses are the hypotheses of the scalar implications, which
is how chemlean reports a conditional implication.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# A.  Stabilization of the far body.  Energy gives one bounded pair at every
#     time; the class-P size then selects a *fixed* pair at late times.
# ---------------------------------------------------------------------------


@theorem
def the_energy_leaves_a_pair_inside_the_bound():
    """With U = a1/r1 + a2/r2 + a3/r3 >= W and all a_i, W > 0, if all three
    distances exceeded C then U < (a1+a2+a3)/C, hence W < (a1+a2+a3)/C and
    C < (a1+a2+a3)/W.  Scalar core of "some pair is bounded by A_sum/W"."""
    a1, a2, a3 = (unknown(name, above=0) for name in ("a1", "a2", "a3"))
    r1, r2, r3, C, W = (unknown(name, above=0) for name in ("r1", "r2", "r3", "C", "W"))
    EX = [a1 == 1, a2 == 1, a3 == 1, r1 == 2, r2 == 2, r3 == 2, C == 1, W == 1]
    with given(
        a1 / r1 + a2 / r2 + a3 / r3 >= W,
        r1 > C,
        r2 > C,
        r3 > C,
        a1 > 0,
        a2 > 0,
        a3 > 0,
        C > 0,
        W > 0,
        example=EX,
    ):
        return show((a1 + a2 + a3) / W > C)


@theorem
def two_small_pairs_leave_the_third_below_twice_the_bound():
    """r12 <= C and r13 <= C with the triangle inequality r23 <= r12 + r13
    give r23 <= 2C: two pairs at or below C put all three bodies in a ball of
    radius 2C."""
    r12, r13, r23, C = (unknown(name, above=0) for name in ("r12", "r13", "r23", "C"))
    EX = [r12 == 1, r13 == 1, r23 == 2, C == 1]
    with given(r12 <= C, r13 <= C, r23 <= r12 + r13, example=EX):
        return show(r23 <= 2 * C)


@theorem
def a_size_above_twice_the_bound_has_at_most_one_small_pair():
    """S > 2C and r23 <= 2C give r23 < S: above size 2C at most one pair can be
    at or below C, so the bounded pair is unique."""
    S, C, r23 = (unknown(name, above=0) for name in ("S", "C", "r23"))
    EX = [S == 3, C == 1, r23 == 2]
    with given(S > 2 * C, r23 <= 2 * C, example=EX):
        return show(r23 < S)


@theorem
def the_receding_distances_stay_within_the_bound_pair():
    """|r13 - r23| <= r12 <= C, r13 >= S and S >= L + C give r23 >= L: the two
    far distances differ by at most the bounded pair and both pass every level."""
    r13, r23, r12, C, S, L = (
        unknown(name, above=0) for name in ("r13", "r23", "r12", "C", "S", "L")
    )
    EX = [r13 == 5, r23 == 5, r12 == 1, C == 1, S == 5, L == 4]
    with given(r23 >= r13 - C, r13 >= S, S >= L + C, example=EX):
        return show(r23 >= L)


@theorem
def the_far_radius_reaches_any_section_level():
    """R_k >= r_ki - C with r_ki >= S and S >= L + C gives R_k >= L: the far
    body's distance to the pair barycentre passes every level."""
    R, rki, C, S, L = (unknown(name, above=0) for name in ("R", "rki", "C", "S", "L"))
    EX = [R == 5, rki == 5, C == 1, S == 5, L == 4]
    with given(rki - C <= R, rki >= S, S >= L + C, example=EX):
        return show(R >= L)


@theorem
def the_level_can_be_chosen_above_the_launch_and_the_section():
    """L >= max(S0, 2C, R0 + 1) gives L >= S0, L >= 2C and L > R0: the crossing
    level is above the effective section, above the stabilization regime and
    above the launch radius."""
    L, S0, C, R0 = (unknown(name, above=0) for name in ("L", "S0", "C", "R0"))
    EX = [L == 5, S0 == 4, C == 2, R0 == 4]
    with given(L >= S0, L >= 2 * C, L >= R0 + 1, example=EX):
        return show(L >= S0) and show(L >= 2 * C) and show(L > R0)


@theorem
def the_two_far_distances_both_pass_the_level():
    """r13 >= S, S >= L + C and |r13 - r23| <= r12 <= C give r23 >= L: on the
    fixed bounded pair both far distances pass every level, so the far body's
    barycentric radius does too (the pair is fixed)."""
    r13, r23, r12, C, S, L = (
        unknown(name, above=0) for name in ("r13", "r23", "r12", "C", "S", "L")
    )
    EX = [r13 == 5, r23 == 5, r12 == 1, C == 1, S == 5, L == 4]
    with given(r23 >= r13 - C, r13 >= S, S >= L + C, example=EX):
        return show(r23 >= L) and show(r13 >= L)


# ---------------------------------------------------------------------------
# B.  The admissible crossing state.  Energy gives r <= a; the spin floor
#     gives the compact inner family.
# ---------------------------------------------------------------------------


@theorem
def the_energy_bound_puts_the_pair_inside_the_radius():
    """eps = T - A/r with T >= 0 and n eps <= -W/2 and A = n kappa > 0 give
    A/r >= W/2, hence r <= 2A/W = a (a1 Lemma A, the radius of note 15)."""
    A, r, kinetic, neps, W, n = (unknown(name) for name in ("A", "r", "T", "n eps", "W", "n"))
    EX = [A == 2, r == 1, kinetic == 0, neps == -2, W == 2, n == 1]
    with (
        given(A > 0, r > 0, kinetic >= 0, neps < 0, W > 0, n > 0, example=EX),
        given(neps == kinetic - A / r, example=EX),
        given(neps <= -W / 2, example=EX),
    ):
        return show(r <= 2 * A / W)


@theorem
def the_compact_energy_band_has_a_data_lower_bound():
    """h >= sigma/n and eps >= -kappa^2/(2h^2) give eps >= -kappa^2 n^2/(2 sigma^2):
    with eps <= -w0 the crossing energy lies in a fixed compact band, so the
    effective threshold S0(eps, sigma) is bounded on the crossing family."""
    kappa, sigma, n, h = (unknown(name, above=0) for name in ("kappa", "sigma", "n", "h"))
    eps = unknown("eps")
    EX = [kappa == 1, sigma == 1, n == 1, h == 2, eps == -1 / 10]
    with given(
        h >= sigma / n,
        eps >= -(kappa**2) / (2 * h**2),
        kappa > 0,
        sigma > 0,
        n > 0,
        example=EX,
    ):
        return show(eps >= -(kappa**2 * n**2) / (2 * sigma**2))


@theorem
def the_crossing_is_admissible_when_the_three_bounds_hold():
    """d <= r <= a, s >= sigma and eps <= -w0 are exactly the compact-family
    conditions at the crossing (note 16 section 1); restated as one implication."""
    r = unknown("r", above=0)
    d, a, s, sigma, w0 = (unknown(name, above=0) for name in ("d", "a", "s", "sigma", "w0"))
    eps = unknown("eps")
    EX = [r == 2, d == 1, a == 3, s == 2, sigma == 1, eps == -1, w0 == 1]
    with given(r >= d, r <= a, s >= sigma, eps <= -w0, example=EX):
        return show(r >= d) and show(r <= a) and show(s >= sigma) and show(eps <= -w0)


@theorem
def a_transversal_outward_crossing_is_certified_by_a_positive_derivative():
    """On a step with R_k >= L and R_k' >= m > 0, the level L is crossed with
    g' = 2 R_k R_k' >= 2 L m > 0: an outward crossing, isolated by the prefix."""
    R, Rp, m, L = (unknown(name, above=0) for name in ("R", "Rp", "m", "L"))
    gp = unknown("gp")
    EX = [R == 5, Rp == 1, m == 1, L == 4, gp == 10]
    with given(R >= L, Rp >= m, gp == 2 * R * Rp, example=EX):
        return show(gp > 0)


@theorem
def the_level_crossing_is_an_outward_crossing():
    """The first upward crossing of the level L has R_k' >= 0; on the certified
    strictly increasing step it is R_k' >= m > 0."""
    Rp, m = unknown("Rp", above=0), unknown("m", above=0)
    EX = [Rp == 1, m == 1]
    with given(Rp >= m, m > 0, example=EX):
        return show(Rp > 0)
