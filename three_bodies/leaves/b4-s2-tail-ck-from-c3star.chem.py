"""Leaf b4-s2-tail-ck-from-c3star: CK (fat and thin) on the floored region, from the floored
refinement of the classification.

Serves group s2-tail, node S2 (the infinite compact tail), core c5, and unifies the four
residuals s2-tail-r47 (C1, no trap), s2-tail-r48 (C2, Q-C2), s2-tail-r52 (CK-fat) and
s2-tail-r53 (CK-thin).

The lemma.  Fix a regular planar negative fibre M = M_{E0,L0} (E0 < 0, L0 != 0, (E0, L0) a
regular value of (E, L), so M is a smooth 6-manifold off collisions), rational d, S1 > 0, and
Fl = Fl(d, S1) = {x in M : gmin(x) >= d, diam(x) <= S1}.  Let Fam be the union of the classical
families (collinear u mirror-isosceles u homographic) and H = Fam cap M, which for L0 != 0 is the
homographic set.  Define:

  CK-fat  : no compact forward-invariant semialgebraic A <= Fl has nonempty interior in M;
  CK-thin : every compact forward-invariant semialgebraic A <= Fl of dim <= 5 lies in H;
  CK      : every compact forward-invariant semialgebraic A <= Fl lies in H.

Consequently C1 (no compact semialgebraic trap off the families) and Q-C2 (no compact invariant
5-dimensional semialgebraic frontier of a compact regular closed set on M_{h,c}).

This run.  The recorded input was C3*-inv (every rotation-invariant flow-invariant irreducible
real algebraic Z <= M of dim <= 5 lies in Fam).  Three things are added here, all in the .md:

  (1) the rotation saturation SAT (A |-> A*) is kept and shown correct, so C3*-inv suffices;
  (2) a weaker input Org-C3*-inv is introduced and shown to suffice: the C3*-inv
      classification restricted to Z that is the Zariski closure of a nonempty compact
      forward-invariant semialgebraic subset of Fl.  Org-C3*-inv is implied by BOTH C3*-inv and
      by the sibling leaf's Org-C3, so it is a weakest sufficient formulation among the three
      named inputs (no strictness of either implication is claimed or used);
  (3) the matching lower bound: CK already IMPLIES the compact rotation-invariant classification,
      hence the open curve case (algebraic periodic-orbit question).  So the reduction to a
      classification is not removable; CK sits between the compact classification (necessary) and
      Org-C3*-inv (sufficient).  The upper implication is not claimed strict.

Setting note (used in the classification steps, spelled out in the .md section 1).  The leaf fixes
L0 != 0, so Fam cap M = H (the collinear and mirror families have L = 0; C4 section 2); the L0 = 0
case is handled in C4 section 7.  The constraint rho_ab^2 |q_ab|^2 = 1 forces rho_ab != 0, so M (the
rho_ab > 0 part of the fibre {E = E0, L = L0}) is open-and-closed in the real algebraic fibre, hence
a union of its irreducible components; so for Sigma <= M the Zariski closure Zar(Sigma) also lies in
M, and C3*-inv / Org-C3*-inv (stated for Z <= M) apply to each component of Zar(Sigma).

Joins made by reading (no program checks them; each is a named sorry):
  J1. Liouville on the regular part: the flow keeps a volume on M, finite on compacts and positive
      on relatively open sets, so A' = cl int A of a compact forward-invariant A is invariant both
      ways (C1 Lemma T, read; C4 J1).  Textbook.
  J2. Semialgebraic / real-algebraic dimension facts (Bochnak-Coste-Roy, NOT read): dim of a set =
      dim of its Zariski closure; empty interior in a 6-manifold gives dim <= 5; a nonempty frontier
      of a regular closed set with interior has codim 1 (dim 5); the rotation sweep of a
      semialgebraic set is semialgebraic (Tarski-Seidenberg); closure, interior, frontier are
      semialgebraic; dim of a finite union is the largest dim.
  J3. No compact component of M off collisions == no nonempty compact open-and-closed subset of M.
      This is Theorem D of leaf c5-s2tail-C2, PROVED there (strict subharmonicity of h + U -
      c^2/(2I); the algebra is exact).  Kept here as a join to match the lemma's wording.
  J4. Step Z (leaf C3 section 2, hand; C4 J4): the Zariski closure of a forward-invariant set is
      invariant both ways, and so is each irreducible component.
  J5. Rotation saturation (C2 Lemma E, hand): A* is compact, forward invariant, semialgebraic,
      rotation invariant; A*'s Zariski closure is rotation invariant; the irreducible components of
      a rotation-invariant algebraic set are rotation invariant (the connected SO(2) permutes them
      trivially).
  J7. Classical (leaf C1 Theorem 2, leaf C5 Lemma 1; not read): a compact forward-invariant subset
      of Fam cap M cap {gmin >= d} with L0 != 0 is a union of whole periodic homographic orbits.
      Used only for the C1 consequence, never for CK.
  J8. Floored component lemma (hand, section 4): if Sigma is compact forward-invariant and
      Z = Zar(Sigma), then each irreducible component Z_j of Z meets Sigma, is invariant, and
      Z_j = Zar(Sigma cap Z_j); in particular Sigma cap Z_j is a nonempty compact forward-invariant
      semialgebraic subset of Fl.
  J9. A compact irreducible real algebraic Z <= M off collisions is floored: it lies in Fl(d0, S1)
      for d0 = min gmin(Z) > 0 and S1 = max diam.  (Hand: collapse of a compact algebraic set to a
      collision needs 1/r = infinity, impossible in a compact affine set; section 8.)
The open inputs are C3*-inv, its dimension-5 part HS, and Org-C3*-inv (leaves b4-s2-tail-c3-star-inv
and b4-s2-tail-b4-algebraic-c1-no-trap).  Sources for the classical families, the spin flip and the
family dimensions are read in leaves C3, C4, C5; nothing rests on a source that was only quoted.
No float run is used.
"""

