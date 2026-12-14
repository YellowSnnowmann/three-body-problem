"""Canonical micro-obligation g3295 for consumer h5-hyperbolic-max-step (row HMS-01).

The exact statement is row HMS-01 of
[m1-extract-h5-hyperbolic-max-step.md](m1-extract-h5-hyperbolic-max-step.md). Ledger entry:
undefined.

Exact hypotheses (all of them, and nothing else):

    a > 0;  a <= G;  G <= 1/8;  th > 0;  th <= 1/8;  M > 0;  eps >= 0;
    v_lin = (1 - a) * M;
    v >= v_lin - (th * a * M + eps).

Exact conclusion:

    v >= (1 - 2*G) * M - eps.

Single step, the one in row HMS-01:

    v >= (1 - a)*M - th*a*M - eps                   (reverse triangle, v_lin substituted)
    (1 - a - th*a) - (1 - 2G) = 2G - a*(1 + th)
                              >= 2G - G*(9/8) = 7G/8 > 0.

WHAT THIS FILE PROVES
  * `reverse_triangle_step`: the row bound with `v_lin = (1 - a)*M` substituted gives
    `v >= (1 - a - th*a)*M - eps`.
  * `coefficient_gap_before_rounding`: from `a > 0`, `a <= G`, `G <= 1/8`, `th > 0`,
    `th <= 1/8`, the coefficient gap is at least `7G/8`.
  * `seventh_eighths_positive`: `a > 0` and `a <= G` give `7G/8 > 0`.
  * `coefficient_gap`: those two bounds give `1 - a - th*a >= 1 - 2G`.
  * `scaled_gap`: multiplying by `M > 0` preserves the coefficient inequality.
  * `g3295`: the micro-obligation itself, under exactly the nine antecedents, giving
    `v >= (1 - 2G)*M - eps`.
  * `an_exact_instance_meets_the_hypotheses_and_conclusion`: an exact rational instance.

WHAT THIS PROGRAM DOES NOT CLAIM
  * It does not close child `h5-hyperbolic-max-step` or H5. It is one scalar comparison of a
    component magnitude with the row linearisation; the dynamical joins J1 and J2 of the child
    stay open.
  * No `sorry`, no hand join, no cited source, no A06 (FTC2), no A15 (symbolic trigonometry),
    no wave-integral composition, and no float. No desired conclusion is written as a
    hypothesis, and no case is weakened or dropped.

Joins made by reading: none. Every step is exact real algebra and order arithmetic checked by
chemlean.
"""

from chemlean import *

# The seven quantities the claim names are free real unknowns. The only facts about them are
# the nine antecedents written in `given` in `g3295` below.
a = unknown("a")
G = unknown("G")
th = unknown("th")
M = unknown("M")
eps = unknown("eps")
v = unknown("v")
v_lin = unknown("v_lin")

# One exact model meeting all nine antecedents: a = G = th = 1/8, M = 1, eps = 0,
# v_lin = (1 - a)*M = 7/8, v = 1. It also meets the conclusion, so the implication is not
# vacuous. It is a consistency witness, not evidence for the claim, which is proved for every
# real assignment meeting the antecedents.
EXAMPLE = [
    a == 1 / 8,
    G == 1 / 8,
    th == 1 / 8,
    M == 1,
    eps == 0,
    v_lin == 7 / 8,
    v == 1,
]


@theorem
def reverse_triangle_step():
    """v_lin = (1-a)*M and v >= v_lin - (th*a*M + eps) give v >= (1-a-th*a)*M - eps.

    This is the reverse triangle step: substitute the row form for v_lin, then collect the
    terms in `M`. No sign of anything is needed; it is an identity plus one inequality.
    """
    with given(
        v_lin == (1 - a) * M,
        v >= v_lin - (th * a * M + eps),
        example=EXAMPLE,
    ):
        return show(v >= (1 - a - th * a) * M - eps)


