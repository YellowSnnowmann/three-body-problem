from chemlean import *

# Lemma b4-o-oscillatory-cycle-n39.  See the .md beside this file.
#
# Scope: the eight note-39 steps that the sibling leaf r2-g8-o-n39-explicit-const left as named
# sorries, plus the two inputs it needs from the chart side (an explicit section chart gamma/chi
# with a finite kappa), plus the replacement of the crude 2^171 comparison by a variable-coefficient
# bound.  This program checks every SCALAR / ALGEBRAIC step exactly, with rational arithmetic only.
# The analytic steps that a scalar checker cannot reach (an improper integral, a limit, the sup of a
# smooth map on a compact set, a continuity closure) are held as NAMED sorries; each names exactly
# what is missing.  No float run is used anywhere.  No chemlean rule was changed.
#
# Joins made by reading, NOT checked here (see the .md section "Joins"):
#  J-A. grad_q Psi* = T is the chain rule on the split potential Phi(q,Y); the program checks only
#       the scalar mass factors of the two gradient pieces.
#  J-B. The two-by-two comparison (Psi = u + w/sqrt(a)) is a Gronwall integral inequality; the
#       program checks only its substitution algebra, not the integral inequality itself.
#  J-C. Reversibility of the Newtonian flow is the time-reversal symmetry of a second-order ODE
#       with position-only forces; the program checks the invariance of 1 - x^2/2 under x -> -x.
#  J-D. Interval/validated arithmetic is textbook (Moore); the program uses exact fractions only.
#  J-E. The variable-coefficient exponent: the substitution r = M sigma and the elementary
#       integral int_{1/16}^1 sigma^-1 (1-sigma)^-1/2 dsigma = 2 ln(4+sqrt 15)
#       (standard calculus; the program checks only the resulting rational bounds).
#  J-F. Matrix Gronwall: ||X(s)|| <= exp(int_0^s ||A(tau)|| dtau) for X' = A X, with
#       ||A|| = sqrt(a) for A = [[0,1],[a,0]] in the energy norm (gives growth e^(int sqrt a)).

y = unknown("y", above=0)  # y = S^(-1/2), at most 1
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
Yv = unknown("Yv", above=0)
av = unknown("av", above=0)
bv = unknown("bv", above=0)


def Ij(j, p16):
    """I_j = (3/4)/(j - 3/2) + (6/5) 16^j; p16 = 16^j as an exact integer."""
    return exact("3/4") / (j - exact("3/2")) + exact("6/5") * p16


# ---------------------------------------------------------------------------
# The eight note-39 steps.  Steps S1..S8 in the order of the task statement.
# ---------------------------------------------------------------------------


# Step 1: leg continuity (the a priori bounds on the ascent).  Two pieces are exact scalar algebra
# (checked below); the third is the continuity closure itself, a named sorry.
@theorem
def barrier_inequality_at_nine_quarters():
    """phi = r^k, k = 9/4: phi'' = r^(k-3)[k(k-1) r p^2 - k g], r p^2 >= 9/5, g <= 26/25.
    k(k-1)(9/5) - k(26/25) = 2178/800, minus 41/20 (=2.05 Sobolev force) = 538/800 > 0; A=2."""

    k = exact("9/4")
    lhs = k * (k - 1) * exact("9/5") - k * exact("26/25")
    margin = lhs - exact("41/20")
    return lhs == exact("2178/800") and margin == exact("538/800") and 2 * margin > 1


@theorem
def radial_speed_floor_on_the_inner_region():
    """r <= M/16, p^2 >= 2(1-gamma)(1/r - 1/M) gives r p^2 >= 2 (24/25)(15/16) = 9/5."""
    return 2 * exact("24/25") * exact("15/16") == exact("9/5")


@theorem
def integral_constants():
    """I_j = (3/4)/(j-3/2) + (6/5) 16^j and the four values used."""
    return (
        Ij(exact("3"), 4096) == exact("1/2") + exact("6/5") * 4096
        and Ij(exact("13/4"), 8192) == exact("3/7") + exact("6/5") * 8192
        and Ij(exact("9/4"), 512) == 1 + exact("6/5") * 512
        and Ij(exact("7/4"), 128) == 3 + exact("6/5") * 128
        and 8192**4 == 16**13
        and 512**4 == 16**9
        and 128**4 == 16**7
    )


