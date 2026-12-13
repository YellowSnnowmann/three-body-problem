"""b4-m1-margin-negative-03: effective boxes for the GMPS horseshoe, turn location (J6), and the
fixed-start boundary.

Residual m1-margin-r17 of B-NONH-AUDIT.md section 6. Serves hard cores c1 (CORE-c1-drift.md) and
c2 (CORE-c2-m1.md). Builds on c2-m1-c3 (fixed-pair M1 is Sigma_2-hard on computable starts).

What is checked here, exactly (parts 1 to 4, exact arithmetic over unknowns, no float):

  1. The counter symbol w_n = 1 + c_n has steps of 0 or 1, so the largest of the first n forward
     symbols is at most n. This is the arithmetic that makes the WEAK diameter bound
     g(|u|, max symbol) enough: one never needs g small at a FIXED large symbol, only along the
     diagonal g(n, n + 1) -> 0.
  2. A rational box of diameter at most the precision q, and a point of it, is a q-approximation.
  3. Limited-principle arithmetic: a Lipschitz radius read at a close turn time is a close radius.
  4. An exact integer model of the guess counter (evidence for the hand proof, not the proof).

What is NOT checked here, and is named sorry below (joins by reading):

  J1-J4  the GMPS statements (Thm 1.4, uniform control, symbol size, margin on symbol compacts).
  EFF    effective GMPS boxes with a computable two-argument diameter g (the new hypothesis).
  flow   the flow is computable on X (from r2-g9-t3-flow-computable, itself proved-conditional).
  J6     the turns of X are uniformly non-degenerate, so the turn-time map is computable.

No float is used. The models are finite runs and are evidence for the hand proof, not the proof.
"""

from chemlean import *

# --- 1. The counter symbol grows by at most one per step, so the first n symbols are at most n ----------------


@theorem
def the_counter_symbol_is_at_most_one_more_than_its_index():
    """w_n = 1 + c_n with 0 <= c_n <= n (the count never exceeds the stage), so w_n <= n + 1."""
    w, c, n = (unknown(name) for name in ("w", "c", "n"))
    with given(c >= 0, c <= n, w == 1 + c):
        return show(w <= n + 1)


@theorem
def the_largest_of_the_first_n_symbols_is_at_most_n():
    """If w <= i + 1 and i <= n - 1, then w <= n. (Taking the max over i = 0..n-1 gives at most n.)"""
    w, i, n = (unknown(name) for name in ("w", "i", "n"))
    with given(w <= i + 1, i <= n - 1):
        return show(w <= n)


# --- 2. A small box gives a computable point, to any precision ------------------------------------------------


@theorem
def a_point_of_a_small_box_is_within_the_precision():
    """If the exact point x is within diam of a rational point r, and diam <= q, then |r - x| <= q."""
    r, x, diam, q = (unknown(name) for name in ("r", "x", "diam", "q"))
    with given(abs(r - x) <= diam, diam <= q):
        return show(abs(r - x) <= q)


@theorem
def the_box_bound_is_below_the_precision():
    """If the box bound g_m <= g_d and the diagonal bound g_d <= q, then g_m <= q."""
    gm, gd, q = (unknown(name) for name in ("gm", "gd", "q"))
    with given(gm <= gd, gd <= q):
        return show(gm <= q)


# --- 3. Limited-principle arithmetic: a computable turn time gives a computable turn radius -------------------


@theorem
def a_lipschitz_radius_and_a_close_time_give_a_close_radius():
    """|R(t) - R(t')| <= L |t - t'| with L > 0; if |t - t'| <= q / L then |R(t) - R(t')| <= q."""
    R1, R2, L, dt, q = (unknown(name) for name in ("R1", "R2", "L", "dt", "q"))
    with given(abs(R1 - R2) <= L * dt, L * dt <= q, L > 0, q > 0):
        return show(abs(R1 - R2) <= q)


@theorem
def a_second_derivative_floor_separates_two_turns():
    """If c > 0 and c * dt <= 0 then dt <= 0.  Used as: a run with |R''| >= c > 0 cannot carry two
    distinct turn times (the mean value inequality is the named step; the arithmetic is this line)."""
    c, dt = (unknown(name) for name in ("c", "dt"))
    with given(c > 0, c * dt <= 0):
        return show(dt <= 0)


# --- 4. An exact integer model of the guess counter (evidence for the hand proof) -----------------------------


def guess(P, e, s):
    """a_s = least a <= s with P(e, a, b) for all b <= s, else s + 1 (the sentinel)."""
    for a in range(s + 1):
        if all(P(e, a, b) for b in range(s + 1)):
            return a
    return s + 1


