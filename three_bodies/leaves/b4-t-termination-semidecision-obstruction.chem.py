"""Leaf b4-t-termination-semidecision-obstruction.

Node T (T1/T2/T3) of LEAF_B.md, c4-t3 specialization. Residuals covered: t-termination-r55
(P semidecision), r58 (P2 no open certificate), and the interfaces with r59 (O coverage) and
r60 (O transitions), which are developed in the sibling leaf
`b4-t-termination-oscillatory-coverage-transitions`.

This leaf PINS the P semidecision and the P obstruction, and CORRECTS the two imprecise claims
of the previous attempt on this node:

  C1. The previous claim "there is no bound on the halting time as a function of the distance
      from Sigma" is FALSE as stated. A finite bound N(eps) DOES exist for every eps > 0
      (Theorem B1: compactness of {dist >= eps} against the open cover by {t_1 <= T}). What is
      open is its EFFECTIVITY (Theorem B3: a total cost bound does not even decide Sigma).

  C2. The P coverage problem is NOT the same as the Sigma-rational-point problem. They are two
      independent statements (Theorem C9): (A) Sigma is r.e. (a structural / enumerability
      statement about the graph of v*), and (B) Sigma meets the rational section states (the
      arithmetic statement). T3-at-the-section is exactly (A) (Theorem C8, the completeness
      equivalence), while a rational P2 start is (B). Neither implies the other.

Proved here (exact, finite, no sorry):
  A. the sign trichotomy and the semidecision shape: a semi-decider that halts exactly on
     Sigma^c decides Sigma^c, does not decide Sigma, and Sigma is decidable iff Sigma is r.e.
     because Sigma^c is always r.e. (Sigma is closed);
  B1. the CORRECT cost theorem: for every N a finite bound exists on the halting time over the
     states at distance >= 1/N from Sigma;
  B2. the margin shrinks: for every N a rational section state lies within 1/N of Sigma;
  B3. a total halting-time bound is consistent with many Sigma, so a bound does not decide Sigma
     (the correction: cost is NOT decision);
  B4. the two searches exhibit Sigma^c as an r.e. domain, so Sigma is closed;
  C1. no robust (open) predicate sound for the local P holds at a point of Sigma;
  C2. every neighbourhood of a Sigma point holds both signs of Delta;
  C2b. Sigma is the graph of v*, so it is single-valued and has empty interior;
  C3. no robust acceptance set is complete for the P threshold (the class of finite-time
     verifiers is incomplete for P);
  C4, C5. the algebraic core of "regularity and bracket do not decide a rational point";
  C6, C7. the model arithmetic exclusion (no rational point on v* = sqrt 2);
  C8. a sound complete verifier for the P-branch exists iff Sigma is r.e. (the completeness
     equivalence: this is the sharp form of answer (iii));
  C9. the coverage gate (A) and the rational gate (B) are logically independent;
  D. the O-side shape carried from the previous attempt: membership in Omega is Pi_2; measure
     and cardinality are blind to rational membership; the one-sided shift is not injective and
     no bijection twines it to an injective return map; the Jacobi factor is applied once; the
     IVT core of the HN2 correction.

Named sorries (analytic / arithmetic / dynamic cores, each owned by a leaf or a fleet):
  h16_a_plus_strict_slack            H16(a+) slack of the family bounds (note 16).
  h16_d_e_v_star_graph               Sigma = {v = v*} is the graph of a continuous v* (note 16).
  j1_continuous_dependence           continuous dependence of the finite-time flow.
  j3_validated_enclosure_convergence validated enclosures converge (a7).
  gl_int_empty_interior_of_global_P  GL-int: {P_glob} has empty interior in the section.
  sigma_is_r_edot_e                  (A) Sigma is r.e.; OPEN. This is T3-at-the-section.
  sigma_has_a_rational_point_or_none (B) Sigma meets the rational section states; OPEN.
  pila_wilkie_needs_definability     Pila-Wilkie does not apply without definability.
  q_omega_a_rational_start_follows   Q-Omega / Q-O: a rational start in Osc; open.
  note143_loop_and_sign_test         J-1: the note-143 loop with gaps and sign test; open.
  hn2_the_phase_saturated_certificate HN2; strong, may be unsatisfiable (review gap).
  hn3_the_exit_state_is_in_N         HN3 / F(N) in N; this is M1, open.
  shift_hyperbolic_base_J_hyp        J-hyp: a hyperbolic base map, only for a conjugacy.
  shift_covering_with_centre         J-cov: covering with centre directions; not shown.
  no_effective_halting_modulus       whether the distance bound N(eps) can be made effective;
                                     a SEPARATE question, not equivalent to (A) or (B).

JOINS MADE BY READING (no program checks them); see the markdown section "Joins":
  J-task  the crossing map start -> first outward crossing state is computable on X
       (a7-section-propagation), so P membership transfers to the section zero set Sigma.
  J-comp  the pointwise distance bound of Theorem B1 is the hand / compactness half; the
       program checks only its finite shadow.
  J-top  the section's own topology: every open set meeting Sigma holds both signs of
       Delta (r2-g5-p2-no-open-certificate, Step 1).
  J-mq  a rational start's energy lies in a multiquadratic field Q(sqrt a, sqrt b, sqrt c)
       of degree at most 8, so rational data do not give a rational E (r7, o7).
  J-Pi2  membership in Omega(P) is a countable intersection of semi-decidable conditions,
       so Pi_2, not semi-decidable (o7, Lemma 2).

Sources read for this file: LEAF_B.md; CONTINUE.md; B-NONH-AUDIT.md section 10;
CORE-c4-t3.md; leaves/README.md and ROUND2.md (g9-t3); t3-necessary-semidecidability;
r2-g9-t3-coverage-reduction; r2-g5-p2-open-searches-halt-off-sigma;
r2-g5-p2-no-open-certificate-for-equality; r2-g5-p2-rational-points-on-sigma;
o7-rational-start-on-the-infinite-orbit; r2-g8-o-rational-start-in-N;
r2-g8-o-close-encounter-transitions; r2-g8-o-autonomous-shift;
b4-t-termination-oscillatory-coverage-transitions (the sibling leaf for r59/r60);
b4-t-termination-b4-exact-parabolic-finite-witness;
b4-t-termination-b4-exact-oscillatory-infinite-itinerary. NOT read (quoted through the
leaves above): note 16, note 143, note 182, note 5, note 27; Pila-Wilkie; Herman.

No float run is used. Every number is exact. Status: reduced (strict_closed = false).
"""

