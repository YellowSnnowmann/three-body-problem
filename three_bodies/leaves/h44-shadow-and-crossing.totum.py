"""Scalar steps of the lemma h44-shadow-and-crossing (see the markdown beside it).

Joins by reading, which no program here checks: the interface hypotheses S1 to S5 and C1 to C2 of the
markdown. They are the form of the exact return map in note 184 sec 3 (S1 to S4), the way the
p^M tube is reached (S5), and the invariant circle of the leaf h43 (C1, C2). And, since 2026-12-17,
the reading of the mean value form of the w map (V1 to V4, markdown section 3):
  V1  for 0 <= s <= 1 the point h(x) + s w = (1 - s) h(x) + s y_j lies in |y| <= 1 (the ball is
      convex, |h| <= p^M <= 1 by S3, |y_j| <= 1 by S5), so S2 holds along the segment;
  V2  z(s) = Psi_i(s w) - s D_i w_i has the rate ((dPsi(s w) - D) w)_i (the chain rule; h is C^1
      by S3, F and r are smooth), with dPsi(v) = D + d_y r(x, h+v) - Dh(F(x, h+v)) d_y F(x, h+v);
  V3  that rate is at most |dPsi(s w) - D| |w| in size (max norm), and
      |dPsi - D| <= |d_y r| + |Dh| |d_y F| (operator norms), with the sizes of S2 and S3;
  V4  z(0) = Psi_i(0) = 0 by the exact invariance S3, and z(1) = w_{j+1,i} - D_i w_{j,i};
  V5  the separation by an invariant circle is the step of leaf h5-graph-crossing-contradiction
      `the_circle_separates_the_two_ends_of_the_extended_cylinder`: an end-preserving
      homeomorphism of the cylinder (R x S^1 there) that keeps an essential circle maps each side
      to itself; "preserves both ends" means the same there (a neighbourhood of each end goes
      into a neighbourhood of that end). If it is read only for a circle that is a graph, as h5's
      own circle is, it still covers ours: the circle of C1 is h43's graph r = psi(lambda), and as
      R is strictly monotone in t at each lambda (hypothesis R), it is a graph T = c(lambda) of a
      continuous function.
Besides the interface (the sorry `the_interface_hypotheses_S_and_C`), one step is a named sorry
here: the lift and the comparison with the graph orbit in the cylinder. Shown or called since
2026-12-17: the mean value form of the w map (the mean value inequality of leaf
h44-tube-entry-growth, `lasts`, with V1 to V4), and the separation of a cylinder by an invariant
circle (the same step of leaf h5-graph-crossing-contradiction, with V5).
Every other theorem checks one real-number step of the markdown and says nothing about dynamics.
"""

from totum import *

_h44_tube = use("h44-tube-entry-growth")
_h5_graph = use("h5-graph-crossing-contradiction")


@theorem
def unstable_dominance_persists_one_step():
    """Rows u' >= (1+a)u - b*m and s' <= (1-a)s + b*m with m = max(u, s) = u. Then u2 >= (1+a-b)u and s2 <= u2.."""
    a, b, u, s, u2, s2 = (unknown(x) for x in ("a", "b", "u", "s", "u2", "s2"))
    with given(a > b, b >= 0, a < 1, u >= s, s >= 0, u2 >= (1 + a) * u - b * u, s2 <= (1 - a) * s + b * u):
        return show(u2 >= (1 + a - b) * u) and show(s2 <= u2)


@theorem
def stable_dominance_persists_backward_and_decays():
    """If s >= u then s' <= (1-a+b)s, so s >= (1+a-b)s': the stable size shrinks forward by 1-c, c = a-b."""
    a, b, u, s, s2 = (unknown(x) for x in ("a", "b", "u", "s", "s2"))
    with given(a > b, b >= 0, a < 1, s >= u, u >= 0, s2 <= (1 - a) * s + b * s, s2 >= 0):
        c = a - b
        return show(s2 <= (1 - c) * s) and show((1 + c) * s2 <= s)


