"""Micro-obligation g1454, for consumers H77R-09 and H77-30 (child h77-degenerate-apsidal-cases).

The exact claim, as given:

    H:  K > 0;  T > 0;  T <= K;  rho > 0;  K D = rho T (K - T/2).
    C:  K D >= rho K T/2.
    Step: T <= K gives K - T/2 >= K/2; multiply by rho T > 0; substitute K D.

The algebra of the single step, written out.  From `T <= K`,

    K - T/2 - K/2 = (K - T)/2 >= 0,   so   K - T/2 >= K/2.

Since `rho > 0` and `T > 0`, the product `rho T` is positive, and multiplying the last
inequality by it keeps the order:

    rho T (K - T/2) >= rho T (K/2) = rho K T/2.

The hypothesis `K D = rho T (K - T/2)` replaces the left side by `K D`, giving `K D >= rho K T/2`.
The gap is also written in closed form below: `K D - rho K T/2 = rho T (K - T)/2`, which is a
product of the nonnegative `K - T` and the positive `rho T`.

JOINS MADE BY READING: none.  Every step is exact real arithmetic checked by chemlean's own
search: the linear half-floor bound, the multiplication of an inequality by the positive product
`rho T`, and the substitution of the identity `K D = rho T (K - T/2)`.  No source is used as a
step of proof, no float appears, there is no definite integral (A06), no trigonometry (A15), no
wave-integral or other composition, and no `sorry`.  No hand join, and no case is dropped: the
antecedents `K > 0, T > 0, T <= K, rho > 0, K D = rho T (K - T/2)` are exactly those of the
micro-implication, carried one for one in `given` by the theorem `g1454_exactly`.
"""

from chemlean import *

K, T, rho, D = (unknown(name) for name in ("K", "T", "rho", "D"))


@theorem
def the_gap_in_closed_form():
    """The substitution identity: with `K D = rho T (K - T/2)`,

        K D - rho K T/2 = rho T (K - T)/2.

    Expanding `rho T (K - T/2) = rho T K - rho T^2/2` and subtracting `rho K T/2` leaves
    `rho K T/2 - rho T^2/2 = rho T (K - T)/2`.  This is a polynomial identity in the four
    reals; it isolates exactly where the single hypothesis `K D = rho T (K - T/2)` is used.
    """
    with given(K * D == rho * T * (K - T / 2)):  # noqa: SIM300 (as stated)
        return show(K * D - rho * K * T / 2 == rho * T * (K - T) / 2)


@theorem
def the_half_floor_holds_under_T_le_K():
    """The first half of the step: `T <= K` gives `K - T/2 >= K/2`.

    `K - T/2 - K/2 = (K - T)/2`, and `K - T >= 0` is `T <= K`.  Linear arithmetic; no
    positivity of either side is assumed beyond the stated order.
    """
    with given(T <= K):
        return show(K - T / 2 >= K / 2)


@theorem
def the_positive_factor_keeps_the_order():
    """The second half of the step: with `rho > 0`, `T > 0` and `T <= K`,

        rho T (K - T/2) >= rho T (K/2).

    By `the_half_floor_holds_under_T_le_K`, `K - T/2 >= K/2 >= 0`; and `rho T > 0` is the
    product of two positive numbers.  Multiplying a true inequality by a positive factor keeps
    its direction.  The right side is `rho K T/2`.
    """
    with given(rho > 0, T > 0, T <= K):
        return show(rho * T * (K - T / 2) >= rho * T * (K / 2))


@theorem
def substituting_the_product_identity_gives_the_bound():
    """The single step composed: with `rho > 0`, `T > 0`, `T <= K` and `K D = rho T (K - T/2)`,

        K D >= rho K T/2.

    From `the_positive_factor_keeps_the_order`, `rho T (K - T/2) >= rho T (K/2) = rho K T/2`;
    the hypothesis `K D = rho T (K - T/2)` replaces the left side.  `K > 0` is not needed for
    this step and is carried only in the exact-form theorem below.
    """
    with given(
        rho > 0,
        T > 0,
        T <= K,
        K * D == rho * T * (K - T / 2),  # noqa: SIM300 (as stated)
        example=[K == 1, T == 1 / 2, rho == 1, D == 3 / 8],
    ):
        return show(K * D >= rho * K * T / 2)  # noqa: SIM300 (as stated)


@theorem
def g1454_exactly():
    """g1454, exactly: with `K > 0`, `T > 0`, `T <= K`, `rho > 0` and `K D = rho T (K - T/2)`,

        K D >= rho K T/2.

    The five antecedents are written one for one, exactly those of the micro-implication.  The
    conclusion is the single inequality of the obligation.  `K > 0` matches the antecedent list
    even though the displayed step uses only `T <= K` and `rho T > 0`.
    """
    with given(
        K > 0,
        T > 0,
        T <= K,
        rho > 0,
        K * D == rho * T * (K - T / 2),  # noqa: SIM300 (as stated)
        example=[K == 1, T == 1 / 2, rho == 1, D == 3 / 8],
    ):
        return show(K * D >= rho * K * T / 2)  # noqa: SIM300 (as stated)
