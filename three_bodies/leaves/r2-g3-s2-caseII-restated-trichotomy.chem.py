"""Leaf r2-g3-s2-caseII-restated-trichotomy: in the frozen Case II, "a common margin at every turn"
is the same as "the far body k stays bounded", and the only other orbit with no final departure is
the oscillatory kind O.

Setting. E = -W < 0, no hit, pair {i,j} frozen, r_ij <= b on every safe prefix, k the far body. R is
the Jacobi distance |Q|. A turn is a time with R > S, R' = 0, R'' <= 0 (a local maximum of R),
where S = max(S1, 6b). u = E_pair - E at the turn. c = m_k (m_i + m_j).

What is shown here, exactly:

- the energy split u = Phi - K, with Phi the interaction of k with the pair and K the outer kinetic
  energy (algebra);
- the upper bound u <= c / (R - b) (algebra on the gap bounds r_ik, r_jk >= R - b);
- the lower bound u >= (2/21) c / R for every turn with R >= 6b (algebra, from R'' <= 0);
- the margin form: u >= e > 0 gives R <= b + c / e.

Joins made by reading or by hand, which no program checks (each a `sorry` below):

- Note 107 sections 1, 2, 4: the gate freezes the order and gives r_ij <= b. Read through
  `m2-frozen-reduces-to-M1.md`; note 107 itself was not reopened here.
- The Jacobi equations of motion, in particular Q'' = -(M/mu)[m_i F(Q + a_j q) + m_j F(Q - a_i q)] and
  R R'' = |Q'|^2 - R'^2 + Q.Q'' (calculus). Written out in the markdown.
- Elementary real analysis: a continuous function on a compact interval has a maximum, and at an
  interior maximum of a C^2 function R' = 0 and R'' <= 0.
- That "final departure of k" means R(t) -> infinity. By reading of the_end_state and
  fact_what_is_left (a far body that leaves has a limit speed, positive or zero).

Sources: m2-frozen-reduces-to-M1.md (read through section 4, and 5 in part), LEAF_B.md (read),
the_end_state.chem.py (read, and its docstring on S1 and turns), what_staying_rests_on.chem.py
`at_a_turn_the_pair_keeps_back` (docstring read, not re-proved; nothing here rests on it). No outside paper.
"""

from fractions import Fraction

from chemlean import *


@theorem
def the_energy_split_at_a_turn():
    """E = Ep + K - Phi, so u = Ep - E = Phi - K. K >= 0, so u <= Phi."""
    Ep, E, K, Phi = (unknown(name) for name in ("Ep", "E", "K", "Phi"))
    with given(K >= 0, E == Ep + K - Phi):
        return show(Ep - E == Phi - K) and show(Ep - E <= Phi)


@theorem
def the_interaction_is_between_two_bounds():
    """r_ik, r_jk lie in [R - b, R + b] (|q| <= b, R > b). With w_i = m_i / r_ik and w_j = m_j / r_jk:
    mu / (R + b) <= w_i + w_j <= mu / (R - b), mu = m_i + m_j."""
    R, b, mi, mj, rik, rjk = (unknown(name) for name in ("R", "b", "mi", "mj", "rik", "rjk"))
    with given(
        b > 0, R > b, mi > 0, mj > 0, rik > 0, rjk > 0, rik >= R - b, rjk >= R - b, rik <= R + b, rjk <= R + b,
        example=[R == 10, b == 1, mi == 1, mj == 1, rik == 10, rjk == 10],
    ):
        return (
            show(mi / rik <= mi / (R - b))
            and show(mj / rjk <= mj / (R - b))
            and show(mi / rik >= mi / (R + b))
            and show(mj / rjk >= mj / (R + b))
        )


@theorem
def the_turn_gives_a_bound_on_the_outer_kinetic_energy():
    """At R' = 0 and R'' <= 0: R R'' = |Q'|^2 + Q.Q'' <= 0, so |Q'|^2 <= -Q.Q''. Each force term has
    F(x).Q <= R / |x|^2 <= R / (R - b)^2. With -Q.Q'' = (M/mu)(m_i P_i + m_j P_j) and P <= R/(R-b)^2:
    |Q'|^2 <= M R / (R - b)^2, so K = nu |Q'|^2 / 2 <= mu m_k R / (2 (R - b)^2), nu = mu m_k / M."""
    q2, mq, M, mu, mk, R, b, nu, K = (
        unknown(name) for name in ("q2", "mq", "M", "mu", "mk", "R", "b", "nu", "K")
    )
    with given(
        R > b, b > 0, mu > 0, mk > 0, M > 0, nu > 0, nu * M == mu * mk,
        q2 <= mq, mq * (R - b) ** 2 <= M * R, K == nu * q2 / 2,
        example=[R == 10, b == 1, mu == 2, mk == 1, M == 3, nu == Fraction(2, 3), q2 == Fraction(1, 5), mq == Fraction(3, 10), K == Fraction(1, 15)],
    ):
        g2 = (R - b) ** 2
        step1 = show(q2 * g2 <= mq * g2)
        step2 = show(q2 * g2 <= M * R, using=[step1])
        step3 = show(nu * (q2 * g2) <= nu * (M * R), using=[step2])
        return show(2 * K * g2 <= mu * mk * R, using=[step3])


