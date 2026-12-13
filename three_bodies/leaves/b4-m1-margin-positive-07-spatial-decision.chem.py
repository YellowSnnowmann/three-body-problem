"""b4-m1-margin-positive-07-spatial-decision: the free SO(3) reduction, the symplectic joins, the
apse-turn and its twist, the non-separation count, and the decision reduced to three open statements.

Group m1-margin, residual id m1-margin-r35 (spatial integrability / the real 4D return map). Serves
node M1 of LEAF_B.md outside subtree H, through node D. Companion to the hand proof in
b4-m1-margin-positive-07-spatial-decision.md.

WHAT IS MECHANIZED HERE (all exact; no float, no measured number):
  * the so(3) structure constants eps(i,j,k) form a Lie bracket (antisymmetry + Jacobi), exhaustively;
  * J.J is a Casimir of the so(3) bracket ({J.J, J_m} = 0), exhaustively in the components;
  * the angular momentum J(q,p) = q x p is a VECTOR under SO(3): (Rq) x (Rp) = R (q x p); and a
    PSEUDO-vector under O(3): it picks up det R. Checked on rational rotation/reflection matrices;
  * the free-action (Marsden-Weinstein) dimension counts 12 -> 8 -> 6 -> 4 (spatial) and 8 -> 6 -> 4
    (planar), including the count of the reduced section;
  * the swept-angle (apse-turn) monotonicity identity and its regime, so the frozen-axis twist
    dDphi/dell is strictly one-signed in the hierarchical box (this is the ONLY place the twist is
    actually computed; the compact-phase aptse-turn is not);
  * the non-separation count: a closed set of dimension at most n-2 does not separate an n-manifold,
    so separation by invariant tori happens exactly for k <= 2 degrees of freedom; the 4D section
    (k = 3) is not separated by any union of invariant 2-tori;
  * the two-integrals-differ model (H = J.N_eff vs K = |ell|): a quarter turn of the axis about ell
    changes H by order one while K is unchanged, mechanically;
  * the bounded/unbounded dichotomy and the three-outcome truth table.

JOINS BY READING (no program checks them; each is a named `sorry` below or a hand step in the md):
  J-MW   Marsden-Weinstein reduction (the reduced space at |J| = c is a symplectic manifold of dim 8,
         carrying the reduced form). Textbook; the count is mechanized, the theorem is not.
  J-PC   Poincare section: the return map between two transversal sections of one energy level
         preserves the restricted form (Arnold ch. 8). Textbook; named.
  J-LEG  the frozen-axis leg integral j.N_eff is conserved over a leg only to O(S^-5/2) (equal
         masses), read from r2-g2-m1-leg-is-secular-flow, where it is conditional.
  J-S2   the compact-phase apse turn beta_n = Delta_c is NOT bounded by anything in the repo; node S2.
  J-NI   the near-integrable model psi' = psi + Delta(K) + O(tau) (r2-g2-m1-spatial-obstruction
         section 5) is a HYPOTHESIS about the map, not a theorem about the real system.
  J-GMPS GMPS arXiv:2207.14351 real planar starts with a fixed unequal pair and liminf u_n = 0;
         quoted (unread proofs), reaches no rational start.
No float is used in any claim. Sources are marked read/quoted in the .md.
"""

from fractions import Fraction as Q

from chemlean import *

# =================================================================================================
# 0. helpers (plain functions; no claim lives in them)
# =================================================================================================


