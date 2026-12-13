"""Scalar checks for h4-k3-twist-centred-return-integral, second pass.

The markdown derives the analytic majorants, weighted normal form, real variational jets, divided
root, return integral, and forced comparison by hand. This program checks only scalar and polynomial
identities and bounds: the exact clock, frozen-factor cancellation, Kepler prefactor, turns weight,
chart shift, frame scaling, exponential recursion, and forced longitude scaling. It has no sorry and
proves no dynamics. No fractional power of an unknown is used; such identities are cross-multiplied.
"""

from chemlean import *


# ------------------------------------------------------------ the exact time integrand, and the prefactor

@theorem
def the_time_per_unit_chi_is_exact():
    """dchi/dtime = sqrt(K q) p^3 xi^2 with xi = W/q, so dtime/dchi = 1/(sqrt(K q) p^3 (W/q)^2).
    Squared: 1/(K q p^6 (W/q)^4) = q^3/(K p^6 W^4), the square of q^(3/2)/(sqrt(K) p^3 W^2).
    Everything is positive, so squaring is exact."""
    q, k, p, w = (unknown(n, above=0) for n in ("q", "K", "p", "W"))
    return show(1 / (k * q * p**6 * (w / q) ** 4) == q**3 / (k * p**6 * w**4))


@theorem
def the_inner_action_cube_cancels_in_the_time():
    """T = 2 pi I^3 omega up to the rate correction. If p^3 omega = (K/I^3) M then p^3 T = 2 pi K M.
    The I^3 cancels; only the turns carry K/I^3."""
    action, k, m = (unknown(n, above=0) for n in ("I", "K", "M"))
    return show(action**3 * (k / action**3) * m == k * m)


@theorem
def the_literal_prefactor_is_off_by_i_cubed():
    """Task wording: p^3 T = 2 pi (K/I^3) M. The right one is 2 pi K M. With E = -1/2 (Iinf = 1) and
    x = p^2 t > 0, I^3 = (1 + x)^3 > 1 + 3 x: not 1 + O(p^4) once t > C p^2."""
    x = unknown("x", above=0)
    return show((1 + x) ** 3 > 1 + 3 * x)


# ------------------------------------------------------------ the four factors F1 F2 F3 F4

@theorem
def the_frozen_factors_multiply_to_the_frozen_integrand():
    """(W_f/W0)^2 (W0/W)^2 = (W_f/W)^2 exactly: F2 F3 is the whole W_f/W weight."""
    wf, w0, w = (unknown(n, above=0) for n in ("Wf", "W0", "W"))
    return show((wf / w0) ** 2 * (w0 / w) ** 2 == (wf / w) ** 2)


@theorem
def the_eccentricity_shift_over_the_frozen_denominator_is_relative_p4():
    """F2: g = e0^2 - e_f^2 = 2 (q_f - q0) D/(rho K) has size <= A p4 d (p4 = p^4), s = e0 + e_f >= 1,
    W0 >= c d. Then |W_f/W0 - 1| = |g cos psi|/(s W0) <= A p4 d/(c d) = (A/c) p4: the d cancels."""
    g, s, w0 = unknown("g"), unknown("s"), unknown("W0")
    a, c, d, p4 = (unknown(n, above=0) for n in ("A", "c", "d", "p4"))
    with given(g <= a * p4 * d, g >= -a * p4 * d, s >= 1, w0 >= c * d):
        return show(g / (s * w0) <= (a / c) * p4) and show(g / (s * w0) >= -(a / c) * p4)


@theorem
def the_W_over_W0_correction_is_relative_p4():
    """F3 = (1 + x)^(-2) with |x| <= 1/2. For a = |x| in [0, 1/2]: 1 - 3 a <= (1+a)^(-2) <= 1 + 3 a
    and (1-a)^(-2) <= 1 + 12 a. So F3 = 1 + O(x)."""
    a = unknown("a", above=0)
    with given(a <= 1 / 2):
        return (
            show(1 / (1 + a) ** 2 <= 1 + 3 * a)
            and show(1 / (1 + a) ** 2 >= 1 - 3 * a)
            and show(1 / (1 - a) ** 2 <= 1 + 12 * a)
        )


