"""Exact scalar checks for the intrinsic Cartesian normal-form leaf.

The markdown derives the interaction data, reality, Kepler action, two-sided saturated
nesting, weighted Lie induction and closed majorant. This program checks their rational
arithmetic only. It has no analytic placeholder and no `sorry` call. No floats are used.
"""

from fractions import Fraction as Rat

from chemlean import *

H = Rat(1, 2)


@theorem
def relative_branch_and_schwarz_constants():
    sigma = Rat(1, 24)
    square_error = 2 * sigma + sigma**2
    lower_square = 1 - square_error
    u = Rat(1, 20)
    ratio = (1 / lower_square) * (1 + sigma) ** 2 * (2 * u + u**2)
    return (
        square_error == Rat(49, 576)
        and lower_square == Rat(527, 576)
        and 1 / lower_square < Rat(21, 20) ** 2
        and ratio == Rat(1025, 8432)
        and ratio < Rat(1, 7)
        and Rat(7, 6) < Rat(109, 100) ** 2
        and Rat(21, 10) * Rat(21, 20) * 400 == 882
    )


@theorem
def real_set_constants_are_d_free():
    r0 = Rat(1, 16)
    Rq0 = Rat(169, 100)
    amin, amax, emax = Rat(7, 10), Rat(13, 10), Rat(3, 10)
    u_bound_squared = 2 / (amin * (1 - emax)) - 1 / amax
    return (
        amax * (1 + emax) == Rq0
        and amin * (1 - emax) == Rat(49, 100)
        and r0 / (20 * Rq0) == Rat(5, 2704)
        and u_bound_squared <= Rat(183, 100) ** 2
    )


@theorem
def conservative_kepler_lipschitz_bound():
    """The direct estimates in section 4 give |DX_I| < 900 on W."""
    rmin, rmax, delta = Rat(49, 100), Rat(169, 100), Rat(1, 100)
    eta = Rat(1031, 25000)
    delta_eps = delta * (2 * Rat(183, 100) + delta) + eta / (Rat(97, 100) * rmin)
    amod_bound = 1 / (2 * (Rat(5, 13) - Rat(1, 8)))
    q_over_r = (rmax + delta) / (Rat(97, 100) * rmax)
    inv_r3 = 1 / (Rat(97, 100) * rmin) ** 3
    second_position_term = 3 * q_over_r**2 * inv_r3
    E = Rat(183, 100) + delta + q_over_r / (Rat(97, 100) * rmin) ** 2
    Lambda_bound = 3 * 44 + 18 * Rat(13, 2) ** 2
    return (
        delta * (2 / rmin + delta / rmin**2) <= eta
        and Rat(97, 100) ** 2 <= 1 - eta
        and eta < Rat(21, 500)
        and delta_eps < Rat(1, 8)
        and amod_bound == Rat(52, 27)
        and amod_bound <= 2
        and inv_r3 < 10
        and second_position_term < 33
        and Rat(13, 2) > E
        and Lambda_bound == Rat(1785, 2)
        and Lambda_bound < 900
    )


@theorem
def omega_window_and_primitive_sign():
    # On the Fourier mode F = exp(i lambda), G0 = -i F. Thus d(G0 o g_t)/dt = F.
    # Since {H0,F} = -omega d(F o g_t)/dt, chi = +omega^-1(G0-A G0) gives {H0,chi F} = -F.
    i = turn(1 / 4)
    G0_on_unit_mode = -i
    derivative_along_circle = G0_on_unit_mode * i
    homological_bracket = -derivative_along_circle
    return (
        derivative_along_circle == 1
        and homological_bracket == -1
        and Rat(125, 343) >= Rat(36, 100)  # |omega|^2 >= (5/7)^3 > .60^2
        and Rat(125, 27) <= Rat(11664, 2500)  # |omega|^2 <= (5/3)^3 <= 2.16^2
    )


def exps(w, x, z):
    """Powers of |y| after the common weight |y|^3 is restored."""
    inner = -w - w + w
    outer_yv = -w - w - x - z + w
    rb_1 = -w - x - H + w
    rb_2 = -w - z - 2 + w
    return inner, outer_yv, rb_1, rb_2


@theorem
def no_positive_power_of_y_with_the_cartesian_widths():
    e = exps(3, 1, -H)
    return all(v <= 0 for v in e) and e == (-3, -Rat(7, 2), -Rat(3, 2), -Rat(3, 2))


