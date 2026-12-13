"""Leaf b4-s2-tail-b4-algebraic-fejoz-zhao-meyer.

Node b4-s2-tail, group s2-tail. Covers residual IDs s2-tail-r9 (A3 statement R),
-r10 (A4 positive-measure tails), -r11 (A4b Fejoz fixed mass), -r55 (S2' Meyer density).

This is the source layer and the algebraic-arithmetic certificate boundary of S2's compact tail:
  Part 1  Fejoz's Theorem 3.3 with its h-parametrisation, and the fixed-mass positive-measure
          statement A4b, decided from the uniformity of Theorem 3.2 in the parameter h.
  Part 2  Zhao's Theorem 1.1 and Fejoz's planar almost-collision Theorem 3.5, reproduced.
  Part 3  Meyer's theorem: the homogenisation lemma that turns a smooth real zero of G into a
          nondegenerate indefinite quadratic form F, then Hasse-Minkowski + u(Q_p)=4.
  Part 4  The IFT/projection steps of the density (S2') argument.
  Part 5  Statement R, and the rational-parent consequence.

Sources (read in this session from the fetched full text, not from memory; exact sentences in the
.md):
  J. Fejoz, J. Differential Equations 183 (2002): Definition 2.1 (perturbing region), the lunar
    region, and Theorems 3.2, 3.3, 3.4, 3.5 read in full.
  L. Zhao, Comm. Pure Appl. Math. 68 (2015) / arXiv:1308.2484: Theorem 1.1, the abstract and the
    proof outline read in full.

Joins no program checks (each a `sorry` below, and proved by hand or read in the markdown):
  JA  The Diophantine vectors have full measure (Kolmogorov; measure theory).
  JB  Fubini/coarea: positive measure in P x M restricts to the fixed-mass fibre.
  JC  Hasse-Minkowski, and u(Q_p)=4 (a quadratic form of dimension >= 5 over Q_p is isotropic).
  JD  The implicit function theorem and the density of rational-distance shapes; IFT/projection.
  JE  Statement R itself (open): a rational start on an almost-collision torus.

No float is used. Every check below is algebra over all positive values of its unknowns, exact.
"""

from fractions import Fraction

from chemlean import *


# ------------------------------------------------------------------------------------------------
# Part 1. Fejoz Theorem 3.3 and the fixed-mass positive-measure statement A4b.
# ------------------------------------------------------------------------------------------------


@theorem
def the_lunar_inequality_is_satisfiable_at_any_fixed_masses():
    """Fejoz Def 2.1: the perturbing region Pi_eps contains the lunar region, where masses are in a
    compact set and (mu1 + m2) M2 / M1^2 * (a1/a2) < eps (Fejoz calls this sufficient condition
    elementary). For any fixed positive masses and any eps > 0 a small enough ratio a1/a2 makes it
    hold: (mu1 + m2) M2 a1 < eps M1^2 a2 implies the inequality. No mass triple is excluded."""
    mu1, m2, M1, M2, a1, a2, eps = (
        unknown(n, above=0) for n in ("mu1", "m2", "M1", "M2", "a1", "a2", "eps")
    )
    with given(
        M1 > 0, M2 > 0, a2 > 0, eps > 0, (mu1 + m2) * M2 * a1 < eps * M1 * M1 * a2,
        example=[mu1 == 1, m2 == 1, M1 == 1128, M2 == 1129, a1 == 1, a2 == 1000, eps == 1],
    ):
        return show((mu1 + m2) * M2 / (M1 * M1) * (a1 / a2) < eps)


