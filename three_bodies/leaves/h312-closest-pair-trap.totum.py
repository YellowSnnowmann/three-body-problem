"""Scalar and vector checks for leaf h312-closest-pair-trap (the closest-pair trap of H31).

Joins by reading (no program here checks them):
  J1a the physical energy and spin are the Jacobi forms
      E = T - U with T = |u|^2/2 + rho |V|^2/2 and U = 1/r12 + lam*a/r13 + lam*b/r23,
      and L = s + rho h with s = q x u, h = Y x V, and the position geometry
      Y = al (x3 - x1) + be (x3 - x2), |q| = r12. Since 2026-12-17 this is h11's checked
      `jacobi_energy_and_spin_are_the_notes` (the same E, L, weights and Y, for every masses).
      Read: the names. Here lam = lambda = gamma/nu, al = alpha, be = beta = 1 - al, and h11's
      own readings (units, centre-of-mass frame, sizes), listed at the top of h11.
  J3 continuity of the gaps in time, so a closest-pair label can change
      only at a tie of two smallest gaps. Since 2026-12-17 this is h11's
      `nearest_pair_tie_is_an_interval_crossing`, the same claim. It rests on the intermediate
      value theorem, J5 of b4-f-foundations-validated-tracking, a named textbook sorry, with the
      reading at the top of h11. Here no tie occurs (`no_tie_for_small_p`), so the label is
      constant on the prefix.

The vector part of J1 is mechanized: the Jacobi split of the kinetic energy,
the angular-momentum bound |L| <= D (|u| + rho |V|) from cross products, and
the centre-offset bound |Y| <= al r13 + be r23. J2, the three gap triangle
inequalities, is mechanized for edge vectors whose third side is their sum.
The files prove no dynamical claim beyond the lemma in the markdown note.

Unknown names: lam = gamma/nu, rho = lam/K, kap = sqrt(K), P = 1/p.
"""

from totum import *

_h11 = use("h11-diameter-from-spin")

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


# ----- vectors: the Jacobi energy split -----
vi1, vi2, vi3 = unknown("vi1"), unknown("vi2"), unknown("vi3")
vj1, vj2, vj3 = unknown("vj1"), unknown("vj2"), unknown("vj3")
vk1, vk2, vk3 = unknown("vk1"), unknown("vk2"), unknown("vk3")
mi, mj, mk = unknown("mi"), unknown("mj"), unknown("mk")
vi, vj, vk = vector(vi1, vi2, vi3), vector(vj1, vj2, vj3), vector(vk1, vk2, vk3)


@theorem
def jacobi_kinetic_split():
    """The total kinetic energy is the Jacobi form sum m_a |v_a|^2 = n |q'|^2 + f |Y'|^2.

    q = x_j - x_i, Y = x_k - c_ij, n = mi mj / (mi+mj), f = mk (mi+mj)/(mi+mj+mk),
    with the common centre at rest. A polynomial identity in the components.
    """
    with given(
        mi > 0, mj > 0, mk > 0,
        mi * vi1 + mj * vj1 + mk * vk1 == 0,
        mi * vi2 + mj * vj2 + mk * vk2 == 0,
        mi * vi3 + mj * vj3 + mk * vk3 == 0,
        example=[mi == 1, mj == 1, mk == 1, vi1 == 1, vi2 == 0, vi3 == 0,
                 vj1 == -1, vj2 == 0, vj3 == 0, vk1 == 0, vk2 == 0, vk3 == 0],
    ):
        Mp = mi + mj
        M = mi + mj + mk
        n = mi * mj / Mp
        f = mk * Mp / M
        q = vj - vi
        Y = vector(
            vk1 - (mi * vi1 + mj * vj1) / Mp,
            vk2 - (mi * vi2 + mj * vj2) / Mp,
            vk3 - (mi * vi3 + mj * vj3) / Mp,
        )
        left = mi * norm_squared(vi) + mj * norm_squared(vj) + mk * norm_squared(vk)
        right = n * norm_squared(q) + f * norm_squared(Y)
        return show(left == right)


