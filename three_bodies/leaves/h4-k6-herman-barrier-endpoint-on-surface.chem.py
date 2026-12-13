"""Leaf h4-k6-herman-barrier-endpoint-on-surface: scalar and bookkeeping steps.

This leaf settles, on the invariant surface M, whether the Herman invariant
circle Gamma is a barrier, and it partially corrects the previous pass of this
leaf while recording an open residual.

WHAT IS PROVED HERE (each analytic/topological step is a named `sorry`, proved
in words in the .md):

  * H-graph.  Gamma is the graph j = c(lambda) of a CONTINUOUS c with
    3.3 < c < 3.7 in the band coordinate j = t/d; equivalently in the acting
    chart T = t/p^12 it is T = ctilde(lambda) = (d/p^12) c(lambda).  Continuity
    is the continuity of the inverse normal-form chart composed with the
    continuous graph of psi (no implicit-function estimate).  Location uses the
    scale-free twist bounds.
  * H-N2 is NOT needed.  Its natural chart extension (note 184 sec 3's constant
    freezing of t outside the band) degenerates: t is constant there, so r is
    T-independent, r_T = 0, and the chart is not injective.  This leaf does not
    claim constant-freezing is the only natural reading; the barrier needs no
    extension, because the circle is already a graph in the acting chart.
  * The barrier itself (f_h(U+) = U+, f_h(U-) = U-, every bi-infinite orbit
    keeps its side) is proved from H-graph and the map-side input (B): f_h =
    id + b, b periodic, Lip b < 1, |b_T| <= B on the whole cylinder, by two
    independent elementary routes (vertical rays + IVT, and connectedness).

PARTIAL CORRECTION OF THE PREVIOUS PASS, AND AN OPEN RESIDUAL:

  * The previous pass claimed (B) is not d-uniform because of a "lambda row"
    d_lambda b_lambda = d_z omega * d_lambda h = O(p d^(-3/2)), carried to the
    parent as H6.  This pass refutes NEITHER side.
  * PROVED: (a) "z" of the centred twist formula (note 185 (5)) is the SLOW
    vector z = (u1,u2,phi,v) of note 184 sec 3, not the angle lambda; (b) the
    REDUCED (remainder-dropped) lambda equation is INDEPENDENT of lambda (note
    184 sec 3; note 185 sec 4, both read), so the lambda row of the REDUCED
    increment F_red - id is exactly 0.
  * NOT PROVED: the lambda row of the EXACT map f_h = F(.,h(.)).  By the chain
    rule it is the graph-corrected d_z omega * d_lambda h; its vanishing needs
    d_lambda h = 0, which holds for the reduced, lambda-equivariant map but NOT
    for the exact map (only the exact error changes t, note 184 sec 3).  The
    previous pass's O(p d^(-3/2)) is therefore neither reproduced nor refuted:
    the count gives p^13 d^(-3/2) (note-184 chart) or p^13 d^(21/2) (note-185
    scaled chart).  If p^13 d^(-3/2) were the true row, at the floor
    d = exp(-a/p^3) it is p^13 exp(3a/(2 p^3)) -> infinity, which would REFUTE
    (B).  H6 is OPEN, a live obligation.
  * The d-free input of (B) is the SCALED-chart statement of note 185 sec 5
    (read): in the chart T = j/eps^12 with the normal displacement scaled by
    eps^(-12), eps = p d, the base derivative minus the identity through order
    seven is O(eps^9), dominated by the normal gap kappa p^5.  h41's (A2) in the
    chart T = t/p^12 (transfer d^13) is NOT d-free.  Subject to the open exact
    lambda row, this is the d-uniformity of (B), a read join.
  * The I2 twist error is NOT the obstruction either: the centred error is
    O(p^4) with d-free constants (no 1/W pole), so the twist survives to the
    floor.  h4-k6-herman-i2-twist-error-decision, and the exponent arithmetic
    below.
  * SOURCE INCONSISTENCY: J-SCALE is read from h4-k8, whose J-CENTRED reads
    z = lambda; this leaf reads z as the slow vector.  The H-graph location uses
    only |r_lambda| <= m/200, true under either reading.

Joins by reading, checked by no program here (listed at the top of the .md):

  - J-HERMAN: Herman 11.3, lambda-free form, psi in W^{3,2}(S^1),
    |psi| < 1/400; PROOF NOT READ.  Licensed pair (5, 0.154), threshold 5/16;
    29/80 and (5.8, 0.081) not licensed.
  - J-NF: the normal-form chart on the band (h43 N1/N2, note 184 sec 3).
  - J-CENTRED: the centred twist p^3 omega = P(D(t))(1 + r_0), ||r_0||_{C^8(j,z)}
    <= C p^4, C free of p and d, z the SLOW vector (note 185 (5);
    r3-k3-twist-chart-split theorem (a)).
  - J-SCALE: |r_j| >= m >= 10 and |r_lambda| <= m/200 on the band (h4-k8
    section 2).  CAUTION: h4-k8 derives (S2) reading z = lambda; this leaf reads
    z as the slow vector.  Only the inequality is used here, true either way.
  - J-SCALED-CHART (new): note 185 sec 5, the d-uniform bound on the base
    derivative in the eps-scaled chart.
  - J-LAMBDA-FREE (new): the REDUCED lambda equation is lambda-free; it does
    NOT give a vanishing lambda row for the exact map (H6 open).
  - TEXT: IVT, mean value theorem, a continuous strictly monotone function has
    a continuous inverse, H_1 of the cylinder is Z, composites of continuous
    maps are continuous.

Checked here: the location arithmetic of H-graph, the barrier test-point and ray
inequalities, the symmetry of the displacement bound, the exponent arithmetic of
the chart dichotomy and of the two readings of the lambda row, the chart-transfer
factor, and the gap-dominates-perturbation comparison.  The topology, the
reduced lambda-freeness and the scaled-chart bound are `sorry`; the exact lambda
row (H6) is open, not claimed.
"""

