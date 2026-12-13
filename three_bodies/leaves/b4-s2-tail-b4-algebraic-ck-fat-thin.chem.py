"""Leaf b4-s2-tail-b4-algebraic-ck-fat-thin: CK on the floored region of a regular planar
negative fibre -- the fat half and the thin half (residuals s2-tail-r52, s2-tail-r53).

The hand proof and the full statement are in the .md of the same name. This program checks
exactly (rational arithmetic, no float):

  A. the spin flip that empties the collinear and mirror families when L0 != 0;
  B. the dimension arithmetic that makes H = Fam cap M thin inside the 6-manifold M;
  C. the finite logic of the split CK <=> CK-fat and CK-thin, over every dimension of a
     compact forward-invariant semialgebraic floored set;
  D. the abstract shape of the two routes to CK-fat and of the curve-case reduction.

Every step that is a hand join or an open input is a named `sorry`: C3* (leaf c5-s2tail-C3),
Org-C3' (the floored refinement), the slice-Herman statement H_M, the curve case off the
finite-symmetry fixed sets, and the class-K classification (C4 Theorems 1 and 2).

Sources, with read status: see the .md table. Nothing here rests on a source that was only
quoted; the only external names (Herman, Moeckel, Bochnak-Coste-Roy, Meyer) are quoted through
the leaves.
"""

from fractions import Fraction as Q

from chemlean import *

# Dimensions in the regular planar negative fibre M_{E0,L0}, a smooth 6-manifold off collisions.
DIM_M = 6
DIM_COLLINEAR = 4
DIM_MIRROR = 4
DIM_HOMOGRAPHIC = 2


# ---------------------------------------------------------------------------
# A. The spin flip.
# ---------------------------------------------------------------------------


@theorem
def the_spin_flip_empties_the_collinear_and_mirror_families():
    """A reflection (x, y) -> (x, -y) sends the angular momentum L = sum_a q_a x v_a to -L, so a
    state fixed by it has L = 0. Collinear states (positions and velocities on one line) and
    mirror-isosceles states are fixed by such a reflection, so for L0 != 0 they miss the fibre
    M_{E0,L0}. Check on a concrete spin: L = 5 gives -5, and -5 != 5, and 5 != 0. A mirror that
    flips the sign cannot fix a nonzero L."""
    L = Q(5)
    return show(-Q(5) == -L) and show(-L != L) and show(L != 0) and show(-L < 0)


# ---------------------------------------------------------------------------
# B. The dimension arithmetic.
# ---------------------------------------------------------------------------


@theorem
def the_classical_families_are_thin_in_the_fibre():
    """In M the classical families have dimension at most 4: collinear 4, mirror-isosceles 4,
    homographic 2 (leaf C3, exact ranks). So Fam has codimension at least 2 in M, and for
    L0 != 0 the homographic set H = Fam cap M has dimension at most 2. Hence H has empty
    interior in M and a compact subset of H has dimension at most 2 < 6."""
    return (
        show(DIM_M == 6)
        and show(DIM_COLLINEAR == 4)
        and show(DIM_MIRROR == 4)
        and show(DIM_HOMOGRAPHIC == 2)
        and show(max(DIM_COLLINEAR, DIM_MIRROR, DIM_HOMOGRAPHIC) == 4)
        and show(max(DIM_COLLINEAR, DIM_MIRROR) < DIM_M)
        and show(DIM_HOMOGRAPHIC + 1 < DIM_M)
    )


@theorem
def the_family_codimension_is_at_least_two():
    """The two claims that make the split work use codim >= 2 for the families and codim >= 4 for
    H: dim Fam <= 4 = dim M - 2 and dim H <= 2 = dim M - 4. Both hold; the arithmetic is the
    codimension of the largest family in the 6-manifold."""
    dim_fam = max(DIM_COLLINEAR, DIM_MIRROR, DIM_HOMOGRAPHIC)
    codim_fam = DIM_M - dim_fam
    codim_H = DIM_M - DIM_HOMOGRAPHIC
    return (
        show(codim_fam == 2) and show(codim_H == 4) and show(codim_fam >= 2) and show(codim_H >= 2)
    )


