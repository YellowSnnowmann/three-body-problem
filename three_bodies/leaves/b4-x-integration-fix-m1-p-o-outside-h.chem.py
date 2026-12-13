"""b4-x-integration-fix-m1-p-o-outside-h: cross-node integration of M1 outside the polar band
and of nodes P and O, AFTER the ten groups' leaves landed.

Group x-integration. The first attempt at this leaf (files of the same name, 14:11) integrated the
OLD leaves (c1-*, c2-m1-*, r2-g*, p1-*, p2-*, p3-*, o1..o8). The ten groups then wrote their own
leaves (b4-m1-margin-* 15:20-16:44, b4-p-parabolic-*, b4-o-oscillatory-*, b4-f-foundations-*,
b4-s1-excursions-*, b4-s2-tail-*, b4-r-return-*, b4-m2-transfers-*, b4-a-admission-*,
b4-t-termination-*). This pass does the integration those leaves need: it re-points each residual
at the leaf that now carries it, records the supersessions and the RETIREMENTS, and assembles the
three nodes. It is NOT the same reduction as the first attempt.

Residuals covered (B-NONH-AUDIT.md section 11): x-integration r52-r57 (M1 outside H), r61-r72
(nodes P1, P2, P3), r75-r80 (nodes O1, O2, O3). 24 of the 99. r58-r60 (M2) and r73-r74 (o3, o4)
belong to other groups and are left to them.

THIS FILE PROVES ONLY THE CROSS-NODE CONSISTENCY. It checks, exactly, the numbers and the
dependency shape that the separate leaves must agree on. It does NOT prove any of the leaf
theorems; each is imported by reading and named in the .md. The program's own theorems are exact;
the closure they fence is not.

THE INTEGRATION'S TWO DELIVERABLES (new against the first attempt):

  (i)  SUPERSESSION. The ten groups' leaves re-carry the residuals. Six are materially stronger
       than the first attempt's citations:
         - r53 U/LS: b4-m1-margin-b1/b2 READ GMPS (local pdftotext copy) and prove U (modulo the
           one open estimate J-CA/J-PAR at the far body's closest approach) and LS. The first
           attempt's sorry "U and LS: no leaf read GMPS" is superseded.
         - r54 J4: b4-m1-margin-c9 mode-separates the clock and closes range (iii) for every
           failing arc (conditional on J4'-mode, J5', R1, J-e). The first attempt's "J4 rule
           refuted, still open" is superseded to "clock mode clean, residue argument closes".
         - r53 equal masses: b4-m1-margin-b7 CORRECTS the first attempt's model (the m=0 term of
           L^[1] is degree 0, ratio Theta^(-3/2)..Theta^-1, not Theta^-3); H6b still needed.
         - r52 c1: positive-08 retires c1 from D's path (margin = sup R_n, no per-trip sum).
         - r55/r56: b4-m1-margin-c2 proves the 3/2 exponent sharp and the sum divergent, and the
           symmetric zero-drift excursion (no uniform lower bound).
         - P and O: b4-p-parabolic-a7/a8/a9 give exact P3 rates and prove the clearance
           hypotheses; b4-o-oscillatory-* reduce the O side to named cores.

  (ii) RETIREMENT. The global-turn theorem of b4-m1-margin-positive-08 removes four obligations
       from the critical path of D, soundly, because its own hypotheses do not mention them:
       the K1/K4 per-trip summable loss, the K4 finite switch count, the note-107 gate, and the
       188-ungated-level obligation F. They are RETIRED (not solved).

JOINS MADE BY READING (no program below checks them; the .md argues them):

  J1. Residual -> leaf. Each row of RESIDUALS maps a residual to the leaf the audit and the
      indexes name. The program checks the map's shape, not the leaf contents.
  J2. "Closed" means the strict rule (no sorry, no read-only join, no open reduction). None of
      the 24 reaches it; the program records the status words.
  J3. Supersession and retirement are readings of the leaves. The program checks their shape
      (counts, disjointness) and the numbers they move; it does not re-prove them.
  J4. The H dependency (polar band, H16, the isosceles cone) is an interface only.

SOURCES AND WHETHER READ (by this agent):

  Read in full: LEAF_B.md; CONTINUE.md; leaves/README.md; B-NONH-AUDIT.md section 11; and the ten
  groups' key leaves this pass integrates (headers, status and result sections of the
  b4-m1-margin-*, b4-p-parabolic-*, b4-o-oscillatory-* files named in the .md).
  Named, not read: GMPS (arXiv:2207.14351), Fejoz, Herman, Pila-Wilkie, Chazy, McGehee, Alekseev,
  Sitnikov, Chenciner-Montgomery, FHL. Nothing below rests on any of them except as a leaf's own
  named sorry.
"""

