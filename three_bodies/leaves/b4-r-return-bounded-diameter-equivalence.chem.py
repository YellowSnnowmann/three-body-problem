"""Arithmetic and case logic of b4-r-return-bounded-diameter-equivalence.md.

G = 1; masses m_1, m_2, m_3 > 0; E = -e < 0; NOHIT(d). P = m_1 m_2 + m_1 m_3 + m_2 m_3;
S1 = 8 P/e. At a far time {i,j} is the nearest pair (gap r = g), c_ij its mass-weighted
centre, x_k the far body, Y = x_k - c_ij, R = |Y|, d_i = |x_i - x_k|, d_j = |x_j - x_k|,
B_k = m_k (m_i + m_j), B_min <= B_k <= B_max, u = E_pair - E. A turn is a time with
R >= S1, R' = 0, R'' <= 0. R_n, u_n are the values at turns. diam is the largest gap.

What this program CHECKS, exactly (symbolic unknowns, no floats):

  (1) the Jacobi split of the kinetic energy: with the common centre at rest, the sum
      m_a|v_a|^2 is n|q'|^2 + f|Y'|^2, so T = (n/2)|q'|^2 + (f/2)|Y'|^2 (a polynomial
      identity in the components).
  (2) the energy split it gives:  E = E_pair + T_Y - pot,  hence  u = pot - T_Y.
  (3) the identity  u = e - (pair potential) + (pair motion).
  (4) the distance bounds: the triangle inequality in the components gives |Y +- w| in
      [R - r, R + r] for |w| <= r; and  R >= 8 r  =>  R - r >= 7R/8, R + r <= 9R/8.
  (5) the UPPER sandwich  u <= B_k/(R - r)  AT EVERY FAR TIME (no turn, no radial equation).
  (6) the lower turn sandwich  u >= 23 B_k/(36 R)  from the deep-turn kinetic bound (K).
  (7) direction (=>):  R <= D_max, B_k >= B_min, (6)  =>  u >= 23 B_min/(36 D_max) > 0.
  (8) direction (<=):  u >= u*, (5), B_k <= B_max, r <= P/e  =>  R <= P/e + B_max/u*.
  (9) every gap <= S + P/e once R <= S (confinement, m0-confinement-bound).
 (10) the two opening-leg arithmetic cases.
 (11) the OBSTRUCTION: an explicit REALISABLE far-turn state family (masses given, so that
      P - B = m_i m_j > 0) meeting every arithmetic given of (1) to (5) and (9) whose margin u
      is any eps in (0, 1). So the arithmetic givens alone give no positive margin: direction
      (=>) needs (K).
 (12) the truth table of  bounded diameter  <=>  (RETURN and margin).

Named sorry steps (each stated in the .md, each with the direction that needs it):
  the_deep_turn_kinetic_bound - (K): at a deep turn the far body's motion about the pair is
      at most B_k/(4 R) (equivalently its spin^2 is at most G M R/2). This is the repo's C1b,
      a GLOBAL spin bound at the size threshold; it is NOT arithmetic and NOT the local radial
      equation. Needed by direction (=>) only.
  the_maximum_of_a_bounded_far_trip_is_a_turn - (T): a bounded far trip attains its maximum,
      at a time with R' = 0. Extreme value theorem and Fermat. Needed by direction (<=) only.
  return_for_rational_starts_is_open - node R: RETURN for a given rational start. Open.
      Taken as a hypothesis of the equivalence; not proved here.
  the_compact_phase_floor_is_not_implied_by_launch_margins - the c1-a2 clause (i-c), the S2
      compact-tail problem. Open. Not part of the diameter equivalence.

Joins by reading: the sources listed at the top of the .md. No float run.
"""

from chemlean import *


def _vector(name):
    return [unknown(f"{name}{i}") for i in (1, 2, 3)]


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def _cross(a, b):
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


_R = unknown("R", above=0)
_r = unknown("r", above=0)
_g = unknown("g", above=0)
_P = unknown("P", above=0)
_e = unknown("e", above=0)
_u = unknown("u")
_S = unknown("S", above=0)
_D = unknown("D_max", above=0)
_w = unknown("w", above=0)
_B = unknown("B", above=0)
_Bmin = unknown("B_min", above=0)
_Bmax = unknown("B_max", above=0)
_ustar = unknown("u_star", above=0)
_dik = unknown("dik", above=0)
_djk = unknown("djk", above=0)
_pot = unknown("pot", above=0)
_TY = unknown("T_Y", above=0)
_x_ = unknown("x")
_y_ = unknown("y")


