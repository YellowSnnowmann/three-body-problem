"""The exact facts that stand behind the one `sorry` of `for_ever_fence`.

[`for_ever_fence`](../for_ever_fence.chem.py) proves `a_third_near_the_middle_never_leaves`
from the theorem `a_twist_makes_fences`, which is a `sorry` there: Moser's invariant-curve
theorem for an area-preserving map with an elliptic fixed point. The sorry is a theorem of
someone else. What a program here *can* check is the elementary dictionary between that
theorem's wording and the four numbers the fence program computes: a share `s` of a turn, the
eigenvalue `turn(s)` of size one, the trace `2 cos(2 pi s)`, and the resonant shares.

These facts are exact (`turn(1/4)` is `i`, not a rounded root). They do not prove the theorem
and do not touch the Diophantine side condition or the twist; the leaf says so.

**The joins this program does not check.** (J-existence) that an analytic area-preserving map
with an elliptic non-resonant fixed point and a nonzero first Birkhoff coefficient has invariant
curves in each neighbourhood -- Moser 1962, not proved here. (J-density) that Diophantine
numbers are dense. (J-twist) that the fence program's `twist` is the first Birkhoff coefficient.
"""

from chemlean import *

_ONE = quantity("1")


@theorem
def a_power_is_one_exactly_on_a_whole_share():
    """`turn(s) ** k` is 1 exactly when `k s` is a whole number, for the shares of order up to 4.

    `turn(s)` is `exp(2 pi i s)`, the eigenvalue of size one at the share `s`. Its `k`-th power
    is `turn(k s)`, which is 1 exactly when `k s` is a whole number. So "no power 1, 2, 3 or 4
    equal to 1" is "s is not 0, 1/2, 1/3 or 1/4 of a turn, up to reflection".
    """
    # Every share of order at most 4, and every power 1, 2, 3, 4: the whole grid.
    one = (
        (0, 1),
        (0, 2),
        (0, 3),
        (0, 4),
        (1 / 2, 2),
        (1 / 2, 4),
        (1 / 3, 3),
        (1 / 4, 4),
    )
    not_one = (
        (1 / 2, 1),
        (1 / 2, 3),
        (1 / 3, 1),
        (1 / 3, 2),
        (1 / 3, 4),
        (1 / 4, 1),
        (1 / 4, 2),
        (1 / 4, 3),
    )
    return all(turn(s) ** k == 1 for s, k in one) and all(turn(s) ** k != 1 for s, k in not_one)


@theorem
def the_resonant_shares_have_these_traces():
    """The trace `2 cos(2 pi s) = turn(s) + turn(-s)` is 2, -2, -1, 0 at `s = 0, 1/2, 1/3, 1/4`.

    So "the trace is not 2, -2, -1 or 0" is exactly the non-resonance the theorem asks for.
    """
    return (
        show(turn(0) + turn(0) == 2)
        and show(turn(1 / 2) + turn(-1 / 2) == -2)
        and show(turn(1 / 3) + turn(-1 / 3) == -1)
        and show(turn(1 / 4) + turn(-1 / 4) == 0)
    )


@theorem
def the_trace_is_the_same_for_a_share_and_its_reflection():
    """`turn(s) + turn(-s) = turn(1 - s) + turn(s - 1)`: the trace does not tell `s` from `1 - s`.

    Hence the resonant shares `0, 1/2, 1/3, 1/4` are a full set of representatives: the others,
    `2/3` and `3/4`, give the traces of `1/3` and `1/4`.
    """
    return all(
        turn(s) + turn(-s) == turn(1 - s) + turn(s - 1)
        for s in (0, 1 / 2, 1 / 3, 2 / 3, 1 / 4, 3 / 4)
    )


@theorem
def the_reflected_resonant_shares_repeat_the_traces():
    """At `s = 2/3` and `3/4` the traces are the same as at `1/3` and `1/4`: -1 and 0."""
    return (
        show(turn(2 / 3) + turn(-2 / 3) == -1)
        and show(turn(3 / 4) + turn(-3 / 4) == 0)
        and show(turn(2 / 3) ** 3 == 1)
        and show(turn(3 / 4) ** 4 == 1)
    )


@theorem
def the_other_twelfths_first_return_at_twelve():
    """A share `p/12` coprime to `12`: its first power equal to 1 is the twelfth, not before.

    For `1/12, 5/12, 7/12, 11/12` the eigenvalue `turn(p/12) ** k` is 1 first at `k = 12`, never
    for `k = 1, ..., 11`. So none is resonant to any order below twelve, and in particular none is
    resonant below order 5: the finite content of "the resonant shares are just those of order at
    most 4".
    """
    twelve = (1 / 12, 5 / 12, 7 / 12, 11 / 12)
    return all(all(turn(s) ** k != 1 for k in range(1, 12)) and turn(s) ** 12 == 1 for s in twelve)


@main
def show_the_dictionary():
    """The traces at the resonant shares, exactly."""
    for s in (0, 1 / 2, 1 / 3, 1 / 4):
        print(f"share {s} of a turn: eigenvalue {turn(s)}, trace {turn(s) + turn(-s)}")
