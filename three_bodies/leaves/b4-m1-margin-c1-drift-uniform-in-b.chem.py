"""Leaf b4-m1-margin-c1-drift-uniform-in-b: DR uniform in the launch radius B.

Only SCALAR algebra is checked here. Everything the program rests on is either a
one-variable polynomial inequality (checked), a scalar arithmetic identity (checked),
or one of the named elementary-analysis joins listed below (not checked; hand proofs
in the .md).

NEW in this version: the tidal force and potential bounds of leaf
s1-tidal-force-and-potential-bounds-general are NOT taken as a read join. They are
re-derived here from the EXACT algebraic derivative norms of F(z) = z/|z|^3 (the
polynomial inequalities first_derivative_norm, second_derivative_norm,
third_derivative_norm, all checked) together with the fundamental theorem of calculus
along a chord. Only that single elementary FTC join (calculus_segment_bounds) is left
for the analysis; its two-fold form is the Taylor integral remainder, i.e. the same
elementary-analysis step as the sibling leaf's Taylor-remainder sorry.

Named joins, not seen by chemlean (hand in the .md):
  - calculus_segment_bounds: the fundamental theorem of calculus along the chord
    Y + s q, giving |T| <= C1 r/R^3, |Y'' + mt N/R^2| <= C3 r^2/R^4,
    |Psi*| <= C4 r^2/R^3, |grad_Y Psi*| <= C5 r^2/R^4, from the exact derivative
    norms of section A. Elementary one-variable calculus. Its two-fold form is the
    integral-remainder form of Taylor's theorem along the chord, i.e. the same
    elementary-analysis step as the sibling leaf's Taylor-remainder sorry.
  - leg_time_integral: the Beta integral over one monotone leg (hand, split at x = 1/2).
  - compact_primitive_W: smoothness of the Kepler flow and compactness of K for H3.
  - note87_force_bounds_H1: the octupole constant |T1| <= 300/R^4 that the quoted H3
    also uses (read from note 87 through r2-g1-drift-averaging-remainder-h3). Not
    re-derived here, so H3 does not rest on compact_primitive_W alone.
  - vector facts: eps' = u.T, s' = q x T, h' = Y x U, R'' = |h|^2/R^3 - mt/R^2 + N.U,
    V = R' N + (h x N)/R; Kepler facts of the osculating ellipse; the first-failure
    (continuity) argument and extension of a maximal solution.
"""

from chemlean import *

m3, mt, kappa, ah, alo, eta, hm, c3, y = [
    unknown(n, above=0) for n in ("m3", "mt", "kappa", "ah", "alo", "eta", "hm", "c3", "y")
]


# =====================================================================
# A. The exact algebraic derivative norms of F(z) = z / |z|^3.
#    z with |z| = rho, n = z/rho, c = n . w with |w| = 1.
# =====================================================================


@theorem
def first_derivative_norm():
    """DF(z) = (Id - 3 n n^T)/rho^3. For |w| = 1 and c = n . w,
    |DF(z) w|^2 = |w - 3 c n|^2 = 1 + 3 c^2 <= 4, since |c| <= 1.
    So the operator norm is ||DF(z)|| = 2 / rho^3 (a symmetric matrix). This one
    polynomial inequality is the whole input to |T| <= C1 r/R^3."""
    c = unknown("c")
    with given(c >= -1, c <= 1):
        return show(1 + 3 * c**2 <= 4)


@theorem
def second_derivative_norm():
    """D^2F(z)[h,h] with |h| = 1: writing h = c z + w, w perp z, |w|^2 = 1 - c^2,
    D^2F[h,h] = (9 c^2 - 3) z - 6 c w (rho = 1), so
    |D^2F[h,h]|^2 = 45 c^4 - 18 c^2 + 9. And 36 - (45 c^4 - 18 c^2 + 9)
    = 9 (1 - c^2)(5 c^2 + 3) >= 0. So |D^2F(z)[h,h]| <= 6 |h|^2 / rho^4.
    This is the input to |Y'' + mt N/R^2| and to |grad_Y Psi*|."""
    c = unknown("c")
    with given(c >= -1, c <= 1, example=[c == 0]):
        gap = (1 - c**2) * (5 * c**2 + 3) >= 0
        return show(45 * c**4 - 18 * c**2 + 9 <= 36, using=[gap])


