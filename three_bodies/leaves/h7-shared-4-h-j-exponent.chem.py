"""Exact checks for the synthesized shared join H-J-EXPONENT (see the .md beside it).

The join: for 0 < p < 1 and real M > 12, the comparison slack p^5 is larger than the tube
radius p^M.

Two independent exact proofs are given in the .md:

  sandwich:   p^M <= p^12 < p^5          (p^12 = p^5 p^7, then monotonicity of x -> p^x);
  split:      p^M = p^5 * p^(M-5),  0 < p^(M-5) < 1  (the same lemma, no monotonicity).

with the sharp threshold M > 5.  This program checks, in exact arithmetic and with only
whole-number powers of an unknown:

  * p^12 = p^5 * p^7 and 0 < p^7 < 1, hence p^12 < p^5: the pure-algebra half of the sandwich;
  * p^13 < p^12 < p^5 (the M = 13 instance the consumer's program checks) and p^14 < p^13 < p^5;
  * the direct split p^13 = p^5 * p^8 and 0 < p^8 < 1, hence p^13 < p^5, plus the ratio form;
  * BY INDUCTION (`repeats`), every integer exponent 13 + k (k >= 0) keeps its power below p^5:
    q_0 = p^13 and q_{k+1} = p q_k = p^(13+k), so p^M < p^5 for every INTEGER M >= 13 at once,
    not only M = 13.  This is the strongest machine-checked statement available here;
  * the shifted-exponent arithmetic M - 5 > 0 (indeed M - 5 > 7) and 5 - M < 0 for M > 12;
  * the whole-number witnesses of the sharp threshold M > 5.

It does NOT check the real-exponent step p^M <= p^12 (or 0 < p^(M-5) < 1) itself: chemlean
takes only whole-number powers of an unknown (`p**M` is refused, "the power of an unknown has
to be a whole number") and has no exp/log of an unknown.  That step is the standard analysis
base proved in the .md (Appendix A), not a read join, and no `sorry` stands for it.  There is
no sorry and no open reduction in this file.

Floats are not used.  This program checks scalar algebra and induction only and proves no
dynamics.
"""

from chemlean import *


@theorem
def the_algebraic_half_p12_below_p5():
    """p^12 = p^5 * p^7.  For 0 < p < 1, 0 < p^7 < 1, so p^12 < p^5.  The exponent gap is
    12 - 5 = 7.  This is pure whole-number algebra, one half of the sandwich."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return (
            show(p**12 == p**5 * p**7)
            and show(p**7 > 0)
            and show(p**7 < 1)
            and show(p**5 * p**7 < p**5)
            and show(p**12 < p**5)
        )


@theorem
def the_p13_and_p14_tubes_lie_below_the_p5_slack():
    """The M = 13 instance the consumer's program checks, and M = 14: p^13 = p^12 * p < p^12
    < p^5, and p^14 = p^13 * p < p^13 < p^5, because 0 < p < 1.  The M = 13 ratio is > 1."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return (
            show(p**13 == p**12 * p)
            and show(p**13 < p**12)
            and show(p**12 < p**5)
            and show(p**13 < p**5)
            and show(p**5 / p**13 > 1)
            and show(p**14 == p**13 * p)
            and show(p**14 < p**13)
            and show(p**14 < p**5)
        )


@theorem
def the_direct_split_at_thirteen():
    """The split route, checked at M = 13: p^13 = p^5 * p^8, and 0 < p^8 < 1, so p^13 < p^5
    directly, with no p^12 sandwich and no monotonicity comparison.  The shifted exponent is
    13 - 5 = 8."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return (
            show(p**13 == p**5 * p**8)
            and show(p**8 > 0)
            and show(p**8 < 1)
            and show(p**5 * p**8 < p**5)
            and show(p**13 < p**5)
            and show(p**5 / p**13 == 1 / p**8)
            and show(1 / p**8 > 1)
        )


@theorem
def every_integer_exponent_above_thirteen_stays_below_the_p5_slack():
    """The integer half of the reduction, for every integer M >= 13 at once, by induction.

    Put q_0 = p^13 and q_{k+1} = p * q_k; then q_k = p^(13+k).  The companion factor t_k = p^k
    satisfies t_0 = 1, t_{k+1} = p * t_k, and q_k = p^13 * t_k.  The invariant one step keeps
    is 0 < t <= 1, q = p^13 * t, 0 < q < p^5: it holds at the start, and one step keeps it
    because 0 < p < 1.  `repeats` gives it after any number of steps, so every integer exponent
    13 + k has its power below p^5.  This covers all integer M >= 13, not only M = 13; it does
    not cover real M, which the .md proves by monotonicity."""
    p, q, t = unknown("p"), unknown("q"), unknown("t")
    with given(p > 0, p < 1):
        return repeats(
            [(q, p * q), (t, p * t)],
            start=[(q, p**13), (t, 1)],
            keeps=[q == p**13 * t, t > 0, t <= 1, q < p**5, q > 0],
        )


@theorem
def the_shifted_exponent_is_positive_above_twelve():
    """The scalar content of both routes.  Sandwich: p^M <= p^12 needs 12 < M, i.e. M - 12 > 0.
    Split: p^M = p^5 * p^(M-5) needs M - 5 > 0.  With M > 12 both hold; in fact M - 5 > 7.
    Equivalently 5 - M < 0.  Checked for the symbolic M and at the witnesses 12 and 13."""
    M = unknown("M")
    with given(M > 12):
        return (
            show(M - 12 > 0)
            and show(M - 5 > 0)
            and show(M - 5 > 7)
            and show(5 - M < 0)
            and show(12 - 5 == 7)
            and show(5 - 12 == -7)
            and show(5 - 12 < 0)
            and show(5 - 13 < 0)
        )


@theorem
def the_sharp_threshold_is_five_at_integer_witnesses():
    """The inequality p^M < p^5 holds for every real M > 5, not only M > 12; the consumer's
    parenthetical (section 10b) states the sharp threshold M > 5.  For symbolic M > 5 the
    shifted exponent M - 5 is positive; the first whole-number witnesses p^6, p^7, p^8, p^12,
    p^13, p^14 are each below p^5 for 0 < p < 1."""
    p, M = unknown("p"), unknown("M")
    with given(p > 0, p < 1, M > 5):
        return (
            show(M - 5 > 0)
            and show(p**6 < p**5)
            and show(p**7 < p**5)
            and show(p**8 < p**5)
            and show(p**12 < p**5)
            and show(p**13 < p**5)
            and show(p**14 < p**5)
        )


@theorem
def the_consumer_instance_holds():
    """The consumer's own theorem `the_p5_shift_exceeds_the_pM_tube_for_M_above_twelve` states,
    for 0 < p < 1, that p^5 > p^13 and p^5 / p^13 > 1.  This is exactly that conjunction."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return show(p**5 > p**13) and show(p**5 / p**13 > 1)


# Prints:
#
#     Shared join H-J-EXPONENT (synthesis): for 0 < p < 1, p^12 = p^5 p^7 < p^5 and every
#     integer p^M with M >= 13 lies below p^5 by induction; the real-M step p^M <= p^12 is
#     monotonicity of x -> p^x.  The sharp threshold is M > 5.
@main
def report():
    print("Shared join H-J-EXPONENT (synthesis): for 0 < p < 1, p^12 = p^5 p^7 < p^5 and every")
    print("integer p^M with M >= 13 lies below p^5 by induction; the real-M step p^M <= p^12 is")
    print("monotonicity of x -> p^x. The sharp threshold is M > 5.")
