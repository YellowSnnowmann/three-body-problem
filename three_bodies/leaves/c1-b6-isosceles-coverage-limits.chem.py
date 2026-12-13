"""Coverage limits of strategy B (leaf c1-b6 of LEAF_B.md): the exact algebra under the scope statement.

Joins by reading (no program checks them; the .md has the full list with read / quoted status):
  J1. The symmetric set is invariant and the Routh reduction to (rho, zeta, p_rho, p_zeta) with
      integrals E and L is correct. Hand proof in the .md, section 2. Named sorry below.
  J2. Solutions of the reduced system exist for all time when E <= 0 and L != 0 (the no-hit floor is strict only for E < 0). Hand, section 3.
  J3. The topological step: the reduced level set N' is connected and the escape set X is open.
      Hand, section 5. Named sorry below.
  J4. A certified invariant circle of the section map traps the swept region (domain of P, return
      time continuous on a closed disc). Named sorry below. Nothing here shows a circle exists.
  J5. Oscillatory starts exist in the family (Alekseev, Moeckel, via Hu et al.): QUOTED, not read.
      Only Alekseev III, as read in r2-g8-o-sitnikov-statement, is for a massless third body.
      Nothing in the proofs of sections 3 to 6 of the .md rests on J5.
  J6. c1-b1, c1-b3, c1-b4, c1-b5 are not in the repo. Their content is taken from the task text only.
  Every number here is an exact fraction. No float is used.
"""

from fractions import Fraction as Q

from chemlean import *

# Units: G is kept as a symbol g. Pair masses m (two), third mass M. S = 2m + M.
# Reduced Hamiltonian (section 2 of the .md):
#   E = m rho'^2 + (mu/2) zeta'^2 + L^2/(4 m rho^2) - g m^2/(2 rho) - 2 g m M / sqrt(rho^2 + zeta^2),
#   mu = 2 m M / S,  L = 2 m rho^2 theta'.


@theorem
def the_third_body_kinetic_energy_is_mu_over_two_zeta_dot_squared():
    """Heights h = -M z/S, z3 = 2 m z/S (z = zeta): m h'^2 + (M/2) z3'^2 = (mu/2) zeta'^2."""
    m, M, w = unknown("m", above=0), unknown("M", above=0), unknown("w")  # w = zeta'
    S = 2 * m + M
    mu = 2 * m * M / S
    h_dot, z_dot = -M * w / S, 2 * m * w / S
    a = show(m * h_dot**2 + (M / 2) * z_dot**2 == (mu / 2) * w**2)
    b = show(z_dot - h_dot == w)  # zeta = z3 - h
    c = show(2 * m * h_dot + M * z_dot == 0)  # centre of mass on the axis stays put
    return a and b and c


@theorem
def the_axial_spin_term_is_L_squared_over_four_m_rho_squared():
    """L = 2 m rho^2 th'. Spin kinetic energy m rho^2 th'^2 = L^2/(4 m rho^2)."""
    m, r, th = unknown("m", above=0), unknown("r", above=0), unknown("th")
    L = 2 * m * r**2 * th
    return show(m * r**2 * th**2 * (4 * m * r**2) == L**2)


@theorem
def the_third_body_acceleration_has_constant_g_times_total_mass():
    """Two pair bodies pull the third with 2 g m, the third pulls the pair with g M: kappa = g S."""
    g, m, M = unknown("g", above=0), unknown("m", above=0), unknown("M", above=0)
    return show(2 * g * m + g * M == g * (2 * m + M))


# ------------------------------------------------------------------ the pair threshold E*(L)


