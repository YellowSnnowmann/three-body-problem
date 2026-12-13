"""Scalar checks for lemma h4-k3-twist-first-variation-boundary (see the .md next to it).

The lemma is the Poincare-Cartan first variation of the two-point action on the energy shell,
and the Legendre transform that reads the return time T and the inner longitude increment
Delta lambda off ONE scalar.  This pass proves the identity in the exact energy convention,
DERIVES the route's analytic premise (HJ-REG) from the tidal coefficient input (U-A) instead of
reading it, and proves the route's precise obstruction: the identity is chart-blind, so it
cannot decide the core question.

What the .md proves (with the exact objects):

  (FV)   dW = I d(Delta lambda) + TE dE + beta,  beta the outer/remaining-data one-form,
         TE the flow time of H0;
  (DEF)  sigma := W - I Delta lambda  (= the OUTER circulation int_gamma V.dY);
  =>     d sigma = TE dE + beta - Delta lambda dI.
         eps := H_out/rho is the outer energy, dE = rho d eps at fixed I, so
         d sigma = (rho TE) d eps + beta - Delta lambda dI.  The RETURN time is
         T := rho TE = d sigma/d eps; the flow time is TE = d sigma/dE = T/rho.
         The constant rho = O(1) carries no p- or d-power, so all order counts are unchanged.

  (SPLIT)   sigma = PhiK + Wred,  PhiK = tp K (-2 eps)^(-1/2),  Wred = delta Phi (tidal);
            PhiK = Theta(p^(-1) d^(-1/2)) is EXPLICIT and d-singular, so the analytic premise is
            about the TIDAL remainder, NOT about sigma (which has no d-free C^9 bound).
  (HJ-REG<) U-A ( U = p^6 xi^3 u, u C^9 d-free ) for the exact Kepler change of variable gives
            Wred = p^3 s with s C^9(t,z) d-free: DERIVED here, not read.  The variable change
            cancels the (1-e^2) powers exactly and leaves the BOUNDED integrand W u d psi with
            FIXED limits, so no 1/W is divided and no elliptic asymptotic is needed.
  (>POLE)   The converse is sharp: a correction at weight xi^1 (two powers below xi^3) leaves the
            integrand ~ 1/W; the exact cycle integral 2 pi (1-e^2)^(-1/2) = Theta(d^(-1/2)) then
            diverges at the apocentre (not logarithmically), so HJ-REG fails.  HJ-REG <=> U-A, and
            the pole question is exactly U-A.

  (OBSTRUCT) The identity holds with the SAME scalar sigma in the centred chart t and in the
            physical chart t_B = D_B: reading sigma at the wrong point is a composition with
            the exact shift D_B - D = p^4 Theta.  Hence the identity is consistent with BOTH
            the centred O(p^4) and the physical O(p^4/d): it cannot decide the question, and it
            carries no p- or d-information beyond the split (SPLIT) and UA.  The decision is the
            chart, and the only chart reaching the H6 range is the centred one.

Models.  sigma = W - I1 Delta lambda is the outer action over one outer revolution, for any
integrable outer law.  Two explicit nondegenerate models check that both first variations hold
exactly and fix the signs and the normalisation T = d sigma/d eps:

  (HARM)   outer h2 = b I2^2/2;
  (KEPLER) outer h2 = -1/(2 I2^2)  (the physical law).

In both, sigma = tp I2 (tp = 2 pi), TE = d sigma/dE|_I1 = tp / w2; the models take rho = 1, so
there the return time T = TE = d sigma/d eps.

chemlean has no integrals and no derivatives, so it proves no dynamics: it checks the scalar and
differential algebra, the exact variable change (squared), the prefactor cancellation, the
W-exponent (k = 3 bounded, k = 1 pole), the chart squeeze, and the order counts.

Joins made by reading (no program checks them); each is a named sorry at the foot:

  CYC        note 185 (1) and note 183 (1): with F omitted the averaged Hamiltonian and the
             Liouville one-form are invariant under lambda -> lambda + const, so I is conserved,
             I_0 = I_1 = I on the orbit, and W depends on lambda_0, lambda_1 only through
             Delta lambda = lambda_1 - lambda_0.  Read.
  TRANSVERSE note 185 section 3: the section theta = theta_s is transverse to the outer flow,
             dpsi/dchi in [1/2, 3/2] near the return graph (the fold of one position-space
             revolution is repaired in Delaunay variables; h41 (B)).  Read.  With it, HJ-EXIST
             (existence and smoothness of the two-point characteristic function) is a theorem
             (section 5 of the .md), not a further read.
  U-A        note 185 (1), note 52 sections 1-4: U = -<Psi> + O(p^12 xi^3) = p^6 xi^3 u, u
             analytic in xi = W/q0 on a fixed tube and, as the coefficient along the orbit,
             jointly C^9 in (psi, t, z) with bounds free of p and d; U has no inner longitude.
             This is the weight-3 seed; it is the pivot the .md locates HJ-REG in.
  ROOT       note 185 (3)-(4): e^2 = e0^2 - 2 p^4 W^3 u/(rho K q0^2) defines a smooth root
             e = e0 + p^4 W^3 g with g C^9-bounded, free of p and d.  Read.
  N185-3     note 185 section 3: the slow state at fixed psi is C^9 in (t, z) with p- and
             d-free bounds through xi = 0; the apsidal advance per circuit is O(p^4).  Read.
  EXACT-CHI  note 185 section 3: d chi/dtime = sqrt(K q0) p^3 xi^2 and d psi/d chi = 1 + O(p^4),
             i.e. dtime/d psi = q0^(3/2)/(sqrt(K) p^3 W^2).  Exact kinematics.  Read.

Floats are not used.  This file checks scalar and differential identities only.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# 1. The first variation, the Legendre transform, and the exact energy conjugate
# ---------------------------------------------------------------------------


@theorem
def the_boundary_identity_gives_t_and_minus_delta_lambda():
    """FV: dW = I dD + TE dE + beta (D = Delta lambda), TE the flow time of H0.  DEF: sigma =
    W - I D.  Then d sigma = dW - I dD - D dI = -D dI + TE dE + beta.  The product rule
    d(I D) = I dD + D dI is what produces the minus sign: no 1/W is differentiated anywhere.
    Since dE = rho d eps at fixed I, the RETURN time is T = rho TE = d sigma/d eps (next)."""
    Iact, D, dD, dI, TE, dE, beta, dW, dS = (
        unknown(v) for v in ("I", "D", "dD", "dI", "TE", "dE", "beta", "dW", "dS")
    )
    with given(
        dW == Iact * dD + TE * dE + beta,
        dS == dW - Iact * dD - D * dI,
        example=[
            Iact == 2,
            D == 5,
            dD == 1,
            dI == 1,
            TE == 4,
            dE == 1,
            beta == 3,
            dW == 9,
            dS == 2,
        ],
    ):
        return show(dS == -D * dI + TE * dE + beta)


@theorem
def the_outer_covector_does_not_enter_the_energy_or_action_variation():
    """beta is the remaining-data (outer/frame) one-form.  At fixed remaining data (beta = 0) the
    first variation is d sigma = TE dE - D dI: the coefficients are the flow time and minus the
    longitude increment, with no contribution from the outer or frame boundary term."""
    TE, D, dE, dI, beta, dS = (unknown(v) for v in ("TE", "D", "dE", "dI", "beta", "dS"))
    with given(
        dS == TE * dE - D * dI + beta,
        beta == 0,
        example=[TE == 4, D == 5, dE == 1, dI == 1, beta == 0, dS == -1],
    ):
        return show(dS == TE * dE - D * dI)


@theorem
def the_energy_conjugate_is_the_outer_energy_up_to_the_constant_rho():
    """(E, I) identity: d sigma = TE dE - D dI, TE the flow time.  At fixed I the outer energy is a
    rescaling of E, d eps = dE/rho, so eps = H_out/rho; with T := rho TE (the RETURN time) the same
    scalar reads d sigma = T d eps - D dI.  TE = T/rho = d sigma/dE; rho = O(1) carries no p- or
    d-power, so the whole order count is unchanged."""
    rho = unknown("rho", above=0)
    dsig, T, TE, deps, D, dI, dE = (
        unknown(v) for v in ("dsig", "T", "TE", "deps", "D", "dI", "dE")
    )
    with given(
        dsig == TE * dE - D * dI,
        deps == dE / rho,
        rho * TE == T,
        example=[dsig == -3, T == 2, TE == 1, deps == 1, D == 5, dI == 1, dE == 2, rho == 2],
    ):
        return (
            show(dsig == T * deps - D * dI)
            and show(T / rho == TE)
            and show(dsig == TE * dE - D * dI)
        )


@theorem
def the_legendre_transform_of_a_quadratic_action_is_minus_the_slope():
    """Nondegenerate model W(D) = a D^2/2 + b D, a != 0, so I = dW/dD = a D + b and
    sigma(I) = W(D(I)) - I D(I) = -(I - b)^2/(2 a).  For the quadratic the exact difference
    quotient gives sigma(I+h) - sigma(I) = -D h - h^2/(2a); reading the coefficient of h gives
    d sigma/dI = -D.  This fixes the sign convention on a model where the transform inverts."""
    a, b, D, Iact, h, W, sig = (unknown(v) for v in ("a", "b", "D", "I", "h", "W", "sig"))
    with given(
        a != 0,
        a * D + b == Iact,
        a * D**2 / 2 + b * D == W,
        sig == W - Iact * D,
        example=[a == 2, b == 1, D == 2, Iact == 5, h == 1, W == 6, sig == -4],
    ):
        shift = -((Iact + h - b) ** 2) / (2 * a) + (Iact - b) ** 2 / (2 * a)
        return show(sig == -((Iact - b) ** 2) / (2 * a)) and show(shift == -D * h - h**2 / (2 * a))


@theorem
def the_singular_factor_is_linear_and_degenerate_for_the_transform():
    """The pure inner Kepler action is W_K = I D (over a circuit D = 2 pi).  Then
    sigma_K = W_K - I D = 0 for every D: two different D give the same sigma, so D cannot be
    recovered by a Legendre transform of the singular factor.  This is why the inner factor is
    removed exactly and the transform is applied to the reduced (outer) action."""
    Iact, D1, D2, W1, W2, s1, s2 = (unknown(v) for v in ("I", "D1", "D2", "W1", "W2", "s1", "s2"))
    with given(
        D1 != D2,
        Iact * D1 == W1,
        Iact * D2 == W2,
        s1 == W1 - Iact * D1,
        s2 == W2 - Iact * D2,
        example=[Iact == 2, D1 == 3, D2 == 5, W1 == 6, W2 == 10, s1 == 0, s2 == 0],
    ):
        return show(s1 == 0) and show(s2 == 0) and show(s1 == s2)


# ---------------------------------------------------------------------------
# 2. The exact split sigma = PhiK + Wred, and the explicit size of PhiK
# ---------------------------------------------------------------------------


@theorem
def the_reduced_action_splits_into_the_explicit_kepler_part_and_a_tidal_remainder():
    """sigma = PhiK + Wred with PhiK = tp K (-2 eps)^(-1/2), eps = -p^2 D/rho the outer energy
    over rho (note 185: D(t) = -H_out/p^2 exactly, H_out = E + 1/(2 I^2)).  Equivalently
    PhiK^2 = (tp K)^2 rho /(2 p^2 D).  This is the exact Kepler factor, made explicit;
    Wred := sigma - PhiK = delta Phi (the tidal part) is what is left."""
    sig, PhiK, Wred, eps = (unknown(v) for v in ("sig", "PhiK", "Wred", "eps"))
    tp, K, p, D, rho = (unknown(v, above=0) for v in ("tp", "K", "p", "D", "rho"))
    with given(
        eps < 0,
        sig == PhiK + Wred,
        eps == -(p**2) * D / rho,
        PhiK**2 == (tp * K) ** 2 * rho / (2 * p**2 * D),
        example=[
            sig == 11,
            PhiK == 8,
            Wred == 3,
            tp == 4,
            K == 1,
            eps == -1 / 8,
            p == 1 / 2,
            D == 1,
            rho == 2,
        ],
    ):
        return (
            show(sig - Wred == PhiK)
            and show(PhiK**2 * (-2 * eps) == (tp * K) ** 2)
            and show(PhiK**2 * p**2 * D == (tp * K) ** 2 * rho / 2)
        )


@theorem
def the_explicit_kepler_part_is_d_singular_so_the_c9_premise_is_about_the_remainder():
    """D = d j g (note 185 section 4), j in [1,6], g(0+) > 0.  In squared form
    PhiK^2 p^2 d (j g) = (tp K)^2 rho / 2, so PhiK = Theta(p^(-1) d^(-1/2)): a d-free C^9 bound
    on PhiK, and a fortiori on sigma = PhiK + Wred, is impossible.  The analytic premise is a
    d-free C^9 bound on the TIDAL remainder Wred, not on sigma."""
    PhiK2, p2, c = (unknown(v) for v in ("PhiK2", "p2", "c"))
    d, j, g = (unknown(v, above=0) for v in ("d", "j", "g"))
    with given(
        j >= 1,
        j <= 6,
        PhiK2 * p2 * d * j * g == c,
        example=[PhiK2 == 1 / 4, p2 == 1 / 4, d == 1, j == 2, g == 3, c == 3 / 8],
    ):
        return show(PhiK2 * p2 * d == c / (j * g))


@theorem
def the_kepler_return_time_is_p_minus_three_d_minus_three_halves():
    """T_K := d PhiK/d eps = tp K (-2 eps)^(-3/2), so p^3 T_K = Om with Om = tp K (rho/(2D))^(3/2),
    and T_K^2 p^6 D^3 = ((tp K)^2 rho^3 / 8).  With D = d j g, T_K = Theta(p^(-3) d^(-3/2)):
    the whole d-singularity of the return time is carried by the EXPLICIT Kepler part; only the
    RELATIVE error (T - T_K)/T_K is d-free (the corrected transfer)."""
    TK, tp, K, p, D, rho, Om = (
        unknown(v, above=0) for v in ("TK", "tp", "K", "p", "D", "rho", "Om")
    )
    d, j, g = (unknown(v, above=0) for v in ("d", "j", "g"))
    with given(
        j >= 1,
        j <= 6,
        Om == tp * K * sqrt(rho / (2 * D)) ** 3,
        p**3 * TK == Om,
        TK**2 * p**6 * D**3 == (tp * K) ** 2 * rho**3 / 8,
        d * j * g == D,
        example=[
            TK == 1 / 8,
            tp == 1,
            K == 1,
            p == 1,
            D == 2,
            rho == 1,
            Om == 1 / 8,
            d == 1,
            j == 2,
            g == 1,
        ],
    ):
        return show(TK > 0) and show(
            TK**2 * p**6 * d**3 * j**3 * g**3 == (tp * K) ** 2 * rho**3 / 8
        )


# ---------------------------------------------------------------------------
# 3. HJ-REG derived from U-A: the exact Kepler change of variable, the prefactor,
#    and the sharp converse (the pole counter-model)
# ---------------------------------------------------------------------------


@theorem
def the_exact_kepler_change_of_variable_cancels_the_one_minus_e_squared_powers():
    """Parametrize the outer orbit by its eccentric anomaly E, with R = a(1 - e cos E),
    dt = (1 - e cos E) dE/n and the exact true-anomaly relation W = 1 + e cos psi = (1-e^2)/u
    where u := 1 - e cos E, and dE/d psi = (1-e^2)^(1/2)/W.  Then
    (1-e^2)^3/u^2 * dE/d psi = (1-e^2)^(3/2) W: the (1-e^2) powers cancel exactly and the
    residual factor is (1-e^2)^(3/2) W with a FIXED psi-cycle; there is no u^-2 and no 1/W left.
    Both sides are positive, so the identity is checked squared.  (Written with A := 1-e^2.)"""
    A, u, W = (unknown(v, above=0) for v in ("A", "u", "W"))
    with given(W * u == A, example=[A == 3 / 4, u == 3 / 4, W == 1]):
        return show(A**7 / (u**4 * W**2) == A**3 * W**2)


@theorem
def the_tidal_prefactor_is_p_cubed_with_the_d_cancellation():
    """With n = (2 p^2 D/rho)^(3/2)/K the outer mean motion and 1 - e^2 = 2 q0 D/(rho K),
    (1-e^2)^(3/2)/n = q0^(3/2)/(p^3 sqrt(K)): a d-free scalar times p^(-3).  The D cancels, so
    the D-parametrisation of the band (D = d j g) carries no residual power.  Squared form:
    (1-e^2)^3/n^2 = q0^3/(p^6 K)."""
    p, D, rho, K, q0 = (unknown(v, above=0) for v in ("p", "D", "rho", "K", "q0"))
    Ae, n2 = (unknown(v) for v in ("Ae", "n2"))
    with given(
        Ae == 2 * q0 * D / (rho * K),
        n2 == (2 * p**2 * D / rho) ** 3 / K**2,
        example=[p == 1 / 2, q0 == 1, D == 1, rho == 1, K == 1, Ae == 2, n2 == 1 / 8],
    ):
        return show(Ae**3 / n2 == q0**3 / (p**6 * K))


@theorem
def the_reduced_integrand_is_bounded_at_weight_three():
    """U = p^6 xi^3 u3 = p^6 (W/q0)^3 u3 (U-A) and dtime/d psi = q0^(3/2)/(sqrt(K) p^3 W^2)
    (EXACT-CHI).  Then the fixed-cycle integrand is U dtime/d psi = p^3 u3 W/(q0^(3/2) sqrt(K)):
    ONE power of W times a bounded C^9 coefficient, so it VANISHES at the apocentre W = 0 and
    has a bounded (t,z)-derivative.  No 1/W is formed; the limits are fixed."""
    W, q0, p, K = (unknown(v, above=0) for v in ("W", "q0", "p", "K"))
    u3, Ired, U = (unknown(v) for v in ("u3", "Ired", "U"))
    with given(
        p**6 * (W / q0) ** 3 * u3 == U,
        Ired == U * (q0 * sqrt(q0)) / (sqrt(K) * p**3 * W**2),
        example=[W == 1, q0 == 1, p == 1, K == 1, u3 == 1, U == 1, Ired == 1],
    ):
        return show(Ired == p**3 * u3 * W / (q0 * sqrt(q0)) / sqrt(K))


@theorem
def a_weight_one_correction_makes_the_time_integrand_a_pole():
    """The converse for the TIME, and the exact pivot.  If the tidal coefficient were at weight
    xi^1, U = p^6 (W/q0) u1, the fixed-cycle integrand is U dtime/d psi = p^3 u1 sqrt(q0)/(sqrt(K)
    W): a single 1/W.  Its psi-cycle integral is the exact 2 pi (1-e^2)^(-1/2) = Theta(d^(-1/2))
    (W is O(d) at the apocentre, on a sqrt(d)-wide band), which is unbounded as d -> 0, so s is
    unbounded and a d-free C^9 bound FAILS.  So the
    no-1/W property is exactly the coefficient's xi-weight; W^3 * W^(-2) = W alone does not give
    it.  (The INCREMENT integrand below is the binding one.)"""
    W, q0, p, K = (unknown(v, above=0) for v in ("W", "q0", "p", "K"))
    u1, Ired, U = (unknown(v) for v in ("u1", "Ired", "U"))
    with given(
        p**6 * (W / q0) * u1 == U,
        Ired == U * (q0 * sqrt(q0)) / (sqrt(K) * p**3 * W**2),
        example=[W == 1, q0 == 1, p == 1, K == 1, u1 == 1, U == 1, Ired == 1],
    ):
        return show(Ired == p**3 * u1 * sqrt(q0) / (sqrt(K) * W))


@theorem
def the_increment_integrand_is_bounded_at_weight_three():
    """The INCREMENT integrand is the binding one.  Delta lambda = T/I^3 + delta lambda with
    delta lambda = int (dU/dI) dtime; the dominant part of dU/dI is p^4 xi^(k-1) (the I-derivative
    of the slow data costs p^(-2), the xi-part gives xi^(k-1)).  At weight k = 3 (U-A),
    (dU/dI) dtime/d psi = p u3/(sqrt(K) sqrt(q0)): bounded, W^0, no pole.  So U-A makes BOTH the
    time and the increment regular."""
    W, q0, p, K = (unknown(v, above=0) for v in ("W", "q0", "p", "K"))
    u3, dUdI, Jred = (unknown(v) for v in ("u3", "dUdI", "Jred"))
    with given(
        dUdI == p**4 * (W / q0) ** 2 * u3,
        Jred == dUdI * (q0 * sqrt(q0)) / (sqrt(K) * p**3 * W**2),
        example=[W == 1, q0 == 1, p == 1, K == 1, u3 == 1, dUdI == 1, Jred == 1],
    ):
        return show(Jred == p * u3 / (sqrt(K) * sqrt(q0)))


@theorem
def a_weight_two_correction_poles_the_increment():
    """The binding failure mode.  At weight k = 2, U = p^6 xi^2 u2, the TIME integrand is bounded
    (one power k-2 = 0 of W) but the INCREMENT integrand is (dU/dI) dtime/d psi =
    p u2 sqrt(q0)/(sqrt(K) W): a single 1/W, whose psi-cycle integral 2 pi (1-e^2)^(-1/2) =
    Theta(d^(-1/2)) is unbounded.  So the threshold for HJ-REG (which needs BOTH T and Delta lambda
    regular) is the weight k >= 3, i.e.
    exactly U-A; a weight-2 correction is a positive power of xi yet still breaks the premise."""
    W, q0, p, K = (unknown(v, above=0) for v in ("W", "q0", "p", "K"))
    u2, dUdI, Jred = (unknown(v) for v in ("u2", "dUdI", "Jred"))
    with given(
        dUdI == p**4 * (W / q0) * u2,
        Jred == dUdI * (q0 * sqrt(q0)) / (sqrt(K) * p**3 * W**2),
        example=[W == 1, q0 == 1, p == 1, K == 1, u2 == 1, dUdI == 1, Jred == 1],
    ):
        return show(Jred == p * u2 * sqrt(q0) / (sqrt(K) * W))


@theorem
def the_reduced_action_keeps_the_d_free_c9_bound():
    """With U-A the integrand W u(W/q0) is C^9 in (t,z) with d-free bounds (u is C^9 by U-A;
    W = 1 + e cos psi, |W| <= 2, and d_t W = (d_t e) cos psi with d_t e = O(1) by ROOT/N185-3,
    cos psi fixed).  The limits of the psi-cycle are fixed by the orbit (its own periapsis/
    apocentre cycle), so integrating over psi costs no (t,z)-derivative and s is C^9 d-free.
    A j-derivative is d times a t-derivative with d <= 1, so the whole count is unchanged."""
    W, u, C, dtW, dte, cpsi = (unknown(v) for v in ("W", "u", "C", "dtW", "dte", "cpsi"))
    with given(
        W <= 2,
        W >= 0,
        u <= C,
        u >= -C,
        dtW == dte * cpsi,
        dte <= C,
        dte >= -C,
        cpsi <= 1,
        cpsi >= -1,
        example=[W == 1, u == 1, C == 1, dtW == 1, dte == 1, cpsi == 1],
    ):
        return show(dtW <= C) and show(dtW >= -C)


# ---------------------------------------------------------------------------
# 4. The precise obstruction: the identity is chart-blind
# ---------------------------------------------------------------------------


@theorem
def the_identity_is_the_same_scalar_read_in_either_chart():
    """sigma is a scalar of the F-free orbit; the centred chart evaluates it at t and the
    physical chart at t_B = D_B, with the exact shift D_B - D(t) = p^4 Theta (note 185 (2)).
    Reading sigma at t_B instead of t is a composition with that shift, and the twist responds
    through D^(-3/2), i.e. through the factor (1 + x)^(3/2) with x = p^4 Theta / D.  So the SAME
    identity T = d sigma/d eps, Delta lambda = -d sigma/dI holds with the SAME sigma in both
    charts: it constrains neither an O(p^4) nor an O(p^4/d) bound.  x carries the whole
    difference: x d = p^4 Theta/(j g), so x = (p^4/d) Theta/(j g) is comparable to p^4/d."""
    D, d, j, g = (unknown(v, above=0) for v in ("D", "d", "j", "g"))
    x, P4T = (unknown(v) for v in ("x", "P4T"))
    with given(
        x == P4T / D,
        d * j * g == D,
        example=[x == 1, P4T == 2, D == 2, d == 1, j == 2, g == 1],
    ):
        return show(x * d == P4T / (j * g))


@theorem
def the_chart_ratio_is_squeezed_so_both_forms_are_consequences_of_the_identity():
    """For x = p^4 Theta/D >= 0 the twist ratio obeys
    1 + (3/2) x <= (1+x)^(3/2) <= 1 + (3/2) x + (3/8) x^2.  With x ~ p^4/d the LOWER bound is the
    attained physical-chart O(p^4/d) and the centred O(p^4) is the x -> 0 limit; both bound the
    same identity.  Checked squared (both sides positive for x >= 0)."""
    x = unknown("x", above=0)
    with given(example=[x == 1 / 4]):
        return show((1 + x) ** 3 >= (1 + 3 * x / 2) ** 2) and show(
            (1 + x) ** 3 <= (1 + 3 * x / 2 + 3 * x**2 / 8) ** 2
        )


@theorem
def the_p2d_term_is_the_reference_scalar_not_a_correction():
    """Against Omega_0(t) = K (rho/(2t))^(3/2) the exact prefactor is P(D(t)) = c(t) Omega_0(t)
    with c(t) = I_inf^(3/2)(1 + p^2 t/(2 I_inf))^(-3/2), whose j-log-derivative is at most
    (3/4) p^2 d / I_inf.  That is the whole of the round-2 'O(p^4 + p^2 d)': it is the
    j-derivative of a REFERENCE scalar, not a correction to the twist."""
    Iinf, p, d, B = (unknown(v, above=0) for v in ("Iinf", "p", "d", "B"))
    dlogc, Binv = (unknown(v) for v in ("dlogc", "Binv"))
    with given(
        Binv * B == 1,
        dlogc == -(3 / 4) * d * p**2 * Binv / Iinf,
        example=[Iinf == 1, p == 1 / 2, d == 1, B == 2, dlogc == -3 / 32, Binv == 1 / 2],
    ):
        return show(dlogc * Iinf == -(3 / 4) * p**2 * d * Binv)


@theorem
def a_j_derivative_is_d_times_a_t_derivative_and_at_most_as_large():
    """t = d j with 0 < d <= 1.  A k-th j-derivative is d^k times the k-th t-derivative, and
    d^k <= 1 for every order k >= 1.  So a d-free C^9(t,z) bound on the tidal remainder Wred is
    a d-free C^9(j,z) bound; the transfer T - T_K = Wred_eps, Delta lambda - Delta lambda_K =
    -Wred_I is d-free.  Orders 1 to 9."""
    d = unknown("d")
    with given(d > 0, d <= 1, example=[d == 1]):
        ok = show(d <= 1)
        for k in range(2, 10):
            ok = ok and show(d**k <= d)
        return ok


# ---------------------------------------------------------------------------
# 5. Two explicit nondegenerate models: sigma is the OUTER action, both first
#    variations hold exactly
# ---------------------------------------------------------------------------


@theorem
def the_outer_kepler_two_angle_model_makes_sigma_the_outer_kepler_action():
    """The physical outer law: h2 = -1/(2 I2^2).  Over one outer revolution the circuit action
    is W = I1 D + tp I2, D = Delta lambda, and sigma := W - I1 D = tp I2, the OUTER KEPLER
    action.  The exact object factored out is the whole inner factor I1 D."""
    I1, D, I2, tp, W, s = (unknown(v) for v in ("I1", "D", "I2", "tp", "W", "s"))
    with given(
        I1 * D + tp * I2 == W,
        s == W - I1 * D,
        example=[I1 == 2, D == 3, I2 == 5, tp == 6, W == 36, s == 30],
    ):
        return show(s == tp * I2)


@theorem
def the_outer_kepler_two_angle_model_energy_variation_gives_the_return_time():
    """Same model.  E = -1/(2 I1^2) - 1/(2 I2^2); at fixed I1, dE = I2^(-3) dI2.  d sigma =
    tp dI2 = tp I2^3 dE, so d sigma = T dE with T = tp I2^3, the exact outer Kepler period.
    No 1/W, no divided root."""
    I2, tp = (unknown(v, above=0) for v in ("I2", "tp"))
    dI2, dsigma, dE, T = (unknown(v) for v in ("dI2", "dsigma", "dE", "T"))
    with given(
        tp * I2**3 == T,
        dsigma == tp * dI2,
        dE == I2 ** (-3) * dI2,
        example=[I2 == 3, tp == 6, dI2 == 1, dsigma == 6, dE == 1 / 27, T == 162],
    ):
        return show(dsigma == T * dE)


@theorem
def the_outer_kepler_two_angle_model_inner_action_variation_gives_minus_the_increment():
    """Same model.  At fixed energy (I2^(-3) dI2 = -I1^(-3) dI1) the action variation
    d sigma = tp dI2 = -(tp I2^3/I1^3) dI1 = -D dI1, with D = Delta lambda = tp I2^3/I1^3.
    Minus the longitude increment is the I1-variation of sigma."""
    I1, I2, tp = (unknown(v, above=0) for v in ("I1", "I2", "tp"))
    D, dI1, dI2, dsigma = (unknown(v) for v in ("D", "dI1", "dI2", "dsigma"))
    with given(
        tp * I2**3 / I1**3 == D,
        dsigma == tp * dI2,
        I2 ** (-3) * dI2 == -(I1 ** (-3)) * dI1,
        example=[I1 == 2, I2 == 3, tp == 6, D == 81 / 4, dI1 == 8, dI2 == -27, dsigma == -162],
    ):
        return show(dsigma == -D * dI1)


@theorem
def the_two_angle_model_makes_the_reduced_action_the_outer_action():
    """Independent check with a different outer law: h2 = b I2^2/2 (harmonic).  Over one outer
    revolution W = I1 D + J2 and sigma := W - I1 D = J2, the outer ACTION."""
    I1, D, J2, W, s = (unknown(v) for v in ("I1", "D", "J2", "W", "s"))
    with given(
        W == I1 * D + J2,
        s == W - I1 * D,
        example=[I1 == 2, D == 3, J2 == 5, W == 11, s == 5],
    ):
        return show(s == J2)


@theorem
def the_two_angle_model_both_first_variations():
    """h1 = a I1^2/2, h2 = b I2^2/2, E = h1 + h2, frequencies w1 = a I1, w2 = b I2.  One outer
    revolution: T = tp/(b I2), D = tp a I1/(b I2), W = I1 D + tp I2, sigma = tp I2.  Both first
    variations: at fixed I1, d sigma = tp dI2 = T dE (dE = b I2 dI2); at fixed E
    (b I2 dI2 = -a I1 dI1), d sigma = tp dI2 = -D dI1."""
    a, b, I1, I2, tp = (unknown(v, above=0) for v in ("a", "b", "I1", "I2", "tp"))
    D, T, dI1, dI2, dsigma, dE = (unknown(v) for v in ("D", "T", "dI1", "dI2", "dsigma", "dE"))
    with given(
        tp / (b * I2) == T,
        tp * a * I1 / (b * I2) == D,
        dsigma == tp * dI2,
        dE == b * I2 * dI2,
        b * I2 * dI2 == -a * I1 * dI1,
        example=[
            a == 2,
            b == 3,
            I1 == 1,
            I2 == 2,
            tp == 6,
            D == 2,
            T == 1,
            dI1 == 6,
            dI2 == -2,
            dsigma == -12,
            dE == -12,
        ],
    ):
        return show(dsigma == T * dE) and show(dsigma == -D * dI1)


# ---------------------------------------------------------------------------
# 6. The corrected transfer: HJ-REG => the relative errors, d-free C^8
# ---------------------------------------------------------------------------


@theorem
def the_tidal_remainder_energy_variation_gives_the_relative_return_time():
    """Wred = p^3 s, s C^9 d-free, so Wred_t = p^3 s_t with s_t = O(1) d-free.  The eps-variation
    at fixed inner action is Wred_eps = -(rho I_inf^3/p^2) Wred_t = -rho I_inf^3 p s_t (t = (I -
    I_inf)/p^2, dI_inf/d eps = rho I_inf^3 at fixed I).  With T_K = Om p^(-3),
    R := (T - T_K)/T_K = Wred_eps/T_K = -rho I_inf^3 p^4 s_t / Om = O(p^4 d^(3/2)) <= O(p^4),
    d-free: exactly (CS1).  The ABSOLUTE error is O(p), the d-singularity of T lives in T_K."""
    Iinf, s_t, WredE, R, rho = (unknown(v) for v in ("Iinf", "s_t", "WredE", "R", "rho"))
    p, Omega, TK = (unknown(v, above=0) for v in ("p", "Omega", "TK"))
    with given(
        WredE == -(rho * Iinf**3 / p**2) * (p**3 * s_t),
        p ** (-3) * Omega == TK,
        WredE / TK == R,
        example=[
            Iinf == 1,
            p == 1 / 2,
            s_t == 1,
            rho == 2,
            Omega == 8,
            WredE == -1,
            TK == 64,
            R == -1 / 64,
        ],
    ):
        return show(WredE == -(rho * Iinf**3) * p * s_t) and show(
            -(rho * Iinf**3) * p**4 * s_t / Omega == R
        )


@theorem
def the_tidal_remainder_action_variation_gives_the_relative_increment():
    """Delta lambda = -sigma_I = -PhiK_I - Wred_I.  At fixed energy PhiK_I = -T_K/(rho I^3), so
    Delta lambda = Delta lambda_K - Wred_I with Delta lambda_K := T_K/(rho I^3); and
    Wred_I = (1/p^2) Wred_t = p s_t = O(p) d-free.  Hence the relative increment error
    -Wred_I/(T_K/(rho I^3)) = -rho I^3 p^4 s_t/Om = O(p^4): (CS1')."""
    s_t, Wred_I, Rel = (unknown(v) for v in ("s_t", "WredI", "Rel"))
    p, Omega, TK = (unknown(v, above=0) for v in ("p", "Omega", "TK"))
    Iact = unknown("I", above=0)
    rho = unknown("rho", above=0)
    with given(
        Wred_I == (p ** (-2)) * (p**3 * s_t),
        p ** (-3) * Omega == TK,
        Rel == -(Wred_I) / (TK / (rho * Iact**3)),
        example=[
            Iact == 2,
            p == 1 / 2,
            s_t == 1,
            Omega == 8,
            Wred_I == 1 / 2,
            TK == 64,
            Rel == -1 / 8,
            rho == 2,
        ],
    ):
        return show(Wred_I == p * s_t) and show(Rel == -(rho * Iact**3) * p**4 * s_t / Omega)


# ---------------------------------------------------------------------------
# Joins of the remaining steps
# ---------------------------------------------------------------------------


@theorem
def joins_of_the_remaining_steps():
    """Steps not shown by the program, named so --sorries lists them.  All are reads of the
    tree's hand notes; HJ-EXIST and HJ-REG are no longer among them (both are theorems in the
    .md given these)."""
    return (
        sorry(
            "CYC (read): note 185 (1) and note 183 (1): with F omitted the averaged Hamiltonian "
            "and the Liouville one-form are invariant under lambda -> lambda + const.  Hence I "
            "is conserved, I_0 = I_1 = I on the orbit, and W depends on lambda_0, lambda_1 only "
            "through Delta lambda = lambda_1 - lambda_0, so the lambda part of dW is I d(Delta "
            "lambda)"
        )
        and sorry(
            "TRANSVERSE (read): note 185 section 3: the section theta = theta_s is transverse to "
            "the outer flow near the return graph, dpsi/dchi in [1/2, 3/2] (the apsidal fold of "
            "one position-space revolution is repaired in Delaunay variables; h41 (B)).  With "
            "it, HJ-EXIST (existence and smoothness of the two-point characteristic function on "
            "the fixed tube) is a theorem, not a further read"
        )
        and sorry(
            "U-A (read): note 185 (1), note 52 sections 1-4: U = -<Psi> + O(p^12 xi^3) = "
            "p^6 xi^3 u, u analytic in xi = W/q0 on a fixed tube and jointly C^9 in (psi, t, z) "
            "along the orbit with bounds free of p and d; U has no inner longitude.  This "
            "weight-3 seed is the pivot the .md locates HJ-REG in: at weight 1 the same integrand "
            "carries a 1/W and the premise fails"
        )
        and sorry(
            "ROOT (read): note 185 (3)-(4): e^2 = e0^2 - 2 p^4 W^3 u/(rho K q0^2) defines a "
            "smooth root e = e0 + p^4 W^3 g with g C^9-bounded, free of p and d, through W = 0"
        )
        and sorry(
            "N185-3 (read): note 185 section 3: the slow state at fixed psi is C^9 in (t, z) with "
            "p- and d-free bounds through xi = 0; the apsidal advance per circuit is O(p^4) with "
            "C^8 bounds"
        )
        and sorry(
            "EXACT-CHI (read): note 185 section 3: d chi/dtime = sqrt(K q0) p^3 xi^2 and "
            "d psi/d chi = 1 + O(p^4), i.e. dtime/d psi = q0^(3/2)/(sqrt(K) p^3 W^2).  Exact "
            "kinematics of the outer clock"
        )
    )


# Prints, on
#   uv run chemlean three_bodies/leaves/h4-k3-twist-first-variation-boundary.chem.py
#
#     not finished (N theorems; resting 1 on sorry, N-1 on assumptions)
#
# and `--sorries` lists exactly CYC, TRANSVERSE, U-A, ROOT, N185-3, EXACT-CHI.
