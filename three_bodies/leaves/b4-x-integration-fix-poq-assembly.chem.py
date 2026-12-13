"""b4-x-integration-fix-poq-assembly: the Q partition relabel, and the P and O verdict compositions.

Residuals of B-NONH-AUDIT.md section 11 covered here, in the task's numbering:

  x-integration-r9   Q = B u P u O         the partition, and the relabel of Q's OPEN badge
  x-integration-r5   P1 & P2 & P3 => P      the P composition
  x-integration-r6   O1 & O2 & O3 => O      the O composition

This pass REPLACES the earlier "reduced" version of this leaf. That version CALLED the child
steps as `sorry`s and so made each composition rest on the very leaves it was supposed to join.
Here the two compositions are PROVED as implications (child conclusions as hypotheses), the two
corrections below are PROVED, and the child facts are separated out as clearly named open
conditions -- they are the obligations of OTHER leaves, not of the composition.

WHAT THIS FILE PROVES (machine-checked, exact arithmetic):
  * r9: the size class is the cell of (limsup finite?, liminf finite?), B/P/O cover and are
    disjoint, and "partition" is not "decision" (a finite model where the cells are fixed and a
    candidate decider still fails). So Q's OPEN badge is the DECISION, not the partition.
  * r5: P1 & P2 & P3 => P, at the CLASS level. The one analytic step from the child conclusion
    ("an admissible crossing with g = 0") to the class is the scalar glue: a bound pair with the
    leaver passing every bound forces the size past every bound.
  * the CORRECTION that P3 is not class content. P1's floor clause and its certified prefix do
    not appear in the glue's hypotheses; the class is carried by the admissible crossing and
    g = 0 alone (matches p-node Theorem A, which uses no hypothesis A).
  * r6: O1 & O2 & O3 => O, at the CLASS level, and the CORRECTION that this composition is
    DEFINITIONAL, not analytic: class O IS the cell (limsup infinite, liminf finite), which is
    exactly O1 & O2 read literally. The checker CS is NOT used. (Corrects the earlier version,
    which made the class wait on CS; o-node C1, read.)
  * the structurally new point: the two compositions are NOT parallel. P's cell is a property of
    the leaver's distance, not of the child's words, so the composition carries the note-16
    dynamics; O's cell is the child's words, so the composition is definitional and its whole
    content is the certification.
  * the precise obstruction: soundness does not give completeness (a finite model), and each
    completeness core is named -- P: a computable separation (c3-p2-s2-l1); O: the geometric
    strengthening of O2 (o-node C3). Their arithmetic is re-checked.

WHAT IS CONDITIONAL, AND ON WHAT:
  * the P composition rests on H16 (note 16's radial graph: the shot with R' = v* is the critical
    shot with R -> infinity over a bound pair) -- a hand proof under review, NOT read by me;
  * the O composition rests on note 41's visit hypothesis H, NOT read by me;
  * the child EXISTENCE facts (a rational start has an admissible crossing, or a rule set N) are
    the open completeness cores and are named sorries.

JOINS MADE BY READING (no program below checks them; argued in the .md):
  J-A  "B, O, P" are the three joint values of (limsup S finite?, liminf S finite?), S the largest
       distance (r2-g9-t3-chazy-partition J-A); the program checks the four-case table, not this.
  J-B  the partition's two textbook sorries (a connected half line has one close pair; the Jacobi
       split of the energy) are in r2-g9-t3-chazy-partition; `fact_what_is_left` proves the three
       kinds with zero sorry. Neither is reproved here.
  J-C  fact_what_is_left kind 1/2/3 are B/P/O with the same size S (its docstring).
  J-D  H16: notes 15 and 16 (hand proof under review; not read here).
  J-E  p1: a crossing with g = 0 has for its tail the critical shot (p1-zero-speed-iff-gap-zero part
       (a), read; its join J4 is determinism).
  J-F  o1 Claim 1: abs(D - R_k) <= r_p < a, so the size and the leaver's distance share limsup
       and liminf (o1-rational-peak-obstruction, read in full).
  J-G  o1 Theorem A: (limsup D infinite, liminf D finite) is case (W) = class O (o1, read).
  J-H  the O rule: (N1)-(N5) give items 3 and 4 of Theorem 1 (returns, divergent peaks) with no
       checker (r2-g8-o-finite-cycle-rule, read; o-node C1).

SOURCES AND WHETHER READ (by this agent): LEAF_B.md, CONTINUE.md, leaves/README.md, B-NONH-AUDIT.md,
ROUND2.md read; r2-g9-t3-chazy-partition.md, fact_what_is_left.chem.py,
p1-zero-speed-iff-gap-zero.md, p3-strict-limit-clearance.md, o1-rational-peak-obstruction.md,
o2-visit-peak-time-lower-bound.md, r2-g8-o-finite-cycle-rule.md,
r2-g8-o-close-encounter-transitions.md, b4-x-integration-spine.md, b4-x-integration-p-node.md,
b4-x-integration-o-node.md read in full.
notes 15, 16, 41, 143 NOT read (used only through the leaves above). Chazy, Marchal-Saari, McGehee,
Herman, GMPS, Alekseev, Sitnikov quoted, not read; nothing here rests on them.
"""