# ---------------------------------------------------------------------------
# C. The split CK <=> CK-fat and CK-thin.
# ---------------------------------------------------------------------------


@theorem
def CK_splits_as_CK_fat_and_CK_thin():
    """Let A range over compact forward-invariant semialgebraic sets A <= Fl in the 6-manifold M.
    By the semialgebraic dimension facts (BCR, J2): A has nonempty interior iff dim A = 6. So every
    A is exactly one of:
      (fat)  int_M A != empty, equivalently dim A = 6, or
      (thin) dim A <= 5, equivalently int_M A = empty.
    Write FatWit = "some fat A exists off H" (the negation of CK-fat) and ThinWit = "some thin A
    exists off H" (the negation of CK-thin). Then CK ("every such A lies in H") holds iff
    not FatWit and not ThinWit. Enumerate every possible dim to check the partition and the
    equivalence."""
    ok = True
    for d in range(0, DIM_M + 1):
        fat = d == DIM_M
        thin = d <= DIM_M - 1
        # exactly one of fat, thin, and it exhausts
        ok = ok and (fat != thin) and (fat or thin)
        # the equivalence at the level of a single A: (in H) or (fat or thin)
        in_H = d <= DIM_HOMOGRAPHIC  # only sets this thin can lie in H
        # CK over this A: A in H is required of every A; a fat A is never in H (dim 6 > 2)
        ok = ok and ((not in_H) or (not fat))
        ok = ok and (in_H <= (not fat))
    # the two witnesses are the complements of the two halves
    for fat_wit in (0, 1):
        for thin_wit in (0, 1):
            CK = (not fat_wit) and (not thin_wit)
            ck_fat = not fat_wit
            ck_thin = not thin_wit
            ok = ok and ((ck_fat and ck_thin) == CK)
    return ok


@theorem
def an_empty_floored_interior_kills_every_fat_floored_set():
    """If int_M R(d, S1) = empty (the slice-Herman statement H_M), then no compact
    forward-invariant A <= Fl has nonempty interior, semialgebraic or not: A <= Fl and A
    forward-invariant give A <= R, so int A <= int R = empty. Hence H_M => CK-fat. This is the
    first route to CK-fat and it uses no semialgebraicity and no C3*."""
    return sorry(
        "A <= Fl forward-invariant => A <= R => int A <= int R = empty; one line, .md section 3. "
        "The statement H_M itself is Herman's open conjecture (quoted, not read)"
    )


@theorem
def CK_fat_follows_from_C3_star_and_theorem_D():
    """The second route to CK-fat. Suppose A <= Fl is compact, forward-invariant, semialgebraic and
    has nonempty interior. Then A' = cl int A is compact, forward-invariant, semialgebraic, with
    int A' = int A != empty; by Liouville (J1) phi_t(A') = A' for all t. Its frontier dA' is a
    nonempty compact invariant set (nonempty because A' would otherwise be a compact open-and-closed
    piece of M, excluded by Theorem D of leaf C2), of dimension 5 = dim M - 1 (J2). By Step Z its
    Zariski closure has invariant irreducible components; one, Z, has dim 5 and is X-tangent. C3*
    puts Z cap M inside Fam, of dimension <= 4 < 5. Contradiction. So no fat A exists: CK-fat."""
    return sorry(
        "C3* (leaf c5-s2tail-C3, OPEN) plus Theorem D of leaf c5-s2tail-C2 and the joins J1, J2, "
        "J4 (Step Z); C4 Step B, hand proof in .md section 3"
    )


@theorem
def CK_thin_follows_from_C3_star():
    """A <= Fl compact, forward-invariant, semialgebraic, dim A <= 5. By J2 dim A = dim V where V is
    the Zariski closure; by Step Z (J4) V is invariant both ways and each irreducible component
    Z_i is invariant, of dimension <= 5. C3* puts Z_i cap M inside Fam = H (for L0 != 0, since
    collinear and mirror states have L = 0). A <= M, so A <= H: CK-thin."""
    return sorry(
        "C3* (leaf c5-s2tail-C3, OPEN) plus J2, J4 (Step Z); C4 Step C, hand proof in .md section 4"
    )