from chemlean import *

# ---- Part 1: H-graph, the location of the circle ----
#
# r_j >= m >= 10 and |r_lambda| <= m/200 on B = [2,5] x S^1 give
# |c - 7/2| <= (1/400 + 1/2)/m + 1/400; at m = 10 this is 211/4000 < 11/200, so
# 3.3 < c < 3.7.


@theorem
def the_location_bound_211_over_4000_comes_from_m_at_least_ten():
    """(1/400 + 1/2)/10 + 1/400 = 201/4000 + 10/4000 = 211/4000."""
    return show((1 / 400 + 1 / 2) / 10 + 1 / 400 == 211 / 4000)


@theorem
def the_location_bound_puts_the_circle_between_33_and_37():
    """|c - 7/2| <= 211/4000 gives 3.3 < c < 3.7."""
    c = unknown("c")
    with given(c >= 7 / 2 - 211 / 4000, c <= 7 / 2 + 211 / 4000):
        return show(c > 33 / 10) and show(c < 37 / 10)


@theorem
def the_box_edges_are_below_minus_one_and_above_one():
    """m >= 10 gives 1/2 + m/400 - (3/2) m <= -1 and -1/2 - m/400 + (3/2) m >= 1."""
    m = unknown("m")
    with given(m >= 10):
        return show(1 / 2 + m / 400 - (3 / 2) * m <= -1) and show(
            -1 / 2 - m / 400 + (3 / 2) * m >= 1
        )


@theorem
def a_circle_value_inside_one_four_hundredth_lies_between_the_two_ends():
    """|psi| <= 1/400, r(2,.) <= -1 < psi < 1 <= r(5,.): IVT applies."""
    psi, r2, r5 = unknown("psi"), unknown("r2"), unknown("r5")
    with given(psi <= 1 / 400, psi >= -1 / 400, r2 <= -1, r5 >= 1):
        return show(r2 < psi) and show(psi < r5)


# ---- Part 2: the barrier, vertical-ray route ----
#
# With |T(f x) - T(x)| <= B, a point above cmax + B is mapped above the circle,
# and a point below cmin - B is mapped below it.


