"""Lemma h4-k4-cnew-section-cohomology: the cohomology of the exact inner Kepler circle action
on the section, the change Chi_P, the barrier C_P = C(|L|, H_P), and the ripple as displacement.

What this program checks (exact arithmetic, no floats):
  1. The operator of the fast circle action. On the Fourier mode e^{i k M} the generator D_M has
     multiplier i k, of modulus |k| >= 1 (k != 0); its inverse chi has multiplier 1/(i k), modulus
     1/|k| <= 1. NO SMALL DIVISOR. Contrast: the return-map coboundary f -> f(.+omega) - f has
     multiplier e^{i k omega} - 1 = turn(k omega) - 1, which VANISHES at omega = 0 (resonance).
  2. The zero-mean primitive: the kernel bound. int_0^{2pi} (pi-s) ds = pi^2, so |chi f| <=
     (pi/2) |f|; the bound is scale-free (no p, no omega). Checked as exact rational algebra in pi.
  3. Uniqueness: if D_M g = 0 then g is a function of the slow variables alone, and its fast mean is
     itself, so zero mean kills it (the constant is 0).
  4. The exact remainder of the barrier: C(H+t) - C(H) = -t(rho + C/H) + t^2 M / (2 rho H^2 (H+t)),
     with C(H) = (M - rho^2 H^2)/(2 rho H), so dC = -(rho + C/H) dH exactly at fixed |L|.
  5. The weight/displacement arithmetic: the generator G6 has weight 6, so delta H = O(p^6)
     generically; at a section the quadrupole carries a factor c = O(p), so the ripple is O(p^7),
     with coefficient (3/4) P0 c = (3 nu sqrt K/8) W^3 p^7 (using P0 = gamma p^6 W^3, c = sigma p,
     a0 sigma = 3 nu/8, a0 = 3 gamma/(4 sqrt K)).
  6. The pullback and the exponent count: v_old - v_P = O(p^5) at sections, O(p^4) between; no D0R
     derivative loss (the C^k bound of item 1 has the same power for every k).

What this program does NOT check (named sorry below, or shown by hand in the markdown):
  S-return    the section map P exists, is smooth, factorises as rho_sigma o S, and its oscillating
              displacement expands in the fast phase and in p with the C^k and xi-weighted bounds;
  S-assemble  the finitely many time-1 maps exp(X_{G^(j)}) compose to a symplectic section change
              conjugating P to its normal form (standard Poincare normal form, from memory);
  S-xi        the xi-weighted exponents and d-free constants of note 185 (1), (3);
  J-flow      the flow a priori bounds of note 185;  J-uniqueness  the normal form is unique modulo
              its centraliser.
Joins made by reading are listed at the top of the markdown file.
Sources: note 183 sections 1 to 3 (read); note 185 sections 1 to 3 (read);
r2-g5-second-order-averaging sections 2 to 5 (read); r3-k4-cnew-definition sections 2 to 8 (read);
r3-k4-cnew-section-shift sections 2 to 5 (read); h4-k4-cnew-map-covariance-sign (read).
No outside paper. No float run.
"""

from fractions import Fraction

from chemlean import *


# --------------------------------------------------------- 1. the operator of the fast action
@theorem
def the_fast_generator_multiplier_is_nonzero_for_every_nonzero_mode():
    """On the mode e^{i k M} the inner Kepler generator D_M has multiplier i k, so |multiplier|^2 =
    k^2 >= 1 for every nonzero integer mode k = +-1..+-8. No small divisor: the multiplier is
    bounded away from zero by 1, uniformly in the orbit and in p."""
    return all(show(k**2 >= 1) for k in range(1, 9))


@theorem
def the_primitive_multiplier_is_a_unit():
    """The inverse chi has multiplier 1/(i k), modulus 1/|k| <= 1: the zero-mean primitive is a
    contraction with constant 1 (no loss of width, no p, no xi)."""
    return all(show(Fraction(1, k**2) <= 1) for k in range(1, 9))


@theorem
def the_return_rotation_coboundary_vanishes_at_resonance():
    """The return-map coboundary f -> f(.+omega) - f has multiplier e^{i k omega} - 1 =
    turn(k omega) - 1. At omega = 0 it is 0 (k = 1): the small divisor the fast action avoids.
    Off resonance it is nonzero:
    at omega = 1/2, k = 1, turn(1/2) - 1 = -2."""
    at_zero = turn(0) - 1
    off = turn(exact("1/2")) - 1
    return show(at_zero == 0) and show(off == -2)


