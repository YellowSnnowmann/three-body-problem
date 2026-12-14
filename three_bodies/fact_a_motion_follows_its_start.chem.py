"""A motion follows its start, stays in a box that holds its rates, and is its series and a rest.

The general steps under `leaf_b_without_symmetry.a_motion_follows_its_start`. They are about
numbers that move and have rates. Nothing here names a law: that file says which law, and takes
its existence and uniqueness from `fact_one_step_exists` and `for_ever_after`.

**The statement.**

1. A gap S that starts at most at a, with S' <= K S, stays at most a y, where y' = K y and y
   starts at 1. So motions from starts that are near stay near, and a S that starts at 0 and is
   not below 0 stays 0.
2. A number whose rate is from lo to hi is at x(0) + t [lo, hi] after a time t (the mean value).
3. Taylor's rest, up to the power 24. Let c_0 .. c_25 move with c_m' = (m + 1) c_(m+1), as the
   coefficients of a series do about a moving time, with c_25 from lo to hi. Then x(t) = c_0(t) is
   c_0(0) + c_1(0) t + ... + c_24(0) t^24 and a rest from lo t^25 to hi t^25.

**Joined by reading.** No program checks these.

- That S, lo, hi, and the c_m are those of the motion that is spoken of. For 3, that the k-th rate
  of each number of a motion of polynomial rates is k! times coefficient k of the series recursion
  from its state at that moment (Leibniz's rule for the rate of a product, used k times).
- That the bounds hold on each closed stretch of time on which the motion is in its box, as
  `lasts` takes them in `throughout`.
- 2 and 3 are shown for t >= 0. Back in time, put s = -t: the rates and the c_m of odd m change
  their sign, and the bounds used in the box are the same either way.

    uv run chemlean --sorries three_bodies/fact_a_motion_follows_its_start.chem.py
"""

from math import comb

from chemlean import *

ORDER = 24  # Of the series. `leaf_b_without_symmetry` asks that this is its own.

_gap, _rate, _fade = unknown("S"), unknown("S'"), unknown("z", above=0)
_growth, _first = unknown("K"), unknown("a")


@theorem
def a_gap_grows_at_most_like_e():
    """S' <= K S and S <= a at the start give S z <= a for z' = -K z, z = 1 at the start.

    z is e^(-K t), so S <= a e^(K t) (Gronwall). With a = 0 and S >= 0, S stays 0.
    """
    return lasts(
        [(_gap, _rate), (_fade, -_growth * _fade)],
        always=[_fade > 0],
        never_falls=[_first - _gap * _fade >= 0],
        throughout=[_growth * _gap - _rate >= 0],
        using=[_fade * (_growth * _gap - _rate) >= 0],
        example=[_gap == 0, _rate == 0, _fade == 1, _growth == 1, _first == 0],
    )


_x, _v, _t = unknown("x"), unknown("x'"), unknown("t")
_x0, _lo, _hi = unknown("x 0"), unknown("lo"), unknown("hi")


@theorem
def a_number_goes_as_far_as_its_rate_says():
    """With lo <= x' <= hi: x(0) + lo t <= x(t) <= x(0) + hi t, for t >= 0."""
    return lasts(
        [(_x, _v), (_t, 1)],
        always=[],
        never_falls=[_t >= 0, _x - _x0 - _lo * _t >= 0, _x0 + _hi * _t - _x >= 0],
        throughout=[_v - _lo >= 0, _hi - _v >= 0],
    )


_rest, _next = unknown("e_m"), unknown("e_ m plus 1")


@theorem
def each_rest_is_bounded_by_the_next():
    """Let e_m be c_m less its own series from the start: the rest of the m-th coefficient.

    e_m = c_m - sum over k from m to 24 of comb(k, m) c_k(0) t^(k - m), and e_25 = c_25. Then
    e_m starts at 0 and e_m' = (m + 1) e_(m+1) (`the_rests_move_as_said`). So if e_(m+1) is in
    [lo, hi] comb(25, m + 1) t^(24 - m), then e_m is in [lo, hi] comb(25, m) t^(25 - m), as
    (m + 1) comb(25, m + 1) = (25 - m) comb(25, m). From m = 24 down to 0, by reading this as the
    induction, e_0 is in [lo, hi] t^25.
    """
    top = ORDER + 1
    return all(
        lasts(
            [(_rest, (m + 1) * _next), (_t, 1)],
            always=[],
            never_falls=[
                _t >= 0,
                _rest - comb(top, m) * _lo * _t ** (top - m) >= 0,
                comb(top, m) * _hi * _t ** (top - m) - _rest >= 0,
            ],
            throughout=[
                _next - comb(top, m + 1) * _lo * _t ** (ORDER - m) >= 0,
                comb(top, m + 1) * _hi * _t ** (ORDER - m) - _next >= 0,
            ],
        )
        for m in range(ORDER, -1, -1)
    )


@theorem
def the_rests_move_as_said():
    """e_m' = (m + 1) e_(m+1), for c_m' = (m + 1) c_(m+1) and numbers c_k(0) that stand still."""
    top = ORDER + 1
    now = [unknown(f"c{k}") for k in range(top + 1)]
    was = [unknown(f"c{k} at 0") for k in range(top)]
    rates = [(now[k], (k + 1) * now[k + 1]) for k in range(top)]
    rates += [(now[top], unknown("c25'")), (_t, 1)]

    def rest(m):
        if m == top:
            return now[top]
        return now[m] - sum(comb(k, m) * was[k] * _t ** (k - m) for k in range(m, top))

    return all(show(change(rest(m), rates) == (m + 1) * rest(m + 1)) for m in range(top))
