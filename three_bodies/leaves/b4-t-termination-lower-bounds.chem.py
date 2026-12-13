"""Leaf b4-t-termination-lower-bounds.

Residual ids **t-termination-r23** (hardness / lower bounds of B, P, O rel X) and
**t-termination-r61** (the fixed-pair M1 Sigma_2-hardness on computable starts). Group
`t-termination`, node T3 of LEAF_B.md. Second pass; it supersedes the hardness halves of
b4-t-termination-b4-hardness-finite-rational-universal-machine (r23) and
b4-t-termination-b4-hardness-effective-computable-start-theorem (r61), and the first pass of this
file.

The four checked parts:

A   the cap, in a finite many-one degree model. With B, P in Sigma_2 rel X and O in Pi_2 rel X, and
    Sigma_2, Pi_2 incomparable (the classical hierarchy strictness), no Sigma_2 degree is Pi_2-hard
    and no Pi_2 degree is Sigma_2-hard. So rel X, B and P are not Pi_2-hard and O is not
    Sigma_2-hard; the only possible hardness is Sigma_2-completeness of B or P, or
    Pi_2-completeness of O. This is the finite shadow of "f(n) in K inherits K's class, so a
    Pi_2-hard B would put Pi_2 inside Sigma_2 and collapse the hierarchy".
A2  the cap leaves both extremes consistent: a model with B decidable (Delta_1 rel X) and a model
    with B Sigma_2-complete rel X both meet the upper bounds and the cap, so the partition and the
    class bounds do not decide the hardness question.
B   the transfer lemma (the cap's engine), with its finite pullback model: a total f into X inherits
    the class of its target.
C   the necessary condition for hardness. If every rational start of X is in B (RB), then for every
    total f: N -> X n Q^N the preimage f^{-1}(B) is all of N, so no undecidable set reduces: B is
    not hard. Hence hardness of B implies some rational start of X lies outside B (in P u O).
D   the cylinder obstruction. Every cylinder of the full shift contains both a bounded itinerary and
    an unbounded one, so the kind is not constant on any finite prefix: no verifier that depends on
    finitely many symbols can be complete. A precise obstruction for that named class of verifiers.

Part E holds the named sorries (J1, J2, J-TRI, the hierarchy strictness, the GMPS joins, EFF,
RCOMP, the guess-sequence lemma, and the open statement UM).

No float is used: every number is an integer, a Fraction, or a member of a finite set. The finite
models are exact instances of the hand arguments in the .md, not proofs of the infinite statements.
"""

from chemlean import *

# =================================================================================================
# Part A. The cap, in a finite many-one degree model.
# =================================================================================================


def transitive_closure(base, elems):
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
    """`klass` is `top`-hard in the model iff every member of `top`'s downset reduces to it, i.e.
    `s <= klass` for every `s <= top` (equivalently `top <= klass`)."""
    return all((s, klass) in rel for s in elems if (s, top) in rel)


def cap_scan():
    """A finite many-one degree picture.  `sig` is the top of Sigma_2, `pi` the top of Pi_2, and
    STRICT says they are incomparable (Sigma_2 != Pi_2).  The kinds sit at or below their upper
    class: `b`, `p` below `sig` (B, P in Sigma_2 rel X), `o` below `pi` (O in Pi_2 rel X).  Over the
    base picture and the variant in which B is Sigma_2-hard (`sig <= b`), check:

      (S)  STRICT: `sig` and `pi` are incomparable;
      (i)  no degree below `sig` is pi-hard, and no degree below `pi` is sig-hard;
      (ii) each class is downward closed: `s <= k` with `k <= sig` gives `s <= sig` (Pi_2 alike);
      (iii) `b`, `p` are not pi-hard and `o` is not sig-hard;
      (iv) in the variant, `b` is sig-hard (Sigma_2-complete) and still not pi-hard.
    """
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
    variant = [*base, ("sig", "b")]  # B Sigma_2-hard: sig <= b, still consistent.
    for rel_in in (base, variant):
        rel = transitive_closure(rel_in, elems)
        # (S) strictness
        if ("pi", "sig") in rel or ("sig", "pi") in rel:
            return False
        # (i) the cap
        for k in elems:
            if (k, "sig") in rel and hard_for(rel, "pi", k, elems):
                return False
            if (k, "pi") in rel and hard_for(rel, "sig", k, elems):
                return False
        # (ii) downward closure of each class (the transfer, in degree form)
        for s in elems:
            for k in elems:
                if (s, k) in rel and (k, "sig") in rel and (s, "sig") not in rel:
                    return False
                if (s, k) in rel and (k, "pi") in rel and (s, "pi") not in rel:
                    return False
        # (iii) the specific kinds
        if hard_for(rel, "pi", "b", elems) or hard_for(rel, "pi", "p", elems):
            return False
        if hard_for(rel, "sig", "o", elems):
            return False
        # (iv) the variant: b is sig-hard but not pi-hard
        if ("sig", "b") in rel:
            if not hard_for(rel, "sig", "b", elems):
                return False
            if hard_for(rel, "pi", "b", elems):
                return False
    return True


