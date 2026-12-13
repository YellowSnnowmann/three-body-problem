"""Lemma b4-o-oscillatory-arithmetic-decision: the effective height/degree alternative for x0.

The hand proof is b4-o-oscillatory-arithmetic-decision.md. Nothing here models the three-body
flow: the crossing, the near-circular measure H_k, the Zariski closure V_x0 and the note-182
exclusion are NOT represented. What is checked, in exact rational arithmetic with no float:

  1. the note-182 threshold, read as an exponent e = 1/2 + delta with delta in (0, 1/2), sits
     strictly between the marginal rate 1/2 and the parabolic rate 3/2 (part 2, md section 3);
     so the note-182 band ecc < R^(-e) never reaches the parabolic circular end (md section 3);
  2. the Liouville denominator lemma in cleared form: (a q - b p)^2 >= 1 for distinct rationals
     (part 3, md section 4);
  3. the crossing trichotomy (<, =, >) is an exhaustive disjoint partition, and the note-182
     exclusion covers only part of the '<' class, never the '=' (exactly circular) class
     (part 4, md section 3);
  4. a sound exclusion is not a decision: exhaustive over finite models (part 5, md section 2);
  5. the orbit-closure dichotomy: V_x0 equals the level M_c or is a proper subset, exhaustively
     (part 6, md section 5).

Joins by reading (no program checks them), also in the md:
  J-mon the map x -> R^(-x) is strictly decreasing for R > 1, so exponent order reverses;
  J-182 note 182 sections 1, 3, 4 (read): the exclusion, its ineffectiveness, its non-coverage;
  J-41 note 41 (read): eccentricity of order R^(-3/2) is allowed on the parabolic circular end;
  J-clo CORE-c4-t3 sections 4.2, 4.3 and S2/S3: H0(M_c) and A1 are open;
  J-ren o7 Lemma 3 and note 143 section 6: the L-isometry is a renormalisation with no fixed
        point (the heights are not constant).
Sources read in this repo: o7-rational-start-on-the-infinite-orbit.md,
r2-g8-o-rational-start-in-N.md, CORE-c4-t3.md, note 182, note 143, note 41, o1, o6,
b4-o-oscillatory-cycle-calculus.md, b4-o-oscillatory-cycle-rational-entry.md,
b4-o-oscillatory-real-notes143.md, b4-o-oscillatory-arithmetic-nonwandering.md. No float run.
"""

from fractions import Fraction as Q
from itertools import combinations

from chemlean import *

# ------------------------------------------------------ 1. note 182 thresholds (md section 3)
# note 182 replaces the eccentricity lower bound eta at a record crossing by R^(-1/2-delta),
# delta in (0, 1/2) and ineffective. note 41 allows eccentricity of order R^(-3/2) on the
# parabolic circular end. Compare the exponents e = 1/2 + delta.

DELTA_CASES = [Q(1, 8), Q(1, 4), Q(1, 3), Q(4, 9), Q(1, 2) - Q(1, 100)]


@theorem
def the_182_threshold_exponent_lies_between_the_two_rates():
    """For every delta in (0, 1/2) the exponent e = 1/2 + delta satisfies 1/2 < e < 3/2.

    With J-mon (R^(-x) decreasing in x), R^(-e) lies strictly between the marginal rate
    R^(-1/2) and the parabolic rate R^(-3/2) for R > 1. So the note-182 excluded band,
    ecc < R^(-e), is strictly inside the band ecc < R^(-1/2) and never reaches the parabolic
    end where eccentricity of order R^(-3/2) is allowed (J-41)."""
    return all(0 < d < Q(1, 2) and Q(1, 2) < Q(1, 2) + d < Q(3, 2) for d in DELTA_CASES)


@theorem
def a_smaller_delta_gives_a_weaker_bound():
    """For 0 < d2 < d1 < 1/2 we have e1 = 1/2 + d1 > e2 = 1/2 + d2, so by J-mon
    R^(-e1) < R^(-e2): a smaller delta (weaker bound) excludes a smaller eccentricity band.

    The note-182 delta is ineffective (J-182): it is not a computable function of the height and
    degree bounds, so the band it excludes cannot be evaluated at a given x0. No fixed rational
    delta replaces it without loss, so the alternative is not a decision procedure (md s.2)."""
    return all(
        (Q(1, 2) + d1) > (Q(1, 2) + d2) for d2 in DELTA_CASES for d1 in DELTA_CASES if d1 > d2
    )


# ------------------------------------------- 2. the Liouville denominator lemma (md section 4)


