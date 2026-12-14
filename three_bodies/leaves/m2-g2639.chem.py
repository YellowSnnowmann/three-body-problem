"""Leaf m2-g2639: the outer-energy bound `abs(R*V2 - 2*K) <= 2*rho*beta`.

Canonical micro-obligation g2639, serving consumer `H71-E07` (child `H71 under H7`).
The exact row is line 114 of `three_bodies/leaves/m1-extract-h71.md`; the ledger row is the
g2639 entry of `shard-1.json`.

Exact hypotheses (all of them, and nothing else):

    R > 0;
    R*V2 - 2*K = 2*R*B;
    abs(B) <= beta;
    R <= rho;
    beta >= 0;
    rho >= 0;
    K >= 0.

Exact conclusion:

    abs(R*V2 - 2*K) <= 2*rho*beta.

Single step (as in the ledger): substitute E06 to write

    abs(R*V2 - 2*K) = abs(2*R*B) = 2*R*abs(B),

because `R > 0` lets `abs(R)` be replaced by `R`; then `R <= rho` and
`abs(B) <= beta`, with all four factors not below zero, give `2*R*abs(B) <= 2*rho*beta`.

WHAT THIS FILE PROVES
  * `substitution_step`: under `R > 0` and the E06 identity alone,
        abs(R*V2 - 2*K) == 2*R*abs(B).
    This is the first half of the step: the equality is a substitution of the E06 identity
    into the absolute value, then `abs(2*R*B) = 2*R*abs(B)` for `R > 0`.
  * `product_bound_step`: under `R > 0`, `abs(B) <= beta`, `R <= rho`, `beta >= 0`,
    `rho >= 0` alone,
        2*R*abs(B) <= 2*rho*beta.
    This is the second half: multiplying the two nonnegative bounds `R <= rho` and
    `abs(B) <= beta`, then doubling.
  * `g2639`: the micro-implication in full, with exactly the seven antecedents above, using
    the two halves to rewrite and then bound.

HOW ABSOLUTE VALUE IS CARRIED
  chemlean has no separate absolute-value type: `abs(x)` is `(x**2).square_root()`. The
  prover reasons about the square root symbolically, and the two halves above are proved in
  that representation, not assumed. Nothing is weakened to make them pass.

JOINS MADE BY READING (no program checks them)
  * J1. Reading "`V2` is `abs(V)^2`" as the squared speed, and `R`, `K`, `B` as the radius,
    kinetic term and `B` coefficient of the outer energy, is how the consumer uses the claim;
    the program treats all six quantities as plain reals and assumes none of that reading.
    Nothing rests on J1.
  * J2. That this bound is the `R |V|^2 = O(1)` step of `H71` is a join made by reading the
    consumer `m1-extract-h71.md` (row C14, which lists E06, E07); the program proves the
    bounded statement `abs(R*V2 - 2*K) <= 2*rho*beta` and claims nothing about the consumer.

SOURCES (named, and whether read)
  * `three_bodies/leaves/m1-extract-h71.md` — read; row H71-E07 at line 114 carries exactly
    these seven hypotheses, this conclusion, and this single step, and row C14 at line 89
    places E06/E07 under the `R |V|^2 = O(1)` bound.
  * `shard-1.json`, entry gid `g2639` — read; the ledger `OMITTED-LEDGER` row quoted above.
  Nothing rests on a source; the proof is from the hypotheses.

There is no `sorry`, no hand join inside the step, no cited source used as a premise, no A06
or A15 or wave-integral or cross-leaf composition dependency, no float (every number is
exact), no hidden desired conclusion among the givens, no weakening, and no dropped case.
The `K >= 0` antecedent is listed because the micro-implication has it; the bound itself does
not need it, and it is not used to strengthen any step.
"""

from chemlean import *

R = unknown("R")
V2 = unknown("V2")
K = unknown("K")
B = unknown("B")
beta = unknown("beta")
rho = unknown("rho")


@theorem
def substitution_step():
    """E06 under the absolute value: abs(R*V2 - 2*K) == 2*R*abs(B), from `R > 0` and the
    identity `R*V2 - 2*K == 2*R*B`.

    Substitute the identity inside `abs`, leaving `abs(2*R*B)`; since `R > 0`, `abs(R) = R`,
    so `abs(2*R*B) = 2*R*abs(B)`.
    """
    with given(R > 0, R * V2 - 2 * K == 2 * R * B):
        return show(abs(R * V2 - 2 * K) == 2 * R * abs(B))


@theorem
def product_bound_step():
    """The product of the two bounds: 2*R*abs(B) <= 2*rho*beta, from `R > 0`, `abs(B) <= beta`,
    `R <= rho`, `beta >= 0`, `rho >= 0`.

    `R <= rho` and `abs(B) <= beta` are both between nonnegative things, so they multiply to
    `R*abs(B) <= rho*beta`; doubling both sides gives the claim.
    """
    with given(R > 0, abs(B) <= beta, R <= rho, beta >= 0, rho >= 0):  # noqa: SIM300
        return show(2 * R * abs(B) <= 2 * rho * beta)


@theorem
def g2639():
    """The micro-obligation g2639 in full, with exactly its seven antecedents.

    Substitute E06 (the first theorem) to write the left side as `2*R*abs(B)`, then apply the
    product bound (the second theorem) to reach `2*rho*beta`.
    """
    with given(
        R > 0,
        R * V2 - 2 * K == 2 * R * B,
        abs(B) <= beta,
        R <= rho,  # noqa: SIM300
        beta >= 0,
        rho >= 0,
        K >= 0,
    ):
        same = substitution_step()
        bound = product_bound_step()
        return show(abs(R * V2 - 2 * K) <= 2 * rho * beta, using=[same, bound])
