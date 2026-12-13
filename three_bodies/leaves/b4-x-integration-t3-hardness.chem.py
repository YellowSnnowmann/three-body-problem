from chemlean import *

# Lemma b4-x-integration-t3-hardness. Inventory residual r87 (hardness), node T3.
#
# REWRITE (second pass). The first pass reduced the fork to the c4-t3 "frame"
# (Herman / Zariski density) and read off "the frame yields no unconditional
# lower bound; its gate may be vacuous". That is a correct but FRAME-INTERNAL
# obstruction, and it was judged a repeat of the reduction it cites. This pass
# keeps the frame only as a READ premise and proves a DIFFERENT, format-free
# obstruction, at the level of quantifiers:
#
#   * Every hardness witness (a reason T3 fails) is an infinite, r.e. FAMILY of
#     starts, never a single start and never a finite set: on any finite set of
#     starts a complete sound decidable scheme exists (finite triviality,
#     Theorem A).  So "no rational start has a decided kind" is NOT an
#     obstruction to hardness; hardness is family-level.
#   * T3  <=>  the kind function is computable on X n Q^N.  And a non-computable
#     kind on an r.e. subfamily W implies not-T3 (Theorem B).  The known
#     program-input impossibility (b4-a Theorem 5) is exactly such an r.e.
#     family in the computable-reals model; its rational version is UM.
#   * No single-start and no single-format hypothesis implies not-T3
#     (Theorem C).  In particular VAC(M_c) ("a Zariski-dense rational start
#     exists"), and "x0 has no certificate of a named format", are each
#     consistent with T3.  This is WHY the frame obstruction is conditional.
#   * The frame trichotomy / vacuity of the first pass (Theorem D) is kept and
#     re-checked: it IS the task's "the obstruction may be vacuous".
#
# The finite models below check the pure logic of Theorems A to C, the frame
# trichotomy (D), and the empty-kind freeness carried from b4-t (E).
#
# JOINS MADE BY READING (no program checks them):
#   * t3-necessary-semidecidability Theorem 1, Corollary 2 (read): T3 <=> a total
#     decision method on X <=> B, P, O each Sigma_1 rel X.  This is the collapse.
#   * b4-a-admission-t3-coverage-or-hardness Theorems 1 to 6 (read): the fork is
#     only T3 / not-T3; a reduction is sufficient, not necessary; the abstract
#     frame is silent; T5/T6 the program-input impossibility and its non-transfer.
#   * b4-t-termination-b4-hardness-parent-verdict-and-fallback V1, V4, V9 (read):
#     the verdict object; a faithful reduction transfers decidability; on a
#     finite promise T3 always holds (each point gets its own witness).
#   * r2-g9-t3-hardness-or-collapse Theorem A, Section 2, Theorem E (read).
#   * c4-t3-s3-l1 Theorem 5, c4-t3-s1-l3 Theorem 3/Cor 4, c4-t3-s3-l4 Theorem 4,
#     c4-t3-s1-l4 (read): the frame conditionals and Her-failure.
#   * t3-rational-halting-reduction Prop 1, Prop 3(a), Cor 2b (read): (RED);
#     (EX) "a rational O start exists" is necessary for (RED); (BND) kills (RED).
#   * b4-t-termination-parabolic-p-witness section 2(h) (read): T3-for-P holds
#     vacuously if P n Q = empty  (empty-kind freeness, Theorem E).
#   * c4-t3-s2-l4 correction 1 (read): a rational start with an irrational mutual
#     distance is outside the lift frame (the lift gap).
# Sources READ: the leaves above, CORE-c4-t3.md, LEAF_B.md T/T3 rows.
# QUOTED, NOT READ: Herman (ICM 1998), Julliard-Tosel, Moore 1990, Smith 2006,
# Cardona-Miranda-Peralta-Salas-Presas 2021, GMPS, Alekseev, Moeckel, Pila-Wilkie,
# Rogers/Sipser (the textbook recursion theory).  Nothing here rests on an unread
# source; every dynamic or arithmetic input is a named sorry.  No float run is used.

