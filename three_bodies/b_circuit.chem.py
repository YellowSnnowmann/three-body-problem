"""Scalar checks for the explicit passage bound of note 21.

Joins by reading are the true time change, gravitational estimates from
notes 15 and 18, integration up to an angular crossing, the sign rule for
the crossings, first-exit argument and conversion to physical distances.
No orbital integration is used here.
"""

from chemlean import *


@theorem
def the_clock_has_a_nonzero_radius():
    w, j, p = (unknown(k) for k in ("inverse radius", "spin", "radial speed"))
    x, y = j**2 * w - 6, j * p
    energy = (p**2 + j**2 * w**2) / 2 - 6 * w
    return show(x**2 + y**2 == 36 + 2 * j**2 * energy)


@theorem
def the_rotation_error_is_linear_in_the_force_error():
    w, j, p = (unknown(k) for k in ("inverse radius", "spin", "radial speed"))
    F, H = unknown("radial error"), unknown("spin rate")
    x, y = j**2 * w - 6, j * p
    rates = [(w, -p), (p, x + F), (j, H)]
    dx, dy = change(x, rates), change(y, rates)
    return show(dx == -j * y + 2 * j * H * w) and show(dy == j * x + j * F + p * H)


@theorem
def the_pair_is_safe_while_the_spin_exceeds_one():
    """Check W=1/2, A=6, n=3/4 and the minimum N=10^6."""
    N, n, W, A, B, f = 10**6, 3 / 4, 1 / 2, 6, 8, 4 / 3
    return (
        -21 / 32 + f * 4 / (2 * N**2) < -W
        and N**2 >= 8 * A
        and N**2 - 2 * A > 2 * B / W
        and n * 3**2 / W < 4**2
        and (15 / 8 + 4) / (f * N) < 1
        and 2 * n * 3 / 1000 < 1
    )


@theorem
def the_angle_increases_through_periapsis():
    """The concrete bounds with w<=1 and |physical corrected energy|<=1/N^6."""
    N = 10**6
    B = (1 + 3 * 6 * (3 / 16) * 6**2) / N**4
    force = 3 * 6 * 12**2 / N**4
    return (
        B < 1 / 100
        and B < 5**2 / 2 - 6
        and 36 - 2 * 7**2 * B > 5**2
        and 36 + 2 * 7**2 * B < 7**2
        and 7 / 5 < 2
        and 7 * (2 * 7 + 7 + 2) * force < 25
        and 2 * (22 / 7) / 4 < 2
    )


@theorem
def the_budget_covers_a_complete_circuit():
    """Integral bound 2/N, at most twice note 18's allowance."""
    K, nu, A, N = 6, 3 / 16, 6, 10**6
    b = A / N**2
    return (
        2**2 * K < 8**2
        and b < 1 / 8
        and K / 4 * b < 1
        and b < 1 / 100
        and 2 * K * nu * A**2 * (14400 + 43000) * A < 3 * 10**7
        and 2 * (3 / 4) * 5 * 2 * 12**2 == 2160
        and 3 * 10**7 / (6 * 10**7) == 1 / 2
        and 2160 / (N * 6 * 10**7) < 1 / 1000
    )


@theorem
def the_drift_does_not_reach_either_margin():
    """The absolute initial coefficient m is at most 1/4, the drift at most m/2."""
    m = unknown("initial magnitude", above=0)
    drift = unknown("absolute drift")
    with given(m <= 1 / 4, drift >= 0, drift <= m / 2):
        return (
            show(m - drift >= m / 2)
            and show(m + drift < 1)
            and 985 / 4704 < 1 / 4
            and 115 / 2352 < 1 / 4
            and 15 / 8 - 1 / 1000 > 1
        )


@theorem
def a_distant_turn_is_bound():
    """At p=0 and j^2 w<6 one has B R<-3 in physical units."""
    jw = unknown("j^2 w")
    with given(jw < 6):
        return show(jw / 2 - 6 < -3)


@theorem
def the_fast_boundary_has_speed_to_spare():
    """At |V|^2 R=30, w=N^2/R and 9w<=1/100. The radial share exceeds 24."""
    w, angular = unknown("inverse radius"), unknown("transverse speed squared times R")
    with given(9 * w <= 1 / 100, angular <= 49 * w):
        return show(30 - angular > 24)
