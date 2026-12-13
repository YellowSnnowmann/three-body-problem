"""Leaf b4-x-integration-assemble-m: M0 & M1 & M2 => M, corrected.

Group x-integration, residual id x-integration-r4 (the assembly implication M0 & M1 & M2 => M).
Serves node M of LEAF_B.md, "Keep a common positive margin on all turns" (children M0, M1, M2).

This is a SECOND pass on the lemma, not a repeat of the first reduction. It attacks the lemma
itself: it corrects which of M0, M1, M2 carries the content, and it refutes a claim the first
pass made. The first pass argued "M0 gives one uniform turn-radius bound Sigma; the K3/c2-m1-a1
sandwich then gives the margin u_* = 104 B_min/(441 Sigma) for free; M1 and M2 are only
well-posedness". That reading is wrong, for three reasons this program makes exact:

  * THE MARGIN IS THE BOUND. At a far turn the pinch is c B_k <= u R and u (R - r) <= B_k
    (c = 104/441 or 275/686). Reading it both ways (A and B below) shows
        MG  <=>  BR,
    where MG = "there is u_* > 0 with u_n >= u_* at every far turn" and BR = "Sigma := sup_n R_n
    < infinity". MG is EQUIVALENT to a uniform turn-radius bound, so the sandwich does not make
    the margin easier: it consumes the bound. BR is exactly the bounded half of the trichotomy
    (c5-s2tail-B5 Theorem 4.1 = "MG <=> BR <=> bounded diameter").

  * THE CHILDREN ARE CASES, AND ONLY ONE IS EASY. M0's case hypothesis ("no more distant
    excursion past S1") gives R <= S1 for all large t, hence BR holds trivially and M follows by
    A with Sigma = S1. So M0's case is the EASY case. M1 and M2 live in the OTHER case,
    infinitely many far turns, where M <=> BR and BR is the whole c1/c2 hard core. So M1 is the
    MAGNITUDE obligation there, not well-posedness. The first pass's "M0 gives Sigma and the
    sandwich does the rest" only covers the easy case; it does not show M in the case where M1
    and M2 do any work.

  * A REFUTED SIDE CLAIM. The first pass wrote "the two constants come from each other:
    Sigma = P/e + B_max/u_*" with u_* = c B_min/Sigma. That equality is FALSE. The round trip
    bound -> margin -> bound is the strictly expanding map
        Sigma |-> P/e + (B_max/(c B_min)) Sigma,     slope (1/c)(B_max/B_min) >= 441/104 > 1,
    so it has no positive fixed point, and the bound cannot be bootstrapped from the sandwich.

Machine-checked here (exact rational algebra, no float):
  A. one bound gives one margin:      R <= Sigma  =>  u >= c B_min/Sigma =: u_*   (one n, no sum);
  B. one margin gives the bound back: u >= u_* > 0 and the upper pinch  =>  R <= P/e + B_max/u_*;
  C. the obstruction:                 an unbounded far radius forces u below every positive floor;
  D. no fixed point:                  P/e + (B_max/(c B_min)) Sigma > Sigma, equality false;
  E. M2: B_k in [B_min, B_max] for every pair, so a pair change keeps the constants;
  F. M1: the same pair on two turns re-uses one B, hence one u_*;
  G. no sum: a carried margin with summed losses >= lambda > 0 has no positive floor (Archimedes).

NAMED SORRIES (the open inputs; the composition routes each to BR):
  M0_signs_the_uniform_turn_radius_bound, M1_gives_BR_in_the_infinite_case,
  M2_gives_BR_across_changes, H_supplies_a_diameter_bound.

HAND JOINS / SOURCES (no program checks them; the .md lists them all):
  J-pinch: at a far turn, for the nearest pair, c B_k/R <= u <= B_k/(R - r) with c = 104/441
  (r2-g4-ledger-K3, direction A; c2-m1-a1 sandwich 275/686 B/R <= u <= 345/343 B/R).
  J-all: an unknown stands for the turn of an arbitrary n, so an inequality in it is "for every
  n at once" (the reading of "for all n"; the first pass used the same join).
  J-nolocal: the far turns are locally finite in time (finitely many before any finite time);
  the no-Zeno input the S assembly also names (b4-x-integration-fix-s-m-assembly, "no Zeno").
  J-stay: STAY <=> RETURN and a common turn margin (the_end_state.chem.py).
Sources: K3, c2-m1-a1, c1-a2, c5-s2tail-B5, m0-confinement-bound, t1-hypothesis-ledger are read;
GMPS, Chazy, Herman are quoted, not read, and nothing rests on them.
"""