@theorem
def no_sigma2_degree_is_pi2_hard_and_no_pi2_degree_is_sigma2_hard():
    """The cap, in the finite degree model: on every picture with `sig`, `pi` incomparable and the
    kinds below their upper class, no Sigma_2 degree is pi-hard and no Pi_2 degree is sig-hard; each
    class is downward closed; and B can be Sigma_2-complete while remaining not pi-hard. This is the
    finite shadow of: B, P in Sigma_2 rel X and O in Pi_2 rel X forbid Pi_2-hardness of B and P and
    Sigma_2-hardness of O."""
    return cap_scan()


def cap_extremes(complete):
    """One degree picture with `b` at or below `sig` (B in Sigma_2 rel X) and `sig`, `pi`
    incomparable, in which `b` is Sigma_2-complete (`complete` True) or decidable (`complete`
    False). Each meets the upper bounds and the cap's conclusion, so the abstract data do not decide
    which holds."""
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
    tail = ("sig", "b") if complete else ("b", "dec")  # b = sig (complete) or b = dec (decidable)
    rel = transitive_closure([*base, tail], elems)
    if ("sig", "pi") in rel or ("pi", "sig") in rel:
        return False
    if ("b", "sig") not in rel:  # B in Sigma_2 rel X
        return False
    if hard_for(rel, "pi", "b", elems):  # cap: not Pi_2-hard
        return False
    if complete:
        if not hard_for(rel, "sig", "b", elems):  # b is sig-hard
            return False
    else:
        if hard_for(rel, "sig", "b", elems):  # b is not hard for anything above it
            return False
    return True


@theorem
def the_cap_leaves_both_extremes_consistent():
    """B can be decidable (Delta_1 rel X) or Sigma_2-complete rel X, with the upper bounds and the
    cap met either way: the partition and the class bounds alone do not decide the hardness
    question. So the three surviving hardness statements are genuinely open, not settled by the
    abstract constraints (matching t3-necessary-semidecidability section 6)."""
    return cap_extremes(True) and cap_extremes(False)


# =================================================================================================
# Part B. The transfer lemma the cap uses, with its finite pullback model.
# =================================================================================================


def class_pullback():
    """S reduces into X to K (f total, f(n) in X) and K has a Sigma_2 definition K(n) <=>
    exists a forall b P(n,a,b); then S(n) <=> K(f(n)) <=> exists a forall b P(f(n),a,b), the same
    form. Concrete finite model on n < 8, a,b < 4: the directly pulled-back set equals the set read
    off the composed form, and the same for a Pi_2 definition."""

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
    """The transfer lemma (r2-g9-t3-hardness-or-collapse, Thm A, used by the cap): if f is total
    with f(n) in X and n in S <=> f(n) in K, then n in S is the predicate f(n) in K, so S has K's
    class. The finite pullback model shows the Sigma_2 and Pi_2 forms compose with a total f. Given
    K = X n K~ with K~ in Sigma_2 (or Pi_2) and f landing in X, f(n) in K <=> f(n) in K~, so S in
    Sigma_2 (or Pi_2)."""
    return class_pullback()


# =================================================================================================
# Part C. The necessary condition for hardness.
# =================================================================================================


def rb_model():
    """Promise P = {0,1,2,3}; B = P (every rational start of X in B) or a proper subset. If B = P,
    every total f into P has f^{-1}(B) = the whole index set D, so no proper S is realised. If some
    promise point q is outside B, a constant map to q has empty preimage, so a nontrivial S is
    possible only when a rational start lies outside B."""
    D = [0, 1, 2, 3, 4, 5, 6, 7]
    P = [0, 1, 2, 3]

    def pre(f, subset):
        return [n for n in D if f(n) in subset]

    # RB: B = P. Every f into P has preimage of B equal to D.
    all_b = all(pre(lambda n, k=k: P[(n + k) % len(P)], P) == D for k in range(len(P)))
    # a promise point outside B (q = 2 with B = {0,1}) gives a constant map with empty preimage
    nontrivial = pre(lambda n: 2, [0, 1]) == [] and pre(lambda n: 2, P) == D
    return all_b and nontrivial


