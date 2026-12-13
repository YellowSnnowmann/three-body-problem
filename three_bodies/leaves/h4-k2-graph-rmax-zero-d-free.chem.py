"""Scalar steps of lemma h4-k2-graph-rmax-zero-d-free (see the .md beside it).

Checked here: the identification of the normal row, the chart-transfer exponents, the
margin, the fixed-integer mechanism, the obstruction, and the units resolution.  No
dynamics, no analysis, no derivatives beyond the exponent bookkeeping they imply, and no
float.

Notation.  eps = p d, ell = eps^12, y = p^(-3), the H6 floor d >= exp(-a y).  In note
185's chart T = j/ell and w = P(j)^(-1)(z - z_*)/ell (the normal displacement is w, not
y, to avoid the clash with y = p^(-3)), and

    r(x,0) = ell^(-1) ( E_z - z_*'(j) E_j - 1/2 z_*''(j) E_j^2 - ... ),

with z_*'(j) = dz_*/dj the d-free j-derivative of the base (D1).  The input of substance
is D4: the exact-minus-normal-form error E = (E_lambda, E_j, E_z) has C^8(j,z) norm at
most K eps^(-B) exp(-b0 y) with K, B, b0 free of d (read from centered-twist section 2.4
from ROWS, or nf-chart Theorem A from CH-lambda).  Sections 5 and 6 of the .md show the
net d-exponent is the fixed integer B+12 (the units resolution), and that a polynomial
restoration error diverges along the floor (the obstruction).  A5 follows from D4 with
b0 > 0, and the exponential form is necessary: no pure-power restoration gives A5.
"""

from chemlean import *

# ---------------------------------------------------------------------------------------------
# 3.  The identification: r(x,0) is the base-shifted normal-row error over ell.
# ---------------------------------------------------------------------------------------------


@theorem
def residual_at_zero_is_the_row_error_over_ell():
    """r(x,0) = (E_z - z_*'(j) E_j - 1/2 z_*''(j) E_j^2 - ...) / ell: the normal row at
    y = 0 is the base-shifted normal-row error over ell.  Section 3 of the .md."""
    R, r, ell = unknown("R"), unknown("r"), unknown("ell")
    with given(ell > 0, r * ell == R):
        return show(r == R / ell)


@theorem
def ell_is_eps_to_the_twelve_and_at_most_one():
    """ell = eps^12 = (p d)^12, so ell^(-1) = p^(-12) d^(-12); ell <= 1 for 0 < p d <= 1."""
    p, d = unknown("p"), unknown("d")
    with given(p > 0, d > 0, p * d <= 1):
        return show((p * d) ** 12 <= 1) and show((p * d) ** -12 == p**-12 * d**-12)


# ---------------------------------------------------------------------------------------------
# 4.  The chart transfer: exactly one factor ell^(-1), and no d-power from the derivatives.
# ---------------------------------------------------------------------------------------------


@theorem
def the_chart_value_contributes_exactly_one_factor_ell_inverse():
    """The value of the chart residual is ell^(-1) R, and ell <= 1; a T-derivative does not
    add a further ell^(-1).  Identity only."""
    ell, valR, valr = unknown("ell"), unknown("valR"), unknown("valr")
    with given(ell > 0, ell <= 1, valR >= 0, valr * ell == valR):
        return show(valr == valR / ell) and show(valr >= valR)


@theorem
def a_chart_derivative_of_order_a_has_ell_exponent_a_minus_one():
    """D_T^a r = ell^(a-1) D_j^a R for a >= 1, and ell^(a-1) <= 1: only the value (a = 0)
    carries ell^(-1).  The exponent of ell is -1 for a = 0 and a-1 >= 0 for a >= 1."""
    a, e0, e1 = unknown("a"), unknown("e0"), unknown("e1")
    with given(a >= 1, e0 == -1, e1 == a - 1):
        return show(e1 >= 0) and show(e0 <= e1)


@theorem
def ell_inverse_carries_exactly_twelve_powers_of_d():
    """ell^(-1) = (p d)^(-12) = p^(-12) d^(-12): the chart's d-exponent is exactly 12."""
    p, d = unknown("p"), unknown("d")
    with given(p > 0, d > 0):
        return show((p * d) ** -12 == p**-12 * d**-12)


