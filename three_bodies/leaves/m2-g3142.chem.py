"""Leaf m2-g3142: the ring second moment reduces to nu.

Consumer H23-E01 (`h23-outer-eccentricity-drift`).  Micro-obligation g3142.

Exact hypotheses:

    alpha, beta real,
    alpha + beta = 1,
    nu = alpha beta.

Exact conclusion:

    alpha*beta^2 + beta*alpha^2 = nu.

Single step: factor alpha beta out of alpha beta^2 + beta alpha^2, giving
alpha beta (alpha + beta) = alpha beta * 1 = nu.

Joins made by reading (no program checks them): none.  The whole claim is a
polynomial identity over the reals from the three stated hypotheses.  There is
no flow, no join, no cited source, no integral (A06), no trigonometry (A15) and
no wave composition.  No float is used; every step is exact.
"""

from chemlean import *

# The three names of the micro-obligation.  `unknown(name)` with no unit is a
# real number, so alpha and beta carry exactly the antecedent "real".
alpha = unknown("alpha")
beta = unknown("beta")
nu = unknown("nu")


@theorem
def the_ring_second_moment_reduces_to_nu():
    """alpha*beta^2 + beta*alpha^2 = nu, from alpha + beta = 1 and nu = alpha beta.

    The antecedents are exactly the two equalities of the micro-implication; the
    two unknowns are plain reals.  Factoring alpha beta from the left side leaves
    alpha beta (alpha + beta), and alpha + beta = 1 makes that alpha beta, which is
    nu by the second hypothesis.
    """
    with given(alpha + beta == 1, nu == alpha * beta):
        return show(alpha * beta**2 + beta * alpha**2 == nu)