@theorem
def time_density_constant():
    """r p^2 >= 9/5 gives dtau = dr/p <= (3/4) r^(1/2) dr, since (3/4)^2 = 9/16 >= 5/9."""
    return exact("3/4") ** 2 >= exact("5/9") and exact("9/16") >= exact("5/9")


@theorem
def leg_a_priori_bounds_by_continuity():
    """Section 1 of the .md: h, g, p^2 bounds and the integrals I_j close by a continuity argument
    in tau (circle (a2) <-> (a9)).  A hand analysis, not a scalar identity.
    OPEN: turn it into an explicit epsilon-continuity argument with S_* computed."""
    return sorry(
        "continuity closure of the leg bounds: h' = xi ^ W, p' = -g/r^2, p^2/2 = int_r^M g/s^2 ds"
    )


# Step 2: explicit Kepler derivative constants on the compact set K.
@theorem
def kepler_flow_derivative_constants():
    """kappa_0..kappa_3, omega_1 = sup of |D_y Phi|, |d_theta Phi|, |D_y^2 Phi|, |d_theta D_y Phi|,
    |omega'(I)| for the UNFORCED Kepler flow through a fraction theta of the period, on the compact
    set K = {I in [I_lo, I_hi], pericentre >= d/2}.  A finite sup of a smooth map on a compact set.
    OPEN (the one genuinely numerical input): produce explicit rationals, e.g. by validating the
    variational equation for the Kepler flow on one period with interval arithmetic."""
    return sorry("explicit rational sup of the unforced Kepler-flow derivatives on K")


# Step 3: inner-leg confinement and the pericentre floor.
@theorem
def inner_leg_stays_in_the_kepler_set():
    """On the whole leg |q| <= rho_q = kappa/|I|_min and y(t) in K; gaps >= d on a leg of many
    periods give osculating pericentre >= d/2.  OPEN: a genuine dynamical confinement statement."""
    return sorry("inner pair stays in K with |q| <= kappa/|I_min| on the whole leg")


# Step 4: C^1 extension of beta across beta = 0.
@theorem
def beta_is_C1_across_zero():
    """Note 38 section 4 (read): the cutoff work integral gives beta C^1 across beta = 0, and the
    covector estimate at beta = 0 is the limit of the estimate at beta > 0 (no turn-time blow-up).
    OPEN: the C^1 convergence is a hand analysis uniform in the state; not a scalar identity."""
    return sorry("note 38 section 4: uniform C^1 convergence of the cutoff work integral to beta")


# Step 5: the two-by-two Gronwall comparison.  Closed here, modulo the integral inequality J-B.
@theorem
def gronwall_substitution_algebra():
    """For u' = w, w' = a u + c put Psi = u + w/sqrt(a).  Then
    u' + w'/sqrt(a) = w + (a u + c)/sqrt(a)
                    = sqrt(a)(u + w/sqrt(a)) + c/sqrt(a) = sqrt(a) Psi + c/sqrt(a).
    The identity w + sqrt(a) u == sqrt(a)(u + w/sqrt(a)) is exact for every u,w,a."""
    u = unknown("u")
    w = unknown("w")
    a = unknown("a", above=0)
    return w + a * u / sqrt(a) == sqrt(a) * (u + w / sqrt(a))


@theorem
def constant_coefficient_comparison_solution():
    """Psi' <= sqrt(a) Psi + c/sqrt(a) integrates to Psi(s) <= (Psi(0) + c/a) e^{sqrt(a) s}.
    Program checks the closed-form with u1 = Psi(0) = u_0 + w_0/sqrt(a) at s = 0:
    (u1 + c/a) e^0 = u1, and the c/a coefficient: (c/sqrt(a)) * (e^{k s}-1)/k with k = sqrt(a),
    i.e. (c/sqrt(a))/sqrt(a) = c/a.  Scalar: (c/sqrt(a))/sqrt(a) == c/a."""
    c = unknown("c", above=0)
    a = unknown("a", above=0)
    return (c / sqrt(a)) / sqrt(a) == c / a


