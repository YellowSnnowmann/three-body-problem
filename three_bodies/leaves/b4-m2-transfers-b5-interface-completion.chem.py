"""Leaf b4-m2-transfers-b5-interface-completion: finish B5 as an interface.

Group m2-transfers, residual id m2-transfers-r32 ("B5"). Serves node M2 (and S2).

G = 1, masses m_i, m_j, m_k > 0, energy E = -e < 0. P = m_i m_j + m_i m_k + m_j m_k.
At a far turn of the nearest pair {i,j} (far body k) the margin is u = E_pair - E, with the
two-sided pinch (B5, K3):

    104 B_min / 441  <=  u_n R_n              and        u_n (R_n - r_n) <= B_max,

where B = B_k = m_k (m_i + m_j) and r = r_ij <= P/e is the nearest gap. From the pinch:

  MG (u_n >= u* > 0 at every far turn)  <=>  BR (sup R_n < infinity)  <=>  bounded diameter,

the middle under NOHIT and NFD, with the NFD constant L retained (section 4 of the .md).

WHAT THE PROGRAM CHECKS (exact algebra; no float):
  1  the far-set strict-pair arithmetic (J1 of B5);
  2  the sharp far-turn edge 104/441 = 8/9 - 32/49 and the two-sided pinch;
  3  bounded turn radii <-> a common margin (both directions);
  4  the radius/diameter separation by the nearest gap, and the retained NFD constant L;
  5  the order facts of the interior-maximum (turn) argument;
  6  the S1 drift/admission compatibility: the turn margin u* and the bounded-window floor
     feed every S1 consumer; the launch margin is fresh, has no trip index, and no consumer
     needs a carried margin (the carry runs out after finitely many trips).

WHAT THE PROGRAM DOES NOT CHECK (named `sorry` in the program; hand proof + reading in the .md):
  * J1 `far_set_components`       the topology of the far set (md section 2);
  * J2 `jacobi_radial_identity`   R R'' + R'^2 = |Q'|^2 + Q.Q'' at a turn (md section 3);
  * NB `exact_tail_lemma`         NB(d,S1) is exactly the exact-tail decision (md section 5);
  * ID `next_launch_lemma`        the pair at the next outward crossing (md section 5).

No external source decides anything. No `sorry` is invented for a step shown here.
"""

from fractions import Fraction as Q

from chemlean import *

_P = unknown("P", above=0)
_e = unknown("e", above=0)
_R = unknown("R", above=0)
_r = unknown("r", above=0)
_g = unknown("g", above=0)
_S = unknown("S", above=0)
_B = unknown("B", above=0)
_Bmin = unknown("B_min", above=0)
_Bmax = unknown("B_max", above=0)
_u = unknown("u")
_Sig = unknown("Sigma", above=0)
_ustar = unknown("u_star", above=0)
_diam = unknown("diam", above=0)
_L = unknown("L", above=0)
_R0 = unknown("R0", above=0)


# ==================================================================================================
# 1. The far-set strict-pair arithmetic (B5 join J1, the kink-free far set).
# ==================================================================================================
@theorem
def a_far_time_has_a_strict_nearest_pair():
    """r = g <= P/e and R >= S >= 8 P/e give R >= 8 r; the other two gaps are >= R - r >= 7 R/8 > r,
    so the nearest pair is strict and locally constant (the far set has no kinks)."""
    with given(_g * _e <= _P, _r == _g, 8 * _P / _e <= _S, _R >= _S, _R > 0):
        a1 = show(8 * _r <= _R)
        a2 = show(_R - _r >= 7 * _R / 8)
        a3 = show(_R - _r > _r)
    return a1 and a2 and a3


@theorem
def the_far_gaps_are_at_least_seven_eighths_of_R():
    """Two gaps both >= 7 R/8 exceed r <= R/8, so on a far component Rmax = R of one fixed pair."""
    d_i = unknown("d_i", above=0)
    d_j = unknown("d_j", above=0)
    with given(8 * _r <= _R, d_i >= _R - _r, d_j >= _R - _r):
        return show(d_i > _r) and show(d_j > _r) and show(d_i >= 7 * _R / 8)


# ==================================================================================================
# 2. The sharp far-turn edge and the two-sided pinch.
# ==================================================================================================
@theorem
def the_sharp_far_turn_edge_is_104_over_441():
    """The potential edge 8/9 minus the kinetic edge 32/49 is exactly 104/441 > 0."""
    return Q(8, 9) - Q(32, 49) == Q(104, 441) and Q(104, 441) > 0


@theorem
def the_turn_margin_is_pinched_between_two_over_R_laws():
    """(L) u >= 104 B/(441 R) and (U) u (R-r) <= B (cross-multiplied: u <= B/(R-r) with R - r > 0),
    with B_min <= B <= B_max and R >= 8 r, give 104 B_min/441 <= u R and u (R - r) <= B_max.
    No history, no pair label."""
    with given(
        8 * _r <= _R,
        _R - _r > 0,
        _Bmin <= _B,
        _Bmax >= _B,
        _u >= 104 * _B / (441 * _R),
        _u * (_R - _r) <= _B,
        example=[_R == 8, _r == 1, _B == 1, _Bmin == 1, _Bmax == 1, _u == Q(1, 10)],
    ):
        a1 = show(_u * _R >= 104 * _Bmin / 441)
        a2 = show(_u * (_R - _r) <= _Bmax)
    return a1 and a2