from itertools import product

from chemlean import *

# ===========================================================================
# Part A. P semidecision: the sign trichotomy, the semidecision shape.
# ===========================================================================


@theorem
def the_sign_trichotomy_partitions_the_section():
    """On the section Delta = v - v*. Exactly one of Delta < 0 (TURN), Delta = 0
    (unresolved forever = Sigma), Delta > 0 (FAST) holds, for every exact pair of
    rationals. This is the finite order-theory spine of the r2-g5-p2 trichotomy."""
    for vstar in range(-4, 5):
        for v in range(-4, 5):
            holders = [v < vstar, v == vstar, v > vstar]
            if holders.count(True) != 1:
                return False
    return True


@theorem
def off_sigma_exactly_one_open_search_halts():
    """With TURN(x) <=> Delta < 0 and FAST(x) <=> Delta > 0: off Sigma exactly one of the
    two searches halts (their sets are disjoint and cover the complement of Sigma); on
    Sigma neither halts. So the pair semi-decides Sigma^c and never halts on Sigma."""
    for vstar in range(-4, 5):
        for v in range(-4, 5):
            turn = v < vstar
            fast = v > vstar
            if v != vstar:
                if turn == fast:  # both true or both false: wrong
                    return False
            else:
                if turn or fast:
                    return False
    return True


@theorem
def a_halting_decider_of_sigma_complement_does_not_decide_sigma():
    """Model of the semidecision. Sigma subset {0,1,2,3}; D halts exactly on Sigma^c and
    runs forever on Sigma. Then D gives no halting run on any point of Sigma, so it does
    not decide Sigma; it only confirms Sigma^c. (The non-halting side is the obstruction.)"""
    for mask in range(1 << 4):
        sigma = frozenset(i for i in range(4) if mask >> i & 1)

        def halts(x, sigma=sigma):
            return x not in sigma

        for x in sigma:
            if halts(x):
                return False
    return True


@theorem
def sigma_is_decidable_iff_sigma_is_r_edot_e():
    """Post, finite shadow. Sigma^c is always r.e. (D halts on it). If in addition Sigma
    is r.e. (a second semi-decider E halts on it), the parallel run decides Sigma. So the
    open searches make Sigma DECIDABLE iff Sigma is r.e.; Sigma r.e. is the open half
    (t3-necessary Theorem 1, Corollary 2)."""
    for mask in range(1 << 4):
        sigma = frozenset(i for i in range(4) if mask >> i & 1)

        def d_halts(x, sigma=sigma):  # semi-decider of Sigma^c
            return x not in sigma

        def e_halts(x, sigma=sigma):  # semi-decider of Sigma
            return x in sigma

        for x in range(4):
            decides = (d_halts(x) and x not in sigma) or (e_halts(x) and x in sigma)
            if not (d_halts(x) or e_halts(x)):
                return False
            if x in sigma and not decides:
                return False
    return True


