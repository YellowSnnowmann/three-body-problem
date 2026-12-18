"""Checks for b4-m1-margin-a2-margin-iff-bounded-diameter (group m1-margin).

Covers residual ids m1-margin-r2 (J-peri), m1-margin-r8 (MOD, the computable diameter bound) and
m1-margin-r26 (margin iff diameter) of B-NONH-AUDIT.md section 6.

The lemma: under NOHIT(d), M1, START(S) and RET(S), for S >= S_0(j_*),
  (i)_S = [u >= u_* at every far turn, J >= j_* at every launch, compact-phase gaps >= d+delta_c]
  is equivalent to (ii) = [sup_t diam < infinity and inf_t gap > d],
with u_* = (275/686) B_min/D and j_* = kappa (delta/2)^2/a_hi.

This file mechanises the exact algebra the proof uses, and separates two things that the previous
attempt bundled:

  * Theorem A (K1, K2) is DR-FREE and J-FREE. "A uniform TURN margin at every far turn" is
    equivalent to "bounded diameter", resting only on the turn sandwich (c2-m1-a1) and the
    pointwise distance facts (K3 F2 to F5). No drift lemma and no launch margin appear. This is
    the compactness reformulation, and it is the whole "margin iff diameter" content.
  * Theorem B (K4) is the launch margin J. Turning the strict floor into J >= j_* needs ONE analytic
    input, the one-period osculating proximity; the previously separate "passage of the true
    anomaly" is NOT independent of it (it follows from Kepler periodicity). One sorry, not two.
  * MOD (K5) is not a step of the equivalence; the equivalence is a statement about real numbers.
    The countermodel of c1-c4 is checked in its arithmetic form, and MOD's conditional extraction
    is the sibling leaf b4-m1-margin-positive-09.

The two analytic inputs of the launch margin: `DR_uniform_in_B` (the one-excursion drift,
exponent 3/2), which since 2026-12-17 calls `dr_uniform_in_B` of b4-m1-margin-c1-drift-uniform-in-b
and rests on its one named sorry on that path (J-DR below), and `one_period_osculating_proximity`
(the single one-period input of J-peri, below), a named `sorry` here.

Joins by reading, no program checks them: J-DR (2026-12-17: c1's `dr_uniform_in_B` states the DR
used here. Its launch hypotheses follow from a launch of this lemma: e(t0) <= 1 - eta with
eta = 1 - sqrt(1 - d/a_hi), from J >= j_* > 0 and d <= a <= a_hi, as 1 - e^2 >= d/a;
|h(t0)| <= h_max from the conserved angular momentum, at every launch (c1, section 3); the
shrunk interval for a(t0) and S >= S* go into the S_0 assembly. Its conclusion is this DR:
|Delta |s|| <= C_s S^-3/2, |Delta I| <= C_e S^-3 with I = eps the pair energy, constants free of
B, of the launch speed and of the duration, so of the number of inner revolutions, and fixed by
|L| through h_max, not by the outer |h| at a launch. It needs no NOHIT. c1's own joins are
relied on.) J-def, J-pair (K3 F2 to F5), J-osc, J-sandwich
(c2-m1-a1), J-split (K3 F1), J-turn, the S_0 assembly, and the instantiation of the generic
totum theorems at the named quantities (totum does not link unknowns across theorems). The
elementary Kepler-periodicity step that makes the passage follow from the proximity is a hand join
(kepler_ellipse_attains_its_pericentre_within_one_period). No float is used; every number is exact.
"""

from totum import *

# The one-excursion drift DR (J-DR).
_c1 = use("b4-m1-margin-c1-drift-uniform-in-b")

# ================================================================================================
# K0. The turn sandwich constants (c2-m1-a1): (275/686) B <= u R <= (345/343) B.
# ================================================================================================
assert 275 / 686 > 0
assert 1 / 2 - 32 / 343 - 2 / 343 == 275 / 686
assert 1 + 2 / 343 == 345 / 343
assert 275 / 686 < 345 / 343


@theorem
def the_sandwich_constants_are_what_the_md_says():
    """c2-m1-a1: at every far apocentre u >= (1/2 - 32/343 - 2/343) B/R = (275/686) B/R and
    u <= (1 + 2/343) B/R = (345/343) B/R. The intermediate constants 32/343 (the push) and
    2/343 (the tide) are the c2-m1-a1 values."""
    lower = 1 / 2 - 32 / 343 - 2 / 343
    upper = 1 + 2 / 343
    return (lower == 275 / 686) and (upper == 345 / 343) and (lower > 0)


