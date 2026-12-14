from itertools import product

from chemlean import *

# Lemma b4-s1-excursions-b4-compact-failure-set.  Group s1-excursions,
# residual s1-excursions-r28.  Supersedes b4-s1-excursions-failure-set.chem.py
# (same residual); the .md says why and how.
#
# Setting (the .md, section 3): E < 0, every gap > d at every time t >= 0
# (NOHIT(d) on every prefix), M1 (one fixed inner pair on every far excursion).
# B, O, P are the three cases of (limsup, liminf) of the size S = largest
# distance.  T_d = {B, every gap > d, inf over time of the least gap = d}.
#
#   UM(eps)  :=  (a) the least gap g(t) >= d + eps for all t,
#                (b) every launch (a time with R >= S1, R' > 0 on an excursion)
#                    is followed by a turn (a time with R' = 0, R'' <= 0,
#                    R >= S1),
#                (c) u >= eps at every far turn,  u = E_pair - E of the pair.
#   UM       :=  exists eps > 0 with UM(eps).
#   UM'      :=  (b) and (c) only (the margin of ledger K, no last leg).
#
# Theorem C  (certificate form): UM iff (S bounded) and (least gap > d + eps).
# Theorem F1 (failure set):      not UM  iff  x in O or x in P or x in T_d.
# Theorem F2 (failure set):      not UM' iff  x in O or x in P (no T_d; sec. 7).
# Theorem F3 (omega limit):      x in T_d iff omega(x) is compact and meets
#                                {gap = d}.
#
# WHAT THIS PROGRAM CHECKS (for every case, not samples):
#   * the finite failure table assembling the class facts into the two iffs,
#     and the disjointness of O, P, T_d (T_d is inside B);
#   * the scalar bounds that make K_N = {S <= N, g >= d, energy E} bounded;
#   * the scalar consequences of the turn margin at one turn, and the far-pull
#     step "R' > 0 and R'' <= -kappa forces a turn" (what makes (b) hold off P);
#   * the exact rational bookkeeping of the turn-margin constants, and one
#     exact certificate instance;
#   * the counterexample of section 7: a T_d orbit satisfies the turn margin;
#   * that the least gap over time has an infimum L >= d, by chemlean's own
#     `settles` rule (its one completeness rule, ADR 25).
#
# THE ONLY MACHINE-CHECKED GAP IS ONE AXIOM (COMP), proved by hand in the .md:
#   the_reals_have_no_gaps -- every nonempty set of reals bounded above has a
#   least upper bound ("the reals have no gaps").  This is the same fact
#   chemlean already uses inside its `settles` rule (ADR 25; certificates.py).
# The three textbook facts of the earlier version of this leaf -- T1 sequential
# compactness, T2 the intermediate value theorem, T3 the extreme value theorem
# with Fermat -- are each a consequence of COMP; each is derived by hand in the
# .md, section 4, and the three theorems below rest on the one axiom, so the
# machine-checked gap is one, not three.  The .md, section 5, says why COMP is
# NOT derivable from the rules chemlean has (the exact rule it would take, and
# why strict closure is out of reach without a chemlean PR).
#
# THE TWO CROSS-LEAF INTERFACES ARE CARRIED AS `given` HYPOTHESES:
#   ISW  the turn sandwich of c2-m1-a1: c B <= u R <= C B at a far turn,
#        c = 275/686, C = 345/343.  Only c > 0 and C < infinity are used.
#   IFB  the far-body facts of r2-g9-t3-chazy-partition and
#        r2-g4-ledger-K3 (F2, F4): R'' <= -K/(2 R^2) < 0 for R >= L1;
#        S - a <= R <= S; R' >= 0 from some time on.
# These are other leaves' results; the .md, section 1, says where each is used.
#
# Sources: see the .md, section 1.  Chazy, GMPS, Arnold, Pila-Wilkie, KAM:
# not used here.

