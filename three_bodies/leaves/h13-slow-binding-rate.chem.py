"""Power count for the slow rate of the scaled outer binding (leaf h13).

Joins by reading (also listed in h13-slow-binding-rate.md): the equations of
motion and the tide expansion in the markdown; the absolute constant C3 in the
third-derivative bound of 1/|y|; |q| <= qbar on the trapped set; the bound
|Y| >= Q/2 with p^2 Q >= 1 - o(1) from the angular momentum of note 184 s.1;
B <= 0 on the trapped set. This file checks only the arithmetic that turns
those bounds into the exponent p^7. It proves no dynamical claim.

Every theorem is stated for one unknown p > 0 and positive constants.
"""

from chemlean import *


@theorem
def inverse_fourth_power_of_separation_is_p_eight():
    """If w=1/|Y| <= 3 p^2 then w^4 <= 81 p^8 (from |Y| >= 1/(3 p^2))."""
    w, p = unknown("w"), unknown("p")
    with given(p > 0, w > 0, w <= 3 * p**2):
        return show(w**4 <= 81 * p**8)


@theorem
def speed_squared_is_p_squared():
    """B<=0 and w<=3p^2 give V^2 = 2B+2K w <= 6 K p^2."""
    B, w, p, K, V2 = (unknown(n) for n in ("B", "w", "p", "K", "V2"))
    with given(
        p > 0,
        K > 0,
        w > 0,
        w <= 3 * p**2,
        B <= 0,
        V2 == 2 * B + 2 * K * w,
        example=[p == 1, K == 1, w == 1, B == -1, V2 == 0],
    ):
        return show(V2 <= 6 * K * p**2)


@theorem
def force_times_speed_is_p_nine():
    """Force <= F0 w^4 and speed <= S p give |dB/dt| <= 81 F0 S p^9."""
    F0, S, p, w, f, s = (unknown(n) for n in ("F0", "S", "p", "w", "f", "s"))
    with given(
        p > 0,
        F0 > 0,
        S > 0,
        w > 0,
        w**4 <= 81 * p**8,
        f >= 0,
        f <= F0 * w**4,
        s >= 0,
        s <= S * p,
    ):
        return show(f * s <= 81 * F0 * S * p**9)


@theorem
def dividing_by_p_squared_gives_p_seven():
    """rho/p^2 times (c p^9) is rho c p^7."""
    rho, c, p = (unknown(n) for n in ("rho", "c", "p"))
    with given(p > 0, rho > 0, c > 0):
        return show(rho / p**2 * (c * p**9) == rho * c * p**7)


@theorem
def one_outer_window_costs_p_four():
    """A window of length W <= M/p^3 moves x by at most (c p^7)(M/p^3)=c M p^4."""
    c, M, p, W, dx = (unknown(n) for n in ("c", "M", "p", "W", "dx"))
    with given(p > 0, c > 0, M > 0, W >= 0, W * p**3 <= M, dx >= 0, dx <= c * p**7 * W):
        return show(dx <= c * M * p**4)


@theorem
def one_inner_revolution_costs_p_seven():
    """A window of length W <= 7 (an inner revolution, 2 pi < 7) moves x by at most 7 c p^7."""
    c, p, W, dx = (unknown(n) for n in ("c", "p", "W", "dx"))
    with given(p > 0, c > 0, W >= 0, W <= 7, dx >= 0, dx <= c * p**7 * W):
        return show(dx <= 7 * c * p**7)


@theorem
def a_traverse_of_width_d_needs_long_time():
    """If |dx/dt| <= c p^7 and x moves by at least d, the time T satisfies c p^7 T >= d."""
    c, p, d, T, dx = (unknown(n) for n in ("c", "p", "d", "T", "dx"))
    with given(p > 0, c > 0, d > 0, T >= 0, dx >= d, dx <= c * p**7 * T):
        return show(c * p**7 * T >= d)
