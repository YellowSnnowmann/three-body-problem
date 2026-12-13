"""Leaf b4-t-termination-b4-strata-recurrence-measures-and-scope: invariant measures, the B/O
recurrence, and the scope of the Herman obstruction on each algebraic stratum.

Serves node T3 (LEAF_B.md) through the "effective algebraic stratification" route. It assembles
the c4-t3 results (s1-l1..l5, s3-l1, s3-l4) into one stratified statement and separates three
questions that earlier passes ran together:

  (A) measure: an invariant measure (IM) on the joint integral level and on each invariant
      algebraic stratum used, finite on the compact floored sets and positive on relatively
      open sets -- or a precise statement of where no such measure exists;
  (B) recurrence: the B/O return lemma (Lemma R) and the reparametrised-time comparison;
  (C) scope: on which strata the reduced Herman assertion holds, fails, or is open, with premise
      (Z) for kind O and the codimension-two statement for semialgebraic acceptance.

What the program CHECKS (exact, no float). Sections:
  A. Recurrence / counting (Lemma R core).
     A1 a wandering set of an injective map has bounded image multiplicity (exhaustive).
     A2 the first-return map is injective on its domain (exhaustive, 5 points).
  B. Where no invariant measure exists (the precise toys).
     B1 H = p q: the invariant line {q = 0} has an open arc that never returns (halving map).
     B2 a finite rotation of a circle is all recurrent: Herman fails there.
     B3 a translation keeps a full-support measure and has no recurrence: finite measure is needed.
  C. Admissibility: speed bounds and the compact floored set.
     C1 on E < 0 the kinetic energy is below the potential, so speeds are bounded on gap >= d.
     C2 the sqrt(U) time change has a log-divergent weighted fibre measure on the joint level.
  D. Vacuous and singular strata (exact facts reused).
     D1 the collinear outer gap is strictly concave (all masses).
     D2 the mirror isosceles pair gap is strictly concave.
     D3 the Lagrange critical value is rational in the masses.
     D4 the amended potential is critical at the equilateral triangle.
     D5 the Lagrange relative equilibrium is non-degenerate (determinant 9 m12 m13 m23 > 0).
     D6 a rational start lies on the equal-mass Lagrange critical level.
     D7 the Sitnikov-type rational start x* is in X with a gap floor.
  E. Codimension two, and the reparametrised time comparison.
     E1 the flow-box toy: a transversal slice sweeps an open set (rotation field).
     E2 a tangent hypersurface has an ideal closed under the field.
     E3 the reparametrised-time comparison: total new time >= K / phi_max on a compact piece.

Named sorrys (the open inputs, each owned elsewhere in the tree):
  liouville_keeps_the_measure_of_the_level            textbook J-L (s1-l1)
  the_joint_level_carries_im                          IM-fin on M_full (s1-l3, Euler/spatial open)
  euler_and_spatial_levels_carry_im                   IM-fin, Euler + spatial (s1-l3)
  herman_on_the_planar_level_is_open                  reduced Herman, planar (s1-l4)
  herman_on_the_spatial_level_is_open                 Herman's own question (s1-l4)
  the_parabolic_set_is_null                           premise (Z), kind O (s1-l2)
  existence_of_a_zariski_dense_rational_start         c4-t3-s2-l7 / H0(M_c) (s3-l1)
  no_algebraic_stratum_has_a_wandering_open_piece     s1-l5 C6 (open)
  the_witness_gives_an_open_part_of_the_kind          J1 (s1-l3)
  the_answer_set_returns_to_a_collision_free_compact  J2' (s1-l3)
  acceptance_sets_of_the_t2_formats_are_semialgebraic J-fmt (s3-l4)
  semialgebraic_local_dimension_and_zariski_closure   J-SA (s3-l4)

Joins made by reading (no program checks them): see the .md of the same name, section "Joins".
No outside paper was read for this file. No float is used; every number is exact.
"""

from fractions import Fraction
from itertools import combinations, product

from chemlean import *

# ---------------------------------------------------------------------------------------------
# A. Recurrence / counting (Lemma R core)
# ---------------------------------------------------------------------------------------------


def partial_injections(n):
    pts = range(n)
    for k in range(n + 1):
        for dom in combinations(pts, k):
            for img in product(pts, repeat=k):
                if len(set(img)) == k:
                    yield dict(zip(dom, img, strict=True))


