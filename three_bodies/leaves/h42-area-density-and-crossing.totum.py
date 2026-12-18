"""Scalar checks for leaf h42-area-density-and-crossing (note 184, section 4).

Joins by reading, not checked here (all listed in h42-area-density-and-crossing.md):
the Darboux split of the averaged chart, the implicit-function bounds with a power
of 1/p that does not depend on the averaging order, the shear form of the graph map,
and the sign of dr/dt. Topology (general position, Schoenflies, Stokes) is a hand
proof in the markdown; totum has no curves or forms, so those steps are `sorry`.
Checked below is only the algebra the proof uses:
  - the pairing of d_t and d_lambda in dI ^ dl, and the expansion on a graph;
  - an error that is a small fixed fraction of the main term keeps the sign;
  - a map near a shear is injective (the scalar inequalities of the proof).
"""

from totum import *


@theorem
def inner_pairing_of_d_t_and_d_lambda():
    """e_t = (dI, dl) = (p^2, 0) and e_lambda = (0, 2 pi): dI ^ dl (e_t, e_lambda) = 2 pi p^2.

    c stands for 2 pi, the length of the mean longitude circle. p2 stands for p^2.
    """
    p2, c = unknown("p2"), unknown("c")
    with given(p2 > 0, c > 0):
        return show(p2 * c - 0 * 0 == c * p2)


@theorem
def graph_pairing_expands_by_bilinearity():
    """Tangent vectors of a graph z = h(lambda, t) with two z coordinates.

    E_t = e_t + a1 z1 + a2 z2 and E_l = e_l + b1 z1 + b2 z2, for an antisymmetric form W
    on the basis (e_t, e_l, z1, z2). Then
      W(E_t, E_l) = W_tl + b1 W_tz1 + b2 W_tz2 + a1 W_z1l + a2 W_z2l + (a1 b2 - a2 b1) W_z1z2.
    In the proof W_tl = 2 pi p^2 exactly (up to p^n), W_z.l is O(p^n), and b = d_lambda h is O(p^J).
    """
    A, C1, C2, B1, B2, D = (unknown(n) for n in ("A", "C1", "C2", "B1", "B2", "D"))
    a1, a2, b1, b2 = (unknown(n) for n in ("a1", "a2", "b1", "b2"))
    # W[i][j] with basis order (t, l, z1, z2), W[j][i] = -W[i][j]
    W = [
        [0, A, C1, C2],
        [-A, 0, -B1, -B2],
        [-C1, B1, 0, D],
        [-C2, B2, -D, 0],
    ]
    u = [1, 0, a1, a2]  # coefficients of E_t on (t, l, z1, z2)
    v = [0, 1, b1, b2]
    total = sum(u[i] * v[j] * W[i][j] for i in range(4) for j in range(4))
    return show(total == A + b1 * C1 + b2 * C2 + a1 * B1 + a2 * B2 + (a1 * b2 - a2 * b1) * D)


@theorem
def a_small_error_keeps_the_density_positive():
    """If |err| <= main/10 and main > 0, then main + err > 0 and main + err <= 11 main / 10.

    main stands for 2 pi p^2 (positive), err for the sum of all error terms.
    """
    main, err = unknown("main"), unknown("err")
    with given(main > 0, err <= main / 10, -err <= main / 10):
        return show(main + err > 0) and show(main + err <= 11 * main / 10)


@theorem
def an_error_of_order_p_to_the_four_is_a_small_fraction_of_p_squared():
    """Write s = p^2. If 0 < s <= 1/100 and 0 <= K <= 10 then K s^2 <= s/10.

    The proof takes the averaging order and the graph order so large that every error is
    K p^m with m >= 4 and a constant K of the band, then p small.
    """
    s, K = unknown("s"), unknown("K")
    with given(s > 0, s <= 1 / 100, K >= 0, K <= 10):
        return show(K * s * s <= s / 10)


@theorem
def a_near_shear_does_not_identify_two_points_when_the_difference_is_small():
    """m = |dl| <= 1/2, n = |dr|, and n <= e (m + n) with 0 <= e <= 1/4. Then 3 n <= m and m + n < 1."""
    m, n, e = unknown("m"), unknown("n"), unknown("e")
    with given(m >= 0, n >= 0, m <= 1 / 2, e >= 0, e <= 1 / 4, n <= e * (m + n)):
        return show(3 * n <= m) and show(m + n < 1)


@theorem
def when_the_first_coordinates_agree_the_second_agree_too():
    """If dl + dr = 0 then n = m. With n <= e (m + n), e <= 1/4, we get n <= 0."""
    m, n, e = unknown("m"), unknown("n"), unknown("e")
    with given(m >= 0, n >= 0, e >= 0, e <= 1 / 4, n == m, n <= e * (m + n)):
        return show(n <= 0)


@theorem
def integer_of_size_below_one_is_zero():
    """An integer k with |k| < 1 is 0 (here k = dl + dr; b4-o-oscillatory-a1-rational-start too)."""
    return sorry("an integer k with |k| < 1 is 0; totum has no integers as a type")


@theorem
def essential_curves_that_do_not_meet_cobound_an_annulus():
    """Two disjoint smooth simple essential curves in an open annulus bound a compact annulus A with boundary chain +-(g - d)."""
    return sorry("Jordan-Schoenflies on the sphere with two punctures, section 5 of the markdown")


@theorem
def the_area_of_that_annulus_is_zero_by_stokes_and_positive_by_density():
    """int_A omega = +-(int_d theta - int_g theta) = 0 by exactness, but int_A omega != 0 since omega has one sign."""
    return inner_pairing_of_d_t_and_d_lambda() and sorry(
        "Stokes on a compact surface with piecewise smooth boundary; exactness of the return on loops is leaf h42-exact-reduced-return"
    )


@theorem
def a_continuous_essential_curve_has_a_smooth_essential_curve_nearby():
    """General position polygon, split at crossings, keep a simple component of nonzero class, round corners."""
    return sorry("splitting at a crossing adds homology classes and removes a self-crossing pair; section 6 of the markdown")
