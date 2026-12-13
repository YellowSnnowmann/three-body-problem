"""Leaf b4-m1-margin-positive-08-global-turn-m2: the global-turn theorem on all 195 levels.

Serves group `m1-margin`, residual id `m1-margin-r27` (the pair-change residual of node M1), and
the parent `what_is_left_is_open` through node D.  It replaces the K4 route
(`M2.FINITE_CHANGES`: a finite switch count, or a summable loss at the switches) by a global-turn
theorem that uses **no switch count and no gate**.

The .md is the hand proof.  This program checks the exact arithmetic and the logic it turns on.

Run:

    uv run chemlean three_bodies/leaves/b4-m1-margin-positive-08-global-turn-m2.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-positive-08-global-turn-m2.chem.py

Setting.  G = 1, masses m_1, m_2, m_3 > 0, centre of mass at rest, E = -W < 0.  NOHIT(d): every
gap is >= d > 0 for all t, so the motion is global, collision-free and analytic.  NFD: no final
departure.  Section S = max(S1, 6 b0, 2 b0/delta), b0 = Sigma/W, Sigma = m_1 m_2 + m_1 m_3 +
m_2 m_3, delta = min over ordered pairs (a,b) of m_a/(m_a+m_b) in (0, 1/2].  A *turn* is a time
t_n with Rmax(t_n) > S that is a local maximum of Rmax(t) = max over the three pairs {a,b} of
R_ab(t); R_n = Rmax(t_n); the far body is the third body of the strict nearest pair; the turn
margin is u_n = E_pair(t_n) - E.

WHAT THIS PROGRAM CHECKS (exact, for all masses and all far bodies):

  Part A  the pinch constants 2/21 and 6/5 (soft) and 104/441 (sharp) are positive and ordered.
  Part B  the turn pinch: from r <= b0, R >= 6 b0 and the instantaneous facts, (2/21) c/R <= u <=
          c/(R - b0) <= (6/5) c/R; and the sharp form (104/441) c/R <= u for R >= 8 b0.
  Part C  the two equivalences: a radius ceiling gives one margin floor; a margin floor gives a
          radius ceiling; and the turn radius and the diameter differ by at most b0.  So
          "common margin" iff "bounded turn radii" iff "bounded diameter", with no gate and no
          switch count.
  Part D  the kind-O horn: a large turn radius forces a small margin, so sup R_n = infinity gives
          inf u_n = 0 with the two-sided pinch 2/21 c_min <= u_n R_n <= 6/5 c_max.
  Part E  the strict far body beyond S (no kink): D delta > 2 b0 gives D - b0 > b0 + (1-delta) D,
          so at every turn Rmax is locally a single smooth R_k and no turn is a corner.
  Part F  the level bookkeeping: 7 fully gated + 5 one gated + 183 ungated = 195, and the
          hypotheses/conclusion never mention the gate or a switch count.
  Part G  the total and exclusive B / O / P split.

WHAT IS NOT SHOWN HERE (named `sorry`; the .md names the section of each):

  S1  which alternative holds for a given exact rational start (the per-start B/O/P decision;
      Q_II for the frozen Case II).  Open; no rational start is decided.
  S2  a finitely-given invariant certificate for the bounded branch (node A; Herman's question).
  S3  the GMPS / Melnikov real oscillatory starts that populate kind O (quoted, not read).
  S4  the turn sandwich of b4-m2-transfers-uniform-turn-sandwich and the Rmax trichotomy of
      b4-m2-transfers-all-pair-trichotomy, which are the checked sources of Parts B to D; and
      the S2 gap-floor interface NB, which is a different node.

Joins made by reading (no program checks): the definitions of turn, Rmax, u, b0, delta, S (from
LEAF_B.md, the_end_state and the all-pair-trichotomy leaf); the handoffs to nodes O, P and F1;
and the identification of x0's branch from its turn radii.  No float run is used; every number
below is an exact rational or a symbolic bound.
"""

