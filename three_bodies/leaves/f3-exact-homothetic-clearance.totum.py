"""Leaf F3: a homothetic parabolic orbit clears every hit, exactly.

Serves node F3 of `LEAF_B.md`. The hand proof is in `f3-exact-homothetic-clearance.md`.
Units: G = 1 in the words, and it is carried here as `G` where it matters.

**What is shown by program.**

1. (Central configuration) Along each axis, with the centre at 0: the pair identity that turns a
   central configuration into `kappa = U / I`, and the Lagrange identity `M I = sum m_i m_j r_ij^2`.
2. (Equilateral family) For any three masses and any triangle with all sides equal to L, the
   pull on each body is `-(M / L^3)` times its place from the centre. So it is a central
   configuration, with `kappa = G M / L^3`, whatever the masses are.
3. (Radial law) With `s' = w` and `s'' = -kappa / s^2`: the energy `w^2 / 2 - kappa / s` and
   `s w^2` are kept at the start value 0 and 2 kappa; `w > 0` and `s >= 1` last, so `s` grows.
4. (Divergence) `s^3` goes up at least as fast as a fixed positive rate, so `s` passes every size,
   and `w^2 = 2 kappa / s` then tends to 0.
5. (Which configurations are central, since 2026-12-17) For any masses, any kappa and any
   positive r_ij, places a_1, a_2, a_3 in space with centre 0 that meet the equations of bodies
   1 and 2 and are not on one line have r_12 = r_13 = r_23: the equilateral family of item 2.
   On a line, `b4-f-foundations-euler-cc-and-homothetic-clearance` (with the exact-equation leaf
   it uses) shows that the equations hold exactly when the gap ratio is a root of the Moulton
   quintic, with `kappa = U1 / I > 0`, and that this root exists and is the only positive one.
   So `a_is_a_central_configuration` is no longer a `sorry`: every central configuration is
   equilateral or Euler, and each of these is one.
6. (The Euler splice, moved here from the Euler leaf) root, Euler central configuration, the
   scaling step, and the radial law, in one theorem.

**What is joined by hand, by reading** (no program checks these):

- (item 5) the r_ij of the equations are the distances |a_i - a_j| (the theorem takes any
  positive numbers, so this only names them); `|(a_2 - a_1) x (a_3 - a_1)|^2 = 0` means that
  the three places are on one line; and on a line, the readings of the Euler leaf and of the
  exact-equation leaf (the vector equation is the axis equation times the unit vector of the
  line, the signs read from the order, the six namings of the bodies, the scale, and the
  `happens` reading of its root);
- the three axes add up (items 1 and 2 are per axis; the pull is a vector);
- the unknowns of one theorem stand for the same thing in the next;
- that `x_i(t) = s(t) a_i` solves Newton's equations if `s'' = -kappa / s^2` (the scaling step);
- that the true motion is that one, by uniqueness of the solution of the ODE off collisions;
- `r_ij(t) = s(t) r_ij(0)`, and `s' > 0` gives `r_ij(t) > d`;
- the clearance in item 3 is for all `t >= 0` by `lasts`, which is for the time the solution lives.
  That it lives for all `t >= 0` is by the closed form `s^(3/2) = 1 + (3/2) l t`, in the markdown.

**Sources, not read.** Wintner, *Analytical Foundations of Celestial Mechanics* (homographic
solutions); Moeckel, notes on central configurations; Euler (1767) and Lagrange (1772), for the
two kinds of central configuration. Nothing here rests on them: the classification is proved here.

**No `sorry`.** `a_is_a_central_configuration` was the one `sorry`, the hypothesis of the lemma.
It was shown for the equilateral family only. Now it is shown for every case (item 5).
"""

from totum import *

_euler = use("b4-f-foundations-euler-cc-and-homothetic-clearance")

m1, m2, m3 = (unknown(n, "kg", above=0) for n in ("m1", "m2", "m3"))
M = m1 + m2 + m3

# --- 1. One axis of a central configuration. ---

x1, x2, x3 = (unknown(n, "m") for n in ("x1", "x2", "x3"))
c = (m1 * x1 + m2 * x2 + m3 * x3) / M  # the centre, along this axis