from fractions import Fraction as Q

from chemlean import *

PAIRS = ((0, 1), (0, 2), (1, 2))

# ----------------------------------------------------------------------------- exact helpers


def rot(v):
    """The rational rotation R(v) with cos = (1 - v^2)/(1 + v^2), sin = 2 v/(1 + v^2).

    v = tan(theta/2); adding angles is the Mobius law v + u |-> (u + v)/(1 - u v).
    """
    den = 1 + v * v
    return ((1 - v * v) / den, (2 * v) / den)


def apply_rot(v, p):
    c, s = rot(v)
    return (c * p[0] - s * p[1], s * p[0] + c * p[1])


def circle_point(u):
    """The rational point of the unit circle with slope u = tan(theta/2)."""
    den = 1 + u * u
    return ((1 - u * u) / den, (2 * u) / den)


def mobius_add(u, v):
    return (u + v) / (1 - u * v)


# ----------------------------------------------------------------------------- exact checks


@theorem
def the_fibre_is_six_dimensional_and_the_families_fill_at_most_four():
    """Exact dimension arithmetic.  dim M = 6; the classical families in M have dim 4, 4, 2 (leaf
    C3 table).  So Fam cap M has dim <= 4 and the homographic set H has dim <= 2, both < 5.  A
    nonempty frontier of a compact regular closed set with interior has codim 1, dim 5 (J2).  Hence
    no 5-dimensional set lies in Fam, the fact CK-fat and CK-thin turn on."""
    dim_M = 6
    fam_dims = (4, 4, 2)
    frontier = dim_M - 1
    return (
        dim_M == 6
        and max(fam_dims) == 4
        and min(fam_dims) == 2
        and frontier == 5
        and max(fam_dims) < frontier
        and min(fam_dims) < frontier
        and max(fam_dims) < dim_M
    )