from chemlean import *

_c = 104 / 441  # K3 direction-A constant (a far turn keeps 104 B_k/(441 R))
_Cup = 345 / 343  # c2-m1-a1 upper constant (u R <= 345/343 B_k)

# ---------------------------------------------------------------- symbols

_Bmin = unknown("B_min", above=0)  # least of the three B_k = G m_k (M - m_k)
_Bmax = unknown("B_max", above=0)  # greatest of the three
_Bk = unknown("B_k", above=0)  # the B of the far body at the turn considered
_Sigma = unknown("Sigma", above=0)  # a uniform turn-radius bound: R_n <= Sigma for every n
_R = unknown("R_n", above=0)  # the turn radius at an arbitrary far turn n
_r = unknown("r_n", above=0)  # the inner pair gap at that turn
_u = unknown("u_n")  # the margin u_n = E_pair(n) - E at that turn
_e = unknown("e", above=0)  # e = -E > 0
_P = unknown("P", above=0)  # P = m1 m2 + m1 m3 + m2 m3
_ustar = unknown("u_star", above=0)
_Sstar = unknown("S_star", above=0)


# ============================================================ A. one bound gives one margin


@theorem
def a_uniform_turn_radius_bound_gives_one_margin():
    """M0's route to MG (K3 direction A; c5-B5 Theorem 4.1(a)).

    R is the far-turn radius at an ARBITRARY turn n (J-all), so the unknowns stand for every n.
    With one uniform bound R_n <= Sigma, the pinch u_n >= c B_k/R_n, B_k >= B_min and c > 0,

        u_n >= c B_min / Sigma =: u_*      for every n,  one inequality, one constant, no sum.
    """
    with given(
        _c > 0,
        _Bmin >= 0,
        _Bk >= _Bmin,
        _R > 0,
        _Sigma > 0,
        _Sigma >= _R,
        _u >= _c * _Bk / _R,
        _ustar == _c * _Bmin / _Sigma,
        example=[_Bmin == 441, _Bk == 441, _R == 1, _Sigma == 1, _u == 104, _ustar == 104],
    ):
        a1 = show(_c * _Bk / _R >= _c * _Bmin / _R)
        a2 = show(_c * _Bmin / _R >= _ustar)
        a3 = show(_u >= _ustar)
    return a1 and a2 and a3


# ============================================================ B. one margin gives the bound


@theorem
def a_common_margin_bounds_every_turn_radius():
    """The other direction (K3 direction B; c5-B5 Theorem 4.1(b)).

    R is again an arbitrary far turn (J-all). With the upper pinch u_n <= B_k/(R_n - r_n),
    u_n >= u_* > 0, B_k <= B_max and r_n <= P/e (m0 part (a), the nearest gap is at most P/e),

        R_n <= P/e + B_max/u_* =: S_*      for every n,  one inequality, one constant, no sum.

    So a margin of magnitude u_* is the same thing as a uniform radius bound: the two are one
    statement. This is the equivalence MG <=> BR that the first pass read as a reduction.
    """
    with given(_r < _R):
        with given(
            _Bk <= _Bmax,
            _u >= _ustar,
            _u <= _Bk / (_R - _r),
            _r <= _P / _e,
            _e > 0,
            _P >= 0,
            _Sstar == _P / _e + _Bmax / _ustar,
            example=[
                _ustar == 1,
                _Bk == 1,
                _Bmax == 1,
                _R == 2,
                _r == 1,
                _u == 1,
                _P == 1,
                _e == 1,
                _Sstar == 2,
            ],
        ):
            a1 = show(_Bk / (_R - _r) <= _Bmax / (_R - _r))
            a2 = show(_ustar <= _Bmax / (_R - _r))
            a3 = show(_R - _r <= _Bmax / _ustar)
            a4 = show(_P / _e + _Bmax / _ustar >= _R)
            a5 = show(_Sstar >= _R)
        return a1 and a2 and a3 and a4 and a5