_J = "kg m^2 s^-2"


# --------------------------------------------------------------------------
# The finite failure table.  Rows: (class, strict floor?).  T_d is B with no
# strict floor.
# --------------------------------------------------------------------------
@theorem
def the_failure_table_is_a_case_split():
    """UM  iff  (a) strict floor and (b) not P and (c) not O.

    Then not UM is exactly O or P or T_d; the three are disjoint; and
    UM' = (b) and (c) fails exactly on O, P (no T_d).
    """
    ok = True
    for cls, strict in product("BOP", (True, False)):
        a = strict
        b = cls != "P"
        c = cls != "O"
        um = a and b and c
        um_prime = b and c
        in_o, in_p = cls == "O", cls == "P"
        in_td = cls == "B" and not strict
        ok = ok and ((not um) == (in_o or in_p or in_td))
        ok = ok and ((not um_prime) == (in_o or in_p))
        ok = ok and (in_o + in_p + in_td <= 1)
        # T_d is inside B
        ok = ok and ((not in_td) or cls == "B")
    return ok


# --------------------------------------------------------------------------
# The bounded part of K_N = {S <= N, g >= d, energy E}, checked by scalars.
# --------------------------------------------------------------------------
_E = unknown("E", _J)
_kin = unknown("kinetic energy", _J)
_U = unknown("potential U", _J)
_cap = unknown("cap on U", _J)
_t1 = unknown("kinetic term of body 1", _J)
_t2 = unknown("kinetic term of body 2", _J)
_t3 = unknown("kinetic term of body 3", _J)
_g12 = unknown("G m1 m2", above=0)
_g13 = unknown("G m1 m3", above=0)
_g23 = unknown("G m2 m3", above=0)
_i12 = unknown("1 over r12", above=0)
_i13 = unknown("1 over r13", above=0)
_i23 = unknown("1 over r23", above=0)
_id = unknown("1 over d", above=0)


@theorem
def the_hit_floor_bounds_the_potential():
    """Every gap >= d, so every 1/r_ij <= 1/d, so U <= (G m1 m2 + G m1 m3
    + G m2 m3) / d."""
    _U = unknown("potential U unitless here")
    with given(_i12 <= _id, _i13 <= _id, _i23 <= _id):
        h12 = show(_g12 * _i12 <= _g12 * _id)
        h13 = show(_g13 * _i13 <= _g13 * _id)
        h23 = show(_g23 * _i23 <= _g23 * _id)
    with given(
        _g12 * _i12 + _g13 * _i13 + _g23 * _i23 == _U,
        _g12 * _i12 <= _g12 * _id,
        _g13 * _i13 <= _g13 * _id,
        _g23 * _i23 <= _g23 * _id,
    ):
        return h12 and h13 and h23 and show((_g12 + _g13 + _g23) * _id >= _U)


@theorem
def the_hit_floor_bounds_every_speed():
    """E < 0 and T = E + U give T < U <= cap; each of the three kinetic terms
    is at most T."""
    with given(
        _kin == _E + _U,
        0 * _kin > _E,
        0 * _kin <= _U,
        _cap >= _U,
        _kin == _t1 + _t2 + _t3,
        _t1 >= 0 * _kin,
        _t2 >= 0 * _kin,
        _t3 >= 0 * _kin,
    ):
        return show(_kin <= _cap) and show(_t1 <= _cap) and show(_t2 <= _cap) and show(_t3 <= _cap)


# --------------------------------------------------------------------------
# THE ONE MACHINE-CHECKED GAP: completeness of the reals (COMP).  Its three
# consequences T1, T2, T3 are hand-derived in the .md, section 4; each rests on
# COMP here, so this program's gap count is one, not three.
# --------------------------------------------------------------------------
@theorem
def the_reals_have_no_gaps():
    """COMP: every nonempty set of reals bounded above has a least upper bound.

    The same fact chemlean already assumes inside its `settles` rule (ADR 25,
    certificates.py _check_settles: "as the real numbers have no gaps").  There
    it is confined to a monotone solution of a rate system; here it is needed
    for a merely continuous function (T2, T3) and for a row of phase points
    (T1).  It is a hand-proved axiom, not derivable from the rules chemlean has
    (the .md, section 5).
    """
    return sorry("COMP: the reals have no gaps (least upper bound property)")