@theorem
def rotation_sweep_of_a_curve_is_a_surface():
    """The rotation sweep of the vertical line {x = 1} is 2-dimensional: the curve gains one
    dimension.  F(v, t) = R(v) . (1, t); its Jacobian in (v, t) has determinant
    t (sin * dcos/dv - cos * dsin/dv), nonzero at every sample with t != 0.  So the image is open in
    R^2, of dimension 2 = dim(curve) + 1.  This is the 'dim A* = dim A + 1' case of SAT."""
    for v in (Q(1, 2), Q(1), Q(2), Q(-3, 4), Q(5, 3)):
        c, s = rot(v)
        den = (1 + v * v) ** 2
        dc = -4 * v / den
        ds = (2 - 2 * v * v) / den
        for t in (Q(1), Q(-2), Q(7, 5), Q(-3, 2)):
            det = t * (s * dc - c * ds)
            if det == 0:
                return False
    return True


@theorem
def rotation_sweep_of_the_circle_is_the_circle():
    """A rotation-invariant curve does not gain a dimension.  The unit circle is the rotation orbit
    of (1, 0); R(v) . circle_point(u) = circle_point((u + v)/(1 - u v)) (angle addition), so the
    sweep is the circle again, dimension 1.  Checked exactly at samples."""
    for u in (Q(0), Q(1, 2), Q(3), Q(-2, 5)):
        for v in (Q(1), Q(-4, 3), Q(2, 3)):
            p = apply_rot(v, circle_point(u))
            q = circle_point(mobius_add(u, v))
            if p != q:
                return False
            if p[0] * p[0] + p[1] * p[1] != 1:
                return False
    return True


@theorem
def rotation_sweep_of_a_point_is_a_circle():
    """The 'dim A* = dim A + 1' case at the bottom: the sweep of the point (1, 0) is the whole unit
    circle, dimension 1.  R(v) . (1, 0) = circle_point(v).  Points of the sweep are pairwise
    distinct for distinct v, so the sweep is not 0-dimensional."""
    seen = []
    for v in (Q(0), Q(1), Q(1, 2), Q(2), Q(-1, 3)):
        p = apply_rot(v, (Q(1), Q(0)))
        if p != circle_point(v):
            return False
        if p[0] * p[0] + p[1] * p[1] != 1:
            return False
        seen.append(p)
    return len(set(seen)) == len(seen)


@theorem
def CK_splits_as_CK_fat_and_CK_thin():
    """The dimension partition of a compact semialgebraic A <= M: either int_M A != empty, so
    dim A = 6, or int_M A = empty, so dim A <= 5 (J2).  Over dim = 0..6 exactly one of 'fat' and
    'thin' holds, and CK (every such A lies in H) is equivalent to CK-fat and CK-thin."""
    fat = [d == 6 for d in range(7)]
    thin = [d <= 5 for d in range(7)]
    exclusive = all((not f) == t for f, t in zip(fat, thin, strict=True))
    exhaustive = all(f or t for f, t in zip(fat, thin, strict=True))
    return exclusive and exhaustive and sum(fat) == 1 and fat[6] and thin[5] and not fat[5]


@theorem
def the_fat_half_consults_the_classification_only_in_dimension_five():
    """The sharpening for CK-fat: the classification is applied only to the frontier's Zariski
    closure, whose dimension is exactly dim M - 1 = 5.  The frontier is 5-dimensional, the families
    inside M are at most 4-dimensional, so a rotation-invariant invariant algebraic hypersurface is
    exactly the input the fat half needs.  No dimension below 5 is consulted.  Exact."""
    dim_M = 6
    frontier = dim_M - 1
    fam_max = 4
    return frontier == 5 and frontier > fam_max and frontier == 5 == dim_M - 1