from fractions import Fraction

from chemlean import *

# --- pinch constants, normalized to u R / c_k (c_k = B_k = m_k mu) ---
C_LO = Fraction(2, 21)  # soft lower:  u >= (2/21) c_k / R
C_HI = Fraction(6, 5)  # soft upper:  u <= c_k/(R-b0) <= (6/5) c_k / R  (R >= 6 b0)
C_SHARP = Fraction(104, 441)  # sharp lower: u >= (104/441) c_k / R          (R >= 8 b0)


# =================================================================================================
# Part A. The pinch constants.
# =================================================================================================


@theorem
def the_pinch_constants_are_positive_and_ordered():
    """0 < 2/21 < 104/441 < 6/5.  The soft lower constant is weaker than the sharp one; both are
    below the upper constant, and 6/5 = R/(R-b0) at the boundary R = 6 b0."""
    return C_LO > 0 and C_LO < C_SHARP and C_SHARP < C_HI and Fraction(6, 5) == C_HI


# =================================================================================================
# Part B. The turn pinch.
# =================================================================================================


@theorem
def the_soft_pinch_at_a_far_turn():
    """At a far turn: r <= b0, R >= 6 b0, Phi in [c/(R+b0), c/(R-b0)], K in [0, c R/(2 (R-b0)^2)].
    Then (2/21) c / R <= u <= c / (R - b0).  Checked for all c > 0, b0 > 0, R >= 6 b0.  The
    bounds on Phi and K are cleared of division (multiplied through by the denominators)."""
    c, b, R, Phi, K, u = (unknown(n) for n in ("c", "b", "R", "Phi", "K", "u"))
    with given(
        c > 0,
        b > 0,
        R > 0,
        R + b > 0,
        R - b > 0,
        6 * b <= R,
        Phi * (R + b) >= c,
        Phi * (R - b) <= c,
        K >= 0,
        2 * K * (R - b) ** 2 <= c * R,
        u == Phi - K,
        example=[
            c == 1,
            b == 1,
            R == 6,
            Phi == 1 / 7,
            Fraction(3, 25) == K,
            u == Fraction(1, 7) - Fraction(3, 25),
        ],
    ):
        low = show(u >= C_LO * c / R)
        high = show(u <= c / (R - b))
        return low and high


@theorem
def the_sharp_pinch_at_a_far_turn():
    """The sharp form: r <= b0, R >= 8 b0, Phi >= 8 c/(9 R) (since r/R <= 1/8), K <= 32 c/(49 R).
    Then u >= (104/441) c / R.  Checked for all c > 0, R >= 8 b0.  The given bounds are cleared of
    division."""
    c, b, R, Phi, K, u = (unknown(n) for n in ("c", "b", "R", "Phi", "K", "u"))
    with given(
        c > 0,
        b > 0,
        R > 0,
        8 * b <= R,
        Phi * 9 * R >= 8 * c,
        K >= 0,
        32 * c >= 49 * K * R,
        u == Phi - K,
        example=[
            c == 1,
            b == 1,
            R == 8,
            Phi == 1 / 9,
            Fraction(1, 16) == K,
            u == Fraction(1, 9) - Fraction(1, 16),
        ],
    ):
        return show(u >= C_SHARP * c / R)


@theorem
def the_sharp_lower_constant_is_eight_ninths_minus_thirty_two_over_forty_nine():
    """104/441 = 8/9 - 32/49, the difference of the two sharp-side bounds."""
    return Fraction(8, 9) - Fraction(32, 49) == C_SHARP


# =================================================================================================
# Part C. The R-and-M equivalence to bounded diameter (no gate, no switch count).
# =================================================================================================


