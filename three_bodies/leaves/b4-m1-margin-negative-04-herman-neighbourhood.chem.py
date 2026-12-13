"""b4-m1-margin-negative-04: does an open set of bounded orbits accumulate on the GMPS set X?

Node M1 outside H, residual m1-margin-r9 ("X not a limit of int(B)", B-NONH-AUDIT.md section 6).
Serves hard cores c1 (CORE-c1-drift.md) and c2 (CORE-c2-m1.md). The lemma decides the local
Herman-neighbourhood branch `X cap cl(int B) = emptyset` of the impossibility side.

What the program shows, exactly and finitely (no float):
  1. Sanity: there are 355 topologies on 4 labelled points.
  2. Thm 1: some open R containing X misses int G  <=>  X misses cl(int G). Every topology, every
     G, every X. This is the neighbourhood statement, made exact (c1-c5 Thm 6, re-proved here).
  3. Thm 1': the identical statement with cl(X) in place of X.
  4. The gap: a point can miss int G and still lie in cl(int G). So "cl(X) misses int B" (Thm 5 of
     c1-c5) is strictly weaker than "X misses cl(int B)".
  5. Thm 2 step: an open set that misses A misses cl(A) (used for int B vs W^s(X)).
  6. Thm 2 step: an open map keeps the interior of a forward-invariant set (P open, P(B) in B =>
     P(int B) in int B). Every topology, all 256 maps.
  7. Thm 2 step: every cylinder of sequences holds a sequence unbounded above (J-WIN + J-LS+).
  8. Thm 3 step (Baire on the K_{n,m}): a point of the closure of a finite union of closed sets lies
     in one member. So bounded (diameter, gap) indices for the approximating sets would force the
     limit point into one bounded closed set.
  9. Thm 4: the negative branch (X misses cl int G) and the positive branch (X meets cl int G) are
     complementary, and each is equivalent to the corresponding open-neighbourhood statement.
 10. The witness direction of Thm 1: the complement of cl(int G) is open, contains X when X misses
     cl(int G), and misses int G.

Everything dynamical is a named sorry, listed by --sorries:
  J-SEC, J-WIN, J-LS+   the three proved joins the task assumes.
  J-PAR-inf             the parabolic-at-infinity input for the conditional negative branch (Thm 5).
  J-MEAGRE              W^s(X) has empty interior in L (a lamination of codimension >= 1).
  J-Liouville           Prop 4: int B lies in the non-wandering set (for the positive branch).
  J-GMPS-density        c2-m1-a4: points of X with unbounded forward symbol are dense in X.
"""

from itertools import combinations, product

from chemlean import *

POINTS = (0, 1, 2, 3)
ALL = frozenset(POINTS)
SUBSETS = [frozenset(c) for r in range(5) for c in combinations(POINTS, r)]


def _topologies():
    """All topologies on 4 points, as sets of open sets (empty set and whole set always open)."""
    inner = [s for s in SUBSETS if s not in (frozenset(), ALL)]
    out = []
    for mask in range(1 << len(inner)):
        opens = {frozenset(), ALL} | {inner[i] for i in range(len(inner)) if mask >> i & 1}
        if all((a | b) in opens and (a & b) in opens for a in opens for b in opens):
            out.append(frozenset(opens))
    return out


TOPOLOGIES = _topologies()
MAPS = list(product(POINTS, repeat=4))


def _interior(opens, g):
    return frozenset().union(*[u for u in opens if u <= g])


def _closure(opens, a):
    return ALL - frozenset().union(*[u for u in opens if not (u & a)])


def _image(p, s):
    return frozenset(p[i] for i in s)


@theorem
def there_are_355_topologies_on_four_points():
    """Sanity check of the enumeration."""
    return len(TOPOLOGIES) == 355


@theorem
def a_neighbourhood_of_X_free_of_interior_iff_X_misses_the_closure_of_interior():
    """Thm 1: some open R with X inside R and R missing int G exists  <=>  X misses cl(int G).
    Every topology, every G, every subset X."""
    for opens in TOPOLOGIES:
        for g in SUBSETS:
            inside = _interior(opens, g)
            cl_inside = _closure(opens, inside)
            for x_set in SUBSETS:
                some_r = any(x_set <= r and not (r & inside) for r in opens)
                if some_r != (not (x_set & cl_inside)):
                    return False
    return True


@theorem
def the_same_statement_with_the_closure_of_X():
    """Thm 1': some open R with cl(X) in R, R missing int G, exists  <=>  cl(X) misses cl(int G).
    (A subset of the above; the task's second half uses cl(X).)"""
    for opens in TOPOLOGIES:
        for g in SUBSETS:
            inside = _interior(opens, g)
            cl_inside = _closure(opens, inside)
            for x_set in SUBSETS:
                cl_x = _closure(opens, x_set)
                some_r = any(cl_x <= r and not (r & inside) for r in opens)
                if some_r != (not (cl_x & cl_inside)):
                    return False
    return True


