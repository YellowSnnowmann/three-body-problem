"""Leaf m2-g2845: micro-obligation g2845 (consumer R3G-08) is false as stated.

Micro-obligation g2845, consumer R3G-08 of the child r3-grid-approximation under parent R
(row R3G-08 of m1-extract-r3-grid-approximation.md).

Exact hypotheses named by the task:

    Q <= 2 R^C;  B >= 0;  R^H >= 2(B+1) R^C.

Exact conclusion named by the task:

    Q <= R^H.

Single step named by the task:

    Q <= 2 R^C <= 2(B+1) R^C <= R^H.

FINDING: the implication is FALSE as stated.  The proposed middle inequality
2 R^C <= 2(B+1) R^C is equivalent to 0 <= 2 B R^C, and B >= 0 alone does not make it true:
it needs R^C >= 0.  The three stated hypotheses do not force R^C >= 0, because they put no
lower bound on Q.  The exact rational point

    Q = -2,  R^C = -1,  B = 1,  R^H = -4

satisfies all three antecedents (-2 <= -2, 1 >= 0, -4 >= -4) but gives Q = -2 > -4 = R^H,
so the conclusion fails.  The theorems below check that counterexample exactly.

Therefore no theorem proving the literal g2845 is written: chemlean reports a false theorem,
and the literal claim cannot be made true by any proof.  What this program proves instead is:

  * the concrete counterexample, by exact integer arithmetic;
  * that the proposed middle step fails at that counterexample;
  * the repaired implication with the missing sign R^C >= 0 added, and the repaired
    implication with Q >= 0 added (which forces R^C >= 0 through Q <= 2 R^C).

The repaired theorems are NOT the literal micro-obligation: each carries one antecedent beyond
the three the task names.  They are included so the exact gap, and the exact fact that closes
it, are both checkable.

Joins made by reading (no program checks them): none.  Every theorem is exact integer or
rational arithmetic on its stated symbols.  There is no sorry, no hand join, no cited source,
no float, no integral (A06), no trigonometry (A15), and no composition with another leaf.
"""

from chemlean import *

Q = unknown("Q")
RC = unknown("RC")
B = unknown("B")
RH = unknown("RH")


@theorem
def the_counterexample_satisfies_the_three_antecedents():
    """At Q=-2, R^C=-1, B=1, R^H=-4 all three stated hypotheses hold.

    Q <= 2 R^C: -2 <= 2 * (-1) = -2.
    B >= 0:     1 >= 0.
    R^H >= 2(B+1) R^C: -4 >= 2 * (1+1) * (-1) = -4.
    """
    return show(-2 <= 2 * (-1)) and show(1 >= 0) and show(-4 >= 2 * (1 + 1) * (-1))


@theorem
def the_counterexample_falsifies_the_conclusion():
    """At the same point the conclusion Q <= R^H fails: -2 > -4."""
    return show(-2 > -4)


@theorem
def the_middle_step_needs_a_nonnegative_RC():
    """The proposed middle inequality fails at R^C=-1, B=1: 2(-1) > 2(1+1)(-1)."""
    return show(2 * (-1) > 2 * (1 + 1) * (-1))


@theorem
def middle_step_with_nonnegative_RC():
    """With R^C >= 0 and B >= 0 added: 2 R^C <= 2(B+1) R^C."""
    with given(RC >= 0, B >= 0):
        return show(2 * RC <= 2 * (B + 1) * RC)


@theorem
def g2845_repaired_with_nonnegative_RC():
    """The chain closes if R^C >= 0 is added; this is not the literal micro-obligation."""
    with given(RC >= 0, Q <= 2 * RC, B >= 0, RH >= 2 * (B + 1) * RC):
        return show(Q <= RH, using=[2 * RC <= 2 * (B + 1) * RC])


@theorem
def rc_nonnegative_from_q_nonnegative():
    """Q >= 0 and Q <= 2 R^C force R^C >= 0."""
    with given(Q >= 0, Q <= 2 * RC):
        return show(RC >= 0)


@theorem
def g2845_repaired_with_nonnegative_Q():
    """The chain closes if Q >= 0 is added; this is not the literal micro-obligation."""
    with given(Q >= 0, Q <= 2 * RC, B >= 0, RH >= 2 * (B + 1) * RC):
        return show(Q <= RH, using=[2 * RC <= 2 * (B + 1) * RC])
