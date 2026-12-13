"""Leaf b4-r-return-omega-limit-tail: the omega-limit tail, H_I, and (c').

What this program checks: the algebra of the uniform inertia floor (Lemma 2 of the
.md) that PROVES H_I, the descent identity and the closing inequality, the
boundedness of I from a bounded radius, the arithmetic that a uniform cap on I_max
gives a positive floor; the exact pair/outer energy anti-correlation (Jacobi split)
that drives the (c') dichotomy, and the angular-momentum split for the pair spin.

What is by hand and listed as a join in the .md: Lagrange-Jacobi, the vector
(Minkowski / Lagrange-identity) form of the Sundman slack in 3D, the integral step
from the descent identity, and the case split of Lemma 2; the Jacobi split; the
triangle inequality on angular momenta; the Kepler bridge of the (c') dichotomy.
What is a named `sorry`: the regularised-space facts, the regularised measure, and
the open existence question (c').

Sources: `m0-tail-spin-floor.chem.py` (Lemma S algebra, reused),
`b4-r-return-pair-energy-sign-and-analyticity.chem.py` (the Jacobi split form),
`the_end_state` (quoted), `notes/41` (read for the tide, not used here).
"""

from fractions import Fraction as Q
from itertools import product

from chemlean import *

# -------------------------------------------------- 1. Lagrange-Jacobi and the Sundman slack


@theorem
def inertia_second_derivative_is_two_T_minus_two_W():
    """With I'' = 4T - 2U (Lagrange-Jacobi), T = U - W and W > 0, we get I'' = 2T - 2W."""
    t, u, w, ipp = (unknown(n) for n in ("T", "U", "W", "Ipp"))
    with given(t == u - w, ipp == 4 * t - 2 * u):
        return show(ipp == 2 * t - 2 * w)


@theorem
def sundman_slack_times_I():
    """From Sundman L2 + p^2/4 <= 2 I T and I'' = 2 T - 2 W, multiply by I > 0:
    I I'' >= L2 + p^2/4 - 2 W I."""
    big_i, t, w, l2, p, ipp = (unknown(n) for n in ("I", "T", "W", "L2", "p", "Ipp"))
    with given(big_i > 0, ipp == 2 * t - 2 * w, l2 + p**2 / 4 <= 2 * big_i * t):
        return show(big_i * ipp >= l2 + p**2 / 4 - 2 * w * big_i)


@theorem
def convex_I_below_the_spin_threshold():
    """If I I'' >= L2 - 2 W I (dropping p^2/4 >= 0), I > 0, W > 0 and 4 W I <= L2,
    then I'' >= 2 W: I is uniformly strictly convex on {I <= L2/(4W)}."""
    big_i, w, l2, ipp = (unknown(n) for n in ("I", "W", "L2", "Ipp"))
    with given(big_i > 0, w > 0, 4 * w * big_i <= l2, big_i * ipp >= l2 - 2 * w * big_i):
        return show(ipp >= 2 * w)


# -------------------------------------------------- 2. the descent identity


def g_derivative_gap(a, ip, ell2, absE):
    """With I = a^2, z = I'^2 and the bound I'' >= L^2/I + z/(4 I) - 2|E| used at its
    edge (equality), return G' - (-4 |E| I' / a) for G = (z + 4 L^2) I^(-1/2). It is
    0 at the edge, so on a descent (I' < 0) G' <= 4 |E| |I'| I^(-1/2)."""
    big_i = a * a
    z = ip * ip
    ipp = ell2 / big_i + z / (4 * big_i) - 2 * absE
    zprime = 2 * ip * ipp
    gprime = zprime / a - Q(1, 2) * (z + 4 * ell2) * ip / (a**3)
    return gprime - (-4 * absE * ip / a)


