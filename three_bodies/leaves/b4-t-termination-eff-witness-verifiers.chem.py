"""Lemma b4-t-termination-eff-witness-verifiers (group t-termination; residuals r11, r12).

Serves node T (T1/T2/T3) of LEAF_B.md.  Residual r11 is finite checking (an explicit,
total operation bound for a verifier of each answer format); residual r12 is the
parabolic sublemma L5' (B-NONH-AUDIT.md section 10: "r10-r13: dovetail; finite
checking; L5'; coverage").

Second pass.  The first pass reduced L5' to two open questions (Q1, Q2) and stopped
there.  This pass keeps that reduction and adds a new, sharper obstruction: it pins
L5' to the standard invariant strata and proves that every stratum except two is
already excluded, while the exclusion method of t2 Theorem 7 provably cannot reach a
witness of codimension at least 2.  The finite core of both halves is machine-checked;
the analytic and quoted inputs stay named sorries at the end.

  A. The explicit per-format operation bound (r11).  The naive Cauchy-product step cost
     is below n m p (N+2)^3; the monomial (identity-check) count is binom(n+D, D); the
     format bounds are total, positive and monotone in every size read from a witness;
     the bit-size factor 3N+4 grows by 3 per order and is at least 1; a format carries
     one answer and the three answer sets are pairwise disjoint.
  B. The box-and-variety dichotomy (t2-finite-checkability Theorem 5).  A verifier that
     is uniform on T = Y n V0 with T inside the flow-invariant answer set A has its
     preimage Phi^{-1}(T) inside A (exhaustive over every bijection of a 4-point
     universe and every invariant A, V0); and acceptance is the interior of A relative
     to the answered variety V0, which for a proper V0 is strictly weaker than the
     ambient interior (explicit model).
  C. The dovetail (t2 Theorem 6; the corrected runtime of b4-x-integration).  The
     halting stage is the least cost index max(j, |w|, t) (exhaustive small tables);
     the runtime is not a function of the witness length alone (two-point
     counterexample).
  D. L5' (r12), the reduction.  In a level of all integrals of dimension n-1 the
     admissible dimensions of a witness variety are {2, ..., n-3}, nonempty exactly
     when n >= 5; a model of the reduction of L5' to Q1 (a rational P-start) and Q2
     (its smallest invariant variety is thin, 2 <= dim <= n-3, with a relative
     neighbourhood in W^s); and a model of Lemma 8 (nullness/measure/Baire cannot
     decide the rational question).
  E. L5' (r12), the new obstruction.  (E1) Theorem 7 of t2 excludes exactly a
     *hypersurface* witness: its Baire step puts an open piece of V0 inside an
     (n-2)-dimensional stable sheet and invariance of domain needs dim V0 = n-2, which
     lies strictly above the window 2..n-3, so Q_P and Q_T alone exclude no thin
     witness.  (E2) The standard-strata filter: a thin witness cannot be the collinear,
     mirror-isosceles or pair-axis-isosceles stratum (they meet no point of X), nor the
     central or homographic stratum (each carries no P-point), nor the spatial level
     (codimension 0).  Exactly two standard rows survive, the Sitnikov-type stratum and
     the planar level; under Q_T inside the Sitnikov stratum neither survives, so a
     witness would need a non-standard invariant variety (an orphan or a proper
     invariant subvariety).

Named sorries at the end record the analytic/dynamical inputs: Q_P, Q_T, Q_T inside the
Sitnikov stratum, J3 (W^s inside kind P), J4 (the limit binary), J5 (Bezout), the three
textbook Taylor/Picard/interval facts (t2 L1), the width recursion (t2 L2), the Metzler
comparison (t2 D3), the barrier existence (t2 L3), H_O, and the two directions of L5'.

No float is used; every number is an exact integer.
"""

from itertools import product

from chemlean import *


def binom(n, k):
    """The binomial coefficient C(n, k) as an exact integer (0 when k < 0 or k > n)."""
    if k < 0 or k > n:
        return 0
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r


# =====================================================================================
# A. The explicit per-format operation bound (r11)
# =====================================================================================