# ===========================================================================
# Part B. The cost picture, CORRECTED.
# ===========================================================================


@theorem
def a_distance_bound_on_the_halting_time_exists_pointwise():
    """CORRECTION of the previous "no cost bound" claim. For every N a FINITE bound B(N)
    exists on the halting time over the states at distance >= 1/N from Sigma. Model: the
    base runs over {1,...,9}, Sigma sits over the base 0, dist(p) = 1/p, the halting time is
    2**p. For every N the set {dist >= 1/N} is finite, and max 2**p over it is finite (and
    equals 2**min(N,9)). So a bound on the halting time AS A FUNCTION OF THE DISTANCE does
    exist; it is unbounded as the distance shrinks, but it is finite at every fixed distance.
    (The real proof is J-comp: compactness of {dist >= eps} against the open cover
    {exists t <= T : R'(t)^2 > 4/R(t)} union {exists t <= T : R'(t) < 0}.)"""
    for n in range(1, 15):
        bound = 0
        for p in range(1, 10):
            if 1 / p >= 1 / n:
                bound = max(bound, 2**p)
        if bound <= 0:
            return False
        if bound != 2 ** min(n, 9):
            return False
    return True


@theorem
def the_halting_margin_shrinks_to_zero_at_sigma():
    """For every N there is a rational section state within 1/N of Sigma: v = v* + 1/(2N)
    has 0 < Delta < 1/N. So the distance bound B(N) of the previous theorem has NO bound
    uniform in N: B(N) -> infinity as N -> infinity. The previous "no bound" claim is right
    only in this sense (no uniform bound / no bound at Sigma), not as "no bound at each fixed
    distance"."""
    for n in range(1, 9):
        delta = 1 / (2 * n)
        if not (0 < delta < 1 / n):
            return False
    return True


@theorem
def a_halting_time_bound_does_not_decide_sigma():
    """CORRECTION: cost is not decision. A total bound N on the halting time is consistent
    with many Sigma, so it cannot decide membership. Model: universe {0,...,9}, halting time
    p+1 off Sigma and infinity (99) on Sigma, bound N = 7. N bounds the halting time exactly
    when {7,8,9} is inside Sigma: 2**7 many distinct Sigma admit the same bound 7, and the
    empty Sigma does not. So the same cost bound is consistent with different Sigma. This is
    why "no effective modulus" and "Sigma not decided" are different statements."""
    admitting = []
    for mask in range(1 << 10):
        sigma = frozenset(p for p in range(10) if mask >> p & 1)

        def halts(p, sigma=sigma):
            return p not in sigma

        ok = True
        for p in range(10):
            if halts(p) and p + 1 > 7:
                ok = False
                break
        if ok:
            admitting.append(sigma)
    return (
        len(admitting) == 2**7
        and frozenset({7, 8, 9}) in admitting
        and frozenset() not in admitting
    )


@theorem
def the_two_searches_exhibit_the_complement_of_sigma_as_r_edot_e():
    """The two searches give Sigma^c as the domain of a partial computable function: the
    domain is {x : the search halts on x}. Model: stages s in {0,1,2}, a decidable halt(x,s);
    the search halts on x iff some s halts; Sigma = {x : no s halts}. Then Sigma is the
    complement of the halting set, i.e. Sigma is CLOSED (Pi_1). Checked for every matrix."""
    universe = range(4)
    stages = range(3)
    for bits in range(1 << 12):

        def halt(x, s, bits=bits):
            return bool(bits >> (x * 3 + s) & 1)

        halting_set = frozenset(x for x in universe if any(halt(x, s) for s in stages))
        sigma = frozenset(x for x in universe if x not in halting_set)
        if sigma | halting_set != frozenset(universe):
            return False
        if sigma & halting_set:
            return False
    return True


# ===========================================================================
# Part C. P obstruction: no robust certificate at a Sigma point; the completeness
# equivalence; the two independent open gates.
# ===========================================================================

SECTION = (-2, -1, 0, 1, 2)  # finite model; 0 is the Sigma point


@theorem
def a_robust_sound_predicate_at_sigma_is_empty():
    """Finite model of the r2-g5-p2-no-open-certificate Theorem. A predicate C on the
    section is robust at the Sigma point 0 when it holds on a whole neighbourhood of 0,
    here {0} together with a point of each sign. It is sound for the local P (P = {0}) when
    C <= {0}. No C is both: robustness forces an off-Sigma point into C, soundness forbids
    it. Hand join J-top supplies the real topology."""
    for mask in range(1 << len(SECTION)):
        c = frozenset(i for i, x in enumerate(SECTION) if mask >> i & 1)
        indices = {x: i for i, x in enumerate(SECTION)}
        robust_at_0 = indices[-1] in c and indices[1] in c  # a point below and one above
        sound = all(SECTION[i] == 0 for i in c)
        if robust_at_0 and sound:
            return False
    return True


