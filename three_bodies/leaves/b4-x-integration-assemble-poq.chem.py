"""Leaf b4-x-integration-assemble-poq: the proved partition Q = B |_| P |_| O, and the two class
shape compositions P1&P2&P3 => P and O1&O2&O3 => O, machine-checked against the partition.

Group x-integration (cross-node completeness). Content companion of
[b4-x-integration-spine](b4-x-integration-spine.md). Node Q of [LEAF_B.md](../../LEAF_B.md).

THE PARTITION IS NOT QUOTED, IT IS IMPORTED. `fact_what_is_left.chem.py` proves the three kinds
with no `sorry`; this leaf calls that theorem (`use("../fact_what_is_left")`) and adds the
(limsup, liminf) case-split model, so the partition rests on an imported proof and a checked
model, not on a fresh `sorry`. The two textbook `sorry`s of the hand leaf
`r2-g9-t3-chazy-partition` (a connected half line has one close pair; the Jacobi split) are the
same two that leaf owns; they are not re-carried here.

The class shapes, against the partition (S = the size, a = G P0 / |E| the close-pair bound):

    B:  limsup S < infinity,
    O:  limsup S = infinity and liminf S < infinity,
    P:  liminf S = infinity.

WHAT THE PROGRAM CHECKS (exact rational algebra, no float; every bound symbolic and uniform):

 1. the partition: the three kinds are exactly the feasible (limsup finite?, liminf finite?)
    pairs, covering and disjoint (a model, as in the chazy leaf);
 2. the P shape: S >= R_k - a, so a far body past B + a over a pair within a puts S past B, for
    every B; the pair energy is E_pair <= E/2 < 0 and tends to E; a bounded spin with a vanishing
    radial speed vanishes the full relative speed;
 3. the O shape: a return to R_k = S1 gives S <= S1 + a (liminf < infinity); a peak past B + a
    gives S >= B (limsup = infinity);
 4. the sharpness of the two O clauses: over the three feasible patterns, "limsup = infinity"
    (O2 alone) also holds for P, and "liminf < infinity" (O1 alone) also holds for B, so neither
    clause alone pins O; both are needed;
 5. the reading: the total reading S+ is the promise reading S together with the clearance C.

NAMED SORRIES: the six open sub-node clauses (P1, P2 = H16, P3 = the hidden clearance C, O1,
O2, O3). Each is a leaf obligation of node P or node O, open elsewhere; none is closed here.
The chazy shape equivalence is cited, not carried as a `sorry`.

JOINS MADE BY READING (no program checks these; the `.md` lists them): J-A the classes are the
limits of the continuous size S(t); J-B the geometry S - a <= R_k <= S + a; J-C the sub-node
conclusions are the substantive ones of the leaves; J-D the clearance reading; J-E the
non-H absorption.
"""

from itertools import product

from chemlean import *

# The proved partition, imported (no `sorry` there): not a quote.
_left = use("../fact_what_is_left")

# --- shared symbols (SI units; _lost = -E > 0; _gap_a = G P0 / |E| is the close-pair bound) ---
_energy = unknown("E", "kg m^2 s^-2")
_lost = unknown("W equals minus E", "kg m^2 s^-2", above=0)
_pair = unknown("E_pair", "kg m^2 s^-2")
_outer = unknown("h comma the leaver's kinetic energy", "kg m^2 s^-2", above=0)
_pull = unknown("c comma the pull of the far body", "kg m^2 s^-2", above=0)
_delta = unknown("delta", "kg m^2 s^-2", above=0)
_gap_a = unknown("a equals G P0 over |E|", "m", above=0)
_size = unknown("D comma the size", "m", above=0)
_far = unknown("R_k", "m", above=0)
_rik = unknown("r_ik", "m", above=0)
_section = unknown("S1 comma the section", "m", above=0)
_bound = unknown("B comma a preset bound", "m", above=0)
_peak = unknown("M comma a visit peak", "m", above=0)
_radial2 = unknown("R_k'^2", "m^2 s^-2", above=0)
_spin2 = unknown("j^2 comma the far body's spin squared", "m^4 s^-2", above=0)
_eps1 = unknown("eps1", "m^2 s^-2", above=0)
_eps2 = unknown("eps2", "m^2 s^-2", above=0)


