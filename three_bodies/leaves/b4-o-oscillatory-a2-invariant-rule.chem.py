"""Lemma b4-o-oscillatory-a2-invariant-rule: the finite rule set N (r3, r4), the checker
soundness CS (r5), and the real-state trip induction over trips (r6). The full statement,
Theorem Z (a semialgebraic rule set cannot carry a Zariski-dense return orbit), the literal
reading, and the exact residual are in the .md.

This program checks the ARITHMETIC of the rule in exact rational form only. No float is used.
What is checked (no source opened for any of it; the pure algebra is a hand step in the .md):

  1. Bernoulli peak growth            M_{k+1} >= lam M_k  =>  M_k >= M_0 (1 + k (lam - 1));
  2. the trip-time lower bound sums    tau_k >= s k - c  =>  t_k - t* >= (s/2)(k^2-k) - c k;
  3. the Zeno exclusion                t_k -> infinity after finitely many trips;
  4. noncompactness contradiction      M_k >= m0 (1 + k (lam-1)) -> infinity against a bound B;
  5. the null-set counting step        n v <= C with v > 0 gives n <= C / v (Poincare overfill);
  6. the binding threshold             mu > 4/3  =>  lambda = 3 mu / 4 > 1;
  7. the contraction-to-growth step    bp Mp >= 3/4, b M <= 1, mu bp <= b => Mp >= (3mu/4) M;
  8. the T0 floor                      T0 < 3/2 against unbounded peaks is impossible;
  9. pointwise-certificate impossibility  a finite orbit sample does not bound the peaks;
 10. the finite reading                a periodic point against geometric growth (Theorem F, new).

JOINS MADE BY READING (no program here checks them; the .md carries the hand proof):

  * J-zar. For a semialgebraic set S, dim S = dim of its Zariski closure, and a semialgebraic
    subset of a D-manifold of dimension D has an open D-cell, of positive flux measure.
    Standard real algebraic geometry (Bochnak-Coste-Roy); QUOTED, not opened. Used in Theorem Z.
  * J-null. A rule set obeying (N1)-(N5) with lambda > 1 has flux measure zero (r2-g8-o-rational-
    start-in-N Theorem 1, READ there; FIN/MEAS/INJ supplied by b4-a-admission-oscillatory-rational-
    certificate Propositions 2.1, 3.1, 4.1). Used in Theorem Z.
  * J-flow. Group law of the autonomous flow, and "an orbit with all gaps >= d on a bounded
    interval continues" (only_a_collision_can_end_the_motion). As t1 join 3.
  * J-force. The visit estimate -2/R^2 <= R'' <= -1/(2R^2) of o2 hypothesis H, from |W| <= C/R^4.
  * J-pi. The o2 rational constants c1 = pi/4 >= 3/4 and C0 = (pi sqrt2/2) S^(3/2) <= (5/2) S^(3/2).
  * J-cont, J-trans. The peak M is continuous at a transversal turn, and the first return to the
    outward section is transversal on the compact pieces used (implicit function theorem).
  * J-meas, J-fub. Borel measurability and finite flux measure, and the null-image fact.
  * J-pi2. "x0's orbit meets N" is Pi-2 over x0 (o7 Lemma 2, r2-g8-o section 6 (iii)).
  * J-period. A finite invariant set of an injective map contains a periodic point (pigeonhole).

SOURCES, read status (see the .md): LEAF_B.md, CONTINUE.md, ROUND2.md, B-NONH-AUDIT.md section 9
(read); the sibling leaves r2-g8-o-finite-cycle-rule, t1-invariant-set-induction, o7, o1, o2, o6,
r2-g8-o-rational-start-in-N, r2-g8-o-close-encounter-transitions, b4-o-oscillatory-cycle-invariance,
b4-o-oscillatory-cycle-checker, b4-o-oscillatory-cycle-calculus,
b4-o-oscillatory-arithmetic-decision, b4-o-oscillatory-b6-hn2-compact-certificate,
b4-a-admission-oscillatory-rational-certificate, b4-a-admission-tail-spin-boundary,
c4-t3-s3-l4-stable-proof-implies-not-herman, c4-t3-s2-l6, CORE-c4-t3 (read).
GMPS, Bochnak-Coste-Roy, Chazy/Sitnikov/Alekseev, Hartman, Moore: quoted, not read; nothing below
rests on them.

The named sorries are: the two textbook joins of Theorem Z (dimension/measure), the cited nullness,
the finite-set pigeonhole, the open residual (ZD) and the checker soundness CS. They are hypotheses
here, not gaps in the arithmetic.
"""

from chemlean import *

# --- 1 and 2. peak growth (Bernoulli) and the quadratic time -----------------------------------

