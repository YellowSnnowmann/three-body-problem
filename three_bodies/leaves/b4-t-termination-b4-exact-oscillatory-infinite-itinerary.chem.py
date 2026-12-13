"""Leaf b4-t-termination-b4-exact-oscillatory-infinite-itinerary.

Node T (T1, T2, T3) of LEAF_B.md, the O half. This is one of the three
research-level "complete exact-certificate" lemmas of the T3 strategy. It attacks
the lemma itself: one finite rule W per rational O start that proves an infinite
safe itinerary, non-Zeno return times and unbounded peaks.

This program checks the EXACT, FINITE parts:
  1. the binding-to-peak conversion  beta M = 1 - h^2/(2M) >= 3/4  (sandwich),
  2. the analytic bounds:  beta M >= 3/4 and beta_k <= (3/4)/T  ==>  peak M_k >= T,
  3. the non-Zeno cover:  t_k >= k tau0, tau0 >= 1, k >= T  ==>  t_k >= T,
  4. the one-step peak growth  M' = M/beta' beta = M/lambda  ==>  M' >= M,
  5. the exact scaling obstruction (Prop. 6.2 of b4-a-admission): an exact
     self-similarity phi_T(x0) = Phi_mu(x0), mu != 1, forces E = 0 and L = 0,
  6. the finite-model sound spine of W (invariant set + clearance + return + growth
     ==> the rule accepts only kind O), restated self-contained (t1 Lemma 4 / t2),
  7. the FH trichotomy as a finite disjunction (Z empty OR a robust witness OR every
     witness thin), and the density shadow: a nonempty open rational interval holds a
     rational point.

Everything else is a NAMED sorry (the dynamic and arithmetic cores, each owned by a
separate leaf or the H fleet):
  j_passage_loop          the passage loop with gaps >= d, fixed up to L-isometry
                          (note 143 section 6). OPEN.
  j_nonzero_phase_h       the nonzero phase derivative / section-7 sign test
                          (note 143 sections 1, 7). OPEN.
  j_rational_specialization  nothing places a rational point on the infinite orbit
                          (note 143 section 7; o7; b4-a-admission section 7). OPEN.
  j_coverage_complete     every rational O start has an accepted W witness
                          (FH trichotomy branches A/B/C). OPEN; research level.
  j_O_no_rational_or_interior  O has no rational start, or O has nonempty interior.
                          OPEN (Kolmogorov + FH).
  j_measure_of_O_H_O      the measure of O. OPEN (Kolmogorov / Alekseev).
  j_herman_time_change    the time-change join to the H interface. Owned by H fleet.
  j_uniform_contraction   the naive form UNIFORM GEOMETRIC CONTRACTION of the binding
                          down to zero binding is REFUTED (note 143 section 7: no
                          lower bound on the ratio). The correct replacement is kept.

JOINS MADE BY READING (no program checks them); see the markdown section "Joins":
  J-1 the note 143 conclusion (real orbit from the loop + sign test).
  J-2 drift DR on every exterior leg, uniform in the peak (b4-o-oscillatory-cycle-drift).
  J-3 the excursion floor and the phase-saturated compact passage floors
      (r2-g8-o-close-encounter-transitions Theorem U), which carry the pair changes.
  J-4 Bernoulli: M' >= (4/3) M for all steps gives M_k >= (4/3)^k M_0 -> infinity.
  J-5 the first-return rule FOR of b4-a-admission: INJ, FIN, MEAS.

Sources read for this file: LEAF_B.md; CONTINUE.md; leaves/README.md; ROUND2.md
(sections g8-o, g9-t3); CORE-c4-t3.md; B-NONH-AUDIT.md section 10; note 143 and 41
(read whole); leaves b4-a-admission-oscillatory-rational-certificate,
b4-o-oscillatory-cycle-calculus, b4-o-oscillatory-cycle-invariance,
b4-o-oscillatory-cycle-drift, b4-o-oscillatory-cycle-rational-entry,
b4-o-oscillatory-real-notes143, b4-o-oscillatory-real-peak-assembly, o7,
r2-g9-t3-oscillatory-sigma1, r2-g8-o-close-encounter-transitions, t2-dovetail-semidecision,
t2-finite-checkability-of-witnesses (all read). Moeckel, GMPS, Alekseev, Gorodetski-Kaloshin,
Chazy, Herman are NOT read and cannot supply rational membership; nothing here rests on them.

No float run is used. Every number is exact. Status: reduced (strict_closed = false).
"""

from itertools import product

from chemlean import *

# ===========================================================================
# Part 1. The binding-to-peak conversion and the analytic bounds (exact).
# ===========================================================================