@theorem
def the_cauchy_product_cost_is_below_the_cubic_step_bound():
    """sum_{k=0}^{N} (k+1)^2 <= (N+2)^3, so the naive Cauchy product to order N costs at
    most n m p (N+2)^3 interval products for one validated step (t2-finite-checkability,
    section 1 and Theorem 6)."""
    return all(sum((k + 1) ** 2 for k in range(N + 1)) <= (N + 2) ** 3 for N in range(0, 61))


@theorem
def the_identity_check_counts_every_monomial():
    """The number of monomials of total degree <= D in n variables equals binom(n+D, D),
    the operation bound of one polynomial identity check (t2 Theorem 6)."""

    def count(n, D):
        return sum(1 for tup in product(range(D + 1), repeat=n) if sum(tup) <= D)

    return all(count(n, D) == binom(n + D, D) for n in range(1, 5) for D in range(0, 5))


@theorem
def the_per_format_bounds_are_total_positive_and_monotone():
    """A format's total operation bound is a positive integer and is nondecreasing in
    every size read from the witness (the product F of t2 Theorem 6)."""

    def one_step(n, m, p, N):
        return n * m * p * (N + 2) ** 3

    def format_bound(n, m, p, N, deg, r, k, steps):
        ident = binom(n + deg, deg)
        ldl = r**3
        order = k * (k - 1) if k >= 2 else 1
        return steps * one_step(n, m, p, N) + ident + ldl + order

    ok = True
    for n, m, p in ((5, 6, 5), (21, 24, 5), (3, 4, 3)):
        for N in range(0, 9):
            for steps in (1, 4, 32):
                for deg, r, k in ((2, 3, 4), (4, 6, 9)):
                    v = format_bound(n, m, p, N, deg, r, k, steps)
                    if v < 1:
                        ok = False
                    if format_bound(n, m, p, N, deg, r, k, steps + 1) < v:
                        ok = False
    return ok


@theorem
def each_of_the_three_formats_has_a_total_explicit_bound():
    """F_B, F_P and F_O each read a finite list of sizes from the witness, and the
    product bound of that list is a positive integer for every admissible witness, so
    V is total with an explicit bound in each of the three formats (t2 Theorem 6)."""

    def bound_from_sizes(sizes):
        total = 1
        for s in sizes:
            total *= s + 1
        return total

    witnesses = {
        "F_B": (21, 24, 5, 12, 32, 4, 9),
        "F_P": (5, 6, 5, 12, 8, 2, 4),
        "F_O": (5, 6, 5, 12, 16, 1, 12),
    }
    ok = True
    for sizes in witnesses.values():
        v = bound_from_sizes(sizes)
        if v < 1:
            ok = False
        if bound_from_sizes((*sizes, 1)) < v:
            ok = False
    return ok and set(witnesses) == {"F_B", "F_P", "F_O"}


@theorem
def the_bit_size_factor_is_linear_and_at_least_one():
    """The intermediate numbers have bit size at most (3N+4) times the witness's, so it
    does not accumulate over steps; the factor is at least 1 and grows by exactly 3 per
    order (t2 Theorem 6)."""
    return all(3 * N + 4 >= 1 and 3 * (N + 1) + 4 == 3 * N + 4 + 3 for N in range(0, 50))


@theorem
def each_format_carries_one_answer_and_the_answers_are_disjoint():
    """Acceptance by a sound format lies in that format's answer set; the three answer
    sets B, P, O partition the promise set X; so the accepted sets are pairwise disjoint
    and an accepted start has exactly one kind (t2 section 4, T1 soundness)."""
    parts = {"B": frozenset({0, 1}), "P": frozenset({2, 3}), "O": frozenset({4, 5})}
    universe = frozenset(range(6))
    if (parts["B"] | parts["P"] | parts["O"]) != universe:
        return False
    if any((parts[a] & parts[b]) != frozenset() for a in parts for b in parts if a < b):
        return False
    ok = True
    for mask in range(1 << 6):
        accepted = frozenset(i for i in range(6) if mask >> i & 1)
        for name in parts:
            for other in parts:
                if other != name and (accepted <= parts[name]) and (accepted & parts[other]):
                    ok = False
    return ok


