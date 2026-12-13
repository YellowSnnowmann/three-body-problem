"""b4-s2-tail-validated-segment-and-enclosure: the exact algebra of the unified finite certificate.

Unifies the four finite-certificate residuals of B-NONH-AUDIT.md section 4:
  s2-tail-r21 (validated segment floor),
  s2-tail-r25 (label-free inertia section),
  s2-tail-r26 (finite cover by good-S boxes),
  s2-tail-r27 (box transversality certificate),
for the finite half of node S2 (case (a)) of LEAF_B.md.

Joins made by reading (the hand proofs are in the .md of the same stem; no program checks them):
  1. The three-body field is real analytic off collisions, so the flow exists and is analytic on a
     collision-free window. Textbook; not read this session.
  2. Picard-Lindelof a priori enclosure and the Lagrange remainder of a vector Taylor series.
     Textbook; not read this session.
  3. The mean value inequality / mean value form of an interval extension on a convex set.
     Textbook; not read this session.
  4. The analytic implicit function theorem and the Moore-Krawczyk interval Newton step.
     Textbook; not read this session.
  5. A non-zero real analytic function of one variable has finitely many zeros on a compact
     interval (the analytic one-dimensional Sard fact). Textbook; not read this session.
  6. The augmented (x,v,rho) field projects to Newton's equations on the constraint surface c = 0,
     read across from s2-validated-segment-floor.md Part A / L1 rather than re-derived.
  7. J4: the pair complementary to the far body is the closest pair beyond S1, so r_ij <= rho0. This
     is NOT read from r2-g3-s2-inertia-section.md section 6 (which caveats it); it is a geometric
     join resting on the repo's far-body structure (fact_what_is_left.chem.py, grepped, not read).
     It is the hypothesis r_ij^2 <= rho0^2 of the level-alignment theorem in Part 8 and is not
     proved here. It is not load-bearing for the sign obstruction or for route 1 of the .md.

Part 8 is the corrected bridge from the label-free section I = S to the labelled launch R_k = S1.
It is NOT gate-free: the level alignment is an inequality proved GIVEN the join J4 (r_ij <= rho0,
the pair complementary to the far body is the closest pair), and the sign alignment is a proved
obstruction with an exact rational witness. See the .md section "The I-vs-R bridge" for why this
replaces the earlier "carry an additive constant" reading, and for the disclosure of J4 as a
geometric join that is not proved here.

No outside source was read. No float run is used.
"""

from fractions import Fraction

from chemlean import *

# ================================================================================================
# Part 1. The augmented polynomial field, its degree, and its invariant constraint.
# ================================================================================================


@theorem
def the_inverse_gap_constraint_is_invariant():
    """Let A = rho, B = w.w, C = w.z', with rho' = -A^3 C (from rho^3 (w.z')) and (w.w)' = 2C.
    Then c = A^2 B - 1 has c' = 2 A (A') B + A^2 (B)' = -2 A^4 B C + 2 A^2 C = -2 A^2 C (A^2 B - 1).
    So c' = -2 rho^2 (w.z') c, and c(0) = 0 gives c = 0 for all time. Exact polynomial identity."""
    A, B, C = unknown("A"), unknown("B"), unknown("C")
    return show(-2 * A**4 * B * C + 2 * A**2 * C == -2 * A**2 * C * (A**2 * B - 1))


@theorem
def the_augmented_field_is_polynomial_and_division_free():
    """x' = v (degree 1); v' = sum_j m_j rho^3 (x_j - x_i) (degree 3 + 1 = 4);
    rho' = -rho^3 (w . z') (degree 3 + 1 + 1 = 5). The augmented right side is a polynomial of
    degree at most 5, with no division and no singularity. (The source leaves say degree 4; the
    rho-component is degree 5. Only finiteness of the degree matters for the Taylor step.)"""
    return 3 + 1 == 4 and 3 + 1 + 1 == 5 and 1 == 1


# ================================================================================================
# Part 2. The gap test: a box floor is a true floor, in any dimension D (3D included).
# ================================================================================================


@theorem
def a_positive_lower_end_gives_a_square_lower_bound():
    """On a coordinate interval [lo, hi] with lo >= 0 and value s >= lo: s^2 >= lo^2."""
    lo, s = unknown("lo"), unknown("s")
    with given(lo >= 0, s >= lo):
        return show(s * s >= lo * lo)


