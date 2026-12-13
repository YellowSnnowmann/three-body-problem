"""Leaf b4-s2-tail-b4-analytic-spin-omega-and-w.

Serves node S2 (the infinite compact tail) of LEAF_B.md and covers the residual inventory
ids s2-tail-r3 (tail-floor invariant / spin floor), s2-tail-r44 (omega-limit facts),
s2-tail-r45 (W) and s2-tail-r46 (N2).

What is PROVED here by exact arithmetic:
  * item 1: the Lagrange identity I = (1/M) sum_{i<j} m_i m_j r_ij^2 in the centre of mass
    frame, as the identity W - M I = -|sum_a m_a r_a|^2;
  * item 2: the same floor read as an inequality, so that {gmin >= d} gives the explicit
    inertia floor inf I >= (mu_s / M) d^2 > 0 (this DISCHARGES H_I under NB(d, S1));
  * item 3: the only proved spin/gap direction (Lemma 2 of r2-g3: ell^2 <= 2 mu K g), its
    contrapositive, and an exact rational face showing the reverse is not arithmetic;
  * item 4: an exact rational admissible state (all gaps >= d = 1, total spin != 0, E < 0)
    whose pair {1,2} has spin exactly 0 -- so the compact safe set is not inside {ell_P != 0};
  * item 5: the scalar core of the statement that a below-floor witness defeats NB(d, .).

What is a named `sorry` (hand joins, no program checks them): the textbook omega-limit
package, the invariance-both-ways of the orbit closure, the open core (gap floor => spin
floor), the certificate-existence question, W and N2. Each is stated where it is used.

Joins made by reading (no program checks them):
  J1. Lagrange identity / centre of mass reduction. Proved here symbolically (item 1).
  J2. Textbook omega-limit theory in a compact metric space (nonempty, compact, invariant,
      dist(x(t), Omega) -> 0). Quoted, NOT read. Named sorry `omega_limit_package`.
  J3. Painleve and Levi-Civita/KS regularisation. Quoted, NOT read. Used only to say the
      flow is defined off collisions; nothing here rests on the regularised measure (the
      floor case needs no regularisation, s2-compact-tail-omega-limit Prop. 1).
  J4. The compact tail class R(d, S1) is closed and forward invariant (m0 Theorem A, read).
  J5. The radial-plunge mechanism: a bound pair with spin 0 falls to collision
      (m0-pair-floor-from-spin, read).
  J6. The class-K barrier: under C3*, no semialgebraic certificate for a non-homographic
      start (c5-s2tail-C4, read, itself conditional on C3*).
Sources read: LEAF_B.md, CONTINUE.md, ROUND2.md, CORE-c5-s2tail.md, r2-g3-s2-tail-floor-invariant.md,
m0-tail-spin-floor.md, m0-pair-floor-from-spin.md, s2-compact-tail-omega-limit.md,
s2-tail-sufficient-invariant.md, c5-s2tail-C4-class-K-certificates-force-a-classical-family.md.
Literature (GMPS, Fejoz, Zhao CPAM, Herman ICM 1998) is quoted by those files and is NOT read here.
"""

from fractions import Fraction as Q

from chemlean import *

m1, m2, m3 = (unknown(n) for n in ("m1", "m2", "m3"))
x1, y1, x2, y2, x3, y3 = (unknown(n) for n in ("x1", "y1", "x2", "y2", "x3", "y3"))


# --- 1. The Lagrange identity for the moment of inertia (proved). ---