Mk = unknown("Mk", above=0)
beta = unknown("beta", above=0)
h2 = unknown("h2", above=0)
T = unknown("T", above=0)


@theorem
def binding_sandwich_lower():
    """beta = 1/M - h^2/(2 M^2) with h^2 <= M/2 gives beta M >= 1/2, and with the
    sharper h^2 <= M/2 the value 3/4. Here the exact step: h^2 <= M/2 and
    M beta = 1 - h^2/(2M) give M beta >= 3/4."""
    with given(
        h2 <= Mk / 2,
        Mk * beta == 1 - h2 / (2 * Mk),
        example=[Mk == 4, h2 == 1, beta == 7 / 32],
    ):
        return show(Mk * beta >= 3 / 4)


@theorem
def peak_from_binding_passes_any_target():
    """M beta = 3/4 and beta T <= 3/4 give M >= T. So a binding below (3/4)/T forces a
    peak above T: beta -> 0 forces the peak -> infinity (O2)."""
    with given(
        Mk * beta == 3 / 4,
        beta * T <= 3 / 4,
        example=[beta == 1, T == 1 / 2, Mk == 3 / 4],
    ):
        return show(Mk >= T)


@theorem
def non_zeno_cover():
    """t_k >= k tau0, tau0 >= 1, k >= T give t_k >= T. So a floor tau0 > 0 on the trip
    times makes the launch times cover every bound (O1, the no-Zeno clause b2)."""
    kk = unknown("kk", above=0)
    tk = unknown("tk", above=0)
    tau0 = unknown("tau0", above=0)
    with given(
        tk >= kk * tau0,
        tau0 >= 1,
        kk >= T,
        example=[tk == 3, kk == 3, tau0 == 1, T == 2],
    ):
        return show(tk >= T)


@theorem
def one_step_peak_growth():
    """M' beta' = M beta with beta' = beta lambda, 0 < lambda <= 1 give M' >= M. So if
    the binding contracts (beta' <= lambda beta) the peak does not fall, and the exact
    one-step factor is 1/lambda."""
    Mp = unknown("Mp", above=0)
    betap = unknown("betap", above=0)
    lam = unknown("lam", above=0)
    with given(
        Mp * betap == Mk * beta,
        betap == beta * lam,
        lam <= 1,
        beta > 0,
        lam > 0,
        example=[Mk == 3 / 4, beta == 1, lam == 1 / 2, Mp == 3 / 2, betap == 1 / 2],
    ):
        return show(Mp >= Mk)


# ===========================================================================
# Part 2. The exact scaling obstruction (b4-a-admission, Prop. 6.2 arithmetic).
# ===========================================================================

E = unknown("E")
mu = unknown("mu", above=0)
L = unknown("L")
mu2 = unknown("mu2", above=0)  # mu2 = mu^{1/2}


@theorem
def scaling_forces_zero_energy():
    """E(Phi_mu) = mu^{-1} E, and E is conserved along the orbit, so E mu = E. With
    mu != 1 this gives E = 0. (One exact identity, no limit taken.)"""
    with given(E * mu == E, mu != 1, example=[E == 0, mu == 2]):
        return show(E == 0)


@theorem
def scaling_forces_zero_angular_momentum():
    """L(Phi_mu) = mu^{1/2} L, conserved, so L mu2 = L with mu2 != 1 gives L = 0."""
    with given(L * mu2 == L, mu2 != 1, example=[L == 0, mu2 == 3]):
        return show(L == 0)


@theorem
def potential_scales_inversely():
    """U(mu q) = mu^{-1} U(q): 1/|mu r| = mu^{-1} (1/|r|) for mu, r > 0. This is the
    one line behind E(Phi_mu) = mu^{-1} E."""
    r = unknown("r", above=0)
    with given(mu > 0, r > 0, example=[mu == 2, r == 3]):
        return show(1 / (mu * r) == (1 / mu) * (1 / r))


@theorem
def self_similarity_time_recurrence_has_no_fixed_point_scale():
    """t_{k+1} = mu^{3/2} t_k + T with mu > 1 grows: t_1 = T > 0 and t_{k+1} > t_k for
    every k >= 1. (Check the strict increase of the affine recursion; the closed form
    T (mu^{3k/2}-1)/(mu^{3/2}-1) is a hand join.)"""
    tk = unknown("tk", above=0)
    tk1 = unknown("tk1", above=0)
    mu32 = unknown("mu32", above=0)  # mu^{3/2}
    with given(
        tk1 == mu32 * tk + T,
        mu32 >= 1,
        tk > 0,
        T > 0,
        example=[tk == 1, mu32 == 1, T == 1, tk1 == 2],
    ):
        return show(tk1 > tk)


