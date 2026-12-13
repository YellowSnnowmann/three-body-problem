"""b4-a-admission-m1-hardness: the program for the .md of the same stem.

Node A (admission), inventory residual a-admission-r20 (the Sigma_2 hardness of fixed-pair M1).
The status is PROVED-CONDITIONAL: the impossibility is proved modulo the stated GMPS theorems,
while the effective hardness is a reduction to one precise obstruction, NOT the same conditional
hardness proof re-issued:

  * The physical admission predicate on the GMPS set X is the set of points with bounded forward
    symbols.  That set is a countable union of closed nowhere dense sets: it is meagre, neither
    open nor closed, and no decider reading a name of a point can decide it, nor can any program
    semi-decide it in either direction.  This part is unconditional modulo the STATEMENTS of GMPS
    (J1 to J3: the conjugacy, the uniform control, the symbol-size join), the a1 turn sandwich Mar,
    and textbook computable
    analysis.  It does NOT use J5, and it does NOT use the earlier leaf's J4.
  * The EFFECTIVE hardness (Sigma_2-completeness on computable names) is conditional on the single
    new hypothesis J5 (the forward conjugacy h is computable).  J5 is not supplied by the published
    GMPS proof: its thresholds carry the unnamed constants C(i, j) of Prop 4.2.  This is the precise
    obstruction, a named sorry below.
  * Even granting J5, the hardness is about a set of computable, non-rational points and is silent
    about exact rational starts.  A rational decider is not excluded; a named sorry records this.

What this program checks, by exact integer/rational arithmetic and finite combinatorial models:
  (A) the margin/radius algebra (a turn with c*B <= R*u <= C*B: common margin <=> radius bound);
  (B) the symbol chain (bounded symbols <=> bounded turn radii, via monotone Phi and Psi -> oo);
  (C) the guess counter of the reduction, in two integer models;
  (D) the no-open-certificate combinatorics: every finite cylinder meets both a bounded-symbol point
      and an unbounded-symbol point, and the bounded-symbol family is a union of closed nowhere
      dense sets.

NOT checked (each a named sorry below): every step that reads GMPS, the effective-GMPS obstruction,
and the three delimiters.  No float is used; the program is exact.
"""

from chemlean import *

# ---------------------------------------------------------------------------------------------
# A. Margin / radius algebra.  LM = 275/686 (lower sandwich), UM = 345/343 (upper sandwich),
#    from c2-m1-a1 at every far turn:  LM*B <= u*R <= UM*B.
# ---------------------------------------------------------------------------------------------


@theorem
def unbounded_radii_leave_no_common_margin():
    """At a turn R*u <= B.  If R >= N and N*e > B then u < e, so no e > 0 is a common margin when
    the turn radii are unbounded."""
    R, u, B, N, e = (unknown(name) for name in ("R", "u", "B", "N", "e"))
    with given(
        R > 0,
        u > 0,
        B > 0,
        N > 0,
        e > 0,
        R >= N,
        N * e > B,
        R * u <= B,
        example=[R == 10, u == 1 / 10, B == 5, N == 10, e == 1],
    ):
        return show(R * e >= N * e) and show(R * e > R * u) and show(u < e)


@theorem
def a_radius_bound_gives_a_common_margin():
    """a1 sandwich: at a far turn c*B <= u*R (c = 275/686 > 0).  With R <= K, u*R >= c*B gives
    u >= c*B/K > 0: a bounded turn radius is a common margin, directly.  No compactness input is
    used, so J4 (margin on symbol compacts) is not needed for the verdict."""
    u, R, B, c, K = (unknown(name) for name in ("u", "R", "B", "c", "K"))
    with given(u > 0, R > 0, B > 0, c > 0, K > 0, u * R >= c * B, R <= K):
        return show(u * K >= u * R) and show(u * K >= c * B) and show(u >= c * B / K)


# ---------------------------------------------------------------------------------------------
# B. From symbol bounds to radius bounds (J3, the monotone symbol functions).
# ---------------------------------------------------------------------------------------------


