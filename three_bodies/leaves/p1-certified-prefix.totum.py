"""Lemma p1-certified-prefix: the exact scalar bounds under a validated finite-time enclosure.

G = 1 (any rational G only rescales the three bounds below). Hit distance d > 0 rational.

Joins by reading, not checked by this program (see also p1-certified-prefix.md):
- A box enclosure B of the state with all pair gaps >= d (outer rounding) is a box of the 18
  phase variables; the accelerations are the sums of m_j (x_j - x_i) / r_ij^3. The bounds here
  are scalar, one pair at a time. The vector step is |x_j - x_i| / r_ij^3 <= 1 / r_ij^2.
- Kinetic energy T >= 0 and T = E + U, with U the sum of m_i m_j / r_ij (note 41 form, as in
  `m0-confinement-bound.totum.py`).
- The spatial Kustaanheimo-Stiefel algebra is checked here
  (`spatial_kustaanheimo_stiefel_identities`); the planar Levi-Civita algebra is checked in
  `s2-validated-segment-floor.totum.py`. Read, for KS: a rate in physical time t is the rate in
  the KS time s divided by r, as dt/ds = r > 0 (the chain rule); the tide P of the third body is
  never differentiated by a `change` here, so the identities hold at each moment for whatever
  value P has then; a quantity whose rate is 0 at every moment keeps its start value; and x,
  kappa = G (m_i + m_j), P and h are the pair vector, its mass, its tide and its Kepler energy.
- Interval Newton (step 3 of the .md): since 2026-12-17 the theorem
  `interval_newton_isolates_the_crossing_time` is in `p1-certified-prefix-crossing-time.totum.py`.
  It calls section 3 of `b4-f-foundations-validated-tracking`, which uses this program, so it
  cannot be here. It rests on J2, J4 and J5 of that program and on
  `transversal_crossing_is_unique_when_the_derivative_is_positive` here. Its top lists what it
  reads.
Sources: Picard-Lindelof and Gronwall, Moore interval analysis, Lohner AWA: textbook, NOT read.
"""

from totum import *

d, P, E, T, U = [unknown(s) for s in ("d", "P", "E", "T", "U")]
r12, r13, r23 = [unknown(s) for s in ("r12", "r13", "r23")]
p12, p13, p23 = [unknown(s) for s in ("p12", "p13", "p23")]
V, F, rho, h, Time, steps = [unknown(s) for s in ("V", "F", "rho", "h", "Time", "steps")]
mj, M, A, L = [unknown(s) for s in ("mj", "M", "A", "L")]


@theorem
def the_potential_is_bounded_while_all_gaps_are_at_least_d():
    """U = p12/r12 + p13/r13 + p23/r23 <= P/d when each gap >= d > 0 and P = p12 + p13 + p23."""
    with given(
        d > 0, r12 >= d, r13 >= d, r23 >= d, p12 > 0, p13 > 0, p23 > 0, P == p12 + p13 + p23,
        example=[d == 1, r12 == 2, r13 == 2, r23 == 2, p12 == 1, p13 == 1, p23 == 1, P == 3],
    ):
        a1 = show(p12 / r12 <= p12 / d)
        a2 = show(p13 / r13 <= p13 / d)
        a3 = show(p23 / r23 <= p23 / d)
    return a1 and a2 and a3


@theorem
def the_kinetic_energy_is_bounded_on_the_floor():
    """T = E + U and U <= P/d give T <= E + P/d. So every speed is bounded a priori (T >= 0)."""
    with given(d > 0):
        with given(T == E + U, U <= P / d, T >= 0, example=[d == 1, T == 1, E == 0, U == 1, P == 1]):
            return show(T <= E + P / d)


@theorem
def one_pull_is_at_most_mass_over_gap_squared():
    """|a| <= m_j / r^2 <= m_j / d^2 for r >= d > 0 (the pull of one body)."""
    with given(d > 0, r12 >= d, mj > 0, example=[d == 1, r12 == 2, mj == 1]):
        return show(mj / r12**2 <= mj / d**2)


