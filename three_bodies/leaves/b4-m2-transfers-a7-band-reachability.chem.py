"""Leaf B, node M2: the band gate of note 107, and the backward orbit of the band witness.

Residual ids m2-transfers-r15 (band gate) and m2-transfers-r14 (reachability), of
`B-NONH-AUDIT.md` section 7.

Part 1 (m2-transfers-r15).  The gate of note 107 is the arithmetic checks
K > F_h(t) and K > F_h(1+h),  F_h(y) = (A/y+B)^2 (A y^2 + B h^2).
This program proves, for every A, B > 0, h >= 1 and 0 < t < 1:

  * y^3 F_h'(y) = 2 A B (A + B y) (y^3 - h^2), so F_h' has the sign of y^3 - h^2;
  * F_h strictly decreases while y^3 < h^2 and strictly increases while y^3 > h^2,
    checked as a polynomial inequality, not by a mean-value step; the single turn is
    at y = h^(2/3) >= 1;
  * the check at y = t excludes F_h on the decreasing half of [t, 1+h]
    (`the_checks_exclude_the_band_below_the_turn`); the increasing half is the same
    two-line transitivity with (1+h)^2 in place of t^2, a hand join (J-cover);
  * from the geometry of note 107 section 1 (L^2 <= 2 T I, M I <= p^2 (A y^2 + B h^2),
    U <= (A/y+B)/p, W = U - T) the quotient bound K <= F_h(y) in the band is the sum of
    three nonnegative blocks, machine-checked:
        Q^2 P - 2 (U-T) M L^2 y^2 = B1 + B2 + B3,   B1, B2, B3 >= 0,
    with P = A y^2 + B h^2, Q = A + B y.

The three geometry inequalities are hand-proved in the markdown (Cauchy-Schwarz, the
Jacobi identity, the band and triangle bounds).  This replaces the named sorry
`note_107_geometry` of the previous version of this leaf by machine-checked algebra
(`the_gate_quotient_*`) plus a hand proof of the geometry; no geometry is assumed here.

Part 2 (m2-transfers-r14).  The band witness of m2-band-transfer section 3.  The
program checks exactly its geometry, its energy signs, and that it is NOT a switch
state under the repo hysteresis rule (r_ij / r_jk = 10001/400 = 25.0025 > 501/500).
So the state-level refutation of m2-band-transfer is off-target: it is not a change of
the nearest pair.  The existence of a backward orbit with an earlier turn of positive
margin is the named sorry `the_witness_backward_orbit_has_an_earlier_turn`; the finite
float run of the markdown shows no turn in [-300, 0], but the all-time question is open.

Sources, with read status.  Note 107 read in full.  m2-gate-exact-decision read in full
(its Lemma 1 is the same derivative identity).  m2-band-transfer read in full (the
witness is its section 3).  b4-m2-transfers-witness-reachability read in full.  No
outside paper is used.  No float enters any theorem.
"""

from fractions import Fraction as Q
from math import isqrt

from chemlean import *

# --- Part 1: the gate polynomial F_h, one turn, and the two end checks --------------------------

_A = unknown("A")
_B = unknown("B")
_t = unknown("t")
_y = unknown("y")
_h = unknown("h")
_K = unknown("K")

_FT = (_A + _B * _t) ** 2 * (_A * _t**2 + _B * _h**2)
_FY = (_A + _B * _y) ** 2 * (_A * _y**2 + _B * _h**2)
_FH = (_A + _B * (1 + _h)) ** 2 * (_A * (1 + _h) ** 2 + _B * _h**2)

_M = unknown("M")
_I = unknown("I")
_T = unknown("T")
_U = unknown("U")
_L = unknown("L")
_p = unknown("p")

_P = _A * _y**2 + _B * _h**2  # A y^2 + B h^2
_Q = _A + _B * _y  # A + B y
_B1 = _P * (_Q**2 - _U**2 * _y**2 * _p**2)
_B2 = _U**2 * _y**2 * (_p**2 * _P - _M * _I)
_B3 = _M * _y**2 * (_U**2 * _I - 2 * (_U - _T) * _L**2)