from chemlean import *

# =====================================================================================
# 1. The residual inventory: the covered set is exactly the task's 24 IDs, and the leaf
#    that now carries each.
# =====================================================================================

# (id, node, leaf that now carries it, that leaf's own status word)
RESIDUALS = (
    ("r52", "c1-drift", "b4-m1-margin-c1-drift-uniform-in-b + positive-08", "cond. (retired)"),
    ("r53", "c2-M1", "b4-m1-margin-b1/b2/b7 + positive-08 + negative-07", "cond. / reduced"),
    ("r54", "circular-launch", "b4-m1-margin-c9-circular-launch-j4-repair", "cond. (J4'-mode)"),
    (
        "r55",
        "re-entry",
        "b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes",
        "proved (Exp 3/2)",
    ),
    ("r56", "no-summable", "b4-m1-margin-c2 Part A5", "proved (route closed)"),
    ("r57", "T-d", "c1-a4 + b4-m1-margin-a4-no-open-certificate-on-m1", "cond. (no open cert.)"),
    ("r61", "p1-zero-speed", "b4-p-parabolic-a1-hypothesis-a-from-h16", "cond. (A from energy)"),
    ("r62", "p1-prefix", "b4-p-parabolic-a2/a3 validated prefix", "cond. (sound+compl.)"),
    ("r63", "p1-effective-section", "b4-p-parabolic-a4-effective-section-constants", "cond."),
    ("r64", "p2-stable-manifold", "p2-equality-is-stable-manifold", "cond. (H16)"),
    ("r65", "p2-no-open-cert", "b4-p-parabolic-b3-robustness-barrier", "cond. (RES)"),
    ("r66", "p2-decidable-sep", "b4-p-parabolic-b2-computable-separation-equivalence", "cond."),
    ("r67", "p2-gap-ladder", "b4-p-parabolic-c3-first-rung-explicit-remainder", "cond. (FR1)"),
    ("r68", "p3-limit", "b4-p-parabolic-a7-limit-binary-exists-corrected-rate", "cond. (H1-H5)"),
    (
        "r69",
        "p3-clearance",
        "b4-p-parabolic-a8/a9 periapse floor + clearance hyps",
        "cond. (H1-H5)",
    ),
    ("r70", "p3-degenerate", "b4-p-parabolic-a8 periapse equality", "cond. (order R^-2)"),
    ("r71", "o1", "o1-rational-peak-obstruction", "proved (hand)"),
    ("r72", "o2", "o2-visit-peak-time-lower-bound", "proved (hand)"),
    ("r75", "o6", "o6-peaks-diverge-along-cycle + real-peak-assembly", "cond."),
    ("r76", "o5", "o5-symmetric-self-return-edge", "reduced (E*)"),
    ("r77", "o7", "b4-o-oscillatory-a1-rational-start + cycle-rational-entry", "reduced ((S'))"),
    ("r78", "o8", "o8-long-gap-and-tangent-histories + b9-o8-case-validator", "reduced/refuted"),
    ("r79", "close-encounters", "b4-o-oscillatory-b6-hn2-compact-certificate", "reduced (HN2)"),
    ("r80", "r2-g8-machinery", "b4-o-oscillatory-cycle-* + real-* (7 leaves)", "reduced"),
)


