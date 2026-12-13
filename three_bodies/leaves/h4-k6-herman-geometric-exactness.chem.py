"""Scalar checks for leaf h4-k6-herman-geometric-exactness.

Joins by reading, not checked here (the markdown lists them; there is no J3):
  - J1: the physical flow is the Hamiltonian flow of H for d(u.dq + rho V.dY) (note 95);
  - J2: the averaging map of note 183 is symplectic and commutes with rotation;
  - J4: L = l is fixed and nonzero;
  - J5: the return time is smooth and transverse (note 184 section 3);
  - J7: the orbit segments of one circuit stay in the domain of the averaging map;
  - (B): the band lies in U (r2-g3-exact-return-on-graph-loops);
  - (C): |c| <= 1/2 on the segments (r2-g3-slice-not-parallel-to-L-along-segments);
  - (A): omega|_M = 2 pi p^2 (1+e) dt ^ dlambda, one sign (h42-area-density).
The exactness proof itself is the hand proof in h4-k6-herman-geometric-exactness.md.
chemlean has no differential forms or curves, so two textbook facts are named `sorry`:
Cartan's formula for a flow, and the lift of a path in the circle. Checked below: every
piece of scalar algebra the proof uses, including the telescoping of the period of an
exact form on a closed loop and the fact that exactness pins the winding to zero.
"""

from chemlean import *


@theorem
def rotation_generator_pairs_to_angular_momentum():
    """Rotation about z moves q to z x q, and u.(z x q) + rho V.(z x Y) = (q x u + rho Y x V)_z."""
    q1, q2, u1, u2, Y1, Y2, V1, V2, rho = (
        unknown(n) for n in ("q1", "q2", "u1", "u2", "Y1", "Y2", "V1", "V2", "rho")
    )
    pair = u1 * (-q2) + u2 * q1 + rho * (V1 * (-Y2) + V2 * Y1)
    spin_z = (q1 * u2 - q2 * u1) + rho * (Y1 * V2 - Y2 * V1)
    return show(pair == spin_z)


@theorem
def a_fixed_rotation_keeps_the_primitive():
    """(R u).(R w) = u.w for a plane rotation R, so R* alpha = alpha."""
    u1, u2, w1, w2, c, s = (unknown(n) for n in ("u1", "u2", "w1", "w2", "c", "s"))
    with given(c * c + s * s == 1):
        Ru1, Ru2 = c * u1 - s * u2, s * u1 + c * u2
        Rw1, Rw2 = c * w1 - s * w2, s * w1 + c * w2
        return show(Ru1 * Rw1 + Ru2 * Rw2 == u1 * w1 + u2 * w2)


@theorem
def rotation_back_subtracts_spin_times_the_lifted_angle():
    """Phi(x) = R_{s(x)} Phi~(x), s = -lift: Phi*alpha = Phi~*alpha - |l| d(lift)."""
    P, J, ell, lift_v = (unknown(n) for n in ("P", "J", "ell", "lift_v"))
    with given(ell == J):
        s_v = -lift_v
        phi_pullback = P + J * s_v
        return show(phi_pullback == P - ell * lift_v)


@theorem
def variable_time_chain_rule_leaves_an_exact_term():
    """Components along v of Claim A: pullback minus alpha = W_v, W = a(x, tau(x))."""
    A, a_x, a_s, beta, tau_v = (unknown(n) for n in ("A", "a_x", "a_s", "beta", "tau_v"))
    with given(a_s == beta):
        pullback = A + a_x + beta * tau_v
        W_v = a_x + a_s * tau_v
        return show(pullback - A == W_v)


@theorem
def the_perpendicular_part_squares_to_the_sine_squared():
    """|s x L|^2 = rho^2 (|s|^2 |h|^2 - (s.h)^2) for L = s + rho h.

    So the spin s has a nonzero part perpendicular to L exactly when s and h are not
    parallel, that is |c| < 1 with c = (s.h)/(|s||h|), given s, h nonzero.
    """
    s1, s2, s3, h1, h2, h3, rho = (unknown(n) for n in ("s1", "s2", "s3", "h1", "h2", "h3", "rho"))
    L1, L2, L3 = s1 + rho * h1, s2 + rho * h2, s3 + rho * h3
    x1, x2, x3 = s2 * L3 - s3 * L2, s3 * L1 - s1 * L3, s1 * L2 - s2 * L1
    ss = s1 * s1 + s2 * s2 + s3 * s3
    hh = h1 * h1 + h2 * h2 + h3 * h3
    sh = s1 * h1 + s2 * h2 + s3 * h3
    return show(x1 * x1 + x2 * x2 + x3 * x3 == rho * rho * (ss * hh - sh * sh))


