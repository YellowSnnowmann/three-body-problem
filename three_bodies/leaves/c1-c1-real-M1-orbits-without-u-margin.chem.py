"""c1-c1: real M1 orbits without a common u-margin (conditional on GMPS Theorem 1.3).

See c1-c1-real-M1-orbits-without-u-margin.md. This file checks only exact algebra. Everything about the
orbits of GMPS (arXiv:2207.14351) and everything taken from other repo files is a named sorry.

Joins made by reading, which no program checks (each is a named sorry below, or a hand line in the md):

- `gmps_theorem_1_3_with_the_regime`: Theorem 1.3 as quoted (abstract and statements only; proofs not read),
  PLUS the regime that the statement only describes in words ("approximately circular"). The theorem gives
  a real planar orbit with E < 0 whose forward motion is oscillatory (OS+), m0 != m1. The regime part
  (c <= |q0 - q1| <= P for all t >= 0, with P <= 2 c) is not a theorem statement. It is the one join.
- `repo_far_body_lemmas`: from fact_what_is_left.chem.py (nearest distance <= rho0, S1, concavity beyond S1)
  and the margin-formula leaves (jacobi split F, tide bound T1, tide acceleration bound), joined by reference.
- the launch, trip and turn words of LEAF_B.md; and the plain-logic steps of the md (section 5), by hand.

Checked here, exactly: the constant 345/343 < 1.006; that a turn radius above 1006 B / (1000 e) forces a margin
below e; that no u_* > 0 survives; the nearest-pair arithmetic; R against the largest distance; S1 >= 8 P; the
concavity step (a falling concave R hits 0). No float is used.
"""

from chemlean import *

_u, _w, _R, _B = (unknown(name) for name in ("u", "w", "R", "B"))


# --- 1. The upper side of the turn sandwich, and what it does to a common margin ----------------------


@theorem
def the_sandwich_constant_is_below_1006_thousandths():
    """345/343 < 1.006, so u <= (345/343) w implies 1000 u <= 1006 w. 343 * 1006 = 345058 > 345000."""
    with given(_w > 0, 343 * _u <= 345 * _w):
        return show(1000 * _u <= 1006 * _w, using=[345000 * _w <= 345058 * _w])


@theorem
def a_far_turn_with_a_large_radius_has_a_small_margin():
    """At a turn with u <= 1.006 B/R (w R = B) and R >= N > 0: u <= 1.006 B/N."""
    N = unknown("N", above=0)
    with given(_R > 0, _w * _R == _B, _B > 0, 1000 * _u <= 1006 * _w, _R >= N):
        a = show(1000 * _u * _R <= 1006 * _B)
    with given(1000 * _u * _R <= 1006 * _B, _R >= N, _u >= 0, N > 0):
        return a and show(1000 * _u * N <= 1006 * _B, using=[_u * N <= _u * _R])


@theorem
def a_common_margin_bounds_every_turn_radius():
    """If u_n >= u_* > 0 at a turn and 1000 u_n R_n <= 1006 B, then 1000 u_* R_n <= 1006 B, that is
    R_n <= 1006 B/(1000 u_*). So turn radii that are not bounded by this number (the md, section 5) cannot
    belong to an orbit with the common margin u_*."""
    us, Rn, un = (unknown(name) for name in ("u_star", "R_n", "u_n"))
    with given(us > 0, un >= us, Rn > 0, 1000 * un * Rn <= 1006 * _B):
        return show(1000 * us * Rn <= 1006 * _B, using=[us * Rn <= un * Rn])


# --- 2. The pair stays nearest, R against the largest distance, S1 against P -------------------------


@theorem
def the_pair_is_nearest_when_the_far_body_is_more_than_twice_the_pair_size_away():
    """Far body 2: q2 - q0 = Q2 + s0 Q1 and q2 - q1 = Q2 - s1 Q1, 0 < s < 1. Each is at least R - s r >= R - r.
    If R > 2 r this is above r, the distance of the pair {0,1}."""
    R, r, s, d = (unknown(name) for name in ("R", "r", "s", "d"))
    with given(r > 0, s > 0, s < 1, R > 2 * r, d >= R - s * r):
        return show(d > r, using=[s * r < r])


