"""Leaf b4-s2-tail-next-launch-id: the pair identity at the next launch, reduced to the validated
return enclosure. Node S2 of LEAF_B.md. Residual ids s2-tail-r18 (ID pair identity), s2-tail-r19
(L2 admission), s2-tail-r20 (L3 chain), s2-tail-r41 (m1o re-entry floor).

The lemma asks: from a validated enclosure, decide the unique nearest pair at the NEXT outward
crossing of R = S after a launch of pair L, output M1 / M2, and it claims the pair is decided unless
r_L equals the smallest other gap.

The previous attempt (see the md) split this into P (routing at the re-entry crossing, proved) and N
(a named sorry: "the pair at the next launch is not decided by any finite test on the enclosure;
it is the S2 conclusion"). This round does NOT discharge N. It records what is proved and what is
still read:

  * IF a validated enclosure lands at the NEXT outward crossing, it is the L1 return enclosure
    (r2-g4-ledger-L1/L3): a tube from a launch box B_0 to a box B_1 at t_1, with no outward crossing
    in (t_0, t_1). Then B_1 contains z_1 and t_1 is the lemma's instant.
  * Routing on such a B_1 (the `route` of r2-g4-ledger-L4, re-proved here on its scalar core) is
    sound, total, and complete off the exit tie set.
  * But that the validated enclosure the ID obligation holds IS L1's exit box B_1 (rather than the
    box at the launch or the re-entry) is join J6, a READING this program does not check. So the
    next-launch pair identity is REDUCED to L1 plus J6, not discharged. The previous `sorry`
    next_launch_pair_is_the_s2_conclusion is restored below to stand for exactly this unproved
    identification, in agreement with the two sibling leaves.

The single-instant reading (a box at the re-entry C, no tube) cannot avoid L1: the next-launch state
is Phi(z_C) with Phi the compact phase map, and Phi is not the identity (R' is < 0 at C and > 0 at
the next outward crossing), so a box of width w does not pin Phi(z_C). But that only rules out the
single-instant reading; it does not show the obligation holds the tube box. That remains J6.

Also recorded here: the M1 interface (route = M1 is exactly node M1's "same inner pair on two
consecutive launches", conditional on the same inputs); the exit tie set (codim 1, realized at an
exact rational state); and that a rational start with an M1 launch margin has no persistent
route-failure tie, for the launch-margin reason and NOT from the equilateral algebra.

Joins made by reading, checked by no program (the md lists these too):

- J1. One Cartesian component stands for the vector; the three-gap sums are read from the scalar
  facts. Textbook, read.
- J2. R' < 0 at an inward re-entry and R' > 0 at an outward crossing: the sign of the section
  derivative. Read (r2-g3-s2-inertia-section, s2-transversal-exit-section).
- J3. `route`, `_gap2`, `_sq` and the scalar search are read against the proved interval cases
  (difference / square / sum interval containment), as in r2-g4-ledger-L4-reentry-pair-identity-
  handoff. No program checks that the code matches the cases. Read.
- J4. The `given` hypotheses in each theorem are read from the physical claims they stand for
  (squared gaps live in their intervals; the true slack is positive; the chain time is a sum of
  trips). Read.
- J5. No rational configuration is exactly equilateral: the equilateral shape needs sqrt 3. The
  algebra (x = 1/2, y^2 = 3/4) is checked below; the number-theory step sqrt 3 not in Q is textbook,
  read from memory. It is NOT used here for any route conclusion (see J6 and the section-C comment).
- J6. That the ID obligation's validated enclosure IS L1's exit box B_1 at the NEXT outward
  crossing is a READING, not a program check. L1's word (r2-g4-ledger-L3 section 1) supplies a box
  at t_1, but nothing here proves the enclosure the ID obligation holds is that one. This is the
  gap named by the sorry next_launch_pair_is_the_s2_conclusion below; the sibling leaves route at
  the re-entry box and keep it open.

No outside paper was read. No float run is used as proof.
"""