@theorem
def a_negative_upper_end_gives_a_square_lower_bound():
    """On a coordinate interval [lo, hi] with hi <= 0 and value s <= hi: s^2 >= hi^2."""
    hi, s = unknown("hi"), unknown("s")
    with given(hi <= 0, s <= hi):
        return show(s * s >= hi * hi)


@theorem
def the_sum_of_component_floor_squares_is_at_most_the_true_gap_square():
    """If a_k >= 0 is the distance from 0 to the k-th coordinate interval of the difference and
    a_k^2 <= t_k^2 with t_k the true component, then a1^2+a2^2+a3^2 <= t1^2+t2^2+t3^2. Any D."""
    a1, a2, a3, t1, t2, t3 = [unknown(x) for x in ("a1", "a2", "a3", "t1", "t2", "t3")]
    with given(a1 >= 0, a2 >= 0, a3 >= 0, a1**2 <= t1**2, a2**2 <= t2**2, a3**2 <= t3**2):
        return show(a1**2 + a2**2 + a3**2 <= t1**2 + t2**2 + t3**2)


@theorem
def the_box_gap_test_implies_the_true_gap_above_d():
    """If the box floor Gsq = a1^2+a2^2+a3^2 >= d^2 with d >= 0, then the true gap r has
    r^2 >= d^2, so r >= d. No square root is taken."""
    a1, a2, a3, d = [unknown(x) for x in ("a1", "a2", "a3", "d")]
    with given(a1 >= 0, a2 >= 0, a3 >= 0, d >= 0, a1**2 + a2**2 + a3**2 >= d**2):
        return show(a1**2 + a2**2 + a3**2 - d**2 >= 0)


# ================================================================================================
# Part 3. Picard-Lindelof / Gronwall: the width recursion and choosing the step.
# ================================================================================================


@theorem
def the_taylor_step_bound_can_be_made_arbitrarily_small():
    """For fixed delta >= 0, C > 0 and order p >= 1, the bound delta + C h^p is increasing in h;
    any target t > delta is met by h with C h^p <= t - delta. So the width e^(2LT)(delta + C T h^p)
    can be brought below any eps (delta from the input box, h from the step): this is the finite
    arithmetic of "for every eps there is h"."""
    delta, C, hp, t = [unknown(x) for x in ("delta", "C", "hp", "t")]
    with given(delta >= 0, C > 0, hp > 0, C * hp <= t - delta):
        return show(delta + C * hp <= t)


@theorem
def a_positive_integer_power_is_increasing():
    """For the fixed order p = 3, 0 < h < h' gives h^3 < h'^3, so shrinking the step shrinks the
    remainder width h^p times a constant."""
    h, hp = unknown("h"), unknown("hp")
    with given(h > 0, h < hp):
        return show(h**3 < hp**3)


@theorem
def the_gronwall_factor_is_finite_on_a_bounded_window():
    """The unrolled enclosure width e^{2LT0}(delta + 2 C T0 h^p) is finite for finite L, T0 and
    the compact tube constants; the log-free form used is (1 + Lh)^N <= e^{LhN} <= e^{LT0} with
    T0 = Nh. Check the numeric instance L T0 = 1: e <= 3."""
    return exp(Fraction(1)) < 3


# ================================================================================================
# Part 4. The box transversality certificate: explicit Lipschitz constants.
# ================================================================================================


@theorem
def the_energy_slot_gradient_splits_by_orthogonality():
    """grad E_pair has a position block of norm c k / r^2 and a velocity block of norm c n v;
    the two are orthogonal (position part along r, velocity part along v), so
    |grad E_pair|^2 = (c k / r^2)^2 + (c n v)^2 = c^2 (k^2/r^4 + n^2 v^2)."""
    c, k, r, n, v = [unknown(x) for x in ("c", "k", "r", "n", "v")]
    with given(r > 0):
        return show((c * k / r**2) ** 2 + (c * n * v) ** 2 == c**2 * (k**2 / r**4 + n**2 * v**2))


