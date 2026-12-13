"""Lemma r2-g8-o-finite-cycle-rule: a finite rule that forces unbounded peaks on a rational start.

The abstract statement and its induction over trips are the hand proof in
r2-g8-o-finite-cycle-rule.md. The flow, the set N and the map F are not modelled here. What is
checked below is the arithmetic of that proof, in exact rational form:

  1. the peaks grow at least like m0 (1 + k (lam - 1)) (Bernoulli, by `repeats`);
  2. the trip times add up to infinity, using the o2 lower bound on a visit;
  3. a bound T0 below 3/2 on the trip time is inconsistent with unbounded peaks (the
     rule must reject it).

Joins by reading (no program checks them):
  - `the_trip_induction`: induction over real states, as t1-invariant-set-induction.md section 3.
  - `the_checker_is_sound`: that a finite certificate for the semantic hypotheses (N1) to (N5)
    of the md implies them. Interval enclosure soundness (leaves a6, a7). Not shown here.
  - The o2 lower bound D >= (3/2) M^(3/2) - 5 S^(3/2) is the o2 leaf with pi >= 3 and
    pi sqrt2 / 2 <= 5/2 (pi < 22/7, sqrt2 < 3/2). The o2 leaf takes note 41's R'' bounds as
    hypothesis, and so does this file. The numerals are a hand join.
Sources: leaves o1, o2, t1-invariant-set-induction, o6 (read, in this repository). Notes 41,
142, 143 are not reopened here.
"""

from chemlean import *

# --- 1. peaks grow at least linearly in k, from a ratio lam > 1 ---------------------------

m, m2 = unknown("m"), unknown("m2")
k = unknown("k", above=-1)  # k >= 0 is enough; the unknown is an index
m0, lam = unknown("m0", above=0), unknown("lam", above=1)


@theorem
def one_step_of_the_bernoulli_bound():
    """m >= m0 (1 + k (lam - 1)) and m2 >= lam m give m2 >= m0 (1 + (k + 1) (lam - 1))."""
    with given(
        m >= m0 * (1 + k * (lam - 1)),
        m2 >= lam * m,
        k >= 0,
        lam > 1,
        m0 > 0,
        example=[m == 2, m0 == 2, k == 0, lam == 2, m2 == 5],
    ):
        return show(m2 >= m0 * (1 + (k + 1) * (lam - 1)))


# --- 2. the times add up to infinity ------------------------------------------------------

t, tau = unknown("t"), unknown("tau")
n = unknown("n")
s, c = unknown("s", above=0), unknown("c", above=0)


@theorem
def the_time_reached_is_a_quadratic_in_the_number_of_trips():
    """If trip n takes at least s n - c, then t_n >= (s/2)(n^2 - n) - c n. Exact step."""
    return repeats(
        [(t, t + tau), (n, n + 1)],
        start=[(t, 0), (n, 0)],
        keeps=[t >= (s / 2) * (n * n - n) - c * n, n >= 0],
        new=[tau],
        each=[tau >= s * n - c],  # o2 lower bound with the Bernoulli peaks, see the md section 3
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


# --- 3. the bound T0 on a trip time cannot be below 3/2 -----------------------------------

w, cS, T0 = unknown("w", above=0), unknown("cS", above=0), unknown("T0")


@theorem
def a_small_T0_forces_a_bounded_number_of_trips():
    """Trip time between (3/2) w - 5 cS and T0 w, with w = M^(3/2) >= M >= m0 (1 + k (lam - 1)).

    If T0 < 3/2 then (3/2 - T0) m0 (lam - 1) k <= 5 cS: k is bounded, but the peaks must grow
    for all k. So an accepted rule has T0 >= 3/2 (in fact T0 >= pi / 2 from o2).
    """
    with given(
        (3 / 2) * w - 5 * cS <= T0 * w,
        T0 < 3 / 2,
        w >= m0 * (1 + k * (lam - 1)),
        k >= 0,
        lam > 1,
        m0 > 0,
        example=[w == 4, cS == 1, T0 == 1, m0 == 1, k == 1, lam == 2],
    ):
        return show((3 / 2 - T0) * m0 * (lam - 1) * k <= 5 * cS)


# --- 4. peak growth from binding contraction (o6, on its two joins) ------------------------

M1, M2, b1, b2, mu = (unknown(x, above=0) for x in ("M1", "M2", "b1", "b2", "mu"))


@theorem
def binding_contraction_gives_peak_growth():
    """b1 M1 <= 1, 4 b2 M2 >= 3 and mu b2 <= b1 give M2 >= (3 mu / 4) M1. So lam = 3 mu / 4 > 1
    when mu > 4/3. The two peak-binding bounds are the o6 leaf (conditional on its J1, J2)."""
    with given(
        b1 * M1 <= 1,
        4 * b2 * M2 >= 3,
        mu * b2 <= b1,
        example=[M1 == 2, b1 == 1 / 2, b2 == 1 / 8, M2 == 8, mu == 4],
    ):
        return show(b2 * (M2 - (3 * mu / 4) * M1) >= 0) and show(M2 >= (3 * mu / 4) * M1)


# --- the open or hand steps ---------------------------------------------------------------


@theorem
def the_trip_induction():
    """Hand proof of the md section 4: induction over the trips on real states."""
    return sorry(
        "hand join: r2-g8-o-finite-cycle-rule.md section 4. Induction on the trip index over"
        " real states with the flow group law, as t1-invariant-set-induction.md section 3"
    )


@theorem
def the_checker_is_sound():
    """A finite certificate (rational boxes, validated enclosures) implies (N1) to (N5)."""
    return sorry(
        "OPEN: soundness of the verifier of (N1) to (N5) for real states, by validated"
        " enclosures (leaves a6, a7). The existence of a box N that passes is a separate leaf"
    )
