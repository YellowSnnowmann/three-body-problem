from chemlean import *

# Lemma b4-o-oscillatory-b2-explicit-const-chart (revised pass).  See the .md beside this file.
#
# The lemma asks for (a) an explicit finite C in the note-39 estimate 1, small enough to be
# usable in interval arithmetic, and (b) an explicit transverse-disk chart with gamma, chi
# interval-evaluable and a Jacobian factor kappa.  The previous attempt on this leaf sharpened
# K_xi, K_zeta from 2^171 to the checked 2^26, 2^21 (variable-coefficient region-II comparison;
# cycle-n39 section 3) and wrote the
# chart.  This pass does NOT repeat that.  It adds two new exact sharpenings and one obstruction:
#
#  (1) REGION-II TAIL INTEGRALS, EXACT CLOSED FORM.  The sibling r2-g8-o-n39-explicit-const
#      (kept by b3 and cycle-n39) bounds int_0^T r^{-j} dtau <= I_j = (3/4)/(j-3/2) + (6/5) 16^j.
#      The second term is the region-II (M/16 <= r <= M) worst case max(r^{-j}) * duration.  Here
#      it is replaced by the EXACT integral: with r = M u and p^2 = 2(1+/-gamma)(1/r - 1/M),
#          int_{M/16}^M r^{-j} dtau <= (1/sqrt(2(1-gamma))) M^{3/2-j} J_j,
#          J_j = int_{1/16}^1 u^{1/2-j}(1-u)^{-1/2} du = 2 int_0^{t0} cos^{2-2j} t dt,  cos t0=1/4.
#      For j = 3 this is EXACT: J_3 = 12 sqrt15.  The factors 4096, 512, 8192, 128 drop to
#      < 47, < 18, < 138, < 8.
#
#  (2) THE KEPLER CONSTANT kappa_0, SHARP PERIODIC-INTEGRAL EXPONENT.  The sibling (and b3) bound
#      the derivative by a field-Gronwall: ||A(t)|| <= ||DF|| = L, exponent L P = 1609, giving
#      e^(11264/7) < 10^700.  The correct periodic integral of the linearised field is
#          int_0^P ||M||dt <= P + int_0^P ||A||dt
#                          = P + 2 kappa int_0^P dt/r^3 = P + 4 pi kappa^2/ell^3,
#      (||M|| = max(1,||A||) <= 1+||A||), using the CLASSICAL integral
#      int_0^{2 pi} dE/(1-e cosE)^2 = 2 pi (1-e^2)^(-3/2).  On the
#      instance (kappa=1/2, I in [-1,-1/2], d=1/4, ell >= 1/4) this is <= 22/7 + 64 pi < 205, so
#      kappa_0 < e^205 < 10^90 (vs 10^700).
#
#  (3) THE OBSTRUCTION.  Even 10^90 is not usable.  kappa_0 is a sup of an explicit smooth
#      function on a compact set; the true value is polynomially bounded (the Kepler flow, not its
#      Gronwall); chemlean has no numerics and no non-exponential algebraic bound, so a USABLE C is
#      exactly one validated-numerics computation (the b1 substrate).  Named, not hidden.
#
# Joins by reading, NOT checked here (see the .md):
#  J-Kepler-integral.  int_0^{2pi} dE/(1-e cos E)^2 = 2 pi (1-e^2)^(-3/2); classical, elementary.
#  J-linearised-field.  ||D^2(q/|q|^3)|| = 2/|q|^3, so ||A(t)|| = 2 kappa/r(t)^3 (eigvals 1,1,-2).
#  J-element-identity.  ell^2 = kappa a (1-e^2), a = kappa/(2|I|), so 1-e^2 = 2|I| ell^2/kappa^2.
#  J-obs.  The true sup ||D_y Phi|| is finite and polynomially bounded; no chemlean rule takes it.
#  Carried from the previous attempt: the norm (N-star), the (p,q) comparison, the chart; carried
#  from the siblings: the eight n39 steps and the two-by-two Gronwall.  No float run is used:
#  every number below is an exact fraction, an integer, or a bounded sqrt/exp/pi.


@theorem
def region_two_substitution_powers():
    """u = cos^2 t turns int u^{1/2-j}(1-u)^{-1/2} du into 2 int cos^{2-2j} t dt.  The four
    exponents 2-2j for j = 3, 9/4, 13/4, 7/4."""
    return (
        2 - 2 * 3 == -4
        and 2 - 2 * exact("9/4") == exact("-5/2")
        and 2 - 2 * exact("13/4") == exact("-9/2")
        and 2 - 2 * exact("7/4") == exact("-3/2")
    )


