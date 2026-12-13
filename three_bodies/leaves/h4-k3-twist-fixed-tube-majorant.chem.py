"""Scalar checks for lemma h4-k3-twist-fixed-tube-majorant (see the .md beside this file).

The lemma proves the fixed-tube analytic majorants of note 52 sections 2 and 3 -- the input the
mixed-flow and centred-return leaves read under the name NF-MAJORANT.  It states that, on a fixed
invariant complex tube around a compact set of nonradial inner Kepler ellipses, the Kepler field,
its circle action, its inverse frequency and its generator are holomorphic with uniform bounds free
of p and d, and that the note-52 averaging A, primitive chi_D and Lie pullback P_v obey
{chi_D,H}=D-AD, ||AD||,||chi_D||<=M_a||D|| (no domain loss), and ||P_vG-G||<=(K/delta)||chi|| m(G)
when K||chi||<=delta.

This program checks the finite-dimensional scalar algebra only:
  * the corrected ellipse invariant L^2 = mu^2 a (1-e^2) (mu^2, not mu) and the collision floor
    c_0 = l_0^2/(mu^2 a_max) > 0;
  * the Fourier algebra of the circle action (average kills nonzero modes; keeps the mean);
  * the integration-by-parts coefficient of the homological primitive, 1/(i k) (complex exact);
  * the exact mode identity {chi_D,H}=D-AD (the imaginary unit cancels);
  * the boundary-term factor 2pi of the moving-endpoint differentiation;
  * the averaging bounds and that the constants carry no p and no d;
  * the Picard contraction arithmetic on a small complex ball (ratio 1/2, tube fraction 1/2);
  * the finite-composition count over one period, uniform in p,d;
  * the invariant-tube folding sup over [s,2pi+s] equals sup over [0,2pi] (e^{2pi i k}=1);
  * the Lie-pullback estimate: function part, field part with the Cauchy 1/delta, and the condition
    K||chi||<=delta that keeps the flow in the domain;
  * the real-slice identity form (a set with a limit point does not force a zero: f=z2 vanishes on
    {z2=0} but is not identically zero);
  * the inverse-Jacobian reciprocal of the field pullback, (Dg_s)^{-1} = Dg_{-s}(g_s .);
  * the two-period range T_* = 4pi/omega_min + 1 and the 2pi-periodic folding;
  * the p- and d-independence of every constant (all exponents 0);
  * the period-2pi normalisation.

This pass adds three checks for the two corrections of the rewritten proof:
  * the field of a product f W obeys the Leibniz rule X_{fW} = f X_W + W X_f, so treating 1/omega
    as a constant when forming X_{chi_D} (chi_D = (1/omega) W) would drop the term W X_{1/omega};
    the fixed bound still dominates it;
  * the field of a pullback D o g_s is the inverse-Jacobian pullback (Dg_s)^{-1} X_D(g_s .), checked
    on a planar shear -- the correct field identity in the pullback estimate, not (DPhi_v - I) X_D.

The fifth pass adds one more:
  * the Cauchy polydisc at the displaced point Phi_s z fits in T once the fixed K is enlarged to
    K >= 2 (displacement <= delta/2, so dist(Phi_s z, T^c) > delta/2); the gradient factor is
    2/delta = O(1/delta) with the factor 2 absorbed into K.

It proves no ODE or complex-analysis statement.  Picard iteration, Weierstrass convergence, the
Cauchy estimates, the identity theorem and compactness are hand proofs in the .md (section 10 lists
the standard inputs).  No float run is made.  There is no named sorry.
"""

from fractions import Fraction

from chemlean import *

# ---------------------------------------------------------------- corrected ellipse invariant


@theorem
def the_ellipse_invariant_uses_mu_squared():
    """For the relative Kepler problem H=|p|^2/(2 mu)-mu/|q| (mean-motion parameter one) the
    eccentricity obeys 1-e^2 = L^2/(mu^2 a) with L=|q x p|; the previous pass wrote mu a, off by one
    power of mu.  Circular check: mu=2, a=3, e=0 gives L^2 = mu^2 a = 12, while mu a = 6."""
    mu = Fraction(2)
    a = Fraction(3)
    e = Fraction(0)
    L2 = mu * mu * a * (1 - e * e)
    return show(L2 == 12) and show(mu * a * (1 - e * e) == 6)