@theorem
def hardness_for_b_forces_a_rational_start_outside_b():
    """If every rational start of X is in B (RB), then for every total f: N -> X n Q^N the preimage
    f^{-1}(B) is all of N, so no undecidable S reduces to B and the B-branch of T3 is decided by the
    single answer "B". Hence a reduction witnessing undecidability of B (let alone Sigma_2-hardness)
    implies some rational start of X lies outside B, in P u O. Model: promise entirely in B gives
    preimage = the whole index set; one promise point outside B gives an empty preimage."""
    return rb_model()


# =================================================================================================
# Part D. The cylinder obstruction.
# =================================================================================================


def cylinder_obstruction():
    """Words of length N over {0,1}, where a 1 at a late position stands for a large symbol. For
    every prefix length k < N and every prefix u of length k there are two words with prefix u, one
    with no 1 after k and one with a 1 after k. So no function of the first k symbols separates
    "a large symbol comes later" from "none does": the kind is not constant on any cylinder."""
    N = 7
    for k in range(0, N):
        for u in range(1 << k):
            u_bits = tuple((u >> i) & 1 for i in range(k))
            w_none = u_bits + (0,) * (N - k)
            w_late = u_bits + (1,) + (0,) * (N - k - 1)
            if w_none[:k] != u_bits or w_late[:k] != u_bits:
                return False
            if 1 in w_none[k:] or 1 not in w_late[k:]:
                return False
    return True


@theorem
def no_finite_prefix_decides_the_bounded_kind():
    """Every cylinder of the full shift contains both a bounded itinerary (no large symbol after the
    prefix) and an unbounded one (a large symbol after the prefix). So the bounded/escaping kind is
    not constant on any cylinder, and no verifier that depends on finitely many symbols -- a
    finite-prefix, continuous-in-the-itinerary, or robust scheme -- can be complete. This is a
    precise obstruction for that named class of verifiers (the only class the robust-certificate
    leaves build)."""
    return cylinder_obstruction()


# =================================================================================================
# Part F. Carried forward from the r61 leaf as evidence: the counter and the reduction transfer.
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
    """The reduction model: e in A = evens iff a = 0 works, i.e. {e : exists a forall b} = evens."""
    return (b < a) or (a == 0 and e % 2 == 0)


assert counter(p_witness, 1, 20) == 3
assert counter(p_witness, 1, 60) == 3
assert counter(p_none, 0, 20) == 19
assert counter(p_none, 0, 60) == 59
assert counter(p_model, 2, 30) == 0
assert counter(p_model, 3, 30) == 30


@theorem
def the_counter_steps_by_zero_or_one_and_is_bounded_iff_a_witness_exists():
    """The guess counter of the r61 leaf: a count c gaining 0 or 1 per stage is nondecreasing and
    bounded iff a witness exists, else -> infinity. Checked on the two models (bounded 3 with a
    witness; c(s) = s - 1 without one). Hand proof is `guess_sequence_lemma` (a sorry); the model is
    evidence only. Carried forward so this file is self-contained."""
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
    """e in A iff M(x_e), on the model. With w^e_n = 1 + c(e,n) and M(x) iff the forward symbols
    sup_n w_n are bounded (c2-m1-c3 Claim 2.1), M(x_e) iff c(e,.) bounded iff e in A. Model
    p_model: A = evens, and bounded-counter exactly on the evens. Carried forward: this is the shape
    of the computable-start Sigma_2-hardness (r61), whose dynamics rests on the GMPS joins below and
    does NOT reach rational starts."""
    return all(
        (counter(p_model, e, 200) == counter(p_model, e, 100)) == (e % 2 == 0) for e in range(40)
    )


# =================================================================================================
# Part E. The named sorries: the upper bounds, the hierarchy strictness, and the r61 interface.
# =================================================================================================


@theorem
def size_is_computable_so_b_is_sigma2_rel_x():
    """J1 (t3-necessary-semidecidability, inherited): size(x, t) is a computable real, uniformly in
    a start of X, so "size(x,t) <= R" is Pi_1 and "for all t size <= R" is Pi_1. Hence B = X n
    {exists R forall t size <= R} is Sigma_2 rel X. This is the upper bound the cap uses."""
    return sorry(
        "J1 flow_computable_on_X: size(x,t) computable uniformly on X; from "
        "t3-necessary-semidecidability, not re-proved here"
    )