@theorem
def the_lagrange_identity_on_one_axis():
    """M * sum m_i (x_i - c)^2 = sum_{i<j} m_i m_j (x_i - x_j)^2."""
    inertia = m1 * (x1 - c) ** 2 + m2 * (x2 - c) ** 2 + m3 * (x3 - c) ** 2
    pairs = m1 * m2 * (x1 - x2) ** 2 + m1 * m3 * (x1 - x3) ** 2 + m2 * m3 * (x2 - x3) ** 2
    return show(M * inertia == pairs)


@theorem
def the_pair_identity_on_one_axis():
    """a_i (a_j - a_i) + a_j (a_i - a_j) = -(a_i - a_j)^2, so sum_i m_i a_i . pull_i = -U."""
    return show(x1 * (x2 - x1) + x2 * (x1 - x2) == -((x1 - x2) ** 2))


# --- 2. The equilateral family, along one axis. ---
# If every pair is at the same distance L, the pull on body i is
# sum_{j != i} m_j (x_j - x_i) / L^3 = (M / L^3) (c - x_i).

L = unknown("L", "m", above=0)


@theorem
def equal_sides_make_the_pull_proportional_to_the_place():
    """Pull_i = -(M / L^3) (x_i - c), for each i, along one axis. So kappa = M / L^3 (G = 1)."""
    p1 = (m2 * (x2 - x1) + m3 * (x3 - x1)) / L**3
    p2 = (m1 * (x1 - x2) + m3 * (x3 - x2)) / L**3
    p3 = (m1 * (x1 - x3) + m2 * (x2 - x3)) / L**3
    k = M / L**3
    return (
        show(p1 == -k * (x1 - c))
        and show(p2 == -k * (x2 - c))
        and show(p3 == -k * (x3 - c))
    )


@theorem
def kappa_is_the_pull_over_the_inertia_for_equal_sides():
    """With sides L: U = (m1 m2 + m1 m3 + m2 m3) / L and M I = (m1 m2 + m1 m3 + m2 m3) L^2,
    so U / I = M / L^3 = kappa."""
    s2 = m1 * m2 + m1 * m3 + m2 * m3
    u_pull = s2 / L
    inertia = s2 * L**2 / M
    return show(u_pull / inertia == M / L**3)


# --- 3. The radial law s'' = -kappa / s^2 at energy 0. ---

kappa = unknown("kappa", "m^3 s^-2", above=0)
s, w = unknown("s", "m", above=0), unknown("w", "m/s")
radial = [(s, w), (w, -kappa / s**2)]
energy = w**2 / 2 - kappa / s
push = s * w**2


@theorem
def the_radial_energy_is_kept():
    """(w^2 / 2 - kappa / s)' = 0."""
    return show(change(energy, radial) == quantity("0 m^2 s^-3"))


@theorem
def the_radial_push_changes_as_w_over_s_times_its_gap():
    """(s w^2 - 2 kappa)' = (w / s) (s w^2 - 2 kappa), so s w^2 = 2 kappa for ever if at first."""
    return show(change(push - 2 * kappa, radial) == (w / s) * (push - 2 * kappa))


start_s = unknown("s0", "m", above=0)


@theorem
def the_radial_motion_at_zero_energy_never_turns_and_never_falls_in():
    """From s >= s0 > 0, w > 0, w^2 / 2 = kappa / s: s >= s0, w > 0, and the energy stays 0.

    w > 0 lasts since w = 0 would give energy -kappa / s < 0, against energy >= 0.
    """
    return lasts(
        radial,
        always=[w > quantity("0 m/s"), s > start_s / 2],
        never_falls=[
            s >= start_s,
            energy >= quantity("0 m^2 s^-2"),
            -energy >= quantity("0 m^2 s^-2"),
        ],
    )


# --- 4. The size passes every length, and the speed tends to 0. ---

rate = unknown("c", "m^3 s^-1", above=0)
big = unknown("N", "m", above=0)


