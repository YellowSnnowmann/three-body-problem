"""Leaf m2-g2507: the envelope power-shift of HMS-14, and the real-exponent obstruction.

Canonical micro-obligation g2507, consumer `HMS-14` of the child
`h5-hyperbolic-max-step` (parent H5, from `LEAF_B.md`).  Ledger entry: undefined; the exact
statement is row HMS-14 of `m1-extract-h5-hyperbolic-max-step.md`.

Exact hypotheses:

    c > 1;  r0 > 0;  L >= 0;  r0 * c^(-L) <= mu;  min(j, n - j) >= L.

Exact conclusion:

    r0 * c^(-min(j, n - j)) <= mu.

Single step: `c^(-min) <= c^(-L)` because `c > 1` and `min(j, n - j) >= L`; multiply by
`r0 > 0`; substitute `r0 * c^(-L) <= mu`.

WHY THE LITERAL OBLIGATION IS NOT PROVED HERE
  A chemlean claim permits a power only with a whole-number literal exponent.  The exponent
  `min(j, n - j)` is a symbolic whole number, so `c^(-min(j, n - j))` is not a term of the
  claim language; `c^(-L)` with the symbolic `L` is not either.  A program that writes the
  obligation literally is rejected before any theorem is checked, with
  "the power of an unknown has to be a whole number".  The single step also needs the
  monotonicity `c^(-min) <= c^(-L)` for symbolic real exponents, which no existing chemlean
  rule produces; supplying it as a `given` would add an antecedent that HMS-14 does not list.
  Hence the literal obligation cannot be discharged with the existing rules under exactly its
  stated antecedents.

  This file therefore proves the *algebraic core* that remains once the two positive factors
  are named: `p` for `c^(-L)` and `q` for `c^(-min(j, n - j))`.  The single step becomes
  `r0 * p <= mu` and `q <= p` imply `r0 * q <= mu`.  The identification `p = c^(-L)`,
  `q = c^(-min(j, n - j))`, and the monotonicity `q <= p`, are the joins that remain and are
  not checked by any program.  They are the gap.

WHAT THIS PROGRAM DOES PROVE (all exact, no `sorry`)
  * `the_reduced_core`: from `r0 > 0`, `q <= p` and `r0 * p <= mu`, the conclusion
    `r0 * q <= mu`.  This is the multiply-by-`r0` and substitute step with the powers named.
  * `multiplying_the_monotonicity_by_r0`: the first half, `q <= p` times `r0 > 0` gives
    `r0 * q <= r0 * p`.
  * `the_monotonicity_is_not_optional`: the exact instance `p = 2`, `q = 3`, `r0 = 2`,
    `mu = 4` meets `r0 > 0` and `r0 * p <= mu` but violates `r0 * q <= mu`; so the monotonicity
    `q <= p` is exactly the missing ingredient and cannot be dropped.
  * `an_exact_instance_meets_the_reduced_core`: `p = 1/2`, `q = 1/4`, `r0 = 4`, `mu = 2` meets
    every core antecedent and the conclusion.
  * Literal-exponent instances, where the exponent is a whole number literal and so the terms
    do exist: `c^(-3) <= c^(-2)` for `c > 1`, the chains `r0 * c^(-2) <= mu` giving
    `r0 * c^(-3) <= mu` and `r0 * c^(-5) <= mu`, and the reciprocal `c^(-2) * c^2 == 1`.  These
    are instances of the mechanism at fixed exponents, not the universal claim; they are
    evidence for the single step, not a proof of HMS-14.

Joins made by reading (no program checks them):
  J1  `p = c^(-L)` and `q = c^(-min(j, n - j))`;
  J2  `p > 0` and `q > 0`, since `c > 1`;
  J3  `q <= p`, since `c > 1` and `min(j, n - j) >= L` (the monotonicity of `c^(-x)`);
  J4  the exponent law that turns `c^(-L)` and `c^(-min)` into the named factors.
These are the gap.  No other join: there is no source, no `sorry`, no hand join, no A06/A15,
no wave-integral composition, and no float.  Every line below is exact real algebra and order
arithmetic checked by chemlean.  No desired conclusion is written as a `given`.
"""

