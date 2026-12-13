"""c2-m1-c3: fixed-pair M1 is Sigma_2-hard on computable starts of the GMPS set X (conditional on named joins).

Joins made by reading, which no program checks (each is a named sorry below):

- `gmps_theorem_1_4_skew_shift`: Guardia, Martin, Paradela, Seara, arXiv:2207.14351 (v1), Thm 1.4.
  STATEMENT READ (fetched text of v1, abstract and section 1.1). For m0 != m1: P^M has an invariant set X,
  homeomorphic to N^Z x T, and P^M on X is conjugate to (w, th) -> (shift w, th + f(w)), f continuous.
  The proofs were NOT read.
- `gmps_uniform_control`: NOT read. On all of X, for all t >= 0: pair {0,1} nearest, gaps >= d0 > 0, E < 0.
- `gmps_symbol_size`: NOT read. Turn radius R_n of the n-th excursion obeys Psi(w_n) <= R_n <= Phi(max of the
  symbols near n), with Psi(k) -> infinity and Phi finite and nondecreasing.
- `margin_on_symbol_compacts`: NOT read. If all symbols are <= K the orbit lies in a compact subset of X,
  on which the margin u is continuous and positive, so a common margin e_K > 0 exists.
- `computable_conjugacy`: NEW HYPOTHESIS of this lemma, not in GMPS. The map (w, th) -> h(w, th) is computable
  on computable arguments, uniformly. This needs an effective version of the GMPS proof (explicit constants).
- `radius_computable_on_X`: R_n(x) is computable from x and n on X (t3 flow computable, proved-conditional).
- `guess_sequence_lemma`: recursion theory, shown by hand in the .md (section 3). The program only runs a model.

What is checked here, exactly: the margin algebra, the chain of inequalities that turns the symbol bounds into
bounds on R, and exact integer models of the guess counter. No float is used. The models are finite runs and
are evidence for the hand proof, not the proof.
"""

from chemlean import *

# --- 1. Margin algebra (as in c2-m1-a3, restated so this file stands alone) -------------------------


@theorem
def unbounded_radii_leave_no_common_margin():
    """At a turn R u <= B. If R >= N and N e > B then u < e, so no e > 0 is a common margin when sup R = infinity."""
    R, u, B, N, e = (unknown(name) for name in ("R", "u", "B", "N", "e"))
    with given(
        R > 0, u > 0, B > 0, N > 0, e > 0, R >= N, N * e > B, R * u <= B,
        example=[R == 10, u == 1 / 10, B == 5, N == 10, e == 1],
    ):
        return show(R * e >= N * e) and show(R * e > R * u) and show(u < e)


# --- 2. From symbol bounds to radius bounds ---------------------------------------------------------


@theorem
def a_large_symbol_gives_a_large_radius():
    """If R >= Psi and Psi >= N (the symbol w is past the threshold where Psi(w) >= N), then R >= N."""
    R, Psi, N = (unknown(name) for name in ("R", "Psi", "N"))
    with given(R >= Psi, Psi >= N):
        return show(R >= N)


@theorem
def a_small_symbol_gives_a_small_radius():
    """If R <= Phi and Phi <= K (symbols <= k, Phi monotone, K = Phi(k)), then R <= K."""
    R, Phi, K = (unknown(name) for name in ("R", "Phi", "K"))
    with given(R <= Phi, Phi <= K):
        return show(R <= K)


@theorem
def the_counter_symbol_is_at_least_the_count():
    """The symbol is w_n = 1 + c_n with c_n >= 0, so c_n >= N gives w_n >= N + 1 > N."""
    w, c, N = (unknown(name) for name in ("w", "c", "N"))
    with given(c >= 0, w == 1 + c, c >= N):
        return show(w >= N + 1) and show(w > N)


@theorem
def the_counter_symbol_is_bounded_by_the_final_count():
    """If c_n <= C for all n then w_n = 1 + c_n <= 1 + C."""
    w, c, C = (unknown(name) for name in ("w", "c", "C"))
    with given(c <= C, w == 1 + c):
        return show(w <= 1 + C)