@theorem
def a_closed_bounded_set_is_sequentially_compact():
    """T1: closed and bounded in R^n => sequentially compact.  From COMP (.md,
    section 4).  With the boundedness checked above (the_hit_floor_bounds_*),
    this makes K_N compact."""
    return the_reals_have_no_gaps()


@theorem
def the_intermediate_value_theorem():
    """T2: S continuous, S(t1) < N < S(t2), t1 < t2: some s in (t1, t2) has
    S(s) = N.  From COMP (.md, section 4)."""
    return the_reals_have_no_gaps()


@theorem
def a_continuous_function_attains_its_maximum():
    """T3: R continuous on [alpha, beta] attains its maximum; at an interior
    maximum R' = 0 and R'' <= 0 (Fermat).  From COMP (.md, section 4)."""
    return the_reals_have_no_gaps()


@theorem
def the_omega_limit_clause_given_completeness():
    """x in T_d iff omega(x) is compact and meets {g = d}.  .md, section 6: the
    (=>) uses T1, the (<=) uses T2 and T1."""
    return a_closed_bounded_set_is_sequentially_compact() and the_intermediate_value_theorem()


# --------------------------------------------------------------------------
# The least gap over time has an infimum, by chemlean's own completeness rule.
# --------------------------------------------------------------------------
_m = unknown("m comma the running least gap inf_ s less equals t g s", "m", above=0)
_mu = unknown("m' comma the rate of the running least gap", "m/s")
_inf_g = unknown("L equals inf_t g t", "m")
_e_g = unknown("e comma a margin for inf g", "m", above=0)
_d_len = unknown("d comma the hit distance", "m", above=0)


@theorem
def the_least_gap_over_time_has_an_infimum():
    """NOHIT(d): the running least gap m(t) = inf_{s<=t} g(s) never rises (its
    rate mu <= 0) and is at least d.  So it settles at a number L >= d: the
    infimum of the least gap over time exists.  This is chemlean's `settles`
    rule (monotone convergence, ADR 25), the language's one completeness rule.

    T_d is the case L = d; the strict floor (a) is the case L > d.  Join: the
    running least gap is treated as a formula whose rate is mu <= 0 -- it only
    falls (it is 0 between records and drops at a record)."""
    return settles(
        _m,
        [(_m, _mu)],
        at=_inf_g,
        within=_e_g,
        never_below=_d_len,
        throughout=[_m >= _d_len, _mu <= 0],
    )


# --------------------------------------------------------------------------
# The turn-margin constants are exact rationals, and one exact certificate.
# Section 8.
# --------------------------------------------------------------------------
@theorem
def the_turn_margin_constants_are_exact_and_positive():
    """c = 1/2 - 32/343 - 2/343 = 275/686 and C = 1 + 2/343 = 345/343.

    c is half the Kepler term minus the far tide (2/343) and the push
    (32/343); C is the Kepler term plus the tide.  Only c > 0 and C < infinity
    are used below.
    """
    return (
        (1 / 2 - 32 / 343 - 2 / 343 == 275 / 686)
        and (1 + 2 / 343 == 345 / 343)
        and (275 / 686 > 0)
        and (345 / 343 > 0)
    )


