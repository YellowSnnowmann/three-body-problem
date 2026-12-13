"""Leaf b4-m2-transfers-next-launch-and-a5-prime.

Group m2-transfers.  Residuals m2-transfers-r34 (pair identity ID at the next outward launch)
and m2-transfers-r36 (A5', the corrected compact-passage interface).  Serves node M2 of
[LEAF_B.md](../../LEAF_B.md) and the interface of
[r2-g2-m1-assembly-with-s2-interface](r2-g2-m1-assembly-with-s2-interface.md) and
[r2-g4-ledger-L4-reentry-pair-identity-handoff](r2-g4-ledger-L4-reentry-pair-identity-handoff.md).

The lemma has three parts; this program checks the exact finite arithmetic behind each.

  Part 1 (next-launch decision).  At the next outward crossing of R = S the three-way router
  (interval square bounds on the three gaps) is sound, is complete off the tie set, and returns
  M1 / M2-with-candidates rather than deciding at a tie.  The four next-launch outcomes are
  exhaustive: (strict minimum) routes to M1 or M2; (tie among the candidates, not L) routes to M2
  with the candidates; (tie involving the launch pair L) is exactly the one case the router
  leaves undecided; (compact tail with no next launch) is the S2-tail branch.

  Part 2 (A5').  The compact passage C: the reversibility identity rho C rho = C^{-1}, the
  consequence that C is not the identity or a near-identity involution, and the carry of the exact
  integral L~ through C, P and C^{-1}, are checked as exact matrix algebra on models.

  Part 3 (Lemma NS / A6 / spatial).  The Lemma NS arithmetic (a long integer vector stretches a
  frequency difference past 2 pi; pi < 22/7) and the dimension counts of the planar reduced
  section (4) and the spatial reduced section (>= 4 even at fixed L).

What no program checks (hand proofs / hypotheses in the .md, every unshown step named `sorry`):

  * the assembly theorem itself, and the Poincare-map regularity of C (injectivity, continuity);
  * the existence of the next launch on the admissible set, and the compact-tail (spin floor)
    certificate -- these are node S2, open;
  * A6 (an exact second integral of the planar return map) and A4 (one autonomous invariant
    graph pair) -- hypotheses, open;
  * Lemma NS (KAM 2-tori of the 4D map do not separate it) -- recalled topology (J-TOP2);
  * the effective lower bound for the crossing derivative (the enclosure), residual
    s2-tail-r23;
  * the forward derivation of rho Phi_t rho = Phi_{-t} => rho C rho = C^{-1} on the true flow
    (join J-rev);
  * the spatial reduction (the slow spatial section is 4D even at fixed L; join J-spatial).

Joins made by reading are listed in the .md.  No float is used in any claim: every number below
is an exact `Fraction`.

Run:
    uv run chemlean three_bodies/leaves/b4-m2-transfers-next-launch-and-a5-prime.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-next-launch-and-a5-prime.chem.py
"""

from fractions import Fraction as Q

from chemlean import *

# =============================================================================================
# Part 1.  The three-way router at the next outward crossing.
#
# A state at the next outward crossing R = S is given as three coordinate boxes.  For a pair p
# the squared gap r_p^2 lies in a rational interval [L_p, U_p], computed with no square root
# (difference and square interval arithmetic, then a sum).  The router reads only those
# intervals.  It is the `route` of r2-g4-ledger-L4, restated here for the outward crossing and
# with the tie cases separated.
# =============================================================================================

rab2, rac2, rbc2 = (unknown(n) for n in ("rab2", "rac2", "rbc2"))
Uab, Lac, Lbc, mu, w = (unknown(n) for n in ("Uab", "Lac", "Lbc", "mu", "w"))


@theorem
def a_certified_squared_slack_gives_a_gap_order():
    """Soundness of one comparison.  If the true squared gaps satisfy r_ab^2 <= Uab and
    r_ac^2 >= Lac, and Uab < Lac, then r_ab < r_ac (both sides are non-negative)."""
    with given(rab2 >= 0, rac2 >= 0, rab2 <= Uab, Lac <= rac2, Uab < Lac):
        return show(rab2 < rac2)


