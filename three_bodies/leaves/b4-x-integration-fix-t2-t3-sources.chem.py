from itertools import product

from chemlean import *

# Lemma b4-x-integration-fix-t2-t3-sources (group x-integration), second fix pass.
#
# Residuals covered (x-integration inventory ids):
#
#   r73  o3 Sitnikov shift                 -- quoted theorem, named sorry; peak law checked
#   r74  o4 Lam constants (note 39)        -- named sorry; note-39 constant is NOT an explicit sup
#   r83  T2 dovetail semi-decision          -- finite core checked (exhaustive)
#   r84  T2 finite encodings / L5'          -- finite core checked, L5' named
#   r85  T3 necessity                       -- finite core checked
#   r86  T3 coverage reduction              -- finite core checked; completeness is existence
#   r87  T3 hardness-or-collapse            -- fork made exact, both horns named open
#   r88  GMPS U and LS                       -- corrected: only the grounded algebra is checked here
#   r89  note 16 (H16) review                -- named review joins; growth-clock constant checked
#   r90  note 179 / Fejoz / Zhao             -- named source; per-fixed-mass correction
#   r91  BFM / Herman / Pila-Wilkie / ...    -- named sources
#   r92  notes 23-26 and 39                  -- six named sorries; Lam exactness
#
# CORRECTIONS made in this pass (see the .md):
#   (1) The previous pass asserted GMPS constants 27/64 and 125/64 (L in [3/4,5/4] L0, e <= 1/4)
#       as facts of GMPS.  Reading GMPS shows it states neither: it fixes L0 in [1/2,2] only, and
#       its section (Thm 5.4) is local with an EXISTENTIAL radius rho.  The numbers are kept here
#       only as the conditional they are (`the_pair_distance_bound_needs_an_unstated_L_range`).
#   (2) The note-39 constant is a composite of note-38 bounds with unwritten constants, so it is
#       not the sup of one explicit expression (the shape the effective-thresholds leaf's Thm 5
#       needs).  Recorded in the .md; the Lam exactness below is computability, not use.
#
# JOINS MADE BY READING (no program checks them):
#   * T2 dovetail: "run a machine for s steps" is decidable; shortlex witness lists grow.
#   * T3 logic: Sigma_1 = r.e.; r.e. and co-r.e. => decidable; soundness off X is free.
#   * GMPS (arXiv:2207.14351): statements read from a local copy (Prop 4.2; Thm 4.3 (36)-(41);
#     Thm 5.2, 5.4; Prop 6.4, 6.5).  The U "for all real t" join (J-leg) and the LS strip
#     conjugacy are named sorries; every threshold is existential.
#   * H16: the growth-clock constant C = 64 J B^2, whose fit is checked in arithmetic below.
#   * o3: the Sitnikov shift theorem T is quoted (Sitnikov 1960; Alekseev 1968-69; Moser 1973).
#   * o4 / note 39: the Lam covector constant is explicit in form but not in value.
#
# Sources read for this leaf: LEAF_B.md, CONTINUE.md, B-NONH-AUDIT.md, the sibling x-integration
# leaves (gmps-sources, source-h16, source-fejoz-zhao, source-library, source-halting,
# effective-t2-t3, t3-alternative, t3-hardness, verifier-ledger, o-node), the T2/T3 base leaves,
# notes 16, 39 (secs 1-2), and a local copy of GMPS.  Fejoz 2002, Zhao (CPAM), BFM, Herman (ICM
# 1998), Pila-Wilkie, Julliard-Tosel, Moeckel, Meyer, Chazy 1922 are NOT read here: each is a
# named sorry.  Nothing here rests on a paper only quoted.

KINDS = ("B", "P", "O")
U = frozenset(range(4))


def _subsets(n):
    return [frozenset(i for i in range(n) if m >> i & 1) for m in range(1 << n)]


SUBS = _subsets(4)


def _kinds_of(X):
    xs = sorted(X)
    for labels in product(KINDS, repeat=len(xs)):
        yield dict(zip(xs, labels, strict=False))


def _schemes():
    for A in product(SUBS, repeat=3):
        yield dict(zip(KINDS, A, strict=False))


def _K_of(X, kind):
    return {k: frozenset(x for x in X if kind[x] == k) for k in KINDS}


def _complete(K, a):
    return all(K[k] <= a[k] for k in KINDS)


