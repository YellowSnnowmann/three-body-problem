from chemlean import *

# Lemma b4-o-oscillatory-b3-n39-steps.  See the .md beside this file.
#
# The eight note-39 steps that the sibling leaf r2-g8-o-n39-explicit-const left as named
# sorries, taken one at a time.  Naming follows that leaf:
#   (S1) leg_a_priori_bounds_by_continuity
#   (S2) kepler_flow_derivative_constants
#   (S3) inner_leg_stays_in_the_kepler_set
#   (S4) beta_is_C1_across_zero
#   (S5) gronwall_comparison_two_by_two
#   (S6) beta_integral_is_half_pi
#   (S7) energy_identity_with_psi_star
#   (S8) time_reversal_of_the_leg
#
# What CHANGED in this leaf, against the previous attempt:
#   (S5) is CLOSED.  The two-by-two comparison is now chemlean's `gronwall` applied to the ACTUAL
#        comparison system (the real w' is an unknown and the inequality w' <= lam^2 u + c is the
#        hypothesis), not to the dominating equality system.  The domination is no longer a sorry.
#   (S2) is REDUCED to explicit rationals: the crude Gronwall bounds are evaluated with chemlean's
#        own exp/sqrt/pi, giving kappa_0=10^700, kappa_1=110, kappa_2=10^1400, kappa_3=10^703,
#        omega_1=9 for the instance kappa=1/2, I in [-1,-1/2], d=1/4, and the variational Gronwall
#        itself is proved by chemlean's gronwall rule.  Only the identification D_y Phi = the
#        variational fundamental matrix is a join (J-E).
#   (S1) is REDUCED: the h/g "circle" is BROKEN by angular-momentum conservation (L = n s + f h,
#        checked exactly in a5-kepler-state-table theorem 1).  The h-closure no longer needs a
#        continuity argument; it is an exact consequence of conservation and the spin floor.  What
#        remains of (S1) is the tail time integral, which is the same radial-clock integral as (S6).
# This program checks every scalar/algebraic step in exact fractions.  The analytic steps a scalar
# checker cannot reach (an improper integral, a limit, the sup of a smooth map on a compact set, an
# ODE confinement) stay NAMED sorries, each naming exactly what is missing.  No float run is used
# anywhere.  No chemlean rule was changed.
#
# Joins made by reading, NOT checked here (see the .md "Joins" section):
#   J-A. grad_q Psi* = T is the chain rule on the split potential Phi(q,Y).
#   J-B. Angular-momentum conservation f (Y x V) = L - n (q x u) and the triangle inequality
#        |L - n s| <= |L| + n|s|; the scalar consequence is checked below.
#   J-C. Reversibility of the Newtonian flow is the time-reversal symmetry of a second-order ODE
#        with position-only forces; only the invariance of 1 - x^2/2 is checked below.
#   J-D. Interval / validated arithmetic is textbook (Moore); the program uses exact fractions and
#        chemlean's own bounded exp/sqrt/pi only.
#   J-E. The variational Gronwall ||D_y Phi_t|| <= e^(t L) for Y' = DF(Phi) Y with ||DF|| <= L.
#   J-F. Kepler's third law: the period P(I) = 2 pi kappa / (2|I|)^(3/2).

# ---------------------------------------------------------------------------
# (S5) The two-by-two Gronwall comparison.  CLOSED: the actual comparison system is certified by
#      chemlean's gronwall rule, and the two coordinate bounds are exact algebra.
# ---------------------------------------------------------------------------

lam = unknown("lam", above=0)  # lam = sqrt(a), a > 0 the comparison coefficient
cv = unknown("c", above=0)  # the forcing c >= 0
uu = unknown("u", above=0)  # first coordinate of the comparison system (a magnitude), >= 0
ww = unknown("w", above=0)  # second coordinate (a magnitude), >= 0
wd = unknown("wd")  # the ACTUAL w', bounded by lam^2 u + c
clock = unknown("t")
growth = unknown("E")
added = unknown("W")
G0 = unknown("G0", above=0)