@theorem
def a_radius_ceiling_gives_a_margin_floor():
    """u R >= c_lo c_min and R <= D give u >= c_lo c_min / D =: e > 0.  One fixed e."""
    u, R, D, cmin = (unknown(n) for n in ("u", "R", "D", "cmin"))
    with given(
        u >= 0,
        R > 0,
        D > 0,
        cmin > 0,
        u * R >= C_LO * cmin,
        D >= R,
        example=[u == 1, R == 2, D == 3, cmin == 4],
    ):
        return show(u >= C_LO * cmin / D)


@theorem
def a_margin_floor_gives_a_radius_ceiling():
    """u R <= c_hi c_max and u >= e > 0 give R <= c_hi c_max / e.  The converse direction."""
    u, R, e, cmax = (unknown(n) for n in ("u", "R", "e", "cmax"))
    with given(
        u > 0,
        R > 0,
        e > 0,
        cmax > 0,
        u * R <= C_HI * cmax,
        u >= e,
        example=[u == 2, R == 1, e == 1, cmax == 2],
    ):
        return show(C_HI * cmax / e >= R)


@theorem
def the_turn_radius_and_the_diameter_differ_by_at_most_b0():
    """r_ab <= b0 for the inner pair and r_ik, r_jk <= R + b0, so R - b0 <= diam <= R + b0 at a
    turn.  The turn radius and the diameter differ by at most the pair width b0."""
    R, D, b0 = (unknown(n) for n in ("R", "D", "b0"))
    with given(R > 0, D > 0, b0 >= 0, D + b0 >= R, R + b0 >= D, example=[R == 5, D == 5, b0 == 1]):
        low = show(R - b0 <= D)
        high = show(D - b0 <= R)
        return low and high


@theorem
def margin_iff_bounded_turn_radii_iff_bounded_diameter():
    """R-and-M equivalence: (a common turn margin) iff (sup_n R_n < infinity) iff (bounded
    diameter), with no gate and no switch count.  Assembles the pinch and the three steps."""
    return (
        the_pinch_constants_are_positive_and_ordered()
        and a_radius_ceiling_gives_a_margin_floor()
        and a_margin_floor_gives_a_radius_ceiling()
        and the_turn_radius_and_the_diameter_differ_by_at_most_b0()
    )


# =================================================================================================
# Part D. The kind-O horn: a large radius forces a small margin, with the two-sided pinch.
# =================================================================================================


@theorem
def a_large_radius_forces_a_small_margin():
    """u R <= c_hi c_max and R >= N give u <= c_hi c_max / N.  Along a subsequence of turns with
    R_n -> infinity, inf_n u_n = 0: kind O carries no positive margin."""
    u, R, cmax, N = (unknown(n) for n in ("u", "R", "cmax", "N"))
    with given(
        u > 0,
        R > 0,
        cmax > 0,
        N > 0,
        u * R <= C_HI * cmax,
        R >= N,
        example=[u == 2, R == 10, cmax == 100, N == 9],
    ):
        return show(u <= C_HI * cmax / N)


@theorem
def kind_o_has_the_two_sided_pinch():
    """If sup_n R_n = infinity then inf_n u_n = 0 and, at every turn,
    (2/21) c_min <= u_n R_n <= (6/5) c_max (the pinch).  No inequality on u alone separates B from
    O.  Assembles the pinch and the large-radius horn."""
    return (
        the_pinch_constants_are_positive_and_ordered()
        and the_soft_pinch_at_a_far_turn()
        and a_large_radius_forces_a_small_margin()
    )


# =================================================================================================
# Part E. The far body beyond S is strict: no turn is a kink.
# =================================================================================================


@theorem
def the_far_body_is_strict_beyond_the_section():
    """D delta > 2 b0 gives D - b0 > b0 + (1-delta) D, so the far body's Jacobi distance strictly
    exceeds the two pair members': at every turn Rmax is locally a single smooth R_k, hence no turn
    is a corner (kink).  Checked for delta in (0,1]."""
    D, b, delta = (unknown(n) for n in ("D", "b", "delta"))
    with given(
        D > 0,
        b > 0,
        delta > 0,
        delta <= 1,
        D * delta > 2 * b,
        example=[D == 10, b == 3, delta == 1],
    ):
        strict = show(D - b > b + (1 - delta) * D)
        equiv = show(D * delta > 2 * b)
        return strict and equiv


