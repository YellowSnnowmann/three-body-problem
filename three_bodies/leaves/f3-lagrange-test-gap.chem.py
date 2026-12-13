from chemlean import *

# Lemma f3-lagrange-test-gap.  See f3-lagrange-test-gap.md.
#
# Joins by reading, not checked here (numbered as in the .md):
#  J1. The scaling ansatz x_i(t) = c + (r(t)/r0) (x_i0 - c) solves the motion if the start is a
#      central configuration, because then a_i = (G M / r^3)(c - x_i) is parallel to x_i - c.
#      (The vector identity behind it is checked below; the ODE step is read.)
#  J2. Soundness of interval enclosures: the true value lies in [least, most] of a Quantity, so if
#      the exact value fails a strict test, no enclosure of it passes. Read, not checked.
#  J3. How `all_part` and `leaves_a_loose_pair` compute: by reading their code
#      (three_bodies/for_ever_parting.chem.py), quoted in the .md.
#  J4. s -> 0 : r^(3/2) grows linearly; the calculus step is read.
# No outside sources are used.

M1 = unknown("m1", above=0)
M2 = unknown("m2", above=0)
M3 = unknown("m3", above=0)
MT = M1 + M2 + M3
SIGMA = M1 * M2 + M1 * M3 + M2 * M3
G = unknown("G", above=0)
r = unknown("r", above=0)
s = unknown("s", above=0)  # r'


@theorem
def pull_on_body_one_is_toward_the_centre_when_all_sides_are_equal():
    """Sides all r: m2 (x2 - x1) + m3 (x3 - x1) = M (c - x1), so a_1 = (G M / r^3)(c - x_1)."""
    a1, a2, b1, b2, c1, c2 = (unknown(n) for n in ("a1", "a2", "b1", "b2", "c1", "c2"))
    # body 1 at (a1, a2), body 2 at (b1, b2), body 3 at (c1, c2); M c = m1 x1 + m2 x2 + m3 x3.
    sum1 = M2 * (b1 - a1) + M3 * (c1 - a1)
    sum2 = M2 * (b2 - a2) + M3 * (c2 - a2)
    mc1 = M1 * a1 + M2 * b1 + M3 * c1
    mc2 = M1 * a2 + M2 * b2 + M3 * c2
    return show(sum1 == mc1 - MT * a1) and show(sum2 == mc2 - MT * a2)


@theorem
def lagrange_identity_for_the_inertia_about_the_centre():
    """M sum m_i |x_i|^2 - |sum m_i x_i|^2 = sum_{i<j} m_i m_j |x_i - x_j|^2 (two directions)."""
    a1, a2, b1, b2, c1, c2 = (unknown(n) for n in ("a1", "a2", "b1", "b2", "c1", "c2"))
    lhs = (
        MT * (M1 * (a1**2 + a2**2) + M2 * (b1**2 + b2**2) + M3 * (c1**2 + c2**2))
        - (M1 * a1 + M2 * b1 + M3 * c1) ** 2
        - (M1 * a2 + M2 * b2 + M3 * c2) ** 2
    )
    rhs = (
        M1 * M2 * ((a1 - b1) ** 2 + (a2 - b2) ** 2)
        + M1 * M3 * ((a1 - c1) ** 2 + (a2 - c2) ** 2)
        + M2 * M3 * ((b1 - c1) ** 2 + (b2 - c2) ** 2)
    )
    return show(lhs == rhs)


@theorem
def zero_energy_gives_r_prime_squared_r_equals_2GM():
    """K = (sigma / 2M) s^2 (all sides r, by the identity above) and U = -G sigma / r; K + U = 0."""
    with given((SIGMA / (2 * MT)) * s**2 - G * SIGMA / r == 0):
        return show(s**2 * r == 2 * G * MT)


@theorem
def equal_masses_give_6Gm():
    m = unknown("m", above=0)
    with given((3 * m**2 / (2 * 3 * m)) * s**2 - G * 3 * m**2 / r == 0):
        return show(s**2 * r == 6 * G * m)


@theorem
def acceleration_of_the_side_matches_the_energy_law():
    """If r'' = -G M / r^2 and s^2 r = 2 G M then d/dt (s^2 r) = 2 s r'' r + s^3 = 0."""
    rpp = -G * MT / r**2
    with given(s**2 * r == 2 * G * MT):
        return show(2 * s * rpp * r + s**3 == 0)


# --- all_part on the orbit: pair k with third mass mk fails, for every mass. ---
MK = unknown("mk", above=0)
W = s / 2


@theorem
def the_all_part_inequality_for_a_pair_fails_by_a_fixed_gap():
    """w^2 r = G M / 2, while the test needs w^2 r > G (M + mk).  The gap is G (M/2 + mk) > 0."""
    with given(s**2 * r == 2 * G * MT, MK <= MT):
        w2r = W**2 * r
        return show(w2r == G * MT / 2) and show(w2r < G * (MT + MK))


@theorem
def the_pair_margin_is_negative():
    """s - w - lost = w - G (M + mk) / (w r) < 0, i.e. the test's own quantity is negative."""
    with given(s**2 * r == 2 * G * MT, MK <= MT):
        # (w - lost) * (w r) = w^2 r - G (M + mk) = -G (M/2 + mk) < 0, and w r > 0.
        return show((W * (W * r) - G * (MT + MK)) < 0)


@theorem
def equal_masses_ratio_is_3_over_8():
    m = unknown("m", above=0)
    with given(s**2 * r == 6 * G * m):
        w2r = W**2 * r
        return show(w2r == 3 * G * m / 2) and show(8 * w2r == 3 * (4 * G * m))


