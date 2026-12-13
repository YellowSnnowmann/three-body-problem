"""Scalar checks for the prime clock in note 124.

The joins from these polynomial expressions to the eccentric clock and to the
two real components of the complex energy are by hand. This file checks only
the cleared scalar identities. No outside sources are used.
"""

from chemlean import *


@theorem
def the_scaled_kinetic_energy_difference_is_the_clock_condition():
    """Clear the relation n*lambda*k^2+2*f*B*k^2=n*lambda."""
    n, r, u2, lam, k, f, B = (
        unknown(name) for name in ("n", "r", "u squared", "lambda", "k", "f", "B")
    )
    actual = n * r * (u2 + lam * k**2) / 2 + r * f * B * k**2
    reference = n * r * (u2 + lam) / 2
    condition_residual = n * lam * k**2 + 2 * f * B * k**2 - n * lam
    return show(2 * (actual - reference) == r * condition_residual)


@theorem
def the_two_real_energy_components_match_after_clearing_lambda():
    """Use q^2=r^2, q dot u=D, and u^2=U in the two cleared identities."""
    r, U, D, lam = (unknown(name) for name in ("r", "U", "D", "lambda"))
    A = r * (U + lam) / 2
    C_q = (lam - U) * r**2 / 2 + D**2
    C_u = (lam - U) * D / 2 + D * U
    C_squared = r**2 * (lam - U) ** 2 / 4 + lam * D**2

    norm_left_cleared = 4 * lam**2 * r**2 - 8 * lam * C_q + 4 * C_squared - 4 * lam * r**2 * U
    norm_right_cleared = (2 * lam * r - 2 * A) ** 2 - 4 * lam * D**2
    dot_left_cleared = 2 * r * (lam * D - C_u)
    dot_right_cleared = 2 * D * (lam * r - A)
    return show(norm_left_cleared == norm_right_cleared) and show(
        dot_left_cleared == dot_right_cleared
    )


@theorem
def the_mass_difference_factorization_holds():
    """Factor the difference of two squared masses."""
    m1, m2 = unknown("m1"), unknown("m2")
    return show((m1**2 - m2**2) * (m1 + m2) == (m1 - m2) * (m1 + m2) ** 2)