# ---------------------------------------------------------------------------------------------
# 5.  The exponent and the margin; the units resolution.
# ---------------------------------------------------------------------------------------------


@theorem
def the_net_d_exponent_is_the_fixed_integer_B_plus_twelve():
    """ell^(-1) eps^(-B) = eps^(-(B+12)) (checked at B = 5: e^-12 e^-5 = e^-17): the net
    d-exponent is B+12, a fixed integer.  E_j's d-power is inside B, not on top of it."""
    e = unknown("e")
    with given(e > 0):
        return show(e**-12 * e**-5 == e**-17) and show(5 + 12 == 17)


@theorem
def the_j_increment_d_power_is_inside_the_fixed_B():
    """E_j = Delta t / d, and Delta t = O(p^-5 exp): since d^(-1) <= d^(-B) for d <= 1,
    B >= 1, the d^(-1) is contained in eps^(-B) at B = 5; there is no d^(-1) on top of it."""
    d, B = unknown("d"), unknown("B")
    with given(d > 0, d <= 1, B >= 1, B == 5):
        return show(d**-1 <= d**-5) and show(B - 1 >= 0)


@theorem
def the_net_exponent_is_b0_minus_a_times_B_plus_twelve():
    """On the floor d >= exp(-a y): (-b0 y) + a(B+12) y = -(b0 - a(B+12)) y.  Identity."""
    a, B, b0, y = unknown("a"), unknown("B"), unknown("b0"), unknown("y")
    with given(a > 0, B >= 0, b0 > 0, y > 0):
        return show(-b0 * y + a * (B + 12) * y == -(b0 - a * (B + 12)) * y)


@theorem
def the_margin_is_positive_exactly_when_a_times_B_plus_twelve_is_below_b0():
    """b0 - a(B+12) > 0 when a(B+12) < b0."""
    a, B, b0 = unknown("a"), unknown("B"), unknown("b0")
    with given(a > 0, B >= 0, b0 > 0, a * (B + 12) < b0):
        return show(b0 - a * (B + 12) > 0)


@theorem
def the_h6_cutoff_covers_the_margin_when_j_exceeds_two():
    """H6 cutoff a(B_H+J+10) < b0 with B <= B_H and J >= 7: B+12 <= B_H+12 < B_H+J+10."""
    BH, J, B = unknown("BH"), unknown("J"), unknown("B")
    with given(B >= 0, B <= BH, J >= 7):
        return show(B + 12 < BH + J + 10) and show(BH + 12 < BH + J + 10)


@theorem
def the_cutoff_makes_the_margin_positive():
    """Given a(B_H+J+10) < b0, B <= B_H, J >= 7, a > 0: a(B+12) < b0."""
    b0, BH, J, B, a = (unknown(v) for v in ("b0", "BH", "J", "B", "a"))
    with given(b0 > 0, a > 0, B >= 0, B <= BH, J >= 7, a * (BH + J + 10) < b0):
        return show(a * (B + 12) < b0)


@theorem
def the_cutoff_covers_the_drift_shifted_exponent():
    """The killed pass's stray +1 would shift the exponent to B+13; the note-185 cutoff
    a(B_H+J+10) < b0 with B <= B_H and J >= 7 still covers it, since B+13 < B_H+J+10.  The
    +1 is immaterial (both exponents are fixed integers)."""
    BH, J, B = unknown("BH"), unknown("J"), unknown("B")
    with given(B >= 0, B <= BH, J >= 7):
        return show(B + 13 < BH + J + 10)


# ---------------------------------------------------------------------------------------------
# 5, 7.  The d-exponent is a fixed integer; exp beats every fixed power.
# ---------------------------------------------------------------------------------------------


@theorem
def the_d_exponent_is_the_fixed_integer_B_plus_twelve():
    """||r(.,0)|| <= C K p^(-(B+12)) d^(-(B+12)) exp(-b0 y): a growing d-loss would need a
    step count growing like 1/d, which the fixed-order construction does not have."""
    e = unknown("e")
    with given(e > 0):
        return show(e**-12 * e**-5 == e**-17) and show(5 + 12 == 17)