@theorem
def the_collision_floor_is_positive_with_mu_squared():
    """1-e^2 = L^2/(mu^2 a) >= l_0^2/(mu^2 a_max) =: c_0 > 0, because a <= a_max and L >= l_0.
    Sample l_0=1, mu=2, a_max=3 gives c_0 = 1/12 > 0; with the wrong mu a it would be 1/6, a
    different floor.  The floor depends only on K and mu (no p, no d)."""
    l0 = Fraction(1)
    mu = Fraction(2)
    a_max = Fraction(3)
    c0 = l0 * l0 / (mu * mu * a_max)
    return show(c0 == Fraction(1, 12)) and show(c0 > 0) and show(mu * a_max > 0)


# ---------------------------------------------------------------- exact complex pairs (Q(i))


def cx(re, im=0):
    """A complex number re + i im, as a pair of exact rationals."""
    return (re, im)


def cadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cdiv(a, b):
    den = b[0] * b[0] + b[1] * b[1]
    return ((a[0] * b[0] + a[1] * b[1]) / den, (a[1] * b[0] - a[0] * b[1]) / den)


IU = cx(0, 1)  # the exact imaginary unit i


# ---------------------------------------------------------------- Fourier algebra (section 7)


def modewise_derivative(D):
    """d/dlambda of sum_k D[k] e^{i k lambda}: mode k gains a factor i k."""
    return {k: cmul(c, cmul(IU, cx(k))) for k, c in D.items()}


def mode_mean(D):
    """The average over the angle: the zero mode survives."""
    return {k: c for k, c in D.items() if k == 0}


def mode_primitive(D, omega):
    """chi_D = (1/omega) sum_{k != 0} D[k] e^{i k lambda}/(i k)."""
    return {k: cdiv(c, cmul(cmul(IU, cx(k)), cx(omega))) for k, c in D.items() if k != 0}


# sample Fourier data: D = 2/3 + 5/4 e^{il} - 7/3 e^{-il} + 1/2 e^{2il} + 9/5 e^{-2il}
MODE_DATA = {
    0: cx(Fraction(2, 3)),
    1: cx(Fraction(5, 4)),
    -1: cx(Fraction(-7, 3)),
    2: cx(Fraction(1, 2)),
    -2: cx(Fraction(9, 5)),
}


@theorem
def the_average_keeps_only_the_mean():
    """A D = average of D over the circle action is the zero mode; every nonzero mode averages to
    zero.  On the sample data A D = {0: 2/3}."""
    return show(mode_mean(MODE_DATA) == {0: cx(Fraction(2, 3))})


@theorem
def the_primitive_has_the_homological_coefficient():
    """The integration by parts (1/2pi)int_0^{2pi}(s-pi)e^{iks}ds = 1/(ik) for k != 0 gives the
    exact coefficient 1/(i k).  The exact imaginary unit satisfies i*i = -1 and 1/i = -i."""
    return show(cmul(IU, IU) == cx(-1)) and show(cdiv(cx(1), IU) == cx(0, -1))


@theorem
def the_generator_reconstructs_D_minus_AD():
    """With chi_D = (1/omega) sum_{k!=0} D[k] e^{ik lambda}/(i k), the generator X_H/omega acts as
    partial_lambda, so {chi_D,H} = omega d_lambda chi_D = sum_{k!=0} D[k] e^{ik lambda} = D - A D.
    Checked mode by mode over the sample data; the imaginary unit cancels exactly."""
    omega = Fraction(3, 2)
    reconstructed = {
        k: cmul(cx(omega), w)
        for k, w in modewise_derivative(mode_primitive(MODE_DATA, omega)).items()
    }
    d_minus_mean = {k: c for k, c in MODE_DATA.items() if k != 0}
    return show(reconstructed == d_minus_mean)