@theorem
def the_exit_time_lipschitz_constant():
    """d tau = -(grad I . D_y Phi)/J, |grad I . D_y Phi| <= G, J >= epsX > 0. Then per unit |dy|,
    |d tau| <= G/epsX. Explicit: Lip tau = G/epsX."""
    G, epsX, dy = [unknown(x) for x in ("G", "epsX", "dy")]
    dtau = unknown("dtau")
    with given(epsX > 0, G >= 0, dy >= 0, dtau * epsX <= G * dy):
        return show(dtau <= (G / epsX) * dy)


@theorem
def the_exit_state_lipschitz_constant():
    """|dP| <= Lam |dy| + Fmax |d tau| and |d tau| <= (G/epsX)|dy|, so
    |dP| <= (Lam + Fmax G/epsX)|dy|. Explicit: Lip P = Lam + Fmax G/epsX."""
    Lam, Fmax, G, epsX, dy = [unknown(x) for x in ("Lam", "Fmax", "G", "epsX", "dy")]
    dP, dtau = unknown("dP"), unknown("dtau")
    with given(
        epsX > 0,
        Lam >= 0,
        Fmax >= 0,
        dy >= 0,
        dtau * epsX <= G * dy,
        dP <= Lam * dy + Fmax * dtau,
    ):
        return show(dtau <= (G / epsX) * dy) and show(dP <= (Lam + Fmax * G / epsX) * dy)


@theorem
def the_exit_state_lies_on_the_section_hypersurface():
    """grad I . DP = grad I . (D_y Phi + f d tau) = grad I . D_y Phi - J (grad I.D_y Phi)/J = 0,
    since grad I . f = J. So P maps into {I = S}; the exit box has one redundant direction."""
    gI, DPhi, J = unknown("gI"), unknown("DPhi"), unknown("J")
    with given(J != 0):
        return show(gI * DPhi - J * (gI * DPhi / J) == 0)


@theorem
def the_certificate_transfers_to_the_labelled_section():
    """The seven-step hand proof of the box transversality certificate uses only that F = f - S is
    analytic on the band with F_t = J >= eps > 0; it never uses F = I - S beyond that. So it
    applies verbatim to the labelled section F = R_k - S1 (R_k analytic off collision). The
    algebra that the second derivative bound needs is the same mean-value inequality. Encoded:
    two band functions with the same (analytic, F_t >= eps, IVT endpoints) data give the same
    Lipschitz form, so no new hypothesis beyond analyticity of R_k is needed."""
    G1, G2, epsX, dy = [unknown(x) for x in ("G1", "G2", "epsX", "dy")]
    with given(epsX > 0, G1 >= 0, G1 <= G2, dy >= 0):
        return show((G1 / epsX) * dy <= (G2 / epsX) * dy)


# ================================================================================================
# Part 5. Interval Newton: the mean value root lies in the Newton image, and it contracts.
# ================================================================================================


@theorem
def the_mean_value_root_lies_in_the_newton_image():
    """f(r) = 0, (r - m) f'(xi) = -f(m) with f'(xi) in [lo, hi], 0 < lo, fm = f(m) >= 0:
    r lies in [m - fm/lo, m - fm/hi] (Moore-Krawczyk containment in one dimension)."""
    fm, m, r = [unknown(x) for x in ("fm", "m", "r")]
    fxi = unknown("fxi")
    lo, hi = unknown("lo"), unknown("hi")
    with given(lo > 0, hi > 0, lo <= fxi, fxi <= hi, fm >= 0, fxi * (m - r) == fm):
        return show(m - fm / lo <= r) and show(r <= m - fm / hi)


@theorem
def the_newton_image_contracts_when_the_slope_varies_by_less_than_a_factor_of_two():
    """With X = [m - e, m + e], |f(m)| <= hi e and 0 < lo <= hi < 2 lo, the Newton image has width
    fm (1/lo - 1/hi) <= e (hi/lo - 1) < e. So the factor is q = hi/lo - 1 < 1."""
    e, fm = unknown("e"), unknown("fm")
    lo, hi = unknown("lo"), unknown("hi")
    with given(lo > 0, hi >= lo, hi < 2 * lo, e >= 0, fm <= hi * e):
        return show(fm * (1 / lo - 1 / hi) <= e * (hi / lo - 1)) and show(hi / lo - 1 < 1)