@theorem
def the_margin_at_a_turn_is_positive_from_six_b():
    """For R >= 6b, b > 0, c > 0:  c/(R+b) - c R/(2 (R-b)^2) >= (2/21) c / R > 0."""
    R, b, c = (unknown(name) for name in ("R", "b", "c"))
    with given(b > 0, c > 0, R >= 6 * b):
        exact_form = c / (R + b) - c * R / (2 * (R - b) ** 2)
        return show(exact_form >= (2 / 21) * c / R) and show((2 / 21) * c / R > 0)


@theorem
def the_numerator_is_positive_from_five_b():
    """R^2 - 5 b R + 2 b^2 > 0 for R >= 5b. (The real root is b (5 + sqrt 17) / 2, about 4.56 b, so
    the section 3b of the task is not enough but 5b is.)"""
    R, b = unknown("R"), unknown("b")
    with given(b > 0, R >= 5 * b):
        return show(R**2 - 5 * b * R + 2 * b**2 > 0)


@theorem
def a_margin_bounds_the_turn_radius():
    """u >= e > 0 and u <= c / (R - b) with R > b give R <= b + c / e."""
    u, e, c, R, b = (unknown(name) for name in ("u", "e", "c", "R", "b"))
    with given(e > 0, c > 0, R > b, u >= e, u * (R - b) <= c):
        return show(R - b <= c / e) and show(R <= b + c / e)


@theorem
def a_small_margin_means_a_large_radius():
    """u <= (2/21)-form: if u >= (2/21) c / R and u <= e, then R >= (2/21) c / e. So inf u = 0 over
    turns forces sup R = infinity."""
    u, e, c, R = (unknown(name) for name in ("u", "e", "c", "R"))
    with given(e > 0, c > 0, R > 0, u * R >= (2 / 21) * c, u <= e):
        return show(R * e >= (2 / 21) * c) and show(R >= (2 / 21) * c / e)


@theorem
def note_107_gate_gives_r_ij_below_b():
    """Note 107 sections 1, 2, 4 (as in m2-frozen-reduces-to-M1)."""
    return sorry("note 107: the gate freezes the order of r_ij, r_ik and gives r_ij <= b on every safe prefix")


@theorem
def the_jacobi_equations_and_the_radial_second_derivative():
    """Q'' = -(M/mu)[m_i F(Q + a_j q) + m_j F(Q - a_i q)], F(x) = x/|x|^3, and R R'' = |Q'|^2 - R'^2 + Q.Q''."""
    return sorry("hand calculus: Jacobi equations of motion and the second derivative of |Q|")


@theorem
def a_maximum_of_R_over_an_interval_is_a_turn():
    """If R is above level C at t1 and below C at an earlier t0 and a later t2 (t0 < t1 < t2), R
    attains its maximum on [t0, t2] at an interior time, where R' = 0 and R'' <= 0 (R is smooth for R > 0)."""
    return sorry("elementary real analysis: compact maximum and the first and second derivative tests")


@theorem
def a_final_departure_is_R_going_to_infinity():
    """By reading: with E < 0 and no hit, k leaving for good (positive or zero limit speed) means R -> infinity,
    and R -> infinity means k leaves for good."""
    return sorry("by reading: the_end_state and fact_what_is_left, far body goes out or turns back")


@theorem
def the_trichotomy_for_a_frozen_orbit_without_final_departure():
    """Frozen pair, E < 0, no hit, liminf R < infinity. Then exactly one of:
    B: sup R < infinity, and u >= (2/21) c / sup R > 0 at every turn;
    O: sup R = infinity, infinitely many turns, and along a subsequence R_n -> infinity and u_n -> 0, with
       (2/21) c / R_n <= u_n <= c / (R_n - b) at every turn, so inf u_n = 0 and u_n > 0 for all n.
    And: a common margin (some e > 0 with u_n >= e at every turn) holds if and only if the orbit is B."""
    return (
        the_energy_split_at_a_turn()
        and the_interaction_is_between_two_bounds()
        and the_turn_gives_a_bound_on_the_outer_kinetic_energy()
        and the_margin_at_a_turn_is_positive_from_six_b()
        and the_numerator_is_positive_from_five_b()
        and a_margin_bounds_the_turn_radius()
        and a_small_margin_means_a_large_radius()
        and note_107_gate_gives_r_ij_below_b()
        and the_jacobi_equations_and_the_radial_second_derivative()
        and a_maximum_of_R_over_an_interval_is_a_turn()
        and a_final_departure_is_R_going_to_infinity()
    )


@theorem
def m1_fixed_pair_diameter_as_written_is_the_exclusion_of_kind_O():
    """The leaf as written (a common margin at every turn, for every Case II orbit with no final
    departure) holds exactly when kind O is empty in Case II. Corrected leaf: either a common margin or
    kind O, and that is the previous theorem. The open question is whether O is empty in Case II."""
    return the_trichotomy_for_a_frozen_orbit_without_final_departure()


@theorem
def is_kind_O_empty_in_case_II():
    """Open. For an exact rational start with d > G0, 2Wd <= m_i m_j (so m_i > 2 m_k), no hit, no final
    departure of k, is it always true that sup R < infinity?"""
    return sorry(
        "open: is kind O (oscillatory, R_n -> infinity along turns with no final departure) empty"
        " in Case II for exact rational starts?"
    )