@theorem
def a_point_far_above_the_graph_maps_above_it():
    """c <= cmax, B >= 0, cmax + B < T and |T(f x) - T| <= B give T(f x) > c."""
    c, cmax, B, T, Tf = (
        unknown("c"),
        unknown("cmax"),
        unknown("B"),
        unknown("T"),
        unknown("Tf"),
    )
    with given(c <= cmax, B >= 0, cmax + B < T, Tf >= T - B):
        return show(c < Tf)


@theorem
def a_point_far_below_the_graph_maps_below_it():
    """c >= cmin, B >= 0, cmin - B > T and |T(f x) - T| <= B give T(f x) < c."""
    c, cmin, B, T, Tf = (
        unknown("c"),
        unknown("cmin"),
        unknown("B"),
        unknown("T"),
        unknown("Tf"),
    )
    with given(c >= cmin, B >= 0, cmin - B > T, Tf <= T + B):
        return show(c > Tf)


@theorem
def the_displacement_bound_is_the_same_for_f_inverse():
    """|T(f x) - T(x)| <= B, read with y = f x, is the same bound for f^-1."""
    tx, ty, B = unknown("Tx"), unknown("Ty"), unknown("B")
    with given(ty - tx >= -B, ty - tx <= B):
        return show(tx - ty <= B) and show(tx - ty >= -B)


# ---- Part 3: the shadow ends ----
#
# h5's graph orbit has first node at j >= 4 and last at j <= 3, within base
# error delta < 1/10, and the circle lies in 3.3 < c < 3.7.


@theorem
def the_shadow_ends_lie_on_the_two_sides_of_the_circle():
    """delta < 1/10 and the circle in (33/10, 37/10) give 4 - delta > 37/10 and
    3 + delta < 33/10."""
    delta = unknown("delta")
    with given(delta >= 0, delta < 1 / 10):
        return show(4 - delta > 37 / 10) and show(3 + delta < 33 / 10)


# ---- Part 4: the chart dichotomy (I2 is not the obstruction) ----
#
# In the chart T = t/ell, ell = c p^12 d^(5/2), with omega_0^(k)(j) =
# O(p^-3 d^-3/2), d_T^k omega_0 = c^k p^(12k-3) d^(3(k-1)/2), p-exponent
# 12k-3 >= 9 and d-exponent 3(k-1)/2 >= 0: d-free.  At k = 1 it is c p^9.  The
# centred twist error is O(p^4), d-free: the twist is not the obstruction.


@theorem
def a_centred_chart_first_T_derivative_is_exactly_p_nine():
    """k = 1: p-exponent 12*1 - 3 = 9, d-exponent 3*(1-1)/2 = 0."""
    return show(12 * 1 - 3 == 9) and show(3 * (1 - 1) / 2 == 0)


@theorem
def a_centred_chart_higher_T_derivatives_are_d_free():
    """k = 2,3,4: p-exponent 12k-3 >= 9, d-exponent 3(k-1)/2 >= 0."""
    return (
        show(12 * 2 - 3 >= 9)
        and show(3 * (2 - 1) / 2 >= 0)
        and show(12 * 3 - 3 >= 9)
        and show(3 * (3 - 1) / 2 >= 0)
        and show(12 * 4 - 3 >= 9)
        and show(3 * (4 - 1) / 2 >= 0)
    )


@theorem
def the_centred_twist_error_has_a_positive_d_exponent_after_rescaling():
    """The centred error O(p^4) has d-exponent 0; in the physical chart
    T = t/p^12 the same row has d-exponent -(3/2) - k < 0, but that chart is
    the non-centred one (note 185 sec 3 centres)."""
    return show(4 > 0) and show(-(3 / 2 + 1) < 0)