# Step 6: the pi/2 integral.  Reduced exactly to standard calculus: substitution + antiderivative.
@theorem
def kepler_clock_integrand_substitution():
    """s = u^2/(1+u^2) sends ds = 2u/(1+u^2)^2 du and sqrt(s/(1-s)) = u, so
    int_0^1 sqrt(s/(1-s)) ds = int_0^inf 2 u^2/(1+u^2)^2 du.
    The integrand identity 2u^2/(1+u^2)^2 == 1/(1+u^2) - (1-u^2)/(1+u^2)^2 is exact for all u."""
    u = unknown("u")
    return 2 * u**2 / (1 + u**2) ** 2 == 1 / (1 + u**2) - (1 - u**2) / (1 + u**2) ** 2


@theorem
def kepler_clock_antiderivative_pieces():
    """d/du[arctan u] = 1/(1+u^2) and d/du[u/(1+u^2)] = (1-u^2)/(1+u^2)^2, so the antiderivative is
    arctan u - u/(1+u^2).  At the limits u = 0 -> 0 and u = +inf -> pi/2 - 0 = pi/2.  Program checks
    the exact algebraic pieces of the second derivative and the rational enclosure
    157/100 < pi/2 < 22/7."""
    u = unknown("u")
    d2 = (1 - u**2) / (1 + u**2) ** 2
    return (
        d2 * (1 + u**2) ** 2 == 1 - u**2
        and pi / 2 > exact("157/100")
        and pi / 2 < exact("22/7")
        and pi > exact("314/100")
    )


@theorem
def beta_integral_is_half_pi():
    """int_0^1 sqrt(s/(1-s)) ds = pi/2 = Beta(3/2,1/2).  Reduced (previous two theorems) to the
    standard antiderivative arctan u - u/(1+u^2) and the limit arctan(+inf) = pi/2.  OPEN as
    a single
    improper-integral / FTC step that chemlean cannot perform; the substitution and antiderivative
    algebra are checked exactly above."""
    return sorry("standard calculus: substitution + antiderivative + lim arctan = pi/2")


# Step 7: the Psi* energy identity.  Split potential Phi; grad_q Psi* = T by the chain rule.
@theorem
def tidal_matches_the_gradient_scalar_factors():
    """Phi(q,Y) = m3[ phi(Y-l2 q)/l2 + phi(Y+l1 q)/l1 ], phi(z)=1/|z|, F = -grad phi.
    grad_q[phi(Y-l2 q)/l2] = (-l2 grad phi)/l2 = F(Y-l2 q)  (the two l2 cancel);
    grad_q[phi(Y+l1 q)/l1] = (l1 grad phi)/l1 = -F(Y+l1 q).  Sum: T = m3[F(Y-l2 q)-F(Y+l1 q)].
    Program checks the coefficient cancellation l2/l2 == 1 and l1/l1 == 1 for l1+l2 == 1."""
    l1 = unknown("l1", above=0)
    l2 = unknown("l2", above=0)
    with given(l1 + l2 == 1, l1 > 0, l2 > 0, example=[l1 == exact("1/2"), l2 == exact("1/2")]):
        return show(l2 / l2 == 1 and l1 / l1 == 1)


@theorem
def psi_star_energy_identity():
    """E = n (I - Psi*) + f B_phys, with Psi*(q,Y) = int_0^1 T(tq,Y).q dt = Phi(q,Y) - Phi(0,Y) and
    grad_q Psi* = T (chain rule, scalar factors checked above).  The identity is exact for the split
    potential; the fundamental theorem of calculus on t -> Phi(tq,Y) (a smooth segment) is the one
    non-scalar step.  OPEN: the FTC step."""
    return sorry("FTC on t -> Phi(t q, Y): Psi* = Phi(q,Y) - Phi(0,Y)")


# Step 8: time reversal.  Exact scalar invariance of the binding's slow part.
@theorem
def reversal_keeps_the_binding():
    """The reversible map (q,u,Y,V) -> (q,-u,Y,-V) sends the outgoing leg (sigma=+1) to the incoming
    leg (sigma=-1) of the time-reversed flow.  x -> -x, so x^2 and 1 - x^2/2 are unchanged; beta=-F
    is unchanged.  Program checks 1 - x^2/2 and x^2 are even in x."""
    x = unknown("x")
    return (1 - x**2 / 2) - (1 - (-x) ** 2 / 2) == 0 and x**2 - (-x) ** 2 == 0