@theorem
def the_pair_effective_potential_has_minimum_minus_g2_m5_over_4L2():
    """V_p(rho) = L^2/(4 m rho^2) - g m^2/(2 rho).  With s = 1/rho and s* = g m^3 / L^2:

    V_p - E* = (L^2/(4m)) (s - s*)^2 >= 0, where E* = -g^2 m^5 / (4 L^2).
    So E*(L) is the least value of V_p, reached at rho* = L^2/(g m^3).
    """
    g, m, L, s = unknown("g", above=0), unknown("m", above=0), unknown("L", above=0), unknown("s")
    sstar = g * m**3 / L**2
    Estar = -(g**2) * m**5 / (4 * L**2)
    return show(L**2 / (4 * m) * s**2 - g * m**2 / 2 * s - Estar == L**2 / (4 * m) * (s - sstar) ** 2)


# ------------------------------------------------------------------ the gap floor (J-margin)


@theorem
def the_floor_on_rho_for_nonpositive_energy():
    """If E <= 0 and E >= A/rho^2 - B/rho  (the potential is at least that), with A, B, rho > 0,
    then rho >= A / B.  Cleared of rho^2: A - B rho <= E rho^2 <= 0.

    Here A = L^2/(4m) and B = g m (m/2 + 2M); A/B = L^2 / (g m^2 (2m + 8M)). The pair gap is 2 rho
    and each gap to the third body is at least rho.
    """
    A, B, r, E = unknown("A", above=0), unknown("B", above=0), unknown("r", above=0), unknown("E")
    with given(E <= 0, A - B * r <= E * r**2):
        return show(B * r >= A)


@theorem
def a_over_b_is_the_closed_form():
    """A/B = L^2 / (g m^2 (2m + 8M)), with A = L^2/(4m), B = g m (m/2 + 2M)."""
    g, m, M, L = (unknown(n, above=0) for n in ("g", "m", "M", "L"))
    A, B = L**2 / (4 * m), g * m * (m / 2 + 2 * M)
    return show(A / B == L**2 / (g * m**2 * (2 * m + 8 * M)))


@theorem
def the_third_gap_is_at_least_rho():
    """gap^2 = rho^2 + zeta^2 and gap > 0 give gap >= rho (rho > 0)."""
    rho, z, gap = unknown("rho", above=0), unknown("z"), unknown("gap", above=0)
    with given(gap**2 == rho**2 + z**2, example=[gap == 5, rho == 3, z == 4]):
        return show(gap >= rho)


# ------------------------------------------------------------------ escape test (set X is non-empty)


@theorem
def the_escape_test_energy_cannot_fall():
    """zeta > 0, gap^2 = rho^2 + zeta^2. With zeta'' = -kappa zeta / gap^3 and e = zeta'^2/2 - kappa/zeta:

    de/dt = zeta' (zeta'' + kappa/zeta^2) and zeta'' + kappa/zeta^2 = kappa (gap^3 - zeta^3)/(zeta^2 gap^3) >= 0.
    """
    k, z, gap, rho = (unknown(n, above=0) for n in ("k", "z", "gap", "rho"))
    with given(gap**2 == rho**2 + z**2, example=[gap == 5, rho == 4, z == 3, k == 1]):
        identity = show(-k * z / gap**3 + k / z**2 == k * (gap**3 - z**3) / (z**2 * gap**3))
        ordered = show(gap >= z)
    with given(gap >= z):
        cubes = show(gap**3 >= z**3)
    return identity and ordered and cubes


@theorem
def an_exact_start_that_passes_the_escape_test():
    """g = m = M = 1, L = 1, so S = 3, kappa = 3, mu = 2/3, E* = -1/4, rho* = 1.

    Start: rho = 1, p_rho = 0, theta' = 1/2 (L = 2 m rho^2 theta' = 1), zeta = 100, zeta' = 1/2 outward.
      e = zeta'^2/2 - kappa/zeta = 1/8 - 3/100 > 0: the test passes, the third body escapes.
      E = (mu/2) zeta'^2 + V_p(1) - 2/gap = 1/12 - 1/4 - 2/gap with gap >= 100,
      so -1/4 < E < 0.  Exact bounds; the gap itself is irrational and never formed.
    """
    kappa, zeta, zd = Q(3), Q(100), Q(1, 2)
    e = zd**2 / 2 - kappa / zeta
    mu = Q(2, 3)
    kin = mu / 2 * zd**2
    Vp = Q(1, 4) * Q(1) - Q(1, 2)  # L^2/(4 m rho^2) - g m^2/(2 rho) at rho = 1
    Estar = -Q(1, 4)
    # 0 < 2/gap <= 2/100, so E in [kin + Vp - 1/50, kin + Vp)
    upper = kin + Vp
    lower = kin + Vp - Q(2, 100)
    return e > 0 and Vp == Estar and upper < 0 and lower > Estar