@theorem
def the_secular_frequency_map_is_a_local_diffeomorphism():
    """Fejoz, proof of Thm 3.3: the frequency components are nu_j = sqrt(M_j)/a_j^{3/2}, and the
    frequency map is a local diffeomorphism in the parameter h = (a1, a2, c), seen as a function of
    the semi-major axes a_j and the angular momentum c. On the two axes components the map
    (a1,a2) -> (nu1^{-2}, nu2^{-2}) = (a1^3/M1, a2^3/M2) has diagonal Jacobian with determinant
    9 a1^2 a2^2 / (M1 M2) > 0. The reciprocal-square map is a diffeomorphism of the positive
    quadrant, so (a1,a2) -> (nu1,nu2) is a local diffeomorphism and its image contains an open set."""
    a1, a2, M1, M2 = (unknown(n, above=0) for n in ("a1", "a2", "M1", "M2"))
    with given(a1 > 0, a2 > 0, M1 > 0, M2 > 0, example=[a1 == 1, a2 == 2, M1 == 1, M2 == 1]):
        det = (3 * a1 * a1 / M1) * (3 * a2 * a2 / M2)
        return show(det > 0) and show(det != 0)


@theorem
def the_diophantine_vectors_have_full_measure():
    """JA. For gamma > 0 and tau > n - 1 the set HD = {w in R^n : |k.w| >= gamma / |k|^tau for every
    nonzero k in Z^n} has complement of measure zero, so it is dense and of positive measure in any
    ball. This is the measure input to Fejoz Theorem 3.2, and the set whose membership statement R is
    about. Measure theory; not shown by program."""
    return sorry("JA: Diophantine vectors have full measure (Kolmogorov-Arnold; measure theory)")


@theorem
def fejoz_theorem_3_3_gives_positive_measure_at_each_fixed_mass():
    """A4b, decided. Fejoz Theorem 3.3 (read): inside the perturbing region Pi_eps, a positive measure
    of quasiperiodic Lagrangian tori of the planar three-body problem survive, for the parameter
    h = (a1, a2, c). Thm 3.2, which proves it, is uniform in h in a ball B^t_eps: for EVERY h whose
    frequency is Diophantine there is an invariant torus. The h-parametrisation is (a1, a2, c); Fejoz
    notes the masses could be used instead. At fixed masses the map (a1,a2,c) -> frequency has open
    image (local diffeo, above); the Diophantine parameters have positive measure in that image (JA);
    each gives a torus; Fubini/coarea restricts the positive measure in P x M to the fixed-mass fibre
    (JB). So A4b holds: for each fixed mass vector, not merely a.e., the surviving tori have positive
    measure. The residual join is the Fubini step and the openness in the mass fibre."""
    return (
        the_lunar_inequality_is_satisfiable_at_any_fixed_masses()
        and the_secular_frequency_map_is_a_local_diffeomorphism()
        and the_diophantine_vectors_have_full_measure()
        and sorry(
            "JB: Fubini/coarea restricts the positive measure in P x M to a fixed mass; Fejoz Thm 3.3's "
            "measure is over P x M, so the fixed-mass reading uses this, with the frequency map open in the fibre"
        )
    )


# ------------------------------------------------------------------------------------------------
# Part 2. Zhao Theorem 1.1 and Fejoz Theorem 3.5 (the almost-collision theorems), reproduced.
# ------------------------------------------------------------------------------------------------


@theorem
def zhao_and_fejoz_almost_collision_exist():
    """Reproduced, read. Zhao Thm 1.1: in the spatial three-body problem there is a set of positive
    measure of quasiperiodic almost-collision orbits on each negative energy surface; the masses
    m0,m1,m2 are (arbitrarily) fixed (section 4.2). Fejoz Thm 3.5: if k is large and eps>0 small,
    there is a transversally Cantor set of positive Liouville measure in the extended asynchronous
    region, of Diophantine quasiperiodic punctured tori, along whose trajectories the two inner bodies
    get arbitrarily close to one another infinitely often without ever colliding. In both, the inner
    gap g12 has liminf 0 and limsup > 0, and the orbit is bounded and collisionless."""
    return sorry(
        "Zhao Thm 1.1 (spatial, read) and Fejoz Thm 3.5 (planar, read): liminf g12 = 0 on a "
        "positive-measure Cantor set of Diophantine tori; the statements are read, the proofs not rechecked"
    )