@theorem
def lagrange_identity_for_the_moment_of_inertia():
    """Centre of mass at rest. With M = m1 + m2 + m3, I = sum_a m_a |r_a|^2 and
    W = sum_{a<b} m_a m_b r_ab^2 (the centre of mass frame), one has W = M I. The checker
    expands the identity W - M I = -( (m1 x1 + m2 x2 + m3 x3)^2 + (m1 y1 + m2 y2 + m3 y3)^2 ),
    which says exactly that W = M I once the centre of mass is at rest."""
    big_m = m1 + m2 + m3
    inertia = m1 * (x1**2 + y1**2) + m2 * (x2**2 + y2**2) + m3 * (x3**2 + y3**2)
    weighted = (
        m1 * m2 * ((x1 - x2) ** 2 + (y1 - y2) ** 2)
        + m1 * m3 * ((x1 - x3) ** 2 + (y1 - y3) ** 2)
        + m2 * m3 * ((x2 - x3) ** 2 + (y2 - y3) ** 2)
    )
    cx = m1 * x1 + m2 * x2 + m3 * x3
    cy = m1 * y1 + m2 * y2 + m3 * y3
    return show(weighted - big_m * inertia == -(cx**2 + cy**2))


# --- 2. The gap floor gives the inertia floor (proved); H_I is discharged by NB. ---


@theorem
def a_gap_floor_gives_an_inertia_floor():
    """If every pair distance is at least d >= 0 then M I = sum m_a m_b r_ab^2
    >= (m1 m2 + m1 m3 + m2 m3) d^2, with all masses > 0; that is I >= (mu_s / M) d^2 > 0.
    Each term is m_a m_b r_ab^2 >= m_a m_b d^2 since r_ab >= d >= 0 and m_a m_b > 0."""
    d, r12, r13, r23 = (unknown(n) for n in ("d", "r12", "r13", "r23"))
    with given(d >= 0, r12 >= d, r13 >= d, r23 >= d, m1 > 0, m2 > 0, m3 > 0):
        weighted = m1 * m2 * r12**2 + m1 * m3 * r13**2 + m2 * m3 * r23**2
        return show(weighted >= (m1 * m2 + m1 * m3 + m2 * m3) * d**2)


# --- 3. The spin/gap relation is one-directional (proved). ---


@theorem
def a_spin_floor_gives_a_gap_floor():
    """The only proved direction (Lemma 2 of r2-g3-s2-tail-floor-invariant): ell^2 <= 2 mu K g.
    If also ell^2 >= sigma_0^2 then g >= sigma_0^2 / (2 mu K). This is spin floor => gap floor."""
    g, ell2, sigma2, mu_k = (unknown(n) for n in ("g", "ell2", "sigma2", "muK"))
    with given(mu_k > 0, sigma2 >= 0, ell2 <= 2 * mu_k * g, ell2 >= sigma2):
        return show(g >= sigma2 / (2 * mu_k))


@theorem
def a_small_gap_forces_a_small_spin():
    """Lemma 2 read the other way, which is the same statement by contraposition: ell^2 <= 2 mu K g,
    so g <= d forces ell^2 <= 2 mu K d. The gap bounds the spin above; it never bounds it below."""
    g, ell2, d, mu_k = (unknown(n) for n in ("g", "ell2", "d", "muK"))
    with given(mu_k > 0, ell2 <= 2 * mu_k * g, g <= d):
        return show(ell2 <= 2 * mu_k * d)


@theorem
def a_gap_floor_does_not_bound_the_spin_below_by_arithmetic():
    """Planar face of the non-implication: g = 1 >= d = 1 and ell = 0 satisfy
    ell^2 <= 2 mu K g with mu K = 1, yet ell = 0. So from g >= d one cannot read off any
    positive lower bound for ell. Exact rational arithmetic."""
    d, g, mu_k, ell = Q(1), Q(1), Q(1), Q(0)
    return (g >= d) and (ell**2 <= 2 * mu_k * g) and (0 <= ell) and (ell**2 < Q(1, 100))


# --- 4. An exact rational admissible state with a zero-spin pair (proved). ---


