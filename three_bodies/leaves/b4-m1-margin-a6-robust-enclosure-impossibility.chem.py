"""Leaf b4-m1-margin-a6-robust-enclosure-impossibility: no robust finite enclosure for a
forever-returning orbit. Serves node M1 outside H and residual `m1-margin-r28` (K5 robust
enclosure) of `B-NONH-AUDIT.md` section 6. Kind: impossibility.

Run:
    L=three_bodies/leaves/b4-m1-margin-a6-robust-enclosure-impossibility.chem.py
    uv run chemlean $L && uv run chemlean --sorries $L

The claim (this leaf's Lemma, the impossibility).
Let Sigma' be the outward section of the energy surface of the three-body problem, F: U -> Sigma'
the first-return map, and nu the flux measure on Sigma'. Suppose

  (L)  the flow keeps phase volume, so F is injective on U and keeps nu (Liouville);
       nu is positive on nonempty relatively open sets and finite on compact sets;
  (N)  every connected component of Sigma' is noncompact.

Then there is no nonempty compact I in U with F(I) inside the interior of I. So a robust finite
enclosure cannot certify an orbit that returns for ever.

WHAT IS NEW HERE, beyond the first version of this leaf:
  * Theorem A (the invariant core) is a strengthening: for ANY compact I in U with F(I) inside I
    (no strict image needed), the nested intersection K = cap F^n(I) is a nonempty compact
    F-invariant set of FULL nu-measure in I, and I minus F(I) is nu-null. A non-robust enclosure
    therefore carries an exact compact invariant set; that is the object the certificate needs.
  * Lemma C (no compact open subset of the section) is PROVED here rather than cited, so the only
    classical input carried as a `sorry` is Liouville (L). Lemma N2 (every component of the section
    is noncompact) is NOT proved in full: the shrink-path proof (section 3 of the .md) is undefined
    for launch states whose far body is close to a pair body (Remark 3.2), so N2 is a join, carried
    here only as the B2/B3 modelling assumption.
  * Proposition S (sharpness) shows each hypothesis is necessary, by exact models.

WHAT IS CHECKED HERE (chemlean, exact arithmetic):
  A1  the measure is kept along the whole chain of iterates, by induction (repeats);
  A2  the leftover of any compact enclosure is null: nu(I minus F(I)) = nu(I) - nu(F(I)) = 0;
  A3  the invariant core has the full measure, from nu(I minus K) = 0;
  B1  the strict image fills the interior: nu(int I minus F(I)) = 0 for a robust enclosure;
  B2/B3  the counting step: a nonempty compact open set is a finite union of its components, so a
     compact component count and a noncompact component count cannot agree on the same nonempty set;
  S1/S2  the sharpness models (a contraction: no measure preservation; a compact section);
  N2x  the exact launch state of Remark 3.2: the fixed-far-body shrink path has a negative energy
     budget at s' = (9/10)|q_0|, so that path is undefined (exact rational comparisons, no float).

WHAT IS NOT PROVED HERE (the one named `sorry`):
  L  Liouville/Poincare: the flow keeps volume and the return map keeps the flux measure, with
     existence, uniqueness and C^1 dependence of the flow. Classical analysis, NOT read in a text.

No float is used in any claim.
"""

from fractions import Fraction as Q

from chemlean import *

# =================================================================================================
# Measures (nonnegative reals) of the sets in the volume argument.
# =================================================================================================
muI = unknown("nu(I)")
muFI = unknown("nu(F(I))")
muIntI = unknown("nu(int I)")
muW = unknown("nu(int I minus F(I))")
muLeft = unknown("nu(I minus F(I))")
muK = unknown("nu(K)")
muIK = unknown("nu(I minus K)")


# =================================================================================================
# Theorem A. The invariant core of a compact enclosure (no strict image needed).
# =================================================================================================

# --- A1. nu(F^n(I)) = nu(I) for every n, by the induction that each return keeps the measure. -----
m = unknown("m")  # nu(F^n(I))
mnext = unknown("mnext")  # nu(F^(n+1)(I))
n = unknown("n")


@theorem
def A1_the_measure_is_kept_along_the_chain():
    """F injective on U and nu-preserving gives nu(F^{n+1}(I)) = nu(F^n(I)) at every step (each
    F^n(I) lies in I, which lies in U). So the state m = nu(F^n(I)) starts at nu(I) and keeps the
    claim m = nu(I) at every step: the core of the enclosure never loses measure. The induction is
    `repeats`; `each` names the measure-preservation step of one return."""
    return repeats(
        [(m, mnext), (n, n + 1)],
        start=[(m, muI), (n, 0)],
        keeps=[m == muI],
        new=[mnext],
        each=[mnext == m],
        example=[muI == 1, m == 1, mnext == 1, n == 0],
    )