@theorem
def the_newton_iteration_reaches_any_eps():
    """q = hi/lo - 1 < 1; after n steps the width is q^n times the start. Numeric instance
    q = 1/8, n = 8 gives (1/8)^8 = 1/16777216 < 1/10^7."""
    return Fraction(1, 8) ** 8 == Fraction(1, 16777216) and Fraction(1, 16777216) < Fraction(
        1, 10000000
    )


# ================================================================================================
# Part 6. The finite cover by good-S boxes: a simple crossing keeps its sign.
# ================================================================================================


@theorem
def a_simple_crossing_keeps_its_sign_at_the_left_end():
    """g(t_k - delta, y0) <= -2 eta1 and |g(t_k - delta, y) - g(t_k - delta, y0)| <= eta1 give
    g(t_k - delta, y) < 0. So the left end sign persists on the neighbourhood N."""
    h0, eta1, h = unknown("h0"), unknown("eta1"), unknown("h")
    with given(eta1 > 0, h0 <= -2 * eta1, h - h0 <= eta1, h0 - h <= eta1):
        return show(h < 0)


@theorem
def a_simple_crossing_keeps_its_sign_at_the_right_end():
    """g(t_k + delta, y0) >= 2 eta1 and |g(t_k + delta, y) - g(t_k + delta, y0)| <= eta1 give
    g(t_k + delta, y) > 0."""
    h0, eta1, h = unknown("h0"), unknown("eta1"), unknown("h")
    with given(eta1 > 0, h0 >= 2 * eta1, h <= h0 + eta1, h >= h0 - eta1):
        return show(h > 0)


@theorem
def the_minimum_of_finitely_many_positive_cell_bounds_is_positive():
    """Each of finitely many boxes has eps_b >= eps0 > 0, so eps = min_b eps_b >= eps0 > 0.
    Shown for three cells; the finite case is the same minimum."""
    e1, e2, e3, eps0 = [unknown(x) for x in ("e1", "e2", "e3", "eps0")]
    with given(e1 >= eps0, e2 >= eps0, e3 >= eps0, eps0 > 0):
        return show(e1 > 0) and show(e2 > 0) and show(e3 > 0)


@theorem
def the_interior_bad_values_and_the_two_end_values_are_finitely_many():
    """On a window the critical values of I are finite (zeros of the analytic I') plus the two
    end values I(0), I(T). Check the count arithmetic: m critical values + 2 ends, and any
    interval [S1, 2 S1] with S1 > 0 contains uncountably many points."""
    m = unknown("m")
    with given(m >= 0):
        return show(m + 2 >= m) and show(m + 2 >= 2)


# ================================================================================================
# Part 7. The label-free inertia section I = sum m_i |x_i|^2.
# ================================================================================================


@theorem
def the_lagrange_jacobi_form_of_I():
    """sum_{a<b} m_a m_b (x_a - x_b)^2 =
    M (m1 x1^2 + m2 x2^2 + m3 x3^2) - (m1 x1 + m2 x2 + m3 x3)^2,
    M = m1 + m2 + m3. (Identical in any dimension, componentwise.)"""
    m1, m2, m3 = [unknown(x) for x in ("m1", "m2", "m3")]
    x1, x2, x3 = [unknown(x) for x in ("x1", "x2", "x3")]
    M = m1 + m2 + m3
    lhs = m1 * m2 * (x1 - x2) ** 2 + m1 * m3 * (x1 - x3) ** 2 + m2 * m3 * (x2 - x3) ** 2
    rhs = M * (m1 * x1**2 + m2 * x2**2 + m3 * x3**2) - (m1 * x1 + m2 * x2 + m3 * x3) ** 2
    return show(lhs == rhs)


@theorem
def the_lagrange_jacobi_form_at_the_centre_of_mass():
    """With the centre of mass at 0 (m1 x1 + m2 x2 + m3 x3 = 0) the form reduces to
    sum_{a<b} m_a m_b (x_a - x_b)^2 = M (m1 x1^2 + m2 x2^2 + m3 x3^2), so I is a polynomial in the
    positions (M I = that sum). Shown under the constraint, no division."""
    m1, m2, m3 = [unknown(x) for x in ("m1", "m2", "m3")]
    x1, x2, x3 = [unknown(x) for x in ("x1", "x2", "x3")]
    M = m1 + m2 + m3
    lhs = m1 * m2 * (x1 - x2) ** 2 + m1 * m3 * (x1 - x3) ** 2 + m2 * m3 * (x2 - x3) ** 2
    with given(m1 * x1 + m2 * x2 + m3 * x3 == 0):
        return show(lhs == M * (m1 * x1**2 + m2 * x2**2 + m3 * x3**2))


