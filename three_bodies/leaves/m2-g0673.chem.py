"""Micro-obligation g0673 for consumers H4-41 and H42R-09 (see m2-g0673.md).

The exact claim:

    H: s, h in R^3;  L = s + rho h.
    C: abs(s x L)^2 = rho^2 (abs(s)^2 abs(h)^2 - (s.h)^2).
    Step: expand in components; the s x s terms vanish.

How the claim is carried.  chemlean has no vector type, so a vector in R^3 is carried by its
three components in the standard basis, and a scalar such as rho by one real.  The squared
length abs(v)^2 is the sum of the squares of the components, and the dot product s.h is the
sum of the componentwise products:

    abs(v)^2 = v1^2 + v2^2 + v3^2,
    s.h      = s1 h1 + s2 h2 + s3 h3,
    (s x L)1 = s2 L3 - s3 L2,   (s x L)2 = s3 L1 - s1 L3,   (s x L)3 = s1 L2 - s2 L1.

The antecedent L = s + rho h is the definition of the components of L:

    L1 = s1 + rho h1,   L2 = s2 + rho h2,   L3 = s3 + rho h3.

It is a reading of notation, not a free-standing equation relating two unrelated vectors:
there is no other vector L in the claim.  The antecedents of the micro-implication are
therefore exactly "seven reals s1,s2,s3,h1,h2,h3,rho", with L fixed by them; nothing else is
assumed.  In particular the desired conclusion is not among the givens, and no inequality,
positivity or non-parallelism hypothesis is added.

JOINS MADE BY READING: none.  Every step is exact rational algebra on the unknowns below:
the vanishing of s x s in components, the splitting of s x (s + rho h), and the three-
dimensional Lagrange identity.  No source is used, no float is used, there is no definite
integral (A06), no trigonometry (A15), no wave-integral or other composition, and no `sorry`.
"""

from chemlean import *


@theorem
def the_cross_product_of_a_vector_with_itself_vanishes():
    """a x a = 0 in R^3, component by component.

    The first component is a2 a3 - a3 a2 = 0, the second a3 a1 - a1 a3 = 0, the third
    a1 a2 - a2 a1 = 0.  This is the `s x s` that the split below drops.
    """
    a1, a2, a3 = (unknown(n) for n in ("a1", "a2", "a3"))
    return (
        show(a2 * a3 - a3 * a2 == 0)
        and show(a3 * a1 - a1 * a3 == 0)
        and show(a1 * a2 - a2 * a1 == 0)
    )


@theorem
def the_cross_product_with_a_scaled_sum_splits():
    """s x (s + rho h) = rho (s x h), component by component.

    With L = s + rho h:
        (s x L)1 = s2 (s3 + rho h3) - s3 (s2 + rho h2) = rho (s2 h3 - s3 h2),
    because the s2 s3 and s3 s2 terms cancel; the same cancellation gives components 2 and 3.
    These are the `s x s` terms vanishing.
    """
    s1, s2, s3, h1, h2, h3, rho = (unknown(n) for n in ("s1", "s2", "s3", "h1", "h2", "h3", "rho"))
    L1, L2, L3 = s1 + rho * h1, s2 + rho * h2, s3 + rho * h3
    return (
        show(s2 * L3 - s3 * L2 == rho * (s2 * h3 - s3 * h2))
        and show(s3 * L1 - s1 * L3 == rho * (s3 * h1 - s1 * h3))
        and show(s1 * L2 - s2 * L1 == rho * (s1 * h2 - s2 * h1))
    )


@theorem
def the_lagrange_identity_in_three_dimensions():
    """abs(p x q)^2 = abs(p)^2 abs(q)^2 - (p.q)^2 for p, q in R^3.

    Expand the cross product in components.  The left side is

        (p2 q3 - p3 q2)^2 + (p3 q1 - p1 q3)^2 + (p1 q2 - p2 q1)^2,

    and it equals (p1^2 + p2^2 + p3^2)(q1^2 + q2^2 + q3^2) - (p1 q1 + p2 q2 + p3 q3)^2.
    A polynomial identity in the six components.
    """
    p1, p2, p3, q1, q2, q3 = (unknown(n) for n in ("p1", "p2", "p3", "q1", "q2", "q3"))
    x1, x2, x3 = p2 * q3 - p3 * q2, p3 * q1 - p1 * q3, p1 * q2 - p2 * q1
    pp = p1 * p1 + p2 * p2 + p3 * p3
    qq = q1 * q1 + q2 * q2 + q3 * q3
    pq = p1 * q1 + p2 * q2 + p3 * q3
    return show(x1 * x1 + x2 * x2 + x3 * x3 == pp * qq - pq * pq)


@theorem
def spin_leaves_the_axis_only_with_the_outer_orbit():
    """g0673, exactly: abs(s x L)^2 = rho^2 (abs(s)^2 abs(h)^2 - (s.h)^2) for L = s + rho h.

    Expand in components.  By `the_cross_product_with_a_scaled_sum_splits`,
    s x L = rho (s x h) component by component; squaring multiplies by rho^2.  Then
    `the_lagrange_identity_in_three_dimensions` gives abs(s x h)^2 = abs(s)^2 abs(h)^2 -
    (s.h)^2.  The program carries out the same expansion directly: the x1, x2, x3 below are
    the components of s x L with L = s + rho h, so the s x s terms are already cancelled in
    the polynomial the search checks.
    """
    s1, s2, s3, h1, h2, h3, rho = (unknown(n) for n in ("s1", "s2", "s3", "h1", "h2", "h3", "rho"))
    L1, L2, L3 = s1 + rho * h1, s2 + rho * h2, s3 + rho * h3
    x1, x2, x3 = s2 * L3 - s3 * L2, s3 * L1 - s1 * L3, s1 * L2 - s2 * L1
    ss = s1 * s1 + s2 * s2 + s3 * s3
    hh = h1 * h1 + h2 * h2 + h3 * h3
    sh = s1 * h1 + s2 * h2 + s3 * h3
    return show(x1 * x1 + x2 * x2 + x3 * x3 == rho * rho * (ss * hh - sh * sh))
