"""Micro-obligation g3296 for consumer HMS-02 (child h5-hyperbolic-max-step, see m2-g3296.md).

Exact hypotheses:
    a > 0;  a <= G;  G <= 1/8;  th > 0;  th <= 1/8;  M > 0;  eps >= 0;
    v_lin = (1 + a) * M;  v >= v_lin - (th * a * M + eps).
Exact conclusion:
    v >= (1 - 2 * G) * M - eps.
Single step:
    v >= (1 + a) * M - th * a * M - eps, and the coefficient gap
    (1 + a - th * a) - (1 - 2 * G) = 2 * G + a * (1 - th) >= 0,
    which the positive M carries to the row.

The inequality v >= v_lin - (th*a*M + eps) is the reverse-triangle-shaped step of the row:
v sits at most th*a*M + eps below v_lin.  What this program checks is the scalar consequence
of that step, so the arithmetic is the coefficient comparison above.  G <= 1/8, th > 0 and
eps >= 0 are not needed by the scalar chain but are kept because they are exactly the row's
antecedents.

Joins made by reading: none.  The claim is exact order arithmetic over the real unknowns
below; no flow, hand join, cited source, A06 integral, A15 trigonometry, wave composition or
float run is used.  Every number is exact.  No `sorry`.
"""

from fractions import Fraction as Q

from chemlean import *

a = unknown("a")
G = unknown("G")
th = unknown("th")
M = unknown("M")
eps = unknown("eps")
v = unknown("v")
v_lin = unknown("v_lin")


@theorem
def the_coefficient_gap_is_nonnegative():
    """a > 0, a <= G, th <= 1/8  =>  2*G + a*(1 - th) >= 0.

    This is the row's gap (1 + a - th*a) - (1 - 2*G).  From a > 0 and a <= G,
    G > 0, so 2*G > 0.  From th <= 1/8, 1 - th >= 7/8 > 0, so a*(1 - th) > 0.
    A sum of two positive terms is positive.
    """
    with given(a > 0, a <= G, th <= 1 / 8):
        return show(2 * G + a * (1 - th) >= 0)


@theorem
def the_expanded_floor_clears_the_target():
    """M > 0 and 2*G + a*(1 - th) >= 0
    =>  (1 + a)*M - th*a*M - eps >= (1 - 2*G)*M - eps.

    The difference of the two sides is (2*G + a*(1 - th))*M, a nonnegative factor
    times the positive M.  The eps terms cancel.
    """
    with given(M > 0, 2 * G + a * (1 - th) >= 0):
        return show((1 + a) * M - th * a * M - eps >= (1 - 2 * G) * M - eps)


@theorem
def the_row_reaches_the_expanded_floor():
    """v_lin = (1 + a)*M and v >= v_lin - (th*a*M + eps)
    =>  v >= (1 + a)*M - th*a*M - eps.

    Substitute the value of v_lin in the row bound.
    """
    with given(v_lin == (1 + a) * M, v >= v_lin - (th * a * M + eps)):
        return show(v >= (1 + a) * M - th * a * M - eps)


@theorem
def g3296():
    """The micro-obligation under exactly its hypotheses.

    The three lemmas above are the named links of the step: the coefficient gap, its
    carry across the positive M, and the rewrite through v_lin = (1 + a)*M.  The final
    claim is checked by the prover directly from exactly the row's antecedents, so the
    evidence lists only those antecedents and not any derived fact.
    """
    with given(
        a > 0,
        a <= G,
        G <= 1 / 8,
        th > 0,
        th <= 1 / 8,
        M > 0,
        eps >= 0,
        v_lin == (1 + a) * M,
        v >= v_lin - (th * a * M + eps),
        example=[
            a == Q(1, 8),
            Q(1, 8) == G,
            th == Q(1, 8),
            Q(1) == M,
            eps == Q(0),
            v == Q(71, 64),
            v_lin == Q(9, 8),
        ],
    ):
        return show(v >= (1 - 2 * G) * M - eps)


A0 = Q(1, 8)
G0 = Q(1, 8)
TH0 = Q(1, 8)
M0 = Q(1)
EPS0 = Q(0)
V_LIN0 = (1 + A0) * M0
V0 = V_LIN0 - (TH0 * A0 * M0 + EPS0)


@theorem
def an_exact_instance_meets_the_hypotheses_and_conclusion():
    """a = 1/8, G = 1/8, th = 1/8, M = 1, eps = 0, v_lin = 9/8, v = 71/64.

    Every antecedent holds, and the conclusion holds with equality on the row bound.
    This is an exact rational instance, not a float.
    """
    return (
        A0 > 0
        and A0 <= G0
        and Q(1, 8) >= G0
        and TH0 > 0
        and Q(1, 8) >= TH0
        and M0 > 0
        and EPS0 >= 0
        and V_LIN0 == (1 + A0) * M0
        and V0 >= V_LIN0 - (TH0 * A0 * M0 + EPS0)
        and V0 >= (1 - 2 * G0) * M0 - EPS0
    )


# Prints:
#
#     g3296 checked
#
@main
def show_it():
    print("g3296 checked")