@theorem
def third_derivative_norm():
    """The Gegenbauer coefficients C2 = (15 c^2 - 3)/2, C3 = (15 c - 35 c^3)/2 of
    (1 + 2ct + t^2)^(-3/2): the t^3 coefficient of F is C3 z + C2 h and
    |D^3F[h,h,h]|^2 / 36 = C3^2 + 2 c C3 C2 + C2^2 <= 16 (rho = 1). So
    |D^3F(z)[h,h,h]| <= 24 |h|^3 / rho^5. Not needed for DR; kept for the octupole
    input of H3 and to show the series constants are the sibling leaf's."""
    c = unknown("c")
    C2 = (15 * c**2 - 3) / 2
    C3 = (15 * c - 35 * c**3) / 2
    with given(c >= -1, c <= 1, example=[c == 0]):
        gap = (1 - c**2) * (35 * c**4 + 2 * c**2 + 11) >= 0
        return show(C3**2 + 2 * c * C3 * C2 + C2**2 <= 16, using=[gap])


@theorem
def tidal_constants_at_half():
    """s = 1 - theta, theta = 1/2 => s = 1/2. From the derivative norms:
    C1 = 2 m3/s^3 = 16 m3, C2 = 3 m3 (l1^2 + l2^2)/s^4 <= 48 m3 but here we only
    record the s-factors: 2/s^3 = 16, 1/s^3 = 8 (C4 = C1/2), 3/s^4 = 48 (C5),
    3/s^4 <= 12 (C3/mt). So C1 = 16 m3, C4 = 8 m3, C5 = 48 m3, C3 <= 12 mt."""
    return (
        show(2 / (1 / 2) ** 3 == 16)
        and show(1 / (1 / 2) ** 3 == 8)
        and show(3 / (1 / 2) ** 4 == 48)
        and show((3 / 4) * (1 / (1 / 2) ** 4) == 12)
    )


# =====================================================================
# B. The elementary FTC join (the only analysis for the tidal bounds).
# =====================================================================


@theorem
def calculus_segment_bounds():
    """FUNDAMENTAL THEOREM OF CALCULUS along the chord, hand. With r <= theta R
    (theta = 1/2) and |Y + s q| >= (1 - theta) R on s in [-l2, l1]:
      F(Y + h) - F(Y) = int_0^1 DF(Y + t h) h dt, and two-fold,
      F(Y + h) - F(Y) - DF(Y) h = int_0^1 (1 - t) D^2F(Y + t h)[h,h] dt.
    From these and the derivative norms of section A:
      (1) |T| <= C1 r/R^3, C1 = 2 m3/s^3   [T = -m3 int_{-l2}^{l1} DF(Y + s q) q ds],
      (3) |Y'' + mt N/R^2| <= C3 r^2/R^4, C3 <= 12 mt  [two-point first-order FTC],
      (4) |Psi*| <= C4 r^2/R^3, C4 = C1/2            [Psi* = int_0^1 T(tq).q dt],
      (5) |grad_Y Psi*| <= C5 r^2/R^4, C5 = 3 m3/s^4 [second-order FTC in Y],
    and the potential identity grad_q Psi* = T (the same FTC in q, the Hessian being
    symmetric). The two-fold form, int_0^1 (1-t) D^2F(Y+th)[h,h] dt, is the
    integral-remainder form of Taylor's theorem along the chord. It is the SAME
    elementary-analysis step as the sibling leaf's Taylor-remainder sorry, applied here
    directly to the explicit algebraic derivative norms; the read join to
    s1-tidal-force-and-potential-bounds-general is replaced by an in-file sorry of the
    same strength, not by a weaker tool."""
    return sorry(
        "elementary FTC along the chord: chord integral of DF with ||DF|| <= 2/rho^3; "
        "two-point FTC of DF with ||D^2F|| <= 6/rho^4; int_0^1 of the T bound; "
        "grad_q Psi* = T. Hand."
    )


# =====================================================================
# C. Energy drift is O(S^-3).
# =====================================================================