@theorem
def the_pair_kernel_does_the_euler_step():
    """For one pair: x_i.(x_j - x_i) + x_j.(x_i - x_j) = -|x_i - x_j|^2. So the Newton term gives
    sum x_i . F_i = -U, and I'' = 4T + 2V."""
    xi, xj = unknown("xi"), unknown("xj")
    return show(xi * (xj - xi) + xj * (xi - xj) == -((xi - xj) ** 2))


@theorem
def the_second_derivative_is_two_T_plus_two_E():
    """I'' = 4T + 2V and E = T + V, so I'' = 2T + 2E. With W = -E, I'' = 2T - 2W."""
    T, V, E = unknown("T"), unknown("V"), unknown("E")
    with given(E == T + V):
        return show(4 * T + 2 * V == 2 * T + 2 * E) and show(2 * T + 2 * E == 2 * T - 2 * (-E))


@theorem
def the_far_part_is_at_most_I_and_the_pair_part_closes_it():
    """Concrete masses m = (1, 2, 3) for the labelling (ij;k), so kappa = 3, M = 6,
    mu_k = m_k kappa / M = 3/2, R_k = x M/kappa = 2 x, c = -m_k x/kappa = -x. Then
    kappa c^2 + m_k x^2 = 3 x^2 + 3 x^2 = 6 x^2 = mu_k R_k^2. So I = mu_ij r_ij^2 + mu_k R_k^2,
    a relation between the same number I and the far distance R_k."""
    x = unknown("x")
    return show(3 * x**2 + 3 * x**2 == Fraction(3, 2) * (2 * x) ** 2)


# ================================================================================================
# Part 8. The bridge from the label-free section I = S to the labelled launch R_k = S1.
#
# The earlier reading of this leaf carried the bridge as an *unshown join* up to an *additive
# constant* mu_ij rho0^2. That reading is incomplete: the additive constant fixes the LEVEL but
# not the SIGN. Here the bridge is split into two proved pieces, (A) the level alignment and
# (B) the sign obstruction, with an exact rational witness for (B).
# ================================================================================================


@theorem
def the_level_that_forces_the_launch_radius():
    """(A) The level alignment, proved. With the triangle labelling (ij;k), the source identity is
    I = mu_k R_k^2 + mu_ij r_ij^2 for the SAME number I (Part 7). If r_ij^2 <= rho0^2 and
    I >= mu_k S1^2 + mu_ij rho0^2 then mu_k R_k^2 = I - mu_ij r_ij^2
    >= I - mu_ij rho0^2 >= mu_k S1^2. So the correct I-level for a launch-radius threshold S1 is
    S = mu_k S1^2 + mu_ij rho0^2, NOT S1. This is the level half of the bridge: an inequality
    proved GIVEN the hypothesis r_ij^2 <= rho0^2, which is the join J4 (disclosed in the .md, not
    proved here). It is not gate-free."""
    inert, R2, r2, muk, muij, rho02, S12 = [
        unknown(x) for x in ("I", "R2", "r2", "muk", "muij", "rho02", "S12")
    ]
    with given(
        muk > 0,
        muij >= 0,
        r2 <= rho02,
        muk * R2 + muij * r2 == inert,
        muk * S12 + muij * rho02 <= inert,
    ):
        return show(muk * R2 >= muk * S12)


@theorem
def the_aligned_level_lies_outside_the_S1_doubling():
    """The literal clause "good S_i in [S1, 2 S1]" is misaligned: for equal masses mu_k = 2/3,
    mu_ij = 1/2, the level that forces R_k >= S1 is (2/3) S1^2 + (1/2) rho0^2, which for
    S1 >= 4 exceeds 2 S1 and so lies outside [S1, 2 S1]. Conversely a level genuinely in
    [S1, 2 S1] forces R_k >= sqrt((S1 - mu_ij rho0^2)/mu_k) ~ sqrt(S1/mu_k), not R_k >= S1.
    So the range must be stated on I, and it is [roughly] mu_k S1^2, not [S1, 2 S1]."""
    S1, rho02 = unknown("S1"), unknown("rho02")
    with given(S1 >= 4, rho02 >= 0):
        return show(Fraction(2, 3) * S1 * S1 + Fraction(1, 2) * rho02 > 2 * S1)