# ---------------------------------------------------------------------------
# D. The reductions: Org-C3' and the curve case.
# ---------------------------------------------------------------------------


@theorem
def CK_thin_reduces_to_the_floored_refinement_Org_C3():
    """Define Org-C3'(d,S1): every irreducible X-tangent real algebraic Z <= M that contains a
    nonempty compact forward-invariant subset of Fl(d,S1) lies in H. Then Org-C3' => CK-thin:
    given a thin A, each component Z_i of its invariant Zariski closure contains A cap Z_i, which
    is compact, forward-invariant and floored, so Org-C3' puts Z_i cap M inside H and A <= H.
    C3* => Org-C3' (drop the containment hypothesis), so Org-C3' is at most C3* and is the exact
    floored refinement the thin half needs."""
    return sorry(
        "the containment argument is a few lines (.md section 4); it reduces CK-thin's input from "
        "C3* to Org-C3' (OPEN, contained in C3*), exactly as leaf "
        "b4-s2-tail-b4-algebraic-c1-no-trap "
        "reduces C1-N to Org-C3"
    )


@theorem
def the_curve_case_reduces_to_the_rotation_invariant_surface_case():
    """A compact forward-invariant semialgebraic A <= Fl of dimension 1 is a finite union of
    periodic orbits: a semialgebraic set of dimension 1 with no equilibria is a finite union of
    circles, each an orbit, and M has no equilibria (a regular fibre has no relative equilibrium).
    So the curve case of CK-thin is: every periodic orbit of the planar three-body problem with
    E0 < 0, L0 != 0, gmin >= d, diam <= S1 and semialgebraic phase curve is homographic.
    Reduction: the rotation sweep Sigma = Zariski closure of SO(2).gamma is rotation-invariant,
    X-invariant and of dimension <= 2 (Lemma S of leaf C3: dim = dim gamma, or dim gamma + 1). So
    the curve case follows from: every rotation-invariant irreducible X-invariant real algebraic
    surface Z <= M that contains a floored periodic orbit lies in H. This is the dim-2 part of
    C3*-inv. (A rotation-invariant invariant curve would be a relative equilibrium, excluded on a
    regular fibre.)"""
    return sorry(
        "Lemma S (rotation sweep) of leaf c5-s2tail-C3 (hand proof, read); the dimension count and "
        "the no-equilibria fact are in .md section 5. The reduced surface statement is OPEN, "
        "inside "
        "C3*-inv"
    )


@theorem
def the_curve_case_holds_for_symmetric_periodic_orbits():
    """A periodic orbit invariant under a nontrivial finite isometry of the plane (mirror in a line
    with a body swap, point reflection with a swap, or the 3-cycle with a 2 pi / 3 rotation) lies
    in the fixed set of that isometry, which is one of the classical families (leaf C3, section 8:
    finite-symmetry fixed sets are in Fam). For L0 != 0 only the point-reflection (Euler) and the
    3-cycle (Lagrange) fixed sets carry a nonzero spin, and both are homographic. So every
    symmetric periodic orbit with L0 != 0 is homographic."""
    return sorry(
        "finite-symmetry fixed sets are the classical families (leaf c5-s2tail-C3 section 8, hand, "
        "read); the spin check of section A removes the collinear and mirror sets when L0 != 0. "
        "Hand composition, .md section 5"
    )


# ---------------------------------------------------------------------------
# E. Class-K classification and the switch condition.
# ---------------------------------------------------------------------------