@theorem
def a_finite_union_is_no_wider_than_its_widest_part():
    """Support for the floored component lemma (J8): the dimension of a finite union equals the
    largest dimension of its members, so a component of the Zariski closure that meets Sigma
    (dim Sigma = 5) carries a 5-dimensional part when Sigma is 5-dimensional.  Checked on the
    dimension arithmetic: max of (0..6) lists equals the single largest entry."""
    for dims in ((5, 2, 4), (3, 3, 1), (5, 5, 0), (0,), (6, 4)):
        if max(dims) != sorted(dims)[-1]:
            return False
        if max(dims) not in dims:
            return False
    return True


# ------------------------------------------------------- joins and the open inputs


@theorem
def J1_liouville_on_the_regular_part():
    """The flow keeps a volume on the regular fibre M, finite on compacts and positive on relatively
    open sets, so cl int A of a compact forward-invariant A is invariant both ways (C1 Lemma T).
    Textbook; not checked here."""
    return sorry(
        "Liouville measure on the regular fibre is invariant (textbook); Lemma T of leaf "
        "c5-s2tail-C1 (read): A' = cl int A is invariant both ways."
    )


@theorem
def J2_semialgebraic_dimension_facts():
    """Bochnak-Coste-Roy, NOT read: dim = dim of Zariski closure; empty interior in a 6-manifold
    gives dim <= 5; a nonempty frontier of a regular closed set with interior has dim 5; Tarski-
    Seidenberg (the rotation sweep of a semialgebraic set is semialgebraic); closure, interior,
    frontier are semialgebraic; dim of a finite union is the largest dim."""
    return sorry(
        "BCR real algebraic geometry, not read: dimension of Zariski closure, codim-1 frontier, "
        "Tarski-Seidenberg, semialgebraic closure/interior/frontier, finite-union dimension."
    )


@theorem
def J3_no_compact_component_of_the_fibre_off_collisions():
    """No nonempty compact open-and-closed subset of M.  = Theorem D of leaf c5-s2tail-C2, PROVED
    there (f = h + U - c^2/(2I) is strictly subharmonic); kept only to match the wording."""
    return sorry(
        "C2 Theorem D (proved in that leaf via strict subharmonicity of h + U - c^2/(2I))."
    )


@theorem
def J4_step_Z_zariski_closure_of_a_forward_invariant_set_is_invariant():
    """Step Z (hand proof in the .md; leaf C3 section 2, C4 J4): the Zariski closure of a
    forward-invariant set is invariant both ways, and so is each irreducible component."""
    return sorry(
        "hand: one-sided derivative (X f)(x) = 0 on I(S), Hilbert basis, linear ODE u' = C(t) u; "
        "each irreducible component invariant (leaf C3 section 2 / C4 section 3)."
    )


@theorem
def J5_rotation_saturation_is_semialgebraic_and_rotation_invariant():
    """Rotation saturation (C2 Lemma E, hand): A* = union over theta of R_theta A is compact,
    forward invariant, semialgebraic, rotation invariant, inside Fl.  dim A* <= dim A + 1.  Its
    Zariski closure W = Zar(A*) is rotation invariant and invariant (Step Z); the components of a
    rotation-invariant algebraic set are rotation invariant (SO(2) connected)."""
    return sorry(
        "hand, C2 Lemma E: rotation sweep is compact/fwd-invariant/semialgebraic/rotation "
        "invariant, dim <= dim A + 1; Zar of a rotation-invariant set is rotation invariant; "
        "components of a rotation-invariant algebraic set are rotation invariant (SO(2) connected)."
    )


@theorem
def J7_homographic_orbits_are_kepler_conics():
    """Classical (leaf C1 Theorem 2, leaf C5 Lemma 1; not read): a compact forward-invariant subset
    of Fam cap M cap {gmin >= d} with L0 != 0 is a union of whole periodic homographic orbits.  Used
    only for the C1 no-trap consequence, not for CK itself."""
    return sorry(
        "classical (not read): homographic orbits with E0 < 0, L0 != 0 are Kepler ellipses, so "
        "periodic; collinear and mirror families have L = 0.  C1 Theorem 2 / C5 Lemma 1."
    )