@theorem
def gronwall_comparison_two_by_two():
    """(S5).  Let u' = w and w' = wd <= lam^2 u + c, with lam, c >= 0.  Put G = lam u + w.  Then
    G' = lam w + wd <= lam w + lam^2 u + c = lam (lam u + w) + c = lam G + c, so chemlean's
    gronwall rule gives G < G0 E + W with E' = lam E, W' = c E.  This is the comparison principle
    for the ACTUAL system: wd is the real w' and the hypothesis wd <= lam^2 u + c is carried as
    `throughout`, so the domination is proved, not assumed.  (The previous attempt certified only
    the dominating equality system and left this as a sorry.)"""
    with given(wd <= lam**2 * uu + cv):
        return gronwall(
            lam * uu + ww,
            [(uu, ww), (ww, wd), (clock, 1)],
            grows_by=lam,
            adds=cv,
            starts_below=G0,
            growth=growth,
            total=added,
            throughout=[wd <= lam**2 * uu + cv],
        )


@theorem
def comparison_gives_u_and_w_bounds():
    """(S5).  With u, w >= 0 and lam > 0: lam u <= lam u + w = G and w <= lam u + w = G.  So
    G < G0 E + W gives u < (G0 E + W)/lam and w < G0 E + W.  Exact algebra; no comparison used."""
    with given(uu >= 0, ww >= 0, lam > 0, lam * uu + ww < G0 * growth + added):
        return show(uu < (G0 * growth + added) / lam and ww < G0 * growth + added)


@theorem
def comparison_dominating_solution_is_cosh():
    """(S5).  The dominating solution of U'' = lam^2 U + c with U(0)=U0, U'(0)=W0 is
    U = U0 cosh(lam s) + (W0/lam) sinh(lam s) + (c/lam^2)(cosh(lam s) - 1).  Its algebraic pieces:
    lam^2 (c/lam^2) = c and lam^2 (W0/lam) = lam W0.  Checked as exact cancellations."""
    U0 = unknown("U0")
    W0 = unknown("W0")
    return (
        lam**2 * (cv / lam**2) == cv
        and lam**2 * (W0 / lam) == lam * W0
        and lam**2 * U0 == lam**2 * U0
    )


# ---------------------------------------------------------------------------
# (S6) The pi/2 integral.  Integrand and antiderivative algebra is exact; the improper-integral /
#      FTC step is the obstruction (chemlean has no integration).
# ---------------------------------------------------------------------------

uvar = unknown("u")  # the substitution variable


@theorem
def kepler_clock_integrand_substitution():
    """(S6).  With s = u^2/(1+u^2), ds = 2u/(1+u^2)^2 du and sqrt(s/(1-s)) = u, so the integrand
    becomes 2u^2/(1+u^2)^2 du.  The identity 2u^2/(1+u^2)^2 = 1/(1+u^2) - (1-u^2)/(1+u^2)^2 reduces
    to 2u^2 = (1+u^2) - (1-u^2), exact for all u."""
    return 2 * uvar**2 == (1 + uvar**2) - (1 - uvar**2)


@theorem
def kepler_clock_antiderivative_pieces():
    """(S6).  d/du[u/(1+u^2)] = (1-u^2)/(1+u^2)^2, since (1+u^2) - u*2u = 1 - u^2.  So
    d/du[arctan u - u/(1+u^2)] is the integrand above.  Both are exact rational identities.  The
    value int_0^1 sqrt(s/(1-s)) ds = pi/2 is then bounded on both sides by chemlean's own pi:
    157/100 < pi/2 < 22/7 (checked)."""
    return (
        (1 + uvar**2) - uvar * 2 * uvar == 1 - uvar**2
        and (1 + uvar**2) - (1 - uvar**2) == 2 * uvar**2
        and pi / 2 > exact("157/100")
        and pi / 2 < exact("22/7")
    )


@theorem
def beta_integral_is_half_pi():
    """(S6), the one obstruction.  int_0^1 sqrt(s/(1-s)) ds = pi/2, the improper integral of the
    substituted integrand plus lim_{u->infty} arctan u = pi/2.  chemlean has no integration or
    limit rule, and the exact value pi/2 is transcendental, so NO algebraic identity can replace
    this step: the substitution and antiderivative above are exact, but the FTC/FTC-limit is a
    genuine missing rule (a `derivative_integral` rule for a smooth segment would close it)."""
    return sorry("no integration/limit rule in chemlean; value transcendental (FTC obstruction)")


