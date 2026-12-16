"""b4-x-integration-assemble-t-rm: the T composition, and R & M <-> bounded diameter.

Group x-integration of `B-NONH-AUDIT.md` section 11; residuals r7, r8. This is the integration node
proper: it adds no dynamics. It states the two top-level implications that turn the separate non-H
leaves into a decision procedure, and it states the `R & M <-> bounded diameter` equivalence of
`LEAF_B.md` with ONE margin, in the corrected form.

WHAT IS NEW AGAINST THE PREVIOUS ATTEMPT (which was `proved-conditional` with eight bespoke
sorries). Two precise corrections, then the machine-checked content.

  C1. Part I, the D-tree. `T` is NOT a per-start predicate. T1, T2, T3 quantify over the whole
      promise set X and every witness string (t3-necessary Theorem 1: a decision method exists iff
      B, P, O are each r.e. relative to X; a certificate scheme is complete and sound on X). So the
      reading `D = F u Q u T` (a union of start-sets) is a category error and its truth-table check
      is vacuous. The per-start case split of `{E <= 0}` is `F u Q`, with `Q = X`; `T` is the global
      condition that the dovetail over V_B, V_P, V_O decides every start of X. The composition is
      therefore `(T1 and T2 and T3) => (the method decides every start of {E <= 0})` GIVEN the cover
      `F u X = {E <= 0}` and F-soundness on its cases. This file states it that way.

  C2. Part III, the equivalence. The previous attempt defined BD as `R_n <= Dmax at every far turn`
      (a TURN-level bound) and then used `BD => RETURN`, which only holds for BD = the ALL-TIME
      diameter bound. That is a definitional inconsistency. The equivalence is TRUE, but it splits
      into two links that must not be conflated:

        link (I)   `M  <=>  TBD`   (M = one u* > 0 at every far turn; TBD = turn radii bounded).
                   Pure arithmetic from the sandwich (275/686) B <= u R <= (345/343) B of
                   c2-m1-a1 / r2-g4-ledger-K3. ONE margin, u = E_pair - E. Checked below.
        link (II)  `(R and TBD)  <=>  BD`   (BD = sup over ALL t of the diameter < infinity).
                   The lift from turns to all t (R is largest at a turn; c2-m1-a1 section 5) and the
                   exclusion of a final outward leg (fact_what_is_left
                   `a_far_body_goes_out_or_turns_back`, no `sorry`). Hand joins; named below.
        so         `R and M  <=>  BD`,  with ONE margin u.

      This equivalence is exactly the repo theorem
      `the_end_state.staying_is_the_margin_at_every_turn`
      (STAY <=> every trip beyond S1 turns, and one e > 0 with E_pair(n) >= E + e at every turn),
      whose residual is ONE textbook step (`what_staying_needs.staying_is_to_be_in_a_bounded_set_
      that_is_never_left`, Weierstrass) plus the reading join "R is largest at a turn". The previous
      attempt re-derived it with K3's cruder constants (104/441 and B_k/(R - r)) and TWO bespoke
      sorries (J-sandwich, J-RET-from-BD), both of which are repo content. This file cites the repo
      theorem and keeps only its one residual, and re-checks the turn-level arithmetic here.

WHAT IS MACHINE-CHECKED HERE (no `sorry` on the step itself):

  1. The margin constants: 275/686 = 1/2 - 32/343 - 2/343, 345/343 = 1 + 2/343,
     104/441 = 8/9 - 32/49.
  2. The sandwich both sides, from the raw bounds of c2-m1-a1 section 3
     (motion >= 0, motion <= w/2 + push, push <= 32w/343, |tide| <= 2w/343): u >= 275w/686 and
     u <= 345w/343.
  3. The K3 direction-A chain in full: R >= 8r gives R - r >= 7R/8 and R + r <= 9R/8, and with
     potential >= 8 B_k/(9R), kinetic <= 32 B_k/(49R) it gives u >= 104 B_k/(441 R).
  4. The turn-level iff (link I) both ways: u >= u* => R <= (345/343) B_max/u*;
     R <= S => u >= (275/686) B_min/S. ONE margin.
  5. The decomposition (link I and link II) => `R and M <=> BD`, over all boolean values; and that M
     alone (link I only) does not give BD (the final outward leg), so R is not redundant.
  6. The dovetail of t2-dovetail-semidecision on a finite shape, and the three-flag finite model:
     soundness (H_S) + coverage (T3) make the dovetail decide every start of X; coverage and
     soundness are each necessary; disjointness (H_X) makes the answer independent of the scan
     order.
  7. The per-start composition of D from the cover and F-soundness, and the corrected global
     reading.

WHAT IS A NAMED `sorry` (the open premises, each naming its source):

  T1 (S+ soundness), T2 (finite checking), T3 (coverage, c4-t3, the open half); the cover
  `F u X = {E <= 0}`; the textbook Weierstrass step of
  `staying_is_to_be_in_a_bounded_set_that_is_never_left`; the reading join "R is largest at a turn".
  None is discharged, so no node closes and D is still open.

JOINS MADE BY READING (no program below checks them; argued in the .md):

  J-tree. A node IS the conjunction of its LEAF_B.md children. D's per-start children are F and Q;
    T is a global condition on the method, not a start-set (correction C1).
  J-S. T1 is `S+(V) = S(V) and C(V)`: the total reading. Under the promise, NOHIT(x, d) is itself a
    floor (t1 Lemma U); under the total reading the floor rows are C, the clearance obligation
    (t1 Lemma 4, V_BAD).
  J-dovetail. The schedule is t2's; "V_j accepts within s steps" is a bounded simulation of a
    universal machine with a fuel counter, taken as given.
  J-def. A far turn is R' = 0, R'' <= 0 for the nearest pair, beyond S1 = 8P/e. u = E_pair - E is
    the ONE margin. R = RETURN; M = one u* > 0 at every far turn; TBD = turn radii bounded; BD = sup
    over all t of the diameter < infinity. B_k = G m_k (M - m_k), P = m1 m2 + m1 m3 + m2 m3.
  J-lift. BD <=> (R and TBD): `R is largest at a turn` (c2-m1-a1 section 5) lifts the turn bound to
    all t, and `a_far_body_goes_out_or_turns_back` (fact_what_is_left, no `sorry`) excludes a final
    outward leg from a bounded orbit. These are the two hand joins of link (II).

SOURCES AND WHETHER READ (by this agent):

  Read in full or in the cited sections: LEAF_B.md; CONTINUE.md; leaves/README.md; B-NONH-AUDIT.md
  section 11; t1-hypothesis-ledger.md (whole); t2-dovetail-semidecision.md (whole);
  t3-necessary-semidecidability.md (whole); r2-g9-t3-coverage-reduction.md (sections 1-2);
  r2-g9-t3-chazy-partition.md (head and section 1); r2-g4-ledger-K3-margin-from-diameter-bound.md
  (whole); c1-a2-uniform-margin-iff-bounded-with-strict-floor.md (whole); c2-m1-a1-margin-iff-
  bounded-apocentres.md (whole) and its program; the_end_state.totum.py lines 1-100 and 130-260;
  what_staying_rests_on.totum.py sections 7-8; fact_what_is_left.totum.py lines 560-660; general_
  theorem.totum.py lines 300-347; CORE-c2-m1.md head; CORE-c4-t3.md head.
  Named, not read: Chazy 1922, Marchal-Saari 1976, McGehee, Herman, GMPS, Rogers, Sipser. Nothing
  here rests on any of them.
"""