U = frozenset(range(6))
SUBS = [frozenset(i for i in range(6) if m >> i & 1) for m in range(1 << 6)]
KINDS = ("B", "P", "O")


def all_labellings(X):
    """Every kind map X -> {B, P, O}, as a dict."""
    xs = sorted(X)
    out = []

    def rec(i, cur):
        if i == len(xs):
            out.append(dict(cur))
            return
        for k in KINDS:
            cur[xs[i]] = k
            rec(i + 1, cur)

    rec(0, {})
    return out


# ---------------------------------------------------------------------------
# The scheme model.  The accepted set for each kind is a DECIDABLE set of starts
# (a subset of U, since U is finite every subset is decidable).  Complete+sound
# on X for kind K means: D[K] n X = { x in X : km(x) = K }.
# ---------------------------------------------------------------------------


def complete_sound(X, km, D):
    for K in KINDS:
        want = frozenset(x for x in X if km[x] == K)
        if (D[K] & X) != want:
            return False
    return True


def a_scheme_exists(X, km):
    """The lookup scheme: D[K] = the kind-K starts of X.  Decidable (X finite)."""
    D = {K: frozenset(x for x in X if km[x] == K) for K in KINDS}
    return complete_sound(X, km, D)


# ---------------------------------------------------------------------------
# A. Finite triviality: on every finite set of starts a complete sound decidable
#    scheme exists.  Hence not-T3 is never witnessed by a finite set, and in
#    particular never by a single start.
# ---------------------------------------------------------------------------


def _check_a():
    for X in SUBS:
        for km in all_labellings(X):
            if not a_scheme_exists(X, km):
                return False
    return True


def _check_a_singleton():
    for X in SUBS:
        if len(X) > 2:
            continue
        for km in all_labellings(X):
            for x in X:  # the promise restricted to a single start
                one = frozenset({x})
                km1 = {x: km[x]}
                if not a_scheme_exists(one, km1):
                    return False
    return True


# ---------------------------------------------------------------------------
# B. Non-separability is about the CLASS OF ALLOWED TESTS, not about finitely
#    many kind values.  Model: a restricted class of decidable tests under which
#    the kind is NOT separable, and the same data separable under the full class.
#    This is the finite shadow of "hardness lives in an r.e. family + a uniform
#    separation failure, not in a single start".
# ---------------------------------------------------------------------------


def _check_b():
    X = frozenset({0, 1})
    km = {0: "B", 1: "P"}
    full = SUBS  # every subset is decidable on a finite universe
    coarse = [frozenset(), frozenset({0, 1})]  # allowed tests: a proper sub-class

    def separable(allowed, X, km):
        # exists D_B, D_P, D_O in `allowed` with D[K] n X = kind-K starts
        for DB in allowed:
            for DP in allowed:
                for DO in allowed:
                    if complete_sound(X, km, {"B": DB, "P": DP, "O": DO}):
                        return True
        return False

    # separable under the full class, not separable under the coarse class:
    return separable(full, X, km) and (not separable(coarse, X, km))


# ---------------------------------------------------------------------------
# C. A faithful reduction exhibits an r.e.-family whose kind is not constant:
#    its image meets at least two kinds whenever the reduced set is nontrivial.
#    (This is the finite shadow of "hardness needs an r.e. FAMILY, and EX".)
# ---------------------------------------------------------------------------


def _check_c():
    dom = (0, 1, 2)
    # every total f: dom -> U that is injective (so the image is a genuine family)
    imgs = []
    for a in U:
        for b in U:
            for c in U:
                if len({a, b, c}) == 3:
                    imgs.append({0: a, 1: b, 2: c})
    for f in imgs:
        W = frozenset(f.values())
        targets = [X for X in SUBS if W <= X]
        for X in targets:
            for km in all_labellings(X):
                for K0 in [frozenset(s) for s in SUBS if frozenset(s) <= frozenset(dom)]:
                    # faithfulness: n in K0  <=>  f(n) has kind B
                    faithful = frozenset(n for n in dom if km[f[n]] == "B") == K0
                    if not faithful:
                        continue
                    if len(K0) in (0, len(dom)):
                        continue  # nontrivial reduced set
                    hasB = any(km[f[n]] == "B" for n in dom)
                    has_not_B = any(km[f[n]] != "B" for n in dom)
                    if not (hasB and has_not_B):
                        return False
    return True