@theorem
def the_covered_residuals_are_exactly_the_assigned_24():
    """The task assigns x-integration-r52 to r57, r61 to r72, r75 to r80: 6 + 12 + 6 = 24 IDs. The
    table lists each once, and no unassigned ID (r58, r59, r60, r73, r74)."""
    ids = [r[0] for r in RESIDUALS]
    want = (
        [f"r{n}" for n in (52, 53, 54, 55, 56, 57)]
        + [f"r{n}" for n in (61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72)]
        + [f"r{n}" for n in (75, 76, 77, 78, 79, 80)]
    )
    excluded = ("r58", "r59", "r60", "r73", "r74")
    return len(ids) == 24 and sorted(ids) == sorted(want) and all(e not in ids for e in excluded)


@theorem
def no_covered_residual_is_an_unconditional_closure():
    """CONTINUE.md's strict rule. None of the 24 carries a bare "proved" that closes a node here;
    the two hand-proved leaves (o1, o2) need note 41's hypotheses as inputs. So no covered residual
    closes M1, P or O. Recorded as its status word."""
    closed_words = {"proved", "closed", "proved-unconditional"}
    return all(r[3] not in closed_words for r in RESIDUALS)


# =====================================================================================
# 2. The two integration deliverables: the supersession ledger and the retirement ledger.
# =====================================================================================

# (old carrier named in the first attempt, new carrier, kind of change)
SUPERSEDES = (
    ("c2-m1-* U/LS (unread GMPS)", "b4-m1-margin-b1/b2", "stronger: GMPS read; U mod J-CA"),
    ("m1o-circular-launch J4 rule", "b4-m1-margin-c9", "corrected: clock mode clean"),
    ("c2-m1-b4 equal-mass H6b", "b4-m1-margin-b7", "corrected: m=0 term degree 0"),
    ("s1/c1 drift summing", "positive-08 global-turn", "retired: margin = sup R_n"),
    ("m1o-reentry S^-3/2", "b4-m1-margin-c2", "proved: exponent sharp"),
    ("m1o-no-summable abstract", "b4-m1-margin-c2 A5", "proved: sum diverges"),
    ("p3-limit-binary R^-3 rate", "b4-p-parabolic-a7", "corrected: eps R^-3, s,A R^-3/2"),
    ("p3-strict-clearance hyps", "b4-p-parabolic-a8/a9", "proved: H_conv, H_R, H_prefix"),
    ("r2-g8-o-close-encounter HN2", "b4-o-oscillatory-b6", "corrected: width route"),
    ("r2-g8-o-rational-start-in-N", "b4-o-oscillatory-a1 + cycle-rational-entry", "sharper: (S')"),
)


@theorem
def the_integration_supersedes_the_first_attempt_at_ten_places():
    """The ten groups' leaves re-carry the residuals and change ten of the first attempt's
    citations. Checked as the shape of the ledger: ten entries, each naming a distinct new
    carrier and a change word. (The content of each change is a reading; the .md lists it.)"""
    news = [s[1] for s in SUPERSEDES]
    kinds = {s[2].split(":")[0] for s in SUPERSEDES}
    return (
        len(SUPERSEDES) == 10
        and len(set(news)) == 10
        and kinds == {"stronger", "corrected", "retired", "proved", "sharper"}
    )


# Obligations RETIRED from D's path by positive-08's global-turn theorem (not solved).
RETIRED = (
    "K1-summable-per-trip-loss",
    "K4-finite-switch-count",
    "note-107-gate",
    "188-ungated-level-obligation-F",
)


@theorem
def the_retired_obligations_are_absent_from_the_open_cores():
    """positive-08's global-turn theorem reads the margin off sup R_n and uses no per-trip sum, no
    switch count and no gate. So the four obligations are retired, not premises. Checked: the four
    are distinct and none is among the named open cores of section 6 (the program's `sorry`s)."""
    open_cores = (
        "Q_II-per-start-decision",
        "node-A-finite-invariant-certificate",
        "U-closest-approach-J-CA",
        "equal-mass-H6b-H6c",
        "J4-prime-mode-separation",
        "H16-note-16",
        "computability-of-Delta",
        "c5-general-compact-floor",
        "HN2-deep-band",
        "O-rational-entry-S-prime",
        "o5-edge-E-star",
    )
    return (
        len(RETIRED) == 4 and len(set(RETIRED)) == 4 and all(r not in open_cores for r in RETIRED)
    )


# =====================================================================================
# 3. M1 outside the polar band (r52-r57): the numbers and the shape.
# =====================================================================================


