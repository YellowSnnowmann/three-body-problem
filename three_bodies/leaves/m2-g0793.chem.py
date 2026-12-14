"""Micro-obligation g0793 for consumer H43NF-18 (`h43-herman-normal-form`), and the exact gap.

Canonical micro-obligation g0793, serving the child h43-herman-normal-form (a leaf under H4 in
LEAF_B.md), ledger row H43NF-18.  Exact hypotheses: gamma, gamma', a, q reals,
gamma + gamma' = -1, gamma gamma' = -1, u = |gamma - a/q|, v = |gamma' - a/q|, q != 0.  Exact
conclusion: u v q^2 = |a^2 + a q - q^2|.  Single step: multiply the two absolute values, expand
(gamma - a/q)(gamma' - a/q) with the two symmetric relations, multiply by q^2.

This file DOES NOT prove that implication as one chemlean theorem, and says so plainly.  What it
does prove are the exact algebraic steps the single step is made of:

  * `the_absolute_values_multiply`: |X| |Y| = |X Y| for reals X, Y.
  * `the_product_of_the_absolute_values`: for reals gamma, gamma', a, q with q != 0,

        |gamma - a/q| |gamma' - a/q| q^2
            = |(gamma gamma') q^2 - a q (gamma + gamma') + a^2|.

    This is the multiplication of the two absolute values followed by the expansion and the
    multiplication by q^2, before the two symmetric relations are used.
  * `the_symmetric_substitution`: at the symmetric values s = p = -1 the right side loses its two
    symbols, |(-1) q^2 - a q (-1) + a^2| = |a^2 + a q - q^2|.
  * `the_conclusion_in_symmetric_variables`: if the product |gamma - a/q| |gamma' - a/q| q^2 has
    already been written in the symmetric form of the second theorem, the conclusion follows.

THE GAP, exactly.  The single implication cannot be entered in chemlean because `given` refuses a
hypothesis set with no rational case.  Written literally, as

    with given(gamma + gamma' == -1, gamma * gamma' == -1, ...)

chemlean answers:

    error: no case was found in which 'q != 0' and '1 + gamma + gamma prime == 0' and
    '1 + gamma gamma prime == 0' and ... . If there is one, name it with example=[x == 2, ...]

The refusal is not a false alarm about the mathematics: the pair of relations has real solutions,
the two roots of x^2 + x - 1, but both are irrational, (sqrt 5 - 1) / 2 and -(sqrt 5 + 1) / 2.
The case search of `given` draws only fractions, and an `example=[...]` is a list of fractions, so
there is no witness it can accept.  A second attempt, modelling the roots as chemlean root names
(sqrt of an unknown), reduces the pair to the same irrational equation m + sqrt(m) = 1 and is
refused the same way.

A third attempt writes the golden roots concretely with a root name: with `five` an unknown above
0 and `r = sqrt(five)`, take gamma = (-1 + r) / 2 and gamma' = (-1 - r) / 2 under `given(five == 5,
q != 0)`.  The two relations are then proved, and `chemlean --proofs` certifies them.  The main
prover accepts the row for this concrete pair, but `chemlean --proofs` refuses it with `no proof
was found that a part of a formula has a value`: the certificate writer cannot certify that the
expanded radicand of the absolute value, over Q(sqrt 5), is not below zero.  So the instance has no
certificate.  It is also only the instance at the golden pair, not the universal claim over every
gamma, gamma prime that meets the relations.  (The literal `sqrt(5)` is a measured approximation,
not a root name; the root name comes from `sqrt` of an unknown.)

The same certificate writer refuses `the_product_of_the_absolute_values` and
`the_symmetric_substitution` with the same message: the radicand of an absolute value with a
variable denominator, or under the given equalities, is not certified.  Theorems 1 and 4 do
certify.  Those two pieces therefore rest on the main prover and `--sorries`; closing that is
another chemlean rule, not something this leaf can do.

So the exact row is a gap in the current chemlean fragment, not a gap in the algebra.  The four
proven pieces are exactly the single step; the missing link is the formal instantiation of the
universal second theorem at the two symmetric values -1, and it needs either an exact algebraic
witness in `given` or an implication claim, neither of which the language has today.

No source is used, no float is used, there is no definite integral (A06), no trigonometry (A15),
and no wave-integral composition.  No `sorry`.  Every quantity is a real unknown.

Joins by reading: none beyond the statement of the micro-obligation itself.
"""

from chemlean import *

gamma, gamma_prime = unknown("gamma"), unknown("gamma prime")
a, q = unknown("a"), unknown("q")
X, Y = unknown("X"), unknown("Y")


@theorem
def the_absolute_values_multiply():
    """For reals X, Y:  |X| |Y| = |X Y|.

    The size of a product is the product of the sizes.  This is the first operation of the single
    step: multiply the two absolute values into one.  chemlean knows it for every real pair; no
    assumption on the signs of X and Y is made or needed.
    """
    return show(abs(X) * abs(Y) == abs(X * Y))


@theorem
def the_product_of_the_absolute_values():
    """Under q != 0:

        |gamma - a/q| |gamma' - a/q| q^2
            = |(gamma gamma') q^2 - a q (gamma + gamma') + a^2|.

    Multiply the two absolute values into |(gamma - a/q)(gamma' - a/q)|, expand the product into
    gamma gamma' - (a/q)(gamma + gamma') + a^2/q^2, and carry the factor q^2 inside the absolute
    value, which q^2 >= 0 allows.  Every step is exact.  This is the whole of the single step
    except for reading the two symmetric relations off gamma and gamma' themselves.
    """
    with given(q != 0):
        u = abs(gamma - a / q)
        v = abs(gamma_prime - a / q)
        return show(
            u * v * q**2 == abs((gamma * gamma_prime) * q**2 - a * q * (gamma + gamma_prime) + a**2)
        )


@theorem
def the_symmetric_substitution():
    """At gamma + gamma' = -1 and gamma gamma' = -1:

        |(-1) q^2 - a q (-1) + a^2| = |a^2 + a q - q^2|.

    The symmetric values are named here by fresh reals s and p set to -1, so the substitution is
    an ordinary algebraic claim with the rational witness s = p = -1.  It is the arithmetic the
    two relations perform on the right side, and nothing else.
    """
    s, p = unknown("s"), unknown("p")
    with given(s == -1, p == -1):
        return show(abs(p * q**2 - a * q * s + a**2) == abs(a**2 + a * q - q**2))


@theorem
def the_conclusion_in_symmetric_variables():
    """Under q != 0, s = -1, p = -1, and u v q^2 = |p q^2 - a q s + a^2|:

        u v q^2 = |a^2 + a q - q^2|.

    This is the conclusion once the product of the two absolute values has already been written
    in the symmetric variables, as `the_product_of_the_absolute_values` writes it.  It is the
    last step of the row and is checked here so that only the instantiation of the symmetric
    values at the given gamma, gamma' is left open.
    """
    u, v = unknown("u"), unknown("v")
    s, p = unknown("s"), unknown("p")
    with given(q != 0, s == -1, p == -1, u * v * q**2 == abs(p * q**2 - a * q * s + a**2)):
        return show(
            u * v * q**2 == abs(a**2 + a * q - q**2),
            using=[abs(p * q**2 - a * q * s + a**2) == abs(a**2 + a * q - q**2)],
        )