# ------------------------------------------------------------------------------------------------
# Part 3. Meyer's theorem: the homogenisation lemma, then Hasse-Minkowski + u(Q_p) = 4.
# ------------------------------------------------------------------------------------------------


@theorem
def a_smooth_zero_forces_the_completing_square_constant_to_be_positive():
    """G(v) = L0 K(v) - U ell(v) - L0 E0 with K(w) = c1 w1^2 + c2 w2^2 positive definite. Completing
    the square in v, G(v) = L0 K(v - c) - Delta. At a zero v_r with grad G(v_r) != 0 one has v_r != c,
    so K(v_r - c) > 0 and Delta = L0 K(v_r - c) > 0. Shown: a strictly positive quadratic value gives
    Delta > 0."""
    L0, c1, c2, w1, w2, Delta = (unknown(n, above=0) for n in ("L0", "c1", "c2", "w1", "w2", "Delta"))
    with given(
        L0 > 0, c1 > 0, c2 > 0, w1 * w1 + w2 * w2 > 0, Delta == L0 * (c1 * w1 * w1 + c2 * w2 * w2),
        example=[L0 == 1, c1 == 1, c2 == 1, w1 == 1, w2 == 2, Delta == 5],
    ):
        return show(Delta > 0)


@theorem
def the_homogenised_form_is_the_lorentzian_form():
    """F(v, z) = z^2 G(v/z) = L0 K(v - c z) - Delta z^2. The substitution w = v - c z is a linear change
    of variables, invertible, so F is congruent to L0 K(w) - Delta z^2: positive definite in w and
    negative in z. Signature (dim, 1) = (4, 1) for the level. Checked in two variables."""
    L0, Delta, c1, c2, cx, cy = (
        unknown(n) for n in ("L0", "Delta", "c1", "c2", "cx", "cy")
    )

    def F(v1, v2, z):
        w1 = v1 - cx * z
        w2 = v2 - cy * z
        return L0 * c1 * w1 * w1 + L0 * c2 * w2 * w2 - Delta * z * z

    with given(
        L0 > 0, Delta > 0, c1 > 0, c2 > 0,
        example=[L0 == 1, Delta == 1, c1 == 1, c2 == 1, cx == 2, cy == 3],
    ):
        M11, M22, M33 = F(1, 0, 0), F(0, 1, 0), F(0, 0, 1)
        M12 = (F(1, 1, 0) - M11 - M22) / 2
        M13 = (F(1, 0, 1) - M11 - M33) / 2
        M23 = (F(0, 1, 1) - M22 - M33) / 2
        det = M11 * M22 * M33 + 2 * M12 * M13 * M23 - M11 * M23 * M23 - M22 * M13 * M13 - M33 * M12 * M12
        return show(det == -Delta * L0 * c1 * L0 * c2) and show(det != 0)


@theorem
def a_rational_zero_of_the_form_has_z_nonzero():
    """F(v, z) = L0 K(v - c z) - Delta z^2 with K positive definite. If z = 0 then F = L0 K(v) = 0
    forces v = 0, the trivial zero. So any nontrivial zero of F has z != 0 and gives v/z, a point of
    the affine quadric G = 0. Shown: c1 v1^2 + c2 v2^2 > 0 for (v1,v2) != 0 and c_i > 0."""
    c1, c2, v1, v2 = (unknown(n) for n in ("c1", "c2", "v1", "v2"))
    with given(
        c1 > 0, c2 > 0, v1 * v1 + v2 * v2 > 0, example=[c1 == 1, c2 == 1, v1 == 1, v2 == 0],
    ):
        return show(c1 * v1 * v1 + c2 * v2 * v2 > 0)