@theorem
def the_ratio_polynomial_has_the_derivative_of_note_107():
    """With f = (A+B y)^2 (A y^2 + B h^2) and F_h = f/y^2, the identity y^3 F_h' = y f' - 2f
    equals 2 A B (A + B y) (y^3 - h^2).  So F_h' has the sign of y^3 - h^2."""
    A, B, y, h = (unknown(name) for name in ("A", "B", "y", "h"))
    f = (A + B * y) ** 2 * (A * y**2 + B * h**2)
    return show(y * change(f, [(y, 1)]) - 2 * f == 2 * A * B * (A + B * y) * (y**3 - h**2))


@theorem
def the_turn_of_the_ratio_polynomial_is_at_or_above_one():
    """The single turn is where y^3 = h^2.  For h >= 1 that y is at least 1, so F_h already
    decreases on all of (0, 1] and the left end t < 1 lies before the turn."""
    h, y = unknown("h"), unknown("y")
    with given(h >= 1, y**3 == h**2):
        return show(y >= 1)


@theorem
def the_ratio_polynomial_is_strictly_decreasing_before_the_turn():
    """For A, B > 0 and 0 < t <= y with y^3 <= h^2, F_h(y) <= F_h(t).  Cleared of the positive
    denominator t^2 y^2 this is the polynomial inequality
    (A+B t)^2 (A t^2+B h^2) y^2 - (A+B y)^2 (A y^2+B h^2) t^2 >= 0."""
    with given(_A > 0, _B > 0, _t > 0, _t <= _y, _y**3 <= _h**2, _h >= 1):
        return show(_FY * _t**2 <= _FT * _y**2)


@theorem
def the_ratio_polynomial_is_strictly_increasing_after_the_turn():
    """For A, B > 0 and h^2 <= y^3 with y <= 1+h, F_h(y) <= F_h(1+h).  Cleared of the positive
    denominator y^2 (1+h)^2 this is the polynomial inequality
    (A+B y)^2 (A y^2+B h^2) (1+h)^2 - (A+B(1+h))^2 (A(1+h)^2+B h^2) y^2 <= 0."""
    with given(_A > 0, _B > 0, _h >= 1, _y > 0, _y <= 1 + _h, _h**2 <= _y**3):
        return show(_FY * (1 + _h) ** 2 <= _FH * _y**2)


@theorem
def at_h_equal_one_the_two_end_checks_are_the_task_numbers():
    """F_1(1) = (A+B)^3 and F_1(2) = (A/2+B)^2 (4A+B), the two numbers of the task at h = 1."""
    A, B = unknown("A"), unknown("B")
    one = (A / 1 + B) ** 2 * (A * 1**2 + B * 1**2)
    two = (A / 2 + B) ** 2 * (A * 2**2 + B * 1**2)
    return show(one == (A + B) ** 3) and show(two == (A / 2 + B) ** 2 * (4 * A + B))


@theorem
def the_checks_exclude_the_band_below_the_turn():
    """If y >= t, y^3 <= h^2, the decreasing inequality holds, and K > F_h(t), then K > F_h(y).
    This is the decreasing half of the cover of [t, 1+h] by the two end checks.  The increasing
    half is the same transitivity with (1+h)^2 in place of t^2 (hand join J-cover)."""
    with given(
        _A > 0,
        _B > 0,
        _t > 0,
        _h >= 1,
        _y >= _t,
        _y**3 <= _h**2,
        _FY * _t**2 <= _FT * _y**2,
        _K * _t**2 > _FT,
    ):
        return show(_K * _y**2 > _FY)


# --- the geometry of note 107 section 1, as model algebra ----------------------------------------


@theorem
def the_gate_quotient_identity():
    """Q^2 P - 2 (U-T) M L^2 y^2 = B1 + B2 + B3, with P = A y^2 + B h^2 and Q = A + B y.
    This is the exact decomposition of the quotient bound K y^2 <= Q^2 P into three blocks."""
    return show(_Q**2 * _P - 2 * (_U - _T) * _M * _L**2 * _y**2 == _B1 + _B2 + _B3)