@theorem
def the_margin_and_the_radius_bound_are_equivalent():
    """A and B at ONE far turn, so MG and BR read as one statement (not two).

    With the two halves of the pinch at the same turn, c B_k/R <= u <= B_k/(R - r), and the same
    bound, the SAME pair of constants u_* = c B_min/Sigma and S_* = P/e + B_max/u_* satisfies BOTH
    u >= u_* and R <= S_*. So node M is not "a margin obtained from a bound": node M IS the
    bound. Reading A alone (as the first pass did) hides that the bound is an input, not a
    by-product. This is c1-a2 items 1 and 2 and c5-B5 "MG <=> BR <=> bounded diameter".
    """
    R2 = unknown("R_turn", above=0)
    r2 = unknown("r_turn", above=0)
    U2 = unknown("u_turn")
    with given(r2 < R2):
        with given(
            _c > 0,
            _Bmin > 0,
            _Bk >= _Bmin,
            _Bk <= _Bmax,
            _Sigma > 0,
            _Sigma >= R2,
            _c * _Bk / R2 <= U2,
            _Bk / (R2 - r2) >= U2,
            r2 <= _P / _e,
            _e > 0,
            _P >= 0,
            _ustar == _c * _Bmin / _Sigma,
            _Sstar == _P / _e + _Bmax / _ustar,
            example=[
                _Bmin == 441,
                _Bk == 441,
                _Bmax == 441,
                _Sigma == 1,
                R2 == 1,
                r2 == 1 / 2,
                U2 == 200,
                _P == 1,
                _e == 1,
                _ustar == 104,
                _Sstar == 545 / 104,
            ],
        ):
            a1 = show(_ustar <= U2)
            a2 = show(_Sstar >= R2)
        return a1 and a2


# ============================================================ C. no bound, no margin


@theorem
def an_unbounded_far_radius_forces_the_margin_below_any_floor():
    """The obstruction that makes M1 the magnitude obligation, not well-posedness.

    From the UPPER half of the pinch, u R <= C B_max (K3 F5 / c2-m1-a1 upper side, C = 345/343):
    at a far turn whose radius exceeds C B_max/u_*, the margin is strictly below u_*. So if the
    far radii are unbounded (BR fails), then for EVERY candidate u_* > 0 some far turn has
    u_n < u_*: MG fails. Hence in the infinite-far-turns case M <=> BR, and BR is exactly what M1
    must produce. No argument that only reads the sandwich can supply it.
    """
    with given(
        _u * _R <= _Cup * _Bmax,
        _Cup * _Bmax / _ustar < _R,
        _Cup > 0,
        _Bmax > 0,
        example=[_Bmax == 1, _ustar == 1, _R == 2, _u == 1 / 2],
    ):
        a1 = show(_u * _R <= _Cup * _Bmax)
        a2 = show(_u < _ustar)
    return a1 and a2


@theorem
def no_uniform_margin_survives_an_unbounded_radius():
    """The contrapositive shape of C, stated as radius <= bound.

    At a turn with u >= u_* and the upper pinch u R <= C B_max, the radius is at most
    C B_max/u_*. So the far turn above every such bound that kind O supplies (c5-B5 Corollary
    5.1) has its margin below u_*.
    """
    with given(
        _u >= _ustar,
        _u * _R <= _Cup * _Bmax,
        _Cup > 0,
        _Bmax > 0,
        example=[_Bmax == 1, _ustar == 1, _R == 1, _u == 1],
    ):
        return show(_Cup * _Bmax / _ustar >= _R)