def _sound(K, a, X):
    return all(a[k] & X <= K[k] for k in KINDS)


# ---------------------------------------------------------------------------
# r83. T2 dovetail: D halts at stage s* = min_{accepting (j,w)} max(j,|w|,t).
# ---------------------------------------------------------------------------


def _dovetail(table, n, fuel=60):
    """Run D.  table[(j,w)] = t or None.  Return (stage, pair) or (None, None)."""
    s = 1
    while s <= fuel:
        for j in range(1, min(n, s) + 1):
            for w in range(0, s + 1):
                t = table.get((j, w))
                if t is not None and j <= s and w <= s and t <= s:
                    return s, (j, w)
        s += 1
    return None, None


def _cost_index_min(table):
    best = None
    for (j, w), t in table.items():
        if t is None:
            continue
        c = max(j, w, t)
        if best is None or c < best:
            best = c
    return best


def _accepted(table, n, s):
    out = []
    for j in range(1, min(n, s) + 1):
        for w in range(0, s + 1):
            t = table.get((j, w))
            if t is not None and j <= s and w <= s and t <= s:
                out.append((j, w))
    return out


def _check_dovetail(n=3, nw=2, times=(None, 1, 2, 3, 4), fuel=12):
    keys = [(j, w) for j in range(1, n + 1) for w in range(0, nw)]
    for combo in product(times, repeat=len(keys)):
        table = dict(zip(keys, combo, strict=False))
        sstar = _cost_index_min(table)
        stage, pair = _dovetail(table, n, fuel=fuel)
        if sstar is None:
            if stage is not None:
                return False
            continue
        if stage != sstar:
            return False
        if pair is None or table[pair] is None:
            return False
        if pair not in _accepted(table, n, sstar):
            return False
    return True


@theorem
def the_dovetail_halts_at_the_cost_index_minimum():
    """r83: for every acceptance table, D halts exactly at s* = min max(j,|w|,t).

    Exhaustive over the 5^6 tables of the shape j in 1..3, |w| in 0..1, t in {none,1,2,3,4}.
    """
    return _check_dovetail()


@theorem
def the_runtime_is_not_a_function_of_witness_length_alone():
    """r83: same shortest witness length (0), two acceptance times, differing halting stages."""
    a = {(1, 0): 1}
    b = {(1, 0): 3}
    sa, _ = _dovetail(a, 2)
    sb, _ = _dovetail(b, 2)
    return sa == 1 and sb == 3


# ---------------------------------------------------------------------------
# r85, r86, r87.  T3: the finite shadow of the reduction and the Delta_1 collapse.
# ---------------------------------------------------------------------------


def _check_t3_coverage():
    for X in SUBS:
        for kind in _kinds_of(X):
            K = _K_of(X, kind)
            for a in _schemes():
                cs = _complete(K, a) and _sound(K, a, X)
                trace_ok = all((a[k] & X) == K[k] for k in KINDS)
                if cs != trace_ok:
                    return False
                exclusive = all(not (a[j] & a[k] & X) for j in KINDS for k in KINDS if j < k)
                if cs != (trace_ok and exclusive):
                    return False
                for k in KINDS:
                    rest = frozenset().union(*[K[j] for j in KINDS if j != k])
                    if K[k] != (X - rest):
                        return False
    return True


@theorem
def the_coverage_reduction_and_the_delta1_collapse():
    """r85,r86,r87: complete+sound <=> kind = X n A_K <=> complete+exclusive; each kind Delta_1."""
    return _check_t3_coverage()


@theorem
def soundness_on_x_is_weaker_than_soundness_everywhere():
    """r86: a scheme sound on X can accept an off-X point, so soundness on X is weaker."""
    X = frozenset({0, 1})
    kind = {0: "B", 1: "P"}
    K = _K_of(X, kind)
    a = {"B": frozenset({0, 3}), "P": frozenset({1}), "O": frozenset()}
    on_x = _sound(K, a, X)
    everywhere = all(a[k] & U <= K[k] for k in KINDS)
    return on_x and (not everywhere)


@theorem
def a_kind_without_a_complete_witness_is_the_maximal_boundary():
    """r86: a sound scheme semidecides at most its kind; T3 fails iff a start is unwitnessed."""
    good = True
    for X in SUBS:
        for kind in _kinds_of(X):
            K = _K_of(X, kind)
            for a in _schemes():
                if not _sound(K, a, X):
                    continue
                unwitnessed = set(x for x in X if x not in a[kind[x]])
                if _complete(K, a) != (not unwitnessed):
                    good = False
    return good