# ============================================================ 1. the partition


@theorem
def the_three_kinds_are_proved():
    """The imported partition: `fact_what_is_left.what_goes_on_for_ever_is_one_of_three_kinds`.

    E < 0, no hit, no one leaving with speed to spare: the motion is exactly one of the three
    kinds of the chazy leaf, with no `sorry` in that file. Imported as a proof, not quoted.
    """
    return _left.what_goes_on_for_ever_is_one_of_three_kinds()


@theorem
def the_partition_is_the_limsup_liminf_split():
    """B, O, P are exactly the feasible cases of (limsup S, liminf S), and exactly one holds.

    Model (join J-A of r2-g9-t3-chazy-partition): limsup and liminf are each finite ('f') or
    infinite ('i'), and liminf <= limsup, so the pair ('f','i') does not occur. B is 'limsup
    finite'; O is 'limsup infinite and liminf finite'; P is 'liminf infinite' (then limsup is
    too). Each feasible pair is in exactly one kind, so B, O, P cover and are disjoint. That
    limsup and liminf are the limits of the size S(t) is the read join J-A; not checked here.
    """
    ok = True
    for sup, inf in product("fi", repeat=2):
        if inf == "i" and sup == "f":
            continue
        kinds = [sup == "f", sup == "i" and inf == "f", inf == "i"]
        ok = ok and sum(kinds) == 1
    return ok


# ============================================================ 2. the P shape


@theorem
def the_size_is_within_a_of_the_far_body_distance():
    """S >= R_k - a: the size is within a of the far body's distance R_k from the pair centre.

    Geometry only (fact_what_is_left `with_a_great_size_the_other_two_are_far`; chazy J-A): each
    pair member lies within a of the pair centre, so a pair member's distance to the far body is
    at least R_k - a, and S = max of the three gaps is at least that. The upper bound S <= R_k + a
    is used in the O shape below.
    """
    with given(
        _rik >= _far - _gap_a,
        _size >= _rik,
    ):
        return show(_size >= _far - _gap_a)


@theorem
def a_far_body_leaving_a_bound_pair_takes_the_size_past_every_bound():
    """For each bound B, if the far body is past B + a over a pair within a then S >= B.

    This is the P shape: 'one body leaves a bound pair' with R_k -> infinity makes S -> infinity
    for every bound B, i.e. liminf S = infinity, which is kind P of the partition. Uniform in B:
    no large time keeps S <= B. (Same form as the chazy leaf's 'far body leaves' step.)
    """
    with given(
        _far >= _bound + _gap_a,
        _size >= _far - _gap_a,
    ):
        return show(_size >= _bound)


@theorem
def the_bound_pair_has_a_negative_pair_energy():
    """With E < 0 and c <= |E| / 2: E_pair = E - h + c <= E / 2 < 0. (chazy step 4.)

    c is the pair-to-far-body potential, which tends to 0 as the far body recedes; the pair is
    bound in the sense of the chazy reading 3.
    """
    with given(
        _pair == _energy - _outer + _pull,
        _outer >= 0,
        _pull >= 0,
        _lost == -_energy,
        _pull <= _lost / 2,
    ):
        return show(_pair <= -_lost / 2) and show(_pair < 0 * _lost)


@theorem
def with_zero_limit_speed_the_pair_energy_tends_to_E():
    """If h <= delta and c <= delta then E - delta <= E_pair <= E + delta. (chazy step 6.)

    h is the leaver's kinetic energy in the Jacobi split; 'relative speed -> 0' is h -> 0, and
    c -> 0 as the far body recedes, so E_pair -> E.
    """
    with given(
        _pair == _energy - _outer + _pull,
        _outer >= 0,
        _pull >= 0,
        _outer <= _delta,
        _pull <= _delta,
    ):
        return show(_pair <= _energy + _delta) and show(_pair >= _energy - _delta)