# ============================================================ D. the round trip is expansive


@theorem
def the_round_trip_bound_to_margin_and_back_is_expansive():
    """The margin read off a bound, fed back through B, gives a LARGER bound, never the same.

    Take the bound Sigma, read u_* = c B_min/Sigma (A), put it through B: S_* = P/e + B_max/u_* =
    P/e + (B_max/(c B_min)) Sigma. Since B_max >= B_min > 0 and 0 < c <= 1, the slope
    B_max/(c B_min) >= 1/c > 1, so S_* > Sigma. The round trip cannot close: it is NOT an identity
    on bounds. So the sandwich cannot bootstrap a bound out of nothing.
    """
    with given(
        _c <= 1,
        _Bmin > 0,
        _Bmax >= _Bmin,
        _P > 0,
        _e > 0,
        _Sigma > 0,
        example=[_Bmin == 1, _Bmax == 1, _P == 1, _e == 1, _Sigma == 1],
    ):
        a1 = show(_Bmax >= _c * _Bmin)
        a2 = show(_Bmax / (_c * _Bmin) >= 1)
        a3 = show(_P / _e + (_Bmax / (_c * _Bmin)) * _Sigma > _Sigma)
    return a1 and a2 and a3


@theorem
def no_positive_bound_is_a_fixed_point_of_the_round_trip():
    """Refutes the first pass's equality  Sigma = P/e + B_max/u_*  with  u_* = c B_min/Sigma.

    Substituting u_* gives Sigma = P/e + (B_max/(c B_min)) Sigma. The left side minus the right is
    P/e + ((B_max/(c B_min)) - 1) Sigma > 0, so NO positive Sigma can satisfy it. The first pass's
    "the two constants come from each other" is therefore false; the correct statement is the
    strict expansion of D.
    """
    with given(
        _c <= 1,
        _Bmin > 0,
        _Bmax >= _Bmin,
        _P > 0,
        _e > 0,
        _Sigma > 0,
        example=[_Bmin == 1, _Bmax == 1, _P == 1, _e == 1, _Sigma == 1],
    ):
        a1 = show(_Sigma < _P / _e + (_Bmax / (_c * _Bmin)) * _Sigma)
        a2 = show(_Sigma != _P / _e + (_Bmax / (_c * _Bmin)) * _Sigma)
    return a1 and a2


# ============================================================ E. M2: pair changes


@theorem
def a_pair_change_keeps_the_same_constants():
    """Node M2 read correctly. The three far-body Kepler terms are b1, b2, b3 = G m_k (M - m_k),
    B_min and B_max their least and greatest. At a far turn of ANY pair, with the same bound Sigma,
    the SAME u_* = c B_min/Sigma holds: the identities of the pairs, and how many times they
    changed, do not appear. So the margin is pair-agnostic (c2-m1-a1 remark; c5-B5 Cor 5.1).

    This shows M2 adds no magnitude; by C/D the magnitude a changed-pair orbit still needs is BR.
    """
    b1 = unknown("B_1", above=0)
    b2 = unknown("B_2", above=0)
    b3 = unknown("B_3", above=0)
    Rn = unknown("R_at_turn", above=0)
    with given(
        _c > 0,
        _Bmin > 0,
        _Sigma > 0,
        Rn > 0,
        Rn <= _Sigma,
        b1 >= _Bmin,
        b1 <= _Bmax,
        b2 >= _Bmin,
        b2 <= _Bmax,
        b3 >= _Bmin,
        b3 <= _Bmax,
        _ustar == _c * _Bmin / _Sigma,
        example=[
            b1 == 441,
            b2 == 441,
            b3 == 441,
            _Bmin == 441,
            _Bmax == 441,
            _Sigma == 1,
            Rn == 1,
            _ustar == 104,
        ],
    ):
        a1 = show(_c * b1 / Rn >= _ustar)
        a2 = show(_c * b2 / Rn >= _ustar)
        a3 = show(_c * b3 / Rn >= _ustar)
    return a1 and a2 and a3