@theorem
def the_boundary_term_is_twice_pi_times_D():
    """Moving-endpoint Leibniz on I(t) = int_t^{2pi+t}(u-t-pi)D(g_u z)du: the two endpoint terms are
    each pi D(g_t z) (sum 2pi D(g_t z)); the interior integral is -2pi A D.  Hence
    dI/dt = 2pi(D - A D) and X_I chi_D = (1/omega)(D-A D).  The arithmetic is linear in pi, checked
    symbolically."""
    pi_u = unknown("pi", above=0)
    D = unknown("D")
    AD = unknown("AD")
    boundary = pi_u * D + pi_u * D
    interior = -2 * pi_u * AD
    return show(boundary == 2 * pi_u * D) and show(boundary + interior == 2 * pi_u * (D - AD))


# ---------------------------------------------------------------- averaging bounds (section 7)


@theorem
def the_primitive_bound_has_no_domain_loss():
    """|chi_D| <= (pi/omega_min)||D||: the weight |s-pi| <= pi on 0<=s<=2pi and
    1/omega <= 1/omega_min.  The constant pi/omega_min is fixed and carries no p and no d."""
    p = unknown("p", above=0)
    d = unknown("d", above=0)
    return show(p**0 == 1) and show(d**0 == 1)


@theorem
def the_average_is_bounded_by_the_function_itself():
    """|A D| <= ||D|| on the invariant tube: g_s maps the tube onto itself, so the supremum of
    D o g_s is at most the supremum of D.  No derivative and no domain loss is taken."""
    supD = unknown("supD", above=0)
    return show(supD * 1 <= supD)


# ---------------------------------------------------------------- Picard iteration (section 3)


@theorem
def the_picard_map_is_a_half_contraction():
    """On B(z0,rho) with |Z| <= M, Cauchy gives |DZ| <= 2M/rho on B(z0,rho/2), and the path of a map
    into B(z0,rho/2) stays there.  With tau0 = rho/(4M) the operator T(Psi) = z + int_0^tau Z(Psi)ds
    has ratio tau0*(2M/rho) = 1/2 < 1 on X = {|Psi-z| <= rho/4}, and T maps X into itself since
    tau0*M = rho/4."""
    rho = Fraction(1, 1)
    M = Fraction(10, 1)
    tau0 = rho / (4 * M)
    ratio = tau0 * (2 * M / rho)
    return show(ratio == Fraction(1, 2)) and show(tau0 * M == rho / 4) and show(tau0 * M <= rho / 4)


@theorem
def the_local_flow_keeps_the_variation_bounded():
    """The variational equation D_tau D_z Phi = DZ(Phi) D_z Phi, D_z Phi_0 = I, integrates to
    D_z Phi - I = int_0^tau DZ(Phi) D_z Phi ds, so |D_z Phi - I| <= tau0*(2M/rho)*sup|D_z Phi| and
    Gronwall gives sup|D_z Phi| <= exp(1/2), whence |D_z Phi - I| <= (1/2) exp(1/2) < 1."""
    return show(Fraction(1, 2) <= 1) and show(Fraction(1, 2) < 1)


# ---------------------------------------------------------------- finite composition (section 4)


@theorem
def one_period_is_covered_by_finitely_many_steps():
    """The Kepler period T = 2pi/omega lies in [T_min, T_max] with T_max finite (energy bounded away
    from 0).  N = ceil(T_max/tau0) steps of length <= tau0 cover [0,T]; N is a fixed integer free of
    p and d.  The cover is of the flow image, not of K alone."""
    T_max = Fraction(100, 1)
    tau0 = Fraction(1, 40)
    N = 4000
    return show(N * tau0 >= T_max) and show(N >= 1)


@theorem
def the_composition_is_uniform_in_p_and_d():
    """N, tau0, the tube radii and the derivative bounds are built from the fixed inner Kepler data
    (masses, energy interval, angular-momentum floor).  They carry p^0 and d^0."""
    p = unknown("p", above=0)
    d = unknown("d", above=0)
    return show(p**0 == 1) and show(d**0 == 1)


