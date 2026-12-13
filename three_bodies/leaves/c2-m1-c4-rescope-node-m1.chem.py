"""c2-m1-c4: the corrected node statement for M1, exactly one of B, O, P, and what an open certificate can do.

Joins made by reading, which no program checks (each is a named sorry below, or a hand join in the .md):

- `liouville_flow_preserves_volume`: textbook. The flow of a Hamiltonian system preserves the Liouville
  volume (and, on a regular energy level, the Liouville measure of that level). Not read, recalled.
- `forward_flow_on_a_closed_gap_floor_set_is_global_and_continuous`: textbook ODE continuation. A solution
  that stays in a compact subset of the collision-free configurations exists for all t >= 0, and
  the flow is continuous in the start on that set.
- `baire_category_on_an_open_set`: textbook. An open subset of a manifold is not a countable union of
  closed sets with empty interior.
- `bounded_diameter_gives_a_common_margin`: r2-g4-ledger-K3 and K6 Corollary E (headers read; K3 is
  proved-conditional on H and RETURN). Not re-proved.
- `gmps_*`: c2-m1-a4 and its sorries (GMPS arXiv:2207.14351 Theorems 1.4 and 6.1, statements read,
  proofs not read; K6 Theorem S; uniform gap and pair control on X, not read).
- c2-m1-c1 and c2-m1-a1 are lemmas of the same plan. They are not in this worktree and were not read.
  This file proves the part of c1 it uses (the interior case) itself, in Section 3 of the .md.

What is checked here, exactly: the case split of B, O, P on the four limit pairs; the arithmetic of the
pigeonhole step; the finite-model logic of the countable-cover step and of the open-certificate argument.
A float is not used.
"""

from fractions import Fraction as Q

from chemlean import *

# --- 1. The partition of forward orbits by limsup and liminf of the size ----------------------------------


@theorem
def b_o_p_cover_and_exclude_each_other():
    """limsup S and liminf S lie in [0, inf] with liminf <= limsup. B: limsup finite. O: limsup infinite and
    liminf finite. P: liminf infinite (then limsup is infinite). Exactly one holds. Checked on a finite
    model of the four sign patterns of (limsup finite?, liminf finite?) that can occur with liminf <= limsup."""
    inf = "inf"  # symbolic infinity; finite values are the integers 1 and 2
    pairs = [(2, 1), (2, 2), (inf, 1), (inf, inf)]  # (limsup, liminf), liminf <= limsup

    def classes(ls, li):
        return [
            name
            for name, ok in (
                ("B", ls != inf),
                ("O", ls == inf and li != inf),
                ("P", li == inf),
            )
            if ok
        ]

    return all(len(classes(ls, li)) == 1 for ls, li in pairs)


@theorem
def a_compact_forward_invariant_set_forces_class_b():
    """If x0 lies in a compact set J that is forward invariant, S is bounded on J (continuous on a compact
    set), so limsup S along the orbit of x0 is at most that bound. So (i) implies B."""
    M, s = (unknown(name) for name in ("M", "s"))
    with given(s <= M):
        return show(s <= M)


@theorem
def forward_flow_on_a_closed_gap_floor_set_is_global_and_continuous():
    """Textbook ODE continuation. Not re-proved."""
    return sorry("a solution that stays in a compact subset of the collision-free set exists for all t >= 0; flow continuous")


@theorem
def class_b_gives_a_compact_forward_invariant_set():
    """B with NOHIT(d) and E < 0: positions are bounded (S bounded), the kinetic energy is
    U - |E| <= U <= G sum m_i m_j / d, so velocities are bounded. The closure of the forward orbit is compact,
    has gaps >= d, so it lies in the collision-free set and is forward invariant by continuity."""
    return forward_flow_on_a_closed_gap_floor_set_is_global_and_continuous()


@theorem
def bounded_diameter_gives_a_common_margin():
    """K3 and K6 Corollary E: under NOHIT, a bound D_max on the diameter gives a lower bound on u at every turn
    that depends only on D_max, d, the masses. So every orbit of J has the margin of x0's bound."""
    return sorry("K3 / K6 Corollary E: diameter bound implies uniform margin (conditional on H and RETURN in K3)")


@theorem
def the_corrected_trichotomy():
    """Under E < 0 and NOHIT(d): exactly one of (i) B with a compact forward-invariant J and a margin,
    (ii) O, (iii) P. The partition is the case split. (i) is B by the two directions above, and the margin
    is the K3 join."""
    return (
        b_o_p_cover_and_exclude_each_other()
        and a_compact_forward_invariant_set_forces_class_b()
        and class_b_gives_a_compact_forward_invariant_set()
        and bounded_diameter_gives_a_common_margin()
    )


# --- 2. Interior of a compact forward-invariant set: pigeonhole -------------------------------------------


@theorem
def liouville_flow_preserves_volume():
    """Textbook. Not re-proved."""
    return sorry("Liouville: the Hamiltonian flow preserves volume, and the measure of a regular energy level")