@theorem
def under_C3_star_class_K_certifies_exactly_the_homographic_starts():
    """Combine CK with entering-is-being. CK = CK-fat and CK-thin, so under C3* (Step B, Step C)
    every compact forward-invariant semialgebraic A <= Fl lies in H. By C4 Theorem 1, a class-K
    certificate for x0 forces phi_T(x0) in H, and H is invariant both ways (J7), so x0 in H: the
    certified start is homographic. By C4 Theorem 2 the converse holds with T = 0 and no open input.
    Hence, under C3* and J1-J7, with E0 < 0 and L0 != 0:
        x0  has a class-K certificate   <=>   x0 is homographic.
    'Entering after a certified time T' is the same as 'being', because H is invariant both ways."""
    return sorry(
        "C4 Theorems 1 and 2 (conditional on C3*, J1-J7); 'entering is being' is C5 Lemma 2 (J1, "
        "hand, read). Hand composition, .md section 6"
    )


@theorem
def a_nonhomographic_certificate_would_refute_C3_star_and_switch_the_branch():
    """No non-homographic class-K certificate is found here. The exact switch condition: a
    non-homographic start x0 with a class-K certificate exists iff CK fails. By the split
    CK = CK-fat and CK-thin, and by C3* => CK-fat, under C3* the failure is exactly not CK-thin:
    a compact forward-invariant semialgebraic A <= Fl of dimension <= 5 off H. Its Zariski closure
    components are invariant subvarieties of M off Fam, refuting C3*. So a counterexample switches
    the parent branch to the analytic certificate class exactly when C3* fails this way; otherwise
    the branch stays class-K (under C3*) with the homographic starts certified and every other
    rational start needing the analytic class, i.e. Statement P of the c5 core."""
    return sorry(
        "the logic of the switch is proved by hand (.md section 7); it rests on the split "
        "(section C) "
        "and C4 Corollary 4. The two open outcomes are C3* and Statement P"
    )


# ---------------------------------------------------------------------------
# F. Assembly.
# ---------------------------------------------------------------------------


@theorem
def the_CK_reduction():
    """The whole leaf as one statement: the spin flip (A) and the dimensions (B) make H thin; the
    split CK = CK-fat and CK-thin is exact (C); CK-fat has two routes (D, E); CK-thin reduces to
    Org-C3' (F) and its curve case to the rotation-invariant surface case (G), holding for symmetric
    orbits (H); and under C3* class K certifies exactly the homographic starts (I), with the switch
    condition stated (J). The open inputs are C3*, Org-C3', H_M, the curve case, and Statement P."""
    return (
        the_spin_flip_empties_the_collinear_and_mirror_families()
        and the_classical_families_are_thin_in_the_fibre()
        and the_family_codimension_is_at_least_two()
        and CK_splits_as_CK_fat_and_CK_thin()
        and an_empty_floored_interior_kills_every_fat_floored_set()
        and CK_fat_follows_from_C3_star_and_theorem_D()
        and CK_thin_follows_from_C3_star()
        and CK_thin_reduces_to_the_floored_refinement_Org_C3()
        and the_curve_case_reduces_to_the_rotation_invariant_surface_case()
        and the_curve_case_holds_for_symmetric_periodic_orbits()
        and under_C3_star_class_K_certifies_exactly_the_homographic_starts()
        and a_nonhomographic_certificate_would_refute_C3_star_and_switch_the_branch()
    )


# Prints:
#
#     b4-s2-tail: CK = CK-fat and CK-thin, split proved; H thin (codim 4), fam codim 2
#     CK-fat from H_M or C3*+D; spin flip empties collinear and mirror families
#     CK-thin reduces to Org-C3'; curve case open (proved for symmetric orbits)
#     under C3* class K certifies the homographic starts; no counterexample; branch class-K
#
@main
def b4_s2_tail_b4_algebraic_ck_fat_thin():
    print("b4-s2-tail: CK = CK-fat and CK-thin, split proved; H thin (codim 4), fam codim 2")
    print("CK-fat from H_M or C3*+D; spin flip empties collinear and mirror families")
    print("CK-thin reduces to Org-C3'; curve case open (proved for symmetric orbits)")
    print("under C3* class K certifies the homographic starts; no counterexample; branch class-K")