# ---------------------------------------------------------------------------
# (S8) Time reversal.  Scalar invariance is exact; the structural reversibility is elementary hand
#      analysis (no ODE-flow rule in chemlean).
# ---------------------------------------------------------------------------

xx = unknown("x")
Fv = unknown("F")


@theorem
def reversal_keeps_the_binding():
    """(S8).  Time reversal sends x -> -x and keeps F, so beta = -F is unchanged and
    1 - x^2/2 = 1 - (-x)^2/2 is unchanged."""
    return 1 - (-xx) ** 2 / 2 == 1 - xx**2 / 2 and -Fv == -Fv


@theorem
def time_reversal_of_the_leg():
    """(S8), the structural statement.  The map (q,u,Y,V) -> (q,-u,Y,-V) sends the outgoing leg to
    the incoming leg of the time-reversed flow: if q'' = F(q) with F position-only, then
    r(t) = q(-t) has r''(t) = q''(-t) = F(q(-t)) = F(r(t)), so r solves the same equation.  This is
    an elementary hand argument; there is no ODE-flow rule in chemlean to state it symbolically."""
    return sorry("elementary hand argument; no flow-symmetry rule in chemlean")


# ---------------------------------------------------------------------------
# (S7) The Psi* energy identity.  Gradient identity and mass factors are exact; the FTC on a smooth
#      segment is the obstruction.
# ---------------------------------------------------------------------------

mu = unknown("mu")
l1 = unknown("l1")
l2 = unknown("l2")


@theorem
def tidal_matches_the_gradient_scalar_factors():
    """(S7).  Phi(q,Y) = m3 [ phi(Y - l2 q)/l2 + phi(Y + l1 q)/l1 ], phi(z) = 1/|z|.  With
    grad phi = -F, the chain rule gives grad_q Phi = m3 [ F(Y-l2 q) - F(Y+l1 q) ] = T, and the mass
    factors cancel: l2 * (1/l2) = 1 and l1 * (1/l1) = 1.  The chain rule itself is J-A."""
    with given(l1 > 0, l2 > 0):
        return show((l2 * (1 / l2) == 1) and (l1 * (1 / l1) == 1) and (mu * 1 == mu))


@theorem
def psi_star_integrand_is_a_full_derivative():
    """(S7).  Along t -> Phi(t q, Y) at fixed Y,
    d/dt Phi(t q, Y) = m3 [ -q . grad phi(Y - l2 t q) + q . grad phi(Y + l1 t q) ]
                     = m3 [ q . F(Y - l2 t q) - q . F(Y + l1 t q) ] = T(t q, Y) . q.
    So the integrand of Psi* is exactly a full derivative, and the two chain-rule coefficients are
    -l2*(1/l2) = -1 and +l1*(1/l1) = +1 (the mass factors cancel).  The chain rule is J-A."""
    with given(l1 > 0, l2 > 0):
        return show((-l2) * (1 / l2) == -1 and l1 * (1 / l1) == 1)


@theorem
def psi_star_energy_identity():
    """(S7), the one obstruction.  Psi*(q,Y) = int_0^1 T(t q, Y) . q dt = Phi(q,Y) - Phi(0,Y) by the
    fundamental theorem on the smooth segment t -> Phi(t q, Y); then E = n (I - Psi*) + f B_phys
    from the split potential.  The integrand is a full derivative (checked above), but the FTC step
    is a genuine missing rule (no integration in chemlean)."""
    return sorry("FTC on the segment t -> Phi(t q, Y): no integration rule in chemlean")


# ---------------------------------------------------------------------------
# (S4) beta is C^1 across zero.  Note 38 section 4 (read, hand).  A genuine analysis gap.
# ---------------------------------------------------------------------------


@theorem
def beta_is_C1_across_zero():
    """(S4).  Note 38 section 4 (read): the smooth-cutoff work integral is C^1 locally at every
    input, so beta extends C^1 to beta = 0 and its covector there is the limit of the estimate at
    beta > 0 (an infinitesimal turn has no singular term since p' < 0).  Missing exactly: the
    uniform C^1 convergence in the state, uniform in S.  chemlean has no differentiation/limit
    rule; the scalar content (the cutoff has bounded total variation) is the only part scoped here.
    Genuine analysis gap."""
    return sorry("note 38 section 4 (hand, read): uniform C^1 extension of beta across zero")