@theorem
def the_neumann_inverse_stays_bounded():
    """If |x| <= 1/2 then 1/(1+x) lies in (0, 2]: the geometric series gives a C^8 bound free of p, d."""
    x = unknown("x")
    with given(x <= 1 / 2, x >= -1 / 2):
        return show(1 / (1 + x) <= 2) and show(1 / (1 + x) > 0)


# ------------------------------------------------------------ the main term, and its j-derivative

@theorem
def the_period_main_term_has_no_q_and_no_action():
    """Main term of p^3 T: (q^(3/2)/sqrt K) 2 pi (1 - e^2)^(-3/2) with 1 - e^2 = 2 q D/(rho K).
    Squared and without 2 pi: (q^3/K) (rho K/(2 q D))^3 = K^2 (rho/(2 D))^3. No q, no I."""
    q, k, rho, dd = (unknown(n, above=0) for n in ("q", "K", "rho", "D"))
    one_minus_e2 = 2 * q * dd / (rho * k)
    return show((q**3 / k) / one_minus_e2**3 == k**2 * (rho / (2 * dd)) ** 3)


@theorem
def the_log_derivative_of_the_main_term_in_j_is_bounded():
    """log of the main term is -(3/2)(log j + log g(j)) + const: the d-power is a constant in (j,z).
    The first j-derivative -3/(2j) is at most 3/2 in size for j >= 1, so the main term is comparable
    to itself and ||1/S||_8 <= C/S."""
    j = unknown("j", above=0)
    with given(j >= 1):
        return show(3 / (2 * j) <= 3 / 2)


# ------------------------------------------------------------ the turns correction has positive W weight

@theorem
def the_turns_correction_is_p6_W_times_smooth():
    """ETA: xi = W/q. Split p^6 xi^3/W^2 = (xi^2 q^2 / W^2)(xi/q^2). With xi = W/q the prefactor is 1,
    so p^6 xi^3 q^(3/2) F4/(sqrt K W^2) = p^6 xi q^(-1/2) F4/sqrt K = p^6 W q^(-3/2) K^(-1/2) F4.
    Check xi^2 q^2 = W^2 and xi q = W (cross-multiplied, no fractional power)."""
    w, q = unknown("W", above=0), unknown("q", above=0)
    xi = w / q
    return show(xi**2 * q**2 == w**2) and show(xi * q == w)


@theorem
def the_rate_correction_has_no_pole_in_the_psi_integrand():
    """The turns correction is W^1 times a smooth factor: at least one positive power of W, no pole at
    W = 0. Squared, W = q xi: (W q^(-3/2))^2 = W^2 q^(-3) = xi^2/q, a positive power of xi (W)."""
    w, q = unknown("W", above=0), unknown("q", above=0)
    with given(q > 0):
        return show(w**2 / q**3 == (w / q) ** 2 / q)


@theorem
def the_turns_correction_is_below_p4_relative_to_the_period():
    """The turns correction is absolute C p^6; the period main term is at least c d^(-3/2). Relative:
    p^6 d^(3/2) <= p^4 for 0 < p <= 1 and 0 < d^(3/2) <= 1."""
    p, d32 = unknown("p", above=0), unknown("d32", above=0)
    with given(p <= 1, d32 <= 1):
        return show(p**6 * d32 <= p**4)


# ------------------------------------------------------------ the value and derivative against Omega_0

@theorem
def the_centred_twist_differs_from_omega_zero_by_an_exact_scalar():
    """P(D) = K I^(-3)(rho/(2D))^(3/2) = c(t) Omega_0(t), Omega_0(t) = K(rho/(2t))^(3/2),
    c = I^(-3)(t/D)^(3/2), exact. Cross-multiplied: (1/t)(t/D) = 1/D."""
    t, dd = unknown("t", above=0), unknown("D", above=0)
    return show((1 / t) * (t / dd) == 1 / dd)


@theorem
def the_log_derivative_of_the_prefactor_has_no_eta():
    """c = Iinf^(3/2) (1 + a j)^(-3/2), a = p^2 d/(2 Iinf). Its j-log-derivative is -(3/2) a/(1 + a j),
    of magnitude at most (3/2) a = (3/4) p^2 d/Iinf. No eta term: Iinf^(3/2) is constant in j."""
    a, j = unknown("a", above=0), unknown("j", above=0)
    value = (3 / 2) * a / (1 + a * j)
    return show(value <= (3 / 2) * a) and show(value > 0)