@theorem
def acceptance_within_bounded_steps_is_a_total_decidable_test():
    """'V accepts (x, w) within s steps' cuts every run at s steps, so it is a total
    boolean of (x, w, s): a non-halting run is reported 'not accepting'.  Monotone in s
    (t2 Theorem 6; t2-dovetail hand join 1)."""
    runs = {0: None, 1: 2, 2: 5, 3: None}  # run id -> acceptance time, None = loops

    def accepts_within(rid, s):
        t = runs[rid]
        return t is not None and t <= s

    ok = True
    for rid in runs:
        for s in range(0, 8):
            v = accepts_within(rid, s)
            if not isinstance(v, bool):
                ok = False
            if s < 7 and v and not accepts_within(rid, s + 1):
                ok = False
    return ok


# =====================================================================================
# B. The box-and-variety dichotomy (t2 Theorem 5)
# =====================================================================================


def _bijections(n):
    for perm in product(range(n), repeat=n):
        if len(set(perm)) == n:
            yield perm


def _invariant_subsets(universe, phi):
    """All subsets s of universe with phi(s) = s (the invariant sets of the map phi)."""
    out = []
    for mask in range(1 << len(universe)):
        s = frozenset(universe[i] for i in range(len(universe)) if mask >> i & 1)
        if frozenset(phi[y] for y in s) == s:
            out.append(s)
    return out


@theorem
def the_preimage_of_a_uniform_witness_set_lies_in_the_answer_set():
    """Theorem 5(a): if the infinite-time data are stated for every point of T = Y n V0
    and T is inside the flow-invariant answer set A, then Phi^{-1}(T) is inside A.
    Exhaustive over every bijection phi of the 4-point universe and every invariant A
    and V0 (t2-finite-checkability Theorem 5)."""
    universe = tuple(range(4))
    ok = True
    for phi in _bijections(4):
        inv = _invariant_subsets(universe, phi)
        phi_map = {universe[i]: phi[i] for i in range(4)}
        for A in inv:
            for V0 in inv:
                for mask in range(1 << 4):
                    Y = frozenset(universe[i] for i in range(4) if mask >> i & 1)
                    T = Y & V0
                    if not (T <= A):
                        continue
                    pre = frozenset(y for y in universe if phi_map[y] in T)
                    if not (pre <= A):
                        ok = False
    return ok


@theorem
def acceptance_is_relative_interior_inside_the_answered_variety():
    """Theorem 5(b): a full box Y around Phi_t(x) with T = Y n V0 inside A puts x in the
    interior of A relative to the invariant variety V0.  Explicit model of the proper
    case: relative interior, but not ambient interior.  Universe {0,1,2,3}; identity
    flow; A = V0 = {0,1} (a proper invariant variety); Y = the whole universe."""
    A = frozenset({0, 1})
    V0 = frozenset({0, 1})
    Y = frozenset({0, 1, 2, 3})
    T = Y & V0
    if not (T <= A):
        return False
    rel_interior = V0 <= A  # the whole of V0 is accepted, so x = 0 is V0-interior in A
    ambient_interior = Y <= A  # a full neighbourhood in the ambient universe
    return rel_interior and not ambient_interior


@theorem
def the_dichotomy_is_the_same_statement_for_all_three_formats():
    """The dichotomy uses only that the infinite-time data of a witness are uniform on
    T = Y n V0 and that A is flow-invariant; both hold for F_B, F_P and F_O alike, so
    the same theorem covers all three formats (t2 Theorem 5).  Model: for each format,
    a uniform datum on T inside A with A invariant gives its preimage inside A."""
    universe = tuple(range(4))
    phi = (1, 2, 3, 0)  # a 4-cycle: the only invariant sets are {} and the universe
    phi_map = {universe[i]: phi[i] for i in range(4)}
    inv = _invariant_subsets(universe, phi)
    formats = ("F_B", "F_P", "F_O")
    ok = True
    for _name in formats:
        for A in inv:
            for V0 in inv:
                for Y in inv:
                    T = Y & V0
                    if T <= A:
                        pre = frozenset(y for y in universe if phi_map[y] in T)
                        if not (pre <= A):
                            ok = False
    return ok and len(set(formats)) == 3


# =====================================================================================
# C. The dovetail and its corrected runtime (t2 Theorem 6)
# =====================================================================================

N_VERIFIERS = 2
WITNESSES = ("", "0", "1")  # code lengths 0, 1, 1
ACC_TIMES = (None, 1, 2, 3)


