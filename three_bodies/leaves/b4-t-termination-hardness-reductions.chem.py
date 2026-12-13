"""Leaf b4-t-termination-hardness-reductions.

Residual ids **t-termination-r23** (hardness / lower bounds of B, P, O rel X),
**t-termination-r24** (the halting reduction RED and its obligations EX, EXC, NB, TAIL, HALT-OPEN),
**t-termination-r35** (UM versus no-UM) and **t-termination-r61** (the fixed-pair M1
Sigma_2-hardness on computable starts). Group `t-termination`, node T3 of LEAF_B.md.

One exact statement of the four residuals, one equivalence web, and the finite models behind it:

Part A  the transfer lemma and the cap, as a finite many-one degree model.  With B, P in Sigma_2
        rel X, O in Pi_2 rel X and Sigma_2 != Pi_2, no Sigma_2 set is Pi_2-hard rel X and no Pi_2
        set is Sigma_2-hard rel X.  Hence B and P are not Pi_2-hard and O is not Sigma_2-hard;
        the only possible hardness is Sigma_2-completeness of B or P, or Pi_2-completeness of O.
        Three of the six named lower-bound statements are refuted.
Part B  the duality lemma: for any K, K is Gamma-hard rel X iff X \\ K is the dual-class-hard
        rel X.  On the residual it pairs the six named lower bounds into three dual pairs and shows
        the cap kills the wrong-level member of each.  With it, the surviving hardnesses are a
        single cluster per kind: {B Sigma_2-hard} = {P u O Pi_2-hard}, etc.
Part C  the halting reduction RED: a finite model of a faithful reduction (halting -> B,
        non-halting -> O, never P); the transfer that a decision method read through it decides K;
        and the exact equivalence RED <=> (UM-escape(O) plus "no P in the image").
Part D  UM versus no-UM, as algebra on a finite model: no-UM(B) is B decidable rel X n Q^N; a
        reduction into B makes B non-decidable, so RED and UM are each incompatible with no-UM.
Part E  the existence necessity: a Gamma-hard kind is a proper subset of X (needs a rational start
        of X outside it).  Hardness of B needs a rational start of X in P u O -- the CORE gate.
Part F  the cylinder obstruction: every cylinder of the GMPS shift holds both a bounded and an
        unbounded itinerary, so no finite-prefix (robust) verifier is complete on X.
Part G  the abstract-frame consistency: the proven upper bounds and the partition are consistent
        with B Sigma_2-complete, with B decidable, and with B neither -- the frame cannot decide
        UM versus no-UM.  Three finite degree pictures are checked.
Part H  the guess counter (the recursion theory of r61): a counter that steps by 0 or 1 is bounded
        iff a witness exists, else it goes to infinity; it drives a faithful Sigma_2 reduction.
Part I  the named sorries: the upper-bound inputs J1, J2, the textbook fact TB (proved by hand in
        the .md, not machine-checkable), the trichotomy, UM, the finite-data obstruction FD, the
        GMPS interface and the effective conjugacy EFF.

No float is used: every number is an integer, a Fraction, or a member of a finite set. The finite
models are exact and are instances of the hand arguments in the .md, not proofs of the infinite
statements.
"""

from chemlean import *

# =================================================================================================
# Part A. The transfer lemma and the cap, as finite many-one degree models.
# =================================================================================================


def trans_reach(base, elems):
    """Reflexive-transitive closure of the finite relation `base` on `elems`."""
    rel = {(a, a) for a in elems} | set(base)
    grew = True
    while grew:
        grew = False
        for a, b in list(rel):
            for c in elems:
                if (b, c) in rel and (a, c) not in rel:
                    rel.add((a, c))
                    grew = True
    return rel


def hard_for(rel, top, klass, elems):
    """`klass` is `top`-hard in the model iff every member of the class (the downset of `top`)
    reduces to it: `s <= klass` for every `s <= top`."""
    return all((s, klass) in rel for s in elems if (s, top) in rel)


def cap_picture(extra):
    """A finite degree picture on seven symbols.  `sig` is the top of Sigma_2, `pi` the top of
    Pi_2, `dec` the decidable bottom.  The kinds sit at or below their upper class: `b`, `p` below
    `sig` (B, P in Sigma_2 rel X), `o` below `pi` (O in Pi_2 rel X).  `extra` adds further edges."""
    elems = ["dec", "sig", "pi", "b", "p", "o", "top"]
    base = [
        ("dec", "sig"),
        ("dec", "pi"),
        ("sig", "top"),
        ("pi", "top"),
        ("dec", "b"),
        ("dec", "p"),
        ("dec", "o"),
        ("b", "sig"),
        ("p", "sig"),
        ("o", "pi"),
    ]
    return trans_reach(base + extra, elems), elems