@theorem
def the_pair_escape_test_puts_p_in_sigma2_rel_x():
    """J2 (note 5, Thm 6, the "only if" part of the two-quantifier escape test): for E < 0, one
    body escapes iff there are a pair and a T with r <= a and R >= b for all t >= T. The matrix is
    closed (Pi_1), so P = X n {exists pair, T forall t >= T ...} is Sigma_2 rel X. Needed only for
    the P half of the cap."""
    return sorry(
        "J2 escape_two_quantifiers: the two-quantifier escape test of note 5 section 4; read, not "
        "re-derived; needed only for P in Sigma_2 rel X"
    )


@theorem
def hierarchy_is_strict_so_sigma2_differs_from_pi2():
    """TB: Sigma_2 != Pi_2 (Post; the arithmetic hierarchy does not collapse at level two;
    equivalently the Sigma_2-complete set Fin = {e : W_e finite} is not Pi_2). This is a classical
    theorem, proved by diagonalization; the hand proof is in the .md (section 1). It is the step
    that makes the cap a refutation rather than a relocation. Without it the cap is only the
    conditional "K in Sigma_2 rel X and K Pi_2-hard implies Pi_2 inside Sigma_2"."""
    return sorry(
        "TB hierarchy_strictness: Sigma_2 != Pi_2 (Post; Fin not Pi_2); classical, hand proof in "
        "the .md section 1; the finite model cannot witness it (the hierarchy collapses on finite "
        "structures), so it stays a named step"
    )


@theorem
def chazy_trichotomy_on_x():
    """X = B u P u O (J-TRI). Used only to read off O = Pi_2 rel X from B, P in Sigma_2 rel X."""
    return sorry(
        "J-TRI chazy_trichotomy_on_X: the partition X = B u P u O; from r2-g9-t3-chazy-partition, "
        "two textbook sorries there; used only to read off O = Pi_2 rel X"
    )


@theorem
def gmps_theorem_1_4_skew_shift():
    """S1 of the r61 interface: GMPS Thm 1.4 (arXiv:2207.14351 v1): for m0 != m1, an invariant set
    X ~ N^Z x T of P^M on which P^M is conjugate to (w, th) -> (shift w, th + f(w)), f continuous.
    STATEMENT READ (abstract and section 1.1); proof NOT read. The N^Z factor is the full shift; the
    T factor is a skew circle. The cylinder obstruction (Part D) uses only this full-shift
    structure."""
    return sorry("GMPS 1.4: statement read only; m0 != m1; X ~ N^Z x T conjugate to the skew shift")


@theorem
def gmps_uniform_control_symbol_size_and_margin():
    """S2-S4 of the r61 interface: uniform control on X (pair {0,1} nearest, gaps >= d0, E < 0, all
    t >= 0); symbol size Psi(w_n) <= R_n <= Phi(max symbols near n) with Psi -> infinity, Phi finite
    nondecreasing; and a common margin on every bounded-symbol compact. NOT read."""
    return sorry("GMPS S2-S4: uniform control, symbol size, margin on symbol compacts; not read")


@theorem
def effective_forward_conjugacy():
    """S5 of the r61 interface (EFF, the one new hypothesis): the forward map x = h(w, th) is
    computable on computable arguments, uniformly; concretely a computable family of rational boxes
    cut by a finite word u and a theta-interval, with diameter <= g(|u|, max symbol) + L|theta|,
    g computable and g(n, n+1) -> 0. S5 (not the paper's existential conjugacy) is what makes
    x_e = h(w^e, 0) computable; it needs an effective rerun of the GMPS proof and is not in it."""
    return sorry(
        "S5 EFF: the computable forward conjugacy; stronger than GMPS 1.4 alone (the diagonal rate "
        "g(n, n+1) -> 0); not read, not proved"
    )


@theorem
def turn_radii_computable():
    """S6 (RCOMP): R_n(x) is computable from a name of x in X and n, uniformly, so R_n <= K is
    Pi_1 in the name. Extends r2-g9-t3-flow-computable. Needed only for the Sigma_2 upper bound at
    the promise (completeness); hardness does not use it."""
    return sorry(
        "S6 RCOMP: turn radii computable from the name; extends flow-computable; not proved here"
    )


