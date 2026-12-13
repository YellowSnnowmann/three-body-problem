"""Leaf b4-m2-transfers-b7-id-handoff (attack on the residual).

Group m2-transfers.  Residuals m2-transfers-r34 (ID, the pair identity at the next outward launch)
and m2-transfers-r36 (A5', the compact-passage interface S2 owes M1).  Serves node M2 of
[LEAF_B.md](../../LEAF_B.md), the interface of
[r2-g4-ledger-L4-reentry-pair-identity-handoff](r2-g4-ledger-L4-reentry-pair-identity-handoff.md)
and [r2-g2-m1-assembly-with-s2-interface](r2-g2-m1-assembly-with-s2-interface.md).

The lemma is a reduction whose one open step is the S2 compact passage.  This version does three
things the earlier version did not.

  Part 0 (ID, made exact).  ID is the pair N(x) at the next outward crossing.  N(x) is the router
  applied to C(x), the state at that crossing: N(x) = route(C(x)).  So deciding ID needs C(x) --
  that is S2.  The reduction is made precise here (one-way: N(x) is a value of C(x); the converse is
  not claimed), and the earlier "reduction witness"
  is kept only as a labelled MODEL, not as a proof about the true flow: a label model can never
  prove the true-flow non-locality, and saying it does was the gap in the earlier version.

  Part 1 (the decision at a crossing).  The interval square bounds and the three-way router at a
  crossing of R = S: sound for every box, complete off the launch-pair tie, a tie is never
  certified, the routing cases are exhaustive and exclusive.  Proven on the scalar core.

  Part 2 (the isosceles plane, new).  In the mirror plane with equal masses m, m and third mass mu,
  the outer Jacobi distance obeys R'' = -(2m+mu) R / rho^3 < 0 wherever R > 0.  So R is concave on
  each arc between its zeros, and the launch pair {a,b} is nearest exactly when 3 r^2 < 4 R^2.
  A consequence: on a rational isosceles state the launch-pair tie 3 r^2 = 4 R^2 never holds, since
  it needs 2 R / r = root 3 with R and r rational.  Hence the router is never undecided on a
  rational isosceles state.  (The irrationality is hand; the criterion is checked.)

  Part 3 (A5').  (ii) injectivity/continuity and (iii) reversibility rho C rho = C^-1 are shown;
  the matrix model is checked and the reversal typing is made explicit.  (i) existence and (iv) the
  exact integral L~ stay named open inputs.  A5' is the interface S2 owes M1, not an M2 closure.

What no program checks (hand proofs and hypotheses, every unshown step named `sorry`):

  * `next_launch_pair_is_the_s2_conclusion` -- ID (the router applied to C(x)); node S2;
  * `a5_prime_existence_on_the_admissible_set` -- A5'(i), node S2 existence / the compact tail;
  * `a5_prime_regularity_injectivity_and_continuity` -- A5'(ii), Poincare-map facts;
  * `a5_prime_reversibility_from_the_time_reversal` -- A5'(iii), the flow derivation (J-rev);
  * `a6_exact_second_integral` -- A6;
  * `a4_invariant_graphs_of_one_autonomous_map` -- A4;
  * `kam_tori_do_not_separate_the_four_dimensional_section` -- Lemma NS (recalled topology);
  * `the_compact_tail_certificate_is_the_spin_floor` -- the Pi_1 tail NB(d,S1) (node S2, core c5);
  * `no_rational_isosceles_state_lies_on_the_launch_pair_tie` -- the descent behind Part 2's
    irrationality step (hand; the criterion it uses is checked).

Joins made by reading are listed in the .md.  No float is used in any claim: every number below is
exact (an `int` or a `Fraction`).  The exact re-entry tie of the rational start is the `reaches`
theorem of
`r2-g4-ledger-L4-reentry-pair-identity-handoff.chem.py`; it is cited, not rerun here.

Run:
    uv run chemlean three_bodies/leaves/b4-m2-transfers-b7-id-handoff.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-b7-id-handoff.chem.py
"""