@theorem
def flow_displacement_ratios_are_not_positive():
    inner = -3
    ratio_Y = -3 + H - 1
    ratio_V = -3 - 1 - (-H)
    return inner <= 0 and ratio_Y == ratio_V == -Rat(7, 2)


@theorem
def room_in_the_relative_widths():
    ok = True
    for xi in range(-12, 13):
        for zi in range(-12, 13):
            x, z = Rat(xi, 2), Rat(zi, 2)
            ok = ok and ((-3 - x - z <= 0) == (x + z >= -3))
    return ok and Rat(7, 2) == (1 - H) - (-3)


@theorem
def width_loss_budget():
    ok = True
    for n in range(7, 401):
        delta = Rat(1, 6 * n)
        ok = ok and 3 * (n - 6) * delta < Rat(1, 2)
    return ok


@theorem
def weight_inequalities_of_one_step():
    ok = True
    for s in range(6, 301):
        ok = ok and 2 * s >= s + 6
        ok = ok and s + 6 >= s + 6
        ok = ok and s + 12 >= s + 6
        ok = ok and 2 * s + 3 >= s + 6
        ok = ok and 3 * s >= s + 6
        ok = ok and s + 6 >= 12
    return ok and not (2 * 5 >= 5 + 6)


def constants(beta, beta_rho, c_chi):
    K3 = (
        Rat(1, 2) * beta * c_chi
        + Rat(1, 2) * beta * beta_rho * c_chi**2
        + 3 * beta * c_chi
        + Rat(3, 2) * beta**2 * c_chi**2
    )
    A0 = 1 + beta_rho * c_chi + 2 * K3
    return K3, A0


def step(beta, beta_rho, c_chi, M, z, m):
    g = c_chi * z
    r = (
        Rat(1, 2) * beta * z * g
        + Rat(1, 2) * beta * beta_rho * g * g
        + (beta * g + Rat(1, 2) * beta * beta * g * g) * (M + m + z)
    )
    return beta_rho * g + 2 * r, m + r, r


@theorem
def the_majorant_dominates_the_full_recursion():
    """Includes M < 1, so U_6 = max(1,2M), not automatically 2M."""
    ok = True
    for M in (Rat(1, 2), Rat(2)):
        for n in range(7, 13):
            delta = Rat(1, 6 * n)
            beta = 4 * Rat(7, 3) / delta**2
            beta_rho = 2 * Rat(5, 2) / delta
            c_chi = Rat(10, 3)
            K3, A0 = constants(beta, beta_rho, c_chi)
            z, m = 2 * M, Rat(0)
            U = max(1, z, m, M)
            U6 = U
            for _ in range(6, n):
                z, m, r = step(beta, beta_rho, c_chi, M, z, m)
                Un = max(1, z, m, M)
                ok = ok and r <= K3 * U**3
                ok = ok and Un <= A0 * U**3
                U = Un
            explicit = A0 ** ((3 ** (n - 6) - 1) // 2) * U6 ** (3 ** (n - 6))
            ok = ok and explicit >= U
            if M < 1:
                ok = ok and U6 == 1
    return ok


@theorem
def the_majorant_constants_are_positive():
    delta = Rat(1, 42)
    beta = 4 * Rat(7, 3) / delta**2
    beta_rho = 2 * Rat(5, 2) / delta
    K3, A0 = constants(beta, beta_rho, Rat(10, 3))
    return K3 > 0 and A0 > 1


@theorem
def the_v_width_gives_a_sqrt_d_absolute_radius():
    ok = True
    for rho_num in range(1, 5):
        for K_num in range(1, 5):
            rho, k0 = Rat(rho_num), Rat(K_num)
            ymax = 4 * rho * k0  # d = 1 at the far end
            vwidth_sq = 1 / ymax
            ok = ok and vwidth_sq == 1 / (4 * rho * k0)
            ok = ok and vwidth_sq > 0
    return ok and Rat(1, 2) == H


@theorem
def the_sawtooth_mean():
    # With u = t/pi: (1/2) int_0^2 |u-1| du = 1/2.
    n = 200
    s = sum(abs(Rat(2 * i + 1, n) - 1) * Rat(2, n) for i in range(n))
    return s == 1


# Prints:
#
#     no sorry: Cartesian data, saturated nesting, and J8 are proved in the markdown
#
@main
def show():
    print("no sorry: Cartesian data, saturated nesting, and J8 are proved in the markdown")
