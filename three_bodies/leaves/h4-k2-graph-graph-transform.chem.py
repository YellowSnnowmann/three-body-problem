"""Scalar checks for the direct graph transform in note 185's chart.

The proof is in h4-k2-graph-graph-transform.md. This program checks exact
arithmetic only. It does not check derivatives, functional analysis or the
three-body dynamics.

Set eps=p*d and ell=eps^12, with base T=j/ell and normal displacement y=z/ell.
A mixed twist derivative of orders (k,l) has size
ell^(k+l)*p^-3*d^(-3/2) = eps^9*ell^(k+l-1)*d^(3/2). The positive d exponent
is the correction to the old t/p^12-chart argument. A2, A3 and A4 are then
d-uniform. A5 uses the exponential restoration estimate. The direct h41
iteration supplies the exact invariant graph; no normal-form transport is used.

The one named physical input is ROWS, via the centred-twist leaf. J-frame and
J-iteration name the hand analytic joins. The literal old-chart calculation is
retained only as a warning: its power floor does not apply in this chart.
"""

from chemlean import *


@theorem
def the_rescaled_twist_derivative_has_the_right_exponents():
    """ell^(k+l) p^-3 d^-3/2 equals eps^9 ell^(k+l-1) d^3/2."""
    p, u = unknown("p"), unknown("u")
    with given(p > 0, u > 0):
        return show((p * u**2) ** 12 * p**-3 * u**-3 == (p * u**2) ** 9 * u**3)


@theorem
def higher_mixed_derivatives_are_even_smaller():
    """The additional factor for total order k+l>=1 is ell^(k+l-1)<=1.
    Consequently the first-order bound eps^9 bounds every higher order too."""
    ell, q = unknown("ell"), unknown("q")
    with given(ell > 0, ell < 1, q >= 0, q == ell**4):
        return show(q <= 1)


@theorem
def the_rescaled_A2_bound_is_below_p_to_the_nine():
    """eps^9=p^9d^9<=p^9 for d<1. No d-power floor enters A2."""
    p, d = unknown("p"), unknown("d")
    with given(p > 0, d > 0, d < 1):
        return show((p * d) ** 9 <= p**9)


@theorem
def the_old_chart_really_has_a_power_floor():
    """For contrast only: the old t/p^12 chart needs C p^4 d^-5/2<=kappa/2.
    Squaring gives p^8 d^-5<=(kappa/(2C))^2, i.e. d>=const p^(8/5)."""
    C, k, p, u = (unknown(n) for n in ("C", "k", "p", "u"))
    with given(p > 0, C > 0, k > 0, u > 0, C * p**4 * u**5 <= k / 2):
        return show(p**8 * u**10 <= (k / (2 * C)) ** 2)


@theorem
def the_A3_derivative_bound_is_eps_to_the_twelve():
    """After one T derivative the D(T) bound is ell*p^3<=ell=eps^12."""
    p, d = unknown("p"), unknown("d")
    with given(p > 0, d > 0, d < 1, p < 1):
        return show((p * d) ** 12 * p**3 <= (p * d) ** 12)


@theorem
def the_A4_Taylor_scaling_is_eps_to_the_twelve():
    """r_NF=ell Q(j,z_*+ell y). Each y derivative supplies one extra ell, so
    after the initial factor ell every term has a factor at least ell^2."""
    ell, q = unknown("ell"), unknown("q")
    with given(ell > 0, ell < 1, q == ell**3):
        return show(q <= ell)


@theorem
def the_contraction_margin_dominates_eps_to_the_nine():
    """C eps^9<=C p^9<=kappa p^5/2 when C p^4<=kappa/2."""
    C, k, p, d = (unknown(n) for n in ("C", "k", "p", "d"))
    with given(p > 0, d > 0, d < 1, C > 0, k > 0, C * p**4 <= k / 2):
        return show(1 - k * p**5 + C * (p * d) ** 9 <= 1 - k * p**5 / 2)


@theorem
def the_fixed_point_constant_is_four_C_over_kappa():
    """x<=(1-kappa p^5/2)x+2C eps^N gives x<=(4C/kappa)eps^(N-5)."""
    x, k, p, C, w = (unknown(n) for n in ("x", "k", "p", "C", "w"))
    with given(
        p > 0,
        k > 0,
        C > 0,
        x >= 0,
        x <= (1 - k * p**5 / 2) * x + 2 * C * w,
    ):
        first = show(k * p**5 * x / 2 <= 2 * C * w)
        second = show((2 * C) / (k / 2) == 4 * C / k)
        return first and second


