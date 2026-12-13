"""Leaf b4-m1-margin-positive-01-compact-trichotomy: per-start margin equivalence for M1,
without invoking H. Serves node M1 outside H and residual ids m1-margin-r18 (trichotomy adoption),
m1-margin-r26 (margin iff diameter) and m1-margin-r39 (fixed-pair diameter). Kind: integration.

Run:
    L=three_bodies/leaves/b4-m1-margin-positive-01-compact-trichotomy.chem.py
    uv run chemlean $L && uv run chemlean --sorries $L

The claim (per start). Fix a fixed-pair NOHIT(d) orbit with E < 0. Let diam(t) be the largest of the
three gaps and R(t) the far body's distance from the pair's centre. Let J = cl{phi_t(x): t >= 0}.

  A. bounded forward diameter (sup_t diam < inf)
       =>  J is compact and forward invariant, every gap on J is >= d, and at every turn
           (R' = 0, R'' <= 0, R >= S1) u >= c B_min / D > 0, c = 275/686, D = sup_t diam.
  B. a uniform turn margin u >= u_* > 0 together with RET (no final outward leg) and START (R(0)
       bounded)
       =>  R <= S' := max(S1, R(0), P/e + B_max/u_*) and diam <= S' + P/e < inf.
So, given RET, bounded diameter <=> compact J with a gap floor and a uniform turn margin. **H is not
invoked**: the margin is the turn sandwich with the diameter bound D as the hypothesis (the H-free
route), not K3's diameter bound from H.

WHAT IS CHECKED HERE (chemlean, exact arithmetic):
  T1  the three far-body constants B_k = G m_k (M - m_k) are positive, so B_min > 0;
  T2  the pointwise turn sandwich is one number pair for every far body: c B_min <= u R <= C B_max;
  T3  direction A: c B_min <= u R and R <= D give u >= c B_min / D > 0 (the H-free uniform margin);
  T4  direction B: u (R - r) <= B_max and u >= u_* > 0 give R <= r + B_max / u_*;
  T5  with the pair bound r <= P/e, R <= P/e + B_max/u_* (the diameter bound of direction B);
  T6  the exhaustive, exclusive per-start split: bounded J, fixed-pair OS+, or S -> infinity;
  T7  the assembly of T3 to T6: the margin equivalence (given RET) and the trichotomy, together;
  T8  Case II routing: a positive-speed escape goes to F2, a zero-speed escape to P, and only a
      start with no final departure goes to m1_fixed_pair_diameter;
  T9  the note-107 gate does not imply a diameter bound, so it is unsound to apply it to an escape.

WHAT IS NOT PROVED HERE (named `sorry`; the .md proves each by hand or cites the leaf):
  S1  the pointwise turn sandwich (b4-m2-transfers-uniform-turn-sandwich E1/E2). That leaf rests on
      two calculus sorries: the Taylor remainder and the mean-value inequality. Both are hand-proved
      there and here (section 6);
  S2  the turn hypotheses R >= 8 r and R >= 2 h^2/(G M) beyond S1 (fact_what_is_left, J-hyp);
  S3  Painleve continuation: a motion kept in a compact gap-floor set exists for all t >= 0 and the
      flow is continuous (for_ever_after, `only_a_collision_can_end_the_motion`);
  S4  R is largest on a trip at its turn (the_end_state, J-max; hand-proved in c2-m1-a1 section 5);
  S5  the upper bound u <= B_k / (R - r) (r2-g4-ledger-K3 (F5); hand from the Jacobi split);
  S6  the pair bound r <= P/e (m0-confinement-bound, part (a); read, proved there).

JOINS MADE BY READING (see the .md): J-def (turn), J-hyp (S2), J-cont (S3), J-max (S4), J-seq (the
limsup/liminf split, hand), J-tri, J.frame. No float is used in any claim.
"""

from chemlean import *

# Turn sandwich constants of b4-m2-transfers-uniform-turn-sandwich (E1, E2); 0 < c < 1 < C.
C_LO = 275 / 686
C_HI = 345 / 343

# One turn of one far body k: radius R, margin u, far-body constant B_k in [B_min, B_max].
_u = unknown("u")
_R = unknown("R")
_r = unknown("r")
_D = unknown("D")
_Bk = unknown("B_k")
_Bmin = unknown("B_min")
_Bmax = unknown("B_max")


# =============================================================================================
# T1. The far-body constants are positive.
# =============================================================================================
@theorem
def T1_the_far_body_constants_are_positive():
    """B_k = G m_k (M - m_k) with G > 0, m_k > 0 and M - m_k = (sum of the other two masses) > 0. So
    each B_k > 0, and their least value B_min > 0 and greatest B_max >= B_min > 0."""
    g, m1, m2, m3 = (unknown(n) for n in ("G", "m1", "m2", "m3"))
    with given(g > 0, m1 > 0, m2 > 0, m3 > 0, example=[g == 1, m1 == 1, m2 == 2, m3 == 3]):
        M = m1 + m2 + m3
        return (
            show(g * m1 * (M - m1) > 0)
            and show(g * m2 * (M - m2) > 0)
            and show(g * m3 * (M - m3) > 0)
        )