from fractions import Fraction as Q

from chemlean import *

# =============================================================================================
# Part 0.  ID made exact: the next-launch pair is the router applied to the compact passage value.
#
# Let x be the state at the inbound crossing (R = S, R' < 0) after a launch of pair L.  Let C(x) be
# the state at the next outward crossing (R = S, R' > 0), if it exists, and N(x) the pair nearest
# there -- the "next launch pair".  Then N(x) = route_pair(C(x)): the router of Part 1 applied to
# C(x).  So deciding N(x) needs C(x) (N(x) is a value of it).  This leaf records that identification
# and, separately, notes that this leaf has no rule deciding N(x) from the inbound box alone; the
# true-flow non-locality is not proved here.
# =============================================================================================


@theorem
def next_launch_pair_is_the_s2_conclusion():
    """ID (the canonical name of L4 and node S2).  The pair nearest at the next OUTWARD crossing
    of R = S is N(x) = route_pair(C(x)): the router (Part 1) applied to the compact passage value
    C(x).  So deciding ID needs C(x), which is node S2; a decided ID is the
    router applied to the next crossing's state.  This leaf has no rule giving C(x) from the
    inbound box; the model below shows the shape of the gap, not the true-flow non-locality.
    Not shown here."""
    return sorry(
        "ID: N(x) = route_pair(C(x)); deciding ID is evaluating the compact passage C, node S2 "
        "(and the H-jump transversal-exit hypothesis). This leaf has no rule giving it from the "
        "inbound box."
    )


# The reduction witness, kept as a MODEL only.  A model of two admissible passages from one inbound
# router answer, with different next-launch pairs, shows the *shape* of the reduction.  It does NOT
# prove anything about the true flow: the true-flow non-locality would need two genuine orbits in
# one inbound box with different next-launch pairs, which is not exhibited here.  The earlier
# version called the model a proof of the reduction; that was the gap this version records.
_PASSAGE_KEEP = {"01": "01", "02": "02", "12": "12"}
_PASSAGE_CHANGE = {"01": "12", "02": "02", "12": "01"}


@theorem
def both_model_passages_are_involutions_and_keep_the_pair_set():
    """Both model passages are involutions of the three-pair set (a reversible compact passage),
    and they agree on the pair that is not exchanged.  This is a model fact, not about the flow."""
    _P = _PASSAGE_KEEP
    _Q = _PASSAGE_CHANGE

    def involution(p):
        return all(p[p[q]] == q for q in p)

    def permu(p):
        return sorted(p.values()) == ["01", "02", "12"]

    return involution(_P) and involution(_Q) and permu(_P) and permu(_Q) and _P["02"] == _Q["02"]


@theorem
def the_model_shows_the_pair_is_not_a_function_of_the_inbound_answer():
    """Reduction witness (MODEL).  One inbound router answer (launch pair 12); two reversible
    admissible model passages; next-launch pairs 12 and 01.  This is the shape of 'N is a value
    of C'; it does not show that the inbound box fails to decide N.  It is a model, so it fixes
    the missing object (C) but proves nothing about the true flow."""
    inbound = "12"
    keep = _PASSAGE_KEEP[inbound]
    changed = _PASSAGE_CHANGE[inbound]
    return keep == "12" and changed == "01" and keep != changed


# =============================================================================================
# Part 1.  The three-way router at a crossing of R = S.  (Proven scalar core.)
# =============================================================================================

rab2, rac2, rbc2 = (unknown(n) for n in ("rab2", "rac2", "rbc2"))
Uab, Lac, Lbc, mu = (unknown(n) for n in ("Uab", "Lac", "Lbc", "mu"))


@theorem
def a_certified_squared_slack_gives_a_gap_order():
    """Soundness of one comparison.  If r_ab^2 <= Uab and r_ac^2 >= Lac with Uab < Lac, then
    r_ab < r_ac (both are non-negative)."""
    with given(rab2 >= 0, rac2 >= 0, rab2 <= Uab, Lac <= rac2, Uab < Lac):
        return show(rab2 < rac2)


