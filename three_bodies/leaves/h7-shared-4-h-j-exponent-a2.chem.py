"""Exact checks for the shared join h7-shared-4-h-j-exponent-a2 (see the .md beside it).

Independent second pass on the exponent comparison the consumer
h4-k4-cnew-physical-per-circuit-impossible carries:

    for 0 < p < 1 and real M > 12:   p^5 > p^M.

This pass takes the direct multiplicative split, not the prior p^12 sandwich:

    p^M = p^5 * p^(M-5),    with M - 5 > 0 and 0 < p^(M-5) < 1,   hence p^M < p^5.

The program checks, in exact arithmetic with whole-number exponents, the direct-split algebra
and the representative integer instances the consumer's program checks:

  * p^13 = p^5 * p^8 and 0 < p^8 < 1, hence p^13 < p^5 directly (the prior route went
    p^13 = p^12 * p < p^12 < p^5);
  * p^12 = p^5 * p^7, p^6 = p^5 * p: the same split at two more whole numbers;
  * p^5 / p^13 = 1 / p^8 > 1: the ratio form of p^5 > p^13;
  * the exponent arithmetic M - 5 > 0 (indeed M - 5 > 7) for M > 12, and 5 - M < 0.

It does NOT check the real-exponent step 0 < p^(M-5) < 1 for a real shifted exponent M - 5.
Chemlean takes only whole-number powers of an unknown and cannot take log of an unknown, so
that step is the standard exponential lemma proved in the .md (Appendix A). It is not a read
join and no `sorry` stands for it here. There is no sorry and no open reduction in this file.

Floats are not used. This program checks scalar algebra only and proves no dynamics.
"""

from chemlean import *


@theorem
def the_direct_split_at_thirteen():
    """p^13 = p^5 * p^8.  For 0 < p < 1, 0 < p^8 < 1, so p^13 < p^5.  This is the direct
    five-plus-eight split, not the prior five-plus-seven-then-one sandwich."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return (
            show(p**13 == p**5 * p**8)
            and show(p**8 > 0)
            and show(p**8 < 1)
            and show(p**5 * p**8 < p**5)
            and show(p**13 < p**5)
        )


@theorem
def the_direct_split_at_six_and_twelve():
    """The same split at two more whole numbers: p^6 = p^5 * p and p^12 = p^5 * p^7, each
    factor strictly between 0 and 1, so p^6 < p^5 and p^12 < p^5."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return (
            show(p**6 == p**5 * p)
            and show(p**12 == p**5 * p**7)
            and show(p > 0)
            and show(p < 1)
            and show(p**7 > 0)
            and show(p**7 < 1)
            and show(p**6 < p**5)
            and show(p**12 < p**5)
        )


@theorem
def the_p5_ratio_at_thirteen_exceeds_one():
    """The ratio form: p^5 / p^13 = 1 / p^8, and p^8 < 1 gives 1 / p^8 > 1, i.e. p^5 > p^13."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return (
            show(p**5 / p**13 == 1 / p**8)
            and show(p**8 > 0)
            and show(p**8 < 1)
            and show(1 / p**8 > 1)
            and show(p**5 / p**13 > 1)
        )


@theorem
def the_direct_split_shift_is_positive():
    """The scalar content of the direct split for symbolic M: p^M = p^5 * p^(M-5) needs the
    shifted exponent M - 5 to be positive.  For M > 12 it is positive, and in fact above 7;
    equivalently 5 - M < 0.  Checked for the symbolic M and at the witnesses 12 and 13."""
    M = unknown("M")
    with given(M > 12):
        return (
            show(M - 5 > 0)
            and show(M - 5 > 7)
            and show(5 - M < 0)
            and show(12 - 5 == 7)
            and show(5 - 12 == -7)
            and show(5 - 12 < 0)
            and show(5 - 13 < 0)
        )


@theorem
def the_sharp_threshold_in_direct_split_form():
    """The sharp threshold M > 5: for any real M > 5 the shifted exponent M - 5 is positive,
    which is exactly what the direct split needs.  Its first whole-number instances are
    p^6, p^7, p^8, p^12, p^13, each below p^5 for 0 < p < 1."""
    p, M = unknown("p"), unknown("M")
    with given(p > 0, p < 1, M > 5):
        return (
            show(M - 5 > 0)
            and show(p**6 < p**5)
            and show(p**7 < p**5)
            and show(p**8 < p**5)
            and show(p**12 < p**5)
            and show(p**13 < p**5)
        )


@theorem
def the_checked_instance_collects():
    """Collect the checked direct-split instance the consumer's program checks: for
    0 < p < 1, p^13 < p^5 and p^5 / p^13 > 1.  The real-M step is the exponential lemma in
    the .md, not re-checked here."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return show(p**13 < p**5) and show(p**5 / p**13 > 1)


# Prints:
#
#     Shared join 4 (exponent), independent pass a2: p^13 = p^5 * p^8 < p^5 for 0 < p < 1, the
#     direct five-plus-eight split; for real M > 12, p^M = p^5 * p^(M-5) < p^5, so p^5 > p^M.
#
@main
def report():
    print("Shared join 4 (exponent), independent pass a2: p^13 = p^5 * p^8 < p^5 for 0 < p < 1,")
    print("the direct five-plus-eight split; for real M > 12, p^M = p^5 * p^(M-5) < p^5, so")
    print("p^5 > p^M.")