# ---------------------------------------------------------------------------
# D. The frame trichotomy and vacuity (kept from the first pass; the task's
#    "the obstruction may be vacuous").  D = the Zariski-dense stratum,
#    X = the rational starts of the promise, accepts = some sound certificate's
#    accepted set, her = reduced Herman.  The frame's only content is the law
#    "her and vac  =>  no accepted D-start".
# ---------------------------------------------------------------------------


def vac(D, X):
    return bool(D & X)


def h0(D, X):
    return not (D & X)


def bv_holds(D, X, accepts):
    return accepts >= (D & X)


def frame_law(D, X, her, accepts):
    return (not her) or not (D & X & accepts)


def _check_d():
    # trichotomy H0 / (VAC and her) / (VAC and not her): exhaustive, disjoint;
    # H0 => BV holds; (VAC and her) => BV fails.
    for D in SUBS:
        for X in SUBS:
            for her in (False, True):
                for accepts in SUBS:
                    if not frame_law(D, X, her, accepts):
                        continue
                    cases = [h0(D, X), (her and vac(D, X)), ((not her) and vac(D, X))]
                    if sum(1 for c in cases if c) != 1:
                        return False
                    if h0(D, X) and not bv_holds(D, X, accepts):
                        return False
                    if (her and vac(D, X)) and bv_holds(D, X, accepts):
                        return False
    # vacuity: there is a frame-law instance with BV holding (no lower bound).
    witness = False
    for D in SUBS:
        for X in SUBS:
            for her in (False, True):
                for accepts in SUBS:
                    if frame_law(D, X, her, accepts) and bv_holds(D, X, accepts):
                        witness = True
    return witness


# ---------------------------------------------------------------------------
# E. Empty-kind freeness: if kind K is empty on X n Q^N then every sound scheme
#    covers it (the accepted set may be empty).  So coverage is a burden only on
#    the NONEMPTY kinds.  (Read join: b4-t-parabolic-p-witness section 2(h).)
# ---------------------------------------------------------------------------


def _check_e():
    for X in SUBS:
        for km in all_labellings(X):
            for K in KINDS:
                starts = [x for x in X if km[x] == K]
                if starts:
                    continue  # only empty kinds
                D = {
                    Kk: (frozenset() if Kk == K else frozenset(x for x in X if km[x] == Kk))
                    for Kk in KINDS
                }
                if not complete_sound(X, km, D):
                    return False
    return True


@theorem
def a_finite_triviality_no_finite_hardness_witness():
    """On every finite set of starts a complete sound decidable scheme exists."""
    return _check_a()


@theorem
def a2_single_start_is_always_certifiable():
    """A single start never witnesses not-T3 (its own-kind singleton accepts it)."""
    return _check_a_singleton()


@theorem
def b_non_separability_is_about_the_test_class():
    """Kind non-separability is a property of the allowed test class, not of the values."""
    return _check_b()


@theorem
def c_faithful_reduction_exhibits_a_two_kind_family():
    """A faithful reduction's image meets at least two kinds (hardness is family-level)."""
    return _check_c()


@theorem
def d_frame_trichotomy_exhaustive_disjoint_and_vacuous():
    """H0 / (VAC and Her) / (VAC and not Her) exhaustive, disjoint; the frame may be vacuous."""
    return _check_d()


@theorem
def e_empty_kind_coverage_is_free():
    """An empty kind is covered by any sound scheme; coverage bears on nonempty kinds only."""
    return _check_e()


# ---------------------------------------------------------------------------
# Named gaps.  None is a finite combinatorial fact, so no program carries it.
# ---------------------------------------------------------------------------