@theorem
def s_cubed_goes_up_at_a_fixed_rate_from_s_at_least_1_m():
    """(s^3)' = 3 s^2 w >= c if c^2 <= 18 kappa * (1 m)^3, w > 0, s >= 1 m, s w^2 = 2 kappa."""
    one = quantity("1 m")
    with given(
        w > 0,
        s >= one,
        push == 2 * kappa,
        rate**2 <= 18 * kappa * one**3,
    ):
        return show(change(s**3, radial) >= rate)


@theorem
def so_s_passes_every_length_in_time():
    """s^3 < N^3 counts down at rate >= c, so s > N within N^3 / c."""
    one = quantity("1 m")
    with given(
        big >= one,
        rate**2 <= 18 * kappa * one**3,
    ):
        return happens(
            s > big,
            radial,
            counts_down=big**3 - s**3,
            by=rate,
            throughout=[
                w > quantity("0 m/s"),
                s >= one,
                push == 2 * kappa,
            ],
            example=[
                s == one,
                w == quantity("1 m/s"),
                kappa == quantity("1 m^3 s^-2") / 2,
                big == quantity("2 m"),
                rate == quantity("1 m^3 s^-1"),
            ],
        )


@theorem
def so_the_speed_tends_to_0():
    """w^2 = 2 kappa / s, so s > N gives w^2 < 2 kappa / N."""
    with given(w > 0, push == 2 * kappa, s > big, big > 0):
        return show(w**2 < 2 * kappa / big)


# --- 5. Which configurations are central. ---
# Places a1, a2, a3 in space, any masses above 0 (n1, n2, n3), any kappa (k), and any r_ij above 0
# for the distances. The theorem does not use that r_ij = |a_i - a_j|, so it holds for any r_ij.


def _space(name):
    """A vector of three numbers that nobody has chosen."""
    return vector(*(unknown(f"{name}{axis}") for axis in "xyz"))


_n1, _n2, _n3 = (unknown(n, above=0) for n in ("n1", "n2", "n3"))
_nn = _n1 + _n2 + _n3
_r12, _r13, _r23 = (unknown(n, above=0) for n in ("r12", "r13", "r23"))
_k = unknown("k")
_a1, _a2, _a3 = _space("a1"), _space("a2"), _space("a3")
_centre = _a1 * _n1 + _a2 * _n2 + _a3 * _n3
_pull_1 = (_a2 - _a1) * (_n2 / _r12**3) + (_a3 - _a1) * (_n3 / _r13**3)
_pull_2 = (_a1 - _a2) * (_n1 / _r12**3) + (_a3 - _a2) * (_n3 / _r23**3)

# Any two vectors p, q, any two numbers al, be; and P, Q, C, positive u, v and x, y.
_p, _q = _space("p"), _space("q")
_al, _be = unknown("al"), unknown("be")
_bp, _bq, _bc = unknown("P"), unknown("Q"), unknown("C")
_bu, _bv = unknown("u", above=0), unknown("v", above=0)
_x, _y = unknown("x", above=0), unknown("y", above=0)


@theorem
def two_vectors_off_one_line_have_no_combination_0_but_the_trivial_one():
    """If p x q is not 0 and al p + be q = 0, then al = 0 and be = 0."""
    comb = _p * _al + _q * _be
    with given(comb[0] == 0, comb[1] == 0, comb[2] == 0, norm_squared(cross(_p, _q)) > 0):
        return show(_al == 0) and show(_be == 0)


@theorem
def a_positive_multiple_of_a_difference_is_0_only_if_the_two_are_equal():
    """u (P - C) = 0 with u > 0 gives P = C."""
    with given(_bu * (_bp - _bc) == 0):
        return show(_bp == _bc)


@theorem
def two_such_multiples_give_equal_values():
    """u (P - C) = 0 and v (Q - C) = 0 with u, v > 0 give P = Q."""
    with given(_bu * (_bp - _bc) == 0, _bv * (_bq - _bc) == 0):
        one = a_positive_multiple_of_a_difference_is_0_only_if_the_two_are_equal.where([])
        two = a_positive_multiple_of_a_difference_is_0_only_if_the_two_are_equal.where(
            [(_bp, _bq), (_bu, _bv)]
        )
        return show(_bp == _bq, using=[one, two])


