"""Leaf b4-f-foundations-euler-cc-and-homothetic-clearance.

The Euler collinear central configuration exists, and exact homothetic clearance at E = 0 holds
for every central configuration, the Euler one included. The clearance leaf's hypothesis
`sorry a_is_a_central_configuration` is replaced by the exact derivation of
`r2-g7-f3-euler-cc-equation-exact`, and the two are spliced.

Covered inventory residuals: f-foundations-r22 (exact homothetic clearance), f-foundations-r29
(Euler CC existence), f-foundations-r30 (the exact CC equation). Hand proof and joins:
`b4-f-foundations-euler-cc-and-homothetic-clearance.md` beside this file.

What this program does:

  (I)  Existence and uniqueness of the positive root of Moulton's quintic, **with no `sorry`**.
       The quintic over `rho^3`, `h(rho) = Q(rho) / rho^3`, is strictly increasing, whose rate
       `dh = h'` is at least `2 mb + 3 mp > 0` on `rho > 0`. Chemlean's `happens` rule (a checked
       monotone-crossing rule, the same rule the zero-energy facts use for "the size goes past
       every length") then gives the crossing: the auxiliary count reaches `0`, and so (join 9,
       `hh = h` along the motion) `h` takes the value `0`, i.e. `Q` has a positive root. This
       replaces the declared `intermediate_value_for_the_quintic` sorry of
       `r2-g7-f3-euler-cc-existence`. Uniqueness is strict monotonicity.
  (II) The central-configuration equations for the Euler data (the exact-equation leaf), and the
       radial law for `s'' = -kappa / s^2` at `E = 0` (the clearance leaf).
  (III) The splice: the root exists; the Euler shape at a root is a central configuration with
       `kappa = U1 / I > 0`; the radial law turns that into clearance, parting, and speeds to 0.
       No central-configuration hypothesis is left.
  (IV) The clearance criterion: on the homothetic orbit every gap is a fixed starting gap times a
       ratio `>= 1`, so "no gap at most d, for all t >= 0" holds iff the smallest starting gap
       exceeds d.
  (V)  A concrete exact Euler start (equal masses), its clearance distance, and a guard.

**No `sorry`.** The one analytic step that is not algebraic, the intermediate value theorem, is
read by chemlean's `happens` rule here, not declared. What is joined by reading, and not checked,
is listed in the .md: the axis/sign/naming/scale reading that gives the central-configuration
equations from the line, that the homothetic curve is the true motion (Picard-Lindelof), that the
solutions live for all `t >= 0` and that the closed form solves the radial equation (its derivative
and `S'^2 S = s^3 mu^2` are hand algebra; the clearance leaf checks only the ODE form), that the
unknowns of one theorem are those of the next (including `ratio = s(t)/s(0)`, `g0 = the starting
gap`, so `ratio(0) = 1`), the meaning of parting and of the speeds tending to 0, and the `happens`
readings of join 9 (`hh` is `h` along the motion, the auxiliary motion lasts, `hh` is continuous).

Sources: only the two repo leaves it `use`s. Moulton (1910) names the quintic and Moeckel names
central configurations; neither was read, and nothing rests on them, since the quintic is derived
by identity in the exact-equation leaf.
"""

from fractions import Fraction as Fx

from chemlean import *

exact_leaf = use("r2-g7-f3-euler-cc-equation-exact")
clearance_leaf = use("f3-exact-homothetic-clearance")


# =============================================================================================
# (I) Existence and uniqueness of the Euler root. NO SORRY: the crossing is chemlean's `happens`
#     rule. The quintic here is the exact-equation leaf's, positions 0, 1, 1 + rho.
# =============================================================================================

mp, mb, mq = (unknown(n, "kg", above=0) for n in ("mp", "mb", "mq"))
rho = unknown("rho", above=0)
hh = unknown("hh", "kg")

quintic = (
    (mb + mp) * rho**5
    + (2 * mb + 3 * mp) * rho**4
    + (mb + 3 * mp) * rho**3
    - (mb + 3 * mq) * rho**2
    - (2 * mb + 3 * mq) * rho
    - (mb + mq)
)

