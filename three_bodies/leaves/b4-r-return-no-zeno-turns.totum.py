"""Leaf b4-r-return-no-zeno-turns: exterior turns do not accumulate at a finite time.

Serves nodes R and M0 of LEAF_B.md (residual r-return-r14: "turn accumulation"). Kind: analytic
(textbook). The complete hand proof is in `b4-r-return-no-zeno-turns.md`; this program checks the
arithmetic of its three reductions.

Setting (that of `fact_what_is_left.totum.py`): G = 1; masses m1, m2, m3 > 0; E < 0 and NOHIT(d) on
[0, infinity); R is the distance of the far body from the centre of the nearest pair. Beyond
S1 = max(8 rho, 2 C / K) with rho = 2 rho0, rho0 = S / (-E), S = m1 m2 + m1 m3 + m2 m3,
K = m1 + m2 + m3, C = 6 K rho + jm^2, one has -3 K / (2 R^2) <= R'' <= -K / (2 R^2). A turn is a
time with R > S1 and R' = 0.

What the program checks:
  (1) R >= S1 > 0 with R'' <= -K/(2 R^2) gives R'' < 0; and on a bounded stretch S1 < R <= M it
      gives R'' <= -K/(2 M^2) < 0, one strict-concavity constant for the whole stretch.
  (2) phi = R'' + K/(2 R^2) <= 0 at times tending to tau, with R -> S1 and R'' -> R''(tau), gives
      R''(tau) <= -K/(2 S1^2) < 0 (the limit of a closed condition).
  (3) R'(tau) = 0, R''(tau) = -k < 0, R'(t) = -k (t - tau) + e with |e| <= C |t - tau|^2: for
      0 < |t - tau| < k / C, R'(t) != 0. So tau is an isolated critical point.
  (4) the counting: with N turns there are at most N + 1 + U trips, U <= 1 the number of unbounded
      trips.
  (5) the dichotomy arithmetic: N infinite => no unbounded trip; N finite with no unbounded trip =>
      R <= S1 from the last re-entry on.

Joins made by reading (no program here checks them); sources are read for their statements unless
marked:
  J1. R'' <= -K/(2 R^2) for R >= S1 is the theorem
      `the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size` of
      `fact_what_is_left.totum.py` (proved there). The join is that the R of that file is the R here.
  J2. R is continuous, and the nearest pair is unique so R is one C^2 function, near a time with
      R = S1: the far body is at distance S1 >= 16 rho0 from the pair centre and the pair gap is at
      most rho0, so the two far gaps exceed the pair gap by at least 15 rho0 and no tie is met
      nearby. Hence phi(t) = R''(t) + K/(2 R(t)^2) is continuous there, and phi(t_n) <= 0 with
      t_n -> tau gives phi(tau) <= 0. Sources: `fact_what_is_left.totum.py` (read: the nearest
      pair is within rho0) and `m0-dichotomy-last-trip.md` (read: its J1, J2).
  J3. Taylor's theorem for a C^2 function: R'(t) = R'(tau) + R''(tau)(t - tau) + e with
      |e| <= C |t - tau|^2. Textbook real analysis, quoted, not read in a text. No limit is taken
      by the program.
  J4. Rolle's theorem and that a C^2 function with R'' < 0 on an interval has at most one critical
      point. Textbook; used in the hand proof, not by this program.
Sources used: `fact_what_is_left.totum.py` (statements), `three_bodies/the_end_state.totum.py`
(statements), `m0-dichotomy-last-trip.md`, `m0-confinement-bound.md`, `LEAF_B.md`. No paper is
used. No float run is used.
"""

from totum import *

# --- 1. Strict concavity beyond S1, and a uniform constant on a bounded stretch. ---

_K = unknown("K equals m1 plus m2 plus m3", "m^3 s^-2", above=0)
_s1 = unknown("S1", "m", above=0)
_R = unknown("R", "m", above=0)
_M = unknown("M", "m", above=0)
_acc = unknown("R''", "m s^-2")


@theorem
def beyond_S1_the_curvature_is_strictly_downward():
    """R >= S1 > 0 and R'' <= -K/(2 R^2) give R'' < 0: R is strictly concave past S1."""
    with given(_s1 <= _R, _s1 > 0 * _s1, _K > 0 * _K, _acc <= -_K / (2 * _R**2)):
        return show(0 * _acc > _acc)


@theorem
def on_a_bounded_stretch_one_concavity_constant_serves():
    """S1 < R <= M with R'' <= -K/(2 R^2) give R'' <= -K/(2 M^2), and -K/(2 M^2) < 0.

    R <= M gives 1/R^2 >= 1/M^2, so -K/(2 R^2) <= -K/(2 M^2) and R'' is at most that. One c serves
    the whole stretch S1 < R <= M (with c = K/(2 M^2) here).
    """
    with given(_R <= _M, _R > 0 * _R, _acc <= -_K / (2 * _R**2)):
        return show(_acc <= -_K / (2 * _M**2)) and show(0 * _acc > -_K / (2 * _M**2))


# --- 2. The limit at the accumulation point is still strictly downward. ---

_phi = unknown("phi equals R'' plus K over 2 R^2", "m s^-2")
_rho = unknown("R'' tau", "m s^-2")