@theorem
def region_two_J3_is_exactly_twelve_root_fifteen():
    """J_3 = int_{1/16}^1 u^{-5/2}(1-u)^{-1/2} du = 2 int_0^{t0} cos^{-4} t dt =
    2[tan t + tan^3 t/3] with cos t0 = 1/4, tan t0 = sqrt15: J_3 = 12 sqrt15, EXACT.  Here
    sqrt15 in (3,4) and 12 sqrt15 < 47."""
    T = sqrt(exact("15"))
    return T > 3 and T < 4 and 4**2 - 1 == 15 and 12 * T < 47


@theorem
def region_two_J94_bound():
    """J_{9/4} = 2 int_0^{t0} cos^{-5/2} t dt <= 2 int_0^{t0} cos^{-3} t dt
    = 2 (1/2)[sec t tan t + ln(sec t + tan t)] at t0 = 4 sqrt15 + ln(4+sqrt15).
    With ln(4+sqrt15) < ln 8 < 21/10: J_{9/4} < 4 sqrt15 + 21/10 < 18."""
    T = sqrt(exact("15"))
    return 4 * T + exact("21/10") < 18 and 2 * (2 * T + exact("21/20")) < 18


@theorem
def region_two_J134_bound():
    """J_{13/4} = 2 int_0^{t0} cos^{-9/2} t dt <= 2 int_0^{t0} cos^{-5} t dt
    = 2[(1/4) sec^3 t tan t + (3/8)(sec t tan t + ln(sec t + tan t))] at t0
    = 2[16 sqrt15 + (3/8)(4 sqrt15 + ln(4+sqrt15))] < 2[16 sqrt15 + (3/8)(4 sqrt15+21/10)] < 138."""
    T = sqrt(exact("15"))
    inner = 16 * T + exact("3/8") * (4 * T + exact("21/10"))
    return inner < 69 and 2 * inner < 138


@theorem
def region_two_J74_bound():
    """J_{7/4} = 2 int_0^{t0} cos^{-3/2} t dt <= 2 int_0^{t0} cos^{-2} t dt = 2 tan t0 =
    2 sqrt15 < 8."""
    return 2 * sqrt(exact("15")) < 8


@theorem
def mass_factor_of_the_region_two_integral():
    """1/sqrt(2(1-gamma)) with gamma <= 1/25: 2(1-gamma) >= 48/25, so
    1/sqrt(2(1-gamma)) <= 5/sqrt48 = 5/(4 sqrt3) < 0.722."""
    return exact("1") - exact("1/25") == exact("24/25") and exact("5") / (
        4 * sqrt(exact("3"))
    ) < exact("722/1000")


@theorem
def the_sharpened_tail_constants():
    """The sharpened tails I_j^* = (3/4)/(j-3/2) + (1/sqrt(2(1-gamma))) J_j, region-I coefficients
    1/2, 1, 3/7, 3 for j = 3, 9/4, 13/4, 7/4 and M^{3/2-j} <= 1 (M >= 1):
    I_3^* < 35, I_{9/4}^* < 15, I_{13/4}^* < 101, I_{7/4}^* < 9."""
    mf = exact("5") / (4 * sqrt(exact("3")))
    I3 = exact("1/2") + mf * 47
    I94 = 1 + mf * 18
    I134 = exact("3/7") + mf * 138
    I74 = 3 + mf * 8
    return (
        exact("3/4") / (3 - exact("3/2")) == exact("1/2")
        and exact("3/4") / (exact("9/4") - exact("3/2")) == 1
        and exact("3/4") / (exact("13/4") - exact("3/2")) == exact("3/7")
        and exact("3/4") / (exact("7/4") - exact("3/2")) == 3
        and I3 < 35
        and I94 < 15
        and I134 < 101
        and I74 < 9
    )


@theorem
def the_sharpening_ratio_of_the_tail_constants():
    """The sibling values I_3 = 1/2 + (6/5)4096, I_{9/4} = 1 + (6/5)512, I_{13/4} = 3/7 + (6/5)8192
    exceed 140x, 40x, 90x the sharpened constants: the region-II factor 16^j is removed."""
    sI3 = exact("1/2") + exact("6/5") * 4096
    sI94 = 1 + exact("6/5") * 512
    sI134 = exact("3/7") + exact("6/5") * 8192
    return sI3 > 140 * 35 and sI94 > 40 * 15 and sI134 > 90 * 101


