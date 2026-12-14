"""Leaf m2-g3409: the Vieta product behind the Herman separation step.

Canonical micro-obligation g3409, serving consumer child
`h43-herman-hypotheses-and-separation`, obligation `H43H-01`.

Exact hypotheses (all of them, and nothing else):

    gamma, gm, p, q, u, v  real;
    q > 0;
    gamma + gm == -1;
    gamma * gm == -1;
    (u*q)^2 == (q*gamma - p)^2;
    (v*q)^2 == (q*gm - p)^2.

Exact conclusion:

    (u*v*q^2)^2 == (p^2 + p*q - q^2)^2.

Single step (as in the ledger): multiply the two squared factors and square,

    (u*q)^2 * (v*q)^2 = (q*gamma - p)^2 * (q*gm - p)^2
                      = ((q*gamma - p) * (q*gm - p))^2
                      = (p^2 + p*q - q^2)^2,

where the last equality is the product expansion
(q*gamma - p)(q*gm - p) = q^2*gamma*gm - p*q*(gamma + gm) + p^2 with the Vieta
relations gamma*gm == -1 and gamma + gm == -1 put in.

WHAT THIS FILE PROVES
  * `vieta_product_identity` (no hypotheses at all): the exact identity
        (q*gamma - p)(q*gm - p) - (p^2 + p*q - q^2)
            == q^2*(gamma*gm + 1) - p*q*(gamma + gm + 1).
    Its right side is zero exactly when the two Vieta relations hold, so under
    them the inner product equals p^2 + p*q - q^2.
  * `squared_factor_identity` (no hypotheses at all): (u*v*q^2)^2 == (u*q)^2*(v*q)^2.
  * `conclusion_from_the_vieta_combined_relation`: the conclusion, conditional on
    q > 0, the two squared-factor equalities, and the *single combined* relation
    (q*gamma - p)(q*gm - p) == p^2 + p*q - q^2 (which is what the two Vieta
    relations jointly give, by the first identity). This is the algebraic core of
    the single step and chemlean proves it outright.

THE GAP, AND WHY THIS FILE DOES NOT CLOSE g3409
  The exact obligation enters gamma + gm == -1 and gamma*gm == -1 together in a
  `given`. chemlean refuses a `given` whose hypotheses have no case it can name:
  one case has to meet all that is given, and `example=` names one with exact
  numbers (rationals, or square-root names of rationals). The pair
  gamma + gm == -1, gamma*gm == -1 makes gamma and gm the roots (-1 +- sqrt5)/2 of
  t^2 + t - 1, which are irrational. The case search draws each plain unknown from
  rational sizes, and `_has_a_case` builds an `example=` value as a rational from a
  linear claim, so neither can name the pair. An exact sqrt5 does exist: mat.root(5)
  from the `matrices` library is an exact algebraic number. It still does
  not help, because a claim cannot compare an algebraic number with an unknown
  ("it is not an exact number"), so it cannot enter `given` or `example`; and the
  pair needs the expressions (+-sqrt5 - 1)/2, not the root alone. chemlean therefore
  stops at the `given` before searching, with (quoted for the exact hypotheses):

    no case was found in which 'q > 0' and '1 + gamma + gm == 0' and
    '1 + gamma gm == 0' and '2 gamma p q - gamma^2 q^2 - p^2 + q^2 u^2 == 0' and
    '2 gm p q - gm^2 q^2 - p^2 + q^2 v^2 == 0'.

  So the literal implication with exactly the five antecedents is NOT closed by
  this file. What is missing is one composition rule: from the identity in
  `vieta_product_identity`, the two residual facts gamma*gm + 1 == 0 and
  gamma + gm + 1 == 0 give the combined relation, and `conclusion_from_...` then
  gives the claim. chemlean has a rule for products of given facts and for
  substituting an equality that is given, but it has no way to enter the pair
  without a rational case, so the composition is a join by reading. That join is
  named below; nothing is bent to hide it, no unnecessary factor is dropped, and
  no case is left out.

JOINS MADE BY READING (no program checks them)
  * That the single combined relation (q*gamma - p)(q*gm - p) == p^2 + p*q - q^2,
    with the two disguised-Vieta residuals, composes with the squared-factor
    equalities to give the conclusion. The algebra is fully in the two identities
    and the conditional above; only the propositional composition across the
    refused `given` is read.

No `sorry`, no cited source, no A06, no A15, no composition with another leaf, no
desired conclusion hidden in the givens, and no float. Every number is exact.
"""

from chemlean import *


@theorem
def vieta_product_identity():
    """(q gamma - p)(q gm - p) - (p^2 + p q - q^2) = q^2(gamma gm + 1) - p q (gamma + gm + 1).

    A universal polynomial identity, with nothing given. It says the inner product
    of the two factors equals p^2 + p q - q^2 exactly when both Vieta residuals
    gamma*gm + 1 and gamma + gm + 1 vanish.
    """
    gamma = unknown("gamma")
    gm = unknown("gm")
    p = unknown("p")
    q = unknown("q")
    return show(
        (q * gamma - p) * (q * gm - p) - (p**2 + p * q - q**2)
        == q**2 * (gamma * gm + 1) - p * q * (gamma + gm + 1)
    )


@theorem
def squared_factor_identity():
    """(u v q^2)^2 = (u q)^2 (v q)^2, with nothing given.

    This is the "multiply the two squared factors and square" rearrangement: the
    product of the two squared factors is the square of the product, and
    (u q)^2 (v q)^2 = u^2 v^2 q^4 = (u v q^2)^2.
    """
    u = unknown("u")
    v = unknown("v")
    q = unknown("q")
    return show((u * v * q**2) ** 2 == (u * q) ** 2 * (v * q) ** 2)


@theorem
def conclusion_from_the_vieta_combined_relation():
    """q > 0, (q gamma - p)(q gm - p) = p^2 + p q - q^2, and the two squared-factor
    equalities, give (u v q^2)^2 = (p^2 + p q - q^2)^2.

    The antecedents here are the algebraic core of g3409: the Vieta pair enters only
    through the single combined relation it gives (see `vieta_product_identity`). A
    rational case meets these, so chemlean accepts the `given` and proves the claim;
    the example q = 1, p = 0, gamma = 1, gm = -1, u = 1, v = 1 meets them, and
    (q gamma - p)(q gm - p) = (1)(-1) = -1 = p^2 + p q - q^2.
    """
    gamma = unknown("gamma")
    gm = unknown("gm")
    p = unknown("p")
    q = unknown("q")
    u = unknown("u")
    v = unknown("v")
    with given(
        q > 0,
        (q * gamma - p) * (q * gm - p) == p**2 + p * q - q**2,
        (u * q) ** 2 == (q * gamma - p) ** 2,
        (v * q) ** 2 == (q * gm - p) ** 2,
        example=[q == 1, p == 0, gamma == 1, gm == -1, u == 1, v == 1],
    ):
        return show((u * v * q**2) ** 2 == (p**2 + p * q - q**2) ** 2)