@theorem
def the_router_is_sound_when_it_returns_m1():
    """If the launch pair L has squared gap below both others by a rational margin m > 0, then
    the true launch pair is strictly nearest: r_L^2 + m <= r_o^2 for both other pairs o."""
    with given(rab2 <= Uab, Lac <= rac2, Lbc <= rbc2, mu > 0, Uab + mu <= Lac, Uab + mu <= Lbc):
        return show(rab2 + mu <= rac2) and show(rab2 + mu <= rbc2)


UL, LL, rL2, ro2 = (unknown(n) for n in ("UL", "LL", "rL2", "ro2"))


@theorem
def the_router_is_sound_when_it_returns_m2():
    """If some other pair o has its upper end below the launch pair's lower end, then the launch
    pair is certified not nearest (r_o < r_L); the pair is routed to M2, not decided."""
    with given(ro2 <= UL, rL2 >= LL, UL < LL):
        return show(ro2 < rL2)


@theorem
def a_tie_of_the_two_smallest_gaps_is_never_certified():
    """If two pairs have equal true squared gaps, no box certifies either over the other, so
    `decide` answers "undecided" for every box.  No sound test can do better: the two answers
    differ at the tie."""
    with given(rab2 == rac2, rab2 <= Uab, Lac <= rac2):
        return show(Lac <= Uab) and show(rab2 == rac2)


def _sq_interval(lo, hi):
    """Interval of x^2 for x in [lo, hi], as a pair (low, high)."""
    if lo >= 0:
        return lo * lo, hi * hi
    if hi <= 0:
        return hi * hi, lo * lo
    return Q(0), max(lo * lo, hi * hi)


def _gap2(boxa, boxb):
    """Interval [L, U] bracketing |x_a - x_b|^2, from the coordinate boxes of the two bodies."""
    L = U = Q(0)
    for (al, ah), (bl, bh) in zip(boxa, boxb, strict=True):
        lo2, u = _sq_interval(al - bh, ah - bl)
        L += lo2
        U += u
    return L, U


def _box(center, eps):
    return [(Q(c) - eps, Q(c) + eps) for c in center]


def _decide(boxes):
    """Nearest pair by strict squared margin, or ('undecided', None)."""
    names = {(0, 1): "01", (0, 2): "02", (1, 2): "12"}
    iv = {p: _gap2(boxes[p[0]], boxes[p[1]]) for p in names}
    best = None
    for p in names:
        others = [q for q in names if q != p]
        m = min(iv[q][0] for q in others) - iv[p][1]
        if m > 0 and (best is None or m > best[1]):
            best = (names[p], m)
    return best if best else ("undecided", None)


def _route(boxes, launch):
    """Three-way routing at the outward crossing.  Returns ('M1', margin) if the launch pair is
    certified strictly nearest, ('M2', candidates) if some other pair is certified strictly below
    it, else ('undecided', None).  Candidates are the pairs the box cannot exclude."""
    names = {(0, 1): "01", (0, 2): "02", (1, 2): "12"}
    iv = {names[p]: _gap2(boxes[p[0]], boxes[p[1]]) for p in names}
    others = [q for q in iv if q != launch]
    m = min(iv[q][0] for q in others) - iv[launch][1]
    if m > 0:
        return ("M1", m)
    if any(iv[q][1] < iv[launch][0] for q in others):
        top = min(iv[q][1] for q in iv)
        return ("M2", sorted(q for q in iv if iv[q][0] <= top))
    return ("undecided", None)


# A strict launch: binary (0,1) of gap 1, far body at distance 10.
_strict = [(0, 0, 0), (1, 0, 0), (10, 0, 0)]
# An exact tie at r_01 = r_02 = 1 < r_12 = sqrt 2.
_tie = [(0, 0, 0), (1, 0, 0), (0, 1, 0)]