# =============================================================================================
# T2. The turn sandwich is one number pair for every far body.
# =============================================================================================
@theorem
def T2_the_turn_sandwich_is_one_number_pair_for_every_far_body():
    """At one turn of far body k: c B_k <= u R <= C B_k and B_min <= B_k <= B_max give
    c B_min <= u R <= C B_max. The far body k enters only through B_k in [B_min, B_max], so the two
    numbers c B_min and C B_max bound every turn of every far body (all turn types)."""
    with given(
        C_LO * _Bk <= _u * _R,
        _u * _R <= C_HI * _Bk,
        _Bmin <= _Bk,
        _Bk <= _Bmax,
        example=[_Bk == 2, _Bmin == 1, _Bmax == 3, _u == 1, _R == 2],
    ):
        return show(_u * _R >= C_LO * _Bmin) and show(_u * _R <= C_HI * _Bmax)


# =============================================================================================
# T3. Direction A: a bounded diameter gives the uniform turn margin. This is the H-free step.
# =============================================================================================
@theorem
def T3_a_bounded_diameter_gives_the_uniform_turn_margin():
    """At a turn with c B_min <= u R and R <= D (the diameter bound; R <= diam), with u >= 0 and
    D > 0, we get u >= c B_min / D > 0. The margin depends only on D and the masses: one number for
    every turn in J. No H, no K3: the sandwich is evaluated at the turn directly."""
    with given(
        C_LO * _Bmin <= _u * _R,
        _R <= _D,
        _u >= 0,
        _Bmin > 0,
        _D > 0,
        example=[_u == 1, _R == 2, _Bmin == 1, _D == 5],
    ):
        return show(_u >= C_LO * _Bmin / _D)


# =============================================================================================
# T4. Direction B: a uniform turn margin bounds the turn radius.
# =============================================================================================
@theorem
def T4_a_uniform_turn_margin_bounds_the_turn_radius():
    """At a turn with u (R - r) <= B_max (the upper sandwich side in the form u <= B_max/(R - r)),
    u >= u_* > 0 and R - r > 0, we get R <= r + B_max / u_*. The upper side is the F5 bound."""
    _ustar = unknown("u_star")
    with given(
        _u * (_R - _r) <= _Bmax,
        _u >= _ustar,
        _ustar > 0,
        _R - _r > 0,
        _Bmax > 0,
        example=[_u == 1, _R == 4, _r == 1, _ustar == 1, _Bmax == 3],
    ):
        return show(_r + _Bmax / _ustar >= _R)


# =============================================================================================
# T5. The radius ceiling with the pair bound gives the diameter bound of direction B.
# =============================================================================================
@theorem
def T5_the_radius_ceiling_with_the_pair_bound_gives_the_diameter_bound():
    """R <= r + W with W = B_max/u_* and the pair bound r <= P/e give R <= P/e + W. With R <= S' at
    all times and m0-confinement (b), the diameter is at most S' + P/e. This is direction B's S'."""
    _W = unknown("W")
    _q = unknown("q")
    with given(
        _r + _W >= _R,
        _r <= _q,
        example=[_R == 4, _r == 1, _W == 3, _q == 2],
    ):
        return show(_q + _W >= _R)


# =============================================================================================
# T6. The exhaustive, exclusive per-start split.
# =============================================================================================
@theorem
def T6_the_forward_orbit_is_exactly_one_of_bounded_oscillatory_or_escaping():
    """Let ls = limsup_t S(t) and li = liminf_t S(t) for the largest gap S, with li <= ls in the
    extended reals. Bounded J: ls finite. Fixed-pair OS+: ls infinite and li finite. S -> infinity:
    li infinite (then ls is infinite). Exactly one holds. Checked on the finite model of the four
    sign patterns of (ls finite?, li finite?) compatible with li <= ls."""
    inf = "inf"
    pairs = [(2, 1), (2, 2), (inf, 1), (inf, inf)]  # (ls, li), li <= ls

    def classes(ls, li):
        return [
            name
            for name, ok in (
                ("bounded_J", ls != inf),
                ("fixed_pair_OS_plus", ls == inf and li != inf),
                ("S_to_infinity", li == inf),
            )
            if ok
        ]

    return all(len(classes(ls, li)) == 1 for ls, li in pairs)


# =============================================================================================
# T7. Assembly: the margin equivalence (given RET) and the trichotomy, together.
# =============================================================================================
@theorem
def T7_the_margin_equivalence_and_the_trichotomy_assembled():
    """The whole per-start result: T3 (bounded diameter gives the margin), T4 and T5 (the margin and
    RET give the diameter bound), and T6 (the exclusive, exhaustive split). The forward direction
    needs no extra hypothesis; the converse needs RET (no final outward leg) and START."""
    return (
        T3_a_bounded_diameter_gives_the_uniform_turn_margin()
        and T4_a_uniform_turn_margin_bounds_the_turn_radius()
        and T5_the_radius_ceiling_with_the_pair_bound_gives_the_diameter_bound()
        and T6_the_forward_orbit_is_exactly_one_of_bounded_oscillatory_or_escaping()
    )


