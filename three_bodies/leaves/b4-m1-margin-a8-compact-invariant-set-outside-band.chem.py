"""Exact checks for b4-m1-margin-a8-compact-invariant-set-outside-band (group m1-margin).

Residual m1-margin-r19 (OS1/OS2) of B-NONH-AUDIT.md section 6, in the form of the lemma:
OS1 a compact T-invariant K* outside the polar band Z_delta with a margin V >= u_min - m and a
neighbourhood or separation property; OS2 an exact test that a given rational start lies on K*;
or a proof that no such K* exists.

This version does NOT repeat the earlier topological reduction (which turned OS1 into a
dimension count resting on J-HW). Its new content:

  T-A  Band-margin orthogonality.  The polar-band coordinate Theta = (1 - e_in^2) cos^2 i and
       the margin u = I_pair - E_tot are independent functionals of the osculating turn datum:
       all four sign pairs are exhibited with exact rational witnesses on NON-DEGENERATE
       elliptic data (e_in < 1, pair spin well defined).  So "outside the band" neither
       implies nor is implied by "has a margin".  This upgrades m1o item 3 (a remark) to
       a checked theorem and rules out every proof of OS1 that derives the margin from the band.
       The radial pair (e_in = 1) sits on the band boundary locus, where the pair spin is
       undefined; it is recorded (T-A7) but is NOT used as a witness.

  T-B  The "neighbourhood" reading is not a separate object.  A relative-interior piece with a
       uniform floor is Cert (a compact flow-forward-invariant set with a gap floor + diameter
       bound); by c2-m1-c1 that forces an open set of non-wandering points, i.e. a negative
       answer to Herman-local.  On the launch section (R = S1, R' > 0) the transversality the
       flow box needs is R' != 0 (T-E), not the R'' < 0 of Prop. 4.1.  Finite models: an
       injective self-map of a finite set keeps every point (c1-c3 Prop. N' step 1), and a
       finite measure-preserving rotation recurs.

  T-C  The topological split is four-way, not three-way.  "Empty interior and separating" splits
       into "trapping" (an invariant region on one side) and "crossing" (no invariant region).
       The trapping part collapses back into the neighbourhood branch; only the crossing
       codimension-one barrier survives as a genuinely new object.  This split is a
       DEFINITIONAL partition: the (ii-a)/(ii-b) cut is the definition of "crossing", and the
       truth tables T-C1 and T-C3 check only label bookkeeping.  The two substantive inputs --
       "a trap separates" and the collapse T-C2 -- are assumed (T-C2 quotes c1-c3 (E) as a
       named sorry), not proved here.

  T-D  Correction to the earlier version.  A positive-dimensional-index family of invariant
       2-tori would have dimension 2 + 2 = 4 = dim L, i.e. NON-EMPTY INTERIOR: it would fall in
       the neighbourhood branch, not the non-separating branch.  So the non-separation of the
       KAM class rests on c1-c3's ZERO-dimensional-index fact (its J-PAR, a named sorry), which
       the earlier version cited as if proved.

  T-E  A transversality correction.  On the LAUNCH section (R = S1, R' > 0) the flow is
       transversal with no sign condition on R''; on the TURN section (R' = 0) the flow box
       needs R'' != 0.  So the earlier version's use of c2-m1-c1 Prop. 4.1 (which wants R'' < 0)
       is a needless weakening on the launch reading.

  T-F  Empty interior blocks every positive-width membership test (the general OS2 shape).

Named sorries (each a quoted input or an open statement, stated in the .md):
  S1  J-HW  a closed set of dimension <= n-2 separates no region of an n-manifold.
  S2  J-SEC the launch section is a smooth 4-manifold with an injective, open, flux-preserving
      return map; components noncompact.
  S3  c2-m1-c1  an interior piece with a floor forces an open set of non-wandering points
      (Liouville + Poincare recurrence + Baire).
  S4  positive-02 Theorem E  a compact forward-invariant K* with the margin exists iff bounded.
  S5  c1-b4 Theorem A  the in-band margin u >= |E| - 1/(4 varpi^2) > 0 of the isosceles family.
  S6  the band identity  Z_delta = {Theta <= delta^2}; the four symmetric 2D subsystems are
      polar (c2-m1-c2).
  S7  the osculating turn datum realisability join.
  S8  GMPS  real fixed-pair OS+ orbits outside the band have liminf u_n = 0.

All arithmetic below is exact (int / Fraction); no float occurs in any claim.
"""