# ---------------------------------------- 1. the Jacobi split of the kinetic energy
@theorem
def the_jacobi_split_of_the_motion():
    """With the common centre at rest (sum m_a v_a = 0), the sum m_a|v_a|^2 is n|q'|^2 + f|Y'|^2,
    so the kinetic energy T = (n/2)|q'|^2 + (f/2)|Y'|^2 = T_pair + T_Y.

    q = x_j - x_i, Y = x_k - c_ij, n = m_i m_j/M_p, f = m_k M_p/M, M_p = m_i + m_j,
    M = m_i + m_j + m_k. A polynomial identity in the components, so it needs no calculus.
    """
    mi, mj, mk = unknown("mi", above=0), unknown("mj", above=0), unknown("mk", above=0)
    vi, vj, vk = _vector("vi"), _vector("vj"), _vector("vk")
    Mp, M = mi + mj, mi + mj + mk
    n, f = mi * mj / Mp, mk * Mp / M
    q = [vj[k] - vi[k] for k in range(3)]
    Y = [vk[k] - (mi * vi[k] + mj * vj[k]) / Mp for k in range(3)]
    left = mi * _dot(vi, vi) + mj * _dot(vj, vj) + mk * _dot(vk, vk)
    right = n * _dot(q, q) + f * _dot(Y, Y)
    with given(*(mi * vi[k] + mj * vj[k] + mk * vk[k] == 0 for k in range(3))):
        return show(left == right)


# ---------------------------------------- 2. the energy split, hence u = pot - T_Y
@theorem
def the_energy_split_gives_the_margin():
    """E = E_pair + T_Y - pot and E_pair = T_pair - U_pair, so u = E_pair - E = pot - T_Y.

    E_pair is the two-body energy of the pair, pot = m_k(m_i/d_i + m_j/d_j) the far body's
    potential, T_Y = (f/2)|Y'|^2 its motion about the pair. This is step (2) of the .md."""
    energy, pair_energy, pair_motion, pair_pull, total_motion, total_pull = (
        unknown(n) for n in ("E", "E_pair", "T_pair", "U_pair", "T_total", "U_total")
    )
    with given(
        energy == total_motion - total_pull,
        total_motion == pair_motion + _TY,
        total_pull == pair_pull + _pot,
        pair_energy == pair_motion - pair_pull,
        _u == pair_energy - energy,
        example=[
            energy == -3,
            pair_energy == -2,
            pair_motion == 1,
            pair_pull == 3,
            total_motion == 2,
            total_pull == 5,
            _TY == 1,
            _pot == 2,
            _u == 1,
        ],
    ):
        return show(_u == _pot - _TY)


@theorem
def the_margin_is_the_escape_energy_less_the_pair_binding_plus_its_motion():
    """u = e - U_pair + T_pair, with e = -E. A second arithmetic form of the margin."""
    energy, pair_energy, pair_motion, pair_pull = (
        unknown(n) for n in ("E", "E_pair", "T_pair", "U_pair")
    )
    escape = unknown("e", above=0)
    with given(
        energy == -escape,
        pair_energy == pair_motion - pair_pull,
        _u == pair_energy - energy,
        example=[
            escape == 1,
            energy == -1,
            pair_energy == -2,
            pair_motion == 1,
            pair_pull == 3,
            _u == -1,
        ],
    ):
        return show(_u == escape - pair_pull + pair_motion)


# ---------------------------------------- 3. distances
@theorem
def the_distance_bounds_beyond_a_strict_nearest_pair():
    """g e <= P, r = g, R >= S >= 8 P/e, and the other two gaps >= R - r give R >= 8 r and
    every other gap > r: the nearest pair is strict, so it is locally constant and no maximum
    of R sits on a pair switch. This is B5 Lemma 3.1."""
    with given(
        _g * _e <= _P,
        _r == _g,
        8 * _P / _e <= _S,
        _R >= _S,
        _dik >= _R - _r,
        _djk >= _R - _r,
        example=[_g == 1, _e == 1, _P == 1, _r == 1, _S == 8, _R == 8, _dik == 7, _djk == 7],
    ):
        a1 = show(8 * _r <= _R)
        a2 = show(_dik > _r)
        a3 = show(_djk > _r)
        a4 = show(_dik >= 7 * _R / 8)
        return a1 and a2 and a3 and a4


