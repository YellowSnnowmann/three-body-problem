"""Scalar differential checks for the eccentric clock in note 122.

The joins from the displayed Kepler clock coordinates to the full phase-space
description are by hand. This file checks only the scalar differential
identities, using the time-scaled rates to clear divisions by r. No outside
sources are used.
"""

from chemlean import *


@theorem
def the_clock_invariants_and_phase_rates_hold():
    """Check A,C invariance and the scaled P,D rates without denominators."""
    r, q, u, U, D, lam = (unknown(name) for name in ("r", "q", "u", "U", "D", "lambda"))
    A = r * (U + lam) / 2
    C = (lam - U) * q / 2 + D * u
    P = r * u

    # These are r times the requested rates, so change computes r*d/dt.
    rates = [
        (r, r * D),
        (q, r**2 * u),
        (u, -(U + lam) * q / 2),
        (U, -(U + lam) * D),
        (D, r**2 * (U - lam) / 2),
    ]
    energy_without_denominators = lam * P**2 + (lam * q - C) ** 2
    return (
        show(change(A, rates) == 0)
        and show(change(C, rates) == 0)
        and show(change(P, rates) == r * (C - lam * q))
        and show(change(D, rates) == r * (A - lam * r))
        and show(change(energy_without_denominators, rates) == 0)
    )
