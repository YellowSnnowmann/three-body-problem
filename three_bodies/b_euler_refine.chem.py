"""Scalar algebra for the inverse-cube refinement in note 138.

The series recurrence, dynamics, and exit argument are hand joins in note 138.
This file checks only the displayed product rules and substitutions. No
outside sources are used.
"""

from chemlean import *


@theorem
def the_inverse_cube_product_rules_expand():
    """Differentiate the weighted square and the single product exactly."""
    a, b, da, db = (unknown(name) for name in ("a", "b", "da", "db"))
    rates = [(a, da), (b, db)]
    weighted_square = change(a**3 * b**2, rates)
    product = change(a * b, rates)
    return show(weighted_square == a**2 * b * (2 * a * db + 3 * da * b)) and show(
        product == a * db + da * b
    )


@theorem
def the_refined_inverse_distance_identities_hold():
    """Substitute j=(1-eta*S)/r and Omega=j/r after d'=P."""
    d, P, r, eta, x, q, y, p = (
        unknown(name) for name in ("d", "P", "r", "eta", "x", "q", "y", "p")
    )
    S = x * (q + x) - y * (p - y)
    with given(r > 0):
        j = (1 - eta * S) / r
        Omega = j / r
        return (
            show(change(d, [(d, P)]) == P)
            and show(Omega * r**2 + eta * S == 1)
            and show(j * Omega == j**2 / r)
        )