@theorem
def the_acceleration_bound_is_the_sum_of_the_pulls():
    """Two pulls on one body, each at most (mass)/d^2, sum to at most (ma + mb)/d^2."""
    ma, mb, a1, a2 = [unknown(s) for s in ("ma", "mb", "a1", "a2")]
    with given(d > 0):
        with given(ma > 0, mb > 0, a1 <= ma / d**2, a2 <= mb / d**2,
                   example=[d == 1, ma == 1, mb == 1, a1 == 1, a2 == 1]):
            return show(a1 + a2 <= (ma + mb) / d**2)


@theorem
def a_box_that_Picard_maps_into_itself_needs_eps_plus_h_F_at_most_rho():
    """If X0 has radius eps, |f| <= F on B of radius rho, and eps + h F <= rho, then X0 + [0,h] f(B)
    lies inside B. (With h F <= rho alone it need not: the start box already uses up eps.)
    The existence theorem on B is the named sorry below."""
    eps = unknown("eps")
    with given(F > 0, rho > 0, h > 0, eps >= 0):
        with given(h <= (rho - eps) / F, example=[F == 1, rho == 2, h == 1, eps == 1]):
            return show(eps + h * F <= rho)


@theorem
def the_count_of_steps_is_finite_and_explicit():
    """A fixed step h > 0 covers [0, Time] in at most Time/h + 1 steps (steps h >= Time - h)."""
    with given(h > 0, Time > 0):
        with given(steps * h >= Time, (steps - 1) * h < Time, example=[h == 1, Time == 2, steps == 2]):
            return show(steps < Time / h + 1)


@theorem
def a_gap_that_enclosure_leaves_above_d_is_a_real_gap_above_d():
    """If the true gap g lies in [lo, hi] and lo > d, then g > d. This is the soundness of the floor."""
    lo, g = unknown("lo"), unknown("g")
    with given(g >= lo, lo > d, example=[g == 3, lo == 2, d == 1]):
        return show(g > d)


@theorem
def transversal_crossing_is_unique_when_the_derivative_is_positive():
    """f' >= c > 0 on [a,b] and f(a) < 0 imply f(t) > f(a) + c (t - a), so f has at most one zero.
    Scalar form: if f(t1) = 0 = f(t2) with t1 < t2 and f(t2) - f(t1) >= c (t2 - t1) then 0 >= c (t2 - t1) > 0, a contradiction."""
    c, t1, t2, f1, f2 = [unknown(s) for s in ("c", "t1", "t2", "f1", "f2")]
    with given(c > 0, t2 > t1, f1 == 0, f2 == 0, example=[c == 1, t1 == 0, t2 == 1, f1 == 0, f2 == 0]):
        return show(not (f2 - f1 >= c * (t2 - t1)))


@theorem
def validated_step_existence_and_inclusion():
    """Picard-Lindelof on a box B with x0 + [0,h] f(B) in B: a unique solution exists on [0,h] and
    stays in B. Textbook. Hand proof in the md."""
    return sorry("validated_step_existence_and_inclusion")


@theorem
def enclosure_width_tends_to_zero_as_precision_grows():
    """Completeness: if the true prefix has min gap > d + delta on [0,T], then for large enough order,
    small enough step and fine enough rounding the procedure succeeds. Gronwall: width <= exp(L T) (eps
    + C h^p T). Hand proof in the md."""
    return sorry("enclosure_width_tends_to_zero_as_precision_grows")


# --- Kustaanheimo-Stiefel, spatial: x = L(u) u, r = |u|^2, dt = r ds, w = du/ds -----------------
# The KS rates of the pair with its tide P = (P1, P2, P3) (the acceleration of x other than the
# Kepler pull -kappa x / |x|^3): u' = w, w' = (h/2) u + (r/2) L(u)^T P, h' = 2 (L(u) w) . P, with P
# and x written with a fourth entry 0. ell is the bilinear relation, c0 the energy constraint.