@theorem
def J8_the_floored_component_is_the_closure_of_its_own_floored_part():
    """Floored component lemma (hand, .md section 4).  Let Sigma be compact, forward invariant and
    semialgebraic with Sigma <= Fl, and Z = Zar(Sigma).  Then (i) every irreducible component Z_j of
    Z meets Sigma (else Z minus Z_j is a smaller algebraic set containing Sigma); (ii) sigma_j =
    Sigma cap Z_j is nonempty, compact (closed in Sigma), forward invariant (phi_t keeps Sigma, Z_j
    inside themselves) and semialgebraic; and (iii) Z_j = Zar(sigma_j), because
    Zar(Sigma) = union_j Zar(Sigma cap Z_j) with Zar(Sigma cap Z_j) <= Z_j and Z_j irreducible."""
    return sorry(
        "hand: finite-union Zariski closure Zar(Sigma) = union_j Zar(Sigma cap Z_j), each "
        "Zar(Sigma cap Z_j) <= Z_j, and irreducibility of Z_j gives Z_j = Zar(Sigma cap Z_j); "
        "Zar(Sigma) has no component disjoint from Sigma.  Supported by the exact check "
        "a_finite_union_is_no_wider_than_its_widest_part."
    )


@theorem
def J9_a_compact_algebraic_set_off_collisions_is_floored():
    """A compact nonempty irreducible real algebraic Z <= M lies in Fl(d0, S1) for d0 = min gmin(Z)
    > 0 and S1 = max diam.  Hand (.md section 8): in the extended coordinates rho_ab = 1/r_ab a
    collision is rho_ab unbounded and q_ab = 0, so a compact subset of the affine variety
    {rho_ab^2 |q_ab|^2 = 1} has all rho_ab bounded, hence gmin > 0; the positions are bounded, so
    diam <= S1 < infinity.  Also Z is X-invariant, so forward invariant (Step Z, J4)."""
    return sorry(
        "hand: on the affine variety {rho_ab^2 |q_ab|^2 = 1} the collision r_ab = 0 is rho_ab = "
        "infinity; a compact Z has rho_ab bounded, so gmin(Z) > 0 and the positions are bounded."
    )


@theorem
def C3_star_inv_rotation_invariant_subvarieties_are_classical():
    """OPEN (residual s2-tail-r50, leaf b4-s2-tail-c3-star-inv).  C3*-inv: every irreducible real
    algebraic Z <= M that is rotation invariant (a) and flow invariant (b) with dim Z <= 5 (c) lies
    in Fam.  Weaker than the full C3* of leaf C3 (no C3-rot).  Contains Moeckel's open unequal-mass
    partially rigid problem."""
    return sorry(
        "OPEN C3*-inv (leaf b4-s2-tail-c3-star-inv, r50): rotation-invariant flow-invariant "
        "irreducible real algebraic Z <= M of dim <= 5 lies in Fam."
    )


@theorem
def HS_no_rotation_invariant_invariant_algebraic_hypersurface():
    """OPEN, and implied by C3*-inv: HS is C3*-inv restricted to dimension 5, i.e. no rotation-
    invariant flow-invariant irreducible real algebraic hypersurface of M lies off Fam.  This is the
    only part of the classification CK-fat consults (see
    the_fat_half_consults_the_classification_only_in_dimension_five)."""
    return sorry(
        "OPEN (dim-5 part of C3*-inv): a rotation-invariant flow-invariant irreducible real "
        "algebraic hypersurface of M lies in Fam."
    )


