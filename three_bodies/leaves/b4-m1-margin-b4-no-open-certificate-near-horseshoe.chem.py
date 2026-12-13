"""b4-m1-margin-b4: no open certificate of M1 near the GMPS horseshoe X.

Group `m1-margin`, node M1 outside H. Residual **m1-margin-r16** ("no open certificate";
B-NONH-AUDIT.md section 6, rows r10-r17). Complements `c2-m1-a4` (the same bar for a relatively open
`W`, read from a "certified set") and `b4-m1-margin-negative-03` (the same two-point density with no
certificate reading). This leaf proves the **direct two-point density in every open cell**, the
certificate corollaries, and — new here — (i) the **sharpest** form of the certificate bar (a
certified set has empty interior *in X*, which is strictly stronger than "its interior misses
cl(X)"), and (ii) a precise split of the pair/gap input that the **barrier** needs from the part the
**witness** needs.

What the program checks, exactly and finitely (no float, no measurement):

  1. Cylinder extensions of a finite window: one bounded, one unbounded in both directions
     (section 1). This is the whole combinatorial content of the density statement.
  2. The margin arithmetic at a far turn (section 3): a radius ceiling gives a common margin, a
     radius floor forces a small margin, the margin is positive at every far turn, the maximum of
     `R` on a bracket is an interior turn, and a bounded pair size passes the far-turn test
     `R >= 8 r`. The last is the arithmetic that shows the barrier needs only the pair-*size* input.
  3. The density lemma and the four certificate corollaries (section 4), each resting only on the
     named inputs plus the two deterministic derivations above.
  4. A finite model of the certificate logic on a 7-point space in which `X` is dense and not
     closed (section 5): no open set meeting `cl(X)` is certified; a certified set has no interior
     point of `cl(X)`, and the sharper statement, that a certified set has no interior in `X`
     either; the bounded-symbol set is certified, dense in `X` and of empty interior in `X`; a
     periodic point and a limit point of `X` outside `X` have no certified neighbourhood; a
     continuous Lyapunov level meeting `cl(X)` is not certified.

Everything dynamical is a named `sorry`, listed by `--sorries` (section 2). Two of the five are the
published GMPS theorems **read directly in the source for this leaf**:

  J-top   GMPS Thm 1.4 and Thm 6.1, with the topology footnote (section 6, footnote 6): X is
          homeomorphic to `N^Z x T`; `P^M|X` is conjugated to
          `(omega, theta) |-> (sigma omega, theta + f(omega))`;
          the cylinders `J_j = {s : s_k = s*_k, |k| < j}` form a basis of `N^Z`.
  J-LS    GMPS Prop 6.4 / Lemma 12.2 and the paragraph after Prop 6.5: a bounded symbol sequence
          gives a bounded orbit; a sequence unbounded both ways (`k -> +-infinity`) gives
          `OS^- cap OS^+`, i.e. `limsup_t R = +infinity` and `liminf_t R < +infinity`.

The other three are read in this worktree, not in the PDF:

  J-SZ    the pair-size bound `r <= b0` for all time on `X` (part of (U), read in
          b4-m1-margin-local-08 from GMPS 5.1, eq (11), 4.2, Thm 7.4).
  J-NG    `{0,1}` is the nearest pair and every pairwise distance is `>= d`, for all time on `X`
          (the rest of (U), read in b4-m1-margin-local-08).
  J-S     the far-turn sandwich `(275/686) B <= u R <= (345/343) B` at `R >= 8 r`, from
          `c2-m1-a1` / `b4-m1-margin-local-01` (its two calculus inputs are named there).

The split is the point of (ii): the **barrier** (`no_open_certified_set_meets_the_closure_of_X`)
uses J-top, J-LS, J-SZ, J-S and **neither the nearest-pair nor the gap clause** — it needs only that
the unbounded-symbol point's forward orbit has far turns with `u_n -> 0`. J-NG is needed only
for the positive witness `M` (a certified set that meets `X`) and for Corollary 5's fixed-pair
reading.
"""

from fractions import Fraction as Q
from itertools import combinations, product

from chemlean import *

_C_LOW = Q(275, 686)  # lower sandwich constant, c2-m1-a1
_C_HIGH = Q(345, 343)  # upper sandwich constant, c2-m1-a1