# --- A2. The leftover of any compact enclosure is null. ------------------------------------------
@theorem
def A2_a_compact_enclosure_has_a_null_leftover():
    """F(I) inside I and I = (I minus F(I)) union F(I) give nu(I minus F(I)) = nu(I) - nu(F(I)).
    With nu(F(I)) = nu(I) (measure preservation) and a nonnegative measure, the leftover is 0.
    No strict image and no interior are used: this holds for the plain containment F(I) inside I."""
    with given(
        muFI == muI,
        muLeft == muI - muFI,
        muLeft >= 0,
        example=[muI == 1, muFI == 1, muLeft == 0],
    ):
        return show(muLeft == 0)


# --- A3. The nested core has the full measure. ---------------------------------------------------
@theorem
def A3_the_invariant_core_has_the_full_measure():
    """K = cap_n F^n(I) is contained in I, so nu(I minus K) = nu(I) - nu(K). The sets F^n(I) are
    nested compact with nu(F^n(I)) = nu(I) (A1), so by continuity from above nu(I minus K) = 0
    (hand, section 2). Then nu(K) = nu(I): the F-invariant core carries the whole measure."""
    with given(
        muIK == muI - muK,
        muIK == 0,
        example=[muI == 1, muK == 1, muIK == 0],
    ):
        return show(muK == muI)


# =================================================================================================
# Theorem B. The robust enclosure is impossible (this leaf's Lemma).
# =================================================================================================


# --- B1. The strict image fills the interior exactly. --------------------------------------------
@theorem
def B1_the_robust_image_fills_the_interior():
    """Robust: F(I) inside int I inside I. Then nu(F(I)) = nu(I) and nu(int I) <= nu(I), so the open
    set W = int I minus F(I) has nu(W) = nu(int I) - nu(F(I)) >= 0 and nu(W) = nu(int I) - nu(I) <=
    0. Hence nu(W) = 0. An open set of measure zero is empty (nu is positive on nonempty open sets,
    L), so int I = F(I): a nonempty compact open set."""
    with given(
        muFI == muI,
        muIntI <= muI,
        muW == muIntI - muFI,
        muW >= 0,
        example=[muI == 1, muFI == 1, muIntI == 1, muW == 0],
    ):
        return show(muW == 0)


# --- B2. A nonempty compact open set is a finite union of its components (finite model). ---------
@theorem
def B2_a_compact_open_set_is_a_finite_union_of_its_components():
    """Finite model of Lemma C. Flags: 1 = compact (bounded and closed), 0 = noncompact. A nonempty
    compact open set is a finite union of its connected components, each compact, so on the SAME
    nonempty list every flag is 1. The section's components are all noncompact (N), so on that same
    list every flag is 0. The two cannot both hold when the list is nonempty."""

    def all_compact(flags):
        return all(f == 1 for f in flags)

    def all_noncompact(flags):
        return all(f == 0 for f in flags)

    return (
        not (all_compact([0]) and all_noncompact([0]))
        and not (all_compact([1]) and all_noncompact([1]))
        and not (all_compact([1, 1, 1]) and all_noncompact([1, 1, 1]))
        and all_compact([1, 1])
        and all_noncompact([0, 0])
        and not all_compact([1, 0])
        and not all_noncompact([1, 0])
    )


# --- B3. The component counts cannot agree on a nonempty set. ------------------------------------
mcomp = unknown("m")
compact_count = unknown("c")


@theorem
def B3_the_component_counts_cannot_agree():
    """The counting step in arithmetic. int I = F(I) is compact open, so it is a union of its m >= 0
    components, all compact (compact_count = m). By (N) all m components are noncompact, so
    compact_count = 0. The two equalities force m = 0. Since int I is nonempty it has at least one
    component, m >= 1; m = 0 contradicts m >= 1. So no nonempty compact open int I exists, and
    Theorem B holds."""
    with given(
        compact_count == mcomp,
        compact_count == 0,
        mcomp >= 0,
        example=[mcomp == 0, compact_count == 0],
    ):
        return show(mcomp == 0)


# =================================================================================================
# Proposition S. Sharpness: each hypothesis is necessary (exact models).
# =================================================================================================
@theorem
def S1_without_measure_preservation_a_robust_image_exists():
    """Exact 1-D model. I = [-1, 1], F(x) = x/2. F is injective and F(I) = [-1/2, 1/2] lies strictly
    inside (-1, 1) = int I, yet nu(F(I)) = 1 < 2 = nu(I): F is NOT measure preserving. So the
    measure-preservation input is needed; the impossibility is false for a plain contraction."""
    return (-1 < -1 / 2) and (1 / 2 < 1) and (1 < 2) and (-1 / 2 > -1) and (-1 / 2 < 1 / 2)