@theorem
def the_complement_of_the_closure_is_a_witness_neighbourhood():
    """Thm 1, witness direction: if X misses cl(int G) then R = L minus cl(int G) is open, holds X,
    and misses int G. (cl(int G) is closed, so its complement is open.)"""
    for opens in TOPOLOGIES:
        for g in SUBSETS:
            inside = _interior(opens, g)
            cl_inside = _closure(opens, inside)
            r = ALL - cl_inside
            is_open = r in opens
            cl_is_closed = _closure(opens, cl_inside) == cl_inside
            for x_set in SUBSETS:
                witness_ok = is_open and cl_is_closed and x_set <= r and not (r & inside)
                if not (x_set & cl_inside) and not witness_ok:
                    return False
    return True


@theorem
def a_point_can_miss_the_interior_and_still_touch_its_closure():
    """The gap: opens {}, {1}, {0,1}, {1,2,3}, all. G = {1,2,3} is open. Point 0 is in no open set
    inside G yet 0 lies in cl(int G). So Thm 5 of c1-c5 gives no neighbourhood statement."""
    opens = {frozenset(), frozenset({1}), frozenset({0, 1}), frozenset({1, 2, 3}), ALL}
    is_topology = all((a | b) in opens and (a & b) in opens for a in opens for b in opens)
    g = frozenset({1, 2, 3})
    zero_not_certifiable = not any(0 in u and u <= g for u in opens)
    zero_in_closure = 0 in _closure(opens, _interior(opens, g))
    return is_topology and zero_not_certifiable and zero_in_closure


@theorem
def an_open_set_missing_A_misses_the_closure_of_A():
    """Thm 2 step: int B misses W^s(X), hence misses cl(W^s(X))."""
    for opens in TOPOLOGIES:
        for a in SUBSETS:
            cl_a = _closure(opens, a)
            for u in opens:
                if not (u & a) and (u & cl_a):
                    return False
    return True


@theorem
def an_open_map_keeps_the_interior_of_a_forward_invariant_set():
    """Thm 2 step: P open, P(G) inside G  =>  P(int G) inside int G. Every topology, all 256 maps,
    every G. (B is forward invariant; P is open by J-SEC; so int B is forward invariant.)"""
    for opens in TOPOLOGIES:
        for p in MAPS:
            if not all(_image(p, u) in opens for u in opens):
                continue
            for g in SUBSETS:
                img_g = _image(p, g)
                img_int = _image(p, _interior(opens, g))
                if img_g <= g and not (img_int <= _interior(opens, g)):
                    return False
    return True


@theorem
def every_cylinder_holds_an_unbounded_sequence():
    """Thm 2 step (J-WIN + J-LS+): for every finite word w (symbols 0..4), the sequence t with
    t_k = w_k for k < n and t_k = k for k >= n starts with w, and for every bound K up to 40 there
    is an entry above K at an index at most n + K + 1. (Index n + K + 1 carries n + K + 1 > K.)"""
    for n in range(5):
        for w in product(range(5), repeat=n):

            def t(k, w=w, n=n):
                return w[k] if k < n else k

            if any(t(k) != w[k] for k in range(n)):
                return False
            for big in range(41):
                if not any(t(k) > big for k in range(n + big + 2)):
                    return False
    return True


@theorem
def a_limit_of_a_finite_closed_cover_lies_in_one_member():
    """Thm 3 step (Baire on K_{n,m}): if F_1,...,F_r are closed and p lies in cl(F_1 u ... u F_r)
    then p lies in some F_j (a finite union of closed sets is closed). So bounded (diameter n,
    gap 1/m) indices for the approximating sets force the limit into one bounded K_{n,m}.
    Checked on every topology and every 2-element closed family."""
    for opens in TOPOLOGIES:
        closed = [c for c in SUBSETS if _closure(opens, c) == c]
        for i in range(len(closed)):
            for j in range(len(closed)):
                fam = [closed[i], closed[j]]
                union = fam[0] | fam[1]
                for p in POINTS:
                    if p in _closure(opens, union) and p not in fam[0] and p not in fam[1]:
                        return False
    return True


@theorem
def the_negative_and_positive_branches_are_complementary():
    """Thm 4: for any topology, G, X, exactly one holds: (N) X misses cl(int G), equivalently some
    open R containing X misses int G; or (P) X meets cl(int G), equivalently every open R containing
    X meets int G. Each branch is equivalent to the open-neighbourhood statement of Thm 1."""
    for opens in TOPOLOGIES:
        for g in SUBSETS:
            inside = _interior(opens, g)
            cl_inside = _closure(opens, inside)
            for x_set in SUBSETS:
                neg = not (x_set & cl_inside)
                some_r = any(x_set <= r and not (r & inside) for r in opens)
                no_r = all((r & inside) for r in opens if x_set <= r)
                if not (neg == some_r and (not neg) == no_r):
                    return False
    return True