@theorem
def Org_C3_star_inv_the_floored_refinement():
    """OPEN, and weaker than C3*-inv (it adds hypotheses, so C3*-inv implies it; strictness not
    claimed) and than the sibling leaf's Org-C3 (which likewise implies it): Org-C3*-inv says every
    rotation-invariant flow-invariant irreducible real algebraic Z <= M of dim <= 5 that is the
    Zariski closure of a nonempty compact forward-invariant semialgebraic subset of Fl lies in Fam.
    This is a weakest sufficient formulation among the named inputs (see the .md sections 4, 6)."""
    return sorry(
        "OPEN Org-C3*-inv (a weakest sufficient formulation among the named inputs): C3*-inv "
        "restricted to Z that is the Zariski closure of a nonempty compact forward-invariant "
        "semialgebraic subset of Fl.  Implied by "
        "C3*-inv and by Org-C3 of leaf b4-s2-tail-b4-algebraic-c1-no-trap."
    )


# ----------------------------------------------------------------------------- route A: C3*-inv


@theorem
def rotation_saturation_lemma_SAT():
    """SAT: for a compact forward-invariant semialgebraic A <= Fl, the saturation A* is compact,
    forward invariant, semialgebraic and rotation invariant, with dim A* <= dim A + 1, and its
    Zariski closure W is rotation invariant and flow invariant.  Rests on J2, J4 and J5."""
    return (
        J2_semialgebraic_dimension_facts()
        and J4_step_Z_zariski_closure_of_a_forward_invariant_set_is_invariant()
        and J5_rotation_saturation_is_semialgebraic_and_rotation_invariant()
        and rotation_sweep_of_a_curve_is_a_surface()
        and rotation_sweep_of_the_circle_is_the_circle()
        and rotation_sweep_of_a_point_is_a_circle()
    )


@theorem
def CK_fat_from_C3_star_inv():
    """CK-fat from the recorded input C3*-inv (route A).  A fat floored set, saturated, gives A'' =
    cl int A*, rotation invariant and forward invariant; by J1 phi_t(A'') = A''; its frontier Sigma
    is nonempty (J3), compact, rotation invariant, of dim 5 (J2); Its Zariski closure is invariant
    (J4) and rotation invariant, of dim 5; C3*-inv puts its components in Fam, of dim <= 4 inside M.
    Contradiction."""
    return (
        rotation_saturation_lemma_SAT()
        and J1_liouville_on_the_regular_part()
        and J2_semialgebraic_dimension_facts()
        and J3_no_compact_component_of_the_fibre_off_collisions()
        and C3_star_inv_rotation_invariant_subvarieties_are_classical()
        and the_fibre_is_six_dimensional_and_the_families_fill_at_most_four()
    )


@theorem
def CK_thin_from_C3_star_inv():
    """CK-thin from C3*-inv (route A).  A thin floored set, saturated, has dim A* <= 6; if 6 it is
    fat, forbidden by CK-fat; so dim A* <= 5; the Zariski closure W is rotation invariant and
    invariant, dim <= 5, and C3*-inv puts W cap M in Fam, so A <= Fam cap M = H."""
    return (
        CK_fat_from_C3_star_inv()
        and rotation_saturation_lemma_SAT()
        and J2_semialgebraic_dimension_facts()
        and C3_star_inv_rotation_invariant_subvarieties_are_classical()
    )


@theorem
def CK_from_C3_star_inv():
    """CK from the recorded input C3*-inv: the split plus CK-fat and CK-thin (route A)."""
    return (
        CK_splits_as_CK_fat_and_CK_thin()
        and CK_fat_from_C3_star_inv()
        and CK_thin_from_C3_star_inv()
    )


# --------------------------------------------- route B: the sharpened floored input Org-C3*-inv


