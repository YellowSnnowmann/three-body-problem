"""Lemma b4-o-oscillatory-real-peak-assembly: O1/O2/O3 assembly from the matched-limit construction.

The mechanism, the orbit and the map F are the hand proof in
b4-o-oscillatory-real-peak-assembly.md. What is checked below is the arithmetic of that
proof, in exact rational form:

  1. the peak/binding sandwich 3 / (4 b) <= M <= 1 / b (the o6 leaf, conditional on its J1, J2);
  2. a binding contraction b(Fy) <= b(y) / mu with mu > 4/3 gives peak growth by
     lambda = 3 mu / 4 > 1;
  3. the peaks grow at least geometrically, M_k >= M_0 lambda^k (`repeats`);
  4. such a row has no finite upper bound (`for_each_n`, Archimedes);
  5. a trip lasts at least the o2 lower bound D >= (pi/2) M^(3/2) - 2 C0, and its rational
     surrogate D >= (3/2) M^(3/2) - 5 S^(3/2);
  6. the passing times add up to infinity (`repeats`, then the quadratic bound).

Joins made by reading, checked by no program here (each is a named `sorry` where it is used):
  - `the_binding_at_the_peak`: at R' = 0 the outer speed is |h| / M, so the binding is the flipped
    outer Kepler energy 1 / M - j / (2 M^2); the scaling to note 39's scaled units is a hand join.
  - `the_visit_hypotheses`: note 41 section 1 (M >= S, j <= H2, S > 2 H2 with the pair nearest).
  - `the_matched_limit_orbit`: note 143 sections 3, 4 and 7 give one real orbit making the trips
    with bindings in the prescribed intervals and returning to R = S (a real join, not shown).
  - `the_o2_visit_bound`: the duration bound of the o2 leaf, with c1 = pi/4 and
    C0 = (pi sqrt2 / 2) S^(3/2).
  - `the_flow_and_group_law`: the flow exists and composes on the safe level (t1 join 3).
Sources: leaves o1, o2, o6, r2-g8-o-finite-cycle-rule, b4-o-oscillatory-real-diagonal,
b4-o-oscillatory-real-notes143 (read, in this repository). Notes 38, 39, 41, 142, 143 read.
Nothing outside is used.
"""

from chemlean import *

# --- 1. the peak / binding sandwich (the o6 leaf, on its J1, J2) ---------------------------

M, b, j, H2, S = (unknown(n, above=0) for n in ("M", "b", "j", "H2", "S"))


@theorem
def the_binding_at_the_peak():
    """2 b M^2 = 2 M - j: the binding is the flipped outer Kepler energy at the turn R' = 0.

    At a turn the outer speed is all tangential, |V| = |h| / M, so the outer energy is
    j / (2 M^2) - 1 / M. The definition and the scaling to note 39's scaled binding are a
    hand join, read from o6 and note 39. Not shown here.
    """
    return sorry("outer energy at a turn of R, and the scaling to note 39's scaled binding")


@theorem
def the_visit_hypotheses():
    """On a visit: M >= S, j <= H2 and S > 2 H2 (note 41 section 1). Not shown here."""
    return sorry("note 41 section 1: H^2 / S + C / S^2 < 1 / 2 and |h| < H with the pair nearest")


@theorem
def the_peak_is_at_least_three_quarters_over_the_binding():
    """b M >= 3 / 4 when j <= H2, M >= S and S > 2 H2: 2 b M^2 = 2 M - j >= 2 M - M / 2.

    j <= H2 < S / 2 <= M / 2, so 2 b M^2 >= 3 M / 2, and dividing by 2 M gives b M >= 3 / 4.
    With b > 0 this is M >= 3 / (4 b): the peak is at least three quarters over the binding.
    """
    with given(
        2 * b * M * M == 2 * M - j,
        j <= H2,
        M >= S,
        S > 2 * H2,
        example=[M == 4, S == 4, H2 == 1, j == 1, b == 7 / 32],
    ):
        return (
            show(2 * j <= M)
            and show(4 * b * M * M >= 3 * M)
            and show(4 * b * M >= 3, using=[4 * b * M * M >= 3 * M])
        )


@theorem
def the_peak_is_at_least_three_quarters_over_the_binding_bound():
    """b < b0 and 4 b M >= 3 give M > 3 / (4 b0): 4 b0 M > 4 b M >= 3, so 4 b0 M > 3."""
    b0 = unknown("b0", above=0)
    with given(
        4 * b * M >= 3,
        b < b0,
        b0 > 0,
        example=[b == 1 / 2, b0 == 1, M == 2],
    ):
        return show(4 * b0 * M > 3) and show(3 / (4 * b0) < M)


