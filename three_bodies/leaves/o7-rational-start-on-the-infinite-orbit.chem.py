"""Lemma o7-rational-start-on-the-infinite-orbit: what can be shown about a rational point on the infinite orbit.

Only the arithmetic piece is a program. It is the clearing-of-denominators fact behind the
Liouville-type test of the note (section 5): a rational a/b and a different rational p/q are at
least 1/(b q) apart. Everything about the orbit (nested boxes, uniqueness of the limit point,
the energy shell) is NOT here; the note lists it as hand joins.

Joins made by reading (no program checks them):
- `nonzero_integer_is_at_least_one`: a nonzero whole number has absolute value at least 1. Textbook.
  Held as a named sorry, since the prover has no integers-only mode here.
- That the finite-prefix rational starts of note 143 section 7 have heights and distances to the
  limit point that the test can be applied to. Not shown; the note says it is not known.
Sources: note 143 (read in this repository, whole). Nothing outside is used.
"""

from chemlean import *

a, b, p, q, D = (unknown(n, above=0) for n in ("a", "b", "p", "q", "D"))


@theorem
def nonzero_integer_is_at_least_one():
    """If D = a q - b p is a whole number and D is not 0, then D^2 >= 1. Not shown here."""
    return sorry("a nonzero whole number has square at least 1 (integrality of a q - b p)")


@theorem
def distinct_fractions_are_far_apart():
    """If (a q - b p)^2 >= 1 then (a/b - p/q)^2 (b q)^2 >= 1, so the gap is at least 1/(b q).

    a/b - p/q = (a q - b p) / (b q), so (a/b - p/q) (b q) = a q - b p.
    """
    with given(b > 0, q > 0, (a * q - b * p) ** 2 >= 1, example=[a == 1, b == 2, p == 1, q == 3]):
        return show(((a / b - p / q) * (b * q)) ** 2 >= 1)


@theorem
def the_whole_arithmetic_lemma():
    """Up to the one integrality join, distinct fractions satisfy the 1 / (b q) bound."""
    return distinct_fractions_are_far_apart() and nonzero_integer_is_at_least_one()