@theorem
def a_vanishing_vector_stays_vanishing_in_both_types():
    """If the dominant size is zero, so is the other one: u >= s >= 0 and u = 0 give s = 0."""
    u, s = unknown("u"), unknown("s")
    with given(u >= s, s >= 0, u <= 0):
        return show(s <= 0)


@theorem
def error_recurrence_normalised_by_the_envelope():
    """delta' <= L delta + beta r with r = (1+a)^-1 per step gives nu' <= q nu + beta/(1+a) for nu = delta (1+a)^k.

    Here delta' = delta_{j+1}, nu = delta_j (1+a)^(n-j), nu' = delta_{j+1} (1+a)^(n-j-1), and
    the injection is beta (1+a)^-(n-j) at node j. Multiply by (1+a)^(n-j-1).
    """
    a, bb, beta, d, d2, E, R = (unknown(x) for x in ("a", "bb", "beta", "d", "d2", "E", "R"))
    with given(a > bb, bb >= 0, beta >= 0, d >= 0, E > 0, R > 0, R * E * (1 + a) == 1, d2 <= (1 + bb) * d + beta * R,
               example=[a == 1, bb == 0, beta == 0, d == 0, d2 == 0, E == 1, R == 1 / 2]):
        # E stands for (1+a)^(n-j-1) and R for its reciprocal over (1+a): nu = d E (1+a), nu' = d2 E.
        q = (1 + bb) / (1 + a)
        return show(d2 * E <= q * (d * E * (1 + a)) + beta / (1 + a))


@theorem
def the_normalised_error_stays_below_the_geometric_bound():
    """Start with zero error. Each step may inject a different amount. Then (1-q) nu <= b at every length."""
    q, b, e, after = (unknown(x) for x in ("q", "b", "e", "after"))
    with given(q >= 0, q < 1, b >= 0):
        return repeats(
            [(e, after)],
            start=[(e, 0)],
            keeps=[(1 - q) * e <= b],
            new=[after],
            each=[after <= q * e + b],
        )


@theorem
def the_end_error_is_beta_over_the_gap():
    """From (1-q) nu <= beta/(1+a) with q = (1+bb)/(1+a): (a-bb) nu <= beta, so nu <= beta/(a-bb)."""
    a, bb, beta, nu, Q = (unknown(x) for x in ("a", "bb", "beta", "nu", "Q"))
    with given(a > bb, bb >= 0, beta >= 0, nu >= 0, Q > 0, Q * (1 + a) == 1,
               (1 - (1 + bb) * Q) * nu <= beta * Q,
               example=[a == 1, bb == 0, beta == 1, nu == 0, Q == 1 / 2]):
        return show((a - bb) * nu <= beta)


@theorem
def error_size_in_powers_of_p():
    """beta = c p^9 C and gap a-bb >= k p^5 / 2 give an end error at most 2 c C p^4 / k.

    Scalar: with k > 0, p > 0, c >= 0, C >= 0, and (a - bb) * nu <= c p^9 C, (a-bb) >= k p^5/2.
    """
    p, k, c, C, g, nu = (unknown(x) for x in ("p", "k", "c", "C", "g", "nu"))
    with given(p > 0, k > 0, c >= 0, C >= 0, nu >= 0, g >= k * p**5 / 2, g * nu <= c * p**9 * C):
        return show(k * p**5 * nu <= 2 * c * p**9 * C) and show(k * nu <= 2 * c * p**4 * C)


@theorem
def the_strip_and_the_ends_are_far_apart_in_r():
    """If r changes at rate at least sigma/p^3 per unit of t (written as dr p^3 >= rate D), and the t distance is at least D, r moves by more than 4."""
    p, sigma, D, rate, dr = (unknown(x) for x in ("p", "sigma", "D", "rate", "dr"))
    with given(p > 0, sigma > 0, D > 0, rate >= sigma, dr * p**3 >= rate * D, p**3 < sigma * D / 4,
               example=[p == 1 / 10, sigma == 1, D == 1, rate == 1, dr == 1000]):
        return show(dr > 4)