from fractions import Fraction

from chemlean import *

# ==================================================== A. the label-free pair identity

# A hysteresis switch renames the three gaps but does not change the three numbers, so the nearest
# pair radius is label-free and a switch cannot jump it. The pair identity is therefore a statement
# about a continuous function, at whichever crossing it is read.

g1, g2, g3 = [unknown(n) for n in ("g1", "g2", "g3")]


@theorem
def a_switch_relabelling_leaves_the_nearest_gap_unchanged():
    """A switch permutes the labels of the three gaps: the multiset is the same, so min does not
    move. This is the label-free envelope of r2-g3-s2-inertia-section and L4."""
    return show(min(g1, min(g2, g3)) == min(g2, min(g1, g3)))


# ======================================== B. the finite routing, sound at any crossing

# B is a box of rational intervals for the three positions. For a pair p, the exact rational map of
# L4 sections 2 and 7 gives a squared-gap interval [L_p, U_p] that contains the true r_p^2, with no
# square root taken. `route(B, L)` reads only these intervals. The three tests are instant-free: the
# same tests decide the pair at the re-entry (this leaf's part P, and L4) and at the L1 exit box
# (part G below), because they read only the state at the crossing.

rL2, LL, UL = [unknown(n) for n in ("rL2", "LL", "UL")]
ro1_2, Lo1, Uo1 = [unknown(n) for n in ("ro1_2", "Lo1", "Uo1")]
ro2_2, Lo2, Uo2 = [unknown(n) for n in ("ro2_2", "Lo2", "Uo2")]
m = unknown("m")


@theorem
def the_strict_test_is_sound():
    """The true squared gaps lie in their intervals and the launch pair L is below both other pairs
    by the margin m > 0 (U_L + m <= L_o): then r_L^2 + m <= r_o^2 for both, so L is strictly
    nearest, with a rational squared margin. M1 is sound for every box, at any crossing."""
    with given(rL2 <= UL, Lo1 <= ro1_2, Lo2 <= ro2_2, m > 0, UL + m <= Lo1, UL + m <= Lo2):
        return show(rL2 + m <= ro1_2) and show(rL2 + m <= ro2_2)


@theorem
def the_not_nearest_test_is_sound():
    """Some other pair o has U_o < L_L: then r_o < r_L strictly, so L is not nearest. M2 is sound
    for every box, at any crossing."""
    with given(ro1_2 <= Uo1, rL2 >= LL, Uo1 < LL):
        return show(ro1_2 < rL2)


@theorem
def a_tie_is_never_certified_as_strictly_below():
    """If the true state ties r_L^2 = r_o^2, no box can certify o strictly below L."""
    with given(rL2 == ro1_2, rL2 >= LL, ro1_2 <= Uo1):
        return show(Uo1 >= LL)


@theorem
def a_tie_is_never_certified_as_strictly_above():
    """If the true state ties r_L^2 = r_o^2, no box can certify L strictly below o either. With the
    line above: an exact tie sends every box to "undecided" (route: refine, or M2 with the tied
    candidates)."""
    with given(rL2 == ro1_2, rL2 <= UL, Lo1 <= ro1_2):
        return show(Lo1 <= UL)


# The width that decides is set by the true slack: if delta = r_o^2 - r_L^2 > 0 and the two interval
# half-widths above the true values sum to less than delta, the strict test passes. So the required
# enclosure width shrinks to 0 as the state approaches the tie {r_L = r_o}: no uniform w_0 near the
# tie (L4 section 9 item 4).

delta = unknown("delta")
wL, wo = unknown("wL"), unknown("wo")


@theorem
def a_positive_slack_beyond_the_interval_widths_passes_the_strict_test():
    """If r_o^2 - r_L^2 >= delta and the two interval half-widths above the true values obey
    UL - r_L^2 <= wL, r_o^2 - Lo <= wo, and wL + wo < delta, then L_o > U_L: the strict test
    certifies L. The needed width is the slack."""
    with given(
        rL2 <= UL,
        UL - rL2 <= wL,
        Lo1 <= ro1_2,
        ro1_2 - Lo1 <= wo,
        ro1_2 - rL2 >= delta,
        wL + wo < delta,
    ):
        return show(Lo1 > UL)