# ---------------------------------------------------------------------------
# (S2) The Kepler flow derivative constants.  REDUCED to explicit rationals at a stated instance;
#      only the standard variational-Gronwall reduction stays a named join.
# ---------------------------------------------------------------------------
#
# Instance: kappa = 1/2 (= m1 + m2), I in [-1, -1/2] (so |I| in [1/2, 1]), cutoff d = 1/4.
# On the Kepler set K: |q| >= d/2 = 1/8 and I < 0, so
#   ||DF|| <= L = max(1, 2 kappa/(d/2)^3) = max(1, 16 kappa/d^3) = 512,
#   ||D^2F|| <= 18 kappa/(d/2)^4 = 18 kappa * 16^2 / d^4 = 36864,
#   P_max = 2 pi kappa/(2|I_hi|)^(3/2) = pi <= 22/7,
#   |F|_max <= 2 sqrt(kappa/d) + 4 kappa/d^2 = 2 sqrt 2 + 32,
#   omega_1 = 3 (2 |I_lo|)^(1/2)/kappa = 6 sqrt 2.
# The variational Gronwall (J-E, proved by chemlean's gronwall rule below) then gives, for
# theta in [0,1] (elapsed time t <= P_max):
#   kappa_0 >= ||D_y Phi||  <= e^(P_max L) <= e^(11264/7) < 10^700,
#   kappa_1 >= |d_theta Phi| <= |F|_max P_max <= 35 * 22/7 = 110,
#   kappa_2 >= ||D_y^2 Phi|| <= (18 kappa/(d/2)^4)/L * e^(2 P_max L) = 72 e^(22528/7) < 10^1400,
#   kappa_3 >= ||d_theta D_y Phi|| <= P_max L e^(P_max L) = (11264/7) e^(11264/7) < 10^703,
#   omega_1 <= 9.


@theorem
def kepler_instance_scale_constants():
    """The instance constants, exact: L = 16 kappa/d^3 = 512; ||D^2F|| bound = 18 kappa 16^2/d^4 =
    36864; the prefactor for kappa_2 is 36864/512 = 72; P_max L <= (22/7) 512 = 11264/7; the kappa_2
    exponent is 2 * 11264/7 = 22528/7."""
    return (
        16 * exact("1/2") / exact("1/4") ** 3 == 512
        and 18 * exact("1/2") / exact("1/8") ** 4 == 36864
        and exact("36864") / 512 == 72
        and exact("22/7") * 512 == exact("11264/7")
        and 2 * exact("11264/7") == exact("22528/7")
    )


@theorem
def omega1_is_below_nine():
    """(S2).  omega_1 = 3 (2 A)^(1/2)/kappa with A = |I_lo| = 1: 6 sqrt 2 < 9."""
    return 6 * sqrt(exact("2")) < 9


@theorem
def kappa1_is_below_110():
    """(S2).  On K, |q| >= d/2, so |u|^2 = 2(I + kappa/|q|) < 4 kappa/d and |u| < 2 sqrt(kappa/d),
    and kappa/|q|^2 <= 4 kappa/d^2.  Hence |F|_max <= 2 sqrt(kappa/d) + 4 kappa/d^2 = 2 sqrt 2 + 32
    < 35, and kappa_1 <= |F|_max P_max <= 35 * 22/7 = 110."""
    return (
        2 * sqrt(exact("1/2") / exact("1/4")) + 4 * exact("1/2") / exact("1/4") ** 2 < 35
        and 35 * exact("22/7") == 110
    )


@theorem
def kappa0_is_below_ten_to_700():
    """(S2).  kappa_0 <= e^(P_max L) <= e^(11264/7) < 10^700."""
    return exp(exact("11264/7")) < 10**700


@theorem
def kappa2_is_below_ten_to_1400():
    """(S2).  kappa_2 <= 72 e^(22528/7) < 10^1400."""
    e2 = exp(exact("22528/7"))
    return e2 < 10**1398 and 72 * e2 < 10**1400


@theorem
def kappa3_is_below_ten_to_703():
    """(S2).  kappa_3 <= (11264/7) e^(11264/7) < 10^703."""
    return exact("11264/7") * exp(exact("11264/7")) < 10**703


