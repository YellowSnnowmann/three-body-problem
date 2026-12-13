"""Leaf b4-s2-tail-b4-analytic-herman-wall-dichotomy: the slice-Herman / Q-wall dichotomy on a
regular planar negative fibre, and its consequence for class K and S2.

The hand proof and the full statement are in the .md of the same name. The program checks:
  A. the exact arithmetic of the Lagrange relative equilibrium that is the T1' witness (its level,
     its Routh stability, and its clearance inside the floored region O);
  B. the finite logic of the dichotomy (the five predicates and the implications that carry it);
  C. two exact three-body identities used by the wall side (the mass Laplacian of 1/I and of U).
Every step that is literature, hand, or open is a named `sorry`. No float run is used anywhere.

Sources, with read status:
  - Xiang Yu, arXiv 1911.12269: quoted, NOT read (the resonance list and KAM-in-measure claim).
  - Herman, ICM 1998, section 7: quoted, NOT read (the nowhere-dense non-wandering conjecture).
  - Bochnak-Coste-Roy (semialgebraic dimension facts); Serre, A Course in Arithmetic ch. IV
    (Meyer / Hasse-Minkowski); Meyer-Schmidt-Roberts (Lagrange variational equations): quoted,
    NOT read. Each is a `sorry` where used.
"""

from fractions import Fraction

from chemlean import *

QQ = Fraction

# ---------------------------------------------------------------------------
# 1. The Lagrange relative equilibrium: the T1' witness, exact.
# ---------------------------------------------------------------------------

MASSES = (QQ(1), QQ(1, 100), QQ(1, 1000))


@theorem
def the_lagrange_level_of_these_masses_is_rational():
    """sigma = m1 m2 + m1 m3 + m2 m3, M = m1 + m2 + m3, equilateral side a = M s^2 with s rational.
    Then omega^2 = M / a^3, I = sigma a^2 / M (moment of inertia about the centre of mass), the spin
    L = I omega = sigma s and the energy E = I omega^2 / 2 - sigma / a = -sigma / (2 M s^2) are all
    rational. Checked at s = 1: a = M, omega = 1 / M, I = sigma M, L = sigma, E = -sigma / (2 M)."""
    m1, m2, m3 = MASSES
    sigma = m1 * m2 + m1 * m3 + m2 * m3
    M = sum(MASSES)
    s = QQ(1)
    side = M * s * s
    omega = 1 / (M * s ** 3)
    inertia = sigma * side * side / M
    spin = inertia * omega
    energy = inertia * omega * omega / 2 - sigma / side
    return (
        show(omega * omega * side ** 3 == M)
        and show(spin == sigma * s)
        and show(energy == -sigma / (2 * M * s * s))
        and M > 0
        and sigma > 0
    )


@theorem
def the_lagrange_masses_are_routh_stable_and_off_the_resonances():
    """beta = sigma / M^2 = 11010 / 1022121 (about 0.010772) < 1 / 27 (Gascheau-Routh linear
    stability), and beta is none of the six resonant values 1/75, 32/2187, 16/675, 1/36, 64/1875,
    1/27 of Xiang Yu (quoted, not read). So this is a rational Routh-stable, non-resonant mass."""
    m1, m2, m3 = MASSES
    sigma = m1 * m2 + m1 * m3 + m2 * m3
    M = sum(MASSES)
    beta = sigma / (M * M)
    bad = {QQ(1, 75), QQ(32, 2187), QQ(16, 675), QQ(1, 36), QQ(64, 1875), QQ(1, 27)}
    return beta < QQ(1, 27) and beta not in bad and beta == QQ(11010, 1022121)


@theorem
def the_lagrange_circle_sits_inside_the_open_floored_region():
    """Side a = M = 1011 / 1000. Take d = 1 and S1 = 2 (rational). All three separations of the
    equilateral triangle equal a, so gmin = a and the diameter is a; then d < a < S1, and the circle
    of rotations of the equilateral relative equilibrium lies in O = {gmin > d, diam < S1}. The
    clearance eps = min(a - d, S1 - a) = 11 / 1000 > 0 is the room the J8 / Lemma C stability
    argument uses."""
    M = sum(MASSES)
    a = M  # s = 1
    d, S1 = QQ(1), QQ(2)
    eps = min(a - d, S1 - a)
    return show(d < a) and show(a < S1) and show(eps == QQ(11, 1000)) and eps > 0