dc, e = [unknown(n) for n in ("dc", "e")]


@theorem
def the_square_interval_width_is_linear_in_the_box_half_width():
    """A single coordinate of width 2e around centre dc gives the squared interval endpoints
    (dc - e)^2, (dc + e)^2 when dc >= e; its width is (dc+e)^2 - (dc-e)^2 = 4 dc e. So the squared
    gap width is linear in the box half-width. This is the rate at which "refine" shrinks w."""
    with given(dc >= e, e >= 0):
        return show((dc + e) ** 2 - (dc - e) ** 2 == 4 * dc * e)


# ================================================= C. the tie set is codimension 1

# The tie {r_L = r_o} is the zero set of the nonzero polynomial r_L^2 - r_o^2 in the state. Two
# exact rational planar states, one on it and one off it, show it is not identically zero, so the
# tie set is a proper algebraic hypersurface: closed, null, nowhere dense. The state ON it below is
# mirror-symmetric, so it does NOT by itself show the tie is not a symmetry identity; only the
# nonzero polynomial (a proper hypersurface, not the whole state space) does that.


def _gap2_state(state, i, j):
    xi, yi = state[i]
    xj, yj = state[j]
    return (xi - xj) ** 2 + (yi - yj) ** 2


sym = ((0, 0), (1, 0), (0, 1))
far_state = ((0, 0), (1, 0), (10, 0))
on_tie = _gap2_state(sym, 0, 1) - _gap2_state(sym, 0, 2)
off_tie = _gap2_state(far_state, 0, 1) - _gap2_state(far_state, 0, 2)

assert on_tie == 0
assert off_tie != 0


@theorem
def the_tie_equation_takes_the_value_zero_and_a_nonzero_value():
    """r_L^2 - r_o^2 is zero at the state of the pair 01 and nonzero at the far state, so the tie
    equation is not identically zero: the tie set has codimension 1. It is the same polynomial
    whether it is read at the re-entry or at the L1 exit crossing (this is the "instant-free" part
    of the routing)."""
    return show(on_tie == 0) and show(off_tie != 0)


# The equilateral algebra below is a true standalone fact about the all-gaps-equal shape, and with
# J5 it shows no rational configuration is exactly equilateral. It is NOT used to claim that
# equilateral is the only persistent tie, and it is NOT used for any route conclusion: the L4
# isosceles example has a persistent mirror tie r_ca = r_cb for a rational start. The correct
# reason a start with an M1 launch margin has no persistent route-failure tie is simply that
# r_L < min other holds at the launch, so r_L = min other fails there.

xe, ysq = [unknown(n) for n in ("xe", "ysq")]


@theorem
def equilateral_pins_the_third_vertex_at_half_the_side_and_height_three_quarters():
    """For a = (0,0), b = (1,0), c = (xe, y), equal side squares (g_ac = g_bc = 1) force
    xe = 1/2 and y^2 = 3/4. With J5 (3/4 is not a rational square) no rational configuration is
    exactly equilateral. Standalone fact about the all-gaps-equal shape; not used to claim that
    equilateral is the only persistent tie, nor for any route conclusion."""
    g_ac = xe**2 + ysq
    g_bc = (xe - 1) ** 2 + ysq
    with given(g_ac == 1, g_bc == 1, example=[xe == 1 / 2, ysq == 3 / 4]):
        return show(xe == 1 / 2) and show(ysq == 3 / 4)


# ==================================================== D. the sharp floor is S^-3/2