@theorem
def the_descent_identity_holds_at_exact_samples():
    """G' equals -4 |E| I' I^(-1/2) at the edge of the bound, on a grid of exact
    rationals. With I' < 0 the bound gives G' <= 4 |E| |I'| I^(-1/2), so
    G(t) <= G(sigma) + 8 |E| (sqrt I(sigma) - sqrt I(t)) along a descent."""
    ok = True
    grid_a = [Q(1, 3), Q(1), Q(5, 2), Q(7)]
    grid_p = [Q(-1, 5), Q(-3), Q(-11, 2)]
    grid_l = [Q(1, 4), Q(2), Q(9)]
    grid_e = [Q(1, 8), Q(3)]
    for a, ip, ell2, absE in product(grid_a, grid_p, grid_l, grid_e):
        ok &= g_derivative_gap(a, ip, ell2, absE) == 0
    return ok


@theorem
def the_closing_inequality_gives_the_floor_term():
    """From 4 l^2 / b <= 4 l^2 / a + 8 |E| (a - b) with 0 < b < a: 4 l^2 (a-b)/(ab) <=
    8|E|(a-b), so l^2 <= 2|E| a b, so b >= l^2/(2|E| a). At b = l^2/(2|E|a) it is an
    equality and it fails below."""
    ok = True
    for ell2, absE, a in product([Q(1, 4), Q(2), Q(9)], [Q(1, 8), Q(3)], [Q(1, 2), Q(2), Q(6)]):
        b = ell2 / (2 * absE * a)
        margin = Q(1, 2) * b
        if b >= a:
            continue
        ok &= 4 * ell2 / b == 4 * ell2 / a + 8 * absE * (a - b)
        ok &= 4 * ell2 / margin > 4 * ell2 / a + 8 * absE * (a - margin)
    return ok


# -------------------------------------------------- 3. the uniform floor: a cap on I_max


@theorem
def a_larger_inertia_cap_gives_a_smaller_floor():
    """The dip floor ell^4 / (4 E^2 I_max) shrinks as I_max grows. So replacing I_max
    by any upper bound C >= I_max keeps a valid (larger) lower bound."""
    ell4, e2, c1, c2 = (unknown(n) for n in ("ell4", "E2", "C1", "C2"))
    with given(c1 > 0, c1 <= c2, ell4 > 0, e2 > 0):
        return show(ell4 / (e2 * c2) <= ell4 / (e2 * c1))


@theorem
def the_four_term_minimum_is_positive_at_samples():
    """iota = min{I(0), ell^2/(4W), ell^4/(4 E^2 I_max), iota_0} is a minimum of four
    positive numbers, hence positive. Checked on a grid of positive rationals."""
    ok = True
    grid = [Q(1, 7), Q(2, 3), Q(3), Q(9, 2)]
    for a, b, c, d in product(grid, repeat=4):
        ok &= min(a, b, c, d) > 0
    return ok


@theorem
def a_uniform_cap_keeps_a_uniform_floor_at_samples():
    """If 0 < I_max <= C then
    min{I0, spin, ell4/(4W2 I_max), iota0} >= min{I0, spin, ell4/(4W2 C), iota0}.
    (Each term is >= the term with the same cap; the min is monotone.) Checked on exact
    samples with I_max <= C."""
    ok = True
    grid_i0 = [Q(1, 5), Q(2), Q(7)]
    grid_spin = [Q(1, 3), Q(4)]
    grid_ell4 = [Q(1, 9), Q(5)]
    grid_w2 = [Q(1, 2), Q(6)]
    grid_i0b = [Q(2, 7), Q(8)]
    grid_imax = [Q(1, 4), Q(1), Q(3)]
    grid_cap = [Q(1), Q(3), Q(9)]
    for i0, spin, ell4, w2, iota0, imax, cap in product(
        grid_i0, grid_spin, grid_ell4, grid_w2, grid_i0b, grid_imax, grid_cap
    ):
        if imax > cap:
            continue
        floor_imax = min(i0, spin, ell4 / (4 * w2 * imax), iota0)
        floor_cap = min(i0, spin, ell4 / (4 * w2 * cap), iota0)
        ok &= floor_imax >= floor_cap
    return ok


# -------------------------------------------------- 4. bounded radius bounds I