@theorem
def a_smaller_square_is_a_smaller_number():
    """y >= 0 and x^2 <= y^2 give x <= y and -x <= y (used for the Cauchy step below)."""
    with given(_y_ >= 0, _x_**2 <= _y_**2, example=[_x_ == 1, _y_ == 2]):
        return show(_x_ <= _y_) and show(-_x_ <= _y_)


@theorem
def the_pair_end_sits_between_R_minus_r_and_R_plus_r():
    """|Y| = R, |w| = m <= r < R give |Y - w| in [R - r, R + r].

    The pair centre lies on the segment [x_i, x_j], so each end is Y +- w with |w| <= r. The
    triangle inequality in the components: the Lagrange identity bounds |Y.w| by R m, then
    |Y - w|^2 = R^2 + m^2 - 2 Y.w is in [(R - m)^2, (R + m)^2]. This is F2 of K3, checked."""
    Y, w = _vector("Y"), _vector("w")
    R, r, m = unknown("R", above=0), unknown("r", above=0), unknown("m", above=0)
    d = unknown("d", above=0)
    with given(
        _dot(Y, Y) == R**2,
        m**2 == _dot(w, w),
        m <= r,
        r < R,
        _dot(_cross(Y, w), _cross(Y, w)) >= 0,
        d**2 == _dot(Y, Y) + _dot(w, w) - 2 * _dot(Y, w),
        example=[
            R == 4,
            r == 2,
            m == 1,
            d == 3,
            Y[0] == 4,
            Y[1] == 0,
            Y[2] == 0,
            w[0] == 1,
            w[1] == 0,
            w[2] == 0,
        ],
    ):
        lagrange = show(
            _dot(_cross(Y, w), _cross(Y, w)) == _dot(Y, Y) * _dot(w, w) - _dot(Y, w) ** 2
        )
        cauchy = show(_dot(Y, w) ** 2 <= (R * m) ** 2, using=[lagrange])
        root = a_smaller_square_is_a_smaller_number.where([(_x_, _dot(Y, w)), (_y_, R * m)])
        up = show(d**2 <= (R + r) ** 2, using=[root])
        down = show(d**2 >= (R - r) ** 2, using=[root])
        return lagrange and cauchy and up and down


@theorem
def the_two_gaps_are_between_seven_eighths_and_nine_eighths_of_R():
    """At a far time 8 r <= R; the pair centre lies on the segment [x_i, x_j] (F2 of K3), so
    R - r <= d_i, d_j <= R + r; hence 7 R/8 <= d_i, d_j <= 9 R/8."""
    di, dj = unknown("di", above=0), unknown("dj", above=0)
    with given(
        8 * _r <= _R,
        _r >= 0,
        di >= _R - _r,
        di <= _R + _r,
        dj >= _R - _r,
        dj <= _R + _r,
        example=[_R == 8, _r == 1, di == 8, dj == 8],
    ):
        wide = show(_R + _r <= 9 * _R / 8)
        narrow = show(_R - _r >= 7 * _R / 8)
        return (
            wide
            and narrow
            and show(di <= 9 * _R / 8)
            and show(dj <= 9 * _R / 8)
            and show(di >= 7 * _R / 8)
            and show(dj >= 7 * _R / 8)
        )


# ---------------------------------------- 4. the upper sandwich, at every far time
@theorem
def the_upper_sandwich_holds_at_every_far_time():
    """u = pot - T_Y, T_Y >= 0, and pot <= B/(R - r) give u <= B/(R - r).

    This needs NO turn and NO radial equation: it is step (2) and the distance bounds only.
    It is the whole of direction (<=)'s margin input."""
    with given(
        _u == _pot - _TY,
        _TY >= 0,
        _pot <= _B / _w,
        _w == _R - _r,
        example=[_pot == 1, _TY == 1, _u == 0, _B == 1, _R == 2, _r == 1, _w == 1],
    ):
        return show(_u <= _B / (_R - _r))


# ---------------------------------------- 5. the lower sandwich, from the deep-turn bound
@theorem
def the_turn_sandwich_constant_is_positive():
    """8/9 - 1/4 = 23/36, and 23/36 > 0."""
    return show(8 / 9 - 1 / 4 == 23 / 36) and show(23 / 36 > 0)


