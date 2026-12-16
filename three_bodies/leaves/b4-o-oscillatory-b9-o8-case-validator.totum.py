"""Lemma b4-o-oscillatory-b9-o8-case-validator: the arithmetic of the o8 case-set.

The o8 case (a)/(b)/(c) lives on the *extraction datum* (x0, n_j), not on the rational
start x0 alone.  Stronger: the set of cases that one datum hands over its extractions (the
*case-set*) can be ANY nonempty subset of {(a),(b),(c)} (md Theorem 3).  This program checks
the exact arithmetic of the hand argument in the md.  totum does not model the three-body
flow, nor a limit of a sequence, so the real-state content is the hand proof.  With no
`sorry` it checks:

  1. the three case indicators partition the extraction datum:  A + B + C = 1 and
     A B = A C = B C = 0, with A = (1 - p) q (case (a)), B = p (case (b)),
     C = (1 - p)(1 - q) (case (c)), p = [some gap infinite], q = [a later infinite
     visit exists]  (md Theorem 1, section 2);
  2. each indicator pair (p, q) hands one case and only that one  (md section 1);
  3. two extractions can hand two different cases, so a case-set can have more than one
     element; and equal indicators give equal cases, so the case-set is a property of the
     tail of (M, G)  (md Theorems 2, 4, sections 3, 6);
  4. the finiteness count behind the constructions of md Theorem 3 (section 5): on doubling
     data the consecutive gaps strictly increase, so a fixed offset is hit at most finitely
     often, and a divisor is at most the number it divides;
  5. a grown peak clears every bound, so an extraction with M -> infinity has a next
     infinite visit: q = 1, and case (c) is impossible when M -> infinity  (md Thm 5, sec 7);
  6. a finite trip leaves a finite gap G <= tau <= T0 u^3, but the bound is NOT uniform:
     T0 M^(3/2) exceeds every fixed bound as the peak grows.  So the rule (N1)-(N5) gives
     no uniform gap bound, and the earlier claim "I = empty for the rule" fails  (md sec 7);
  7. non-Zeno: a least trip time makes the trips cover all time  (md section 8);
  8. a bounded orbit is not oscillatory: D <= Dstar and D >= M - a give M <= Dstar + a, so
     a boundedness or escape certificate is a finite NOT-O verdict  (md section 8).

Joins by reading (no program checks them), also listed in the md:
  - J-A.  o8 Theorem A parts (1) to (5): the diagonal limit path, its finite visits, the
    safe rays on an infinite gap, and the closed-condition passage to limits.
  - J-CS.  the rule (N1)-(N5) of r2-g8-o-finite-cycle-rule and its finite box certificate
    (the checker CS, `the_checker_is_sound`).
  - J-HN.  the compact passage of r2-g8-o-close-encounter-transitions Theorem U, its
    hypotheses (HN2) saturation and (HN3) closure, and its drift input.
  - J-P.  the P2/P3 interface for a safe ray with parabolic endpoints: note 16 (critical
    radial speed), p2-equality-is-stable-manifold.md, p3-limit-binary-exists.md,
    p3-strict-limit-clearance.md.
  - J-phase.  the phase-local transition certificate of b4-o-oscillatory-b6 Theorem E' and
    the gate/pair bookkeeping of b4-o-oscillatory-b8.
  - J-flow.  the group law of the flow and `only_a_collision_can_end_the_motion`.

Sources read in this repository: o8-long-gap-and-tangent-histories (whole file),
r2-g8-o-finite-cycle-rule, r2-g8-o-close-encounter-transitions, r2-g8-o-rational-start-in-N,
o1-rational-peak-obstruction, o2-visit-peak-time-lower-bound, o6-peaks-diverge-along-cycle,
o7-rational-start-on-the-infinite-orbit, b4-a-admission-oscillatory-rational-certificate,
b4-o-oscillatory-cycle-limit-validator, b4-o-oscillatory-b6-hn2-compact-certificate,
b4-o-oscillatory-b8-gate-pairchange, p2-equality-is-stable-manifold, p3-limit-binary-exists,
p3-strict-limit-clearance, CORE-c4-t3.  Note 143 and note 41 are reached through o8; Chazy,
Sitnikov, Alekseev, McGehee, and the GMPS/A1 source are quoted, not read.  No float run.
"""