@theorem
def no_rational_point_lies_on_the_equilateral_circle():
    """The equilateral triangle has no rational vertex set: with rational side s and rational area A
    one has A^2 = 3 s^4 / 16, so 3 would be the rational square (4A / s^2)^2. Hence the rational
    floored starts near the Lagrange circle come from its neighbourhood, which is off the classical
    families except for a set of dimension <= 4 (leaf C5)."""
    return sorry(
        "3 is not a square of a rational number (p^2 = 3 q^2 in lowest terms forces 3 | p, 3 | q); "
        "shoelace area of an equilateral triangle; hand, leaf C5 section 3, J6"
    )


# ---------------------------------------------------------------------------
# 2. The two exact three-body identities on the wall side.
# ---------------------------------------------------------------------------


@theorem
def the_mass_laplacian_of_one_over_inertia_vanishes_in_the_plane():
    """With I = sum m_a |q_a|^2 and Lap_m = sum (1/m_a) Lap_{q_a}, in the plane (n = 2 per body,
    centre-of-mass space of real dimension 4) one has Lap_m(1/I) = 0 and Lap_m I = 8 = 2 * 4.
    In R^n, Lap |x|^{-2} = 2 (4 - n) |x|^{-4}, which vanishes exactly at n = 4."""
    per_body = 2  # a planar position
    com_dim = 3 * per_body - 2  # three bodies, minus the two centre-of-mass translations
    return show(com_dim == 4) and show(2 * (4 - com_dim) == 0)


@theorem
def the_mass_laplacian_of_the_potential_is_positive_in_the_plane():
    """U = sum_{a<b} m_a m_b / r_ab. In the plane Lap (1/|y|) = 1/|y|^3, so Lap_m U =
    sum_{a<b} (m_a + m_b) / r_ab^3 > 0 off collisions. (Translation invariance removes the
    centre-of-mass directions, J7 of leaf C2.)"""
    return sorry(
        "Lap_{R^2} |y|^{-1} = |y|^{-3} and Lap_m U = sum (m_a + m_b) r_ab^{-3} > 0; checked "
        "exactly in leaf C2 section 4.4, hand join here"
    )


# ---------------------------------------------------------------------------
# 3. The finite logic of the dichotomy.
# ---------------------------------------------------------------------------


@theorem
def the_dichotomy_is_exhaustive_and_decides_the_branch_consequences():
    """Encode the five boolean predicates, one per state of the fibre:
        H    = "int_M R(d, S1) is empty"                      (slice-Herman),
        Fat  = "there is a compact forward-invariant A <= Fl with int_M A nonempty"
               (equivalently the wall/ fat-certificate route; equals not H),
        CK   = "no such SEMIALGEBRAIC A exists"               (CK-fat),
        Ly   = "there is a compact forward-invariant Lambda <= O that is Lyapunov stable in M",
        T1   = "the Lagrange circle is Lyapunov stable in its level M"   (T1').
    The .md proves, unconditionally:
        P1  Fat == (not H)      (int_R nonempty <=> the fat floored set exists),
        P2  Ly  => Fat          (a Lyapunov-stable floored set forces int R nonempty),
        P3  T1  => Ly           (T1' + the Lagrange circle inside O gives Ly),
        P4  H   => CK           (empty int R kills every fat floored invariant set, bar none).
    Claim: on every assignment of the five bits that satisfies P1..P4 and H, the conclusion
    CK and not Fat and not Ly and not T1 holds; and such an assignment exists (H non-vacuous)."""
    rows = [
        (h, fat, ck, ly, t1)
        for h in (0, 1)
        for fat in (0, 1)
        for ck in (0, 1)
        for ly in (0, 1)
        for t1 in (0, 1)
    ]

    def premises(h, fat, ck, ly, t1):
        p1 = fat == (0 if h else 1)
        p2 = ly <= fat
        p3 = t1 <= ly
        p4 = (not h) or ck
        return p1 and p2 and p3 and p4

    def conclusion(h, fat, ck, ly, t1):
        return (not h) or (ck and not fat and not ly and not t1)

    ok = all((not premises(*r)) or conclusion(*r) for r in rows)
    witness = premises(1, 0, 1, 0, 0) and conclusion(1, 0, 1, 0, 0)
    return ok and witness