@theorem
def the_router_is_sound_when_it_returns_m1():
    """If the launch pair L has squared gap below both others by a rational margin mu > 0, then
    the launch pair is strictly nearest."""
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
    """If two pairs have equal true squared gaps, no box certifies either over the other: the
    lower end of one is at most the upper end of the other."""
    with given(rab2 == rac2, rab2 <= Uab, Lac <= rac2):
        return show(Lac <= Uab)


rr, ro1, ro2b = (unknown(n) for n in ("rr", "ro1", "ro2b"))


@theorem
def the_three_routing_cases_are_exhaustive_and_exclusive():
    """At an exact state the router has three cases: M1 (r_L strictly below both others), M2
    (some other pair strictly below r_L), undecided (r_L equals the smallest other gap).  They
    are exhaustive and exclusive: with lo = min(r_o1, r_o2), exactly one of lo > rr, lo < rr,
    lo == rr holds."""
    with given(rr >= 0, ro1 >= 0, ro2b >= 0):
        lo = min(ro1, ro2b)
        if lo > rr:
            return show(lo > rr) and show(not (lo < rr)) and show(lo != rr)
        elif lo < rr:
            return show(lo < rr) and show(not (lo > rr)) and show(lo != rr)
        else:
            return show(lo == rr) and show(not (lo > rr)) and show(not (lo < rr))


def _sq_interval(lo, hi):
    """Interval of x^2 for x in [lo, hi]."""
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


_PAIRS = {(0, 1): "01", (0, 2): "02", (1, 2): "12"}


def _decide(boxes):
    """Nearest pair by strict squared margin, or ('undecided', None)."""
    iv = {p: _gap2(boxes[p[0]], boxes[p[1]]) for p in _PAIRS}
    best = None
    for p in _PAIRS:
        others = [q for q in _PAIRS if q != p]
        m = min(iv[q][0] for q in others) - iv[p][1]
        if m > 0 and (best is None or m > best[1]):
            best = (_PAIRS[p], m)
    return best if best else ("undecided", None)


def _route(boxes, launch):
    """Three-way routing.  M1 with a margin if the launch pair is certified strictly nearest;
    M2 with the candidate pairs if some other pair is certified strictly below it; else
    'undecided'.  Candidates are the pairs the box cannot exclude from the minimum."""
    iv = {_PAIRS[p]: _gap2(boxes[p[0]], boxes[p[1]]) for p in _PAIRS}
    others = [q for q in iv if q != launch]
    m = min(iv[q][0] for q in others) - iv[launch][1]
    if m > 0:
        return ("M1", m)
    if any(iv[q][1] < iv[launch][0] for q in others):
        top = min(iv[q][1] for q in iv)
        return ("M2", sorted(q for q in iv if iv[q][0] <= top))
    return ("undecided", None)


# A strict launch: binary {0,1} of gap 1, far body at distance 10 (squared gaps 1, 100, 81).
_strict = [(0, 0, 0), (1, 0, 0), (10, 0, 0)]
# An exact tie at r_01 = r_02 = 1 < r_12 = sqrt 2 (squared gaps 1, 1, 2).
_tie = [(0, 0, 0), (1, 0, 0), (0, 1, 0)]


@theorem
def a_strict_launch_pair_is_decided_by_a_thin_box():
    """Completeness for a strict minimum: on the strict state a thin box decides the pair and
    routes it to M1, while a wide box cannot decide it."""
    return (
        _decide([_box(c, Q(1, 100)) for c in _strict])[0] == "01"
        and _route([_box(c, Q(1, 100)) for c in _strict], "01")[0] == "M1"
        and _decide([_box(c, Q(5)) for c in _strict])[0] == "undecided"
    )


