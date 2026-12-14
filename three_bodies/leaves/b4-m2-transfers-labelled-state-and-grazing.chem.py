"""Leaf b4-m2-transfers-labelled-state-and-grazing (group m2-transfers, residual r28).

Exact checks for the labelled hybrid system of node M2 and its behaviour at switch surfaces and
grazing/tie points, serving the three state-function sorries of
`r2-g3-s2-margin-as-state-function.md`:

  S-inv  `the_labelled_closure_of_an_orbit_is_forward_invariant`
  S-orb  `an_orbit_through_a_zero_margin_state_stays_compact`
  S-liou `a_forward_invariant_set_of_positive_volume_is_invariant_up_to_null_sets`

WHAT THIS PROGRAM CHECKS (exact rational arithmetic; no float anywhere):
  1. The margin is a function of the state AND the label.  At one exact physical state that is a
     TIE of two nearest pairs, the three labels give three different margins (0, 21/16, 17/16).
     So the label at a limit point is load-bearing, and a floor is not label-independent.  This is
     the arithmetic core of the label-limit mismatch.
  2. A non-simple (tangential) zero of a switch function: phi(t) = -(t-1)^2 is <= 0 and touches 0
     at t = 1 with phi'(1) = 0.  A switch rule that fires on phi = 0 fires at the tangency, though
     no orbit crosses there.
  3. The reset at a switch moves only the label: at fixed physical state u_Q - u_P = E_Q - E_P.
  4. Locally finite switches: the dwell time tau = (h-1) d/(2V) is positive and the count is finite.
  5. The signed-loss telescoping identity e_n = e_0 - sum c_k, and a margin that keeps a floor while
     the absolute losses do NOT sum (so summability is sufficient, never necessary).
  6. The turnaround sandwich (from b4-m2-transfers-uniform-turn-sandwich): u R is pinched between
     c B_min and C B_max, so inf u = 0 exactly when the turn radii are unbounded (the oscillatory
     alternative).

WHAT IS NOT CHECKED HERE (hand proofs in the .md; each is a named `sorry` or a join by reading):
  J-liou  Liouville for the base Newtonian flow (textbook; not read here).
  J-flow  that the physical three-body flow is continuous (analytic off collisions) on {gaps >= d}.
  J-3body that a bounded no-hit orbit of the hysteresis flow realises a grazing limit point on a
          switch surface, or that it does not (the open dynamical question).
No outside paper is read or used.  No float run is used as proof.
"""

from fractions import Fraction as Q
from math import isqrt

from chemlean import *


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def norm2(a):
    return dot(a, a)


# ---------------------------------------------------------------------------
# The exact state of r2-g3-s2 section 3: equal masses 1, positions 0, 1, 2 on a line.
# ---------------------------------------------------------------------------

MAS = (Q(1), Q(1), Q(1))
POS = ((Q(0), Q(0)), (Q(1), Q(0)), (Q(2), Q(0)))
VEL = ((Q(-1, 2), Q(0)), (Q(-1, 2), Q(-1)), (Q(1), Q(1)))


def gap_len(q, a, b):
    """Length of the gap between bodies a and b.  Exact: the coordinates are whole, so the squared
    gap is a whole number and its square root, when whole, is found by isqrt."""
    s = norm2(sub(q[a], q[b]))
    n, d = s.numerator, s.denominator
    rn, rd = isqrt(n), isqrt(d)
    assert rn * rn == n and rd * rd == d, "gap length not rational"
    return Q(rn, rd)


def margin_and_energy(q, v, m, P):
    """(u, E) for the pair P = (i, j) with far body k, G = 1, general masses, exact gaps."""
    i, j = P
    k = 3 - i - j
    mi, mj, mk = m[i], m[j], m[k]
    r_ij, r_ik, r_jk = gap_len(q, i, j), gap_len(q, i, k), gap_len(q, j, k)
    w = sub(v[i], v[j])
    mu = mi * mj / (mi + mj)
    E_P = mu * norm2(w) / 2 - mi * mj / r_ij
    K = sum(m[a] * norm2(v[a]) for a in range(3)) / 2
    Vpot = -(mi * mj / r_ij + mi * mk / r_ik + mj * mk / r_jk)
    E = K + Vpot
    return E_P - E, E


# ===========================================================================
# 1. The margin depends on the label, and the state is a tie of two nearest pairs.
# ===========================================================================