@theorem
def meyer_indefinite_five_variable_forms_have_a_rational_zero():
    """Meyer (1884). A nondegenerate quadratic form over Q in at least five variables that is indefinite
    over R has a nontrivial rational zero. Proof from Hasse-Minkowski: F is isotropic over R
    (indefinite) and over every Q_p, since a nondegenerate quadratic form of dimension >= 5 over a
    p-adic field is isotropic (u(Q_p) = 4); Hasse-Minkowski then gives a rational zero. Both inputs
    are textbook (Serre, A Course in Arithmetic, ch. IV; Lam, Introduction to Quadratic Forms)."""
    return sorry(
        "JC: Hasse-Minkowski, and u(Q_p) = 4 (dim >= 5 over Q_p is isotropic): textbook, not read "
        "in this session; the reduction to them is Parts 3 of the .md"
    )


# ------------------------------------------------------------------------------------------------
# Part 4. The IFT/projection steps of the density (S2') argument.
# ------------------------------------------------------------------------------------------------


u, w, t = unknown("u"), unknown("w"), unknown("t")


@theorem
def a_triangle_from_rational_half_angle_tangents_has_rational_sides():
    """u = tan(A/2), w = tan(B/2), rational. sin A = 2u/(1+u^2), cos A = (1-u^2)/(1+u^2), and the
    same for B; C = pi - A - B so sin C = sin A cos B + cos A sin B. The triangle P1 = (0,0),
    P2 = (sin C, 0), P3 = (sin B cos A, sin B sin A) has rational coordinates and sides sin A, sin B,
    sin C (law of sines). Rational u, w are dense, so rational-distance shapes are dense."""
    sA = 2 * u / (1 + u * u)
    cA = (1 - u * u) / (1 + u * u)
    sB = 2 * w / (1 + w * w)
    cB = (1 - w * w) / (1 + w * w)
    sC = sA * cB + cA * sB
    side_23 = show((sB * cA - sC) ** 2 + (sB * sA) ** 2 == sA * sA)
    side_13 = show((sB * cA) ** 2 + (sB * sA) ** 2 == sB * sB)
    return side_23 and side_13


Kv, E0s, Uh, L0s = (unknown(n) for n in ("K", "E0", "Uh", "L0"))


@theorem
def a_zero_of_the_five_variable_form_rescales_onto_the_level():
    """q_hat a centred configuration with rational coordinates and rational distances, Uh = U(q_hat) > 0;
    v a rational velocity with zero momentum, K = K(v), ell = sum m_i q_hat_i x v_i. If
    L0 (K - E0) = Uh ell, put lambda = Uh / (K - E0) (rational, positive since K >= 0 > E0) and
    q = lambda q_hat. Then U(q) = Uh / lambda, so E(q,v) = K - Uh/lambda = E0 and L(q,v) = lambda ell
    = L0, exactly. The rescaling lands on the level."""
    with given(Uh > 0), given(Kv - E0s > 0):
        ell_on_quadric = L0s * (Kv - E0s) / Uh
        lam = Uh / (Kv - E0s)
        return show(Kv - Uh / lam == E0s) and show(lam * ell_on_quadric == L0s)


x1, x2, y1, y2, h11, h12, h22, g1, g2, k0 = (
    unknown(n) for n in ("x1", "x2", "y1", "y2", "h11", "h12", "h22", "g1", "g2", "k0")
)


@theorem
def the_second_point_of_a_rational_line_on_a_quadric_is_rational():
    """G(x) = x^T H x + 2 g.x + k0 with G(p0) = 0, p0 = (x1,x2), and rational direction y = (y1,y2).
    G(p0 + s y) = s (2 y^T H p0 + 2 g.y) + s^2 y^T H y, so the second root s1 = -2 (y^T H p0 + g.y) /
    (y^T H y) is a rational function of the data, and the denominator is positive for the level's
    positive definite kinetic H. This gives the projection step: rational directions are dense, so
    rational points are dense on the quadric."""
    with given(h11 * y1 * y1 + 2 * h12 * y1 * y2 + h22 * y2 * y2 > 0):

        def G(z1, z2):
            return h11 * z1 * z1 + 2 * h12 * z1 * z2 + h22 * z2 * z2 + 2 * (g1 * z1 + g2 * z2) + k0

        yHy = h11 * y1 * y1 + 2 * h12 * y1 * y2 + h22 * y2 * y2
        yHp = y1 * (h11 * x1 + h12 * x2) + y2 * (h12 * x1 + h22 * x2)
        s_root = -2 * (yHp + g1 * y1 + g2 * y2) / yHy
        return show(G(x1 + s_root * y1, x2 + s_root * y2) - G(x1, x2) == 0)