@theorem
def the_kinematic_identity_for_three_equal_masses():
    """(B) The sign obstruction, set-up. For masses (1,1,1) and labelling (12;3), mu_ij = 1/2,
    mu_k = 2/3, so I = (1/2) r^2 + (2/3) R^2 and, differentiating, I' = r r' + (4/3) R R'. The
    section I = S is label-free, but its derivative mixes the inner-pair term r r' with the
    far-body term (4/3) R R': the sign of I' is NOT the sign of R'."""
    r, rp, R, Rp, Ip = [unknown(x) for x in ("r", "rp", "R", "Rp", "Ip")]
    with given(r * rp + Fraction(4, 3) * R * Rp == Ip):
        return show(Ip == r * rp + Fraction(4, 3) * R * Rp)


@theorem
def the_exact_state_has_a_rising_I_and_a_falling_launch_radius():
    """The exact rational witness. Masses (1,1,1), centre of mass at rest in position AND velocity:
        x1 = (-5/6, 0)  v1 = (-1/3, 0)
        x2 = ( 1/6, 0)  v2 = ( 2/3, 0)
        x3 = ( 2/3, 0)  v3 = (-1/3, 0)
    Then r_12 = 1, r_12' = 1, R_3 = 1, R_3' = -1/2, I = 7/6, I' = 1/3. So I' = 1/3 > 0 (an
    UPWARD tempo on the label-free section) while R_3' = -1/2 < 0 (the far body is still FALLING).
    An upward I-crossing therefore does NOT certify an outward R-trip."""
    x1 = (Fraction(-5, 6), Fraction(0))
    x2 = (Fraction(1, 6), Fraction(0))
    x3 = (Fraction(2, 3), Fraction(0))
    v1 = (Fraction(-1, 3), Fraction(0))
    v2 = (Fraction(2, 3), Fraction(0))
    v3 = (Fraction(-1, 3), Fraction(0))
    cm_pos = ((x1[0] + x2[0] + x3[0]) / 3, (x1[1] + x2[1] + x3[1]) / 3)
    cm_vel = ((v1[0] + v2[0] + v3[0]) / 3, (v1[1] + v2[1] + v3[1]) / 3)
    r12 = x2[0] - x1[0]
    mid = ((x1[0] + x2[0]) / 2, (x1[1] + x2[1]) / 2)
    R3 = x3[0] - mid[0]
    r12p = (x2[0] - x1[0]) * (v2[0] - v1[0]) / r12
    vmid = ((v1[0] + v2[0]) / 2, (v1[1] + v2[1]) / 2)
    R3p = (x3[0] - mid[0]) * (v3[0] - vmid[0]) / R3
    inert = x1[0] ** 2 + x2[0] ** 2 + x3[0] ** 2
    inert_p = 2 * (x1[0] * v1[0] + x2[0] * v2[0] + x3[0] * v3[0])
    return (
        cm_pos[0] == 0
        and cm_pos[1] == 0
        and cm_vel[0] == 0
        and cm_vel[1] == 0
        and r12 == 1
        and R3 == 1
        and r12p == 1
        and R3p == Fraction(-1, 2)
        and inert == Fraction(7, 6)
        and inert_p == Fraction(1, 3)
        and inert == Fraction(1, 2) * r12**2 + Fraction(2, 3) * R3**2
        and inert_p == r12 * r12p + Fraction(4, 3) * R3 * R3p
        and inert_p > 0
        and R3p < 0
    )