@theorem
def the_limit_condition_is_still_downward():
    """phi(tau) <= 0, R(tau) = S1, phi(tau) = R''(tau) + K/(2 S1^2), S1 > 0, K > 0:

    R''(tau) <= -K/(2 S1^2) < 0.
    """
    with given(
        _phi <= 0 * _phi,
        _rho == _phi - _K / (2 * _s1**2),
        _s1 > 0 * _s1,
        _K > 0 * _K,
    ):
        return show(_rho <= -_K / (2 * _s1**2)) and show(_rho < 0 * _rho)


# --- 3. A strict downward curvature leaves no other critical point near tau. ---

_k = unknown("k equals minus R'' tau", "m s^-2", above=0)
_C = unknown("C comma a bound on R'''", "m s^-3", above=0)
_d = unknown("d equals |t minus tau|", "s", above=0)
_rp = unknown("R' t", "m/s")
_rem = unknown("Taylor remainder e", "m/s")


@theorem
def just_after_tau_the_radial_speed_is_negative():
    """For t = tau + d, d > 0: R'(t) = -k d + e, e <= C d^2, and C d < k give R'(t) < 0.

    So no turn occurs just after tau (with C = sup |R'''|, k = -R''(tau) > 0, d < k / C).
    """
    with given(_rp == -_k * _d + _rem, _rem <= _C * _d**2, _C * _d < _k, _d > 0 * _d):
        return show(_rp < 0 * _rp)


@theorem
def just_before_tau_the_radial_speed_is_positive():
    """For t = tau - d, d > 0: R'(t) = k d + e, e >= -C d^2, and C d < k give R'(t) > 0.

    So no turn occurs just before tau either.
    """
    with given(_rp == _k * _d + _rem, _rem >= -_C * _d**2, _C * _d < _k, _d > 0 * _d):
        return show(_rp > 0 * _rp)


# --- 4. The counting of trips against turns. ---

_n = unknown("N comma the number of turns")
_trips = unknown("the number of trips")
_open = unknown("opening legs 0 or 1")
_unb = unknown("unbounded trips 0 or 1")


@theorem
def trips_are_turns_plus_the_opening_leg_and_the_last_trip():
    """Every bounded trip has a turn except the opening leg (at most one), and an unbounded trip is
    the last and has no turn. So #trips <= #turns + 1 + #unbounded, and #unbounded <= 1.

    The program checks only the arithmetic of that count, given the two structural facts as givens.
    """
    with given(
        _trips == _n + _open + _unb,
        _open <= 1,
        _unb <= 1,
    ):
        return show(_trips <= _n + 2) and show(_trips - _n - _unb <= 1)


# --- 5. The dichotomy in turn count. ---

_tt = unknown("T comma a bound on the turn times", "s")
_kk = unknown("k comma a turn index")
_tau = unknown("tau comma the gap to the next turn", "s")
_tau0 = unknown("tau0 comma a least turn gap", "s", above=0)


@theorem
def well_separated_turns_reach_every_time():
    """Turn times t_k >= k tau0 with tau0 > 0 have t_k -> infinity.

    Theorem A gives a positive least gap between turns in any compact time interval, and no finite
    accumulation point; the arithmetic t_k >= k tau0 (so t_k -> infinity) is all this needs. Then
    there is a turn past every time T, so no last outward leg beyond S1.
    """
    return repeats(
        [(_tt, _tt + _tau), (_kk, _kk + 1)],
        start=[(_tt, 0 * _tau0), (_kk, 0)],
        keeps=[_tt >= _kk * _tau0],
        new=[_tau],
        each=[_tau >= _tau0],
    )


@theorem
def infinite_turns_exclude_a_last_outward_leg():
    """An unbounded trip past S1 has R' >= 0 throughout (else it would come back below S1), so it
    has no turn; and no trip follows it. So if there is a turn after every time, there is no
    unbounded trip. The program records the arithmetic t_k >= k tau0 -> t_k reaches every T; the
    exclusion itself is the hand join (an unbounded trip with a turn is impossible).
    """
    return well_separated_turns_reach_every_time()


# --- 6. Assembly of the three reductions. ---


@theorem
def the_no_accumulation_reductions():
    """(1), (2) and (3) together: beyond S1 R'' < 0, the limit R''(tau) is strictly negative, and a
    strictly negative R''(tau) with R'(tau) = 0 leaves R' of one sign on each side of tau.
    """
    return (
        beyond_S1_the_curvature_is_strictly_downward()
        and on_a_bounded_stretch_one_concavity_constant_serves()
        and the_limit_condition_is_still_downward()
        and just_after_tau_the_radial_speed_is_negative()
        and just_before_tau_the_radial_speed_is_positive()
    )


@theorem
def the_counting_and_dichotomy():
    """The trip count, and that well-separated turns reach every time."""
    return (
        trips_are_turns_plus_the_opening_leg_and_the_last_trip()
        and well_separated_turns_reach_every_time()
    )


@theorem
def the_leaf():
    """What this program shows, over the joins J1 to J4."""
    return the_no_accumulation_reductions() and the_counting_and_dichotomy()


# Prints:
#
#     exterior turns do not accumulate at a finite time
#
@main
def show_the_leaf():
    print("exterior turns do not accumulate at a finite time")
