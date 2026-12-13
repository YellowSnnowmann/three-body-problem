"""Leaf b4-t-termination-b4-hardness-effective-computable-start-theorem.

The EFFECTIVE, computable-start form of the c2-m1-c3 hardness theorem (residual id
t-termination-r61, group t-termination / node T3). On the Guardia-Martin-Paradela-Seara (GMPS)
set X, the fixed-pair property M ("same pair nearest at every time, NOHIT(d), one common margin")
is Sigma_2-hard on computable starts, and Sigma_2-complete on the promise set, PROVIDED the GMPS
construction is effective (a computable nested-box conjugacy) and turn radii are computable.

What this program CHECKS, exactly (no float; every number exact):

  Part A  the margin algebra: a turn with a large radius has a small margin, so sup R_n =
          infinity forces inf u_n = 0; and a margin floor gives a radius ceiling (the two
          directions of the sandwich u_n R_n ~ B).
  Part B  the symbol-to-radius chain: R_n >= Psi(w_n) and R_n <= Phi(max of nearby symbols)
          turn "symbols bounded" into "radii bounded" and back (Claim 2.1 of the source).
  Part C  the guess counter (recursion theory): a count that gains d in {0,1} at each stage is
          nondecreasing and at most the stage; once the count stops it stays stopped (bounded);
          the exact integer model reproduces a bounded case (c = 0) and an unbounded case.
  Part D  a finite model of the many-one reduction: an index set A = {e : exists a forall b
          P(e,a,b)} equals the set of e whose counter is bounded, hence whose start x_e is in M.
  Part E  the induction that a common margin, carried through a trip and never lowered, holds at
          every turn.

What is NOT shown here, named as a `sorry` (the .md names the source and the section):

  S1  GMPS Theorem 1.4: X ~ N^Z x T and P^M on X is conjugate to the skew shift. STATEMENT READ
      (fetched text of arXiv:2207.14351 v1, abstract and section 1.1). Proof NOT read.
  S2  GMPS uniform control (U): on all of X, for all t >= 0, pair {0,1} nearest, gaps >= d0 > 0,
      E < 0. NOT read.
  S3  GMPS symbol size (LS): Psi(w_n) <= R_n <= Phi(max of symbols near n), Psi -> infinity, Phi
      finite nondecreasing. NOT read.
  S4  margin on compact symbol sets: symbols <= K put the orbit in a compact set of X where the
      margin u is continuous and positive, so a common margin e_K > 0 exists. NOT read.
  S5  EFF (the effective conjugacy, the NEW hypothesis, CORRECTED here): a computable family of
      rational boxes B_{u,J} cut out by a finite word u and a rational theta-interval J, with
      diam B_{u,J} <= g(|u|, max symbol in u) + L |J|, g computable, g(n, n+1) -> 0. S1 alone
      gives the rate only at a fixed symbol bound; the diagonal rate is an extra effective
      estimate (.md section 2.2). Needs an effective re-run of the GMPS proof.
  S6  RCOMP (turn radii computable): R_n(x) is computable from a name of x in X and n, uniformly,
      so "R_n <= K" is Pi_1 in the name. Extends r2-g9-t3-flow-computable (which computes size,
      not turn radii); the extra step is locating the n-th turn. NOT proved here.
  S7  the guess-sequence lemma for an arbitrary decidable P: exists a forall b P(e,a,b) iff the
      counter c(e, s) is bounded in s. Recursion theory; hand proof in the .md section 3. The
      program checks the sequence-level facts (Part C) and the model (Part D), not the quantifier
      over P, which chemlean cannot state.

JOINS MADE BY READING (no program checks them): S1 to S7 above; the reading of "start" and "hit"
from general_theorem.chem.py; the identification of the GMPS section with the repo's far-body
turn (the_end_state). No source beyond GMPS v1 is used; GMPS proofs were NOT read. Soare is named
for the arithmetic-hierarchy facts only and was not opened. No float run is used.
"""

from fractions import Fraction

from chemlean import *

# Pinch constants (b4-m2-transfers-*, c2-m1-a1): at a far turn u_n R_n is pinned between c_lo B
# and C_hi B for positive constants; only positivity is used here.
C_LO = Fraction(104, 441)
C_HI = Fraction(2)


# =================================================================================================
# Part A. Margin algebra. A large turn radius leaves no common margin.
# =================================================================================================


