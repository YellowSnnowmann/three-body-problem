"""Leaf m2-g1232: the entry-speed square.

Canonical micro-obligation g1232, consumer S2CT-05 under child `s2-compact-tail-omega-limit`
under parent S2 (the infinite compact tail and its omega-limit set).

Exact hypotheses: q > 0;   a = (3/4)*q*M;   b = q^2.
Exact conclusion: a^2 = (9/16)*b*M^2.
Single step: square the equation for a and substitute b = q^2 (entry-speed square).

JOINS MADE BY READING: none.  The one step is exact polynomial arithmetic over the free
reals q, a, b, M: square a = (3/4) q M, then replace q^2 by b.  No cited source, no other
leaf, no A06 (definite integral), no A15 (trigonometry), no wave-integral composition, no
float, no hand join.  No `sorry`.  The positivity hypothesis q > 0 is carried as a given,
exactly as stated, although this algebraic identity does not consume it.
"""

from chemlean import *


@theorem
def square_of_the_entry_equation():
    """a = (3/4) q M  ==>  a^2 = (9/16) q^2 M^2.

    Square both sides: the left is a^2; the right is ((3/4) q M)^2 = (9/16) q^2 M^2,
    because (3/4)^2 = 9/16.  Exact rational arithmetic.
    """
    q, a, M = (unknown(name) for name in ("q", "a", "M"))
    with given(a == (3 * q * M) / 4):
        return show(a**2 == (9 * q**2 * M**2) / 16)


@theorem
def entry_speed_square_general():
    """q > 0, a = (3/4) q M, b = q^2  ==>  a^2 = (9/16) b M^2.

    Square the equation for a to get a^2 = (9/16) q^2 M^2, then substitute b = q^2.
    These are exactly the three antecedents of the micro-implication.
    """
    q, a, b, M = (unknown(name) for name in ("q", "a", "b", "M"))
    with given(q > 0, a == (3 * q * M) / 4, b == q**2):
        return show(
            a**2 == (9 * b * M**2) / 16,
            using=[square_of_the_entry_equation()],
        )