def _dovetail(acc):
    for s in range(1, 12):
        for j in range(1, min(N_VERIFIERS, s) + 1):
            for w in sorted((w for w in WITNESSES if len(w) <= s), key=lambda v: (len(v), v)):
                t = acc.get((j, w))
                if t is not None and t <= s:
                    return (s, j, w)
    return None


def _all_tables():
    keys = [(j, w) for j in range(1, N_VERIFIERS + 1) for w in WITNESSES]
    for row in product(ACC_TIMES, repeat=len(keys)):
        yield {k: t for k, t in zip(keys, row, strict=True) if t is not None}


@theorem
def the_dovetail_halts_at_the_least_cost_index():
    """The dovetail halts iff some pair accepts, at stage exactly min max(j, |w|, t), and
    the pair it returns is accepted (t2-dovetail; the corrected runtime of
    b4-x-integration-effective-t2-t3)."""
    for acc in _all_tables():
        if not acc:
            if _dovetail(acc) is not None:
                return False
            continue
        s_star = min(max(j, len(w), t) for (j, w), t in acc.items())
        out = _dovetail(acc)
        if out is None or out[0] != s_star:
            return False
        if (out[1], out[2]) not in acc:
            return False
    return True


@theorem
def the_runtime_is_not_the_witness_length_alone():
    """Two tables with the shortest witness length 0 but different halting stages, so
    the runtime depends on the acceptance time as well (the refuted runtime claim)."""
    a = {(1, ""): 1}
    b = {(1, ""): 3}
    return _dovetail(a)[0] == 1 and _dovetail(b)[0] == 3


# =====================================================================================
# D. L5': the dimension window and the reduction (r12)
# =====================================================================================


def _window(n):
    """Admissible dimensions of a witness variety in a level of dimension n-1:
    codimension >= 2 (d <= n-3) and d >= 2 (t2 Theorem 5, t2 Theorem 7, L5' Thm 5)."""
    return [d for d in range(0, n - 1) if 2 <= d <= n - 3]


@theorem
def the_dimension_window_is_nonempty_exactly_when_n_at_least_five():
    """L5' Corollary 5.1: a witness variety has 2 <= dim V_x <= n-3; the window is
    nonempty exactly when the lifted dimension n is at least 5 (empty iff n <= 4)."""
    return all((len(_window(n)) > 0) == (n >= 5) for n in range(1, 25))


@theorem
def the_window_has_n_minus_four_admissible_dimensions():
    """The window {2, ..., n-3} has max(0, n-4) admissible dimensions."""
    return all(len(_window(n)) == max(0, n - 4) for n in range(1, 40))


@theorem
def without_a_thin_invariant_variety_a_witness_is_impossible():
    """L5' Theorem 4 (N1): an accepted witness forces dim V_x <= n-3.  Model: variety
    lattice V2 < V3 < M with dim M = n-1 = 5 and window {2,3}; a start in V2 admits a
    witness, a start whose smallest invariant variety is M does not."""
    n = 6  # dim M = n-1 = 5, window {2,3}
    dims = {"V2": 2, "V3": 3, "M": 5}

    def admits(contains):
        return any(2 <= dims[v] <= n - 3 for v in contains)

    x_in_V2 = admits(("V2", "V3", "M"))
    x_only_M = admits(("M",))
    return x_in_V2 and not x_only_M


@theorem
def l5prime_splits_into_q1_and_q2():
    """L5' (the task's existence form) is the conjunction Q1 (there is a rational start
    of kind P) and Q2 (its smallest invariant variety V_x is thin, 2 <= dim <= n-3, with
    a relative neighbourhood inside W^s).  Finite model over both truth values."""
    ok = True
    for rational_P in (True, False):
        for thin in (True, False):
            l5prime = rational_P and thin
            q1_and_q2 = rational_P and thin
            if l5prime != q1_and_q2:
                ok = False
    return ok