# --- 3. Exact integer model of the guess counter ----------------------------------------------------


def guess(P, e, s):
    """a_s = least a <= s with P(e, a, b) for all b <= s, else s + 1 (the sentinel)."""
    for a in range(s + 1):
        if all(P(e, a, b) for b in range(s + 1)):
            return a
    return s + 1


def counter(P, e, s):
    """c(e, s) = number of s' in 1..s with a_{s'} != a_{s'-1}."""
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


# e in A: the counter stops growing. e not in A: it grows without a bound.
assert counter(P_has_witness, 1, 60) == counter(P_has_witness, 1, 20) == 3
assert counter(P_has_none, 0, 20) == 19
assert counter(P_has_none, 0, 60) == 59


@theorem
def the_counter_moves_by_at_most_one_per_stage():
    """In the model the counter is nondecreasing with steps 0 or 1 (so the symbol sequence 1 + c has steps <= 1)."""
    for P, e in ((P_has_witness, 1), (P_has_none, 0)):
        cs = [counter(P, e, s) for s in range(40)]
        if not all(0 <= cs[i + 1] - cs[i] <= 1 for i in range(39)):
            return False
    return True


# --- 4. What is not shown ---------------------------------------------------------------------------


@theorem
def gmps_theorem_1_4_skew_shift():
    """GMPS Thm 1.4 (statement read, proof not): X ~ N^Z x T, P^M on X conjugate to (w, th) -> (sigma w, th + f(w))."""
    return sorry("gmps_theorem_1_4: arXiv:2207.14351 v1, statement read only; m0 != m1")


@theorem
def gmps_uniform_control():
    """On X for all t >= 0: pair {0,1} nearest, all gaps >= d0 > 0, E < 0."""
    return sorry("gmps-uniform-control: not read")


@theorem
def gmps_symbol_size():
    """Psi(w_n) <= R_n <= Phi(max of symbols near n); Psi -> infinity, Phi finite nondecreasing."""
    return sorry("gmps-symbol-size: not read")


@theorem
def margin_on_symbol_compacts():
    """Symbols <= K for all n gives a compact orbit closure in X and a common margin e_K > 0."""
    return sorry("margin-on-symbol-compacts: not read")


@theorem
def computable_conjugacy():
    """h(w, th) is computable from computable (w, th), uniformly: nested rational boxes B_u, diameter <= C 2^-|u|."""
    return sorry("computable-conjugacy: new hypothesis, needs an effective GMPS; not in the paper")


@theorem
def radius_computable_on_X():
    """R_n(x) is computable from x and n on X (flow computable: r2-g9-t3-flow-computable, proved-conditional)."""
    return sorry("radius-computable-on-X: used only for membership in Sigma_2, not for hardness")


@theorem
def guess_sequence_lemma():
    """For decidable P: exists a forall b P(e,a,b) iff the counter c(e, s) is bounded in s; else c -> infinity."""
    return sorry("guess-sequence-lemma: hand proof in the .md section 3; the model above is evidence only")


@theorem
def fixed_pair_m1_is_sigma2_hard_on_computable_starts():
    """The lemma, conditional on the seven sorries above. The algebra of sections 1 and 2 is checked."""
    return (
        unbounded_radii_leave_no_common_margin()
        and a_large_symbol_gives_a_large_radius()
        and a_small_symbol_gives_a_small_radius()
        and the_counter_symbol_is_at_least_the_count()
        and the_counter_symbol_is_bounded_by_the_final_count()
        and the_counter_moves_by_at_most_one_per_stage()
        and gmps_theorem_1_4_skew_shift()
        and gmps_uniform_control()
        and gmps_symbol_size()
        and margin_on_symbol_compacts()
        and computable_conjugacy()
        and radius_computable_on_X()
        and guess_sequence_lemma()
    )