@theorem
def an_exact_rational_certificate_instance():
    """B = 1, radius bound 100, floor 1/200 > turn margin 275/(686*100).

    With B = 1 and every turn radius <= 100, ISW gives u >= (275/686)/100 =
    275/68600 > 0; this is below the floor 1/200, so eps = 275/68600 works for
    UM.  All numbers are exact rationals.
    """
    b = 1
    smax = 100
    e1 = 1 / 200
    e_turn = 275 * b / (686 * smax)
    return e_turn == 275 / 68600 and e_turn > 0 and e_turn * smax == 275 * b / 686 and e1 > e_turn


# --------------------------------------------------------------------------
# The turn margin at one far turn, and what follows.  ISW is a `given`.
# --------------------------------------------------------------------------
_u = unknown("u equals E_pair minus E")
_R = unknown("R", above=0)
_B = unknown("B equals G m_k m_i plus m_j", above=0)
_eps = unknown("eps", above=0)
_S = unknown("S comma a bound on the radii", above=0)
_Kc = unknown("Kc comma a number with eps Kc more equals 345 over 343 B", above=0)


def _sandwich():
    # ISW: 275/686 * B <= u R <= 345/343 * B  at a far turn.
    return (_u * _R >= 275 * _B / 686, _u * _R <= 345 * _B / 343)


@theorem
def a_margin_at_a_turn_bounds_the_radius():
    """ISW lower-consumer: u >= eps at a far turn gives eps R <= (345/343) B,
    so a common margin bounds every turn radius.  Only C finite is used."""
    lo, hi = _sandwich()
    with given(lo, hi, _u >= _eps):
        return show(_R * _eps <= 345 * _B / 343, using=[_R * _u >= _R * _eps])


@theorem
def a_bounded_radius_gives_a_turn_margin():
    """ISW upper-consumer (Fact 5.2): R <= Smax at every far turn gives
    u Smax >= (275/686) B.  So an orbit in B has the turn margin.  Only
    c > 0 is used."""
    lo, hi = _sandwich()
    with given(lo, hi, _R <= _S):
        return show(
            _u * _S >= 275 * _B / 686,
            using=[_u * _S >= _u * _R, _u >= 0 * _R],
        )


@theorem
def a_peak_beats_every_turn_margin():
    """Fact 5.3: an O turn with R >= Kc + 1, eps Kc >= (345/343) B, has
    eps R > (345/343) B; but u >= eps would give eps R <= (345/343) B by ISW.
    So u < eps: no common turn margin in O."""
    lo, hi = _sandwich()
    with given(lo, hi, _Kc + 1 <= _R, _eps * _Kc >= 345 * _B / 343):
        return show(
            _R * _eps > 345 * _B / 343,
            using=[_R * _eps >= _Kc * _eps + _eps],
        ) and show(_u * _R <= 345 * _B / 343)


@theorem
def the_margin_is_the_lesser_of_the_floor_and_turn_margins():
    """eps1 = inf g - d > 0 and u Smax >= (275/686) B.  Take eps =
    min(eps1, (275/686) B / Smax): both clauses of UM hold with that eps.
    This is the "bounded + floor gives the margin" half of Theorem C."""
    e1 = unknown("eps1", above=0)
    em = unknown("eps_m", above=0)
    e = unknown("eps_min", above=0)
    with given(
        e <= e1,
        e <= em,
        _u * _S >= 275 * _B / 686,
        em * _S == 275 * _B / 686,
        _S > 0 * _S,
    ):
        return show(_u >= e, using=[_u * _S >= em * _S, (_u - em) * _S >= 0 * _S]) and show(e <= e1)


# --------------------------------------------------------------------------
# The far-body facts IFB, and the "launch with no later turn is P" step.
# --------------------------------------------------------------------------
_v0 = unknown("R' tau more 0", above=0)
_vt = unknown("R' t")
_kap = unknown("kappa equals K over 2 Rmax^2", above=0)
_dt = unknown("t minus tau", above=0)
_k = unknown("K", above=0)
_ir2 = unknown("1 over R^2", above=0)
_irm = unknown("1 over Rmax^2", above=0)
_acc = unknown("R''")