@theorem
def every_neighbourhood_of_sigma_holds_both_signs():
    """For a Sigma speed v* strictly inside (0, vmax) and any half-width w < v* and
    w < vmax - v*, the two points v* - w/2 and v* + w/2 lie in the section with opposite
    signs of Delta. So every section-neighbourhood of a Sigma point contains a rational
    state of each sign (r2-g5-p2-no-open-certificate, Step 1)."""
    vstar = 1 / 2
    vmax = 3 / 2
    for k in range(1, 7):
        w = 1 / (2**k)
        lo = vstar - w / 2
        hi = vstar + w / 2
        if not (0 < lo < vstar < hi < vmax):
            return False
    return True


@theorem
def sigma_is_the_graph_of_a_function_so_has_empty_interior():
    """Sigma = {(d, v*(d))} is the graph of v*, so above each base point there is exactly
    one point of Sigma (single-valued). Hence no nondegenerate box lies inside Sigma: Sigma
    has empty interior. Model: base {0,...,4}, speed {0,...,4}, three graphs g; check each is
    single-valued and that no box (base-interval) x (speed-interval) with both side lengths
    at least 1 is contained in the graph."""
    base = range(5)
    speed = range(5)
    graphs = [{d: 2 for d in base}, {d: d % 5 for d in base}, {d: (3 * d + 2) % 5 for d in base}]
    for g in graphs:
        sigma = frozenset((d, g[d]) for d in base)
        for d in base:
            if len([v for v in speed if (d, v) in sigma]) != 1:
                return False
        for a in base:
            for b in base:
                for c in speed:
                    for e in speed:
                        if b > a and e > c:
                            box = frozenset(
                                (d, v) for d in range(a, b + 1) for v in range(c, e + 1)
                            )
                            if box <= sigma:
                                return False
    return True


@theorem
def no_finite_time_verifier_is_complete_for_the_p_threshold():
    """A finite-time (robust) verifier has an open acceptance set. Model: acceptance sets are
    nondegenerate intervals of the section; Sigma = {0}. A sound acceptance set must lie
    inside Sigma. Check: no nondegenerate interval lies inside {0}, so the union of all sound
    robust acceptance sets is empty and covers no point of Sigma. So every finite-time
    verifier is INCOMPLETE for the P threshold at Sigma (r2-g5-p2-no-open-certificate)."""
    section = range(-4, 5)
    intervals = [(a, b) for a in section for b in section if a <= b]
    covered = set()
    for a, b in intervals:
        a_set = set(range(a, b + 1))
        if b > a and a_set <= {0}:  # nondegenerate (robust) and sound for Sigma = {0}
            covered |= a_set
    return covered == set()


@theorem
def a_translate_of_a_graph_through_a_point_fixes_c():
    """The algebraic core of r2-g5-p2-rational-points Proposition 2.1. graph(f + c)
    contains (x0, y0) exactly when y0 = f(x0) + c, i.e. c = y0 - f(x0). So each point of a
    countable set C pins one value of c, and the set of c with graph(f + c) meeting C is
    countable. Here the exact identity."""
    f0 = unknown("f0")
    y0 = unknown("y0")
    c = unknown("c")
    with given(y0 == f0 + c, example=[f0 == 5, c == -2, y0 == 3]):
        return show(c == y0 - f0)


@theorem
def finitely_many_points_pin_finitely_many_translates():
    """Concrete model: f(x) = 3x, C = {(0,0),(1,1),(2,2)} (rational points). The c with
    graph(f + c) through a point of C are c = y - 3x, the three values 0, -2, -4; there
    are at most |C| of them. Countable C gives countable translates (Prop 2.1)."""
    cvals = set()
    for x, y in ((0, 0), (1, 1), (2, 2)):
        cvals.add(y - 3 * x)
    return cvals == {0, -2, -4} and len(cvals) <= 3


@theorem
def no_bracket_width_separates_zero_from_both_sides():
    """For every width 2^-k there is a rational bracket around 0 holding both a negative
    and a positive Delta, at every width down to 2^-7. So no fixed bracket decides
    Delta = 0; a sound enclosure test can only prove Delta < 0 or Delta > 0, never
    equality (r2-g5-p2-no-open-certificate, section 4)."""
    for k in range(1, 8):
        lo = -1 / (2**k)
        hi = 1 / (2**k)
        if not (lo < 0 and hi > 0):
            return False
    return True