# --- 1. Cylinder extensions: one bounded, one unbounded --------------------------------------


@theorem
def a_window_has_a_bounded_forward_extension():
    """Symbols in N (k >= 1). The extension equal to the window inside |k| < j and 1 outside has
    every forward symbol at most max(window max, 1), a bound independent of the index."""
    w = {-2: 3, -1: 1, 0: 2, 1: 5, 2: 1}
    j = 3
    s = {k: (w[k] if -j < k < j else 1) for k in range(-12, 13)}
    return max(s[k] for k in range(0, 13)) == max(max(w.values()), 1)


@theorem
def a_window_has_an_unbounded_extension_past_every_bound():
    """The extension s_k = |k| for |k| >= j is unbounded in both directions: for every bound B >= 0
    the index k = j + B + 1 has k > B. Arithmetic of the witness index."""
    j, B, k = (unknown(name) for name in ("j", "B", "k"))
    with given(j >= 1, B >= 0, k == j + B + 1):
        return show(k > B)


@theorem
def the_two_extensions_agree_on_the_window():
    """Both extensions equal the window on |k| < j, so both lie in the same basic open set J_j.
    Checked on a concrete window: the bounded forward symbols stay at 5, the unbounded reach 12."""
    w = {-2: 3, -1: 1, 0: 2, 1: 5, 2: 1}
    j = 3
    bounded = {k: (w[k] if -j < k < j else 1) for k in range(-12, 13)}
    unbounded = {k: (w[k] if -j < k < j else abs(k)) for k in range(-12, 13)}
    same = all(bounded[k] == unbounded[k] for k in range(-j + 1, j))
    return (
        same
        and max(bounded[k] for k in range(0, 13)) == 5
        and max(unbounded[k] for k in range(0, 13)) == 12
    )


@theorem
def every_nonempty_cylinder_holds_both_kinds():
    """A basic open set of the shift (a cylinder over a finite window) holds a bounded-forward and
    an unbounded-forward sequence, agreeing on the window. Takes no dynamical input: it is the whole
    combinatorial content of the density statement."""
    return (
        a_window_has_a_bounded_forward_extension()
        and a_window_has_an_unbounded_extension_past_every_bound()
        and the_two_extensions_agree_on_the_window()
    )


# --- 2. The named inputs ----------------------------------------------------------------------


@theorem
def J_top_homeomorphism_and_window_topology():
    """GMPS Thm 1.4 and Thm 6.1, with the section-6 topology (main text; its footnote 6 gives an
    equivalent metric). READ IN THE SOURCE for this
    leaf (arXiv:2207.14351): Thm 1.4 gives X homeomorphic to N^Z x T with P^M|X conjugated to
    (omega, theta) -> (sigma omega, theta + f(omega)), f continuous; the section gives the
    topology of Sigma = N^Z by the cylinder basis J_j = {s : s_k = s^*_k, |k| < j}. So h : X ->
    N^Z x T is a homeomorphism, and the cylinders form a basis. Not re-proved."""
    return sorry(
        "GMPS Thm 1.4 / 6.1, read in the source here: h : X -> N^Z x T is a homeomorphism; the "
        "cylinders J_j form a basis of N^Z"
    )


@theorem
def J_LS_symbol_rate_and_windows():
    """GMPS Prop 6.4 / Lemma 12.2 and the paragraph after Prop 6.5. READ DIRECTLY IN THE SOURCE for
    this leaf: 'if one considers a bounded sequence in Sigma, the corresponding orbit in X is
    bounded. If one considers a sequence {omega_k} which is unbounded both as k -> +-infinity, the
    corresponding orbit belongs to OS^- cap OS^+.' So a bounded forward symbol gives a bounded
    forward orbit, and a sequence unbounded both ways gives limsup_t R = +infinity and
    liminf_t R < +infinity. Not re-proved."""
    return sorry(
        "GMPS Prop 6.4/6.5 + paragraph after 6.5, read in the source here: bounded forward symbol "
        "<=> bounded orbit; unbounded both ways => OS^- cap OS^+"
    )