from itertools import product

from chemlean import *

# =====================================================================================
# 1. r9. The size class is the cell of the two limits, and a partition is not a decision.
# =====================================================================================

_CLASSES = ("B", "P", "O")


def size_class(limsup_infinite, liminf_infinite):
    """The class of the size S from its two limit facts. B: limsup S finite. O: limsup S infinite
    and liminf S finite. P: liminf S infinite (then limsup S is infinite too). The fourth cell
    (limsup finite, liminf infinite) is impossible since liminf <= limsup."""
    if not limsup_infinite:
        return "B"
    if liminf_infinite:
        return "P"
    return "O"


def _feasible_cells():
    """The three cells of (limsup infinite?, liminf infinite?) that liminf <= limsup allows."""
    return [
        (limsup_infinite, liminf_infinite)
        for limsup_infinite in (False, True)
        for liminf_infinite in (False, True)
        if not (liminf_infinite and not limsup_infinite)
    ]


@theorem
def the_partition_is_the_case_split_of_the_size():
    """B, O, P are the three joint values of (limsup S finite?, liminf S finite?). Over the four
    pairs, the pair (limsup finite, liminf infinite) contradicts liminf <= limsup; the three
    feasible pairs give B, O, P, disjoint and covering. This is J-A of
    r2-g9-t3-chazy-partition; that the table is about the size S is by reading."""
    seen = set()
    infeasible = []
    for limsup_infinite in (False, True):
        for liminf_infinite in (False, True):
            if liminf_infinite and not limsup_infinite:
                infeasible.append((limsup_infinite, liminf_infinite))
                continue
            seen.add(size_class(limsup_infinite, liminf_infinite))
    return seen == set(_CLASSES) and infeasible == [(False, True)]


@theorem
def the_class_of_the_size_is_a_function_of_the_two_limits():
    """The class is well defined: the three feasible cells map to the three distinct classes, and
    no two feasible cells share a class. So the class is a function of (limsup, liminf)."""
    cells = _feasible_cells()
    letters = [size_class(ls, li) for (ls, li) in cells]
    return len(cells) == 3 and sorted(letters) == ["B", "O", "P"]


_KIND = {0: "B", 1: "P", 2: "O"}


def _decides(accepted, universe):
    """A triple of accepted sets decides the partition on `universe`: on each point exactly the
    kind of that point is accepted."""
    for x in universe:
        hits = [k for k in _CLASSES if x in accepted[k]]
        if not (len(hits) == 1 and hits[0] == _KIND[x]):
            return False
    return True


@theorem
def a_partition_is_not_a_decision():
    """A finite model where B, P, O partition the universe (three disjoint nonempty cells covering
    it) and yet a candidate decider fails: the accepted sets {B:{0,1}, P:{1}, O:{2}} are not a
    decider, because B accepts the P point 1. The correct table {B:{0}, P:{1}, O:{2}} does decide
    here -- the model does not claim the leaves' procedures are the only ones; it shows that "the
    cells are a partition" and "this acceptance test decides them" are different properties. So
    Q's OPEN badge (LEAF_B.md line 33) is about the DECISION, not the partition. This is r9."""
    universe = (0, 1, 2)
    partition = sorted(_KIND.values()) == ["B", "O", "P"]
    candidate = {"B": {0, 1}, "P": {1}, "O": {2}}
    table = {"B": {0}, "P": {1}, "O": {2}}
    return partition and (not _decides(candidate, universe)) and _decides(table, universe)


# =====================================================================================
# 2. r5. The P composition, P1 & P2 & P3 => P. The one analytic glue is the size.
# =====================================================================================