# --- The dynamics, named and not shown ----------------------------------------------------------


@theorem
def the_return_map_is_open():
    """J-SEC (assumed proved by the task): near X the return map P^M of the reduced section is
    defined, injective and open. c1-c3, K5."""
    return sorry("first return of a transverse section of a smooth flow is a local homeomorphism")


@theorem
def forward_itinerary_is_open_onto_the_full_shift():
    """J-WIN (assumed proved by the task): iota: X+ -> N^N is continuous, open for the subspace
    topology of X+, and onto. Conley-Moser windows of GMPS sections 9 and 12 (not read)."""
    return sorry("Conley-Moser windows: vertical strips of full height")


@theorem
def a_large_symbol_means_a_far_excursion():
    """J-LS+ (assumed proved by the task): every point of the window Q_k reaches R >= B_k before its
    next return, with B_k -> infinity. c2-m1-a2 LS, read for every point of a window."""
    return sorry("c2-m1-a2 LS for window points, not only for points of X")


@theorem
def off_the_stable_set_bounded_orbits_do_not_persist_near_X():
    """J-PAR-inf (NOT proved, NOT read): there is an open neighbourhood N of X such that every point
    of N outside W^s(X) has limsup_t R(phi_t .) = infinity. Equivalently: the bounded orbits in N
    lie in W^s(X). This is the parabolic-at-infinity input for Thm 5. It is strictly stronger than
    the lemma (pointwise vs open) and may be false: an oscillatory bounded orbit in N off W^s(X)
    would refute it. GMPS sections 9, 12 not read."""
    return sorry("parabolic structure at infinity: bounded orbits near X are asymptotic to X")


@theorem
def the_stable_set_of_X_has_empty_interior():
    """J-MEAGRE (NOT proved): W^s(X), the union of stable manifolds over the horseshoe, has empty
    interior in the section L. It is a lamination of codimension at least one over a Cantor set."""
    return sorry("W^s(X) is a codimension-1 lamination over a Cantor set: empty interior")


@theorem
def interior_of_B_is_nonwandering():
    """J-Liouville (NOT proved; Prop 4): an open set inside B holds an open piece of one compact
    forward-invariant K_{n,m} (Baire), all of whose points are non-wandering (recurrence on a set
    of finite measure). Used to read the positive branch as a local answer to Herman."""
    return sorry("Liouville measure + Baire + Poincare recurrence on the forward-invariant K_{n,m}")


@theorem
def points_of_X_with_unbounded_symbol_are_dense_in_X():
    """J-GMPS-density (NOT proved; c2-m1-a4 Lemma A4): every relatively open subset of X holds a
    point of X whose forward symbol sequence is unbounded, hence with liminf u_n = 0. Used in Thm 3
    to force the (diameter, gap) indices of any accumulating family to be unbounded."""
    return sorry("GMPS conjugacy + symbol steers the excursion + K6 Theorem S (c2-m1-a4)")


@theorem
def the_conditional_negative_branch():
    """Thm 5: under J-PAR-inf and J-MEAGRE, X misses cl(int B). Proof in the .md (section 6); the
    program records only the dependencies."""
    return (
        off_the_stable_set_bounded_orbits_do_not_persist_near_X()
        and the_stable_set_of_X_has_empty_interior()
    )


@theorem
def interior_of_B_misses_the_stable_set_of_X():
    """Thm 2: under J-SEC, J-WIN, J-LS+, int B misses W^s(X), hence cl(W^s(X)). Proof in the .md."""
    return (
        an_open_map_keeps_the_interior_of_a_forward_invariant_set()
        and every_cylinder_holds_an_unbounded_sequence()
        and an_open_set_missing_A_misses_the_closure_of_A()
        and the_return_map_is_open()
        and forward_itinerary_is_open_onto_the_full_shift()
        and a_large_symbol_means_a_far_excursion()
    )


@theorem
def the_lemma():
    """X cap cl(int B) = emptyset. Reduced to the open core; both branches stated (Thm 4).
    Conditional proof of the negative branch in Thm 5; the positive branch would be a local negative
    answer to Herman's question (Thm 4 read through J-Liouville). NOT decided."""
    return (
        a_neighbourhood_of_X_free_of_interior_iff_X_misses_the_closure_of_interior()
        and the_negative_and_positive_branches_are_complementary()
        and interior_of_B_misses_the_stable_set_of_X()
        and the_conditional_negative_branch()
    )


# Prints:
#
#     b4-m1-margin-negative-04: X cap cl(int B) = emptyset is reduced to a named open core
#
# chemlean then reports:
#
#     not finished (20 theorems; resting 10 on sorry)
#
@main
def report():
    print("b4-m1-margin-negative-04: X cap cl(int B) = emptyset is reduced to a named open core")