@theorem
def a_tie_between_the_candidates_is_routed_to_m2_with_the_candidates():
    """The tie case the task names: the two smallest gaps are equal (the exact tie state), and the
    launch pair is not one of them.  `decide` is undecided for every width, while `route` gives
    M2 with the two tied candidates 01, 02."""
    ok = _route([_box(c, Q(1, 1000)) for c in _tie], "12") == ("M2", ["01", "02"])
    ok = ok and _decide([_box(c, Q(1, 1000)) for c in _tie])[0] == "undecided"
    ok = ok and all(
        _decide([_box(c, Q(1, 2**k)) for c in _tie])[0] == "undecided" for k in range(1, 60)
    )
    return ok


@theorem
def a_tie_involving_the_launch_pair_is_where_the_router_is_undecided():
    """The other tie case: the launch pair L itself ties the smallest other gap.  `route(L)` is
    'undecided' (it is neither strictly nearest nor strictly above), while `route` for the third
    pair still works.  This is the set L4 section 9 item 3 asks about."""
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
    """Whether a next outward launch exists is a dichotomy; when it does, the minimum is strict or
    a tie; a tie involves the launch pair or not.  So every orbit is in exactly one of the four
    outcomes, and all four occur."""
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


# =============================================================================================
# Part 2.  The isosceles plane: concavity of the outer distance, and the pair criterion.
#
# Mirror plane x -> -x: a = (-x, y_a), b = (x, y_a), c = (0, y_c); equal masses m, m, third mass
# mu.  r = |a - b| = 2x, R = |Y| = |y_c - y_a| (the outer Jacobi distance), rho = r_ca = r_cb =
# sqrt(R^2 + r^2/4).  In this plane Y is always vertical, so the outer pair has zero spin and the
# radial equation has no centrifugal term.
# =============================================================================================

R, r, rho, m, m2, mut = (unknown(n) for n in ("R", "r", "rho", "m", "m2", "mu_iso"))
Rdd = unknown("R''")


@theorem
def the_isosceles_outer_distance_is_strictly_concave_wherever_it_is_positive():
    """The isosceles radial equation, cleared of denominators, is R'' rho^3 = -(2m + mu) R with
    rho > 0, so R'' < 0 wherever R > 0.  Hence R is concave on each arc between its zeros: it can
    meet a level at most twice on such an arc, and after an inward crossing R keeps falling until
    R = 0 (|Y| = 0)."""
    with given(
        rho > 0,
        m > 0,
        mut > 0,
        R > 0,
        Rdd * rho**3 == -(2 * m + mut) * R,
        example=[rho == 2, m == 1, mut == 1, R == 1, Rdd == Q(-3, 8)],
    ):
        return show(Rdd < 0)


@theorem
def the_pair_criterion_identity_is_four_times_the_gap_between_the_far_and_inner_squares():
    """With rho^2 = R^2 + r^2/4: 4 (rho^2 - r^2) = 4 R^2 - 3 r^2."""
    with given(rho * rho == R * R + r * r / 4):
        return show(4 * (rho * rho - r * r) == 4 * R * R - 3 * r * r)


@theorem
def the_pair_criterion_gives_the_order_below():
    """3 r^2 < 4 R^2 makes the launch pair strictly nearer than a far pair: r^2 < rho^2."""
    with given(rho * rho == R * R + r * r / 4, 3 * r * r < 4 * R * R):
        return show(r * r < rho * rho)


@theorem
def the_pair_criterion_gives_the_order_above_or_tie():
    """3 r^2 >= 4 R^2 makes the launch pair no nearer than a far pair: r^2 >= rho^2.  With
    equality it is the launch-pair tie (the router's undecided case)."""
    with given(rho * rho == R * R + r * r / 4, 3 * r * r >= 4 * R * R):
        return show(r * r >= rho * rho)


# The exact rational start of L4 section 6 (masses 1,1,1, S = 15): a = (-8,0), b = (8,0),
# c = (0,15).  r = 16, R = 15.  It is an outward launch of {a,b} with E < 0.
def _d2(p, q):
    return sum((x - y) ** 2 for x, y in zip(p, q, strict=True))