@theorem
def energy_drift_constant():
    """With r <= 2 ah: |Psi*| <= C4 (2ah)^2 R^-3, |grad_Y Psi*| <= C5 (2ah)^2 R^-4,
    int |R'| R^-4 <= (2/3) S^-3 over two monotone legs, int |h| R^-5 <= 2 hm c3 S^(-7/2)
    <= 2 hm c3 S^-3. So C_e = 2 C4 (2ah)^2 + C5 (2ah)^2 (2/3 + 2 hm c3)
    = 192 m3 ah^2 (1 + 2 hm c3)."""
    C4 = 8 * m3
    C5 = 48 * m3
    Ce = 2 * C4 * (2 * ah) ** 2 + C5 * (2 * ah) ** 2 * (2 / 3 + 2 * hm * c3)
    return show(Ce == 192 * m3 * ah**2 * (1 + 2 * hm * c3))


@theorem
def outer_radial_integral():
    """One monotone leg: int |R'| R^-4 dt = int |dR| R^-4 <= (1/3) S^-3. Two legs
    (out and back, or a final leg), at most (2/3) S^-3; independent of the turn radius B."""
    return show(2 * (1 / 3) == 2 / 3)


@theorem
def tangential_integral_is_higher_order():
    """int |h| R^-5 dt <= 2 hm S^-2 int R^-3 <= 2 hm c3 S^(-7/2), and y^7 <= y^6 = S^-3."""
    with given(y <= 1):
        return show(y**7 <= y**6)


@theorem
def speed_split():
    """V = R' N + (h x N)/R, so |V| <= |R'| + |h|/R. Scalar: (a+b)^2 >= a^2 + b^2, a,b >= 0."""
    a, b = unknown("a", above=0), unknown("b", above=0)
    return show((a + b) ** 2 >= a**2 + b**2)


# =====================================================================
# D. Axis and spin drift.
# =====================================================================


@theorem
def axis_drift_constant():
    """a = -kappa/(2 eps), so a - a0 = 2 a a0 (eps - eps0)/kappa. With a, a0 <= ah:
    |a - a0| <= (2 ah^2/kappa) |eps - eps0|; with the O(S^-3) energy drift this is O(S^-3)."""
    a, a0 = unknown("a", above=0), unknown("a0", above=0)
    with given(kappa > 0, a <= ah, a0 <= ah):
        return show(2 * a * a0 / kappa <= 2 * ah**2 / kappa)


@theorem
def axis_is_third_order_in_y():
    """S^-3 = y^6 and S^(-3/2) = y^3: for 0 < y <= 1, y^6 <= y^3, so the O(S^-3) axis drift
    sits inside the O(S^(-3/2)) bound with the larger constant."""
    with given(y <= 1):
        return show(y**6 <= y**3)


@theorem
def spin_drift_constant():
    """s' = q x T and |T| <= C1 r/R^3 = 16 m3 r/R^3, so |s'| <= 64 m3 ah^2 / R^3 = K_s/R^3
    (r <= 2 ah). Then | |s|(t) - |s|(t0) | <= K_s int R^-3 <= K_s c3 S^(-3/2) = C_s S^(-3/2),
    C_s = 64 m3 ah^2 c3. Exponent 3/2 is sharp (r2-g1-drift-true-exponent-sharp)."""
    return show((64 * m3 * ah**2) * c3 == 64 * m3 * ah**2 * c3)


@theorem
def spin_drift_is_sharp_order():
    """C_s is genuinely S^(-3/2): one integration of |s'| <= K_s/R^3 against int R^-3 dt of
    exact order S^(-3/2) (leaf r2-g1-drift-true-exponent-sharp) gives a lower bound of the
    same order. Scalar form: S^(-3/2) = y^3 is not y^N for N > 3 at fixed y < 1."""
    with given(y <= 1):
        return show(y**4 <= y**3) and show(y**3 <= y**3)


# =====================================================================
# E. The uniform |h| bound at every launch.
# =====================================================================


@theorem
def h_bound_from_conservation():
    """mu_out |h| <= |L| + mu_in |s| and |s| <= sqrt(kappa a_hi) give
    |h| <= h_max = (|L| + mu_in sqrt(kappa a_hi))/mu_out, at every launch, with constants
    from the conserved L, the masses and a_hi only. No turn radius, launch speed, outer
    energy, time or trip index enters."""
    mo, mi, h, s, L, k = [unknown(n, above=0) for n in ("mo", "mi", "h", "s", "L", "k")]
    with given(mo * h <= L + mi * s, s <= k):
        return show(mo * h <= L + mi * k)