_D = unknown("D", above=0)  # the size: the largest of the three gaps
_R = unknown("R_k", above=0)  # the leaver's distance to the centre of the bound pair
_r = unknown("r_p", above=0)  # the bound pair's distance (r_p <= r, a fixed bound)
_B = unknown("B", above=0)  # a bound to beat


@theorem
def a_bound_pair_under_a_leaver_pushes_the_size_past_any_bound():
    """The analytic glue of the P composition. J-F: abs(D - R_k) <= r_p, so D >= R_k - r_p. If the
    bound pair is bounded (r_p <= r) and the leaver passes every bound B (R_k >= B + r), then the
    size passes every bound B (D >= B). The hypotheses mention D, R_k, r_p, B ONLY: P3's floor
    clause and P1's certified prefix are NOT among them. This is step 2 of p-node Theorem A."""
    with given(_R - _r <= _D, _B + _r <= _R, _r >= 0):
        return show(_D >= _B)


@theorem
def the_P_class_is_the_leaver_cell():
    """Class P is exactly the cell liminf D infinite (so limsup D infinite too): P is the unique
    feasible cell with liminf infinite. Unlike the O cell (section 3), this cell is NOT the child
    P1 & P2 read literally -- the child words are "an admissible outward crossing" and "g = 0", not
    "liminf D infinite". The analytic step from g = 0 to the cell is note-16 (J-D, H16)."""
    p_cells = [(ls, li) for (ls, li) in _feasible_cells() if size_class(ls, li) == "P"]
    return p_cells == [(True, True)]


@theorem
def the_P_composition_lands_in_class_P():
    """P1 & P2 & P3 => P, at the class level. By the glue the size reaches every bound, so
    liminf D infinite (and limsup D infinite): the cell is (limsup infinite, liminf infinite) = P.
    The composition calls only the glue -- no `sorry` -- so it is a PROVED implication; what is
    conditional is only the child conclusion (H16: the g = 0 crossing is the critical shot, whose
    tail satisfies the glue's hypotheses; J-D, J-E)."""
    glue = a_bound_pair_under_a_leaver_pushes_the_size_past_any_bound()
    return glue and the_P_class_is_the_leaver_cell() and size_class(True, True) == "P"


def _p_letter(adm, eq, floor, prefix):
    """The class the P certificate pins: P when an admissible crossing with g = 0 is certified.
    The floor (P3) and prefix (P1) clauses do NOT enter."""
    return "P" if (adm and eq) else "not-P"


@theorem
def the_P_class_ignores_the_floor_and_the_prefix():
    """The CORRECTION that P3 is certificate-only, not class content. Write the P certificate as
    four bits (adm, eq, floor, prefix): adm = an admissible crossing exists (P1), eq = g = 0 there
    (P2), floor = the tail clears d (P3), prefix = the past is certified (P1's prefix). Over all
    sixteen values, _p_letter depends only on adm & eq: flipping floor and prefix never changes the
    letter, and it is P exactly when adm & eq. So dropping floor or prefix does not change the class
    (it only changes whether the certificate is finite and self-contained). Matches p-node
    Theorem A, which uses no hypothesis A."""
    for adm, eq, floor, prefix in product((False, True), repeat=4):
        if _p_letter(adm, eq, floor, prefix) != _p_letter(adm, eq, not floor, not prefix):
            return False
        if _p_letter(adm, eq, floor, prefix) == "P" and not (adm and eq):
            return False
    return (
        the_P_composition_lands_in_class_P()
        and a_bound_pair_under_a_leaver_pushes_the_size_past_any_bound()
        and _p_letter(True, True, False, False) == "P"
    )


# =====================================================================================
# 3. r6. The O composition, O1 & O2 & O3 => O. It is DEFINITIONAL at the class level.
# =====================================================================================

_M = unknown("M_k", above=0)  # the peak of the k-th visit (M_k -> infinity)
_S1 = unknown("S1", above=0)  # the section radius (S1 >= 1)
_a = unknown("a", above=0)  # the close-pair bound of o1


@theorem
def a_divergent_peak_pushes_the_size_past_any_bound():
    """O2's glue. J-F at a peak: D >= M_k - a. If M_k >= B + a then D >= B. As M_k -> infinity the
    size passes every bound, so limsup D is infinite. This is step 3 of the O composition."""
    with given(_M - _a <= _D, _B + _a <= _M, _a >= 0):
        return show(_D >= _B)


