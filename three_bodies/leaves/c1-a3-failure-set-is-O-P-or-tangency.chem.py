from itertools import product

from chemlean import *

# Lemma c1-a3-failure-set-is-O-P-or-tangency.
#
# Setting (see the .md, section 1): E < 0, every gap > d at every time t >= 0 (NOHIT(d) on every prefix),
# M1 (one fixed inner pair on every far excursion).  B, O, P are the three cases of (limsup, liminf) of the
# size S = largest distance.  T_d = {B, every gap > d, inf over time of the least gap = d}.
#
#   UM(eps)  :=  (a) the least gap g(t) >= d + eps for all t,
#                (b) every outward launch (any time with R >= S1, R' > 0) is followed by a turn (R' = 0, R'' <= 0),
#                (c) u >= eps at every far turn.
#   UM       :=  exists eps > 0 with UM(eps).
#   UM'      :=  (b) and (c) only (the margin of ledger K, with "no last leg").
#
# Theorem (corrected):  not UM  iff  x in O or x in P or x in T_d,  and  not UM'  iff  x in O or x in P.
# Also (omega-limit): x in T_d iff omega(x) is compact and meets {g = d}.
#
# WHAT THIS PROGRAM CHECKS (for every case, not samples):
#   * the finite case table that assembles the class-by-class facts into the two iffs, and the
#     disjointness of O, P, T_d;
#   * the scalar steps: velocity bound from the hit floor (compactness of K_N), the sandwich consequences at
#     one turn, the peak of an O orbit beats every margin, the far-body step "R' > 0 and R'' <= -kappa
#     forces a turn".
#
# JOINS BY READING (no program here checks them; the .md lists them with proofs):
#   J-sand.  The turn sandwich (275/686) B <= u R <= (345/343) B at a far turn (c2-m1-a1). Sorry
#            `turn_sandwich_of_c2_m1_a1`; that file holds three textbook sorries of its own.
#   J-far.   The far-body facts of r2-g9-t3-chazy-partition: a unique close pair r <= a when S > 2a, constant on
#            each excursion; R'' <= -K/(2 R^2) when R >= L1; S - a <= R <= S. Sorry `far_body_facts_of_g9`.
#   J-top.   Textbook topology and calculus: Bolzano-Weierstrass in a compact set, the intermediate value
#            theorem, a continuous function on a compact interval has a maximum. Three sorries.
#   J-def.   The definitions of UM, turn, launch, M1 and T_d are those of the .md, section 1.
# Sources: see the .md. Chazy, GMPS, Arnold, Pila-Wilkie: not used here.

_J = "kg m^2 s^-2"