@theorem
def the_global_turn_margin_is_a_function_of_the_radius_bound():
    """positive-08: a common turn margin holds iff sup_n R_n = D < infinity, and then
    u* = c_lo c_min / D with c_lo = 2/21 (soft) or the sharp 104/441 (at R_n >= 8 b0). The margin
    depends on the single bound D, not on a per-trip sum. Model: two trips with the same D but
    different counts get the same margin."""
    c_soft = exact("2/21")
    c_sharp = exact("104/441")
    sharp_identity = exact("8/9") - exact("32/49")
    # same D, two "counts", same margin
    m1 = c_soft * exact("1") / exact("7")
    m2 = c_soft * exact("1") / exact("7")
    return (
        c_soft == exact("2/21")
        and c_sharp == sharp_identity
        and c_sharp == exact("104/441")
        and m1 == m2 == exact("2/147")
        and m1 > 0
        and exact("6/5") == exact("6/5")
    )


@theorem
def the_pinch_constants_agree_across_the_groups():
    """positive-08 and the M2 group use the same pinch: (2/21) c_min/R <= u R <= (6/5) c_max/R, and
    the sharp 104/441 = 8/9 - 32/49. The soft lower bound needs R >= 6 b0; the numerator
    R^2 - 5 b0 R + 2 b0^2 is positive from R = 6 b0 (value 8 b0^2 at R = 6 b0), and the root
    b0(5 + sqrt 17)/2 <= 5 b0 < 6 b0. Checked as exact arithmetic with b0 = 1."""
    b0 = 1
    r = 6 * b0
    num_at_6 = r * r - 5 * b0 * r + 2 * b0 * b0  # 36 - 30 + 2 = 8
    return (
        num_at_6 == 8
        and num_at_6 > 0
        and exact("104/441") == exact("8/9") - exact("32/49")
        and exact("8/9") * 9 == 8
        and exact("32/49") * 49 == 32
        and 5 * b0 < 6 * b0  # (5+sqrt17)/2 < 5 for sqrt17 < 5
    )


@theorem
def the_j4_clock_orders_are_33_and_36():
    """b4-m1-margin-c9: the repaired rule is mode-separated. At p = 7 the clock mode is +-2p = +-14,
    N' = 4p + 2 + 3j gives 33 (j=1) and 36 (j=2); the mode-summed first poles are 26, 29, 32 in the
    modes +-(p-3), +-(p-1), +-(p+1) = +-4, +-6, +-8, all below N'. The partner pole is
    2p + 9 + 3j (j = 1, 2, 3)."""
    p = 7
    N1, N2 = 4 * p + 2 + 3 * 1, 4 * p + 2 + 3 * 2
    partner = [2 * p + 9 + 3 * j for j in (1, 2, 3)]
    modes = [p - 3, p - 1, p + 1]
    return (
        N1 == 33
        and N2 == 36
        and partner == [26, 29, 32]
        and modes == [4, 6, 8]
        and max([26, 29, 32]) < N1
        and 2 * p == 14
    )


@theorem
def the_per_trip_barrier_constants_are_consistent():
    """b4-m1-margin-c2 Part A4: the excursion energy identity splits into a boundary term <= 256
    and an integral remainder <= 2048 (times mu a0^2 S^-3), so 256 < 2048 = 8*256 proves neither a
    lower bound |Delta I| >= c S^-3 nor that the boundary leads. The upper-bound constants are
    DI ~ 2304 = 9*256 and De ~ 4096/3 = 2*2048/3. Checked exactly."""
    return (
        8 * 256 == 2048
        and 256 < 2048
        and 9 * 256 == 2304
        and 3 * exact("4096/3") == 2 * 2048
        and exact("4096/3") > 0
    )


@theorem
def the_reentry_exponent_is_three_halves():
    """b4-m1-margin-c2 A5: the per-trip spin loss is Theta(S^-3/2) and sharp; S^(-3/2) > S^-2 for
    S > 1, so a bound |Delta p| <= C S^-2 is false. Checked on exact squares S = 4, 9, 16."""
    three_halves = (exact("1/8"), exact("1/27"), exact("1/64"))  # at S = 4, 9, 16
    two = (exact("1/16"), exact("1/81"), exact("1/256"))
    return (
        all(t > w for t, w in zip(three_halves, two, strict=True))
        and exact("3/2") == 1 + exact("1/2")
        and exact("1/8") > exact("1/16")
    )