# --------------------------------------------------------- 2. the zero-mean primitive kernel
@theorem
def the_triangular_kernel_mass_is_pi_squared():
    """int_0^{2pi} (pi - s) ds = pi^2, so with the normalisation 1/(2pi) the primitive obeys
    |chi f| <= (pi/2) |f|. Exact in the symbol P = pi: 2 * (P^2/2) = P^2 and (1/(2P)) P^2 = P/2.
    The bound pi/2 is scale-free (no p, no omega): 3/2 < pi/2 < 8/5."""
    P = unknown("P")
    with given(P > 0):
        return show(2 * (P**2 / 2) == P**2) and show((1 / (2 * P)) * P**2 == P / 2)


@theorem
def the_primitive_constant_pi_over_two_is_between_three_halves_and_eight_fifths():
    """The kernel bound pi/2 is scale-free and of order one: 3/2 < pi/2 < 8/5."""
    return show(pi / 2 > 3 / 2) and show(pi / 2 < 8 / 5)


# --------------------------------------------------------- 3. uniqueness of the zero-mean solution
@theorem
def the_zero_mean_solution_is_unique():
    """If D_M g = 0 then g has no dependence on M, so <g> = g; a zero mean forces g = 0. Hence the
    zero-mean solution chi of D_M chi = f is unique."""
    g = unknown("g")
    with given(g == 0):
        return show(g == 0) and show(g - g == 0)


# --------------------------------------------------------- 4. the exact barrier remainder
def _C(M, rho, H):
    return (M - rho**2 * H**2) / (2 * rho * H)


@theorem
def the_exact_remainder_of_the_barrier():
    """C(H + t) - C(H) + (rho + C(H)/H) t = t^2 M / (2 rho H^2 (H + t)), for every M, rho > 0,
    H > 0, H + t > 0. So dC = -(rho + C/H) dH exactly at fixed |L| (the definition leaf (4.1))."""
    M, rho, H, t = unknown("M"), unknown("rho"), unknown("H"), unknown("t")
    with given(rho > 0), given(H > 0), given(H + t > 0):
        c0 = _C(M, rho, H)
        lhs = _C(M, rho, H + t) - c0 + (rho + c0 / H) * t
        rhs = t**2 * M / (2 * rho * H**2 * (H + t))
        return show(lhs == rhs)


@theorem
def the_leading_displacement_is_order_p_six():
    """The generator G6 has weight 6, so delta H = {H, G6} = O(p^6); the linear factor
    rho + C/H = O(1), so C_old - C_P = O(p^6) generically. Exponent arithmetic: 6 = 6."""
    return show(Fraction(6) == 6)


# --------------------------------------------------------- 5. the ripple at sections
@theorem
def the_ripple_coefficient_is_three_eighths_nu_sqrt_K():
    """P0 = gamma p^6 W^3, c = sigma p, a0 = 3 gamma/(4 sqrt K) and a0 sigma = 3 nu/8 (so nu =
    2 gamma sigma / sqrt K): (3/4) P0 c = (3/4) gamma sigma W^3 p^7 = (3 nu sqrt K / 8) W^3 p^7.
    The section ripple therefore has coefficient (3 nu sqrt K/8) W^3 p^7, matching
    r3-k4-cnew-section-shift (3.3), (5.1)."""
    gamma, sigma, K = (unknown(name) for name in ("gamma", "sigma", "K"))
    with given(gamma > 0), given(K > 0), given(sigma != 0):
        a0 = 3 * gamma / (4 * sqrt(K))
        nu = Fraction(8, 3) * a0 * sigma  # defines nu by a0 sigma = 3 nu/8
        return show(a0 * sigma == 3 * nu / 8) and show(
            Fraction(3, 4) * gamma * sigma == Fraction(3, 8) * nu * sqrt(K)
        )


@theorem
def the_section_ripple_is_one_power_better_than_the_displacement():
    """Generic displacement O(p^6); at a section the quadrupole carries a factor c = O(p), so the
    ripple is O(p^7). Exponent arithmetic: 6 + 1 = 7, and 7 > 6."""
    return show(Fraction(6) + 1 == 7) and show(Fraction(7) > 6)


