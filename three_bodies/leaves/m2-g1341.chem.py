"""Leaf m2-g1341: rational L = x w - y u makes L^2 < c a decided rational comparison.

Source obligation: canonical micro-obligation g1341, consumer A7E-13 under child
a7-section-propagation.  Ledger entry: undefined in the task.  The row itself is A7E-13 in
three_bodies/leaves/m1-extract-a7-section-propagation.md (section C4), which was read.

Exact hypotheses:
  x, y, u, w, c rational;  L = x*w - y*u.
Exact conclusion:
  L^2 < c is a rational comparison and is decided.
Single step: substitute the rationals, compute L in Q, square it and compare with c in Q.

Encoding of "rational".  A rational number is a quotient n/d of two integers with d != 0.
We take d > 0 (flipping both signs if needed).  The five rationals are carried by integer
representatives

    x = a/b,  y = d/e,  u = f/g,  w = h/i,  c = j/k,   b, e, g, i, k > 0.

The five positive denominators are part of being a rational representation, not extra
antecedents.  The program proves each claim for every real value of the representatives with
those denominators positive.  That includes every integer representative, hence every rational
choice of x, y, u, w, c, so no rational case is left out.

What is checked.
  * The common denominator D = b i e g is positive, so L is the fraction N/D with
    N = a h e g - d f b i.
  * L^2 is the fraction N^2/D^2, so L^2 is rational.
  * The exact test is the sign of k N^2 - j D^2 (an integer expression for integer
    representatives).  It is the truth value of L^2 < c:
      - if k N^2 < j D^2 then L^2 < c;
      - if k N^2 >= j D^2 then L^2 >= c, so L^2 < c is false.
    Both branches are proved in chemlean.  The main theorem g1341 assumes neither; it branches
    on the exact test and proves the truth in each branch, so the comparison is decided.
  * Concrete exact instances decide both outcomes.

Joins made by reading (no program checks them): none of mathematical content.  The
identification of a rational with a pair of integers over a positive denominator is the
definition of rational.  Comparing the exact integers k N^2 and j D^2 is the primitive total
order of exact arithmetic.  No source is cited, no other leaf is composed, no float is used,
and no A06 or A15 step enters.
"""

from fractions import Fraction as Q

from chemlean import *

# The five representatives.  a, d, f, h, j are integer numerators in the intended reading;
# b, e, g, i, k are positive integer denominators (positivity is given below, not assumed here).
a = unknown("a")
b = unknown("b")
d = unknown("d")
e = unknown("e")
f = unknown("f")
g = unknown("g")
h = unknown("h")
i = unknown("i")
j = unknown("j")
k = unknown("k")


def numerator(a, b, d, e, f, g, h, i):
    """N = a h e g - d f b i: the numerator of L over the common denominator D."""
    return a * h * e * g - d * f * b * i


def denominator(b, e, g, i):
    """D = b i e g: the common denominator of L."""
    return b * i * e * g


def l_of(a, b, d, e, f, g, h, i):
    """L = x w - y u at x = a/b, y = d/e, u = f/g, w = h/i."""
    x = a / b
    y = d / e
    u = f / g
    w = h / i
    return x * w - y * u


def decides_less(a, b, d, e, f, g, h, i, j, k):
    """The exact test: k N^2 < j D^2.  A bool on concrete integers, a Claim on unknowns."""
    N = numerator(a, b, d, e, f, g, h, i)
    D = denominator(b, e, g, i)
    return k * N**2 < j * D**2


# --- 1. L and L^2 are rational ----------------------------------------------------------------


@theorem
def the_common_denominator_is_positive():
    """b, e, g, i > 0 give D = b i e g > 0, the denominator of the fraction N/D."""
    with given(b > 0, e > 0, g > 0, i > 0):
        return show(denominator(b, e, g, i) > 0)


@theorem
def l_is_the_fraction_n_over_d():
    """L = N / D with D = b i e g > 0, so L is rational."""
    with given(b > 0, e > 0, g > 0, i > 0):
        N = numerator(a, b, d, e, f, g, h, i)
        D = denominator(b, e, g, i)
        return show(l_of(a, b, d, e, f, g, h, i) == N / D)


