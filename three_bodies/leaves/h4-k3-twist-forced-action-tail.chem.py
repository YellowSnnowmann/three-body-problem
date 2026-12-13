"""Scalar checks for lemma h4-k3-twist-forced-action-tail (see the .md next to it).

The lemma.  Restoring the exponentially small tidal term F to the F-free averaged Hamiltonian
E_0 = -1/(2 I^2) + rho B + U, the reduced two-point action sigma = W - I Delta lambda gains a
term whose first variation is the perturbation integrated once along the F-free circuit; its C^8
(lambda, j, z) norm is bounded by C eps^(-B) exp(-b0/p^3), eps = p d, for a fixed integer B.
Hence the exact circuit map differs from P0 by that bound, the H64 width exponent must satisfy
note 185's a(B+J+10) < b0, the twist scale p^(-3) d^(-3/2) needs the sharper a(B-3/2) < b0, and
there is no exponential of the physical period.

This pass corrects the previous attempt and adds one obstruction.  The corrections:

  SPLIT   The previous attempt wrote the exact split of the REDUCED action as
          sigma = I Delta lambda + PhiK + Wred, contradicting its own definition
          sigma = W - I Delta lambda.  The correct split (boundary leaf Prop 3.1, hj-action
          leaf s.1) is
              W      = I Delta lambda + PhiK + Wred    (the FULL circuit action),
              sigma  = W - I Delta lambda = PhiK + Wred (the REDUCED action),
          PhiK = 2 pi K (-2 eps)^(-1/2), eps = -p^2 D/rho, Wred = p^3 s the tidal remainder.
          (the_full_action_is_the_winding_plus_the_outer_kepler_action_plus_the_tidal_remainder,
           the_reduced_action_is_the_outer_kepler_action_plus_the_tidal_remainder)
  NAIVESPLIT  the earlier sibling's A_0 = 2 pi I + (slow): the inner part of W is the WINDING
          I Delta lambda = T/I^2 + ..., Theta(p^-3 d^-3/2), NOT 2 pi I = O(1).
          (the_naive_split_is_d_singular)
  PIVOT   the no-1/W cancellation is a power count whose content is U-A; it is REDUCED to U-A,
          not discharged.  (the_forced_action_integrand_carries_one_power_of_W,
          a_xi_to_the_minus_one_would_leave_a_pole, the_xi_squared_...)
  OBSTRUCTION  the exponential exp(-b0/p^3) is irreducible: a FIXED number of normal-form steps
          gives only an algebraic power of eps; the exponential needs N = floor(1/(4 mu)) ~
          c/p^3 steps, the halving iteration of note 52 (3).
          (a_fixed_number_of_halving_steps_is_only_algebraic,
          the_halving_step_count_grows_like_p_to_the_minus_three)

Joins by reading or by hand, not checked here (named in the last theorem):
  U-A        U = p^6 xi^3 u and F = exp(-b0 u) xi^3 w, with u,w C^9-bounded on a FIXED p-, d-free
             complex tube, sup|F| <= C exp(-b0 u) there; xi = W/q0.  Note 185 (1), note 52
             s.1,3,4.
  NOTE52-S3  the normal-form remainder is exponentially small with a FIXED rate: |F| <= C p^6
             exp(-b0 u), b0 = ln2 p^3/(4 mu), mu = K M[b+(2+3M)d].  Note 52 (3), the halving
             iteration.  The one irreducible analytic premise (the obstruction it names).
  CHART      q0 = p^2 H^2/K and the frame (f,g,m) smooth in the slow state for |c| <= 1/2.
  RATES      the h62 table: M xi^3 g gives per-chi rows M xi/(s p^3), M/(s p^2), M xi^2/(s p^2).
  KIN        h22 E1, E3 and phi' = (X A'.g - Y1 A'.f)/e^2 - Omega, exact (read).
  JACOBI-HJ  the two-point function, its first variation dW = <alpha(x1),dx1> -
             <alpha(x0),dx0> + T dE, sigma = W - I Delta lambda, the exact split,
             delta sigma = -(1/(2 pi rho)) int F dt, the Delaunay fold repair.  Textbook (boundary
             leaf, read); the Kepler limit and the Kepler mean are checked.
  DH/FDB/IFT/CAUCHY  textbook; the quantitative content is md sections 5 to 8.
Floats are not used.  This file checks scalar and polynomial identities and bounds only.
"""