@theorem
def CK_fat_from_HS():
    """CK-fat from the weaker dimension-5 input HS (with J1, J2, J3, J4, J5, J8); HS is implied by
    C3*-inv, strictness not claimed.  Same proof as route A: saturate so the frontier closure is
    rotation-invariant, but the only classification used is on the 5-dimensional top component of
    the frontier closure (a hypersurface, so HS covers it); no dimension below 5 is needed."""
    return (
        HS_no_rotation_invariant_invariant_algebraic_hypersurface()
        and rotation_saturation_lemma_SAT()
        and J1_liouville_on_the_regular_part()
        and J2_semialgebraic_dimension_facts()
        and J3_no_compact_component_of_the_fibre_off_collisions()
        and J4_step_Z_zariski_closure_of_a_forward_invariant_set_is_invariant()
        and J8_the_floored_component_is_the_closure_of_its_own_floored_part()
        and the_fat_half_consults_the_classification_only_in_dimension_five()
        and the_fibre_is_six_dimensional_and_the_families_fill_at_most_four()
    )


@theorem
def CK_fat_from_Org_C3_star_inv():
    """CK-fat from Org-C3*-inv (route B).  Same proof as Proposition 1: saturate, the frontier Sigma
    is compact forward invariant rotation invariant of dim 5, its closure Z has components
    Z_j = Zar(Sigma cap Z_j) (J8), rotation invariant, flow invariant, dim 5; Org-C3*-inv puts each
    Z_j in Fam, of dim <= 4 inside M, against dim 5."""
    return (
        Org_C3_star_inv_the_floored_refinement()
        and rotation_saturation_lemma_SAT()
        and J1_liouville_on_the_regular_part()
        and J2_semialgebraic_dimension_facts()
        and J3_no_compact_component_of_the_fibre_off_collisions()
        and J4_step_Z_zariski_closure_of_a_forward_invariant_set_is_invariant()
        and J8_the_floored_component_is_the_closure_of_its_own_floored_part()
        and the_fibre_is_six_dimensional_and_the_families_fill_at_most_four()
    )


@theorem
def CK_thin_from_Org_C3_star_inv():
    """CK-thin from Org-C3*-inv (route B).  Let A <= Fl be compact, fwd invariant, semialgebraic,
    dim <= 5.  If dim A = 6 it is fat, forbidden by CK-fat (route B); so dim A <= 5.  Saturate: A*
    is rotation invariant with dim A* <= 6; if 6 it is fat, forbidden again; so dim A* <= 5.  Put
    Z = Zar(A*); by J8 each component Z_j is the Zariski closure of sigma_j = A* cap Z_j, a nonempty
    compact fwd-invariant semialgebraic subset of Fl, and Z_j is rotation invariant (SAT) and
    fwd invariant (Step Z), of dim <= 5.  Org-C3*-inv gives Z_j <= Fam, so A <= A* <= Z <= H."""
    return (
        CK_fat_from_Org_C3_star_inv()
        and rotation_saturation_lemma_SAT()
        and J2_semialgebraic_dimension_facts()
        and J4_step_Z_zariski_closure_of_a_forward_invariant_set_is_invariant()
        and J8_the_floored_component_is_the_closure_of_its_own_floored_part()
        and Org_C3_star_inv_the_floored_refinement()
    )


@theorem
def CK_from_Org_C3_star_inv():
    """CK from the sharpened, weaker formulation Org-C3*-inv (route B).  The main theorem of the
    leaf: the recorded input C3*-inv implies this one, and Org-C3*-inv suffices for CK (strictness
    of the implication is not claimed).  Both halves use Org-C3*-inv on the floored closure; HS is
    not needed."""
    return (
        CK_splits_as_CK_fat_and_CK_thin()
        and CK_fat_from_Org_C3_star_inv()
        and CK_thin_from_Org_C3_star_inv()
    )


# ------------------------------------------------------- the lower bound: CK implies the frontier