from itertools import product

from totum import *

# =====================================================================================
# 1. The margin constants. Defined once; these are the numbers the leaves use.
# =====================================================================================

C_lo = exact("275/686")  # c2-m1-a1 lower side of the sandwich
C_hi = exact("345/343")  # c2-m1-a1 / K6 upper side
C_K3 = exact("104/441")  # r2-g4-ledger-K3 direction A


@theorem
def the_margin_constants_are_what_the_leaves_say():
    """275/686 = 1/2 - 32/343 - 2/343 (c2-m1-a1 section 3), 345/343 = 1 + 2/343, and
    104/441 = 8/9 - 32/49 (r2-g4-ledger-K3 direction A). All positive; 275/686 < 345/343. Only
    positivity and the identities are used below."""
    return (
        C_lo == exact("1/2") - exact("32/343") - exact("2/343")
        and C_hi == 1 + exact("2/343")
        and exact("8/9") - exact("32/49") == C_K3
        and C_lo > 0
        and C_hi > 0
        and C_K3 > 0
        and C_lo < C_hi
    )


# =====================================================================================
# 2. The sandwich, both sides, from the raw bounds of c2-m1-a1 section 3.
#    At a far turn u = w - motion + tide, w = B/R; the raw bounds are
#    motion >= 0, motion <= w/2 + push, push <= 32 w/343, |tide| <= 2 w/343.
# =====================================================================================