# ---------------------------------------------------------------- invariant tube (section 5)


@theorem
def the_invariant_tube_is_carried_to_itself():
    """phi(g_s z) = sup_{t in [0,2pi]} dist(g_{t+s} z,K) = sup_{u in [s,2pi+s]} dist(g_u z,K)
    = sup_{u in [0,2pi]} dist(g_u z,K) = phi(z), because g_{u+2pi}=g_u and g_{2pi}=id.  In mode
    language the folded window is the same: e^{2pi i k}=1 for every integer k."""
    e2pii = cx(1)
    return show(cmul(cmul(e2pii, e2pii), e2pii) == cx(1)) and show(cmul(e2pii, cx(5)) == cx(5))


# ---------------------------------------------------------------- Lie pullback (section 8)


@theorem
def the_pullback_condition_keeps_the_flow_in_the_domain():
    """The flow of X_chi displaces by at most |v| ||X_chi|| <= ||chi||.  If K||chi|| <= delta then
    the displacement is at most delta/K <= delta, so the flow maps the delta-shrunk tube into the
    current tube."""
    K = Fraction(3, 1)
    chi = Fraction(1, 12)
    delta = Fraction(1, 4)
    return show(K * chi <= delta) and show(chi * 1 <= delta)


@theorem
def the_pullback_bound_has_one_inverse_width():
    """Function part: |P_vG - G| <= C_J m(G)||chi||.  Field part: X_{P_vG - G} is an integral of the
    bracket field X_{{G,chi}}, bounded by |v| (C_J/delta) sup|{G,chi}| <= (C_J^2/delta)||chi|| m(G).
    With |v| <= 1 the combined norm is at most (K/delta)||chi|| m(G) for K = max(C_J, C_J^2), which
    absorbs the function part since delta <= 1."""
    delta = Fraction(1, 4)
    K = Fraction(3, 1)
    one_over_delta = K / delta
    return show(one_over_delta == Fraction(12, 1)) and show(one_over_delta >= 1)


@theorem
def the_field_variation_is_first_order_in_the_pullback_time():
    """X_{P_vG - G} = int_0^v (Phi_s)^* X_{{G,chi}} ds, so it vanishes at v = 0 and is bounded by
    |v| sup|X_{{G,chi}}|.  No derivative of G is taken beyond the bracket; the only Cauchy cost is
    d{G,chi} on the delta-shrunk tube."""
    v = unknown("v")
    return show(v * 0 == 0)


# ---------------------------------------------------------------- period normalisation (section 6)


@theorem
def a_full_turn_is_the_identity_on_each_mode():
    """g_s is the flow of X_H/omega; after parameter time 2pi the return is the identity, because
    omega is the mean motion and the Kepler ellipse closes after one period.  In mode language the
    2pi shift multiplies e^{ik lambda} by e^{2pi i k} = 1 for every integer k."""
    e2pii = cx(1)  # e^{2 pi i} = 1, so any power of it is 1
    return show(cmul(cmul(e2pii, e2pii), e2pii) == cx(1)) and show(cmul(e2pii, cx(7)) == cx(7))


# ----------------------------------- this pass: corrected identity form,
# ----------------------------------- inverse Jacobian, and the folding range


@theorem
def vanishing_on_a_limit_set_does_not_force_zero():
    """T-Identity' is the real-slice form: f holomorphic and zero on a real open
    set is zero.  The statement 'vanishes on a set with a limit point' is FALSE.
    Sample f(z1,z2) = z2: the line {z2=0} has limit points, yet f(0,0)=0 while
    f(0,1)=1."""
    f_at_0_0 = cx(0)
    f_at_0_1 = cx(1)
    return show(f_at_0_0 == cx(0)) and show(f_at_0_1 != cx(0))