@theorem
def a_bounded_spin_and_a_vanishing_radial_speed_vanish_the_relative_speed():
    """If R_k'^2 <= eps1 and j^2 / R_k^2 <= eps2 then the full relative speed squared is <= eps1 +
    eps2.

    The leaver's speed relative to the pair centre is |v_rel|^2 = R_k'^2 + j^2 / R_k^2 (radial
    plus tangential); j is the bounded spin (chazy (ii-spin), d-free). With R_k' -> 0 (P2) and j
    bounded over R_k -> infinity, j^2 / R_k^2 -> 0, so |v_rel| -> 0.
    """
    with given(
        _radial2 <= _eps1,
        _spin2 / _far**2 <= _eps2,
        _far > 0,
    ):
        return show(_radial2 + _spin2 / _far**2 <= _eps1 + _eps2)


# ============================================================ 3. the O shape


@theorem
def a_return_to_the_section_bounds_the_size():
    """At a return of the far body to R_k = S1 the size is at most S1 + a: S <= R_k + a = S1 + a.

    So a returning orbit has S <= S1 + a at infinitely many times, i.e. liminf S <= S1 + a <
    infinity. This is the O1 half of kind O.
    """
    with given(
        _size <= _far + _gap_a,
        _far == _section,
    ):
        return show(_size <= _section + _gap_a)


@theorem
def a_peak_past_every_bound_takes_the_size_past_every_bound():
    """For each bound B, a visit peak M >= B + a with the size S >= M - a gives S >= B.

    So an unbounded subsequence of peaks (O2) makes the size take values past every bound, i.e.
    limsup S = infinity. This is the O2 half of kind O; uniform in B. The shift a is the geometry
    S >= R_k - a, not S >= R_k.
    """
    with given(
        _peak >= _bound + _gap_a,
        _size >= _peak - _gap_a,
    ):
        return show(_size >= _bound)


# ============================================================ 4. sharpness of the O clauses


@theorem
def neither_o1_nor_o2_alone_pins_the_class_o():
    """Over the three feasible patterns, no single clause of O separates kind O from the rest.

    Kind O is 'limsup S = infinity AND liminf S < infinity'. The predicate 'limsup S = infinity'
    (what O2 alone gives) is true for kind P too; the predicate 'liminf S < infinity' (what O1
    alone gives) is true for kind B too. So a certificate carrying only one of O1, O2 is not a
    kind-O certificate: both are needed. (The two textbook sorrys of the chazy leaf carry the
    reading that these predicates are the limits of S.)
    """
    patterns = [(sup, inf) for sup, inf in product("fi", repeat=2) if (sup, inf) != ("f", "i")]

    def is_o(p):
        return p == ("i", "f")

    def limsup_infinite(p):
        return p[0] == "i"

    def liminf_finite(p):
        return p[1] == "f"

    o2_alone_meets_p = any(limsup_infinite(p) and not is_o(p) for p in patterns)
    o1_alone_meets_b = any(liminf_finite(p) and not is_o(p) for p in patterns)
    return o2_alone_meets_p and o1_alone_meets_b


# ============================================================ 5. the two readings


@theorem
def the_total_reading_is_the_promise_reading_plus_clearance():
    """The total reading S+ is the promise reading S together with the clearance C.

    The promise reading S(V) hands the verifier an x it may assume is in the domain D0 (E < 0,
    NOHIT, no positive-speed escape); there NOHIT is in the domain, so every floor row is DOM
    (t1-hypothesis-ledger Lemma U). The total reading S+(V) = S(V) and C(V) additionally requires
    the verifier to produce NOHIT. Over the truth table there is exactly one accepting row of S+,
    and (S true, C false) is a consistent non-accepting pair: S alone is not enough (t1 Lemma 4,
    the V_BAD counterexample). For the P certificate the clearance is P3; for the O certificate it
    is the floor row of O1 and O3.
    """
    table = [(s, c) for s in (True, False) for c in (True, False)]
    accepts = sum(1 for s, c in table if s and c)
    gap = any(s and not c for s, c in table)
    return accepts == 1 and gap