_ks_u = vector(*(unknown(f"u{n}") for n in (1, 2, 3, 4)))
_ks_w = vector(*(unknown(f"w{n}") for n in (1, 2, 3, 4)))
_ks_z = vector(*(unknown(f"z{n}") for n in (1, 2, 3, 4)))
_ks_tide = vector(unknown("P1"), unknown("P2"), unknown("P3"), 0)
_ks_h, _ks_kappa = unknown("h"), unknown("kappa")


def _ks_matrix(a):
    a1, a2, a3, a4 = a[0], a[1], a[2], a[3]
    return matrix([a1, -a2, -a3, a4], [a2, a1, -a4, -a3], [a3, a4, a1, a2], [a4, -a3, a2, -a1])


_ks_L = _ks_matrix(_ks_u)
_ks_x = _ks_L @ _ks_u
_ks_r = norm_squared(_ks_u)
_ks_ell = _ks_u[3] * _ks_w[0] - _ks_u[2] * _ks_w[1] + _ks_u[1] * _ks_w[2] - _ks_u[0] * _ks_w[3]
_ks_J = matrix([0, 0, 0, -1], [0, 0, 1, 0], [0, -1, 0, 0], [1, 0, 0, 0])
_ks_w_rate = _ks_u * (_ks_h / 2) + (transpose(_ks_L) @ _ks_tide) * (_ks_r / 2)
_ks_rates = (
    [(_ks_u[n], _ks_w[n]) for n in range(4)]
    + [(_ks_w[n], _ks_w_rate[n]) for n in range(4)]
    + [(_ks_h, 2 * dot(_ks_L @ _ks_w, _ks_tide))]
)
_ks_c0 = _ks_h * _ks_r - 2 * norm_squared(_ks_w) + _ks_kappa


@theorem
def the_ks_map_lands_in_space_at_distance_the_squared_length():
    """x = L(u) u has fourth entry 0 and |x|^2 = r^2 with r = |u|^2. So the gap is |x| = |u|^2."""
    x = _ks_x
    return show(x[3] == 0) and show(x[0] ** 2 + x[1] ** 2 + x[2] ** 2 == _ks_r**2)


@theorem
def the_ks_matrix_times_its_transpose_is_r():
    """L(u) L(u)^T z = r z for every z: the KS matrix is r times an orthogonal one."""
    return _ks_L @ (transpose(_ks_L) @ _ks_z) == _ks_z * _ks_r


@theorem
def along_the_ks_rates_x_moves_at_twice_L_of_u_times_w():
    """dx/ds = 2 (L(u) w) in the three entries of space; the fourth entry of L(u) w is ell."""
    moves = all(show(change(_ks_x[m], _ks_rates) == 2 * (_ks_L @ _ks_w)[m]) for m in range(3))
    return moves and show((_ks_L @ _ks_w)[3] == _ks_ell)


@theorem
def the_bilinear_relation_and_the_energy_constraint_do_not_change():
    """ell' = 0 and c0' = 0 along the KS rates, for every u, w, h and tide, not only where they
    are 0."""
    return show(change(_ks_ell, _ks_rates) == 0) and show(change(_ks_c0, _ks_rates) == 0)


@theorem
def the_ks_equation_gives_newton_with_the_tide():
    """Off a collision (r > 0), with v = (dx/ds) / r and a = (dv/ds) / r, the rates in t:
    a = -kappa x / r^3 + P + (c0 x + 4 ell L(u) J w) / r^3 in each entry of space. So where
    ell = 0 and c0 = 0, x'' = -kappa x / |x|^3 + P: the pair's own equation with its tide."""
    LJw = _ks_L @ (_ks_J @ _ks_w)
    with given(_ks_r > 0):
        out = True
        for m in range(3):
            v = change(_ks_x[m], _ks_rates) / _ks_r
            a = change(v, _ks_rates) / _ks_r
            rest = (_ks_c0 * _ks_x[m] + 4 * _ks_ell * LJw[m]) / _ks_r**3
            out = out and show(a == -_ks_kappa * _ks_x[m] / _ks_r**3 + _ks_tide[m] + rest)
        return out