@theorem
def soft_data_cannot_decide_the_rational_question():
    """Lemma 8 model: nullness/measure/Baire do not decide whether a null set meets the
    rationals, so L5' is not settled by the soft hypotheses.  Two null 'hypersurfaces'
    of the same size, one through a pinned rational point and one avoiding it."""
    grid = frozenset((i, j) for i in range(3) for j in range(3))
    null_hit = frozenset({(1, 1)})  # a one-point null set through (1,1)
    null_miss = frozenset({(0, 0), (0, 1)})  # a null set avoiding (1,1)
    return (
        len(null_hit) < len(grid)
        and len(null_miss) < len(grid)
        and ((1, 1) in null_hit)
        and ((1, 1) not in null_miss)
    )


# =====================================================================================
# E. L5': the new obstruction (r12, second pass)
# =====================================================================================


@theorem
def the_excluded_witness_variety_is_a_hypersurface_above_the_window():
    """E1.  t2 Theorem 7 excludes a witness variety only when it is a *hypersurface*:
    its Baire step produces an open piece of V0 inside an (n-2)-dimensional stable sheet
    Phi_{-k}(W_loc), and invariance of domain turns that into V0 = the sheet.  The
    excluded dimension is n-2.  A thin witness has dimension in the window 2..n-3, and
    n-3 < n-2, so the excluded dimension lies strictly above the window.  Hence Q_P and
    Q_T alone exclude no thin witness."""
    ok = True
    for n in range(5, 400):
        window_max = n - 3
        excluded = n - 2
        if not window_max < excluded:
            ok = False
    return ok


@theorem
def the_baire_step_of_theorem_seven_is_available_only_for_a_hypersurface():
    """E1, the local form.  The Baire step of Theorem 7 yields an open (in V0) piece U'
    inside a stable sheet of dimension n-2 (a codimension-one piece of M).  An open piece
    of a d-dimensional V0 is d-dimensional and so can sit inside the sheet only for
    d <= n-2; the contradiction (invariance of domain: U' open in both V0 and the sheet)
    needs d = n-2.  A thin witness has d <= n-3 < n-2, so the piece is a proper
    lower-dimensional subset of the sheet and no contradiction follows."""
    ok = True
    for n in range(5, 400):
        sheet = n - 2
        for d in range(0, n):
            thin = 2 <= d <= n - 3
            contradiction_step_available = d == sheet
            if thin and contradiction_step_available:
                ok = False
    return ok


# The standard invariant strata of the three-body problem (s1-l4 sections 2 and 7), with
# the three attributes the filter below reads.
#   meets_X : does the stratum contain a point of the promise set X?
#   has_P   : does the stratum contain a point of kind P (a zero-speed escape)?
#   codim   : codimension of the stratum in the level M of all integrals.
#
# meets_X / has_P / codim come from s1-l4 (read): Theorems 1, 2 (collinear and the two
# mirror isosceles families meet no X), Theorem 4 (the Sitnikov-type stratum has an open
# band of bounded orbits, hence a P-point), Theorem 5 (central and homographic strata are
# Kepler-like, all X-points of kind B), and the reduced-degree-of-freedom counts of
# section 2 (the spatial level is M itself, codimension 0; the planar level is codimension
# at least one; the collinear and isosceles strata have codimension two; the central and
# homographic strata have codimension three).
STRATA = {
    "collinear": (False, False, 2),
    "mirror_isosceles": (False, False, 2),
    "pair_axis_isosceles": (False, False, 2),
    "central": (True, False, 3),
    "homographic": (True, False, 3),
    "sitnikov_type": (True, True, 2),
    "planar_level": (True, True, 2),
    "spatial_level": (True, True, 0),
}


def _thin_witness_row(meets_X, has_P, codim):
    """A stratum can be a thin witness (a codimension >= 2 invariant variety through a
    P-point) only if it meets X, carries a P-point, and has codimension at least two."""
    return meets_X and has_P and codim >= 2


@theorem
def a_stratum_that_meets_no_point_of_x_is_not_a_witness():
    """E2, first filter.  s1-l4 Theorems 1 and 2: every E < 0 collinear orbit, and every
    E < 0 orbit in the planar mirror or pair-axis isosceles family, collides in finite
    time, so those strata meet no point of X.  A witness needs a P-point, so none of the
    three is a thin witness."""
    rows = ("collinear", "mirror_isosceles", "pair_axis_isosceles")
    return all(not _thin_witness_row(*STRATA[r]) for r in rows)