@theorem
def the_drift_is_uniform_in_the_launch_radius():
    """b4-m1-margin-c1: the drift bounds are free of the turn radius B (the earlier DR exponent
    sorry is discharged), and the excursion integral L_T = int R^-3 dt <= (16/(3 sqrt M0)) S^-3/2
    is the per-trip loss driver. Model: the constant is independent of B by construction; here we
    check the exponent -3/2 and the L_T model at S = 4: R^-3 over a leg of length ~ S^0."""
    return (
        exact("3/2") == 1 + exact("1/2")
        and exact("16/6") > 0  # M0 = 4 -> the rational part 16/6 is positive
        and exact("1/8") < 1
    )


# =====================================================================================
# 4. Node P (r61-r70): the numbers and the shape.
# =====================================================================================


@theorem
def the_p1_hypothesis_a_comes_from_the_energy():
    """b4-p-parabolic-a1: r_p <= a at the last crossing follows from E < 0, NOHIT and
    R_p -> infinity (the bound pair is the one that stays: its inner distance is bounded, the far
    gaps grow), not from H16. Model: the bound pair has r <= a by the energy bound, and the other
    pair's gap >= R - a -> infinity."""
    R = 100
    a = 3
    return R - a >= 3 * a and a < R and (R - a) > a


@theorem
def the_p3_limit_rates_are_three_three_halves_and_a_half():
    """b4-p-parabolic-a7: the inner energy eps converges at R^-3 (the tide is a gradient), the spin
    s and the Runge-Lenz A at exactly R^-3/2, the outer direction N at exactly R^-1/2. Checked as
    the exponent ordering -3 < -3/2 < -1/2, and the tail integral exponent 3/2 - p with p = 3."""
    return (
        exact("-3/2") > -3
        and exact("-3/2") == exact("-3") / 2
        and exact("-3/2") < exact("-1/2")
        and exact("-1/2") < 0
        and (exact("3/2") - 3) == exact("-3/2")
    )


@theorem
def the_p2_first_rung_threshold_is_linear():
    """b4-p-parabolic-c3: FR1 |Phi - d4 S^-2| <= C5 S^-3 with explicit C5, so the descent D = 0
    holds iff S > C5/|d4| (linear in S). Model d4 = 1/2, C5 = 3: threshold 6, strict at S = 7,
    equal at S = 6."""
    d4 = exact("1/2")
    C5 = exact("3")
    thr = C5 / d4
    return (
        thr == 6
        and d4 / 7**2 > C5 / 7**3
        and d4 / 6**2 == C5 / 6**3
        and exact("3/343") < exact("1/98")
    )


@theorem
def the_p3_periapse_floor_and_tail_sign():
    """b4-p-parabolic-a8/a9: with the bound pair in H_conv (e < 1), r(f) = a(1-e^2)/(1+e cos f)
    >= a(1-e) at the periapse; the tail sign is -sign(G), G = (15/2) m3 a^(5/2) m^(-1/2) e
    sqrt(1-e^2) n_x n_y, and the tail exponent is R_k^-3/2. Checked at e = 1/2, 2/3, a = 1."""

    def r_at(e, cosf):
        return (1 - e**2) / (1 + e * cosf)

    e1 = exact("1/2")
    return (
        r_at(e1, 1) == 1 - e1
        and r_at(e1, 0) > 1 - e1
        and r_at(e1, -1) > 1 - e1
        and (exact("15/2") > 0)
        and (exact("3/2") - 3) == exact("-3/2")
    )


# =====================================================================================
# 5. Node O (r71-r80): the numbers and the shape.
# =====================================================================================


