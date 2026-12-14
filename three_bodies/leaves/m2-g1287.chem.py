"""Micro-obligation g1287 for consumer H21R-08 (child h21-return-map-differentiated,
note 183 section 6, the band bounds on |A|^2).

Exact hypotheses: b0 > 0, b0 <= beta, beta <= b1, k > 0, 0 <= d < 1,
2 b1 (1+d) < k, eta2 <= 1+d, eta2 >= 1-d;  e2 = 1 - 2 beta eta2/k.
Exact conclusion: e2 >= 1 - 2 b1 (1+d)/k, 1 - 2 b1 (1+d)/k > 0,
e2 <= 1 - 2 b0 (1-d)/k, 1 - 2 b0 (1-d)/k < 1.

Single step: from 0 < beta <= b1 and eta2 <= 1+d bound beta eta2 <= b1(1+d); from
beta >= b0 and eta2 >= 1-d >= 0 bound beta eta2 >= b0(1-d); compare using
2 b1(1+d) < k and b0(1-d) > 0.

The product bounds.  beta > 0 because beta >= b0 > 0, and eta2 >= 1-d > 0 because
d < 1, so both factors of beta eta2 are nonnegative.  With beta <= b1 and
eta2 <= 1+d, and b1 > 0, 1+d > 0, multiplying the two order facts gives
beta eta2 <= b1(1+d).  With beta >= b0 and eta2 >= 1-d, and b0 > 0, 1-d > 0, it
gives beta eta2 >= b0(1-d).

The four sides.  e2 = 1 - 2 beta eta2/k.  Dividing beta eta2 <= b1(1+d) by
k > 0 and multiplying by -2 reverses the order, so e2 >= 1 - 2 b1(1+d)/k.  The
same division of 2 b1(1+d) < k gives 2 b1(1+d)/k < 1, so 1 - 2 b1(1+d)/k > 0.
Dividing beta eta2 >= b0(1-d) by k > 0 and multiplying by -2 gives
e2 <= 1 - 2 b0(1-d)/k.  And b0(1-d)/k > 0 because b0 > 0, 1-d > 0, k > 0, so
1 - 2 b0(1-d)/k < 1.

What this program checks, exactly, under the hypotheses above:
  * the two product bounds beta eta2 <= b1(1+d) and beta eta2 >= b0(1-d);
  * the four sides of the micro-obligation.
Every step is exact real arithmetic decided by chemlean's polynomial order rule;
no float is used.  Nothing divides except by k, which is given > 0.

What this program does NOT claim:
  * No dynamical or analytic step of the consumer (the normal form, the return
    map, or the band construction).  H21R-08 is used inside
    band_gives_eccentricity_strictly_inside_zero_one; that use is the
    consumer's own row, not this leaf.
  * No `sorry`, no hand join, no cited source, no A06 (definite integral), no
    A15 (trigonometry), no composition with another leaf, and no float.
  * The antecedents are exactly the eight listed; `e2` is a definition, and no
    `given` carries any part of the conclusion.

Joins made by reading: none.  The claim is the scalar algebra of seven real
unknowns.  There is one case: the hypotheses force 0 < beta, 0 < eta2 and
k > 0, so no sign split is dropped.
"""

from chemlean import *


@theorem
def beta_eta2_upper():
    """With 0 < b0 <= beta <= b1, 0 <= d < 1 and 1-d <= eta2 <= 1+d, beta eta2 <= b1(1+d).

    beta is nonnegative because it is at least b0 > 0, and eta2 is nonnegative
    because it is at least 1-d > 0.  Both b1 and 1+d are positive, so the two
    order facts beta <= b1 and eta2 <= 1+d multiply.  This is the upper-bound
    half of the single step.
    """
    b0, beta, b1, d, eta2 = (
        unknown("b0"),
        unknown("beta"),
        unknown("b1"),
        unknown("d"),
        unknown("eta2"),
    )
    with given(
        b0 > 0,
        b0 <= beta,
        beta <= b1,
        d >= 0,
        d < 1,
        eta2 <= 1 + d,
        eta2 >= 1 - d,
    ):
        return show(beta * eta2 <= b1 * (1 + d))


@theorem
def beta_eta2_lower():
    """With 0 < b0 <= beta, 0 <= d < 1 and eta2 >= 1-d, beta eta2 >= b0(1-d).

    beta is nonnegative because it is at least b0 > 0, and eta2 is nonnegative
    because it is at least 1-d > 0.  Both b0 and 1-d are positive, so the two
    order facts beta >= b0 and eta2 >= 1-d multiply.  This is the lower-bound
    half of the single step.
    """
    b0, beta, d, eta2 = unknown("b0"), unknown("beta"), unknown("d"), unknown("eta2")
    with given(
        b0 > 0,
        b0 <= beta,
        d >= 0,
        d < 1,
        eta2 >= 1 - d,
    ):
        return show(beta * eta2 >= b0 * (1 - d))


@theorem
def g1287():
    """H21R-08: with the eight hypotheses and e2 = 1 - 2 beta eta2/k,
    e2 >= 1 - 2 b1(1+d)/k > 0 and e2 <= 1 - 2 b0(1-d)/k < 1.

    Divide the two product bounds by k > 0, multiply by -2, and add 1.  The
    first gives e2 >= 1 - 2 b1(1+d)/k, the second e2 <= 1 - 2 b0(1-d)/k.
    Since 2 b1(1+d) < k, its quotient by k is below 1, so the lower end is
    positive; since b0(1-d) > 0, its quotient by k is positive, so the upper
    end is below 1.  The antecedents are exactly the micro-obligation's.
    """
    b0, beta, b1, k, d, eta2 = (
        unknown("b0"),
        unknown("beta"),
        unknown("b1"),
        unknown("k"),
        unknown("d"),
        unknown("eta2"),
    )
    with given(
        b0 > 0,
        b0 <= beta,
        beta <= b1,
        k > 0,
        d >= 0,
        d < 1,
        2 * b1 * (1 + d) < k,
        eta2 <= 1 + d,
        eta2 >= 1 - d,
        example=[b0 == 1, beta == 1, b1 == 1, k == 10, d == 0, eta2 == 1],
    ):
        e2 = 1 - 2 * beta * eta2 / k
        return (
            show(e2 >= 1 - 2 * b1 * (1 + d) / k, using=[beta_eta2_upper()])
            and show(1 - 2 * b1 * (1 + d) / k > 0)
            and show(e2 <= 1 - 2 * b0 * (1 - d) / k, using=[beta_eta2_lower()])
            and show(1 - 2 * b0 * (1 - d) / k < 1)
        )
