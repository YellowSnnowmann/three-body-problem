"""h5-mech-k4-ss-02: the k4 between-section ripple amplitude bound, exact.

Obligation, from section 2 (the "between the sections" part) of
h4-k4-cnew-exact-section-ripple and (3.4) of r3-k4-cnew-section-shift.  For reals
c >= 0 and x^2 + y^2 = 1, with

    A0' = -2 (1 + c^2) x y,    B0' = 2 c (y^2 - x^2),

the amplitude of the section ripple between the sections is bounded by

    sqrt(A0'^2 + B0'^2) <= 1 + c^2 <= (1 + c)^2,        (the obligation)

and, squared, A0'^2 + B0'^2 <= (1 + c)^4.  The task states the two squares with the
opposite signs, (2 (1 + c^2) x y)^2 + (2 c (x^2 - y^2))^2; both terms are negated,
so the squares, and the obligation, are the same numbers.

What the program checks, in exact rational arithmetic in the unknowns c, x, y:

  1. `the_squared_amplitude_identity`: on x^2 + y^2 = 1,
         A0'^2 + B0'^2 = 4 [ c^2 + x^2 y^2 (1 - c^2)^2 ].
     This is the exact form of the amplitude in the source (its section 9), restated
     here for the signed A0', B0' above.
  2. `the_squared_amplitude_is_at_most_one_plus_c_squared_squared`:
         A0'^2 + B0'^2 <= (1 + c^2)^2.
     The proof certificate is the square (1 - c^2)^2 (x^2 - y^2)^2: since
     (x^2 - y^2)^2 = 1 - 4 x^2 y^2, adding it to A0'^2 + B0'^2 gives (1 + c^2)^2.
  3. `the_amplitude_is_at_most_one_plus_c_squared`:
         sqrt(A0'^2 + B0'^2) <= 1 + c^2.
     The prover checks the sqrt comparison with its root rule: from rest >= 0 and
     rest^2 >= part^2 it gives rest >= |part|.
  4. `one_plus_c_squared_is_at_most_its_square`: 1 + c^2 <= (1 + c)^2, from c >= 0.
  5. `the_squared_amplitude_is_at_most_the_quartic`:
         A0'^2 + B0'^2 <= (1 + c)^4, the squared form of the obligation.
  6. `the_amplitude_is_at_most_the_square`:
         sqrt(A0'^2 + B0'^2) <= (1 + c)^2, the obligation itself.

Joins made by reading: none.  The two hypotheses `c >= 0` and `x^2 + y^2 = 1` are the
task's existing dependencies and are the only inputs.  The sqrt extraction is not a
hand join: `show` checks it with the prover's root rule.  Nothing is assumed about
the physical sizes or the normal form; this leaf is pure algebra.

Sources, read: h4-k4-cnew-exact-section-ripple.chem.py and its markdown sections 7
and 9 (A0', B0', the identity, and `the_amplitude_is_largest_at_t_one_quarter`);
r3-k4-cnew-section-shift markdown section 3, including (3.4); chemlean's
docs/specs/language.md, sections on `show`, `using`, and `sqrt`.  No outside paper.
No float run.
"""

from chemlean import *


@theorem
def the_squared_amplitude_identity():
    """On x^2 + y^2 = 1, A0'^2 + B0'^2 = 4 [c^2 + x^2 y^2 (1 - c^2)^2].

    A0' = -2 (1 + c^2) x y and B0' = 2 c (y^2 - x^2), the signed coefficients of the
    source.  With t = x^2 y^2 the right side is 4 [c^2 + t (1 - c^2)^2].
    """
    c, x, y = (unknown(n) for n in ("c", "x", "y"))
    with given(c >= 0, x * x + y * y == 1):
        a0 = -2 * (1 + c**2) * x * y
        b0 = 2 * c * (y**2 - x**2)
        t = x**2 * y**2
        return show(a0**2 + b0**2 == 4 * (c**2 + t * (1 - c**2) ** 2))