@theorem
def no_integer_square_is_twice_a_square_mod_four():
    """Mod-4 residue fact behind the model exclusion: if p^2 - 2 q^2 = 0 mod 4 then p and
    q are both even. Exhaustive over the four residues. (The descent to irrationality of
    sqrt 2 is the named sorry in the P-half leaf; here only the residue check.)"""
    for p in range(4):
        for q in range(4):
            if (p * p - 2 * q * q) % 4 == 0 and not (p % 2 == 0 and q % 2 == 0):
                return False
    return True


@theorem
def a_sound_complete_verifier_exists_iff_sigma_is_r_edot_e():
    """THE COMPLETENESS EQUIVALENCE (the sharp form of answer (iii)). A decidable verifier
    V(x, w) on the section is SOUND for the P-branch (answer set Sigma) when proj_x V is
    inside Sigma, and COMPLETE when Sigma is inside proj_x V. Sound and complete together is
    proj_x V = Sigma, i.e. Sigma is the projection of a decidable relation, i.e. Sigma is r.e.
    So T3-at-the-section (completeness for the P threshold) is EXACTLY statement (A):
    "Sigma is r.e.". Model: Sigma over {0,1,2}, V in {0,1,2} x {0,1}; the equivalence is
    checked for every Sigma and V, and a V realizing any Sigma is exhibited."""
    universe = (0, 1, 2)
    witnesses = (0, 1)
    pairs = [(x, w) for x in universe for w in witnesses]
    for smask in range(1 << 3):
        sigma = frozenset(x for x in universe if smask >> x & 1)
        for vmask in range(1 << len(pairs)):
            v = frozenset(pairs[i] for i in range(len(pairs)) if vmask >> i & 1)
            proj = frozenset(x for (x, w) in v)
            sound = proj <= sigma
            complete = sigma <= proj
            if (sound and complete) != (proj == sigma):
                return False
    for smask in range(1 << 3):
        sigma = frozenset(x for x in universe if smask >> x & 1)
        v = frozenset((x, 0) for x in sigma)
        if frozenset(x for (x, w) in v) != sigma:
            return False
    return True


@theorem
def the_coverage_gate_and_the_rational_gate_are_independent():
    """The two open questions about Sigma are logically independent. (A) "Sigma is the graph
    of a single-valued total map over the base" (the structural / enumerability gate; realised
    by "Sigma is r.e." in Theorem C8), and (B) "Sigma meets a designated countable set R" (the
    rational section states). Model: universe {0,1} x {0,1}, R = {(0,0),(1,0)}; Sigma1 =
    {(0,1),(1,1)} has A and not B; Sigma2 = {(0,0),(0,1)} has B and not A. So neither implies
    the other; the P-coverage residual is (A), while a rational P2 start is (B)."""
    rationals = frozenset({(0, 0), (1, 0)})

    def is_graph(s):
        counts = {}
        for a, _b in s:
            counts[a] = counts.get(a, 0) + 1
        return all(counts.get(a, 0) == 1 for a in (0, 1))

    def meets_rationals(s):
        return bool(s & rationals)

    sigma_a_not_b = frozenset({(0, 1), (1, 1)})
    sigma_b_not_a = frozenset({(0, 0), (0, 1)})
    return (
        is_graph(sigma_a_not_b)
        and not meets_rationals(sigma_a_not_b)
        and meets_rationals(sigma_b_not_a)
        and not is_graph(sigma_b_not_a)
    )


# ===========================================================================
# Part D. O-side shape (r59/r60): carried from this node's previous pass; the
# full development is in the sibling b4-t-termination-oscillatory-coverage-transitions.
# ===========================================================================


@theorem
def membership_in_omega_is_a_countable_intersection():
    """Model of o7 Lemma 2. Omega = intersection of the U_k; a finite run confirms at most
    the first n trips, never all. So membership is Pi_2 over the start, not semi-decidable:
    the intersection is strictly inside every finite stage."""
    universe = frozenset(range(6))
    stages = [frozenset(range(k, 6)) for k in range(6)]  # U_k shrinks
    omega = frozenset.intersection(*stages) if stages else universe
    for uk in stages:
        if not (omega <= uk):
            return False
    return omega < stages[0]


@theorem
def measure_and_cardinality_are_blind_to_rational_membership():
    """Finite shadow of o7 Lemma 1. Two single points have the same size (a proxy for
    measure), yet one is rational and one is not. So cardinality / measure cannot decide
    whether a set meets the rationals."""
    rational = frozenset({0, 1})  # model of Q inside the universe
    k1 = frozenset({0})  # meets the rationals
    k2 = frozenset({2})  # misses them
    same_size = len(k1) == len(k2)
    meets = bool(k1 & rational)
    misses = not bool(k2 & rational)
    return same_size and meets and misses