def cleared_gap_squared(a, b, p, q):
    """(b q)^2 (a/b - p/q)^2 = (a q - b p)^2, exactly, for integers a,b,p,q, b,q > 0."""
    m = a * q - b * p
    return m * m


@theorem
def distinct_fractions_are_far_apart_in_cleared_form():
    """For integers a,b,p,q with b,q > 0 and a/b != p/q: (a q - b p)^2 >= 1.

    So |a/b - p/q| >= 1/(b q): a fixed rational of denominator b is at distance at least
    1/(b q_k) from an approximant of denominator q_k. The note gives no bound on q_k (the
    precision grows with the prefix), so the comparison of this gap with the shrinking band
    R^(-e) does not close (md section 4). Exact integer samples."""
    cases = [
        (1, 2, 1, 3),
        (5, 7, 2, 3),
        (-4, 9, 1, 9),
        (7, 5, 9, 5),
        (0, 1, 1, 10**6),
        (-1, 10**6, 1, 10**6),
    ]
    ok = True
    for a, b, p, q in cases:
        m = a * q - b * p
        ok = ok and (m != 0) and (cleared_gap_squared(a, b, p, q) >= 1)
    return ok


# --------------------------------------------- 3. the crossing trichotomy (md section 3)


@theorem
def the_crossing_trichotomy_is_exhaustive():
    """For a threshold and a finite set of crossings, the classes {H < thr}, {H = thr},
    {H > thr} partition the crossings (disjoint, covering).

    The note-182 exclusion covers the near-circular part of {H < thr} only; the exactly
    circular class {H = thr} (H = 0), which is the task's "exact zero", is the class note 182
    does not reach (md section 3, branch B). Finite model, H values 0..5, thr = 3."""
    universe = range(6)
    thr = 3
    lo = {x for x in universe if x < thr}
    eq = {x for x in universe if x == thr}
    hi = {x for x in universe if x > thr}
    return lo | eq | hi == set(universe) and not (lo & eq) and not (eq & hi) and not (lo & hi)


# ------------------------------- 4. a sound exclusion is not a decision (md section 2)


@theorem
def a_sound_exclusion_need_not_be_a_decision():
    """Over a finite instance set, call a criterion E a sound exclusion when E(x) implies
    not Record(x) for every x, and a decision when also not Record(x) implies E(x). There
    exist sound exclusions that are not decisions (E identically false, whenever Record is
    non-empty), so soundness alone never decides the two-valued question.

    This is the logical shape of note 182: it excludes (sound) but never admits (not complete).
    A decision of "x0 in Osc" or "x0 in B/P" needs the missing completeness direction."""
    universe = range(3)
    n = len(universe)
    gap_exists = False
    for rec_mask in range(2**n):
        record = {x for x in universe if (rec_mask >> x) & 1}
        for e_mask in range(2**n):
            excluded = {x for x in universe if (e_mask >> x) & 1}
            sound = all((x not in excluded) or (x not in record) for x in universe)
            complete = all((x in excluded) or (x in record) for x in universe)
            if sound and not complete:
                gap_exists = True
    return gap_exists


# ------------------------------------ 5. the orbit-closure dichotomy (md section 5)


@theorem
def the_orbit_closure_is_full_or_proper():
    """Let the level M_c be a finite set and let V (the Zariski closure of the orbit of a
    rational x0) range over its subsets. Every V is either M_c itself or a proper subset, and
    the two classes are complementary and non-overlapping.

    The algebraic-orbit-closure route (J-clo) asks which case holds: V_x0 = M_c is the
    Zariski-dense case (decided only by H0(M_c), open); V_x0 proper confines the orbit to a
    thin variety. Neither case is decided here."""
    M = set(range(4))
    subsets = [set(c) for r in range(len(M) + 1) for c in combinations(M, r)]
    return all(s == M or s < M for s in subsets) and all(not (s == M and s < M) for s in subsets)


# ------------------------------------------------------ the named joins (md sections 3 to 6)


@theorem
def the_note_182_exclusion():
    """J-182: note 182 sections 1, 3, 4. For a fixed pair with positive rational masses,
    algebraic starts of bounded degree and polynomial height whose limiting binary is near
    circular (transverse spin below R^(-1/2-delta)) cannot be the record crossing. Read, not
    rechecked here; its delta is ineffective (section 1) and it does not cover the exactly
    circular parabolic end (section 3)."""
    return sorry(
        "J-182: note 182's exclusion of bounded-height/degree near-circular algebraic starts "
        "from the record crossing (read, not rechecked). Necessary only; ineffective delta."
    )