import itertools
from fractions import Fraction as Q

from chemlean import *

# The reduced planar launch section of c1-c3 / a5: 12 -> 8 -> 6 -> 5 -> 4.
N = 4


# ================================================================================================
# T-A. Band-margin orthogonality: four exact rational turn data.
#
# The osculating turn datum is (inner pair (q, u), outer normal Nrm, total energy E).  The band
# coordinate is Theta = (1 - e_in^2) cos^2 i, with cos^2 i = (jhat . Nrm)^2 and jhat the unit
# pair spin q x u / |q x u|; the margin is u_margin = I_pair - E, with I_pair the pair's
# (specific) Kepler energy.  G = 1, inner mass M = m1 + m2.
# ================================================================================================


@theorem
def T_A1_a_nearly_circular_pair_is_outside_the_band():
    """Inner pair q = (1,0,0), u = (0,1,0), G = 1, M = 2: kepler = |u|^2/2 - M/|q| = -3/2,
    |q x u|^2 = 1, so e_in^2 = 1 + 2 kepler |q x u|^2 / (G M)^2 = 1/4.  The pair spin is
    (0,0,1); take the outer normal Nrm = (0,0,1), so cos^2 i = 1 and Theta = 3/4 >= 1/4."""
    G = Q(1)
    M = Q(2)
    kepler = Q(1, 2) - M
    h2 = Q(1)
    e2 = 1 + 2 * kepler * h2 / (G * M) ** 2
    cos2i = Q(1)
    theta = (1 - e2) * cos2i
    return (
        kepler == Q(-3, 2) and h2 == 1 and e2 == Q(1, 4) and theta == Q(3, 4) and theta >= Q(1, 4)
    )


@theorem
def T_A2_outside_the_band_and_no_margin():
    """Same inner datum (Theta = 3/4 >= 1/4).  Total energy E = -31/20 gives margin
    u_margin = I_pair - E = -3/2 + 31/20 = 1/20, positive but < u_* = 1/10.  So outside the
    band with NO margin: the band condition gives no lower bound on the margin."""
    theta = Q(3, 4)
    delta2 = Q(1, 4)
    i_pair = Q(-3, 2)
    e_tot = Q(-31, 20)
    ustar = Q(1, 10)
    u_margin = i_pair - e_tot
    return theta >= delta2 and u_margin == Q(1, 20) and u_margin > 0 and u_margin < ustar


@theorem
def T_A3_outside_the_band_and_a_margin():
    """Same inner datum (Theta = 3/4).  E = -5/2 gives margin u_margin = -3/2 + 5/2 = 1, which is
    >= u_* = 1/10.  So outside the band WITH a margin: the band condition does not exclude one."""
    theta = Q(3, 4)
    delta2 = Q(1, 4)
    i_pair = Q(-3, 2)
    e_tot = Q(-5, 2)
    ustar = Q(1, 10)
    u_margin = i_pair - e_tot
    return theta >= delta2 and u_margin == 1 and u_margin >= ustar


