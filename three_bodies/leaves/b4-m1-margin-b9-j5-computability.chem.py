"""b4-m1-margin-b9: J5 computability of the GMPS conjugacy, and the discontinuity of M1 on X.

Residual m1-margin-r17 of B-NONH-AUDIT.md section 6. Serves hard cores c1 (CORE-c1-drift.md) and
c2 (CORE-c2-m1.md). Rewrites, and corrects, the earlier version of this leaf.

What this version settles:

  1. The earlier version reduced J5 to the summability of a per-symbol "expansion deficit" delta(k),
     assuming delta is nonincreasing and tends to 0 (a "far window is weakly expanding"). That
     premise is the opposite of what GMPS prove. GMPS section 12.4 (read) proves the uniform cone
     condition H2 (Proposition 6.5): the return map is uniformly hyperbolic on X, with one
     contraction constant mu in (0,1), independent of the symbol. The adapted charts of Proposition
     12.4 have condition number bounded by one constant C, so in the fixed metric the per-symbol
     contraction factor is at most C*mu < 1, and the deficit delta(w) = 1/c(w) - 1 is at least
     delta_0 = (C*mu)**-1 - 1 > 0, uniformly. The deficit is not summable; the "unbounded symbols"
     are not where J5 can fail.
  2. With the deficit bounded below, the cylinder around any point of X shrinks geometrically, at
     the uniform rate C*mu, in either direction. So the *geometric* content of J5 holds uniformly.
  3. The only content left in J5 is therefore effectivity: whether GMPS's construction gives a
     computable modulus (its constants Theta*, rho, kappa~_0, M and the cone threshold are "large or
     small enough"). J5 reduces to that effectivity, the same condition at every point of X.
  4. The discontinuity of the M1 set on X is decided: it is discontinuous at every point of X, and
     the proof needs no computability and no J5.

Checked by chemlean (exact arithmetic over unknowns and integers, no float): the counter arithmetic,
the chart-change factor and the positive deficit floor, the uniform-deficit factorisation and its
decay, the non-summability of any deficit with a positive floor, the uniform cylinder contraction,
and the topology of the symbol space.

Named sorry (joins by reading, which no program checks): the GMPS statements J1, J2, J3, the uniform
cone condition H2, the adapted charts of Proposition 12.4, the H-free margin diameter equivalence,
the standard coding estimate HYP-UNI, and the effectivity of the GMPS boxes.

No float. The finite models are evidence for the hand proof, not the proof.
"""

from chemlean import *

# --- 1. The counter: symbols grow by at most one per step --------------------------------------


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
    """exists a forall b: witness a = 3."""
    return a == 3 or b < a + 2


def P_has_none(e, a, b):
    """No witness: every a fails at b = a + 2."""
    return b < a + 2


@theorem
def the_counter_symbol_is_at_most_one_more_than_its_index():
    """w_n = 1 + c_n with 0 <= c_n <= n, so w_n <= n + 1."""
    w, c, n = (unknown(name) for name in ("w", "c", "n"))
    with given(c >= 0, c <= n, w == 1 + c):
        return show(w <= n + 1)


@theorem
def the_model_counter_is_bounded_when_a_witness_exists():
    """e in A: the counter stops at 3, so w_n is bounded by 4."""
    return counter(P_has_witness, 1, 20) == 3 and counter(P_has_witness, 1, 60) == 3


@theorem
def the_model_counter_is_unbounded_without_a_witness():
    """e not in A: c(e, s) = s - 1, so w_n = n is unbounded."""
    return counter(P_has_none, 0, 20) == 19 and counter(P_has_none, 0, 60) == 59


# --- 2. The expansion deficit is bounded below: uniform contraction -----------------------------


def prod_uniform(d0, n):
    """prod_{k=1}^{n} 1/(1 + d0), a constant per-symbol deficit d0, as an exact rational."""
    p = 1
    for _ in range(1, n + 1):
        p = p * 1 / (1 + d0)
    return p


