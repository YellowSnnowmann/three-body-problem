"""Lemma o6-peaks-diverge-along-cycle: the peak of a visit is fixed by its binding, M ~ 1/beta.

Units of note 41: G times total mass is 1, so the outer Kepler term is 1 / R. All numbers are
dimensionless. M is the peak radius of a visit (R' = 0 there), j = h^2 the squared outer angular
momentum at the peak, H2 = H^2 the bound of note 41 section 1, S the visit radius, and b the binding

    b = 1 / M - j / (2 M^2),   that is   2 b M^2 = 2 M - j,

the outer Kepler energy at the peak with its sign flipped (note 38 section 1, note 39 section 1).

Joins made by reading (no program here checks them):
- `binding_at_the_peak`: at R' = 0 the outer speed is |h| / M, so -(|V|^2/2 - 1/M) = 1/M - j/(2M^2).
  It is the definition of the binding coordinate, and the scaling to note 39's scaled units is a
  hand join (scaled binding = S times this one). Not shown here.
- `visit_hypotheses`: M >= S, j <= H2 and S > 2 H2 on a visit. These are note 41 section 1 (the
  smallness H^2/S + C/S^2 < 1/2 and |h| < H when the pair is nearest). Not shown here.
Sources: notes 38, 39, 41, 143 (read, in this repository). Nothing outside is used.

What is shown here: from those two joins, 3 / (4 b) <= M <= 1 / b, exact, and the choice of the
binding bound b0 = 3 / (4 T) that forces the peak above any target T.
"""

from chemlean import *

M, b, j, H2, S, T, b0 = (unknown(n, above=0) for n in ("M", "b", "j", "H2", "S", "T", "b0"))


@theorem
def binding_at_the_peak():
    """2 b M^2 = 2 M - j: the binding is the flipped outer Kepler energy at the turn R' = 0.

    The outer speed at a turn is all tangential, |V| = |h| / M, so the energy is j / (2 M^2) - 1 / M.
    Not shown here (definition of the coordinate, scaled units a hand join).
    """
    return sorry("outer energy at a turn of R, and the scaling to note 39's scaled binding")


@theorem
def visit_hypotheses():
    """On a visit: M >= S, j <= H2 and S > 2 H2 (note 41 section 1). Not shown here."""
    return sorry("note 41 section 1: H^2 / S + C / S^2 < 1 / 2 and |h| < H with the pair nearest")


@theorem
def the_binding_is_at_most_one_over_the_peak():
    """b M <= 1, from 2 b M^2 = 2 M - j and j >= 0 (so b M^2 <= M, divide by M)."""
    with given(2 * b * M * M == 2 * M - j):
        return show(b * M * M <= M) and show(b * M <= 1, using=[b * M * M <= M])


@theorem
def the_binding_is_at_least_three_quarters_over_the_peak():
    """b M >= 3 / 4 when j <= H2, M >= S and S > 2 H2: 2 b M^2 = 2 M - j >= 2 M - M / 2.

    j <= H2 < S / 2 <= M / 2, so 2 b M^2 >= 3 M / 2, and dividing by 2 M gives b M >= 3 / 4.
    """
    with given(
        2 * b * M * M == 2 * M - j,
        j <= H2,
        M >= S,
        S > 2 * H2,
        example=[M == 4, S == 4, H2 == 1, j == 1, b == 7 / 32],
    ):
        return show(2 * j <= M) and show(4 * b * M * M >= 3 * M) and show(4 * b * M >= 3, using=[4 * b * M * M >= 3 * M])


@theorem
def a_small_enough_binding_forces_a_high_peak():
    """b < b0 = 3 / (4 T) gives M > T. From 4 b M >= 3 and 4 b0 T = 3: 4 b M >= 4 b0 T > 4 b T."""
    with given(4 * b * M >= 3, 4 * b0 * T == 3, b < b0):
        return show(4 * b * M >= 4 * b0 * T) and show(M > T, using=[4 * b * M > 4 * b * T])


@theorem
def the_whole_lemma():
    """The peak sandwich 3 <= 4 b M and b M <= 1, and the choice b0 = 3 / (4 T), up to the two joins."""
    return (
        the_binding_is_at_most_one_over_the_peak()
        and the_binding_is_at_least_three_quarters_over_the_peak()
        and a_small_enough_binding_forces_a_high_peak()
    )