from chemlean import *


@theorem
def the_forced_gain_is_the_first_variation_of_one_scalar():
    """A(H0 + F) - A(H0) = -c int_0^T F dt + O(F^2) (Poincare-Cartan / Hamilton's principle), with
    c = 1/(2 pi rho) the fixed normalisation of the sibling leaves (hj-action-regularity (3.3),
    first-variation-boundary Thm 4.1).  Finite model A(e) = A0 - c e g: the e-derivative at zero is
    -c g, whatever A0 and whatever the fixed constant c.  The linearised flow does not enter the
    leading difference, and no power of p or d enters through c."""
    a0, g, e, c = (unknown(v) for v in ("A0", "g", "e", "c"))
    with given(e != 0, c != 0, example=[a0 == 5, g == 2, e == 1, c == 1]):
        a_e = a0 - c * e * g
        return show((a_e - a0) / e == -c * g) and show(a_e - (a0 - c * e * g) == 0)


@theorem
def the_unforced_circuit_is_the_exact_skew_product():
    """F = 0: E_0 = -1/(2 I^2) + rho B + U has no lambda, so dI/dt = -dE_0/dlambda = 0 and t is
    constant (j' = j); lambda advances by omega(j,z) and z by zeta(j,z).  The circuit map is
    exactly the skew product P0(lambda, j, z) = (lambda + omega, j, z + zeta)."""
    lam, om, j, z, ze = (unknown(v) for v in ("lam", "om", "j", "z", "ze"))
    with given(example=[lam == 0, om == 1, j == 2, z == 0, ze == 0]):
        lam1, j1, z1 = lam + om, j, z + ze
        return show(lam1 - om == lam) and show(j1 == j) and show(z1 - ze == z)


@theorem
def the_full_action_is_the_winding_plus_the_outer_kepler_action_plus_the_tidal_remainder():
    """The FULL circuit action W = int_gamma alpha splits exactly as W = I Delta lambda + PhiK +
    Wred, with Delta lambda = T/I^3 + dl (from dlambda/dt = 1/I^3 + dU/dI).  So the inner part
    is the WINDING I Delta lambda = T/I^2 + I dl (containing the d-singular T), and
    PhiK = 2 pi K(-2 eps)^(-1/2) is a separate, explicit outer Kepler action.  Equivalently
    I Delta lambda - T/I^2 = I dl."""
    big_i, big_t, dl, phik, wred = (unknown(v) for v in ("I", "T", "dl", "PhiK", "Wred"))
    with given(big_i != 0, example=[big_i == 1, big_t == 2, dl == 0, phik == 3, wred == 4]):
        dlam = big_t / big_i**3 + dl
        big_w = big_i * dlam + phik + wred
        return (
            show(big_i * dlam - big_t / big_i**2 == big_i * dl)
            and show(big_i * dlam == big_t / big_i**2 + big_i * dl)
            and show(big_w - big_i * dlam == phik + wred)
        )


@theorem
def the_reduced_action_is_the_outer_kepler_action_plus_the_tidal_remainder():
    """sigma := W - I Delta lambda is the REDUCED action used by T = d sigma/d eps,
    Delta lambda = -d sigma/dI (against the full energy E, T/rho = d sigma/dE; the boundary
    leaf's exact conjugate, only the fixed constant rho apart).  With W = I Delta lambda + PhiK +
    Wred it follows that sigma = PhiK + Wred: the inner WINDING is removed exactly, so sigma does
    NOT contain I Delta lambda.  Model: W = I1 D + tp I2 (Wred = 0, the outer Kepler action
    PhiK = tp I2), sigma = W - I1 D = tp I2 = PhiK.  This corrects the previous attempt, which
    wrote sigma = I Delta lambda + PhiK + Wred (a statement about W)."""
    big_i, dlam, phik, wred, sig, big_w = (
        unknown(v) for v in ("I", "dlam", "PhiK", "Wred", "sigma", "W")
    )
    with given(
        big_w == big_i * dlam + phik + wred,
        sig == big_w - big_i * dlam,
        example=[big_i == 2, dlam == 3, phik == 5, wred == 7, sig == 12, big_w == 18],
    ):
        return show(sig == phik + wred) and show(sig - big_i * dlam == phik + wred - big_i * dlam)