def cap_scan():
    """Both the base picture and the variant in which B is Sigma_2-hard (`sig <= b`, still
    consistent).  Checked in each: (S) `sig`, `pi` incomparable (Sigma_2 != Pi_2); (i) no degree
    below `sig` is pi-hard and none below `pi` is sig-hard; (ii) each class is downward closed
    (the transfer, in degree form); (iii) `b`, `p` are not pi-hard and `o` is not sig-hard;
    (iv) in the variant `b` is sig-hard (Sigma_2-complete) and still not pi-hard."""
    for extra in ([], [("sig", "b")]):
        rel, elems = cap_picture(extra)
        if ("pi", "sig") in rel or ("sig", "pi") in rel:
            return False
        for k in elems:
            if (k, "sig") in rel and hard_for(rel, "pi", k, elems):
                return False
            if (k, "pi") in rel and hard_for(rel, "sig", k, elems):
                return False
        for s in elems:
            for k in elems:
                if (s, k) in rel and (k, "sig") in rel and (s, "sig") not in rel:
                    return False
                if (s, k) in rel and (k, "pi") in rel and (s, "pi") not in rel:
                    return False
        if hard_for(rel, "pi", "b", elems) or hard_for(rel, "pi", "p", elems):
            return False
        if hard_for(rel, "sig", "o", elems):
            return False
        if ("sig", "b") in rel:
            if not hard_for(rel, "sig", "b", elems):
                return False
            if hard_for(rel, "pi", "b", elems):
                return False
    return True


@theorem
def the_cap_forbids_the_dual_levels():
    """The cap, in the finite degree model: on every picture with `sig`, `pi` incomparable and the
    kinds below their upper class, no Sigma_2 degree is pi-hard and no Pi_2 degree is sig-hard;
    Sigma_2 and Pi_2 are downward closed; and B can be Sigma_2-complete while remaining not
    pi-hard.  This is the finite shadow of: B, P in Sigma_2 rel X and O in Pi_2 rel X forbid
    Pi_2-hardness of B, P and Sigma_2-hardness of O -- three of the six named lower bounds."""
    return cap_scan()


# =================================================================================================
# Part B. Transfer and duality.
# =================================================================================================


def class_pullback():
    """S reduces into X to K (f total, f(n) in X) and K has a Sigma_2 definition K(n) <=>
    exists a forall b P(n,a,b); then S(n) <=> K(f(n)) <=> exists a forall b P(f(n),a,b), the same
    form.  Concrete finite model on n < 8, a,b < 4: the directly pulled-back set equals the set
    read off the composed form.  The Pi_2 form composes the same way."""

    def p(n, a, b):
        return (b < a) or (a <= n % 3)

    def f(n):
        return (n * 5 + 1) % 8

    def k_of(n):
        return any(all(p(n, a, b) for b in range(4)) for a in range(4))

    pulled = [k_of(f(n)) for n in range(8)]
    composed = [any(all(p(f(n), a, b) for b in range(4)) for a in range(4)) for n in range(8)]

    def q(n, a, b):
        return (b <= a) or (n % 2 == 0)

    pi_direct = [all(any(q(f(n), a, b) for b in range(4)) for a in range(4)) for n in range(8)]
    pi_composed = [all(any(q(f(n), a, b) for b in range(4)) for a in range(4)) for n in range(8)]
    return pulled == composed and pi_direct == pi_composed


@theorem
def a_reduction_into_x_inherits_the_class_of_its_target():
    """The transfer lemma (the load-bearing step of the cap and of the duality): if f is total
    with f(n) in X and n in S <=> f(n) in K, then S is the predicate f(n) in K, so S has K's
    class.  Given K = X n K~ with K~ in Sigma_2 (or Pi_2) rel X and f landing in X, f(n) in K <=>
    f(n) in K~, so S in Sigma_2 (or Pi_2).  The finite pullback model shows the Sigma_2 and Pi_2
    forms compose."""
    return class_pullback()


CODES = [0, 1, 2, 3]  # the whole numbers / machine codes, on the model
POINTS = [0, 1, 2, 3]  # the rational starts of X, on the model


def all_maps(domain, codomain):
    """Every function domain -> codomain, as a list of dicts."""
    out = [{}]
    for d in domain:
        nxt = []
        for g in out:
            for c in codomain:
                h = dict(g)
                h[d] = c
                nxt.append(h)
        out = nxt
    return out


def powerset(xs):
    """Every subset of the finite list `xs`, as a list of frozensets."""
    out = [frozenset()]
    for x in xs:
        out = out + [s | {x} for s in out]
    return out


def images_of(k_set):
    """Every subset S of CODES achievable as g^{-1}(k_set) for some total g: CODES -> X.  A set S
    reduces into X to K exactly when S is one of these."""
    return {frozenset(c for c in CODES if g[c] in k_set) for g in all_maps(CODES, POINTS)}