@theorem
def the_squared_amplitude_is_at_most_one_plus_c_squared_squared():
    """A0'^2 + B0'^2 <= (1 + c^2)^2 on x^2 + y^2 = 1.

    The certificate is the square (1 - c^2)^2 (x^2 - y^2)^2.  Its square is
    (1 - c^2)^2 (1 - 4 x^2 y^2), and adding that to A0'^2 + B0'^2 completes the
    square (1 + c^2)^2.
    """
    c, x, y = (unknown(n) for n in ("c", "x", "y"))
    with given(c >= 0, x * x + y * y == 1):
        a0 = -2 * (1 + c**2) * x * y
        b0 = 2 * c * (y**2 - x**2)
        return show(
            a0**2 + b0**2 <= (1 + c**2) ** 2,
            using=[(1 - c**2) * (x**2 - y**2)],
        )


@theorem
def the_amplitude_is_at_most_one_plus_c_squared():
    """sqrt(A0'^2 + B0'^2) <= 1 + c^2 on x^2 + y^2 = 1.

    sqrt(A0'^2 + B0'^2) is the root of the left side of the previous theorem; the
    prover's root rule turns the squared bound into this one.
    """
    c, x, y = (unknown(n) for n in ("c", "x", "y"))
    with given(c >= 0, x * x + y * y == 1):
        a0 = -2 * (1 + c**2) * x * y
        b0 = 2 * c * (y**2 - x**2)
        return show(
            sqrt(a0**2 + b0**2) <= 1 + c**2,
            using=[(1 - c**2) * (x**2 - y**2)],
        )


@theorem
def one_plus_c_squared_is_at_most_its_square():
    """1 + c^2 <= (1 + c)^2 for c >= 0.

    (1 + c)^2 - (1 + c^2) = 2 c >= 0.
    """
    c = unknown("c")
    with given(c >= 0):
        return show(1 + c**2 <= (1 + c) ** 2)


@theorem
def the_squared_amplitude_is_at_most_the_quartic():
    """A0'^2 + B0'^2 <= (1 + c)^4 on x^2 + y^2 = 1, c >= 0.

    The squared form of the obligation.  The certificate is again
    (1 - c^2) (x^2 - y^2), whose square supplies (1 - c^2)^2 (1 - 4 x^2 y^2); the
    rest of the gap is 4 c (1 + c + c^2), not below zero for c >= 0.
    """
    c, x, y = (unknown(n) for n in ("c", "x", "y"))
    with given(c >= 0, x * x + y * y == 1):
        a0 = -2 * (1 + c**2) * x * y
        b0 = 2 * c * (y**2 - x**2)
        return show(
            a0**2 + b0**2 <= (1 + c) ** 4,
            using=[(1 - c**2) * (x**2 - y**2), 4 * c * (1 + c + c**2) >= 0],
        )


@theorem
def the_amplitude_is_at_most_the_square():
    """sqrt(A0'^2 + B0'^2) <= (1 + c)^2 for c >= 0 and x^2 + y^2 = 1.

    The obligation.  The squared gap is (1 + c)^4 - (A0'^2 + B0'^2), the sum of the
    square (1 - c^2)^2 (x^2 - y^2)^2 and 4 c (1 + c + c^2); the prover's root rule
    then gives the root bound.
    """
    c, x, y = (unknown(n) for n in ("c", "x", "y"))
    with given(c >= 0, x * x + y * y == 1):
        a0 = -2 * (1 + c**2) * x * y
        b0 = 2 * c * (y**2 - x**2)
        return show(
            sqrt(a0**2 + b0**2) <= (1 + c) ** 2,
            using=[(1 - c**2) * (x**2 - y**2), 4 * c * (1 + c + c**2) >= 0],
        )


# Prints:
#
#     h5-mech-k4-ss-02: the k4 between-section ripple amplitude bound checked
#
@main
def main():
    print("h5-mech-k4-ss-02: the k4 between-section ripple amplitude bound checked")