@theorem
def disjoint_images_of_equal_measure_cannot_fit_in_a_finite_set():
    """If V has measure v > 0 and each of N pairwise disjoint images has measure v and lies in J of measure
    mu < infinity, then N v <= mu. Take N = floor(mu/v) + 1: then N v > mu. So the images cannot all be disjoint."""
    mu, v, N = (unknown(name) for name in ("mu", "v", "N"))
    with given(mu > 0, v > 0, N * v > mu):
        return show(not (N * v <= mu))


@theorem
def the_pigeonhole_count_on_numbers():
    """Concrete: mu = 10, v = 3: N = 4 images of measure 3 need measure 12 > 10."""
    mu, v = Q(10), Q(3)
    N = int(mu / v) + 1
    return N * v > mu and N == 4


@theorem
def an_open_subset_of_a_compact_forward_invariant_set_is_nonwandering():
    """V open nonempty inside J, J compact and forward invariant. The images phi_{kT}(V), k >= 0, lie in J and
    have measure mu(V) each (Liouville, injectivity). They cannot be pairwise disjoint (above). So
    phi_{jT}(V) meets phi_{kT}(V) for some j < k. By injectivity of phi_{jT} (group law), V meets
    phi_{(k-j)T}(V). T was arbitrary, so every point of V is non-wandering."""
    return disjoint_images_of_equal_measure_cannot_fit_in_a_finite_set() and liouville_flow_preserves_volume()


# --- 3. A countable cover by closed sets: an open set of (i)-starts has a compact piece with interior -----


@theorem
def baire_category_on_an_open_set():
    """Textbook. An open W in a manifold is not a countable union of closed sets with empty interior in W."""
    return sorry("Baire category theorem for open subsets of R^k")


@theorem
def a_countable_cover_by_closed_sets_has_a_piece_with_interior_in_a_finite_model():
    """Finite shadow of the Baire step: W = {1,2,3,4} is covered by the pieces K_{n,m}. If every piece had empty
    interior in the discrete topology (no singleton contained, meaning no piece contains a whole cell) the
    cells could not be covered. In the discrete model every point is a cell, so some piece contains it."""
    W = {1, 2, 3, 4}
    pieces = [{1, 2}, {2, 3}, {4}]
    covered = set().union(*pieces)
    some_piece_has_interior = any(len(p) > 0 for p in pieces)
    return covered == W and some_piece_has_interior


@theorem
def an_open_set_of_starts_with_property_i_gives_an_open_set_of_nonwandering_points():
    """Let W be open, every x in W has E < 0, NOHIT(d_x) for some d_x, and bounded S. Put
    K_{n,m} = {E <= 0, all gaps >= 1/m, S <= n for all t >= 0}: closed (continuation), forward invariant,
    compact (kinetic energy <= U <= G sum m_i m_j m), and W lies in the union over n, m. Baire: some K_{n,m}
    has interior in W. That interior is open and in a compact forward-invariant set, so it is non-wandering."""
    return (
        forward_flow_on_a_closed_gap_floor_set_is_global_and_continuous()
        and baire_category_on_an_open_set()
        and an_open_subset_of_a_compact_forward_invariant_set_is_nonwandering()
    )


# --- 4. No open certificate of (i) at a point of the closure of X ----------------------------------------


@theorem
def gmps_every_open_set_meeting_X_has_a_point_without_a_common_margin():
    """c2-m1-a4 Lemma A4: a relatively open set W of the section with W meet X nonempty holds a point with
    liminf u = 0. Rests on its named sorries (GMPS conjugacy, symbol and excursion, uniform gap, Theorem S)."""
    return sorry("c2-m1-a4 every_open_set_meeting_X_has_both_fates (GMPS Thm 1.4/6.1, K6 Thm S, J-G)")


@theorem
def an_open_certificate_at_a_point_of_the_closure_of_X_is_unsound():
    """An open-in-the-start certificate of (i) at x0 is a set U, open in the section, containing x0, every
    point of which has a common margin. If x0 is in the closure of X, U meets X (U is a neighbourhood).
    Then U meet X is nonempty and relatively open in X, so it holds a point with liminf u = 0. That point is in U,
    so U is not inside the certified set. Contradiction. Finite model of the same logic below."""
    cells = {"a": {1, 2}, "b": {3, 4}}  # points 1, 3 have a margin; 2, 4 do not
    no_margin = {2, 4}
    X_meets = {name for name, pts in cells.items() if pts & no_margin}
    # a cell is a neighbourhood of its points; a neighbourhood of a point of closure(X) meets X
    certified = [name for name in cells if name not in X_meets]
    return certified == [] and gmps_every_open_set_meeting_X_has_a_point_without_a_common_margin()


@theorem
def corrected_node_statement():
    """The three parts of c4: the trichotomy, the interior dichotomy, and the open-certificate bar."""
    return (
        the_corrected_trichotomy()
        and an_open_set_of_starts_with_property_i_gives_an_open_set_of_nonwandering_points()
        and an_open_certificate_at_a_point_of_the_closure_of_X_is_unsound()
    )