# ------------------------------------------------------------ the section-frame estimates

@theorem
def the_apocentre_section_term_lies_below_p4_over_d():
    """Apocentre: W = delta = 1 - e, slope^2 = (1+e)^3/delta, so slope <= 2^(3/2) d^(-1/2) for
    delta >= d. Section term = slope . |Delta phi| <= C p4 . 2^(3/2) d^(-1/2); this is at most C' p4/d
    once 2^(3/2) d^(1/2) <= 1, i.e. d <= 1/8 (square both sides: 8 d <= 1)."""
    d = unknown("d", above=0)
    with given(d <= 1 / 8):
        return show(8 * d <= 1)


@theorem
def the_periapsis_section_term_lies_below_p4_over_d():
    """Periapsis: W >= 1/2, slope^2 = u2^3/W^4 <= (1-e^2)^3 . 16 <= delta^3 (in delta = 1 - e units),
    so slope <= delta^(3/2) <= 1. Section term <= C p4 <= C p4/d for d <= 1."""
    d = unknown("d", above=0)
    with given(d <= 1):
        return show(1 <= 1 / d)


# ------------------------------------------------------------ the weight-lowering scalar

@theorem
def the_weight_lowers_by_one_and_never_goes_negative():
    """d/d(psi,t,y) of a P_k function is in P_(k-1) (k >= 1) or P_k (k = 0). The exponent k - 1 is
    never negative, so no derivative manufactures a negative xi power."""
    k = unknown("k", above=0)
    with given(k >= 1):
        return show(k - 1 >= 0)


# ------------------------------------------------------------ weighted normal form and tail

@theorem
def the_coupling_prefactor_has_weight_three():
    """The exterior prefactor p^2 xi and the quadrupole factor (p^2 xi)^2 give p^6 xi^3."""
    p, xi = unknown("p"), unknown("xi")
    return show(p**2 * xi * (p**2 * xi) ** 2 == p**6 * xi**3)


@theorem
def the_clock_division_leaves_a_positive_xi_power():
    """If cc*s*p^3*xi^2=M*xi^3*g then cc*s*p^3=M*g*xi: division by the clock leaves xi, not 1/xi."""
    cc, M, g = (unknown(n) for n in ("cc", "M", "g"))
    s, p, xi = (unknown(n, above=0) for n in ("s", "p", "xi"))
    with given(cc * s * p**3 * xi**2 == M * xi**3 * g, example=[cc == 1, s == 1, p == 1, xi == 1, M == 1, g == 1]):
        return show(cc * s * p**3 == M * g * xi)


@theorem
def the_halving_exponent_is_linear_in_the_step_count():
    """After N halvings the relative factor is 2^(-N). With N>=c/p^3 its log is at most -c log(2)/p^3."""
    n, c, p3 = unknown("N", above=0), unknown("c", above=0), unknown("p3", above=0)
    with given(n >= c / p3):
        return show(n * log(2) >= c * log(2) / p3)


# ------------------------------------------------------------ the forced fixed-angle comparison

@theorem
def eps_cubed_scaling_bounds_the_longitude_field():
    """eps^B p^(-3)d^(-2)=p^(-1)eps^(B-2). At B=3 this is d, hence bounded for d<=1."""
    p, d = unknown("p", above=0), unknown("d", above=0)
    eps = p * d
    with given(d <= 1):
        return show(eps**3 / (p**3 * d**2) == d) and show(d <= 1)


@theorem
def eps_squared_scaling_would_leave_a_p_pole():
    """The sharp scaling threshold: at B=2 the same expression is 1/p, not bounded."""
    p, d = unknown("p", above=0), unknown("d", above=0)
    eps = p * d
    return show(eps**2 / (p**3 * d**2) == 1 / p)


@theorem
def the_forced_t_drift_fits_the_power_loss():
    """Delta t=p^(-5)exp(-b0/p^3) and p^(-5)<=eps^(-5) for eps=p*d<=p (d<=1)."""
    p, d = unknown("p", above=0), unknown("d", above=0)
    with given(d <= 1):
        return show(p**5 >= (p * d) ** 5)


@main
def check_the_leaf():
    print("h4-k3-twist-centred-return-integral: scalar steps ok; no sorry")