# ============================================================ F. M1: same pair on consecutive turns


@theorem
def the_same_pair_reuses_one_constant():
    """Node M1, the same-pair clause. If the nearest pair at turn n and at turn n+1 is the same,
    B is ONE number for both, so the same u_* = c B_min/Sigma serves both turns: the clause
    introduces no constant and carries nothing.

    This is ALL M1 gives for free. The rest of M1 (RETURN and ID, and BR in the infinite case) is
    the named sorry M1_gives_BR_in_the_infinite_case.
    """
    B = unknown("B_same_pair", above=0)
    Rn = unknown("R_n", above=0)
    Rn1 = unknown("R_next", above=0)
    with given(
        _c > 0,
        _Bmin > 0,
        _Sigma > 0,
        _Bmin <= B,
        Rn > 0,
        Rn1 > 0,
        Rn <= _Sigma,
        Rn1 <= _Sigma,
        _ustar == _c * _Bmin / _Sigma,
        example=[B == 441, _Bmin == 441, _Sigma == 1, Rn == 1, Rn1 == 1, _ustar == 104],
    ):
        a1 = show(_c * B / Rn >= _ustar)
        a2 = show(_c * B / Rn1 >= _ustar)
    return a1 and a2


# ============================================================ G. no sum of per-trip bounds


@theorem
def the_summed_carry_has_no_positive_floor():
    """Why the margin is a read of the bound and not a carried sum (m1o-no-summable-shortcut).

    Model a margin carried trip to trip: it starts at j_0 > 0 and loses at least lambda > 0 on
    each trip, its losses ADDED. Then no positive number `left` is a uniform floor on the carried
    margin. Suppose `left > 0`. For each number 2^m of trips there are numbers meeting `each`:
    the carry j_0 - S is at least `left`, and the accumulated loss S is at least 2^m lambda. For
    2^m large the loss exceeds j_0 - left, so j_0 - S < left, contradicting the floor. Hence
    left <= 0: a summed carry has no positive floor. `count` = 2^m passes every number.

    So the composed u_* cannot be a running total; by A it is a function of the bound Sigma.
    """
    left = unknown("left")  # a candidate uniform floor on the carried margin
    j0 = unknown("j_0", above=0)  # the initial positive margin
    lam = unknown("lambda", above=0)  # a uniform per-trip loss floor
    count = unknown("2^m", above=0)  # number of trips; 2^m passes every number
    S = unknown("accumulated_loss")  # the summed loss over the first 2^m trips
    if left > 0:
        with given(lam > 0, j0 > 0):
            return for_each_n(
                count,
                left <= 0,
                each=[left <= j0 - S, count * lam <= S],
                large=[count * lam - (j0 - left) > 0],
            )
    return show(left <= 0)


# ============================================================ the named open inputs (sorries)


@theorem
def M0_signs_the_uniform_turn_radius_bound():
    """M0's case: "no more distant excursion past S1". Its hypothesis gives R <= S1 for all large
    t, so every late far turn has R_n <= S1 and the finitely many earlier ones are bounded
    (J-nolocal), so BR holds with a finite Sigma = max(S1, R_pre). Then A gives
    u_* = 104 B_min/(441 Sigma) > 0 with NO hard core. So M0's case is the EASY case. OPEN for a
    given rational start: which case it is (node M0 / R, class Z)."""
    return sorry(
        "M0: from some t0 on the nearest pair has R <= S1 at all times. Then the far turns are "
        "bounded, BR holds, and A gives u_* = 104 B_min/(441 Sigma) > 0. The case hypothesis is "
        "open for a rational start (node M0 / R)."
    )