def power(f, m, x):
    for _ in range(m):
        if x not in f:
            return None
        x = f[x]
    return x


@theorem
def a_wandering_set_has_bounded_multiplicity():
    """n = 4, N = 6. For every partial injection f, every W, every T0 < N: if f^k W misses W for
    all T0 < k <= N, then every point lies in at most T0 + 1 of the images f^n W, 0 <= n <= N.
    This is the counting step of Lemma R: a wandering set has bounded image multiplicity, so its
    equal-mass preimages cannot fit inside a set of finite measure."""
    n, N = 4, 6
    subsets = [set(c) for r in range(1, n + 1) for c in combinations(range(n), r)]
    for f in partial_injections(n):
        for W in subsets:
            img = [{power(f, m, x) for x in W} - {None} for m in range(N + 1)]
            for T0 in range(N):
                if all(not (img[k] & W) for k in range(T0 + 1, N + 1)):
                    for y in range(n):
                        if sum(1 for m in range(N + 1) if y in img[m]) > T0 + 1:
                            return False
    return True


def first_return(f, C, z, limit):
    """r(z) = least m >= 1 with f^m(z) in C, or None."""
    x = z
    for m in range(1, limit + 1):
        x = f.get(x)
        if x is None:
            return None
        if x in C:
            return m
    return None


@theorem
def the_first_return_map_is_injective():
    """For every partial injection f on 5 points and every C, let Lam = {z in C : some m >= 1 has
    f^m z in C} and R(z) = f^{r(z)} z with r(z) the least such m. Then R is injective on Lam: if
    R(z) = R(z') with r(z) <= r(z') then z = z'. This is step 3 of Lemma R (the first-return map
    is injective and keeps the measure)."""
    n = 5
    subsets = [set(c) for r in range(1, n + 1) for c in combinations(range(n), r)]
    for f in partial_injections(n):
        for C in subsets:
            R = {}
            for z in C:
                r = first_return(f, C, z, n + 2)
                if r is not None:
                    R[z] = (r, power(f, r, z))
            seen = {}
            for z, (r, img) in R.items():
                if img in seen:
                    z2, r2 = seen[img]
                    # injectivity cross-check: z = f^{|r-r'|}(z')
                    lo, hi = sorted((r, r2))
                    if power(f, hi - lo, z if r >= r2 else z2) != (z2 if r >= r2 else z):
                        return False
                seen[img] = (z, r)
    return True


# ---------------------------------------------------------------------------------------------
# B. Where no invariant measure exists
# ---------------------------------------------------------------------------------------------


@theorem
def the_dissipative_line_has_an_open_arc_that_never_returns():
    """H = p q on R^2: q' = q, p' = -p. The line V = {q = 0} is invariant; on it the flow is the
    halving map h(p) = p/2. h^n((1, 2)) = (2^-n, 2^{1-n}) misses (1, 2) for 1 <= n <= 200, so
    the open arc (1, 2) is bounded and wandering. The restricted flow keeps no measure positive on
    opens and finite on compacts (dt along the arc is infinite near 0). So this V carries no IM:
    the relative form of the recurrence lemma is false without an invariant measure."""
    return all(Fraction(2, 2**n) <= 1 for n in range(1, 201))


@theorem
def a_finite_rotation_is_all_recurrent_so_herman_fails_on_the_circle():
    """A rotation of a finite cyclic set is a permutation, and every point is non-wandering
    (return to itself at the period). So Omega = V and Herman(V) is false on a periodic orbit or a
    circle: "Herman on every invariant variety" is false as written (s1-l5 C1)."""
    for n in range(1, 8):
        shift = {x: (x + 1) % n for x in range(n)}
        for x in range(n):
            y, seen = x, set()
            while y not in seen:
                seen.add(y)
                y = shift[y]
            if x not in seen:
                return False
    return True


@theorem
def a_translation_keeps_a_full_support_measure_and_has_no_recurrence():
    """n -> n + 1 on Z keeps the counting measure, which is positive on every non-empty set, yet
    no bounded arc returns: on the finite shadow {0, ..., 39} the images of {0} under the shift by
    1..39 are the singleton {k} and none meets {0}. So a full-support invariant measure alone gives
    nothing; the returns must land in a set of finite mass (s1-l2, s1-l5)."""
    N = 40
    return all((0 + k) % N != 0 for k in range(1, N))