@theorem
def the_cover_and_the_failure_table():
    """Assemble the class facts. Rows: (class, strict floor?). T_d is B with no strict floor.

    UM  iff  (a) strict floor and (b) not P and (c) not O.
    Then not UM is exactly O or P or T_d, the three are disjoint, and UM' = (b) and (c) fails exactly on O, P.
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


# -------------------------------------------------------------------------------------------------------
# Compactness of K_N = {S <= N, g >= d, energy E}.  Kinetic energy is E + U, U = G sum m_i m_j / r_ij.
# -------------------------------------------------------------------------------------------------------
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
    """Every gap >= d, so every 1/r_ij <= 1/d, so U <= (G m1 m2 + G m1 m3 + G m2 m3) / d."""
    _U = unknown("potential U unitless here")
    with given(_i12 <= _id, _i13 <= _id, _i23 <= _id):
        h12 = show(_g12 * _i12 <= _g12 * _id)
        h13 = show(_g13 * _i13 <= _g13 * _id)
        h23 = show(_g23 * _i23 <= _g23 * _id)
    with given(
        _U == _g12 * _i12 + _g13 * _i13 + _g23 * _i23,
        _g12 * _i12 <= _g12 * _id,
        _g13 * _i13 <= _g13 * _id,
        _g23 * _i23 <= _g23 * _id,
    ):
        return h12 and h13 and h23 and show(_U <= (_g12 + _g13 + _g23) * _id)


@theorem
def the_hit_floor_bounds_every_speed():
    """E < 0 and T = E + U give T < U <= cap; each of the three kinetic terms is at most T."""
    with given(
        _kin == _E + _U,
        _E < 0 * _kin,
        _U >= 0 * _kin,
        _U <= _cap,
        _kin == _t1 + _t2 + _t3,
        _t1 >= 0 * _kin,
        _t2 >= 0 * _kin,
        _t3 >= 0 * _kin,
    ):
        return show(_kin <= _cap) and show(_t1 <= _cap) and show(_t2 <= _cap) and show(_t3 <= _cap)


# -------------------------------------------------------------------------------------------------------
# The omega-limit part: the three textbook steps, held as named sorries.
# -------------------------------------------------------------------------------------------------------
@theorem
def bolzano_weierstrass_in_a_compact_set():
    """A sequence in a compact subset of R^n has a convergent subsequence, with a limit in the set."""
    return sorry("textbook: K_N is closed and bounded in R^n (g and S are continuous), so it is compact")


@theorem
def intermediate_value_theorem():
    """S continuous, S(t1) < N < S(t2), t1 < t2: some s in (t1, t2) has S(s) = N."""
    return sorry("textbook: intermediate value theorem")


@theorem
def a_continuous_function_has_a_maximum_on_a_compact_interval():
    """Used for the turn of an excursion: R is continuous, end values smaller, so the max is interior."""
    return sorry("textbook: extreme value theorem; at an interior maximum of a C^2 function R' = 0, R'' <= 0")


@theorem
def omega_limit_part_given_the_textbook_steps():
    """x in T_d  iff  omega(x) is compact and meets {g = d}. The proof is in the .md, section 3."""
    return bolzano_weierstrass_in_a_compact_set() and intermediate_value_theorem()


# -------------------------------------------------------------------------------------------------------
# The sandwich at one far turn, the hand inputs, and what follows.  u, R, B as in c2-m1-a1.
# -------------------------------------------------------------------------------------------------------
_u = unknown("u equals E_pair minus E")
_R = unknown("R", above=0)
_B = unknown("B equals G m_k m_i plus m_j", above=0)
_eps = unknown("eps", above=0)
_S = unknown("S comma a bound on the radii", above=0)
_Kc = unknown("Kc comma a number with eps Kc more equals 345 over 343 B", above=0)


@theorem
def turn_sandwich_of_c2_m1_a1():
    """J-sand: (275/686) B <= u R <= (345/343) B at a far apocentre (R >= 8 r, R' = 0, R'' <= 0)."""
    return sorry("c2-m1-a1 Theorem (sandwich); itself resting on three textbook calculus sorries")


@theorem
def far_body_facts_of_g9():
    """J-far: close pair unique when S > 2a, R'' <= -K/(2R^2) for R >= L1, S - a <= R <= S, R' >= 0 on R >= L1 if R' >= 0 once."""
    return sorry("r2-g9-t3-chazy-partition, Sections 3 to 5 (read); F2 and F4 of r2-g4-ledger-K3")


def _sandwich():
    return (_u * _R >= 275 * _B / 686, _u * _R <= 345 * _B / 343)


@theorem
def a_margin_at_a_turn_bounds_the_turn_radius():
    """u >= eps at a far turn gives eps R <= (345/343) B. (UM implies bounded turn radii.)"""
    lo, hi = _sandwich()
    with given(lo, hi, _u >= _eps):
        return show(_R * _eps <= 345 * _B / 343, using=[_R * _u >= _R * _eps])


@theorem
def a_bounded_turn_radius_gives_a_margin():
    """R <= S at a far turn gives u S >= (275/686) B. (B without T_d has the turn margin.)"""
    lo, hi = _sandwich()
    with given(lo, hi, _R <= _S):
        return show(_u * _S >= 275 * _B / 686, using=[_u * _S >= _u * _R, _u >= 0 * _R])


@theorem
def the_margin_of_the_orbit_is_the_smaller_of_the_floor_margin_and_the_turn_margin():
    """eps1 = inf g - d > 0 and u S >= (275/686) B. Take eps = min(eps1, (275/686) B / S): both are >= eps."""
    e1 = unknown("eps1", above=0)
    em = unknown("eps_m", above=0)
    e = unknown("eps_min", above=0)
    with given(e <= e1, e <= em, _u * _S >= 275 * _B / 686, em * _S == 275 * _B / 686, _S > 0 * _S):
        return show(_u >= e, using=[_u * _S >= em * _S, (_u - em) * _S >= 0 * _S]) and show(e <= e1)


@theorem
def an_o_peak_beats_every_margin():
    """O: some far turn has R >= Kc + 1 where eps Kc >= (345/343) B. Then eps R > (345/343) B, but u >= eps
    would give eps R <= (345/343) B (previous theorem). So u < eps at that turn: no common margin on turns."""
    lo, hi = _sandwich()
    with given(lo, hi, _R >= _Kc + 1, _eps * _Kc >= 345 * _B / 343):
        return show(_R * _eps > 345 * _B / 343, using=[_R * _eps >= _Kc * _eps + _eps]) and show(
            _u * _R <= 345 * _B / 343
        )


@theorem
def the_peak_of_the_size_is_a_peak_of_the_turn_radius():
    """S <= R + a at the peak (close pair, J-far). So S_peak >= N gives R >= N - a: unbounded S gives unbounded R."""
    s_peak = unknown("S at its peak", above=0)
    a = unknown("a", above=0)
    n = unknown("N", above=0)
    with given(s_peak <= _R + a, s_peak >= n):
        return show(_R >= n - a)


# -------------------------------------------------------------------------------------------------------
# A launch with no later turn is a P orbit: R' falls at least linearly while R is bounded.
# -------------------------------------------------------------------------------------------------------
_v0 = unknown("R' tau more 0", above=0)
_vt = unknown("R' t")
_kap = unknown("kappa equals K over 2 Rmax^2", above=0)
_dt = unknown("t minus tau", above=0)
_k = unknown("K", above=0)
_ir2 = unknown("1 over R^2", above=0)
_irm = unknown("1 over Rmax^2", above=0)
_acc = unknown("R''")


@theorem
def the_far_pull_is_at_least_a_fixed_amount_while_R_is_bounded():
    """R'' <= -K/(2R^2) and R <= Rmax (so 1/R^2 >= 1/Rmax^2) give R'' <= -K/(2 Rmax^2) = -kappa."""
    with given(_acc <= -_k * _ir2 / 2, _ir2 >= _irm, _k > 0 * _k, _kap == _k * _irm / 2):
        return show(_acc <= -_kap, using=[_k * _ir2 >= _k * _irm])


@theorem
def a_launch_with_no_turn_has_unbounded_radius():
    """R' <= R'(tau) - kappa (t - tau) and (t - tau) kappa >= R'(tau) give R'(t) <= 0: a turn, not R' > 0 for ever.
    So R' > 0 for ever forces R unbounded; R increasing then gives R -> infinity, S -> infinity: P."""
    with given(_vt <= _v0 - _kap * _dt, _dt * _kap >= _v0):
        return show(_vt <= 0 * _v0)


# -------------------------------------------------------------------------------------------------------
# The whole lemma, given the named sorries.
# -------------------------------------------------------------------------------------------------------
@theorem
def the_failure_set_given_the_hand_joins():
    return (
        the_cover_and_the_failure_table()
        and the_hit_floor_bounds_the_potential()
        and the_hit_floor_bounds_every_speed()
        and omega_limit_part_given_the_textbook_steps()
        and a_continuous_function_has_a_maximum_on_a_compact_interval()
        and turn_sandwich_of_c2_m1_a1()
        and far_body_facts_of_g9()
        and a_margin_at_a_turn_bounds_the_turn_radius()
        and a_bounded_turn_radius_gives_a_margin()
        and the_margin_of_the_orbit_is_the_smaller_of_the_floor_margin_and_the_turn_margin()
        and an_o_peak_beats_every_margin()
        and the_peak_of_the_size_is_a_peak_of_the_turn_radius()
        and the_far_pull_is_at_least_a_fixed_amount_while_R_is_bounded()
        and a_launch_with_no_turn_has_unbounded_radius()
    )