@theorem
def T_A4_inside_the_band_and_a_margin():
    """NON-degenerate in-band witness.  Keep T-A1's inner pair q = (1,0,0), u = (0,1,0):
    kepler = -3/2, |q x u|^2 = 1, e_in^2 = 1/4 < 1, pair spin (0,0,1).  Take the outer normal
    perpendicular to the spin, Nrm = (1,0,0), so cos^2 i = 0 and Theta = (3/4) * 0 = 0 <= 1/4
    (in the band).  E = -2 gives margin u_margin = -3/2 + 2 = 1/2 > 0.  So in the band WITH a
    margin, on data where the pair spin and Theta are well defined."""
    G = Q(1)
    M = Q(2)
    kepler = Q(1, 2) - M
    h2 = Q(1)
    e2 = 1 + 2 * kepler * h2 / (G * M) ** 2
    cos2i = Q(0)
    theta = (1 - e2) * cos2i
    delta2 = Q(1, 4)
    e_tot = Q(-2)
    u_margin = kepler - e_tot
    return (
        kepler == Q(-3, 2)
        and e2 == Q(1, 4)
        and e2 < 1
        and theta == 0
        and theta <= delta2
        and u_margin == Q(1, 2)
    )


@theorem
def T_A5_inside_the_band_and_no_margin():
    """Same non-degenerate pair and the same perpendicular normal (Theta = 0 <= 1/4, in the
    band).  E = -3/2 - 1/100 gives margin u_margin = -3/2 - E = 1/100, which is < u_* = 1/10:
    in the band with no margin.  So the band condition does not force a margin."""
    theta = Q(0)
    delta2 = Q(1, 4)
    i_pair = Q(-3, 2)
    e_tot = Q(-3, 2) - Q(1, 100)
    ustar = Q(1, 10)
    u_margin = i_pair - e_tot
    return theta <= delta2 and u_margin == Q(1, 100) and u_margin > 0 and u_margin < ustar


@theorem
def T_A7_a_radial_pair_is_the_band_boundary_locus():
    """The radial inner pair q = (1,0,0), u = (1/2,0,0): |q x u| = 0 so h2 = 0 and the pair spin
    q x u / |q x u| is UNDEFINED.  With kepler = 1/8 - 2 = -15/8 the eccentricity is e_in^2 = 1,
    i.e. e_in = 1 (a colliding boundary element).  So this data lies on the band boundary locus
    {e_in = 1}, where cos^2 i and hence Theta are not defined from the pair spin; the value
    Theta = 0 is a boundary convention, not an admissible datum.  It is the c1-b4 isosceles
    shape and is recorded here only to be EXCLUDED from the witnesses of T-A."""
    G = Q(1)
    M = Q(2)
    kepler = Q(1, 8) - M
    h2 = Q(0)
    e2 = 1 + 2 * kepler * h2 / (G * M) ** 2
    return kepler == Q(-15, 8) and h2 == 0 and e2 == 1


@theorem
def T_A6_the_band_and_the_margin_are_logically_independent():
    """With delta^2 = 1/4 and u_* = 1/10 the four sign pairs (out/in band) x (margin/none) all
    occur on non-degenerate elliptic data: T-A2, T-A3 (e_in^2 = 1/4, Theta = 3/4) and T-A4,
    T-A5 (e_in^2 = 1/4 < 1, cos^2 i = 0, Theta = 0).  So the two conditions are logically
    independent: neither entails the other, and OS1 is a real conjunction of two constraints on
    the same datum."""
    delta2 = Q(1, 4)
    ustar = Q(1, 10)
    data = [
        (Q(3, 4), Q(1, 20)),  # out of band, no margin  (T-A2)
        (Q(3, 4), Q(1)),  # out of band, margin      (T-A3)
        (Q(0), Q(1, 2)),  # in band, margin          (T-A4)
        (Q(0), Q(1, 100)),  # in band, no margin       (T-A5)
    ]
    seen = {(theta >= delta2, u_margin >= ustar) for theta, u_margin in data}
    return seen == {(True, False), (True, True), (False, True), (False, False)}


# ================================================================================================
# T-B. The neighbourhood reading is Cert: finite models of the two structural steps.
# The flow box on the launch section L = {R = S1} uses R' != 0 (T-E); the R'' < 0 of Prop. 4.1
# is not needed there.
# ================================================================================================