# --- 2. a binding contraction gives peak growth (r2-g8-o section 6) ------------------------

M1, M2, b1, b2, mu = (unknown(x, above=0) for x in ("M1", "M2", "b1", "b2", "mu"))
lam = unknown("lam", above=1)
M0 = unknown("M0", above=0)


@theorem
def binding_contraction_gives_peak_growth():
    """b1 M1 <= 1, 4 b2 M2 >= 3 and mu b2 <= b1 give M2 >= (3 mu / 4) M1.

    So lambda = 3 mu / 4 > 1 when mu > 4 / 3. The two peak-binding bounds are the o6 leaf
    (conditional on its J1, J2). This is r2-g8-o-finite-cycle-rule section 6.
    """
    with given(
        b1 * M1 <= 1,
        4 * b2 * M2 >= 3,
        mu * b2 <= b1,
        example=[M1 == 2, b1 == 1 / 2, b2 == 1 / 8, M2 == 8, mu == 4],
    ):
        return show(b2 * (M2 - (3 * mu / 4) * M1) >= 0) and show((3 * mu / 4) * M1 <= M2)


@theorem
def a_contraction_rate_above_four_thirds_gives_a_rate_above_one():
    """mu > 4 / 3 gives lambda = 3 mu / 4 > 1. Exact."""
    with given(mu > 4 / 3, lam == 3 * mu / 4, example=[mu == 2, lam == 3 / 2]):
        return show(lam > 1)


@theorem
def one_step_of_the_bernoulli_bound():
    """M >= M0 (1 + k (lam - 1)), M2 >= lam M, k >= 0, lam > 1 give M2 >= M0 (1 + (k+1)(lam-1)).

    The Bernoulli step of r2-g8-o-finite-cycle-rule section 4.
    """
    k = unknown("k", above=-1)
    with given(
        M0 * (1 + k * (lam - 1)) <= M,
        lam * M <= M2,
        k >= 0,
        lam > 1,
        M0 > 0,
        example=[M == 2, M0 == 2, k == 0, lam == 2, M2 == 5],
    ):
        return show(M0 * (1 + (k + 1) * (lam - 1)) <= M2)


# --- 3. the peaks grow at least geometrically ----------------------------------------------

Mk, P = unknown("M", above=0), unknown("P", above=0)


@theorem
def the_peaks_grow_at_least_geometrically():
    """From M_{k+1} >= lam M_k (lam > 1) and P_{k+1} = lam P_k, P_0 = 1: M_k >= M_0 P_k = M_0 lam^k.

    `repeats` over the pair (M, P) keeps M >= M_0 P. Start: M_0 >= M_0 * 1. Step: lam M >= lam M_0 P
    = M_0 (lam P). So the peak after k trips is at least M_0 lam^k. Exact.
    """
    return repeats(
        [(Mk, lam * Mk), (P, lam * P)],
        start=[(Mk, M0), (P, 1)],
        keeps=[Mk >= M0 * P, P >= 1],
        example=[M0 == 2, lam == 2, Mk == 2, P == 1],
    )


# --- 4. such a row has no finite upper bound (Archimedes) ----------------------------------

count = unknown("lam^k", above=0)
bound = unknown("B")
G = unknown("G")  # a positive peak scale, G = M_0


@theorem
def no_finite_bound_holds_on_the_peaks():
    """G > 0 and peaks G lam^k: if G lam^k <= B for every k, then G <= 0.

    With G > 0 that is a contradiction, so no finite B bounds the peaks (Archimedes).
    `for_each_n` with count = lam^k: claim G <= 0, each G * count <= B, large G * count - 2 B >= 0.
    """
    if G > 0:
        return for_each_n(
            count,
            G <= 0,
            each=[G * count <= bound],
            large=[G * count - 2 * bound >= 0],
            example=[G == 1, count == 2, bound == 4],
        )
    return show(G <= 0)


# --- 5. a trip lasts at least the o2 lower bound -------------------------------------------

D, c1, C0 = unknown("D", above=0), unknown("c1", above=0), unknown("C0", above=0)
W = unknown("W", above=0)  # W = M^(3/2)
S3 = unknown("S3", above=0)  # S3 = S^(3/2)