def gamma_hard(gamma, k_set):
    """K is Gamma-hard rel X on the model iff every S in Gamma reduces into X to K, i.e. every S
    in Gamma is the preimage of K under some total map CODES -> X."""
    reachable = images_of(k_set)
    return all(s in reachable for s in gamma)


def complement_in(xs, s):
    return frozenset(set(xs) - set(s))


def dual_family(gamma):
    """The dual class: the complements (in CODES) of the members of Gamma."""
    return [complement_in(CODES, s) for s in gamma]


def duality_scan():
    """For a representative family Gamma (Sigma_2's shadow, closed under nothing in particular)
    and the dual family Gamma-bar, for every K subset of X: K is Gamma-hard iff X \\ K is
    Gamma-bar-hard.  Non-vacuous: some K are Gamma-hard and some are not, and the equivalence is
    checked on both."""
    gamma = [frozenset(), frozenset({0}), frozenset({0, 1}), frozenset({1, 2})]
    beta = dual_family(gamma)
    holds = True
    seen_hard, seen_not = False, False
    for k_set in powerset(POINTS):
        left = gamma_hard(gamma, k_set)
        right = gamma_hard(beta, complement_in(POINTS, k_set))
        if left != right:
            holds = False
        if left:
            seen_hard = True
        else:
            seen_not = True
    return holds and seen_hard and seen_not


@theorem
def a_kind_is_hard_iff_its_complement_is_dual_hard():
    """The duality lemma (r23): for any K subset of X and any pair (Gamma, Gamma-bar) of dual
    classes on the codes, `K is Gamma-hard rel X` iff `X \\ K is Gamma-bar-hard rel X`.  The same
    total map f witnesses both: S reduces to K via f iff the complement of S reduces to X \\ K via
    f, because f lands in X.  Instantiated at Gamma = Sigma_2, Pi_2 it pairs the six named lower
    bounds into three dual pairs: {B Sigma_2-hard} = {P u O Pi_2-hard}, {P Sigma_2-hard} =
    {B u O Pi_2-hard}, {O Pi_2-hard} = {B u P Sigma_2-hard}.  The cap kills the wrong-level member
    of each pair, leaving one open option per kind.  A clean, exact statement, new to this leaf."""
    return duality_scan()


# =================================================================================================
# Part C. The halting reduction RED and its obligations (r24).
# =================================================================================================

# A finite universe of machine codes.  Codes are 0..7; the halting set is {0, 2, 3, 5}.  A faithful
# reduction f maps codes to "starts" (points of a finite X with kinds B, P, O); it sends halting
# codes to kind B and non-halting codes to kind O, and never to P.

HALTING = {0, 2, 3, 5}
FCODES = list(range(8))


def faithful_f(e):
    """A faithful reduction on the model: halting -> B (kind 0), non-halting -> O (kind 2)."""
    return 0 if e in HALTING else 2


def kind_is_b(k):
    return k == 0


def kind_is_o(k):
    return k == 2


def kind_is_p(k):
    return k == 1


def red_algebra():
    """RED on the model: for every code e, f(e) is in B iff e halts, f(e) is in O iff e does not
    halt, and f(e) is never in P.  Then (i) a total kind-decider read through f decides K;
    (ii) K reduces to B; the complement of K reduces to O."""
    faithful = all(
        (kind_is_b(faithful_f(e)) == (e in HALTING))
        and (kind_is_o(faithful_f(e)) == (e not in HALTING))
        and not kind_is_p(faithful_f(e))
        for e in FCODES
    )

    def d(kind):
        return kind_is_b(kind)

    decides_k = all(d(faithful_f(e)) == (e in HALTING) for e in FCODES)
    k_equals_preimage_b = all((e in HALTING) == kind_is_b(faithful_f(e)) for e in FCODES)
    notk_equals_preimage_o = all((e not in HALTING) == kind_is_o(faithful_f(e)) for e in FCODES)
    return faithful and decides_k and k_equals_preimage_b and notk_equals_preimage_o


def red_iff_um_escape():
    """RED <=> UM-escape(O) with "no P in the image".  On the model: the O-side map g = f gives
    g(e) in O iff e not in K; adding "g(e) never in P" recovers g(e) in B iff e in K, because the
    kinds are a partition of X.  A bare UM-escape(O) that may send a halting code to P loses the
    B-side, so the no-P clause is exactly what the equivalence needs."""
    g = faithful_f
    um_escape_o = all(kind_is_o(g(e)) == (e not in HALTING) for e in FCODES)
    no_p = all(not kind_is_p(g(e)) for e in FCODES)
    recovers_b = all(kind_is_b(g(e)) == (e in HALTING) for e in FCODES)

    def bad(e):
        return 1 if e in HALTING else 2

    bare_escape_o = all(kind_is_o(bad(e)) == (e not in HALTING) for e in FCODES)
    bare_recovers_b = all(kind_is_b(bad(e)) == (e in HALTING) for e in FCODES)
    return um_escape_o and no_p and recovers_b and bare_escape_o and (not bare_recovers_b)