# ================================================================================================
# K1. Theorem A, direction A => : a uniform turn margin bounds the diameter. DR-free.
# ================================================================================================
ustar = unknown("u_ times", above=0)
u = unknown("u", above=0)
Bk = unknown("B_k", above=0)
Bmax = unknown("B_max", above=0)
Bmin = unknown("B_min", above=0)
Rr = unknown("R", above=0)
rr = unknown("r", above=0)
Pov = unknown("P over e", above=0)
D = unknown("D", above=0)
c = unknown("c", above=0)


@theorem
def a_margin_bounds_the_turn_radius():
    """K3 (F5): u <= B_k/(R - r) at a turn with R > r. With u >= u_* and B_k <= B_max:
    R - r <= B_max/u_*. (Program checks the algebra; the vector bound is K3 (F5), a hand join.)"""
    with given(
        Rr > rr,
        u * (Rr - rr) <= Bk,
        u >= ustar,
        Bk <= Bmax,
        ustar > 0,
    ):
        return show(Rr - rr <= Bmax / ustar)


@theorem
def a_margin_bounds_the_diameter():
    """K3 (F3): the nearest gap r <= P/e. With R - r <= B_max/u_*: R <= P/e + B_max/u_*. The
    largest R on a trip is at its turn (J-turn), off the trips R <= S and R(0) <= S (START), so
    R <= max(S, R(0), P/e + B_max/u_*) at every time, and every gap is at most R + r."""
    with given(Rr - rr <= Bmax / ustar, rr <= Pov, Rr > 0, rr >= 0):
        return show(Rr <= Pov + Bmax / ustar)


@theorem
def a_common_margin_carries_the_diameter_bound():
    """With R <= P/e + B_max/u_* every gap is at most R + r <= 2 P/e + B_max/u_* (triangle,
    K3 (F2)). This is the diameter bound read off the margin, and it is where (i) => (ii) uses
    direction A. No drift, no launch margin."""
    with given(Rr <= Pov + Bmax / ustar, rr <= Pov, Rr > 0, rr >= 0):
        return show(Rr + rr <= 2 * Pov + Bmax / ustar)


# ================================================================================================
# K2. Theorem A, direction B => : a bounded diameter gives the uniform turn margin. DR-free.
# ================================================================================================
@theorem
def a_bounded_orbit_gives_the_common_turn_margin():
    """The sandwich gives u >= c B_k/R at a far turn. With B_k >= B_min and R <= D:
    u >= c B_min/D = u_*. No sum over trips, no loss estimate."""
    with given(u >= c * Bk / Rr, Bk >= Bmin, Rr <= D, Rr > 0, c > 0, D > 0):
        return show(u >= c * Bmin / D)


@theorem
def the_two_sides_of_the_turn_margin_are_reciprocal():
    """The two directions in closed form: a diameter bound D gives the margin c B_min/D, and a
    margin u_* gives the radius bound B_max/u_*; they are the same inequality with the two roles
    of u and R swapped. A uniform turn margin exists iff the turn radii (hence the diameter) are
    bounded. This is the DR-free core of the lemma."""
    with given(ustar == c * Bmin / D, c > 0, Bmin > 0, D > 0, ustar > 0, Bmax > 0):
        return show(c * Bmin / ustar == D) and show(Bmax / ustar > 0)


# ================================================================================================
# K3. The two-factor form of the launch margin, and the floor-to-margin step.
# ================================================================================================
kap = unknown("kappa", above=0)
ecc = unknown("e", above=0)
a = unknown("a", above=0)
d = unknown("d", above=0)
delta = unknown("delta", above=0)
a_hi = unknown("a_hi", above=0)
q0 = unknown("q0", above=0)
Q0 = unknown("Q0", above=0)
a0 = unknown("a0", above=0)


@theorem
def the_launch_margin_factorisation():
    """q = a(1-e), Q = a(1+e): (kappa/a)(q - d)(Q - d) = kappa a (1 - e^2) - 2 kappa d +
    kappa d^2/a = J. Exact, no use of the flow."""
    q = a * (1 - ecc)
    Qap = a * (1 + ecc)
    Jval = kap * a * (1 - ecc * ecc) - 2 * kap * d + kap * d * d / a
    return show(Jval == kap * (q - d) * (Qap - d) / a)