_A, _B, _C = (-8, 0), (8, 0), (0, 15)
_CMAB = (0, 0)  # midpoint of the equal-mass pair {a, b}


@theorem
def the_rational_launch_is_off_the_undecided_set_below():
    """At the L4 launch: r^2 = 256, R^2 = |C - CM_ab|^2 = 225, and the far gap is
    rho^2 = 289 = R^2 + r^2/4, as the mirror formula says.  3 r^2 = 768 < 900 = 4 R^2, so the
    launch pair {a,b} is strictly nearest and the router is decided (M1), not undecided.  This is
    the launched arc of the exact start, off the undecided set."""
    r2 = _d2(_A, _B)
    far2 = _d2(_A, _C)
    R2 = _d2(_CMAB, _C)
    return (
        r2 == 256
        and R2 == 225
        and far2 == 289
        and far2 == R2 + Q(r2, 4)
        and 3 * r2 < 4 * R2
        and r2 < far2
    )


@theorem
def the_rational_re_entry_is_off_the_undecided_set_above():
    """At the L4 re-entry, R = S = 15 and r > 19 (L4 section 6).  Then 3 r^2 > 3 * 361 = 1083 >
    900 = 4 * 225 = 4 S^2, so the far pair is strictly nearest: again off the undecided set."""
    with given(r > 19):
        return show(3 * r * r > 4 * 15 * 15)


# =============================================================================================
# Part 3.  The launch-pair tie is not reached by a rational isosceles state.
#
# In the mirror plane with rational coordinates, R = |y_c - y_a| and r = 2 x are both rational.
# The undecided set is 3 r^2 = 4 R^2, i.e. (2 R / r)^2 = 3, i.e. 2 R / r = root 3.  A positive
# rational cannot square to 3 (descent below), so no rational isosceles state is undecided.
# =============================================================================================


@theorem
def the_undecided_set_needs_two_R_squared_times_four_to_equal_three_r_squared():
    """3 r^2 = 4 R^2 with r > 0 is the same as (2 R)^2 = 3 r^2.  So an undecided state needs the
    rational number 2 R / r to have square 3."""
    with given(3 * r * r == 4 * R * R):
        return show(3 * (r * r) == (2 * R) * (2 * R))


@theorem
def no_rational_isosceles_state_lies_on_the_launch_pair_tie():
    """In the isosceles plane the launch pair is always {a,b} (the two far gaps are equal, so a far
    pair is never strictly nearest; L4 section 5).  The launch-pair tie is then {r = rho}, i.e.
    3 r^2 = 4 R^2, an undecided router state.  It needs 2 R / r = root 3, a positive rational whose
    square is 3.  There is none: write it p / s in lowest terms; p^2 = 3 s^2 forces 3 | p, then
    3 | s, a contradiction.  So the router is never undecided on a rational isosceles state.  Hand
    proof (descent); not formalised, since the language has no integer or divisibility step."""
    return sorry(
        "no rational squares to 3: 2 R / r = root 3 is impossible for rational R, r > 0 (descent, "
        "hand). Hence the launch-pair tie is unreachable on a rational isosceles state."
    )


# =============================================================================================
# Part 4.  A5'.  The compact passage C has four clauses.
# =============================================================================================


def _mul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return tuple(
        tuple(sum(A[i][k] * B[k][j] for k in range(m)) for j in range(p)) for i in range(n)
    )


_rho = ((Q(1), Q(0)), (Q(0), Q(-1)))
_rot = ((Q(3, 5), Q(-4, 5)), (Q(4, 5), Q(3, 5)))  # cos=3/5, sin=4/5
_rot_inv = ((Q(3, 5), Q(4, 5)), (Q(-4, 5), Q(3, 5)))