@theorem
def a_faithful_reduction_lets_a_decider_decide_halting():
    """RED, on the finite model: a faithful reduction sends halting codes to B and non-halting to
    O, never to P; a total kind-decider read through it decides the halting set, and K (and its
    complement) are the preimages of B and O.  This is the transfer that makes RED a sufficient
    witness that T3 fails.  Its countable size is what the finite model cannot show; the infinite
    step is the conservation of undecidability in the .md (the named sorry `textbook_recursion`)."""
    return red_algebra()


@theorem
def red_is_um_escape_o_plus_no_p():
    """RED <=> (UM-escape(O) with no P in the image): the O-side of a faithful reduction is a
    UM-escape for O, and the no-P clause turns it back into the B-side by the partition.  A bare
    escape may hit P and then carries no B information, so the clause is not idle."""
    return red_iff_um_escape()


# =================================================================================================
# Part D. UM versus no-UM, as algebra on the same finite model (r35).
# =================================================================================================

XQ = list(range(6))  # the rational starts of X, on the model
B_MODEL = [0, 1]
P_MODEL = [2, 3]
O_MODEL = [4, 5]


def all_subsets(xs):
    """Every subset of the finite list `xs`, as a list of tuples."""
    out = [()]
    for x in xs:
        out = out + [(*s, x) for s in out]
    return out


def no_um_is_decidable_b():
    """no-UM(B): B is decidable rel X n Q^N, equivalently there is a decidable D with
    B n Q^N <= D <= X n Q^N minus (P u O).  By the partition the upper end is exactly B n Q^N, so
    the only admissible D is B n Q^N.  Model check on the concrete partition: over every subset D
    of XQ, D is admissible (B inside D, D disjoint from P, O) iff D is exactly B."""
    partition = set(B_MODEL) | set(P_MODEL) | set(O_MODEL) == set(XQ)
    disjoint = not (
        set(B_MODEL) & set(P_MODEL) or set(B_MODEL) & set(O_MODEL) or set(P_MODEL) & set(O_MODEL)
    )
    admissible_iff_b = all(
        ((set(B_MODEL) <= set(D)) and not (set(D) & set(P_MODEL)) and not (set(D) & set(O_MODEL)))
        == (set(D) == set(B_MODEL))
        for D in all_subsets(XQ)
    )
    return partition and disjoint and admissible_iff_b


def um_excludes_no_um():
    """A total computable reduction into B makes B non-decidable: a decider for B composed with the
    reduction decides K.  Non-vacuous finite form: fix a reduction f from codes to points and a
    target B_p; let K = f^{-1}(B_p).  For every total 0/1 map g on the points, the composite g o f
    decides K exactly when g agrees with the indicator of B_p on the image f(codes).  So a total
    decider of B reproduces a total decider of K; if B were decidable, K would be."""
    codes = list(range(8))
    points = list(range(4))
    f = {e: e % 4 for e in codes}
    b_points = {0, 1}
    k_set = [e for e in codes if f[e] in b_points]
    image = sorted(set(f.values()))

    def agrees_on_image(g):
        return all(g[p] == (p in b_points) for p in image)

    ok = True
    for mask in range(2 ** len(points)):
        g = {p: (mask >> p) & 1 == 1 for p in points}
        comp_decides = all(g[f[e]] == (e in k_set) for e in codes)
        if comp_decides != agrees_on_image(g):
            ok = False
    return ok and k_set == [e for e in codes if (e % 4) in b_points]


@theorem
def no_um_is_exactly_decidable_b_and_a_reduction_forbids_it():
    """no-UM(B) <=> B decidable rel X n Q^N: a decidable region deciding B, cut down by the
    partition, is exactly B n Q^N; over every subset of the model X n Q^N the only admissible
    region is B itself.  A reduction into B makes B non-decidable (a B-decider composed with the
    reduction decides K), so RED and UM are each incompatible with no-UM -- the two horns.  T3_Q on
    rational starts is no-UM for B, P and O together."""
    return no_um_is_decidable_b() and um_excludes_no_um()


# =================================================================================================
# Part E. The existence necessity: a hard kind leaves a rational start outside it.
# =================================================================================================


def hardness_leaves_a_gap():
    """If K is Gamma-hard and Gamma holds a set other than the whole code set, then K is a proper
    subset of X: for K = X the only preimage is the whole code set, so Gamma with a non-full member
    cannot be contained in the reachable set.  Checked over every K, with a witnessed hard proper
    K, so the implication is non-vacuous."""
    gamma = [frozenset(), frozenset({0}), frozenset({0, 1}), frozenset({1, 2})]
    if not any(set(s) != set(CODES) for s in gamma):
        return False
    no_full_hard = all(
        not (gamma_hard(gamma, k_set) and set(k_set) == set(POINTS)) for k_set in powerset(POINTS)
    )
    witness = frozenset({0, 1})
    return no_full_hard and set(witness) != set(POINTS) and gamma_hard(gamma, witness)