@theorem
def the_gate_quotient_left_block_is_nonnegative():
    """B1 = P (Q^2 - U^2 y^2 p^2) >= 0 for A, B, p, y > 0 and U y p <= Q (the potential bound
    U <= (A/y + B)/p cleared of the positive factor y p)."""
    with given(_A > 0, _B > 0, _p > 0, _y > 0, _h >= 1, _U > 0, _Q - _U * _y * _p >= 0):
        return show(_B1 >= 0)


@theorem
def the_gate_quotient_middle_block_is_nonnegative():
    """B2 = U^2 y^2 (p^2 P - M I) >= 0 from the band bound M I <= p^2 (A y^2 + B h^2)."""
    with given(_M > 0, _I > 0, _U > 0, _y > 0, _P >= 0, _p**2 * _P - _M * _I >= 0):
        return show(_B2 >= 0)


@theorem
def the_gate_quotient_right_block_is_nonnegative():
    """B3 = M y^2 (U^2 I - 2 (U-T) L^2) >= 0 from L^2 <= 2 T I and W = U - T >= 0, because
    U^2 I - 2 (U-T) L^2 = I (U-2T)^2 + 2 (U-T) (2 T I - L^2) >= 0 (a square plus a product of
    the two given inequalities)."""
    with given(_M > 0, _T > 0, _I > 0, _U > 0, _L > 0, _y > 0, _U - _T >= 0, _L**2 <= 2 * _T * _I):
        return show(_B3 >= 0)


@theorem
def the_gate_quotient_sum_is_nonnegative():
    """The sum of the three blocks is nonnegative.  With the identity this is K y^2 <= Q^2 P,
    the bound K <= F_h(y) of note 107 section 1 in the band."""
    with given(_B1 >= 0, _B2 >= 0, _B3 >= 0):
        return show(_B1 + _B2 + _B3 >= 0)


# --- Part 2: exact facts about the band witness -------------------------------------------------

_W = 10001
_S2, _C2 = Q(200, _W), Q(9999, _W)
_COS = _C2 * _C2 - _S2 * _S2
_SIN = 2 * _S2 * _C2
_MASS = (Q(7, 20), Q(21, 100), Q(11, 50))
_POS = ((Q(0), Q(0)), (Q(1), Q(0)), (_COS, _SIN))
_VEL = (
    (Q(-13, 10), Q(-103, 50)),
    (Q(53, 100), Q(161, 100)),
    (Q(-28, 25), Q(-197, 100)),
)
_PAIRS = ((0, 1), (0, 2), (1, 2))


def _sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def _norm2(a):
    return _dot(a, a)


def _dist2(a, b):
    return _norm2(_sub(a, b))


def _sqrtq(x):
    """Exact square root of a nonnegative rational that is a perfect square of a rational."""
    n, d = x.numerator, x.denominator
    rn, rd = isqrt(n), isqrt(d)
    assert rn * rn == n and rd * rd == d, x
    return Q(rn, rd)


def _total_mass():
    return sum(_MASS)


def _cm_velocity():
    total = _total_mass()
    return (
        sum(_MASS[a] * _VEL[a][0] for a in range(3)) / total,
        sum(_MASS[a] * _VEL[a][1] for a in range(3)) / total,
    )


def _cm_position():
    total = _total_mass()
    return (
        sum(_MASS[a] * _POS[a][0] for a in range(3)) / total,
        sum(_MASS[a] * _POS[a][1] for a in range(3)) / total,
    )


def _centre_frame():
    """The witness in the centre-of-mass frame: positions and velocities are exact rationals."""
    vc, xc = _cm_velocity(), _cm_position()
    pos = tuple((p[0] - xc[0], p[1] - xc[1]) for p in _POS)
    vel = tuple((v[0] - vc[0], v[1] - vc[1]) for v in _VEL)
    return pos, vel