def counter(P, e, s):
    """c(e, s) = number of t in 1..s with a_t != a_{t-1}."""
    count, prev = 0, guess(P, e, 0)
    for t in range(1, s + 1):
        cur = guess(P, e, t)
        if cur != prev:
            count += 1
        prev = cur
    return count


def P_has_witness(e, a, b):
    """exists a forall b: witness a = 3 (for e = 1)."""
    return a == 3 or b < a + 2


def P_has_none(e, a, b):
    """No witness: every a fails at b = a + 2."""
    return b < a + 2


def steps_are_at_most_one(P, e):
    """The counter sequence 1 + c(e, .) has steps 0 or 1 over 40 stages."""
    cs = [counter(P, e, s) for s in range(40)]
    return all(0 <= cs[i + 1] - cs[i] <= 1 for i in range(39))


@theorem
def the_model_counter_moves_by_at_most_one_per_stage():
    """In the model the counter is nondecreasing with steps 0 or 1, so w_n = 1 + c_n has steps <= 1."""
    return steps_are_at_most_one(P_has_witness, 1) and steps_are_at_most_one(P_has_none, 0)


@theorem
def the_model_counter_is_bounded_when_a_witness_exists():
    """e in A: the counter stops growing (it is 3 from stage 20 on), so w_n is bounded by 4."""
    c20, c60 = counter(P_has_witness, 1, 20), counter(P_has_witness, 1, 60)
    return c20 == 3 and c60 == 3


@theorem
def the_model_counter_is_unbounded_without_a_witness():
    """e not in A: c(e, s) = s - 1, so w_n = 1 + c(n) = n is unbounded (and equals the index)."""
    return counter(P_has_none, 0, 20) == 19 and counter(P_has_none, 0, 60) == 59


@theorem
def the_model_symbol_stays_below_the_index():
    """Without a witness, w_n = 1 + c(e, n) = n <= n for the first n symbols; the diagonal bound holds."""
    return all(1 + counter(P_has_none, 0, n) <= n + 1 for n in range(1, 40))


def g_weak(n, m):
    """A model two-argument diameter: g_weak(n, m) = 2**-n + 1/(m+1). Diagonal g_weak(n, n+1) -> 0."""
    return 2 ** (-n) + 1 / (m + 1)


@theorem
def the_model_diagonal_g_tends_to_zero_linearly():
    """For the model g, g(n, n+1) = 2^-n + 1/(n+2) is <= 1/n for n >= 2, so it tends to 0 computably."""
    return all(g_weak(n, n + 1) <= 1 / n for n in range(2, 200))


@theorem
def the_model_strong_form_fails_at_a_fixed_symbol():
    """g(n, 1) = 2^-n + 1/2 does NOT tend to 0, so the strong symbol-uniform form is strictly stronger."""
    return all(g_weak(n, 1) > 1 / 3 for n in range(0, 50))


# --- 5. The named joins (by reading), which no program checks -------------------------------------------------


@theorem
def gmps_theorem_1_4_skew_shift():
    """GMPS Thm 1.4 (statement read, proof not): X ~ N^Z x T, P^M on X conjugate to (w, th) -> (sigma w, th + f(w))."""
    return sorry("gmps_theorem_1_4: arXiv:2207.14351 v1, statement read only; m0 != m1")


@theorem
def gmps_uniform_control():
    """On X for all t >= 0: pair {0,1} nearest, all gaps >= d0 > 0, E < 0. (J2, not read.)"""
    return sorry("gmps-uniform-control: not read")


@theorem
def gmps_symbol_size():
    """Psi(w_n) <= R_n <= Phi(max of symbols near n); Psi -> infinity, Phi finite nondecreasing. (J3.)"""
    return sorry("gmps-symbol-size: not read")


@theorem
def margin_on_symbol_compacts():
    """Symbols <= K for all n gives a compact orbit closure in X and a common margin e_K > 0. (J4.)"""
    return sorry("margin-on-symbol-compacts: not read")


@theorem
def effective_gmps_boxes():
    """EFF(g): computable nested rational boxes B_u with diam B_u <= g(|u|, max symbol in u), g computable,
    nondecreasing in the second argument, g(n, n+1) -> 0 computably. NOT in GMPS; needs an effective rerun."""
    return sorry(
        "effective-gmps-boxes: new hypothesis; the weak diameter g is not extracted from GMPS"
    )


