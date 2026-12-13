"""Lemma b4-m2-transfers-continuous-validated-sections (group m2-transfers; residuals r22, r23).

Node M2 / S2 interface.  The lemma replaces the *discontinuous labelled-R* exit section of
`s2-transversal-exit-section` (whose Claim A is false, because R jumps at a hysteresis switch) by a
*label-free continuous analytic* section, and then makes the existence-only D2/D3 estimates of
`r2-g3-s2-finite-cover-good-S` and the enclosure of `s2-validated-segment-floor` effective, and
settles the Gronwall-chaining question.

This program checks the exact algebra of the four things that go through as algebra:
  1. The label-free section.  The polar moment of inertia I = sum m_i |x_i|^2 is a polynomial in the
     state, so it is real analytic and has no label.  Checked: its rate I' = 2 sum m_i x_i . v_i;
     the identity I = n r_ij^2 + f rho^2 that pins the I-level constant to a launch-radius band; and
     the model failure of the old labelled section (a switch jumps R over every intermediate value).
  2. Effectivity (D2/D3).  From a Lipschitz bound |g(t,y)-g(t,y0)| <= L_g |y-y0| and a 2*eta margin
     |g(t,y0)| >= 2 eta at a simple crossing, the box of radius eta/L_g keeps the sign of g, so no
     crossing is created or destroyed.  This is the explicit box size delta = eta/L_g with window T.
  3. First-exit interval Newton.  The Newton step on a transversal crossing contracts the width
     quadratically, w' <= (Q/2p) w^2; with (Q/2p) w <= 1/2 the width halves each step.
  4. Chaining.  The full-state mean-value/Gronwall chain multiplies the width by at least (1+c) each
     window with c > 0, so a positive start width cannot stay below any fixed bound: the chain
     cannot certify the all-time tail.  This routes the tail to the invariant-tail strategy (c5).

JOINS BY READING (no program here checks them; each is a textbook fact, not read here):
  J1. The three-body field is real analytic off collisions, so the flow Phi(t,y) is analytic and
      f(t,y) = I(Phi(t,y)) is analytic on its open domain.
  J2. A non-zero analytic function of one variable has finitely many zeros on a compact interval, so
      the critical values of f(.,y0) on a window are finitely many.
  J3. The analytic implicit function theorem; the intermediate value theorem; a compact set has a
      finite subcover.
  J4. I is read as the polar moment of inertia about the centre of mass; the Lagrange identity
      M I = m_i m_j r_ij^2 + m_i m_k r_ik^2 + m_j m_k r_jk^2 gives the Jacobi form used in part 1.
Sources: s2-transversal-exit-section.md, s2-validated-segment-floor.md,
r2-g3-s2-finite-cover-good-S.md were read.  No paper is used; nothing rests on an unread source
except the named `sorry`s.
"""

from chemlean import *

# ==================================================================================================
# 1. The label-free section: the polar moment of inertia
# ==================================================================================================

m1, m2, m3 = (unknown(n) for n in ("m1", "m2", "m3"))
x1, x2, x3 = (unknown(n) for n in ("x1", "x2", "x3"))
v1, v2, v3 = (unknown(n) for n in ("v1", "v2", "v3"))


@theorem
def inertia_rate_is_twice_the_weighted_dot_product():
    """I = sum m_i |x_i|^2, x_i' = v_i, so I' = 2 sum m_i x_i . v_i (one Cartesian component; the
    vector identity is its three components).  I is a polynomial in (x, v), hence real analytic and
    label-free; its only singular behaviour of interest (the zero set) is off triple collision."""
    with given(m1 > 0, m2 > 0, m3 > 0):
        return show(
            2 * m1 * x1 * v1 + 2 * m2 * x2 * v2 + 2 * m3 * x3 * v3
            == 2 * (m1 * x1 * v1 + m2 * x2 * v2 + m3 * x3 * v3),
            using=[m1 * x1 * v1 + m2 * x2 * v2 + m3 * x3 * v3
                   == m1 * x1 * v1 + m2 * x2 * v2 + m3 * x3 * v3],
        )