def _energy(pos, vel):
    """Exact centre-frame total energy E = T + U, G = 1."""
    t = sum(_MASS[a] * _norm2(vel[a]) / 2 for a in range(3))
    u = Q(0)
    for a, b in _PAIRS:
        u -= _MASS[a] * _MASS[b] / _sqrtq(_dist2(pos[a], pos[b]))
    return t + u


def _pair_energy(pos, vel, a, b):
    """Exact two-body energy E_ab = mu_ab |v_ab|^2/2 - m_a m_b / r_ab, G = 1."""
    mu = _MASS[a] * _MASS[b] / (_MASS[a] + _MASS[b])
    return mu * _norm2(_sub(vel[a], vel[b])) / 2 - _MASS[a] * _MASS[b] / _sqrtq(
        _dist2(pos[a], pos[b])
    )


def _outer_parts(pos, vel, far):
    """The outer Jacobi energy of `far` relative to the other two: E_far = T - B/R with
    T = (1/2) f |Y'|^2, f = m_far (M-m_far)/M, B = m_far (M-m_far), R = |Y|, Y the far body
    from the pair centre, G = 1.  Returns (T, R^2, B); R need not be rational, so E_far > 0 is
    decided by T > 0 and T^2 R^2 > B^2."""
    total = _total_mass()
    others = [a for a in range(3) if a != far]
    pair_mass = sum(_MASS[a] for a in others)
    cm = tuple(sum(_MASS[a] * pos[a][c] for a in others) / pair_mass for c in range(2))
    vcm = tuple(sum(_MASS[a] * vel[a][c] for a in others) / pair_mass for c in range(2))
    y = _sub(pos[far], cm)
    yv = _sub(vel[far], vcm)
    f = _MASS[far] * pair_mass / total
    b = _MASS[far] * pair_mass
    return f * _norm2(yv) / 2, _norm2(y), b


def _witness():
    return _centre_frame()


@theorem
def the_witness_has_the_crossing_geometry_of_m2_band_transfer():
    """r_ij = r_ik = 1 and r_jk = 400/10001 (about 0.04): the nearest pair is jk, and i is the
    far body at distance about 1 from both."""
    pos, _ = _witness()
    r_ij = _sqrtq(_dist2(pos[0], pos[1]))
    r_ik = _sqrtq(_dist2(pos[0], pos[2]))
    r_jk = _sqrtq(_dist2(pos[1], pos[2]))
    return r_ij == 1 and r_ik == 1 and r_jk == Q(400, 10001) and r_jk < r_ij and r_jk < r_ik


@theorem
def the_witness_is_on_the_level_of_m2_band_transfer():
    """The centre-frame energy is E = -132727/2600000 = -W < 0 (W > 0), as in m2-band-transfer."""
    pos, vel = _witness()
    e = _energy(pos, vel)
    return e == Q(-132727, 2600000) and -e == Q(132727, 2600000) and e < 0


@theorem
def the_outer_body_is_unbound_from_the_binary_at_the_witness():
    """The outer Jacobi energy of body i relative to the binary jk is positive.  Since
    E_i = T_i - B_i/R with T_i >= 0, E_i > 0 iff T_i^2 R^2 > B_i^2, all rational, so this is
    exact.  Hence i is above its escape energy from jk at the witness state."""
    pos, vel = _witness()
    t, r2, b = _outer_parts(pos, vel, 0)
    return t > 0 and t * t * r2 > b * b


@theorem
def the_third_body_is_bound_to_the_other_pair_at_the_witness():
    """For the hierarchy pair ij with far body k the outer Jacobi energy is negative
    (T_k^2 R^2 < B_k^2).  So k is bound to the ij pair in the Jacobi reading, even though the
    two-body energy E_ij is positive; the only self-consistent hierarchy is jk bound, i free."""
    pos, vel = _witness()
    t, r2, b = _outer_parts(pos, vel, 2)
    return t > 0 and t * t * r2 < b * b


