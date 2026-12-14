"""Leaf m2-g1709: the inverse in r gains a factor p^3 per derivative (scalar core).

Consumer h43-herman-normal-form, micro-obligation H43NF-11, under the route
`the_inverse_in_r_gains_p_cubed_per_derivative`.  Supplies C14 and C25.

The exact hypotheses are p > 0, mu > 0, Wt >= mu and omega_t = Wt / p^3.  The exact
conclusion is the pair of statements

    1 / omega_t = p^3 / Wt        and        p^3 / Wt <= p^3 / mu.

The single step is to take the reciprocal of the positive quotient omega_t = Wt / p^3 and
to compare the positive denominators Wt >= mu > 0.  Iterating the same step gives
d^k T/dr^k = p^(3k) d^k mathcal-T / ds^k for k >= 2; that iteration is the reading join
recorded in the markdown, not a separate program claim.

Joins made by reading (no program checks them): the identification of this scalar pair with
the derivative statement of H43NF-11, and the iteration over k >= 2.  The program checks the
scalar pair only, from the four stated hypotheses, by exact rational algebra.  No source is
read, no float is used, no A06/A15 or composition is used.
"""

from chemlean import *

# The four antecedents of the micro-implication, as plain unknowns.  The equality
# omega_t == Wt / p^3 is an antecedent here, not a definition, so omega_t is a free
# unknown constrained by that given.
p = unknown("p")
mu = unknown("mu")
Wt = unknown("Wt")
omega_t = unknown("omega_t")


@theorem
def the_inverse_in_r_gains_p_cubed_per_derivative():
    """With p > 0, mu > 0, Wt >= mu and omega_t = Wt / p^3:
    1 / omega_t = p^3 / Wt and p^3 / Wt <= p^3 / mu.

    Wt >= mu > 0 makes Wt positive, and p > 0 makes p^3 positive.  So omega_t is a
    positive quotient and 1 / omega_t = p^3 / Wt.  Reversing the strict order on
    positive denominators (Wt >= mu > 0) and multiplying by p^3 > 0 gives
    p^3 / Wt <= p^3 / mu.
    """
    with (
        given(p > 0, mu > 0, Wt >= mu, example=[p == 1, mu == 1, Wt == 1]),
        given(omega_t == Wt / p**3, example=[p == 1, mu == 1, Wt == 1, omega_t == 1]),
    ):
        return show(1 / omega_t == p**3 / Wt) and show(p**3 / Wt <= p**3 / mu)
