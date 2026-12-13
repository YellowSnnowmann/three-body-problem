"""Scalar steps of the lemma h44-shadow-and-crossing (see the markdown beside it).

Joins by reading, which no program here checks: the interface hypotheses S1 to S5 and C1 to C2 of the
markdown. They are the form of the exact return map in note 184 sec 3 (S1 to S4), the way the
p^M tube is reached (S5), and the invariant circle of the leaf h43 (C1, C2). Three steps are named
sorries: the mean value form of the w map, the lift and the comparison with the graph orbit in the
cylinder, and the separation of a cylinder by an invariant circle. Every other theorem checks one
real-number step of the markdown and says nothing about dynamics.
"""

from chemlean import *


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
def mean_value_form_of_the_w_map():
    """w' = (D + E) w with |E| <= c1 p^12 + c2 p^M p^9, from y' = D y + r(x,y), y' = h(x') on the graph.

    Not shown here. By hand in the markdown, section 3, from S1 to S4. It needs only that h is C^1 with
    |Dh| <= p^M. No second derivative of h is used.
    """
    return sorry(
        "w_{j+1} = (D(T_j) + E_j) w_j with |E_j| <= c p^9: fundamental theorem of calculus in the"
        " segment s -> h(b)+s w, and invariance y' = h(x') of the graph"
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
    """
    return sorry(
        "if f is a homeomorphism of S^1 x R with f(C) = C, C essential and simple, and f preserves both"
        " ends, then f maps each of the two components of the complement of C onto itself"
    )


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