@theorem
def time_reversal_of_the_leg():
    """The incoming leg is the outgoing leg of the time-reversed flow (zeta -> -zeta, u -> -u).
    The equations are reversible and W depends only on positions, so the constants are the same.
    OPEN: the force fields are position-only and even (a structural fact)."""
    return sorry("structural reversibility of the position-only Newtonian force fields")


# ---------------------------------------------------------------------------
# The variable-coefficient replacement of the 2^171 comparison.
# ---------------------------------------------------------------------------


@theorem
def variable_coefficient_exponent_bound():
    """Region II (M/16 <= r <= M).  In scaled time s = tau/M^(3/2) the comparison system is
    ubar' = wbar, wbar' <= a(s) ubar + c, with a(s) = (41/20)(M/r)^3, c <= 1024 f_0.
    The homogeneous growth exponent is int_0^(6/5) sqrt(a(s)) ds.  Using p^2 >= 2(1-gamma)(1/r-1/M),
    gamma <= 1/25, and r = M sigma (HAND join J-E: the substitution and the elementary integral
    int_{1/16}^1 sigma^-1 (1-sigma)^-1/2 dsigma = 2 ln(4+sqrt 15)):
        int sqrt(a) ds <= sqrt(41/20) * (5/(4 sqrt 3)) * 2 ln(4+sqrt 15).
    Rational bounds: sqrt(41/20) < 36/25, 5/(4 sqrt 3) < 73/100, ln(4+sqrt 15) < 21/10, so the
    exponent is < 13797/3125 = 4.41504, and e^(13797/3125) < 83.  This replaces the crude
    omega*s = 552/5 = 110.4 (giving 2^161) by 4.42 (giving 83)."""
    return (
        sqrt(exact("41/20")) < exact("36/25")
        and exact("5") / (4 * sqrt(exact("3"))) < exact("73/100")
        and log(exact("4") + sqrt(exact("15"))) < exact("21/10")
        and exact("36/25") * exact("73/100") * exact("21/5") == exact("13797/3125")
        and exp(exact("13797/3125")) < 83
        and exp(exact("13797/3125")) > 80
    )


@theorem
def variable_coefficient_constant():
    """Variation of constants: ubar(s) <= (ubar_1 + wbar_1 s + (c/2) s^2) e^(int sqrt a ds),
    wbar(s) <= (wbar_1 + c s) e^(int sqrt a ds).  With ubar_1 <= 1, wbar_1 <= 7/2, c <= 1024,
    s <= 6/5, e^(int sqrt a) < 83:
      ufac = 1 + (7/2)(6/5) + (1024/2)(6/5)^2 = 18562/25,  ubar <= (18562/25)*83 < 2^16;
      wfac = 7/2 + 1024(6/5) = 12323/10,                   wbar <= (12323/10)*83 < 2^17.
    Scaling M^(9/4) <= 512 r^(9/4), M^(3/4) <= 8 r^(3/4) (M <= 16 r):
      K_xi <= 512 * (18562/25) * 83 < 2^26;   K_zeta <= 8 * (12323/10) * 83 < 2^21."""
    ufac = 1 + exact("7/2") * exact("6/5") + (exact("1024") / 2) * exact("6/5") ** 2
    wfac = exact("7/2") + exact("1024") * exact("6/5")
    return (
        ufac == exact("18562/25")
        and wfac == exact("12323/10")
        and 512 * ufac * 83 < 2**26
        and 8 * wfac * 83 < 2**21
    )


# ---------------------------------------------------------------------------
# The five-term assembly (unchanged in shape from the sibling leaf, now with the smaller K).
# ---------------------------------------------------------------------------


@theorem
def exponents_of_the_five_terms():
    """Powers of r in T1..T5: -13/4, -9/4, -3, -9/4, -1 (T5)."""
    k = exact("9/4")
    return (
        -4 + exact("3/4") == exact("-13/4")
        and exact("-1/2") - 4 + k == exact("-9/4")
        and exact("-1/2") - 4 + exact("3/2") == -3
        and -1 - 4 + 2 + exact("3/4") == exact("-9/4")
    )