@theorem
def the_note_182_delta_is_ineffective():
    """J-182: note 182 section 1 says the value of delta is ineffective and may depend on the
    height and degree bounds. No computable delta(H_alg, D) is supplied, so the excluded band
    cannot be evaluated at a given x0. This is not arithmetic; it is the missing effectiveness
    (T2/T3 of LEAF_B.md), a hand/logical step."""
    return sorry(
        "J-182-eff: delta is ineffective and height/degree dependent (note 182 section 1); no "
        "computable threshold, so the height/degree alternative is not a decision procedure."
    )


@theorem
def the_exactly_circular_end_is_uncovered():
    """J-41/J-182: note 182 section 3 says the new threshold R^(-1/2-delta) still does not
    cover the exactly circular parabolic regime, where note 41 allows eccentricity of order
    R^(-3/2). The task's branch B ("identify an exact zero with a verified safe return") is
    exactly this uncovered regime, and it needs the P2 equality (no interval test) or an
    invariant-circle certificate. Open."""
    return sorry(
        "J-circ: note 182 section 3 does not cover the exactly circular parabolic end "
        "(ecc ~ R^(-3/2), note 41). Branch B needs P2 equality or an invariant circle; open."
    )


@theorem
def the_zariski_density_decision():
    """J-clo: CORE-c4-t3 sections 4.2, 4.3. H0(M_c) ("no rational start of X has a
    Zariski-dense orbit") and A1 ("Z_all(M_c) is closed and proper") are open. So the
    algebraic-orbit-closure route of md section 5 does not decide whether V_x0 = M_c. Open."""
    return sorry(
        "J-clo: H0(M_c) / A1 (CORE-c4-t3 sections 4.2-4.3) are open; the orbit-closure route "
        "does not decide the case for any rational x0."
    )


@theorem
def renormalization_has_no_fixed_point():
    """J-ren: o7 Lemma 3 and note 143 section 6. The isometry of note 143 section 6 works only
    up to an L-isometry, and the heights are not constant (the bindings tend to zero), so it is
    not a fixed point of a single map. There is no renormalisation fixed point to iterate, so
    the renormalisation route to a decision is not available."""
    return sorry(
        "J-ren: the note-143 section 6 isometry is a renormalisation with no single fixed point "
        "(bindings are not constant); no fixed point to iterate. Hand join from o7 Lemma 3."
    )


@theorem
def the_positive_certificate():
    """The positive branch: an exact rational x0 with Osc(x0) and a first-return rule N (nodes
    O1, O2, O3), giving the exact level and prescription. This is the full dynamical machinery
    (b4-o-oscillatory-cycle-rational-entry section 6, r44), not arithmetic. Open for every x0."""
    return sorry(
        "O1-O3: a rational x0 with Osc(x0) and a first-return null semialgebraic N carrying a "
        "binding contraction (b4-o-oscillatory-cycle-rational-entry r44). Open."
    )


# ---------------------------------------------------------------------------- the chains


@theorem
def the_arithmetic_alternative_is_not_decided_by_note_182():
    """Neither branch of the task's alternative is decided by note 182 alone.

    Branch A (separate every bounded-height algebraic start from the near-circular crossings)
    fails on two counts: the delta is ineffective (J-182-eff), and the exclusion is necessary
    only (a_sound_exclusion_need_not_be_a_decision). Branch B (an exact zero with a verified
    safe return) is the exactly circular end, which note 182 does not cover (J-circ). The
    orbit-closure and renormalisation combinations are open (J-clo, J-ren), and the positive
    certificate is O1-O3 (the_positive_certificate)."""
    return (
        the_182_threshold_exponent_lies_between_the_two_rates()
        and a_smaller_delta_gives_a_weaker_bound()
        and distinct_fractions_are_far_apart_in_cleared_form()
        and the_crossing_trichotomy_is_exhaustive()
        and a_sound_exclusion_need_not_be_a_decision()
        and the_orbit_closure_is_full_or_proper()
        and the_note_182_exclusion()
        and the_note_182_delta_is_ineffective()
        and the_exactly_circular_end_is_uncovered()
        and the_zariski_density_decision()
        and renormalization_has_no_fixed_point()
        and the_positive_certificate()
    )


# Prints:
#
#     b4-o-oscillatory-arithmetic-decision: 6 exact checks, 6 named joins/sorries
@main
def go():
    print("b4-o-oscillatory-arithmetic-decision: 6 exact checks, 6 named joins/sorries")