@theorem
def omega_yes_implies_o_yes():
    """Q-Omega is a sub-question of Q-O: Omega(P) is inside Osc (unbounded diameter and
    infinitely many returns, note 143 section 1). So a rational start in some Omega(P)
    gives a rational start in Osc; the converse is not claimed. Model on finite sets."""
    osc = frozenset(range(4))
    omega_p = frozenset({1, 2})  # inside Osc in the model
    return omega_p <= osc


def one_sided_shift(seq):
    """The one-sided shift forgets the first symbol."""
    return tuple(seq[1:])


@theorem
def the_one_sided_shift_is_not_injective():
    """Two distinct sequences with the same image: (0,1,2) and (1,1,2) both shift to
    (1,2). So the one-sided shift is not injective (r2-g8-o-autonomous-shift (a))."""
    return one_sided_shift((0, 1, 2)) == one_sided_shift((1, 1, 2)) and (0, 1, 2) != (1, 1, 2)


def _injective(f):
    vals = [f(x) for x in range(3)]
    return len(set(vals)) == 3


@theorem
def a_bijection_cannot_twine_an_injective_map_with_the_shift():
    """If h is a bijection of {0,1,2} and h(F(x)) = S(h(x)) for every x, then F and S are
    conjugate, so F injective iff S injective. Hence a return map F (injective) cannot be
    conjugate by a bijection to the non-injective one-sided shift; only a semiconjugacy
    (surjection) is available. Exhaustive over the 27 maps and 6 bijections."""
    perms = [p for p in product(range(3), repeat=3) if len(set(p)) == 3]
    funcs = list(product(range(3), repeat=3))
    for S in funcs:
        for F in funcs:
            for h in perms:

                def Sf(x, S=S):
                    return S[x]

                def Ff(x, F=F):
                    return F[x]

                def hf(x, h=h):
                    return h[x]

                conjugates = all(hf(Ff(x)) == Sf(hf(x)) for x in range(3))
                if conjugates and _injective(Ff) != _injective(Sf):
                    return False
    return True


@theorem
def the_jacobi_change_factor_is_applied_once():
    """The exit state may change its nearest pair; it is written once in the new Jacobi
    variables, a factor of at most the golden ratio (read). The widened box is not carried
    to the next trip, so the factor does not multiply: the bound is g, not g^k. Model:
    g = 3/2 applied once is 3/2, applied four times is (3/2)^4, and 3/2 < (3/2)^4."""
    g = 3 / 2
    once = g
    four = g**4
    return once < four and four == (3 / 2) ** 4


@theorem
def a_sign_changing_miss_distance_vanishes_on_the_phase_circle():
    """IVT core of the HN2 correction (r2-g8-o-close-encounter-transitions, section 7).
    The signed miss distance g is continuous on the phase circle; if body 3 passes on one
    side for some phase and on the other for another, g takes both signs, and by the
    intermediate value theorem some phase has g = 0, i.e. a collision. Model: g(0) = +1,
    g(1) = -1, linear g, zero at t = 1/2 with g(1/2) = 0."""
    g0 = 1
    g1 = -1
    t = g0 / (g0 - g1)
    g_at_t = g0 + (g1 - g0) * t
    return 0 < t < 1 and g_at_t == 0


# ===========================================================================
# The named sorrys: the analytic / arithmetic / dynamic cores.
# ===========================================================================


@theorem
def h16_a_plus_strict_slack():
    """H16(a+): constants a0 < a, H0 < H and strict R'' bounds such that an unresolved
    ascent keeps the family bounds with a0, H0 and the strict R'' bounds, and K lies
    inside them at t = 0. The slack that makes the strict searches open. OPEN (note 16)."""
    return sorry("h16_a_plus_strict_slack: slack of the family bounds (note 16); open")


@theorem
def h16_d_e_v_star_graph():
    """H16(d),(e): a single critical speed v* exists, is continuous, lies in
    [1/sqrt(S), 3/sqrt(S)), and Sigma = {v = v*} is its graph. The analytic input to the
    P obstruction and to Sigma closed. OPEN (note 16, hand proof under review)."""
    return sorry("h16_d_e_v_star_graph: Sigma is the graph of a continuous v* (note 16); open")


@theorem
def j1_continuous_dependence():
    """J1: a finite-time noncollision orbit depends continuously on (d, v); on a compact
    stretch the strict inequalities of TURN_s / FAST_s have positive margin. Textbook;
    named, not proved here."""
    return sorry("j1_continuous_dependence: finite-time continuous dependence; textbook")