@theorem
def the_square_is_a_fraction():
    """L^2 = N^2 / D^2 with D^2 > 0, so L^2 is rational."""
    with given(b > 0, e > 0, g > 0, i > 0):
        N = numerator(a, b, d, e, f, g, h, i)
        D = denominator(b, e, g, i)
        return show(l_of(a, b, d, e, f, g, h, i) ** 2 == N**2 / D**2)


# --- 2. The exact test decides the comparison -------------------------------------------------


@theorem
def the_cross_multiplier_is_positive():
    """k > 0 and D > 0 make k D^2 > 0, the sign that licenses clearing the denominators."""
    with given(b > 0, e > 0, g > 0, i > 0, k > 0):
        D = denominator(b, e, g, i)
        return show(k * D**2 > 0)


@theorem
def the_test_is_right_when_it_says_less():
    """If k N^2 < j D^2 then L^2 < c at c = j/k, k > 0.  This is the true branch of the test."""
    with (
        given(b > 0, e > 0, g > 0, i > 0, k > 0),
        given(decides_less(a, b, d, e, f, g, h, i, j, k)),
    ):
        L = l_of(a, b, d, e, f, g, h, i)
        c = j / k
        return show(c > L**2)


@theorem
def the_test_is_right_when_it_says_not_less():
    """If k N^2 >= j D^2 then L^2 >= c, so L^2 < c is false.  This is the other branch."""
    N = numerator(a, b, d, e, f, g, h, i)
    D = denominator(b, e, g, i)
    with given(b > 0, e > 0, g > 0, i > 0, k > 0), given(k * N**2 >= j * D**2):
        L = l_of(a, b, d, e, f, g, h, i)
        c = j / k
        return show(c <= L**2)


@theorem
def g1341():
    """Rational x, y, u, w, c; L = x w - y u.  Then L^2 < c is rational and decided.

    The only antecedents are the five positive denominators (the rational representation).
    The single exact test k N^2 < j D^2 is branched on; both branches are proved, and they
    exhaust the total order on the two exact numbers k N^2 and j D^2.  Nothing about the
    outcome of the comparison is assumed in advance.
    """
    with given(b > 0, e > 0, g > 0, i > 0, k > 0):
        L = l_of(a, b, d, e, f, g, h, i)
        c = j / k
        if decides_less(a, b, d, e, f, g, h, i, j, k):
            return show(c > L**2)
        return show(c <= L**2)


# --- 3. Exact instances of both outcomes ------------------------------------------------------

# x = 1/2, y = 1/3, u = 1/4, w = 1/5:  L = 1/10 - 1/12 = 1/60,  L^2 = 1/3600.
# c = 1/1000: 1/3600 < 1/1000.   c = 1/10000: 1/3600 > 1/10000.
X0, Y0, U0, W0 = Q(1, 2), Q(1, 3), Q(1, 4), Q(1, 5)
L0 = X0 * W0 - Y0 * U0


@theorem
def an_exact_instance_decides_less():
    """x = 1/2, y = 1/3, u = 1/4, w = 1/5, c = 1/1000: L = 1/60, L^2 = 1/3600 < 1/1000."""
    c0 = Q(1, 1000)
    expected_l = Q(1, 60)
    expected_square = Q(1, 3600)
    return expected_l == L0 and expected_square == L0**2 and c0 > L0**2


@theorem
def an_exact_instance_decides_not_less():
    """The same x, y, u, w with c = 1/10000: L^2 = 1/3600 > 1/10000, so the test says false."""
    c0 = Q(1, 10000)
    expected_l = Q(1, 60)
    return expected_l == L0 and not (c0 > L0**2) and c0 <= L0**2


@theorem
def the_integer_test_gives_the_same_two_answers():
    """The exact test on the two instances: 4000 < 14400 and 40000 >= 14400.

    Representatives a = 1, b = 2, d = 1, e = 3, f = 1, g = 4, h = 1, i = 5 give N = 2, D = 120.
    """
    N0, D0 = 2, 120
    return (
        N0 == 1 * 1 * 3 * 4 - 1 * 1 * 2 * 5
        and D0 == 2 * 5 * 3 * 4
        and 1000 * N0**2 < 1 * D0**2
        and 10000 * N0**2 >= 1 * D0**2
    )