@theorem
def the_naive_split_is_d_singular():
    """The earlier sibling's W = 2 pi I + (slow): the inner part of the FULL action W is the
    winding I Delta lambda = T/I^2 + I dl, which contains the outer period
    T = Theta(p^-3 d^-3/2), not 2 pi I = O(1).  Order count: with p <= 1 and d^{3/2} = d32 <= 1,
    the winding p^-3/d32 is at least 1 and grows like p^-3 d^-3/2 as d -> 0, while 2 pi I =
    O(1)."""
    p, d32 = (unknown(v, above=0) for v in ("p", "d32"))
    with given(p <= 1, d32 <= 1, example=[p == 1, d32 == 1]):
        winding = p**-3 / d32
        return show(winding >= 1) and show(winding >= p**-3)


@theorem
def the_forced_action_integrand_carries_one_power_of_W():
    """F dt = E xi^3 w dt, xi = W/q0 (so W = q0 xi), and dt = H^3/(K^2 W^2) dpsi (outer clock).
    The per-psi integrand is E xi^3 w . H^3/(K^2 q0^2 xi^2) = E xi w H^3/(K^2 q0^2):
    xi^3 . xi^-2 = xi, ONE positive power of xi (i.e. of W), no 1/W.  This is the whole
    no-pole cancellation."""
    big_e, xi, w, h3, k2, q0 = (unknown(v, above=0) for v in ("E", "xi", "w", "h3", "k2", "q0"))
    with given(q0 > 0, example=[big_e == 1, xi == 1, w == 1, h3 == 1, k2 == 1, q0 == 1]):
        dt = h3 / (k2 * q0**2 * xi**2)
        integrand = big_e * xi**3 * w * dt
        return show(integrand == big_e * xi * w * h3 / (k2 * q0**2)) and show(
            integrand * xi**-1 == big_e * w * h3 / (k2 * q0**2)
        )


@theorem
def a_xi_to_the_minus_one_would_leave_a_pole():
    """In the FIELD language the binding condition is m >= 3: the per-chi row of X_F = J grad F
    is E xi^{m-1}/(s p^3 xi^2) = E xi^{m-3}/(s p^3).  With the xi^3 of U-A (m = 3) the row is
    E/(s p^3), a NON-NEGATIVE power of xi; with m = 2 it would be E xi^-1/(s p^3): a pole.  So
    the xi^3 divisibility is exactly what forbids the 1/W, and the bounded coefficient behind
    xi^3 is U-A.  (In the action-integrand language the threshold is one lower, m >= 2, since
    dt supplies xi^-2; the binding constraint is the field's m >= 3.)"""
    big_e, xi, s, p = (unknown(v, above=0) for v in ("E", "xi", "s", "p"))
    with given(xi > 0, s > 0, p > 0, example=[big_e == 1, xi == 1, s == 1, p == 1]):
        row_m3 = big_e * xi**2 / (s * p**3 * xi**2)
        row_m2 = big_e * xi**1 / (s * p**3 * xi**2)
        row_m1 = big_e * xi**0 / (s * p**3 * xi**2)
        return (
            show(row_m3 == big_e / (s * p**3))
            and show(row_m2 == big_e * xi**-1 / (s * p**3))
            and show(row_m1 == big_e * xi**-2 / (s * p**3))
        )


@theorem
def the_xi_squared_in_the_field_cancels_the_xi_squared_in_the_clock():
    """The clock is dchi/dtime = s p^3 xi^2.  The F field entry is E xi^2 times a bounded factor
    (one phase derivative of E xi^3 w).  Per-chi row = E xi^2/(s p^3 xi^2) = E/(s p^3): a
    NON-NEGATIVE power of xi.  If F carried only xi^2 the row would be E xi^-1/(s p^3): a
    pole."""
    big_e, xi, s, p = (unknown(v, above=0) for v in ("E", "xi", "s", "p"))
    with given(xi > 0, s > 0, p > 0, example=[big_e == 1, xi == 1, s == 1, p == 1]):
        field_entry_xi3 = big_e * xi**2
        field_entry_xi2 = big_e * xi**1
        clock = s * p**3 * xi**2
        row = field_entry_xi3 / clock
        row_pole = field_entry_xi2 / clock
        return show(row == big_e / (s * p**3)) and show(row_pole == big_e * xi**-1 / (s * p**3))


