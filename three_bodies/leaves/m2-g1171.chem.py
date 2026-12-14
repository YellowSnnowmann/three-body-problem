"""Leaf m2-g1171: the power-shift in front of HMS-11, and the real-exponent obstruction.

Micro-obligation g1171, consumer HMS-11 of child `h5-hyperbolic-max-step` (parent H5,
LEAF_B.md).  Ledger entry: undefined; the exact statement is row HMS-11 of
`m1-extract-h5-hyperbolic-max-step.md`.

Exact hypotheses: c > 1; mu > 0; r0 > 0; L >= 0; r0 <= c^L * mu.
Exact conclusion: r0 * c^(-L) <= mu.
Single step: multiply r0 <= c^L * mu by c^(-L) > 0.

WHY THE LITERAL OBLIGATION IS NOT PROVED HERE
  A chemlean claim may hold powers only with whole-number exponents.  An unknown base raised
  to an unknown exponent is rejected before proof search ("the power of an unknown has to be a
  whole number").  So `c ** L` with `L` a free real is not a term of the claim language, and
  neither is `c ** (-L)`.  The single step also needs the exponent law `c^L * c^(-L) = 1` and
  the positivity `c^L > 0`; chemlean has no rule that produces either for a real exponent, and
  supplying `c^L * c^(-L) = 1` as a `given` would add an antecedent that HMS-11 does not list.
  Hence the literal obligation cannot be discharged with the existing rules under exactly its
  stated antecedents.  This file therefore proves the *algebraic core* that remains when the
  positive real `c^L` is named `p` (so `c^(-L)` becomes `p ** (-1)`), and it exhibits that the
  reciprocal law is exactly what the core needs.  The identification `p = c^L` is the gap.

WHAT THIS PROGRAM DOES PROVE (all exact, no `sorry`)
  * `the_reduced_core_divided`: from p > 0 and r0 <= p mu, the conclusion r0 / p <= mu.
  * `the_reduced_core_from_the_reciprocal_law`: from p > 0, r0 <= p mu and q p = 1, the
    multiplied form r0 q <= mu, which is the single step with q = c^(-L).
  * `independent_power_and_reciprocal_atoms_are_not_enough`: the exact instance p = 2, r0 = 2,
    mu = 1, q = 2 meets r0 <= p mu but violates r0 q <= mu, so a proof that treats `c^L` and
    `c^(-L)` as unrelated symbols is false; the reciprocal law is not optional.
  * `an_exact_instance_meets_the_reduced_core`: p = 2, r0 = 1, mu = 1 meets the core.

No `sorry`, no cited source, no A06 integral, no A15 trigonometry, no composition with another
leaf, and no float is used; the one join is the named power identification `p = c^L`, which is
the gap.  No desired conclusion is written as a `given`: the only `given` of the core is
`r0 <= p * mu`, and the reciprocal theorem's second
`given` is `q * p == 1`, which is the exponent law exposed as a hypothesis, not the conclusion.

Joins made by reading: none inside the reduced core.  The core's arithmetic is checked.  The
join from the obligation to the core (p = c^L, and c^(-L) = 1/p) is the power-identification step
that chemlean cannot check; it is stated openly and is the reason this leaf reports a gap, not a
proof of g1171.
"""

from chemlean import *

# p stands for the positive value c^L.  Its positivity is an antecedent of the reduced core;
# in the obligation it comes from c > 1 and L >= 0, a fact about real powers that chemlean
# cannot express.  r0 and mu are the obligation's positive reals; q stands for c^(-L).
p = unknown("p", above=0)
r0 = unknown("r0", above=0)
mu = unknown("mu", above=0)
q = unknown("q", above=0)


@theorem
def the_reduced_core_divided():
    """p > 0 and r0 <= p mu imply r0 / p <= mu.

    This is the single step of HMS-11 after `c^L` is named `p > 0`: divide the hypothesis by
    the positive `p`, which is what multiplying by `c^(-L) = 1/c^L` does.
    """
    with given(r0 <= p * mu):
        return show(r0 * p ** (-1) <= mu)


@theorem
def the_reduced_core_from_the_reciprocal_law():
    """p > 0, r0 <= p mu and q p = 1 imply r0 q <= mu.

    The single step in its multiplied form: multiplying `r0 <= p mu` by `q > 0` gives
    `r0 q <= p mu q = mu (p q) = mu`.  Here `q = c^(-L)` and `q p = 1` is the exponent law
    `c^(-L) c^L = 1`, exposed as a hypothesis because chemlean cannot derive it for a real
    exponent.
    """
    with given(r0 <= p * mu, q * p == 1):
        return show(r0 * q <= mu)


@theorem
def independent_power_and_reciprocal_atoms_are_not_enough():
    """The exact instance p = 2, r0 = 2, mu = 1, q = 2: r0 <= p mu holds, r0 q <= mu fails.

    So `r0 <= p mu` alone does not give `r0 q <= mu` when `p` and `q` are unrelated symbols.
    A proof of HMS-11 that leaves `c^L` and `c^(-L)` independent is false; the reciprocal
    law `q p = 1` is exactly the missing ingredient.
    """
    return show(2 <= 2 * 1 and not (2 * 2 <= 1))


@theorem
def an_exact_instance_meets_the_reduced_core():
    """The exact instance p = 2, r0 = 1, mu = 1: 1 <= 2 and 1 / 2 <= 1."""
    return show(1 <= 2 * 1 and 1 * 2 ** (-1) <= 1)
