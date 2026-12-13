"""Scalar checks for leaf h312-closest-pair-trap (the closest-pair trap of H31).

Joins by reading (no program here checks them; each is a named sorry below):
  J1  the Jacobi form of the energy and spin, E = T - U with
      T = |u|^2/2 + rho |V|^2/2 and U = 1/r12 + lam*a/r13 + lam*b/r23, and
      L = s + rho h with |L| <= D (|u| + rho |V|), D the largest gap;
  J2  the three gaps are the sides of a triangle in space;
  J3  continuity of the gaps in time, so a closest-pair label can change
      only at a tie of two smallest gaps.
The files prove no dynamical claim beyond the lemma in the markdown note.

Unknown names: lam = gamma/nu, rho = lam/K, kap = sqrt(K), P = 1/p.
"""

from chemlean import *

lam, rho, kap, P = (unknown(n) for n in ("lam", "rho", "kap", "P"))
al, be = unknown("al"), unknown("be")


@theorem
def potential_is_at_most_one_plus_lam():
    """U <= 1 + lam when all gaps are >= 1 (x = 1/gap lies in (0,1])."""
    x12, x13, x23 = unknown("x12"), unknown("x13"), unknown("x23")
    with given(lam > 0, al > 0, al < 1):
        be = 1 - al
        with given(x12 > 0, x12 <= 1, x13 > 0, x13 <= 1, x23 > 0, x23 <= 1):
            U = x12 + lam * al * x13 + lam * be * x23
            return show(U <= 1 + lam)


@theorem
def potential_is_at_most_one_plus_lam_over_the_smallest_gap():
    """With y = 1/gmin >= every x_i, U <= (1+lam) y."""
    y, x12, x13, x23 = (unknown(n) for n in ("y", "x12", "x13", "x23"))
    with given(lam > 0, al > 0, al < 1, y > 0):
        be = 1 - al
        with given(x12 > 0, x12 <= y, x13 > 0, x13 <= y, x23 > 0, x23 <= y):
            U = x12 + lam * al * x13 + lam * be * x23
            return show(U <= (1 + lam) * y)


@theorem
def kinetic_energy_is_at_most_one_plus_lam():
    """E <= -1/2 + e, e <= 1/4, U <= 1+lam, T = E+U give T <= 1+lam."""
    E, e, U, T = (unknown(n) for n in ("E", "e", "U", "T"))
    with given(lam > 0, e >= 0, e <= 1 / 4, E <= -1 / 2 + e, T == E + U, U <= 1 + lam):
        return show(T <= 1 + lam) and show(T <= 3 / 4 + lam)


@theorem
def smallest_gap_is_at_most_four_times_one_plus_lam():
    """-E >= 1/4, T >= 0, U <= (1+lam)/gmin give gmin <= 4(1+lam).

    Written with y = 1/gmin > 0:  y*(1+lam) >= U = T - E >= 1/4.
    Then gmin = 1/y <= 4 (1+lam), i.e. 1 <= 4 (1+lam) y.
    """
    E, T, U, y = (unknown(n) for n in ("E", "T", "U", "y"))
    with given(lam > 0, y > 0, E <= -1 / 4, T >= 0, T == E + U, U <= (1 + lam) * y):
        return show(1 <= 4 * (1 + lam) * y)


@theorem
def spin_bound_gives_diameter_bound():
    """L <= D (x + rho y) and x^2 + rho y^2 <= 2W give L^2 <= 2 (1+rho) W D^2.

    Here x = |u|, y = |V|, W = 1 + lam, D = the largest gap.
    """
    x, y, D, L, W = (unknown(n) for n in ("x", "y", "D", "L", "W"))
    with given(rho > 0, x >= 0, y >= 0, D >= 0, L >= 0, W > 0):
        with given(L <= D * (x + rho * y), x**2 + rho * y**2 <= 2 * W):
            cs = (x + rho * y) ** 2 <= (1 + rho) * (x**2 + rho * y**2)
            return show(cs) and show(L**2 <= 2 * (1 + rho) * W * D**2)


@theorem
def second_smallest_gap_is_at_least_half_the_diameter():
    """Triangle: g3 <= g1 + g2 with g1 <= g2 gives 2 g2 >= g3."""
    g1, g2, g3 = (unknown(n) for n in ("g1", "g2", "g3"))
    with given(g1 <= g2, g2 <= g3, g3 <= g1 + g2):
        return show(2 * g2 >= g3)


@theorem
def no_tie_for_small_p():
    """If g1 <= 4(1+lam), g3 >= c2 P and P > 8(1+lam)/c2 then g2 > g1."""
    g1, g2, g3, c2 = (unknown(n) for n in ("g1", "g2", "g3", "c2"))
    ex = [lam == 1, c2 == 1, P == 100, g1 == 1, g2 == 60, g3 == 100]
    hyp = [lam > 0, c2 > 0, P > 0, g1 <= 4 * (1 + lam), g3 >= c2 * P]
    with given(*hyp, c2 * P > 8 * (1 + lam), 2 * g2 >= g3, example=ex):
        return show(g2 > g1)


@theorem
def spin_of_the_pair_is_bounded_and_h_is_near_sqrtK_over_p():
    """|L| = rho kap P, L = s + rho h  give  |H - kap P| <= sbar/rho.

    sbar bounds |s| <= r |u| <= rbar ubar.
    """
    s, H, rbar, ubar, r, u = (unknown(n) for n in ("s", "H", "rbar", "ubar", "r", "u"))
    ex = [rho == 1, kap == 1, P == 10, s == 1, H == 10, r == 1, u == 1, rbar == 1, ubar == 1]
    sbar = rbar * ubar
    hyp = [rho > 0, kap > 0, P > 0, s >= 0, H >= 0, r >= 0, u >= 0, r <= rbar, u <= ubar]
    with given(*hyp, s <= r * u, rho * H >= rho * kap * P - s, rho * H <= rho * kap * P + s, example=ex):
        return show(rho * (H - kap * P) >= -sbar) and show(rho * (H - kap * P) <= sbar)


@theorem
def distance_from_pair_centre_is_large():
    """D <= R + rbar and D >= c2 P give R >= c2 P - rbar."""
    D, R, rbar, c2 = (unknown(n) for n in ("D", "R", "rbar", "c2"))
    with given(D <= R + rbar, D >= c2 * P):
        return show(R >= c2 * P - rbar)


@theorem
def the_closest_pair_is_the_same_at_every_time_of_the_prefix():
    """Chain: the scalar steps above, then a continuity step."""
    return (
        potential_is_at_most_one_plus_lam()
        and potential_is_at_most_one_plus_lam_over_the_smallest_gap()
        and kinetic_energy_is_at_most_one_plus_lam()
        and smallest_gap_is_at_most_four_times_one_plus_lam()
        and spin_bound_gives_diameter_bound()
        and second_smallest_gap_is_at_least_half_the_diameter()
        and no_tie_for_small_p()
        and sorry("J1: Jacobi form E = T - U and |L| <= D(|u| + rho|V|) with D the largest gap")
        and sorry("J2: the three gaps satisfy the triangle inequality")
        and sorry("J3: gaps are continuous in time on the connected prefix, so the label of "
                  "the unique smallest gap, being locally constant, is constant")
    )
