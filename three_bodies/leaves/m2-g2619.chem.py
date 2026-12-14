"""Micro-obligation g2619 for consumer H21R-07 of `h21-return-map-differentiated`.

Canonical micro-obligation g2619, consumer H21R-07, a child of H21.  Ledger: undefined in
this worktree; the claim is transcribed from the shard task exactly.

Exact hypotheses:
    eta > 0;  eta < 2;  eta^2 + 2 t eta = 1 - q;  -eps <= t <= eps;  0 <= q <= eps;  eps > 0.
Exact conclusion:
    eta^2 >= 1 - 5 eps.
Single step:
    eta^2 = 1 - q - 2 t eta >= 1 - eps - 2 eps eta > 1 - eps - 4 eps = 1 - 5 eps.

The second inequality of the step uses `t <= eps` (so `-2 t eta >= -2 eps eta`, because
`eta > 0`) and `q <= eps` (so `-q >= -eps`).  The strict third inequality uses `eta < 2` and
`eps > 0`: `2 eps eta < 4 eps`, so `-2 eps eta > -4 eps`.  The final `>=` conclusion follows
from the strict `>`.

Joins made by reading (no program checks them): none.  Every step is exact order arithmetic
over the four real unknowns below.  There is no flow, no join, no cited source, no A06
integral, no A15 trigonometry, no wave composition and no composition dependency on another
leaf.  No float is used: the unknowns are symbolic and every coefficient is a whole number or
an exact fraction.  The antecedents are exactly those of the micro-implication, and nothing
else.  The conclusion is not among the givens.
"""

from fractions import Fraction as Q

from chemlean import *

eta = unknown("eta")
t = unknown("t")
q = unknown("q")
eps = unknown("eps")


@theorem
def the_far_side_is_bounded_below():
    """From q <= eps, t <= eps and eta > 0: 1 - q - 2 t eta >= 1 - eps - 2 eps eta.

    Rewrite the difference as (eps - q) + 2 eta (eps - t).  Both terms are nonnegative:
    eps - q >= 0 by q <= eps, and eta (eps - t) >= 0 by eta > 0 and t <= eps.  This is the
    first inequality of the single step.
    """
    with given(q <= eps), given(t <= eps), given(eta > 0):
        return show(1 - q - 2 * t * eta >= 1 - eps - 2 * eps * eta)


@theorem
def the_correction_is_strict():
    """From eps > 0 and eta < 2: 1 - eps - 2 eps eta > 1 - 5 eps.

    The gap is 4 eps - 2 eps eta = 2 eps (2 - eta), a product of two positive factors:
    eps > 0 and 2 - eta > 0.  This is the strict inequality of the single step.
    """
    with given(eps > 0), given(eta < 2):
        return show(1 - eps - 2 * eps * eta > 1 - 5 * eps)


@theorem
def the_chain_gives_the_bound():
    """From eta^2 + 2 t eta = 1 - q and the two order steps: eta^2 >= 1 - 5 eps.

    The equality puts 1 - q - 2 t eta in for eta^2, and the two inequalities chain:
    eta^2 = 1 - q - 2 t eta >= 1 - eps - 2 eps eta > 1 - 5 eps.  A strict bound implies the
    non-strict conclusion.  This is the second half of the single step.
    """
    with (
        given(eta**2 + 2 * t * eta == 1 - q),
        given(1 - q - 2 * t * eta >= 1 - eps - 2 * eps * eta),
        given(1 - eps - 2 * eps * eta > 1 - 5 * eps),
    ):
        return show(eta**2 >= 1 - 5 * eps)


@theorem
def g2619():
    """The micro-obligation g2619, with exactly its eight antecedents.

    For all reals eta, t, q, eps with eta > 0, eta < 2, eta^2 + 2 t eta = 1 - q,
    -eps <= t <= eps, 0 <= q <= eps and eps > 0: eta^2 >= 1 - 5 eps.  The equality supplies
    the left side; the two order steps bound the right side by 1 - 5 eps.  The antecedents
    are exactly the micro-implication's, and nothing else; the conclusion is not assumed.
    """
    with (
        given(eta > 0),
        given(eta < 2),
        given(eta**2 + 2 * t * eta == 1 - q),
        given(-eps <= t),
        given(t <= eps),
        given(0 <= q),  # noqa: SIM300
        given(q <= eps),
        given(eps > 0),
    ):
        return show(
            eta**2 >= 1 - 5 * eps,
            using=[
                1 - q - 2 * t * eta >= 1 - eps - 2 * eps * eta,
                1 - eps - 2 * eps * eta > 1 - 5 * eps,
            ],
        )


eta0, t0, q0, eps0 = Q(1), Q(0), Q(0), Q(1, 2)


@theorem
def the_antecedents_have_a_model():
    """Non-vacuity: eta = 1, t = 0, q = 0, eps = 1/2 meets every antecedent and conclusion.

    The program checks this exact rational assignment against the eight hypotheses and the
    conclusion, so g2619 is not true only because nothing meets its hypotheses.
    """
    return (
        eta0 > 0
        and eta0 < 2
        and eta0**2 + 2 * t0 * eta0 == 1 - q0
        and -eps0 <= t0
        and t0 <= eps0
        and 0 <= q0  # noqa: SIM300
        and q0 <= eps0
        and eps0 > 0
        and eta0**2 >= 1 - 5 * eps0
    )


@main
def run():
    print("m2-g2619: eta^2 >= 1 - 5 eps from the quadratic relation; checked.")