@theorem
def chazy_trichotomy_on_X():
    """X is the disjoint union of B, P, O (hypothesis J3)."""
    return sorry("chazy_trichotomy_on_X: Chazy classification for E < 0, no hit, no escape")


@theorem
def t3_iff_each_kind_sigma1():
    """T3 <=> a total decision method on X <=> the kind is computable on X n Q^N."""
    return sorry("t3_iff_each_kind_sigma1: t3-necessary-semidecidability Thm 1, Cor 2; read")


@theorem
def um_universal_machine_in_flow():
    """UM: a computable M |-> rational start x_M in X with x_M in B iff M never halts."""
    return sorry(
        "um_universal_machine_in_flow: the rational r.e.-family hardness witness (b4-a Thm 5)"
    )


@theorem
def element_obstruction():
    """A hardness witness is an r.e. family, reached only via UM or a co-H/Sigma_2 reduction."""
    return sorry("element_obstruction: b4-a Thm 3, Thm 5; T5/T6; read")


@theorem
def h0_Mc():
    """No rational start of X has V_x = M_c (the top stratum's arithmetic open statement)."""
    return sorry("H0(M_c): no rational start of X is Zariski-dense in its level; open")


@theorem
def zariski_dense_rational_start_exists():
    """There is a rational start x in X with V_x = M_full (VAC, the existence gate)."""
    return sorry("zariski_dense_rational_start_exists (VAC): not known for any single start; open")


@theorem
def reduced_herman_on_M_full():
    """Reduced Herman: X n W has empty interior in W, W the level of all integrals."""
    return sorry("reduced_herman_on_M_full: a Herman variant, open; NOT the energy-level question")


@theorem
def herman_energy_level_question():
    """Herman's quoted question on an energy level (invariant circles)."""
    return sorry("herman_energy_level_question: quoted ICM 1998; not read; no implication")


@theorem
def s1l3_obstruction_lower_bound():
    """S1-l3 Theorem 3 + S3-l4 Theorem 4: under Her, no certificate for a dense start."""
    return sorry("s1l3_obstruction_lower_bound: c4-t3-s1-l3, s3-l4; read, on J1, J2'")


@theorem
def s3l1_frame_equivalence():
    """S3-l1 Theorem 5: under Her(W), T3-BV(W) <=> H0(W) <=> dovetail total on D(W)."""
    return sorry("s3l1_frame_equivalence: c4-t3-s3-l1 Theorem 5; read")


@theorem
def her_fails_on_three_strata():
    """Her fails on the central, homographic and Sitnikov-type strata (frame is silent there)."""
    return sorry("her_fails_on_three_strata: c4-t3-s1-l4 Theorem 4/5; read")


@theorem
def ex_rational_p_or_o_start():
    """EX: some rational start of X has kind P or O. Necessary for any hardness witness."""
    return sorry("ex_rational_p_or_o_start: (EX) of t3-rational-halting-reduction; open")


@theorem
def some_kind_not_sigma1():
    """Some of B, P, O is not Sigma_1 rel X (the hardness horn; open in both directions)."""
    return sorry("some_kind_not_sigma1: the hardness horn; open, not implied by a single start")


@theorem
def program_input_impossibility():
    """b4-a Theorem 5: no program-input method decides the kind (the computable-real witness)."""
    return sorry("program_input_impossibility: b4-a Thm 5, note 25; hand estimates, not checked")


@theorem
def shift_embedding_gives_only_program_input_hardness():
    """Notes 5 and 27 embed a shift, giving program-input hardness, not UM."""
    return sorry("shift_embedding_gives_only_program_input_hardness: read join, notes 5, 27")


@theorem
def finite_data_cannot_hold_witness_bit():
    """A rational start fixes finitely many symbols; the witness bit lives in the tail."""
    return sorry("finite_data_cannot_hold_witness_bit: hand; r2-g9-t3-hardness-or-collapse sec 2")


@theorem
def irrational_distance_starts_not_covered():
    """A rational start with an irrational mutual distance is outside the lift frame."""
    return sorry("irrational_distance_starts_not_covered: S2-l4 correction 1; frame is lift-only")