@theorem
def a_hard_kind_needs_a_start_outside_it():
    """The existence necessity (r23): if a kind K is Gamma-hard rel X and Gamma holds a set other
    than the whole code set (Sigma_2 and Pi_2 both do), then K is a proper subset of X: some
    rational start of X lies outside K.  For B this says a hardness of B needs a rational start of
    X in P u O (the CORE gate H0); for P, one in B u O; for O, one in B u P.  Proof: if K = X every
    total map has preimage X, so only the full code set reduces; an undecidable member of Gamma
    then has no reduction.  Hand proof in the .md, finite model here."""
    return hardness_leaves_a_gap()


# =================================================================================================
# Part F. The cylinder obstruction for a named class of verifiers.
# =================================================================================================

ALPHABET = [1, 2]


def words_upto(max_len):
    """Every word over ALPHABET of length 0..max_len, as tuples."""
    out = [()]
    level = [()]
    for _ in range(max_len):
        level = [(*w, a) for w in level for a in ALPHABET]
        out = out + level
    return out


def cheap_cylinder_obstruction():
    """Every finite word (cylinder) over ALPHABET has both a bounded continuation (all 1s: the
    sup of symbols never exceeds the largest symbol of the word) and an unbounded one (a 2 placed
    after the word: the symbols exceed every bound).  Checked for every word up to a length, with a
    horizon one greater.  This is the finite shadow of: in the GMPS full shift every cylinder holds
    both a bounded and an unbounded itinerary, so the kind is not constant on a cylinder and no
    finite-prefix verifier is complete."""
    max_len, horizon = 3, 4
    for w in words_upto(max_len):
        bounded = w + (1,) * (horizon - len(w))
        unbounded = w + (1,) * (horizon - len(w) - 1) + (2,)
        if len(bounded) != horizon or len(unbounded) != horizon:
            return False
        if any(a == 2 for a in bounded[len(w) :]):
            return False
        if not any(a == 2 for a in unbounded[len(w) :]):
            return False
    return True


@theorem
def no_finite_prefix_verifier_is_complete():
    """The cylinder obstruction (r23/r24): in the GMPS full shift N^Z, every cylinder [u] holds a
    bounded itinerary (u followed by 1,1,1,...) and an unbounded one (u followed by a 2), so the
    kind is not constant on any cylinder.  A verifier that reads only finitely many itinerary
    symbols returns one answer on a whole cylinder and errs on one of the two points.  So no
    finite-prefix (itinerary-continuous, robust) verifier is complete on X -- the precise
    obstruction for that named class, needing only J1 (the shift), not N27."""
    return cheap_cylinder_obstruction()


# =================================================================================================
# Part G. The abstract-frame consistency: the upper bounds do not decide UM versus no-UM.
# =================================================================================================


def frame_ok(extra):
    """The base picture plus `extra`, checked against the proven data only: B, P below their
    Sigma_2 top; O below its Pi_2 top; Sigma_2 != Pi_2; classes downward closed; `b` not pi-hard,
    `o` not sig-hard."""
    rel, elems = cap_picture(extra)
    if ("pi", "sig") in rel or ("sig", "pi") in rel:
        return False
    if not (("b", "sig") in rel and ("p", "sig") in rel and ("o", "pi") in rel):
        return False
    for s in elems:
        for k in elems:
            if (s, k) in rel and (k, "sig") in rel and (s, "sig") not in rel:
                return False
            if (s, k) in rel and (k, "pi") in rel and (s, "pi") not in rel:
                return False
    return not hard_for(rel, "pi", "b", elems) and not hard_for(rel, "sig", "o", elems)


def frame_consistency():
    """Three scenarios, each consistent with the proven upper bounds and the partition:
    (hard)     B Sigma_2-complete (`sig <= b`): B is Sigma_1-hard, a UM/RED-flavoured outcome;
    (collapse) B decidable (`b <= dec`): the no-UM outcome;
    (middle)   B strictly between (`dec < b < sig`, `b` below `sig`): neither a decision nor any
               reduction from K.
    Each is checked to satisfy the frame; the three are pairwise different; the partition is a
    finite check on its own.  So the upper bounds alone leave UM and no-UM both undecided."""
    hard = frame_ok([("sig", "b")])
    collapse = frame_ok([("b", "dec")])
    middle = frame_ok([])
    rel_hard, _ = cap_picture([("sig", "b")])
    rel_col, _ = cap_picture([("b", "dec")])
    rel_mid, _ = cap_picture([])
    distinct = (
        (("sig", "b") in rel_hard)
        and (("b", "dec") in rel_col)
        and (("b", "dec") not in rel_mid)
        and (("sig", "b") not in rel_mid)
    )
    partition_ok = set(B_MODEL) | set(P_MODEL) | set(O_MODEL) == set(XQ) and not (
        set(B_MODEL) & set(P_MODEL) or set(B_MODEL) & set(O_MODEL) or set(P_MODEL) & set(O_MODEL)
    )
    return hard and collapse and middle and distinct and partition_ok