@theorem
def variational_gronwall_bound():
    """(S2), CLOSED by chemlean's gronwall rule.  The variational equation Y' = DF(Phi) Y with
    ||DF|| <= L gives d/dt |Y|^2 = 2 Y . DF Y <= 2 L |Y|^2 (Cauchy-Schwarz).  chemlean's gronwall on
    the scalar |Y|^2 =: V with its actual derivative dV <= 2 L V gives V < V0 e^(2 L t), i.e.
    |Y(t)| < e^(L t) |Y(0)|.  No comparison is assumed: dV is the real derivative and the bound
    2 L V is carried as `throughout`.  The identification D_y Phi_t = Y(t) is J-E."""
    Lloc = unknown("L", above=0)
    ty = unknown("t")
    V = unknown("V", above=0)
    dV = unknown("dV")
    Ee = unknown("Ee")
    V0 = unknown("V0", above=0)
    with given(dV <= 2 * Lloc * V):
        return gronwall(
            V,
            [(V, dV), (ty, 1)],
            grows_by=2 * Lloc,
            adds=0,
            starts_below=V0,
            growth=Ee,
            total=unknown("Zz"),
            throughout=[dV <= 2 * Lloc * V],
        )


@theorem
def kepler_flow_derivative_constants():
    """(S2), CLOSED modulo J-E.  For the instance kappa = 1/2, I in [-1,-1/2], d = 1/4, the
    rationals kappa_0 = 10^700, kappa_1 = 110, kappa_2 = 10^1400, kappa_3 = 10^703, omega_1 = 9
    bound sup||D_y Phi||, sup|d_theta Phi|, sup||D_y^2 Phi||, sup||d_theta D_y Phi||, |omega'| on
    K.  Reduction: variational_gronwall_bound gives ||D_y Phi|| <= e^(P L) (L=512, P<=22/7);
    |d_theta Phi| = P |F| <= P_max |F|_max; D_y^2 Phi = second variation <= (18 kappa/(d/2)^4)/L
    e^(2 P L); d_theta D_y Phi = P DF Y.  Only the identification D_y Phi = fundamental matrix is a
    join (J-E).  The values themselves are checked in the five theorems above."""
    return (
        exp(exact("11264/7")) < 10**700
        and 2 * sqrt(exact("1/2") / exact("1/4")) + 4 * exact("1/2") / exact("1/4") ** 2 < 35
        and 35 * exact("22/7") == 110
        and 72 * exp(exact("22528/7")) < 10**1400
        and exact("11264/7") * exp(exact("11264/7")) < 10**703
        and 6 * sqrt(exact("2")) < 9
    )


# ---------------------------------------------------------------------------
# (S3) Inner-leg confinement.  A genuine dynamical gap.
# ---------------------------------------------------------------------------


@theorem
def inner_leg_stays_in_the_kepler_set():
    """(S3).  On the whole leg |q| <= rho_q = kappa/|I|_min and y(t) in K; and gaps >= d over a leg
    of many periods give an osculating pericentre floor >= d/2.  Missing exactly: (i) the two-body
    apoapsis bound |q| <= kappa/|I| for the perturbed pair (the osculating elements stay in K), and
    (ii) the uniform gap-floor-to-pericentre implication over a long excursion.  Genuine analysis
    gap.  (S1)'s h-closure below REDUCES to part (i), so (S3) is the last obstruction beneath the
    leg bounds."""
    return sorry("perturbed-pair confinement |q| <= kappa/|I|_min and the pericentre floor >= d/2")


# ---------------------------------------------------------------------------
# (S1) The leg a priori bounds.  REDUCED: the h/g circle is broken by angular-momentum
#      conservation; what remains is the radial-clock tail integral (the (S6) obstruction).
# ---------------------------------------------------------------------------

qmag = unknown("q", above=0)  # |q|
umag = unknown("umag", above=0)  # |u|
rho_q = unknown("rho_q", above=0)
kappa = unknown("kappa", above=0)
dd = unknown("d", above=0)
Iv = unknown("I")  # inner specific energy, < 0
smag = unknown("s", above=0)  # |q x u|
u_hi = unknown("u_hi", above=0)
s_hi = unknown("s_hi", above=0)
nn = unknown("n", above=0)
ff = unknown("f", above=0)
Lmag = unknown("Lmag", above=0)  # |L|
bmag = unknown("b", above=0)  # |Y x V|
b_hi = unknown("b_hi", above=0)
hmag = unknown("h", above=0)  # |xi ^ zeta|
Smag = unknown("S", above=0)