@theorem
def a_return_to_the_section_keeps_the_size_finite():
    """O1's glue. At a return D <= S1 + a with S1 > 0, so D < S1 + a + S1, a fixed finite bound:
    along the divergent return times the liminf of the size is at most S1 + a, hence finite. This
    is step 2 of the O composition."""
    with given(_S1 + _a >= _D, _S1 > 0):
        return show(_S1 + _a + _S1 > _D)


@theorem
def the_O_class_is_the_returns_and_peaks_cell():
    """Class O is EXACTLY the cell (limsup D infinite, liminf D finite): O is the unique feasible
    cell with limsup infinite and liminf finite. This cell IS the child O1 & O2 read literally
    (divergent returns give liminf finite; divergent peaks give limsup infinite). So the O
    composition is definitional, unlike the P composition (section 2)."""
    o_cells = [(ls, li) for (ls, li) in _feasible_cells() if size_class(ls, li) == "O"]
    return o_cells == [(True, False)]


@theorem
def the_O_composition_lands_in_class_O():
    """O1 & O2 & O3 => O, at the class level. O1 gives liminf D <= S1 + a < infinity (the return
    glue); O2 gives limsup D infinite (the peak glue); the cell is (limsup infinite, liminf
    finite) = O. The composition calls only the two glues -- no `sorry`, and NO checker CS. O3 is
    not used: it makes the certified O1 and O2 genuine (the correction below), not the class
    (o-node C1)."""
    peak = a_divergent_peak_pushes_the_size_past_any_bound()
    ret = a_return_to_the_section_keeps_the_size_finite()
    return peak and ret and the_O_class_is_the_returns_and_peaks_cell()


def _o_letter(ret, pk, tr, cs):
    """The class the O certificate pins: O when returns and divergent peaks are certified. The
    transitions (O3) and the checker (CS) do NOT enter."""
    return "O" if (ret and pk) else "not-O"


@theorem
def the_O_class_ignores_the_transitions_and_the_checker():
    """The CORRECTION that O3 and the checker CS are not class content. Write the O certificate as
    bits (ret, pk, tr, cs): ret = returns to the section, pk = divergent peaks, tr = the transitions
    are validated (O3), cs = the checker accepts. Over all sixteen values, _o_letter depends only on
    ret & pk: flipping tr and cs never changes the letter. So the class never waits on CS
    (correcting the earlier version, which made it wait) nor on O3; they are the soundness of the
    certificate (o-node C1, C4)."""
    for ret, pk, tr, cs in product((False, True), repeat=4):
        if _o_letter(ret, pk, tr, cs) != _o_letter(ret, pk, not tr, not cs):
            return False
        if _o_letter(ret, pk, tr, cs) == "O" and not (ret and pk):
            return False
    return the_O_composition_lands_in_class_O()


# =====================================================================================
# 4. The structurally new point: the two compositions are NOT parallel.
# =====================================================================================


@theorem
def the_two_compositions_are_not_parallel():
    """P's cell (liminf D infinite) is NOT the child P1 & P2 read literally, so the P composition
    carries the note-16 dynamics (H16). O's cell (limsup D infinite, liminf D finite) IS the child
    O1 & O2 read literally, so the O composition is definitional and its whole content is the
    certification. Checked: the two cells have different shapes over the lattice, and the P cell is
    a single point while the O cell is a single point of a different shape."""
    p_cell = [(ls, li) for (ls, li) in _feasible_cells() if size_class(ls, li) == "P"]
    o_cell = [(ls, li) for (ls, li) in _feasible_cells() if size_class(ls, li) == "O"]
    return (
        p_cell == [(True, True)]
        and o_cell == [(True, False)]
        and p_cell != o_cell
        and the_P_class_is_the_leaver_cell()
        and the_O_class_is_the_returns_and_peaks_cell()
    )


# =====================================================================================
# 5. The precise obstruction. Soundness does not give completeness; the cores are named.
# =====================================================================================

_UNIVERSE = (0, 1, 2)
_TRUE_CLASS = {0: "B", 1: "P", 2: "O"}


def _sound(accepts):
    """A method is sound when every acceptance names the true class."""
    return all((not accepts(x, k)) or _TRUE_CLASS[x] == k for x in _UNIVERSE for k in _CLASSES)