@theorem
def coefficient_gap_before_rounding():
    """a>0, a<=G, G<=1/8, th>0, th<=1/8 give 2G - a*(1+th) >= 7G/8.

    `a <= G` and `th <= 1/8` give `a*(1 + th) <= G*(9/8)`, so
    `2G - a*(1 + th) >= 2G - G*(9/8) = 7G/8`.
    """
    with given(
        a > 0,
        a <= G,
        G <= 1 / 8,
        th > 0,
        th <= 1 / 8,
        example=[a == 1 / 8, G == 1 / 8, th == 1 / 8],
    ):
        return show(2 * G - a * (1 + th) >= 7 * G / 8)


@theorem
def seventh_eighths_positive():
    """a>0 and a<=G give G>0, hence 7G/8 > 0."""
    with given(a > 0, a <= G, example=[a == 1 / 8, G == 1 / 8]):
        return show(7 * G / 8 > 0)


@theorem
def coefficient_gap():
    """2G - a*(1+th) >= 7G/8 and 7G/8 > 0 give 1-a-th*a >= 1-2G.

    The two sides differ by `2G - a*(1 + th)`, which is positive.
    """
    with given(
        2 * G - a * (1 + th) >= 7 * G / 8,
        7 * G / 8 > 0,
        example=[a == 1 / 8, G == 1 / 8, th == 1 / 8],
    ):
        return show(1 - a - th * a >= 1 - 2 * G)


@theorem
def scaled_gap():
    """M > 0 and 1-a-th*a >= 1-2G give (1-a-th*a)*M >= (1-2G)*M."""
    with given(
        M > 0,
        1 - a - th * a >= 1 - 2 * G,
        example=[a == 1 / 8, G == 1 / 8, th == 1 / 8, M == 1],
    ):
        return show((1 - a - th * a) * M >= (1 - 2 * G) * M)


@theorem
def g3295():
    """a>0, a<=G, G<=1/8, th>0, th<=1/8, M>0, eps>=0, v_lin=(1-a)*M,
    v >= v_lin-(th*a*M+eps)  ==>  v >= (1-2G)*M - eps.

    The exact conclusion of g3295. The reverse triangle step gives
    `v >= (1-a-th*a)*M - eps`; the coefficient gap gives `1-a-th*a >= 1-2G`; multiplying by
    `M > 0` gives `(1-a-th*a)*M >= (1-2G)*M`. Chaining the two lower bounds finishes it.
    The conclusion is not among the givens.
    """
    with given(
        a > 0,
        a <= G,
        G <= 1 / 8,
        th > 0,
        th <= 1 / 8,
        M > 0,
        eps >= 0,
        v_lin == (1 - a) * M,
        v >= v_lin - (th * a * M + eps),
        example=EXAMPLE,
    ):
        return show(
            v >= (1 - 2 * G) * M - eps,
            using=[
                reverse_triangle_step,
                coefficient_gap_before_rounding,
                seventh_eighths_positive,
                coefficient_gap,
                scaled_gap,
            ],
        )


# --- Non-vacuity: an exact instance of the hypotheses and the conclusion -----------------------

A0, G0, TH0, M0, EPS0, VLIN0, V0 = 1 / 8, 1 / 8, 1 / 8, 1, 0, 7 / 8, 1


@theorem
def an_exact_instance_meets_the_hypotheses_and_conclusion():
    """The exact rational instance a = G = th = 1/8, M = 1, eps = 0, v_lin = 7/8, v = 1."""
    return (
        A0 > 0
        and A0 <= G0
        and G0 <= 1 / 8
        and TH0 > 0
        and TH0 <= 1 / 8
        and M0 > 0
        and EPS0 >= 0
        and VLIN0 == (1 - A0) * M0
        and V0 >= VLIN0 - (TH0 * A0 * M0 + EPS0)
        and V0 >= (1 - 2 * G0) * M0 - EPS0
    )


@main
def run():
    print("m2-g3295: HMS-01, a stable-row component magnitude keeps a (1-2G) floor")
    print("given a>0, a<=G, G<=1/8, th>0, th<=1/8, M>0, eps>=0, v_lin=(1-a)M,")
    print("      v >= v_lin-(th*a*M+eps); checked v >= (1-2G)*M-eps for every real solution.")