# m1o Theorem B exhibits planar launches whose gap on the inward leg falls below d - c S^-3/2, and
# Theorem A proves the floor d - C S^-3/2. Write S = t^2 with t > 1. Then the loss S^-3/2 = t^-3 and
# the refuted loss S^-2 = t^-4. Since t^-3 > t^-4, the corrected floor is strictly BELOW the refuted
# one, so a floor d - C S^-2 is false for large S. This is the only part of m1o re-derived.

t = unknown("t")
cap = unknown("cap")
base = unknown("base")


@theorem
def the_loss_order_is_sharp_part_one():
    """S^-3/2 = t^-3 exceeds S^-2 = t^-4 for S = t^2 > 1: the sharp loss is the larger one."""
    with given(t > 1):
        return show(1 / t**3 > 1 / t**4)


@theorem
def the_loss_order_is_sharp_part_two():
    """The same, as t^4 > t^3."""
    with given(t > 1):
        return show(t**4 > t**3)


@theorem
def the_S_minus_2_floor_lies_above_the_sharp_floor():
    """d - C S^-2 = base - C t^-4 is strictly above d - C S^-3/2 = base - C t^-3 when C > 0 and
    t > 1. So the refuted S^-2 floor overstates the floor; the sharp floor is the lower, correct
    one."""
    with given(t > 1, cap > 0):
        return show(base - cap / t**4 > base - cap / t**3)


# ==================================================== E. the L4 rational example

# L4 section 6: masses 1, 1, 1; a = (-8, 0), b = (8, 0), c = (0, 15); velocities below; S = 15. The
# start is an outward launch of the pair (a, b), E < 0, r_ab = 16 < r_ca = r_cb = 17. The leg
# increases r_ab past 19, so at the inward re-entry the two equal gaps r_ca = r_cb are the two
# smallest, and the launch pair (a, b) is the LARGEST. There the routing has no M1.


@theorem
def the_rational_start_is_an_outward_launch_of_ab_with_negative_energy():
    kinetic = ((2 / 5) ** 2 + (1 / 150) ** 2) / 2 * 2 + (1 / 75) ** 2 / 2
    potential = -(1 / 16) - 2 * (1 / 17)
    return (
        show(8**2 + 15**2 == 17**2)
        and show(16**2 < 17**2)
        and show(kinetic + potential < 0)
        and show(1 / 75 + 1 / 150 == 1 / 50)
    )


@theorem
def at_the_re_entry_the_equal_pair_gaps_are_the_two_smallest():
    """Isosceles plane, R = S = 15, r_ab = r_re >= 19: r_ca^2 = r_cb^2 = 225 + r_re^2/4 < r_re^2, so
    the two equal pair gaps are the two smallest and 4 S^2 <= 3 r^2 (the L4 re-entry)."""
    r_re = 19
    rca2 = 15**2 + r_re**2 / 4
    return show(rca2 < r_re**2) and show(3 * r_re**2 >= 4 * 15**2)


rr, RR = [unknown(n) for n in ("rr", "RR")]


@theorem
def the_isosceles_tie_criterion_is_three_r_squared_against_four_R_squared():
    """In the isosceles plane the two equal gaps r_ca = r_cb are the two smallest iff
    4 R^2 <= 3 r^2."""
    with given(rr > 0, RR > 0):
        rca2 = RR**2 + rr**2 / 4
        if 3 * rr**2 >= 4 * RR**2:
            return show(rca2 <= rr**2)
        else:
            return show(rca2 > rr**2)


# The exact interval routing used above (read against the proved interval cases; join J3).


def _sq(lo, hi):
    if lo >= 0:
        return lo * lo, hi * hi
    if hi <= 0:
        return hi * hi, lo * lo
    return Fraction(0), max(lo * lo, hi * hi)


def box(center, eps):
    return [(Fraction(c) - eps, Fraction(c) + eps) for c in center]


def _gap2(boxa, boxb):
    L = U = Fraction(0)
    for (al, ah), (bl, bh) in zip(boxa, boxb, strict=False):
        lo_i, u = _sq(al - bh, ah - bl)
        L += lo_i
        U += u
    return L, U