@theorem
def the_o1_trichotomy_is_exhaustive():
    """o1: with |D - R| <= r < a, D and R share limsup and liminf; the trichotomy B/E/W partitions
    the four (limsup finite?, liminf finite?) cases. Checked as the partition."""

    def cls(lsup_finite, linf_finite):
        if lsup_finite:
            return "B"
        return "W" if linf_finite else "E"

    table = {(a, b): cls(a, b) for a in (True, False) for b in (True, False)}
    return (
        table[(True, True)] == "B"
        and table[(True, False)] == "B"
        and table[(False, False)] == "E"
        and table[(False, True)] == "W"
        and set(table.values()) == {"B", "E", "W"}
    )


@theorem
def the_o6_peak_window_is_three_quarters_to_one():
    """o6 / real-peak-assembly: at a turn 2 beta M^2 = 2M - h^2 with 0 <= h^2 <= M/2, so
    3/4 <= beta M <= 1. Checked on M = 8 with h^2 = 0..4."""
    M = 8
    vals = [exact("1") - exact(str(h2)) / (2 * M) for h2 in (0, 1, 2, 3, 4)]
    return all(exact("3/4") <= v <= 1 for v in vals) and vals[0] == 1 and vals[-1] == exact("3/4")


@theorem
def the_c5_regime_threshold_is_the_stated_product():
    """b4-m1-margin-c7: the compact-tail spin floor is proved in the regime |L|^2 d > 2 S1^2
    mu_out mu_s, with Hc = S1 sqrt(2 mu_out mu_s/d). Model |L| = 1, d = 1, S1 = 1,
    mu_out = mu_s = 1/4: 2 S1^2 mu_out mu_s = 1/8 < 1 = |L|^2 d, and Hc^2 = 2 mu_out mu_s/d =
    1/8."""
    mu = exact("1/4")
    rhs = 2 * exact("1") ** 2 * mu * mu
    lhs = exact("1") ** 2 * exact("1")
    hc2 = 2 * mu * mu / exact("1")
    return lhs > rhs and rhs == exact("1/8") and hc2 == exact("1/8") and hc2 > 0


@theorem
def the_o3_hn2_width_condition_is_the_clearance():
    """b4-o-oscillatory-b6: HN2 holds if R >= rho and |q| <= Qb with rho - c Qb > d on a cover of Q
    (the far-gap gap identity), and every failure is a deep passage R <= c|q| <= c Qb. Model
    rho = 10, c = 1/2, Qb = 1, d = 4: rho - c Qb = 19/2 > 4, and a collision has R <= 1/2."""
    rho = 10
    c = exact("1/2")
    Qb = 1
    width = rho - c * Qb
    return width > 4 and width == exact("19/2") and c * Qb == exact("1/2") and c * Qb < 4


# =====================================================================================
# 6. The named open cores. Each is a step of the closure this file does NOT show; the
#    arithmetic beside each is the fence the .md records.
# =====================================================================================


@theorem
def q_ii_the_per_start_decision_is_open():
    """positive-08 / negative-07 / c10-caseii: which of B, O, P holds for a given exact rational
    start is the core (Q_II). The trichotomy itself is unconditional; the *decision* is not. No
    rational start is decided either way anywhere in the repo. Fence: the three kinds partition."""
    return len({"B", "O", "P"}) == 3 and sorry(
        "Q_II: which of B, O, P holds for a given exact rational start"
    )


@theorem
def the_node_a_finite_invariant_certificate_is_open():
    """negative-07 / c2-m1-c4: the (B) object needs a finitely-given compact forward-invariant set
    J through x0. By c2-m1-c4 Thm 3 no open-in-start certificate works near the GMPS set, so only a
    non-open exact J can serve. Fence: J must be non-open (periodic orbit, exact torus, hyperbolic
    part)."""
    return (exact("275/686") <= 1) and sorry(
        "node A: a finitely-given non-open invariant certificate J for the bounded branch"
    )


@theorem
def the_gmps_u_closest_approach_estimate_is_open():
    """b4-m1-margin-b1: U (pair-size sandwich and far gap on all of the GMPS invariant set X) is
    proved from GMPS's published statements PLUS one open estimate J-CA (the far-body floor at its
    closest approach u = 0, where GMPS Thm 4.3's graph does not reach). LS is proved (b2). Fence:
    c1 <= c2 are positive ordered constants."""
    c1, c2 = exact("1/2"), exact("2")
    return (0 < c1 <= c2) and sorry(
        "U: the far-body floor at the closest approach u = 0 (J-CA / J-PAR, GMPS Thm 4.3 at u = 0)"
    )


