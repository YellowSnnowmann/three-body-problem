"""Lemma p3-strict-limit-clearance: scalar checks of the tail floor when rho_inf > d.

Joins by reading, not checked by this program (see p3-strict-limit-clearance.md):
- The inner pair has osculating Kepler elements (a, e, f) of its relative two-body problem
  (total mass m_i + m_j), so r = a (1 - e^2) / (1 + e cos f) holds at every time with a > 0, 0 <= e < 1.
- The hypothesis H_conv of p3-limit-binary-exists with explicit constants: |a(t) (1 - e(t)) - rho_inf| <= eps(t),
  a(t) <= a_hi, and the pair stays bound (a > 0, 0 <= e < 1), for t >= T0 >= t_c, with eps decreasing and eps(t) -> 0.
- The hypothesis H_R: R(t) >= S0 for all t >= t_c. Since 2026-12-17 it is a call to
  `p1_zero_speed_iff_gap_zero` of p1-zero-speed-iff-gap-zero, part (a): a crossing with g = 0 at
  a level S >= S0 gives no inward crossing of S0 (a named sorry there, a tree step of P1). Read
  (J-HR): t_c is the outward crossing with g = 0 that P2 certifies for this departure, taken at a
  level R(t_c) >= S0 with S0 >= d + 2 a_hi (P1 md section 5: any level of the final ascent will
  do); part (a) is used only through items 1 and 2 of P1 md section 3 at this crossing (R strictly
  increases after it), which need v* and its uniqueness at t_c's data (note 16 sections 1 to 4)
  and not NOHIT, which enters only through note 16 section 6; so R(t) >= R(t_c) >= S0 for all
  t >= t_c.
- The vector step |x_k - x_i| >= R - r and |x_k - x_j| >= R - r, with c the mass centre of the
  pair, R = |x_k - c| and r = |x_i - x_j|, is checked
  (`the_vector_triangle_inequality_for_the_far_gap`, for every place in space and every pair of
  masses above 0). Read: that g, R and r of
  `the_far_body_is_at_least_d_from_each_member_once_R_exceeds_d_plus_twice_a` are those three
  sizes, at one moment.
Sources: notes 101 and 103: read first page only. Nothing rests on them.
"""

from totum import *

_zero_speed = use("p1-zero-speed-iff-gap-zero")

r, a, e, c, rho, rinf, d, eps, delta = [unknown(s) for s in ("r", "a", "e", "c", "rho", "rinf", "d", "eps", "delta")]
K, t, Tt, T0, R, S0, ahi, g = [unknown(s) for s in ("K", "t", "Tt", "T0", "R", "S0", "ahi", "g")]


@theorem
def a_kepler_distance_is_at_least_its_osculating_periapse():
    """r (1 + e c) = a (1 - e^2), c = cos f <= 1, 0 <= e < 1, a > 0 give r >= a (1 - e).
    This holds at every time for the osculating orbit. No averaging is needed."""
    with given(a > 0, e >= 0, e < 1, c <= 1, c >= -1):
        with given(r == a * (1 - e**2) / (1 + e * c), example=[a == 1, e == 0, c == 1, r == 1]):
            return show(r >= a * (1 - e))


@theorem
def a_kepler_distance_is_at_most_twice_the_semimajor_axis():
    """r (1 + e c) = a (1 - e^2), c >= -1, 0 <= e < 1 give r <= a (1 + e) < 2 a."""
    with given(a > 0, e >= 0, e < 1, c >= -1, c <= 1):
        with given(r == a * (1 - e**2) / (1 + e * c), example=[a == 1, e == 0, c == 1, r == 1]):
            return show(r <= a * (1 + e))


@theorem
def the_osculating_periapse_clears_the_midway_level():
    """0 < delta <= rinf - d, rho >= rinf - eps, eps <= delta / 2 give rho >= d + delta / 2 > d."""
    with given(delta > 0, delta <= rinf - d, rho >= rinf - eps, eps <= delta / 2,
               example=[delta == 2, rinf == 3, d == 1, rho == 3, eps == 0]):
        return show(rho >= d + delta / 2)


@theorem
def the_tail_time_for_a_rate_K_over_t_is_two_K_over_delta():
    """eps(t) = K / t, K > 0, delta > 0, t >= 2 K / delta give eps(t) <= delta / 2."""
    with given(K > 0, delta > 0, t > 0):
        with given(t >= 2 * K / delta, example=[K == 1, delta == 1, t == 2]):
            return show(K / t <= delta / 2)


@theorem
def the_far_body_is_at_least_d_from_each_member_once_R_exceeds_d_plus_twice_a():
    """g >= R - r, R >= S0, S0 >= d + 2 ahi, r < 2 a, a <= ahi give g > d. Strict because r < 2 a."""
    with given(R >= S0, S0 >= d + 2 * ahi, a <= ahi, r < 2 * a, g >= R - r):
        with given(example=[R == 10, S0 == 10, d == 1, ahi == 4, a == 4, r == 7, g == 3]):
            return show(g > d)


@theorem
def the_levels_chain_into_one_floor_after_the_tail_time():
    """The inner gap is >= d + delta / 2 and the outer gaps are > d, so the minimum over the tail is > d."""
    with given(delta > 0, r >= d + delta / 2, g > d, example=[delta == 1, r == 3, d == 1, g == 2]):
        return show(min(r, g) > d)


@theorem
def the_osculating_elements_converge_with_explicit_rate():
    """H_conv: a(t) (1 - e(t)) -> rinf with explicit eps(t), a(t) <= ahi. This is p3-limit-binary-exists with
    constants. Not shown here: it is the open input of this lemma."""
    return sorry("the_osculating_elements_converge_with_explicit_rate")