@theorem
def unbounded_radii_leave_no_common_margin():
    """At a turn r u <= b. If r >= n and n e > b then u < e. So along turns with R_n -> infinity
    no e > 0 is a common margin: sup_n R_n = infinity forces liminf_n u_n = 0."""
    r, u, b, n, e = (unknown(name) for name in ("r", "u", "b", "n", "e"))
    with given(
        r > 0,
        u > 0,
        b > 0,
        n > 0,
        e > 0,
        r >= n,
        n * e > b,
        r * u <= b,
        example=[r == 10, u == Fraction(1, 10), b == 5, n == 10, e == 1],
    ):
        return show(r * e >= n * e) and show(r * e > r * u) and show(u < e)


@theorem
def a_margin_floor_gives_a_radius_ceiling():
    """The converse: u r <= C_hi b and u >= psi > 0 give r <= C_hi b / psi. A common margin bounds
    the turn radii; so M (a common margin) and R (a radius ceiling) are the same on X."""
    r, u, psi, b = (unknown(name) for name in ("r", "u", "psi", "b"))
    with given(
        r > 0,
        u > 0,
        psi > 0,
        b > 0,
        u * r <= C_HI * b,
        u >= psi,
        example=[r == 3, u == 1, psi == Fraction(1, 2), b == 3],
    ):
        return show(C_HI * b / psi >= r)


# =================================================================================================
# Part B. From symbol bounds to radius bounds. Claim 2.1 of the source.
# =================================================================================================


@theorem
def a_large_symbol_gives_a_large_radius():
    """r >= Psi and Psi >= n give r >= n. So an unbounded symbol sequence makes sup_n R_n =
    infinity (LS)."""
    r, psi, n = (unknown(name) for name in ("r", "psi", "n"))
    with given(psi <= r, psi >= n):
        return show(r >= n)


@theorem
def a_small_symbol_gives_a_small_radius():
    """r <= Phi and Phi <= k give r <= k when all symbols are <= k and k = Phi(k) (Phi
    nondecreasing). So a bounded symbol sequence makes sup_n R_n < infinity."""
    r, phi, k = (unknown(name) for name in ("r", "phi", "k"))
    with given(phi >= r, phi <= k):
        return show(r <= k)


@theorem
def bounded_symbols_give_bounded_radii():
    """The two halves together: sup_n w_n < infinity iff sup_n R_n < infinity, given LS. This is
    the equivalence that turns M into a property of the symbol sequence only."""
    return a_large_symbol_gives_a_large_radius() and a_small_symbol_gives_a_small_radius()


@theorem
def the_counter_symbol_is_at_least_the_count():
    """Symbol w_n = 1 + c_n with c_n >= n gives w_n >= n + 1 > n. So a counter that passes every
    bound makes the symbols unbounded, hence (Part B) the radii unbounded, hence not M."""
    w, c, n = (unknown(name) for name in ("w", "c", "n"))
    with given(c >= 0, w == 1 + c, c >= n):
        return show(w >= n + 1) and show(w > n)


@theorem
def the_counter_symbol_is_bounded_by_the_final_count():
    """If c_n <= C for all n then w_n = 1 + c_n <= 1 + C: a bound on the counter is a bound on the
    symbols, hence (Part B) on the radii, hence a common margin exists."""
    w, c, cap = (unknown(name) for name in ("w", "c", "cap"))
    with given(c <= cap, w == 1 + c):
        return show(w <= 1 + cap)


# =================================================================================================
# Part C. The guess counter (recursion theory).
# =================================================================================================


@theorem
def the_counter_steps_by_zero_or_one():
    """A count c that gains d in {0,1} at each stage is nondecreasing and at most the stage index.
    This is the shape of c(e, s) = #{t <= s : a_t != a_{t-1}}: one change at most per stage."""
    c, idx, d = (unknown(n) for n in ("c", "idx", "d"))
    return repeats(
        [(c, c + d), (idx, idx + 1)],
        start=[(c, 0), (idx, 0)],
        keeps=[c >= 0, c <= idx],
        new=[d],
        each=[d >= 0, d <= 1],
    )


@theorem
def once_the_count_stops_it_stays_bounded():
    """If from some stage the step d is 0, the count is bounded by its value there. Contrapositive:
    an UNBOUNDED count has d = 1 infinitely often, i.e. a_s keeps changing: no witness, and the
    symbols w_n = 1 + c_n are unbounded."""
    c, d, bound = (unknown(n) for n in ("c", "d", "bound"))
    with given(bound >= 0):
        return repeats(
            [(c, c + d)],
            start=[(c, 0)],
            keeps=[c <= bound],
            new=[d],
            each=[d == 0],
        )


# --- exact integer model of the counter -----------------------------------------------------------


def guess(p, e, s):
    """a_s = the least a <= s with p(e, a, b) for every b <= s, else the sentinel s + 1."""
    for a in range(s + 1):
        if all(p(e, a, b) for b in range(s + 1)):
            return a
    return s + 1