@theorem
def bounded_radius_bounds_the_inertia():
    """If each |x_i|^2 <= S1^2 and I = m1|x1|^2 + m2|x2|^2 + m3|x3|^2 with m_i > 0,
    then I <= (m1 + m2 + m3) S1^2. So a bounded orbit has a uniform cap on I."""
    names = ("m1", "m2", "m3", "S1sq", "b1", "b2", "b3", "I")
    m1, m2, m3, s1sq, b1, b2, b3, big_i = (unknown(n) for n in names)
    with given(
        m1 > 0,
        m2 > 0,
        m3 > 0,
        b1 <= s1sq,
        b2 <= s1sq,
        b3 <= s1sq,
        big_i == m1 * b1 + m2 * b2 + m3 * b3,
        example=[m1 == 1, m2 == 1, m3 == 1, s1sq == 4, b1 == 1, b2 == 1, b3 == 1, big_i == 3],
    ):
        return show(big_i <= (m1 + m2 + m3) * s1sq)


# -------------------------------------------------- 5. the (c') dichotomy: pair vs outer energy


@theorem
def the_pair_and_outer_energies_sum_to_E():
    """The Jacobi split is exact: E = mu eps + eps_out, with eps the pair's specific
    energy and eps_out the outer body's energy about the pair centre. So
    eps_out = E - mu eps: the pair energy and the outer energy are perfectly
    anti-correlated along the whole orbit."""
    mu, eps, epsout, big_e = (unknown(n) for n in ("mu", "eps", "epsout", "E"))
    with given(big_e == mu * eps + epsout, example=[mu == 1, eps == -3, epsout == 1, big_e == -2]):
        return show(epsout == big_e - mu * eps)


@theorem
def a_deep_pair_energy_forces_a_fast_outer_body():
    """With E = mu eps + (1/2) mu3 V^2 - C, C >= 0, mu3 > 0: (1/2) mu3 V^2 >= E - mu eps.
    So if the pair energy mu eps -> -infinity, the outer body's kinetic energy
    (1/2) mu3 V^2 -> +infinity (the contracting case of the (c') dichotomy)."""
    mu, eps, big_e, mu3, vsq, c = (unknown(n) for n in ("mu", "eps", "E", "mu3", "Vsq", "C"))
    with given(big_e == mu * eps + mu3 * vsq / 2 - c, c >= 0, mu3 > 0):
        return show(mu3 * vsq / 2 >= big_e - mu * eps)


@theorem
def a_smaller_pair_gap_makes_the_outer_body_faster():
    """In the contracting case the pair energy is at most -kappa/r (at most, since
    |u|^2/2 >= 0), so mu3 V^2/2 >= E + mu kappa / r = -W + mu kappa / r. As the pair gap
    r falls the right side grows, so the outer body's speed diverges as r -> 0. Exact
    samples, with mu kappa > 0 and a strictly smaller gap giving a strictly larger
    bound."""
    ok = True
    w = Q(1)
    for mu, kappa in product([Q(1), Q(2), Q(3)], [Q(1), Q(3, 2)]):
        gaps = [Q(1, 4), Q(1, 16), Q(1, 100), Q(1, 10_000)]
        bounds = [-w + mu * kappa / r for r in gaps]
        for i in range(len(gaps) - 1):
            ok &= bounds[i + 1] > bounds[i]
    return ok


@theorem
def the_pair_share_of_angular_momentum():
    """The angular momentum splits exactly: L = mu3 (rho x rhodot) + mu (q x u), with
    mu (q x u) the pair's share and mu3 (rho x rhodot) the outer body's share L_out.
    So |mu (q x u)| = |L - L_out| >= |L| - |L_out| (reverse triangle inequality).
    Checked on exact samples."""
    ok = True
    grid = [Q(-7), Q(-3), Q(-1), Q(0), Q(1, 2), Q(2), Q(5)]
    for big_l, lo in product(grid, grid):
        ok &= abs(big_l - lo) >= abs(big_l) - abs(lo)
    return ok


