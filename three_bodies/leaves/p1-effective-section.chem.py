from chemlean import *

# Lemma p1-effective-section: the scalar steps behind an explicit S0 for
# notes 15 and 16, and the named sorries for the vector and calculus steps.
#
# JOINS BY READING (no program checks them):
#   J1. Notes 15 and 16 sections 1 to 4 are taken as correct hand proofs.
#   J2. The transport estimate of note 16 section 3 holds with B bounding
#       the Kepler flow quantities on a neighbourhood D' (sorry below).
#   J3. A symmetric trilinear form has its norm on the diagonal (Banach,
#       quoted from memory, not read). Used for ||D^3(1/r)|| <= 6/r^4.
#   J4. Part 2 (spin floor from d) follows note 16 section 6.
#   J5. Existence of the critical speed (connectedness) is note 16 s2.
#   J6. Units K = G M = 1; G m_k <= 1.
# A float run of the Kepler variation (pure Python RK4) was evidence only.


@theorem
def two_shots_unresolved_past_the_clock_have_a_small_speed_gap():
    """t >= S^(3/2)/3 gives S^(3/2) + 3t <= 6t. If w0 t <= z <= 2 (6t)^(2/3)
    then (w0 t)^3 <= 8 (6t)^2, i.e. w0^3 t <= 288. Here X = w0 t, t > 0."""
    t, X, w3 = (unknown(n, above=0) for n in ("t", "w0 t", "w0^3 t"))
    with given(X**3 <= 8 * 36 * t**2, w3 * t**2 == X**3):
        return show(w3 <= 288)


@theorem
def the_transport_inequality_closes_for_a_large_section():
    """D <= c (3 z + 8 (z + D)) with c <= 1/20000 (c = C/sqrt(S))
    gives D <= z/1000."""
    D, z, c = (unknown(n, above=0) for n in ("D", "z", "C over sqrt S"))
    with given(c <= 1 / 20000, D <= c * (3 * z + 8 * (z + D))):
        return show(D <= z / 1000, using=[D * (1 - 8 * c) <= 11 * c * z, 1 - 8 * c >= 99 / 100])


@theorem
def the_cone_estimate_keeps_the_cone():
    """(6/256)(5z/4) + 2D <= z/16 when D <= z/1000, and 5/16 <= (31/16)/5
    (|p''| <= z''/5 needs 25/80 <= 31/80)."""
    z = unknown("z", above=0)
    D = unknown("D", above=0)
    with given(D <= z / 1000):
        return show((6 / 256) * (5 * z / 4) + 2 * D <= z / 16) and 5 / 16 <= 31 / 80


@theorem
def the_direction_condition_follows_from_two_size_conditions():
    """sqrt(S) >= 4096 H and S >= 1024 a give 4H/sqrt(S) + a/S <= 1/512."""
    H, a, rt = (unknown(n, above=0) for n in ("H", "a", "sqrt S"))
    with given(rt >= 4096 * H, rt**2 >= 1024 * a):
        return show(4 * H / rt + a / rt**2 <= 1 / 512, using=[4 * H / rt <= 1 / 1024, a / rt**2 <= 1 / 1024])


@theorem
def inner_energy_is_bounded_below_by_the_spin():
    """With |u|^2 >= h^2/r^2: eps >= h^2/(2r^2) - kappa/r >= -kappa^2/(2h^2)
    because (h/r - kappa/h)^2 >= 0. Variables x = 1/r."""
    h, k, x = unknown("h", above=0), unknown("kappa", above=0), unknown("1 over r", above=0)
    with given(h > 0):
        return show(h**2 * x**2 / 2 - k * x + k**2 / (2 * h**2) >= 0, using=[(h * x - k / h) ** 2 >= 0])


@theorem
def periapse_is_at_least_half_the_semilatus_rectum():
    """r_per = p/(1+e) with 0 <= e < 1 gives r_per > p/2, p = h^2/kappa."""
    p, e = unknown("p", above=0), unknown("e", above=0)
    with given(e < 1):
        return show(p / (1 + e) > p / 2)


@theorem
def the_diagonal_value_of_the_third_derivative_of_one_over_r_is_at_most_six():
    """15 c^3 - 9 c <= 6 on [-1, 1] since 6 - 15c^3 + 9c = (1-c)(15c^2+15c+6)
    and 15c^2+15c+6 > 0 (discriminant 225 - 360 < 0). Oddness gives the
    lower bound."""
    c = unknown("c")
    with given(c >= -1, c <= 1):
        return show(
            15 * c**3 - 9 * c <= 6,
            using=[(1 - c) * (15 * c**2 + 15 * c + 6) == 6 - 15 * c**3 + 9 * c, 15 * c**2 + 15 * c + 6 > 0],
        ) and show(15 * c**3 - 9 * c >= -6, using=[(1 + c) * (15 * c**2 - 15 * c + 6) == 6 + 15 * c**3 - 9 * c, 15 * c**2 - 15 * c + 6 > 0])


