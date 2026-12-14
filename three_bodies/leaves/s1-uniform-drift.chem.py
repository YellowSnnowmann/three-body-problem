"""Scalar steps of the one-excursion DR proof in s1-uniform-drift.md.

This program does not state DR itself. It checks scalar algebra only. The analytic conditions
J1--J5 (Newton and osculating vector identities, the tidal estimate, FTC/change of variables,
the Beta calculus, and ODE continuation) are named in the markdown and are not encoded here.
No theorem below is a substitute for those conditions, and there is no `sorry`.
"""

from chemlean import *


@theorem
def axis_difference_identity():
    """eps=-kappa/(2a) gives kappa(a-a0)=2*a*a0*(eps-eps0)."""
    kappa, a, a0, eps, eps0 = [unknown(n) for n in ("kappa", "a", "a0", "eps", "eps0")]
    with given(
        kappa > 0,
        2 * a * eps == -kappa,
        2 * a0 * eps0 == -kappa,
        example=[kappa == 2, a == 1, a0 == 2, eps == -1, eps0 == exact("-1/2")],
    ):
        return show(kappa * (a - a0) == 2 * a * a0 * (eps - eps0))


@theorem
def axis_drift_bound():
    """The two one-sided axis bounds, not merely the energy identity."""
    kappa, a, a0, ahi, deps, eps, eps0 = [
        unknown(n) for n in ("kappa", "a", "a0", "ahi", "deps", "eps", "eps0")
    ]
    with given(
        kappa > 0,
        a > 0,
        a0 > 0,
        a <= ahi,
        a0 <= ahi,
        deps >= 0,
        eps - eps0 <= deps,
        eps0 - eps <= deps,
        2 * a * eps == -kappa,
        2 * a0 * eps0 == -kappa,
        example=[
            kappa == 2,
            a == 1,
            a0 == 2,
            ahi == 2,
            deps == 1,
            eps == -1,
            eps0 == exact("-1/2"),
        ],
    ):
        ident = show(kappa * (a - a0) == 2 * a * a0 * (eps - eps0))
        prod = show(a * a0 <= ahi**2)
        upper = show(a - a0 <= 2 * ahi**2 * deps / kappa, using=[ident, prod])
        lower = show(a0 - a <= 2 * ahi**2 * deps / kappa, using=[ident, prod])
        return upper and lower


@theorem
def radial_acceleration_sign():
    """S>=14*a_hi and mt*S>=16*h_max^2 make the two losses at most 1/4 each."""
    mt, S, hmax, ahi = [unknown(n) for n in ("mt", "S", "hmax", "ahi")]
    with given(
        mt > 0,
        S > 0,
        hmax >= 0,
        ahi > 0,
        mt * S >= 16 * hmax**2,
        14 * ahi <= S,
        example=[mt == 16, S == 14, hmax == 1, ahi == 1],
    ):
        return show(4 * hmax**2 <= mt * S / 4) and show(48 * ahi**2 <= S**2 / 4)


@theorem
def launch_spin_square_floor():
    """e0<=1-eta gives 1-e0^2>=2eta-eta^2>=eta."""
    e0, eta = unknown("e0"), unknown("eta")
    with given(
        e0 >= 0,
        eta > 0,
        eta <= 1,
        e0 <= 1 - eta,
        example=[e0 == exact("1/2"), eta == exact("1/2")],
    ):
        return show(1 - e0**2 >= 2 * eta - eta**2) and show(2 * eta - eta**2 >= eta)


@theorem
def spin_and_axis_factor():
    """The retained squared-spin factor after spin loss <=1/20 and axis gain <=1/9."""
    x, y = unknown("x"), unknown("y")
    with given(
        x >= 0,
        x <= 1 / 20,
        y >= 0,
        y <= 1 / 9,
        example=[x == 0, y == 0],
    ):
        return show((1 - x) ** 2 / (1 + y) >= 3 / 4)


@theorem
def eccentricity_closure_factor():
    """Three quarters of the launch 1-e0^2 exceeds eta-eta^2/4."""
    eta = unknown("eta")
    with given(eta > 0, eta <= 1, example=[eta == exact("1/2")]):
        return show(3 * (2 * eta - eta**2) / 4 >= eta - eta**2 / 4)


@theorem
def eccentricity_cap_from_square_bound():
    """1-e^2>=eta-eta^2/4 implies e<=1-eta/2."""
    e, eta = unknown("e"), unknown("eta")
    with given(
        e >= 0,
        eta > 0,
        eta <= 1,
        1 - e**2 >= eta - eta**2 / 4,
        example=[e == exact("1/2"), eta == exact("1/2")],
    ):
        return show(e <= 1 - eta / 2)


@theorem
def two_leg_clock_constant():
    """Two radial legs of size 9/sqrt(mt) give c3=18/sqrt(mt)."""
    mt = unknown("mt", above=0)
    return show(9 / sqrt(mt) + 9 / sqrt(mt) == 18 / sqrt(mt))


@theorem
def margin_loss_coefficient():
    """The consumer loss after da<=Ca*y^3 and ds<=Cs*y^3."""
    smax, ds, da, Cs, Ca, kappa, d, alo, y = [
        unknown(n) for n in ("smax", "ds", "da", "Cs", "Ca", "kappa", "d", "alo", "y")
    ]
    with given(
        smax >= 0,
        ds >= 0,
        da >= 0,
        Cs >= 0,
        Ca >= 0,
        kappa > 0,
        d > 0,
        alo > 0,
        y > 0,
        ds <= Cs * y**3,
        da <= Ca * y**3,
        example=[
            smax == 1,
            ds == 1,
            da == 1,
            Cs == 1,
            Ca == 1,
            kappa == 1,
            d == 1,
            alo == 1,
            y == 1,
        ],
    ):
        CL = 2 * smax * Cs + kappa * d**2 * Ca / alo**2
        return show(2 * smax * ds + kappa * d**2 * da / alo**2 <= CL * y**3)


@theorem
def loss_below_quarter_margin():
    """Loss<=CL/T and T>=4CL/j_l give Loss<=j_l/4; here T=S^(3/2)."""
    loss, CL, T, jl = [unknown(n) for n in ("loss", "CL", "T", "jl")]
    with given(
        loss >= 0,
        CL >= 0,
        T > 0,
        jl > 0,
        loss * T <= CL,
        T * jl >= 4 * CL,
        example=[loss == 1, CL == 4, T == 4, jl == 4],
    ):
        return show(loss <= jl / 4)


# Prints:
#
#     uniform DR scalar steps checked; analytic joins remain in the markdown
@main
def show_it():
    print("uniform DR scalar steps checked; analytic joins remain in the markdown")