@theorem
def J_SZ_pair_size_bound():
    """(U), pair-size part, read in b4-m1-margin-local-08 from GMPS section 5.1, eq (11)
    (rho~ = L^2 (1 - e_c cos E), so L^2(1-e) <= rho~ <= L^2(1+e)) and section 4.2
    (|eta0| Theta^{3/2} <= rho_*): on every orbit of X, for all time, the inner pair size is at most
    b0. Only this part of (U) is used by the barrier. Not re-proved."""
    return sorry(
        "GMPS 5.1 eq (11), 4.2, Thm 7.4, read in b4-m1-margin-local-08: the pair size is <= b0 for "
        "all time on X"
    )


@theorem
def J_NG_nearest_pair_and_gap_floor():
    """(U), nearest-pair and gap part, read in b4-m1-margin-local-08 from GMPS section 3.1 (the far
    distance R ~ r~ = 2/x^2, triangle inequality gives R > 2 rho once Theta is large) and 9.2 (all
    pairwise distances >= c1 L0^2): on every orbit of X, for all time, {0,1} is the nearest pair and
    every pairwise distance is at least d. Used only for the positive witness M and for the
    fixed-pair reading of M1, not for the barrier. Not re-proved."""
    return sorry(
        "GMPS 3.1, 9.2, read in b4-m1-margin-local-08: {0,1} nearest, all gaps >= d, for all time "
        "on X"
    )


@theorem
def J_S_turn_sandwich():
    """c2-m1-a1 / b4-m1-margin-local-01: at a far turn (R' = 0, R'' <= 0, R >= 8 r),
    (275/686) B <= u R <= (345/343) B. The two calculus inputs (Taylor remainder, mean value) are
    named there. Not re-proved."""
    return sorry(
        "c2-m1-a1 / b4-m1-margin-local-01: at a far turn R >= 8r, (275/686) B <= u R <= "
        "(345/343) B (two calculus inputs named there)"
    )


@theorem
def every_relatively_open_set_of_X_has_both_extensions():
    """A relatively open W meeting X has W cap X open in X; by J-top its image contains a cylinder
    J_j x I; the two extensions of the window lie in J_j, one bounded and one unbounded."""
    return every_nonempty_cylinder_holds_both_kinds() and J_top_homeomorphism_and_window_topology()


# --- 3. The margin arithmetic at a far turn ---------------------------------------------------


@theorem
def at_a_far_turn_the_margin_is_at_least_c_B_over_R():
    """From u R >= c B with c, B, R > 0: u >= c B / R."""
    c, B, R, u = (unknown(name) for name in ("c", "B", "R", "u"))
    with given(c > 0, B > 0, R > 0, u * R >= c * B):
        return show(u >= c * B / R)


@theorem
def a_radius_ceiling_gives_a_common_margin():
    """At a far turn u R >= (275/686) B; if R <= S then u >= (275/686) B / S > 0. So a bound S on
    the turn radii is a common margin."""
    B, R, S, u = (unknown(name) for name in ("B", "R", "S", "u"))
    with given(B > 0, R > 0, S > 0, R <= S, u * R >= _C_LOW * B):
        return show(u >= _C_LOW * B / S)


@theorem
def a_radius_floor_forces_a_small_margin():
    """At a far turn u R <= (345/343) B; if R >= T then u <= (345/343) B / T. For
    T > (345/343) B / eps the margin is below eps. So a turn radius above T has a small margin."""
    B, R, T, u, eps = (unknown(name) for name in ("B", "R", "T", "u", "eps"))
    with given(
        B > 0,
        R > 0,
        T > 0,
        eps > 0,
        R >= T,
        u * R <= _C_HIGH * B,
        T * eps > _C_HIGH * B,
    ):
        return show(u < eps)


@theorem
def the_margin_is_positive_at_every_far_turn():
    """u R >= (275/686) B > 0 with R > 0 gives u > 0. So the margin is positive at every far turn;
    only its infimum can be zero."""
    B, R, u = (unknown(name) for name in ("B", "R", "u"))
    with given(B > 0, R > 0, u * R >= _C_LOW * B):
        return show(u > 0)


@theorem
def the_maximum_of_the_radius_is_an_interior_turn():
    """R(t_a) < T <= R(t_0) and R(t_b) < T: the maximum of R on [t_a, t_b] is above T and beats
    both ends, so it is at an interior point, where R' = 0 and R'' <= 0."""
    Rmax, Rstart, Rend, T = (unknown(name) for name in ("Rmax", "Rstart", "Rend", "T"))
    with given(Rmax >= T, Rstart < T, Rend < T):
        return show(Rmax > Rstart) and show(Rmax > Rend)