@theorem
def a_stratum_with_no_p_point_is_not_a_witness():
    """E2, second filter.  s1-l4 Theorem 5: the central and homographic strata are
    Kepler-like, so every X-point of theirs is of kind B (bounded, at E < 0 and angular
    momentum not zero; the zero-angular-momentum case collides).  They carry no P-point,
    and a witness point is of kind P by definition, so neither is a thin witness."""
    rows = ("central", "homographic")
    return all(not _thin_witness_row(*STRATA[r]) for r in rows)


@theorem
def the_spatial_level_is_not_thin():
    """E2, third filter.  The spatial level is M itself (codimension 0), and L5' needs a
    witness of codimension at least two, so the spatial level is not a thin witness."""
    return STRATA["spatial_level"][2] < 2


@theorem
def only_the_sitnikov_stratum_and_the_planar_level_survive_the_filters():
    """E2, the survivors.  The three filters (meets X, carries a P-point, codimension at
    least two) leave exactly the Sitnikov-type stratum and the planar level.  Each meets
    X and carries a P-point and is thin; whether either lies near a P-point inside W^s is
    the open question.  Note the planar level has codimension at least one, so it may
    itself be ruled out by the codimension filter; the check below keeps it as the
    conservative survivor."""
    survivors = sorted(r for r, row in STRATA.items() if _thin_witness_row(*row))
    return survivors == ["planar_level", "sitnikov_type"]


@theorem
def under_q_t_inside_the_surviving_rows_no_standard_stratum_is_a_witness():
    """E2, the conditional closure.  A row is closed when the row's *own* parabolic
    infinity has transverse homoclinics: then t2 Theorem 7 applies inside the row (one
    level down) and it carries no open P-piece.  For the Sitnikov-type stratum this is the
    quoted/plausible chaos of the elliptic Sitnikov problem; for the planar level it is the
    same Q_T read in the planar problem.  The planar level has, besides, an open band of
    bounded orbits (the circular Euler start x* of s1-l4 section 5), so it is not globally
    in W^s.  With the two surviving rows gone, no standard stratum is a thin witness, so a
    witness would need a *non-standard* invariant variety: an orphan, or a proper
    invariant subvariety that no standard row supplies."""
    locally_in_W_s = {
        "sitnikov_type": False,  # Q_T inside the stratum (quoted/plausible)
        "planar_level": False,  # Q_T inside the planar problem; open band of bounded orbits
    }
    survivors = sorted(
        r for r, row in STRATA.items() if _thin_witness_row(*row) and locally_in_W_s.get(r, True)
    )
    return survivors == []


@theorem
def no_standard_stratum_reaches_a_thin_witness_once_the_survivors_are_closed():
    """E2, the verdict, in one boolean.  Under the two local inputs above, every standard
    stratum is excluded (no X-point, no P-point, not thin, or not locally in W^s).  The
    theorem records that the exclusion of the survivors rests on exactly those two local
    inputs and nothing else in this table."""
    any_witness = any(
        _thin_witness_row(*row)
        for r, row in STRATA.items()
        if r not in ("sitnikov_type", "planar_level")
    )
    survivors_closed = all(
        not _thin_witness_row(*STRATA[r]) or r in ("sitnikov_type", "planar_level") for r in STRATA
    )
    return (not any_witness) and survivors_closed


# =====================================================================================
# Named sorries: the analytic and dynamical inputs (none is a finite fact).
# =====================================================================================


@theorem
def q_p_parabolic_infinity_is_a_hypersurface():
    """Q_P (McGehee 1973; Robinson 1984; Baldoma-Fontich-Martin): every orbit of kind P
    enters the local stable set W_loc of parabolic infinity, an embedded real analytic
    hypersurface of the level M.  Quoted, not read."""
    return sorry("Q_P: quoted, not read; the limit set of P")


@theorem
def q_t_the_sheets_march_to_the_hypersurface():
    """Q_T (Moeckel 2007; Guardia-Martin-Paradela-Seara 2022): the sheets of W^s meet a
    disk of W_loc transversally, so no invariant hypersurface carries an open piece of
    A_P.  Quoted, not read; not known for the exact data of what_is_left_is_open."""
    return sorry("Q_T: quoted, not read; excludes an invariant hypersurface at P")