def route(boxes, launch):
    """Return ("M1", margin) | ("M2", candidates) | ("refine", None).

    M1: launch pair certified strictly nearest. M2: some other pair certified strictly below, with
    every pair that cannot be excluded from the minimum passed on. "refine": the enclosure is too
    wide to separate (a smaller box decides).
    """
    names = {(0, 1): "01", (0, 2): "02", (1, 2): "12"}
    iv = {names[p]: _gap2(boxes[p[0]], boxes[p[1]]) for p in names}
    others = [q for q in iv if q != launch]
    marg = min(iv[q][0] for q in others) - iv[launch][1]
    if marg > 0:
        return ("M1", marg)
    if any(iv[q][1] < iv[launch][0] for q in others):
        top = min(iv[q][1] for q in iv)
        return ("M2", sorted(q for q in iv if iv[q][0] <= top))
    return ("refine", None)


def decide(boxes):
    """The unique nearest pair from a box, with a margin, or "undecided" at any tie. This is the
    lemma's "unique nearest pair"; `route` is its M1/M2 form relative to the launch pair L."""
    names = {(0, 1): "01", (0, 2): "02", (1, 2): "12"}
    iv = {names[p]: _gap2(boxes[p[0]], boxes[p[1]]) for p in names}
    best = None
    for p in names.values():
        marg = min(iv[q][0] for q in iv if q != p) - iv[p][1]
        if marg > 0:
            if best is not None:
                return ("undecided", None)
            best = (p, marg)
    return best if best is not None else ("undecided", None)


# a strictly nearest launch pair 01 -> M1
far = [(0, 0, 0), (1, 0, 0), (10, 0, 0)]
assert route([box(c, Fraction(1, 100)) for c in far], "01")[0] == "M1"
assert decide([box(c, Fraction(1, 100)) for c in far])[0] == "01"
# a wide box around the far state cannot separate the launch pair -> refine
assert route([box(c, Fraction(20)) for c in far], "01")[0] == "refine"
# the L4 isosceles re-entry: r_ab = 19 largest, r_ca = r_cb the two smallest, launch pair 01 -> M2
re_entry = [(-19 / 2, 0, 0), (19 / 2, 0, 0), (0, 15, 0)]
assert route([box(c, Fraction(1, 1000)) for c in re_entry], "01") == ("M2", ["02", "12"])
# the exact route-failure tie: gaps 1, 1, sqrt2 at (0,0),(1,0),(0,1). Launch pair 01 has r_L = 1
# equal to the smallest other gap r_02 = 1, so no box decides: route refines, decide is undecided.
tie = [(0, 0, 0), (1, 0, 0), (0, 1, 0)]
tie2 = [(0, 0), (1, 0), (0, 1)]
assert route([box(c, Fraction(1, 1000)) for c in tie], "01") == ("refine", None)
assert decide([box(c, Fraction(1, 1000)) for c in tie]) == ("undecided", None)
assert _gap2_state(tie2, 0, 1) == 1**2 and _gap2_state(tie2, 0, 2) == 1**2
assert _gap2_state(tie2, 1, 2) == 2  # r_12^2 = sqrt(2)^2


# ==================================================== F. the chain, and the open steps

k = unknown("k")
tot = unknown("tot")
tau0 = unknown("tau0")


@theorem
def a_least_trip_time_bounds_the_chain_length():
    """L3: k launches inside total time tot, each a trip of length at least tau0 > 0, obey
    k tau0 <= tot, so k <= tot/tau0. Without tau0 the chain need not terminate. The least trip time
    is an all-time input, not an engine output."""
    with given(tau0 > 0, k >= 1, tot >= k * tau0):
        return show(tot / tau0 >= k)


@theorem
def two_k_admission_tests_are_finite():
    """L3 soundness is an induction over k launches; the check is 2k exact tests (L1 and L2 at each
    step) plus the final P2/P3 inputs. Finitely many for each finite witness."""
    kk = unknown("kk", above=0)
    return show(2 * kk >= kk) and show(2 * kk >= 0)