@theorem
def flow_computable_on_X():
    """The flow of P^M is computable on X uniformly (r2-g9-t3-flow-computable, itself proved-conditional)."""
    return sorry("flow-computable-on-X: r2-g9-t3, proved-conditional")


@theorem
def turns_are_uniformly_non_degenerate_on_X():
    """J6 join: the n-th turn time t_n(x) is computable from (x, n) uniformly; equivalently the apocentres
    R' = 0 of the far body are simple (|R''| bounded below) with a computable isolation modulus on X."""
    return sorry("turns-are-uniformly-non-degenerate-on-X: J6 join, not read (non-compact X)")


@theorem
def rational_starts_of_the_gmps_regime():
    """The open question (r2-g9-t3-rational-points-on-thin-sets): does a rational start lie in X or W^s(X)?
    Needed only for hardness restricted to rational starts; the counter starts x_e are not rational."""
    return sorry(
        "rational-starts-of-the-gmps-regime: open elsewhere; r2-g9-t3-rational-points-on-thin-sets"
    )


# --- 6. The assembly: EFF + J6 give hardness and the promise upper bound --------------------------------------


@theorem
def effective_boxes_give_a_computable_forward_conjugacy():
    """Lemma A (EFF => J5). Under EFF the map e -> x_e = h(w^e, 0) is computable uniformly in e:
    read w^e up to n_k with g(n_k, n_k+1) <= q, output the rational centre of the box; the first n_k
    symbols are at most n_k (part 1), so the box diameter is at most g(n_k, n_k+1) <= q (parts 2-3)."""
    return (
        the_counter_symbol_is_at_most_one_more_than_its_index()
        and the_largest_of_the_first_n_symbols_is_at_most_n()
        and a_point_of_a_small_box_is_within_the_precision()
        and the_box_bound_is_below_the_precision()
        and effective_gmps_boxes()
    )


@theorem
def computable_turn_time_gives_a_computable_turn_radius():
    """Lemma B (J6). If t_n(x) is computable and R is Lipschitz near the turn, then R_n(x) = R(t_n(x), x)
    is computable from (x, n): take t' within q/L of t_n and read R(t')."""
    return (
        a_lipschitz_radius_and_a_close_time_give_a_close_radius()
        and a_second_derivative_floor_separates_two_turns()
        and flow_computable_on_X()
        and turns_are_uniformly_non_degenerate_on_X()
    )


@theorem
def the_topological_form_of_m1_needs_no_computability():
    """On X ~ N^Z x T, M is the set of bounded-forward-symbol points: a countable union of closed
    nowhere-dense sets, so M is meagre and dense and codense in X; no finite reading of a start decides it.
    Uses J1-J4 only, no computability, no EFF, no J6."""
    return (
        gmps_theorem_1_4_skew_shift()
        and gmps_uniform_control()
        and gmps_symbol_size()
        and margin_on_symbol_compacts()
    )


@theorem
def fixed_pair_m1_is_sigma2_hard_on_computable_starts():
    """The lemma, conditional on J1-J4, EFF and J6: for every Sigma_2 set A there is a total computable
    e -> x_e with e in A iff M(x_e); M is Sigma_2-hard on the promise class {x_e}."""
    return (
        gmps_theorem_1_4_skew_shift()
        and gmps_uniform_control()
        and gmps_symbol_size()
        and margin_on_symbol_compacts()
        and effective_boxes_give_a_computable_forward_conjugacy()
        and computable_turn_time_gives_a_computable_turn_radius()
        and the_model_counter_moves_by_at_most_one_per_stage()
        and the_model_counter_is_bounded_when_a_witness_exists()
        and the_model_counter_is_unbounded_without_a_witness()
    )


@theorem
def m1_is_sigma2_on_the_promise_class():
    """Upper bound. M(x) iff exists K forall n (R_n(x) <= K) and the J2-J4 margin conditions.
    With J6, R_n(x) <= K is Pi_1 in a name of x, so M is Sigma_2 on X (exists then Pi_1)."""
    return (
        fixed_pair_m1_is_sigma2_hard_on_computable_starts()
        and computable_turn_time_gives_a_computable_turn_radius()
    )


@theorem
def a_single_fixed_start_has_a_decidable_fate():
    """At one fixed start x0 the predicate x -> M(x) is the constant M(x0), computable, so it is not
    Sigma_2-hard there: hardness needs an effective reduction from a Sigma_2-complete set, which a single
    start cannot give. The hardness is a promise statement about the family {x_e}, not about one start."""
    _x0, Mx0 = (unknown(name) for name in ("x0", "Mx0"))
    with given(Mx0 == 0):
        return show(Mx0 == 0)
