"""Micro-obligation g3138, serving consumer H21R-09 (the conic factor of node C08).

Canonical micro-obligation g3138, serving consumer H21R-09 of the H21 extraction in
`three_bodies/leaves/m1-extract-h21-return-map-differentiated.md` (row
"H21R-09. The conic factor is bounded below").

Exact hypotheses:
    a > 0;  x^2 + y^2 = 1;  bx^2 + by^2 <= a^2;  W = 1 + bx x + by y  (W is a definition).
Exact conclusion:
    W >= 1 - a.
Single step:
    Cauchy-Schwarz in the plane: |bx x + by y| <= sqrt(bx^2 + by^2) sqrt(x^2 + y^2) <= a,
    so bx x + by y >= -a, hence W = 1 + bx x + by y >= 1 - a.

Read as the row it serves.  (x, y) is a unit vector and (bx, by) a plane vector of length at
most a; W is the value at that unit vector of the conic factor 1 + bx X + by Y.  The claim is
that the conic factor is at least 1 - a on the unit circle.  This file proves only that one
plane inequality; it does not prove that the conic is an ellipse, that |A| lies in the band, or
anything dynamical.

What this program checks, exactly, under the stated assumptions:
  * `the_plane_cauchy_schwarz_bound`: under a > 0, x^2 + y^2 = 1 and bx^2 + by^2 <= a^2 it
    shows bx x + by y >= -a.  This is the Cauchy-Schwarz half, stated on its own.
  * `g3138`: under exactly those three antecedents it shows 1 + bx x + by y >= 1 - a.  This is
    the literal micro-implication, with W written out by its definition.
  * `an_exact_instance_satisfies_the_hypotheses_and_conclusion`: one exact rational instance
    meeting every antecedent and the conclusion.

What this program does NOT claim:
  * It does not prove C08, that |A| lies strictly inside (0, 1), or any dynamical fact of the
    return map.  It is the one plane inequality the consumer H21R-09 takes.
  * No `sorry`, no hand join, no cited source, no A06 or A15 route, no wave-integral
    composition, no float, and no hidden desired conclusion in the givens.  The antecedents are
    exactly the three inequalities/equalities above plus the definition of W; the conclusion is
    not among them.

Joins by reading: none beyond the statement of the micro-obligation.  The names a, x, y, bx, by
are the symbols of the H21R-09 row, and W is the row's conic factor.  The algebra holds for
any real values of them.
"""

from fractions import Fraction as Q

from chemlean import *

_a = unknown("a")
_x = unknown("x")
_y = unknown("y")
_bx = unknown("bx")
_by = unknown("by")


# --- The Cauchy-Schwarz half, on its own --------------------------------------------------------


@theorem
def the_plane_cauchy_schwarz_bound():
    """a > 0, x^2 + y^2 = 1, bx^2 + by^2 <= a^2  ==>  bx x + by y >= -a.

    Cauchy-Schwarz in the plane gives |bx x + by y| <= sqrt(bx^2 + by^2) sqrt(x^2 + y^2).
    Because x^2 + y^2 = 1 the second root is 1, and because bx^2 + by^2 <= a^2 and a > 0 the
    first is at most a.  So the product is at most a, and bx x + by y is at least -a.
    """
    with given(_a > 0, _x**2 + _y**2 == 1, _bx**2 + _by**2 <= _a**2):
        return show(_bx * _x + _by * _y >= -_a)


# --- The micro-implication ----------------------------------------------------------------------


@theorem
def g3138():
    """a > 0, x^2 + y^2 = 1, bx^2 + by^2 <= a^2  ==>  1 + bx x + by y >= 1 - a.

    The same Cauchy-Schwarz bound gives bx x + by y >= -a.  Adding 1 to both sides gives
    1 + bx x + by y >= 1 - a, which is W >= 1 - a with W = 1 + bx x + by y.  These are exactly
    the antecedents and the conclusion of g3138.
    """
    with given(_a > 0, _x**2 + _y**2 == 1, _bx**2 + _by**2 <= _a**2):
        return show(1 + _bx * _x + _by * _y >= 1 - _a)


# --- Non-vacuity: an exact rational instance of the hypotheses and the conclusion ---------------

A0, X0, Y0, BX0, BY0, W0 = Q(1, 2), Q(3, 5), Q(4, 5), Q(1, 2), Q(0), Q(13, 10)


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """a = 1/2, x = 3/5, y = 4/5, bx = 1/2, by = 0, W = 13/10: the antecedents hold, and
    W = 13/10 >= 1/2 = 1 - a."""
    return (
        A0 > 0
        and X0**2 + Y0**2 == 1
        and BX0**2 + BY0**2 <= A0**2
        and W0 == 1 + BX0 * X0 + BY0 * Y0
        and W0 >= 1 - A0
    )


@main
def show_it():
    print("g3138 checked")