@theorem
def h_is_the_kepler_energy_of_the_pair():
    """Off a collision, |v|^2 / 2 - kappa / r = h - c0 / r - 2 ell^2 / r^2, v = (dx/ds) / r. So
    where ell = 0 and c0 = 0, h is the pair's Kepler energy per unit of reduced mass."""
    with given(_ks_r > 0):
        v = [change(_ks_x[m], _ks_rates) / _ks_r for m in range(3)]
        energy = (v[0] ** 2 + v[1] ** 2 + v[2] ** 2) / 2 - _ks_kappa / _ks_r
        return show(energy == _ks_h - _ks_c0 / _ks_r - 2 * _ks_ell**2 / _ks_r**2)


_ks_q = [unknown(f"q{n}") for n in (1, 2, 3)]
_ks_v = vector(unknown("v1"), unknown("v2"), unknown("v3"), 0)
_ks_size = sqrt(_ks_q[0] ** 2 + _ks_q[1] ** 2 + _ks_q[2] ** 2)


@theorem
def every_pair_vector_off_0_has_a_ks_point():
    """For q in space with |q| > 0: if |q| + q1 > 0, u = (s, q2/(2s), q3/(2s), 0) with
    s = sqrt((|q| + q1)/2) has L(u) u = q; if |q| - q1 > 0, u = (q2/(2s), s, 0, q3/(2s)) with
    s = sqrt((|q| - q1)/2) does; and one of the two holds, as they add up to 2 |q| and
    neither |q| + q1 nor |q| - q1 is below 0."""
    q1, q2, q3 = _ks_q
    target = vector(q1, q2, q3, 0)
    with given(_ks_size + q1 > 0):
        s = sqrt((_ks_size + q1) / 2)
        u = vector(s, q2 / (2 * s), q3 / (2 * s), 0)
        first = _ks_matrix(u) @ u == target
    with given(_ks_size - q1 > 0):
        s = sqrt((_ks_size - q1) / 2)
        u = vector(q2 / (2 * s), s, 0, q3 / (2 * s))
        second = _ks_matrix(u) @ u == target
    with given(q1**2 + q2**2 + q3**2 > 0):
        one_of_them = show((_ks_size + q1) + (_ks_size - q1) > 0)
    # Neither is below 0, so a positive sum makes one of them above 0.
    neither_below = show(_ks_size - q1 >= 0) and show(_ks_size + q1 >= 0)
    return first and second and one_of_them and neither_below


@theorem
def every_velocity_has_a_ks_rate_with_ell_0():
    """w = L(u)^T v / 2 has ell(u, w) = 0 and 2 L(u) w = r v, so (dx/ds) / r = v."""
    w = (transpose(_ks_L) @ _ks_v) / 2
    ell = _ks_u[3] * w[0] - _ks_u[2] * w[1] + _ks_u[1] * w[2] - _ks_u[0] * w[3]
    return show(ell == 0) and (_ks_L @ w) * 2 == _ks_v * _ks_r


@theorem
def spatial_kustaanheimo_stiefel_identities():
    """KS regularisation of the spatial pair: the map, its radius, the KS equation with the tide of
    the third body, the two invariants ell and c0, the energy h, and the lift of any pair vector off
    0 and any velocity into KS. The planar case is checked in s2-validated-segment-floor. What is
    read is listed at the top of this file."""
    return (
        the_ks_map_lands_in_space_at_distance_the_squared_length()
        and the_ks_matrix_times_its_transpose_is_r()
        and along_the_ks_rates_x_moves_at_twice_L_of_u_times_w()
        and the_bilinear_relation_and_the_energy_constraint_do_not_change()
        and the_ks_equation_gives_newton_with_the_tide()
        and h_is_the_kepler_energy_of_the_pair()
        and every_pair_vector_off_0_has_a_ks_point()
        and every_velocity_has_a_ks_rate_with_ell_0()
    )
