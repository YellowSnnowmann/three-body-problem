"""Micro-obligation g3647 for h21-return-map-differentiated (see m2-g3647.md).

Canonical micro-obligation g3647, serving consumer H21R-12 of the child
`h21-return-map-differentiated` (the row H21R-12 of
`three_bodies/leaves/m1-extract-h21-return-map-differentiated.md`). The consumer's
`remainder_budget_with_kappa_five` states the same three identities.

Exact hypotheses:
    p > 0.
Exact conclusion:
    p^33 / p^3 / p^2 / p^24 = p^4,
    p^37 / p^3 / p^2 / p^24 = p^8,
    p^41 / p^3 / p^2 / p^24 = p^12.
Single step:
    exponent arithmetic; cancel the powers of p > 0.

Read as the row it serves. The remainder is p^n, slow time costs p^-3, the chart division by p^2 in
u and v costs p^-2, and the C^8 loss is p^-24 with kappa = 5, so the order is n = N + 29 and the
surviving power is p^(n - 3 - 2 - 24) = p^N. For N = 4, 8, 12 this is n = 33, 37, 41 and the
leftover is p^4, p^8, p^12. This file proves only that scalar exponent arithmetic; it makes no claim
that a remainder is bounded, that the return map exists, or that any dynamical estimate holds.

What this program checks, exactly, under the stated assumption:
  * `the_exponents_subtract_to_four_eight_and_twelve`: with no hypothesis, the whole-number
    subtractions 33 - 3 - 2 - 24 = 4, 37 - 3 - 2 - 24 = 8 and 41 - 3 - 2 - 24 = 12.
  * `g3647_h21_remainder_budget_with_kappa_five`: under p > 0, the three power identities. This is
    the literal micro-implication; p > 0 is what lets every divisor be cancelled.

What this program does NOT claim:
  * It does not prove the child `h21-return-map-differentiated`, N1, N2, or any dynamical fact of
    H21. It is the one exponent identity the consumer takes from the micro-obligation.
  * No `sorry`, no hand join, no cited source, no A06 or A15 route, no wave-integral composition, no
    float, and no hidden desired conclusion in the givens. The antecedent is exactly `p > 0`; none
    of the three conclusions is assumed, and no case is weakened or dropped.

Joins by reading: none. The whole claim is exponent arithmetic over the reals with p > 0. The names
N = 4, 8, 12 and kappa = 5 are the consumer's; here they are the fixed whole numbers 4, 8, 12 and
the exponents above. No flow, normal form, remainder estimate, or composition is used.
"""

from chemlean import *


@theorem
def the_exponents_subtract_to_four_eight_and_twelve():
    """33 - 3 - 2 - 24 = 4, 37 - 3 - 2 - 24 = 8, 41 - 3 - 2 - 24 = 12.

    These are the whole-number subtractions of the obligation: the order n = N + 29 minus slow time
    3, chart 2 and C^8 24 leaves N = 4, 8, 12.
    """
    a, b, c = 33, 37, 41  # n = N + 29 at N = 4, 8, 12
    return show(a - 3 - 2 - 24 == 4) and show(b - 3 - 2 - 24 == 8) and show(c - 3 - 2 - 24 == 12)


@theorem
def g3647_h21_remainder_budget_with_kappa_five():
    """With p > 0: p^33 / p^3 / p^2 / p^24 = p^4, p^37 / p^3 / p^2 / p^24 = p^8,
    p^41 / p^3 / p^2 / p^24 = p^12.

    The remainder is p^n; slow time costs p^-3, the chart division costs p^-2 and the C^8 loss is
    p^-24, so the leftover is p^(n - 3 - 2 - 24). At n = 33, 37, 41 this is p^4, p^8, p^12.
    Cancelling the powers of p > 0 gives the three identities.
    """
    p = unknown("p")
    with given(p > 0):
        return (
            show(p**33 / p**3 / p**2 / p**24 == p**4)
            and show(p**37 / p**3 / p**2 / p**24 == p**8)
            and show(p**41 / p**3 / p**2 / p**24 == p**12)
        )