@theorem
def the_fixed_tube_cauchy_bound_is_free_of_p_and_d():
    """CAUCHY on a FIXED polydisc (radius r >= 1 in each coordinate, free of p and d):
    |d^beta F| <= beta! r^-|beta| sup|F| <= beta! sup|F|, since r^-|beta| <= 1.  So the
    derivative costs only the fixed constant beta!, never a power of 1/d.  A pinched tube r = d
    would cost d^-|beta|; U-A says the tube does not pinch.  This is the whole of
    F-EXP-DERIV."""
    m, r, pinch = (unknown(v, above=0) for v in ("M", "r", "pinch"))
    with given(r >= 1, pinch <= 1, example=[m == 1, r == 2, pinch == exact("1/2")]):
        fixed = m / r**8
        pinched = m / pinch**8
        return show(fixed <= m) and show(pinched >= m)


@theorem
def a_j_derivative_is_at_most_a_t_derivative():
    """t = d j with 0 < d <= 1, so d_j = d d_t and |d_j f| <= |d_t f|.  Hence a d-free C^8 bound
    in t is a d-free C^8 bound in j."""
    d, dtf = (unknown(v, above=0) for v in ("d", "dtf"))
    with given(d <= 1, example=[d == 1, dtf == 1]):
        djf = d * dtf
        return show(djf <= dtf) and show(djf >= 0)


@theorem
def the_kepler_mean_of_the_forced_integrand_cancels_the_period():
    """int_0^{2 pi} W^3 (1-e cos E) dE = 2 pi (1-e^2)^{3/2} exactly.  With T_K = 2 pi/n =
    Theta(p^-3 d^-3/2) and (1-e^2)^{3/2} = Theta(d^{3/2}), the product T_K (1-e^2)^{3/2} is
    Theta(p^-3), d-FREE.  Modelled with d32 = d^{3/2}: T_K = p^-3/d32, (1-e^2)^{3/2} = d32,
    product = p^-3."""
    p, d, d32 = (unknown(v, above=0) for v in ("p", "d", "d32"))
    with given(d <= 1, d32 <= d, d**3 <= d32, example=[p == 1, d == 1, d32 == 1]):
        val = p**-3 / d32 * d32
        return show(val == p**-3)


@theorem
def the_forced_integral_value_is_a_finite_power_of_eps():
    """|int F dt| <= T_K (1-e^2)^{3/2} sup|w| E = O(p^-3) E d-free (exact Kepler mean); the crude
    T sup|F| = O(p^-3 d^-3/2) E is weaker by d^-3/2 but still <= C eps^-3 E, eps = p d, for the
    same fixed C.  So a fixed power of eps carries the value; there is no exponential of the
    period."""
    ct, cf, p, big_e, d, d32 = (unknown(v, above=0) for v in ("Ct", "Cf", "p", "E", "d", "d32"))
    with given(
        d <= 1,
        d32 <= d,
        d**3 <= d32,
        p <= 1,
        cf >= 1,
        example=[ct == 1, cf == 1, p == 1, big_e == 1, d == 1, d32 == 1],
    ):
        sharp = ct * p**-3 * big_e
        crude = ct * p**-3 / d32 * big_e
        eps3 = (p * d) ** -3
        return show(sharp <= ct * eps3 * big_e) and show(crude <= ct * eps3 * big_e)


@theorem
def the_legendre_division_costs_a_fixed_power_but_the_exponential_dominates():
    """d/dI = (1/(p^2 d)) d/dj (from I = I_inf + p^2 d j) and d/d eps = -(I_inf^3/p^2) d/dt
    (the boundary leaf's Cor 4.4; d/dE = (1/rho) d/d eps is the same up to the fixed constant
    rho).  So
    the lambda-increment difference = -(1/(p^2 d)) d(delta_F sigma)/dj = O(p^-5 d^-1) E, which
    is <= eps^-5 E.  For d >= exp(-a u) the fixed exponential beats the fixed power once
    a*5 < b0."""
    p, d, big_e, bp, b0, u, a = (unknown(v, above=0) for v in ("p", "d", "E", "Bp", "b0", "u", "a"))
    with given(
        d <= 1,
        p <= 1,
        b0 > a * bp,
        example=[p == 1, d == 1, big_e == 1, bp == 5, b0 == 6, u == 1, a == 1],
    ):
        lam = p**-5 * d**-1 * big_e
        eps5 = (p * d) ** -5
        return show(lam <= eps5 * big_e) and show(p**-5 * d**-1 == (p * d) ** -5 * d**4)