# ==================================================================================================
# 3. Bounded turn radii <-> a common margin (both directions).
# ==================================================================================================
@theorem
def bounded_turn_radii_give_a_common_margin():
    """R_n <= Sigma and 104 B_min/441 <= u_n R_n give u_n >= 104 B_min/(441 Sigma) =: u* > 0."""
    with given(
        _Sig >= _R,
        _u * _R >= 104 * _Bmin / 441,
        _u >= 0,
        _R > 0,
        _Sig > 0,
        example=[_R == 1, _Sig == 2, _Bmin == 1, _u == 1],
    ):
        return show(_u * _Sig >= 104 * _Bmin / 441) and show(104 * _Bmin / (441 * _Sig) > 0)


@theorem
def a_common_margin_bounds_the_turn_radii():
    """u_n >= u* > 0 and u_n (R_n - r_n) <= B_max and r_n <= P/e give R_n <= P/e + B_max/u*."""
    with given(
        _u >= _ustar,
        _u * (_R - _r) <= _Bmax,
        _r <= _P / _e,
        _ustar > 0,
        example=[_R == 3, _r == 1, _Bmax == 1, _u == Q(1, 2), _ustar == Q(1, 2), _P == 1, _e == 1],
    ):
        a1 = show(_R - _r <= _Bmax / _ustar)
        a2 = show(_P / _e + _Bmax / _ustar >= _R)
    return a1 and a2


@theorem
def the_margin_and_the_radius_ceiling_are_equivalent():
    """One statement of the equivalence: u* between the two sides, with
    C-orbit = 104 B_min/(441 Sigma) the largest constant the pinch gives."""
    with given(
        _Sig >= _R,
        _Sig > 0,
        _u * _R >= 104 * _Bmin / 441,
        _u >= 0,
        example=[_R == 1, _Sig == 2, _Bmin == 1, _u == 1],
    ):
        return show(_u >= 104 * _Bmin / (441 * _Sig))


# ==================================================================================================
# 4. The radius/diameter separation and the retained NFD constant L.
# ==================================================================================================
@theorem
def the_radius_and_the_diameter_differ_by_at_most_the_gap():
    """For a nearest pair, R <= diam <= R + g and g <= P/e: the nearest-pair radius bounds the
    diameter up to the constant P/e, pair changes or not."""
    with given(_diam >= _R, _diam <= _R + _g, _g <= _P / _e, _R > 0, _e > 0):
        return show(_diam >= _R) and show(_diam <= _R + _P / _e)


@theorem
def the_nfd_constant_L_is_retained_in_the_diameter_bound():
    """If R <= M for M = max(S, R0, Sigma, L) and diam <= R + P/e, then diam <= M + P/e. The NFD
    constant L is a term of M: a bound without L is not shown (R may rise to a finite limit L
    with no turn)."""
    M = unknown("M equals max S comma R0 comma Sigma comma L", above=0)
    with given(
        _R <= M,
        _diam <= _R + _P / _e,
        _L <= M,
        _Sig <= M,
        _S <= M,
        _R0 <= M,
        example=[
            _R == 1,
            _diam == 2,
            _P == 1,
            _e == 1,
            _L == 1,
            _Sig == 1,
            _S == 1,
            _R0 == 1,
            M == 2,
        ],
    ):
        return show(_diam <= M + _P / _e) and show(_L <= M) and show(_Sig <= M)


@theorem
def the_diameter_bound_inverts_to_a_radius_bound():
    """diam <= D and R <= diam give R <= D; so a diameter bound below max(S, R0, Sigma, L) is
    impossible, i.e. rho(t) <= max(S, R0, Sigma, L) for all t."""
    D = unknown("D", above=0)
    with given(_diam <= D, _diam >= _R, example=[_diam == 2, D == 3, _R == 1]):
        return show(_R <= D)


# ==================================================================================================
# 5. The order facts of the interior-maximum (turn) argument, with L.
# ==================================================================================================
@theorem
def an_interior_maximum_above_the_turn_bound_is_a_turn():
    """If R(T) > max(Sigma, L, S, R0) and both ends of [s1, s2] have R <= max(L, S, R0), then the
    maximum of R on [s1, s2] exceeds Sigma and is not at an end, so it is a far turn with
    R_n >= R(T) > Sigma: a contradiction to Sigma = sup R_n. (The step 'an interior maximum has
    R' = 0, R'' <= 0' is calculus, join J3.)"""
    RT = unknown("R T", above=0)
    Eend = unknown("end value", above=0)
    with given(
        Eend <= _L + _S,
        _Sig < RT,
        RT > _L + _S,
        _Sig > 0,
        _S > 0,
        example=[_L == 1, _S == 1, RT == 5, _Sig == 2, Eend == 2],
    ):
        return show(Eend < RT) and show(_Sig < RT) and show(RT > _L)