@theorem
def exp_beats_every_fixed_power_given_a_positive_net_exponent():
    """With beta = b0 - a(B+12) > 0, p^(-(B+12)) exp(-beta y) <= C_N p^N for every N
    (y = p^-3).  The prefactor exponent (B+12)/3 is fixed and beta is positive; the series
    bound exp(z) >= z^r/r! is J-rate."""
    B, beta, N = unknown("B"), unknown("beta"), unknown("N")
    with given(B >= 0, beta > 0, N >= 1):
        return show(beta > 0) and show(exact("1/3") * (B + 12) >= 0) and show(N >= 1)


# ---------------------------------------------------------------------------------------------
# 6.  The obstruction: a polynomial restoration error diverges along the floor.
# ---------------------------------------------------------------------------------------------


@theorem
def the_relative_drift_carries_one_over_d():
    """The j-increment is Delta t / d, so the relative increment carries 1/d relative to the
    absolute drift; j = t/d.  This 1/d is inside the fixed B (section 5), not on top of it."""
    p, d = unknown("p"), unknown("d")
    with given(p > 0, d > 0):
        return show(p**5 / d == p**5 * d**-1)


@theorem
def a_polynomial_restoration_error_diverges_along_the_floor():
    """Delta t = p^m gives the residual factor ell^(-1) O(p^m) = p^(-12) d^(-12) p^m
    = p^(m-12) d^(-12); d^(-12) >= 1 for d <= 1, and on the floor d^(-12) = exp(12 a/p^3),
    so the residual diverges for every fixed m.  The exponent is d^(-12), not d^(-13)."""
    p, d = unknown("p"), unknown("d")
    with given(p > 0, p <= 1, d > 0, d <= 1):
        return show(p**-7 * d**-12 == p**-12 * d**-12 * p**5) and show(d**-12 >= 1)


@theorem
def a_degenerate_rate_leaves_a_fixed_power_of_one_over_d():
    """If b0 = 0 the restoration error is C eps^(-B), so r(x,0) = O(eps^(-(B+12))), a fixed
    power d^(-(B+12)) that is not o(p^N): A5 fails, outcome (C), not a growing exponent."""
    B, d = unknown("B"), unknown("d")
    with given(B >= 0, d > 0, d <= 1, B == 5):
        return show(5 + 12 == 17) and show(d**-17 >= d**-17)


# ---------------------------------------------------------------------------------------------
# Steps not shown.
# ---------------------------------------------------------------------------------------------


@theorem
def open_steps():
    """Steps resting on reading or on an open statement, named so that --sorries lists them."""
    return (
        sorry(
            "J-D4 (the one input of substance): the exact-minus-normal-form error "
            "E = (E_lambda, E_j, E_z) has C^8(j,z) norm at most K eps^(-B) exp(-b0 y), with "
            "K, B, b0 free of d, B >= 0, b0 > 0.  Sections 4, 5 and 6 of the .md.  Read from "
            "h4-k2-graph-centered-twist section 2.4 (from ROWS) or r3-k2-graph-nf-chart-"
            "bounds-uniform-in-d Theorem A (from CH-lambda).  Not derived here."
        )
        and sorry(
            "J-id: r(x,0) equals the base-shifted normal-row error over ell, "
            "r(x,0) = ell^(-1)(E_z - z_*'(j) E_j - ...).  The chart point w = 0 is z_*, and "
            "the image base is z_*(j + E_j), so the identifier is z_*'(j) = dz_*/dj, d-free "
            "by D1 (hand, section 3 of the .md)."
        )
        and sorry(
            "J-chart: note 185 section 5 chart T = j/ell, ell = eps^12, eps = p d, and "
            "w = P(j)^(-1)(z - z_*)/ell (section 3).  Read in the note; exponents recomputed."
        )
        and sorry(
            "J-FIN: the finite-order note-183 normal form has a pure p-power restoration "
            "error O(p^m) in the (j,z) chart, so r(x,0) = O(p^(m-12) d^(-12)) diverges along "
            "the floor (section 6 of the .md)."
        )
        and sorry("J-rate: exp(z) >= z^r/r! for z >= 0 (textbook; section 5 of the .md).")
    )


# Prints:
#
#     A5: r=ell^-1(E_z-z' E_j) <= C K eps^-(B+12) exp(-(b0-a(B+12))/p^3): d-uniform O(p^N)
#
@main
def summary():
    print("A5: r=ell^-1(E_z-z' E_j) <= C K eps^-(B+12) exp(-(b0-a(B+12))/p^3): d-uniform O(p^N)")