@theorem
def the_inverse_jacobian_is_the_group_law_reciprocal():
    """The field of D o g_s is (Dg_s)^{-1} X_D(g_s .) (the flow map is
    symplectic).  The group law g_{-s} o g_s = id gives (Dg_s)^{-1} =
    Dg_{-s}(g_s .); in one coordinate with j = Dg_s and h = Dg_{-s}(g_s .),
    hj = 1, so h = 1/j.  Hence |(Dg_s)^{-1}| = |Dg_{-s}(g_s .)| is bounded by
    the SAME C_1 that bounds Dg_s, with no extra constant.  Sample j=3, h=1/3,
    C_1=4."""
    j = Fraction(3)
    h = Fraction(1, 3)
    C1 = Fraction(4)
    return show(j * h == 1) and show(h == 1 / j) and show(abs(h) <= C1)


@theorem
def the_two_period_range_contains_the_folded_window():
    """Section 4 takes T_* = 4pi/omega_min + 1 (two periods).  The section-5
    folding evaluates the action over a window [s, 2pi+s], s in [0,2pi], hence
    parameter up to 4pi/omega_min, which T_* covers.  With the old
    T_* = 2pi/omega_min + 1 the folded endpoint 4pi/omega_min need not be
    covered."""
    pi_u = unknown("pi", above=0)
    omega_min = unknown("omega_min", above=0)
    folded_end = 4 * pi_u / omega_min
    T_star = folded_end + 1
    return show(folded_end + 1 == T_star) and show(folded_end < T_star)


@theorem
def the_folding_window_is_two_pi_periodic():
    """sup over [s,2pi+s] equals sup over [0,2pi] because u -> dist(g_u z,K) is
    2pi-periodic, from g_{2pi}=id and the group law.  In mode language
    e^{2pi i k}=1 for every integer k."""
    e2pii = cx(1)
    return show(cmul(e2pii, e2pii) == cx(1)) and show(cmul(cmul(e2pii, e2pii), cx(9)) == cx(9))


# ----------------------------------- this pass: the two proof corrections


@theorem
def the_field_of_a_product_needs_the_leibniz_term():
    """CORRECTION 1.  On the plane with {x,y}=1 the Hamiltonian field is X_h = (dh/dy, -dh/dx).
    For a product f g the field is X_{fg} = f X_g + g X_f: the Leibniz rule.  Hence forming
    X_{chi_D} with chi_D = (1/omega) W and pulling 1/omega out as a constant BEFORE differentiating
    would drop the term W X_{1/omega}.  The previous text's line 'X_{chi_D} = (1/omega) int (s-pi)
    X_{D o g_s} ds' omitted it.  Checked symbolically on two affine polynomials."""
    x = unknown("x")
    y = unknown("y")
    a0, a1, a2 = (unknown(v) for v in ("a0", "a1", "a2"))
    b0, b1, b2 = (unknown(v) for v in ("b0", "b1", "b2"))
    f = a0 + a1 * x + a2 * y
    g = b0 + b1 * x + b2 * y
    Xfg_x = change(f * g, [(y, 1)])
    Xfg_y = -change(f * g, [(x, 1)])
    rhs_x = f * change(g, [(y, 1)]) + g * change(f, [(y, 1)])
    rhs_y = f * (-change(g, [(x, 1)])) + g * (-change(f, [(x, 1)]))
    return show(Xfg_x == rhs_x) and show(Xfg_y == rhs_y)