@theorem
def a_large_symbol_gives_a_large_radius():
    """J3: Psi(w_n) <= R_n.  If Psi >= N then R_n >= N: a large symbol forces a large radius."""
    R, Psi, N = (unknown(name) for name in ("R", "Psi", "N"))
    with given(Psi <= R, Psi >= N):
        return show(R >= N)


@theorem
def a_small_symbol_gives_a_small_radius():
    """J3: R_n <= Phi(max symbols near n), Phi nondecreasing.
    If all symbols are <= k then R <= Phi(k)."""
    R, Phi, K = (unknown(name) for name in ("R", "Phi", "K"))
    with given(Phi >= R, Phi <= K):
        return show(R <= K)


@theorem
def the_symbol_chain_is_the_admit_identity():
    """Claim 2.1 of the .md: the two J3 directions give
    Admit(x) = (sup_n R_n < oo) = (sup_n w_n < oo) for x in X."""
    return a_large_symbol_gives_a_large_radius() and a_small_symbol_gives_a_small_radius()


# ---------------------------------------------------------------------------------------------
# C. The guess counter of the reduction, run exactly in two integer models.
# ---------------------------------------------------------------------------------------------


def guess(P, e, s):
    """a_s = least a <= s with P(e, a, b) for all b <= s, else the sentinel s + 1."""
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
    """exists a forall b: the witness is a = 3 (for e = 1)."""
    return a == 3 or b < a + 2


def P_has_none(e, a, b):
    """No witness: every a fails at b = a + 2."""
    return b < a + 2


# e in A: the counter stops growing (bounded).  e not in A: it grows without bound.
assert counter(P_has_witness, 1, 60) == counter(P_has_witness, 1, 20) == 3
assert counter(P_has_none, 0, 20) == 19
assert counter(P_has_none, 0, 60) == 59


@theorem
def the_counter_moves_by_at_most_one_per_stage():
    """In the model the counter is nondecreasing with steps 0 or 1, so the symbol w_n = 1 + c_n has
    steps at most 1 (w^e_n <= n + 1, which the weak box form of J5 needs)."""
    for P, e in ((P_has_witness, 1), (P_has_none, 0)):
        cs = [counter(P, e, s) for s in range(40)]
        if not all(0 <= cs[i + 1] - cs[i] <= 1 for i in range(39)):
            return False
    return True


@theorem
def the_counter_symbol_is_at_least_the_count():
    """w_n = 1 + c_n with c_n >= 0, so c_n >= N gives w_n >= N + 1 > N (unbounded count ->
    unbounded symbols)."""
    w, c, N = (unknown(name) for name in ("w", "c", "N"))
    with given(c >= 0, w == 1 + c, c >= N):
        return show(w >= N + 1) and show(w > N)


@theorem
def the_counter_symbol_is_bounded_by_the_final_count():
    """If c_n <= C for all n then w_n = 1 + c_n <= 1 + C (bounded count -> bounded symbols)."""
    w, c, C = (unknown(name) for name in ("w", "c", "C"))
    with given(c <= C, w == 1 + c):
        return show(w <= 1 + C)


# ---------------------------------------------------------------------------------------------
# D. No open certificate.  In the shift model (one-sided words over N, infty allowed), the
#    bounded-symbol set is a countable union of closed nowhere dense sets, so it is neither open
#    nor closed and no finite-prefix decider exists.  Only J1 and J3 enter; J5 does not.
# ---------------------------------------------------------------------------------------------


@theorem
def every_cylinder_meets_a_bounded_point_and_an_unbounded_point():
    """Fix any finite prefix u.  The cylinder of u holds a point whose forward symbols are all
    <= max(u, 1) (extend by 1s) and a point whose symbols grow without bound (extend by cap+1,
    cap+2, ...).  So the bounded-symbol set and its complement are both dense, and neither is open:
    no decider that reads only a finite prefix of a name can decide admission."""
    for L in range(0, 7):
        u = tuple(1 + (i % 5) for i in range(L))
        cap = max(u) if u else 1
        bounded = u + (1,) * 60
        unbounded = u + tuple(cap + 1 + j for j in range(60))
        if max(bounded) > cap:  # bounded point really is bounded by cap
            return False
        if bounded[:L] != u or unbounded[:L] != u:  # both in the same cylinder
            return False
        if max(unbounded[L:]) <= cap:  # unbounded point exceeds every fixed cap
            return False
        if not unbounded[-1] > unbounded[L]:  # strictly growing tail -> sup = infinity
            return False
    return True


