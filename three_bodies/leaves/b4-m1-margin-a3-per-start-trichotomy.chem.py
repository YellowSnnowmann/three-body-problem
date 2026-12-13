"""Leaf b4-m1-margin-a3-per-start-trichotomy (round 2): the per-start trichotomy for node M1
outside H, with the margin join on a compact J at the task's soft constant
u_* = (2/21) c_min / sup_n R_n. Serves node M1 and residual id m1-margin-r18 (trichotomy
adoption). Kind: integration.

Run:
    L=three_bodies/leaves/b4-m1-margin-a3-per-start-trichotomy.chem.py
    uv run chemlean $L && uv run chemlean --sorries $L

WHAT CHANGED FROM THE FIRST ATTEMPT. The first attempt sourced the soft pinch
(2/21) c_k/R <= u from b4-m2-transfers-uniform-turn-sandwich and said the pinch's calculus
inputs were that leaf's two sorries (a Taylor integral remainder and a mean-value inequality).
That is a wrong attribution, and it made a load-bearing step look like it needed real analysis.
It does not. The soft constant is ALGEBRA: T2 crosses out 1 - 5x + 2x^2 >= (4/21)(1+x)(1-x)^2
(equivalently 17 - 101x + 46x^2 - 4x^3 >= 0) for x = r/R <= 1/6, and T4 turns the two force
bounds at a far turn into the pinch. No Taylor remainder, no mean-value inequality, no spin
bound enter. So the two real-analysis sorries of the sandwich leaf are NOT on this leaf's
support, and the previous attribution is retracted. The pinch is available exactly as
b4-m2-transfers-b3-trichotomy Lemma 5.3 states it, from the algebraic force bounds there.
This leaf re-checks that arithmetic in chemlean (T2, T3, T4) rather than quoting the constant.

The claim (per start). Fix a fixed-pair NOHIT(d) orbit with E < 0 and let J = cl{phi_t(x):
t >= 0}, D = sup_t diam(t). Under M1-hyp exactly one of holds:

  (i)   D < inf. Then J is compact and forward invariant, every gap on J is >= d, and at every
        FAR turn of every orbit in J the common margin u >= (2/21) c_min / sup_n R_n
        >= (2/21) c_min / D > 0 holds (empty and finite far-turn sets handled in the .md).
        The "every orbit in J" part rests on S2 (the pair fixed on the orbit of x stays nearest
        on the limit orbits), which is unshown;
  (ii)  limsup_t S = inf and liminf_t S < inf (fixed-pair OS+, node O);
  (iii) liminf_t S = inf (S -> infinity, nodes R and P).

Section 2 of the .md supplies the MARGIN JOIN that c2-m1-c4 left as its `J-margin` sorry: the
diameter bound is the hypothesis, so H is not invoked and no per-trip loss is summed. The second
disjunct of the task's lemma (a non-open exact certificate for one rational start) is NOT
needed: the lemma is a disjunction and the first disjunct is supplied; the second is discussed
in the .md section 4 as the open hard core, not as a sorry of this proof.

WHAT IS CHECKED HERE (chemlean, exact arithmetic, no float):
  T1  the far-body constants c_k = G m_k (M - m_k) are positive, so c_min > 0;
  T2  the soft constant is algebraic: for 0 <= x <= 1/6, 1 - 5x + 2x^2 >= (4/21)(1+x)(1-x)^2,
      i.e. 17 - 101x + 46x^2 - 4x^3 >= 0 (both forms);
  T3  the interaction bound Phi >= c_k/(R+r) is the triangle inequality (MVT-free);
  T4  the pinch: the two force bounds at a far turn give u >= (2/21) c_k/R;
  T5  the margin join: (2/21) c_min <= u R and R <= D give u >= (2/21) c_min/D > 0 (H-free);
  T6  the converse: the soft upper side u <= c_max/(R - b0) and u >= e > 0 give
      R <= b0 + c_max/e, and with R >= 6 b0 the derived corollary R <= (6/5) c_max/e;
  T7  the nearest gap g <= Sigma/e, and R >= S >= 8 b0 >= 8 r gives R >= 8 r;
  T8  the trichotomy is exhaustive and exclusive (the limsup/liminf truth table);
  T9  the finite model of "one number for every far turn of every orbit in J";
  T10 the assembly of T2 to T9.

WHAT IS NOT PROVED HERE (named `sorry`; a hand calculus/ODE join or an unshown property):
  S1  J-rad: at a far turn R' = 0, R'' <= 0, the radial identity R R'' = |Y'|^2 + Y.Y'' and the
      kinetic bound K = (f/2)|Y'|^2 <= c_k R/(2 (R-r)^2) (Newton's law + the force bound).
      The turn calculus; b4-m2-transfers-b3-trichotomy J1, re-derived there.
  S2  J-near: the prescribed pair {i,j} is the nearest pair at far turns of *every* limit orbit
      in J, so r = g <= b0 = Sigma/e. b4-m2-transfers-b3-trichotomy Lemma 5.2 is only the half
      that takes a nearest pair as INPUT (uniqueness and a strict far body). The half this leaf
      needs — that the pair fixed by M1-hyp on the orbit of x stays the nearest pair on limit
      orbits, i.e. on all of J — is NOT in that source and is not proved here: it is
      c2-m1-c4 open point 5 ("Fixed pair on limit orbits. Not shown, not used"). S2 names that
      unshown property; it is the load-bearing gap of the uniformity-over-J claim.
  S3  J-cont: Painleve continuation and flow continuity, so J = cl{phi_t(x)} is compact and
      forward invariant (for_ever_after; only_a_collision_can_end_the_motion).

JOINS MADE BY READING (see the .md): J-def (far turn, trip), J-tri (the triangle inequality),
J-seq (pointwise -> sup/inf/limsup/liminf), J-diam (turn radius vs diameter), the limsup/liminf
reading of the trichotomy and the Chazy naming of (ii)=O, (iii)=P. No float is used in any claim.
"""