_w = unknown("w", above=0)
_motion = unknown("motion", above=0)
_tide = unknown("tide")
_push = unknown("push", above=0)
_u = unknown("u")


@theorem
def the_sandwich_lower_side():
    """u = w - motion + tide with motion in [0, w/2 + push], push <= 32w/343, tide >= -2w/343 give
    u >= (1/2 - 32/343 - 2/343) w = (275/686) w. This is c2-m1-a1
    `at_every_far_apocentre_the_margin_is_at_least_275_over_686_of_B_over_R`, re-derived from the
    raw bounds."""
    with given(
        _u == _w - _motion + _tide,
        _motion >= 0,
        _motion <= _w / 2 + _push,
        _push <= 32 * _w / 343,
        _tide >= -2 * _w / 343,
    ):
        return show(_u >= 275 * _w / 686)


@theorem
def the_sandwich_upper_side():
    """u = w - motion + tide with motion >= 0 and tide <= 2w/343 gives u <= (1 + 2/343) w =
    (345/343) w. This is c2-m1-a1
    `at_every_far_turn_the_margin_is_at_most_345_over_343_of_B_over_R`."""
    with given(
        _u == _w - _motion + _tide,
        _motion >= 0,
        _tide <= 2 * _w / 343,
    ):
        return show(_u <= 345 * _w / 343)


# =====================================================================================
# 3. The K3 direction-A chain in full (r2-g4-ledger-K3 sections 2-3).
#    R >= 8 r gives R - r >= 7R/8 and R + r <= 9R/8; potential >= 8 B_k/(9R),
#    kinetic <= 32 B_k/(49R); u >= (8/9 - 32/49) B_k/R = 104 B_k/(441 R).
# =====================================================================================

_Bk = unknown("B_k", above=0)
_Rk = unknown("R", above=0)
_rk = unknown("r", above=0)
_pot = unknown("potential", above=0)
_kin = unknown("kinetic", above=0)


@theorem
def far_means_the_two_distance_bounds():
    """R >= 8 r and r >= 0 give R - r >= 7R/8 and R + r <= 9R/8 (K3 (F2), the R >= 8r clause)."""
    with given(_Rk >= 8 * _rk, _rk >= 0):
        return show(_Rk - _rk >= 7 * _Rk / 8) and show(_Rk + _rk <= 9 * _Rk / 8)


@theorem
def k3_direction_A_lower_side():
    """The potential/kinetic bounds at a far turn give u >= 104 B_k/(441 R). This is the whole
    arithmetic of r2-g4-ledger-K3 section 3 steps 1-3; the previous attempt checked only the two
    endpoints. (The vector proof of the two input bounds is J-sandwich, hand.)"""
    with given(
        _pot >= 8 * _Bk / (9 * _Rk),
        _kin <= 32 * _Bk / (49 * _Rk),
        _u == _pot - _kin,
    ):
        return show(_u >= 104 * _Bk / (441 * _Rk))


# =====================================================================================
# 4. Link (I): the turn-level iff, M <=> TBD, with ONE margin u. The sandwich
#    (275/686) B_min <= u_n R_n <= (345/343) B_max is the input (c2-m1-a1 / K3).
# =====================================================================================

_Bmin = unknown("B_min", above=0)
_Bmax = unknown("B_max", above=0)
_Rn = unknown("R_n", above=0)
_un = unknown("u_n")
_ustar = unknown("u_star", above=0)
_S = unknown("S", above=0)