@theorem
def the_far_radius_and_the_largest_distance_differ_by_at_most_P():
    """Let D be the largest of the three distances, r <= P the pair distance, R the Jacobi far radius.
    D >= (distance of body 2 to body 0) >= R - P, and D <= R + P. So |D - R| <= P."""
    D, r, P, d0, d1 = (unknown(name) for name in ("D", "r", "P", "d0", "d1"))
    with given(r <= P, d0 >= _R - r, D >= d0):
        low = show(D >= _R - P)
    with given(r <= P, d0 <= _R + r, d1 <= _R + r, D <= _R + P, r >= 0):
        return low and show(D <= _R + P)


@theorem
def S1_is_at_least_eight_times_the_pair_bound_P():
    """rho = 2 rho0 and S1 >= 8 rho. At a time where {0,1} is nearest, rho0 >= r(t) >= c (repo: nearest distance
    <= rho0). With P <= 2 c this gives rho >= 2 c >= P, so S1 >= 8 rho >= 8 P."""
    rho0, rho, c, P, S1, rt = (unknown(name) for name in ("rho0", "rho", "c", "P", "S1", "rt"))
    with given(rho == 2 * rho0, rho0 >= rt, rt >= c, P <= 2 * c, S1 >= 8 * rho):
        return show(S1 >= 8 * P, using=[rho >= 2 * c, 2 * c >= P])


@theorem
def a_turn_beyond_a_large_radius_has_R_at_least_eight_times_the_pair_distance():
    """The turn hypothesis of the sandwich, R >= 8 r. From R >= 8 P and r <= P."""
    r, P = unknown("r"), unknown("P")
    with given(r <= P, _R >= 8 * P):
        return show(_R >= 8 * r)


# --- 3. Concavity beyond S1: why trips exist ----------------------------------------------------------


@theorem
def a_concave_far_radius_that_falls_once_reaches_zero():
    """Beyond S1, R'' < 0 (repo). If R > S1 on [t0, T] and R'(t0) = -v < 0, then R' <= -v there and
    R(t) <= R0 - v (t - t0). At t - t0 = R0/v this is <= 0, impossible for R > 0. So a stretch with
    R > S1 on a half line has R' >= 0 throughout: R is non-decreasing."""
    R0, v, dt, Rt = (unknown(name) for name in ("R0", "v", "dt", "Rt"))
    with given(R0 > 0, v > 0, dt * v == R0, Rt <= R0 - v * dt):
        return show(Rt <= 0)


# --- Not shown. Named sorries. -------------------------------------------------------------------------


@theorem
def gmps_theorem_1_3_with_the_regime():
    """GMPS Theorem 1.3 (quoted; abstract and statements only): masses m0 != m1, X^- cap Y^+ non-empty for
    X, Y in {OS, B, PE3, HE3}; negative energy; planar; bodies 0 and 1 'approximately circular'; the invariant set
    contains the OS orbits (Theorem 1.4). USED: an orbit with OS in the future, E < 0, planar, and constants
    0 < c <= P <= 2 c with c <= |q0 - q1| <= P for all t >= 0 and limsup D = infinity, liminf D < infinity (D the
    largest mutual distance). The bounds c, P are the regime, NOT a statement of the theorem. Proofs not read."""
    return sorry("gmps_oscillatory_orbit_with_pair_kept_in_a_fixed_annulus_for_all_forward_time")


@theorem
def repo_far_body_lemmas():
    """fact_what_is_left.chem.py: (i) the nearest distance is at most rho0 = G (sum m_i m_j)/|E| at every time;
    (ii) for R >= S1 = max(8 rho, 2C/K): -3K/(2R^2) <= R'' <= -K/(2R^2), so R is strictly concave there.
    m2-turn-margin-formula and K6: jacobi split (F), tide bound T1, tide acceleration bound, giving at every
    turn with R >= 8 r: u <= (345/343) B/R (K6 Theorem S, upper side, which needs R' = 0 only)."""
    return sorry("repo_and_k6_lemmas_joined_by_reference")


@theorem
def the_real_orbits_are_M1_with_unbounded_turn_radii_and_no_common_margin():
    """Combines the sorries and the checked steps, as in section 5 of the md. The plain-logic parts (the
    trip structure, the subsequence of turns) are hand lines there."""
    base = gmps_theorem_1_3_with_the_regime() and repo_far_body_lemmas()
    return base and the_sandwich_constant_is_below_1006_thousandths() and a_common_margin_bounds_every_turn_radius()


@main
def run():
    print("c1-c1: algebra checked; GMPS Theorem 1.3 (with its regime) and the repo and K6 lemmas are named sorries")
