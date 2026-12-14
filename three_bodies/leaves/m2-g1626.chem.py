"""Micro-obligation g1626, consumer R3G-03 of child `r3-grid-approximation` (under parent R).

The stated claim (supplied with the leaf; row R3G-03 of
`m1-extract-r3-grid-approximation.md`):

    H: integers p, Q with Q >= 1;  a/b in lowest terms equals p/Q, b > 0, gcd(|a|, b) = 1.
    C: max(|a|, b) <= max(|p|, Q).
    Step: divide p, Q by g = gcd(|p|, Q): |a| = |p|/g <= |p|, b = Q/g <= Q.

STATUS: the stated micro-implication is NOT proved here.  Its antecedents are integer and
number-theoretic -- `gcd(|a|, b) = 1`, and the reduction of `p/Q` by `gcd(|p|, Q)` -- and
chemlean's proof language has no integer type, no divisibility relation, no `gcd`, and no
floor or remainder.  Every `unknown` is a real number and `given(...)` accepts only real
comparisons, so the hypotheses cannot even be written down in a chemlean program.

What this file does prove, with chemlean's existing exact rules and no `sorry`, is the
algebraic core that the stated step reaches once the integer reduction has been performed:
if the reduced pair is the scaled pair, `p = g*a` and `Q = g*b` with `g >= 1`, then
`max(|a|, b) <= max(|p|, Q)`.  The two equations `p = g*a`, `Q = g*b` are consequences of
"a/b is p/Q in lowest terms" over the integers (with `g = gcd(|p|, Q)`), but they are NOT
among the micro-implication's antecedents and deriving them is the integer step this program
does not perform.  The theorem below is therefore an honest conditional core, not a proof of
g1626.  The missing step is written out in the companion `.md`; it is a hand (reading) step
and is not claimed as checked.

JOINS MADE BY READING: the integer lemma "a/b = p/Q in lowest terms with b > 0, Q >= 1 and
g = gcd(|p|, Q) gives p = g*a and Q = g*b" (equivalently |a| = |p|/g and b = Q/g).  It is
stated and argued in the `.md`, but no program checks it.  No source is used as a proof step,
no float is used, no definite integral (A06), no trigonometry (A15), and no wave-integral
composition.  No `sorry`.
"""

from chemlean import *

# The reduced pair a/b, the given pair p/Q, and the reduction factor g = gcd(|p|, Q).
# Q >= 1 and g >= 1 are their stated lower bounds; they are given in each theorem that needs
# them, so case g = 1 (a pair already in lowest terms) is covered.  Nothing says a, b, p or Q
# is an integer: that is exactly the part of the claim chemlean cannot state.
a = unknown("a")
b = unknown("b")
p = unknown("p")
Q = unknown("Q")
g = unknown("g")


@theorem
def the_scaled_numerator_bounds_the_reduced_one():
    """p = g*a with g >= 1 gives |a| <= |p|.

    |p| = |g*a| = g*|a| and g >= 1, so |a| <= g*|a| = |p|.  This is the first half of the
    stated step once the integer reduction has supplied p = g*a.
    """
    with given(g >= 1, p == g * a):
        return show(abs(a) <= abs(p))


@theorem
def the_scaled_denominator_bounds_the_reduced_one():
    """Q = g*b with g >= 1 and b > 0 gives b <= Q.

    Q = g*b and g >= 1 give b <= g*b = Q.  This is the second half of the stated step once
    the integer reduction has supplied Q = g*b.
    """
    with given(g >= 1, Q == g * b, b > 0):  # noqa: SIM300 (as stated)
        return show(b <= Q)


@theorem
def the_algebraic_core_after_the_gcd_reduction():
    """p = g*a, Q = g*b, b > 0, Q >= 1, g >= 1  ==>  max(|a|, b) <= max(|p|, Q).

    This is the algebraic core of the stated single step, conditional on the reduction's
    output.  Each argument of the left maximum is at most the matching argument of the right:
    |a| <= |p| and b <= Q by the two lemmas above.  Therefore the maximum on the left is at
    most the maximum on the right.  Every real case of this conditional statement is covered;
    this is NOT the micro-implication g1626, whose integer hypotheses are absent here.
    """
    with given(g >= 1, p == g * a, Q == g * b, b > 0, Q >= 1):  # noqa: SIM300 (as stated)
        return show(max(abs(a), b) <= max(abs(p), Q))


# --- One exact instance of the conditional core (non-vacuity, not a different claim) ----------


# a = -3, b = 2, g = 5 gives p = g*a = -15 and Q = g*b = 10; max(|a|, b) = 3 <= 15 = max(|p|, Q).
@theorem
def an_exact_instance_meets_the_conditional_hypotheses_and_conclusion():
    """a = -3, b = 2, g = 5, p = -15, Q = 10: the conditional hypotheses and conclusion hold.

    Exact whole numbers only; this is non-vacuity evidence for the conditional core, not a
    proof of the integer obligation and not a weakening of it.
    """
    a0, b0, g0, p0, q0 = -3, 2, 5, -15, 10
    return (
        p0 == g0 * a0
        and q0 == g0 * b0
        and b0 > 0
        and q0 >= 1
        and g0 >= 1
        and max(abs(a0), b0) <= max(abs(p0), q0)
    )