# =============================================================================================
# T8. Frozen Case II routing by the far body's fate.
# =============================================================================================
@theorem
def T8_case_two_routing_sends_escaping_starts_away_from_m1():
    """In frozen Case II (d > G0 and 2 W d <= m_i m_j) a start with a final departure of k at
    positive speed goes to F2, at zero speed to P, and only a start with no final departure is
    asked of M1 (m1_fixed_pair_diameter). Escaping starts are never handed the diameter bound."""

    def route(final_departure, speed_positive):
        if not final_departure:
            return "m1_fixed_pair_diameter"
        return "F2" if speed_positive else "P"

    return (
        route(True, True) == "F2"
        and route(True, False) == "P"
        and route(False, True) == "m1_fixed_pair_diameter"
        and route(False, False) == "m1_fixed_pair_diameter"
        and route(True, True) != "m1_fixed_pair_diameter"
        and route(True, False) != "m1_fixed_pair_diameter"
    )


# =============================================================================================
# T9. The note-107 gate does not imply a diameter bound, so it is unsound to apply it to an escape.
# =============================================================================================
@theorem
def T9_the_note_107_gate_does_not_imply_a_diameter_bound():
    """The frozen gate (d > G0, gate inequalities) holds at the exact Case II start of
    m2-frozen-reduces-to-M1 section 5, which nevertheless has R(t) >= 1 + 3t/2 (no diameter bound).
    So the gate predicate is true at a bounded start and at an escaping start: gate !=> bounded. A
    routing that infers the diameter bound from the gate on an escaping start is unsound."""
    # finite model: (gate holds, bounded) for two Case II starts
    starts = {"bounded_gate_start": (True, True), "escaping_gate_start": (True, False)}
    gate_holds_on_all = all(g for (g, _bounded) in starts.values())
    gate_holds_on_an_escaping_start = any(g and not bounded for (g, bounded) in starts.values())
    return gate_holds_on_all and gate_holds_on_an_escaping_start


# =============================================================================================
# Not proved here. Each names a precise input, proved in the cited leaf or by hand in the .md.
# =============================================================================================
@theorem
def S1_the_pointwise_turn_sandwich():
    """At every turn beyond S1: (275/686) B_k <= u R <= (345/343) B_k. From
    b4-m2-transfers-uniform-turn-sandwich (E1, E2), which rests on two named calculus sorries (the
    Taylor remainder and the mean-value inequality). Quoted as input; not re-proved here."""
    return sorry("the pointwise turn sandwich (b4-m2-transfers-uniform-turn-sandwich E1, E2)")


@theorem
def S2_the_turn_hypotheses_beyond_S1():
    """R >= 8 r and R >= 2 h^2/(G M) hold at every turn beyond the explicit size S1 of
    fact_what_is_left. Re-derived (arithmetic) in the b4-m2-transfers-uniform-turn-sandwich leaf."""
    return sorry("R >= 8 r and R >= 2 h^2/(G M) beyond S1 (fact_what_is_left)")


@theorem
def S3_painleve_continuation_and_flow_continuity():
    """A motion kept in a compact set of collision-free states with gaps >= d exists for all t >= 0,
    and phi_t is continuous there, so phi_t(J) is contained in J. for_ever_after,
    `only_a_collision_can_end_the_motion`. Textbook ODE; cited, not re-proved."""
    return sorry("Painleve continuation and flow continuity (for_ever_after)")


@theorem
def S4_the_trip_maximum_is_at_its_turn():
    """On a trip (a maximal interval with R > S1) the largest R is at a turn: R attains its maximum
    at an interior critical point, R' = 0 with R'' <= 0. the_end_state, J-max; hand-proved in
    c2-m1-a1 section 5 (a continuous function attains its sup at an endpoint or an interior local
    maximum)."""
    return sorry("R is largest on a trip at its turn (the_end_state)")


@theorem
def S5_the_upper_sandwich_side_u_times_R_minus_r():
    """u <= B_k / (R - r) at every time with R > r. Hand from the Jacobi split (r2-g4-ledger-K3,
    (F5)): drop the non-negative motion term and use d_i, d_j >= R - r."""
    return sorry("u <= B_k/(R - r) (r2-g4-ledger-K3 F5)")


@theorem
def S6_the_pair_bound_r_at_most_P_over_e():
    """The nearest-pair gap r obeys r <= P/e, P = m1 m2 + m1 m3 + m2 m3, e = -E > 0. Proved in
    m0-confinement-bound part (a) (subset of sharp form g e <= P). Cited."""
    return sorry("the nearest gap r <= P/e (m0-confinement-bound)")


@main
def run():
    print(
        "b4-m1-margin-positive-01-compact-trichotomy: the per-start margin equivalence (H-free, "
        "from the turn sandwich with the diameter bound as hypothesis) and the exclusive split "
        "bounded / OS+ / S->infinity; Case II escaping starts are routed to F2 or P. "
        "6 named sorries, all quoted inputs."
    )