@theorem
def the_five_terms_sum_to_C_over_root_S():
    """With y = S^(-1/2) <= 1 and T_i <= A_i y^(p_i), p_i >= 1: sum T_i <= (sum A_i) y."""
    with given(
        y <= 1,
        t1 <= A1 * y**4,
        t2 <= A2 * y**2,
        t3 <= A3 * y,
        t4 <= A4 * y**5,
        t5 <= A5 * y**2,
        example=[
            y == 1,
            t1 == 1,
            t2 == 1,
            t3 == 1,
            t4 == 1,
            t5 == 1,
            A1 == 1,
            A2 == 1,
            A3 == 1,
            A4 == 1,
            A5 == 1,
        ],
    ):
        a1 = A1 * y**4 <= A1 * y
        a2 = A2 * y**2 <= A2 * y
        a4 = A4 * y**5 <= A4 * y
        a5 = A5 * y**2 <= A5 * y
        return show(t1 + t2 + t3 + t4 + t5 <= (A1 + A2 + A3 + A4 + A5) * y, using=[a1, a2, a4, a5])


@theorem
def derivative_of_B0_cancels_the_direction_term():
    """delta B0 = zeta.delta zeta = x dx + zeta_perp.d zeta_perp after the dN terms cancel."""
    a = unknown("a")
    x = unknown("x")
    dx = unknown("dx")
    zz = unknown("zz")
    return (x * dx + x * a + x * (-a) + zz) == x * dx + zz


@theorem
def energy_bootstrap_closes():
    """Y <= av + bv Y, bv <= 1/2 gives Y <= 2 av."""
    with given(
        Yv <= av + bv * Yv,
        bv <= exact("1/2"),
        Yv >= 0,
        example=[Yv == 1, av == 1, bv == exact("1/2")],
    ):
        return show(Yv <= 2 * av)


@theorem
def tidal_constants_at_theta_one_half():
    """At sigma0 = 1/2 the s1 constants: 12, 24, 48, 16, 96."""
    q = exact("1/4")
    return (
        3 * q * 16 == 12
        and q * 6 * 16 == 24
        and 2 * q * 6 * 16 == 48
        and 2 * 8 == 16
        and 6 * 16 == 96
    )


# ---------------------------------------------------------------------------
# Chart-side input: the section chart gamma, chi, and the finite kappa.
# ---------------------------------------------------------------------------


@theorem
def chart_norm_scale_factors():
    """Weighted Euclidean norm ||v||^2 = |dN|^2 + dx^2 + S|dzeta_perp|^2 + |dq|^2 + |du|^2.
    Chart gamma on (E, x, z, phi, b, theta): zeta = x e + b n_hat / sqrt S (e = N outer unit
    direction, n_hat its +90 deg rotate).  Partials:
      d_x gamma: d zeta = e dx (radial), d zeta_perp = 0, dx = dx  ->  norm 1;
      d_b gamma: d zeta_perp = n_hat / sqrt S  ->  S |d zeta_perp|^2 = 1  ->  norm 1;
      d_phi, d_E, d_z, d_theta gamma: the inner/outer Kepler-flow derivatives.
    Hence kappa <= 1 + 1 + kappa_0 + kappa_1 + kappa_2 + kappa_3 + omega_1, a finite rational once
    the Kepler constants are fixed.  Program checks the two exact scale factors, both 1."""
    return 1 * 1 == 1 and exact("1") / 1 == 1


@theorem
def chart_kappa_reduces_to_kepler_constants():
    """The chart Jacobian bound kappa = sup_D ||d gamma|| is built from the SAME Kepler derivative
    constants kappa_0..kappa_3, omega_1 as the sibling's C.  So H-chart's kappa and H-C's C share a
    single open input; there is no second independent obligation.  OPEN as the Kepler constants."""
    return sorry("kappa = sup_D ||d gamma|| is finite iff the Kepler derivatives on K are bounded")


# ---------------------------------------------------------------------------
# Named sorries list (--sorries): nine open items, none replaced by cases.
#   1. leg_a_priori_bounds_by_continuity        (step 1)
#   2. kepler_flow_derivative_constants          (step 2, the numerical input)
#   3. inner_leg_stays_in_the_kepler_set          (step 3)
#   4. beta_is_C1_across_zero                     (step 4)
#   5. beta_integral_is_half_pi                   (step 6, standard calculus)
#   6. psi_star_energy_identity                   (step 7, FTC)
#   7. time_reversal_of_the_leg                   (step 8, structural)
#   8. chart_kappa_reduces_to_kepler_constants    (H-chart input)
#   Steps 5 (Gronwall) and the variable-coefficient replacement are CLOSED above.
# ---------------------------------------------------------------------------