@theorem
def each_bounded_symbol_set_is_nowhere_dense():
    """C_K = {all forward symbols <= K}.  Every finite cylinder has a point outside C_K: extend the
    prefix u by the single symbol K+1, so the point carries a symbol above K.  Hence C_K has empty
    interior, so it is nowhere dense.  The bounded-symbol set is the increasing union of the C_K
    because a point bounded by K is bounded by K+1."""
    for K in range(0, 8):
        for L in range(0, 5):
            u = tuple(1 + (i % 3) for i in range(L))
            outside_C_K = u + (K + 1,) + (1,) * 20
            if outside_C_K[:L] != u:  # same cylinder as u
                return False
            if max(outside_C_K) <= K:  # a symbol exceeds K, so the point is outside C_K
                return False
    return True


@theorem
def admit_is_neither_open_nor_closed():
    """Combining D: the bounded-symbol set meets every cylinder and so does its complement, so it is
    neither open nor closed.  This is the unconditional half: it needs J1 and J3, not J5."""
    return (
        every_cylinder_meets_a_bounded_point_and_an_unbounded_point()
        and each_bounded_symbol_set_is_nowhere_dense()
    )


# ---------------------------------------------------------------------------------------------
# E. What is not shown: each GMPS read-step, the effective-GMPS obstruction, and the two delimiters
#    is a named sorry.  J4 of the earlier leaf (margin on symbol compacts) is NOT needed: see
#    a_radius_bound_gives_a_common_margin.
# ---------------------------------------------------------------------------------------------


@theorem
def gmps_theorem_1_4_skew_shift():
    """J1.  GMPS Thm 1.4 (statement read, proof NOT read): for m0 != m1, X ~ N^Z x T, and P^M on X
    is conjugate to (w, th) -> (sigma w, th + f(w))."""
    return sorry("J1 gmps-theorem-1-4: arXiv:2207.14351 v1, statement read only; m0 != m1")


@theorem
def gmps_uniform_control():
    """J2.  On X for all t >= 0: pair {0,1} is nearest, all gaps >= d0 > 0, E < 0.  Unread."""
    return sorry("J2 gmps-uniform-control: not read")


@theorem
def gmps_symbol_size():
    """J3.  Psi(w_n) <= R_n <= Phi(max symbols near n); Psi -> oo, Phi finite nondecreasing."""
    return sorry("J3 gmps-symbol-size: not read")


@theorem
def computable_conjugacy():
    """J5.  The forward map h(w, th) = x is computable on computable arguments, uniformly, in the
    weak box form diam B_u <= g(|u|, max symbol), g(n, n+1) -> 0.  A NEW hypothesis; not in GMPS;
    not known true.  This is the load-bearing hypothesis of the effective hardness."""
    return sorry("J5 computable-conjugacy: new hypothesis, needs effective GMPS; not in the paper")


@theorem
def effective_gmps_theta_star():
    """The effective-GMPS obstruction.  J5 needs the GMPS thresholds made explicit; the first
    non-effective constants are C(i, j) of GMPS Prop 4.2 (remainder bounds with no value).  The
    published proof is constructive in form but names no C(i, j), so the coding h is not shown
    computable.  This is why the effective hardness cannot be read off the literature."""
    return sorry(
        "effective-GMPS: J5 needs C(i, j) of GMPS Prop 4.2 made explicit; named in "
        "b4-a-admission-effective-gmps-rational-membership section 2; not in the paper"
    )


@theorem
def radius_computable_on_X():
    """J6.  R_n(x) is computable from a name of x and from n on X, so R_n <= K is Pi_1 in the name.
    Used only for the upper bound (membership in Sigma_2), not for hardness."""
    return sorry("J6 radius-computable-on-X: r2-g9-t3-flow-computable, proved-conditional")


@theorem
def arithmetic_hierarchy_facts():
    """J7.  Sigma_2 = exists forall decidable; closed under bounded quantifiers; the hierarchy is
    strict, so Sigma_2 is not contained in Sigma_1 or Pi_1."""
    return sorry("J7 arithmetic-hierarchy: Soare ch. IV, not opened; closure and strictness only")


