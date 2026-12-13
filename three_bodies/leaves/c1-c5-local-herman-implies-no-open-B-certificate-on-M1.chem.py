"""c1-c5: if B has empty interior on a region, no open certificate certifies a start there.

What the program shows (exact, finite, no float). Point-set logic only, on every topology of a 4-point
space (355 of them), every subset and every point; and one fact about sequences:
  1. x has an open sound certificate (an open U with x in U inside G) exactly when x is in int G. (Thm 1)
  2. If R has no interior point of G, no point of R has an open certificate. (Cor 2)
  3. For R open: "R minus G is dense in R" (dense escape) is the same as "int G misses R".
  4. There is an open R containing X and missing int G exactly when X misses cl(int G). (Thm 6)
  5. An open set that misses A misses cl(A). (used in Thm 7)
  6. If P is an open map and P(G) is inside G, then P(int G) is inside int G, for all 256 maps. (used in Thm 7)
  7. Every cylinder of sequences holds a sequence that is unbounded. (used in Thm 7)
  8. A point can miss int G while lying in cl(int G). (why Thm 5 does not give a neighbourhood)
Everything that is dynamics is a named `sorry`, listed by `--sorries`. The hand proofs are in the .md.

Joins by reading, which no program checks:
  J-margin.   On the M1 region a start has STAY with a margin iff its diameter is bounded (it is in B).
              LEAF_B section B; K6 Corollary E; K3 (header only). Sorry `margin_and_stay_is_membership_of_B`.
  J-Liouville. Liouville measure, Baire, Poincare recurrence. Textbook, recalled, not read; by hand in
              c2-m1-c1 and c2-m1-c4. Sorry `interior_of_B_is_nonwandering`.
  J-GMPS.     c2-m1-a4 Lemma A4. Sorry `every_open_set_meeting_X_holds_a_start_outside_B`.
  J-SEC.      The return map P (or its power P^M) is defined, injective and open near X. c1-c3 and K5 use it.
              Sorry `the_return_map_is_open`.
  J-WIN.      Windows Q_k (k in N) in the reduced section, forward set X+ of points that stay in the windows,
              forward itinerary map iota: X+ -> N^N continuous, open, onto. The Conley-Moser picture; GMPS
              sections 9 and 12 not read. Sorry `forward_itinerary_map_is_open_onto_the_full_shift`.
  J-LS+.      Every point of Q_k has a far excursion before its next return, R_max >= B_k, B_k -> infinity.
              The LS join of c2-m1-a2, for window points. Sorry `a_large_symbol_means_a_far_excursion`.
  OPEN.       No point of X lies in the closure of int B. Equivalent (Thm 6) to the neighbourhood statement.
              Sorry `no_point_of_X_is_a_limit_of_interior_of_B`. Not expected to be provable now.
Sources: Herman ICM 1998 section 7 (read). GMPS arXiv:2207.14351 (statements read in c2-m1-a2/a4; proofs not
read). Baldoma-Giralt-Guardia arXiv:2312.13819 Thm E (statement seen in a search excerpt only; nothing rests on it).
"""

from itertools import combinations, product

from chemlean import *

POINTS = (0, 1, 2, 3)
ALL = frozenset(POINTS)
SUBSETS = [frozenset(c) for r in range(5) for c in combinations(POINTS, r)]


def _topologies():
    """All topologies on 4 points, as sets of open sets (empty set and whole set always open)."""
    inner = [s for s in SUBSETS if s not in (frozenset(), ALL)]  # 14 sets
    out = []
    for mask in range(1 << len(inner)):
        opens = {frozenset(), ALL} | {inner[i] for i in range(len(inner)) if mask >> i & 1}
        if all((a | b) in opens and (a & b) in opens for a in opens for b in opens):
            out.append(frozenset(opens))
    return out


TOPOLOGIES = _topologies()
MAPS = list(product(POINTS, repeat=4))  # all 256 maps of the 4 points to themselves


def _interior(opens, g):
    return frozenset().union(*[u for u in opens if u <= g])