# ============================================================ the imported / open steps


@theorem
def p1_admissible_crossing_and_hypothesis_a():
    """P1: the orbit has an admissible outward crossing of R_k = S >= S0 with inner gap <= a, and
    the pair {i,j} it leaves is the one bound at late times (hypothesis A). Open (p1 leaves)."""
    return sorry(
        "P1: an admissible last outward crossing + hypothesis A (p1-zero-speed-iff-gap-zero); open"
    )


@theorem
def p2_delta_zero_is_the_critical_shot():
    """P2 = H16: Delta = R_k' - v* = 0 at that crossing makes the shot the critical one.

    By H16 (notes 15 and 16) the critical shot has R_k -> infinity, R_k' -> 0, and the inner pair
    stays in the note-16 compact family. This is the clause that turns 'equality at the escape
    threshold' into 'relative speed -> 0'. Open, a hand proof under review (p1/p2 leaves)."""
    return sorry(
        "P2 = H16: Delta = 0 at an admissible crossing gives the critical shot, R_k -> infinity,"
        " R_k' -> 0; notes 15 and 16 (p1-zero-speed, p2-equality leaves); open"
    )


@theorem
def p3_tail_clearance_is_the_hidden_clearance_c():
    """P3 = the hidden clearance C: the tail past the crossing clears the floor d (every gap > d
    for all t). This is t1-hypothesis-ledger row P3.FLOOR_TAIL, class C, OPEN. In the promise
    reading S it is DOM; in the total reading S+ the certificate must produce it. Open."""
    return sorry(
        "P3 tail clearance = the hidden clearance C on the binary left behind"
        " (p3-strict-limit-clearance; t1-hypothesis-ledger P3.FLOOR_TAIL); open"
    )


@theorem
def o1_infinite_returns():
    """O1: the orbit returns to the section R_k = S1 at times tending to infinity, with all gaps
    >= d throughout. Open (existence of the returns for a given rational start)."""
    return sorry("O1: the orbit returns to the section R = S1 infinitely often, gaps >= d; open")


@theorem
def o2_divergent_peaks():
    """O2: a subsequence of the visit peaks diverges, at times tending to infinity. Open."""
    return sorry("O2: a subsequence of visit peaks is unbounded, at times -> infinity; open")


@theorem
def o3_valid_transitions():
    """O3: every compact transition is valid -- the visits lie on one orbit, with all gaps >= d,
    and the return times tend to infinity. Open."""
    return sorry("O3: the compact transitions are valid, gaps >= d, same orbit; open")


# ============================================================ the two compositions


@theorem
def p1_p2_p3_imply_p():
    """The composition P1 & P2 & P3 => P (kind P), with the shape of the partition.

    P1 exhibits the admissible crossing on the orbit and the pair {i,j} bound at late times
    (hypothesis A). P2's Delta = 0 gives the critical shot (H16): R_k -> infinity, R_k' -> 0, the
    pair within a. Then S -> infinity
    (`a_far_body_leaving_a_bound_pair_takes_the_size_past_every_bound`), the pair has
    E_pair <= E / 2 < 0 (`the_bound_pair_has_a_negative_pair_energy`), the relative speed -> 0
    (`a_bounded_spin_and_a_vanishing_radial_speed_vanish_the_relative_speed`), and E_pair -> E
    (`with_zero_limit_speed_the_pair_energy_tends_to_E`); P3 makes the tail a genuine non-hitting
    orbit (the clearance C). By (b),(c) of r2-g9-t3-chazy-partition this is exactly kind P: one
    fixed bound pair + a leaver with relative speed -> 0. Conditional on P1, P2, P3.
    """
    return (
        the_size_is_within_a_of_the_far_body_distance()
        and a_far_body_leaving_a_bound_pair_takes_the_size_past_every_bound()
        and the_bound_pair_has_a_negative_pair_energy()
        and with_zero_limit_speed_the_pair_energy_tends_to_E()
        and a_bounded_spin_and_a_vanishing_radial_speed_vanish_the_relative_speed()
        and p1_admissible_crossing_and_hypothesis_a()
        and p2_delta_zero_is_the_critical_shot()
        and p3_tail_clearance_is_the_hidden_clearance_c()
    )