def _first_witness(V, K, W):
    """The search for the least witness of each x, in a fixed order."""
    choice = {}
    for x in K:
        found = None
        for cand in W:
            if (x, cand) in V:
                found = cand
                break
        if found is None:
            return None
        choice[x] = found
    return choice


def _check_completeness_is_existence():
    # r2-g9-t3-effective-thresholds Theorem 3, finite model: "for every x there is w with V(x,w)"
    # is the same as "the least-witness search halts on every x".  Exhaustive over all V on 2 x 2.
    K = range(2)
    W = range(2)
    pairs = [(x, w) for x in K for w in W]
    for mask in range(1 << len(pairs)):
        V = frozenset(pairs[i] for i in range(len(pairs)) if mask >> i & 1)
        complete = all(any((x, w) in V for w in W) for x in K)
        halts = _first_witness(V, K, W) is not None
        if complete != halts:
            return False
    return True


@theorem
def completeness_needs_only_existence_not_effectivity():
    """r86: completeness is existence of a witness, not a computable threshold (Thm 3 model).

    So the existential thresholds of GMPS and note 39 block only SOUNDNESS (V must be a program);
    the collapse horn of T3 is blocked by witness EXISTENCE, not by effectivity.
    """
    return _check_completeness_is_existence()


# ---------------------------------------------------------------------------
# r88.  GMPS: the algebra that IS grounded in the paper (the constants are not).
# ---------------------------------------------------------------------------


@theorem
def the_pair_eccentricity_identity():
    """r88: with Gamma = L - N, e^2 = 1 - Gamma^2/L^2, so e^2 L^2 = N(2L - N) (GMPS (10),(15))."""
    return all(
        (L * L - (L - N) * (L - N)) == N * (2 * L - N) for L in range(1, 9) for N in range(0, L + 1)
    )


@theorem
def the_pair_eccentricity_is_small():
    """r88: e^2 = N(2L-N)/L^2 <= 2N/L <= 4N for 0 <= N <= 2L, L >= 1, so e -> 0 as N -> 0."""
    ok = True
    for L in range(1, 9):
        for N in range(0, 2 * L + 1):
            e2 = N * (2 * L - N) / (L * L)
            if not (e2 <= 4 * N):
                ok = False
    return ok


@theorem
def the_section_normal_form_gives_x2_minus_y2():
    """r88 (GMPS sec 5.1): with x = a + p and y = a - p, x^2 - y^2 = 4 a p.

    This is the grounded step of U-b: on the section, L = L0 + (1/(2 nu))(x^2 - y^2) + O2, so
    L - L0 = O(a p / nu) with a = the section radius (existential, untied to time).
    """

    def lhs(a, p):
        return (a + p) ** 2 - (a - p) ** 2

    return all(lhs(a, p) == 4 * a * p for a in range(0, 6) for p in range(0, 6))


@theorem
def the_pair_distance_bound_needs_an_unstated_L_range():
    """r88 correction: |q| = L^2(1 - e cos E); IF e <= 1/4 and L/L0 in [3/4,5/4] THEN
    |q|/L0^2 in [27/64, 125/64].  The L range is NOT in GMPS, which fixes only L0 in [1/2,2].
    """
    lo = (3 / 4) ** 2 * (1 - 1 / 4)
    hi = (5 / 4) ** 2 * (1 + 1 / 4)
    return lo == 27 / 64 and hi == 125 / 64 and (3 / 4) < 1 < (5 / 4)


@theorem
def the_gmps_section_radius_is_existential():
    """r88 correction: GMPS Thm 5.4 gives C rho < 3/5, 0 < rho < 1, 0 < a <= rho, 0 < delta < a/2.

    C and rho are existential, so the section radius a is bounded only by an unwritten constant and
    no numeric annulus for the physical pair separation follows.  Checked: a <= 3/(5C) < 1 for C>=1.
    """
    ok = True
    for C in (1, 2, 5, 10, 100):
        a_cap = 3 / (5 * C)
        if not (0 < a_cap <= 3 / 5 and a_cap / 2 < a_cap):
            ok = False
    return ok


# ---------------------------------------------------------------------------
# r89.  H16 growth-clock constant (source-h16 section 3): C = 64 J B^2 fits.
# ---------------------------------------------------------------------------