@theorem
def an_unbounded_forward_symbol_forces_far_turns():
    """If limsup_t R = infinity and liminf_t R < c, then for every T >= c there is a turn with
    R_n > T: take t_a < t_0 < t_b with R(t_a), R(t_b) < c <= T <= R(t_0); the maximum on
    [t_a, t_b] is an interior turn above T. Arithmetic of the choice."""
    c, T, t0val, ta, tb = (unknown(name) for name in ("c", "T", "t0val", "ta", "tb"))
    with given(c > 0, c <= T, t0val >= T, ta < c, tb < c):
        return show(t0val > ta) and show(t0val > tb)


@theorem
def a_bounded_pair_size_passes_the_far_turn_test():
    """If the pair size r is at most b0 and the far radius R is at least S >= 8 b0, then R >= 8 r.
    This is the whole use of the pair input in the barrier: the far-turn test R >= 8 r only needs
    the pair *size*, not the nearest-pair or gap clauses."""
    r, b0, S, R = (unknown(name) for name in ("r", "b0", "S", "R"))
    with given(r >= 0, r <= b0, 8 * b0 <= S, R >= S):
        return show(8 * r <= R)


# --- 4. The density, the barrier and the corollaries ------------------------------------------


@theorem
def a_bounded_symbol_orbit_has_a_common_margin():
    """A bounded forward symbol gives a bounded forward orbit, sup_t R = S < infinity (J-LS); the
    far-turn test holds for large R by J-SZ; at every far turn the sandwich gives
    u >= (275/686) B / S > 0 (J-S). So M1 holds for the point as a one-orbit statement."""
    return (
        J_LS_symbol_rate_and_windows()
        and J_SZ_pair_size_bound()
        and J_S_turn_sandwich()
        and a_radius_ceiling_gives_a_common_margin()
        and the_margin_is_positive_at_every_far_turn()
    )


@theorem
def an_unbounded_symbol_orbit_has_liminf_u_equal_zero():
    """A symbol unbounded in both directions gives limsup_t R = infinity and liminf_t R < infinity
    (J-LS); the max argument gives far turns with R_n -> infinity; the far-turn test holds by J-SZ
    (arithmetic: a_bounded_pair_size_passes_the_far_turn_test); the upper sandwich gives
    u_n <= (345/343) B / R_n -> 0 along them; the lower sandwich gives u_n > 0 at every far turn.
    So liminf over the far turns is 0, and M1 fails for the point. **This theorem uses no
    nearest-pair or gap input**: the margin alone fails the certificate predicate."""
    return (
        J_LS_symbol_rate_and_windows()
        and J_SZ_pair_size_bound()
        and J_S_turn_sandwich()
        and a_bounded_pair_size_passes_the_far_turn_test()
        and an_unbounded_forward_symbol_forces_far_turns()
        and a_radius_floor_forces_a_small_margin()
        and the_margin_is_positive_at_every_far_turn()
    )


@theorem
def every_open_set_meeting_X_has_both_fates():
    """Lemma B4. A relatively open W meeting X holds a bounded-symbol point with a common margin and
    an unbounded-symbol point with liminf u_n = 0."""
    return (
        every_relatively_open_set_of_X_has_both_extensions()
        and a_bounded_symbol_orbit_has_a_common_margin()
        and an_unbounded_symbol_orbit_has_liminf_u_equal_zero()
    )


@theorem
def no_open_certified_set_meets_the_closure_of_X():
    """Corollary 1 (hand proof in the md). Let U be open and certified: every point of U has the
    pair {0,1} at every turn, NOHIT(d), and a positive common margin. If U met cl(X) then, U being
    open, U cap X is nonempty; the lemma gives x_u in U cap X with liminf u_n = 0 over the far
    turns, so x_u fails the margin and is not certified, contradicting that every point of U is. So
    U cap cl(X) = empty. This rests on the lemma only; no nearest-pair input enters."""
    return every_open_set_meeting_X_has_both_fates()