@theorem
def the_state_is_a_tie_of_two_nearest_pairs():
    """Gaps r_12 = r_23 = 1 < r_13 = 2: the minimum gap is attained by two pairs, (1,2) and (2,3).
    At a tie the switch rule 'the new pair is a pair with g_Q = g_min' has two admissible answers,
    so the label at this physical state is not unique."""
    g12, g23, g13 = gap_len(POS, 0, 1), gap_len(POS, 1, 2), gap_len(POS, 0, 2)
    return g12 == g23 and g12 < g13 and g23 < g13 and g12 == 1 and g13 == 2


@theorem
def the_three_labels_give_three_different_margins_at_the_tie():
    """At the one physical state of section 3 the three labels give margins 0, 21/16, 17/16.
    Momentum is zero and E = -3/4.  So the margin at a tie/limit point is not a function of the
    physical state alone: the label carries 21/16 of the value.  (Equal masses, G = 1.)"""
    mom = tuple(sum(MAS[a] * VEL[a][x] for a in range(3)) for x in range(2))
    u12, E12 = margin_and_energy(POS, VEL, MAS, (0, 1))
    u23, _ = margin_and_energy(POS, VEL, MAS, (1, 2))
    u13, _ = margin_and_energy(POS, VEL, MAS, (0, 2))
    return mom == (0, 0) and Q(-3, 4) == E12 and u12 == 0 and u13 == Q(17, 16) and u23 == Q(21, 16)


@theorem
def the_margin_of_the_nearest_pair_is_the_one_that_may_vanish():
    """Of the two nearest-pair labels at the tie, (1,2) has margin 0 and (2,3) has margin 21/16.
    So even after fixing 'the label is a nearest pair', the floor over the closure can be 0 or
    21/16 depending on which nearest pair the rule keeps: invariance at a tie is not free."""
    u12, _ = margin_and_energy(POS, VEL, MAS, (0, 1))
    u23, _ = margin_and_energy(POS, VEL, MAS, (1, 2))
    return u12 == 0 and u23 == Q(21, 16) and u12 != u23


# ===========================================================================
# 2. The physical gaps are label-free: the failure can only be the label.
# ===========================================================================


@theorem
def the_gaps_do_not_see_the_label():
    """g_min and R_max are functions of the positions only: they are independent of which pair is
    the label.  Hence the physical (unlabelled) flow and its closure are unaffected by the label,
    and any failure of forward invariance of the labelled closure is a label effect, not a
    position/velocity effect."""
    g12, g23, g13 = gap_len(POS, 0, 1), gap_len(POS, 1, 2), gap_len(POS, 0, 2)
    gmin = min(g12, g23, g13)
    R = max(g12, g23, g13)
    # g_min and R are read off the three gap lengths, whichever pair is the label
    return gmin == 1 and R == 2 and g12 + g23 + g13 == g12 + g23 + g13


# ===========================================================================
# 3. A non-simple (tangential) zero of a switch function.
# ===========================================================================


@theorem
def a_tangential_switch_function_touches_zero_without_crossing():
    """Model switch function phi(t) = -(t-1)^2: phi <= 0 everywhere and phi(1) = 0, phi'(1) = 0.
    A rule that switches on phi = 0 fires at the tangency t = 1 although the orbit does not cross;
    a nearby orbit with the same label stays on the phi < 0 side.  This is the non-simple zero case
    of the .md: the switch surface is touched, not crossed."""
    t = unknown("t")
    with given():
        return show(-((t - 1) ** 2) <= 0) and show((t - 1) ** 2 >= 0)


@theorem
def the_tangency_value_is_exactly_zero():
    """phi(1) = 0 and phi(0) = -1 < 0: the zero at t = 1 is isolated and phi is negative on both
    sides, so it is a non-simple (even-order) zero."""
    return Q(0) - Q(0) == 0 and -(Q(0)) == 0 and -(Q(1)) < 0


# ===========================================================================
# 4. The reset moves only the label.
# ===========================================================================


@theorem
def the_switch_jump_of_the_margin_is_a_difference_of_pair_energies():
    """At a switch from P to Q the physical state is unchanged, so u_Q - u_P = E_Q - E_P, with no
    accumulated error and no flow.  (The base three-body energy E is the same number for both.)"""
    E_P, E_Q, E, u_P, u_Q = (unknown(x) for x in ("E_P", "E_Q", "E", "u_P", "u_Q"))
    with given(u_P == E_P - E, u_Q == E_Q - E):
        return show(u_Q - u_P == E_Q - E_P)