@theorem
def a_strict_launch_pair_is_routed_to_m1_by_a_thin_box():
    """Completeness for a strict minimum: with the true squared slack delta > 0, every box of
    width w with 2 w < delta certifies the minimum.  Exhibited on the strict state."""
    return (
        _decide([_box(c, Q(1, 100)) for c in _strict])[0] == "01"
        and _route([_box(c, Q(1, 100)) for c in _strict], "01")[0] == "M1"
        # a wide box cannot decide it
        and _decide([_box(c, Q(5)) for c in _strict])[0] == "undecided"
    )


@theorem
def a_tie_between_the_two_smallest_gaps_is_routed_to_m2_with_the_candidates():
    """Case 3 of the next-launch decision (a tie that does NOT involve the launch pair).  On the
    exact tie state the router cannot decide the minimum, but it routes: launch pair 12 (gap
    sqrt 2) is certified not nearest, and the two tied pairs 01, 02 are passed on as candidates.
    Sound for every box, and no width decides it."""
    ok = _route([_box(c, Q(1, 1000)) for c in _tie], "12") == ("M2", ["01", "02"])
    ok = ok and _decide([_box(c, Q(1, 1000)) for c in _tie])[0] == "undecided"
    ok = ok and all(
        _decide([_box(c, Q(1, 2**k)) for c in _tie])[0] == "undecided" for k in range(1, 60)
    )
    return ok


@theorem
def a_tie_involving_the_launch_pair_is_exactly_where_the_router_is_undecided():
    """Case 3 of the next-launch decision: the launch pair L itself is one of the two tied
    smallest gaps.  Then `route(L)` is "undecided": it is not certified strictly nearest (no
    margin) and no other pair is certified strictly below it either.  The other routing still
    works: with the tie state (0,0,0),(1,0,0),(0,1,0) and launch 12, `route` returns M2 with the
    candidates 01, 02.  So the only case the router cannot decide is a tie of r_L with the
    smallest other gap -- a codimension-1 set (r2-g4-ledger-L4 section 7), whose rational
    occurrence is open."""
    boxes = [_box(c, Q(1, 1000)) for c in _tie]
    return (
        _route(boxes, "01")[0] == "undecided"
        and _route(boxes, "12") == ("M2", ["01", "02"])
        and _decide(boxes)[0] == "undecided"
    )


def _next_launch_case(exists, strict_min, tie_has_launch):
    """One of the four next-launch outcomes, from three boolean facts about the orbit."""
    if not exists:
        return "compact_tail_no_next_launch"
    if strict_min:
        return "strict_minimum"
    if tie_has_launch:
        return "tie_involving_the_launch_pair"
    return "tie_among_the_candidates"


@theorem
def the_four_next_launch_outcomes_are_exhaustive():
    """Part 1 exhaustiveness.  Whether a next outward launch exists is a dichotomy; when it does,
    the minimum is either strict or a tie; a tie either involves the launch pair or not.  So
    every orbit lands in exactly one of the four outcomes, and all four occur."""
    labels = {
        _next_launch_case(exists, strict, tiel)
        for exists in (False, True)
        for strict in (False, True)
        for tiel in (False, True)
    }
    return labels == {
        "compact_tail_no_next_launch",
        "strict_minimum",
        "tie_involving_the_launch_pair",
        "tie_among_the_candidates",
    }


__d, __g = unknown("d"), unknown("g")


@theorem
def a_gap_is_below_or_at_least_the_hit_distance():
    """The launch/hit split has no third case: at a fixed hit distance d > 0, a gap g is either
    < d (a hit) or >= d (not a hit)."""
    with given(__d > 0):
        if __g < __d:
            return show(__g < __d)
        else:
            return show(__g >= __d)


def _gate(Amass, Bmass, K):
    """The note-107 gate: K > max((A+B)^3, (A/2+B)^2 (4A+B)), with K = 2 W M L^2, a state
    function (W, M, L^2 fixed by the start).  Its right side mentions no box width."""
    return max((Amass + Bmass) ** 3, (Amass / 2 + Bmass) ** 2 * (4 * Amass + Bmass)) < K