@theorem
def speed_is_below_the_energy_ceiling():
    """(S1)/(S3).  I < 0 and |q| >= d: |u|^2 = 2 I + 2 kappa/|q| < 2 kappa/d, so |u| < u_hi =
    sqrt(2 kappa/d).  Exact (the strict inequality uses I < 0)."""
    with given(Iv < 0, qmag >= dd, kappa > 0, qmag > 0):
        return show(2 * Iv + 2 * kappa / qmag < 2 * kappa / dd)


@theorem
def spin_is_below_s_hi():
    """(S1).  |q| <= rho_q and |u| <= u_hi give s = |q x u| <= rho_q u_hi =: s_hi.  This is the
    spin floor that the h-closure needs; it uses only (S3)'s confinement |q| <= rho_q."""
    with given(
        qmag <= rho_q,
        umag <= u_hi,
        rho_q >= 0,
        s_hi == rho_q * u_hi,
        smag <= qmag * umag,
    ):
        return show(smag <= s_hi)


@theorem
def h_closes_by_angular_momentum_conservation():
    """(S1), the h/g circle, CLOSED (given J-B and (S3)).  Angular-momentum conservation (a5 leaf
    theorem 1) gives f (Y x V) = L - n (q x u), so |Y x V| <= (|L| + n s_hi)/f =: b_hi by the
    triangle inequality; then |h| = |xi ^ zeta| = |Y x V|/sqrt(S) <= b_hi/sqrt(S)
    <= (b_hi+1)/sqrt(S) =: h_hi.  The previous leaf called this a continuity bootstrap; it is
    exact.  No integral, no continuity, and no time growth term is needed: the bound holds on the
    whole leg at once."""
    with given(
        nn >= 0,
        ff > 0,
        Lmag >= 0,
        s_hi >= 0,
        b_hi == (Lmag + nn * s_hi) / ff,
        bmag <= b_hi,
        Smag >= 1,
        hmag == bmag / sqrt(Smag),
        example=[
            nn == 1,
            ff == 1,
            Lmag == 1,
            s_hi == 1,
            b_hi == 2,
            bmag == 1,
            Smag == 4,
            hmag == exact("1/2"),
        ],
    ):
        return show(hmag <= (b_hi + 1) / sqrt(Smag))


@theorem
def radial_speed_floor_on_the_inner_region():
    """(S1).  On r <= M/16 with |g-1| <= gamma <= 1/25: r p^2 >= 2(1-gamma)(15/16) >= 9/5."""
    return 2 * exact("24/25") * exact("15/16") == exact("9/5")


@theorem
def barrier_inequality_at_nine_quarters():
    """(S1).  phi = r^k, k = 9/4: k(k-1)(9/5) - k(26/25) - 41/20 = 538/800 > 0, so
    A phi'' > 2.05 r^-3 A phi + f0 r^(-5/2) with A = 2, f0 <= 1."""
    k = exact("9/4")
    lhs = k * (k - 1) * exact("9/5") - k * exact("26/25")
    margin = lhs - exact("41/20")
    return lhs == exact("2178/800") and margin == exact("538/800") and 2 * margin > 1


@theorem
def integral_constants():
    """(S1).  I_j = (3/4)/(j - 3/2) + (6/5) 16^j, the four values used."""

    def tail_integral(j, p16):
        return exact("3/4") / (j - exact("3/2")) + exact("6/5") * p16

    return (
        tail_integral(exact("3"), 4096) == exact("1/2") + exact("6/5") * 4096
        and tail_integral(exact("13/4"), 8192) == exact("3/7") + exact("6/5") * 8192
        and tail_integral(exact("9/4"), 512) == 1 + exact("6/5") * 512
        and tail_integral(exact("7/4"), 128) == 3 + exact("6/5") * 128
        and 8192**4 == 16**13
        and 512**4 == 16**9
        and 128**4 == 16**7
    )