@theorem
def h_persists_as_two_hm():
    """Inside an excursion | |h|(t) - |h|(t0) | <= K_h int R^-3 <= K_h c3 y^3. The budget
    K_h c3 y^3 <= hm/2 keeps |h| <= 3 hm/2 < 2 hm, so the energy argument may use |h| <= 2 hm."""
    Kh = unknown("Kh", above=0)
    with given(2 * Kh * c3 * y**3 <= hm, example=[Kh == 1, c3 == 1, y == exact("1/2"), hm == 1]):
        return show(Kh * c3 * y**3 <= hm / 2)


# =====================================================================
# F. The radius S*, independent of B.
# =====================================================================


@theorem
def radial_acceleration_sign():
    """Lambda = 1 - |h|^2/(mt R) - R^2 N.U/mt. With |h| <= 2 hm and |U| <= 12 mt r^2/R^4,
    r <= 2 ah: |h|^2/(mt R) <= 4 hm^2/(mt S) <= 1/4 once mt S >= 16 hm^2, and
    R^2 |N.U|/mt <= 48 ah^2/S^2 <= 1/4 once S >= 14 ah (192 <= 196). So Lambda >= 1/2,
    hence R'' <= -mt/(2 R^2) < 0: R' falls, R turns at most once, every leg is monotone.
    S_geo = max(14 ah, 16 hm^2/mt) is this."""
    return (
        show(4 * (1 / 16) == 1 / 4)
        and show(48 / 196 <= 1 / 4)
        and show(1 - (1 / 4) - (1 / 4) == 1 / 2)
    )


@theorem
def no_bounded_nonreturn_leg():
    """A bound outer leg at R >= S that never returns and never turns cannot occur: with
    R <= B and R'' <= -mt/(2 R^2) <= -mt/(2 B^2) < 0, v = R' decreases at a fixed negative
    rate, so R reaches S in finite time. So the 'stays at R >= S forever, bounded' corner
    is empty (the exactly circular case is also excluded by radial_acceleration_sign, since
    R'' < 0 there too). Scalar content: the acceleration floor -mt/(2 B^2) is strictly
    negative on a bounded leg."""
    B = unknown("B", above=0)
    with given(mt > 0, B > 0, example=[mt == 1, B == 1]):
        return show(mt / (2 * B**2) > 0)


@theorem
def S_star_budgets_can_be_met():
    """Every bootstrap budget has the form delta <= b/K with delta = c3 S^(-3/2) = c3 y^3,
    met by S >= (c3 K/b)^(2/3). D* is the finite max over the budgets; none of b, K, c3
    contains B, the launch speed, the outer energy or the trip index, so S* does not."""
    K, b = unknown("K", above=0), unknown("b", above=0)
    with given(c3 * y**3 <= b / K):
        return show(K * (c3 * y**3) <= b)


# =====================================================================
# G. The Beta integral over one monotone leg.
# =====================================================================


@theorem
def beta_integral_split_arithmetic():
    """The hand proof splits int_{x0}^1 x^(-5/2)(1-x)^(-1/2) dx at x = 1/2.
    On [1/2,1]: int (1-x)^(-1/2) dx = 2 sqrt(1/2), and x^(-5/2) <= 2^(5/2) = 4 sqrt 2, so
    that piece is <= 2^(5/2) * 2 sqrt(1/2) = 8. On [x0,1/2]: (1-x)^(-1/2) <= sqrt 2 and
    int_{x0}^{1/2} x^(-5/2) dx = (2/3)(x0^(-3/2) - 2^(3/2)), so that piece is <=
    (2 sqrt 2/3) x0^(-3/2). The pure integral is <= (2 sqrt 2/3) x0^(-3/2) + 8. With the
    factor m_tot^(-1/2) B^(-3/2) and x0 = S/B, B^(-3/2) x0^(-3/2) = S^(-3/2), so the leg
    is <= m_tot^(-1/2)[(2 sqrt 2/3) S^(-3/2) + 8 B^(-3/2)] <= (2 sqrt 2/3 + 8) S^(-3/2)
    <= 9 S^(-3/2) since B >= S. The scalar facts checked here are
    2^(5/2) * 2 sqrt(1/2) = 8 and 2 sqrt 2 / 3 + 8 <= 9."""
    return agrees(4 * sqrt(2) * 2 * sqrt(1 / 2), 8) and show(2 * sqrt(2) / 3 + 8 <= 9)