@theorem
def equal_inverse_cubes_of_positive_numbers_are_equal():
    """1 / x^3 = 1 / y^3 with x, y > 0 gives x = y."""
    with given(1 / _x**3 == 1 / _y**3):
        return show(_x == _y)


@theorem
def the_equation_of_body_1_with_the_centre_is_a_combination_of_its_two_sides():
    """With u = a2 - a1, v = a3 - a1 and N = n1 + n2 + n3:
    n2 (1 / r12^3 - k / N) u + n3 (1 / r13^3 - k / N) v is (pull_1 + k a1) - (k / N) centre.
    So where body 1 meets its equation and the centre is 0, that combination is 0."""
    u, v = _a2 - _a1, _a3 - _a1
    comb = u * (_n2 * (1 / _r12**3 - _k / _nn)) + v * (_n3 * (1 / _r13**3 - _k / _nn))
    return comb == (_pull_1 + _a1 * _k) - _centre * (_k / _nn)


@theorem
def the_equation_of_body_2_with_the_centre_is_a_combination_of_its_two_sides():
    """The same for body 2, with u = a1 - a2 and v = a3 - a2."""
    u, v = _a1 - _a2, _a3 - _a2
    comb = u * (_n1 * (1 / _r12**3 - _k / _nn)) + v * (_n3 * (1 / _r23**3 - _k / _nn))
    return comb == (_pull_2 + _a2 * _k) - _centre * (_k / _nn)


def _off_the_line(u, v, al, be):
    """The first lemma above, with u, v, al, be in place of p, q, al, be."""
    pairs = [(_p[n], u[n]) for n in range(3)] + [(_q[n], v[n]) for n in range(3)]
    return two_vectors_off_one_line_have_no_combination_0_but_the_trivial_one.where(
        [*pairs, (_al, al), (_be, be)]
    )


@theorem
def a_central_configuration_off_a_line_has_equal_sides():
    """Euler and Lagrange: places with centre 0 (n1 a1 + n2 a2 + n3 a3 = 0) that meet
    sum_j n_j (a_j - a_i) / r_ij^3 = -k a_i for bodies 1 and 2, and are not on one line
    (|(a2 - a1) x (a3 - a1)|^2 > 0), have r12 = r13 = r23. For every masses above 0, every k,
    every r_ij above 0, and every place in space.

    Body 1: n2 (1 / r12^3 - k / N) u + n3 (1 / r13^3 - k / N) v = 0, and u, v are off one line, so
    both numbers are 0: 1 / r12^3 = k / N = 1 / r13^3, so r12 = r13. Body 2 gives r12 = r23 the
    same way. The example is an equal-mass triangle, to show that the given facts can all hold."""
    u1, v1 = _a2 - _a1, _a3 - _a1
    u2, v2 = _a1 - _a2, _a3 - _a2
    eq1, eq2 = _pull_1 + _a1 * _k, _pull_2 + _a2 * _k
    with given(
        *[_centre[n] == 0 for n in range(3)],
        *[eq1[n] == 0 for n in range(3)],
        *[eq2[n] == 0 for n in range(3)],
        norm_squared(cross(u1, v1)) > 0,
        example=[
            *[c == x0 for c, x0 in zip(_a1, (1, 0, 0), strict=True)],
            *[c == x0 for c, x0 in zip(_a2, (0, 1, 0), strict=True)],
            *[c == x0 for c, x0 in zip(_a3, (-1, -1, 0), strict=True)],
            *[n == 1 for n in (_n1, _n2, _n3, _r12, _r13, _r23)],
            _k == 3,
        ],
    ):
        al1, be1 = _n2 * (1 / _r12**3 - _k / _nn), _n3 * (1 / _r13**3 - _k / _nn)
        al2, be2 = _n1 * (1 / _r12**3 - _k / _nn), _n3 * (1 / _r23**3 - _k / _nn)
        body_1 = the_equation_of_body_1_with_the_centre_is_a_combination_of_its_two_sides
        body_2 = the_equation_of_body_2_with_the_centre_is_a_combination_of_its_two_sides
        sum1, sum2 = u1 * al1 + v1 * be1, u2 * al2 + v2 * be2
        zero1 = all(show(sum1[n] == 0, using=[body_1]) for n in range(3))
        zero2 = all(show(sum2[n] == 0, using=[body_2]) for n in range(3))
        apart2 = show(norm_squared(cross(u2, v2)) > 0)
        line1, line2 = _off_the_line(u1, v1, al1, be1), _off_the_line(u2, v2, al2, be2)
        both, k_n = two_such_multiples_give_equal_values, _k / _nn
        same1 = both.where(
            [(_bp, 1 / _r12**3), (_bq, 1 / _r13**3), (_bc, k_n), (_bu, _n2), (_bv, _n3)]
        )
        same2 = both.where(
            [(_bp, 1 / _r12**3), (_bq, 1 / _r23**3), (_bc, k_n), (_bu, _n1), (_bv, _n3)]
        )
        cubes = equal_inverse_cubes_of_positive_numbers_are_equal
        side_13 = show(_r12 == _r13, using=[line1, same1, cubes.where([(_x, _r12), (_y, _r13)])])
        side_23 = show(_r12 == _r23, using=[line2, same2, cubes.where([(_x, _r12), (_y, _r23)])])
        return zero1 and zero2 and apart2 and side_13 and side_23