@theorem
def the_ratio_is_below_one_half_and_at_most_3_over_8_for_the_heaviest():
    """ratio_k = (M/2)/(M+mk).  For every mk > 0 it is below 1/2: M < M + mk.
    For mk >= M/3 (the heaviest body is) it is at most 3/8: 8 M <= 6 (M + mk) iff mk >= M/3."""
    a = show(MT < MT + MK)
    with given(3 * MK >= MT):
        b = show(8 * MT <= 6 * (MT + MK))
    return a and b


# --- leaves_a_loose_pair on the orbit: the loss term alone beats R'^2. ---
# Leaver j; pair i,k with masses mi, mk; p = pair centre.  Stewart / Apollonius:
#   |x_j - p|^2 = (mi |x_j - x_i|^2 + mk |x_j - x_k|^2) / (mi + mk) - mi mk |x_i - x_k|^2 / (mi + mk)^2
MI = unknown("mi", above=0)
MKK = unknown("mk2", above=0)


@theorem
def distance_from_leaver_to_pair_centre_by_stewart():
    """Checked in two directions with free coordinates, cleared of denominators."""
    a1, a2, b1, b2, c1, c2 = (unknown(n) for n in ("a1", "a2", "b1", "b2", "c1", "c2"))
    # leaver at (a1, a2); pair bodies at (b1, b2) mass mi and (c1, c2) mass mk2.
    P = MI + MKK
    d1 = P * a1 - (MI * b1 + MKK * c1)
    d2 = P * a2 - (MI * b2 + MKK * c2)  # P (x_j - p)
    lhs = d1**2 + d2**2  # P^2 R^2
    rhs = P * (
        MI * ((a1 - b1) ** 2 + (a2 - b2) ** 2) + MKK * ((a1 - c1) ** 2 + (a2 - c2) ** 2)
    ) - MI * MKK * ((b1 - c1) ** 2 + (b2 - c2) ** 2)
    return show(lhs == rhs)


@theorem
def the_leaver_is_nearer_the_pair_centre_than_a_side():
    """All sides r: P^2 R^2 = P^2 r^2 - mi mk r^2, so R^2 = r^2 (1 - tau), tau = mi mk / P^2 > 0."""
    R2 = unknown("R2", above=0)
    P = MI + MKK
    with given(P**2 * R2 == (P**2 - MI * MKK) * r**2):
        return show(R2 < r**2) and show(R2 * 4 >= 3 * r**2)  # tau <= 1/4 too


@theorem
def leaver_speed_squared_is_below_the_loss_term_for_every_mass():
    """R' = (R/r) s, s^2 r = 2 G M.  Then R'^2 R = R^3 s^2 / r^2 < r s^2 = 2 G M, i.e. R'^2 < 2 G M / R.

    leaves_a_loose_pair needs leaving^2 > slow^2 + 2 (slow/(slow-spread)) G M/(R-A) >= 2 G M / R.
    So it cannot hold."""
    R = unknown("R", above=0)
    Rp = unknown("Rp", above=0)
    with given(
        R < r,
        Rp * r == R * s,
        s**2 * r == 2 * G * MT,
    ):
        # Rp^2 r^2 = R^2 s^2, so Rp^2 R r^2 = R^3 s^2 < r^3 s^2, giving Rp^2 R < r s^2 = 2 G M.
        return show(Rp**2 * R * r**2 < r**3 * s**2) and show(Rp**2 * R < 2 * G * MT)


@theorem
def equal_mass_factor_is_3_over_4_to_the_3_over_2():
    """Equal masses: R^2 = 3 r^2 / 4, so R'^2 / (2 G M / R) = (R/r)^3 = (3/4)^(3/2) ~ 0.6495 < 1."""
    # Squared: (3/4)^3 = 27/64 < 1.
    return show(exact("27/64") < 1)


@theorem
def equal_mass_numbers_agree_with_the_two_routes():
    """R'^2 = (3/4) * 6 G m / r = 9/2 G m / r; loss >= 2 G (3m) / R = 4 sqrt3 G m / r.
    (9/2)^2 = 81/4 = 20.25 < 48 = (4 sqrt3)^2, so R'^2 < loss."""
    return show(exact("81/4") < 48)


# --- Mass sweep: the exact ratios on a grid (exact rationals, evidence only; the theorems
# above are the proof). ---
def _all_part_ratio(m1, m2, m3, k):
    mass = (m1, m2, m3)
    M = sum(mass)
    return (M / 2) / (M + mass[k])


@theorem
def a_rational_grid_never_reaches_one_half():
    top = 0
    for a in range(1, 13):
        for b in range(1, 13):
            for c in range(1, 13):
                for k in range(3):
                    top = max(top, _all_part_ratio(exact(a), exact(b), exact(c), k))
    return top < exact("1/2")


@theorem
def a_rational_grid_has_best_whole_test_ratio_3_over_8():
    best = 0
    for a in range(1, 13):
        for b in range(1, 13):
            for c in range(1, 13):
                worst = min(_all_part_ratio(exact(a), exact(b), exact(c), k) for k in range(3))
                best = max(best, worst)
    return best == exact("3/8")


@main
def report():
    print("all_part: w^2 r = G M / 2 vs G (M + mk): ratio M / (2 (M + mk)) < 1/2 for every pair;")
    print("whole test ratio = M / (2 (M + m_max)) <= 3/8, equal masses 3/8, so fails by 8/3.")
    print("leaves_a_loose_pair: R'^2 / (2 G M / R) = (1 - tau)^(3/2) < 1, equal masses (3/4)^(3/2).")