# ============== G. the conditional: routing on an L1 exit box decides the next-launch pair

# L1's word (r2-g4-ledger-L3 section 1, read) fixes the two instants: for each chain step L1
# produces a box B_1 at the NEXT outward crossing t_1, with no outward crossing in (t_0, t_1). So
# B_1 contains the next-launch state z_1 and t_1 is the lemma's instant. The routing of part B,
# read on B_1, then answers the lemma CONDITIONALLY. The unproved identification -- that the
# enclosure the ID obligation holds is this B_1 -- is join J6, named by the restored sorry below.
# So r18 is reduced, not closed.

t0, t1 = [unknown(n) for n in ("t0", "t1")]


@theorem
def validated_return_enclosure_L1():
    """A named input, and NOT L1's own theorem as stated: a validated tube of the true flow from a
    launch box B_0 to a box B_1 at the NEXT outward crossing t_1, with no outward crossing of S in
    (t_0, t_1). This bundles three things L1 alone does not give: L1's soundness; condition (c),
    which the L3 ledger adds; and the existence of a box narrow enough to decide (the completeness
    constant and a finite flight time), attributed to unread textbooks (Makino-Berz / Lohner /
    Moore). So it is a stronger object than "L1's own completeness", and r18 depends on it PLUS the
    J6 reading named by next_launch_pair_is_the_s2_conclusion below."""
    return sorry(
        "r2-g4-ledger-L1-validated-return-enclosure: a validated tube from the launch box to a box "
        "at the next outward crossing, with the next-crossing condition L1(c); soundness is L1; the"
        " completeness constant and termination (Makino-Berz / Lohner / Moore) are not derived"
    )


@theorem
def next_launch_pair_is_the_s2_conclusion():
    """The step the first repair round wrongly deleted. It names join J6: that the validated
    enclosure the ID obligation holds IS the L1 exit box B_1 at the next outward crossing, not the
    box at the launch or at the re-entry. A box at the re-entry does not determine the next-launch
    pair (the compact phase changes it), so the pair identity is the S2 conclusion when read on the
    re-entry enclosure. An L1 exit box would decide it, but identifying the obligation's enclosure
    with that box is not proved here. The two sibling leaves keep this sorry open and call it the
    genuine open item; this leaf agrees. Recorded so r18 stays REDUCED, not discharged."""
    return sorry(
        "s2-tail-r18: the ID obligation's enclosure is L1's next-launch exit box (join J6, a "
        "reading); without it the next-launch pair identity remains the S2 conclusion, as the "
        "sibling leaves hold"
    )


@theorem
def the_return_box_instant_is_after_the_launch():
    """The L1 exit box B_1 sits at the crossing time t_1, which is strictly after the launch time
    t_0 (L1 covers the flow from t_0 up to t_1). The further word "next" — no outward crossing of S
    in (t_0, t_1) — is L1's condition (c), read in r2-g4-ledger-L3 section 1; it names the instant
    the lemma wants and is not an inequality to prove."""
    with given(t0 < t1):
        return show(t1 > t0) and show(t1 - t0 > 0)


@theorem
def routing_the_return_enclosure_decides_the_next_launch_pair():
    """The lemma's literal object, stated as a REDUCTION. Given (i) the L1 exit box B_1 containing
    z_1 at t_1 (named sorry validated_return_enclosure_L1) and (ii) the reading that the ID
    obligation's enclosure is that box (named sorry next_launch_pair_is_the_s2_conclusion, join J6),
    routing on B_1 decides the pair at the next launch: M1 or M2 or refine, finite and sound, the
    two routing tests being those proved in part B. This theorem is ONLY the conjunction of those
    named inputs with the routing soundness lemmas; it does NOT formalize B_1 or the pair identity.
    So r18 is reduced to L1 plus J6, not discharged."""
    return (
        validated_return_enclosure_L1()
        and next_launch_pair_is_the_s2_conclusion()
        and the_strict_test_is_sound()
        and the_not_nearest_test_is_sound()
        and the_return_box_instant_is_after_the_launch()
    )