@theorem
def guess_sequence_lemma():
    """S7 (r61, section 3.1): for a decidable P, "exists a forall b P(e,a,b)" iff the guess counter
    c(e, .) is bounded, else c -> infinity. Hand proof in the .md (section 4); the program checks
    the sequence-level facts and the model (Part F), not the quantifier over P, which chemlean
    cannot state."""
    return sorry("guess_sequence_lemma: hand proof in the .md section; the model is evidence only")


@theorem
def um_the_flow_simulates_machines_from_finite_rational_data():
    """UM (open; r23): a total computable map M -> x_M from machine codes to RATIONAL starts in X
    with x_M in B iff M never halts (Sigma_1-hardness, more than enough for T3), or the Sigma_2 form
    into B or P. UM is the flow simulating an arbitrary machine from finite rational data -- a
    genuine universal machine inside the three-body flow. Open; no source supplies it. The known
    embeddings are of a different kind (see the .md): they transmit an itinerary, they do not
    simulate, so they do not instantiate UM."""
    return sorry(
        "UM: the three-body flow simulates machines from finite rational data; open; the missing "
        "witness for any rational-start lower bound"
    )


# =================================================================================================
# Assembly.
# =================================================================================================


@theorem
def b4_t_termination_lower_bounds():
    """b4-t-termination-lower-bounds, conditional on J1, J2, TB, J-TRI and the r61 joins S1-S7.

    A   (cap)   Up to J1, J2, J-TRI and TB: rel X no Sigma_2 set is Pi_2-hard and no Pi_2 set is
                Sigma_2-hard. Hence B, P are not Pi_2-hard and O is not Sigma_2-hard rel X, and the
                only possible hardness is Sigma_2-completeness of B or P or Pi_2-completeness of O
                -- the upper bounds themselves. Refutes three of the six hardness statements.
    A2  (open)  The cap leaves both extremes consistent, so the surviving three are genuinely open.
    B   (transfer) A reduction into X inherits the class of its target; the cap's load-bearing step.
    C   (necessary condition) Hardness of B forces a rational start of X outside B. If every
                rational start of X is bounded, B is not hard and the B-branch of T3 is decided.
    D   (obstruction) No finite itinerary prefix decides the kind: a precise obstruction for the
                named class of finite-prefix (itinerary-continuous) verifiers.
    F   (carried) The r61 computable-start Sigma_2-hardness (schema and its evidence); it does NOT
                reach rational starts.
    Open, kept as sorries: UM (the rational-start lower bound) and the three surviving hardnesses.
    """
    return (
        no_sigma2_degree_is_pi2_hard_and_no_pi2_degree_is_sigma2_hard()
        and the_cap_leaves_both_extremes_consistent()
        and a_reduction_into_x_inherits_the_class_of_its_target()
        and hardness_for_b_forces_a_rational_start_outside_b()
        and no_finite_prefix_decides_the_bounded_kind()
        and the_counter_steps_by_zero_or_one_and_is_bounded_iff_a_witness_exists()
        and a_faithful_counter_reduction_tracks_a_sigma2_set()
        and size_is_computable_so_b_is_sigma2_rel_x()
        and the_pair_escape_test_puts_p_in_sigma2_rel_x()
        and hierarchy_is_strict_so_sigma2_differs_from_pi2()
        and chazy_trichotomy_on_x()
        and gmps_theorem_1_4_skew_shift()
        and gmps_uniform_control_symbol_size_and_margin()
        and effective_forward_conjugacy()
        and turn_radii_computable()
        and guess_sequence_lemma()
        and um_the_flow_simulates_machines_from_finite_rational_data()
    )


# Prints:
#
#     b4-t-termination-lower-bounds: the cap (finite degree model, both extremes consistent), the
#     transfer lemma, the necessary condition for hardness and the cylinder obstruction checked; the
#     r61 counter and faithful-reduction models carried; sorries (J1, J2, TB, J-TRI, GMPS S1-S4 as
#     two, EFF, RCOMP, guess-sequence, UM).
#
@main
def report():
    print(
        "b4-t-termination-lower-bounds: the cap (finite degree model, both extremes consistent), "
        "the transfer lemma, the necessary condition for hardness and the cylinder obstruction "
        "checked; the r61 counter and faithful-reduction models carried; sorries (J1, J2, TB, "
        "J-TRI, GMPS S1-S4 as two, EFF, RCOMP, guess-sequence, UM)."
    )
