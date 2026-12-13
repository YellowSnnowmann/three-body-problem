"""Rational bounds on the time of a first strict violation, note 162.

The growth estimate for the velocity residual and the shortest-side comparison
are hand joins in note 162. Coordinates and the graph are joined in note 161.
The output uses scaled physical time. No outside sources are used.
"""

from fractions import Fraction as F

from b_critical_energy import _fraction
from b_triangle_graph import _alpha_rho, _enclose, _size
from b_triangle_log import log_bounds
from b_triangle_refine import refine_rows


def lifetime(rows, order, gravity=1, floor=F(1, 1000)):
    """Bound the infimum of scaled times with some gap below one.

    Accept exact rows in the planar domain of note 158. Return two rational
    bounds for starts certified in the range of note 162 with nonzero
    velocity mismatch. Return None when this time estimate does not apply,
    including starts already excluded by the initial screen.
    """
    if type(order) is not int or order < 1:
        raise ValueError("positive integer order required")
    if refine_rows(rows, 0, gravity, floor) is not None:
        return None
    bounds, h, common, shape = _enclose(rows, order, gravity, floor)
    a = h.square() - 1
    if h.lo <= 0 or a.lo <= 0 or a.hi > F(1, 10**35):
        return None
    if 4 * _size(common) > a.lo or 100 * _size(shape) > 11 * a.lo:
        return None
    lower = max(max(lo, -hi) for lo, hi in bounds)
    upper = sum(max(abs(lo), abs(hi)) for lo, hi in bounds)
    if lower <= 0 or 100 * upper > a.lo:
        return None
    masses = tuple(_fraction(m) for m, _, _ in rows)
    alpha, _ = _alpha_rho(masses, h.bits)
    loss = 2 * 10**21 * a.hi
    early = log_bounds(max(F(1), a.lo / (160 * upper)))[0]
    late = log_bounds(160 * a.hi / lower)[1]
    return (
        (1 - 10 * a.hi) * early / (alpha.hi + loss),
        (1 + 10 * a.hi) * late / (alpha.lo - loss),
    )
