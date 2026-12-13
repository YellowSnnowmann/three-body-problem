"""Lemma r2-g5-lambda-positive-both-signs: Lambda > 0 whichever sign the third mean has.

Joins made by reading, checked by no program here (see the markdown file):
the three means 5 nu/16, +-w^2/32 and 15 (1 - 3 nu)/32 and the formula
Lambda = sum of the three come from h24-slow-row-correction-terms (itself
conditional on its completeness sorry). Here only the arithmetic after that is shown.
"""

from chemlean import *


@theorem
def w_squared_from_alpha_beta():
    """alpha + beta = 1 and nu = alpha beta give w^2 = 25 (1 - 4 nu)/16 for w = -(5/4)(alpha - beta)."""
    a, b, nu = unknown("a"), unknown("b"), unknown("nu")
    with given(a + b == 1, nu == a * b):
        w = -5 * (a - b) / 4
        return show(w**2 == 25 * (1 - 4 * nu) / 16)


@theorem
def lambda_plus_closed_form():
    """Lambda_+ = 5 nu/16 + w^2/32 + 15 (1 - 3 nu)/32 = (15 - 35 nu + w^2)/32 = (265 - 660 nu)/512."""
    nu, w2 = unknown("nu"), unknown("w2")
    with given(w2 == 25 * (1 - 4 * nu) / 16):
        lam = 5 * nu / 16 + w2 / 32 + 15 * (1 - 3 * nu) / 32
        return show(lam == (15 - 35 * nu + w2) / 32) and show(lam == (265 - 660 * nu) / 512)


@theorem
def lambda_minus_closed_form():
    """Lambda_- = 5 nu/16 - w^2/32 + 15 (1 - 3 nu)/32 = (15 - 35 nu - w^2)/32 = (215 - 460 nu)/512."""
    nu, w2 = unknown("nu"), unknown("w2")
    with given(w2 == 25 * (1 - 4 * nu) / 16):
        lam = 5 * nu / 16 - w2 / 32 + 15 * (1 - 3 * nu) / 32
        return show(lam == (15 - 35 * nu - w2) / 32) and show(lam == (215 - 460 * nu) / 512)


@theorem
def both_lambdas_at_least_100_over_512():
    """For 0 < nu <= 1/4: both are >= 100/512 = 25/128 > 0."""
    nu = unknown("nu")
    with given(nu > 0, nu <= 1 / 4):
        lp = (265 - 660 * nu) / 512
        lm = (215 - 460 * nu) / 512
        return (
            show(lp >= 100 / 512)
            and show(lm >= 100 / 512)
            and show(lp > 0)
            and show(lm > 0)
            and show(lp - lm == (50 - 200 * nu) / 512)
        )


@theorem
def equality_at_one_quarter():
    """At nu = 1/4 (alpha = beta = 1/2, w = 0) the two signs agree and both equal 100/512."""
    nu = exact("1/4")
    w2 = 25 * (1 - 4 * nu) / 16
    return (
        w2 == 0
        and (265 - 660 * nu) / 512 == 100 / 512
        and (215 - 460 * nu) / 512 == 100 / 512
        and (15 - 35 * nu + w2) / 32 == (15 - 35 * nu - w2) / 32
    )


@theorem
def the_two_signs_differ_by_w_squared_over_16():
    """Lambda_+ - Lambda_- = w^2/16 >= 0, zero only at nu = 1/4: the sign changes the value, not the sign."""
    nu = unknown("nu")
    with given(nu <= 1 / 4):
        w2 = 25 * (1 - 4 * nu) / 16
        return show((265 - 660 * nu) / 512 - (215 - 460 * nu) / 512 == w2 / 16) and show(w2 >= 0)


@theorem
def the_affine_functions_are_decreasing():
    """Both slopes are negative (-660/512, -460/512), so on (0, 1/4] the minimum is at nu = 1/4."""
    q = exact("1/4")
    return exact("-660/512") < 0 and exact("-460/512") < 0 and 265 - 660 * q == 100 and 215 - 460 * q == 100


@main
def report():
    print("Lambda_+ = (265 - 660 nu)/512, Lambda_- = (215 - 460 nu)/512, both >= 100/512 on (0, 1/4].")
