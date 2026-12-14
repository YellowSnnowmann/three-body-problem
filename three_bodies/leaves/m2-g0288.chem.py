"""Micro-obligation g0288 for child m1o-no-summable-shortcut (consumer MS-14).

Canonical micro-obligation g0288, serving the child `m1o-no-summable-shortcut`
(parent M1, LEAF_B.md) and its consumer MS-14 in
`m1-extract-m1o-no-summable-shortcut.md`.  Exact hypotheses:

    S_0 = 0;
    S_j = S_(j-1) + eps_j b_j;
    eps_j in {-1, +1};
    b_j >= 2 abs(S_(j-1)) + C;
    C > 0.

Exact conclusion:

    for every j >= 1, abs(S_j) >= j C.

Single step, as recorded in the micro-obligation: abs(S_j) >= abs(S_(j-1)) + C
by MS-13, then induction on j from abs(S_0) = 0.

  * `the_step_keeps_the_size` is MS-13 in this notation: from
    b >= 2 abs(S) + C and eps in {-1, +1}, abs(S + eps b) >= abs(S) + C.
    There are two cases, eps = 1 and eps = -1 (the paths of `eps > 0` and
    `eps <= 0`, with eps^2 = 1).  In the first, S + eps b >= abs(S) + C, so
    abs(S + eps b) >= S + eps b >= abs(S) + C by abs(t) >= t.  In the second,
    -(S + eps b) >= abs(S) + C, so abs(S + eps b) >= -(S + eps b) >= abs(S) + C
    by abs(t) >= -t.
  * `g0288` is the induction.  `repeats` carries the state S and the step
    counter j from S = 0, j = 0.  Each step is S := S + eps b, j := j + 1,
    with eps and b another number at each step, subject to eps^2 = 1 and
    b >= 2 abs(S) + C.  The invariant kept is abs(S) >= j C: it is 0 >= 0 at
    the start, and one step gives abs(S + eps b) >= abs(S) + C >= (j + 1) C
    by the lemma and the invariant before the step.

What this program does NOT claim:
  * It does not obtain the sequence b_j, does not prove that the recursive
    choice of b_j is possible, and says nothing about divergence, limits,
    oscillation or realisability.  The b_j and eps_j satisfying the two
    per-step conditions are antecedents of the micro-implication.
  * No `sorry`, no hand join, no cited source, no A06, no A15, no wave-integral
    composition, no float.  Every quantity is a real unknown.  The desired
    conclusion is not among the givens: only the induction invariant is kept,
    and it is proved from the start and preserved by the step.

Joins made by reading (no program checks them): none.  eps in {-1, +1} is
written as eps^2 = 1, which over the reals is the same condition.  The
antecedents are exactly the hypotheses above; no case is split off, weakened
or dropped.
"""

from chemlean import *

# The lemma's own reals; `g0288` puts its state in for them with `where`.
hS = unknown("S")
hb = unknown("b")
he = unknown("eps")
hC = unknown("C")


@theorem
def the_step_keeps_the_size():
    """MS-13: b >= 2 abs(S) + C and eps in {-1, +1} give abs(S + eps b) >= abs(S) + C.

    The two paths are eps = 1 and eps = -1.  Where eps = 1,
    S + eps b = S + b >= S + 2 abs(S) + C >= abs(S) + C because
    S + abs(S) >= 0; abs(t) >= t finishes.  Where eps = -1,
    -(S + eps b) = b - S >= 2 abs(S) + C - S >= abs(S) + C because
    abs(S) - S >= 0; abs(t) >= -t finishes.
    """
    with given(hb >= 2 * abs(hS) + hC, he * he == 1, hC > 0):
        if he > 0:
            lower = hS + he * hb >= abs(hS) + hC
            show(lower)
            return show(abs(hS + he * hb) >= abs(hS) + hC, using=[lower])
        lower = -(hS + he * hb) >= abs(hS) + hC
        show(lower)
        return show(abs(hS + he * hb) >= abs(hS) + hC, using=[lower])


@theorem
def g0288():
    """S_0 = 0, S_j = S_(j-1) + eps_j b_j, eps_j^2 = 1, b_j >= 2 abs(S_(j-1)) + C
    ==> for every j >= 0, abs(S_j) >= j C.

    Induction with `repeats`.  The state is (S, j); it starts at (0, 0).  Each
    step adds eps b to S and 1 to j, with eps^2 = 1 and b >= 2 abs(S) + C at
    that step.  The invariant abs(S) >= j C holds at the start (0 >= 0) and is
    kept by the step: abs(S + eps b) >= abs(S) + C >= j C + C = (j + 1) C.
    The first inequality is `the_step_keeps_the_size`.
    """
    S, j, eps, b, C = (unknown(n) for n in ("S", "j", "eps", "b", "C"))
    with given(C > 0):
        return repeats(
            [(S, S + eps * b), (j, j + 1)],
            start=[(S, 0), (j, 0)],
            keeps=[abs(S) >= j * C],
            new=[eps, b],
            each=[eps * eps == 1, b >= 2 * abs(S) + C],
            using=[the_step_keeps_the_size.where([(hS, S), (hb, b), (he, eps), (hC, C)])],
        )