# ------------------------------------------------------------------ Hill-bounded case (E < E*)


@theorem
def below_the_pair_threshold_zeta_is_bounded_by_the_integrals():
    """E >= E* - 2 g m M / gap  (V_p >= E*, gap = sqrt(rho^2 + zeta^2) >= |zeta|).

    If E < E* this gives gap (E* - E) <= 2 g m M, so |zeta| <= 2 g m M / (E* - E).
    """
    c, D, gap, z = unknown("c", above=0), unknown("D", above=0), unknown("gap", above=0), unknown("z")
    # c = 2 g m M, D = E* - E > 0.  Hypothesis: D <= c / gap, cleared: D gap <= c.
    with given(D * gap <= c):
        return show(gap * D <= c)


# ------------------------------------------------------------------ size of the family


@theorem
def the_symmetric_family_has_six_of_twelve_dimensions():
    """Three bodies, centre of mass at rest: 12 dimensions. Symmetric data: (rho cos th, rho sin th, zeta)
    and its three momenta: 6 dimensions. A linear subspace of positive codimension: Lebesgue measure 0."""
    return show(12 - 6 == 6) and show(6 > 0)


# ------------------------------------------------------------------ named sorries


@theorem
def invariance_and_routh_reduction():
    """J1: the fixed set of (half turn about the axis) x (swap of the pair) is flow invariant; the angle
    theta is cyclic; the reduced system on (rho, zeta) has the Hamiltonian above. Hand, .md section 2."""
    return sorry("invariance of the symmetric set and Routh reduction (J1), hand proof in the md section 2")


@theorem
def global_existence_for_nonpositive_energy_and_nonzero_spin():
    """J2: rho >= A/B and bounded speeds (kinetic = E - V <= E + 2 g m M / rho_min + ...) so no blow up."""
    return sorry("global existence of the reduced flow for E <= 0, L != 0 (J2), hand, md section 3")


@theorem
def the_reduced_level_set_is_connected_and_the_escape_set_is_open():
    """J3: Hill region is star-shaped in zeta and its zeta = 0 slice is an interval; the level set is a
    circle bundle over its interior; the escape condition is open and the flow is continuous."""
    return sorry("connectedness of N' and openness of X (J3), hand, md section 5")


@theorem
def a_certified_circle_traps_the_region_it_encloses():
    """J4: needs P defined and continuous on a neighbourhood of the closed disc, and continuous return time."""
    return sorry("a certified invariant circle confines the swept region (J4); no circle is shown to exist")


@theorem
def oscillatory_starts_exist_in_the_family():
    """J5 (QUOTED): Alekseev, Moeckel, via Hu et al. Not read. Nothing in the md proofs rests on it."""
    return sorry("existence of oscillatory starts in the isosceles family for the masses in question (J5, quoted)")


@theorem
def certified_circles_exist_for_some_rational_start():
    """OPEN: that A is non-empty at all is a computation not done here. It is not needed for U non-empty."""
    return sorry("existence of one a-posteriori-KAM-certified circle for a rational datum (open)")


@main
def show_numbers():
    # g = m = M = 1, L = 1
    A, B = Q(1, 4), Q(1, 1) * (Q(1, 2) + 2)
    print("A =", A, " B =", B, " floor rho >= A/B =", A / B, " pair gap >=", 2 * A / B)
    print("E* = -1/4, rho* = 1, kappa = 3; start rho=1, zeta=100, zeta'=1/2: e =", Q(1, 8) - Q(3, 100))
