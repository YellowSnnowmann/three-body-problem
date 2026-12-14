"""Micro-obligation g2499, ledger row H42R-10 for consumer child h42-exact-reduced-return.

The exact claim (m1-extract-h42-exact-reduced-return.md, obligation H42R-10):

    H: s, h in R^3;  abs(s) > 0;  abs(h) > 0;  s not parallel to h.
    C: abs(s)^2 abs(h)^2 - (s.h)^2 > 0.
    Step: the Lagrange identity
        abs(s)^2 abs(h)^2 - (s.h)^2 = sum_{i<j} (s_i h_j - s_j h_i)^2,
    and not-parallel makes one square nonzero.

How the claim is carried.  chemlean has no vector type, so a vector in R^3 is carried by its
three components in the standard basis, and the dot product is the sum of componentwise
products.  With s = (s1, s2, s3) and h = (h1, h2, h3):

    s.s   = s1^2 + s2^2 + s3^2
    h.h   = h1^2 + h2^2 + h3^2
    s.h   = s1 h1 + s2 h2 + s3 h3
    c12   = s1 h2 - s2 h1
    c13   = s1 h3 - s3 h1
    c23   = s2 h3 - s3 h2

The length abs(s) is carried by a name abss that is above zero, with

    abss * abss = s.s,

and likewise absh * absh = h.h.  For a positive length this is exactly what abs(s) means: it
is the non-negative square root of s.s, so the positive abss with abss^2 = s.s is abs(s).
The square relation is the definition of the length, not an extra hypothesis and not a
weakening; with no vector type it is the only way a length can be stated without a square
root or a float.  The positivity abss > 0 is the antecedent abs(s) > 0, and likewise absh.

The vector s x h has components (c23, -c13, c12).  Two vectors in R^3 are parallel exactly when
their cross product is zero, so "s not parallel to h" is exactly "not all of c12, c13, c23 are
zero".  That disjunction is proved by its three cases, one theorem for each c_ij nonzero.  The
three cases are exhaustive and the one remaining case, all three zero, is the parallel case
that the antecedent rules out, so no case of the micro-implication is dropped.

JOINS MADE BY READING (no program here checks them):

  * that abs(s) is carried by a positive name whose square is s.s (the definition of length);
  * that two vectors in R^3 are parallel exactly when their cross product is zero, so that
    "s not parallel to h" is the disjunction c12 != 0 or c13 != 0 or c23 != 0.

Both are readings of what the geometric words mean in components.  Neither is an analytic or
sourced theorem, and nothing analytic rests on them.  The one algebraic step, the Lagrange
identity, is proved by the program for every value of the six components, and the positivity on
each case is proved from the nonzero component.  There is no hand join beyond the two encoding
readings named above, no cited source, no float, no A06, no A15, no wave-integral or other
composition, no hidden desired conclusion among the givens, and no `sorry`.
"""

from chemlean import *

# The three components of s and of h in R^3.  "s, h in R^3" puts no sign or size condition on
# them; the only hypotheses about the vectors are the lengths below and the case of
# non-parallelism taken in each theorem.
s1 = unknown("s1")
s2 = unknown("s2")
s3 = unknown("s3")
h1 = unknown("h1")
h2 = unknown("h2")
h3 = unknown("h3")

# The squared lengths and the dot product, written out in components.
ss = s1 * s1 + s2 * s2 + s3 * s3
hh = h1 * h1 + h2 * h2 + h3 * h3
dot = s1 * h1 + s2 * h2 + s3 * h3

# The three components of s x h, in the order (c12, c13, c23).
c12 = s1 * h2 - s2 * h1
c13 = s1 * h3 - s3 * h1
c23 = s2 * h3 - s3 * h2

# abs(s) and abs(h): positive names whose squares are the squared lengths.  The positivity is
# the antecedent abs(s) > 0 and abs(h) > 0; the square relation is the definition of length.
abss = unknown("abss", above=0)
absh = unknown("absh", above=0)


@theorem
def the_lagrange_identity():
    """The Lagrange identity, for every s, h in R^3:

        (s.s) (h.h) - (s.h)^2 = c12^2 + c13^2 + c23^2.

    Both sides are written out in components.  Expanding and collecting, the left side is
    s1^2 h2^2 + s1^2 h3^2 + s2^2 h1^2 + s2^2 h3^2 + s3^2 h1^2 + s3^2 h2^2
        - 2 s1 s2 h1 h2 - 2 s1 s3 h1 h3 - 2 s2 s3 h2 h3,
    which is exactly c12^2 + c13^2 + c23^2 expanded and collected.  No hypothesis is used;
    the identity holds for every value of the six components.
    """
    return show(ss * hh - dot * dot == c12 * c12 + c13 * c13 + c23 * c23)


# The three cases of "s not parallel to h".  The cross product s x h is
# (c23, -c13, c12), so s and h are parallel exactly when the first two lines of each theorem's
# hypothesis fail for all three components at once.  Each theorem takes one nonzero component,
# which is one case of the antecedent; together the three cases are every non-parallel pair.


@theorem
def g2499_c12_case():
    """H42R-10 when s1 h2 - s2 h1 is nonzero.

    Hypotheses: the components are arbitrary reals; abs(s) > 0 and abs(h) > 0, carried as
    abss > 0, absh > 0 with abss^2 = s.s and absh^2 = h.h; and c12 != 0.  The conclusion is

        abss^2 absh^2 - (s.h)^2 > 0.

    The Lagrange identity gives abss^2 absh^2 - (s.h)^2 = c12^2 + c13^2 + c23^2.  A nonzero
    c12 has a positive square, the other two squares are not below zero, and the whole sum is
    above zero.  Every choice of components with c12 nonzero is covered.
    """
    with given(abss * abss == ss, absh * absh == hh, c12 != 0):
        return show(abss * abss * absh * absh - dot * dot > 0, using=[the_lagrange_identity])


@theorem
def g2499_c13_case():
    """H42R-10 when s1 h3 - s3 h1 is nonzero, otherwise as the c12 case."""
    with given(abss * abss == ss, absh * absh == hh, c13 != 0):
        return show(abss * abss * absh * absh - dot * dot > 0, using=[the_lagrange_identity])


@theorem
def g2499_c23_case():
    """H42R-10 when s2 h3 - s3 h2 is nonzero, otherwise as the c12 case."""
    with given(abss * abss == ss, absh * absh == hh, c23 != 0):
        return show(abss * abss * absh * absh - dot * dot > 0, using=[the_lagrange_identity])