@theorem
def a5_prime_reversibility_matrix_model():
    """A5'(iii) model.  For a rotation P and the reflection rho = diag(1,-1):
    rho P rho = P^{-1}, while rho P != P rho.  So the correct condition is rho C rho = C^{-1};
    'commutes with rho' would force C = C^{-1}, an involution, which a near-identity compact
    passage is not."""
    lhs = _mul(_mul(_rho, _rot), _rho)
    return lhs == _rot_inv and _mul(_rho, _rot) != _mul(_rot, _rho)


Rp = unknown("Rp")


@theorem
def the_time_reversal_swaps_the_two_halves_of_the_section():
    """A5'(iii) typing.  rho = (q, v) -> (q, -v) sends R' -> -R', so it swaps Sigma_+ = {R=S,
    R'>0} and Sigma_- = {R=S, R'<0}.  Hence rho C rho : Sigma_+ -> Sigma_- and C^{-1} : Sigma_+
    -> Sigma_-, so 'rho C rho = C^{-1}' is well typed.  The scalar fact R' -> -R' is one line."""
    with given(Rp > 0):
        return show(-Rp < 0) and show(0 - (0 - Rp) == Rp)


def _preserves(M, lin):
    return tuple(sum(lin[i] * M[i][j] for i in range(len(lin))) for j in range(len(M[0]))) == tuple(
        lin
    )


@theorem
def a5_prime_integral_carry_model():
    """A5'(iv) model.  If l = L~ is a linear functional kept by P and by C, then it is kept by
    F = C P and by C^{-1}.  So every level of L~ is invariant under F, the carry the planar
    assembly needs."""
    lin = (Q(1), Q(2))
    ident = ((Q(1), Q(0)), (Q(0), Q(1)))
    P = ident
    C = ((Q(1), Q(-2)), (Q(0), Q(2)))
    Cinv = ((Q(1), Q(1)), (Q(0), Q(1, 2)))
    return (
        _preserves(P, lin)
        and _preserves(C, lin)
        and _mul(C, Cinv) == ident
        and _mul(Cinv, C) == ident
        and _preserves(_mul(C, P), lin)
        and _preserves(Cinv, lin)
    )


@theorem
def a5_prime_existence_on_the_admissible_set():
    """A5'(i).  Every admissible launch returns to the section: C is defined on the whole
    admissible set.  This is node S2 existence; the no-return case is the compact tail
    NB(d, S1).  Open."""
    return sorry(
        "A5'(i): C defined on the admissible set (every admissible launch returns to R = S); "
        "node S2, tail case is NB(d,S1)"
    )


@theorem
def a5_prime_regularity_injectivity_and_continuity():
    """A5'(ii).  C is injective and continuous (Poincare-map facts: IFT for the return time at a
    transversal crossing, and a transversal section meets each half-orbit at most once).  Hand
    proof, not formalised."""
    return sorry("A5'(ii): C injective and continuous (Poincare-map regularity; hand, standard)")


@theorem
def a5_prime_reversibility_from_the_time_reversal():
    """A5'(iii).  On the true flow, rho Phi_t rho = Phi_{-t} and rho(S) = S give
    rho C rho = C^{-1} (the forward return time of rho x equals the backward return time of x).
    The matrix model and the typing are checked; the flow derivation is the hand join J-rev."""
    return sorry("A5'(iii): rho C rho = C^-1 on the true flow (join J-rev)")


@theorem
def a6_exact_second_integral():
    """A6.  An exact second integral L~ = L + O(S^-3) of the planar 4D return map, kept by P and
    C, with 3D levels.  Lemma NS shows the perturbative invariant-torus route needs it.  Open, not
    refuted."""
    return sorry("A6: exact second integral of the planar return map; open, not refuted")


# =============================================================================================
# Part 5.  A6, A4 and Lemma NS (the perturbative route needs A6), and the spatial obstruction.
# =============================================================================================


def _ceil_q(x):
    return -((-x).__floor__())