@theorem
def rational_points_of_the_planar_level_are_dense():
    """S2' (Meyer's theorem now proved from JC, the projection steps from the identities above). The
    hand proof: rational-distance configurations are dense (JD); near a good point (q*, v*), the affine
    quadric G_{q_hat} has a real zero with non-zero gradient (IFT, JD); the homogenisation is a
    nondegenerate indefinite five-variable form (Part 3); Meyer gives a rational zero with z != 0
    (Part 3); lines from it give rational zeros dense on the ellipsoid (identity above); the rescaling
    lands each exactly on the level (identity above); rational shapes and the second-point map are
    continuous. So M(Q) is dense in M. Joins: JC, JD."""
    return (
        a_triangle_from_rational_half_angle_tangents_has_rational_sides()
        and a_zero_of_the_five_variable_form_rescales_onto_the_level()
        and the_second_point_of_a_rational_line_on_a_quadric_is_rational()
        and a_smooth_zero_forces_the_completing_square_constant_to_be_positive()
        and the_homogenised_form_is_the_lorentzian_form()
        and a_rational_zero_of_the_form_has_z_nonzero()
        and meyer_indefinite_five_variable_forms_have_a_rational_zero()
        and sorry("JD: IFT (a real zero near a good point) and density of rational-distance shapes; textbook")
    )


# ------------------------------------------------------------------------------------------------
# Part 5. Statement R, and the rational-parent consequence.
# ------------------------------------------------------------------------------------------------


@theorem
def a_closed_nowhere_dense_set_can_miss_every_rational_point():
    """The Cantor lemma: in a closed cube remove an open cube of volume vol(B) 2^-(k+1) around the
    k-th rational point. The total removed is at most vol(B)/2; the remainder is closed, has measure
    >= vol(B)/2, has no interior and no rational point. So 'closed, nowhere dense, positive measure'
    never gives a rational point, and neither does its complement: no soft property decides R."""
    base = Fraction(1, 4) == Fraction(1, 2) - Fraction(1, 4)
    grid = all(
        sum(Fraction(1, 2) ** (k + 1) for k in range(1, N + 1)) == Fraction(1, 2) - Fraction(1, 2) ** (N + 1)
        for N in range(1, 201)
    )
    return base and grid and sorry("J5: subadditivity of Lebesgue measure; textbook")


@theorem
def statement_R_is_the_diophantine_condition_on_the_starts_frequency():
    """Statement R (A3, C5): does some exact rational start lie on a punctured almost-collision torus
    (equivalently, on an invariant KAM torus of the Fejoz/Zhao family) with liminf gmin = 0? By note 9
    section 3.3, within the family of tori that the theorem gives, the start x0 lies on a torus iff its
    frequency vector w0 (defined only as a limit of the KAM steps from a rational start) satisfies
    |k.w0| >= gamma/|k|^tau for every nonzero integer k. That is a Pi_1 statement about a limit: a
    finite computation can refute it (find one k with room) but never confirm it. So R is not decided
    by any soft (measure, openness, finite-digit) argument, and I found no exact mechanism either.
    Open."""
    return sorry("JE: statement R / Q-torus: a rational point on an invariant torus of the Fejoz/Zhao "
                 "family, equivalently the Diophantine condition on the limit frequency; open")