def counter(p, e, s):
    """c(e, s) = number of t in 1..s with a_t != a_{t-1}."""
    count, prev = 0, guess(p, e, 0)
    for t in range(1, s + 1):
        cur = guess(p, e, t)
        if cur != prev:
            count += 1
        prev = cur
    return count


def p_witness(e, a, b):
    """A fixed decidable p with a least witness a = 3 (for e = 1): p(e,a,b) iff a==3 or b<a+2."""
    return a == 3 or b < a + 2


def p_none(e, a, b):
    """A fixed decidable p with no witness: every a fails at b = a + 2."""
    return b < a + 2


def p_model(e, a, b):
    """The reduction model: p(e,a,b) iff b < a, or a = 0 and e is even. A witness exists iff e is
    even (a = 0 works exactly for even e)."""
    return (b < a) or (a == 0 and e % 2 == 0)


# witness case: the counter stops growing (bounded by 3).
assert counter(p_witness, 1, 60) == counter(p_witness, 1, 20) == 3
# no-witness case: c(e, s) = s - 1, which passes every bound.
assert counter(p_none, 0, 20) == 19
assert counter(p_none, 0, 60) == 59
# the reduction model: even e has counter 0 (bounded); odd e has counter s (unbounded).
assert counter(p_model, 2, 30) == 0
assert counter(p_model, 4, 30) == 0
assert counter(p_model, 3, 30) == 30
assert counter(p_model, 5, 30) == 30


@theorem
def the_counter_moves_by_at_most_one_per_stage():
    """In each model the counter is nondecreasing with steps 0 or 1, so the symbol sequence 1 + c
    has steps <= 1 (the property w^e_n <= n + 1 that EFF's rate relies on)."""
    for p, e in ((p_witness, 1), (p_none, 0), (p_model, 2), (p_model, 3)):
        cs = [counter(p, e, s) for s in range(40)]
        if not all(0 <= cs[i + 1] - cs[i] <= 1 for i in range(39)):
            return False
    return True


# =================================================================================================
# Part D. A finite model of the many-one reduction.
# =================================================================================================


@theorem
def the_reduction_model_is_correct():
    """On the model family p_model, the index set A = {e : exists a forall b p_model(e,a,b)}
    equals {e : the counter c(e, .) is bounded} equals {e : the symbol sequence 1 + c(e, .) is
    bounded} equals {e : x_e is in M} (by Part B). Here A is the even numbers, checked on 40."""
    big = 40
    a_set = [
        e for e in range(big) if any(all(p_model(e, a, b) for b in range(big)) for a in range(big))
    ]
    bounded = [e for e in range(big) if counter(p_model, e, 200) == counter(p_model, e, 100)]
    even = [e for e in range(big) if e % 2 == 0]
    return a_set == bounded == even


@theorem
def a_decision_method_for_m_would_decide_a():
    """If M were decidable on the promise set, then A (an undecidable Sigma_2 set in the real
    problem) would be decidable through the reduction e -> x_e. Finite model: the indicator of M
    equals the indicator of A on the model promise."""
    return all(
        (counter(p_model, e, 200) == counter(p_model, e, 100)) == (e % 2 == 0) for e in range(40)
    )


@theorem
def the_margin_carries_from_turn_to_turn():
    """The induction the symbol-level reduction needs: a margin j that is >= e at the start and is
    never lowered by a trip is >= e at every turn. (Same shape as the object-J induction.)"""
    j, j0, e, rise = (unknown(n) for n in ("j", "j0", "e", "rise"))
    with given(j0 >= e):
        return repeats(
            [(j, j + rise)], start=[(j, j0)], keeps=[j >= e], new=[rise], each=[rise >= 0]
        )


# =================================================================================================
# Part E. The named sorries: the GMPS inputs and the effective-construction hypotheses.
# =================================================================================================


@theorem
def gmps_theorem_1_4_skew_shift():
    """GMPS Thm 1.4 (statement read, proof NOT): for m0 != m1, X ~ N^Z x T and P^M on X is
    conjugate to (w, th) -> (shift w, th + f(w)), f continuous."""
    return sorry("S1 gmps_theorem_1_4: arXiv:2207.14351 v1, statement read only; m0 != m1")


@theorem
def gmps_uniform_control():
    """S2 (U): on all of X, for all t >= 0: pair {0,1} nearest, gaps >= d0 > 0, E < 0. NOT
    read."""
    return sorry("S2 gmps_uniform_control: not read")


@theorem
def gmps_symbol_size():
    """S3 (LS): Psi(w_n) <= R_n <= Phi(max of symbols near n); Psi -> infinity, Phi finite and
    nondecreasing. NOT read."""
    return sorry("S3 gmps_symbol_size: not read")