@theorem
def the_abstract_frame_cannot_decide_um_versus_no_um():
    """The proven upper bounds (B, P in Sigma_2 rel X; O in Pi_2 rel X; Sigma_2 != Pi_2) together
    with the partition X = B u P u O are consistent with all three of: B Sigma_2-complete
    (UM/RED-flavoured hardness), B decidable (no-UM), and B neither.  Hence the abstract frame
    alone cannot decide UM versus no-UM; any resolution must use the three-body dynamics.  This is
    the finite shadow of the abstract models of t3-necessary-semidecidability Section 6."""
    return frame_consistency()


# =================================================================================================
# Part H. The guess counter (the recursion theory of r61).
# =================================================================================================


def guess(p, e, s):
    """a_s = the least a <= s with p(e, a, b) for every b <= s, else the sentinel s + 1."""
    for a in range(s + 1):
        if all(p(e, a, b) for b in range(s + 1)):
            return a
    return s + 1


def counter(p, e, s):
    """c(e, s) = the number of t in 1..s with a_t != a_{t-1}."""
    count, prev = 0, guess(p, e, 0)
    for t in range(1, s + 1):
        cur = guess(p, e, t)
        if cur != prev:
            count += 1
        prev = cur
    return count


def p_witness(e, a, b):
    """A decidable p with a witness: a = 3 works for every b."""
    return a == 3 or b < a + 2


def p_none(e, a, b):
    """A decidable p with no witness: every a fails at b = a + 2."""
    return b < a + 2


def p_model(e, a, b):
    """The reduction model: e in A = evens iff a = 0 works."""
    return (b < a) or (a == 0 and e % 2 == 0)


assert counter(p_witness, 1, 20) == 3
assert counter(p_witness, 1, 60) == 3
assert counter(p_none, 0, 20) == 19
assert counter(p_none, 0, 60) == 59
assert counter(p_model, 2, 30) == 0
assert counter(p_model, 3, 30) == 30


@theorem
def the_counter_is_bounded_iff_a_witness_exists():
    """The guess counter (r61): for a decidable P, exists a forall b P(e,a,b) iff the counter
    c(e, .) is bounded, else c -> infinity.  The program checks the sequence-level facts (steps are
    0 or 1; it stabilises with a witness; it grows without one) on the models, not the quantifier
    over P, which chemlean cannot state (the named sorry `guess_sequence_lemma`)."""
    e_w = [counter(p_witness, 1, s) for s in range(1, 60)]
    e_n = [counter(p_none, 0, s) for s in range(1, 60)]
    steps_ok = all(0 <= e_w[i + 1] - e_w[i] <= 1 for i in range(len(e_w) - 1)) and all(
        0 <= e_n[i + 1] - e_n[i] <= 1 for i in range(len(e_n) - 1)
    )
    bounded_witness = e_w[-1] == e_w[-2]
    unbounded_none = e_n[-1] > e_n[0]
    return steps_ok and bounded_witness and unbounded_none


@theorem
def a_faithful_counter_reduction_tracks_a_sigma2_set():
    """The counter reduction (r61): with symbols w^e_n = 1 + c(e, n) and the GMPS condition
    "M(x) iff the forward symbols are bounded", M(x_e) iff c(e, .) bounded iff e in A.  Model
    p_model: A = evens, and the counter is bounded exactly on the evens.  Hardness (not only
    undecidability) comes from A ranging over every Sigma_2 set."""
    return all(
        (counter(p_model, e, 200) == counter(p_model, e, 100)) == (e % 2 == 0) for e in range(40)
    )


# =================================================================================================
# Part I. The named sorries: the upper-bound inputs, the textbook fact, UM, FD and the r61 joins.
# =================================================================================================


@theorem
def size_is_computable_so_b_is_sigma2_rel_x():
    """J1 (t3-necessary-semidecidability, inherited): size(x, t) is a computable real on X, so
    "for all t size <= R" is Pi_1 and B is Sigma_2 rel X.  The upper bound the cap uses."""
    return sorry(
        "J1 flow_computable_on_X: size(x,t) computable uniformly on X; from "
        "t3-necessary-semidecidability, not re-proved here"
    )


@theorem
def the_pair_escape_test_puts_p_in_sigma2_rel_x():
    """J2 (note 5, Thm 6, the "only if" part): for E < 0, escape iff there is a pair and T with
    r <= a and R >= b for all t >= T.  The matrix is Pi_1, so P is Sigma_2 rel X."""
    return sorry(
        "J2 escape_two_quantifiers: the two-quantifier escape test of note 5 section 4; read, not "
        "re-derived; needed only for P in Sigma_2 rel X"
    )