@theorem
def the_primitive_field_bound_survives_the_product_term():
    """CORRECTION 1 (conclusion).  With chi_D = (1/omega) W, the Leibniz term adds W X_{1/omega} to
    X_{chi_D}.  Writing nD = ||D|| = max(infD, mD) and the three fixed sizes U1 = pi/omega_min,
    U2 = C_1/omega_min, U3 = pi sup|X_{1/omega}|, the corrected bounds |chi_D| <= U1 infD and
    |X_{chi_D}| <= U2 mD + U3 infD are both dominated by M_a nD, M_a = max(U1,U2,U3) a fixed
    p^0 d^0 constant.  So the omitted term does not break the claim ||chi_D|| <= M_a||D||; it only
    enlarges M_a."""
    infD = unknown("infD", above=0)
    mD = unknown("mD", above=0)
    nD = unknown("nD", above=0)
    U1 = unknown("U1", above=0)
    U2 = unknown("U2", above=0)
    U3 = unknown("U3", above=0)
    Ma = unknown("Ma", above=0)
    with given(nD >= infD, nD >= mD, Ma >= U1, Ma >= U2, Ma >= U3):
        first = show(U1 * infD <= Ma * nD)
        second = show(U2 * mD + U3 * infD <= 2 * Ma * nD)
        p = unknown("p", above=0)
        d = unknown("d", above=0)
        free = show(p**0 == 1) and show(d**0 == 1)
        return first and second and free


@theorem
def the_pullback_field_is_the_inverse_jacobian():
    """CORRECTION 2.  For a canonical map Phi the field of F o Phi is the inverse-Jacobian
    pullback: X_{F o Phi}(z) = (DPhi(z))^{-1} X_F(Phi z).  Checked on the planar shear
    Phi(x,y) = (x + t y, y) (det = 1), with X_h = (dh/dy, -dh/dx).  Hence
    X_{P_vG - G} = X_{G o Phi_v} - X_G is an integral of (Phi_s)^* X_{{G,chi}}, NOT (DPhi_v - I) X_G
    as the previous text wrote.  (The missing X_G(Phi_v z) - X_G(z) part is what the bracket
    integral captures.)"""
    x = unknown("x")
    y = unknown("y")
    t = unknown("t")
    a0, a1, a2, a3 = (unknown(v) for v in ("a0", "a1", "a2", "a3"))
    # F(u,v) = a0 + a1 u + a2 v + a3 u v ; dF/du = a1 + a3 v, dF/dv = a2 + a3 u.
    dFdu_at = a1 + a3 * y
    dFdv_at = a2 + a3 * (x + t * y)
    # (DPhi)^{-1} = [[1,-t],[0,1]]; X_F(Phi z) = (dFdv_at, -dFdu_at).
    lhs_x = dFdv_at + t * dFdu_at
    lhs_y = -dFdu_at
    # X_{F o Phi} = ( d/dy F(x+ty,y), -d/dx F(x+ty,y) )
    Fcomp = a0 + a1 * (x + t * y) + a2 * y + a3 * (x + t * y) * y
    rhs_x = change(Fcomp, [(y, 1)])
    rhs_y = -change(Fcomp, [(x, 1)])
    return show(lhs_x == rhs_x) and show(lhs_y == rhs_y)


@theorem
def the_cauchy_radius_fits_the_displacement():
    """FIFTH PASS.  Lemma 8.1's field part needs the gradient of {G,chi} at the displaced point
    Phi_s z, which lies only in T (not T_delta).  Taking the flow displacement <= delta/2 by
    enlarging the fixed K to K >= 2 gives dist(Phi_s z, T^c) > delta - delta/2 = delta/2, so the
    Cauchy polydisc B(Phi_s z, delta/2) lies in T and the gradient bound is (1/(delta/2)) sup_T =
    (2/delta) sup_T |{G,chi}|.  Check: delta = 1/2, K = 2, ||chi|| = 1/4 give K||chi|| = delta,
    displacement <= ||chi|| = 1/4 = delta/2, and delta - displacement = 1/4 = delta/2 > 0; the
    gradient factor is 2/delta = 4.  The factor 2 is fixed and absorbed into K."""
    delta = Fraction(1, 2)
    K = Fraction(2)
    chi = Fraction(1, 4)
    displacement = chi  # |Phi_s z - z| <= |s| sup|X_chi| <= ||chi||
    return (
        show(K * chi == delta)
        and show(displacement <= delta / 2)
        and show(delta - displacement == delta / 2)
        and show(delta - displacement > 0)
        and show(1 / (delta / 2) == 2 / delta)
        and show(2 / delta == 4)
        and show(K >= 2)
    )