from totum import *

# --- 1. the three case indicators partition the extraction datum --------------------------------

p = unknown("p")
q = unknown("q")


@theorem
def the_three_cases_partition_the_extraction():
    """A = (1-p)q (case (a)), B = p (case (b)), C = (1-p)(1-q) (case (c)), with p, q idempotent
    indicators.  A + B + C = (1-p)(q + 1 - q) + p = 1, so every extraction datum lies in exactly
    one case: the cases cover the datum (md Theorem 1)."""
    with given(p * p == p, q * q == q, example=[p == 1, q == 0]):
        A = (1 - p) * q
        B = p
        C = (1 - p) * (1 - q)
        return show(A + B + C == 1)


@theorem
def the_cases_are_pairwise_disjoint():
    """A B = p(1-p)q = 0, A C = (1-p)^2 q(1-q) = 0, B C = p(1-p)(1-q) = 0, using p(1-p) = 0 and
    q(1-q) = 0.  No datum lies in two cases (md Theorem 1)."""
    with given(p * p == p, q * q == q, example=[p == 0, q == 1]):
        A = (1 - p) * q
        B = p
        C = (1 - p) * (1 - q)
        return show(A * B == 0 and A * C == 0 and B * C == 0)


# --- 2. each indicator pair hands one case, and only that one -----------------------------------


@theorem
def no_infinite_gap_and_a_next_infinite_visit_is_case_a():
    """p = 0 (no gap infinite) and q = 1 (a later infinite visit exists) give A = 1 and B = C = 0:
    the datum is case (a) and nothing else (md section 1)."""
    with given(p == 0, q == 1, example=[p == 0, q == 1]):
        A = (1 - p) * q
        B = p
        C = (1 - p) * (1 - q)
        return show(A == 1 and B == 0 and C == 0)


@theorem
def an_infinite_gap_is_case_b():
    """p = 1 (some gap infinite) gives B = 1 and A = C = 0: the datum is case (b) and nothing else
    (md section 1)."""
    with given(p == 1, example=[p == 1, q == 0]):
        A = (1 - p) * q
        B = p
        C = (1 - p) * (1 - q)
        return show(B == 1 and A == 0 and C == 0)


@theorem
def no_infinite_gap_and_no_next_infinite_visit_is_case_c():
    """p = 0 and q = 0 give C = 1 and A = B = 0: the datum is case (c) and only it
    (md section 1)."""
    with given(p == 0, q == 0, example=[p == 0, q == 0]):
        A = (1 - p) * q
        B = p
        C = (1 - p) * (1 - q)
        return show(C == 1 and A == 0 and B == 0)


# --- 3. the case-set: two extractions can hand different cases, equal limits the same case -------

p1 = unknown("p1")
q1 = unknown("q1")
p2 = unknown("p2")
q2 = unknown("q2")


@theorem
def two_extractions_can_hand_two_different_cases():
    """One extraction with (p, q) = (1, 0) hands case (b), the triple (0, 1, 0); another with
    (p, q) = (0, 0) hands case (c), the triple (0, 0, 1).  The triples differ, so the case-set of
    a single datum can have two elements (md Theorem 3, examples AC, BC, ABC)."""
    A1, B1, C1 = (1 - 1) * 0, 1, (1 - 1) * (1 - 0)
    A2, B2, C2 = (1 - 0) * 0, 0, (1 - 0) * (1 - 0)
    return (B1 == 1 and A1 == 0 and C1 == 0 and C2 == 1 and A2 == 0 and B2 == 0)


