"""Exact algebra under the Lipschitz lemma for the exit margin, node S2 of LEAF_B.md.

Joins by reading, not checked here (all are in s2-exit-margin-lipschitz.md):
- Scalar identities stand for vector ones: |r x v|^2 + (r.v)^2 = |r|^2 |v|^2 is the Lagrange
  identity, shown below in the plane (components) and read for space.
- The mean value inequality on a convex set, the gradient formulas, and the chain through the
  norm are calculus, by hand. They are the one `sorry` below.
- The definition of the margin vector (what A(x) asks of R) is not in the repo; see the md.
No source was used. Whittaker and Szebehely were not read.
"""

from chemlean import *

ma, mb, mi, mj, mk = [unknown(s) for s in ("ma", "mb", "mi", "mj", "mk")]
r1, r2, v1, v2, x, y, s, t = [unknown(z) for z in ("r1", "r2", "v1", "v2", "x", "y", "s", "t")]
jc, jx, L, w = [unknown(z) for z in ("jc", "jx", "L", "w")]

kap = mi + mj
kapp = mi + mk
M = mi + mj + mk


@theorem
def the_pair_floor_has_the_inverse_total_mass():
    # n_ab / k_ab = 1 / (m_a + m_b) with n = ma mb / (ma + mb), k = ma mb (G = 1).
    with given(ma > 0, mb > 0):
        n = ma * mb / (ma + mb)
        k = ma * mb
        return show(n / k == 1 / (ma + mb))


@theorem
def lagrange_identity_in_the_plane():
    return show((r1 * v2 - r2 * v1) ** 2 + (r1 * v1 + r2 * v2) ** 2 == (r1**2 + r2**2) * (v1**2 + v2**2))


@theorem
def cauchy_schwarz_for_two_terms():
    # (x s + y t)^2 + (x t - y s)^2 == (x^2 + y^2)(s^2 + t^2): the step |dr||v| + |r||dv|.
    return show((x * s + y * t) ** 2 + (x * t - y * s) ** 2 == (x**2 + y**2) * (s**2 + t**2))


@theorem
def the_two_weights_on_q_add_to_one():
    with given(mi > 0, mj > 0):
        return show(mj / kap + mi / kap == 1)


@theorem
def every_row_of_the_change_has_norm_squared_at_most_two():
    # rows: (1, 0), (a, 1), (-a2, 1) for the three gaps; (b, -c) for R' = |Y'|.
    with given(mi > 0, mj > 0, mk > 0):
        a, a2 = mj / kap, mi / kap
        b, c = mi * M / (kap * kapp), mk / kapp
        return (
            show(1 + a * a <= 2)
            and show(1 + a2 * a2 <= 2)
            and show(b * b + c * c <= 2)
            and show(b * b + c * c < 2)
            and show(b <= 1)
        )


@theorem
def b_is_at_most_one_because_the_product_has_a_spare_term():
    # kappa kappa' - m_i M = m_j m_k >= 0
    with given(mi > 0, mj > 0, mk > 0):
        return show(kap * kapp - mi * M == mj * mk) and show(mj * mk > 0)


@theorem
def one_pair_kinetic_energy_is_at_most_all_of_it():
    # 2T = n u^2 + f V^2 with f > 0 gives n u^2 <= 2T; the same for the primed pair by the metric
    # identity of s2-jacobi-change-map.
    with given(mi > 0, mj > 0, mk > 0):
        n, f = mi * mj / kap, kap * mk / M
        u, V = unknown("u"), unknown("V")
        return show(n * u * u <= n * u * u + f * V * V)


@theorem
def a_margin_at_the_centre_beyond_the_loss_is_a_margin_at_every_point():
    # |j(x) - j(c)| <= L w, j(c) > L w  =>  j(x) > 0.
    with given(jc > L * w, jx >= jc - L * w, L >= 0, w >= 0):
        return show(jx > 0)


@theorem
def the_gradient_bound_and_the_mean_value_inequality():
    return sorry(
        "calculus by hand in the md: gradient of E_pair and of |r x v|^2 on the box, then"
        " |F(x) - F(c)| <= sup |grad F| |x - c| along the segment, which lies in the convex box"
    )