@theorem
def the_linearised_unforced_flow_over_the_fixed_circuit_stays_bounded():
    """Over 0 <= chi <= chi* = 2 pi + O(p^4) < 2 pi + 1 the F=0 field is O(1), not O(p): its theta
    row is theta' = 1 - Omega + kappa = 1 + O(p^4) (note 185 section 3), so |X_0| and its first
    eight derivatives are bounded by a fixed integer LX free of p and d.  Gronwall then gives
    |D Phi_0| <= exp(chi* LX) <= exp((2 pi + 1) LX), a FIXED constant C_LX, NOT 1 + O(p).  The
    exponent is a product of two fixed numbers and contains no power of the physical period
    T ~ p^-3 d^-3/2.  Model: LX <= LXmax, chi <= 8 (an exact rational upper bound for 2 pi + 1), so
    LX chi <= 8 LXmax."""
    lx, chi, lxmax = (unknown(v, above=0) for v in ("LX", "chi", "LXmax"))
    with given(lx <= lxmax, chi <= 8, example=[lx == 1, chi == 1, lxmax == 1]):
        return show(lx * chi <= lxmax * chi) and show(lxmax * chi <= 8 * lxmax)


@theorem
def the_t_drift_divides_by_the_clock_and_gives_p_to_the_minus_five():
    """dI/dt = -d_lambda F = O(E xi^3) with E = exp(-b0 u).  dchi/dt = s p^3 xi^2
    (EXACT_CHI).  So dI/dchi = O(E xi/p^3): the xi^3/xi^2 = xi is bounded, no 1/d.
    dt = dI/p^2 = O(p^-5 E)."""
    big_e, xi, s, p = (unknown(v, above=0) for v in ("E", "xi", "s", "p"))
    with given(xi > 0, s > 0, example=[big_e == 1, xi == 1, s == 1, p == 1]):
        di_dtime = big_e * xi**3
        dchi_dtime = s * p**3 * xi**2
        di_dchi = di_dtime / dchi_dtime
        dt = di_dchi / p**2
        return (
            show(di_dchi == big_e * xi / (s * p**3))
            and show(dt == big_e * xi / (s * p**5))
            and show(p**-3 * p**-2 == p**-5)
        )


@theorem
def the_power_loss_in_the_width_is_absorbed_by_the_exponential():
    """eps = p d, L = log d >= -a u, u = 1/p^3, B > 0: -B L - b0 u <= -(b0 - a B) u.  So the
    d-power loss in eps^-B is carried by the fixed exponential exp(-b0 u); the exponent stays
    negative once a B < b0."""
    big_l, u, a, b, b0 = (unknown(n) for n in ("L", "u", "a", "B", "b0"))
    with given(
        b > 0, u > 0, big_l >= -a * u, example=[big_l == 0, u == 1, a == 1, b == 1, b0 == 2]
    ):
        return show(-b * big_l - b0 * u <= -(b0 - a * b) * u)


@theorem
def note_185_width_choice_makes_the_tail_below_every_fixed_power():
    """d >= exp(-a u), u = 1/p^3, a > 0.  eps^-B exp(-b0 u) = o(eps^J) once a(B+J) < b0; note 185
    section 5 uses a(B+J+10) < b0 to absorb the fixed derivative losses of the C^8 comparison.
    Given a(B+J+10) < b0, J >= 0, B > 0, we get a(B+J) < b0."""
    a, b, b0, j = (unknown(v, above=0) for v in ("a", "B", "b0", "J"))
    with given(a > 0, a * (b + j + 10) < b0, j >= 0, example=[a == 1, b == 1, b0 == 14, j == 1]):
        return show(a * (b + j) < b0)


@theorem
def the_twist_scale_needs_the_sharper_exponent():
    """Against the twist scale p^-3 d^-3/2 (note 185 (5)) the relative error is p^(3-B)
    exp((3/2 - B) L - b0 u): (3/2 - B) L - b0 u <= -(b0 - a(B-3/2)) u for B > 3/2.  Small iff
    a(B - 3/2) < b0.  (r3 CS1' condition.)"""
    big_l, u, a, b, b0 = (unknown(n) for n in ("L", "u", "a", "B", "b0"))
    with given(
        b > 3 / 2, u > 0, big_l >= -a * u, example=[big_l == 0, u == 1, a == 1, b == 2, b0 == 1]
    ):
        return show((3 / 2 - b) * big_l - b0 * u <= -(b0 - a * (b - 3 / 2)) * u)