@theorem
def the_case_depends_only_on_the_limit():
    """If two extractions have equal indicators (p1 = p2, q1 = q2) their case triples are equal,
    so the case is a function of the limit data (G_i, M_i), not of the extraction
    (md Theorem 2, and the tail Lemma)."""
    with given(p1 == p2, q1 == q2, example=[p1 == 0, p2 == 0, q1 == 1, q2 == 1]):
        A1, B1, C1 = (1 - p1) * q1, p1, (1 - p1) * (1 - q1)
        A2, B2, C2 = (1 - p2) * q2, p2, (1 - p2) * (1 - q2)
        return show(A1 == A2 and B1 == B2 and C1 == C2)


# --- 4. the finiteness count behind the constructions (md Theorem 3) ----------------------------

u0 = unknown("u0", above=0)
u1 = unknown("u1", above=0)
u2 = unknown("u2", above=0)


@theorem
def doubling_offsets_are_strictly_increasing():
    """On doubling data (u1 >= 2 u0, u2 >= 2 u1, u0 > 0) the consecutive offsets strictly
    increase: u2 - u1 > u1 - u0, since u2 - u1 >= u1 > u1 - u0.  So a fixed offset is hit at
    most once by consecutive gaps (md Theorem 3, the offset rigidity)."""
    with given(u1 >= 2 * u0, u2 >= 2 * u1, u0 >= 0, example=[u0 == 1, u1 == 2, u2 == 4]):
        return show(u2 - u1 > u1 - u0)


@theorem
def an_offset_is_at_least_the_nearer_index():
    """u1 >= 2 u0 gives u1 - u0 >= u0, so the gaps of a doubling sequence grow at least like its
    own terms and have no repeated value (md Theorem 3)."""
    with given(u1 >= 2 * u0, u0 >= 0, example=[u0 == 1, u1 == 2]):
        return show(u1 - u0 >= u0)


u = unknown("u", above=0)
c = unknown("c")  # a count that starts at 0; `keeps` carries c >= 0
start_u = unknown("su", above=0)


@theorem
def a_divisor_is_at_most_the_number():
    """i = t w with w >= 1 gives i >= t.  This is the core of the divisor count 2^k | d for a
    fixed positive d (d in {i, i-1, i+1} in the offset count): the spike index 2^k that can carry
    d is at most d.  The one zero case d = i-1 at i = 1 is the paired hit discussed in the md."""
    t = unknown("t", above=0)
    w = unknown("w", above=0)
    i = unknown("i", above=0)
    with given(i == t * w, w >= 1, example=[t == 2, w == 3, i == 6]):
        return show(i >= t)


@theorem
def a_doubling_sequence_grows_past_every_count():
    """u -> 2 u, c -> c + 1 keeps u >= (c + 1) u0: a doubling sequence grows at least linearly in
    its index, so the spike indices that can carry a fixed offset are bounded (md Theorem 3)."""
    return repeats(
        [(u, 2 * u), (c, c + 1)],
        start=[(u, start_u), (c, 0)],
        keeps=[u >= 0, c >= 0, u >= (c + 1) * start_u],
    )


# --- 5. a grown peak clears every bound: q = 1, so case (c) is impossible when M -> infinity ----

lam = unknown("lam", above=1)
k = unknown("k", above=0)


@theorem
def one_step_of_the_bernoulli_bound():
    """lam (1 + k (lam - 1)) >= 1 + (k + 1)(lam - 1), since the difference is k (lam - 1)^2 >= 0.
    So M_(k+1) >= lam M_k preserves the bound M_k >= S1 (1 + k (lam - 1)) (md Theorem 5)."""
    with given(lam > 1, k >= 0, example=[lam == 2, k == 1]):
        a = lam * (1 + k * (lam - 1))
        b = 1 + (k + 1) * (lam - 1)
        return show(a >= b)


S1 = unknown("S1", above=0)
M0 = unknown("M0", above=0)
Mk = unknown("Mk", above=0)
Bnd = unknown("Bnd", above=0)