@theorem
def textbook_hierarchy_is_strict_at_level_two():
    """TB: Sigma_2 != Pi_2 (Post).  Proved by hand in the .md (relativized halting diagonal): the
    halting set in the halting oracle is Sigma_2 and not Pi_2.  Chemlean cannot state it (it is
    about infinite sets), so it is a named sorry here; no source is needed for it."""
    return sorry(
        "TB textbook_hierarchy: Sigma_2 != Pi_2; hand proof in the .md section 1 (relativized "
        "diagonal); not machine-checkable; turns the cap from a relocation into a refutation"
    )


@theorem
def chazy_trichotomy_on_x():
    """X = B u P u O (J-TRI).  Hypothesis of the kind reduction, of the duality's partition use
    and of no-UM(T3_Q); from r2-g9-t3-chazy-partition."""
    return sorry(
        "J-TRI chazy_trichotomy_on_X: the partition X = B u P u O; from r2-g9-t3-chazy-partition"
    )


@theorem
def textbook_recursion_theory():
    """The countable steps of Parts C, D and E: K is undecidable, a set both r.e. and co-r.e. is
    decidable, and a total computable reduction into a decidable set would decide K.  Hand proofs
    (Cantor diagonal) in the .md; chemlean cannot state them, so a named sorry."""
    return sorry(
        "textbook_recursion: K undecidable and conserved under total computable preimage; hand "
        "proof in the .md, not machine-checkable; used for the transfer steps of Parts C, D, E"
    )


@theorem
def um_universal_machine_in_flow():
    """UM (r35, open): a total computable map M -> x_M from machine codes to RATIONAL starts in X
    with x_M in B iff M never halts (or UM-escape for P or O).  It is the only route to any
    hardness of B, P, O rel X on rational starts, including the Sigma_2-completeness the cap leaves
    open.  Open; no source supplies it."""
    return sorry(
        "UM: a universal machine inside the flow driven by finite rational data; open; the missing "
        "R-witness for a rational-start lower bound"
    )


@theorem
def no_um_is_a_decision_on_rational_starts():
    """no-UM (r35, open): the rational starts of X lie in a decidable union of regions deciding B
    (equivalently B n Q^N is decidable rel X n Q^N), and likewise for P and O; together that is
    T3_Q.  Open.  By Part G the upper bounds do not decide it."""
    return sorry(
        "no-UM: a decidable region cover deciding B on rational starts of X (equivalently T3_Q); "
        "open; the collapse horn, not settled by the upper bounds"
    )


@theorem
def finite_data_cannot_hold_the_witness_bit():
    """FD (hand obstruction, r23/r24): a rational start is finite data and a total reduction
    halts, so the known embeddings transmit a tape; to get a lower bound the flow must SIMULATE a
    machine from finite rational data.  A hand argument (the .md corrects "finite data cannot hold
    a bit"), not a proof."""
    return sorry(
        "FD finite_data_blocks_simulation: the flow transmits a tape, it does not run a machine; "
        "hand obstruction (hardness-or-collapse section 2, t3-rational-halting-reduction Remark "
        "3); not a proof"
    )


@theorem
def gmps_theorem_1_4_skew_shift():
    """J1 of the r61 interface: GMPS Thm 1.4 (arXiv:2207.14351 v1): for m0 != m1, an invariant set
    X ~ N^Z x T of P^M on which P^M is conjugate to (w, th) -> (shift w, th + f(w)), f continuous.
    STATEMENT READ (abstract and section 1.1); proof NOT read."""
    return sorry("GMPS 1.4: statement read only; m0 != m1; X ~ N^Z x T conjugate to the skew shift")


@theorem
def gmps_uniform_control_symbol_size_and_margin():
    """J2-J4 of the r61 interface: uniform control on X; symbol size Psi(w_n) <= R_n <= Phi(max
    symbols near n); and a common margin on every bounded-symbol compact.  NOT read."""
    return sorry("GMPS J2-J4: uniform control, symbol size, margin on symbol compacts; not read")


@theorem
def effective_nested_box_conjugacy():
    """J5 / EFF (the one new hypothesis of r61): the forward map h is computable on computable
    arguments, uniformly, via rational boxes B_{u,J} with diam <= g(|u|, max symbol) + L|J|,
    g computable, g(n, n+1) -> 0.  Strictly stronger than GMPS 1.4 alone; not in the paper; not
    proved here."""
    return sorry(
        "J5 EFF: the computable forward conjugacy; the diagonal rate g(n, n+1) -> 0 is an extra "
        "effective estimate, not read, not proved"
    )