@theorem
def p1_and_p2_imply_p_in_the_promise_reading():
    """Inside Q the promise NOHIT holds for all t, so P1 & P2 alone already give kind P.

    The same size transfer as `p1_p2_p3_imply_p` needs only R_k -> infinity (P2) and the pairing
    (P1); the pair never hits by the promise. P3 is needed only for the finite, self-contained
    certificate of the total reading (the clearance C). Conditional on P1, P2.
    """
    return (
        the_size_is_within_a_of_the_far_body_distance()
        and a_far_body_leaving_a_bound_pair_takes_the_size_past_every_bound()
        and p1_admissible_crossing_and_hypothesis_a()
        and p2_delta_zero_is_the_critical_shot()
    )


@theorem
def o1_o2_o3_imply_o():
    """The composition O1 & O2 & O3 => O (kind O), with the shape of the partition.

    O1's returns give S <= S1 + a infinitely often, so liminf S <= S1 + a < infinity
    (`a_return_to_the_section_bounds_the_size`). O2's diverging peaks give, for every bound B, a
    time with S >= B, so limsup S = infinity
    (`a_peak_past_every_bound_takes_the_size_past_every_bound`). O3 makes the returns genuine (one
    orbit, gaps >= d, times -> infinity). Hence limsup S = infinity and liminf S < infinity, which
    is kind O. Conditional on O1, O2, O3.
    """
    return (
        a_return_to_the_section_bounds_the_size()
        and a_peak_past_every_bound_takes_the_size_past_every_bound()
        and o1_infinite_returns()
        and o2_divergent_peaks()
        and o3_valid_transitions()
    )


@theorem
def o1_and_o2_imply_o_in_the_exact_reading():
    """Read as exact statements about the orbit, O1 & O2 alone give kind O.

    The two scalar transfers need no certificate: O1's returns give liminf S < infinity and O2's
    diverging peaks (at times -> infinity) give limsup S = infinity. O3 is needed only so that the
    certified forms of O1 and O2 are sound and finite. Conditional on O1, O2.
    """
    return (
        a_return_to_the_section_bounds_the_size()
        and a_peak_past_every_bound_takes_the_size_past_every_bound()
        and o1_infinite_returns()
        and o2_divergent_peaks()
    )


@theorem
def the_partition_and_the_two_compositions():
    """The partition Q = B |_| P |_| O (imported, and the case-split model) and the two
    compositions P1&P2&P3 => P and O1&O2&O3 => O hold with the partition's own shapes.

    Hence the sub-node certificates of P and of O produce exactly the classes they must: node Q's
    OPEN badge is the DECISION only (`what_is_left_is_open`), never the partition. With the spine's
    B |_| P |_| O = Q, the parent's sole open leaf remains the single sorry
    `what_is_left_is_open`. Neither composition uses H (join J-E).
    """
    return (
        the_three_kinds_are_proved()
        and the_partition_is_the_limsup_liminf_split()
        and p1_p2_p3_imply_p()
        and o1_o2_o3_imply_o()
        and p1_and_p2_imply_p_in_the_promise_reading()
        and o1_and_o2_imply_o_in_the_exact_reading()
        and neither_o1_nor_o2_alone_pins_the_class_o()
        and the_total_reading_is_the_promise_reading_plus_clearance()
    )