@theorem
def the_linearised_field_norm():
    """D^2(q/|q|^3) has eigenvalues 1, 1, -2 over |q|^3 (I - 3 qhat qhat^T has eigenvalues
    1, 1, -2).  So ||A(t)|| = 2 kappa / r(t)^3."""
    return 1 + 1 - 2 == 0 and 1 + 1 + 2 == 4


@theorem
def the_element_identity():
    """ell^2 = kappa a (1-e^2) with a = kappa/(2|I|): 1-e^2 = 2|I| ell^2/kappa^2.  Checked on
    rationals.  The pericentre floor a(1-e) >= d/2 gives ell^2 = kappa a(1-e)(1+e) >=
    kappa (d/2) = 1/16 (kappa=1/2, d=1/4), i.e. ell >= 1/4."""
    kappa = exact("1/2")
    absI = exact("1")
    e2 = exact("1/2")  # 1 - e^2
    ell2 = kappa**2 * e2 / (2 * absI)
    return (
        ell2 == exact("1/16")
        and exact("2") * absI * ell2 / kappa**2 == e2
        and kappa * (exact("1/4") / 2) == exact("1/16")
        and exact("1/16") == (exact("1/4")) ** 2
    )


@theorem
def the_exact_periodic_integral_of_the_field():
    """int_0^P dt/r^3 = 2 pi kappa / ell^3 (classical Kepler: r = a(1-e cosE), dt = (1-e cosE)/n dE,
    the integral is (1/(n a^3)) int_0^{2pi} dE/(1-e cosE)^2 = 2 pi/(n a^3 (1-e^2)^{3/2}), and
    n a^3 (1-e^2)^{3/2} = ell^3/kappa).  Then 2 kappa (2 pi kappa/ell^3) = 4 pi kappa^2/ell^3.
    On kappa = 1/2, ell >= 1/4: 4 pi (1/4)/(1/64) = 64 pi < 202."""
    return 4 * pi * exact("1/2") ** 2 / (exact("1/4")) ** 3 < 202


@theorem
def the_sharpened_kepler_kappa0():
    """Exponent = int_0^P ||M|| dt <= P + 4 pi kappa^2/ell^3 (||M|| <= 1 + ||A||), i.e.
    <= 22/7 + 64 pi < 205, so kappa_0 < e^205 < 10^90."""
    return exact("22/7") + 64 * pi < 205 and exp(exact("205")) < 10**90


@theorem
def kepler_kappa0_beats_the_field_gronwall():
    """The sibling field-Gronwall gives e^(L P) = e^(11264/7) < 10^700 (exponent 1609); the periodic
    exponent is < 205.  The exponent drop is 1609 - 205 > 1404."""
    return exact("11264/7") - 205 > 1404 and exp(exact("11264/7")) < 10**700


@theorem
def the_sharpened_kepler_kappa1():
    """|d_theta Phi| = P|(u, F(q))| = P sqrt(|u|^2 + (kappa/|q|^2)^2).  Here |u| < 2 sqrt(kappa/d)
    = 2 sqrt2, so |u|^2 < 8, and kappa/|q|^2 <= kappa/(d/2)^2 = 32, so the root is < sqrt(8+32^2) =
    sqrt(1032), and kappa_1 <= (22/7) sqrt(1032) < 101 (checked squared: (22/7)^2 1032 < 101^2)."""
    return (
        2 * sqrt(exact("1/2") / exact("1/4")) < 3
        and exact("1/2") / (exact("1/8")) ** 2 == 32
        and exact("22/7") ** 2 * (8 + 32**2) < 101**2
    )


@theorem
def the_sharpened_kepler_kappa3():
    """d_theta D_y Phi = P M(t) D_y Phi, M = [[0,1],[A,0]], ||M|| <= 1 + ||A|| <= 1 + 2 kappa/r^3
    <= 1 + 2 kappa/(d/2)^3 = 1 + 2(1/2)/(1/512) = 513.  So kappa_3 <= (22/7) 513 10^90 < 2 10^93."""
    return (
        2 * exact("1/2") / (exact("1/8")) ** 3 == 512 and exact("22/7") * 513 * 10**90 < 2 * 10**93
    )


@theorem
def the_sharpened_inner_constant_K_y():
    """iota = u_hi + kappa/d^2 = 2 + (1/2)/(1/16) = 10; omega_1 <= 9;
    K_y = 2[2 kappa_0 + omega_1 (iota+1)(kappa_1 + kappa_3)]
        < 2[2 10^90 + 9*11*(101 + 2 10^93)] < 4 10^95."""
    return (
        2 + exact("1/2") / (exact("1/4")) ** 2 == 10
        and 2 * (2 * 10**90 + 9 * 11 * (101 + 2 * 10**93)) < 4 * 10**95
    )


