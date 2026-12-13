"""Exponent bookkeeping for h41-averaged-closeness-c8 (see h41-averaged-closeness-c8.md).

Joins by reading, not checked here (the markdown lists them as R1 to R5):
  R1  the scaled slow field of the truncated normal form (note 183 (1)) has bounded C^9 norms;
  R2  the remainder of (1), turned into a vector field in the scaled chart, is O(p^(n - kappa)) in C^9
      with kappa fixed and independent of n;
  R3  the outer orbit stays in a compact regular domain and the outer angle runs at a rate
      bounded below;
  R4  t is an exact first integral of the truncated system and z_*(t) is its exact fixed point;
  R5  the physical return map of note 184 is the return map of the normalized system.
The calculus steps (Duhamel formula, Faa di Bruno, Gronwall) are hand proofs in the markdown;
chemlean has no analysis, so they are named `sorry`. Checked below: only powers of p.
A float run is not used.
"""

from chemlean import *


@theorem
def scaling_turns_p_minus_3_into_p_9():
    """T = t / p^12 so d/dT = p^12 d/dt. A t-derivative of omega is p^-3. Then p^12 * p^-3 = p^9."""
    p = unknown("p")
    with given(p > 0):
        return show(p**12 / p**3 == p**9)


@theorem
def higher_derivatives_in_the_scaled_variables_are_no_larger():
    """The j-th derivative in T or y gains p^(12 j) over the t-derivative: p^(12 j - 3) <= p^9 for j >= 1."""
    p = unknown("p")
    with given(p > 0, p <= 1):
        return (
            show(p**24 / p**3 == p**21)
            and show(p**21 <= p**9)
            and show(p**36 / p**3 == p**33)
            and show(p**33 <= p**9)
        )


@theorem
def lambda_row_loses_one_more_power_than_the_slow_rows():
    """One p^-3 from the lambda row of D Phi_0, then p^-3 per derivative of the argument.

    Slow rows: eps p^(-3 k). Lambda row: eps p^(-3 (k + 1)). For k = 8 these are 24 and 27.
    """
    p = unknown("p")
    with given(p > 0):
        return (
            show(p**-3 * p**-3 * p**-3 * p**-3 * p**-3 * p**-3 * p**-3 * p**-3 == p**-24)
            and show(p**-24 * p**-3 == p**-27)
            and show(3 * 8 == 24)
            and show(3 * (8 + 1) == 27)
        )


@theorem
def choice_of_order_for_the_c8_statement():
    """eps = p^(n - kappa). Error in the lambda row is p^(n - kappa - 27). Take n = N + kappa + 27.

    Exponents must be numbers; kappa = 6 and N = 4, 8, 12 are checked. The rule is plain addition.
    Also eps p^(-3 k) <= 1 for k = 8 holds, since n - kappa = N + 27 >= 24.
    """
    p = unknown("p")
    with given(p > 0, p <= 1):
        return (
            show(p**37 / p**6 / p**27 == p**4)
            and show(p**41 / p**6 / p**27 == p**8)
            and show(p**45 / p**6 / p**27 == p**12)
            and show(p ** (4 + 27) * p**-24 == p**7)
            and show(p**7 <= 1)
        )


@theorem
def h41_interface_budget():
    """H41 divides the normal displacement by p^12 (y = displacement / p^12), so r(x, 0) is the
    C^8 difference over p^12. Its T and y derivatives only gain. With kappa = 6, loss 27 on the lambda
    row and 24 on the others, the loss on y is 24 + 12 = 36 and the loss on lambda is 27.

    Then n = (M + 7) + 6 + 36 gives r(x, 0) = O(p^(M + 7)), and M + 7 > M + 6 as note 184 asks
    (N > M + 6). Checked for M = 10 (n = 59) and M = 20 (n = 69).
    """
    p = unknown("p")
    with given(p > 0):
        return (
            show(p**59 / p**6 / p**24 / p**12 == p**17)
            and show(p**69 / p**6 / p**24 / p**12 == p**27)
            and show(10 + 7 > 10 + 6)
            and show(20 + 7 > 20 + 6)
        )


@theorem
def exact_lambda_derivatives_stay_below_p9():
    """H41 needs derivatives of F - id, orders 1 to 7, of size p^9. The exact map adds the C^8 error
    p^(n - kappa - 27). That is at most p^9 once n - kappa - 27 >= 9, e.g. n = 59, kappa = 6: p^26."""
    p = unknown("p")
    with given(p > 0, p <= 1):
        return show(p**59 / p**6 / p**27 == p**26) and show(p**26 <= p**9)


@theorem
def the_remainder_vector_field_is_c9_small_with_fixed_loss():
    """R2: the C^9 norm of the remainder, in scaled variables and theta-time, is p^(n - kappa)."""
    return sorry(
        "derivative bounds of the remainder of note 183 (1) in the scaled chart; note 183 states "
        "'same error estimates hold with any preassigned finite number of derivatives'; kappa is "
        "independent of n because the scalings do not depend on n (hand join R2)"
    )


@theorem
def the_truncated_field_is_bounded_in_c9_in_the_scaled_chart():
    """R1 and R3: Lambda and V of the theta-time system have C^9 norms bounded uniformly in p, the
    outer eccentricity is in 0 < a0 <= |A| <= a1 < 1 and the outer angle rate is at least theta_min."""
    return sorry("hand joins R1 and R3: note 183 sections 1 and 2, note 184 section 2; not shown")


@theorem
def duhamel_formula_and_the_c8_difference_estimate():
    """Phi_eps - Phi_0 = int DPhi_0(2 pi - r, Phi_eps(r)) eps Y(Phi_eps(r)) dr, and its k-th derivative
    is at most C eps p^(-3 k) in the slow rows, C eps p^(-3 (k+1)) in the lambda row (k <= 8)."""
    return sorry(
        "calculus: chain rule, Faa di Bruno, Gronwall on the triangular variational system; "
        "hand proof in sections 5 and 6 of the markdown"
    )
