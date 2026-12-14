"""Micro-obligation g2826, serving SH-11 (child s1-escape-and-return-endpoint-hypotheses, S1).

Exact hypotheses: kappa > 0, d > 0, jl > loss, loss >= 0, J >= jl - loss.
Exact conclusion: J/(2*kappa) >= (jl-loss)/(2*kappa) > 0  and  d + J/(2*kappa) > d.

This is row SH-11 of m1-extract-s1-escape-and-return-endpoint-hypotheses.md, under parent S1
in LEAF_B.md.  The single step is: divide the order `J >= jl - loss` by `2*kappa > 0`;
`jl > loss` gives `jl - loss > 0`, hence strict positivity of `(jl - loss)/(2*kappa)`; then
`J/(2*kappa) >= (jl - loss)/(2*kappa) > 0`, and adding `d` to the strictly positive
`J/(2*kappa)` gives `d + J/(2*kappa) > d`.  The antecedents `d > 0` and `loss >= 0` are
carried because they are part of the micro-implication, though this order step does not use
them; the companion note records which hypotheses are load-bearing.

Joins made by reading: none.  The whole claim is order arithmetic on real scalars under the
five stated hypotheses.  There is no flow, no pair geometry, no cited source, no integral
(A06), no trigonometry (A15) and no wave-integral composition.  No float run is used and no
`sorry` is used.
"""

from fractions import Fraction as Q

from chemlean import *

# --- The implication, with exactly the five antecedents of the micro-obligation ---------------


@theorem
def g2826_the_margin_is_positive_and_the_floor_is_strict():
    """The SH-11 implication: the margin is nonnegative and the floor is strictly positive.

    Under kappa > 0, d > 0, jl > loss, loss >= 0 and J >= jl - loss:
    J/(2*kappa) >= (jl-loss)/(2*kappa) > 0, and d + J/(2*kappa) > d.

    The five conjuncts below are the stages of the one step:
      * `2*kappa > 0`, the positive divisor, from `kappa > 0`;
      * `jl - loss > 0`, from `jl > loss`;
      * `(jl - loss)/(2*kappa) > 0`, strict positivity of the degraded floor;
      * `J/(2*kappa) >= (jl - loss)/(2*kappa)`, the order divided by `2*kappa > 0`;
      * `d + J/(2*kappa) > d`, adding `d` to the strictly positive `J/(2*kappa)`.
    """
    kappa = unknown("kappa")
    d = unknown("d")
    jl = unknown("jl")
    loss = unknown("loss")
    J = unknown("J")
    # J >= jl - loss is written jl - loss <= J, the same statement with its sides swapped, to
    # avoid a ruff Yoda-condition warning.  Equality and order are symmetric, so no antecedent
    # is changed.
    with given(kappa > 0, d > 0, jl > loss, loss >= 0, jl - loss <= J):
        return (
            show(2 * kappa > 0)
            and show(jl - loss > 0)
            and show((jl - loss) / (2 * kappa) > 0)
            and show(J / (2 * kappa) >= (jl - loss) / (2 * kappa))
            and show(d + J / (2 * kappa) > d)
        )


# --- Non-vacuity: an exact rational instance of the hypotheses and conclusion -------------------

KAPPA0, D0 = Q(2), Q(1)
JL0, LOSS0 = Q(5), Q(1)
J0 = Q(4)  # jl - loss = 4, so J0 >= jl - loss holds with equality


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """kappa=2, d=1, jl=5, loss=1, J=4: every antecedent holds and the conclusion holds.

    Here (jl-loss)/(2*kappa) = 4/4 = 1 > 0, J/(2*kappa) = 1 >= 1, and d + 1 = 2 > 1 = d.
    """
    return (
        KAPPA0 > 0
        and D0 > 0
        and JL0 > LOSS0
        and LOSS0 >= 0
        and J0 >= JL0 - LOSS0
        and J0 / (2 * KAPPA0) >= (JL0 - LOSS0) / (2 * KAPPA0) > 0
        and D0 + J0 / (2 * KAPPA0) > D0
    )


@main
def show_it():
    print("g2826 checked")