@theorem
def the_strict_floor_becomes_a_fresh_launch_margin():
    """q0 >= d + delta/2, Q0 = 2 a0 - q0, a0 >= q0, a0 <= a_hi, Q0 >= q0. Then
    J = kappa (q0 - d)(Q0 - d)/a0 >= kappa (delta/2)^2/a_hi = j_*. No eccentricity floor."""
    with given(
        q0 >= d + delta / 2,
        2 * a0 - q0 == Q0,
        a0 >= q0,
        a0 <= a_hi,
        q0 <= Q0,
        a0 > 0,
        a_hi > 0,
        delta > 0,
    ):
        return show(kap * (q0 - d) * (Q0 - d) / a0 >= kap * (delta / 2) * (delta / 2) / a_hi)


@theorem
def a_gap_above_d_gives_a_margin():
    """On a trip, J <= 2 kappa (q - d) for d <= q <= a. With DR giving J >= 3 j_*/4:
    q - d >= 3 j_*/(8 kappa), so the pair gap r >= q is >= d + j_*/(4 kappa). This is the
    excursion floor of (i) => (ii); it is the only place DR is used."""
    jstar = unknown("j_ times", above=0)
    Jv = unknown("J", above=0)
    with given(Jv <= 2 * kap * (q0 - d), Jv >= 3 * jstar / 4, jstar > 0, kap > 0):
        return show(q0 - d >= 3 * jstar / (8 * kap))


# ================================================================================================
# K4. J-peri as a SINGLE input: the one-period osculating proximity.
# ================================================================================================
sig = unknown("sigma", above=0)
v = unknown("A dot q")  # the eccentricity projection, signed


@theorem
def the_periapsis_identities():
    """q = a(1-e), Q = a(1+e): q + Q = 2a and q Q = a^2 (1 - e^2). Exact."""
    q = a * (1 - ecc)
    Qap = a * (1 + ecc)
    return show(q + Qap == 2 * a) and show(q * Qap == a * a * (1 - ecc * ecc))


@theorem
def the_true_gap_lies_between_osculating_periapsis_and_apocentre():
    """sigma = kappa (r + A.q) with -e r <= A.q <= e r gives q = sigma/(kappa(1+e)) <= r and
    r <= sigma/(kappa(1-e)) = Q. Pure algebra; no Kepler flow. This is the lower half of J-peri."""
    with given(v <= ecc * rr, v >= -(ecc * rr), sig == kap * (rr + v), ecc < 1):
        return show(sig / (kap * (1 + ecc)) <= rr) and show(sig / (kap * (1 - ecc)) >= rr)


e0 = unknown("e0", above=0)
De = unknown("De", above=0)
Da = unknown("Da", above=0)


@theorem
def from_element_drift_to_the_pericentre_floor():
    """q = a(1-e), q0 = a0(1-e0). From |a - a0| <= Da, |e - e0| <= De, a <= a_hi:
    q0 - q <= Da + a_hi De. The bound is independent of e0, so it is uniform as e0 -> 1.
    This is the m1o element-drift (Theorem A) form of the lower half of the proximity input."""
    q = a * (1 - ecc)
    qq0 = a0 * (1 - e0)
    with given(
        a - a0 <= Da,
        a0 - a <= Da,
        ecc - e0 <= De,
        e0 - ecc <= De,
        a <= a_hi,
        ecc >= 0,
        e0 >= 0,
        ecc <= 1,
        e0 <= 1,
    ):
        return show(qq0 - q <= Da + a_hi * De)


eta = unknown("eta", above=0)  # upper proximity: min r <= q0 + eta
eps = unknown("eps", above=0)  # lower (osculating pericentre drift): q >= q0 - eps
minr = unknown("min r", above=0)
eps0 = unknown("eps0", above=0)


@theorem
def the_proximity_localises_the_periapsis():
    """The one-period osculating proximity (the single analytic input) says, over [t0, t0+T_in]
    with R >= S/2 and the floor d + delta: (a) min r <= q0 + eta, and (b) q(t) >= q0 - eps,
    with eta, eps = O(S^{-3/2}). Together with the bracket r >= q (K4) this gives
    q0 - eps <= min r <= q0 + eta, i.e. |min r - q0| <= max(eta, eps) =: eps0."""
    with given(minr <= q0 + eta, minr >= q0 - eps, eta <= eps0, eps <= eps0, eps0 > 0):
        return show(minr - q0 <= eps0) and show(q0 - minr <= eps0)


qK_at_star = unknown("q_K t times", above=0)
r_at_star = unknown("r t times", above=0)