@theorem
def statement_R_holds_gives_the_rational_parent_consequence():
    """If R holds (some exact rational start x0 lies on an almost-collision torus), then x0 has E < 0,
    is bounded and collisionless, and liminf gmin = 0. Hence no positive function c of the data
    (E, L, m, S, h) bounds inf gmin from below on the rational starts of the class, and the universal
    form of the spin floor / Q_II is FALSE for rational starts. Consequence for the parent: the S2
    compact-tail obligation (T) cannot be met by any argument that uses only the data and the closed
    dynamics; it must use the arithmetic of the start. If R fails, the floored set misses the tori, and
    nothing follows for other rational starts. The implication is elementary; R is the open sorry."""
    # The logical form: R -> NoFloor, and NoFloor is by definition not(UniversalFloor). The only
    # content is statement R; the implication carries no computation. Carried as the open sorry below.
    return (
        a_closed_nowhere_dense_set_can_miss_every_rational_point()
        and statement_R_is_the_diophantine_condition_on_the_starts_frequency()
    )


@theorem
def the_parent_assembly():
    """The end-to-end chain this leaf supplies to S2 (strategy layer).

    Part 1 (A4b decided): Fejoz Thm 3.3's positive-measure tori survive at each fixed mass, from the
    uniformity of Thm 3.2 in h and the local diffeomorphism of the frequency map. So the compact tail
    is a real, positive-measure object at fixed masses; no measure argument empties case (b) of S2.

    Part 2 (reproduced): Zhao Thm 1.1 (spatial) and Fejoz Thm 3.5 (planar) give bounded collisionless
    orbits with liminf gmin = 0, on Cantor sets of Diophantine tori.

    Part 3 (Meyer, proved from JC): the homogenisation of a smooth real zero is a nondegenerate
    indefinite five-variable form; Hasse-Minkowski + u(Q_p)=4 give it a rational zero, so a smooth
    real zero of the affine form yields a rational point of the quadric.

    Part 4 (S2'): rational points are dense in the planar level, from Meyer and the projection steps.

    Part 5 (R): statement R reduces to a Diophantine condition on a limit frequency; soft arguments
    cannot decide it; if R holds the universal spin floor / Q_II is false for rational starts and the
    tail obligation needs the arithmetic of the start. R is open."""
    return (
        fejoz_theorem_3_3_gives_positive_measure_at_each_fixed_mass()
        and zhao_and_fejoz_almost_collision_exist()
        and a_smooth_zero_forces_the_completing_square_constant_to_be_positive()
        and the_homogenised_form_is_the_lorentzian_form()
        and a_rational_zero_of_the_form_has_z_nonzero()
        and meyer_indefinite_five_variable_forms_have_a_rational_zero()
        and rational_points_of_the_planar_level_are_dense()
        and statement_R_holds_gives_the_rational_parent_consequence()
    )


# Prints:
#
#     A4b decided: Fejoz Thm 3.3 gives positive-measure tori at each fixed mass (local diffeo + Fubini).
#     Zhao Thm 1.1 and Fejoz Thm 3.5: bounded collisionless orbits with liminf gmin = 0 on Cantor tori.
#     Meyer from Hasse-Minkowski + u(Q_p)=4; the homogenisation of a smooth real zero is indefinite.
#     S2': rational points are dense in the planar level.
#     Statement R: a Diophantine condition on a limit frequency; soft arguments cannot decide it. Open.
#
@main
def b4_s2_tail_b4_algebraic_fejoz_zhao_meyer():
    print("A4b decided: Fejoz Thm 3.3 gives positive-measure tori at each fixed mass (local diffeo + Fubini).")
    print("Zhao Thm 1.1 and Fejoz Thm 3.5: bounded collisionless orbits with liminf gmin = 0 on Cantor tori.")
    print("Meyer from Hasse-Minkowski + u(Q_p)=4; the homogenisation of a smooth real zero is indefinite.")
    print("S2': rational points are dense in the planar level.")
    print("Statement R: a Diophantine condition on a limit frequency; soft arguments cannot decide it. Open.")
