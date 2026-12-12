"""Recognize an exact family of mirror starts trapped by the B2 torus.

Read kam_b2_fence.py for the coordinates. Joined by hand to the Newtonian
reduction, the analytic proof of note 22 and the computations in b2_barrier.py.
This test alone does not construct the invariant circle or check the orbit.
"""

from fractions import Fraction as F

from kam_b2_fence import ENERGY, SCALE, UNIT

HALF_WIDTH = F(5, 10**49)


def distance_bounds(gap, height, pair_speed, axial_speed, *, gap_rate=0):
    """Return strict bounds on every mutual distance, or None if undecided.

    G = 1, masses 1, 1, 1/10. In the pair midpoint frame the two start
    at ±(gap/2,0,0), with velocities ±(gap_rate/2,pair_speed,0). The third starts at
    (0,0,height) with velocity (0,0,axial_speed). Supply fractions or integers.
    """
    args = gap, height, pair_speed, axial_speed, gap_rate
    if any(type(x) not in (int, F) for x in args):
        raise TypeError("exact fractions or integers required")
    if gap <= 0:
        raise ValueError("pair gap must be positive")
    gap, height, pair_speed, axial_speed, gap_rate = map(F, args)
    spin = 2 * gap * abs(pair_speed)
    w = spin**2 / (2 * gap)
    dw = -spin * gap_rate / 2
    if w <= 1 or (dw and w < 2):
        return None
    u = spin * axial_speed / 2
    x = 2 * SCALE * height / spin**2
    # Reach W' = 0 forwards or backwards within 5|dw|/3 units of angle.
    extra = 5 * abs(dw)
    action = ((abs(x) + extra) ** 2 + (abs(u / SCALE) + extra) ** 2) / (2 * UNIT)
    if action > F(9, 10):
        return None
    # H = free - pull, where pull > 0. Compare before taking a square root.
    free = dw**2 + w**2 - 2 * w + F(4, 21) * u**2
    pull_sq = (F(2, 5) * w) ** 2 / (F(1, 4) + (height / gap) ** 2)
    lo, hi = free - ENERGY - HALF_WIDTH, free - ENERGY + HALF_WIDTH
    if hi <= 0 or pull_sq > hi**2 or (lo > 0 and pull_sq < lo**2):
        return None
    return 5 * spin**2 / 56, 10 * spin**2 / 7
