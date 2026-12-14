"""Micro-obligation g1182 for H74-B03 (see m2-g1182.md).

Exact hypotheses:

    D <= -delta,   D = -rho * B / p^2 + E,   |E| <= delta/2,
    rho > 0,   p > 0,   delta > 0.

Exact conclusion:

    -rho * B / p^2 <= -delta/2 < 0,  hence  B > 0.

Single step: -rho * B / p^2 = D - E <= -delta + delta/2 = -delta/2 < 0;
dividing by -rho/p^2 < 0 gives B > 0.

`rho`, `p` and `delta` are declared `above=0`: that is the same positivity the
`given` list carries explicitly, used so the prover's sign machinery can form
and orient the quotient `-rho * B / p^2`.  It adds no assumption beyond the
three hypotheses `rho > 0`, `p > 0`, `delta > 0`, which are also in the `given`
list, so the antecedent set is exactly the micro-implication's.

Joins made by reading: none. The claim is one linear order step followed by a
division by the negative number -rho/p^2, all over the reals. There is no flow,
no join, no cited source, no definite integral (A06), no trigonometry (A15) and
no wave composition. No float run is used.
"""

from chemlean import *

# Exactly the antecedents of the micro-implication.  `above=0` states the same
# positivity as the explicit `rho > 0`, `p > 0`, `delta > 0` givens below.
D = unknown("D")
B = unknown("B")
E = unknown("E")
rho = unknown("rho", above=0)
p = unknown("p", above=0)
delta = unknown("delta", above=0)


@theorem
def g1182_the_polar_quotient_is_below_minus_half_delta():
    """`-rho*B/p^2 <= -delta/2 < 0` from the givens.

    Rearranged, `D = -rho*B/p^2 + E` gives `-rho*B/p^2 = D - E`.
    `D <= -delta` and `E >= -delta/2` (from `|E| <= delta/2`) give
    `D - E <= -delta + delta/2 = -delta/2`; and `delta > 0` gives
    `-delta/2 < 0`.
    """
    with given(
        D <= -delta,  # noqa: SIM300
        D == -rho * B / p**2 + E,  # noqa: SIM300
        abs(E) <= delta / 2,
        rho > 0,
        p > 0,
        delta > 0,
    ):
        return show(-rho * B / p**2 <= -delta / 2) and show(-delta / 2 < 0)


@theorem
def g1182_the_polar_b_coefficient_is_positive():
    """`B > 0` from the givens.

    `-rho*B/p^2 <= -delta/2 < 0` and `-rho/p^2 < 0`; dividing the inequality by
    the negative number `-rho/p^2` reverses it and gives `B > 0`.
    """
    with given(
        D <= -delta,  # noqa: SIM300
        D == -rho * B / p**2 + E,  # noqa: SIM300
        abs(E) <= delta / 2,
        rho > 0,
        p > 0,
        delta > 0,
    ):
        return show(
            B > 0,
            using=[-rho * B / p**2 <= -delta / 2, -delta / 2 < 0],
        )