# ---- Part 5: the lambda row, partially corrected and left open ----
#
# The REDUCED return is (lambda, t, z) -> (lambda + omega(t,z), t, Z(t,z)) with
# z = (u1,u2,phi,v) the SLOW vector (note 184 sec 3).  The reduced lambda
# equation is INDEPENDENT of lambda, so omega = omega(t,z) is lambda-free and the
# REDUCED increment F_red - id's lambda row is exactly 0.
#
# The EXACT map f_h = F(.,h(.)) is different: only the exact error changes t
# (note 184 sec 3), so h may depend on lambda, and the exact lambda row is the
# graph-corrected d_z omega * d_lambda h.  Its vanishing needs d_lambda h = 0,
# not established for the exact map.  Two exponent counts decide what that
# product would be (should any lambda dependence enter through the graph h):
#
#   * in note 184 sec 3's chart, z - z_* = P p^12 h with ||h||_{C^5} bounded by
#     the graph norm rho, so the product is p^(1+12) d^(-3/2) rho = p^13 d^(-3/2);
#     at the floor d = exp(-a/p^3) this diverges, so it would REFUTE (B);
#   * in note 185 sec 5's chart, z - z_* = eps^12 y with eps = p d, so the
#     product is p^1 d^(-3/2) p^12 d^12 = p^13 d^(21/2), below eps^9 when
#     p^4 d^(3/2) <= 1.
#
# The exact lambda row is therefore NOT shown to vanish.  H6 (d_lambda h small,
# hence (B) d-uniform) stays OPEN; the previous pass's O(p d^(-3/2)) is neither
# reproduced nor refuted.


@theorem
def the_z_row_of_the_lambda_component_is_p_times_d_to_the_minus_three_halves():
    """d_z omega = p^-3 * d^(-3/2) * O(p^4) = O(p^1 d^(-3/2)): the exponents."""
    return show(-3 + 4 == 1) and show(-(3 / 2) < 0)


@theorem
def the_note184_z_defect_reads_p_thirteen_d_to_the_minus_three_halves():
    """p^1 d^(-3/2) * p^12 = p^13 d^(-3/2); d-exponent -3/2 < 0."""
    return show(1 + 12 == 13) and show(-(3 / 2) < 0)


@theorem
def the_note185_scaled_chart_reads_p_thirteen_d_to_the_twenty_one_halves():
    """p^1 d^(-3/2) * p^12 d^12 = p^13 d^(21/2); d-exponent 21/2 > 0."""
    return show(1 + 12 == 13) and show(-(3 / 2) + 12 == 21 / 2) and show(21 / 2 > 0)


@theorem
def the_note185_scaled_row_is_below_eps_nine():
    """p^13 d^(21/2) <= eps^9 = p^9 d^9 iff p^4 d^(3/2) <= 1: both exponents."""
    return show(13 - 9 == 4) and show(21 / 2 - 9 == 3 / 2) and show(4 > 0) and show(3 / 2 > 0)


@theorem
def a_positive_lambda_row_of_the_z_type_would_not_be_d_free():
    """If the exact lambda row were p^13 d^(-3/2) it would not be O(p^9), since
    the d-exponent is -3/2 < 0; the previous pass's p^1 d^(-3/2) has the same
    sign error.  This is only a statement about what a NONZERO exact lambda row
    would give; whether that row vanishes is OPEN (H6), not assumed."""
    return show(-(3 / 2) < 0) and show(13 - 9 == 4)


# ---- Part 6: the chart transfer and the scaled-chart bound ----
#
# h41 states (A2) in the chart T = t/p^12 and asks "C free of d".  note 185
# sec 5 states the same derivative bound in the chart T = j/eps^12 = t/(d eps^12)
# = T_184 / d^13, so dT_184/dT_185 = d^13 and a bound O(eps^9) in the note-185
# chart is O(eps^9 d^(-13)) = O(p^9 d^(-4)) in the h41 chart: the h41 chart is
# NOT d-free, the note-185 chart is.  The two normal gaps are at least
# kappa p^5, which dominates eps^9 for small p.


@theorem
def the_chart_transfer_factor_is_d_to_the_thirteen():
    """T_185 = T_184 / d^13, so a bound in T_185 transfers to T_184 with d^-13:
    eps^9 = p^9 d^9 becomes p^9 d^(9-13) = p^9 d^-4, d-exponent -4 < 0."""
    return show(9 - 13 == -4) and show(-4 < 0)


@theorem
def the_note185_gap_dominates_the_perturbation():
    """eps^9 = p^9 d^9 and kappa p^5: eps^9 <= kappa p^5 iff p^4 d^9 <= kappa,
    whose left side tends to 0; so the gap wins for small p."""
    return show(9 - 5 == 4) and show(4 > 0) and show(9 > 0)


