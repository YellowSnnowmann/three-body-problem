"""Micro-obligation g0026 for M2-02 and M2FR-02 (see m2-g0026.md).

The task: from A > 0, W > 0, 0 < c < 1, d > 0 and d W (1 - c) > A, show d W > A. The single step
is 1 - c < 1 followed by multiplying by d W > 0, so A < d W (1 - c) < d W.

This is the gate-to-floor step of the frozen case of note 107, as used in
`m2-frozen-reduces-to-M1.chem.py` (its theorem `the_gate_gives_a_floor_on_W_times_d`).

Joins made by reading: none. The whole claim is order arithmetic over the reals from the five
stated hypotheses. There is no flow, no join, no cited source, no integral (A06), no trigonometry
(A15) and no wave composition. No float run is used; every step is exact.
"""

from chemlean import *


@theorem
def one_minus_c_lies_between_zero_and_one():
    """With 0 < c < 1: 0 < 1 - c < 1. The two halves of the step, from c < 1 and c > 0."""
    c = unknown("c")
    with given(c > 0, c < 1):
        return show(1 - c > 0) and show(1 - c < 1)


@theorem
def d_times_W_times_one_minus_c_is_below_d_times_W():
    """With W > 0, d > 0 and 0 < c < 1: d W (1 - c) < d W.

    Because d W > 0 and 1 - c < 1, multiplication keeps the strict order.
    """
    W, d, c = (unknown(name) for name in ("W", "d", "c"))
    with given(W > 0, d > 0, c > 0, c < 1):
        return show(d * W * (1 - c) < d * W)


@theorem
def g0026_d_W_is_above_A():
    """With A > 0, W > 0, 0 < c < 1, d > 0 and d W (1 - c) > A: d W > A.

    The micro-implication's antecedents exactly. A < d W (1 - c) is given, and
    d W (1 - c) < d W is the auxiliary theorem, so A < d W by transitivity.
    """
    A, W, d, c = (unknown(name) for name in ("A", "W", "d", "c"))
    with given(A > 0, W > 0, c > 0, c < 1, d > 0, d * W * (1 - c) > A):
        return show(d * W > A, using=[d * W * (1 - c) < d * W])