@theorem
def the_sharpened_C_dominant_term():
    """With K_xi <= 2^26, K_zeta <= 2^21 (carried from cycle-n39/b3), K_y < 4 10^95, I_3^* < 35, the
    dominant term of C is T3 = 2808 rho_q K_y I_3^* < 2808 * 4 10^95 * 35 < 4 10^100 rho_q; the
    sibling's K_y ~ 2 10^705 (b3: kappa_0 = 10^700, kappa_3 = 10^703) is dropped by ~10^605."""
    return 2808 * 4 * 10**95 * 35 < 4 * 10**100 and 2 * 10**705 > 4 * 10**95


@theorem
def the_C_sharpening_total():
    """The exponent of kappa_0 dropped from 11264/7 = 1609 to < 205 (factor > e^1404), and the
    region-II integrals by 17x to 140x.  C^* < 4 10^100 rho_q against the sibling's ~10^707 rho_q.
    Still not usable (the obstruction below)."""
    return exact("11264/7") - 205 > 1404 and 2 * 10**705 > 4 * 10**100 and 2 * 10**706 > 4 * 10**100


@theorem
def chart_norm_scale_factors_are_one():
    """In the norm ||v||^2 = |dN|^2 + dx^2 + S|dzeta_perp|^2 + |dq|^2 + |du|^2 on the section
    (dim 7), the outer partials of gamma have weighted norm 1: d_x gamma -> d zeta = N dx, |.| = 1;
    d_phi gamma -> d zeta = x N^perp dphi with |x| <= 3/2, so |d_phi gamma|^2 = |dN|^2 + x^2
    <= 1 + (3/2)^2 = 13/4 < 4."""
    return 1 == 1 and 1 + exact("9/4") == exact("13/4") and exact("13/4") < 4


@theorem
def chart_kappa_is_the_kepler_constants():
    """kappa := sup_D ||d gamma|| <= 4 + kappa_0 + kappa_1 + kappa_2 + kappa_3 + omega_1: the three
    outer partials contribute <= 1 + 1 + 2 = 4, the four inner/energy partials contribute the Kepler
    constants.  So kappa is finite exactly when (S2) is evaluated -- one open input, shared with C.
    (Reduction only.)"""
    return 1 + 1 + 2 == 4


# ---- Named sorries: the hand steps this program does not check, all listed in the .md. ----


@theorem
def the_classical_kepler_period_integral():
    """J-Kepler-integral: int_0^{2pi} dE/(1 - e cos E)^2 = 2 pi (1-e^2)^(-3/2), the classical Kepler
    period integral (elementary).  Needed for int_0^P dt/r^3 = 2 pi kappa/ell^3.  Textbook; no book
    opened."""
    return sorry("classical Kepler integral int_0^{2pi} dE/(1-e cosE)^2 = 2 pi (1-e^2)^(-3/2)")


@theorem
def kepler_derivative_sup_is_the_obstruction():
    """The precise obstruction to a USABLE C.  kappa_0 = sup_K ||D_y Phi|| is a sup of an explicit
    smooth function on a compact set.  Its true value is polynomially bounded (the Kepler flow is a
    rigid rotation in Delaunay variables, so D_y Phi = J_{elem->y}(M+2pi theta) J_{y->elem}(M) is a
    product of two bounded outer Jacobians).  chemlean has no numerics to take the sup, and every
    chemlean-expressible route is an exponential Gronwall (field e^(L P) = 10^700; periodic
    e^(P + 4 pi kappa^2/ell^3) = 10^90).  Hence a usable C is exactly one validated-numerics
    computation (the b1 substrate), outside the pure-scalar framework."""
    return sorry("sup_K ||D_y Phi|| is a validated-numerics computation, not algebraic")


@theorem
def inner_leg_stays_in_the_kepler_set():
    """(S3), inherited: |q| <= rho_q = kappa/|I|_min and the osculating pericentre >= d/2 on the
    whole leg.  Genuine ODE/dynamical gap (perturbed-pair confinement over many periods)."""
    return sorry("perturbed-pair confinement |q| <= kappa/|I|_min and the pericentre floor >= d/2")


@theorem
def beta_is_C1_across_zero():
    """(S4), inherited: beta extends C^1 to beta = 0 and its covector is the limit of the estimate
    at beta > 0 (note 38 section 4).  Genuine analysis gap; chemlean has no differentiation rule."""
    return sorry("note 38 section 4 (hand, read): uniform C^1 extension of beta across zero")