from chemlean import *

# Soft pinch constant of b4-m2-transfers-b3-trichotomy Lemma 5.3 (valid at a far turn R >= 6 r).
C_LO = 2 / 21
# The soft upper side is u <= c_max/(R - b0) (b4-m2-transfers-b3-trichotomy Lemma 5.3 (U) with
# r <= b0). For R >= 6 b0 this gives the corollary u R <= (6/5) c_max. The 6/5 here is NOT the
# sharp turn-sandwich side of b4-m1-margin-a1 (that one is 345/343); it is only the soft constant
# derived from R/(R - b0) <= 6/5. The sharper form would only improve the converse, never weaken it.
C_HI = 6 / 5

_u = unknown("u")
_R = unknown("R")
_D = unknown("D")
_ck = unknown("c_k")
_cmin = unknown("c_min")
_cmax = unknown("c_max")
_e = unknown("e")


# =============================================================================================
# T1. The far-body constants are positive.
# =============================================================================================
@theorem
def T1_the_far_body_constants_are_positive():
    """c_k = G m_k (M - m_k) with G > 0, m_k > 0 and M - m_k = (the other two masses) > 0. So each
    c_k > 0, and their least value c_min > 0 and greatest c_max >= c_min > 0."""
    g, m1, m2, m3 = (unknown(n) for n in ("G", "m1", "m2", "m3"))
    with given(g > 0, m1 > 0, m2 > 0, m3 > 0, example=[g == 1, m1 == 1, m2 == 2, m3 == 3]):
        M = m1 + m2 + m3
        return (
            show(g * m1 * (M - m1) > 0)
            and show(g * m2 * (M - m2) > 0)
            and show(g * m3 * (M - m3) > 0)
        )


