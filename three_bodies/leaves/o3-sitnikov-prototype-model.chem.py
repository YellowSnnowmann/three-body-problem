from chemlean import *

# Lemma o3-sitnikov-prototype-model: exact bookkeeping for the Sitnikov template.
#
# JOINS BY READING (no program here checks them):
#   J1. The Alekseev/Moser/Sitnikov theorem (shift on infinitely many symbols
#       for small e) is quoted from memory. It is the sorry `sitnikov_shift`.
#   J2. The Melnikov simple-zero hypothesis is the sorry `melnikov_simple_zeros`.
#   J3. McGehee's stable manifold theorem at parabolic infinity is the sorry
#       `parabolic_infinity_manifolds`.
#   J4. That the formulas below are the right ones for the Sitnikov problem is
#       read from the md (sections 2 and 4), not checked by a program.
# Sources: Sitnikov 1960, Alekseev 1968-69, Moser 1973, McGehee 1973,
# Llibre-Simo 1980, Chazy 1922. NONE of them read. Nothing rests on them.

# Parabolic escape z = c t^(2/3) for z'' = -1/z^2: the coefficient identity is
# (2/9) c = c^(-2), that is c^3 = 9/2.
c3 = exact("9/2")


@theorem
def parabolic_coefficient():
    """z = c t^(2/3) has z'' = -(2/9) c t^(-4/3) and -1/z^2 = -c^(-2) t^(-4/3).
    Equal iff (2/9) c^3 = 1, that is c^3 = 9/2."""
    return exact("2/9") * c3 == 1


@theorem
def primary_period_is_two_pi():
    """Masses 1/2 each, mean distance from centre rho = 1/2, so mutual semi-major axis a = 1,
    total mass 1: Kepler gives n^2 a^3 = 1, so n = 1 and the period is 2 pi."""
    rho = exact("1/2")
    a = 2 * rho
    return a**3 == 1


@theorem
def force_on_axis_has_unit_total_mass():
    """Two masses 1/2 each give coefficient 1/2 + 1/2 = 1 in z'' = -z/(z^2+r^2)^(3/2)."""
    return exact("1/2") + exact("1/2") == 1


# Radial Kepler excursion 0 -> 2a -> 0 has duration 2 pi a^(3/2). Set it equal
# to n primary periods 2 pi n: a^3 = n^2, height 2a, so (height)^3 = 8 n^2.
@theorem
def excursion_height_cubed():
    """If a^3 = n^2 then (2a)^3 = 8 n^2. Checked for a = 4^j, n = 8^j (where a is whole)."""
    return all((2 * 4**j) ** 3 == 8 * (8**j) ** 2 for j in range(0, 40))


@theorem
def two_power_heights_are_allowed():
    """n = 8^j gives a^3 = 64^j = (4^j)^3, so a = 4^j and the peak is 2 * 4^j."""
    return all((4**j) ** 3 == (8**j) ** 2 for j in range(0, 40))


@theorem
def reduced_dimensions():
    """Hand count (J4). Planar: 8 (after centre of mass) - 1 (rotation) - 1 (angular momentum)
    = 6; minus energy 5; minus section 4. Spatial: 12 -> 8 -> 7 -> 6. Sitnikov: (z, z', t mod T)
    is 3, section 2. Extra directions: planar 4-2 = 2, spatial 6-2 = 4."""
    planar = 8 - 1 - 1 - 1 - 1
    spatial = 8 - 1 - 1
    return planar == 4 and spatial == 6 and planar - 2 == 2 and spatial - 2 == 4


@theorem
def parabolic_infinity_manifolds():
    return sorry(
        "parabolic_infinity_manifolds: McGehee 1973 stable manifold theorem at the degenerate "
        "fixed point (periodic orbit) at z = infinity, for 0 < e < e0; quoted, not read"
    )


@theorem
def melnikov_simple_zeros():
    return sorry(
        "melnikov_simple_zeros: the Melnikov function of the separatrix splitting at infinity "
        "has a simple zero for small e > 0; quoted from Alekseev/Moser/Llibre-Simo, not read"
    )


@theorem
def sitnikov_shift():
    return sorry(
        "sitnikov_shift: for 0 < e < e0 there is N and an invariant set on which the "
        "return map is conjugate to the full shift on symbols n >= N; quoted, not read"
    )


@main
def show():
    print("c^3 =", c3, "; height^3 = 8 n^2; planar extra 2, spatial extra 4")