m, m2 = unknown("m"), unknown("m2")
k = unknown("k", above=-1)
m0, lam = unknown("m0", above=0), unknown("lam", above=1)


@theorem
def one_step_of_the_bernoulli_bound():
    """m >= m0 (1 + k (lam - 1)) and m2 >= lam m give m2 >= m0 (1 + (k + 1) (lam - 1))."""
    with given(
        m >= m0 * (1 + k * (lam - 1)),
        m2 >= lam * m,
        k >= 0,
        lam > 1,
        m0 > 0,
        example=[m == 2, m0 == 2, k == 0, lam == 2, m2 == 5],
    ):
        return show(m2 >= m0 * (1 + (k + 1) * (lam - 1)))


@theorem
def the_peak_grows_at_least_linearly():
    """M_{k+1} >= lam M_k with lam > 1 gives M_k >= M_0 (1 + k (lam - 1)) for every k >= 0."""
    return repeats(
        [(m, m2), (m2, lam * m2), (k, k + 1)],
        start=[(m, m0), (m2, lam * m0), (k, 0)],
        keeps=[m >= m0 * (1 + k * (lam - 1)), m2 >= lam * m, k >= 0],
    )


t, tau = unknown("t"), unknown("tau")
n = unknown("n")
s, c = unknown("s", above=0), unknown("c", above=0)


@theorem
def the_time_reached_is_a_quadratic_in_the_number_of_trips():
    """If trip n takes at least s n - c, then t_n >= (s/2)(n^2 - n) - c n. Exact step."""
    return repeats(
        [(t, t + tau), (n, n + 1)],
        start=[(t, 0), (n, 0)],
        keeps=[t >= (s / 2) * (n * n - n) - c * n, n >= 0],
        new=[tau],
        each=[tau >= s * n - c],
    )


@theorem
def the_time_exceeds_any_bound_after_enough_trips():
    """With s (n - 1) >= 2 (c + 1) and n >= 1: t_n >= n. So t_n -> infinity (no Zeno)."""
    with given(
        t >= (s / 2) * (n * n - n) - c * n,
        s * (n - 1) >= 2 * (c + 1),
        n >= 1,
        s > 0,
        c > 0,
        example=[s == 2, c == 1, n == 5, t == 30],
    ):
        return show(t >= n)


# --- 4. noncompactness contradiction -----------------------------------------------------------

B, Mk = unknown("B"), unknown("Mk")


@theorem
def an_unbounded_peak_sequence_meets_every_finite_bound():
    """M_k >= m0 (1 + k (lam - 1)) with lam > 1, m0 > 0: any k with m0 (1 + k (lam - 1)) > B
    has M_k > B. So no single bound B holds on the invariant set (Theorem A of the .md)."""
    with given(
        Mk >= m0 * (1 + k * (lam - 1)),
        m0 * (1 + k * (lam - 1)) > B,
        example=[m0 == 1, k == 4, lam == 2, B == 4, Mk == 6],
    ):
        return show(Mk > B)


# --- 5. the null-set counting step (Poincare overfill) -----------------------------------------

v, C, nv = unknown("v", above=0), unknown("C", above=0), unknown("nv")


@theorem
def too_many_disjoint_copies_overfill_the_set():
    """Disjoint images each of measure v lie in N with finite measure C = mu(N). From n v <= C
    and v > 0, n <= C / v; so n v > C for n > C / v, a contradiction. (Poincare recurrence.)"""
    with given(nv <= C, v > 0, nv == n * v, example=[n == 3, v == 2, C == 10, nv == 6]):
        return show(n <= C / v)


# --- 6 and 7. binding threshold and contraction-to-growth --------------------------------------

mu = unknown("mu", above=0)
M, b, Mp, bp = (unknown(x, above=0) for x in ("M", "b", "Mp", "bp"))


@theorem
def lambda_exceeds_one():
    """mu > 4/3 gives lambda = 3 mu / 4 > 1 (the threshold of the finite cycle rule)."""
    with given(mu > 4 / 3, example=[mu == 2]):
        return show(3 * mu / 4 > 1)


@theorem
def binding_contraction_gives_peak_growth():
    """bp Mp >= 3/4, b M <= 1, mu bp <= b, all positive, give Mp >= (3 mu / 4) M. So lam = 3mu/4."""
    with given(
        bp * Mp >= 3 / 4,
        b * M <= 1,
        mu * bp <= b,
        bp > 0,
        b > 0,
        mu > 0,
        example=[b == 1 / 4, M == 4, bp == 1 / 40, Mp == 30, mu == 9 / 2],
    ):
        return (
            show(4 * bp * Mp >= 3)
            and show(Mp >= 3 / (4 * bp))
            and show(3 / (4 * bp) >= 3 * mu / (4 * b), using=[mu * bp <= b])
            and show(3 * mu / (4 * b) >= 3 * mu * M / 4, using=[b * M <= 1])
            and show(Mp >= 3 * mu * M / 4)
        )