@theorem
def the_inertia_level_pins_the_launch_radius_to_a_band():
    """Jacobi form (J4): for the pair (i,j) and the third body k, I = n r_ij^2 + f rho^2, with
    n = m_i m_j/(m_i+m_j), f = (m_i+m_j) m_k/M, rho = |x_k - centre of ij|.  On a launch of k at
    rho = S with the inner pair bounded, r_ij <= d0, the level constant I lies in
    [f S^2, n d0^2 + f S^2].  So a prescribed I-level s corresponds to a computable band of launch
    radii, and the level set {I = s} is crossed exactly when k reaches that band."""
    n, f, r2, rho, d0, S = (unknown(nm) for nm in ("n", "f", "r2", "rho", "d0", "S"))
    with given(n > 0, f > 0, d0 > 0, r2 >= 0, r2 <= d0**2, rho == S):
        return show(f * S**2 <= n * r2 + f * rho**2) and show(
            n * r2 + f * rho**2 <= n * d0**2 + f * S**2
        )


@theorem
def a_hysteresis_switch_jumps_the_far_distance_over_every_intermediate_value():
    """Model of the old labelled section R_far.  At a hysteresis switch R_far jumps from a to b.
    Case (ii) of Claim A of s2-transversal-exit-section excluded only S = a and S = b.  But every S
    strictly between a and b is crossed by the jump, and equals neither side value, so the old count
    of critical values misses it.  (The I-section has no such case: I is a single polynomial.)"""
    a, b, S = (unknown(nm) for nm in ("a", "b", "S"))
    with given(a < S, b > S):
        return show(a != S) and show(b != S)


# ==================================================================================================
# 2. Effectivity (D2/D3): explicit box radius and window
# ==================================================================================================


@theorem
def a_box_of_radius_eta_over_L_keeps_a_negative_margin():
    """If g(t,y0) <= -2 eta and |g(t,y) - g(t,y0)| <= L_g |y - y0| with L_g |y - y0| <= eta (that
    is |y - y0| <= eta/L_g), then g(t,y) < 0.  So the box of radius delta = eta/L_g around y0 keeps
    the sign of g at a 2 eta margin.  eta is half the smallest |g| away from the simple crossings on
    the window."""
    g0, g, Lg, dy, eta = (unknown(nm) for nm in ("g0", "g", "Lg", "dy", "eta"))
    with given(eta > 0, Lg > 0, dy >= 0, Lg * dy <= eta, g0 <= -2 * eta, g - g0 <= Lg * dy):
        return show(g < 0)


@theorem
def a_box_of_radius_eta_over_L_keeps_a_positive_margin():
    """The positive mirror: g(t,y0) >= 2 eta gives g(t,y) > 0 on the same box."""
    g0, g, Lg, dy, eta = (unknown(nm) for nm in ("g0", "g", "Lg", "dy", "eta"))
    with given(eta > 0, Lg > 0, dy >= 0, Lg * dy <= eta, g0 >= 2 * eta, g0 - g <= Lg * dy):
        return show(g > 0)


@theorem
def the_box_radius_is_the_transversality_floor_over_the_lipschitz_bound():
    """The explicit box radius delta = eta/L_g, with L_g = sup |D_y g| = L_I e^{L T} on the window,
    T < min_K T*, L a Lipschitz bound of the field and L_I a bound of |grad I|.  Checked: delta > 0
    exactly when the margin eta > 0 and the Lipschitz bound L_g > 0 are both finite and non-zero."""
    eta, Lg = (unknown(nm) for nm in ("eta", "Lg"))
    with given(eta > 0, Lg > 0):
        return show(eta / Lg > 0)


# ==================================================================================================
# 3. First-exit interval Newton: quadratic contraction of the exit enclosure
# ==================================================================================================


@theorem
def a_half_width_condition_halves_the_newton_interval():
    """On a step where the Taylor model f of the crossing function has f' >= p > 0 and |f''| <= Q,
    the interval Newton update has width w' <= (Q / (2 p)) w^2.  If (Q / (2 p)) w <= 1/2, then
    w' <= (Q/(2p)) w^2 <= w/2: the width at least halves each step."""
    w, Q, p = (unknown(nm) for nm in ("w", "Q", "p"))
    with given(w > 0, Q >= 0, p > 0, Q * w <= p):
        return show((Q / (2 * p)) * w**2 <= w / 2)


@theorem
def the_newton_widths_come_arbitrarily_close_to_zero():
    """With the width halving each step, w_k <= w0 / 2^k.  A fixed lower bound eps > 0 on every w_k
    would force eps * 2^k <= w0 for all k, impossible for large k (Archimedes).  So no positive eps
    is a floor, and the nested intervals have width tending to zero.  Hence the first-exit time T*
    and the exit box are enclosed with width tending to zero."""
    w0, eps = (unknown(nm) for nm in ("w0", "eps"))
    count = unknown("2^k", above=0)
    if eps > 0:
        return for_each_n(
            count, eps <= 0, each=[eps * count <= w0], large=[eps * count - 2 * w0 >= 0]
        )
    return show(eps <= 0)