@theorem
def a_t_error_of_p4_does_not_change_the_side():
    """The graph orbit is within e <= p^4 of the actual end in t. If the actual end is at distance D1 from the middle, so is the graph end, up to e."""
    p, D1, e = (unknown(x) for x in ("p", "D1", "e"))
    with given(p > 0, p < 1, e >= 0, e <= p**4, D1 >= 1, p**3 < 1 / 4):
        return show(D1 - e >= 1 / 2) and show(p**4 < p**3)


@theorem
def the_slope_of_the_w_map_is_within_b_of_d():
    """|dPsi(v) - D| <= |d_y r| + |Dh| |d_y F| <= c p^12 + p^M c p^9 <= 2 c p^9 = b (S2, S3, V3).

    ry, dh and fy stand for |d_y r|, |Dh| and |d_y F| at one point of the segment (V1), and q for
    p^M, which is at most 1 since p < 1.
    """
    c, p, q, ry, dh, fy = (unknown(n) for n in ("c", "p", "q", "ry", "dh", "fy"))
    with given(
        c >= 0,
        p > 0,
        p <= 1,
        q >= 0,
        q <= 1,
        ry >= 0,
        dh >= 0,
        fy >= 0,
        ry <= c * p**12,
        dh <= q,
        fy <= c * p**9,
    ):
        return show(ry + dh * fy <= c * p**12 + q * c * p**9) and show(
            c * p**12 + q * c * p**9 <= 2 * c * p**9
        )


@theorem
def an_unstable_entry_grows_by_its_rate_less_the_coupling():
    """|w'_i - d w_i| <= b m and |d| >= 1 + a give |w'_i| >= (1 + a) |w_i| - b m: an unstable row.

    w and wn are the entry i of w_j and of w_{j+1}, d = D_i and m = |w_j|. S1 gives
    |d| >= 1/(1 - a), and 1/(1 - a) >= 1 + a for 0 < a < 1. The cases are the signs of d and of w.
    In each, wn or -wn, as written, is at most the size of wn, and the size of w is w or -w.
    """
    w, wn, d, a, b, m = (unknown(n) for n in ("w", "wn", "d", "a", "b", "m"))
    with given(a > 0, a < 1):
        gap = show(1 / (1 - a) >= 1 + a)
    with given(a > 0, b >= 0, m >= 0, wn - d * w <= b * m, d * w - wn <= b * m):
        with given(d >= 1 + a, w >= 0):
            up = show(wn >= (1 + a) * w - b * m)
        with given(d >= 1 + a, w <= 0):
            up = up and show(-wn >= (1 + a) * (-w) - b * m)
        with given(-d >= 1 + a, w >= 0):
            up = up and show(-wn >= (1 + a) * w - b * m)
        with given(-d >= 1 + a, w <= 0):
            up = up and show(wn >= (1 + a) * (-w) - b * m)
    return gap and up


@theorem
def a_stable_entry_shrinks_by_its_rate_plus_the_coupling():
    """|w'_i - d w_i| <= b m and |d| <= 1 - a give |w'_i| <= (1 - a) |w_i| + b m: a stable row.

    Names as above. The cases are the signs of w; in each, both wn and -wn are bounded.
    """
    w, wn, d, a, b, m = (unknown(n) for n in ("w", "wn", "d", "a", "b", "m"))
    with given(
        a > 0,
        a < 1,
        b >= 0,
        m >= 0,
        wn - d * w <= b * m,
        d * w - wn <= b * m,
        d <= 1 - a,
        -d <= 1 - a,
    ):
        with given(w >= 0):
            down = show(wn <= (1 - a) * w + b * m) and show(-wn <= (1 - a) * w + b * m)
        with given(w <= 0):
            down = (
                down
                and show(wn <= (1 - a) * (-w) + b * m)
                and show(-wn <= (1 - a) * (-w) + b * m)
            )
    return down