from chemlean import *

# c is the growth factor, above 1.  `above=1` makes the literal-exponent instances below
# readable without a separate positive-denominator given.
c = unknown("c", above=1)
r0 = unknown("r0")
mu = unknown("mu")

# p stands for c^(-L); q stands for c^(-min(j, n - j)).  Their definitions and the fact
# q <= p are J1 to J3 of the header, not antecedents chemlean can derive.
p = unknown("p")
q = unknown("q")


@theorem
def the_base_above_one_is_positive():
    """c > 1  ==>  c > 0: the base whose powers the claim uses is positive."""
    with given(c > 1):
        return show(c > 0)


@theorem
def multiplying_the_monotonicity_by_r0():
    """r0 > 0 and q <= p  ==>  r0 * q <= r0 * p: the first half of the single step."""
    with given(r0 > 0, q <= p):
        return show(r0 * q <= r0 * p)


@theorem
def the_reduced_core():
    """r0 > 0, q <= p, r0 * p <= mu  ==>  r0 * q <= mu.

    The single step with `p = c^(-L)` and `q = c^(-min(j, n - j))`: multiply the
    monotonicity `q <= p` by `r0 > 0`, then substitute `r0 * p <= mu`.
    """
    with given(r0 > 0, q <= p, r0 * p <= mu):
        return show(r0 * q <= mu)


@theorem
def the_monotonicity_is_not_optional():
    """p = 2, q = 3, r0 = 2, mu = 4: r0 * p <= mu holds but r0 * q <= mu fails.

    So `r0 > 0` and `r0 * p <= mu` alone do not give `r0 * q <= mu` for unrelated symbols.
    The monotonicity `q <= p` is exactly the missing ingredient of HMS-14.
    """
    return show(2 * 2 <= 4 and not (2 * 3 <= 4))


@theorem
def an_exact_instance_meets_the_reduced_core():
    """p = 1/2, q = 1/4, r0 = 4, mu = 2 meets every core antecedent and the conclusion."""
    return show(4 > 0 and 1 / 4 <= 1 / 2 and 4 * (1 / 2) <= 2 and 4 * (1 / 4) <= 2)


@theorem
def a_literal_exponent_monotonicity_instance():
    """c > 1  ==>  c^(-3) <= c^(-2): the monotonicity at the whole-number exponents L = 2, m = 3."""
    with given(c > 1):
        return show(c ** (-3) <= c ** (-2))


@theorem
def a_literal_exponent_chain_instance_three_two():
    """c > 1, r0 > 0, r0 * c^(-2) <= mu  ==>  r0 * c^(-3) <= mu.

    HMS-14's single step at the literal exponents L = 2, min(j, n - j) = 3 (for example
    j = 3, n = 7, so min(3, 4) = 3 and min >= L).  This is one instance, not the universal row.
    """
    with given(r0 > 0, r0 * c ** (-2) <= mu):
        return show(r0 * c ** (-3) <= mu)


@theorem
def a_literal_exponent_chain_instance_five_two():
    """r0 > 0, r0 * c^(-2) <= mu  ==>  r0 * c^(-5) <= mu.

    The single step at L = 2, min(j, n - j) = 5 (for example j = 5, n = 12, so min(5, 7) = 5).
    Again one instance at fixed exponents, not the universal row.
    """
    with given(r0 > 0, r0 * c ** (-2) <= mu):
        return show(r0 * c ** (-5) <= mu)


@theorem
def a_literal_exponent_reciprocal_instance():
    """c > 1  ==>  c^(-2) * c^2 == 1: the exponent law at the literal exponent 2."""
    with given(c > 1):
        return show(c ** (-2) * c**2 == 1)


# Prints:
#
#     reduced core: r0*p <= mu and q <= p give r0*q <= mu; c^-3 <= c^-2 for c > 1
#
@main
def show_the_reduced_core():
    """Print the two ingredients the literal claim needs and cannot state."""
    print(
        "reduced core: r0 * p <= mu and q <= p give r0 * q <= mu; "
        "literal instance c^-3 <= c^-2 for c > 1"
    )