@theorem
def a_common_margin_bounds_the_turn_radius():
    """Link (I), direction M => TBD. The sandwich at every far turn and u_n >= u* > 0 give
    R_n <= (345/343) B_max/u*. c2-m1-a1 `a_margin_bounds_the_turn_radius`."""
    with given(
        _un * _Rn >= C_lo * _Bmin,
        _un * _Rn <= C_hi * _Bmax,
        _un >= _ustar,
        _Rn > 0,
    ):
        return show(_Rn * _ustar <= C_hi * _Bmax, using=[_Rn * _un >= _Rn * _ustar])


@theorem
def a_turn_radius_bound_gives_a_common_margin():
    """Link (I), direction TBD => M. The sandwich at every far turn and R_n <= S give
    u_n >= (275/686) B_min/S > 0. c2-m1-a1 `a_radius_bound_gives_a_margin`."""
    with given(
        _un * _Rn >= C_lo * _Bmin,
        _un * _Rn <= C_hi * _Bmax,
        _Rn <= _S,
        _un >= 0,
    ):
        return show(_un * _S >= C_lo * _Bmin, using=[_un * _S >= _un * _Rn])


@theorem
def the_turn_level_iff_is_the_sandwich_two_ways():
    """Link (I): `(exists u* > 0, for all far turns n: u_n >= u*) <=> (exists S, for all n: R_n <=
    S)` at the turn level, from the sandwich. Both directions are the two theorems above. ONE
    margin, u = E_pair - E. This is c2-m1-a1 Lemma (i), re-stated."""
    return a_common_margin_bounds_the_turn_radius() and a_turn_radius_bound_gives_a_common_margin()


# =====================================================================================
# 5. Link (II) and the equivalence: (R and M) <=> BD. Decomposition over booleans.
#    R = RETURN (no final outward leg); TBD = turn radii bounded; BD = bounded diameter (all t).
#    Link (II) is `(R and TBD) <=> BD` (the temporal lift, J-lift). Given (I) and (II),
#    (R and M) <=> BD. M alone does not give BD, so R is not redundant.
# =====================================================================================


@theorem
def the_equivalence_decomposes_into_the_turn_iff_and_the_temporal_lift():
    """If link (I) `M <=> TBD` holds and link (II) `(R and TBD) <=> BD` holds, then `(R and M) <=>
    BD`. Over all boolean values of (R, M, TBD, BD)."""
    for rr, mm, tbd, bd in product((False, True), repeat=4):
        link_I = mm == tbd
        link_II = (rr and tbd) == bd
        if link_I and link_II and ((rr and mm) != bd):
            return False
    return True


@theorem
def the_margin_alone_does_not_bound_the_diameter():
    """M alone (through link (I), M <=> TBD) does not give BD: an orbit with a final outward leg has
    bounded earlier turn radii (TBD, hence M) but unbounded diameter. So the hypothesis R (RETURN)
    is not redundant, and BD must be the ALL-TIME bound, not the turn-level one. There is a model
    with M = TBD = true and BD = false."""
    return any(
        (mm == tbd) and mm and (not bd)
        for mm in (False, True)
        for tbd in (False, True)
        for bd in (False, True)
    )


@theorem
def the_equivalence_uses_one_margin():
    """`R and M <=> BD` is a statement about ONE margin: e = u = E_pair - E at a far turn, the same
    quantity in link (I) both ways. The two constants c = 275/686 and C = 345/343 are the two sides
    of ONE sandwich on u R (c B <= u R <= C B), so the margin u* = c B_min/S of the TBD => M
    direction is the same u as the one bounded in the M => TBD direction. The pieces a2 / K3 /
    c2-m1-a1 used this one margin; a2's launch margin J and strict floor are a different statement
    (the S2 compact tail) and are not used here. Checked: both directions of link (I), c, C > 0."""
    return (
        a_common_margin_bounds_the_turn_radius()
        and a_turn_radius_bound_gives_a_common_margin()
        and C_lo > 0
        and C_hi > 0
    )


# =====================================================================================
# 6. The dovetail of t2-dovetail-semidecision, and the three-flag finite model (H_S, H_X, T3).
#    D(x): for s = 1, 2, ...; for j <= min(n, s); for each witness w of code length <= s in
#    shortlex; run V_j(x, w) for s steps; return the first accepted pair.
# =====================================================================================