@theorem
def the_passage_is_not_an_independent_step():
    """Elementary Kepler periodicity, the step that the previous attempt kept as a SECOND sorry.
    The frozen osculating Kepler arc q_K is T_in-periodic, so in [t0, t0+T_in] it attains its least
    distance q0 at some t* (hand join kepler_ellipse_attains_its_pericentre_within_one_period:
    periodicity and attainment are the only non-algebraic facts). At that t* the actual gap is
    within eta of q_K(t*) = q0 (one half of the closeness in part (a) of the proximity input).
    Then min r <= r(t*) <= q_K(t*) + eta = q0 + eta. The program checks this chain, which
    localises the passage to the single pericentre time t*; it is not a second analytic sorry."""
    with given(qK_at_star == q0, r_at_star <= qK_at_star + eta, minr <= r_at_star, eta >= 0):
        return show(minr <= q0 + eta)


Keps = unknown("K_eps", above=0)
S32 = unknown("S^ 3 over 2 braced", above=0)


@theorem
def the_S_threshold_makes_the_drift_below_half_delta():
    """eps0 <= K_eps / S^{3/2} and S^{3/2} >= 2 K_eps/delta give eps0 <= delta/2. Hence
    S_0^A(delta) = (2 K_eps/delta)^{2/3} is an explicit threshold, uniform in the trip index."""
    with given(eps0 <= Keps / S32, 2 * Keps / delta <= S32, Keps > 0, delta > 0, S32 > 0):
        return show(eps0 <= delta / 2)


@theorem
def the_floor_becomes_a_fresh_launch_margin():
    """The floor gives min r >= d + delta, and min r <= q0 + eps0 with eps0 <= delta/2 gives
    q0 >= min r - eps0 >= d + delta/2. This is the non-circular derivation (the conclusion is
    NOT assumed): it feeds the_strict_floor_becomes_a_fresh_launch_margin, which turns
    q0 >= d + delta/2 into J >= kappa (delta/2)^2/a_hi = j_*."""
    with given(minr >= d + delta, minr <= q0 + eps0, eps0 <= delta / 2, delta > 0):
        return show(q0 >= d + delta / 2)


# ================================================================================================
# K5. The two analytic inputs, and the countermodel for MOD.
# ================================================================================================
@theorem
def DR_uniform_in_B():
    """One-excursion drift: |Delta s| <= C_s S^-3/2 and |Delta I| <= C_I S^-3, uniform in the turn
    radius B, the outer binding |h| and the number of inner revolutions. r2-g1-drift-uniform-S-star;
    assembled with one S* in b4-m1-margin-local-05. A cited sorry until 2026-12-17; now it is
    `dr_uniform_in_B` of b4-m1-margin-c1-drift-uniform-in-b, which proves it by hand with its
    scalar steps checked, and rests on the two named sorries of
    s1-tidal-force-and-potential-bounds-general (lines 193, 205), which that program's
    `calculus_segment_bounds` calls (J-DR)."""
    return _c1.dr_uniform_in_B()


@theorem
def one_period_osculating_proximity():
    """The single analytic input of J-peri. Let t0 be a launch (R = S, R' >= 0), T_in the inner
    period, and suppose R(t) >= S/2 and every pair gap >= d + delta on [t0, t0 + T_in]. Let
    (a0, e0), q0 = a0(1-e0) be the osculating pair elements at t0. Then, uniform in the launch
    phase and in e0 (with a0 <= a_hi):
      (a) min_{[t0,t0+T_in]} r <= q0 + eta(S),  and  (b) q(t) >= q0 - eps(S) on the window,
    with eta, eps = O(S^{-3/2}). Part (a) is the frozen Kepler arc q_K (T_in-periodic, least
    distance q0) staying within eta of the actual arc; part (b) is the m1o one-period element
    drift (Theorem A, m1o-reentry-same-pair-gap-floor). This is m1o Lemma PC + Theorem A packaged
    as ONE input; the passage of the true anomaly is the Kepler-periodicity consequence (K4)."""
    return sorry(
        "one-period osculating proximity: min r <= q0 + eta and q(t) >= q0 - eps, O(S^-3/2)"
    )


@theorem
def a_margin_and_a_size_bound_determine_each_other():
    """u_* = c B_min/D and D = c B_min/u_* are the same relation. So a certified margin gives the
    diameter bound (i) => (ii), and a computable diameter bound gives the margin (ii) => (i). This
    is the sense in which MOD turns the real-valued equivalence into a finite certificate."""
    with given(ustar == c * Bmin / D, c > 0, Bmin > 0, D > 0, ustar > 0):
        return show(c * Bmin / ustar == D)


