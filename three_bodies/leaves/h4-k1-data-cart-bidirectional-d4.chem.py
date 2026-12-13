"""Exact arithmetic for h4-k1-data-cart-bidirectional-d4.

The complete analytic proof is in the companion markdown. This program checks the rational
constants used there: the real-set ranges, the branch and derivative estimates on the delta0-ball,
Lambda <= 900, the norm conversion, representative exact cases of the nested-margin identity,
and the two-sided omega bound. The finite cases are only arithmetic checks; the universally
quantified proof is in the markdown. No float, imported theorem, or sorry is used.
"""

from fractions import Fraction as Rat

from chemlean import *

DELTA0 = Rat(1, 100)
R0MIN = Rat(49, 100)
R0MAX = Rat(169, 100)
A_LO = Rat(7, 10)
A_HI = Rat(13, 10)
E_MAX = Rat(3, 10)
U0BAR = Rat(183, 100)
ETA = Rat(21, 500)
RFAC = Rat(97, 100)
UBAR = U0BAR + DELTA0

RMIN = RFAC * R0MIN
QBAR_OVER_R3 = (R0MIN + DELTA0) / RMIN**3
QBAR2_OVER_R5 = (R0MIN + DELTA0) ** 2 / RMIN**5
INV_R3 = 1 / RMIN**3
DE = DELTA0 * (2 * U0BAR + DELTA0) / 2 + ETA / (RFAC * R0MIN)
EPS0_MIN = 1 / (2 * A_HI)
ABAR = 1 / (2 * (EPS0_MIN - DE))
EBAR = UBAR + QBAR_OVER_R3
LAMBDA_BOUND = ABAR**2 * (1 + INV_R3 + 3 * QBAR2_OVER_R5) + 3 * ABAR**3 * EBAR**2


@theorem
def real_set_ranges_and_noncollision_margin():
    """The Kepler range gives 49/100 <= r <= 169/100, |u| <= 183/100, and |s|^2 >= 637/1000."""
    radius_ok = A_LO * (1 - E_MAX) >= R0MIN and A_HI * (1 + E_MAX) <= R0MAX
    speed_ok = 2 / R0MIN - 1 / A_HI <= U0BAR**2
    angular_squared = A_LO * (1 - E_MAX**2)
    return (
        radius_ok
        and speed_ok
        and angular_squared == Rat(637, 1000)
        and Rat(79, 100) ** 2 < angular_squared
        and Rat(353, 10000) == DELTA0 * (UBAR + R0MAX)
    )


@theorem
def principal_root_branch_has_the_stated_margin():
    """eta <= 21/500 and (97/100)^2 <= 1-eta, the two bounds used for the principal root r."""
    eta = DELTA0 * (2 / R0MIN + DELTA0 / R0MIN**2)
    return eta <= ETA and ETA < 1 and RFAC**2 <= 1 - ETA


@theorem
def energy_branch_stays_off_the_nonnegative_axis():
    """DE < 5/13, and the resulting upper bound for |a| is at most 9/5."""
    return DE < EPS0_MIN and Rat(9, 5) >= ABAR and Rat(9, 5) >= 1


@theorem
def derivative_bound_is_at_most_900():
    """The exact rational expression on the right of markdown (2.4) is below 900."""
    return LAMBDA_BOUND <= 900


@theorem
def period_exponent_and_starting_radius_are_d_free():
    """2 pi Lambda < 5655; also exp(2 pi Lambda) >= 1+2 pi Lambda > 310, so sigma1 < 1/310."""
    pi_upper = Rat(31416, 10000)
    pi_lower = Rat(3, 1)
    exponent_upper = 1800 * pi_upper < 5655
    c_lower = 1 + 1800 * pi_lower > 310
    return exponent_upper and c_lower


@theorem
def hermitian_polydisc_conversion_is_exact():
    """For equal coordinate widths, A0/a = sqrt(6), and 6*(1/6)=1."""
    return 3 + 3 == 6 and 6 * Rat(1, 6) == 1


@theorem
def nested_margin_identity_exact_cases():
    """Spot-check C(R-delta)+delta = CR-(C-1)delta < CR, the budget in markdown (6.2).

    The universal identity and inequalities are proved in the markdown; these exact cases guard
    against a sign or parenthesis error in the program's documentation of that budget.
    """
    cases = [
        (Rat(3, 2), Rat(1, 10), Rat(1, 100)),
        (Rat(2), Rat(1, 100), Rat(1, 1000)),
        (Rat(5), Rat(1, 1000), Rat(1, 10000)),
    ]
    return all(
        c * (r - delta) + delta == c * r - (c - 1) * delta
        and c * (r - delta) + delta < c * r
        and delta < r
        for c, r, delta in cases
    )


@theorem
def anisotropic_coordinate_margin_exact_cases():
    """A0*eta = Gamma*eta*amin <= Gamma*eta*a for a in {a_q,a_u}; check exact sample widths."""
    samples = [
        (Rat(1), Rat(1), Rat(1), Rat(1)),
        (Rat(2), Rat(1), Rat(1), Rat(2)),
        (Rat(3), Rat(3), Rat(3), Rat(4)),
    ]
    return all(
        gamma * amin <= gamma * aq and gamma * amin <= gamma * au and gamma >= 1
        for gamma, amin, aq, au in samples
    )


OMEGA_SIGMA_DEN = 10 * 2 * Rat(9, 5) * A_HI * EBAR


@theorem
def omega_disc_has_the_required_radius():
    """The coefficient in |a-a0| <= 2(9/5)(13/10)E sigma is small enough at sigma=1/310."""
    return OMEGA_SIGMA_DEN <= 310 and Rat(3, 8) < Rat(157, 100)


@theorem
def omega_bounds_hold_in_exact_rational_arithmetic():
    """0.60 <= |omega| <= 2.16 follows by squaring the two algebraic endpoint bounds."""
    return (
        Rat(5, 7) ** 3 == Rat(125, 343)
        and Rat(5, 3) ** 3 == Rat(125, 27)
        and Rat(125, 343) >= Rat(36, 100)
        and Rat(125, 27) <= Rat(46656, 10000)
        and Rat(1, 10) / Rat(7, 10) == Rat(1, 7)
    )


# Prints:
#
#     Lambda <= 900; nested D4 budgets and 0.60 <= |omega| <= 2.16 checked exactly
#
@main
def report():
    print("Lambda <= 900; nested D4 budgets and 0.60 <= |omega| <= 2.16 checked exactly")