# M1 interface. route(B_1, L) = M1 certifies L strictly nearest at the launch t_0 AND at the next
# launch t_1. That is exactly node M1's hypothesis, "same inner pair on consecutive trips". So the
# ID certificate is the check the M1 node consumes.

mL, mLO = [unknown(n) for n in ("mL", "mLO")]
rL0, ro0 = [unknown(n) for n in ("rL0", "ro0")]
rL1, ro1 = [unknown(n) for n in ("rL1", "ro1")]


@theorem
def route_M1_is_the_same_inner_pair_on_two_consecutive_launches():
    """Two M1 outputs, one from the launch box B_0 and one from the exit box B_1, give L strictly
    nearest at both crossings, each with a positive rational margin. This is node M1's hypothesis:
    the same inner pair on two consecutive launches."""
    with given(rL0 + mL <= ro0, mL > 0, rL1 + mLO <= ro1, mLO > 0):
        return show(rL0 < ro0) and show(rL1 < ro1)


# The single-instant reading and its exact obstruction.

rpC, rp1 = [unknown(n) for n in ("rpC", "rp1")]


@theorem
def the_radius_rate_flips_sign_across_the_compact_phase():
    """At an inward re-entry R' < 0; at the next outward crossing R' > 0 (join J2). So the
    compact-phase map Phi is not the identity on R': a single-instant box at the re-entry C, of any
    width, does not pin Phi(z_C). Deciding the next-launch pair from that box alone needs Phi, that
    is, the flow, that is, L1 again. This rules out the single-instant reading; it does NOT show the
    ID obligation holds the L1 tube box (join J6, still open)."""
    with given(rpC < 0, rp1 > 0):
        return show(rpC != rp1)


# ---- the remaining named open steps (r19, r41, the gate) ----


@theorem
def ode_continuation_and_the_root_is_unique():
    """L2: on the ball the orbit exists over the window, the section function rho o z changes at
    least tau per unit time, and the intermediate value theorem gives a unique transversal crossing
    time. Textbook."""
    return sorry(
        "r2-g4-ledger-L2: ODE continuation inside a compact box and the intermediate value theorem"
    )


@theorem
def the_mean_value_inequality_on_the_ball():
    """L2: the margin vector mu is Lipschitz on the convex ball with constant L_j, so
    mu(z*) >= mu(c) - L_j r. The mean value inequality on a convex set; inherited from
    s2-exit-margin-lipschitz (whose own calculus step is a sorry)."""
    return sorry(
        "s2-exit-margin-lipschitz: the mean value inequality on a convex set for the margin vector"
    )


@theorem
def m1o_sharp_reentry_floor():
    """m1o Theorems A and B (read in full): the same-pair re-entry gap loss is sharp C S^-3/2, and
    S^-2 is refuted. Restated, not re-proved; its proofs use the hand joins AV and PC and one float
    run (evidence only)."""
    return sorry(
        "m1o-reentry-same-pair-gap-floor Theorem A/B: the sharp floor d - C S^-3/2 and the S^-2 "
        "refutation; rests on the hand joins AV (averaging) and PC (passage), not re-derived here"
    )


@theorem
def the_m2_gate_is_sufficient():
    """The M2 gate K > max((A+B)^3, (A/2+B)^2 (4A+B)) implies admission (m2-gate-exact-decision,
    note 107 mechanics). Sufficient, not necessary. The gate reads masses, W, L^2 (first integrals),
    so it does not depend on which candidate is the true minimum."""
    return sorry(
        "m2-gate-exact-decision rests on note 107, not read; the gate reads masses, W, L^2"
    )


# Prints:
#
#     probe-s2id-ok
#
@main
def run():
    print("probe-s2id-ok")