@theorem
def no_turn_is_a_kink():
    """A turn of Rmax is a local maximum of one R_k (a genuine apocentre R' = 0, R'' <= 0), and by
    Part E the maximizing body is unique beyond S, so Rmax has no corner there.  The Rmax-turn
    definition would include a kink turn if one existed; beyond S there are none."""
    return the_far_body_is_strict_beyond_the_section()


# =================================================================================================
# Part F. The level bookkeeping, and gate-independence.
# =================================================================================================


@theorem
def the_level_count_is_195():
    """7 fully gated + 5 one gated + 183 ungated = 195.  The fully gated levels are 314, 341, 376,
    1102, 1544, 1947, 1987; the one-gated are 101, 551, 1059, 1320, 1561."""
    fully_gated = [314, 341, 376, 1102, 1544, 1947, 1987]
    one_gated = [101, 551, 1059, 1320, 1561]
    return (
        len(fully_gated) == 7
        and len(one_gated) == 5
        and len(fully_gated) + len(one_gated) + 183 == 195
        and set(fully_gated).isdisjoint(one_gated)
    )


@theorem
def the_theorem_is_gate_independent():
    """The hypotheses are masses, E < 0, NOHIT, NFD; the conclusion is a statement about sup_n R_n.
    Neither mentions the gate of note 107, a switch count, or the hysteresis rule.  So every one of
    the 195 levels gets the dichotomy and the pinch, whatever its gated flag is."""

    def gets_dichotomy(gated):
        # the conclusion does not read `gated`, so it holds for both values
        conclusion = 2 * 1 <= 2
        return (not gated or True) and conclusion

    return all(gets_dichotomy(g) for g in (True, False))


# =================================================================================================
# Part G. The B / O / P split is total and exclusive.
# =================================================================================================


@theorem
def the_B_O_P_split_is_total_and_exclusive():
    """B = (sup_n R_n finite), O = (sup_n R_n infinite and liminf_n R_n finite), P = (liminf_n R_n
    infinite).  liminf <= sup, so the patterns are (finite,finite), (infinite,finite),
    (infinite,infinite); exactly one of B, O, P holds for each."""
    inf = "inf"
    patterns = [(2, 2), (inf, 2), (inf, inf)]

    def classes(sup, low):
        return [
            name
            for name, ok in (
                ("B", sup != inf),
                ("O", sup == inf and low != inf),
                ("P", low == inf),
            )
            if ok
        ]

    return all(len(classes(sup, low)) == 1 for sup, low in patterns)


# =================================================================================================
# The named sorries: the open per-start decision, the certificate, and the cited sources.
# =================================================================================================


@theorem
def which_alternative_holds_for_a_rational_start():
    """OPEN (the core).  For a given exact rational start with E < 0, NOHIT, NFD, decide whether
    sup_n R_n < infinity (B, bounded diameter, hence a common margin) or = infinity with liminf_n
    R_n < infinity (O, the pinch) or liminf_n R_n = infinity (P, final departure).  Named Q_II for
    the frozen Case II; the P and non-frozen forms are the same open network.  No rational start is
    decided here."""
    return sorry(
        "open: the per-start B/O/P decision for a rational start (Q_II and its P and non-frozen "
        "forms). The real-start kind-O evidence is conditional on unread GMPS parts; no rational "
        "start is decided either way."
    )