@theorem
def a_trip_lasts_at_least_the_o2_lower_bound():
    """D >= 2 c1 M^(3/2) - 2 C0 with c1 = pi/4 and C0 = (pi sqrt2 / 2) S^(3/2), from the o2 leaf.

    This is o2 item 2, hypothesis H its R'' bound. Not shown here; the constants are a hand join.
    """
    return sorry(
        "o2 leaf item 2: the duration of a visit, with c1 = pi/4 and C0 = (pi sqrt2/2) S^(3/2)"
    )


@theorem
def the_o2_bound_with_rational_surrogates():
    """With c1 >= 3/4 and C0 <= (5/2) S3: D >= (3/2) W - 5 S3.

    pi / 2 >= 3 / 2 (Archimedes) and 2 C0 = pi sqrt2 S^(3/2) <= 5 S^(3/2) = 5 S3 (pi < 22/7,
    sqrt2 < 3/2). Exact comparison of the surrogates.
    """
    with given(
        2 * c1 * W - 2 * C0 <= D,
        c1 >= 3 / 4,
        C0 <= (5 / 2) * S3,
        W >= 0,
        S3 >= 0,
        example=[c1 == 3 / 4, C0 == 1, W == 4, S3 == 1, D == 8],
    ):
        return show(D >= (3 / 2) * W - 5 * S3)


# --- 6. the passing times add up to infinity -----------------------------------------------

t, tau = unknown("t"), unknown("tau")
n = unknown("n")
s, c = unknown("s", above=0), unknown("c", above=0)


@theorem
def the_time_reached_is_a_quadratic_in_the_number_of_trips():
    """If trip n takes at least s n - c, then t_n >= (s/2)(n^2 - n) - c n. Exact step.

    This is r2-g8-o-finite-cycle-rule `the_time_reached_is_a_quadratic_in_the_number_of_trips`.
    """
    return repeats(
        [(t, t + tau), (n, n + 1)],
        start=[(t, 0), (n, 0)],
        keeps=[t >= (s / 2) * (n * n - n) - c * n, n >= 0],
        new=[tau],
        each=[tau >= s * n - c],
    )


@theorem
def the_time_exceeds_any_bound_after_enough_trips():
    """With s (n - 1) >= 2 (c + 1) and n >= 1: t_n >= n. So t_n -> infinity."""
    with given(
        t >= (s / 2) * (n * n - n) - c * n,
        s * (n - 1) >= 2 * (c + 1),
        n >= 1,
        s > 0,
        c > 0,
        example=[s == 2, c == 1, n == 5, t == 30],
    ):
        return show(t >= n)


# --- the open / joined steps ---------------------------------------------------------------


@theorem
def the_matched_limit_orbit():
    """Note 143 sections 3, 4 and 7: one real orbit making the trips with bindings in the
    prescribed intervals, returning to R = S. Real join, not a chemlean step."""
    return sorry(
        "note 143 sections 3-4 and 7: the diagonal fixed-point construction of one real orbit"
        " realizing the binding intervals I_i inside (0, b_i) and returning to R = S"
    )


@theorem
def the_flow_and_group_law():
    """The flow exists on the safe level and composes.

    This is t1 join 3 (`only_a_collision_can_end_the_motion`).
    """
    return sorry("t1 join 3: flow group law on the safe level")


@theorem
def the_whole_assembly():
    """The O1/O2/O3 assembly, up to the read joins and the o6/o2 inputs."""
    return (
        the_peak_is_at_least_three_quarters_over_the_binding()
        and binding_contraction_gives_peak_growth()
        and a_contraction_rate_above_four_thirds_gives_a_rate_above_one()
        and one_step_of_the_bernoulli_bound()
        and the_peaks_grow_at_least_geometrically()
        and no_finite_bound_holds_on_the_peaks()
        and the_o2_bound_with_rational_surrogates()
        and the_time_reached_is_a_quadratic_in_the_number_of_trips()
        and the_time_exceeds_any_bound_after_enough_trips()
    )


# Prints:
#
#     O1/O2/O3 peak assembly: 3/(4 b) <= M <= 1/b;
#     contraction mu > 4/3 gives lambda = 3 mu / 4 > 1;
#     peaks grow geometrically and beat every bound; durations >= (pi/2) M^(3/2) - 2 C0;
#     passing times add up to infinity. Up to the read joins (note 143, o2, o6, t1).
#
@main
def peak_assembly():
    print("O1/O2/O3 peak assembly: 3/(4 b) <= M <= 1/b;")
    print("contraction mu > 4/3 gives lambda = 3 mu / 4 > 1;")
    print("peaks grow geometrically and beat every bound; durations >= (pi/2) M^(3/2) - 2 C0;")
    print("passing times add up to infinity. Up to the read joins (note 143, o2, o6, t1).")
