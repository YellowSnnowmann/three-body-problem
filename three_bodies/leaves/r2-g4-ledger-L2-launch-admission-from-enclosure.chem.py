"""Launch admission from an enclosure, lemma L2 of the g4 ledger (node S2, NEXT_LAUNCH).

Joins by reading, not checked here (all are in the .md of the same stem):
- The set A_u is DEFINED in the md (section 2) as {Sigma and mu >= u}. The repo does not define it.
- The flow of the three-body field is C^1 off collisions, an orbit that stays in a compact ball with
  all gaps >= d is continuable (textbook ODE), the intermediate value theorem (textbook).
- Newton's equations bound each body's acceleration by (M - m_a)/d^2 (hand, md section 5).
- The Lipschitz constant L_j of the margin is the one proved in s2-exit-margin-lipschitz; its
  mean value step is a `sorry` there and is not re-proved here.
No source was read. Float runs: none.
"""

from chemlean import *

g0, gc, w, tau, theta, F, r, s = [unknown(z) for z in ("g0", "gc", "w", "tau", "theta", "F", "r", "s")]
jc, jz, jstar, L, u1 = [unknown(z) for z in ("jc", "jz", "jstar", "L", "u1")]
d, M, ma, mb, mc = [unknown(z) for z in ("d", "M", "ma", "mb", "mc")]
mi, mj, mk = [unknown(z) for z in ("mi", "mj", "mk")]
Vij, Vik, nu, nV, aq, aY = [unknown(z) for z in ("Vij", "Vik", "nu", "nV", "aq", "aY")]


@theorem
def the_section_function_moves_at_least_tau_per_unit_time_so_the_window_brackets_the_root():
    # g0 = rho at the enclosed state, |g0| <= gc + w, tau * theta = gc + w, g' >= tau.
    # Then g(t' + theta) >= g0 + tau theta >= 0 and g(t' - theta) <= g0 - tau theta <= 0.
    with given(tau > 0, theta >= 0, tau * theta == gc + w, g0 <= gc + w, -g0 <= gc + w):
        return show(g0 + tau * theta >= 0) and show(g0 - tau * theta <= 0)


@theorem
def the_root_lies_within_abs_g0_over_tau_of_the_enclosed_time():
    # if g(t* ) = 0 and g' >= tau then tau |t* - t'| <= |g0|: both signs, with s = |t* - t'|.
    with given(tau > 0, s >= 0, tau * s <= gc + w, F >= 0, w >= 0, gc >= 0):
        return show(F * (tau * s) <= F * (gc + w))


@theorem
def the_state_radius_of_the_crossing_is_w_plus_F_times_the_time_bound():
    # |z* - c| <= |z* - z'| + |z' - c| <= F s + w, and F s <= F (gc + w)/tau = F theta.
    with given(tau > 0, F >= 0, w >= 0, s >= 0, tau * s <= tau * theta, r == w + F * theta):
        return show(s <= theta) and show(w + F * s <= r)


@theorem
def the_a_priori_ball_is_not_left_before_time_theta():
    # for 0 <= s < theta and F > 0:  w + F s < w + F theta = r, so the endpoint is strictly inside.
    with given(F > 0, s >= 0, s < theta, r == w + F * theta):
        return show(w + F * s < r)


@theorem
def a_margin_at_the_centre_beyond_the_inflated_loss_is_an_admission():
    # j(z*) >= j(c) - L r with r = w + F (gc + w)/tau, and j(c) - L r >= u1 gives j(z*) >= u1.
    with given(L >= 0, r >= 0, jz >= jc - L * r, jc - L * r >= u1, u1 > 0):
        return show(jz >= u1) and show(jz > 0)


@theorem
def the_inflation_factor_is_exact():
    # r = w + F (gc + w)/tau = w (1 + F/tau) + F gc / tau  (tau > 0, theta tau = gc + w).
    with given(tau > 0, tau * theta == gc + w):
        return show(tau * (w + F * theta) == tau * w + F * (gc + w))


@theorem
def each_accel_difference_is_at_most_two_M_over_d_squared():
    # |r_ab''| <= (M - ma)/d^2 + (M - mb)/d^2 <= 2M/d^2 : the sum of the two masses removed.
    with given(ma > 0, mb > 0, M > 0, d > 0):
        return show((M - ma) / d**2 + (M - mb) / d**2 <= 2 * M / d**2)


@theorem
def the_jacobi_coordinate_Y_has_accel_at_most_four_M_over_d_squared():
    # Y'' = r_ik'' - a q'', a = mj/(mi+mj) < 1, |r_ik''|, |q''| <= 2M/d^2.
    with given(mi > 0, mj > 0, d > 0, M > 0):
        a = mj / (mi + mj)
        return show(a < 1) and show(2 * M / d**2 + a * (2 * M / d**2) <= 4 * M / d**2)


@theorem
def the_vector_field_norm_squared_is_the_sum_of_its_four_blocks():
    # |f|^2 = |u|^2 + |V|^2 + |q''|^2 + |Y''|^2 <= Vij^2 + (Vij+Vik)^2 + (2M/d^2)^2 + (4M/d^2)^2
    # and the two acceleration squares add to 20 M^2/d^4.
    with given(d > 0, M > 0):
        return show((2 * M / d**2) ** 2 + (4 * M / d**2) ** 2 == 20 * M**2 / d**4)


@theorem
def the_velocity_block_V_is_at_most_Vik_plus_Vij():
    # V = v_ik - a u with 0 < a < 1, so |V| <= |v_ik| + a |u| <= Vik + Vij.
    with given(mi > 0, mj > 0, Vij >= 0, Vik >= 0, nu >= 0, nu <= Vij, nV >= 0):
        a = mj / (mi + mj)
        return show(a * nu <= Vij) and show(a < 1)


@theorem
def the_lipschitz_bound_on_the_ball():
    return sorry(
        "Lip_j on the closed ball B(c, r): proved in s2-exit-margin-lipschitz section 4 (gradient"
        " bounds and the mean value inequality), whose own calculus step is a sorry there"
    )


@theorem
def the_orbit_stays_in_the_ball_for_time_theta_and_the_root_is_unique():
    return sorry(
        "textbook: continuation of an ODE solution inside a compact set of the open domain (all"
        " gaps >= d); intermediate value theorem for g = rho o z, strictly increasing since g' >= tau;"
        " the sup argument is written out in md section 4"
    )