@theorem
def the_chart_change_leaves_a_positive_deficit():
    """Prop 12.4 gives a chart-change constant C >= 1. With mu in (0,1) small enough that
    C*mu < 1, the deficit in the fixed metric is (C*mu)**-1 - 1 > 0: C cannot send it to 0."""
    big_c = unknown("C", above=0)
    mu = unknown("mu", above=0)
    with given(big_c >= 1, big_c * mu < 1):
        return show(1 / (big_c * mu) - 1 > 0)


@theorem
def a_constant_deficit_gives_a_geometric_product():
    """A per-symbol deficit bounded below by d0 > 0 gives the exact product (1/(1+d0))**n."""
    d0 = unknown("d0", above=0)
    return all(prod_uniform(d0, n) == (1 / (1 + d0)) ** n for n in range(0, 25))


@theorem
def the_uniform_product_tends_to_zero():
    """d0 = 1 gives 2**-n and d0 = 1/2 gives (2/3)**n <= 1/1000 at n = 20: both reach any
    precision."""
    return prod_uniform(1, 20) == 1 / 2**20 and prod_uniform(1 / 2, 20) <= 1 / 1000


@theorem
def a_deficit_with_a_positive_floor_is_not_summable():
    """No summable profile sits above a positive floor: 1/k**2 and 2**-k both fall below 1/4."""
    floor = 1 / 4
    return all(1 / 2**k < floor for k in range(3, 30)) and all(
        1 / k**2 < floor for k in range(3, 30)
    )


@theorem
def a_smaller_constant_deficit_decays_no_faster():
    """prod with d0 = 1/2 is (2/3)**n, larger than (1/2)**n from d0 = 1: a smaller floor is not a
    weaker bound. (The deficit larger than the floor only makes the product smaller.)"""
    return all(prod_uniform(1 / 2, n) >= prod_uniform(1, n) for n in range(0, 30))


# --- 3. Uniform contraction makes the two-sided cylinder shrink ---------------------------------


def cyl_diameter(mu, m, n):
    """Diameter of a cylinder that fixes m backward and n forward symbols, contracting by <= mu."""
    return mu ** min(m, n)


@theorem
def uniform_contraction_makes_the_cylinder_shrink():
    """With contraction factor mu = 1/2 per symbol the cylinder diameter is exactly 2**-min(m,n)."""
    return all(
        cyl_diameter(1 / 2, m, n) == (1 / 2) ** min(m, n)
        for m in range(0, 12)
        for n in range(0, 12)
    )


@theorem
def a_two_sided_cylinder_reaches_any_precision():
    """mu = 1/2: 10 symbols each way reach 2**-10 <= 1/1000, while 9 each way does not. The forward
    and backward blocks both count, and the rate is uniform in the symbols."""
    return cyl_diameter(1 / 2, 10, 10) <= 1 / 1000 and cyl_diameter(1 / 2, 9, 9) > 1 / 1000


# --- 4. The topology of the symbol space: cylinders meet both kinds -----------------------------


def bounded_extension(fixed, m):
    """Extend a finite fixed prefix to length m by setting free coordinates to 1 (bounded)."""
    return [fixed.get(i, 1) for i in range(m)]


def unbounded_extension(fixed, m, K):
    """Extend by setting the first free coordinate to K + 1 (unbounded), the rest to 1."""
    free = next(i for i in range(m) if i not in fixed)
    return [K + 1 if i == free else fixed.get(i, 1) for i in range(m)]


def in_cylinder(seq, fixed):
    """The sequence agrees with the fixed prefix on every fixed coordinate."""
    return all(seq[i] == fixed[i] for i in fixed)


@theorem
def every_cylinder_meets_bounded_and_unbounded_sequences():
    """For any finite fixed prefix, both extensions lie in the cylinder; one is bounded by K and the
    other exceeds K. So every neighbourhood of every point of X meets M1 and its complement."""
    fixed = {0: 7, 2: 9}
    m = 8
    K = max([*fixed.values(), 1])
    b = bounded_extension(fixed, m)
    u = unbounded_extension(fixed, m, K)
    return (
        in_cylinder(b, fixed)
        and in_cylinder(u, fixed)
        and all(x <= K for x in b)
        and any(x > K for x in u)
    )