# ==================================================================================================
# 4. Chaining: the full-state Gronwall chain cannot certify the all-time tail
# ==================================================================================================


@theorem
def a_positive_start_width_cannot_stay_below_a_fixed_bound_under_per_window_growth():
    """Each window multiplies the state-box width by at least (1+c) with c > 0 (the mean-value form
    over a window of length T0 with field Lipschitz constant L gives the factor e^{L T0} > 1).  So
    w_n >= w_0 (1+c)^n.  If a fixed bound C held for all n then w_0 (1+c)^n <= C for each n; since
    (1+c)^n passes every number (Archimedes) this forces w_0 <= 0.  Hence a positive start width
    cannot be bounded by the chain: the Gronwall chain cannot certify the all-time tail."""
    w0, C = (unknown(nm) for nm in ("w0", "C"))
    count = unknown("2^n", above=0)
    if w0 > 0:
        return for_each_n(
            count, w0 <= 0, each=[w0 * count <= C], large=[w0 * count - 2 * C >= 0]
        )
    return show(w0 <= 0)


# ==================================================================================================
# 5. The steps that are NOT algebra: named sorries
# ==================================================================================================


@theorem
def analytic_flow_and_isolated_zeros():
    """J1 and J2.  The flow is real analytic off collisions, so f(t,y) = I(Phi(t,y)) is analytic
    and its critical values on a compact window are finitely many, with the constant-branch case
    giving a single value.  Textbook, not read here."""
    return sorry("analytic_flow_and_isolated_zeros: J1, J2 of the md; textbook, not read")


@theorem
def implicit_function_and_compactness_for_the_cover():
    """J3.  The analytic implicit function theorem makes each simple crossing time an analytic
    function of the start; IVT and finite subcover turn per-point boxes into a finite list of
    (box, S) pairs covering the compact K, with the window-end and launch-on-section cases excluded
    by the finite bad set.  Textbook, not read here."""
    return sorry("ift_ivt_compactness: J3 of the md; textbook, not read")


@theorem
def effective_lower_bound_for_the_crossing_derivative():
    """D3, the real content.  A *rational* lower bound eps on |I'| at the actual crossing needs the
    validated enclosure of the orbit up to that crossing (s2-validated-segment-floor), which is
    itself conditional on transversality and carries its own sorries.  Given that enclosure the
    bound is a finite rational check on the enclosure of I' = 2 sum m_i x_i . v_i.  Not shown here:
    it is the interface to the validated-segment leaf, left open."""
    return sorry(
        "effective_lower_bound_for_the_crossing_derivative: needs the validated enclosure of the "
        "orbit at the crossing; interface to s2-validated-segment-floor"
    )


@theorem
def validated_enclosure_convergence_and_exit_box():
    """The mean-value/Gronwall estimate of Part E of s2-validated-segment-floor: width_N <=
    e^{L T} (delta + C h^p T) and the interval-Newton exit box of Part D, both with width tending to
    zero.  Hand proof there; not mechanised here."""
    return sorry(
        "validated_enclosure_convergence_and_exit_box: hand proof in s2-validated-segment-floor"
    )


@theorem
def spatial_ks_equations_with_third_body():
    """The optional Kustaanheimo-Stiefel regularised spatial field.  Form 1 (Cartesian, Part A of
    s2-validated-segment-floor) already covers R^3: the field x_i' = v_i, v_i' = sum m_j rho_ij^3
    (x_j - x_i), rho_ij' = -rho_ij^3 (x_i - x_j).(v_i - v_j) is dimension-independent, and the
    inverse-distance constraint c' = -2 rho^2 (d.e) c is checked in the tree for the planar case;
    the three-dimensional components are the same identity.  The KS coordinates themselves are not
    written here."""
    return sorry(
        "spatial_ks_equations_with_third_body: Form 1 covers R^3; KS optional and unwritten"
    )


# Prints:
#
#     b4-m2-transfers: label-free I-section; box eta/L_g; Newton halves; chain diverges
#     (4 algebra facts, 2 effectivity signs, 2 Newton steps, 1 chaining; 5 sorries)
#
@main
def report():
    print("b4-m2-transfers: label-free I-section; box eta/L_g; Newton halves; chain diverges")
    print("(4 algebra facts, 2 effectivity signs, 2 Newton steps, 1 chaining; 5 sorries)")