@theorem
def a_long_enough_integer_vector_stretches_any_difference_past_two_pi():
    """Lemma NS arithmetic.  If two frequency vectors differ by delta != 0 in a coordinate, then
    k = (N, 0), N = ceil(7/|delta|), has N|delta| >= 7 > 2 pi.  The last step uses pi < 22/7
    (Archimedes, recalled)."""
    if not Q(44, 7) < 7:
        return False
    for delta in (Q(1, 3), Q(-2, 7), Q(1, 1000), Q(5), Q(1, 10**6)):
        N = _ceil_q(Q(7) / abs(delta))
        if not N * abs(delta) >= 7:
            return False
    return True


@theorem
def kam_tori_do_not_separate_the_four_dimensional_section():
    """Lemma NS.  Non-resonant invariant 2-tori of the 4D return map do not separate it.  Hand
    proof from recalled topology (Hurewicz-Wallman; Poschel's KAM homeomorphism), not read.  So
    on the perturbative route A6 is necessary, not only sufficient."""
    return sorry("Lemma NS: KAM 2-tori of a 4D map do not separate (recalled topology)")


@theorem
def the_planar_reduced_section_is_four_dimensional():
    """Planar three bodies after the centre of mass: 8 -> 6 -> 3 degrees of freedom; energy level
    5; section 4.  A 2-torus is codimension 2 in the section (does not separate) and codimension 1
    in a level of an exact integral (does)."""
    dofs = (8 - 1 - 1) // 2
    level = 2 * dofs - 1
    section = level - 1
    return (dofs, level, section, section - 2, (2 * (dofs - 1) - 1) - 2) == (3, 5, 4, 2, 1)


@theorem
def the_spatial_phase_space_count_at_fixed_J_and_L():
    """The spatial raw phase-space count: 18 -> 12 after the centre of mass, 6 degrees of freedom,
    section 10, 7 after fixing J, 6 after fixing L.  This last number is 6, NOT 4: the count alone
    does not reduce the spatial section to 4D.  The 4D-ness of the *slow* section is the read join
    J-spatial (assembly leaf section 7), which is why Lemma NS applies already WITH A6.  The name
    records the raw count, not the slow reduction."""
    phase = 18 - 3 - 3
    dofs = phase // 2
    section = 2 * dofs - 2
    after_J = section - 3
    after_L = after_J - 1
    return (phase, dofs, section, after_J, after_L) == (12, 6, 10, 7, 6)


@theorem
def a4_invariant_graphs_of_one_autonomous_map():
    """A4.  On each level of the A6 integral, two disjoint invariant graphs enclosing the launches.
    Moser for one autonomous map would supply them from twist; constants not computed; the twist
    rests on J8'.  Hypothesis, open."""
    return sorry("A4: invariant graphs of one autonomous map on each level of the A6 integral")


# =============================================================================================
# Part 6.  The no-next-launch case (the compact tail) and its oscillatory alternative.
# =============================================================================================

_pu, _cB, _Sig = (unknown(n) for n in ("pu", "cB", "Sig"))


@theorem
def the_oscillatory_alternative_is_vanishing_margin_or_unbounded_radius():
    """Case 4 (no next launch).  On a bounded window the turn sandwich u R >= c B_min gives: a
    radius ceiling Sigma yields the margin floor c B_min/Sigma; a margin <= e forces a radius
    >= c B_min/e.  So a vanishing margin is an unbounded radius, which is the oscillatory
    alternative, produced instead of declaring a margin."""
    with given(_cB > 0, _Sig > 0, _pu > 0, _pu * _Sig <= _cB):
        return show(_pu <= _cB / _Sig) and show(_cB / _pu >= _Sig)


@theorem
def the_compact_tail_certificate_is_the_spin_floor():
    """Case 4 with no crossing at any later time: the orbit stays compact for ever, and S2 must
    return the Pi_1 certificate NB(d, S1), equivalently a spin floor |ell_P(t)| >= sigma_0 > 0 for
    all time.  Node S2 (core c5), open.  The H fleet owns the all-time diameter interface."""
    return sorry("the compact tail: spin floor / NB(d,S1) for all time (S2, core c5)")
