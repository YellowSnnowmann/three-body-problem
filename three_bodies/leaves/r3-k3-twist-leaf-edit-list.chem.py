"""Scalar checks for r3-k3-twist-leaf-edit-list (see r3-k3-twist-leaf-edit-list.md).

The edit list is bookkeeping. This file checks only the one new step that the list rests on:
the floor `2 C_B p^4 <= d` of h41 (B), ledger entry (i), is a t_B-chart condition. In the centred
chart the outer orbit stays bound with no power of d.

Joins by reading, not checked here (named sorries, listed by --sorries):
  CS2-exact   With F omitted, I and t are exactly constant along the flow (C8-centred leaf section 2,
              from CANON: (lambda, I) canonical and B, U free of lambda in note 185 (1)).  Read.
  U-size      |U| <= C_U p^6 xi^3 = C_U / R^3 with C_U free of p and d (note 185 (1): U = -<Psi> + O(p^12 xi^3),
              bounds kept after extracting xi^3; xi = 1/(p^2 R)).  Read, not rederived.
  B-kepler    In the changed coordinates B >= -K/R, as for the physical B (note 185 section 2).  Read.
  F-drift     With F restored, one circuit moves t by at most C p^-5 exp(-b0/p^3) (note 185 section 3).  Quoted.
  H41-rest    The other steps of h41 (B) (inner element drifts O(p^3), transverse return) carry over to the
              changed coordinates, which differ from the physical ones by O(p^6 xi^3).  Not written out.
No floats are used.  Nothing here is a float run.
"""

from chemlean import *


@theorem
def the_binding_identity_in_the_centred_chart():
    """F omitted: E = -1/(2 I^2) + rho B + U, and p^2 D = -1/(2 I^2) - E (note 185 section 1).
    So -rho B = p^2 D + U exactly.  Here h = -1/(2 I^2) and P = p^2 D."""
    E, h, rB, U, P = (unknown(v) for v in ("E", "h", "rB", "U", "P"))
    with given(E == h + rB + U, P == h - E):
        return show(-rB == P + U)


@theorem
def a_bound_orbit_needs_only_a_d_free_smallness():
    """Scaled form of the outer bound.  With x = 1/R, -rho B <= rho K x (B-kepler) and
    -rho B >= p^2 D - C_U x^3 (U-size) give rho K x + C_U x^3 >= p^2 D.
    Put x = y x*, x* = p^2 D/(2 rho K).  Then y/2 + k y^3 >= 1 with k = C_U (p^2 D)^2/(8 (rho K)^3).
    If k <= 1/2, then y >= 1, that is R <= 2 rho K/(p^2 D).  The condition k <= 1/2 reads
    C_U p^4 D^2 <= 4 (rho K)^3; with D <= 7 on the band it is a condition on p alone (no d)."""
    y, k = unknown("y"), unknown("k")
    with given(y > 0, k >= 0, k <= exact("1/2"), y / 2 + k * y**3 >= 1, example=[y == 2, k == 0]):
        return show(y >= 1)


@theorem
def the_scaling_of_the_outer_bound_is_exact():
    """The substitution of the previous theorem.  With a = rho K > 0, P = p^2 D > 0, x = y P/(2 a):
    a x + C x^3 - P = P (y/2 + k y^3 - 1) with k = C P^2/(8 a^3).  Checked as
    8 a^3 (a x + C x^3 - P) = 8 a^3 P (y/2 - 1) + C P^3 y^3."""
    a, P, C, x, y = (unknown(v) for v in ("a", "P", "C", "x", "y"))
    with given(a > 0, P > 0, 2 * a * x == y * P, example=[a == 1, P == 2, C == 0, x == 1, y == 1]):
        return show(8 * a**3 * (a * x + C * x**3 - P) == 8 * a**3 * P * (y / 2 - 1) + C * P**3 * y**3)


@theorem
def the_condition_on_k_is_free_of_d_on_the_band():
    """On the band D <= 7 (t <= 6d <= 6 d0 <= 6 and D' <= 7/6, say).  If C p^4 * 49 <= 4 a^3 then
    C p^4 D^2 <= 4 a^3.  Here q = p^4."""
    C, q, D, a3 = (unknown(v) for v in ("C", "q", "D", "a3"))
    with given(C >= 0, q >= 0, D >= 0, D <= 7, a3 > 0, 49 * C * q <= 4 * a3):
        return show(C * q * D**2 <= 4 * a3, using=[C * q >= 0])


@theorem
def the_t_b_floor_is_the_absolute_shift_against_the_margin():
    """Contrast, for the record.  In t_B, h41 (B) uses -rho B >= d p^2 - C_B p^6 and asks this to be at least
    d p^2/2: that is 2 C_B p^4 <= d (h41 section 3, read).  Scalar: from the drift bound and the margin,
    the condition is equivalent to the floor.  Here q = p^4, s = p^2 > 0."""
    d, q, CB, s = (unknown(v) for v in ("d", "q", "CB", "s"))
    with given(s > 0, q == s * s, CB >= 0, d > 0, 2 * CB * q <= d):
        return show(d * s - CB * q * s >= d * s / 2)


@theorem
def the_centred_drift_condition_is_exponential_not_a_power():
    """F-drift: one circuit moves t by at most G := C p^-5 exp(-b0/p^3).  The centred band keeps D >= d/2 over
    a circuit if G <= d/2.  For d >= exp(-a/p^3) it suffices that 2 G <= exp(-a/p^3); write G = g * w with
    w = exp(-a/p^3) and g = C p^-5 exp(-(b0 - a)/p^3), which is below 1/2 for small p when a < b0.
    Scalar: g <= 1/2, w <= d, G == g w, w > 0  give  G <= d/2."""
    g, w, d, G = (unknown(v) for v in ("g", "w", "d", "G"))
    with given(g >= 0, g <= exact("1/2"), w > 0, w <= d, G == g * w):
        return show(G <= d / 2)


@theorem
def joins_of_the_remaining_steps():
    """Steps not shown here, named so --sorries lists them."""
    return (
        sorry("CS2-exact: with F omitted, I and t are exactly conserved (C8-centred leaf section 2, CANON read)")
        and sorry("U-size: |U| <= C_U / R^3 with C_U free of p and d, from note 185 (1), read not rederived")
        and sorry("B-kepler: B >= -K/R in the changed coordinates of note 185 section 2, read")
        and sorry("F-drift: a circuit moves t by at most C p^-5 exp(-b0/p^3), note 185 section 3, quoted")
        and sorry(
            "H41-rest: the inner drifts O(p^3) and the transverse return of h41 (B) carry over to the changed "
            "coordinates (O(p^6 xi^3) from the physical ones); not written out"
        )
    )