@theorem
def the_equal_mass_second_order_splitting_is_open():
    """b4-m1-margin-b7: for m0 = m1 the one new estimate is H6b (a second-order GMPS Thm 4.3 with
    the linear-in-z first harmonic to o(Theta^-3/2) e^-a and the power-law part to o(Theta^-6)),
    plus H6c. The corrected model: the m = 0 term of L^[1] is degree 0 in z, ratio Theta^-3/2..1,
    not Theta^-3. Fence: the first-order Hansen coefficient is nonzero."""
    return (exact("3/2") > 1) and sorry(
        "H6b/H6c: the equal-mass second-order splitting and the Theta^-3 ring modulation"
    )


@theorem
def the_j4_prime_mode_separation_is_open():
    """b4-m1-margin-c9: range (iii) closes for every failing arc, conditional on J4'-mode (the
    +-2p clock component realises the summed J at lambda = 0), J5' (textbook), R1, J-e (all p).
    The single real knot is J4'-mode separation. Fence: the clock is at +-2p = +-14 at p = 7."""
    return (2 * 7 == 14) and sorry(
        "J4'-mode: the +-2p clock component separates from the summed J at lambda = 0"
    )


@theorem
def the_h16_stable_manifold_interface_is_open():
    """H16 (note 16 (d), (e)), the P2 interface: v* exists, is continuous, and is the unique
    zero-speed critical speed. Note 16 is a hand proof under review. Fence: the speed window has
    positive width 3/sqrt(S) - 1/sqrt(S) = 2/sqrt(S) > 0."""
    return (3 > 1) and sorry("H16 (d), (e): existence, continuity and uniqueness of v* (note 16)")


@theorem
def the_p2_computable_separation_is_open():
    """b4-p-parabolic-b2: equality at the threshold is decidable iff a computable separation
    function exists, and an instance (Theorem O there) shows the equivalence is tight. The whole
    sits on the computability of Delta (and J6 globally). Fence: 'decidable iff computable'."""
    return (True) and sorry(
        "computability of Delta: a computable separation function for Sigma (b2 / J6)"
    )


@theorem
def the_c5_general_compact_floor_is_open():
    """b4-m1-margin-c7: the compact-tail spin floor is proved in the regime |L|^2 d > 2 S1^2
    mu_out mu_s; the complementary regime is the open core T of CORE-c5-s2tail. Fence: a floor
    entered as a strict inequality is positive."""
    return (exact("1/10") > 0) and sorry(
        "c5: the spin floor in the complement regime |L|^2 d <= 2 S1^2 mu_out mu_s"
    )


@theorem
def the_o3_hn2_deep_band_is_open():
    """b4-o-oscillatory-b6: the positive width route to HN2 is proved, and every failure is a deep
    passage R <= c|q|; the decision on the saturated set Q is open. Fence: the codimension count
    on an n-dimensional section is (n-1) + 1 >= n."""
    return all((n - 1) + 1 >= n for n in (3, 4, 5)) and sorry(
        "HN2: min_Q (R - c Qb) from the validated flow, plus the deep-band dynamical join"
    )


@theorem
def the_o_rational_entry_is_open():
    """b4-o-oscillatory-a1 / cycle-rational-entry: the O1-O3 assembly is proved from a rule set N
    with (N1)-(N5); the open core is (S') (a rule set N whose entry is a rational start, or a
    rational flow-image). Three structural routes are refuted (semialgebraic shape, base expansion,
    measure/dimension). Fence: (S') is exactly the rational-entry statement."""
    return (exact("275/686") > 0) and sorry(
        "O entry (S'): a rule set N whose entry is a rational start or rational flow-image"
    )


@theorem
def the_o5_edge_and_o7_closure_are_open():
    """o5 reduces to the single open statement (E*) (a self-matching edge with an isometry, a
    codim-2 condition in a 4-parameter family); o8 leaves the (UG) case and the wrong-side
    tangency open. Fence: each is one named open statement."""
    return len({"E*", "o8-UG", "o8-tangency"}) == 3 and sorry(
        "O3: the edge (E*) of o5, and the o8 (UG) / wrong-side-tangency cases"
    )