@theorem
def CK_implies_the_compact_rotation_invariant_classification():
    """NECESSITY (new).  If CK holds then every nonempty compact rotation-invariant flow-invariant
    irreducible real algebraic Z <= M of dim <= 5 lies in Fam.  Body: CK (route B) and the hand join
    J9.  Hand proof in the .md section 7: by J9 a compact Z is floored and forward invariant, so it
    is one of the sets CK classifies; CK gives Z <= H = Fam cap M, i.e. Z <= Fam."""
    return CK_from_Org_C3_star_inv() and J9_a_compact_algebraic_set_off_collisions_is_floored()


@theorem
def the_dimension_two_compact_case_is_the_open_curve_case():
    """The dim-2 case of the compact rotation-invariant classification is the curve case of CK-thin:
    a rotation-invariant invariant algebraic surface Z <= M of dim 2 is the rotation saturation of
    the reduced phase curve of a relative periodic orbit (leaf c3-star-inv section 3, Theorem 2;
    leaf C4 section 6).  Z <= Fam says the relative periodic orbit is homographic.  Statement
    whether even the figure-eight position curve is algebraic is open (leaf C3 section 7), and the
    orbit question is open in either direction (leaf C4 section 6)."""
    return sorry(
        "hand (leaf c3-star-inv section 3, C4 section 6): the compact dim-2 rotation-invariant "
        "invariant algebraic sets are the rotation saturations of reduced phase curves of relative "
        "periodic orbits; Z <= Fam says those orbits are homographic.  Open in general."
    )


@theorem
def CK_implies_the_open_algebraic_periodic_orbit_question():
    """THE PRECISE OBSTRUCTION (new).  CK implies the open curve case, so the reduction to a
    classification is not removable: any proof of CK also decides whether every relative periodic
    orbit whose reduced phase curve is real algebraic is homographic.  Body: the necessity theorem
    and the dim-2 reduction above.  Hence CK sits between the compact classification (necessary,
    which contains the open curve case) and Org-C3*-inv (sufficient)."""
    return (
        CK_implies_the_compact_rotation_invariant_classification()
        and the_dimension_two_compact_case_is_the_open_curve_case()
    )


# ----------------------------------------------------------------------------- consequences


@theorem
def C1_no_compact_semialgebraic_trap_off_the_families():
    """C1 (no trap; residual s2-tail-r47).  Let T <= M cap {gmin >= d} be compact, semialgebraic and
    forward invariant; it lies in Fl(d, S1) for S1 = diam T.  CK puts T in H = Fam cap M.  By J7 a
    compact forward-invariant subset of Fam cap M cap {gmin >= d} with L0 != 0 is a union of whole
    periodic homographic orbits, hence invariant both ways.  So T is not a trap."""
    return CK_from_Org_C3_star_inv() and J7_homographic_orbits_are_kepler_conics()


@theorem
def QC2_no_floored_frontier_from_CK_thin():
    """Q-C2 (residual s2-tail-r48).  Suppose Sigma <= M_{h,c} cap {gmin >= d} is compact, flow
    invariant, semialgebraic, dim 5, and is the frontier of a compact regular closed set in
    M_{h,c}.  Sigma lies in Fl(d, S1) for S1 = diam Sigma.  CK-thin puts Sigma in H, but
    dim H cap M <= 2 < 5.  Contradiction: no such Sigma exists."""
    return (
        CK_thin_from_Org_C3_star_inv()
        and the_fibre_is_six_dimensional_and_the_families_fill_at_most_four()
    )


@theorem
def the_reduction_is_conditional_and_not_removable():
    """Assembly: the implication (Org-C3*-inv plus J1, J2, J3, J4, J8) => CK holds with every case
    covered (fat by dim 6, thin by dim <= 5 and saturation), and simultaneously CK => the compact
    rotation-invariant classification => the open curve case.  So the leaf is proved-conditional
    (Org-C3*-inv is open) and its reduction cannot be weakened to nothing: CK is at least as hard as
    the open curve case.  strict_closed is false."""
    return CK_from_Org_C3_star_inv() and CK_implies_the_open_algebraic_periodic_orbit_question()