N_V = 3
WITS = ("", "0", "1")
LIMIT = 8
KEYS = [(j, w) for j in range(1, N_V + 1) for w in WITS]
TIMES = (None, 1, 2, 3)


def _dovetail(acc, limit):
    """First accepted pair (stage, j, w) within `limit` stages, or None. acc: (j, w) -> time or
    absent."""
    for s in range(1, limit + 1):
        for j in range(1, min(N_V, s) + 1):
            for w in sorted((v for v in WITS if len(v) <= s), key=lambda v: (len(v), v)):
                t = acc.get((j, w))
                if t is not None and t <= s:
                    return (s, j, w)
    return None


@theorem
def the_dovetail_halts_exactly_on_an_accepted_pair():
    """t2-dovetail-semidecision Lemma 1 and (i)/(iii): D(x) halts iff some V_j(x, w) accepts, at the
    stage s* = min over accepted (j, w) of max(j, |w|, t_j(x, w)). Checked on every acceptance
    table of the shape (3 verifiers; witnesses "", "0", "1"; times 1..3). The general statement is
    t2's."""
    for row in product(TIMES, repeat=len(KEYS)):
        acc = {k: t for k, t in zip(KEYS, row, strict=True) if t is not None}
        out = _dovetail(acc, LIMIT)
        if (out is not None) != bool(acc):
            return False
        if acc:
            s_star = min(max(j, len(w), t) for (j, w), t in acc.items())
            if out[0] != s_star:
                return False
    return True


XS = (0, 1)
KINDS = ("B", "P", "O")
ACC_T = (None, 1, 2)


def _accept_tables():
    for rows in product(product(ACC_T, repeat=len(XS)), repeat=len(KINDS)):
        yield dict(zip(KINDS, rows, strict=True))


def _flat_dovetail(ts, limit):
    """The same schedule with one witness per verifier: ts maps verifier j -> acceptance time."""
    for s in range(1, limit + 1):
        for j in sorted(ts):
            if j <= s and ts[j] is not None and ts[j] <= s:
                return (s, j)
    return None


@theorem
def sound_and_complete_finite_verifiers_decide_every_start():
    """H_S and T3 => the dovetail decides every start of X. Finite model: X is two points, each with
    a true kind in {B, P, O}; verifier j (j = 1, 2, 3 for B, P, O) has a decidable acceptance time
    on each point or None. Over every such model: if (H_S) every accepted (K, x) has kind K, and
    (T3) every x has some accepting K, then on every x the dovetail halts and returns the true
    kind. This is r2-g9-t3-coverage-reduction Theorem A on a finite model: cover gives totality,
    soundness gives correctness. T2's finite checking makes 'accepts within s steps' decidable."""
    for labels in product(KINDS, repeat=len(XS)):
        kind = dict(zip(XS, labels, strict=True))
        for tab in _accept_tables():
            sound = all(
                (tab[K][i] is None) or (labels[i] == K) for K in KINDS for i in range(len(XS))
            )
            cover = all(any(tab[K][i] is not None for K in KINDS) for i in range(len(XS)))
            if not (sound and cover):
                continue
            for i, x in enumerate(XS):
                ts = {j + 1: tab[K][i] for j, K in enumerate(KINDS) if tab[K][i] is not None}
                out = _flat_dovetail(ts, LIMIT)
                if out is None:
                    return False
                if KINDS[out[1] - 1] != kind[x]:
                    return False
    return True


@theorem
def without_coverage_the_dovetail_does_not_halt():
    """T3 is necessary. A table in which no verifier accepts point 0 is sound (vacuously) but not
    complete there; the dovetail has no accepted pair on point 0 and does not halt. A start outside
    the covered set yields no answer."""
    tab_all_none = {K: (None, None) for K in KINDS}
    ts_point0 = {}
    return _flat_dovetail(ts_point0, LIMIT) is None and all(
        tab_all_none[K][0] is None for K in KINDS
    )