@theorem
def the_half_slice_bound_leaves_three_quarters_of_the_product():
    """|c| <= 1/2 means (s.h)^2 <= |s|^2 |h|^2 / 4. Then |s x L|^2 >= (3/4) rho^2 |s|^2 |h|^2."""
    ss, hh, sh = (unknown(n) for n in ("ss", "hh", "sh"))
    with given(ss > 0, hh > 0, sh * sh <= ss * hh / 4):
        return show(ss * hh - sh * sh >= 3 * ss * hh / 4)


@theorem
def the_density_two_pi_p_squared_times_one_plus_e_has_one_sign():
    """omega|_M = 2 pi p^2 (1+e) dt ^ dlambda; if p > 0 and e > -1 the coefficient is positive."""
    p, e, pi = unknown("p"), unknown("e"), unknown("pi")
    with given(p > 0, pi > 3, e > -1):
        return show(2 * pi * p**2 * (1 + e) > 0)


@theorem
def a_closed_loop_of_three_pieces_has_zero_period_of_an_exact_form():
    """For gamma in U split into three C^1 pieces with gamma(1) = gamma(0), the period of dW is
    (W1 - W0) + (W2 - W1) + (W3 - W2) = W3 - W0 = 0 by telescoping (FTC on each piece)."""
    W0, W1, W2, W3 = (unknown(n) for n in ("W0", "W1", "W2", "W3"))
    with given(W3 == W0):
        total = (W1 - W0) + (W2 - W1) + (W3 - W2)
        return show(total == 0)


@theorem
def exactness_pins_the_winding_to_zero():
    """Exactness gives flux = 0 = -2 pi |l| w, so w = 0. Round 3 instead bounded |flux| below the
    quantum 2 pi |l|; here the integer is forced, with no comparison against 2 pi |l| at all."""
    ell, pi, w = unknown("ell"), unknown("pi"), unknown("w")
    with given(ell > 0, pi > 3, 2 * pi * ell * w == 0):
        return show(w == 0)


@theorem
def a_constant_shift_shear_has_flux_epsilon_not_zero():
    """F(lam, r) = (lam + gamma + r, r + epsilon), alpha = r dlam: the flux is epsilon. With
    epsilon = 2 pi |l| this is one quantum and nonzero, so exactness is a real condition, not
    automatic from the form of the map."""
    e, ell, pi = unknown("e"), unknown("ell"), unknown("pi")
    with given(ell > 0, pi > 3, e == 2 * pi * ell):
        return show(e > 0)


@theorem
def cartan_step():
    """Claim A: Phi~*alpha - alpha = dW on the section, W the action integral along the segment."""
    return variable_time_chain_rule_leaves_an_exact_term() and sorry(
        "Cartan's formula d/ds (phi^s)*alpha = (phi^s)*(i_X d alpha + d(alpha(X))) for a smooth "
        "flow; textbook (L_X = d i_X + i_X d), cited and not re-proved; section 5 of the markdown"
    )


@theorem
def lifted_angle_lands_on_the_slice():
    """Claim C: the real lift psi^ of the re-rotation angle differs from theta_g(Phi~ x) by a
    multiple of 2 pi, and is single-valued because the segments stay in D (Parts (1) and (2))."""
    return the_perpendicular_part_squares_to_the_sine_squared() and sorry(
        "a continuous path in R/2piZ from 0 has a unique continuous real lift from 0, here the "
        "integral of d theta_g(X_H) along a segment inside {g_perp != 0}; covering spaces, textbook"
    )


@theorem
def exactness_gives_zero_flux_with_no_quantum():
    """Theorem + Claim 6.1/6.2: Phi*theta - theta = d(W_action - |l| psi^), W real single-valued,
    so the flux on every essential C^1 loop is zero by telescoping, with no quantum comparison."""
    return (
        cartan_step()
        and lifted_angle_lands_on_the_slice()
        and rotation_generator_pairs_to_angular_momentum()
        and a_fixed_rotation_keeps_the_primitive()
        and rotation_back_subtracts_spin_times_the_lifted_angle()
        and the_half_slice_bound_leaves_three_quarters_of_the_product()
        and a_closed_loop_of_three_pieces_has_zero_period_of_an_exact_form()
        and exactness_pins_the_winding_to_zero()
    )


@theorem
def the_return_is_exact_and_the_density_is_positive():
    """Parts (4) and (5) together: exactness (hence zero flux) and positivity of the density,
    the two ingredients the round-3 Stokes step needs, kept independent."""
    return (
        exactness_gives_zero_flux_with_no_quantum()
        and the_density_two_pi_p_squared_times_one_plus_e_has_one_sign()
        and a_constant_shift_shear_has_flux_epsilon_not_zero()
    )


# Prints:
#
#     h4-k6-herman-geometric-exactness: scalar checks passed
#
@main
def report():
    print("h4-k6-herman-geometric-exactness: scalar checks passed")
