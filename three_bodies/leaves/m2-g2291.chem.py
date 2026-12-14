"""Leaf m2-g2291: the dyadic partial harmonic sums reach `j C/2`.

Canonical micro-obligation g2291, consumer
{"child": "m1o-no-summable-shortcut", "id": "MS-06"}.  Ledger entry: undefined; the exact
statement is row MS-06 of `m1-extract-m1o-no-summable-shortcut.md`.

Exact hypotheses:

    s_{2^j} = sum_{n=1}^{2^j} C/n;   C > 0;   integer j >= 1.

Exact conclusion:

    s_{2^j} >= j C/2.

Single step: split 2 .. 2^j into the blocks 2^(i-1)+1 .. 2^i for i = 1 .. j, each block at
least C/2 by MS-04 with N = 2^(i-1); add them, together with the positive n = 1 term.

What this program checks
------------------------
Two inductions, each a `repeats` proof over any number of steps, so no step count is dropped:

  * `the_block_of_terms_is_at_least_half_the_constant` is the arithmetic of MS-04 itself.  For
    C > 0 and N >= 1 it shows that the block  C/(N+1) + ... + C/(2N)  is at least C/2, by the
    invariant  total >= m * term  where `term` is the last (smallest) term C/(N+m).  Read at
    m = N, where term = C/(2N), this gives total >= N * C/(2N) = C/2.  It is proved here so that
    the per-block input of MS-06 is not taken on faith.
  * `g2291_the_dyadic_partial_sum_reaches_j_half` is the addition.  It carries the n = 1 term
    C and adds one block per step; the invariant  total >= C + k * (C/2)  is kept because every
    block is at least C/2.  Read after j steps, total >= C + j C/2 >= j C/2, and total is exactly
    s_{2^j}.

Joins made by reading (no program checks them)
----------------------------------------------
1. The running number `total` in each induction is the corresponding finite sum.  A `repeats`
   state updated by `total -> total + term` *defines* the finite sum; this is the same reading
   that m2-g0746 and m2-g2243 make, and it is the definition of the sum.
2. **The one join this leaf does not close.**  The per-block quantity `block` added by the
   MS-06 induction is the block of row MS-04, and its lower bound C/2 is the conclusion of
   `the_block_of_terms_is_at_least_half_the_constant`.  chemlean's `repeats` cannot pass that
   theorem into a later step: an earlier induction may be reused only over the same steps, and
   that theorem's step divides by the unknown N, which `using` refuses ("divides by an unknown,
   which is not yet allowed").  There is also no number-level "for every N" quantifier that
   could state MS-04 and be instantiated at N = 2^(i-1).  So the instantiation of MS-04 at each
   block enters the MS-06 induction as the per-step fact `each=[block >= C/2]`; it is not
   checked by the program.  Strict closure of g2291 is therefore not claimed.  See the `.md`.

Every arithmetic step above is exact order arithmetic on real unknowns.  There is no flow, no
geometry, no `sorry`, no float, no cited source.  No A06 (definite integral), no A15
(trigonometry), no wave-integral composition, and no other leaf is composed in.  No case is
weakened or dropped: the inductions cover every step count, hence every integer j >= 1 and
every N >= 1.
"""

from fractions import Fraction

from chemlean import *

# --- MS-04: one dyadic block of terms is at least half the constant --------------------------
#
# C > 0 and N >= 1 are the exact hypotheses of row MS-04.  m counts the terms of the block from
# 1, total is their sum, and term is the last term added, C/(N+m).

C = unknown("C")  # the constant of the sum; C > 0 is a hypothesis
N = unknown("N", above=0)  # the block half-size, 2^(i-1); N >= 1 is a hypothesis
m = unknown("m")  # how many terms of this block have been added
total = unknown("total")  # the running sum of the block
term = unknown("term")  # the last term added, C/(N+m)
term_next = unknown("term_next")  # the next term, C/(N+m+1)


@theorem
def the_block_of_terms_is_at_least_half_the_constant():
    """For C > 0 and N >= 1: C/(N+1) + ... + C/(2N) >= C/2 (row MS-04).

    The invariant is `total >= m * term` together with `term * (N + m) == C`, where `term` is
    the last and smallest term of the block seen so far.  It starts at m = 1 with
    total = term = C/(N+1).  A step adds `term_next = C/(N+m+1)`, which is at most the current
    `term` because C > 0 and the denominator grows; so the invariant is kept.  Read at m = N,
    term = C/(2N) and total >= N * C/(2N) = C/2.
    """
    with given(C > 0, N >= 1):
        return repeats(
            [(m, m + 1), (total, total + term_next), (term, term_next)],
            start=[(m, 1), (total, C / (N + 1)), (term, C / (N + 1))],
            keeps=[total >= m * term, term * (N + m) == C, m >= 1, term > 0],
            new=[term_next],
            each=[term_next * (N + m + 1) == C],
            example=[C == 1, N == 1, m == 1, total == 1 / 2, term == 1 / 2, term_next == 1 / 3],
        )


# --- MS-06: adding the blocks, with the positive n = 1 term ---------------------------------
#
# total starts at the n = 1 term, C, and gains one block per step.  k counts the blocks added.
# `block` stands for the next block; `each=[block >= C/2]` is row MS-04 instantiated at that
# block (join 2 of the header: this instantiation is not program-checked).

k = unknown("k")  # how many blocks have been added
grand = unknown("grand")  # the running total: C plus the blocks added
block = unknown("block")  # the next block, bounded by MS-04


@theorem
def g2291_the_dyadic_partial_sum_reaches_j_half():
    """C > 0, j >= 1: with s = C + (sum of j blocks, each at least C/2), s >= j C/2.

    The invariant `grand >= C + k * (C/2)` holds at k = 0 with grand = C, and is kept because
    each added block is at least C/2: grand + block >= C + k C/2 + C/2 = C + (k+1) C/2.  Read
    after j steps, grand >= C + j C/2 >= j C/2.  Since grand is the n = 1 term C plus the j
    blocks, grand is s_{2^j}.
    """
    with given(C > 0):
        return repeats(
            [(k, k + 1), (grand, grand + block)],
            start=[(k, 0), (grand, C)],
            keeps=[grand >= C + k * (C / 2), k >= 0],
            new=[block],
            each=[block >= C / 2],
            example=[C == 1, k == 0, grand == 1, block == 1 / 2],
        )


# --- An exact finite shadow, evidence only ---------------------------------------------------
#
# Exact rational partial sums at C = 1 for j = 1, 2, 3.  This is a finite check and decides
# nothing about other j; the inductions above are the proof.


@theorem
def the_claim_holds_exactly_at_the_first_three_dyadic_sizes():
    """C = 1: s_2 = 3/2 >= 1/2, s_4 = 25/12 >= 1, s_8 = 761/280 >= 3/2.  Finite evidence."""

    def partial_sum(j):
        return sum(Fraction(1, n) for n in range(1, 2**j + 1))

    return all(partial_sum(j) >= Fraction(j, 2) for j in (1, 2, 3))