@theorem
def the_lower_turn_sandwich_from_the_deep_turn_bound():
    """At a deep turn R >= 8 r, pot >= B/(R + r), and the deep-turn bound T_Y <= B/(4 R) give
    u = pot - T_Y >= (8/9 - 1/4) B/R = 23 B/(36 R) > 0.

    The only non-arithmetic step is T_Y <= B/(4R): the deep-turn kinetic bound (K)."""
    with given(
        8 * _r <= _R,
        _R > 0,
        _u == _pot - _TY,
        _pot >= _B / (_R + _r),
        _TY <= _B / (4 * _R),
        example=[_R == 8, _r == 1, _pot == 1 / 8, _TY == 1 / 32, _B == 1, _u == 3 / 32],
    ):
        return show(_u >= 23 * _B / (36 * _R))


# ---------------------------------------- 6. direction (=>): a diameter bound gives a margin
@theorem
def a_diameter_bound_gives_the_common_margin():
    """B >= B_min, R <= D_max, u >= 23 B/(36 R) give u >= 23 B_min/(36 D_max) =: u* > 0.
    Direction (=>), using the lower turn sandwich (5)."""
    with given(
        _Bmin <= _B,
        _R <= _D,
        _u >= 23 * _B / (36 * _R),
        _ustar == 23 * _Bmin / (36 * _D),
        example=[_B == 1, _Bmin == 1, _R == 1, _D == 2, _u == 1, _ustar == 23 / 72],
    ):
        return show(_u >= _ustar)


# ---------------------------------------- 7. direction (<=): a margin gives a radius bound
@theorem
def a_common_margin_bounds_every_turn_radius():
    """u <= B/(R - r) (the upper sandwich), u >= u*, B <= B_max, r = g <= P/e give
    R <= r + B_max/u* <= P/e + B_max/u*. Direction (<=), first half; needs no kinetic
    input (the gap bound g <= P/e is the energy identity)."""
    with given(
        _w == _R - _r,
        _Bmax >= _B,
        _u <= _B / _w,
        _u >= _ustar,
        _g * _e <= _P,
        _r == _g,
        example=[
            _R == 3,
            _r == 1,
            _w == 2,
            _B == 1,
            _Bmax == 1,
            _u == 1 / 2,
            _ustar == 1 / 2,
            _g == 1,
            _e == 1,
            _P == 1,
        ],
    ):
        a1 = show(_w <= _B / _u)
        a2 = show(_r + _Bmax / _ustar >= _R)
        a3 = show(_r <= _P / _e)
        a4 = show(_P / _e + _Bmax / _ustar >= _R)
    return a1 and a2 and a3 and a4


@theorem
def a_radius_bound_gives_a_diameter_bound():
    """g <= P/e, R <= S, d_ij = g, d_ik, d_jk <= R + g give every gap <= S + P/e. Direction (<=),
    second half (confinement, m0-confinement-bound)."""
    c = unknown("c", above=0)
    dij = unknown("dij", above=0)
    with given(
        _g <= _P / _e,
        _R <= _S,
        dij == _g,
        _dik <= _R + _g,
        _djk <= _R + _g,
        c == _S + _P / _e,
        example=[
            _g == 1,
            _P == 1,
            _e == 1,
            _R == 8,
            _S == 8,
            dij == 1,
            _dik == 9,
            _djk == 9,
            c == 9,
        ],
    ):
        return show(dij <= c) and show(_dik <= c) and show(_djk <= c)


# ---------------------------------------- 8. the opening leg, two arithmetic cases
@theorem
def an_opening_leg_point_below_the_start_radius_is_below_S():
    """A point of the opening leg whose R is at most R(0), with R(0) <= S, is at most S."""
    R0 = unknown("R0", above=0)
    Rt = unknown("Rt_start", above=0)
    with given(Rt <= R0, R0 <= _S, example=[R0 == 8, Rt == 7, _S == 8]):
        return show(Rt <= _S)


@theorem
def an_opening_leg_peak_at_a_turn_is_below_S():
    """A peak of the opening leg that is a turn radius C = P/e + B_max/u*, with C <= S, is at
    most S. By section 2 every opening-leg point is in one of the two cases."""
    C = unknown("C_rad", above=0)
    Rt = unknown("Rt_turn", above=0)
    with given(Rt <= C, C <= _S, example=[C == 8, Rt == 7, _S == 8]):
        return show(Rt <= _S)