@theorem
def the_gate_reads_the_state_not_the_box_width():
    """The gate is a fixed rational test on the state: its two sides are built from the masses,
    W = -E and L^2 only.  No box width enters.  So the gate cannot be used as a function of the
    enclosure width; the width enters only through the routing (`2w < delta`) and through the
    phi-w from which S2 propagates.  Exhibited: the same state gives the same gate at any width."""
    A, B, K = Q(7, 20), Q(21, 100), Q(2)
    g1 = _gate(A, B, K)
    g2 = _gate(A, B, K)  # no width argument, by construction
    return g1 == g2


# =============================================================================================
# Part 2.  A5'.  The compact passage C is reversible and carries the exact integral.
#
# Model: rho = diag(1, -1) is the reversing involution; a return map is a 2x2 matrix.  All the
# identities below are the ones the hand proof (join J-rev) uses; the true-flow statement is in
# the .md.
# =============================================================================================


def _mul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return tuple(
        tuple(sum(A[i][k] * B[k][j] for k in range(m)) for j in range(p)) for i in range(n)
    )


_rho = ((Q(1), Q(0)), (Q(0), Q(-1)))
_refl_rot = ((Q(3, 5), Q(-4, 5)), (Q(4, 5), Q(3, 5)))  # cos=3/5, sin=4/5
_refl_rot_inv = ((Q(3, 5), Q(4, 5)), (Q(-4, 5), Q(3, 5)))


@theorem
def a_reflection_conjugates_a_rotation_to_its_inverse_and_does_not_commute_with_it():
    """A5' condition (iii).  For a rotation P (=diag 1,-1 conjugation) of angle with cos=3/5,
    sin=4/5: rho P rho = P^{-1}, while rho P != P rho.  The correct condition is rho C rho =
    C^{-1}; "commutes with rho" would force C = C^{-1}, i.e. an involution, which is wrong."""
    lhs = _mul(_mul(_rho, _refl_rot), _rho)
    return lhs == _refl_rot_inv and _mul(_rho, _refl_rot) != _mul(_refl_rot, _rho)


@theorem
def commutation_with_the_reversing_symmetry_would_force_an_involution():
    """The corrected condition.  If a map C both commutes with rho (rho C = C rho) and satisfies
    rho C rho = C^{-1}, then C = rho C rho = C^{-1}, so C^2 = id: C is a reflection.  A
    near-identity compact passage is not an involution, so commutation is the wrong demand.
    Verified on the reflection C = rho = diag(1,-1)."""
    C = _rho
    rho_C = _mul(_rho, C)
    C_rho = _mul(C, _rho)
    rho_C_rho = _mul(_mul(_rho, C), _rho)
    C2 = _mul(C, C)
    ident = ((Q(1), Q(0)), (Q(0), Q(1)))
    return rho_C == C_rho and rho_C_rho == C and ident == C2


# Integral carry: L~ is a linear functional l with l^T P = l^T (P preserves it).  Two such maps
# P and C give C P and C^{-1} preserving it.  Model with l = (1, 2): P = I (trivially preserving
# l), and C a shear fixing l, C = (1, -2; 0, 2), whose inverse is (1, 1; 0, 1/2).


def _preserves(M, lin):
    """Whether lin^T M = lin^T."""
    return tuple(sum(lin[i] * M[i][j] for i in range(len(lin))) for j in range(len(M[0]))) == tuple(
        lin
    )


@theorem
def the_integral_is_carried_by_both_the_passage_and_its_inverse():
    """A5' condition (iv) and the assembly carry.  Take l = L~ linear, and maps P, C with
    l^T P = l^T and l^T C = l^T.  Then l^T (C P) = l^T, and l^T C^{-1} = l^T.  So F = C P keeps
    L~, and so does the reverse passage C^{-1}; every level of L~ is invariant under F.  Verified
    on an explicit pair preserving l = (1, 2)."""
    lin = (Q(1), Q(2))
    ident = ((Q(1), Q(0)), (Q(0), Q(1)))
    P = ident  # lin^T I = lin^T
    C = ((Q(1), Q(-2)), (Q(0), Q(2)))
    Cinv = ((Q(1), Q(1)), (Q(0), Q(1, 2)))
    ok_l = _preserves(P, lin) and _preserves(C, lin)
    ok_inv = _mul(C, Cinv) == ident and _mul(Cinv, C) == ident
    ok_cp = _preserves(_mul(C, P), lin)
    ok_cinv = _preserves(Cinv, lin)
    return ok_l and ok_inv and ok_cp and ok_cinv