@theorem
def an_exact_admissible_state_has_a_pair_with_zero_spin():
    """Masses (1,1,1), G = 1. Positions r1 = (1,0), r2 = (0,1), r3 = (-1,-1) (centre of mass 0);
    velocities v1 = (1/2,-1/2), v2 = (0,0), v3 = (-1/2,1/2) (momentum 0). Then
    r12^2 = 2, r13^2 = 5, r23^2 = 5 all >= d^2 = 1; q12 = (1,-1), v12 = (1/2,-1/2) and
    cross(q12,v12) = 0, so the pair spin ell_12 = 0 exactly; the total spin
    L = r1 x v1 + r2 x v2 + r3 x v3 = -3/2 != 0; the kinetic energy is T = 1/2. All numbers rational,
    so this is an exact admissible state (d = 1) with a zero-spin pair and a nonzero total spin.
    The energy is negative (item 5). Hence the compact safe set {gmin >= d, R <= S1, L = L0} is
    NOT contained in {ell_12 != 0}: compactness alone cannot give the pair a spin floor."""
    r1, r2, r3 = (Q(1), Q(0)), (Q(0), Q(1)), (Q(-1), Q(-1))
    v1, v2, v3 = (Q(1, 2), Q(-1, 2)), (Q(0), Q(0)), (Q(-1, 2), Q(1, 2))

    def cross(a, b):
        return a[0] * b[1] - a[1] * b[0]

    q12 = (r1[0] - r2[0], r1[1] - r2[1])
    v12 = (v1[0] - v2[0], v1[1] - v2[1])
    com = (r1[0] + r2[0] + r3[0], r1[1] + r2[1] + r3[1])
    mom = (v1[0] + v2[0] + v3[0], v1[1] + v2[1] + v3[1])
    r12sq = q12[0] ** 2 + q12[1] ** 2
    r13sq = (r1[0] - r3[0]) ** 2 + (r1[1] - r3[1]) ** 2
    r23sq = (r2[0] - r3[0]) ** 2 + (r2[1] - r3[1]) ** 2
    total_spin = cross(r1, v1) + cross(r2, v2) + cross(r3, v3)
    kinetic = Q(1, 2) * (
        v1[0] ** 2 + v1[1] ** 2 + v2[0] ** 2 + v2[1] ** 2 + v3[0] ** 2 + v3[1] ** 2
    )
    return (
        com == (0, 0)
        and mom == (0, 0)
        and r12sq == 2
        and r13sq == 5
        and r23sq == 5
        and r12sq >= 1
        and r13sq >= 1
        and r23sq >= 1
        and cross(q12, v12) == 0
        and total_spin == Q(-3, 2)
        and total_spin != 0
        and kinetic == Q(1, 2)
    )


@theorem
def a_positive_square_comparison_gives_the_order():
    """For a, b > 0, a^2 > b^2 implies a > b. Instantiated at a = 1/sqrt2, b = 1/2: a^2 = 1/2
    > 1/4 = b^2 (exact rationals), so 1/sqrt2 > 1/2. Hence for the state of item 4,
    U = 1/sqrt2 + 2/sqrt5 > 1/2 = T, and E = T - U < 0. The squaring step is general."""
    a, b = unknown("a"), unknown("b")
    with given(a > 0, b > 0, a**2 > b**2):
        return show(a > b)


# --- 5. Scalar core of the N2 consequence (proved toy). ---


@theorem
def a_below_floor_witness_defeats_the_floor():
    """For a fixed d, 'every sampled gap >= d' holds iff 'no sampled gap is < d'. So a single
    time with gmin < d refutes NB(d, .); an orbit with liminf gmin = 0 lies in no class R(d, S1)
    for any d > 0. Exhaustive over the rational grid {0, 1/10, ..., 3}."""
    grid = [Q(k, 10) for k in range(0, 31)]
    for d in (Q(1, 10), Q(1, 2), Q(1), Q(3, 2)):
        if all(g >= d for g in grid) != (not any(g < d for g in grid)):
            return False
    return True


# --- 6. Named steps not shown (hand joins and open cores). ---


@theorem
def omega_limit_package():
    """Textbook (J2, not read): for a flow with a precompact forward orbit in a compact metric
    space, the omega-limit set Omega is nonempty, compact, invariant, and dist(x(t), Omega) -> 0.
    Under NB(d, S1) the orbit lies in the compact set K = {E=E0, L=L0, gmin>=d, R<=S1}, so the
    hypotheses hold. Nothing here needs the regularised flow (the floor case is compact already)."""
    return sorry(
        "textbook omega-limit theory (J2, not read). Precompactness is supplied by NB(d, S1);"
        " Omega is then the attracting limit set of the orbit"
    )