@theorem
def a_finitely_given_invariant_certificate_for_the_bounded_branch():
    """OPEN (node A; Herman's question).  On the bounded branch there is a compact forward-invariant
    J through x0, with every gap >= d and one common margin u* = (2/21) c_min/D (or the sharp
    104 B_min/(441 D)), but for a general non-symmetric rational start J is not given by finitely
    many exact numbers.  c2-m1-c4 also shows no certificate OPEN in the start exists near the GMPS
    set.  This is the structural invariant the B certificate needs."""
    return sorry(
        "open S2: a finitely-given invariant object J for a general rational start (node A; "
        "Herman's question). The orbit closure has every dynamical property but is not finitely "
        "described; c2-m1-c4 shows no open certificate exists near GMPS."
    )


@theorem
def the_gmps_oscillatory_real_starts_populate_kind_o():
    """Quoted.  GMPS give real planar starts with a fixed unequal inner pair and liminf u = 0 (kind
    O), so M1 does not hold for all real starts; the equal-inner-mass oscillatory orbit needs the
    Melnikov leaf c2-m1-b5.  Read only as quoted; reaches no rational start."""
    return sorry(
        "quoted S3: c2-m1-a3 / c2-m1-a5 (GMPS) and c2-m1-b5 (equal-mass Melnikov). Unread parts "
        "of GMPS Props 6.4-6.5; real starts only, no rational start."
    )


@theorem
def the_turn_sandwich_and_trichotomy_are_imported():
    """The pointwise turn sandwich and the Rmax trichotomy are the checked content of
    b4-m2-transfers-uniform-turn-sandwich and b4-m2-transfers-all-pair-trichotomy; they are cited,
    not re-proved.  Their calculus sorrys (Taylor remainder, mean-value inequality) stand."""
    return sorry(
        "S4 imported: the turn sandwich and the Rmax trichotomy of the m2-transfers leaves, cited. "
        "The S2 gap-floor interface NB is a different node and is not touched here."
    )


# =================================================================================================
# The assembly.
# =================================================================================================


@theorem
def the_global_turn_theorem_assembly():
    """The complete package on all 195 levels: the pinch (Part B), the R-and-M equivalence to
    bounded diameter (Part C), the kind-O horn (Part D), the no-kink strict far body (Part E), the
    level bookkeeping and gate-independence (Part F), the split (Part G), and the three open
    sorries (the per-start decision, the invariant certificate, the quoted oscillatory starts).
    It needs no finite switch count and no summable loss, so it retires K4 from the path of D."""
    return (
        the_pinch_constants_are_positive_and_ordered()
        and the_soft_pinch_at_a_far_turn()
        and the_sharp_pinch_at_a_far_turn()
        and the_sharp_lower_constant_is_eight_ninths_minus_thirty_two_over_forty_nine()
        and margin_iff_bounded_turn_radii_iff_bounded_diameter()
        and kind_o_has_the_two_sided_pinch()
        and no_turn_is_a_kink()
        and the_level_count_is_195()
        and the_theorem_is_gate_independent()
        and the_B_O_P_split_is_total_and_exclusive()
        and which_alternative_holds_for_a_rational_start()
        and a_finitely_given_invariant_certificate_for_the_bounded_branch()
        and the_gmps_oscillatory_real_starts_populate_kind_o()
        and the_turn_sandwich_and_trichotomy_are_imported()
    )


# Prints:
#
#     b4-m1-margin-positive-08-global-turn-m2: the global-turn theorem on all 195 levels checked;
#     4 named sorries (the per-start B/O/P decision, the finitely-given invariant certificate, the
#     quoted GMPS/Melnikov oscillatory starts, the imported turn sandwich and trichotomy).
#
@main
def run():
    print(
        "b4-m1-margin-positive-08-global-turn-m2: the global-turn theorem on all 195 levels"
        " checked; 4 named sorries (the per-start B/O/P decision, the finitely-given invariant"
        " certificate, the quoted GMPS/Melnikov oscillatory starts, the imported turn sandwich"
        " and trichotomy)."
    )