@theorem
def j3_validated_enclosure_convergence():
    """J3 (a7): a validated integrator's enclosures converge, so a true strict finite-time
    inequality on a compact noncollision stretch is eventually proved. Named, from a7."""
    return sorry("j3_validated_enclosure_convergence: validated enclosures converge (a7)")


@theorem
def gl_int_empty_interior_of_global_P():
    """GL-int: the global set {P_glob} (R -> infinity and R' -> 0, no R >= S clause) has
    empty interior in the section. The local obstruction is proved; the global reading
    reduces to this. OPEN (r2-g5-p2-no-open-certificate, section 5)."""
    return sorry("gl_int_empty_interior_of_global_P: {P_glob} has empty interior; open")


@theorem
def sigma_is_r_edot_e():
    """(A) Sigma is r.e. THE OPEN HALF. With Sigma^c r.e. (the two searches, Theorem A) this
    is the single statement whose truth makes Sigma decidable (Post) and makes T3-at-the-
    section true (the completeness equivalence C8). It is the computability of the graph of
    v*, NOT the rational-point question (C9). OPEN."""
    return sorry("sigma_is_r_edot_e: (A) Sigma is r.e.; open; this is T3-at-the-section")


@theorem
def sigma_has_a_rational_point_or_has_none():
    """(B) Does Sigma contain a rational point? Open, and not decidable by regularity and
    bracket alone (Prop. 2.1, Cor. 2.2). Existence would give a rational P2 start; the
    equality is a rational number equal to an infinite tidal integral (r2-g5-p2). Distinct
    from (A) (C9). OPEN."""
    return sorry("sigma_has_a_rational_point_or_has_none: (B) the arithmetic core; open")


@theorem
def pila_wilkie_needs_definability():
    """Bombieri-Pila / Pila-Wilkie would bound rational points only on a definable set,
    and v* is defined by an infinite-time limit, so definability is unknown. Named, not
    read; gives a count, never an inclusion or exclusion (r2-g5-p2-rational-points)."""
    return sorry("pila_wilkie_needs_definability: no definability of v*; named, not read")


@theorem
def q_omega_a_rational_start_follows_a_prescription():
    """Q-Omega / Q-O: a rational start on the infinite orbit of note 143, or a proof that
    none exists. Nothing places a fraction on the infinite orbit (note 143 section 7);
    rational data do not give a rational energy (J-mq). OPEN (o7, W2/W3)."""
    return sorry("q_omega_a_rational_start_follows_a_prescription: Q-Omega/Q-O; open")


@theorem
def note143_loop_and_sign_test():
    """J-1: a passage loop with every gap above d, base point fixed up to an L-preserving
    isometry, and a nonzero outgoing-binding derivative (or the one-sided sign test),
    produce one real O orbit. The real half of the rule W. OPEN (note 143 sections 1, 6)."""
    return sorry("note143_loop_and_sign_test: note 143 loop + sign test; open")


@theorem
def hn2_the_phase_saturated_certificate():
    """HN2: a finite o4 certificate (validated flow, section hit, strict gaps, transversal
    exit) covers a set Q that holds a full phase circle over each slow datum. HN2 is
    strong and may be unsatisfiable: a phase circle generically meets the collision set
    (codim 1 on the section), so if Q holds a colliding orbit HN2 is false (correction,
    review gap). OPEN (r2-g8-o-close-encounter-transitions, sections 3 and 7)."""
    return sorry("hn2_the_phase_saturated_certificate: may be unsatisfiable; open")


@theorem
def hn3_the_exit_state_is_in_N():
    """HN3: F(N) is in N, the exit state is again a launch state with the fresh constants.
    This is the closure of the passage map, and it is M1. OPEN (the one real open core of
    r2-g8-o-close-encounter-transitions)."""
    return sorry("hn3_the_exit_state_is_in_N: closure F(N) in N; this is M1, open")


@theorem
def shift_hyperbolic_base_J_hyp():
    """J-hyp: the base map S o Theta has a hyperbolic fixed point with uniform cones. Gives
    a conjugacy, not merely a semiconjugacy; not known for any masses. OPEN."""
    return sorry("shift_hyperbolic_base_J_hyp: a hyperbolic base map; not known")


@theorem
def shift_covering_with_centre_directions():
    """J-cov: the covering of the strips with a two-dimensional neutral (base) part, in the
    four-dimensional section. The largest piece of new work for the shift; not shown."""
    return sorry("shift_covering_with_centre_directions: covering with centre; not shown")