@theorem
def T_B1_an_injective_self_map_of_a_finite_set_keeps_every_point():
    """c1-c3 Prop. N' step 1, finite content: an injective map of a finite set into itself is a
    bijection, so levels \\ T(levels) is empty; no point is lost.  Enumerated for every
    injection of {0,1,2} into {0,1,2,3,4} whose image lies in {0,1,2}."""
    levels = {0, 1, 2}
    ok = True
    for img in itertools.permutations(range(5), 3):
        if set(img) <= levels:
            ok = ok and set(img) == levels
    return ok


@theorem
def T_B2_a_finite_measure_preserving_rotation_recurs():
    """Finite model of c2-m1-c1 step 4: a measure-preserving injective self-map of a finite
    level recurs at every point (every point lies on a cycle), so an interior point is
    non-wandering.  Checked for the rotation T(s) = s + 1 mod n and every permutation of {0..3}."""
    n = 8
    rot = [(s + 1) % n for s in range(n)]
    for s in range(n):
        x = s
        hit = False
        for _ in range(n + 1):
            x = rot[x]
            if x == s:
                hit = True
                break
        if not hit:
            return False
    for perm in itertools.permutations(range(4)):
        for s in range(4):
            x = s
            hit = False
            for _ in range(5):
                x = perm[x]
                if x == s:
                    hit = True
                    break
            if not hit:
                return False
    return True


# ================================================================================================
# T-C. The topological split is four-way; the trapping part collapses.
# ================================================================================================


@theorem
def T_C1_the_topological_split_is_four_way():
    """A compact T-invariant K* is partitioned, BY DEFINITION of "crossing", into: (i) interior;
    (ii-a) empty interior, separating, trapping; (ii-b) empty interior, separating, crossing;
    (iii) empty interior, non-separating.  The split is exhaustive and exclusive by
    construction; this theorem checks only the label bookkeeping for every consistent
    assignment.  The input "a trap must separate" is assumed, not proved here (a trap that did
    not separate would be an extra case)."""
    for interior in (False, True):
        for separates in (False, True):
            for trapping in (False, True):
                if trapping and not separates:
                    continue
                count = 0
                if interior:
                    count += 1
                if not interior and separates and trapping:
                    count += 1
                if not interior and separates and not trapping:
                    count += 1
                if not interior and not separates:
                    count += 1
                if count != 1:
                    return False
    return True


@theorem
def T_C2_a_trapping_barrier_collapses_into_the_neighbourhood_branch():
    """A trapping barrier is the frontier Fr(int I) of a compact forward-invariant I with
    int I non-empty; by c1-c3 (E) it separates its component, and int I is an open
    forward-invariant set, so the object is the same as the neighbourhood branch and forces an
    open set of non-wandering points (c2-m1-c1).  A named sorry: it cites c1-c3 (E)."""
    return sorry("c1-c3 (E): a trapping barrier is Fr(int I) with int I forward-invariant open")


@theorem
def T_C3_the_crossing_barrier_is_the_only_survivor():
    """Of the four branches, (i) and (ii-a) both give an open set of non-wandering points
    (Herman-local negative), and (iii) fails the separation clause, so the only branch not
    already reduced is (ii-b), the crossing codimension-one barrier.  IDENTIFYING (ii-b) with
    positive-06 A6 is a READING of positive-06 section 7.1, not proved here and not proved
    there.  This theorem checks only the truth-table label identification of the survivor."""
    branches = ["interior", "trapping", "crossing", "non_separating"]
    reduced = [b for b in branches if b != "crossing"]
    survivors = [b for b in branches if b == "crossing"]
    return reduced == ["interior", "trapping", "non_separating"] and survivors == ["crossing"]


# ================================================================================================
# T-D. Correction: a positive-dimensional torus index fills the section.
# ================================================================================================