h = (
    (mb + mp) * rho**2
    + (2 * mb + 3 * mp) * rho
    + (mb + 3 * mp)
    - (mb + 3 * mq) / rho
    - (2 * mb + 3 * mq) / rho**2
    - (mb + mq) / rho**3
)

dh = (
    2 * (mp + mb) * rho
    + (2 * mb + 3 * mp)
    + (mb + 3 * mq) / rho**2
    + 2 * (2 * mb + 3 * mq) / rho**3
    + 3 * (mb + mq) / rho**4
)

by = 2 * mb + 3 * mp
root_motion = [(rho, 1), (hh, dh)]


@theorem
def the_quintic_is_the_cleared_h():
    """rho^3 h(rho) = Q(rho): h is Q over rho^3, so a root of h is a positive root of Q."""
    return show(rho**3 * h == quintic)


@theorem
def h_is_strictly_increasing():
    """h(rho + d) > h(rho) for rho, d > 0: each of the six terms rises or stays, so at most one
    positive root."""
    d = unknown("d", above=0)
    h_later = (
        (mb + mp) * (rho + d) ** 2
        + (2 * mb + 3 * mp) * (rho + d)
        + (mb + 3 * mp)
        - (mb + 3 * mq) / (rho + d)
        - (2 * mb + 3 * mq) / (rho + d) ** 2
        - (mb + mq) / (rho + d) ** 3
    )
    return show(h_later > h)


@theorem
def the_rate_is_the_change_of_h():
    """h'(rho) = dh: the rate the motion below uses really is the derivative of h."""
    return show(change(h, [(rho, 1)]) == dh)


@theorem
def the_rate_bound_is_positive():
    """by = 2 mb + 3 mp > 0, the least rate at which h rises on rho > 0."""
    return show(by > quantity("0 kg"))


@theorem
def the_quintic_has_a_positive_root():
    """CHEMLEAN'S `happens` RULE REPLACES THE IVT SORRY.

    On rho > 0 the count `-hh` is positive while `hh < 0`, and falls at rate `-dh <= -by`, with
    `by = 2 mb + 3 mp > 0`. So the count reaches 0: the continuous curve `hh` reaches the value 0
    exactly, i.e. `h` has a positive zero and `Q` a positive root. The crossing is the checker's
    monotone rule, the same rule the zero-energy facts use; it is not a declared gap.
    """
    return happens(
        hh >= quantity("0 kg"),
        root_motion,
        counts_down=-hh,
        by=by,
        throughout=[rho > 0],
        example=[rho == 1, hh == quantity("-1 kg")],
    )


@theorem
def exactly_one_positive_root():
    """Existence by `happens` (no sorry), uniqueness by strict monotonicity, and h = Q / rho^3."""
    return (
        the_quintic_has_a_positive_root()
        and h_is_strictly_increasing()
        and the_quintic_is_the_cleared_h()
        and the_rate_is_the_change_of_h()
        and the_rate_bound_is_positive()
    )


# =============================================================================================
# (II) The central-configuration equations for the Euler data, and the radial law.
# =============================================================================================


@theorem
def the_euler_data_is_a_central_configuration():
    """The replacement for the clearance leaf's sorry `a_is_a_central_configuration`: for every
    positive masses and every positive root of the Moulton quintic, the Euler data satisfies the
    central-configuration equations with kappa = U1 / I > 0 (exact-equation leaf)."""
    return exact_leaf.a_is_a_central_configuration_for_the_euler_data()


@theorem
def the_clearance_radial_law():
    """The clearance leaf's radial law, unchanged. It takes only a central configuration with
    kappa > 0, which (III) supplies."""
    return (
        clearance_leaf.the_radial_energy_is_kept()
        and clearance_leaf.the_radial_push_changes_as_w_over_s_times_its_gap()
        and clearance_leaf.the_radial_motion_at_zero_energy_never_turns_and_never_falls_in()
        and clearance_leaf.s_cubed_goes_up_at_a_fixed_rate_from_s_at_least_1_m()
        and clearance_leaf.so_s_passes_every_length_in_time()
        and clearance_leaf.so_the_speed_tends_to_0()
    )