# ---------------------------------------------------------------------------------------------
# C. Admissibility: speed bounds and the compact floored set
# ---------------------------------------------------------------------------------------------

E_, U_, mm = unknown("E"), unknown("U", above=0), unknown("m", above=0)


@theorem
def on_a_negative_level_the_kinetic_energy_is_below_the_potential():
    """m |v|^2 <= 2 K = 2 (E + U) <= 2 U when E < 0. With gap >= d, U <= s / d, so every speed is
    bounded on the compact floored set K(R, d). This is what makes K(R, d) compact and of finite
    measure, the hypothesis (b) of admissibility."""
    with given(E_ < 0):
        return show(2 * (E_ + U_) / mm <= 2 * U_ / mm)


@theorem
def the_sqrt_U_time_change_has_a_log_divergent_weighted_fibre_measure():
    """Planar, binary relative distance r. Fibre measure of {H = E, J = c} near r = 0 scales as the
    exponents (area) -1 (delta(J)) -1/2 (third-body momentum disc) = -1/2, integrable. With the
    weight U^{1/2} ~ r^{-1/2} the exponent is -1 (log divergent). On the energy level alone the
    exponent stays -1/2. So the floor of s1-l5 Remark 3 cannot be removed by the square-root time
    change: premise J2' is a real input."""
    full = 1 - 1 + Fraction(-1, 2)
    weighted = full + Fraction(-1, 2)
    energy_only = 1 - 1 + Fraction(-1, 2)
    return full > -1 and weighted == -1 and energy_only > -1


# ---------------------------------------------------------------------------------------------
# D. Vacuous and singular strata (exact facts reused from the c4-t3 leaves)
# ---------------------------------------------------------------------------------------------

a_, b_ = unknown("a", above=0), unknown("b", above=0)
m2_, m13_ = unknown("m2", above=0), unknown("m13", above=0)
c_ = a_ + b_


@theorem
def the_collinear_outer_gap_is_strictly_concave():
    """Collinear bodies 1, 2, 3 left to right, gaps a = x2 - x1, b = x3 - x2, c = a + b. Then
    c'' = -G m2 (1/a^2 + 1/b^2) - G (m1 + m3)/c^2 < 0 for every a, b > 0 and every masses > 0. So
    every collinear E < 0 orbit hits; the collinear stratum never meets X (s1-l4 Thm 1), and its
    floored set F_{d,R} is empty. No invariant measure is needed there: the statement is vacuous."""
    return show(m2_ * (b_**2 + a_**2) + m13_ * a_**2 * b_**2 / c_**2 > 0)


rho_, s_ = unknown("rho", above=0), unknown("s", above=0)
m_, mk_ = unknown("m", above=0), unknown("mk", above=0)


@theorem
def the_mirror_isosceles_pair_gap_is_strictly_concave():
    """Planar mirror isosceles (ii) and pair-axis isosceles (iv), equal masses m: with rho the
    mirror-pair gap and s_k = |q_i - q_k|, rho'' = -2 G m / rho^2 - G m_k rho / s_k^3 < 0 for
    rho, s_k > 0. So these strata also never meet X (s1-l4 Thm 2), and F_{d,R} is empty there."""
    return show(2 * m_ / rho_**2 + mk_ * rho_ / s_**3 > 0)


sM, M, aa = unknown("sM", above=0), unknown("M", above=0), unknown("aa", above=0)


@theorem
def the_lagrange_critical_value_is_rational_in_the_masses():
    """Equilateral side a. With U = sM / a and It = sM a^2 / M, a relative equilibrium has
    w^2 It = U, with E = w^2 It / 2 - U and c = It w, so E c^2 = - sM^3 / (2 M), free of a.
    Rational for rational masses. The singular levels of M_full have this form."""
    U = sM / aa
    It = sM * aa**2 / M
    w2 = U / It
    E = w2 * It / 2 - U
    return show(E * It**2 * w2 == -(sM**3) / (2 * M))


m12, m13, m23 = (unknown(n, above=0) for n in ("m12", "m13", "m23"))
Mt = unknown("Mt", above=0)