@theorem
def T_D1_a_two_dimensional_torus_index_would_fill_the_section():
    """If the invariant 2-tori were indexed by a 2-dimensional set, the union would have
    dimension 2 + 2 = 4 = dim L: NON-EMPTY INTERIOR, so the neighbourhood branch, not the
    non-separating branch.  Non-separation of the KAM class therefore needs the
    zero-dimensional index (c1-c3 J-PAR), not merely "a family of tori"."""
    dim_union = 2 + 2
    sep_dim = N - 2
    return sep_dim >= 2 and dim_union == N and dim_union > N - 1


@theorem
def T_D2_a_zero_dimensional_torus_index_cannot_separate():
    """A zero-dimensional index of 2-tori gives dimension 0 + 2 = 2 = N - 2, so it separates no
    connected open set (c1-c3 Thm C3 (A)/(B)).  This fact keeps the KAM class thin; without the
    index bound it is false (T-D1)."""
    dim_union = 0 + 2
    return dim_union <= N - 2 and not (dim_union >= N - 1)


# ================================================================================================
# T-E. Transversality correction: launch section vs turn section.
# ================================================================================================


@theorem
def T_E1_the_launch_section_is_transversal_with_no_R_double_prime_condition():
    """At a launch, R = S1 and R' > 0 != 0, so the flow crosses the section transversally: the
    flow box (c2-m1-c1 J-F) needs only R' != 0, with no sign of R''.  At a turn R' = 0, so the
    flow box needs R'' != 0 (c2-m1-c1 Prop. 4.1).  So on the launch reading the earlier version's
    hypothesis R'' < 0 is unnecessary.  Model: two exact sign records."""
    launch_rprime = Q(1)
    turn_rprime = Q(0)
    turn_rdoubleprime = Q(-1)
    return launch_rprime != 0 and turn_rdoubleprime != 0 and turn_rprime == 0


# ================================================================================================
# T-F. Empty interior blocks every positive-width membership test (the OS2 shape).
# ================================================================================================


@theorem
def T_F1_a_positive_width_test_accepts_a_nonmember():
    """A test "value in (a - eps, a + eps)" accepts a + eps/2, which is not a.  This restates
    positive-02 Theorem 4.1 for any empty-interior target set."""
    a = Q(0)
    eps = Q(1, 10)
    probe = a + eps / 2
    return (a - eps) < probe < (a + eps) and probe != a


@theorem
def T_F2_an_empty_interior_set_has_a_neighbour_outside_it_at_every_cell():
    """Model of empty interior: K = {x0 = a} in the grid {0..4}^4.  Every cell of K has a
    unit-step neighbour off K, so no positive-width (ball) test certifies membership in K."""
    n = 5
    a = 2
    kset = {c for c in itertools.product(range(n), repeat=4) if c[0] == a}
    for c in kset:
        found = False
        for k in range(4):
            for dk in (1, -1):
                v = list(c)
                v[k] += dk
                v = tuple(v)
                if 0 <= v[k] < n and v not in kset:
                    found = True
                    break
            if found:
                break
        if not found:
            return False
    return len(kset) > 0


# ================================================================================================
# Named sorries: the quoted inputs and the open statements.
# ================================================================================================


@theorem
def S1_J_HW_a_closed_set_of_dimension_at_most_n_minus_2_does_not_separate():
    """Hurewicz-Wallman Thm IV 4 / Engelking 1.8.13, quoted by c1-c3 and reduced to standard
    theorems in a5.  A closed subset of an n-manifold of dimension <= n-2 separates no
    connected open set."""
    return sorry("J-HW textbook separation; c1-c3 J-HW; reduced in a5; not read here")


@theorem
def S2_J_SEC_the_launch_section_is_a_smooth_four_manifold_with_a_return_map():
    """The planar reduced launch section is a smooth 4-manifold and the first-return map is
    injective, open and flux preserving; its components are noncompact (c1-c3 J-SEC, a5)."""
    return sorry("J-SEC section and return-map facts; c1-c3, a5; not re-derived here")