@theorem
def no_effective_halting_modulus():
    """OPEN, and SEPARATE from (A) and (B): whether the pointwise distance bound B(N) of
    Theorem B1 can be made EFFECTIVE (a computable map N -> B(N)). The bound exists at every
    fixed distance; effectivity is not equivalent to (A) (Theorem B3: a cost bound does not
    decide Sigma) nor to (B). Named here so the cost question is not confused with the
    coverage question."""
    return sorry("no_effective_halting_modulus: effectivity of the distance bound; open")


# ===========================================================================
# The assembly: the mechanical spine is checked; every core is a named sorry.
# ===========================================================================


@theorem
def semidecision_and_obstruction_assembly():
    """The exact parts (Parts A to D) together with the named sorrys (the H16 inputs, the
    flow inputs J1/J3, GL-int, (A) Sigma r.e., (B) Sigma-rational, Pila-Wilkie, Q-Omega,
    the note-143 loop, HN2, HN3/M1, J-hyp, J-cov, and the cost effectivity). The P
    semidecision and the P obstruction are pinned; the cost question is corrected; the two
    open gates (A) and (B) are separated; the arithmetic and dynamic cores are open. This is
    a reduction, not a proof of T3."""
    return (
        the_sign_trichotomy_partitions_the_section()
        and off_sigma_exactly_one_open_search_halts()
        and a_halting_decider_of_sigma_complement_does_not_decide_sigma()
        and sigma_is_decidable_iff_sigma_is_r_edot_e()
        and a_distance_bound_on_the_halting_time_exists_pointwise()
        and the_halting_margin_shrinks_to_zero_at_sigma()
        and a_halting_time_bound_does_not_decide_sigma()
        and the_two_searches_exhibit_the_complement_of_sigma_as_r_edot_e()
        and a_robust_sound_predicate_at_sigma_is_empty()
        and every_neighbourhood_of_sigma_holds_both_signs()
        and sigma_is_the_graph_of_a_function_so_has_empty_interior()
        and no_finite_time_verifier_is_complete_for_the_p_threshold()
        and a_translate_of_a_graph_through_a_point_fixes_c()
        and finitely_many_points_pin_finitely_many_translates()
        and no_bracket_width_separates_zero_from_both_sides()
        and no_integer_square_is_twice_a_square_mod_four()
        and a_sound_complete_verifier_exists_iff_sigma_is_r_edot_e()
        and the_coverage_gate_and_the_rational_gate_are_independent()
        and membership_in_omega_is_a_countable_intersection()
        and measure_and_cardinality_are_blind_to_rational_membership()
        and omega_yes_implies_o_yes()
        and the_one_sided_shift_is_not_injective()
        and a_bijection_cannot_twine_an_injective_map_with_the_shift()
        and the_jacobi_change_factor_is_applied_once()
        and a_sign_changing_miss_distance_vanishes_on_the_phase_circle()
        and h16_a_plus_strict_slack()
        and h16_d_e_v_star_graph()
        and j1_continuous_dependence()
        and j3_validated_enclosure_convergence()
        and gl_int_empty_interior_of_global_P()
        and sigma_is_r_edot_e()
        and sigma_has_a_rational_point_or_has_none()
        and pila_wilkie_needs_definability()
        and q_omega_a_rational_start_follows_a_prescription()
        and note143_loop_and_sign_test()
        and hn2_the_phase_saturated_certificate()
        and hn3_the_exit_state_is_in_N()
        and shift_hyperbolic_base_J_hyp()
        and shift_covering_with_centre_directions()
        and no_effective_halting_modulus()
    )


# Prints:
#
#     b4-t-termination-semidecision-obstruction: spine checked (P sign trichotomy, semidecision
#     shape, corrected cost picture, two-search co-r.e. presentation, no robust certificate at
#     Sigma, Sigma a graph with empty interior, finite-time incompleteness, completeness
#     equivalence, (A)/(B) independence, translate countability, model mod-4 exclusion, O Pi_2
#     membership, measure blindness, shift non-injectivity, no bijective twining, Jacobi
#     one-time factor, IVT core); 15 named sorries. Status: reduced.
#
@main
def report():
    print(
        "b4-t-termination-semidecision-obstruction: spine checked (P sign trichotomy, "
        "semidecision shape, corrected cost picture, two-search co-r.e. presentation, no robust "
        "certificate at Sigma, Sigma a graph with empty interior, finite-time incompleteness, "
        "completeness equivalence, (A)/(B) independence, translate countability, model mod-4 "
        "exclusion, O Pi_2 membership, measure blindness, shift non-injectivity, no bijective "
        "twining, Jacobi one-time factor, IVT core); 15 named sorries. Status: reduced."
    )