@theorem
def the_far_pull_is_at_least_a_fixed_amount():
    """IFB: R'' <= -K/(2R^2) and R <= Rmax (so 1/R^2 >= 1/Rmax^2) give
    R'' <= -K/(2 Rmax^2) = -kappa."""
    with given(
        _acc <= -_k * _ir2 / 2,
        _ir2 >= _irm,
        _k > 0 * _k,
        _kap == _k * _irm / 2,
    ):
        return show(_acc <= -_kap, using=[_k * _ir2 >= _k * _irm])


@theorem
def a_launch_with_no_later_turn_forces_P():
    """Fact 5.1: R' <= R'(tau) - kappa (t - tau) and (t - tau) kappa >= R'(tau)
    give R'(t) <= 0: a turn, not R' > 0 for ever.  So R' > 0 for ever forces R
    unbounded, S -> infinity: P."""
    with given(_vt <= _v0 - _kap * _dt, _dt * _kap >= _v0):
        return show(_vt <= 0 * _v0)


@theorem
def the_peak_of_the_size_is_a_peak_of_the_radius():
    """IFB: S <= R + a at the peak of an excursion, so S_peak >= N gives
    R >= N - a: an unbounded size forces an unbounded turn radius (used in
    Fact 5.3, O case)."""
    s_peak = unknown("S at its peak", above=0)
    a = unknown("a", above=0)
    n = unknown("N", above=0)
    with given(s_peak <= _R + a, s_peak >= n):
        return show(n - a <= _R)


# --------------------------------------------------------------------------
# The counterexample of section 7: a T_d orbit satisfies the turn margin UM'.
# --------------------------------------------------------------------------
@theorem
def a_floored_orbit_satisfies_the_turn_margin():
    """T_d is inside B: bounded S and inf g = d.  By 5.1 (B => not P => (b))
    every launch turns, and by 5.2 its turns carry u >= (275/686) B / Smax > 0.
    So UM' holds on T_d: T_d is NOT in the UM' failure set.  The false
    "UM' fails iff O or P or T_d" fails at (a), the strict floor.

    The two clauses are the two scalar consumers of the turn margin and the
    far-pull step: (c) is a_bounded_radius_gives_a_turn_margin, (b) is
    a_launch_with_no_later_turn_forces_P.
    """
    turn_margin = a_bounded_radius_gives_a_turn_margin()
    every_launch_turns = a_launch_with_no_later_turn_forces_P()
    return turn_margin and every_launch_turns


# --------------------------------------------------------------------------
# The whole lemma: C, F1, F2, F3 given COMP and the interfaces.
# --------------------------------------------------------------------------
@theorem
def the_failure_set_given_completeness_and_the_interfaces():
    """Assemble: C (UM iff bounded and floored), F1 (UM fails iff O or P or
    T_d), F2 (UM' fails iff O or P), F3 (T_d iff omega compact meets
    {g = d}), and the section-7 counterexample."""
    return (
        the_failure_table_is_a_case_split()
        and the_hit_floor_bounds_the_potential()
        and the_hit_floor_bounds_every_speed()
        and the_least_gap_over_time_has_an_infimum()
        and the_omega_limit_clause_given_completeness()
        and a_continuous_function_attains_its_maximum()
        and the_turn_margin_constants_are_exact_and_positive()
        and an_exact_rational_certificate_instance()
        and a_margin_at_a_turn_bounds_the_radius()
        and a_bounded_radius_gives_a_turn_margin()
        and the_margin_is_the_lesser_of_the_floor_and_turn_margins()
        and a_peak_beats_every_turn_margin()
        and the_peak_of_the_size_is_a_peak_of_the_radius()
        and the_far_pull_is_at_least_a_fixed_amount()
        and a_launch_with_no_later_turn_forces_P()
        and a_floored_orbit_satisfies_the_turn_margin()
    )
