"""Leaf r2-g1-drift-hyperbolic-and-no-return: the scalar steps of the hand proof.

Only scalar algebra is checked. The analysis (weight variation by swept angle, the perturbed
outer arc, the bound on |a'| and |s'| on K) is in the .md and stands as named sorries.

Joins made by reading (no program checks them):
- J1. Kepler outer arc: R'' = -m/R^2 + h^2/R^3 and R'^2 + h^2/R^2 - 2m/R is constant.
- J2. dt = R^2 dtheta / h, so int R^-k dt = int R^(2-k) dtheta / h.
- J3. For energy >= 0 a conic sweeps a total angle < 2 pi < 7, and R' changes sign at most once.
Sources: s1-averaging-remainder-many-revolutions.md (read in full). No paper used.

Squares are compared instead of square roots, so no sqrt appears. A bound
X <= K S^(-5/2) is checked as X^2 S^5 <= K^2 with X >= 0.
"""

from chemlean import *

_m = unknown("m")
_h2 = unknown("h2")
_v2 = unknown("v2")  # v0^2
_S = unknown("S")
_x = unknown("x")  # 1/S
_y = unknown("y")  # 1/R
_Th = unknown("Th")


@theorem
def radial_speed_squared_floor():
    """Energy: R'^2 = v0^2 + h^2 (x^2 - y^2) - 2 m (x - y), x = 1/S, y = 1/R, 0 < y <= x.
    The two extra terms are >= 0 and >= -2 m x, so R'^2 >= v0^2 - 2 m / S. No condition on h."""
    with given(_m > 0, _h2 >= 0, _y > 0, _y <= _x):
        a = show(_h2 * (_x**2 - _y**2) >= 0)
        b = show(-2 * _m * (_x - _y) >= -2 * _m * _x)
    return a and b


@theorem
def fast_launch_keeps_half_speed():
    """If v0^2 >= 4 m / S then v0^2 - 2 m / S >= v0^2 / 2, so R'^2 >= v0^2/2 on the outward leg."""
    with given(_m > 0, _S > 0, _v2 * _S >= 4 * _m):
        return show(_v2 * _S - 2 * _m >= _v2 * _S / 2)


@theorem
def fast_launch_I4_square():
    """I_4 <= int dR / (R' R^4) <= sqrt2 / (3 v0 S^3). Square times S^5: (2/(9 v0^2 S^6)) S^5
    = 2 / (9 v0^2 S) <= 1/(18 m) when v0^2 S >= 4 m. Shown as 36 m <= 9 v0^2 S."""
    with given(_m > 0, _S > 0, _v2 > 0, _v2 * _S >= 4 * _m):
        return show(9 * _v2 * _S >= 36 * _m)


@theorem
def slow_launch_I4_square():
    """Case A (h^2 <= m S / 2), v0^2 S <= 4 m: I_4 <= S^-2 (2/m) v0. Square times S^5:
    4 v0^2 S / m^2 <= 16 / m, i.e. v0^2 S <= 4 m."""
    with given(_m > 0, _S > 0, _v2 * _S <= 4 * _m):
        return show(4 * _v2 * _S <= 16 * _m)


@theorem
def end_speed_constants_A1():
    """Case A1 hand arithmetic: 2.13^2 >= 4.5 (so |R'(T)| <= 2.13 sqrt(m/S)) and 2 * (2 + 2.13) <= 8.26."""
    a = exact("213/100") ** 2 >= exact("9/2")
    b = 2 * (2 + exact("213/100")) <= exact("826/100")
    return a and b


@theorem
def angular_case_I4_square():
    """Case B (h^2 >= m S / 2): I_4 <= Th / (h S^2). Square times S^5: Th^2 S / h^2 <= 2 Th^2 / m <= 98 / m
    for Th <= 7. Shown as h^2 >= m S / 2 turned into S * m <= 2 h^2, then Th^2 <= 49."""
    with given(_m > 0, _S > 0, _h2 > 0, _h2 * 2 >= _m * _S, _Th >= 0, _Th <= 7):
        a = show(_S * _m <= 2 * _h2)
        b = show(_Th**2 <= 49)
    return a and b


@theorem
def angular_case_drift_square():
    """Case B drift: int R^-3 dt <= Th / (h S). Square times S^3: Th^2 S / h^2 <= 2 Th^2 / m (same step)."""
    with given(_m > 0, _S > 0, _h2 > 0, _h2 * 2 >= _m * _S):
        return show(_S * _m <= 2 * _h2)


@theorem
def radial_acceleration_is_negative_in_case_A():
    """h^2 <= m S / 2 and R >= S give h^2 / R^3 <= m / (2 R^2): 2 h^2 <= m S <= m R."""
    _R = unknown("R")
    with given(_m > 0, _h2 >= 0, _S > 0, _R >= _S, 2 * _h2 <= _m * _S):
        return show(2 * _h2 <= _m * _R)


@theorem
def monotone_piece_integral():
    """int |R'| R^-4 dt over a monotone piece is int dR R^-4 <= 1/(3 S^3): 3 S^3 >= 3 S^3, and at most
    two pieces give <= 2/3 S^-3. Scalar part: 2 * (1/3) = 2/3."""
    return 2 * exact("1/3") == exact("2/3")


@theorem
def analysis_steps_without_V():
    """Named sorry for the analytic part (K, the bounded primitive W, integration by parts) which is
    unchanged from the sibling leaf except that (V) is replaced by hypothesis (W) in the .md."""
    return sorry(
        "W bounded with bounded u-gradient on K; integration by parts along the true orbit; "
        "bounds |eps'|, |s'|, |b'| <= C R^-3 on K"
    )


@theorem
def true_outer_arc_perturbation_join():
    """Named sorry: the true outer arc is Kepler only up to |Y'' + m N / R^2| <= C3 r^2 / R^4.
    Case A and case B, both need to survive this perturbation (bootstrap on h and on R' sign)."""
    return sorry(
        "true outer arc: R monotone after the turn, h(t) = h(0) + O(S^-1 int R^-2), "
        "R' >= sqrt(v0^2 - 2m/S - small); the Kepler constants K_I, K_drift persist with larger C"
    )