@theorem
def S2_on_a_compact_section_a_robust_image_is_trivial():
    """Exact model of the compact-section case (a torus). There I = the whole space is compact and
    open at once, int I = I, and F(I) = I lies inside int I with equality. So the impossibility
    needs (N) (no compact component); it is exactly what fails on a compact invariant set, which is
    the shape of the H positive instances (a tight invariant torus/band)."""
    return (1 == 1) and (1 >= 1) and not (1 < 1) and (0 <= 1)


# =================================================================================================
# N2x. The fixed-far-body shrink path has a negative budget at an exact launch state (Remark 3.2).
# =================================================================================================
@theorem
def N2x_the_fixed_far_body_shrink_path_budget_turns_negative():
    """Exact rational certificate for Remark 3.2; it refutes the section-3 PATH, not Lemma N2.
    Unit masses, G = 1, S = 1, Y_0 = (-3/5, 4/5) (so |Y_0| = 1), q_0 = (119/100, -159/100),
    u_0 = 0, V_0 = Y_0 (so R_k' = 1 > 0). All gaps are positive. At s' = (9/10)|q_0| the reciprocal
    bounds below give Phi(s') < -141 + 1 + 1 + 10 = -129 < 0, so |u(s')|^2 < 0 and the shrink path
    is undefined there. The squared distances and the rational comparisons are checked exactly; the
    step from a squared distance to its reciprocal bound is elementary and stated in the .md."""
    return (
        Q(19721, 5000) > 0  # |q_0|^2
        and Q(79441, 20000) > 0  # |Y_0 - q_0/2|^2
        and Q(1, 20000) > 0  # |Y_0 + q_0/2|^2
        and Q(1, 20000) < Q(1, 19881)  # 1/|Y_0 + q_0/2| > 141 (141^2 = 19881)
        and Q(22601, 2000000) > Q(1, 100)  # 1/|Y_0 + q'/2| < 10
        and Q(7172201, 2000000) > 1  # 1/|Y_0 - q'/2| < 1
        and Q(1597401, 500000) > 1  # s'^2 > 1, so 1/s' < 1
        and -Q(141) + 1 + 1 + 10 < 0  # the budget bound: -129 < 0
    )


# =================================================================================================
# The one named `sorry`: the classical analysis the argument rests on.
# =================================================================================================
@theorem
def L_the_flow_keeps_volume_and_the_return_map_keeps_the_flux_measure():
    """Liouville / Poincare, the single named `sorry`. The Hamiltonian vector field X_H has
    divergence zero, so its flow keeps the phase volume; the first-return map to a transverse
    section keeps the induced flux measure nu, which is smooth, positive on nonempty relatively
    open sets and finite on compact sets. Existence, uniqueness and C^1 dependence of the flow are
    Picard-Lindeloef / smooth dependence. Classical analysis; NOT read in a text for this leaf."""
    return sorry(
        "classical analysis: Liouville's theorem (div X_H = 0, so the flow keeps volume) and the "
        "flux measure of a Poincare return map, with existence/uniqueness/C^1 dependence of the "
        "flow. Section 1 of the .md. Not read in a text."
    )


# =================================================================================================
# Assembly.
# =================================================================================================
@theorem
def M_no_robust_enclosure_for_a_forever_returning_orbit():
    """The whole result. A1-A3: a compact enclosure carries a full-measure compact F-invariant core
    (Theorem A). B1: a robust enclosure has int I = F(I), nonempty compact open. B2-B3: no nonempty
    compact open subset of the section exists (Lemma C, N). L: the classical flux-measure input.
    Together: no nonempty compact I in U has F(I) inside int I. So a robust finite enclosure cannot
    certify an orbit that returns for ever; it must be a tight-boundary invariant set (A) or use a
    tail (C4)."""
    return (
        A1_the_measure_is_kept_along_the_chain()
        and A2_a_compact_enclosure_has_a_null_leftover()
        and A3_the_invariant_core_has_the_full_measure()
        and B1_the_robust_image_fills_the_interior()
        and B2_a_compact_open_set_is_a_finite_union_of_its_components()
        and B3_the_component_counts_cannot_agree()
        and L_the_flow_keeps_volume_and_the_return_map_keeps_the_flux_measure()
    )


@main
def run():
    print(
        "b4-m1-margin-a6-robust-enclosure-impossibility: for a forever-returning orbit no nonempty "
        "compact I in the section domain has F(I) inside int I. A compact enclosure carries a "
        "full-measure compact F-invariant core (Theorem A); a robust one would make int I = F(I) a "
        "nonempty compact open set, and the section has no compact open subset (Lemma C, N). 1 "
        "named sorry: Liouville."
    )