@theorem
def the_far_body_stays_beyond_S0_after_the_crossing():
    """H_R: R(t) >= S0 for all t >= t_c. Radial speed is positive at the crossing but monotone growth is not
    shown here. It needs the escape side of P2: since 2026-12-17 this calls part (a) of
    p1-zero-speed-iff-gap-zero (a crossing with g = 0 at S >= S0 gives no inward crossing of S0),
    joined by reading as J-HR at the top of this file."""
    return _zero_speed.p1_zero_speed_iff_gap_zero()


# --- The vector step, for every place of the three bodies in space and all masses above 0. ---

_a1, _a2, _a3, _b1, _b2, _b3 = (unknown(s) for s in ("a1", "a2", "a3", "b1", "b2", "b3"))
_va, _vb = vector(_a1, _a2, _a3), vector(_b1, _b2, _b3)
_share = unknown("k", above=0)

_xi = vector(*(unknown(f"xi{n}") for n in (1, 2, 3)))
_xj = vector(*(unknown(f"xj{n}") for n in (1, 2, 3)))
_xk = vector(*(unknown(f"xk{n}") for n in (1, 2, 3)))
_mi, _mj = unknown("m_i", above=0), unknown("m_j", above=0)
_centre = (_xi * _mi + _xj * _mj) / (_mi + _mj)


def _size(v):
    return sqrt(norm_squared(v))


def _two_vectors(lemma, one, other):
    """The lemma with the entries of two vectors in place of a and b."""
    pairs = [(_a1, one[0]), (_a2, one[1]), (_a3, one[2])]
    return lemma.where([*pairs, (_b1, other[0]), (_b2, other[1]), (_b3, other[2])])


@theorem
def a_side_is_at_least_the_third_side_less_the_second():
    """|a| >= |a + b| - |b| for any two vectors a, b in space (the triangle inequality)."""
    return show(_size(_va) >= _size(_va + _vb) - _size(_vb))


@theorem
def a_vector_times_k_above_0_has_k_times_its_size():
    """|k a| = k |a| for k > 0."""
    return show(_size(_va * _share) == _share * _size(_va))


@theorem
def each_member_is_a_share_of_the_pair_vector_from_the_centre():
    """x_i - c = (x_i - x_j) m_j / (m_i + m_j) and x_j - c = (x_j - x_i) m_i / (m_i + m_j)."""
    return (_xi - _centre == (_xi - _xj) * (_mj / (_mi + _mj))) and (
        _xj - _centre == (_xj - _xi) * (_mi / (_mi + _mj))
    )


@theorem
def each_member_is_within_r_of_the_centre():
    """|x_i - c| = m_j r / (m_i + m_j) <= r and |x_j - c| = m_i r / (m_i + m_j) <= r, with
    r = |x_i - x_j|."""
    pair, back = _xi - _xj, _xj - _xi
    to_i = a_vector_times_k_above_0_has_k_times_its_size.where(
        [(_a1, pair[0]), (_a2, pair[1]), (_a3, pair[2]), (_share, _mj / (_mi + _mj))]
    )
    to_j = a_vector_times_k_above_0_has_k_times_its_size.where(
        [(_a1, back[0]), (_a2, back[1]), (_a3, back[2]), (_share, _mi / (_mi + _mj))]
    )
    r_ij = _size(_xi - _xj)
    return (
        show(_size(_xi - _centre) == _mj / (_mi + _mj) * r_ij, using=[to_i])
        and show(_size(_xj - _centre) == _mi / (_mi + _mj) * r_ij, using=[to_j])
        and show(_mj / (_mi + _mj) * r_ij <= r_ij)
        and show(_mi / (_mi + _mj) * r_ij <= r_ij)
    )


@theorem
def the_far_gap_is_at_least_the_far_distance_less_the_member_offset():
    """|x_k - x_i| >= |x_k - c| - |x_i - c|, and the same for x_j."""
    far = _size(_xk - _centre)
    on_i = _two_vectors(a_side_is_at_least_the_third_side_less_the_second, _xk - _xi, _xi - _centre)
    on_j = _two_vectors(a_side_is_at_least_the_third_side_less_the_second, _xk - _xj, _xj - _centre)
    return show(_size(_xk - _xi) >= far - _size(_xi - _centre), using=[on_i]) and show(
        _size(_xk - _xj) >= far - _size(_xj - _centre), using=[on_j]
    )


@theorem
def the_vector_triangle_inequality_for_the_far_gap():
    """|x_k - x_i| >= R - r and |x_k - x_j| >= R - r, with c = (m_i x_i + m_j x_j) / (m_i + m_j),
    R = |x_k - c| and r = |x_i - x_j|, for every place in space and every m_i, m_j > 0.

    From |x_k - x_i| >= |x_k - c| - |x_i - c| (the triangle inequality) and
    |x_i - c| = m_j r / (m_i + m_j) <= r, and the same for x_j. Textbook, and checked here."""
    far, r_ij = _size(_xk - _centre), _size(_xi - _xj)
    steps = [
        the_far_gap_is_at_least_the_far_distance_less_the_member_offset,
        each_member_is_within_r_of_the_centre,
    ]
    return (
        each_member_is_a_share_of_the_pair_vector_from_the_centre()
        and show(_size(_xk - _xi) >= far - r_ij, using=steps)
        and show(_size(_xk - _xj) >= far - r_ij, using=steps)
    )


@theorem
def the_finite_interval_from_the_crossing_to_the_tail_time():
    """p1-certified-prefix gives the floor on [0, T_tail] as a finite enclosure. Separate leaf."""
    return sorry("the_finite_interval_from_the_crossing_to_the_tail_time")