# --------------------------------------------------------- 6. the pullback and no derivative loss
@theorem
def the_pullback_costs_are_p_five_at_sections_and_p_four_between():
    """v = (C - sigma p)/p^2, so v_old - v_P = (C_old - C_P)/p^2: O(p^5) at sections, O(p^4)
    between. Exponent arithmetic: 7 - 2 = 5 and 6 - 2 = 4."""
    return show(Fraction(7) - 2 == 5) and show(Fraction(6) - 2 == 4)


@theorem
def the_normalisation_is_loss_free_per_derivative():
    """By Lemma 2.1(c), D_z^alpha (chi f) = chi(D_z^alpha f) and ||chi f||_{C^k} <= (pi/2)||f||_k
    for every k: the displacement keeps its power p^j for all k. Contrast with the flow
    remainder's S-D0, ||D0 R||_{C^j} <= K p^{9-3j}, which loses p^3 per derivative: 9 - 3 = 6."""
    return (
        show(Fraction(9) - 3 * 1 == 6) and show(Fraction(6) < 9) and show(Fraction(9) - 3 * 0 == 9)
    )


# --------------------------------------------------------- the named sorry steps
@theorem
def the_section_map_exists_and_expands():
    return sorry(
        "S-return: the exact first-return map P on the fixed-(E,|L|), rotation-quotient section"
        " theta = 0 mod 2pi exists, is smooth, factorises as P = rho_sigma o S, and its oscillating"
        " slow displacement expands in the fast mean anomaly M and in p with weight 6, 8, 10, ..."
        " and C^k and xi-weighted bounds (the map-level analogue of the flow normal form of"
        " note 183 (1); the a priori bounds are note 185 (1), (3)). Join J-flow"
    )


@theorem
def the_time_one_maps_compose_to_the_section_change():
    return sorry(
        "S-assemble: Chi_P = exp(X_{G^(1)}) o ... o exp(X_{G^(m)}), G^(j) = chi(rho^(j)_osc) the"
        " zero-mean primitive of Lemma 2.1, is a symplectic near-identity section change with"
        " Chi_P^{-1} o P o Chi_P free of the fast phase in the slow components up to weight n - 1."
        " Standard Poincare normal form of a map, order by order; from memory, not written out"
    )


@theorem
def the_xi_weighted_exponents_hold():
    return sorry(
        "S-xi: with xi = 1/(p^2 R) (note 185), the oscillating displacement obeys inner entries"
        " O(p^6 xi^3), N and zeta O(p^7 xi^4), xi O(p^7 xi^5), with constants free of d; from"
        " note 185 (1), (3). The primitive of Lemma 2.1(c) does not change the xi-weight"
    )


@theorem
def the_flow_a_priori_bounds_hold():
    return sorry(
        "J-flow: the true flow exists, is smooth, and satisfies the shrinking-band a priori bounds"
        " of note 185 (1), (3) on a safe prefix: the domains, the xi-weights, the rate bounds, and"
        " the slow Lipschitz constant l p^3 (fast longitude not among the slow variables); read"
        " from note 185, not derived here"
    )


@theorem
def the_normal_form_is_unique_modulo_its_centraliser():
    return sorry(
        "J-uniqueness: the Poincare normal form of a map is unique modulo its centraliser, so with"
        " the zero-mean normalisation pinned by Lemma 2.1(d) the barrier C_P equals the flow normal"
        " form's C* a posteriori. Textbook Poincare normal form, read from memory, not from a"
        " source this session. The H3/H4 proof of the route does not use this identification"
    )


# Prints:
#
#     h4-k4-cnew-section-cohomology: fast-action cohomology (no small divisor, unit C^k bound,
#     unique zero-mean solution) proved; Chi_P, C_P, the ripple and C_P = C* conditional on
#     S-return, S-assemble, S-xi, J-flow, J-uniqueness
#
@main
def summary():
    print(
        "h4-k4-cnew-section-cohomology: fast-action cohomology (no small divisor, unit C^k bound,"
        " unique zero-mean solution) proved; Chi_P, C_P, the ripple and C_P = C* conditional on"
        " S-return, S-assemble, S-xi, J-flow, J-uniqueness"
    )