# --- The hypothesis of the lemma: every case of it. ---


@theorem
def a_is_a_central_configuration():
    """The hypothesis of the lemma: a three-body configuration a_i with centre 0 and
    Sum_j m_j (a_j - a_i) / r_ij^3 = -kappa a_i for each i. Which configurations these are is
    shown here, for all masses above 0:

    - every equilateral one is central, with kappa = M / L^3
      (`equal_sides_make_the_pull_proportional_to_the_place`, and kappa = U / I);
    - one that is not on a line is equilateral
      (`a_central_configuration_off_a_line_has_equal_sides`);
    - on a line, the equations hold exactly when the gap ratio is a root of the Moulton quintic,
      and then kappa = U1 / I > 0 (`the_euler_data_is_a_central_configuration` of the Euler leaf);
      that root exists, and it is the only positive one (`exactly_one_positive_root` there).

    So every central configuration is equilateral or Euler, and each of these is one. What is
    read is listed at the top of this file."""
    return (
        equal_sides_make_the_pull_proportional_to_the_place()
        and kappa_is_the_pull_over_the_inertia_for_equal_sides()
        and a_central_configuration_off_a_line_has_equal_sides()
        and _euler.the_euler_data_is_a_central_configuration()
        and _euler.exactly_one_positive_root()
    )


# --- 6. The Euler splice (moved here from the Euler leaf, which cannot use this program now). ---


@theorem
def the_clearance_radial_law():
    """The radial law of sections 3 and 4 in one theorem. It takes only a central configuration
    with kappa > 0."""
    return (
        the_radial_energy_is_kept()
        and the_radial_push_changes_as_w_over_s_times_its_gap()
        and the_radial_motion_at_zero_energy_never_turns_and_never_falls_in()
        and s_cubed_goes_up_at_a_fixed_rate_from_s_at_least_1_m()
        and so_s_passes_every_length_in_time()
        and so_the_speed_tends_to_0()
    )


@theorem
def exact_homothetic_clearance_for_the_euler_collinear_case():
    """THE SPLICE, WHOLE. The root exists (`happens`, no sorry); the Euler shape is a central
    configuration with kappa > 0 (exact-equation leaf); the scaling ansatz is a Newton solution;
    the radial law gives s' > 0, s >= s0 and s -> infinity. Hence every gap grows, clearance holds
    iff the smallest starting gap exceeds d, every pair parts, and every speed tends to 0. No
    central-configuration hypothesis is left."""
    return (
        _euler.exactly_one_positive_root()
        and _euler.the_euler_data_is_a_central_configuration()
        and _euler.the_homothetic_ansatz_solves_newton_given_a_central_configuration()
        and the_clearance_radial_law()
    )