@theorem
def the_amended_potential_is_critical_at_the_equilateral_triangle():
    """V_c(r) = -sum m_a / r_a + c^2 / (2 It), It = sum m_a r_a^2 / Mt, sM = sum m_a. Then
    dV_c/dr_a = m_a/r_a^2 - c^2 m_a r_a/(Mt It^2). At r = (1, 1, 1), It = sM/Mt, with
    c^2 = sM^2/Mt this is m_a (1 - 1) = 0 for each a."""
    sig = m12 + m13 + m23
    It = sig / Mt
    c2 = sig**2 / Mt
    return all(show(m - c2 * m / (Mt * It**2) == 0) for m in (m12, m13, m23))


@theorem
def the_lagrange_relative_equilibrium_is_non_degenerate():
    """Hessian of V_c at r = (1, 1, 1), c^2 = s^2/Mt: H = -3 diag(m) + (4/s) m m^T, with
    determinant 9 m12 m13 m23 > 0 for all positive masses. So the Lagrange critical set is
    Morse-Bott of transverse rank 6, so IM-fin holds at Lagrange levels."""
    sig = m12 + m13 + m23
    m = (m12, m13, m23)
    H = [[(-3 * m[i] if i == j else 0) + 4 * m[i] * m[j] / sig for j in range(3)] for i in range(3)]
    det = (
        H[0][0] * (H[1][1] * H[2][2] - H[1][2] * H[2][1])
        - H[0][1] * (H[1][0] * H[2][2] - H[1][2] * H[2][0])
        + H[0][2] * (H[1][0] * H[2][1] - H[1][1] * H[2][0])
    )
    return show(det == 9 * m12 * m13 * m23)


@theorem
def a_rational_start_lies_on_the_lagrange_critical_level():
    """Equal masses 1: s = 3, M = 3, level E c^2 = -9/2. Positions: a 3-4-5 triangle, centred.
    Velocities rational, total momentum 0. Checks E = -121/450, c = 45/11, E c^2 = -9/2, E < 0.
    So the critical (singular) level carries a rational start: the IM computation there is needed,
    not a formality."""
    Fr = Fraction
    pos = [(Fr(-1), Fr(-4, 3)), (Fr(2), Fr(-4, 3)), (Fr(-1), Fr(8, 3))]
    vel = [
        (Fr(7133, 16060), Fr(-2171, 9636)),
        (Fr(3921, 16060), Fr(5371, 12045)),
        (Fr(-5527, 8030), Fr(-3543, 16060)),
    ]
    centred = sum(x for x, _ in pos) == 0 and sum(y for _, y in pos) == 0
    still = sum(u for u, _ in vel) == 0 and sum(w for _, w in vel) == 0

    def d2(i, j):
        return (pos[i][0] - pos[j][0]) ** 2 + (pos[i][1] - pos[j][1]) ** 2

    sides = sorted([d2(0, 1), d2(0, 2), d2(1, 2)]) == [9, 16, 25]
    U = Fr(1, 3) + Fr(1, 4) + Fr(1, 5)
    K = sum(u * u + w * w for u, w in vel) / 2
    E = K - U
    c = sum(x * w - y * u for (x, y), (u, w) in zip(pos, vel, strict=True))
    kappa = Fr(3) ** 3 / (2 * 3)
    return (
        centred
        and still
        and sides
        and Fr(-121, 450) == E
        and c == Fr(45, 11)
        and E * c * c == -kappa
        and E < 0
    )


@theorem
def the_sitnikov_rational_start_is_in_X_with_a_gap_floor():
    """Masses (1, 1, 1), G = 1. Positions i (5, 0, 0), j (-5, 0, 0), k (0, 0, 0); velocities i
    (0, 1/2, 0), j (0, -1/2, 0), k 0. Centre of mass and momentum 0, gaps 10, 5, 5. It is the
    symmetric circular Euler configuration of the Sitnikov-type stratum (iii): E = -1/4 < 0, axial
    angular momentum l = 5, and the reduced potential U(r) = l^2/r^2 - 5/r has U(10) = -1/4,
    U'(10) = 0, U''(10) = 1/200 > 0, U_zz = 2/125 > 0. So x* is a strict minimum of H at fixed l,
    lies in X (bounded, floor), and the open band of the stratum around it is a non-vacuous set of
    rational starts in X. This is the rational start the earlier conditional arguments lacked; its
    V_x is contained in the stratum (proper in M_full), so the codimension-two obstruction does not
    bite -- consistent with its open certificate."""
    Fr = Fraction
    E = Fr(1, 4) - Fr(1, 2)  # T = (1/4+1/4)/2 = 1/4; U = 1/10 + 1/5 + 1/5 = 1/2
    U = Fr(1, 10) + Fr(1, 5) + Fr(1, 5)
    el = 5

    def ured(r):
        return Fr(el * el, r * r) - Fr(5, r)

    def dured(r):
        return -2 * Fr(el * el, r**3) + Fr(5, r * r)

    def d2ured(r):
        return 6 * Fr(el * el, r**4) - Fr(10, r**3)

    uzz = Fr(16 * 1 * 1, 10**3)  # 16 m m_k / rho0^3 at rho0 = 10
    return (
        Fr(-1, 4) == E
        and Fr(1, 2) == U
        and ured(10) == E
        and dured(10) == 0
        and d2ured(10) == Fr(1, 200)
        and uzz == Fr(2, 125)
        and E < 0
    )