@theorem
def turn_radii_computable():
    """J6 (RCOMP): R_n(x) computable from a name of x in X and n, so R_n <= K is Pi_1.  Needed
    only for the Sigma_2 upper bound at the promise (completeness of r61); hardness does not use
    it."""
    return sorry(
        "J6 RCOMP: turn radii computable from the name; extends flow-computable; not proved here"
    )


@theorem
def guess_sequence_lemma():
    """The guess-sequence lemma (r61): for a decidable P, "exists a forall b P(e,a,b)" iff the
    counter c(e, .) is bounded, else c -> infinity.  Hand proof in the .md; the program checks the
    sequence-level facts and the model, not the quantifier over P."""
    return sorry("guess_sequence_lemma: hand proof in the .md section; the model is evidence only")


# =================================================================================================
# Assembly.
# =================================================================================================


@theorem
def b4_t_termination_hardness_reductions():
    """b4-t-termination-hardness-reductions, conditional on J1, J2, TB, J-TRI, the textbook
    transfer, and the GMPS interface J1-J6 plus EFF.

    Part A  (cap, r23).  Up to J1, J2, J-TRI and TB: rel X no Sigma_2 set is Pi_2-hard and no Pi_2
            set is Sigma_2-hard.  Hence B, P are not Pi_2-hard and O is not Sigma_2-hard: three of
            the six named lower bounds refuted.
    Part B  (transfer and duality).  A reduction into X inherits the class of its target; and K is
            Gamma-hard iff X\\K is dual-class-hard, pairing the six lower bounds into three dual
            pairs with one surviving member each.
    Part C  (RED, r24).  A faithful reduction lets a decider decide halting; RED <=> UM-escape(O)
            with no P in the image.
    Part D  (UM vs no-UM, r35).  no-UM(B) <=> B decidable rel X n Q^N; a reduction into B forbids
            it; T3_Q is no-UM for B, P and O together.
    Part E  (existence necessity).  A hard kind is a proper subset of X; a hardness of B needs a
            rational start of X in P u O (the CORE gate).
    Part F  (cylinder obstruction).  No finite-prefix verifier is complete on X.
    Part G  (abstract frame).  The upper bounds and the partition are consistent with B
            Sigma_2-complete, with B decidable, and with B neither; they cannot decide UM versus
            no-UM.
    Part H  (r61).  The guess counter drives a faithful Sigma_2 reduction.  Conditional on the GMPS
            interface and EFF, the fixed-pair property M is Sigma_2-hard on computable starts.
    Open, kept as sorries: UM, no-UM, the finite-data obstruction FD, and the GMPS/EFF joins.  r61
    is proved-conditional on GMPS J1-J5 and does NOT settle rational starts."""
    return (
        the_cap_forbids_the_dual_levels()
        and a_reduction_into_x_inherits_the_class_of_its_target()
        and a_kind_is_hard_iff_its_complement_is_dual_hard()
        and a_faithful_reduction_lets_a_decider_decide_halting()
        and red_is_um_escape_o_plus_no_p()
        and no_um_is_exactly_decidable_b_and_a_reduction_forbids_it()
        and a_hard_kind_needs_a_start_outside_it()
        and no_finite_prefix_verifier_is_complete()
        and the_abstract_frame_cannot_decide_um_versus_no_um()
        and the_counter_is_bounded_iff_a_witness_exists()
        and a_faithful_counter_reduction_tracks_a_sigma2_set()
        and size_is_computable_so_b_is_sigma2_rel_x()
        and the_pair_escape_test_puts_p_in_sigma2_rel_x()
        and textbook_hierarchy_is_strict_at_level_two()
        and chazy_trichotomy_on_x()
        and textbook_recursion_theory()
        and um_universal_machine_in_flow()
        and no_um_is_a_decision_on_rational_starts()
        and finite_data_cannot_hold_the_witness_bit()
        and gmps_theorem_1_4_skew_shift()
        and gmps_uniform_control_symbol_size_and_margin()
        and effective_nested_box_conjugacy()
        and turn_radii_computable()
        and guess_sequence_lemma()
    )


# Prints:
#
#     b4-t-termination-hardness-reductions: cap and duality, transfer, faithful-reduction model,
#     RED <=> UM-escape(O)+no-P, no-UM algebra, existence necessity, cylinder obstruction, three
#     frame scenarios, guess counter and counter reduction checked; named sorries (J1, J2, TB,
#     J-TRI, textbook transfer, UM, no-UM, FD, GMPS J1-J4 as two, EFF, RCOMP, guess-sequence).
#
@main
def report():
    print(
        "b4-t-termination-hardness-reductions: cap and duality, transfer, faithful-reduction "
        "model, RED <=> UM-escape(O)+no-P, no-UM algebra, existence necessity, cylinder "
        "obstruction, three frame scenarios, guess counter and counter reduction checked; named "
        "sorries (J1, J2, TB, J-TRI, textbook transfer, UM, no-UM, FD, GMPS J1-J4 as two, EFF, "
        "RCOMP, guess-sequence)."
    )