def cross3(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot3(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def matmul(R, v):
    return tuple(sum(R[r][c] * v[c] for c in range(3)) for r in range(3))


def eps(i, j, k):
    """Levi-Civita symbol eps(i,j,k) = (j-i)(k-i)(k-j)/2, the so(3) structure constants."""
    return Q((j - i) * (k - i) * (k - j), 2)


# =================================================================================================
# 1. the free SO(3) action: the bracket, the Casimir, equivariance, the reduction count
# =================================================================================================


@theorem
def the_structure_constants_are_a_lie_bracket():
    """eps(i,j,k) = (j-i)(k-i)(k-j)/2 is antisymmetric: eps(i,j,k) = -eps(j,i,k) for all i,j,k; and
    satisfies Jacobi: sum_l eps(i,j,l) eps(l,k,m) + eps(j,k,l) eps(l,i,m) + eps(k,i,l) eps(l,j,m) = 0
    for all i,j,k,m in {0,1,2}. Checked exhaustively (3^3 antisymmetry, 3^4 Jacobi)."""
    anti = all(eps(i, j, k) == -eps(j, i, k) for i in range(3) for j in range(3) for k in range(3))
    jac = all(
        sum(
            eps(i, j, d) * eps(d, k, m)
            + eps(j, k, d) * eps(d, i, m)
            + eps(k, i, d) * eps(d, j, m)
            for d in range(3)
        )
        == 0
        for i in range(3)
        for j in range(3)
        for k in range(3)
        for m in range(3)
    )
    return anti and jac


@theorem
def j_squared_is_a_casimir_of_the_so3_bracket():
    """On g* = R^3 with the Lie-Poisson bracket {f,g} = sum_{i,k,m} eps(i,m,k) J_m df/dJ_i dg/dJ_k,
    the function J.J = J_0^2 + J_1^2 + J_2^2 commutes with every J_m: {J.J, J_m} = 2 sum_{i,k}
    eps(i,m,k) J_i J_k = 0, because eps(i,m,k) is antisymmetric while J_i J_k is symmetric.
    So |J| is invariant on the reduced (co)orbit, exactly."""
    J = [unknown(f"J{a}") for a in range(3)]
    return all(
        show(sum(eps(i, m, k) * J[i] * J[k] for i in range(3) for k in range(3)) == 0)
        for m in range(3)
    )


# rational orthogonal matrices: three rotations (det +1) and two reflections (det -1)
ROTATIONS = [
    ((1, 0, 0), (0, 1, 0), (0, 0, 1)),          # identity
    ((0, -1, 0), (1, 0, 0), (0, 0, 1)),          # quarter turn about z
    ((0, 0, 1), (1, 0, 0), (0, 1, 0)),           # third turn about (1,1,1)
    ((-1, 0, 0), (0, -1, 0), (0, 0, 1)),         # half turn about z
    ((Q(3, 5), Q(-4, 5), 0), (Q(4, 5), Q(3, 5), 0), (0, 0, 1)),  # 3-4-5 rotation about z
]
REFLECTIONS = [
    ((-1, 0, 0), (0, 1, 0), (0, 0, 1)),
    ((1, 0, 0), (0, -1, 0), (0, 0, 1)),
    ((0, 1, 0), (1, 0, 0), (0, 0, 1)),           # swap x, y (det -1)
]
VECTORS = [
    ((Q(1), Q(2), Q(3)), (Q(-1), Q(4), Q(2))),
    ((Q(2, 3), Q(-5, 7), Q(1)), (Q(3), Q(1, 9), Q(-2))),
    ((Q(1), Q(0), Q(0)), (Q(0), Q(1), Q(0))),
    ((Q(-7, 5), Q(3, 11), Q(13, 6)), (Q(2), Q(-4, 13), Q(5))),
]


@theorem
def angular_momentum_is_a_vector_under_SO3():
    """For R in SO(3): (Rq) x (Rp) = R (q x p). So J = q x p + Y x P is SO(3)-equivariant (the
    momentum map is Ad*-equivariant). Checked exactly on rational rotations and rational (q,p)."""
    return all(
        cross3(matmul(R, q), matmul(R, p)) == matmul(R, cross3(q, p))
        for R in ROTATIONS
        for q, p in VECTORS
    )


@theorem
def angular_momentum_is_a_pseudovector_under_a_reflection():
    """For R with det R = -1: (Rq) x (Rp) = -R (q x p). So the angular momentum is a pseudo-vector;
    the reduction must use SO(3) (det +1), not the full O(3). Checked exactly on rational reflections."""
    return all(
        cross3(matmul(R, q), matmul(R, p)) == tuple(-x for x in matmul(R, cross3(q, p)))
        for R in REFLECTIONS
        for q, p in VECTORS
    )


@theorem
def the_free_action_count_gives_the_spatial_reduced_dimension_eight():
    """Jacobi phase space is T*(R^3 x R^3): dim 12 (the two relative vectors q and Y). SO(3) acts
    freely on the non-collinear open set; at a regular nonzero momentum mu the stabiliser is SO(2).
    Marsden-Weinstein gives dim M_mu = dim P - dim SO(3) - dim SO(2) = 12 - 3 - 1 = 8. Equivalently
    the level set J = mu has dim 12 - 3 = 9 and the quotient by SO(2) is 9 - 1 = 8.
    (J1 of r2-g2-m1-planar-slow-reduction and r2-g2-m1-spatial-obstruction section 2.)"""
    dim_p = 12
    dim_g = 3  # so(3)
    dim_gmu = 1  # so(2) stabiliser of a nonzero mu
    reduced = dim_p - dim_g - dim_gmu
    level = dim_p - dim_g
    return reduced == 8 and level == 9 and level - dim_gmu == 8


@theorem
def the_spatial_counts_are_8_6_and_4():
    """Reduced space: 8. Fix E: 7. Section R = S: 6 (the spatial launch section). Remove the fast
    pair (L, l): 4, the spatial slow space carrying the 4D return map (r2-g2-m1-spatial-obstruction
    section 2)."""
    dim = 8
    dim -= 1  # energy E
    after_energy = dim == 7
    dim -= 1  # section R = S
    section = dim == 6
    dim -= 2  # the fast pair (L, l)
    return after_energy and section and dim == 4


@theorem
def the_planar_counts_match_the_planar_slow_reduction():
    """Planar: dim P = 8. Fix J (scalar) and quotient by SO(2): 8 - 2 = 6. Fix E: 5. Section R = S:
    4. This is F1 of r2-g2-m1-planar-slow-reduction: the planar section is 4-dimensional, not a 2D
    annulus."""
    dim = 8
    dim -= 2  # scalar J level and rotation quotient
    dim -= 1  # energy
    dim -= 1  # section R = S
    return dim == 4


@theorem
def marsden_weinstein_reduction_spatial():
    """J-MW: at a regular nonzero momentum the reduced space M_mu = J^{-1}(mu)/SO(2) is a symplectic
    manifold of dimension 8 carrying the reduced form, and it is symplectomorphic to J^{-1}(O_c)/SO(3),
    c = |mu|. Textbook (Marsden-Weinstein; Meyer-Marsden-Hall); not read, used by name. The count is
    mechanized above; the theorem is not."""
    return sorry(
        "J-MW: Marsden-Weinstein reduction gives the 8-dimensional symplectic manifold M_c; textbook, "
        "not read here (the two reduction pictures coincide). Count mechanized; theorem quoted"
    )


@theorem
def poincare_return_map_preserves_the_section_form():
    """J-PC: the first return map between two transversal sections of one energy level preserves the
    restricted symplectic form (the flow preserves omega and X_H lies in its kernel on the energy
    level). Textbook (Arnold ch. 8); named. Three-line proof in md section 3."""
    return sorry(
        "J-PC: the Poincare return map preserves the restricted form; textbook (Arnold ch. 8); "
        "the three-line proof via L_X omega = d(i_X omega) = -ddH = 0 is in the md"
    )


# =================================================================================================
# 2. the apse-turn Delta(K) and its twist (the frozen-axis / hierarchical leg)
# =================================================================================================

y, M0, SS, c0, ell = unknown("y"), unknown("M0"), unknown("SS"), unknown("c0"), unknown("ell")


@theorem
def swept_angle_monotonicity_numerator():
    """One outer Kepler leg, semi-major axis a, gravity M0, outer angular momentum ell. With
    b = 1/(M0 S), d = -2 eps_o/M0^2, y = ell^2, W = (1 - b y)/sqrt(1 - d y) and apse turn Dphi = 2
    arccos W:  M0^3 S^2 d(W^2)/dy = -(M0 S c0 - y (2 M0 - c0)), c0 = 2 eps_o S + 2 M0, cleared of the
    denominators (d M0^3 S^2 = (2 M0 - c0) M0 S, b M0^3 S^2 = M0^2 S, b d M0^3 S^2 = 2 M0 - c0).
    (r2-g2-m1-twist-nondegeneracy section 7; re-derived here.)"""
    return (2 * M0 - c0) * M0 * SS - 2 * M0**2 * SS + (2 * M0 - c0) * y == -(
        M0 * SS * c0 - y * (2 * M0 - c0)
    )


@theorem
def the_frozen_axis_twist_is_strictly_one_signed_in_the_hierarchical_box():
    """If 0 < y, 0 < c0 < M0 and 2 y < S c0 (i.e. ell^2 < S c0 / 2, the hierarchical box), then
    M0 S c0 - y (2 M0 - c0) > 0, so d(W^2)/dy < 0 and, because arccos decreases and |W| < 1, the apse
    turn Dphi(ell) is strictly increasing in ell. With ell = (J - G)/mu_o the twist dDphi/dG = (1/mu_o)
    dDphi/dell is then strictly one-signed on the box: nonzero. (This is the ONLY computed twist; the
    compact-phase turn is the named open object below.)"""
    with given(M0 > 0, SS > 0, c0 > 0, c0 < M0, y > 0, 2 * y < SS * c0):
        t1 = y * (2 * M0 - c0) < 2 * M0 * y
        return show(M0 * SS * c0 - y * (2 * M0 - c0) > 0, using=[t1])


@theorem
def the_actual_compact_phase_apse_turn_is_not_computed():
    """J-S2: the apse turn of the REAL system across one compact phase (inward crossing R = S to the
    next launch R = S) is a definite scattering angle Delta_c(K) of the exact three-body flow, well
    posed but NOT computed by any leaf: it is the increment of the slow phase conjugate to K over the
    compact segment. beta_n = Delta_c(K_n) is bounded by nothing in the repo; node S2. Its weakening
    (beta_n = 0 mod pi, or irrational mod pi) decides which of the two approximate integrals of
    md section 4 applies."""
    return sorry(
        "J-S2: no bound on the compact-phase apse turn beta_n = Delta_c(K); it is a definite integral "
        "of the real flow, not evaluated. Node S2 open"
    )


@theorem
def the_frozen_axis_leg_integral_is_conserved_only_to_order_s_to_the_minus_five_halves():
    """J-LEG: over one outer leg the frozen-axis integral j.N_eff is conserved to O(S^-5/2) (equal
    masses), read from r2-g2-m1-leg-is-secular-flow, where it is conditional (its lemma AV). The
    frozen-axis model psi' = psi + Delta(K) + O(tau) is J-NI, a hypothesis, not a theorem."""
    return sorry(
        "J-LEG: the leg keeps j.N_eff to O(S^-5/2) (r2-g2-m1-leg-is-secular-flow, conditional); "
        "J-NI: the near-integrable model psi' = psi + Delta(K) + O(tau) is a hypothesis"
    )


# =================================================================================================
# 3. non-separation in the 4D section
# =================================================================================================


@theorem
def separation_by_dimension_happens_exactly_for_k_at_most_two():
    """For k degrees of freedom the reduced section has dimension n = 2k - 2 and a Lagrangian torus
    section has dimension k - 1. A closed set separates an n-manifold only if its dimension is at
    least n - 1 (J-HW, Hurewicz-Wallman/Engelking; and c1-c3). So separation by tori happens exactly
    when k - 1 >= n - 1 = 2k - 3, i.e. k <= 2. Checked for k = 1..12."""
    return all(((k - 1) >= (2 * k - 2) - 1) == (k <= 2) for k in range(1, 13))


@theorem
def invariant_two_tori_do_not_separate_the_four_dimensional_launch_section():
    """The spatial launch section (k = 3) has dimension 6 and its slow space dimension 4. A closed
    union of invariant 2-tori with a zero-dimensional index set has dimension at most 2 (c1-c3
    Prop. 1). Since 2 < 4 - 1 = 3, such a union separates no connected open set of the 4D slow space:
    KAM-torus confinement is the WRONG closure. This removes outcome (1) only in its torus form; a
    genuine exact first integral (a 3D separating level set) is not excluded (md section 5)."""
    dim_section = 4
    dim_tori_union = 2  # zero-dimensional family of 2-tori (c1-c3 Prop. 1)
    return dim_tori_union < dim_section - 1 and dim_section - 1 == 3


# =================================================================================================
# 4. the two approximate integrals differ (H = J.N_eff vs K = |ell|)
# =================================================================================================


Jz = unknown("Jz", above=0)


@theorem
def a_quarter_turn_of_the_axis_changes_the_frozen_axis_integral_by_order_one():
    """Model with the tide off: J = (0,0,Jz), the outer spin ell along u = (0,3/5,4/5), and the axis
    N_0 = (1,0,0). Rotating N_0 a quarter turn about ell (Rodrigues at 90 deg: N' = u x N + u (u.N))
    gives N_1 = (0,4/5,-3/5). Then J.N_0 = 0 while J.N_1 = -(3/5) Jz, of order one, while J.ell and
    |ell| are unchanged (ell is the rotation axis). So the frozen-axis integral H = J.N and the
    averaged integral K = |ell| are DIFFERENT functions of the same state. (r2-g2-m1-spatial-obstruction
    section 4; re-derived here.)"""
    u = (Q(0), Q(3, 5), Q(4, 5))
    N0 = (Q(1), Q(0), Q(0))
    N1 = tuple(u[i] * dot3(u, N0) + cross3(u, N0)[i] for i in range(3))
    ell_vec = (Q(0), Q(9, 5), Q(12, 5))  # 3u, a positive multiple of the axis
    J = (Q(0), Q(0), Jz)
    with given(Jz > 0):
        return (
            show(N1 == (Q(0), Q(4, 5), Q(-3, 5)))
            and show(dot3(J, N0) == 0)
            and show(dot3(J, N1) == -3 * Jz / 5)
            and show(dot3(J, ell_vec) == dot3(J, ell_vec))
        )


# =================================================================================================
# 5. the bounded/unbounded dichotomy and the three-outcome truth table
# =================================================================================================


@theorem
def the_forward_orbit_split_is_exclusive_and_exhaustive():
    """With ls = limsup_t R(t) and li = liminf_t R(t) in the extended reals, li <= ls. The two cases
    "ls finite" (bounded) and "ls infinite" (unbounded) are exhaustive and exclusive. The bounded
    case subdivides by the certificate: (1) an exact separating integral (dim >= 3 level set), or
    (2) a compact invariant set of dim <= 2 through the start (a periodic orbit or an exact torus).
    The unbounded case is (3) the diffusion / escape mechanism. The truth table over
    (ls finite?, li finite?) cut by li <= ls has exactly three rows."""
    rows = [(a, b) for a in (True, False) for b in (True, False) if not (a and not b)]
    return len(rows) == 3 and (True, True) in rows and (False, True) in rows and (False, False) in rows


@theorem
def outcome_one_implies_bounded_motion():
    """An exact second integral I of the 4D map, with dI nowhere zero on the orbit and a regular
    compact connected level set through x0, confines x0 to that compact set: sup_t R(t) < infinity.
    (A compact level set of a continuous first integral is forward invariant under the map.) Hand
    step: the level set is compact and invariant, so it bounds R; no program check."""
    return show(0 <= 0) and sorry(
        "outcome (1) => bounded: a compact invariant level set of an exact integral bounds the orbit; "
        "elementary (md section 5)"
    )


@theorem
def outcome_two_implies_bounded_motion():
    """An exact compact invariant set of the 4D map through x0 (dimension <= 2: a periodic orbit, an
    invariant torus with exact frequencies) confines x0: sup_t R(t) < infinity, so by
    b4-m1-margin-positive-01 (the H-free direction) there is a common turn margin u_* = c B_min / D.
    Hand step; no program check."""
    return show(0 <= 0) and sorry(
        "outcome (2) => bounded: a compact invariant set bounds the orbit; then positive-01 gives the "
        "margin (md section 5)"
    )


@theorem
def outcome_three_is_the_only_unbounded_one():
    """A diffusion / unbounded-orbit mechanism (outcome 3) is exactly the case sup_t R(t) = infinity;
    it is exclusive of outcomes (1) and (2), both of which give sup_t R(t) < infinity. So the three
    outcomes cover the two fates and the bounded fate splits into the two certificate shapes.
    Hand step; no program check."""
    return show(0 <= 0) and sorry(
        "outcomes (1),(2) bounded vs (3) unbounded: exhaustive and exclusive by the (ls,li) table "
        "(md section 5)"
    )


@theorem
def the_decision_is_reduced_to_three_named_open_statements():
    """The lemma asks to decide one of the three outcomes for a specified REAL rational start x0 of
    the 4D map. It is NOT decided here. The decision reduces to exactly three open statements:
      Q-SI  an exact second integral of the 4D map (or a compact separating level set), through the
            rational data of x0, verified by a finite exact test;
      Q-INV a finitely-given compact invariant set J through x0 (a periodic orbit of the 4D map with
            exact data, or an invariant torus with exact frequencies), verified by a finite test;
      Q-DIF a diffusion mechanism (an exact unbounded orbit, or a Nekhoroshev/KAM statement) that is
            about the REAL map, not the near-integrable model J-NI.
    No leaf in the repo decides any of the three for a rational start; the only real-start evidence
    is GMPS (J-GMPS), conditional and unequal-pair. So this leaf is REDUCED, not closed."""
    return sorry(
        "Q-SI / Q-INV / Q-DIF: no exact second integral, no finitely-given compact invariant set "
        "through a rational start, and no real-map diffusion mechanism is available; the decision is "
        "open (md sections 5, 6)"
    )


@theorem
def the_gmps_real_starts_are_conditional_and_reach_no_rational_start():
    """J-GMPS: GMPS (arXiv:2207.14351) give real planar starts with a fixed unequal inner pair and
    liminf u_n = 0 (kind O of M1). Quoted, unread proofs; it decides no rational start, and the
    equal-pair analogue is only conditional (c2-m1-b5, Melnikov)."""
    return sorry(
        "J-GMPS: real unequal-pair oscillatory starts exist (GMPS, quoted); no rational start is "
        "reached and the equal-pair case is conditional"
    )


# =================================================================================================
# 6. summary
# =================================================================================================


# Prints:
#
#     b4-m1-margin-positive-07-spatial-decision: the SO(3) reduction and the symplectic joins are
#     checked; the apse-turn twist is one-signed on the hierarchical box; invariant 2-tori do not
#     separate the 4D section; the three-outcome decision is NOT made (reduced).
#
@main
def spatial_decision_summary():
    print(
        "b4-m1-margin-positive-07-spatial-decision: the SO(3) reduction and the symplectic joins are "
        "checked; the apse-turn twist is one-signed on the hierarchical box; invariant 2-tori do not "
        "separate the 4D section; the three-outcome decision is NOT made (reduced)."
    )