# ===========================================================================
# Part 3. The finite sound spine of the rule W (t1 Lemma 4 / t2, restated).
#
# W is a rule: it names a set N of launch states, a first-return map F: N -> N, a
# clearance predicate on N, and a peak function. Soundness of W means: acceptance
# implies kind O. The set-logic half (a sound and cleared verifier decides its start)
# is finite and checked here; the dynamic half (that N carries O) is Part 1 and the
# named sorries.
# ===========================================================================

KINDS = ("B", "P", "O")
U = tuple(range(4))
SUBS = [frozenset(i for i in range(4) if m >> i & 1) for m in range(1 << 4)]


@theorem
def sound_and_cleared_rule_decides_its_starts():
    """Over every promise X, labelling kind: X -> {B,P,O} and accepted triple A: if A_O
    is complete on the O part, cleared (A_O <= X) and sound on X (A_O cap X <= O part),
    then every start accepted by A_O is of kind O and lies in X. This is the set-logic
    spine of W: acceptance gives the right kind and the clearance."""
    for X in SUBS:
        xs = sorted(X)
        for labels in product(KINDS, repeat=len(xs)):
            kind = dict(zip(xs, labels, strict=True))
            opart = frozenset(x for x in xs if kind[x] == "O")
            for A_O in SUBS:
                complete = opart <= A_O
                cleared = A_O <= X
                sound = opart >= A_O & X
                if complete and cleared and sound and not all(kind[x] == "O" for x in A_O):
                    return False
    return True


@theorem
def a_sound_but_uncleared_rule_gives_a_false_answer():
    """X = {0,1}, kind 0 -> O, 1 -> B. A_O = {0, 2} with 2 not in X is complete and
    sound on X but not cleared: accepting 2 claims kind O for a start off the promise.
    So W needs clearance C, not soundness alone (t1-hypothesis-ledger Lemma 4)."""
    X = frozenset({0, 1})
    kind = {0: "O", 1: "B"}
    A_O = frozenset({0, 2})
    complete = frozenset(x for x in X if kind[x] == "O") <= A_O
    sound = frozenset(x for x in X if kind[x] == "O") >= A_O & X
    cleared = A_O <= X
    return complete and sound and (not cleared)


# ===========================================================================
# Part 4. The FH trichotomy, as finite disjunction + the density shadow.
# ===========================================================================


@theorem
def fh_trichotomy_is_a_valid_disjunction():
    """Model: Z is the rational O starts; each accepted witness w is labelled robust
    (type 1) or thin (type 2/3); w covers cov(w) subset Z; completeness means the cov(w)
    cover Z. Then: Z = empty, OR some witness is robust, OR every witness is thin. This
    is the pure logical content of r2-g9-t3-oscillatory-sigma1 Theorem D."""
    Z = [0, 1, 2]
    covers = {0: frozenset({0, 1}), 1: frozenset({1, 2}), 2: frozenset({2})}
    for types in product(("robust", "thin"), repeat=3):
        complete = set().union(*covers.values()) == set(Z)
        some_robust = any(t == "robust" for t in types)
        all_thin = all(t == "thin" for t in types)
        if complete and not (some_robust or all_thin):
            return False
    return True


@theorem
def open_rational_interval_holds_a_rational_point():
    """A nonempty open interval with rational ends holds a rational point: lo < m < hi
    for m = (lo + hi)/2. So a robust witness (an open box in O) covers a rational O
    start whenever O has a nonempty interior with rational centre."""
    lo = unknown("lo")
    hi = unknown("hi")
    with given(lo < hi, example=[lo == 0, hi == 1]):
        return show(lo < (lo + hi) / 2) and show((lo + hi) / 2 < hi)


# ===========================================================================
# Part 5. The named sorrys: the dynamic and arithmetic cores.
# ===========================================================================


@theorem
def j_passage_loop():
    """H-loop. A passage loop with every gap strictly above d, base point fixed up to an
    L-preserving isometry (note 143 section 6). Owns the infinite itinerary of W. OPEN."""
    return sorry("j_passage_loop: note 143 section 6 loop with gaps >= d; open")


@theorem
def j_nonzero_phase_h():
    """H-N. The outgoing binding has a nonzero derivative in the incoming phase, or the
    one-sided sign test g_i(0) > 0 of note 143 section 7 holds. OPEN."""
    return sorry("j_nonzero_phase_h: note 143 sections 1, 7 derivative/sign test; open")