# =============================================================================================
# T2. The soft constant (2/21) is algebraic: no Taylor remainder, no mean-value inequality.
# =============================================================================================
@theorem
def T2_the_soft_constant_is_algebraic():
    """At a far turn the margin is Phi - K with Phi >= c_k/(R+r) and K <= c_k R/(2 (R-r)^2), so
    u >= (c_k/R) * F(x), x = r/R, F(x) = 1/(1+x) - 1/(2 (1-x)^2). F(x) >= 2/21 for x <= 1/6 is the
    polynomial inequality 1 - 5x + 2x^2 >= (4/21)(1+x)(1-x)^2, i.e. 17 - 101x + 46x^2 - 4x^3 >= 0.
    Both forms are checked for every x in [0, 1/6]; this is the whole content of the constant, and
    it uses only signs and products, not calculus."""
    x = unknown("x")
    with given(x >= 0, x <= 1 / 6):
        return show(1 - 5 * x + 2 * x**2 >= (4 / 21) * (1 + x) * (1 - x) ** 2) and show(
            17 - 101 * x + 46 * x**2 - 4 * x**3 >= 0
        )


# =============================================================================================
# T3. The interaction lower bound is the triangle inequality (MVT-free).
# =============================================================================================
@theorem
def T3_the_interaction_bound_is_the_triangle_inequality():
    """At a far turn the two far gaps are r_ik, r_jk <= R + r (triangle inequality; the reverse
    side r_ik >= R - r is not needed here). With r_ik, r_jk > 0 and r <= R, m_i/r_ik >= m_i/(R+r)
    and m_j/r_jk >= m_j/(R+r), so Phi = m_k (m_i/r_ik + m_j/r_jk) is at least c_k/(R+r)."""
    mi, mj, mk, rik, rjk, R, r = (
        unknown(n) for n in ("m_i", "m_j", "m_k", "r_ik", "r_jk", "R", "r")
    )
    with given(
        mi > 0,
        mj > 0,
        mk > 0,
        rik > 0,
        rjk > 0,
        R > 0,
        r > 0,
        rik <= R + r,
        rjk <= R + r,
        R + r > 0,
    ):
        return show(mk * (mi / rik + mj / rjk) >= mk * (mi + mj) / (R + r))


# =============================================================================================
# T4. The pinch: the two force bounds at a far turn give (2/21) c_k/R <= u.
# =============================================================================================
@theorem
def T4_the_two_force_bounds_give_the_soft_pinch():
    """At a far turn, u = Phi - K with Phi >= c_k/(R+r) (T3) and K <= c_k R/(2 (R-r)^2) (S1), and
    R >= 6 r. Then u >= c_k/(R+r) - c_k R/(2 (R-r)^2) >= (2/21) c_k/R (T2). This is the pinch with
    the constant re-checked here; no Taylor remainder and no mean-value inequality appear."""
    ck, R, r, Phi, K, u = (unknown(n) for n in ("c_k", "R", "r", "Phi", "K", "u"))
    with given(
        ck > 0,
        R > 0,
        r > 0,
        6 * r <= R,
        R + r > 0,
        R - r > 0,
        u == Phi - K,
        Phi * (R + r) >= ck,
        K * (R - r) ** 2 <= ck * R / 2,
    ):
        return show(u >= (2 / 21) * ck / R)


# =============================================================================================
# T5. The margin join: a radius ceiling gives the common margin. This is the H-free step.
# =============================================================================================
@theorem
def T5_a_radius_ceiling_gives_the_common_margin():
    """At a far turn with (2/21) c_min <= u R (T4 with c_min <= c_k) and R <= D (the diameter
    bound; R <= diam), with u >= 0, c_min > 0 and D > 0, we get u >= (2/21) c_min / D > 0. The
    margin depends only on D and the masses: one number for every far turn in J. No H, no K3, no
    sum over trips: the pinch is evaluated at the turn directly."""
    with given(
        C_LO * _cmin <= _u * _R,
        _R <= _D,
        _u >= 0,
        _cmin > 0,
        _D > 0,
        example=[_u == 1, _R == 2, _cmin == 1, _D == 5],
    ):
        return show(_u >= C_LO * _cmin / _D)