@theorem
def S3_an_interior_piece_with_a_floor_forces_an_open_set_of_nonwandering_points():
    """c2-m1-c1 Cor. 5.1: a compact flow-forward-invariant set with a gap floor and non-empty
    interior has an open set of non-wandering points (Liouville + Poincare + Baire).  This is
    what the neighbourhood branch reduces to."""
    return sorry("c2-m1-c1 Cor 5.1; Liouville + recurrence + Baire")


@theorem
def S4_a_compact_forward_invariant_K_star_exists_iff_the_start_is_bounded():
    """positive-02 Theorem E: the exact compact invariant object of the lemma exists exactly
    when the orbit is bounded.  So OS1's margin clause is M1; the band and the topology are the
    only extra content."""
    return sorry("positive-02 Theorem E; hand join J3")


@theorem
def S5_the_isosceles_family_has_the_in_band_margin():
    """c1-b4 Theorem A (quoted via CORE-c1 and positive-10): for kappa = varpi^2 |E| > 1/4 the
    spatial isosceles family has u >= |E| - 1/(4 varpi^2) > 0 for all time.  It is the
    in-band witness (Theta = 0); it is an H-domain result, not an outside-band one."""
    return sorry("c1-b4 Theorem A; isosceles in-band margin; H domain")


@theorem
def S6_the_band_identity_and_the_four_polar_subsystems():
    """c2-m1-c2 (J4): Z_delta = {Theta <= delta^2} is the polar band of notes 183/184, and the
    four 2D symmetric subsystems (collinear, planar isosceles, Sitnikov-type, pair-axis
    isosceles) all have Theta = 0."""
    return sorry("c2-m1-c2 sections 4-6; band identity J4 of notes 183/184")


@theorem
def S7_the_osculating_turn_datum_is_realisable():
    """The osculating map from section states onto the turn datum (inner pair, outer normal,
    total energy) is a local diffeomorphism onto an open set, so the exact rational data of
    T-A2..T-A5 occur at section states.  Standard osculating-element theory; a hand join."""
    return sorry("osculating elements are a local diffeo; realisability of the datum")


@theorem
def S8_GMPS_real_oscillatory_orbits_outside_the_band_have_no_margin():
    """GMPS (arXiv:2207.14351) as quoted by CORE-c2-m1 / c1-c1: real planar fixed-pair OS+
    orbits outside the band have liminf u_n = 0, so no compact K* carries them; the negative
    side for real starts.  U and LS proofs unread."""
    return sorry("GMPS Theorem 1.3/1.4 statements; U and LS unread; quoted")


# Prints:
#
#     band-margin orthogonality: 4 sign pairs realised with exact non-degenerate rational data
#     osculating witness: e_in^2 = 1/4 Theta = 3/4 (out of band); perpendicular-normal in-band
#     witness: e_in^2 = 1/4, cos^2 i = 0, Theta = 0; radial e_in = 1 is the boundary locus
#     neighbourhood reading = Cert -> c2-m1-c1 (open non-wandering set); finite models ok
#     four-way split; the only survivor is the crossing codim-1 barrier (positive-06 A6)
#     correction: a 2-dim torus index gives dim 4 = dim L (interior), not non-separating
#     launch section: R' > 0 transversal (no R'' condition); the turn section needs R'' != 0
#
@main
def show():
    print("band-margin orthogonality: 4 sign pairs realised (out/in band, margin/none)")
    print(
        "osculating witness: e_in^2 =",
        Q(1, 4),
        "Theta =",
        (1 - Q(1, 4)) * Q(1),
        "(out of band); perpendicular-normal in-band witness:",
        "e_in^2 =",
        Q(1, 4),
        "cos^2 i = 0 Theta = 0; radial e_in = 1 is the boundary locus",
    )
    print("neighbourhood reading = Cert -> c2-m1-c1 (open non-wandering set); finite models ok")
    print("four-way split; the only survivor is the crossing codim-1 barrier (positive-06 A6)")
    print(
        "correction: a 2-dim torus index gives dim",
        2 + 2,
        "= dim L (interior), not the non-separating branch",
    )
    print("launch section: R' > 0 transversal (no R'' condition); turn section needs R'' != 0")