@theorem
def bounded_outer_angular_momentum_bounds_the_transverse_speed():
    """|L_out| = mu3 rho |rhodot_perp|, so |rhodot_perp| = |L_out|/(mu3 rho). With
    |L_out| <= ell and rho >= rho_min > 0, |rhodot_perp| <= ell/(mu3 rho_min). Exact
    samples: for rho1 >= rho2 > 0 the bound ell/(mu3 rho1) <= ell/(mu3 rho2)."""
    ok = True
    ell = Q(3)
    mu3 = Q(2)
    rho_min = Q(1, 8)
    grid = [Q(1, 8), Q(1, 4), Q(1), Q(2), Q(9)]
    for rho in grid:
        if rho < rho_min:
            continue
        ok &= ell / (mu3 * rho) <= ell / (mu3 * rho_min)
    return ok


# -------------------------------------------------- 6. forward-stability counterexample


@theorem
def the_squared_flow_zero_is_not_stable_when_x0_is_positive():
    """For x' = x^2 the orbit is x(t) = x0/(1 - x0 t). With x0 > 0 and 0 < x0 t < 1 it
    grows, so the compact invariant fixed point 0 is not stable."""
    x0, t = (unknown(n) for n in ("x0", "t"))
    with given(x0 > 0, t > 0, x0 * t < 1):
        return show(x0 / (1 - x0 * t) > x0)


@theorem
def the_squared_flow_zero_is_reached_from_below():
    """For x' = x^2 with x0 < 0 the orbit x(t) = x0/(1 - x0 t) -> 0 as t -> infinity.
    Sample at x0 = -1, t = 1."""
    x0, t = (unknown(n) for n in ("x0", "t"))
    with given(x0 == -1, t == 1):
        return show(x0 / (1 - x0 * t) == -1 / 2)


# -------------------------------------------------- 7. named steps not shown


@theorem
def regularised_space_and_time_change():
    """The phase space regularised at each binary collision (Levi-Civita / KS), with
    triple collision removed, is a smooth manifold; the regularised flow is smooth and
    complete; the physical time is a reparametrisation with t -> infinity iff the
    regularised time s -> infinity; a no-hit orbit does not stop at finite s; the set
    {g = 0} is the binary-collision submanifold Z. Used only for Theorem 3 (compactness
    of Omega in X) and never for H_I, which needs no regularisation. Textbook, quoted
    from memory, NOT read."""
    return sorry(
        "Levi-Civita/KS regularisation, completeness, the time change and the "
        "collision submanifold Z: textbook, not read"
    )


@theorem
def regularised_measure_is_invariant():
    """The time-changed regularised flow keeps a smooth measure (the pullback of the
    microcanonical measure under the time change). Used only for the invariant-set /
    Liouville argument when the certified set touches Z; away from Z the ordinary
    Liouville measure is the one used. Quoted, NOT read."""
    return sorry(
        "a smoothed measure kept by the regularised (time-changed) flow: "
        "Levi-Civita/KS and Liouville, textbook, not read"
    )


@theorem
def existence_for_c_prime():
    """(c'): an orbit with E < 0, L != 0, bounded (R <= S1), no hit, and liminf g = 0,
    or a proof that none exists. Equivalent (Theorem 4) to an omega-limit set meeting
    the binary-collision set Z, and (Corollary 4.2) to the nearest pair's spin tending
    to 0 along a sequence; it then splits into the eccentric and contracting cases
    (Theorem 4.4). OPEN; this is the hard core c5 (S2 spin floor)."""
    return sorry(
        "OPEN (c'): existence of a bounded collision-free E<0, L!=0 orbit with "
        "liminf g = 0; equivalent to failure of the all-time spin floor on the tail"
    )


# Prints:
#
#     b4-r-return-omega-limit-tail: H_I proved in the .md; (c') open; the (c')
#     dichotomy proved; regularised facts/measure quoted.
#
@main
def main():
    print(
        "b4-r-return-omega-limit-tail: H_I proved in the .md; (c') open; the (c') "
        "dichotomy proved; regularised facts/measure quoted."
    )