@theorem
def the_witness_two_body_energies_have_the_stated_signs():
    """Exactly: E_ij = 1648269/1600000 > 0, u_ij = 22489313/20800000 > 0;
    E_ik = -56441/760000 < 0, u_ik = E_ik - E = -286713/12350000 < 0;
    E_jk = -5510043/17200000 < 0, u_jk = E_jk - E = -60216037/223600000 < 0."""
    pos, vel = _witness()
    e = _energy(pos, vel)
    e_ij = _pair_energy(pos, vel, 0, 1)
    e_ik = _pair_energy(pos, vel, 0, 2)
    e_jk = _pair_energy(pos, vel, 1, 2)
    return (
        e_ij == Q(1648269, 1600000)
        and e_ij - e == Q(22489313, 20800000)
        and e_ik == Q(-56441, 760000)
        and e_ik - e == Q(-286713, 12350000)
        and e_jk == Q(-5510043, 17200000)
        and e_jk - e == Q(-60216037, 223600000)
        and e_ij - e > 0
        and e_ik - e < 0
    )


@theorem
def the_witness_is_not_a_switch_state():
    """Under the repo hysteresis rule a change of the nearest pair needs r_ij = h r_jk with
    h in (1, 501/500].  Here r_ij / r_jk = 10001/400 = 25.0025 > 501/500, so no such h exists:
    the geometric equality r_ij = r_ik is NOT a change of the nearest pair.  The state-level
    refutation of m2-band-transfer is off-target."""
    pos, _ = _witness()
    r_ij = _sqrtq(_dist2(pos[0], pos[1]))
    r_jk = _sqrtq(_dist2(pos[1], pos[2]))
    h_max = Q(501, 500)
    return r_ij == 1 and r_jk == Q(400, 10001) and r_ij > h_max * r_jk


@theorem
def the_witness_backward_orbit_has_an_earlier_turn():
    """J-orbit, m2-transfers-r14.  NOT proved and NOT claimed.  The finite float integration of
    the markdown (evidence only, converged, run to t = -300) shows the backward orbit is a
    hyperbolic fly-by of i past the binary jk: a single closest approach (R_i = 0.84374 at
    t = -0.279), no apocentre in the window [-300, 0], all three gaps above 0.0055063 > d =
    1/1000.  Whether an earlier turn exists at all is the open statement; the finite window
    shows none, but it does not decide the all-time question (the total energy is negative, so
    a turn beyond t = -300 is not excluded)."""
    return sorry(
        "existence of a safe backward orbit from the witness to an earlier turn of positive margin"
    )


# Prints:
#
#     E    = -132727/2600000
#     E_ij = 1648269/1600000   u_ij = 22489313/20800000
#     E_ik = -56441/760000   u_ik = -286713/12350000
#     E_jk = -5510043/17200000   u_jk = -60216037/223600000
#     outer body 0: T^2 R^2 > B^2 is True
#     outer body 1: T^2 R^2 > B^2 is True
#     outer body 2: T^2 R^2 > B^2 is False
#     not a switch state: r_ij > (501/500) r_jk is True
#
@main
def report():
    pos, vel = _witness()
    e = _energy(pos, vel)
    print("E    =", e)
    print("E_ij =", _pair_energy(pos, vel, 0, 1), "  u_ij =", _pair_energy(pos, vel, 0, 1) - e)
    print("E_ik =", _pair_energy(pos, vel, 0, 2), "  u_ik =", _pair_energy(pos, vel, 0, 2) - e)
    print("E_jk =", _pair_energy(pos, vel, 1, 2), "  u_jk =", _pair_energy(pos, vel, 1, 2) - e)
    for far in range(3):
        t, r2, b = _outer_parts(pos, vel, far)
        print(f"outer body {far}: T^2 R^2 > B^2 is {t * t * r2 > b * b}")
    r_ij = _sqrtq(_dist2(pos[0], pos[1]))
    r_jk = _sqrtq(_dist2(pos[1], pos[2]))
    print("not a switch state: r_ij > (501/500) r_jk is", r_ij > Q(501, 500) * r_jk)