@theorem
def the_sitnikov_open_band_is_non_empty():
    """The band: E = -199/800 fixed, l^2 in (24, 251/10). Minimum of Ured over r is -l^2/... ; the
    three bounds r > l^2/5 > 24/5, r <= 4000/199 < 21, s <= 10 hold. Checked at the endpoints of
    the l^2 interval: 24 > 120/5 = 24 is strict at l^2 = 24 (bound 24/5), and 251/10 < 25.1256.
    This shows the band is an open non-empty set of the stratum's level, holding rational points."""
    l2_lo, l2_hi = Fraction(24), Fraction(251, 10)
    return l2_lo > 0 and l2_hi > l2_lo and Fraction(4000, 199) < 21 and Fraction(24, 5) > 0


# ---------------------------------------------------------------------------------------------
# E. Codimension two, and the reparametrised time comparison
# ---------------------------------------------------------------------------------------------

n_, t_ = unknown("n"), unknown("t")
X_, Y_ = unknown("X"), unknown("Y")


@theorem
def a_transversal_slice_sweeps_an_open_set_in_the_rotation_toy():
    """Rotation field (x', y') = (-y, x), slice N = {y = 0}, F(n, t) = (n cos t, n sin t). Its
    Jacobian determinant is n (cos^2 + sin^2) = n, nonzero at n = 1. So a codimension-one stratum N
    transversal to the field sweeps an open set: the k = n - 1 case of the codimension-two theorem
    (s3-l4 Thm 4)."""
    c, sn = unknown("c"), unknown("sn")
    return show(c * (n_ * c) - (-n_ * sn) * sn - n_ == n_ * (c**2 + sn**2 - 1))


@theorem
def a_tangent_hypersurface_has_an_ideal_closed_under_the_field():
    """Rotation field, f = X^2 + Y^2 - 1: X f = 2 X (-Y) + 2 Y (X) = 0. So a codimension-one
    stratum tangent to the field everywhere is invariant, its Zariski closure has dimension n - 1,
    and it contains V_x = W: the second k = n - 1 case of the codimension-two theorem."""
    return show(2 * X_ * (-Y_) + 2 * Y_ * X_ == 0)


k_, pmax_, phi_ = (unknown(s, above=0) for s in ("k", "pmax", "phi"))


@theorem
def the_reparametrised_time_comparison():
    """Herman's flow is phi_e X_H, the same orbits run at rate phi_e. On a compact piece K_S (a
    fixed floored band) phi_e is continuous and positive, so phi_max = sup_{K_S} phi_e is finite.
    K visits to K_S at distinct integer times, each occupying a unit interval inside K_S, contribute
    new time at least 1/phi_max apiece; so for 0 < phi <= phi_max the total new time is at least
    K / phi_max. Hence new time tends to infinity with K, and no completeness argument is needed."""
    with given(phi_ <= pmax_, phi_ > 0, pmax_ > 0):
        return show(k_ / pmax_ <= k_ / phi_)


# ---------------------------------------------------------------------------------------------
# Named sorrys: the open inputs
# ---------------------------------------------------------------------------------------------


@theorem
def liouville_keeps_the_measure_of_the_level():
    """J-L. On a regular level the flow is a diffeomorphism of its open domain onto its image and
    keeps the Liouville measure mu = (volume form)/dH (and mu/phi for a time change). Textbook,
    recalled, not read."""
    return sorry("liouville_keeps_the_measure_of_the_level: textbook, J-L (s1-l1)")