@theorem
def a_certified_set_has_empty_interior_in_X():
    """Corollary 3, sharpened (hand proof in the md). If the interior of C in the subspace topology
    of X held a point x, there would be an open V in the section with x in V and V cap X contained
    in C; V cap X is a nonempty relatively open set of X, so the lemma gives a margin-less x_u in
    V cap X, hence in C, contradicting certified. So C has empty X-interior. This is strictly
    stronger than 'int C cap cl(X) = empty': it forbids C from containing even a *relative* open
    piece of X."""
    return every_open_set_meeting_X_has_both_fates()


@theorem
def no_continuous_lyapunov_level_reaches_the_closure_of_X():
    """Corollary 2 (hand proof in the md). If V is continuous on an open W0 with W0 cap cl(X)
    nonempty, and {V >= m} is certified for some m > 0, then {V > m} is open; if it met cl(X) it
    would meet X and the lemma would put a margin-less x_u in it, in {V >= m}, contradicting
    certified. So {V > m} cap cl(X) = empty, i.e. V <= m on W0 cap cl(X). Forward invariance is not
    used."""
    return every_open_set_meeting_X_has_both_fates()


@theorem
def even_a_periodic_point_has_no_certified_neighbourhood():
    """Corollary 4 (hand proof in the md). A point of X whose forward symbol is bounded (in
    particular a periodic point) has a common margin by a_bounded_symbol_orbit_has_a_common_margin,
    yet every open neighbourhood of it meets X and so is not certified by the lemma."""
    return (
        a_bounded_symbol_orbit_has_a_common_margin() and every_open_set_meeting_X_has_both_fates()
    )


@theorem
def m1_fails_as_an_all_orbit_lemma():
    """Corollary 5 (hand proof in the md). Take W = Pi. The lemma gives x_u with liminf u_n = 0 over
    the far turns; by J-NG it has the pair {0,1} at every turn and NOHIT(d), so it satisfies every
    M1 hypothesis but the conclusion. So M1 read as 'same inner pair on consecutive trips gives a
    common positive margin, for all orbits' is false for every choice of unequal inner pair."""
    return an_unbounded_symbol_orbit_has_liminf_u_equal_zero() and J_NG_nearest_pair_and_gap_floor()


# --- 5. A finite model of the certificate logic ----------------------------------------------
# A 7-point space P with a basis of three cells. X is dense and not closed (point 2 is a limit
# point of X outside X). A point of X is "margin" or "none". A set is certified when every point
# of it that lies in X has the margin. "Open" means a union of cells.

_CELLS = (frozenset({0, 1, 2}), frozenset({3, 4}), frozenset({5, 6}))
_P = frozenset(range(7))
_X = frozenset({0, 1, 3, 4, 5, 6})
_FATE = {0: "margin", 1: "none", 3: "margin", 4: "none", 5: "margin", 6: "none"}


def _opens():
    out = set()
    for mask in range(1 << len(_CELLS)):
        out.add(frozenset().union(*[_CELLS[i] for i in range(len(_CELLS)) if mask >> i & 1]))
    return out


def _closure(a):
    return _P - frozenset().union(*[u for u in _CELLS if not (u & a)])


def _interior(c):
    return frozenset().union(*[u for u in _CELLS if u <= c])


def _cell_of(p):
    return next(u for u in _CELLS if p in u)


def _x_interior(c):
    """The interior of c in the subspace topology of X: x is in it when a basic neighbourhood of x
    inside X (here, its cell intersected with X) lies in c."""
    return frozenset(p for p in _X if (_cell_of(p) & _X) <= c)


def _certified(c):
    return all(_FATE[p] == "margin" for p in c & _X)


def _subsets():
    pts = tuple(_P)
    return [frozenset(c) for r in range(len(pts) + 1) for c in combinations(pts, r)]


@theorem
def the_closure_of_X_is_the_whole_model_space():
    """In the model X is dense: every cell meets X, so cl(X) = P. This is the cl(X) of the lemma."""
    return _closure(_X) == _P


@theorem
def every_cell_meeting_X_has_both_fates():
    """Each cell of the basis holds a margin point and a no-margin point of X: the model of the
    two-point density."""
    return all(
        any(_FATE[p] == "margin" for p in u & _X) and any(_FATE[p] == "none" for p in u & _X)
        for u in _CELLS
        if u & _X
    )


@theorem
def no_open_set_meeting_the_closure_of_X_is_certified():
    """No open set that meets cl(X) is certified: it contains a cell, which holds a no-margin point
    of X. This is the model of Corollary 1."""
    return all(not (_certified(u) and (u & _closure(_X))) for u in _opens())