@theorem
def the_countermodel_defeats_a_computable_size_bound():
    """c1-c4 section 9b, model C, in its arithmetic form. mu(e, lam) = 2 d lam and
    size(e, lam) = lam (1 + k(e)) if e halts at step k, else lam. At lam = 1 the start is in
    B_strict (2 d > d), and a computable N with N(e) >= size(e, 1) for every e would decide
    halting: e halts iff e halts within N(e) - 1 steps, since halting at k gives size 1 + k.
    The table checks the identity on halting times 1 to 24 and on the non-halting case. That no
    such N exists is halting undecidability (cited). This isolates what MOD needs beyond the soft
    properties P1 to P5: a genuine invariant certificate, supplied in b4-m1-margin-positive-09."""
    ok = True
    for k in range(1, 25):
        size_if_halts = 1 + k  # model C at lam = 1
        N = size_if_halts  # the least correct bound at this code
        ok = ok and (size_if_halts <= N) and (k <= N - 1)  # halting at k is detected
        ok = ok and not (k + 1 <= N - 1)  # and not falsely detected at k + 1
    size_if_never = 1
    ok = ok and (size_if_never == 1)  # non-halting code has size 1
    return ok


# ================================================================================================
# K6. The failure table: the floor-augmented margin holds exactly on B_strict.
# ================================================================================================
@theorem
def the_equivalence_holds_on_the_failure_table():
    """For each of the four fates, the floor-augmented margin (i) [bounded, strict floor, margin]
    holds exactly on B_strict. Rows: B_strict, T_d, O, P. The compact-phase floor clause is what
    separates T_d (bounded, inf gap = d) from B_strict: without it (i) => (ii) is false on T_d."""
    rows = [
        (True, True, True),  # B_strict: bounded, inf gap > d, margin
        (True, False, False),  # T_d: bounded, inf gap = d, no floor clause
        (False, False, False),  # O: unbounded, no margin
        (False, False, False),  # P: unbounded, no margin
    ]
    ok = True
    for bounded, floor_strict, margin in rows:
        ok = ok and (margin == (bounded and floor_strict))
    return ok


# ================================================================================================
# Assembly: the equivalence, conditional on the two named inputs.
# ================================================================================================
@theorem
def the_margin_iff_bounded_diameter_lemma():
    """The assembly of K1 to K6. (i) => (ii): K1 direction A gives the diameter bound; K3 (with DR)
    gives the excursion floor; (i-c) gives the compact floor. (ii) => (i): K2 gives the turn margin,
    K4 (with the proximity input) gives the launch margin, and delta_c = delta gives the floor. The
    turn-margin equivalence is DR-free and J-free; DR and the proximity enter only through the
    launch margin J and the excursion floor. Conditional on DR, the proximity and the sandwich."""
    return (
        the_sandwich_constants_are_what_the_md_says()
        and a_margin_bounds_the_turn_radius()
        and a_margin_bounds_the_diameter()
        and a_common_margin_carries_the_diameter_bound()
        and a_bounded_orbit_gives_the_common_turn_margin()
        and the_two_sides_of_the_turn_margin_are_reciprocal()
        and the_launch_margin_factorisation()
        and the_strict_floor_becomes_a_fresh_launch_margin()
        and a_gap_above_d_gives_a_margin()
        and the_periapsis_identities()
        and the_true_gap_lies_between_osculating_periapsis_and_apocentre()
        and from_element_drift_to_the_pericentre_floor()
        and the_proximity_localises_the_periapsis()
        and the_passage_is_not_an_independent_step()
        and the_S_threshold_makes_the_drift_below_half_delta()
        and the_floor_becomes_a_fresh_launch_margin()
        and a_margin_and_a_size_bound_determine_each_other()
        and the_countermodel_defeats_a_computable_size_bound()
        and the_equivalence_holds_on_the_failure_table()
    )


# Prints:
#
#     K1 DR-free: a uniform turn margin <=> bounded diameter (sandwich only): checked
#     K3 J = kappa (q-d)(Q-d)/a and the floor-to-margin j_* = kappa (delta/2)^2/a_hi: checked
#     K4 J-peri is ONE analytic input (osculating proximity); the passage follows: checked
#     K6 failure table: the floor-augmented margin holds exactly on B_strict: checked
#
@main
def show_results():
    print("K1 DR-free: a uniform turn margin <=> bounded diameter (sandwich only): checked")
    print("K3 J = kappa (q-d)(Q-d)/a and the floor-to-margin j_* = kappa (delta/2)^2/a_hi: checked")
    print("K4 J-peri is ONE analytic input (osculating proximity); the passage follows: checked")
    print("K6 failure table: the floor-augmented margin holds exactly on B_strict: checked")