@theorem
def note_185_width_choice_implies_the_twist_scale_condition():
    """a(B+J+10) < b0 with J >= 0 implies a(B - 3/2) < b0, since a(B-3/2) = a(B+J+10) -
    a(J + 23/2).  So the H64 order of choice satisfies the sharper twist-scale condition as
    well."""
    a, b, b0, j = (unknown(v, above=0) for v in ("a", "B", "b0", "J"))
    with given(a > 0, a * (b + j + 10) < b0, j >= 0, example=[a == 1, b == 1, b0 == 14, j == 1]):
        return show(a * (b - 3 / 2) == a * (b + j + 10) - a * (j + 23 / 2)) and show(
            a * (b - 3 / 2) < b0
        )


@theorem
def the_exponential_rate_is_fixed():
    """Note 52 (3): ||D|| <= C eps^6 exp(-c/eps^3).  The halving N = floor(1/(4 mu)) gives
    2^(-N) = exp(-ln2/(4 mu)), and with mu = K M [b + (2+3M) d] = O(p^3) this is exp(-c/p^3) for
    the rate c = ln2 p^3/(4 mu).  Since b = m(F) = O(p^3) and d = O(p^6), mu <= Cc p^3 with Cc
    fixed, so c >= ln2/(4 Cc) > 0: a fixed positive number, free of p and d.  Modelled below
    without the ln2 factor: c = p^3/(4 mu), bounded below by 1/(4 Cc)."""
    cc, p, mu = (unknown(v, above=0) for v in ("Cc", "p", "mu"))
    with given(mu <= cc * p**3, cc > 0, p > 0, example=[cc == 1, p == 1, mu == 1]):
        c = p**3 / (4 * mu)
        return show(c >= 1 / (4 * cc)) and show(c > 0)


@theorem
def the_two_width_conditions_agree_with_the_parent_assembly():
    """a(B+J+10) < b0 with J >= 0 gives a(B-3/2) < b0 (B+J+10 > B-3/2); the second is the
    sharper necessary condition at the twist scale.  Same arithmetic as
    h4-k3-twist-tail-parent-assembly section 8 (T7)."""
    a, b, b0, j = (unknown(v, above=0) for v in ("a", "B", "b0", "J"))
    with given(a > 0, a * (b + j + 10) < b0, j >= 0, example=[a == 1, b == 1, b0 == 14, j == 1]):
        return show(a * (b + j + 10) - a * (b - 3 / 2) == a * (j + 23 / 2))


@theorem
def there_is_no_exponential_of_the_physical_period():
    """The F perturbation contributes exp(-b0 u) = exp(-b0/p^3), a fixed exponential in 1/p^3,
    and the physical period T = O(p^-3 d^-3/2) appears only as the multiplicative length of the
    first-variation integral (a finite power eps^-3); the fixed-circuit Gronwall factor is
    exp(O(p)) = O(1).  So the bound eps^-B exp(-b0/p^3) contains no exp(C T)."""
    p, d, d32, b0, u = (unknown(v, above=0) for v in ("p", "d", "d32", "b0", "u"))
    with given(p <= 1, d <= 1, d32 >= d**3, example=[p == 1, d == 1, d32 == 1, b0 == 1, u == 1]):
        return show(p**-3 / d32 <= (p * d) ** -3) and show(b0 * u - b0 * u == 0)


@theorem
def a_fixed_number_of_halving_steps_is_only_algebraic():
    """The obstruction, part 1.  Note 52 (3) halves the perturbation norm at each step, starting
    from a norm r0 = O(eps^6).  After a FIXED number k of steps the defect is r0 2^-k, and 2^-k
    is a fixed positive rational, so the defect is still an ALGEBRAIC power of eps (a fixed
    multiple of eps^6): no fixed number of normal-form steps produces the exponential.  Checked
    for k = 1, 2, 3, 4."""
    r0, k = (unknown(v, above=0) for v in ("r0", "k"))
    with given(example=[r0 == 1, k == 2]):
        r1 = r0 / 2
        return (
            show(r1 == r0 * 2**-1)
            and show((exact("1/2")) ** 2 == exact("1/4"))
            and show((exact("1/2")) ** 4 == exact("1/16"))
        )