def _closure(opens, a):
    return ALL - frozenset().union(*[u for u in opens if not (u & a)])


def _image(p, s):
    return frozenset(p[i] for i in s)


@theorem
def there_are_355_topologies_on_four_points():
    """Sanity check of the enumeration: the number of topologies on 4 labelled points is 355."""
    return len(TOPOLOGIES) == 355


@theorem
def an_open_certificate_exists_exactly_at_interior_points():
    """Theorem 1: x has an open U with x in U inside G iff x is in int G. Every topology, every G, every x."""
    for opens in TOPOLOGIES:
        for g in SUBSETS:
            inside = _interior(opens, g)
            for x in POINTS:
                has_cert = any(x in u and u <= g for u in opens)
                if has_cert != (x in inside):
                    return False
    return True


@theorem
def no_interior_of_B_on_a_region_means_no_open_certificate_there():
    """Corollary 2: if R has no interior point of G, no x in R has an open certificate."""
    for opens in TOPOLOGIES:
        for g in SUBSETS:
            inside = _interior(opens, g)
            for r in SUBSETS:
                if not (inside & r):
                    for x in r:
                        if any(x in u and u <= g for u in opens):
                            return False
    return True


@theorem
def dense_escape_in_an_open_region_is_empty_interior_of_B():
    """For R open: (R minus G) meets every nonempty open V inside R  <=>  no nonempty open V inside R lies in G."""
    for opens in TOPOLOGIES:
        for g in SUBSETS:
            for r in opens:
                dense = all(((v & r) - g) for v in opens if v and v <= r)
                empty_int = not any(v and v <= r and v <= g for v in opens)
                if dense != empty_int:
                    return False
    return True


@theorem
def a_neighbourhood_of_X_free_of_interior_iff_X_misses_the_closure_of_interior():
    """Theorem 6: some open R with X inside R and R missing int G exists  <=>  X misses cl(int G).
    Every topology, every G, every X. The same with cl(X) in place of X follows (cl X is a subset)."""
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
def an_open_set_missing_A_misses_the_closure_of_A():
    """Used in Theorem 7: int B misses W^s(X), hence misses cl(W^s(X))."""
    for opens in TOPOLOGIES:
        for a in SUBSETS:
            cl_a = _closure(opens, a)
            for u in opens:
                if not (u & a) and (u & cl_a):
                    return False
    return True


@theorem
def an_open_map_keeps_the_interior_of_a_forward_invariant_set():
    """Used in Theorem 7: P open and P(G) inside G give P(int G) inside int G. Every topology, all 256 maps,
    every G. (B is forward invariant; the return map is open by J-SEC; so int B is forward invariant.)"""
    for opens in TOPOLOGIES:
        for p in MAPS:
            if not all(_image(p, u) in opens for u in opens):
                continue
            for g in SUBSETS:
                if _image(p, g) <= g and not (_image(p, _interior(opens, g)) <= _interior(opens, g)):
                    return False
    return True


@theorem
def every_cylinder_holds_an_unbounded_sequence():
    """Used in Theorem 7: for every word w (symbols 0..4, length up to 4), the sequence t with t_k = w_k for
    k < n and t_k = k for k >= n starts with w, and for every bound K up to 40 it has an entry above K at an
    index at most n + K + 1. (The general bound: index n + K + 1 carries the symbol n + K + 1 > K.)"""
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
def a_point_can_miss_the_interior_and_still_touch_its_closure():
    """Why Theorem 5 does not give a neighbourhood. Opens {}, {1}, {0,1}, {1,2,3}, all. G = {1,2,3} is open.
    Point 0 lies in no open set inside G (it is not certifiable), yet 0 is in cl(int G)."""
    opens = {frozenset(), frozenset({1}), frozenset({0, 1}), frozenset({1, 2, 3}), ALL}
    is_topology = all((a | b) in opens and (a & b) in opens for a in opens for b in opens)
    g = frozenset({1, 2, 3})
    zero_not_certifiable = not any(0 in u and u <= g for u in opens)
    zero_in_closure = 0 in _closure(opens, _interior(opens, g))
    return is_topology and zero_not_certifiable and zero_in_closure