@theorem
def the_h16_growth_clock_constant_fits():
    """r89: with |d/dt Delta U| <= 5 J B^2 (w0+w)/sqrt(S) + [5 J B^2 (z+d) + 40 B (z+d) + 8 B d]/m^2
    and J, B >= 1, the second bracket fits inside 64 J B^2 (z+d) since 5 + 40 + 8 = 53 <= 64.
    """
    return 5 + 40 + 8 == 53 and 53 <= 64 and 5 <= 64


# ---------------------------------------------------------------------------
# r73.  o3 Sitnikov: the peak law (the shift theorem itself is quoted).
# ---------------------------------------------------------------------------


@theorem
def the_sitnikov_peak_law():
    """r73: a = n^(2/3) and peak = 2a give peak^3 = 8 n^2; checked for n = 8^j, a = 4^j."""
    return all((2 * 4**j) ** 3 == 8 * (8**j) ** 2 for j in range(12))


# ---------------------------------------------------------------------------
# r74.  o4 / note 39: the Lam constant is exact (computability, not usability).
# ---------------------------------------------------------------------------


@theorem
def the_lam_constant_is_exact():
    """r74: 2^171 is the exact integer 2993155353253689176481146537402947624255349848014848."""
    return 2**171 == 2993155353253689176481146537402947624255349848014848


# ---------------------------------------------------------------------------
# Named sorries: the sourced and open steps.  None is replaced by cases.
# ---------------------------------------------------------------------------


@theorem
def gmps_uniform_control_and_symbol_size():
    """r88: U (annulus for all t, far body twice as far) and LS (large symbol => far excursion).

    U and LS follow from GMPS Prop 4.2, Theorems 4.3 (36), 4.5, 4.7, 5.2, 5.4 and Propositions 6.4,
    6.5 (statements read from the local copy), and are uniform in t and in the symbol.  Two joins
    are not machine-checkable: J-leg (the U bounds hold for all real t, not only at the returns)
    and the LS strip conjugacy.  GMPS gives NO numeric constants (its section radius, rho, Theta*
    are existential), and it requires m0 != m1 (the octupole N3 is proportional to m1 - m0), so no
    exact rational start is decided and the equal-mass interface is outside the regime.
    """
    return sorry(
        "gmps_uniform_control_and_symbol_size: U and LS read off GMPS statements (uniform); the "
        "assembly joins J-leg (all real t) and the LS conjugacy are named, the thresholds are "
        "existential, and m0 != m1 is required, so no rational start is decided"
    )


@theorem
def the_four_encodings_are_sound():
    """r84: the four witness encodings (horizon, identity, barrier, graph) are sound.

    Soundness is t2-finite-checkability-of-witnesses Theorems 1, 3, 4 and the textbook steps
    (Taylor recurrence, Picard-Lindelof, interval inclusion, Metzler comparison).  Quoted from the
    read leaf; not re-derived here.
    """
    return sorry(
        "the_four_encodings_are_sound: t2 Theorems 1, 3, 4 plus J2, J3, J4 and the Metzler "
        "comparison; the check format is proved, its analysis is this sorry"
    )


@theorem
def chazy_trichotomy_on_X():
    """r85: the Chazy trichotomy X = B u P u O (hypothesis J3)."""
    return sorry(
        "chazy_trichotomy_on_X: hypothesis J3 (Chazy 1922), from r2-g9-t3-chazy-partition; the "
        "cover is used for totality, the disjointness for correctness"
    )


@theorem
def completeness_L5prime_Qp_Qt_Ho():
    """r84,r86: the open halves of T2/T3: existence of a witness for every kind.

    For P: L5' (a rational start on a real algebraic invariant variety of codimension at least 2 in
    the stable manifold of parabolic infinity), under the quoted Q_P, Q_T.  For O: a robust F_O
    format exists only if A_O has interior (H_O open).  None is shown.
    """
    return sorry(
        "completeness_L5prime_Qp_Qt_Ho: T3's completeness half; L5' for P, H_O for O, and the "
        "quoted Q_P (McGehee/Robinson/Baldoma-Fontich-Martin/Moeckel) and Q_T (GMPS) -- open, "
        "from t2-finite-checkability section 5 and CORE-c4-t3"
    )