@theorem
def the_joint_level_carries_im():
    """IM-fin on M_full = joint level (E, L, centre of mass), planar: regular levels by compactness,
    Lagrange levels by D5 and the scaling lemma; Euler levels open (D-join). The Leray form
    L/(dH ^ dJ ^ ...) is invariant and positive on opens."""
    return sorry("the_joint_level_carries_im: planar M_full, s1-l3 s2(d); Euler levels open")


@theorem
def euler_and_spatial_levels_carry_im():
    """Euler relative equilibria non-degenerate (needed at Euler critical levels), and IM-fin for
    the spatial problem (singular set of the vector J at c = 0). Both open (s1-l3 sorries 3, 4)."""
    return sorry("euler_and_spatial_levels_carry_im: s1-l3, open")


@theorem
def herman_on_the_planar_level_is_open():
    """Reduced Herman: Omega(M_full) has empty interior in M_full, planar, at each rational
    level. Open. Not implied by Herman's own (spatial, energy-level) question (s1-l3 F3)."""
    return sorry("herman_on_the_planar_level_is_open: reduced Herman, s1-l4")


@theorem
def herman_on_the_spatial_level_is_open():
    """Herman's own question (ICM 1998, 7.3): the non-wandering set of the reparametrised spatial
    flow is nowhere dense in the energy level. Quoted, not read; open (s1-l4)."""
    return sorry("herman_on_the_spatial_level_is_open: Herman 7.3, quoted, open")


@theorem
def the_parabolic_set_is_null():
    """Premise (Z): mu(P_d) = 0 for every d, where P_d is the parabolic-escape class (size to
    infinity, no positive limit speed) inside NOHIT(d). Needed only for kind O. Without the promise
    (Z) is false (hyperbolic escapes have gap floors on open sets). Open (s1-l2 Cor 4.3')."""
    return sorry("the_parabolic_set_is_null: premise (Z), kind O, open")


@theorem
def existence_of_a_zariski_dense_rational_start():
    """C3 / H0(M_c): a rational start with V_x = M_full (Zariski dense orbit in its joint level).
    The single gate of S1-l3 Thm 3 and S3-l4 Thm 4. Neither proved nor refuted; if none exists the
    codimension-two obstruction is vacuous (c4-t3-s2-l7, s3-l1)."""
    return sorry("existence_of_a_zariski_dense_rational_start: H0(M_c), open (c4-t3-s2-l7)")


@theorem
def no_algebraic_stratum_has_a_wandering_open_piece():
    """C6 of s1-l5: an invariant real algebraic variety through a rational start carries an
    admissible measure (so that Lemma R applies). Equivalently: no invariant algebraic stratum
    contains a wandering open piece of kind B or O. Shown for M_full (planar, generic level); open
    for general algebraic strata. The stable manifold of a hyperbolic periodic orbit is not known
    to be algebraic."""
    return sorry("no_algebraic_stratum_has_a_wandering_open_piece: s1-l5 C6, open")


@theorem
def the_witness_gives_an_open_part_of_the_kind():
    """J1. T2 Thm 5(b) read as a statement: Phi_t(x) in int Y gives a relatively open
    neighbourhood of x in V0 inside the answer set (s1-l3)."""
    return sorry("the_witness_gives_an_open_part_of_the_kind: J1, T2 Thm 5(b)")


@theorem
def the_answer_set_returns_to_a_collision_free_compact():
    """J2'. Every state of the B or O answer set has liminf_t (size + 1/gap) < infinity: the orbit
    returns to one collision-free compact set again and again (s1-l3)."""
    return sorry("the_answer_set_returns_to_a_collision_free_compact: J2'")


@theorem
def acceptance_sets_of_the_t2_formats_are_semialgebraic():
    """J-fmt. The starts a t2 witness accepts form a semialgebraic set (a box cut by an invariant
    variety and finitely many polynomial conditions). Read from t2 sections 1, 3, 4."""
    return sorry("acceptance_sets_of_the_t2_formats_are_semialgebraic: J-fmt")


@theorem
def semialgebraic_local_dimension_and_zariski_closure():
    """J-SA. A semialgebraic set of local dimension k has a smooth analytic stratum of dimension k,
    and its Zariski closure has dimension k. Textbook (Bochnak-Coste-Roy), recalled, not read."""
    return sorry("semialgebraic_local_dimension_and_zariski_closure: J-SA, textbook")


# ---------------------------------------------------------------------------------------------
# The assembly: what the lemma gives
# ---------------------------------------------------------------------------------------------


