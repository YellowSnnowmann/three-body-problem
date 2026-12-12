"""Exact scalar checks for placing the mirror B2 start inside the Leaf B curve.

Hand joins: `kam_b2_fence.py` uses the same exact decimal scale and unit as the
map in `kam_b2_map.py`; its coordinates are x = S y / W and Y = (W y') / S,
where y is height divided by the pair gap and y' is its rate in the pair-spin
clock. At B2, W = 121/50, y = 0, and y' = (1/2)/(11/5) = 5/22. The link
between the physical motion and the mirror equations, and conservation of its
energy and spin, are not rederived by these scalar checks. The mirror lower
bound is the inequality proved in `tree_mirrors.chem.py` as
`the_pair_stays_between_these`; here its B2 constants are substituted exactly.

Note 22 supplies by hand the invariant graph with J > 9/10, the bound on
|y| throughout each Taylor room, the separation argument and the time to
the section from a nearby point. The last checks convert these estimates.
"""

from chemlean import *

_SCALE = exact("3.413474485143941")
_UNIT = exact("0.0158260258953528")
_W = exact("121/50")
_PAIR_RATE = exact("11/5")
_Y_RATE = exact("5/22")
_X0 = 0
_Y0 = _W * _Y_RATE / _SCALE
_J0 = (_X0**2 + _Y0**2) / (2 * _UNIT)


@theorem
def the_exact_start_is_inside_the_assumed_curve():
    """The normalization in `kam_b2_fence.py` puts B2 below J = 9/10."""
    return (
        _X0 == 0
        and exact("550000000000000/3413474485143941") == _Y0
        and exact(
            "189062500000000000000000000000000000000000000/"
            "230502270120965984054535735513372589529681871"
        )
        == _J0
        and exact("9/10") > _J0
    )


@theorem
def the_mirror_start_has_a_positive_physical_no_hit_bound():
    """Energy and total spin give a positive pair gap; mirror geometry bounds both outer gaps."""
    m, big, g = exact(1), exact("1/10"), exact(1)
    pair_kinetic = m * exact("11/10") ** 2
    third_kinetic = big * exact("1/2") ** 2 / 2
    centre_kinetic = (big * exact("1/2")) ** 2 / (2 * (2 * m + big))
    energy = pair_kinetic + third_kinetic - g * m**2 - 4 * g * m * big - centre_kinetic
    twist = _PAIR_RATE**2 / 4
    tug = g * m * (m + 4 * big)
    pair_floor = twist / tug
    third_floor = pair_floor / 2
    return (
        energy == -exact("19/100") + exact("1/84")
        and energy < 0
        and twist == exact("121/100")
        and tug == exact("7/5")
        and pair_floor == exact("121/140")
        and third_floor == exact("121/280")
        and third_floor > 0
    )


@theorem
def the_energy_spin_inequality_forces_the_pair_floor():
    """For the B2 constants, the mirror energy inequality excludes r at or below 121/140."""
    r = unknown("pair gap", above=0)
    energy = unknown("energy")
    twist = exact("121/100")
    tug = exact("7/5")
    floor = exact("121/140")
    with given(
        energy < 0,
        energy + tug / r - twist / r**2 >= 0,
    ):
        return show(r > floor)


@theorem
def mirror_geometry_transfers_the_pair_floor_to_each_outer_gap():
    """For a mirrored third body, d² >= r²/4 transfers the pair floor to d > 121/280."""
    r, distance = unknown("pair gap", above=0), unknown("outer gap", above=0)
    with given(
        r > exact("121/140"),
        distance**2 >= r**2 / 4,
        example=[r == exact(1), distance == exact("1/2")],
    ):
        return show(distance > exact("121/280"))


@theorem
def the_whole_section_disk_has_a_high_root():
    """V(1) <= -1. Even after subtracting the vertical kinetic term we are above it."""
    h_low = -exact("22627/26250") - exact("5e-49")
    max_speed_sq = 2 * _UNIT * exact("1.15") * _SCALE**2
    return h_low - 4 / 21 * max_speed_sq > -1


@theorem
def the_energy_keeps_w_above_seven_twentieths():
    """The parabola decreases up to 7/20, where it still exceeds the energy."""
    w = unknown("W", above=0)
    high = -exact("22627/26250") + exact("5e-49")
    with given(w**2 - 14 / 5 * w <= high):
        return show(w > 7 / 20)


@theorem
def the_taylor_room_bounds_the_height_on_the_torus():
    """The real steps and final event all have |y| < 1/2. X = y/W."""
    w, y = unknown("W", above=0), unknown("y")
    with given(w > 7 / 20, y < 1 / 2, y > -1 / 2):
        return show(y / w < 10 / 7) and show(y / w > -10 / 7)


@theorem
def the_trapped_region_bounds_every_distance():
    """In units of spin squared, r = 1/(2W), h = X/2 and d² = r²/4+h²."""
    w, x = unknown("W", above=0), unknown("X")
    with given(w > 7 / 20, w < 14 / 5, x**2 < (10 / 7) ** 2):
        r = 1 / (2 * w)
        d2 = r**2 / 4 + (x / 2) ** 2
        return (
            show(r > 5 / 28)
            and show(r < 10 / 7)
            and show(d2 > (5 / 56) ** 2)
            and show(d2 < (10 / 7) ** 2)
        )


@theorem
def the_distance_window_for_b2():
    """The strict bounds on all three distances in the original length units."""
    return 5 / 56 * _PAIR_RATE**2 == 121 / 280 and 10 / 7 * _PAIR_RATE**2 == 242 / 35


@theorem
def moving_towards_a_nearby_maximum():
    """At W >= 2 we have W'' <= -3/5 and both section coordinates move at speed below 3."""
    high = -exact("22627/26250") + exact("5e-49")
    # W² - 14 W / 5 >= -49/25. Also |y|/D³ <= 1/D² <= 4.
    return (
        (high + 49 / 25) * 21 / 4 < (5 / 2) ** 2
        and 1 + 8 / 20 - 2 == -3 / 5
        and _SCALE * (5 / 2) / 2**2 < 3
        and (21 / 20) * 4 / _SCALE < 3
        and 3 / (3 / 5) == 5
    )
