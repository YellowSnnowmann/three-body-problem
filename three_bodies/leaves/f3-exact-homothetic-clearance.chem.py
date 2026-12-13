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

**What is joined by hand, by reading** (no program checks these):

- the three axes add up (items 1 and 2 are per axis; the pull is a vector);
- the unknowns of one theorem stand for the same thing in the next;
- that `x_i(t) = s(t) a_i` solves Newton's equations if `s'' = -kappa / s^2` (the scaling step);
- that the true motion is that one, by uniqueness of the solution of the ODE off collisions;
- `r_ij(t) = s(t) r_ij(0)`, and `s' > 0` gives `r_ij(t) > d`;
- the clearance in item 3 is for all `t >= 0` by `lasts`, which is for the time the solution lives.
  That it lives for all `t >= 0` is by the closed form `s^(3/2) = 1 + (3/2) l t`, in the markdown.

**Sources, not read.** Wintner, *Analytical Foundations of Celestial Mechanics* (homographic
solutions); Moeckel, notes on central configurations. Nothing here rests on them.

**A `sorry`.** `a_is_a_central_configuration` marks the hypothesis (the equations of a central
configuration for the given `a`). It is a hypothesis of the lemma, and the equilateral family
above is the one case where it is shown by program. The Euler (collinear) case is not.
"""

from chemlean import *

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


# --- The hypothesis that is not shown here. ---


@theorem
def a_is_a_central_configuration():
    return sorry(
        "a three-body configuration a_i with centre 0 and Sum_j m_j (a_j - a_i) / r_ij^3 = "
        "-kappa a_i for each i: the hypothesis of the lemma. Shown above for equal sides only; "
        "the collinear (Euler) case, with its quintic, is not"
    )