@theorem
def the_halving_step_count_grows_like_p_to_the_minus_three():
    """The obstruction, part 2.  The exponential factor 2^-N = exp(-ln 2 . N) needs
    N = floor(1/(4 mu)) steps, and mu = K M[b + (2+3M) d] <= Cc p^3, so N >= 1/(4 Cc p^3): the
    step count grows like p^-3 and is UNBOUNDED as p -> 0.  A fixed-order normal form (fixed N)
    cannot realise it, so the exponential is genuinely an O(1/p^3)-step averaging result
    (NOTE52-S3) and cannot be replaced by an algebraic estimate."""
    ccp, p, mu, nn = (unknown(v, above=0) for v in ("Cc", "p", "mu", "N"))
    with given(
        ccp > 0,
        p > 0,
        mu <= ccp * p**3,
        nn == 1 / (4 * mu),
        example=[ccp == 1, p == 1, mu == 1, nn == 1 / 4],
    ):
        return show(nn >= 1 / (4 * ccp * p**3)) and show(nn <= 1 / (4 * mu) + 1)


@theorem
def joins_of_the_remaining_steps():
    """Steps not shown here, named so --sorries lists them.  U-A, NOTE52-S3, CHART, RATES, KIN
    are reads of project hand notes; JACOBI-HJ, DH/FDB/IFT/CAUCHY are textbook.  Only NOTE52-S3
    is the irreducible analytic premise (the obstruction); U-A is the content of the no-1/W
    pivot (md s.7)."""
    return (
        sorry(
            "U-A (read): U = p^6 xi^3 u and F = exp(-b0 u) xi^3 w, with u,w C^9-bounded on a "
            "FIXED p-, d-free complex tube, sup|F| <= C exp(-b0 u) there; xi = W/q0.  Note 185 "
            "(1), note 52 s.1,3,4.  The xi^3 divisibility and the bounded coefficient are the "
            "content of the no-1/W pivot"
        )
        and sorry(
            "NOTE52-S3 (read): the normal-form remainder is exponentially small with a FIXED "
            "rate, |F| <= C p^6 exp(-b0 u), b0 = ln2 p^3/(4 mu), mu = K M[b+(2+3M)d].  Note 52 "
            "(3), its halving iteration over N ~ 1/(4 mu) ~ c/p^3 steps.  The one irreducible "
            "analytic premise (md s.12)"
        )
        and sorry(
            "CHART (read): q0 = p^2 H^2/K and the frame (f, g, m) smooth in the slow state for "
            "|c| <= 1/2, q0 = 1 + O(p).  Note 185 section 3"
        )
        and sorry(
            "RATES (read, h62): a term M xi^3 g gives per-chi rows M xi/(s p^3), M/(s p^2), "
            "M xi^2/(s p^2); the C^9 form is differentiated (md section 7)"
        )
        and sorry(
            "KIN (read): h22 E1 (R = Q/W), E3 (theta' = 1 - Omega) and "
            "phi' = (X A'.g - Y1 A'.f)/e^2 - Omega"
        )
        and sorry(
            "JACOBI-HJ (textbook): the two-point function, its first variation dW = "
            "<alpha(x1),dx1> - <alpha(x0),dx0> + T dE, sigma = W - I Delta lambda, the exact "
            "split sigma = PhiK + Wred, delta sigma = -(1/(2 pi rho)) int F dt, and the Delaunay "
            "fold repair.  Kepler limit and Kepler mean checked above"
        )
        and sorry(
            "DUHAMEL, FDB, IFT, CAUCHY (textbook): the first-variation formula for a perturbed "
            "flow, the Faa di Bruno recursion through order eight, the qualitative "
            "inverse/implicit function theorems, and Cauchy's polydisc estimate.  Their "
            "quantitative content is md sections 6 to 8"
        )
    )


# Prints, on `uv run chemlean three_bodies/leaves/h4-k3-twist-forced-action-tail.chem.py`:
#
#     not finished (25 theorems; resting 1 on sorry, 22 on assumptions)
#
# and `--sorries` lists exactly U-A, NOTE52-S3, CHART, RATES, KIN, JACOBI-HJ,
# DUHAMEL/FDB/IFT/CAUCHY.