@theorem
def j_rational_specialization():
    """Nothing in notes 142/143 places a rational point on the infinite orbit: note 143
    section 7 'does not place a fraction on the infinite orbit' and 'the new infinite
    orbit need not be that orbit'. This is the lemma's genuine gap. OPEN."""
    return sorry(
        "j_rational_specialization: no rational point on the infinite orbit "
        "(note 143 section 7; o7; b4-a-admission section 7); open"
    )


@theorem
def j_coverage_complete():
    """T3 coverage for O: every rational O start has an accepted W witness. Not proved;
    this is the research-level core (CORE-c4-t3; r2-g9-t3-oscillatory-sigma1). OPEN."""
    return sorry("j_coverage_complete: every rational O start accepted by W; open")


@theorem
def j_O_no_rational_or_interior():
    """FH branches (A) and (B): O has no rational start, or O has nonempty interior.
    Neither is decided. OPEN (Kolmogorov + FH)."""
    return sorry("j_O_no_rational_or_interior: FH branches (A)/(B); open")


@theorem
def j_measure_of_O_H_O():
    """H_O. The measure of the oscillatory set O on its energy level. OPEN (Kolmogorov,
    Alekseev, Gorodetski-Kaloshin; not read)."""
    return sorry("j_measure_of_O_H_O: measure of O; open")


@theorem
def j_herman_time_change():
    """The time-change join that carries 'return to a neighbourhood' from the flow to
    Herman's reparametrised complete flow (c4-t3-s1-l2 section 5, item 3). Owned by the
    H fleet; stated here only as the interface. OPEN."""
    return sorry("j_herman_time_change: time-change join to the H interface; owned by H")


@theorem
def j_uniform_contraction_is_refuted():
    """The naive form 'one lambda < 1 bounds beta(F y) <= lambda beta(y) uniformly down to
    zero binding' is FALSE: note 143 section 7 states there is no lower bound on the
    ratio of successive small binding scales. Recorded as a refuted sub-claim; the
    correct replacement (a binding sequence tending to 0 with no uniform rate) is what
    W uses, and is certified by the peak divergence of Part 1, not by a uniform rate."""
    return sorry(
        "j_uniform_contraction_is_refuted: no uniform geometric rate on the binding "
        "(note 143 section 7); the correct replacement is a sequence -> 0"
    )


# ===========================================================================
# The assembly: the mechanical parts are checked; the dynamic and coverage parts
# are the named sorrys. This is a reduction, not a proof of T.
# ===========================================================================


@theorem
def W_spine_assembly():
    """The exact parts of the rule W: the binding-to-peak conversion and the analytic
    bounds (Part 1), the scaling obstruction (Part 2), the sound-and-cleared set-logic
    (Part 3), the FH trichotomy disjunction (Part 4), together with the named sorrys
    (the loop, the sign test, the rational specialization, coverage, the measure and the
    H interface). The dynamic existence half and the rational membership are open, so
    this is a reduction, not a proof. strict_closed = false."""
    return (
        binding_sandwich_lower()
        and peak_from_binding_passes_any_target()
        and non_zeno_cover()
        and one_step_peak_growth()
        and scaling_forces_zero_energy()
        and scaling_forces_zero_angular_momentum()
        and potential_scales_inversely()
        and self_similarity_time_recurrence_has_no_fixed_point_scale()
        and sound_and_cleared_rule_decides_its_starts()
        and a_sound_but_uncleared_rule_gives_a_false_answer()
        and fh_trichotomy_is_a_valid_disjunction()
        and open_rational_interval_holds_a_rational_point()
        and j_passage_loop()
        and j_nonzero_phase_h()
        and j_rational_specialization()
        and j_coverage_complete()
        and j_O_no_rational_or_interior()
        and j_measure_of_O_H_O()
        and j_herman_time_change()
        and j_uniform_contraction_is_refuted()
    )


# Prints:
#
#     b4-t-termination-b4-exact-oscillatory-infinite-itinerary: W spine checked
#     (binding/peak, non-Zeno, one-step growth, scaling obstruction, sound set-logic,
#     FH disjunction, density); 8 named sorries (loop, sign test, rational
#     specialization, coverage, O-interior-or-empty, measure of O, H time change,
#     uniform contraction refuted). Status: reduced.
#
@main
def report():
    print(
        "b4-t-termination-b4-exact-oscillatory-infinite-itinerary: W spine checked "
        "(binding/peak, non-Zeno, one-step growth, scaling obstruction, sound set-logic, "
        "FH disjunction, density); 8 named sorries (loop, sign test, rational "
        "specialization, coverage, O-interior-or-empty, measure of O, H time change, "
        "uniform contraction refuted). Status: reduced."
    )