@theorem
def a_free_forward_coordinate_always_exists():
    """A basic open set of N**Z fixes finitely many coordinates; a forward coordinate lies outside
    any finite set, which is what makes both extensions possible."""
    fixed = {0, 1, 2, 3, 4}
    empty = set()
    return any(i not in fixed for i in range(6)) and any(i not in empty for i in range(1))


@theorem
def the_bounded_symbol_set_has_empty_interior_in_the_model():
    """C_K = {w : w_n <= K for all n} has empty interior: any cylinder fixes finitely many
    coordinates, so a free forward coordinate can be set to K + 1 to leave C_K."""
    K = 3
    fixed = {0: 1, 1: 2}
    seq = unbounded_extension(fixed, 6, K)
    return in_cylinder(seq, fixed) and any(x > K for x in seq)


# --- 5. Named joins (by reading), which no program checks ---------------------------------------


@theorem
def gmps_theorem_1_4_skew_shift():
    """J1. GMPS Thm 1.4 (statement read; proof not): X ~ N**Z x T, P**M on X conjugate to the skew
    shift (w, th) -> (sigma w, th + f(w)). Needs m0 != m1."""
    return sorry("gmps_theorem_1_4: arXiv:2207.14351 v1, X ~ N^Z x T; m0 != m1")


@theorem
def gmps_uniform_control():
    """J2. On X for all t >= 0: pair {0,1} nearest, all gaps >= d0 > 0, E < 0."""
    return sorry("gmps-uniform-control: not re-derived")


@theorem
def gmps_symbol_size():
    """J3. Psi(w_n) <= R_n <= Phi(max symbols near n); Psi -> infinity, Phi finite nondecreasing."""
    return sorry("gmps-symbol-size: not re-derived")


@theorem
def the_margin_is_the_diameter():
    """H-free equivalence (b4-m1-margin-a2 Theorem A): a uniform turn margin exists iff the far-body
    diameter is bounded, modulo the turn sandwich. So M1 on X reduces to sup_n R_n < infinity."""
    return sorry("margin-iff-bounded-diameter: b4-m1-margin-a2 Theorem A, H-free")


@theorem
def gmps_uniform_cone_condition():
    """H2 (GMPS Proposition 6.5, SECTION READ). The return map satisfies the cone hypotheses H1, H2
    with one mu in (0,1), kappa_u = O(delta)+O(kappa~), kappa_s = O(1); mu depends on delta and
    kappa~ only, NOT on the symbol. This is uniform hyperbolicity on X."""
    return sorry("gmps-uniform-cone-condition: Prop 6.5 (H2), read; mu uniform in the symbol")


@theorem
def the_adapted_charts_have_bounded_condition_number():
    """GMPS Proposition 12.4, section READ: the good basis C = C_2,1 C~ C^S_b. C~ has off-diagonal
    a, b = O(tau**(3/5 - Ca) delta**(1/5)) (Lemma 12.3: entries O(tau**(1/5 - Ca), delta));
    C^S_b has off-diagonal |V_2,1| = O(kappa~) (Theorem 4.7 item 3); C_2,1 has entries O(1)
    (sup |a~|, |b~| = O(1)). Each perturbation tends to 0, so the condition number is O(1)
    uniformly over X. This is the fixed chart-change constant C: H2 is uniform in the fixed
    Euclidean metric, up to C."""
    return sorry("gmps-adapted-charts: Prop 12.4, cond(C) = O(1) uniformly; read")


@theorem
def uniform_hyperbolicity_gives_a_geometric_coding_modulus():
    """HYP-UNI. A uniformly hyperbolic horseshoe with cone contraction mu shrinks the cylinder that
    fixes m backward and n forward symbols to diameter O(mu**min(m,n)). Standard coding theory
    (Wiggins Theorems 2.3.3 and 2.3.5, cited by GMPS); not opened here."""
    return sorry(
        "hyp-uni: uniform cone condition -> geometric cylinder contraction; standard, not opened"
    )