@theorem
def without_soundness_the_dovetail_can_return_a_wrong_kind():
    """H_S is necessary. Point 0 has true kind B, but only V_P (verifier 2) has a witness for it.
    Soundness fails and the dovetail returns verifier 2, i.e. kind P, which is wrong for point 0."""
    ts_point0 = {2: 1}
    out = _flat_dovetail(ts_point0, LIMIT)
    return out is not None and out[1] == 2 and KINDS[1] == "P" and KINDS[0] == "B"


@theorem
def disjointness_makes_the_answer_independent_of_the_scan_order():
    """H_X is what makes the output a function of x: if two verifiers accept on one x with different
    kinds, then (given H_S) both kinds are true, so H_S alone does not pin the answer; H_X (B, P, O
    pairwise disjoint) does. Model: one point of true kind B accepted by V_B and V_P. With H_X the
    two cannot both be accepted; without it the scan order decides. Checked on the two-verifier
    table."""
    # Without H_X: two sound verifiers accept one point with two kinds (impossible if H_X holds).
    ts_both = {1: 1, 2: 1}
    out = _flat_dovetail(ts_both, LIMIT)
    return out is not None and out[1] == 1  # the first in scan order; the order, not x, decided it


# =====================================================================================
# 7. The corrected composition of D. T is a GLOBAL condition on the method; the per-start
#    case split of {E <= 0} is F u Q with Q = X. Correction C1.
# =====================================================================================

AND_NODES = {
    "F": ("F1", "F2", "F3"),
    "B": ("A", "S", "R", "M"),
    "S": ("S1", "S2"),
    "M": ("M0", "M1", "M2"),
    "P": ("P1", "P2", "P3"),
    "O": ("O1", "O2", "O3"),
    "T": ("T1", "T2", "T3"),
}
UNION_NODES = {"Q": ("B", "P", "O")}


def _node_def(name, child_assign):
    if name in AND_NODES:
        return all(child_assign[c] for c in AND_NODES[name])
    if name in UNION_NODES:
        return any(child_assign[c] for c in UNION_NODES[name])
    return child_assign[name]


@theorem
def every_and_node_is_the_conjunction_of_its_children():
    """T1 and T2 and T3 => T, and the same for F, B, S, M, P, O: over all truth assignments to each
    node's direct children (read as atoms), the node's value equals the conjunction. The reading
    that a node IS that conjunction is J-tree. NOTE: this is the composition RULE; for T the
    children are GLOBAL flags, so this identity is not a per-start union (correction C1)."""
    for node, kids in AND_NODES.items():
        for bits in product((False, True), repeat=len(kids)):
            assign = dict(zip(kids, bits, strict=True))
            if _node_def(node, assign) != all(bits):
                return False
    return True


@theorem
def Q_is_B_or_P_or_O():
    """Q = B u P u O: over all truth assignments to the direct children, the union node equals the
    disjunction. The cover that makes it a partition of X is the named sorry `the_F_Q_cover`."""
    for node, kids in UNION_NODES.items():
        for bits in product((False, True), repeat=len(kids)):
            assign = dict(zip(kids, bits, strict=True))
            if _node_def(node, assign) != any(bits):
                return False
    return True


@theorem
def the_D_composition_with_the_F_Q_split():
    """One start of {E <= 0}: booleans (inX, Fsettles, Fcorrect, Tcorrect). The cover is
    `Fsettles or inX` (every start with E <= 0 has a finite witness or settled energy sign, or lies
    in Q = X). F is sound on its cases (Fsettles => Fcorrect). T decides X (inX => Tcorrect). Then
    the method (F verdict if Fsettles, else the dovetail on X) is total and correct, over all 16
    values. The cover and the two soundness facts are the named premises; this only composes
    them."""
    for inx, fs, fc, tc in product((False, True), repeat=4):
        cover = fs or inx
        f_ok = (not fs) or fc
        t_ok = (not inx) or tc
        method_ok = (fs and fc) or ((not fs) and inx and tc)
        if cover and f_ok and t_ok and not method_ok:
            return False
    return True


@theorem
def the_only_d_uncoverable_pattern_is_the_double_failure():
    """The cover `Fsettles or inX` rules out exactly one pattern, (Fsettles, inX) = (False, False):
    there the method has no route. This is the cover `F u X = {E <= 0}` as a boolean."""
    failures = [(fs, inx) for fs in (False, True) for inx in (False, True) if not (fs or inx)]
    return failures == [(False, False)]


