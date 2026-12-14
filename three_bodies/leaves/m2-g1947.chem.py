"""Leaf m2-g1947: geometric growth along a finite list.

Canonical micro-obligation g1947 for consumer HMS-07 of child `h5-hyperbolic-max-step`
(under parent H5, in LEAF_B.md).  Ledger: undefined.  The wording is row HMS-07 of
`m1-extract-h5-hyperbolic-max-step.md`, read and matched here.

Exact hypotheses: k > 0; c = 1 + k; a finite list M_j, ..., M_n with j <= n; M_i >= 0 for
each i; and M_{i+1} >= c * M_i for every i in [j, n-1].
Exact conclusion: M_n >= c^(n-j) * M_j.
Single step: the invariant M_i >= c^(i-j) * M_j holds at i = j, and one recurrence step
multiplies the right side by c; it therefore holds over the whole finite list.

What chemlean expresses.  `Unknown.__pow__` accepts only a whole-number literal exponent, so
`c ** (n - j)` with symbolic j and n cannot be written.  The geometric term is carried by its
definition as a running product, and the length n - j by the number of steps of a `repeats`
induction:

    P_0 = M_j,     P_{k+1} = c * P_k        (P_k = c^k * M_j, a running lower bound)
    M_0 = M_j,     M_{k+1} >= c * M_k        (the list's recurrence, at step k)

`repeats` is chemlean's checked proof by induction: a claim that holds at the start and is
kept by every step holds after any number of steps (docs/specs/every-case.md).  The claim is
for every finite list, so its length n - j is any whole number >= 0, and covering every step
count covers every case.  The kept claims are

    keeps = [M_i >= P_i,  M_i >= 0,  P_i >= 0].

At the start (k = 0, i = j) they are M_j >= M_j, M_j >= 0, M_j >= 0, and M_j >= 0 is given.
One step makes M_{i+1} >= c * M_i and P_{i+1} = c * P_i, so from M_i >= P_i and c > 0,
M_{i+1} >= c * M_i >= c * P_i = P_{i+1}; the nonnegativity is kept as well.  After n - j
steps, M_n >= P_{n-j} = c^(n-j) * M_j, which is the conclusion.

Joins made by reading (no program checks them): none.  Every step is exact order arithmetic
over real unknowns, checked by chemlean's induction and its exact order reasoning.  No
`sorry`, no cited source, no integral (A06), no trigonometry (A15), no composition with
another leaf, and no float.  The recurrence is an antecedent, taken in `each` and not a
hidden conclusion; the conclusion M_n >= c^(n-j) * M_j is not among the givens.
"""

from chemlean import *

# Fixed scalar data.  `k` and `c` are fixed for the whole induction; `Mj` is the first term.
k = unknown("k")
c = unknown("c")
Mj = unknown("M_j")

# Running quantities.  `M` is the current list term M_i, `P` is the current geometric term
# c^(i-j) * M_j, and `Mnext` is the next list term M_{i+1}, a new number at each step.
M = unknown("M_i")
P = unknown("c^ i minus j M_j")
Mnext = unknown("M_ i plus 1")


@theorem
def g1947():
    """k > 0, c = 1 + k, and M_{i+1} >= c * M_i along a nonnegative finite list imply
    M_n >= c^(n-j) * M_j.

    The running bound `P` starts at M_j (which is c^0 * M_j) and is multiplied by c at each
    step, so after k steps it is c^k * M_j.  The running term `M` starts at M_j and satisfies
    Mnext >= c * M at every step, which is the list's recurrence.  The kept invariant
    M >= P therefore holds at the start and after every step, hence after n - j steps:
    M_n >= c^(n-j) * M_j.  Every length n - j >= 0 is a step count of this induction, and
    every value of M_j >= 0 and every c = 1 + k with k > 0 is held symbolically, so no case is
    dropped.
    """
    with given(k > 0, c == 1 + k, Mj >= 0):
        return repeats(
            [(M, Mnext), (P, c * P)],
            start=[(M, Mj), (P, Mj)],
            keeps=[M >= P, M >= 0, P >= 0],
            new=[Mnext],
            each=[Mnext >= c * M],
            example=[k == 1, c == 2, Mj == 1, M == 1, P == 1, Mnext == 2],
        )


@theorem
def the_running_bound_is_the_literal_geometric_term():
    """A cross-check on the encoding, not a different claim.

    With P_0 = M_j and P_{k+1} = c * P_k, the first running bounds are P_0 = c^0 * M_j,
    P_1 = c^1 * M_j, and P_2 = c^2 * M_j.  This shows the running product and chemlean's `**`
    agree wherever both can be written, so reading P_k as c^k * M_j is the definition of the
    integer power.  It also checks the one- and two-step instances of the conclusion's lower
    bound.
    """
    with given(k > 0, c == 1 + k, Mj >= 0):
        p0 = Mj
        p1 = c * p0
        p2 = c * p1
        return show(p0 == c**0 * Mj) and show(p1 == c**1 * Mj) and show(p2 == c**2 * Mj)