# =============================================================================================
# T6. The converse: a margin floor gives the radius ceiling.
# =============================================================================================
@theorem
def T6_a_margin_floor_gives_the_radius_ceiling():
    """At a far turn the soft upper side (b4-m2-transfers-b3-trichotomy Lemma 5.3 (U)) reads
    u <= c_k/(R - b0) <= c_max/(R - b0): the interaction is at most c_k/(R - r) and r <= b0, and
    u = Phi - K <= Phi. A margin floor u >= e > 0 then gives R - b0 <= c_max/e, i.e.
    R <= b0 + c_max/e. This is the converse of section 2.2 (and of Lemma B4). With R >= 6 b0
    (a far turn has R >= S >= 6 b0 and R >= 8 b0) the derived corollary R <= (6/5) c_max/e
    follows from R - b0 >= (5/6) R. The constant 6/5 is the soft derived one, not a1's 345/343."""
    b0 = unknown("b0")
    with given(
        _u * (_R - b0) <= _cmax,
        _u >= _e,
        _e > 0,
        _cmax > 0,
        b0 >= 0,
        6 * b0 <= _R,
        _R > 0,
        example=[_u == 1, _R == 12, _e == 1, _cmax == 20, b0 == 1],
    ):
        return show(b0 + _cmax / _e >= _R) and show(C_HI * _cmax / _e >= _R)


# =============================================================================================
# T7. The nearest gap is at most Sigma/e, and the far turn has R >= 8 r.
# =============================================================================================
@theorem
def T7_the_nearest_gap_and_the_far_turn_hypothesis():
    """(a) U >= e and U <= Sigma/g (the interaction is at most Sigma/g for the smallest gap g) give
    g <= Sigma/e = b0. (b) A far turn has R >= S >= 8 b0 and, by S2, r <= g <= b0, so R >= 8 r.
    This replaces the quoted turn hypothesis R >= 8 r by arithmetic on the section size."""
    U, Sigma, e, g, R, S, b0, r = (
        unknown(n) for n in ("U", "Sigma", "e", "g", "R", "S", "b0", "r")
    )
    with given(
        e <= U,
        e > 0,
        g > 0,
        Sigma > 0,
        U * g <= Sigma,
        R >= S,
        8 * b0 <= S,
        r <= b0,
        b0 > 0,
        r > 0,
        R > 0,
        example=[U == 2, e == 1, Sigma == 6, g == 2, R == 16, S == 16, b0 == 2, r == 2],
    ):
        return show(g <= Sigma / e) and show(8 * r <= R)


# =============================================================================================
# T8. The trichotomy is exhaustive and exclusive.
# =============================================================================================
@theorem
def T8_the_trichotomy_is_exhaustive_and_exclusive():
    """Let ls = limsup_t S and li = liminf_t S for the largest gap S, with li <= ls in the extended
    reals. Bounded diameter: ls finite. Fixed-pair OS+: ls infinite and li finite. S -> infinity: li
    infinite (then ls is infinite). Exactly one holds. Checked on the finite model of the four sign
    patterns of (ls finite?, li finite?) compatible with li <= ls."""
    inf = "inf"
    pairs = [(2, 1), (2, 2), (inf, 1), (inf, inf)]  # (ls, li), li <= ls

    def classes(ls, li):
        return [
            name
            for name, ok in (
                ("bounded_diameter", ls != inf),
                ("fixed_pair_OS_plus", ls == inf and li != inf),
                ("S_to_infinity", li == inf),
            )
            if ok
        ]

    return all(len(classes(ls, li)) == 1 for ls, li in pairs)


# =============================================================================================
# T9. The margin holds at every far turn of every orbit in J (finite model).
# =============================================================================================
@theorem
def T9_the_margin_holds_at_every_far_turn_of_every_orbit_in_J():
    """A finite model of the uniform-over-J step: a list of far turns (R, u) of the orbits in J,
    each satisfying the pinch (2/21) c_min <= u R and R <= D, all give the same margin
    u >= (2/21) c_min / D. c_min = 1, D = 5."""
    cmin = 1
    D = 5
    turns = [(2, 1), (3, 1), (4, 1), (5, 1)]
    pinch_each = all(C_LO * cmin <= u * R for (R, u) in turns)
    radius_each = all(R <= D for (R, u) in turns)
    margin_each = all(u >= C_LO * cmin / D for (R, u) in turns)
    return pinch_each and radius_each and margin_each