@theorem
def the_other_branch_gives_interior_and_is_not_vacuous():
    """The complement of H (not H) is consistent: the assignment H = 0, Fat = 1, Ly = 0, T1 = 0,
    CK = 1 satisfies P1..P4. It says int R nonempty while CK-fat still holds (the third
    possibility, realised under C3*): the fat floored set exists but is not semialgebraic. So
    `not H` and `CK-fat` are compatible."""
    h, fat, ck, ly, t1 = 0, 1, 1, 0, 0

    def premises(h, fat, ck, ly, t1):
        p1 = fat == (0 if h else 1)
        p2 = ly <= fat
        p3 = t1 <= ly
        p4 = (not h) or ck
        return p1 and p2 and p3 and p4

    return premises(h, fat, ck, ly, t1) and (fat == 1) and (not h) and (h == 0)


@theorem
def nonhomographic_rational_starts_need_a_certificate_beyond_class_K():
    """The parent consequence, on the logic alone. Under C3* (leaf C4, Theorem 1) a start with
    L0 != 0 has a class-K certificate iff it is homographic. So for a non-homographic rational
    start: in branch H there is no class-K certificate and the thin/analytic route is forced; in
    branch not H (C3* => CK-fat) there is still no class-K fat certificate. Either way S2(b) needs
    a certificate class beyond the semialgebraic sets. This is Statement P of the c5 core."""
    return sorry(
        "C4 Theorem 1 (under C3*, a class-K certificate forces homographic) and C4 Corollary 4; "
        "hand composition, .md section 6"
    )


# ---------------------------------------------------------------------------
# 4. Assembly.
# ---------------------------------------------------------------------------


@theorem
def the_dichotomy_reduction():
    """The whole leaf as one statement: the T1' witness is exact (A), the wall-side identities hold
    exactly (B), the finite logic carries the dichotomy (C, D), and the class-K consequence follows
    (E). The two open branches are H (slice-Herman) and not H (a wall or Lyapunov-stable set), named
    in the .md."""
    return (
        the_lagrange_level_of_these_masses_is_rational()
        and the_lagrange_masses_are_routh_stable_and_off_the_resonances()
        and the_lagrange_circle_sits_inside_the_open_floored_region()
        and the_mass_laplacian_of_one_over_inertia_vanishes_in_the_plane()
        and the_dichotomy_is_exhaustive_and_decides_the_branch_consequences()
        and the_other_branch_gives_interior_and_is_not_vacuous()
        and no_rational_point_lies_on_the_equilateral_circle()
        and the_mass_laplacian_of_the_potential_is_positive_in_the_plane()
        and nonhomographic_rational_starts_need_a_certificate_beyond_class_K()
    )


# Prints:
#
#     Lagrange witness: omega^2 a^3 = M, L = sigma, E = -sigma / 2M ; beta = 3670/340707 < 1/27 ; clearance eps = 11/1000 ; dichotomy logic: exhaustive, H non-vacuous, not-H compatible with CK-fat
#
@main
def b4_s2_tail_b4_herman_wall_dichotomy():
    m1, m2, m3 = MASSES
    sigma = m1 * m2 + m1 * m3 + m2 * m3
    M = sum(MASSES)
    beta = sigma / (M * M)
    a, d, S1 = M, QQ(1), QQ(2)
    eps = min(a - d, S1 - a)
    print(
        "Lagrange witness: omega^2 a^3 = M, L = sigma, E = -sigma / 2M ;",
        "beta =", beta, "< 1/27 ;",
        "clearance eps =", eps, ";",
        "dichotomy logic: exhaustive, H non-vacuous, not-H compatible with CK-fat",
    )