@theorem
def the_orbit_closure_is_compact_and_invariant_both_ways():
    """Under NB(d, S1): K = {E=E0, L=L0, gmin>=d, R<=S1} is compact (positions bounded by S1,
    speeds bounded by E = T - U with U bounded above by mu_s/d); the orbit closure A is a
    nonempty compact subset of K; and phi_t(A) = A for all real t. The forward inclusion is
    immediate; the backward one is the standard compact-recurrence argument of m0 Theorem A."""
    return sorry(
        "compactness of K is item 2; phi_t(A) = A both ways is the standard argument of m0"
        " Theorem A (read)"
    )


@theorem
def hypothesis_H_I_holds_under_NB():
    """inf_t I(t) > 0. By item 2, I >= (mu_s / M) d^2 > 0 whenever gmin >= d. So the open item
    H_I of s2-compact-tail-omega-limit -- inf I > 0 without a floor hypothesis -- is DISCHARGED
    by the hypothesis NB(d, S1) of this lemma; it is not a separate open step here. (That leaf's
    H_I was the substitute used when no floor was assumed.)"""
    return sorry("rests on item 1 and item 2; the bound (mu_s / M) d^2 is exact")


@theorem
def the_spin_floor_is_not_a_consequence_of_the_gap_floor():
    """OPEN (the core, s2-tail-r3). Does NB(d, S1) force |ell_P(t)| >= sigma_0 > 0 for the kept
    pair P? It is NOT implied by Lemma 2 (which gives the opposite inequality, item 3), and item
    4 shows the compact safe set is not inside {ell_P != 0}. In isolation the radial-plunge
    mechanism (J5) makes it FALSE; the interacting case is not excluded. Same statement as
    `spin_floor_for_all_time` (CORE-c5-s2tail)."""
    return sorry(
        "open: gap floor => spin floor. The task's derivation is invalid; item 4 exhibits an"
        " admissible compact-tail-like state with a zero-spin pair"
    )


@theorem
def a_finite_analytic_invariant_certificate_exists():
    """OPEN (certificate existence). For x0 with NB(d, S1): a finitely-given analytic invariant
    set A through x0 with A inside {gmin>=d, R<=S1}. The orbit closure itself is only countably
    generated, so it is a certificate only if it is (analytically) definable. Under C3* no
    semialgebraic A exists unless x0 is homographic (c5-s2tail-C4, J6); a non-homographic
    rational x0 needs an analytic invariant torus through it (a posteriori KAM in three degrees
    of freedom), which is not constructed."""
    return sorry("open: analytic invariant certificate through a rational non-homographic start")


@theorem
def hypothesis_W():
    """OPEN (s2-tail-r45). Does closure(Hit) meet {gmin > 0}? Equivalently, is some collision-free
    state a limit of colliding states? Decided neither way here. By m0 Theorem E this only
    obstructs CONTINUOUS lower bounds c(x0) for the gap; it does not affect the existence of a
    floor or of a non-robust (exact) certificate, so the tail obligation does not depend on W."""
    return sorry("open: closure(Hit) meets {gmin > 0}")


@theorem
def the_N2_orbit_for_rational_starts():
    """OPEN (s2-tail-r46). Is there an exact rational bounded collision-free orbit with
    liminf gmin = 0? Consequence if yes (item 5): for every d > 0, NB(d, S1) fails, so the orbit
    is in no class R(d, S1); equivalently its Omega (attracting limit set) meets the collision set
    Z (s2-compact-tail part (c)). No rational example is constructed here and no exclusion is
    proved. Over the reals the class is nonempty (Zhao CPAM / Fejoz, quoted not read;
    CORE-c5-s2tail A3)."""
    return sorry("open: rational N2 example or its non-existence")