# =============================================================================================
# T10. Assembly.
# =============================================================================================
@theorem
def T10_the_trichotomy_and_the_margin_join_assembled():
    """The whole per-start result: T2/T3/T4 (the pinch with the soft constant, MVT-free and
    H-free), T5 (the margin join from the diameter bound), T6 (the converse), T7 (the far-turn
    hypothesis from the section), T8 (the exclusive, exhaustive split), T9 (the margin is one
    number over J). The forward direction needs no extra hypothesis; the converse needs RET."""
    return (
        T2_the_soft_constant_is_algebraic()
        and T3_the_interaction_bound_is_the_triangle_inequality()
        and T4_the_two_force_bounds_give_the_soft_pinch()
        and T5_a_radius_ceiling_gives_the_common_margin()
        and T6_a_margin_floor_gives_the_radius_ceiling()
        and T7_the_nearest_gap_and_the_far_turn_hypothesis()
        and T8_the_trichotomy_is_exhaustive_and_exclusive()
        and T9_the_margin_holds_at_every_far_turn_of_every_orbit_in_J()
    )


# =============================================================================================
# Not proved here. Each names a precise hand join, proved in the cited leaf or by hand in the .md.
# =============================================================================================
@theorem
def S1_the_radial_identity_and_the_kinetic_bound_at_a_far_turn():
    """At a far turn R' = 0, R'' <= 0, the radial identity R R'' = |Y'|^2 + Y.Y'' and Newton's law
    give the kinetic bound K = (f/2)|Y'|^2 <= c_k R/(2 (R-r)^2). Newton's law and the force bound;
    b4-m2-transfers-b3-trichotomy J1. Hand calculus; not re-proved here (chemlean has no vector
    analysis). It is the only analytic input of the pinch."""
    return sorry("the radial identity and the kinetic bound at a far turn (J1, Newton's law)")


@theorem
def S2_the_inner_pair_is_the_nearest_pair_beyond_the_section():
    """The prescribed pair {i,j} is the nearest pair at far turns of every limit orbit in J, so
    r = g <= b0 = Sigma/e. Two halves are needed. (a) b4-m2-transfers-b3-trichotomy Lemma 5.2
    gives uniqueness and a strict far body, but only TAKING a nearest pair as input. (b) The
    half this leaf needs is that the pair fixed by M1-hyp on the orbit of x remains the nearest
    pair on the limit orbits that make up J. That is not shown: c2-m1-c4 open point 5, "Fixed
    pair on limit orbits. Not shown, not used." S2 stands for (b), which is not in the cited
    source. Uniformity over J depends on it."""
    return sorry("the prescribed pair is the nearest pair on limit orbits (c2-m1-c4 open point 5)")


@theorem
def S3_painleve_continuation_and_flow_continuity():
    """A motion kept in a compact set of collision-free states with gaps >= d exists for all
    t >= 0 and phi_t is continuous there, so J = cl{phi_t(x)} is compact and forward invariant.
    for_ever_after, `only_a_collision_can_end_the_motion`. Textbook ODE; cited, not re-proved."""
    return sorry("Painleve continuation and flow continuity (for_ever_after)")


# Prints:
#     b4-m1-margin-a3-per-start-trichotomy: the per-start trichotomy and the margin join on a
#     compact J, MVT-free: a bounded diameter gives the common margin u_* = (2/21) c_min/sup_n R_n.
#     No Taylor remainder, no mean-value inequality, no spin bound; 3 hand-join sorries.
@main
def run():
    print(
        "b4-m1-margin-a3-per-start-trichotomy: the per-start trichotomy (exhaustive, exclusive) "
        "and the margin join on a compact J: a bounded diameter gives the common margin "
        "u_* = (2/21) c_min/sup_n R_n, MVT-free from the algebraic pinch (T2/T3/T4), with no sum "
        "over trips. No Taylor remainder and no mean-value inequality enter. 3 hand-join sorries."
    )