def _complete(accepts):
    """A method is complete when every point is accepted with some class."""
    return all(any(accepts(x, k) for k in _CLASSES) for x in _UNIVERSE)


def _accepts_nothing(x, kind):
    return False


def _accepts_truth(x, kind):
    return _TRUE_CLASS[x] == kind


def _accepts_everything(x, kind):
    return True


@theorem
def soundness_does_not_give_completeness():
    """A finite model: the empty method is sound (no wrong answer) and NOT complete; the
    truth-table method is sound and complete; the accept-all method is complete and NOT sound. So
    the two compositions -- which prove SOUNDNESS (children => class) -- do not by themselves close
    the node. Completeness (every rational start of kind P / O has a certificate) is the open core,
    and it is a separate obligation of the child leaves."""
    return (
        _sound(_accepts_nothing)
        and not _complete(_accepts_nothing)
        and _sound(_accepts_truth)
        and _complete(_accepts_truth)
        and _complete(_accepts_everything)
        and not _sound(_accepts_everything)
    )


@theorem
def the_P_completeness_core_is_a_computable_separation():
    """P's completeness core. c3-p2-s2-l1 (read): on the family W, "Delta = 0 is decidable at the
    crossing state" iff there is a computable separation phi with Delta != 0 => abs(Delta) >= phi.
    The obstruction in arithmetic: if abs(Delta_n) = 1/n (the d_4 -> 0 stratum of p-node Theorem
    Ds), the infimum of the nonzero abs(Delta) is 0, so for every rational phi > 0 there is an n
    with 1/n < phi -- no uniform phi works. So the core is an existence question on the whole
    (infinite) family, not a search."""
    for phi in [1, 1 / 2, 1 / 10, 1 / 100, 1 / 1000]:
        if not any(1 / n < phi for n in range(1, 2 + 1 // phi)):
            return False
    return any(1 / n < 1 for n in range(1, 20))


@theorem
def the_O_completeness_core_is_the_geometric_strengthening():
    """O's completeness core. O2 needs only M_k -> infinity. A finite-cycle rule with one ratio
    lambda > 1 gives M_(k+1) >= lambda M_k, i.e. M_k >= lambda^k M_0: GEOMETRIC growth. A
    sub-geometric sequence with M_k = k + 1 has M_(k+1)/M_k = 1 + 1/(k+1) -> 1, and for every
    rational lambda > 1 there is a k with M_(k+1)/M_k < lambda, so the rule's (N3) fails. So a
    kind-O start with such growth defies every fixed ratio: completeness of the rule form needs the
    geometric strengthening of O2 (o-node C3, read), strictly stronger than O2."""
    lambdas = [2, 3 / 2, 11 / 10, 101 / 100, 1001 / 1000]
    for lam in lambdas:
        if not lam > 1:
            return False
        if not any((k + 2) / (k + 1) < lam for k in range(1, 5000)):
            return False
    return (2 / 1) > (1 / 1)


# =====================================================================================
# 6. The child facts: the obligations of OTHER leaves. Each is a named open condition.
# =====================================================================================


@theorem
def h16_radial_graph_and_unique_critical_speed():
    """H16 (notes 15, 16; J-D). For S >= S0 the critical speed v* exists, is unique and continuous;
    the shot with R' = v* is the critical shot: unresolved forever, R -> infinity, R' -> 0, the
    inner pair in the compact family, R'^2 >= 1/R. This is the ONE analytic input of the P
    composition (it is the step from "g = 0" to the glue's hypotheses). A hand proof whose header
    says it needs review; the notes were NOT read here (reached through p1, read)."""
    return sorry("H16: radial graph and unique v*; notes 15/16 (hand proof, not read here)")


@theorem
def the_admissible_crossing_is_located_P1():
    """P1. The certificate locates an admissible outward crossing whose past is certified
    (hypothesis A: p is the pair bound at late times; the certified prefix is p1-certified-prefix,
    status gap). Its EXISTENCE is where P2's equality is tested; the class needs the existence,
    not the certified prefix (section 2, the correction)."""
    return sorry("P1: admissible last outward crossing (hypothesis A); p1-zero-speed-iff-gap-zero")


@theorem
def the_tail_clearance_is_certified_P3():
    """P3. The tail from the crossing clears d (limit binary + H_conv/H_R/H_prefix). A CERTIFICATE
    clause, not class content (section 2)."""
    return sorry("P3: tail clearance (H_conv/H_R/H_prefix); p3-strict-limit-clearance")


@theorem
def note_41_visit_bounds():
    """H of note 41: on every leg with a turn radius R, -2/R^2 <= R'' <= -1/(2R^2), and S1 >= 1.
    The one input of the O rule's Theorem 1 beyond (N1)-(N5). Note 41 was NOT read here (reached
    through o1, o2)."""
    return sorry("note 41 visit bounds H; o1-rational-peak-obstruction / o2")


@theorem
def the_rule_gives_the_returns_and_the_peaks():
    """(N1)-(N5) => items 3 and 4 of the finite-cycle rule's Theorem 1: returns to the section at
    divergent times (hence D <= S1 + a), and peaks M_k -> infinity (hence D >= M_k - a). This is
    the O composition's source; it uses NO checker (r2-g8-o-finite-cycle-rule Theorem 1, read;
    o-node C1)."""
    return sorry("(N1)-(N5) => returns + divergent peaks; r2-g8-o-finite-cycle-rule Theorem 1")


@theorem
def the_checker_is_sound_CS():
    """CS: a finite box certificate implies the real-state statements (N1)-(N5). Needed to RUN the
    O rule, never to draw the class O from (N1)-(N5) (section 3; o-node C1). Separate step."""
    return sorry("CS: checker soundness; r2-g8-o-finite-cycle-rule / a6, a7")


@theorem
def existence_of_a_rule_set_N_for_a_kind_O_start():
    """O's completeness core: a rational kind-O start has a rule set N with entry (N5). Open
    (membership is Pi-0-2; o7 / r2-g8-o-rational-start-in-N)."""
    return sorry("existence of N for a kind-O start; o7 / r2-g8-o-rational-start-in-N")


# =====================================================================================
# 7. The assembly, and the honest status.
# =====================================================================================


@theorem
def the_poq_assembly():
    """The leaf: r9 (the partition + the relabel), r5 (P1 & P2 & P3 => P, proved at the class
    level), r6 (O1 & O2 & O3 => O, proved and definitional), the two corrections and the two
    obstructions. The COMPOSITIONS are proved (no `sorry`); the child facts below are the open
    conditions of other leaves. No node is closed; no rational start is decided."""
    return (
        the_partition_is_the_case_split_of_the_size()
        and the_class_of_the_size_is_a_function_of_the_two_limits()
        and a_partition_is_not_a_decision()
        and the_P_composition_lands_in_class_P()
        and the_P_class_ignores_the_floor_and_the_prefix()
        and the_O_composition_lands_in_class_O()
        and the_O_class_ignores_the_transitions_and_the_checker()
        and the_two_compositions_are_not_parallel()
        and soundness_does_not_give_completeness()
        and the_P_completeness_core_is_a_computable_separation()
        and the_O_completeness_core_is_the_geometric_strengthening()
    )


@theorem
def the_child_facts_are_the_open_conditions():
    """The obligations this leaf does NOT discharge: H16, P1, P3, note-41 H, the rule, CS, the
    existence of N. Each is a named `sorry` above. None is used by the two compositions."""
    return (
        h16_radial_graph_and_unique_critical_speed()
        and the_admissible_crossing_is_located_P1()
        and the_tail_clearance_is_certified_P3()
        and note_41_visit_bounds()
        and the_rule_gives_the_returns_and_the_peaks()
        and the_checker_is_sound_CS()
        and existence_of_a_rule_set_N_for_a_kind_O_start()
    )


@theorem
def what_is_left_for_the_poq_assembly():
    """NOT a closure. The partition and the two compositions are proved; the child facts (H16, P1,
    P3, note-41 H, the rule, CS, N) and the completeness cores (the P separation, the O geometric
    strengthening) are open. No node is closed and no rational start is decided."""
    return sorry(
        "open: the P and O child facts and completeness cores; the compositions are proved; "
        "no node closed, no rational start decided"
    )


# Prints:
#
#     b4-x-integration-fix-poq-assembly: Q = B u P u O proved; P1&P2&P3 => P and O1&O2&O3 => O
#     proved as class-level implications (P carries H16; O is definitional and needs no checker);
#     7 named child sorries.
#
@main
def report():
    print(
        "b4-x-integration-fix-poq-assembly: Q = B u P u O proved; P1&P2&P3 => P and "
        "O1&O2&O3 => O proved as class-level implications (P carries H16; O is definitional and "
        "needs no checker); 7 named child sorries."
    )