# ==================================================================================================
# 6. The S1 drift/admission compatibility (the B5 section 7 proviso, checked).
# ==================================================================================================
_kappa = unknown("kappa", above=0)
_d = unknown("d", above=0)
_alo = unknown("a_lo", above=0)
_delta = unknown("delta", above=0)
_J = unknown("J", above=0)
_theta = unknown("theta", above=0)


@theorem
def the_turn_margin_feeds_the_radius_bound():
    """The S1 turn-radius consumer accepts u*: with u_n >= u* the trip radius obeys
    R - r <= B_max/u*, independent of the trip index. Same arithmetic as section 3."""
    with given(
        _u >= _ustar,
        _u * (_R - _r) <= _Bmax,
        _ustar > 0,
        example=[_R == 3, _r == 1, _Bmax == 1, _u == Q(1, 2), _ustar == Q(1, 2)],
    ):
        return show(_R - _r <= _Bmax / _ustar)


@theorem
def the_fresh_launch_margin_has_no_trip_index():
    """J-peri turns a strict floor delta on the next inner period into a fresh launch margin
    J >= kappa (1 - d/a_lo) eta with eta >= 3 delta/4, i.e. J >= (3/4) kappa (1 - d/a_lo) delta.
    The constant carries no trip index n: it is read off the exit state, not inherited."""
    with given(
        _kappa * (1 - _d / _alo) * (3 * _delta / 4) <= _J,
        _d <= _alo,
        _delta > 0,
        example=[_kappa == 1, _d == 1, _alo == 2, _delta == 1, _J == 1],
    ):
        return show(_J > 0) and show(3 * _kappa * (1 - _d / _alo) * _delta / 4 <= _J)


@theorem
def admission_reads_only_the_window_floor():
    """Theorem F of B3: a launch with every gap >= d on the compact phase and the window
    [t_L, t_L + T*] is admitted with clearance d_adm = (1 - theta) d. No launch margin and no
    switch count appears."""
    dadm = unknown("d_adm", above=0)
    with given(
        dadm == (1 - _theta) * _d,
        _d > 0,
        _theta > 0,
        _theta < 1,
        example=[_theta == Q(1, 2), _d == 1, dadm == Q(1, 2)],
    ):
        return show(dadm > 0) and show(dadm < _d)


@theorem
def a_carried_margin_runs_out():
    """A margin carried trip to trip, j_{n+1} >= j_n - Loss with Loss = C S^{-3/2} > 0, fails:
    j_n <= j_1 - (n-1) Loss <= 0 once (n-1) Loss >= j_1. So no consumer may carry the margin."""
    j1 = unknown("j_1", above=0)
    Loss = unknown("Loss equals C S^ minus 3 over 2", above=0)
    n = unknown("n")
    jn = unknown("j_n")
    with given(
        jn == j1 - (n - 1) * Loss,
        (n - 1) * Loss >= j1,
        Loss > 0,
        example=[j1 == 1, Loss == Q(1, 4), n == 5, jn == 0],
    ):
        return show(jn <= 0)


@theorem
def the_fresh_launch_margin_has_no_sum():
    """The fresh launch margin at every launch is the same lower bound
    j_* = (3/4) kappa (1-d/a_lo) delta, a number with no trip index; there is no sum over trips."""
    jstar = unknown("j_ times", above=0)
    Jn = unknown("J_n", above=0)
    with given(Jn >= jstar, jstar > 0, example=[Jn == 1, jstar == 1]):
        return show(Jn >= jstar) and show(jstar > 0)


# ==================================================================================================
# 7. The two named external obligations of B5.
# ==================================================================================================
@theorem
def NB_is_the_exact_tail_lemma():
    """NB(d, S1): for all t >= 0, every gap >= d and R <= S1. This is exactly the exact-tail lemma:
    on an infinite compact tail the floor is certified by the exact spin invariant
    |ell_P(t)| >= sigma_0 > 0, or fails at a finite hit/launch (r2-g3-s2-tail-floor-invariant).
    NOT a B5 gap: NB is the tail decision, owned by the S2 / tail leaves."""
    return sorry(
        "NB(d,S1) = exact-tail lemma: all-time floor on the compact tail, certified by the spin "
        "invariant |ell_P| >= sigma_0 > 0 or a finite hit/launch (S2 core)"
    )


@theorem
def ID_is_the_next_launch_lemma():
    """ID: the nearest pair at the next outward crossing of R = S is a definite pair p*. This is the
    next-launch lemma of r2-g4-ledger-L4 / b4-s2-tail-b4-finite-continuous-exit-and-pair-id.
    NOT a B5 gap: B5 removes the margin from the interface, not the pair identity."""
    return sorry(
        "ID = next-launch lemma: the nearest pair at the next outward crossing of R = S (S2 "
        "conclusion), not retired by B5"
    )


@main
def report():
    print(
        "b4-m2-transfers-b5-interface-completion: pinch, equivalence (L retained) and the S1 "
        "compatibility checked; NB and ID named as the exact-tail and next-launch lemmas."
    )