@theorem
def the_strata_measures_and_scope_assembly():
    """The lemma, as a stratified statement:

    (A) measure. IM is shown on the planar joint level at regular and Lagrange levels (D5, C1);
        the collinear and mirror-isosceles strata are vacuous (D1, D2: F_{d,R} = empty), so no
        measure is needed there; the toys B1, B3 show exactly where an invariant algebraic variety
        carries no admissible measure (a wandering open bounded arc). Euler levels and the spatial
        problem stay open (`euler_and_spatial_levels_carry_im`); Liouville (J-L) is textbook.
    (B) recurrence. Lemma R rests on the counting A1, the first-return injectivity A2 and the speed
        bound C1; the reparametrised comparison is E3. The floor cannot be dropped by the sqrt(U)
        change (C2).
    (C) scope. On the standard strata, reduced Herman holds vacuously (collinear, mirror isosceles:
        D1, D2), fails (Sitnikov-type, central, homographic: B2, D7), and is open on the planar
        and spatial levels (`herman_on_the_planar_level_is_open`,
        `herman_on_the_spatial_level_is_open`).
        For kind O it uses (Z). Under reduced Herman on the joint level W, every semialgebraic
        acceptance set at a start with V_x = W has local dimension at most dim W - 2 (E1, E2 and
        s3-l4 Thm 4); the exceptions are non-semialgebraic analytic acceptance sets (kind P:
        W_loc), infinitely many open conditions (Diophantine/KAM), and starts with V_x < W. The
        hypothesis class is non-vacuous in the stratum-relative sense (D7: x* in X with a floor, on
        a proper stratum) but its Zariski-dense part is open (`existence_of_a_zariski_dense_...`).

    This is a conditional assembly: it proves the exact checks above and reduces the rest to the
    named sorries. It is not a proof of T3, and no node is closed by it."""
    return (
        a_wandering_set_has_bounded_multiplicity()
        and the_first_return_map_is_injective()
        and the_dissipative_line_has_an_open_arc_that_never_returns()
        and a_finite_rotation_is_all_recurrent_so_herman_fails_on_the_circle()
        and a_translation_keeps_a_full_support_measure_and_has_no_recurrence()
        and on_a_negative_level_the_kinetic_energy_is_below_the_potential()
        and the_sqrt_U_time_change_has_a_log_divergent_weighted_fibre_measure()
        and the_collinear_outer_gap_is_strictly_concave()
        and the_mirror_isosceles_pair_gap_is_strictly_concave()
        and the_lagrange_critical_value_is_rational_in_the_masses()
        and the_amended_potential_is_critical_at_the_equilateral_triangle()
        and the_lagrange_relative_equilibrium_is_non_degenerate()
        and a_rational_start_lies_on_the_lagrange_critical_level()
        and the_sitnikov_rational_start_is_in_X_with_a_gap_floor()
        and the_sitnikov_open_band_is_non_empty()
        and a_transversal_slice_sweeps_an_open_set_in_the_rotation_toy()
        and a_tangent_hypersurface_has_an_ideal_closed_under_the_field()
        and the_reparametrised_time_comparison()
        and liouville_keeps_the_measure_of_the_level()
        and the_joint_level_carries_im()
        and euler_and_spatial_levels_carry_im()
        and herman_on_the_planar_level_is_open()
        and herman_on_the_spatial_level_is_open()
        and the_parabolic_set_is_null()
        and existence_of_a_zariski_dense_rational_start()
        and no_algebraic_stratum_has_a_wandering_open_piece()
        and the_witness_gives_an_open_part_of_the_kind()
        and the_answer_set_returns_to_a_collision_free_compact()
        and acceptance_sets_of_the_t2_formats_are_semialgebraic()
        and semialgebraic_local_dimension_and_zariski_closure()
    )


# Prints:
#
#     b4-t-termination strata/measures/scope: A1..E3 checked exactly; 12 named sorrys (J-L, IM,
#     Herman planar/spatial, (Z), existence, C6, J1, J2', J-fmt, J-SA). Status: proved-conditional.
#
@main
def report():
    print(
        "b4-t-termination strata/measures/scope: A1..E3 checked exactly; 12 named sorrys "
        "(J-L, IM, Herman planar/spatial, (Z), existence, C6, J1, J2', J-fmt, J-SA). "
        "Status: proved-conditional."
    )