@theorem
def leg_tail_integrals_need_the_radial_clock():
    """(S1), the remaining obstruction.  The tail bounds int r^(-j) dtau <= I_j and the duration
    bound tau(r) <= 77 r^(3/2) both rest on int dr/p with p^2 = 2(1/r - 1/M), i.e. the substitution
    r = M sigma and int_{1/16}^1 sqrt(sigma/(1-sigma)) dsigma, the SAME improper integral as (S6).
    So (S1)'s time tails reduce to the (S6) FTC obstruction, not to a new gap.  The scalar values
    I_j are checked exactly above."""
    return sorry("int dr/p tails reduce to the (S6) improper integral; no integration rule")


# ---------------------------------------------------------------------------
# The assembly, with the explicit constants (unchanged in shape from the sibling, now with the
# smaller K of b4-o-oscillatory-cycle-n39).
# ---------------------------------------------------------------------------


@theorem
def exponents_of_the_five_terms():
    """Powers of r in T1..T5, from |zeta| <= c r^(-1/2), |W| ~ r^-4, |D_xi W| ~ r^-4, |D_q W| ~ r^-4
    with |dq| ~ r^(3/2), |d xi| <= r^(9/4), |d zeta| <= r^(3/4)."""
    k = exact("9/4")
    return (
        -4 + exact("3/4") == exact("-13/4")
        and exact("-1/2") - 4 + k == exact("-9/4")
        and exact("-1/2") - 4 + exact("3/2") == -3
        and -4 + k == exact("-7/4")
        and -3 + exact("3/2") == exact("-3/2")
    )


@theorem
def variable_coefficient_exponent_bound():
    """Replacing 2^171 (b3 variable-coefficient route).  int sqrt(a) ds <= sqrt(41/20) *
    5/(4 sqrt 3) * 2 ln(4+sqrt 15).  With sqrt(41/20) <= 1432/1000, sqrt 3 >= 5/3, and the quoted
    ln(4+sqrt 15) <= 21/10, the exponent is below (1432/1000)(3/4)(21/5) = 45108/10000 < 5."""
    return (
        exact("1432/1000") ** 2 >= exact("41/20")
        and exact("5/3") ** 2 <= 3
        and exact("1432/1000") * exact("3/4") * exact("21/5") < 5
    )


@theorem
def the_five_terms_sum_to_C_over_root_S():
    """With y = S^(-1/2) <= 1: T1 <= A1 y^4, T2 <= A2 y^2, T3 <= A3 y, T4 <= A4 y^5, T5 <= A5 y^2,
    so T1 + ... + T5 <= (A1 + A2 + A3 + A4 + A5) y."""
    y = unknown("y", above=0)
    A1 = unknown("A1", above=0)
    A2 = unknown("A2", above=0)
    A3 = unknown("A3", above=0)
    A4 = unknown("A4", above=0)
    A5 = unknown("A5", above=0)
    t1 = unknown("t1", above=0)
    t2 = unknown("t2", above=0)
    t3 = unknown("t3", above=0)
    t4 = unknown("t4", above=0)
    t5 = unknown("t5", above=0)
    with given(
        y <= 1,
        t1 <= A1 * y**4,
        t2 <= A2 * y**2,
        t3 <= A3 * y,
        t4 <= A4 * y**5,
        t5 <= A5 * y**2,
    ):
        a1 = t1 <= A1 * y
        a2 = t2 <= A2 * y
        a4 = t4 <= A4 * y
        a5 = t5 <= A5 * y
        return show(t1 + t2 + t3 + t4 + t5 <= (A1 + A2 + A3 + A4 + A5) * y, using=[a1, a2, a4, a5])


# ---------------------------------------------------------------------------
# Named sorries (--sorries): SIX open items, none replaced by cases, each naming the exact missing
# statement.  Steps (S5) the two-by-two comparison, (S2) the Kepler constants, and (S1) the h/g
# closure are CLOSED (modulo the joins J-A..J-F listed at the top).
#   1. beta_integral_is_half_pi            (S6: no integration rule; value transcendental)
#   2. time_reversal_of_the_leg            (S8: no ODE-flow symmetry rule)
#   3. psi_star_energy_identity            (S7: no integration rule; FTC on a segment)
#   4. beta_is_C1_across_zero              (S4: uniform C^1 convergence; genuine analysis)
#   5. inner_leg_stays_in_the_kepler_set   (S3: perturbed-pair confinement; genuine analysis)
#   6. leg_tail_integrals_need_the_radial_clock (S1: int dr/p tails reduce to (S6))
# ---------------------------------------------------------------------------