# ---------------------------------------- 9. the obstruction
@theorem
def the_arithmetic_givens_do_not_force_a_margin():
    """For every eps with 0 < eps < 1 there is a REALISABLE far-turn state meeting every
    arithmetic given and having margin u = eps.

    The state is realised by the masses m_1 = m_2 = 1/sqrt 8, m_3 = sqrt 2: then
    P = m_1 m_2 + m_3(m_1 + m_2) = 1/8 + 1 = 9/8, B_3 = 1, B_1 = B_2 = 5/8, so
    B_min = 5/8 <= B = B_max = 1 and P - B = m_1 m_2 = 1/8 > 0. Take e = 9 (so S1 = 8P/e = 1 and
    P/e = 1/8), R = D_max = 1, r = g = 1/8, pot = 1, T_Y = 1 - eps. Then u = pot - T_Y = eps.
    Every arithmetic given holds: R >= 8r and R >= S1 and r <= P/e (all equalities), the distance
    bounds give B/(R + r) = 8/9 <= pot = 1 <= 8/7 = B/(R - r), R <= D_max, g e = 9/8 <= P = 9/8.
    So u can be as small as we like, and the arithmetic givens give NO positive lower bound on
    u. The deep-turn kinetic bound (K), T_Y <= B/(4R), fails at these states (1 - eps > 1/4 for
    eps < 3/4), which is exactly the missing input of direction (=>)."""
    eps = unknown("eps", above=0)
    with given(eps > 0, eps < 1, example=[eps == 1 / 1000]):
        return (
            show(8 * (1 / 8) <= 1)  # R >= 8 r, r = g = 1/8
            and show(9 / 8 <= 9 / 8)  # g e <= P, g = 1/8, e = 9, P = 9/8
            and show(1 / 8 <= (9 / 8) / 9)  # r = g <= P/e
            and show(1 <= 8 * (9 / 8) / 9)  # R >= S1 = 8 P/e
            and show(1 / (1 + 1 / 8) <= 1)  # pot >= B/(R + r), B = 1
            and show(1 <= 1 / (1 - 1 / 8))  # pot <= B/(R - r)
            and show(1 <= 1)  # R <= D_max
            and show(9 / 8 - 1 > 0)  # P - B = m_i m_j = 1/8 > 0: the state is realisable
            and show(1 - (1 - eps) == eps)  # u = pot - T_Y = eps
            and show(eps > 0)  # the margin is positive but arbitrarily small
            and show(eps < 1)  # and T_Y = 1 - eps is a genuine kinetic energy (>= 0)
        )


@theorem
def the_deep_turn_bound_fails_at_every_obstruction_state():
    """At the obstruction state with eps < 3/4 the deep-turn bound (K), T_Y <= B/(4 R), fails:
    T_Y = 1 - eps > 1/4 = B/(4 R) with B = 1, R = 1. So (K) is exactly the extra input that the
    arithmetic givens are missing, and direction (=>) cannot be proved from them alone."""
    eps = unknown("eps", above=0)
    with given(eps < 3 / 4, example=[eps == 1 / 1000]):
        return show(1 - eps > 1 / 4)


# ---------------------------------------- 10. the equivalence truth table
@theorem
def the_equivalence_holds_on_the_four_patterns():
    """Bounded diameter <=> (RETURN and inf u_n > 0). The four (RETURN, margin) rows give
    bounded = RETURN and margin; unbounded diameter is RETURN false (final leg) or margin
    false (turn radii diverge, O). Truth table of 'and'."""

    def bounded(ret, margin):
        return ret and margin

    table = [(True, True, True), (True, False, False), (False, True, False), (False, False, False)]
    return all(bounded(ret, margin) == b for ret, margin, b in table)


# --------------------------------------------------------- named unshown steps
@theorem
def the_deep_turn_kinetic_bound():
    """Named sorry (K): at a deep turn the far body's motion T_Y about the pair is at most
    B_k/(4 R), equivalently its spin^2 is at most G M R/2.

    This is the repo's C1b (`leaves_a_and_c.a_far_body_has_little_motion_at_a_turn`), a GLOBAL
    bound: the far body's spin is bounded (`fact_what_is_left.the_spin_of_the_far_body_is_
    bounded`: j^2 <= jm^2) and R >= S1 >= 2 jm^2/(G M), so j^2 <= G M R/2. It is not arithmetic
    and NOT the local radial equation, which gives only the weaker
    T_Y <= B_k R/(2 (R - r)^2) <= 32 B_k/(49 R). Needed by direction (=>) only."""
    return sorry(
        "the_deep_turn_kinetic_bound (K): at a deep turn T_Y <= B_k/(4 R), i.e. spin^2 <= "
        "G M R/2; a GLOBAL spin bound at the size threshold (leaves_a_and_c C1b; "
        "fact_what_is_left the_spin_of_the_far_body_is_bounded), not the radial equation; "
        "a hand join"
    )