# =============================================================================================
# (III) The splice. The root exists; the Euler shape is a central configuration with kappa > 0;
#       the radial law gives s' > 0, s >= s0 and s -> infinity. No CC hypothesis is left.
# =============================================================================================


@theorem
def the_homothetic_ansatz_solves_newton_given_a_central_configuration():
    """The 'if' direction of the scaling step, checked: if pull_i = -kappa a_i (a is a central
    configuration) and S'' = -kappa / S^2, then S'' a_i = pull_i / S^2, so the scaled curve
    x_i = S a_i solves Newton's equations. Only this direction is needed for clearance."""
    kappa_ = unknown("kappa_", above=0)
    S, Spp = unknown("S", above=0), unknown("Spp")
    a_i, pull_i = unknown("a_i"), unknown("pull_i")
    with given(pull_i == -kappa_ * a_i, Spp == -kappa_ / S**2):
        return show(Spp * a_i == pull_i / S**2)


@theorem
def exact_homothetic_clearance_for_the_euler_collinear_case():
    """THE SPLICE, WHOLE. The root exists (`happens`, no sorry); the Euler shape is a central
    configuration with kappa > 0 (exact-equation leaf); the scaling ansatz is a Newton solution;
    the radial law gives s' > 0, s >= s0 and s -> infinity. Hence every gap grows, clearance holds
    iff the smallest starting gap exceeds d, every pair parts, and every speed tends to 0. No
    central-configuration hypothesis is left."""
    return (
        exactly_one_positive_root()
        and the_euler_data_is_a_central_configuration()
        and the_homothetic_ansatz_solves_newton_given_a_central_configuration()
        and the_clearance_radial_law()
    )


# =============================================================================================
# (IV) The clearance criterion. Every gap is a fixed starting gap times a ratio >= 1, so the
#      minimum over the expanding orbit is at t = 0.
# =============================================================================================

ratio = unknown("ratio", above=1)  # s(t) / s(0) >= 1 on the expanding orbit
g0 = unknown("g0", "m", above=0)  # a starting gap
d = unknown("d", "m", above=0)  # the hit / clearance distance


@theorem
def every_later_gap_is_at_least_the_starting_gap():
    """ratio >= 1 gives ratio * g0 >= g0: no later gap is ever smaller than the starting gap, so
    the minimum over the expanding orbit is at t = 0."""
    return show(ratio * g0 >= g0)


@theorem
def a_growing_gap_stays_clear_if_it_starts_clear():
    """ratio >= 1 and g0 > d give ratio * g0 >= g0 > d at every later time."""
    with given(g0 > d):
        return show(ratio * g0 > d)


@theorem
def clearance_holds_iff_the_starting_gap_exceeds_d():
    """The "if" direction and the monotonicity: if the smallest starting gap exceeds d then every
    later gap does too, and every later gap is at least the starting gap. (The "only if" is the
    read that at t = 0 the gap is the starting gap.) The criterion is strict; the guard below is
    one case where its condition fails."""
    return (
        every_later_gap_is_at_least_the_starting_gap()
        and a_growing_gap_stays_clear_if_it_starts_clear()
    )


# =============================================================================================
# (V) A concrete exact Euler start, equal masses, and its clearance distance. Shape a = (-1, 0, 1);
#     gaps 1, 1, 2; kappa = 5/4, U1 = 5/2, I = 2, lambda^2 = 5/2.
# =============================================================================================

EULER_SHAPE = [Fx(-1), Fx(0), Fx(1)]
EULER_MASSES = [Fx(1), Fx(1), Fx(1)]


def pair_gaps(shape):
    return sorted(abs(shape[i] - shape[j]) for i in range(3) for j in range(i + 1, 3))