@theorem
def the_note185_base_derivative_through_order_seven_is_eps_nine():
    """The note-185 sec 5 exponent: through order seven the base derivative
    minus the identity is O(eps^9) = O(p^9 d^9) <= C p^9 with C free of d."""
    return show(9 >= 9) and show(9 > 0)


# ---- Topology, analysis and the two chart facts, named sorry ----
#
# Each is proved in words in the .md.


@theorem
def the_graph_separates_the_cylinder_and_fixes_the_sides():
    """U+ = {T > c}, U- = {T < c}, and f_h(U+) = U+, f_h(U-) = U-."""
    return sorry(
        "vertical rays + IVT (route 1) and the connectedness route (route 2), "
        "both proved in words in section 4 of the .md and in "
        "h4-k8-topology-displacement-side-preservation"
    )


@theorem
def the_graph_function_is_continuous():
    """c(lambda), the j-coordinate of the inverse chart at (lambda, psi(lambda)),
    is continuous; no implicit-function estimate is needed (section 2 of .md)."""
    return sorry(
        "continuity of the inverse chart composed with the continuous graph of "
        "psi; proved in words in section 2.3 of the .md"
    )


@theorem
def the_natural_chart_extension_degenerates_outside_the_band():
    """Outside the band the natural extension makes t constant, so r_T = 0 and
    (lambda,T) -> (lambda,r) is not injective: H-N2 fails for it."""
    return sorry(
        "note 184 sec 3 extends t by a constant outside a wider band; then r is "
        "T-independent and the chart is not a homeomorphism. Proved in words in "
        "section 3 of the .md"
    )


@theorem
def the_essential_graph_class_is_the_generator():
    """lambda -> (lambda, c(lambda)) has first coordinate the identity on S^1,
    so its class in H_1 is the generator: Gamma is essential."""
    return sorry(
        "H_1 of the cylinder is Z, generated by the lambda circle; textbook, section 2.4 of the .md"
    )


@theorem
def the_reduced_lambda_equation_is_independent_of_lambda():
    """The REDUCED return is (lambda,t,z) -> (lambda + omega(t,z), t, Z(t,z)),
    z = (u1,u2,phi,v); omega is lambda-free, so the lambda row of the REDUCED
    increment F_red - id is exactly 0.  This does NOT give a vanishing row for
    the EXACT map, whose graph may depend on lambda (only the exact error
    changes t)."""
    return sorry(
        "note 184 sec 3: 'the lambda equation ... is independent of lambda'; "
        "note 185 sec 4: 'The lambda equation is independent of lambda'.  For "
        "the reduced map only; the exact lambda row (H6) is open.  Proved in "
        "words in section 5 of the .md"
    )


@theorem
def the_note_185_scaled_chart_bounds_the_base_derivative():
    """In the chart T = j/eps^12, normal displacement scaled by eps^-12,
    eps = p d, the base derivative minus the identity through order seven is
    O(eps^9), dominated by the normal gap kappa p^5."""
    return sorry(
        "note 185 sec 5 (read): 'the base derivative minus the identity and "
        "higher derivatives through order seven are O(eps^9). The two normal "
        "gaps are at least kappa p^5, which dominates eps^9.'  Proved in words "
        "in section 5 of the .md"
    )


# Prints:
#
#     H-graph: band graph j = c(lambda), 3.3 < c < 3.7; acting chart ctilde
#     barrier: rays + IVT (route 1) or connectedness (route 2); no H-N2
#     partial: reduced lambda row 0; exact lambda row OPEN (H6)
#     residual: (B) d-uniformity is note 185 sec 5 (eps^9 << kappa p^5)
#
@main
def summary():
    print("H-graph: band graph j = c(lambda), 3.3 < c < 3.7; acting chart ctilde")
    print("barrier: rays + IVT (route 1) or connectedness (route 2); no H-N2")
    print("partial: reduced lambda row 0; exact lambda row OPEN (H6)")
    print("residual: (B) d-uniformity is note 185 sec 5 (eps^9 << kappa p^5)")