@theorem
def the_revolution_integral_of_the_tidal_norm_is_four_pi_kappa_squared_over_h_cubed():
    """Rational part: with p = h^2/kappa, (2 kappa/h)(1/p) = 2 kappa^2/h^3,
    times the angle integral 2 pi gives 4 pi kappa^2/h^3. The polar
    integral of (1 + e cos phi)/p over a revolution is 2 pi/p (join)."""
    h, k = unknown("h", above=0), unknown("kappa", above=0)
    with given(h > 0, k > 0):
        return show((2 * k / h) * (k / h**2) == 2 * k**2 / h**3)


@theorem
def the_tidal_spin_inequality_chain_of_part_two():
    """With r >= d and 4 sigma^2/n^2 <= kappa d/4:
    4 sigma^2/(n^2 r) <= kappa/4. Then with r <= a:
    -k/r^2 + k/(4r^2) + k/(4a^2) <= -k/(2a^2). Let u = 1/r, v = 1/a."""
    k, r, d, a, s2 = (unknown(n, above=0) for n in ("kappa", "r", "d", "a", "4sigma^2 over n^2"))
    with given(r >= d, r <= a, s2 <= k * d / 4):
        return show(s2 / r**3 <= k / (4 * r**2), using=[s2 / r <= k / 4]) and show(
            -k / r**2 + k / (4 * r**2) + k / (4 * a**2) <= -k / (2 * a**2),
            using=[1 / r**2 >= 1 / a**2],
        )


@theorem
def the_condition_list_is_met_by_every_section_above_the_maximum():
    """Each of the numbers is at most S0 = max, so S >= S0 gives them all."""
    S, S0, c1, c2, c3 = (unknown(n, above=0) for n in ("S", "S0", "c1", "c2", "c3"))
    with given(S0 >= c1, S0 >= c2, S0 >= c3, S >= S0):
        return show(S >= c1 and S >= c2 and S >= c3)


@theorem
def the_generic_threshold_is_far_above_the_special_family_threshold():
    """In K = 1 units (time rescaled by c^2 = 1/6) the note 15 pair has
    kappa' = 2/3, h1' = 1/(2 sqrt 6), exponent 4 pi kappa'^2/h1'^3 =
    (768/9) pi sqrt 6. With pi > 314/100 and sqrt 6 > 2449/1000 this is
    > 656. Then B^4 >= exp(4*656) > 2^2624 > 10^780. Only the exact
    integer parts are checked here; the rescaling is by reading."""
    return 2**2624 > 10**780 and 768 * 314 * 2449 > 656 * 9 * 100 * 1000 and 2449**2 < 6 * 1000**2


@theorem
def kepler_flow_variation_bounds():
    """Section 3 of the note: ||D phi_t|| <= M1, ||U|| <= L2 P1 M1^2,
    ||D Phi|| and Lip(D Phi) as listed. Gronwall and variation of constants
    on the unperturbed flow, the integral over a revolution in polar angle,
    and the diagonal norm of a symmetric trilinear form."""
    return sorry("kepler_flow_variation_bounds")


@theorem
def neighbourhood_segment_in_D_prime():
    """Two states of D at distance below rho have their segment in D'
    (gradients of eps and h on the r1/2-ball around D)."""
    return sorry("neighbourhood_segment_in_D_prime")


@theorem
def transport_estimate_with_B():
    """Note 16 section 3: B^2|Delta eps| + B d|T1| + B|Delta T| <= C[...],
    C = 64 J B^2, with the energy-difference bound through the total energy."""
    return sorry("transport_estimate_with_B")


@theorem
def spin_and_energy_persist_on_ascent():
    """Note 15 spin loss <= (28/3) Q and the far potential < W/2 keep the
    true inner state in D on an unresolved ascent."""
    return sorry("spin_and_energy_persist_on_ascent")


@theorem
def cone_improvement():
    """Note 16 section 4: D <= z/1000 gives z'' >= 31 beta z/16,
    |p''| <= 5 beta z/16, w >= w0, |p'| <= (w - w0)/5, strictly improving (2)."""
    return sorry("cone_improvement")


@theorem
def critical_shot_exists():
    """Note 16 section 2: a speed on which R tends to infinity with speed
    tending to zero exists in [0, 3/sqrt(S)] by connectedness."""
    return sorry("critical_shot_exists")


@theorem
def spin_floor_from_hit_floor():
    """Note 16 section 6 with explicit V, T, sigma. The tidal torque and
    radial estimates (factor 128) and the energy speed bound are by reading."""
    return sorry("spin_floor_from_hit_floor")
