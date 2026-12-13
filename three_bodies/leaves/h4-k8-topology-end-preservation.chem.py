"""Leaf h4-k8-topology-end-preservation: the order steps only.

The topology is proved in the .md file, in words: that `F~` is a homeomorphism
of `A`, that the two half-cylinder images are closed in `A` and avoid the two
ends, that `[J0, J] x S^1` is compact, and that a compact set has a bounded
`j`-image. chemlean cannot state continuity, compactness, closedness or
homeomorphism, so those steps are words there, not program `sorry`.

Checked here: the real-number inequalities of the two contrapositive steps
(the high end `J' = max(b, s)` with `j(x) > J'`, and the low end
`J' = max(-a, s')` with `j(x) < -J'`), the empty-slab bookkeeping on both ends,
the single-threshold reduction that puts both ends under one `J'`, and the final
side-selection order step. No `sorry`: every claim below is a linear consequence
of its `given` lines.
"""

from chemlean import *


@theorem
def a_point_past_the_high_bound_is_past_b():
    """J' >= b and j(x) > J' give j(x) > b, so x lies in {j >= b}."""
    jx, jp, b = unknown("jx"), unknown("Jp"), unknown("b")
    with given(jp >= b, jx > jp):
        return show(jx > b)


@theorem
def a_point_past_the_high_bound_is_past_the_compact_bound():
    """J' >= s, where s bounds j on F~^{-1}(K), and j(x) > J' give j(x) > s."""
    jx, jp, s = unknown("jx"), unknown("Jp"), unknown("s")
    with given(jp >= s, jx > jp):
        return show(jx > s)


@theorem
def a_point_of_the_compact_preimage_is_not_past_the_high_bound():
    """j(x) <= s <= J' gives j(x) <= J'; the contradiction behind the high end."""
    jx, jp, s = unknown("jx"), unknown("Jp"), unknown("s")
    with given(jx <= s, jp >= s):
        return show(jx <= jp)


@theorem
def an_empty_high_slab_forces_the_levels_in_order():
    """P_+ sits in {j >= J0}; a slab point forces J >= J0, else the slab is empty."""
    j0, j, jj = unknown("J0"), unknown("j"), unknown("J")
    with given(j >= j0, j <= jj):
        return show(jj >= j0)


@theorem
def a_point_below_the_low_bound_is_below_a():
    """J' >= -a and j(x) < -J' give j(x) < a, so x lies in {j <= a}."""
    jx, jp, a = unknown("jx"), unknown("Jp"), unknown("a")
    with given(jp >= -a, jx < -jp):
        return show(jx < a)


@theorem
def a_point_below_the_low_bound_is_below_the_compact_bound():
    """j(x) >= -s' and s' <= J' give j(x) >= -J' (low-end preimage bound)."""
    jx, jp, sp = unknown("jx"), unknown("Jp"), unknown("sp")
    with given(jx >= -sp, sp <= jp):
        return show(jx >= -jp)


@theorem
def a_point_of_the_compact_preimage_is_not_below_the_low_bound():
    """j(x) >= -s' >= -J' when s' <= J'; the contradiction behind the low end."""
    jx, jp, sp = unknown("jx"), unknown("Jp"), unknown("sp")
    with given(jx >= -sp, sp <= jp):
        return show(jx >= -jp)


@theorem
def a_low_slab_point_keeps_the_low_levels_in_order():
    """P_- sits in {j <= J1}; a slab point with j >= -J forces -J <= J1."""
    j, jl, j1 = unknown("j"), unknown("jl"), unknown("j1")
    with given(j >= jl, j <= j1):
        return show(jl <= j1)


@theorem
def one_threshold_serves_the_high_end():
    """J' >= J_hi and j(x) > J' give j(x) > J_hi."""
    jx, jp, jhi = unknown("jx"), unknown("Jp"), unknown("Jhi")
    with given(jp >= jhi, jx > jp):
        return show(jx > jhi)


@theorem
def one_threshold_serves_the_low_end():
    """J' >= J_lo and j(x) < -J' give j(x) < -J_lo."""
    jx, jp, jlo = unknown("jx"), unknown("Jp"), unknown("Jlo")
    with given(jp >= jlo, jx < -jp):
        return show(jx < -jlo)


@theorem
def a_high_side_test_needs_no_step_bound():
    """End preservation selects a side at a high level: j > J and J > c give j > c."""
    j, jj, c = unknown("j"), unknown("J"), unknown("c")
    with given(j > jj, jj > c):
        return show(j > c)


@theorem
def the_high_end_uses_only_the_lower_image_bound():
    """A point past J' >= b lies past b; the image bound enters as `in {j >= J0}`."""
    jx, jp, b, j0 = unknown("jx"), unknown("Jp"), unknown("b"), unknown("J0")
    with given(jp >= b, j0 <= b, jx > jp):
        return show(jx > j0)