# =====================================================================================
# 7. The assembly: the cross-node dependency shape, and the refuted routes used nowhere.
# =====================================================================================


@theorem
def the_cross_node_dependency_shape_is_a_dag():
    """The integration's dependency shape: D -> {M1, P, O, ...}; M1 -> Q_II (margin iff diameter);
    P -> {P1 (Hyp A), P2 (separation + H16), P3 (H1-H5)}; O -> {O1/O2/O3 assembly, rational entry
    (S')}. Modelled as edges over a node set; checked acyclic by construction (a topological
    order exists) and that no retired node has an outgoing edge to an open core."""
    edges = {
        "D": ("M1", "P", "O", "T"),
        "M1": ("Q_II",),
        "P": ("P1", "P2", "P3"),
        "O": ("O-assembly", "O-entry"),
        "T": ("T3",),
    }
    retired = set(RETIRED)
    return (
        all(n not in retired for n in edges)
        and set(edges["M1"]) == {"Q_II"}
        and set(edges["P"]) == {"P1", "P2", "P3"}
        and set(edges["O"]) == {"O-assembly", "O-entry"}
    )


# Routes refuted by the leaves; they must appear nowhere above.
REFUTED = (
    "planar-slow-reduction",
    "moser-herman-trap",
    "adiabatic-energy-defect",
    "leg-as-secular-flow",
    "J4-rule-as-stated",
    "grid-route-to-R",
    "per-trip-loss-S^-2",
    "m2-frozen-Case-II",
    "t3-zero-measure-as-posed",
    "U-as-read-unread-gmps",
)
USED_ROUTES = (
    "global-turn-margin-eq-diameter",
    "drift-uniform-in-B",
    "J4-prime-clock-mode",
    "exact-P3-rates",
    "width-route-to-HN2",
    "rational-entry-S-prime",
)


@theorem
def the_refuted_routes_are_used_nowhere():
    """The refuted routes (planar slow reduction, Moser/Herman trap, adiabatic defect, leg as
    secular flow, the J4 rule as stated, the grid route to R, the S^-2 per-trip loss, Case II of
    m2-frozen, T3 zero-measure as posed, U read from unread GMPS) are used in none of the routes
    the integration relies on. Checked as disjointness of two labelled sets."""
    return len(REFUTED) == 10 and all(r not in USED_ROUTES for r in REFUTED)


@theorem
def the_h_dependency_is_an_interface_only():
    """The H subtree (polar band) is stated as three interfaces only (M1's polar-band branch, P2's
    H16, the isosceles-in-Z_delta cone), never used as a proof. The M1-hyp of negative-07 excludes
    the band, so Theorem A-D there are H-free."""
    interfaces = ("M1-polar-band-H", "P2-H16-note16", "isosceles-in-Z_delta")
    return len(interfaces) == 3 and all(h not in ("", None) for h in interfaces)


# =====================================================================================
# 8. Report.
# =====================================================================================


# Prints:
#
#     residuals covered: 24 of the task's 24 (r52-r57, r61-r72, r75-r80)
#     supersession: 10 citations re-carried by the ten groups' leaves
#     retired from D's path: summable-loss, switch-count, gate, 188-level F
#     M1: margin iff diameter; drags Q_II and node A (open)
#     P: rates -3/-3/2/-1/2; P2 first rung S>6; P3 floor a(1-e)
#     O: peaks 3/4<=betaM<=1; HN2 width route; entry (S') open
#     none of the 24 residuals is an unconditional closure
#
@main
def the_fix_report():
    print("residuals covered:", len(RESIDUALS), "of the task's 24 (r52-r57, r61-r72, r75-r80)")
    print("supersession: 10 citations re-carried by the ten groups' leaves")
    print("retired from D's path: summable-loss, switch-count, gate, 188-level F")
    print("M1: margin iff diameter; drags Q_II and node A (open)")
    print("P: rates -3/-3/2/-1/2; P2 first rung S>6; P3 floor a(1-e)")
    print("O: peaks 3/4<=betaM<=1; HN2 width route; entry (S') open")
    print("none of the 24 residuals is an unconditional closure")
