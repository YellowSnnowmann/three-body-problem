"""Micro-obligation g1641 for consumer MS-10 (see m2-g1641.md).

The task: for arbitrary reals `u_n`, `u_0`, `C`, `s_n`, `S`, show

    abs(u_n - u_0) <= C s_n,  s_n <= S,  u_0 > C S,  C >= 0   ==>   u_n > 0.

The single step is

    u_n >= u_0 - abs(u_n - u_0) >= u_0 - C s_n >= u_0 - C S > 0.

Each link is named as its own theorem: the reverse triangle inequality `u_n >= u_0 - |u_n - u_0|`;
the bound `|u_n - u_0| <= C s_n` turning into `u_0 - |u_n - u_0| >= u_0 - C s_n`; the hypothesis
`s_n <= S` with `C >= 0` giving `C s_n <= C S`; and the hypothesis `u_0 > C S` giving
`u_0 - C S > 0`. The last theorem chains them to the conclusion.

This is the arithmetic core of row MS-10 of the ledger for the child
`m1o-no-summable-shortcut` (see m1-extract-m1o-no-summable-shortcut.md): with the partial sum
`s_n` bounded by a finite `S` and the starting margin above `C S`, every later margin `u_n`
stays positive.

Joins made by reading: none. The whole claim is order arithmetic over the reals together with
the reverse triangle inequality for the absolute value, all proved by chemlean from its own
rules. There is no flow, no join, no cited source, no integral (A06), no trigonometry (A15) and
no wave composition. No float run is used; every step is exact. The conclusion `u_n > 0` is not
among the givens.
"""

from chemlean import *

u_n = unknown("u_n")
u_0 = unknown("u_0")
C = unknown("C")
s_n = unknown("s_n")
S = unknown("S")


@theorem
def u_n_is_at_least_u_0_minus_abs_difference():
    """For every real u_n and u_0: u_n >= u_0 - |u_n - u_0|.

    This is the reverse triangle inequality in the form needed here: u_n - u_0 >= -|u_n - u_0|,
    since a real is at least the negative of its absolute value. Adding u_0 to both sides
    gives the claim.
    """
    return show(u_n >= u_0 - abs(u_n - u_0))


@theorem
def abs_difference_gives_the_second_link():
    """Given |u_n - u_0| <= C s_n: u_0 - |u_n - u_0| >= u_0 - C s_n.

    Subtracting the given bound from u_0 reverses the inequality. No sign condition on C or
    s_n is needed for this link.
    """
    with given(abs(u_n - u_0) <= C * s_n):
        return show(u_0 - abs(u_n - u_0) >= u_0 - C * s_n)


@theorem
def C_times_s_n_is_at_most_C_times_S():
    """Given s_n <= S and C >= 0: C s_n <= C S.

    Multiplying an inequality by the non-negative C keeps it.
    """
    with given(s_n <= S, C >= 0):
        return show(C * s_n <= C * S)


@theorem
def u_0_minus_C_S_is_positive():
    """Given u_0 > C S: u_0 - C S > 0.

    Subtracting the same quantity C S from both sides of u_0 > C S.
    """
    with given(u_0 > C * S):
        return show(u_0 - C * S > 0)


@theorem
def g1641_u_n_is_positive():
    """The micro-obligation under its exact antecedents: u_n > 0.

    The four links are given as facts by name, and the conclusion follows by chaining them:
    u_n >= u_0 - |u_n - u_0| >= u_0 - C s_n >= u_0 - C S > 0.
    """
    with given(abs(u_n - u_0) <= C * s_n, s_n <= S, u_0 > C * S, C >= 0):
        return show(
            u_n > 0,
            using=[
                u_n >= u_0 - abs(u_n - u_0),
                u_0 - abs(u_n - u_0) >= u_0 - C * s_n,
                C * s_n <= C * S,
                u_0 - C * S > 0,
            ],
        )