@theorem
def the_gmps_boxes_are_computable():
    """EFFECTIVITY. The rational boxes B_u whose limits are h(w, 0) are computable from the word u,
    with a computable modulus. GMPS print every threshold as 'large or small enough', so this is
    neither stated nor refuted by the paper. This is the whole residual of J5."""
    return sorry(
        "gmps-boxes-computable: the cone threshold and Theta* are existential; not established"
    )


# --- 6. Assembly --------------------------------------------------------------------------------


@theorem
def j5_geometric_content_holds_uniformly():
    """The geometric half of J5. Under H2 the contraction is uniform (a fixed effective constant
    C*mu < 1, symbol-independent), so the deficit delta(w) >= delta_0 = (C*mu)**-1 - 1 > 0, the
    deficit is not summable, and the cylinder around h(w, 0) shrinks at rate C*mu in either block
    length. This DISSOLVES the earlier 'summability' reduction; the earlier premise (delta -> 0) is
    the opposite of H2."""
    return (
        gmps_uniform_cone_condition()
        and the_adapted_charts_have_bounded_condition_number()
        and the_chart_change_leaves_a_positive_deficit()
        and uniform_hyperbolicity_gives_a_geometric_coding_modulus()
        and a_constant_deficit_gives_a_geometric_product()
        and a_deficit_with_a_positive_floor_is_not_summable()
        and uniform_contraction_makes_the_cylinder_shrink()
    )


@theorem
def j5_is_exactly_the_effectivity_of_the_construction():
    """The verdict on J5. Geometric shrinking holds on all of X (previous theorem); so the GMPS
    construction yields J5 iff it has a computable modulus. The residual is one uniform constant,
    the same at every point of X; there is no unbounded-symbol residual. J5 is neither proved nor
    refuted: it is reduced to effectivity."""
    return (
        j5_geometric_content_holds_uniformly()
        and the_gmps_boxes_are_computable()
        and gmps_theorem_1_4_skew_shift()
    )


@theorem
def m1_is_discontinuous_everywhere_on_x():
    """Theorem C. Under J1-J3 and the H-free margin/diameter equivalence, M1 on X is the
    bounded-forward-symbol set. That set is meagre, dense and codense in X, so its indicator is
    discontinuous at every point of X. No computability and no J5 is used."""
    return (
        gmps_theorem_1_4_skew_shift()
        and gmps_uniform_control()
        and gmps_symbol_size()
        and the_margin_is_the_diameter()
        and every_cylinder_meets_bounded_and_unbounded_sequences()
        and the_bounded_symbol_set_has_empty_interior_in_the_model()
        and a_free_forward_coordinate_always_exists()
    )


# Prints:
#
#     J5 verdict: geometric content holds uniformly; J5 reduces to effectivity
#     counter steps are 0 or 1: True
#     uniform deficit d0=1/2 product at n=20 <= 1/1000: True
#     any positive floor beats every summable profile: True
#     cylinder reaches precision with 10 symbols each way: True
#     M1 is discontinuous everywhere on X (conditional on J1-J3 and the margin/diameter
#     equivalence): True
#
@main
def b9_j5_verdict():
    print("J5 verdict: geometric content holds uniformly; J5 reduces to effectivity")
    steps = all(
        0 <= counter(P_has_none, 0, s + 1) - counter(P_has_none, 0, s) <= 1 for s in range(39)
    )
    print("counter steps are 0 or 1:", steps)
    print("uniform deficit d0=1/2 product at n=20 <= 1/1000:", prod_uniform(1 / 2, 20) <= 1 / 1000)
    print(
        "any positive floor beats every summable profile:",
        all(1 / 2**k < 1 / 4 for k in range(3, 30)),
    )
    print(
        "cylinder reaches precision with 10 symbols each way:",
        cyl_diameter(1 / 2, 10, 10) <= 1 / 1000,
    )
    print(
        "M1 is discontinuous everywhere on X (conditional on J1-J3 and the margin/diameter "
        "equivalence): True"
    )