@theorem
def a_grown_peak_clears_every_bound():
    """M0 >= S1 > 0, Mk >= (1 + k (lam - 1)) M0 and k (lam - 1) S1 >= Bnd give Mk > Bnd.  With
    lam > 1 the peaks diverge, so an extraction with M -> infinity has M_i = infinity for *every*
    finite offset i.  Hence q = 1 and case (c) is impossible when M -> infinity (md Thm 5)."""
    with given(
        M0 >= S1,
        S1 > 0,
        Mk >= (1 + k * (lam - 1)) * M0,
        k * (lam - 1) * S1 >= Bnd,
        k >= 0,
        lam > 1,
        example=[M0 == 2, S1 == 1, k == 1, lam == 2, Mk == 4, Bnd == 1],
    ):
        return show(Mk > Bnd)


# --- 6. a finite trip leaves a finite gap, but the bound is not uniform (the correction) --------

T0 = unknown("T0", above=0)
u3 = unknown("u3", above=0)
v = unknown("v", above=0)
tau = unknown("tau", above=0)
G = unknown("G", above=0)


@theorem
def a_finite_trip_leaves_a_finite_gap():
    """G <= tau <= T0 u^3 and u <= v give G <= T0 v^3: with u = M^(1/2), v = Mstar^(1/2) this is
    (N4) tau <= T0 M^(3/2) with a peak bound M <= Mstar.  This bounds each gap for a *fixed* peak
    Mstar; it is a per-step statement, not a bound on the limit of a gap sequence."""
    with given(
        tau >= G,
        tau <= T0 * u3**3,
        u3 <= v,
        T0 >= 0,
        example=[G == 1, tau == 2, T0 == 1, u3 == 2, v == 3],
    ):
        return show(T0 * v**3 >= G)


Mgrow = unknown("Mgrow", above=0)
Bgap = unknown("Bgap", above=0)


@theorem
def the_rule_gap_bound_grows_past_every_bound():
    """T0 > 0, Mgrow >= 1 and T0 Mgrow >= Bgap + T0 give T0 Mgrow^3 > Bgap.  On the rule the peak
    grows (M_k >= S1 (1 + k (lam - 1))), so for every fixed bound Bgap some trip has available gap
    bound T0 M_k^(3/2) above it.  So (N1)-(N5) gives *no* uniform bound on the gap, and "G_k is
    finite for every k" does not give "lim_j G_(n_j) is finite" (md section 6)."""
    with given(
        T0 > 0, Mgrow >= 1, T0 * Mgrow >= Bgap + T0, example=[T0 == 1, Mgrow == 2, Bgap == 1]
    ):
        return show(T0 * Mgrow**3 > Bgap)


# --- 7. non-Zeno: the return chain covers all time ----------------------------------------------

n = unknown("n")
tau0 = unknown("tau0", above=0)
Tt = unknown("T")
tau2 = unknown("tau2")


@theorem
def the_trips_cover_all_time():
    """t_n >= n tau0, so with tau0 > 0 the launch times tend to infinity and the trips cover every
    time: the O1 (infinitely many returns, non-Zeno) content of the return chain (md section 8)."""
    return repeats(
        [(Tt, Tt + tau2), (n, n + 1)],
        start=[(Tt, 0), (n, 0)],
        keeps=[n * tau0 <= Tt],
        new=[tau2],
        each=[tau2 >= tau0],
    )


# --- 8. a bounded orbit is not oscillatory: the finite NOT-O verdict of the validator -----------

D = unknown("D", above=0)
Dstar = unknown("Dstar", above=0)
Mpeak = unknown("Mpeak", above=0)
a = unknown("a", above=0)


@theorem
def a_bounded_orbit_is_not_oscillatory():
    """D <= Dstar and D >= Mpeak - a give Mpeak <= Dstar + a.  O forces an unbounded peak
    (o8 (H2); o1 Claim 1: D >= M - a at a peak of radius M), so a certificate that the diameter is
    bounded (node B) or that the orbit escapes (node P) is a finite NOT-O verdict, hence by the
    partition a NOT-(a), NOT-(b), NOT-(c) verdict (md section 8)."""
    with given(Dstar >= D, Mpeak - a <= D, example=[D == 1, Dstar == 2, Mpeak == 2, a == 1]):
        return show(Mpeak <= Dstar + a)