# --- The dynamics, named and not shown ---------------------------------------------------------------------


@theorem
def margin_and_stay_is_membership_of_B():
    """J-margin: on the M1 region, 'inf u > 0 and no last outward leg' is the same as 'diameter bounded'."""
    return sorry("K6 Corollary E and K3: under NOHIT, margin with no final departure <=> bounded diameter")


@theorem
def interior_of_B_is_nonwandering():
    """J-Liouville: an open set V inside B holds an open piece of one compact forward-invariant K_{n,m} (Baire),
    and every point of that piece is non-wandering (recurrence on a set of finite measure)."""
    return sorry("Liouville keeps measure; Baire gives one K_{n,m} with interior; c2-m1-c4 Lemma 2a")


@theorem
def every_open_set_meeting_X_holds_a_start_outside_B():
    """J-GMPS: c2-m1-a4 Lemma A4 for the GMPS set X (unequal inner masses, large angular momentum)."""
    return sorry("GMPS Thm 1.4/6.1 homeomorphism, symbols steer the excursion, uniform gap control, K6 Theorem S")


@theorem
def the_return_map_is_open():
    """J-SEC: near X the return map (power P^M) of the reduced section is defined, injective and open."""
    return sorry("first return of a transverse section of a smooth flow is a local homeomorphism (c1-c3, K5)")


@theorem
def forward_itinerary_map_is_open_onto_the_full_shift():
    """J-WIN: the forward itinerary iota: X+ -> N^N (X+ = points whose forward P^M-orbit stays in the windows
    Q_k) is continuous, open for the subspace topology of X+, and onto N^N."""
    return sorry("Conley-Moser windows of GMPS sections 9 and 12 (not read): vertical strips of full height")


@theorem
def a_large_symbol_means_a_far_excursion():
    """J-LS+: every point of the window Q_k reaches R >= B_k before its next return, with B_k -> infinity."""
    return sorry("c2-m1-a2 LS, read for every point of a window, not only for points of X")


@theorem
def interior_of_B_misses_the_stable_set_of_X():
    """Theorem 7: int B misses W^s(X) = union over m of P^-m(X+), hence misses its closure. Proof in the .md."""
    return (
        an_open_map_keeps_the_interior_of_a_forward_invariant_set()
        and every_cylinder_holds_an_unbounded_sequence()
        and an_open_set_missing_A_misses_the_closure_of_A()
        and the_return_map_is_open()
        and forward_itinerary_map_is_open_onto_the_full_shift()
        and a_large_symbol_means_a_far_excursion()
    )


@theorem
def no_point_of_X_is_a_limit_of_interior_of_B():
    """OPEN. X misses cl(int B): open sets of bounded orbits do not accumulate on X. By Theorem 6 this is the
    same as 'B has empty interior on some open neighbourhood of X'. By Theorem 7 any such open sets lie
    outside cl(W^s(X)). In 2 degrees of freedom the analogue fails (Newhouse islands; .md section 7)."""
    return sorry("local Herman-type question at the GMPS set: no source and no argument gives it")


@theorem
def the_lemma():
    """Implication: 'B has empty interior on R' gives no open certificate on R (Thm 1, Cor 2, J-margin).
    Local piece: no open certificate accepts a point of cl(X) (Thm 5) or of cl(W^s(X)) (Thm 7)."""
    return (
        an_open_certificate_exists_exactly_at_interior_points()
        and no_interior_of_B_on_a_region_means_no_open_certificate_there()
        and margin_and_stay_is_membership_of_B()
        and every_open_set_meeting_X_holds_a_start_outside_B()
        and interior_of_B_misses_the_stable_set_of_X()
    )


@theorem
def the_neighbourhood_statement():
    """As posed: B has empty interior on an open neighbourhood of X. Reduced by Thm 6 to OPEN."""
    return a_neighbourhood_of_X_free_of_interior_iff_X_misses_the_closure_of_interior() and (
        no_point_of_X_is_a_limit_of_interior_of_B()
    )