# ----- vectors: the angular-momentum bound |s + rho h| <= D (|u| + rho |V|) -----
q1, q2, q3 = unknown("q1"), unknown("q2"), unknown("q3")
u1, u2, u3 = unknown("u1"), unknown("u2"), unknown("u3")
Y1, Y2, Y3 = unknown("Y1"), unknown("Y2"), unknown("Y3")
V1, V2, V3 = unknown("V1"), unknown("V2"), unknown("V3")
S1, S2, S3 = unknown("S1"), unknown("S2"), unknown("S3")
h1, h2, h3 = unknown("h1"), unknown("h2"), unknown("h3")
Db = unknown("Db")
qv, uv = vector(q1, q2, q3), vector(u1, u2, u3)
Yv, Vv = vector(Y1, Y2, Y3), vector(V1, V2, V3)
Sv, hv = vector(S1, S2, S3), vector(h1, h2, h3)
rho_hv = vector(rho * h1, rho * h2, rho * h3)


@theorem
def cross_norm_product():
    """|q x u| <= |q| |u|, from Lagrange's identity and dot(q,u)^2 >= 0."""
    return show(sqrt(norm_squared(cross(qv, uv)))
                <= sqrt(norm_squared(qv)) * sqrt(norm_squared(uv)))


@theorem
def cross_norm_le_D():
    """|q x u| <= D |u| when |q| <= D, D >= 0."""
    with given(norm_squared(qv) <= Db * Db, Db >= 0, norm_squared(uv) >= 0):
        return show(sqrt(norm_squared(cross(qv, uv))) <= Db * sqrt(norm_squared(uv)),
                    using=[cross_norm_product])


@theorem
def scaled_norm():
    """|rho h| <= rho |h| when rho >= 0."""
    with given(rho >= 0):
        return show(sqrt(norm_squared(rho_hv)) <= rho * sqrt(norm_squared(hv)))


@theorem
def sum_triangle():
    """|S + rho h| <= |S| + |rho h|, the triangle inequality in space."""
    with given(rho >= 0):
        return show(sqrt(norm_squared(Sv + rho_hv))
                    <= sqrt(norm_squared(Sv)) + sqrt(norm_squared(rho_hv)))


@theorem
def angular_sum_bound():
    """|S + rho h| <= D (|u| + rho |V|) from the two cross bounds."""
    with given(sqrt(norm_squared(Sv)) <= Db * sqrt(norm_squared(uv)),
               sqrt(norm_squared(hv)) <= Db * sqrt(norm_squared(Vv)),
               rho >= 0, Db >= 0):
        return show(sqrt(norm_squared(Sv + rho_hv))
                    <= Db * (sqrt(norm_squared(uv)) + rho * sqrt(norm_squared(Vv))),
                    using=[scaled_norm, sum_triangle])


@theorem
def angular_momentum_bound():
    """|q x u + rho Y x V| <= D (|u| + rho |V|) when |q| <= D and |Y| <= D.

    This is the J1 spin bound: L = s + rho h, s = q x u, h = Y x V.
    """
    sq1 = q2 * u3 - q3 * u2
    sq2 = q3 * u1 - q1 * u3
    sq3 = q1 * u2 - q2 * u1
    hh1 = Y2 * V3 - Y3 * V2
    hh2 = Y3 * V1 - Y1 * V3
    hh3 = Y1 * V2 - Y2 * V1
    cross_q_u = vector(sq1, sq2, sq3)
    rho_cross_Y_V = vector(rho * hh1, rho * hh2, rho * hh3)
    with given(norm_squared(qv) <= Db * Db, norm_squared(Yv) <= Db * Db, Db >= 0, rho >= 0):
        return show(sqrt(norm_squared(cross_q_u + rho_cross_Y_V))
                    <= Db * (sqrt(norm_squared(uv)) + rho * sqrt(norm_squared(Vv))),
                    using=[
                        cross_norm_le_D,
                        cross_norm_le_D.where([(q1, Y1), (q2, Y2), (q3, Y3),
                                               (u1, V1), (u2, V2), (u3, V3)]),
                        angular_sum_bound.where([(S1, sq1), (S2, sq2), (S3, sq3),
                                                 (h1, hh1), (h2, hh2), (h3, hh3)]),
                    ])