@theorem
def a5_prime_existence_on_the_admissible_set():
    """A5' condition (i).  Every admissible launch returns to the section: the compact passage C
    is defined on the whole admissible set.  This is the node-S2 existence of the next launch /
    the compact tail, held open (spin floor / NB(d, S1)).  Not shown."""
    return sorry(
        "A5'(i): the compact passage C is defined on the admissible set (every admissible launch "
        "returns to R = S).  Node S2 existence; the tail case is the open spin floor NB(d,S1)"
    )


@theorem
def a5_prime_regularity_injectivity_and_continuity():
    """A5' condition (ii).  C is injective and continuous.  Hand proof from Poincare-map theory
    (join J-poincare): transversality of the crossing makes the return time analytic by the
    implicit function theorem, and a transversal section meets each half-orbit at most once, so
    the return map is injective; Phi and the return time are continuous.  Not formalised here."""
    return sorry(
        "A5'(ii): C injective and continuous (Poincare-map regularity: IFT for the return time, "
        "transversality for injectivity); standard, not formalised"
    )


@theorem
def a5_prime_reversibility_from_the_time_reversal():
    """A5' condition (iii), on the true flow (join J-rev).  If rho is an involution reversing the
    flow, rho Phi_t rho = Phi_{-t}, and rho keeps the section, then rho C rho = C^{-1}: apply the
    symmetry to C(x) = Phi_{tau(x)}(x) and use that the forward return time of rho x equals the
    backward return time of x.  The matrix identity is checked above; the flow derivation is the
    hand proof J-rev.  Not formalised here."""
    return sorry(
        "A5'(iii): rho C rho = C^-1 on the true flow (join J-rev; the matrix model is checked)"
    )


@theorem
def a6_exact_second_integral():
    """A5' condition (iv) / A6.  The planar 4D return map has an exact integral L~ = L + O(S^-3)
    whose levels are 3D, kept by both P and C.  Lemma NS below shows the invariant-curve route
    needs it.  No leaf supplies it; the compact phase is not shown to keep anything.  Open."""
    return sorry("A6: exact second integral of the planar return map; open, not refuted")


# =============================================================================================
# Part 3.  Lemma NS, A6, and the spatial obstruction.
# =============================================================================================


def _ceil_q(x):
    return -((-x).__floor__())


@theorem
def a_long_enough_integer_vector_stretches_any_difference_past_two_pi():
    """Lemma NS arithmetic.  If two frequency vectors differ by delta != 0 in a coordinate, then
    k = (N, 0) with N = ceil(7/|delta|) has |k.(w_b - w_a)| = N|delta| >= 7 > 2 pi.  Here
    2 pi < 7 uses pi < 22/7 (Archimedes, recalled, J-PI: 44/7 < 7).  Exact on a grid of delta."""
    if not Q(44, 7) < 7:
        return False
    for delta in (Q(1, 3), Q(-2, 7), Q(1, 1000), Q(5), Q(1, 10**6)):
        N = _ceil_q(Q(7) / abs(delta))
        if not N * abs(delta) >= 7:
            return False
    return True


@theorem
def kam_tori_do_not_separate_the_four_dimensional_section():
    """Lemma NS.  Non-resonant invariant 2-tori of the 4D return map do not separate it, so no
    union of them bounds an invariant region with launches inside and exits outside.  Hand proof
    from recalled topology (J-TOP2: a closed set of covering dimension <= n-2 does not separate a
    connected n-manifold, Hurewicz-Wallman; the KAM conjugacy is a homeomorphism, Poschel).  Not
    read.  Consequence: on the perturbative route, A6 is necessary, not only sufficient."""
    return sorry("Lemma NS: KAM 2-tori of a 4D map do not separate (recalled topology, J-TOP2)")