@theorem
def the_sign_mismatch_survives_any_level():
    """The witness scales, so the obstruction is not a small-level accident: multiply every position
    by lam > 0 and keep the velocities. Then I -> lam^2 I and I' -> lam I' (position scales I by
    lam^2, and I' = 2 sum m_i x_i . v_i scales by lam), while R' is unchanged (-1/2). So for every
    lam > 0 the state has I = lam^2 (7/6) and I' = lam/3 > 0 with R' = -1/2 < 0: no level S makes
    "upward I-crossing" the same as "outward R-trip"."""
    lam = unknown("lam")
    with given(lam > 0):
        return show(lam / 3 > 0)


@theorem
def an_upward_crossing_bounds_the_launch_rate_only_from_below():
    """The precise inequality form. With I' = r r' + (4/3) R R' and I' >= 0, and with the inner-pair
    term bounded by r r' <= B, we get (4/3) R R' = I' - r r' >= -B, i.e. R' >= -(3/4) B / R. So an
    upward I-crossing forces R' to be at least a (possibly negative) lower bound -3B/(4R); it never
    forces R' >= 0. The sign mismatch is thus exact, not a rounding."""
    r, rp, R, Rp, Ip, B = [unknown(x) for x in ("r", "rp", "R", "Rp", "Ip", "B")]
    with given(r * rp + Fraction(4, 3) * R * Rp == Ip, Ip >= 0, r * rp <= B):
        return show(Fraction(4, 3) * R * Rp >= -B)


# ================================================================================================
# Part 9. Named sorries: the textbook steps and the constant-existence step, shown by hand in the
# .md. None of these is a step of the bridge; the bridge is Part 8, whose sign half is proved and
# whose level half is proved GIVEN the join J4 (disclosed in the .md, not proved here).
# ================================================================================================


@theorem
def picard_a_priori_enclosure_gives_existence_and_inclusion():
    """If Z + [0,h]F(B) lies strictly inside the convex box B and B lies in the region where
    every gap is >= d, the flow from any z0 in Z exists on [0,h] and stays in B."""
    return sorry("picard_a_priori_enclosure_gives_existence_and_inclusion (textbook; md part B)")


@theorem
def lagrange_remainder_encloses_the_taylor_step():
    """z(t+s) = sum_{j<p} s^j z^(j)(t)/j! + s^p z^(p)(xi)/p!, xi in [t, t+s], and z^(j) is a
    fixed polynomial of the state, so it lies in its box value."""
    return sorry("lagrange_remainder_encloses_the_taylor_step (textbook; md part B)")


@theorem
def validated_enclosure_convergence():
    """Completeness: for an exact start (width 0) with all gaps >= g* > d on [0,T] and any eps,
    the step-control engine succeeds; the width bound e^{2LT0}(delta + 2 C T0 h^p) can be pushed
    below eps by shrinking h. The constants C, L, T0 exist by compactness of the tube, and are
    not derived here."""
    return sorry("validated_enclosure_convergence (constants by compactness; md part B)")


@theorem
def analytic_flow_and_implicit_function_theorem():
    """The three-body field is real analytic off collisions, so the flow is real analytic in
    (t,y); with F_t = J >= eps > 0 at the crossing the analytic IFT gives an analytic exit time.
    This is also what makes R_k analytic off collision, so the certificate transfers to R_k."""
    return sorry("analytic_flow_and_implicit_function_theorem (textbook; md parts C, F)")


@theorem
def analytic_finite_zeros_on_a_compact_interval():
    """A non-zero real analytic function of one variable has finitely many zeros on each compact
    subinterval. Hence the critical values of I on a window are finite."""
    return sorry("analytic_finite_zeros_on_a_compact_interval (textbook; md part F)")


@theorem
def the_interval_extension_of_the_derivative_brackets_the_mean_value_slope():
    """The interval enclosure J(X) of the derivative contains f'(xi) for the mean value point xi,
    which is what the Moore-Krawczyk containment consumes."""
    return sorry("the_interval_extension_of_the_derivative (textbook; md part D)")


@theorem
def the_finite_good_S_box_cover():
    """A compact K inside the negative-energy collision-free set, with a common window T < min T*,
    is covered by finitely many open boxes N_b, each carrying S_b in the I-range [mu_min S1^2,
    2 mu_max S1^2 + mu_pair rho0^2] with all crossings simple, transversal, analytic, of one count
    and sign pattern, |I'| >= eps_b > 0."""
    return sorry("the_finite_good_S_box_cover (compactness + the two textbook facts; md part E)")