@theorem
def two_C_prime_is_the_same_bound_after_renaming():
    """C'=2C turns 4C/kappa into 2C'/kappa."""
    C, Cprime, k = unknown("C"), unknown("Cprime"), unknown("k")
    with given(k > 0, Cprime == 2 * C):
        return show(4 * C / k == 2 * Cprime / k)


@theorem
def N_above_M_plus_sever_gives_the_ball_conditions():
    """N>=M+7 implies N>=M+6 and N-5>=M+2."""
    N, M = unknown("N"), unknown("M")
    with given(N >= M + 7):
        return show(N >= M + 6) and show(N - 5 >= M + 2)


@theorem
def five_base_derivatives_cost_eps_to_the_minus_sixty():
    """Five T-to-j derivatives in h(lambda,j/ell) cost ell^-5=eps^-60."""
    eps = unknown("eps")
    with given(eps > 0):
        return show((eps**-12) ** 5 == eps**-60)


@theorem
def eps_powers_are_stronger_than_the_same_p_powers():
    """For 0<d<1, eps^65<=p^65. The same monotonicity argument applies at every
    fixed nonnegative integer exponent used in the hand proof."""
    p, d = unknown("p"), unknown("d")
    with given(p > 0, d > 0, d < 1):
        return show((p * d) ** 65 <= p**65)


@theorem
def N_above_J_plus_sixtyfive_gives_the_j_coordinate_bound():
    """N>=J+65 implies N-65>=J."""
    N, J = unknown("N"), unknown("J")
    with given(N >= J + 65):
        return show(N - 65 >= J)


@theorem
def N_above_J_plus_seventy_gives_the_t_coordinate_bound():
    """After j-to-t unscaling, N>=J+70 gives both N-65>=J+5 and N-70>=J."""
    N, J = unknown("N"), unknown("J")
    with given(N >= J + 70):
        return show(N - 65 >= J + 5) and show(N - 70 >= J)


@theorem
def the_restoration_exponent_can_be_absorbed():
    """If Q=N+B+13 and the restoration error is o(eps^Q), then after division
    by ell=eps^12 it is o(eps^(N+B+1)); in particular it is below eps^N for
    small p. This theorem checks the exact exponent identity only."""
    Q, N, B = unknown("Q"), unknown("N"), unknown("B")
    with given(Q == N + B + 13):
        return show(Q - 12 == N + B + 1)


@theorem
def the_exponential_margin_can_supply_every_fixed_exponent():
    """For b0>a(B+Q+1), c=b0-a(B+Q+1) is positive. This is the H6 condition
    used after choosing Q=N+B+13; the exponential series then absorbs p-powers."""
    b0, a, B, Q = (unknown(n) for n in ("b0", "a", "B", "Q"))
    with given(b0 > a * (B + Q + 1)):
        return show(b0 - a * (B + Q + 1) > 0)


@theorem
def ROWS_leading_divided_return_field():
    """ROWS: the explicit leading divided return rows of note 183 and their
    differentiated small corrections, needed for D1 and D3 of the hand proof."""
    return sorry(
        "ROWS: leading divided return field (2u2+wY1/4,3u1,v,Lambda X Y1), "
        "with the differentiated small corrections of note 183; the centred-twist "
        "leaf derives D1-D4 conditional on this input"
    )


@theorem
def J_frame_uniform_block_diagonalisation():
    """J-frame: block elimination, fixed fast weight and smooth eigenbases give
    d-free C6 matrix and inverse bounds and the kappa p^5 normal gaps."""
    return sorry(
        "J-frame: uniform block diagonalisation and differentiated eigenbases "
        "from the divided rows and regular return data"
    )


@theorem
def J_iteration_geometric_C0_convergence_and_C5_limit():
    """J-iteration: A1-A6 in the eps^12 chart make h41's transform contract by
    1-kappa p^5/2 on a C6 ball, and Arzela-Ascoli gives the C5 fixed graph."""
    return sorry(
        "J-iteration: hand functional-analytic convergence and C5 limit; "
        "the exact scalar margins are checked above"
    )


@theorem
def the_direct_graph_conclusion_given_ROWS():
    """The exact d-uniform C5 invariant graph and its restricted return G follow
    by the direct transform in note 185's ell chart, not by normal-form transport."""
    return (
        ROWS_leading_divided_return_field()
        and J_frame_uniform_block_diagonalisation()
        and J_iteration_geometric_C0_convergence_and_C5_limit()
    )