# --- 8. the T0 floor ---------------------------------------------------------------------------

w, cS, T0 = unknown("w", above=0), unknown("cS", above=0), unknown("T0")


@theorem
def a_small_T0_forces_a_bounded_number_of_trips():
    """Trip time between (3/2) w - 5 cS and T0 w, with w = M^(3/2) >= M >= m0 (1 + k (lam-1)).
    If T0 < 3/2 then (3/2 - T0) m0 (lam-1) k <= 5 cS: k is bounded, so an accepted rule has
    T0 >= 3/2 (in fact T0 >= pi/2)."""
    with given(
        (3 / 2) * w - 5 * cS <= T0 * w,
        T0 < 3 / 2,
        w >= m0 * (1 + k * (lam - 1)),
        k >= 0,
        lam > 1,
        m0 > 0,
        example=[w == 4, cS == 1, T0 == 1, m0 == 1, k == 1, lam == 2],
    ):
        return show((3 / 2 - T0) * m0 * (lam - 1) * k <= 5 * cS)


# --- 9. pointwise-certificate impossibility ----------------------------------------------------

K = unknown("K")  # the largest trip index the finite orbit sample reaches


@theorem
def a_finite_orbit_sample_does_not_bound_the_peaks():
    """Suppose a finite sample of the orbit up to trip K has all peaks <= B. Since
    M_j >= m0 (1 + j (lam - 1)), some j > K has M_j > B: the sample does not bound N. Show the
    arithmetic: k > (B / m0 - 1) / (lam - 1) gives m0 (1 + k (lam - 1)) > B."""
    with given(
        m0 > 0,
        lam > 1,
        (lam - 1) * k > B / m0 - 1,
        example=[m0 == 1, lam == 2, B == 5, k == 5],
    ):
        return show(m0 * (1 + k * (lam - 1)) > B)


# --- 10. the finite reading (Theorem F, new) ---------------------------------------------------

Mk2 = unknown("Mk2")


@theorem
def geometric_growth_forbids_a_periodic_point():
    """A periodic point -- M(F^k y) == M(y) for some k >= 1 -- is impossible under (N3) with
    lam > 1 and M(y) > 0: with M = M(y), (N3) gives M(F^k y) >= M (1 + k (lam - 1)) > M. So a
    periodic point has M(F^k y) > M(y), not equal. Exact Bernoulli arithmetic."""
    with given(
        Mk2 >= M * (1 + k * (lam - 1)),
        M > 0,
        lam > 1,
        k >= 1,
        example=[M == 1, lam == 2, k == 1, Mk2 == 3],
    ):
        return show(Mk2 > M)


@theorem
def a_finite_rule_set_is_impossible():
    """(Theorem F, literal reading of "finite" in the task) A finite set N with x0 in N and
    F(N) subset N, F the injective first-return map, has a periodic point (J-period); by
    geometric_growth_forbids_a_periodic_point it cannot obey (N3). So the lemma, read with
    "finite" = a finite set of points, is FALSE. The task's "N is NOT required compact" rules
    this reading out; the real content is the semialgebraic reading (Theorem Z).

    The body below is a CONJUNCTION of the arithmetic theorem and the pigeonhole sorry, i.e.
    the dependency structure; chemlean checks that conjunction, NOT the implication that
    composes them into Theorem F. That composition is the hand proof in the .md."""
    return geometric_growth_forbids_a_periodic_point() and sorry(
        "a finite invariant set of an injective map has a periodic point (J-period, pigeonhole)"
    )


# --- Theorem Z: the semialgebraic rule set is refuted at a Zariski-dense point -----------------


@theorem
def a_semialgebraic_set_has_the_dimension_of_its_zariski_closure():
    """(J-zar) For a semialgebraic set S, dim S = dim of its Zariski closure; and a
    semialgebraic subset of the D-manifold Sigma of dimension D, whose Zariski closure has
    dimension D, contains an open D-cell of Sigma, of positive flux measure. Standard real
    algebraic geometry (Bochnak-Coste-Roy), QUOTED not opened."""
    return sorry(
        "dim(semialgebraic) = dim(Zariski closure); full Zariski dimension gives an open cell"
    )