@theorem
def margin_on_symbol_compacts():
    """S4: symbols <= K for all n put the orbit in a compact subset of X on which u is continuous
    and positive, so a common margin e_K > 0 exists. NOT read."""
    return sorry("S4 margin_on_symbol_compacts: not read")


@theorem
def effective_nested_box_conjugacy():
    """S5 EFF (NEW hypothesis, CORRECTED): a computable family of rational boxes B_{u,J} cut out
    by a finite word u and a rational theta-interval J, with h(cyl(u,J)) = B_{u,J} cap X and
    diam B_{u,J} <= g(|u|, max symbol in u) + L |J|, g computable, g(n, n+1) -> 0. The
    theta-pinning is required: boxes cut out by w alone cannot shrink below the circle fibre diam.
    Strictly stronger than S1 (the .md proves the homeomorphism alone gives no diagonal rate).
    Needs an effective re-run of the GMPS proof; not in the paper."""
    return sorry(
        "S5 EFF: effective nested-box conjugacy with the diagonal rate g(n, n+1) -> 0; strictly "
        "stronger than GMPS Thm 1.4; theta-pinning corrected; needs an effective GMPS proof"
    )


@theorem
def turn_radii_computable():
    """S6 RCOMP: R_n(x) is computable from a name of x in X and n, uniformly, so R_n <= K is
    Pi_1 in the name. Extends r2-g9-t3-flow-computable (size) by locating the n-th turn. Used
    only for the Sigma_2 upper bound, not for hardness."""
    return sorry(
        "S6 RCOMP: turn radii computable from the name; extends flow-computable; not proved"
    )


@theorem
def guess_sequence_lemma():
    """S7: for a decidable P, exists a forall b P(e, a, b) iff the counter c(e, s) is bounded in
    s; otherwise c -> infinity. Hand proof in the .md section 3. The program checks the
    sequence-level facts and the model, not the quantifier over P."""
    return sorry("S7 guess_sequence_lemma: hand proof in the .md; the model above is evidence only")


# =================================================================================================
# Assembly.
# =================================================================================================


@theorem
def fixed_pair_m1_is_sigma2_hard_on_computable_starts():
    """b4-t-termination-b4-hardness-effective-computable-start-theorem, conditional on S1 to S7.

    The checkable content (Parts A to E):
      (i)   on X, M(x) iff sup_n w_n < infinity (Parts A, B and the counter algebra);
      (ii)  the counter c(e, .) is nondecreasing with steps <= 1 and bounded iff a_s stabilises,
            and the symbol sequence 1 + c(e, .) inherits the steps (Part C);
      (iii) the many-one reduction e -> x_e is correct in the model A = bounded = even (Part D);
      (iv)  a common margin carries from turn to turn (Part E induction).
    The conclusion: {computable starts in X with M} is Sigma_2-hard, and Sigma_2-complete on the
    promise set, PROVIDED S1 to S7. Hardness is shown; completeness needs S6. This is not a proof
    of the lemma: S5 (the effective conjugacy) and S6 are open, and S5 is the one new
    hypothesis."""
    return (
        unbounded_radii_leave_no_common_margin()
        and a_margin_floor_gives_a_radius_ceiling()
        and bounded_symbols_give_bounded_radii()
        and the_counter_symbol_is_at_least_the_count()
        and the_counter_symbol_is_bounded_by_the_final_count()
        and the_counter_steps_by_zero_or_one()
        and once_the_count_stops_it_stays_bounded()
        and the_counter_moves_by_at_most_one_per_stage()
        and the_reduction_model_is_correct()
        and a_decision_method_for_m_would_decide_a()
        and the_margin_carries_from_turn_to_turn()
        and gmps_theorem_1_4_skew_shift()
        and gmps_uniform_control()
        and gmps_symbol_size()
        and margin_on_symbol_compacts()
        and effective_nested_box_conjugacy()
        and turn_radii_computable()
        and guess_sequence_lemma()
    )


# Prints:
#
#     b4-t-termination-b4-hardness-effective-computable-start-theorem: margin algebra, symbol-to-
#     radius chain, counter sequence facts, reduction model and turn induction checked; 7 named
#     sorries (GMPS 1.4, U, LS, margin-on-compacts, EFF, RCOMP, the guess-sequence lemma).
#
@main
def run():
    print(
        "b4-t-termination-b4-hardness-effective-computable-start-theorem: margin algebra, "
        "symbol-to-radius chain, counter sequence facts, reduction model and turn induction "
        "checked; 7 named sorries (GMPS 1.4, U, LS, margin-on-compacts, EFF, RCOMP, the "
        "guess-sequence lemma)."
    )