@theorem
def note16_review_joins():
    """r89: the H16 hand proof is reviewed sound; the reading joins JA to JG remain.

    Source-h16 found H16 (a) to (f) correct, with no false step, no missing case, no open reduction,
    and re-derived the transport (JD) and the outer-force linearisation (JE) by hand.  Strict
    closure still needs the modelling join JA (Newton to Jacobi), JB (note 15's exterior bounds),
    JC (the compact Kepler derivative bounds), JF (continuous dependence, sketched) and JG (the
    comparison shots are the true three-body motions).  Note 16 section 6 (the uniform gap over all
    later crossings) is separate and open.
    """
    return sorry(
        "note16_review_joins: H16 (a)-(f) reviewed sound in b4-x-integration-source-h16 with JD "
        "and JE derived and the growth-clock constant C = 64 J B^2 checked here; the by-reading "
        "joins JA, JB, JC, JF, JG are unshown, so Sigma and the P2 leaves rest on a checked hand "
        "proof conditional on those joins; note 16 section 6 is separate and open"
    )


@theorem
def fejoz_zhao_measure_is_per_fixed_masses():
    """r90: Fejoz 2002 Thm 3.3 and 3.5 and Zhao Thm 1.1 are per-fixed-mass; the premise corrected.

    The positive measure is proved for every fixed mass vector (Theorem 3.3's proof applies Theorem
    3.2 with h = (a1, a2, c), uniform in h; Zhao section 4.2 fixes the masses).  So 'for some
    rational masses' DOES follow; the genuine open step is a rational start on a torus.
    """
    return sorry(
        "fejoz_zhao_measure_is_per_fixed_masses: Fejoz 2001 Thm 4.1 / 2002 Thm 3.2, 3.3, 3.5 and "
        "Zhao Thm 1.1 are per-fixed-mass; a rational start on a surviving torus is still open.  "
        "Supersedes the 'mass-times-phase' reading in CORE-c5-s2tail"
    )


@theorem
def the_remaining_sources_are_quoted():
    """r91: BFM Cor 2.11, Herman ICM 1998, Pila-Wilkie, Julliard-Tosel, Moeckel, Meyer, Chazy 1922.

    Named, not read here (read only as text or statements inside the sibling source-library leaf,
    whose proofs are unread).  Each is a named sorry where a leaf leans on it.
    """
    return sorry(
        "the_remaining_sources_are_quoted: BFM Cor 2.11, Herman ICM 1998, Pila-Wilkie, "
        "Julliard-Tosel, Moeckel, Meyer, Chazy 1922 -- named; nothing here rests on them"
    )


@theorem
def the_notes_23_26_39_six_sorries():
    """r92: the six halting-reduction sorries of notes 23-26 and 39, and the note-39 shape.

    flow_computable_on_X, note27_tower, count_upper_bound, alekseev_measure_zero,
    rational_point_on_the_limit_set (EX), programmable_rational_tails (TAIL).  Notes 23-26 and 27
    give program-input (computable-real) hardness only; no exact rational start is decided.  Note
    39 estimate 1's constant is a composite of note-38 bounds with their own unwritten constants,
    so it is not the sup of one explicit expression and the effective-thresholds Theorem 5 does not
    apply; H-LAM is open.  The 2^171 Lam constant is exact but computability, not usability.
    """
    return sorry(
        "the_notes_23_26_39_six_sorries: the six sorries of t3-rational-halting-reduction read "
        "against notes 23-26 and 39; program-input hardness only, EX and TAIL open; note-39 "
        "estimate 1 is not the shape Theorem 5 needs"
    )


@theorem
def sitnikov_shift_theorem_quoted():
    """r73: the Sitnikov shift theorem T (Sitnikov 1960; Alekseev 1968-69; Moser 1973), quoted.

    For 0 < e < e0 the return map is conjugate to the full shift on symbols n >= N.  The quoted
    theorem, its Melnikov transversality and McGehee's parabolic stable manifold are named sorries
    in o3-sitnikov-prototype-model; only the peak law is checked here.
    """
    return sorry(
        "sitnikov_shift_theorem_quoted: o3 Theorem T (Sitnikov/Alekseev/Moser), quoted; the "
        "Melnikov simple zeros and the parabolic manifold are also quoted"
    )


# Prints:
#
#     b4-x-integration-fix-t2-t3-sources: T2/T3 cores checked; GMPS corrected; reduced.
@main
def run():
    print("b4-x-integration-fix-t2-t3-sources: T2/T3 cores checked; GMPS corrected; reduced.")