@theorem
def M1_gives_BR_in_the_infinite_case():
    """M1, corrected. In the case it applies (infinitely many far turns, same pair on consecutive
    trips) M <=> BR by A and B, so the margin needs BR = "sup_n R_n < infinity", a uniform
    turn-radius bound. That bound is the whole c1/c2 hard core: it is NOT supplied by M0 (whose
    case has no far turns) and NOT by the sandwich (which consumes it). RETURN (the turn sequence
    is defined) and ID (the pair at the next launch) are the well-posedness part; BR is the
    magnitude part. H is one route to BR. OPEN; owned outside H by c1/c2 and inside H by the H
    fleet."""
    return sorry(
        "M1: RETURN + ID (well-posedness) + BR, a uniform turn-radius bound in the infinite-trips "
        "case (the magnitude; M <=> BR). c1/c2 hard core; H is one route. Open."
    )


@theorem
def M2_gives_BR_across_changes():
    """M2, corrected. Across nearest-pair changes the constants stay in [B_min, B_max] (E), so the
    margin is pair-agnostic and no number of changes appears; but by C/D the orbit still needs BR.
    So M2 supplies BR too, on the same c1/c2 core; the state-level change bound c_switch = 2 Sigma/d
    (b4-m2-transfers-a8 A2) does not touch this. OPEN."""
    return sorry(
        "M2: pair-agnostic constants (proved, E) plus BR across every nearest-pair change "
        "(Q_II; m2-frozen-reduces-to-M1 Case II). Open."
    )


@theorem
def H_supplies_a_diameter_bound():
    """The interface to the H fleet. If H holds it gives ONE number D_max with diameter <= D_max
    on every safe prefix (r2-g4-ledger-K3, join 1). Through c5-B5 Theorem 4.1(c) that is BR with
    Sigma = D_max, and then A gives u_* = 104 B_min/(441 D_max). So H is a ROUTE to BR, not a
    separate use; this is the exact outside-H interface. H itself is not proved here and is owned
    elsewhere."""
    return sorry(
        "H: one D_max bounding every safe prefix; via c5-B5 4.1(c) that is BR (Sigma = D_max), "
        "and via A the margin u_* = 104 B_min/(441 D_max). H left to the H fleet."
    )


# ============================================================ summary


@theorem
def the_composition_M0_and_M1_and_M2_give_M():
    """The assembly implication M0 & M1 & M2 => M, corrected, up to the sources and four sorries.

    The content of the composition is the EQUIVALENCE M <=> BR (A and B, one turn, J-all): one
    uniform turn-radius bound and one common positive margin are the same statement. M0, M1, M2
    are the three cases of the trip index set, each a route to BR:
      M0  (no more distant excursion): R <= S1, so BR is automatic (finite Sigma) and A gives the
          margin with no hard core -- the easy case;
      M1  (infinitely many far turns, same pair): BR is the c1/c2 hard core, and it is the
          magnitude M needs, not well-posedness;
      M2  (pair changes): the constants are pair-agnostic (E), and BR is still needed.
    So M holds once the case that applies supplies BR. The first pass's "M1, M2 are only
    well-posedness" is false, and its equality Sigma = P/e + B_max/u_* is refuted by D. The three
    inputs, and H, are the sorries; nothing here proves BR for any start. No node is closed.
    """
    return (
        a_uniform_turn_radius_bound_gives_one_margin()
        and a_common_margin_bounds_every_turn_radius()
        and the_margin_and_the_radius_bound_are_equivalent()
        and an_unbounded_far_radius_forces_the_margin_below_any_floor()
        and no_uniform_margin_survives_an_unbounded_radius()
        and the_round_trip_bound_to_margin_and_back_is_expansive()
        and no_positive_bound_is_a_fixed_point_of_the_round_trip()
        and a_pair_change_keeps_the_same_constants()
        and the_same_pair_reuses_one_constant()
        and the_summed_carry_has_no_positive_floor()
        and M0_signs_the_uniform_turn_radius_bound()
        and M1_gives_BR_in_the_infinite_case()
        and M2_gives_BR_across_changes()
        and H_supplies_a_diameter_bound()
    )