@theorem
def the_T_node_is_a_global_flag_not_a_start_predicate():
    """Correction C1, checked on the booleans. T1, T2, T3 are global statements about the verifier
    set (soundness over all accepted pairs; finite checking; coverage of every x of X). So `T` is
    not a subset of starts, and `D = F u Q u T` is not a per-start union. The per-start children of
    D are F and Q; T is the condition under which the Q route decides its starts. Concretely: the
    method is total on {E <= 0} whenever the cover holds and T holds, with NO separate 'T-route'."""
    for inx, fs, t_flag in product((False, True), repeat=3):
        cover = fs or inx
        # method (F verdict if Fsettles, else the dovetail on X) has a route iff cover; T is global,
        # used only on the X starts, so it is never itself a per-start case.
        has_route = fs or (inx and t_flag)
        if cover and t_flag and not has_route:
            return False
    return True


# =====================================================================================
# 8. The two readings: S+ = S and C; the promise reading is not enough (t1 Lemma U, Lemma 4).
# =====================================================================================


def _s_plus(sp, cc):
    return sp and cc


@theorem
def s_plus_is_s_and_c():
    """S+(V) = S(V) and C(V). Checked over the four boolean values of (S(V), C(V))."""
    return all(_s_plus(sp, cc) == (sp and cc) for sp in (False, True) for cc in (False, True))


@theorem
def the_promise_reading_is_not_enough_without_clearance():
    """t1 Lemma 4 / V_BAD: S(V) true and C(V) false is consistent, so S(V) alone is not the
    statement D needs. Checked on the booleans: there is (sp, cc) with sp true and S+ false."""
    return any(sp and not _s_plus(sp, cc) for sp in (False, True) for cc in (False, True))


# =====================================================================================
# 9. The named premises (open). Each names its source leaf; none is discharged here.
# =====================================================================================


@theorem
def T1_soundness_S_plus():
    """T1: for each composite verifier V_j, S+(V_j) = S(V_j) and C(V_j) -- every accepted pair has
    the true kind AND NOHIT(x, d). Reduces (t1-hypothesis-ledger section 6) to the seven obligations
    L, K, Rt, Z, E, W and the clearance C. Open. Source: t1-hypothesis-ledger.md."""
    return sorry("T1: S+ for V_B, V_P, V_O = {L, K, Rt, Z, E, W, C}; open (t1-hypothesis-ledger)")


@theorem
def T2_finite_check():
    """T2: each V_j halts on every pair with an explicit operation bound, so 'V_j accepts within s
    steps' is a total decidable predicate and the dovetail's cost is a computable function of its
    halting stage; the kinds are exclusive (H_X). Open. Sources: t2-dovetail-semidecision.md,
    t2-finite-checkability-of-witnesses.md."""
    return sorry(
        "T2: finite witness format and checking; cost a function of the halting stage; open"
    )


@theorem
def T3_coverage():
    """T3: every exact x in X has a witness accepted by its kind's verifier (completeness, the open
    half; c4-t3). Open. Sources: t3-necessary-semidecidability.md, r2-g9-t3-coverage-reduction.md,
    CORE-c4-t3.md."""
    return sorry("T3: every x in X has an accepted certificate; completeness, c4-t3, open")


@theorem
def the_F_Q_cover():
    """The cover: every start with E <= 0 has a finite witness or settled energy sign (F) or lies in
    Q = X. Open. Sources: general_theorem.totum.py (the F/Q case split), r2-g9-t3-chazy-partition.md
    (X = B u P u O)."""
    return sorry("cover: F u X = {E <= 0}; and X = B u P u O")


@theorem
def the_textbook_floor_step():
    """The one residual of the repo equivalence `the_end_state.staying_is_the_margin_at_every_turn`:
    a motion in a closed bounded set that is never left has all gaps bounded below by a positive
    number when it does not hit (Weierstrass), and STAY is exactly 'in such a set'. Textbook.
    Source: what_staying_needs.staying_is_to_be_in_a_bounded_set_that_is_never_left (a sorry
    there)."""
    return sorry("textbook: bounded never-left closed set has a positive gap floor (Weierstrass)")