@theorem
def the_maximum_of_a_bounded_far_trip_is_a_turn():
    """Named sorry (T): a bounded far trip attains its maximum, at a time with R' = 0.

    The trip is (a, b) with R(a) = R(b) = S1 < R inside (continuity of the gaps, the nearest
    pair strict at R = S1); R is continuous, so its maximum on the closure is attained, and it
    is interior with R > S1; Fermat gives R' = 0 there. Extreme value theorem and Fermat,
    textbook; the same join as m0-dichotomy J3 (Rolle). Needed by direction (<=) only."""
    return sorry(
        "the_maximum_of_a_bounded_far_trip_is_a_turn (T): EVT + Fermat; the trip maximum is at "
        "a time with R' = 0 and R > S1 (m0-dichotomy J3; B5 Lemma 3.3); a hand join"
    )


@theorem
def return_for_rational_starts_is_open():
    """Named sorry, open: node R. For a given rational start, show RETURN (no trip is unbounded
    above, no final outward leg). The grid route is refuted (r2-g6-r-ch-*). Taken as a
    hypothesis of the equivalence; not proved here."""
    return sorry(
        "node R: RETURN for a given rational start (LEAF_B.md R row; r2-g6-r-ch-* refute the "
        "grid route); open"
    )


@theorem
def the_compact_phase_floor_is_not_implied_by_launch_margins():
    """Named sorry, open: the c1-a2 clause (i-c). Launch margins (i-a) and (i-b) do not imply a
    strict floor on the compact phases; (i-c) is the S2 compact-tail problem (c1-a2 section 5).
    Not part of the diameter equivalence and not used here."""
    return sorry(
        "c1-a2 (i-c): a strict gap floor on every compact phase is not implied by the launch "
        "margins; it is the S2 compact-tail problem (c1-a2 section 5); open"
    )


# ---------------------------------------- the two directions, each on its own inputs
@theorem
def direction_forward_a_diameter_bound_gives_return_and_a_margin():
    """(=>) A diameter bound gives RETURN and the margin. Its non-arithmetic input is (K):
    every far turn has R_n <= D_max <= diam, so by the lower turn sandwich u_n >=
    23 B_min/(36 D_max). An unbounded trip has R -> infinity, so diam -> infinity: RETURN.
    This direction NEEDS the deep-turn kinetic bound (K), called here."""
    return (
        the_deep_turn_kinetic_bound()
        and the_lower_turn_sandwich_from_the_deep_turn_bound()
        and the_turn_sandwich_constant_is_positive()
        and a_diameter_bound_gives_the_common_margin()
    )


@theorem
def direction_backward_return_and_a_margin_give_a_diameter_bound():
    """(<=) RETURN and a margin give a diameter bound. Its non-arithmetic input is (T), the
    trip maximum being a turn; the margin at that turn is the UPPER sandwich, which is
    arithmetic. This direction does NOT use (K)."""
    return (
        the_maximum_of_a_bounded_far_trip_is_a_turn()
        and the_upper_sandwich_holds_at_every_far_time()
        and a_common_margin_bounds_every_turn_radius()
        and a_radius_bound_gives_a_diameter_bound()
        and an_opening_leg_point_below_the_start_radius_is_below_S()
        and an_opening_leg_peak_at_a_turn_is_below_S()
    )


@theorem
def the_assembly_of_both_directions():
    """Every checked step of the equivalence, gathered. Direction (<=) rests on (T) only;
    direction (=>) rests on (K) only; neither uses H, DR or J-peri. The obstruction is a
    separate theorem."""
    return (
        the_jacobi_split_of_the_motion()
        and the_energy_split_gives_the_margin()
        and the_margin_is_the_escape_energy_less_the_pair_binding_plus_its_motion()
        and the_distance_bounds_beyond_a_strict_nearest_pair()
        and the_pair_end_sits_between_R_minus_r_and_R_plus_r()
        and the_two_gaps_are_between_seven_eighths_and_nine_eighths_of_R()
        and direction_forward_a_diameter_bound_gives_return_and_a_margin()
        and direction_backward_return_and_a_margin_give_a_diameter_bound()
        and the_arithmetic_givens_do_not_force_a_margin()
        and the_deep_turn_bound_fails_at_every_obstruction_state()
        and the_equivalence_holds_on_the_four_patterns()
    )


# Prints:
#
#     b4-r-return-bounded-diameter-equivalence: ok
@main
def bounded_diameter_equivalence_main():
    print("b4-r-return-bounded-diameter-equivalence: ok")