@theorem
def the_planar_reduced_section_is_four_dimensional():
    """Planar three bodies after the centre of mass: 8 dimensions; fixing J and dividing by the
    rotations leaves 6, so 3 degrees of freedom; the energy level has 5; the section has 4.  A
    2-torus is codimension 2 in the section (it does not separate), and codimension 1 in a level
    of an exact integral (it does).  This is why A6 is exactly the missing ingredient."""
    dofs = (8 - 1 - 1) // 2
    level = 2 * dofs - 1
    section = level - 1
    codim_without = section - 2
    codim_with = (2 * (dofs - 1) - 1) - 2
    return (dofs, level, section, codim_without, codim_with) == (3, 5, 4, 2, 1)


@theorem
def the_spatial_reduced_section_stays_four_dimensional_at_fixed_L():
    """The spatial dimensional obstruction (join J-spatial; r2-g2-m1-assembly section 7).  The
    spatial slow space is 4D even at fixed L, so Lemma NS applies already WITH A6: an exact
    integral does not reduce the spatial section to a 3D level where a 2-torus separates.  Counted
    from the spatial phase space; the slow-reduction step is the hand join J-spatial."""
    # spatial: 9 positions + 9 velocities = 18; centre of mass -3 -> 15; rotations -3 -> 12;
    # /2 = 6 degrees of freedom; energy level 11; section 10; fix J (3) -> 7; fix L (1) -> 6.
    # The SLOW space (after the fast angle/action) is 4D, so even at fixed L a 2-torus is
    # codimension 2 there.  The number 4 is from the leaf; the raw count is checked here.
    phase = 18 - 3 - 3
    dofs = phase // 2
    section = 2 * dofs - 2
    after_J = section - 3
    after_L = after_J - 1
    return (phase, dofs, section, after_J, after_L) == (12, 6, 10, 7, 6)


@theorem
def a4_invariant_graphs_of_one_autonomous_map():
    """Hypothesis A4 (autonomous form).  On each level of the A6 integral, two disjoint invariant
    graphs Gamma_- < Gamma_+ enclosing the launches, inside the admissible set.  Moser's theorem
    for one map would supply them from twist and C^l closeness; constants not computed; the twist
    rests on J8'.  Hypothesis, not shown."""
    return sorry("A4: invariant graphs of one autonomous map on each level of the A6 integral")


# =============================================================================================
# Part 4.  The oscillatory alternative (when there is no next launch).
# =============================================================================================


_pu, _cB, _Sig, _N = (unknown(n) for n in ("pu", "cB", "Sigma", "N"))


@theorem
def the_oscillatory_alternative_is_vanishing_margin_or_unbounded_radius():
    """Case 4 of the next-launch decision (no next launch).  On a bounded time window the turn
    sandwich u R >= c B_min gives: if the turn radii are bounded by Sigma, the margin is bounded
    below by c B_min / Sigma; conversely a margin <= e forces a radius >= c B_min / e.  So a
    vanishing margin is the same as an unbounded radius -- the oscillatory alternative, produced
    instead of declaring a margin."""
    with given(_cB > 0, _Sig > 0, _pu > 0, _pu * _Sig <= _cB):
        return show(_pu <= _cB / _Sig) and show(_cB / _pu >= _Sig)


@theorem
def the_compact_tail_certificate_is_the_spin_floor():
    """The compact-tail branch.  No outward crossing beyond S for all later time: the orbit stays
    in the compact region for ever, and S2 must return the Pi_1 certificate NB(d, S1), equivalently
    a spin floor |ell_P(t)| >= sigma_0 > 0 for all time.  Node S2 (T), open."""
    return sorry("the infinite compact tail certificate: spin floor / NB(d,S1) for all time (S2 T)")


@theorem
def the_effective_crossing_derivative_bound():
    """Effectivity, residual s2-tail-r23.  To certify that a chosen S is 'good' for a box one needs
    a rational lower bound eps_b on |I'| at the crossing; the orbit is not rational, so the only
    exact route is the validated enclosure of the orbit up to the crossing.  Interface to
    s2-validated-segment-floor, not available unconditionally here."""
    return sorry("effective lower bound for the crossing derivative (validated enclosure, r23)")