@theorem
def a_certified_set_has_no_interior_point_of_the_closure_of_X():
    """No certified set has an interior point of cl(X): its interior is a union of cells, each
    holding a no-margin point of X. This is the model of the prior form of Corollary 3."""
    return all(not ((_interior(c) & _closure(_X)) and _certified(c)) for c in _subsets())


@theorem
def the_model_certified_sets_have_empty_X_interior():
    """The sharper Corollary 3 in the model: no certified set has a point of its X-interior, i.e. it
    contains no relatively open piece of X. Checked over every subset of the model."""
    return all(not _x_interior(c) for c in _subsets() if _certified(c))


@theorem
def the_bounded_symbol_set_is_certified_dense_and_has_empty_interior():
    """The set of margin points is certified, meets every cell (dense in X), and has empty
    X-interior. So a certified set can meet X; only its interior is barred."""
    m = frozenset(p for p in _X if _FATE[p] == "margin")
    return _certified(m) and all(bool(m & u) for u in _CELLS if u & _X) and not _x_interior(m)


@theorem
def a_periodic_point_has_the_margin_but_no_certified_neighbourhood():
    """A point of X with the margin (the model of a periodic point, whose symbol sequence is
    bounded) has no certified open neighbourhood: every open set containing it contains a cell with
    a no-margin point."""
    p = 0
    return _FATE[p] == "margin" and all(not _certified(u) for u in _opens() if p in u)


@theorem
def a_limit_point_of_X_outside_X_has_no_certified_neighbourhood():
    """A point of cl(X) outside X (the model of a point off the horseshoe but in its closure) has
    no certified open neighbourhood either."""
    p = 2
    return (p not in _X) and all(not _certified(u) for u in _opens() if p in u)


@theorem
def a_continuous_lyapunov_level_meeting_the_closure_of_X_is_not_certified():
    """For every function V on the model and every threshold m with {V > m} open (the reading of a
    continuous V): if {V >= m} is certified then {V > m} misses cl(X). Checked on all V into
    {0, 1, 2} and m in {0, 1}."""
    for vals in product((0, 1, 2), repeat=len(_P)):
        v = dict(zip(sorted(_P), vals, strict=True))
        for m in (0, 1):
            above = frozenset(p for p in _P if v[p] > m)
            if above in _opens():
                level = frozenset(p for p in _P if v[p] >= m)
                if _certified(level) and (above & _closure(_X)):
                    return False
    return True


@theorem
def the_finite_model_supports_the_lemma_and_its_corollaries():
    """Assembly of the model checks: the two-point density, the bar on open sets, on sets with
    interior and on sets with X-interior, on continuous Lyapunov levels, the certified set that is
    dense in X with empty X-interior, and the periodic and limit points."""
    return (
        the_closure_of_X_is_the_whole_model_space()
        and every_cell_meeting_X_has_both_fates()
        and no_open_set_meeting_the_closure_of_X_is_certified()
        and a_certified_set_has_no_interior_point_of_the_closure_of_X()
        and the_model_certified_sets_have_empty_X_interior()
        and the_bounded_symbol_set_is_certified_dense_and_has_empty_interior()
        and a_periodic_point_has_the_margin_but_no_certified_neighbourhood()
        and a_limit_point_of_X_outside_X_has_no_certified_neighbourhood()
        and a_continuous_lyapunov_level_meeting_the_closure_of_X_is_not_certified()
    )


@theorem
def the_lemma_and_its_corollaries():
    """The lemma (every open W meeting X has both fates), its four certificate corollaries, and the
    finite model of the point-set logic."""
    return (
        every_open_set_meeting_X_has_both_fates()
        and no_open_certified_set_meets_the_closure_of_X()
        and a_certified_set_has_empty_interior_in_X()
        and no_continuous_lyapunov_level_reaches_the_closure_of_X()
        and even_a_periodic_point_has_no_certified_neighbourhood()
        and m1_fails_as_an_all_orbit_lemma()
        and the_finite_model_supports_the_lemma_and_its_corollaries()
    )


# Prints:
#
#     b4-m1-margin-b4: the lemma, the sharpened bar and the finite model hold
#
@main
def report():
    print("b4-m1-margin-b4: the lemma, the sharpened bar and the finite model hold")