@theorem
def mean_value_form_of_the_w_map():
    """w' = (D + E) w with |E| <= c1 p^12 + c2 p^M p^9, from y' = D y + r(x,y), y' = h(x') on the graph.

    By hand in the markdown, section 3, from S1 to S4. It needs only that h is C^1 with
    |Dh| <= p^M. No second derivative of h is used. Shown since 2026-12-17, in the form Claim A
    uses: for every entry i, |w_{j+1,i} - D_i w_{j,i}| <= (c p^12 + p^M c p^9) |w_j| <= b |w_j|
    with b = 2 c p^9, and so the rows. The mean value step is
    `a_component_with_a_bounded_rate_moves_at_most_the_bound` of leaf h44-tube-entry-growth
    (`lasts`: if z' = g with |g| <= M at every s, then |z(s) - z(0)| <= M s), read with V1 to V4
    of the module docstring: s runs from 0 to 1, z(s) = Psi_i(s w) - s D_i w_i, g is its rate,
    and M = (c p^12 + p^M c p^9) |w_j| by `the_slope_of_the_w_map_is_within_b_of_d`. At s = 1 this
    is the bound on the entry, and the two row theorems give the rows of Claim A. In matrix form
    it is w_{j+1} = (D + E_j) w_j with |E_j| at most that bound in the max norm: take
    E_j = e sgn(w_{j,k}) e_k^T / |w_j|, with e = w_{j+1} - D w_j and k an entry of largest size
    (E_j = 0 if w_j = 0, as then w_{j+1} = Psi(0) = 0).
    """
    return (
        _h44_tube.a_component_with_a_bounded_rate_moves_at_most_the_bound()
        and the_slope_of_the_w_map_is_within_b_of_d()
        and an_unstable_entry_grows_by_its_rate_less_the_coupling()
        and a_stable_entry_shrinks_by_its_rate_plus_the_coupling()
    )


@theorem
def the_graph_orbit_and_the_cylinder_lift():
    """The base map f_h is a homeomorphism of the cylinder with D f_h = I + E, |E| <= c p^9 < 1.

    Not shown here. Lipschitz constants 1+c p^9 and 1/(1-c p^9) come from the mean value inequality on the
    universal cover. The lift is the lift of note 184 sec 3.
    """
    return sorry(
        "f_h(x) = F_x(x,h(x)) is a homeomorphism of the cylinder, with Lipschitz constants 1 + c p^9 and"
        " 1/(1 - c p^9) for it and its inverse on the lift, and it moves T by at most 1"
    )


@theorem
def an_invariant_essential_circle_in_the_strip_separates_the_ends():
    """A homeomorphism of the cylinder that keeps a separating circle C and the ends keeps each side.

    Not shown here. Plane topology: Jordan separation for an essential simple closed curve on a cylinder,
    the image of a component is a component, and a neighbourhood of an end goes into itself.
    It is the step `the_circle_separates_the_two_ends_of_the_extended_cylinder` of leaf
    h5-graph-crossing-contradiction (a sorry there: Jordan separation of the cylinder by an
    essential circle), which this calls since 2026-12-17, read with V5 of the module docstring.
    """
    return _h5_graph.the_circle_separates_the_two_ends_of_the_extended_cylinder()


@theorem
def the_interface_hypotheses_S_and_C():
    """S1 to S5 of the markdown (note 184 sec 3 and 5) and C1, C2 (the leaf h43).

    Not shown. Hand arguments in note 184 and the leaf h43-herman-hypotheses-and-separation (not rechecked here;
    its statement only is used).
    """
    return sorry(
        "S1 to S5: the form y' = D(T)y + r(x,y), x' = F(x,y) of note 184 sec 3 with the stated bounds, the"
        " exactly invariant C^5 graph h, and the p^M tube after trimming; C1, C2: an f_h invariant"
        " essential circle in |r| <= 1 on the extended cylinder"
    )