@theorem
def the_rule_set_has_flux_measure_zero():
    """(J-null, cited) r2-g8-o-rational-start-in-N Theorem 1, FIN/MEAS/INJ supplied by b4-a
    Propositions 2.1, 3.1, 4.1: a rule set obeying (N1)-(N5) with lam > 1 has flux measure zero
    in Sigma, so it has empty interior and no open cell. Proved there; not reproved here."""
    return sorry("a rule set obeying (N1)-(N5) has flux measure zero (r2-g8-o Theorem 1, cited)")


@theorem
def no_semialgebraic_rule_set_carries_a_zariski_dense_orbit():
    """(Theorem Z) If the first-return orbit {F^k x0} is Zariski-dense in Sigma (its Zariski
    closure is the Zariski closure of Sigma, of dimension D = dim Sigma), then no semialgebraic
    N with x0 in N and F(N) subset N obeys the rule. Proof: N contains the orbit, so by J-zar
    its Zariski closure has dimension D, so N contains an open cell of Sigma, of positive flux
    measure; but by J-null the rule set has flux measure zero. Contradiction. So r3-r4 are
    impossible at a Zariski-dense point. CONDITIONAL on (ZD) (open, not known for any rational
    start) and on J-zar (Bochnak-Coste-Roy, quoted not opened).

    The body below is a CONJUNCTION of the two sorry-theorems recording J-zar and J-null; it
    does NOT machine-check the implication or the dimension/measure steps, which are the hand
    proof in the .md."""
    return (
        a_semialgebraic_set_has_the_dimension_of_its_zariski_closure()
        and the_rule_set_has_flux_measure_zero()
    )


# --- the two named open remainders -------------------------------------------------------------


@theorem
def the_prescribed_orbit_is_confined_to_a_proper_algebraic_subset():
    """(ZD, the residual r4; H0-type) The prescribed rational x0's first-return orbit lies in a
    proper real-algebraic subset of Sigma (equivalently: x0 is not Zariski-dense in Sigma, so it
    carries an algebraic return invariant beyond the integrals). This is the section form of the
    T3 core's H0(M_c). If TRUE, Theorem Z does not apply and r4 reduces to the confined case; if
    FALSE, Theorem Z refutes r4 outright at x0. Open; no finite test (J-pi2)."""
    return sorry(
        "x0's section orbit is confined to a proper algebraic subset (the H0-type statement); open"
    )


@theorem
def the_checker_is_sound_symbolically():
    """OPEN (r5). A finite certificate (a semialgebraic description of N, validated boxes for the
    finite leg and passage, a symbolic peak from the binding coordinate, and the arithmetic data)
    implies the statements (N1) to (N5) for EVERY real y in N, not only at x0. Rests on the real
    quantifier-elimination oracle a6, the validated-enclosure interface a7 (repo leaves), and on
    the ODE/Moore substrate Q1-Q4 (cycle-checker). Not shown here."""
    return sorry("symbolic checker soundness CS rests on a6, a7 and Q1-Q4")


@theorem
def the_invariant_rule_and_cs():
    """The lemma, assembled from the arithmetic (1-10), Theorem F (the literal reading is false),
    Theorem Z (the semialgebraic reading is false at a Zariski-dense point), the residual (ZD)
    and CS. It rests on the named joins and does not close node O."""
    return (
        one_step_of_the_bernoulli_bound()
        and the_peak_grows_at_least_linearly()
        and the_time_reached_is_a_quadratic_in_the_number_of_trips()
        and the_time_exceeds_any_bound_after_enough_trips()
        and an_unbounded_peak_sequence_meets_every_finite_bound()
        and too_many_disjoint_copies_overfill_the_set()
        and lambda_exceeds_one()
        and binding_contraction_gives_peak_growth()
        and a_small_T0_forces_a_bounded_number_of_trips()
        and a_finite_orbit_sample_does_not_bound_the_peaks()
        and a_finite_rule_set_is_impossible()
        and no_semialgebraic_rule_set_carries_a_zariski_dense_orbit()
        and the_prescribed_orbit_is_confined_to_a_proper_algebraic_subset()
        and the_checker_is_sound_symbolically()
    )


# Prints:
#
#     peaks grow: M_k >= M_0 (1 + k (lam - 1)); times: t_k >= (s/2)(k^2-k) - c k -> infinity;
#     no finite bound on N; n v <= C; mu > 4/3 => lam > 1; T0 >= 3/2; finite N impossible;
#     semialgebraic N impossible at a Zariski-dense point: ok
#
@main
def show_invariant_rule():
    print("peaks grow: M_k >= M_0 (1 + k (lam - 1)); times: t_k >= (s/2)(k^2-k) - c k -> infinity;")
    print("no finite bound on N; n v <= C; mu > 4/3 => lam > 1; T0 >= 3/2; finite N impossible;")
    print("semialgebraic N impossible at a Zariski-dense point: ok")