@theorem
def sigma2_hardness_does_not_reach_rational_starts():
    """Delimiter 6.1.  The reduction's points x_e = h(w^e, 0) carry non-periodic symbol sequences
    and are not the rational points.  Hardness on computable starts is silent about exact rational
    starts: it is NOT an impossibility proof for a rational decision procedure."""
    return sorry(
        "6.1 sigma2-vs-rational: reduction produces non-rational points; logical delimiter"
    )


@theorem
def equal_inner_masses_are_outside_the_reduction():
    """Delimiter 6.2.  J1 needs m0 != m1.  At m0 = m1 there is no X of Thm 1.4 (N3 = 0; the
    isolating block degenerates), so the reduction is empty there."""
    return sorry("6.2 m0-equals-m1: J1 needs m0 != m1; reduction empty at equal inner masses")


@theorem
def hardness_is_compatible_with_a_rational_decider():
    """Delimiter 6.3 (new).  The hardness is about computable, non-rational points.  A closed null
    nowhere dense invariant set can carry a Zariski-dense set of rational points while no
    box-and-variety certificate accepts them (r2-g9-t3-rational-points-on-thin-sets, Theorem C).
    So Sigma_2-hardness on computable starts does not, even with J5, obstruct a decider on rational
    starts; the obstruction there is S1/S3, a different question."""
    return sorry(
        "6.3 hardness-vs-rational: hardness is compatible with a rational decider; "
        "r2-g9-t3-rational-points-on-thin-sets Theorem C; the rational question is S1/S3"
    )


@theorem
def b4_a_admission_m1_hardness():
    """The verdict, assembled.  Checked here: the margin algebra without compactness (A), the symbol
    chain (B), the guess counter models (C), the no-open-certificate combinatorics (D).  The
    dynamical input (J1, J2, J3), the new hypothesis (J5), the effective-GMPS obstruction, the
    flow-computability (J6), the hierarchy facts (J7), and the three delimiters are the named
    sorries above.  Proved-conditional: the impossibility is shown modulo J1-J3 and Mar; the
    effective hardness is pinned to J5, which the literature does not supply."""
    return (
        unbounded_radii_leave_no_common_margin()
        and a_radius_bound_gives_a_common_margin()
        and a_large_symbol_gives_a_large_radius()
        and a_small_symbol_gives_a_small_radius()
        and the_symbol_chain_is_the_admit_identity()
        and the_counter_moves_by_at_most_one_per_stage()
        and the_counter_symbol_is_at_least_the_count()
        and the_counter_symbol_is_bounded_by_the_final_count()
        and every_cylinder_meets_a_bounded_point_and_an_unbounded_point()
        and each_bounded_symbol_set_is_nowhere_dense()
        and admit_is_neither_open_nor_closed()
        and gmps_theorem_1_4_skew_shift()
        and gmps_uniform_control()
        and gmps_symbol_size()
        and computable_conjugacy()
        and effective_gmps_theta_star()
        and radius_computable_on_X()
        and arithmetic_hierarchy_facts()
        and sigma2_hardness_does_not_reach_rational_starts()
        and equal_inner_masses_are_outside_the_reduction()
        and hardness_is_compatible_with_a_rational_decider()
    )


# Prints:
#
#     M1 admission: bounded-symbol set is meagre, neither open nor closed (unconditional, J1+J3);
#     effective Sigma_2-hardness pinned to J5, which GMPS do not supply; rational starts and
#     m0 = m1 not covered. Counter witness case stops at 3; no-witness case reaches s - 1 at
#     s = 60 (59).
#
@main
def run():
    print(
        "M1 admission: bounded-symbol set is meagre, neither open nor closed "
        "(unconditional, J1+J3); effective Sigma_2-hardness pinned to J5, which GMPS do not "
        "supply; rational starts and m0 = m1 not covered. "
        f"Counter witness case stops at {counter(P_has_witness, 1, 60)}; "
        f"no-witness case reaches s - 1 at s = 60 ({counter(P_has_none, 0, 60)})."
    )