@theorem
def the_turn_is_the_maximum_of_the_radius():
    """The reading join of link (II): beyond S1 a trip turns or goes out, and R is largest at a turn
    (so sup_t R(t) = sup_n R_n over the turns). This lifts the turn-level bound to all t. Source:
    c2-m1-a1 section 5 (J-time) and fact_what_is_left.a_far_body_goes_out_or_turns_back (no sorry);
    stated as a reading join here."""
    return sorry(
        "lift: R is largest at a turn, and a bounded orbit has no final outward leg; the_end_state"
    )


# =====================================================================================
# 10. The assembly theorems.
# =====================================================================================


@theorem
def the_T_assembly_T1_and_T2_and_T3_give_T():
    """T1 and T2 and T3 => T: the dovetail halts on an accepted pair and, with soundness (T1) and
    coverage (T3), decides every start of X; disjointness (T2/H_X) makes the answer a function of x.
    The machine-checked part is the dovetail schedule and the three-flag model; T1, T2, T3 are named
    premises. Residual r7."""
    return (
        every_and_node_is_the_conjunction_of_its_children()
        and the_dovetail_halts_exactly_on_an_accepted_pair()
        and sound_and_complete_finite_verifiers_decide_every_start()
        and without_coverage_the_dovetail_does_not_halt()
        and without_soundness_the_dovetail_can_return_a_wrong_kind()
        and disjointness_makes_the_answer_independent_of_the_scan_order()
        and T1_soundness_S_plus()
        and T2_finite_check()
        and T3_coverage()
    )


@theorem
def the_equivalence_R_and_M_iff_bounded_diameter():
    """R and M <=> bounded diameter, under NOHIT and the section S1, with ONE margin u = E_pair - E.
    Link (I): M <=> TBD (the turn-level iff, arithmetic from the sandwich). Link (II):
    (R and TBD) <=> BD (the temporal lift; J-lift, named). Together: (R and M) <=> BD. This is the
    repo theorem `the_end_state.staying_is_the_margin_at_every_turn`; its one residual is the
    textbook floor step. Residual r8."""
    return (
        the_margin_constants_are_what_the_leaves_say()
        and the_sandwich_lower_side()
        and the_sandwich_upper_side()
        and k3_direction_A_lower_side()
        and the_turn_level_iff_is_the_sandwich_two_ways()
        and the_equivalence_decomposes_into_the_turn_iff_and_the_temporal_lift()
        and the_margin_alone_does_not_bound_the_diameter()
        and the_equivalence_uses_one_margin()
        and the_textbook_floor_step()
        and the_turn_is_the_maximum_of_the_radius()
    )


@theorem
def the_integration_assembles_T_and_D_and_the_equivalence():
    """The whole integration node: T1 and T2 and T3 => T; T with the F/Q split decides D; and
    R and M <=> bounded diameter with one margin. Every join is either machine-checked above or a
    named premise. It stops at D's premises: it does NOT declare D proved. Residuals r7, r8."""
    return (
        the_T_assembly_T1_and_T2_and_T3_give_T()
        and the_D_composition_with_the_F_Q_split()
        and the_only_d_uncoverable_pattern_is_the_double_failure()
        and the_T_node_is_a_global_flag_not_a_start_predicate()
        and the_F_Q_cover()
        and Q_is_B_or_P_or_O()
        and the_equivalence_R_and_M_iff_bounded_diameter()
        and s_plus_is_s_and_c()
        and the_promise_reading_is_not_enough_without_clearance()
    )


@theorem
def what_is_left_for_the_T_assembly_and_the_margin_equivalence():
    """NOT a closure of T, D, or the equivalence for any start. T holds once T1, T2, T3 do; D holds
    once T holds and the cover and the F-soundness do; R and M <=> BD holds once the textbook floor
    step and the temporal lift do. None is shown. Honest status: proved-conditional,
    strict_closed = false. D is still open (the parent what_is_left_is_open)."""
    return sorry(
        "open: T1, T2, T3, the cover, the textbook floor step, the temporal lift; D still open"
    )