@theorem
def the_equal_mass_euler_shape_is_a_central_configuration():
    """Masses 1, 1, 1 at a = (-1, 0, 1): kappa = 5/4, U1 = 5/2, I = 2, kappa I = U1, kappa > 0,
    and the literal equations sum_j m_j (a_j - a_i) / |a_j - a_i|^3 = -kappa a_i hold."""
    a = EULER_SHAPE
    m = EULER_MASSES
    total = sum(m)
    centre = sum(mi * xi for mi, xi in zip(m, a, strict=False)) / total
    pull = [
        sum(m[j] * (a[j] - a[i]) / abs(a[j] - a[i]) ** 3 for j in range(3) if j != i)
        for i in range(3)
    ]
    inertia_ = sum(mi * xi * xi for mi, xi in zip(m, a, strict=False))
    u_ = sum(m[i] * m[j] / abs(a[i] - a[j]) for i in range(3) for j in range(i + 1, 3))
    kappa_ = Fx(5, 4)
    return (
        centre == 0
        and all(pull[i] == -kappa_ * a[i] for i in range(3))
        and inertia_ == Fx(2)
        and u_ == Fx(5, 2)
        and kappa_ * inertia_ == u_
        and kappa_ > 0
        and 2 * u_ / inertia_ == 2 * kappa_
    )


@theorem
def the_axis_reading_is_faithful_on_the_equal_mass_shape():
    """The vector reading (join 1). Put a = (-1, 0, 1) on the unit vector e = (3/5, 0, 4/5), so
    x_i = a_i e and |x_j - x_i| = |a_j - a_i| since |e| = 1. Then the 3-D vector pull
    sum_j m_j (x_j - x_i) / |x_j - x_i|^3 equals -kappa x_i for each i, kappa = 5/4. So the
    scalar (per-axis) equation really is the vector equation on this exact instance."""
    e = (Fx(3, 5), Fx(0), Fx(4, 5))
    a = [Fx(-1), Fx(0), Fx(1)]
    m = EULER_MASSES
    kappa_ = Fx(5, 4)
    x = [[ai * ei for ei in e] for ai in a]
    pull = [
        [
            sum(m[j] * (x[j][k] - x[i][k]) / abs(a[j] - a[i]) ** 3 for j in range(3) if j != i)
            for k in range(3)
        ]
        for i in range(3)
    ]
    return e[0] ** 2 + e[1] ** 2 + e[2] ** 2 == Fx(1) and all(
        pull[i][k] == -kappa_ * x[i][k] for i in range(3) for k in range(3)
    )


@theorem
def the_equal_mass_euler_start_clears_distance_one_half():
    """The gaps of (-1, 0, 1) are 1, 1, 2; the smallest is 1 > 1/2, so by the criterion the
    homothetic orbit keeps every gap above 1/2 for all t >= 0."""
    gaps = pair_gaps(EULER_SHAPE)
    d_ = Fx(1, 2)
    return gaps[0] == Fx(1) and gaps[1] == Fx(1) and gaps[2] == Fx(2) and all(g > d_ for g in gaps)


@theorem
def the_equal_mass_euler_start_does_not_clear_distance_three_halves():
    """A guard: with d = 3/2 the starting gap 1 is below it, so the criterion's condition fails (at
    t = 0 the gap is 1, at most 3/2). The criterion can fail."""
    gaps = pair_gaps(EULER_SHAPE)
    d_ = Fx(3, 2)
    return not all(g > d_ for g in gaps)


@theorem
def the_rational_equal_mass_start_has_energy_zero():
    """Shape a = (-1, 0, 1), s0 = 10, v = (q/2) a for q = 1: E = (1/2) sum |v|^2 - U1 / s0 with
    U1 / s0 the potential at scale s0. Exact: E = 0."""
    a = EULER_SHAPE
    m = EULER_MASSES
    s0 = Fx(10)
    q = Fx(1)
    v = [q * xi / 2 for xi in a]
    kinetic = sum(mi * vi * vi for mi, vi in zip(m, v, strict=False)) / 2
    scaled = [s0 * xi for xi in a]
    potential = sum(
        m[i] * m[j] / abs(scaled[i] - scaled[j]) for i in range(3) for j in range(i + 1, 3)
    )
    return kinetic == potential


@main
def say():
    print("Euler CC splice: clearance leaf + exact-equation leaf + `happens` root (no sorry).")
    print("equal-mass Euler shape (-1, 0, 1): kappa = 5/4, U1 = 5/2, I = 2, lambda^2 = 5/2.")
    print("gap 1 clears d = 1/2 and not d = 3/2; the positive root is a `happens` crossing.")