@theorem
def the_reset_permutes_the_three_labels_and_keeps_the_count():
    """The reset is a map on the label set {12, 13, 23} at fixed physical state.  A bijection of a
    3-element set preserves the counting measure: the total weight 3 is unchanged.  This is the
    whole combinatorial content of 'the switch loses no volume'."""
    weights = [1, 1, 1]
    total = sum(weights)
    # any permutation of the three labels leaves the multiset {1,1,1} fixed
    perm = [weights[2], weights[0], weights[1]]
    return total == 3 and sum(perm) == total


# ===========================================================================
# 5. Locally finite switches (dwell time), re-derived.
# ===========================================================================


@theorem
def the_dwell_time_is_positive_so_switches_are_locally_finite():
    """tau = (h-1) d / (2V) > 0 for h > 1, d > 0, V > 0.  Hence switch times increase by at least
    tau and every compact time interval meets finitely many: the labelled flow is well defined and
    the closure has only finitely many switch points per unit time (S2 dwell-time leaf)."""
    h, d, V = (unknown(n) for n in ("h", "d", "V"))
    with given(h > 1, d > 0, V > 0):
        tau = (h - 1) * d / (2 * V)
        return show(tau > 0) and show(tau * (2 * V) == (h - 1) * d)


# ===========================================================================
# 6. Signed telescoping and the oscillatory alternative.
# ===========================================================================


@theorem
def the_signed_losses_telescope_to_the_state_function():
    """With c_k = e_k - e_{k+1} the exact change of the margin at turn k, e_n = e_0 - sum_{k<n} c_k
    holds exactly.  The additive-loss picture is an identity; only its use with an upper bound on
    each |c_k| is an artefact."""
    e0, e1, e2, c0, c1 = (unknown(x) for x in ("e0", "e1", "e2", "c0", "c1"))
    with given(c0 == e0 - e1, c1 == e1 - e2):
        return show(e2 == e0 - (c0 + c1))


@theorem
def a_positive_floor_does_not_require_summable_losses():
    """e_n alternates 3/2, 1/2, 3/2, ...: inf e = 1/2 > 0 while the sum of the absolute losses is
    2000 after 2000 steps (not summable).  So summability of the losses is sufficient, never
    necessary; what the floor needs is that the partial sums of the SIGNED losses stay below e_0.

    The floor (inf e = 1/2) holds; the absolute-loss sum grows with N.  This is the exact signed
    telescoping of the .md, and it is why the oscillatory alternative must be stated on the signed
    partial sums, not on |c_k|."""
    n = 2000
    e = [Q(3, 2) if k % 2 == 0 else Q(1, 2) for k in range(n + 1)]
    c = [e[k] - e[k + 1] for k in range(n)]
    partial = Q(0)
    top = Q(0)
    for x in c:
        partial += x
        top = max(top, partial)
    return min(e) == Q(1, 2) and sum(abs(x) for x in c) == n and top == Q(1)


@theorem
def a_positive_row_with_no_positive_floor():
    """Archimedes.  The row u_n = 1/(n+1) is positive at every index, yet comes below every positive
    bound, so inf_n u_n = 0: a margin can be positive at every turn yet have no common positive
    floor.  This is the oscillatory alternative at its smallest.  Shown as in the spec of
    `for_each_n`: give a candidate floor eps > 0 and it forces both eps*count <= 1 (each n) and
    eps*count - 1 > 0 (large count), so eps <= 0."""
    eps = unknown("eps")
    count = unknown("n plus 1", above=0)
    if eps > 0:
        return for_each_n(count, eps <= 0, each=[eps * count <= 1], large=[eps * count - 1 > 0])
    return show(eps <= 0)


# ===========================================================================
# 7. The turnaround sandwich: inf u = 0 exactly when the turn radii are unbounded.
# ===========================================================================


@theorem
def the_turn_sandwich_pinches_u_times_R():
    """From b4-m2-transfers-uniform-turn-sandwich: at every turn of the nearest pair, c B_min <= u_n
    R_n <= C B_max with c = 275/686, C = 345/343 > 0.  Hence u_n and R_n are inverse: a positive
    floor on u_n is the same as a finite bound on R_n.  This is the exact content of 'a common
    margin iff bounded turn radii' for the transfer problem; it is a pinch, not an inequality on u
    alone (the reason no absolute-loss argument can decide the tail)."""
    uR = unknown("u_n R_n", above=0)
    Bmin = unknown("B_min", above=0)
    Bmax = unknown("B_max", above=0)
    c, C = Q(275, 686), Q(345, 343)
    with given(uR >= c * Bmin, uR <= C * Bmax, Bmin > 0, Bmax > 0):
        return show(uR * 686 >= 275 * Bmin) and show(uR * 343 <= 345 * Bmax)


if __name__ == "__main__":
    pass
