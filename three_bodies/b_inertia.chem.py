"""An explicit size bound up to any hit, if 2 |E| d exceeds every G m_i m_j and E < 0.

Read with note 15. Joins by reading are the virial identity and Cauchy inequality
as in j_monotone, the triangle inequality, and applying the scalar bound to each
connected interval above the chosen inertia. This gives STAY conditional on NOHIT.
"""

from chemlean import *


@theorem
def a_large_diameter_forces_negative_acceleration():
    """D is the largest distance. Two distances are at least D/2. Bound the
    third term by A/d, where A is the largest G m_i m_j and P their sum."""
    A, P, d, D, W, gap = (unknown(q, above=0) for q in ("A", "P", "d", "D", "W", "gap"))
    U = unknown("potential magnitude")
    with given(gap == 2 * W - A / d, D * gap >= 4 * P, A / d + 2 * P / D >= U):
        return show(-gap >= 2 * (U - 2 * W), using=[gap / 2 >= 2 * P / D])


_I, _v, _acc = unknown("I"), unknown("I'"), unknown("I''")
_gap, _top, _T = (unknown(q, above=0) for q in ("gap", "entry inertia", "kinetic ceiling"))
_rates = [(_I, _v), (_v, _acc)]
_limit = _top + 4 * _top * _T / _gap
_slack = 2 * _gap * (_limit - _I) - _v**2


@theorem
def at_entry_there_is_room_to_brake():
    """I = top at entry and I'^2 <= 8 I T by Cauchy."""
    with given(_top == _I, _v**2 <= 8 * _top * _T):
        return show(_slack >= 0)


@theorem
def the_bound_survives_the_outward_leg():
    """Throughout the increasing part above top, slack cannot decrease."""
    return lasts(_rates, always=[], never_falls=[_slack >= 0], throughout=[_v >= 0, _acc <= -_gap])


@theorem
def the_inertia_cannot_exceed_the_limit():
    with given(_slack >= 0):
        return show(_limit >= _I)


@theorem
def the_inertia_cannot_start_rising_again_above_the_threshold():
    """After I' reaches zero the rest of the same component is decreasing."""
    return lasts(_rates, always=[], never_falls=[-_v >= 0], throughout=[_acc <= -_gap])


@theorem
def an_asymmetric_start_meets_the_energy_condition():
    """In units before scaling, masses 1,2,3 at (0,0),(3,0),(0,4).
    Velocities (1/4,0),(0,1/4),(0,0). Subtract the centre drift."""
    kinetic = (1 + 2) / 32 - (1**2 + 2**2) / (32 * 6)
    W = 2 / 3 + 3 / 4 + 6 / 5 - kinetic
    return 2 * (2500 * W) * (1 / 1000) > 6 and 3 / 2500 > 1 / 1000