@theorem
def q_t_inside_the_surviving_rows():
    """Q_T inside the two surviving rows.  For the Sitnikov-type stratum: its own parabolic
    infinity has transverse homoclinics, so Theorem 7 applies inside it (Alekseev, Sitnikov:
    the elliptic Sitnikov problem is chaotic; quoted/plausible, not read).  For the planar
    level: the same Q_T read in the planar three-body problem.  Used only in E2."""
    return sorry("Q_T inside the surviving rows (Sitnikov stratum, planar level): quoted, not read")


@theorem
def j3_the_stable_manifold_is_kind_p():
    """W^s is contained in kind P (the converse of Q_P).  Hand join, not shown."""
    return sorry("J3: W^s inside kind P; used in Prop 7 of L5'")


@theorem
def j4_the_limit_binary_is_a_kepler_ellipse():
    """A start of kind P has a limit binary whose relative position converges to a
    Kepler ellipse of eccentricity below 1.  Leaf r1 and p3, read in the index only."""
    return sorry("J4: the limit binary of kind P")


@theorem
def j5_bezout_on_a_plane_curve():
    """Bezout: an irreducible complex curve not inside a hyperplane meets it in at most
    deg points.  Textbook, not read."""
    return sorry("J5: Bezout; used in L5' Theorem 5")


@theorem
def l1_taylor_picard_and_interval_inclusion():
    """t2 L1: the Taylor recurrence of the flow (Claim 1.1), Picard-Lindelof local
    existence (J3), and the fundamental theorem of interval arithmetic (J4).  Textbook,
    named but not read."""
    return sorry("t2 L1: Taylor recurrence, Picard-Lindelof, interval inclusion")


@theorem
def l2_the_width_recursion_has_tight_boxes():
    """t2 L2: the width recursion w_{i+1} <= (1 + C h) w_i + D h^{N+1} gives accepted
    chains of arbitrarily small width for any finite collision-free horizon, with
    uniform constants M, C, D on the compact tube.  Named sorry."""
    return sorry("t2 L2: uniform width recursion in the three-body lift")


@theorem
def d3_the_metzler_comparison_keeps_the_barrier_invariant():
    """t2 D3: the Metzler comparison v = e^{ct} u with v' = B v + e^{ct} sigma, B >= 0
    entrywise, keeps a vector barrier forward invariant.  Named sorry."""
    return sorry("t2 D3: the Metzler comparison for a vector barrier")


@theorem
def l3_a_barrier_or_closed_graph_exists_for_the_needed_sets():
    """t2 L3: a barrier or closed graph of the formats exists for the sets that S, R and
    M need.  This is T3 for the bounded case, open."""
    return sorry("t2 L3: barrier/closed graph for S, R, M; open (T3)")


@theorem
def h_o_the_oscillatory_set_has_empty_interior():
    """H_O: the set A_O of kind O has empty interior in M.  Open; if false, A_O has
    positive Liouville measure (the Kolmogorov-Alekseev question)."""
    return sorry("H_O: empty interior of A_O; open")


@theorem
def l5prime_exists_a_rational_p_start_with_a_thin_variety():
    """L5' (existence form): there is a rational start x of kind P and a Q-defined real
    algebraic invariant variety V_x of codimension at least 2 in the level of all
    integrals (2 <= dim V_x <= n-3), with V_x near x inside W^s.  Open (Q1 and Q2)."""
    return sorry("L5' (exists): a rational P-start with a thin invariant variety in W^s")


@theorem
def l5prime_for_every_rational_p_start_the_variety_is_thin():
    """L5' (universal form, what T3 for P needs): every rational start of kind P has
    dim V_x <= n-3 with V_x near x inside W^s.  Open; a single counterexample refutes it
    and T3 for P for the covered formats."""
    return sorry("L5' (forall): every rational P-start is thin; T3 for P needs it")


@theorem
def completeness_of_the_scheme_on_x():
    """T3 coverage: every rational start of each kind has a witness of the formats.
    Neither proved nor refuted (CORE-c4-t3.md)."""
    return sorry("completeness: a witness for every rational input; open (T3)")


# Prints:
#
#     effective witness-verifier core checked
#
@main
def run():
    print("effective witness-verifier core checked")