# ----- vectors: the centre offset |Y| <= al r13 + be r23 -----
a1, a2, a3 = unknown("a1"), unknown("a2"), unknown("a3")
b1, b2, b3 = unknown("b1"), unknown("b2"), unknown("b3")
ga, gb = unknown("ga"), unknown("gb")
av, bv = vector(a1, a2, a3), vector(b1, b2, b3)


@theorem
def centre_offset_bound():
    """|ga a + gb b| <= ga |a| + gb |b| for ga, gb >= 0.

    With a = x3 - x1, b = x3 - x2, ga = al, gb = be this is |Y| <= al r13 + be r23.
    """
    Ygeo = vector(ga * a1 + gb * b1, ga * a2 + gb * b2, ga * a3 + gb * b3)
    with given(ga >= 0, gb >= 0):
        return show(
            sqrt(norm_squared(Ygeo)) <= ga * sqrt(norm_squared(av)) + gb * sqrt(norm_squared(bv))
        )


# ----- vectors: the gap triangle inequalities -----
e11, e12, e13 = unknown("e11"), unknown("e12"), unknown("e13")
e21, e22, e23 = unknown("e21"), unknown("e22"), unknown("e23")
e1v, e2v = vector(e11, e12, e13), vector(e21, e22, e23)


@theorem
def norm_sum_le():
    """|e1 + e2| <= |e1| + |e2|, the triangle inequality for two edge vectors."""
    return show(sqrt(norm_squared(e1v + e2v))
                <= sqrt(norm_squared(e1v)) + sqrt(norm_squared(e2v)))


@theorem
def gap_triangle():
    """The three gaps of a triangle satisfy all three triangle inequalities.

    The third side is the vector sum of the other two; the gaps are g1 = |e1|,
    g2 = |e2|, g3 = |e1 + e2|.
    """
    e3v = e1v + e2v
    g1 = sqrt(norm_squared(e1v))
    g2 = sqrt(norm_squared(e2v))
    g3 = sqrt(norm_squared(e3v))
    return (
        show(g3 <= g1 + g2, using=[norm_sum_le])
        and show(g1 <= g2 + g3,
                 using=[norm_sum_le.where([(e11, e11 + e21), (e12, e12 + e22), (e13, e13 + e23),
                                           (e21, -e21), (e22, -e22), (e23, -e23)])])
        and show(g2 <= g1 + g3,
                 using=[norm_sum_le.where([(e11, e11 + e21), (e12, e12 + e22), (e13, e13 + e23),
                                           (e21, -e11), (e22, -e12), (e23, -e13)])])
    )


@theorem
def the_closest_pair_is_the_same_at_every_time_of_the_prefix():
    """Chain: the scalar steps above, the mechanized vector joins, then J1a and J3 from h11."""
    return (
        potential_is_at_most_one_plus_lam()
        and potential_is_at_most_one_plus_lam_over_the_smallest_gap()
        and kinetic_energy_is_at_most_one_plus_lam()
        and smallest_gap_is_at_most_four_times_one_plus_lam()
        and spin_bound_gives_diameter_bound()
        and second_smallest_gap_is_at_least_half_the_diameter()
        and no_tie_for_small_p()
        and jacobi_kinetic_split()
        and angular_momentum_bound()
        and centre_offset_bound()
        and gap_triangle()
        and _h11.jacobi_energy_and_spin_are_the_notes()
        and _h11.nearest_pair_tie_is_an_interval_crossing()
    )
