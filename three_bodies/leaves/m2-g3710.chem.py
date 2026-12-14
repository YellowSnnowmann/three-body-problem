"""Micro-obligation g3710, serving consumer S2CT-08 of child s2-compact-tail-omega-limit.

Canonical micro-obligation g3710, serving consumer S2CT-08 (the "dip in inverse-root variables"
row of child s2-compact-tail-omega-limit under parent S2).  The row is line 104 of
three_bodies/leaves/m1-extract-s2-compact-tail-omega-limit.md; the exact ledger text is the
gid `g3710` row of shard-1.json.

Exact hypotheses:
    m <= n + a^2/(3*k);  n = b;  a^2/(3*k) = b*M^2/(2*L2);  k > 0;  L2 > 0.
Exact conclusion:
    m <= b*(1 + M^2/(2*L2)).
Single step:
    substitute n and a^2/(3*k), then factor out b (dip in inverse-root variables).

Read as the row it serves.  The name `m` is the entry-speed square, `a` the entry speed, `b` a
squared inverse root (the S2CT-05/S2CT-06 notation), `k` the dip constant, `L2` the square of
the spin, and `M` the mass.  The single step only rewrites the right-hand side:
`n + a^2/(3*k) = b + b*M^2/(2*L2) = b*(1 + M^2/(2*L2))`.  This file proves that scalar
rewrite; it makes no claim that any of the quantities is positive, that the dip exists, or
that the omega-limit set is nonempty.

What this program checks, exactly, under the stated assumptions:
  * `the_right_side_is_b_times_one_plus_the_dip`: under `n = b`, `a^2/(3*k) = b*M^2/(2*L2)`,
    `k > 0` and `L2 > 0` it shows `n + a^2/(3*k) = b*(1 + M^2/(2*L2))`.  This is the
    substitution and the factoring, isolated from the order hypothesis.
  * `g3710`: under all five antecedents it shows `m <= b*(1 + M^2/(2*L2))`.  This is the
    literal micro-implication.
  * `an_exact_instance_satisfies_the_hypotheses_and_conclusion`: one exact rational instance
    meeting every antecedent and the conclusion.

What this program does NOT claim:
  * It does not prove the dip bound, the entry-speed square, the dip constant, or any
    dynamical fact of child s2-compact-tail-omega-limit.  It is the one scalar implication the
    consumer S2CT-08 takes from the micro-obligation.
  * No `sorry`, no hand join, no cited source, no A06 or A15 route, no wave-integral
    composition, no float, and no hidden desired conclusion in the givens.  The antecedents are
    exactly the five above, and no case is weakened or dropped.

Joins by reading: none beyond the statement of the micro-obligation.  The symbols m, n, a, k,
b, M, L2 are the symbols of the S2CT-08 row; the algebra holds for any real values of them.
"""

from fractions import Fraction as Q

from chemlean import *

# The exact antecedents as symbols.  No symbol carries a domain sign: `k > 0` and `L2 > 0`
# are two of the five antecedents and are supplied as explicit `given`s, not by the symbols.
_m = unknown("m")
_n = unknown("n")
_a = unknown("a")
_k = unknown("k")
_b = unknown("b")
_M = unknown("M")
_L2 = unknown("L2")


# --- The equality half: substitute n and a^2/(3*k), then factor out b ----------------------------


@theorem
def the_right_side_is_b_times_one_plus_the_dip():
    """n = b, a^2/(3*k) = b*M^2/(2*L2), k > 0, L2 > 0  ==>  n + a^2/(3*k) = b*(1 + M^2/(2*L2)).

    Put `b` for `n` and `b*M^2/(2*L2)` for `a^2/(3*k)` on the left, then take out the common
    factor `b`: `b + b*M^2/(2*L2) = b*(1 + M^2/(2*L2))`.  This is the rewrite of the single
    step, stated without the order hypothesis `m <= n + a^2/(3*k)`.
    """
    with given(_k > 0, _L2 > 0), given(_n == _b, _a**2 / (3 * _k) == _b * _M**2 / (2 * _L2)):
        return show(_n + _a**2 / (3 * _k) == _b * (1 + _M**2 / (2 * _L2)))


# --- The micro-implication ----------------------------------------------------------------------


@theorem
def g3710():
    """m <= n + a^2/(3*k), n = b, a^2/(3*k) = b*M^2/(2*L2), k > 0, L2 > 0
    ==>  m <= b*(1 + M^2/(2*L2)).

    The right-hand side `n + a^2/(3*k)` is `b*(1 + M^2/(2*L2))` by the rewrite above, so the
    hypothesis `m <= n + a^2/(3*k)` is the conclusion.  These are exactly the five
    antecedents and exactly the conclusion of g3710; no sign of `m`, `n`, `a`, `b` or `M` is
    assumed, and the factoring `b + b*M^2/(2*L2) = b*(1 + M^2/(2*L2))` is an identity for
    every real `b`, so no case of the sign of `b` is split off or dropped.
    """
    with (
        given(_k > 0, _L2 > 0),
        given(
            _n == _b,
            _a**2 / (3 * _k) == _b * _M**2 / (2 * _L2),
            _m <= _n + _a**2 / (3 * _k),
        ),
    ):
        return show(_m <= _b * (1 + _M**2 / (2 * _L2)))


# --- Non-vacuity: an exact rational instance of the hypotheses and the conclusion ---------------

M0, N0, A0, K0, B0, MM0, L20 = (Q(5), Q(3), Q(3), Q(1), Q(3), Q(1), Q(1, 2))


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """m = 5, n = 3, a = 3, k = 1, b = 3, M = 1, L2 = 1/2: the five antecedents hold, and
    m = 5 <= 6 = b*(1 + M^2/(2*L2))."""
    return (
        K0 > 0
        and L20 > 0
        and N0 == B0
        and A0**2 / (3 * K0) == B0 * MM0**2 / (2 * L20)
        and M0 <= N0 + A0**2 / (3 * K0)
        and M0 <= B0 * (1 + MM0**2 / (2 * L20))
    )


@main
def show_it():
    print("g3710 checked")