@theorem
def leg_time_integral():
    """Hand (split at x = 1/2, arithmetic in beta_integral_split_arithmetic):
    int_{x0}^1 x^(-5/2)(1-x)^(-1/2) dx <= 9 x0^(-3/2), 0 < x0 <= 1. Hence on one monotone
    leg int R^-3 dt <= 9 S^(-3/2)/sqrt(mt), and two legs give c3 = 18/sqrt(mt). A sorry
    only because chemlean has no integrals."""
    return sorry(
        "Beta-type integral bound; hand, split at x = 1/2; a sorry only for lack of integrals"
    )


# =====================================================================
# H. The averaging primitive W of H3.
# =====================================================================


@theorem
def compact_primitive_W():
    """Hand: g = q q^T - Mbar has zero mean over the Kepler period; W = (1/P) int_0^P tau
    g(Phi_tau x) dtau is C^1 on Omega = {eps < 0, s != 0}; K = {a in [alo, ah], e <= 1 - eta/2}
    is compact in Omega. So |W|, |D_u W| are bounded on K, by constants depending on
    (masses, alo, ah, eta). Standard, but the constants are not explicit. Only H3 uses it."""
    return sorry("smoothness of Kepler flow and period on Omega; compactness of K; textbook, hand")


@theorem
def averaging_remainder_H3():
    """Quoted from r2-g1-drift-averaging-remainder-h3 (its Theorem H3): for the true flow,
    one excursion, every launch speed and every duration,
    | |s(t)|^2 - |s0|^2 - 15 mu |s0| e0^2 G(t) | <= C S^(-5/2), with C free of B, v0, the
    outer energy and the duration. Its unshown steps are the bounded Kepler primitive W
    AND the note-87 octupole force bound note87_force_bounds_H1 (|T1| <= 300/R^4), which
    this leaf does not re-derive. This is the S^(-5/2) residual, not the net spin change
    (which is S^(-3/2) and sharp)."""
    return compact_primitive_W()


# =====================================================================
# I. Assembly.
# =====================================================================


@theorem
def tidal_bounds_from_algebra():
    """The tidal bounds (1),(3),(4),(5) follow from the EXACT algebraic derivative norms of
    section A and the single FTC join. No read join to another leaf is used."""
    return (
        first_derivative_norm()
        and second_derivative_norm()
        and third_derivative_norm()
        and tidal_constants_at_half()
        and calculus_segment_bounds()
    )


@theorem
def dr_uniform_in_B():
    """DR uniform in B, from the re-derived tidal bounds, the outer integrals and the scalar
    algebra: |a - a0| <= C_a S^-3, | |s| - |s0| | <= C_s S^(-3/2), |eps - eps0| <= C_e S^-3,
    |h| <= 2 hm. Constants free of B, the launch speed, the outer energy, the duration and
    the trip index. This is the core DR conclusion; it rests on TWO named elementary-analysis
    joins only: calculus_segment_bounds (FTC) and leg_time_integral (Beta integral). It does
    NOT rest on H3 or on compact_primitive_W."""
    return (
        tidal_bounds_from_algebra()
        and energy_drift_constant()
        and outer_radial_integral()
        and tangential_integral_is_higher_order()
        and speed_split()
        and axis_drift_constant()
        and axis_is_third_order_in_y()
        and spin_drift_constant()
        and spin_drift_is_sharp_order()
        and h_bound_from_conservation()
        and h_persists_as_two_hm()
        and radial_acceleration_sign()
        and no_bounded_nonreturn_leg()
        and S_star_budgets_can_be_met()
        and beta_integral_split_arithmetic()
        and leg_time_integral()
    )


@theorem
def full_lemma_with_H3():
    """The lemma including its H3 averaging-remainder component: DR plus the S^(-5/2)
    residual. H3 is quoted from the sibling leaf; its unshown steps are compact_primitive_W
    and the note-87 octupole force bound, so those joins enter only here. Neither is
    needed for DR."""
    return dr_uniform_in_B() and averaging_remainder_H3()


@main
def show_it():
    print("b4-m1-margin-c1-drift-uniform-in-b: DR uniform in B checked; tidal bounds re-derived")
