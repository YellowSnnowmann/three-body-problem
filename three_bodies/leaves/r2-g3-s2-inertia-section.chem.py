"""Leaf r2-g3-s2-inertia-section: the label-free section {I = S}, node S2 of LEAF_B.md.

Joins made by reading, not checked by this program (the md file lists them too):
- Each algebra theorem is one Cartesian component (scalars). The vector case, plane or space,
  follows by summing the components. Read.
- The calculus part (a non-constant analytic function has finitely many zeros on a compact
  interval, analytic flow, analytic implicit function theorem, the extension theorem for
  maximal solutions) is NOT checked here. Each is a named sorry. Textbook, not read.
- The restatement of S1 through I for the repo's end state tree is a named sorry.
No outside paper was read.
"""

from chemlean import *

m1, m2, m3 = [unknown(s, "m", above=0) for s in ("m1", "m2", "m3")]
x1, x2 = unknown("x1"), unknown("x2")
M = m1 + m2 + m3
# centre of mass at 0, one coordinate: m1 x1 + m2 x2 + m3 x3 = 0
x3 = -(m1 * x1 + m2 * x2) / m3
I = m1 * x1**2 + m2 * x2**2 + m3 * x3**2


@theorem
def lagrange_jacobi_form_of_I():
    """M * I = m1 m2 r12^2 + m1 m3 r13^2 + m2 m3 r23^2 when the centre of mass is 0."""
    return show(M * I == m1 * m2 * (x1 - x2) ** 2 + m1 * m3 * (x1 - x3) ** 2 + m2 * m3 * (x2 - x3) ** 2)


@theorem
def split_of_I_for_far_body_three():
    """I = mu_12 r_12^2 + mu_3 R_3^2 with R_3 = x3 - (m1 x1 + m2 x2)/(m1+m2)."""
    mu12 = m1 * m2 / (m1 + m2)
    mu3 = (m1 + m2) * m3 / M
    R3 = x3 - (m1 * x1 + m2 * x2) / (m1 + m2)
    return show(I == mu12 * (x1 - x2) ** 2 + mu3 * R3**2)


@theorem
def far_distance_is_M_over_pair_mass_times_position():
    """R_3 = x3 * M / (m1 + m2) when the centre of mass is 0."""
    R3 = x3 - (m1 * x1 + m2 * x2) / (m1 + m2)
    return show(R3 == x3 * M / (m1 + m2))


@theorem
def the_far_part_is_at_most_I_and_the_pair_part_closes_it():
    """mu_3 R_3^2 <= I <= mu_3 R_3^2 + mu_12 r_12^2 (the right side is an equality)."""
    mu12 = m1 * m2 / (m1 + m2)
    mu3 = (m1 + m2) * m3 / M
    R3 = x3 - (m1 * x1 + m2 * x2) / (m1 + m2)
    return (
        show(mu3 * R3**2 <= I)
        and show(I <= mu3 * R3**2 + mu12 * (x1 - x2) ** 2)
        and show(I - mu3 * R3**2 == mu12 * (x1 - x2) ** 2)
    )


@theorem
def euler_step_for_one_pair():
    """x_i.(x_j - x_i) + x_j.(x_i - x_j) = -(x_i - x_j)^2, per component: sum x.F = V."""
    return show(x1 * (x2 - x1) + x2 * (x1 - x2) == -((x1 - x2) ** 2))


@theorem
def second_derivative_is_two_T_plus_two_E():
    """I'' = 4T + 2V and E = T + V give I'' = 2T + 2E = 2T - 2W for W = -E."""
    T, V = unknown("T"), unknown("V")
    E = T + V
    W = -E
    return show(4 * T + 2 * V == 2 * T + 2 * E) and show(2 * T + 2 * E == 2 * T - 2 * W)


@theorem
def a_pair_is_closer_than_three_times_its_mass_product_over_W():
    """If U >= W with U = a + b + c (the three pair potentials), then one pair potential is >= W/3.

    Used with a = m_i m_j / r_ij: that pair (largest potential term, not necessarily the closest) has r_ij <= 3 m_i m_j / W.
    """
    a, b, c, W = [unknown(s) for s in ("a", "b", "c", "W")]
    with given(a + b + c >= W, a < W / 3, b < W / 3):
        return show(c >= W / 3)


@theorem
def lagrange_equilateral_has_T_equal_W():
    """Rigid equilateral rotation: m each, side a, omega^2 = 3 m / a^3, circumradius^2 = a^2/3.

    Then T = W exactly, so I'' = 2T - 2W = 0 with L != 0. This refutes 'I constant excludes
    L != 0' in the statement.
    """
    m, a = unknown("m", "m", above=0), unknown("a", "m", above=0)
    rho2 = a**2 / 3
    om2 = 3 * m / a**3
    T = 3 * m * rho2 * om2 / 2
    U = 3 * m * m / a
    E = T - U
    return show(T == -E)


@theorem
def implicit_differentiation_is_a_one_line_division():
    """F(tau(y), y) = 0 gives F_t * dtau + F_y * v = 0, so dtau = -(F_y v) / F_t if F_t != 0."""
    Ft, Fyv, dtau = unknown("Ft"), unknown("Fyv"), unknown("dtau")
    with given(Ft != 0, Ft * dtau + Fyv == 0):
        return show(dtau == -Fyv / Ft)


@theorem
def one_dimensional_critical_values_are_countable():
    """For a non-constant real analytic I on [0, T*): the set of values I(t) with I'(t) = 0 is countable."""
    return sorry(
        "a real analytic function that is not identically zero has finitely many zeros on a compact "
        "interval, so I' (analytic, not identically zero) has finitely many zeros on each [0, T_n]; "
        "exhaust [0, T*) by T_n; a countable union of finite sets is countable"
    )


@theorem
def analytic_flow_and_implicit_function_theorem():
    """The flow is real analytic in (t, y) on its open domain; the implicit function theorem is analytic."""
    return sorry("textbook: analytic dependence on initial data, and the analytic implicit function theorem")


@theorem
def a_bounded_orbit_ending_in_finite_time_comes_close():
    """If T* < infinity and the positions stay bounded, then min r_ij(t_n) -> 0 along some t_n -> T*."""
    return sorry(
        "extension theorem for maximal solutions: leaving every compact of the non-collision set; "
        "bounded positions and bounded 1/min r would bound U, hence T = E + U, hence the velocities"
    )


@theorem
def end_state_trips_restated_through_I():
    """The repo's trips beyond S1 in R_far become trips above a level S of I, with the same turns."""
    return sorry(
        "hand join: the end state tree (the_end_state.chem.py, fact_what_is_left.chem.py) states S1 on "
        "R of the far body; the comparison in part (d) turns it into a level of I, but the equivalence "
        "of the trip sequences is not shown here"
    )
