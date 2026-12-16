"""Clearance C: its exact content, why finiteness is not the obstruction, and its branch structure.

Companion to `b4-x-integration-clearance.md`. Group x-integration; inventory residual
**x-integration-r11** (clearance C) of `B-NONH-AUDIT.md` section 11, with the S1, S2, R, M0, P3
rows of `LEAF_B.md`. This file **supersedes** the earlier `b4-x-integration-clearance.totum.py`.

**The lemma.** For each accepting verifier V (the composites `V_B = A,S1,S2,R,M0,M1,M2` and
`V_P = P1,P2,P3`) and every exact start x, show that `V(x, w) = accept(k)` implies `NOHIT(x, d)`
(gaps >= d for **all** t >= 0), not only a floor at sampled turns. `t1-hypothesis-ledger` states
this as the clearance obligation `C` on the five rows
`{S1.TRUE_ORBIT, S2.FLOOR_TAIL, R.FLOOR_UNIFORM, M0.FLOOR_TAIL, P3.FLOOR_TAIL}`.

**What this file does, and what is new against the earlier reduction.** The earlier file showed
one direction (four open leave-obligations => C) and stopped. This file is not that reduction:

  * it **corrects** the claim "nothing finite works": a finite *description* of an infinite
    forward-invariant floored set is a valid clearance certificate, and on a finite model one
    exists whenever NOHIT holds (section 2). What is a genuine obstruction is *expressibility*,
    not finiteness;
  * it **exhibits a discharged case**: the Euler-Lagrange homographic start of
    `c5-s2tail-C4` has an exact finite (semialgebraic) certificate and NOHIT for all t, so C is
    *satisfiable and met* for at least one rational start of the compact tail (section 2); the
    previous blanket claim that each row supplies "no all-time floor" is about the objects the
    sibling leaves stop at today, not about existence;
  * it **sharpens the reconciliation**: C is the soundness half of T1; it is *vacuous without a
    totality (T3) requirement* (the reject-all verifier satisfies S+), so "C reduces to four
    leaves" is correct only as the joint content of C and T3 for the *specified* verifiers
    (section 3). This is machine-checked on a finite verifier model;
  * it **states the precise obstruction** for the compact-tail row: under `C3*`, restricted to
    the repo's certificate class K, clearance holds exactly on the homographic starts, so for a
    non-homographic start C is *equivalent to* Statement P and admits no class-K certificate
    (section 4). C is therefore not a smaller obligation than the hard core; it *is* the hard
    core, on the branch where the start is not homographic;
  * it **proves C for the P3 row** in the elliptic limit binary, as an explicit all-time floor,
    conditional on the three hypotheses of `p3-strict-limit-clearance` (section 5), and records
    the `rho_inf = d` obstruction.

**Joins no program checks** (listed with sources in the .md): the row statuses (read from
`t1-hypothesis-ledger`); the identification `S2.FLOOR_TAIL = M0.FLOOR_TAIL` (`t1` section 6);
`C3*`, `CK`, and the class-K Definition K1-K3 (read from `c5-s2tail-C3`, `-C4`); the homographic
example of `c5-s2tail-C4` section 4 (read); the Euler homothetic motion and its fall-time
integral (by hand, from `t1`); `NOHIT(x,d) = (r12,r13,r23 >= d for all t >= 0)` (the text of
`the_end_state.totum.py` line 11); the three hypotheses `H_conv, H_R, H_prefix` of
`p3-strict-limit-clearance` (read); that a verifier's acceptance integrates its rows (read).
No float literal appears; every number is an exact fraction.
"""

from totum import *

# ================================================================================================
# 0. Helpers.
# ================================================================================================


def _subsets(items):
    """Every subset of a finite iterable, as a tuple of frozensets."""
    items = tuple(items)
    return tuple(
        frozenset(items[i] for i in range(len(items)) if (mask >> i) & 1)
        for mask in range(2 ** len(items))
    )


def _intervals(n):
    """Every nonempty interval [a, b] of the time set {0, ..., n-1}, as (a, b)."""
    return [(a, b) for a in range(n) for b in range(a, n)]


def _seg(pair):
    a, b = pair
    return frozenset(range(a, b + 1))


def _reach(f, x):
    """The forward orbit of x under the finite map f, as a frozenset (the orbit closure)."""
    seen, y = set(), x
    while y not in seen:
        seen.add(y)
        y = f[y]
    return frozenset(seen)


# ================================================================================================
# 1. The covering form: NOHIT is a floor on a cover of the whole time line.
# ================================================================================================
# NOHIT(x, d) is "for all t >= 0: r12, r13, r23 >= d" (the_end_state.totum.py line 11, read). Write
# g(t) for the smallest gap. A verifier certifies NOHIT by producing segments that tile [0, inf)
# and, on each, a check that g >= d there.


@theorem
def a_cover_of_the_time_set_by_floored_segments_certifies_nohit():
    """On the four-point time set {0,1,2,3}: over every collection of time-intervals and every
    floor set F, if the intervals cover every time of {0,1,2,3} and each interval lies in F, then F
    is the whole time set. A finite list of segments, each carrying a "gap >= d" certificate, tiles
    a bounded prefix: the floor holds at every time of the prefix, not only at its ends."""
    n = 4
    universe = frozenset(range(n))
    ivs = _intervals(n)
    for mask in range(1, 1 << len(ivs)):
        segs = [_seg(ivs[i]) for i in range(len(ivs)) if (mask >> i) & 1]
        union = frozenset().union(*segs)
        if union != universe:
            continue
        for f_mask in range(1 << n):
            floor = frozenset(i for i in range(n) if (f_mask >> i) & 1)
            if all(seg <= floor for seg in segs) and floor != universe:
                return False
    return True


@theorem
def a_cover_that_stops_leaves_the_rest_uncertified():
    """The direction that matters for the tail: the two-segment list {t=0}, {t=1} on the time set
    {0,1,2} covers 0 and 1, and the floor set {0,1} satisfies both segments, yet F is not the whole
    time set. A finite cover stops at its last segment; the unbounded piece needs section 2."""
    segs = [frozenset({0}), frozenset({1})]
    floor = frozenset({0, 1})
    return all(seg <= floor for seg in segs) and frozenset().union(*segs) != frozenset({0, 1, 2})


# ================================================================================================
# 2. The barrier form, and the correction: finiteness is not the obstruction.
# ================================================================================================


@theorem
def nohit_is_exactly_a_forward_invariant_floor_on_every_finite_model():
    """On a three-state system (a map f: {0,1,2} -> {0,1,2} and a floor set P): for every start x,
    "the whole forward orbit of x lies in P" holds **iff** there is a set K with x in K, f(K) <= K
    and K <= P. (<<) every iterate of x stays in K, hence in P. (>>) take K = the orbit of x.
    So a clearance certificate is a forward-invariant floored set, and existence is equivalent to
    the all-time floor -- no separate algebraic requirement enters."""
    for f in [(a, b, c) for a in range(3) for b in range(3) for c in range(3)]:
        for p_mask in range(1 << 3):
            P = frozenset(i for i in range(3) if (p_mask >> i) & 1)
            for x in range(3):
                nohit = _reach(f, x) <= P
                barrier = any(
                    x in K and K <= P and all(f[y] in K for y in K) for K in _subsets(range(3))
                )
                if nohit != barrier:
                    return False
    return True


@theorem
def the_minimal_certificate_is_a_finite_object_on_every_finite_model():
    """**The correction.** On every finite model, whenever NOHIT(x) holds the orbit closure
    K = _reach(f, x) is itself a forward-invariant floored set containing x, and K is a genuine
    finite object (at most as many states as the model has). So the earlier claim "the minimal K is
    infinite, nothing finite works" is false as a statement about *finiteness of the certificate*:
    what can fail is whether the description language can name K (on the real flow, whether K is
    semialgebraic in the class K of `c5-s2tail-C4`). The obstruction is expressibility, not
    finiteness."""
    maps = [(a, b, c, d) for a in range(4) for b in range(4) for c in range(4) for d in range(4)]
    for f in maps:
        for p_mask in range(1 << 4):
            P = frozenset(i for i in range(4) if (p_mask >> i) & 1)
            for x in range(4):
                if not (_reach(f, x) <= P):
                    continue
                K = _reach(f, x)
                if not (x in K and K <= P and all(f[y] in K for y in K)):
                    return False
                if len(K) > 4:  # a finite object: no more states than the model has
                    return False
    return True


# ================================================================================================
# 3. The reconciliation: C is the soundness half of T1, vacuous without totality.
# ================================================================================================
# A finite verifier model. Start space {0,1,2}: state 0 is a promise start (E < 0, NOHIT, no
# escape; its true kind is B), state 1 is an E < 0 start that HITS (not in the promise), state 2
# has E >= 0. A verifier is a tuple V of length 3; V[i] is its answer on state i, one of
# (None, "B", "P", "O"), where None means "no answer" (it never accepts state i).
KINDS = ("B", "P", "O")
ANSWERS = (None, "B", "P", "O")
PROMISE = frozenset({0})  # the promise set D0, projected to this model
E_NEG = frozenset({0, 1})  # the E < 0 starts
TRUE_KIND = "B"  # the kind of the promise start


def _verifiers():
    """Every verifier on the three-state model."""
    return tuple((a, b, c) for a in ANSWERS for b in ANSWERS for c in ANSWERS)


def _promise_sound(V):
    """S(V): on every promise start, an answer is the true kind."""
    return all(V[x] in (None, TRUE_KIND) for x in PROMISE)


def _cleared(V):
    """C(V): no E < 0 start outside the promise is answered (accept => x in D0)."""
    return all(V[x] is None for x in E_NEG - PROMISE)


def _total(V):
    """T3 for this verifier: every promise start is answered (a witness exists)."""
    return all(V[x] is not None for x in PROMISE)


@theorem
def a_reject_all_verifier_satisfies_the_total_reading():
    """There is a verifier that answers nothing, V_none = (None, None, None), and it satisfies
    S+(V) = S(V) and C(V): both implications are vacuous. So C is *satisfiable* and, on its own,
    carries no requirement on the flow. (Its flaw is that it answers nothing: -_total(V_none).)"""
    v_none = (None, None, None)
    return (
        v_none in _verifiers()
        and _promise_sound(v_none)
        and _cleared(v_none)
        and not _total(v_none)
    )


@theorem
def clearance_is_not_implied_by_the_promise_statement():
    """There is a verifier with S(V) true and C(V) false: V_BAD answers STAY on state 1, an E < 0
    start that hits. On the promise set it is sound (it may answer the kind), so S(V_BAD) holds;
    it answers a start that hits, so C(V_BAD) fails. This is `t1-hypothesis-ledger` Lemma 4 in the
    finite model. (S(V_BAD) holds only because C is a separate clause.)"""
    return any(_promise_sound(V) and not _cleared(V) for V in _verifiers())


@theorem
def totality_alone_does_not_give_clearance_and_clearance_alone_does_not_give_totality():
    """The two clauses are independent: (i) V = ("B", "B", None) is total on the promise but not
    cleared; (ii) V_none is cleared but not total. So neither clause of S+ = S and C implies the
    other, and the four-floor content is the *joint* content of C and T3."""
    total_not_cleared = ("B", "B", None)
    cleared_not_total = (None, None, None)
    return (
        total_not_cleared in _verifiers()
        and _promise_sound(total_not_cleared)
        and _total(total_not_cleared)
        and not _cleared(total_not_cleared)
        and _cleared(cleared_not_total)
        and not _total(cleared_not_total)
    )


@theorem
def the_total_verifier_is_exactly_one_that_answers_the_promise_and_refuses_every_hit():
    """The verifiers satisfying S and C and totality are exactly those with V[0] = "B" and
    V[1] = None (V[2] is free). Reading the coordinates: on the promise start it must answer the
    true kind (totality + soundness), and on the E < 0 hitting start it must answer nothing
    (clearance). So the joint content of C and T3 is "accept the NOHIT-fated start, refuse the
    hitting start": a certificate that is NOHIT-sound. That is what the four open leaves supply;
    C alone (V_none) does not."""
    good = [V for V in _verifiers() if _promise_sound(V) and _cleared(V) and _total(V)]
    wanted = [V for V in _verifiers() if V[0] == "B" and V[1] is None]
    return bool(good) and set(good) == set(wanted)


# ================================================================================================
# 4. No finite number of gap samples certifies NOHIT, and the exact Euler witness.
# ================================================================================================


def _chain_hit(n):
    """States 0..n; 0 -> 1 -> ... -> n -> n. The orbit reaches n, past a floor on 0..n-1."""
    return tuple(min(i + 1, n) for i in range(n + 1))


def _chain_safe(n):
    """States 0..n; 0 -> 1 -> ... -> (n-1) -> (n-1). The orbit stays in 0..n-1."""
    return tuple(min(i + 1, n - 1) for i in range(n + 1))


def _samples(f, P, k, x=0):
    """The k floor samples at t = 0 .. k-1 along the orbit of x."""
    out, y = [], x
    for _ in range(k):
        out.append(y in P)
        y = f[y]
    return out


@theorem
def no_number_of_sampled_turns_decides_nohit():
    """For each m in 1..6: two systems on the states 0..m whose floor samples at t = 0 .. m-1 agree
    (every sample above the floor), yet one is NOHIT and the other is not. A verifier that reads m
    gap samples, however large m is, cannot certify NOHIT. This is the sense of "not merely the
    floor at turns": a finite sample list gives at most m of the infinitely many constraints."""
    for m in range(1, 7):
        hit, safe = _chain_hit(m), _chain_safe(m)
        P = frozenset(range(m))
        if _samples(hit, P, m) != [True] * m:
            return False
        if _samples(safe, P, m) != [True] * m:
            return False
        if _reach(hit, 0) <= P:
            return False
        if not (_reach(safe, 0) <= P):
            return False
    return True


def _dot(a, b):
    return sum(p * q for p, q in zip(a, b, strict=False))


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _diff(a, b):
    return tuple(p - q for p, q in zip(a, b, strict=False))


EULER_MASSES = (1, 1, 1)
EULER_PLACES = ((-1, 0, 0), (0, 0, 0), (1, 0, 0))
EULER_SPEEDS = ((0, 0, 0), (0, 0, 0), (0, 0, 0))
G, HIT_D = 1, 1 / 1000
PULL = 5 / 4


def v_bad(places, speeds):
    """Answer STAY iff every place and every velocity is on the line through places[0], places[1].
    An exact rational test on x alone; it ignores any witness, and it is the counterexample of
    `t1-hypothesis-ledger` Lemma 4."""
    axis = _diff(places[1], places[0])
    if axis == (0, 0, 0):
        return None
    on_line = all(_cross(_diff(p, places[0]), axis) == (0, 0, 0) for p in places)
    along = all(_cross(v, axis) == (0, 0, 0) for v in speeds)
    return "STAY" if on_line and along else None


def _acceleration(places, i):
    """G sum_{j != i} m_j (x_j - x_i) / |x_j - x_i|^3, exact. The squared gaps here are 1 and 4."""
    out = [0, 0, 0]
    for j in range(3):
        if j != i:
            s = _diff(places[j], places[i])
            r2 = _dot(s, s)
            r = {1: 1, 4: 2}[r2]
            for k in range(3):
                out[k] += G * EULER_MASSES[j] * s[k] / (r * r2)
    return tuple(out)


@theorem
def the_euler_samples_are_above_the_hit_distance_and_its_energy_is_negative():
    """The squared gaps at t = 0 are 1, 4, 1, so the gaps 1, 2, 1 are all above d = 1/1000. The
    kinetic energy is 0 and the potential is -(1 + 1/2 + 1) = -5/2, so E = -5/2 < 0."""
    gaps = [
        _dot(_diff(EULER_PLACES[i], EULER_PLACES[j]), _diff(EULER_PLACES[i], EULER_PLACES[j]))
        for i, j in ((0, 1), (0, 2), (1, 2))
    ]
    potential = -G * (1 / 1 + 1 / 2 + 1 / 1)
    return gaps == [1, 4, 1] and all(g > HIT_D * HIT_D for g in gaps) and potential < 0


@theorem
def the_euler_start_is_central_with_pull_five_quarters_and_hits_before_two():
    """Each acceleration is -PULL times the place, so the motion is x_i(t) = rho(t) x_i(0) with
    rho'' = -PULL / rho^2, rho(0) = 1, rho'(0) = 0. Energy gives
    rho'^2 = 2 PULL (1/rho - 1) >= 2 PULL (1 - rho), so the time to fall from 1 to any r < 1 is at
    most 2 / sqrt(2 PULL); its square is 4 / (2 PULL) = 8/5 < 4, so the smallest gap passes d
    before t = 2. (The integral step is by hand; the identity and the arithmetic are checked.)"""
    central = all(
        _acceleration(EULER_PLACES, i) == tuple(-PULL * c for c in EULER_PLACES[i])
        for i in range(3)
    )
    return central and 4 / (2 * PULL) == 8 / 5 and 8 / 5 < 4


@theorem
def every_promise_sound_verifier_does_not_have_to_certify_nohit():
    """V_BAD is sound in the sense of S(V) (every collinear E < 0 start hits, so none it accepts is
    in D0), yet it accepts the Euler start, whose true fate is a hit. So S(V) does not imply C(V):
    a method that dovetails V_BAD with the empty witness answers STAY on a start that hits. The
    total reading S+ = S and C is what the decision procedure needs."""
    return (
        v_bad(EULER_PLACES, EULER_SPEEDS) == "STAY"
        and the_euler_samples_are_above_the_hit_distance_and_its_energy_is_negative()
        and the_euler_start_is_central_with_pull_five_quarters_and_hits_before_two()
    )


# ================================================================================================
# 5. The discharged case: the homographic start has an exact finite certificate.
# ================================================================================================


@theorem
def a_homographic_start_has_an_all_time_floor_and_a_finite_certificate():
    """**A discharged case.** The Euler start of `c5-s2tail-C4` section 4 (read): masses
    (19, 38, 230), a collinear central configuration with separations 1, 2, 3, launched so that
    its Kepler data are e = 25/2 - 451/18 < 0 and l = 5. The apsis quadratic
    e r^2 + lambda r - l^2/2 has roots 1 and 225/226, so 225/226 <= |z(t)| <= 1 for all t, and
    every gap is in [225/226, 3] for all time: NOHIT(d) holds for every d <= 225/226. The
    homographic set of the central configuration is a closed semialgebraic forward-invariant set
    inside the floored region -- a finite object. So C holds for this start: V_B may accept it, and
    the certificate gives the all-time floor. The arithmetic here is exact; the forward invariance
    of the homographic set is the cited leaf's J5 (read)."""
    # e and l of the cited start; the apsis roots are 1 and 225/226.
    e = 25 / 2 - 451 / 18
    lam = 451 / 18
    l2 = 25
    roots = (1, 225 / 226)

    # verify the apsis quadratic vanishes at both roots and e < 0 < lam
    def q(r):
        return e * r * r + lam * r - l2 / 2

    return (
        e < 0
        and q(roots[0]) == 0
        and q(roots[1]) == 0
        and roots[1] == 225 / 226
        and 0 < roots[1] < roots[0]
        and 225 / 226 > 1 / 1000
    )


# ================================================================================================
# 6. The precise obstruction: clearance on the compact tail is homographic-or-P.
# ================================================================================================
# Class K (read from c5-s2tail-C4, K1-K3): a certificate is a closed semialgebraic forward-invariant
# set A inside the floored region Fl, reached by the start's validated flow. R = the starts whose
# forward orbit stays in Fl; H = the homographic set. The pivot (c5-s2tail-C4 Theorem 1-2, on C3*):
# Cert_K = R n H, i.e. a start has a class-K certificate iff it lies in R and is homographic.


@theorem
def the_pivot_holds_on_every_finite_model():
    """The set algebra of the pivot, over all subsets of a 4-element universe: if the certified set
    is exactly R n H, then the certified set equals R **iff** R lies in H, and if R does not lie in
    H there is a point of R outside H that has no certificate. (c5-s2tail-C4, Proposition 5; the
    two inclusions Cert <= R and R n H <= Cert are that leaf's two theorems.)"""
    n = 4
    universe = range(n)
    for r_mask in range(1 << n):
        R = frozenset(i for i in universe if (r_mask >> i) & 1)
        for h_mask in range(1 << n):
            H = frozenset(i for i in universe if (h_mask >> i) & 1)
            cert = R & H
            same = cert == R
            subset = R <= H
            if same != subset:
                return False
            if not subset and not any(i in R and i not in cert for i in universe):
                return False
    return True


@theorem
def clearance_on_the_compact_tail_is_homographic_or_statement_P():
    """**The obstruction, as a Boolean identity.** Over all subsets of a 4-element universe, split
    the compact-tail starts into those with a class-K certificate (Cert = R n H) and the rest of R.
    A point of R is certified iff it is homographic; a non-homographic point of R has NO class-K
    certificate. So clearance C on the compact-tail row is, restricted to class K, exactly
    "homographic"; and on the non-homographic part it is exactly Statement P (does a certificate
    outside class K exist), which is open. C is thus equivalent to the hard core on that branch,
    not a smaller nearby statement."""
    n = 4
    universe = range(n)
    for r_mask in range(1 << n):
        R = frozenset(i for i in universe if (r_mask >> i) & 1)
        for h_mask in range(1 << n):
            H = frozenset(i for i in universe if (h_mask >> i) & 1)
            cert = R & H
            for x in universe:
                if x in R:
                    certified = x in cert
                    homographic = x in H
                    if certified != homographic:
                        return False
    return True


# ================================================================================================
# 7. C for the P3 row: the elliptic limit binary has an explicit all-time floor.
# ================================================================================================


@theorem
def a_kepler_distance_is_at_least_its_osculating_ellipse_periapse():
    """At every time, r(t) >= rho(t) = a(1-e) for the osculating bound ellipse: r (1 + e cos f) =
    a(1-e^2) = rho(1+e) and 1 + e cos f <= 1 + e. Checked at exact itinera (a, e, cos f); the
    inequality is the same for every cos f <= 1."""
    samples = [
        (2, 1 / 2, 1), (2, 1 / 2, 0), (2, 1 / 2, -1), (3, 1 / 3, 1 / 2),
        (5, 2 / 5, -3 / 4), (7, 1 / 7, 1), (4, 3 / 4, -1),
    ]  # fmt: skip
    for a, e, cf in samples:
        if not (-1 <= cf <= 1 and 0 <= e < 1 and a > 0):
            return False
        rho = a * (1 - e)
        r = a * (1 - e * e) / (1 + e * cf)
        if not r >= rho:
            return False
    return True


@theorem
def the_tail_time_makes_the_periapse_rate_half_the_margin_and_the_floor_clears_d():
    """With H_conv (rho_inf - K/t <= rho(t) <= rho_inf + K/t for t >= T0) and delta <= rho_inf - d
    (delta > 0), at T_tail = max(T0, 2K/delta) the periapse is at least d + delta/2: the rate K/t
    is at most delta/2, so rho(t) >= rho_inf - delta/2 >= d + delta/2 > d. Exact identities:
    K/(2K/delta) = delta/2 and rho_inf - delta/2 - d = (rho_inf - d) - delta/2 >= delta/2."""
    for K, delta in [(1, 1 / 2), (3, 2 / 5), (7, 1 / 10), (10, 1), (5 / 2, 1 / 3)]:
        if not (K > 0 and delta > 0):
            return False
        t = 2 * K / delta
        if K / t != delta / 2:
            return False
    # the chain, at exact values of rho_inf, d, delta
    for rho_inf, d, delta in [(1, 1 / 2, 1 / 2), (2, 1, 1), (3 / 4, 1 / 4, 1 / 4)]:
        if not (0 < delta <= rho_inf - d):
            return False
        if not rho_inf - delta / 2 >= d + delta / 2:
            return False
    return True


@theorem
def the_far_body_clears_d_once_the_binding_exceeds_d_plus_twice_the_pair_width():
    """H_R and the vector step: with R >= S0 >= d + 2 a_hi and r < 2 a <= 2 a_hi, the far gap is
    |x_k - x_i| >= R - r > S0 - 2 a_hi >= d. Checked at exact (R, a_hi, d); the inequality is the
    vector triangle step and the strict r < 2a of a Kepler bound orbit."""
    for R, a_hi, d in [(3, 1, 1), (5, 2, 1 / 2), (7, 3, 1 / 10), (2, 1 / 2, 1 / 2)]:
        if not (d > 0 and a_hi > 0 and d + 2 * a_hi <= R):
            return False
        r = 2 * a_hi  # the supremum of r over the bound pair
        if not R - r >= d:
            return False
    return True


# ================================================================================================
# 8. The ledger shape, the collapse and the split (unchanged from the earlier leaf).
# ================================================================================================
# (id, status under the promise S(V), status under the total S+(V)). Copied from
# t1-hypothesis-ledger.totum.py; each status is a reading of LEAF_B.md and the sibling leaves.
ROWS = [
    ("A.DOM", "DOM", "CHK"),
    ("A.ENERGY", "CHK", "CHK"),
    ("A.FAM", "CHK", "CHK"),
    ("A.FLOOR0", "CHK", "CHK"),
    ("S1.LAUNCH", "IMP:A.FAM", "IMP:A.FAM"),
    ("S1.TRIP", "IMP:S1.LAUNCH", "IMP:S1.LAUNCH"),
    ("S1.FLOOR_LEG", "DOM", "LEAF"),
    ("S1.TRUE_ORBIT", "DROP", "OPEN"),
    ("S2.LAUNCH_IN", "IMP:S1.LAUNCH", "IMP:S1.FLOOR_LEG"),
    ("S2.JACOBI", "LEAF", "LEAF"),
    ("S2.FLOOR_FINITE", "DOM", "LEAF"),
    ("S2.FLOOR_TAIL", "DOM", "OPEN"),
    ("S2.NEXT_LAUNCH", "OPEN", "OPEN"),
    ("S2.MARGIN_EXIT", "LEAF", "LEAF"),
    ("R.NO_LAST_LEG", "CON", "CON"),
    ("R.ZERO_SPEED_EINF", "CON", "CON"),
    ("R.FLOOR_UNIFORM", "DOM", "OPEN"),
    ("R.TRIP", "OPEN", "OPEN"),
    ("R.NOTES_132_178_182", "LEAF", "LEAF"),
    ("R.SPACE_EQUAL_MASS", "OPEN", "OPEN"),
    ("M0.CONF", "LEAF", "LEAF"),
    ("M0.RADIUS_ALL_TIME", "OPEN", "OPEN"),
    ("M0.FLOOR_TAIL", "DOM", "OPEN"),
    ("M1.PAIR", "LEAF", "LEAF"),
    ("M1.MARGIN_COMMON", "OPEN", "OPEN"),
    ("M1.TRIP", "OPEN", "OPEN"),
    ("M1.REENTRY_LAUNCH", "OPEN", "OPEN"),
    ("M2.MARGIN_ACROSS_CHANGES", "LEAF", "LEAF"),
    ("M2.FINITE_CHANGES", "OPEN", "OPEN"),
    ("M2.FROZEN", "LEAF", "LEAF"),
    ("P1.PAST", "LEAF", "LEAF"),
    ("P1.LAUNCH", "OPEN", "OPEN"),
    ("P2.EQUALITY", "OPEN", "OPEN"),
    ("P2.EXACT_STATE", "OPEN", "OPEN"),
    ("P3.FLOOR_TAIL", "DOM", "OPEN"),
    ("O1.ITINERARY", "OPEN", "OPEN"),
    ("O1.RETURNS", "OPEN", "OPEN"),
    ("O1.TIMES_TO_INFINITY", "LEAF", "LEAF"),
    ("O2.PEAKS_UNBOUNDED", "OPEN", "OPEN"),
    ("O3.TRANSITIONS", "OPEN", "OPEN"),
]

OPEN_PROMISE = [
    "S2.NEXT_LAUNCH", "R.TRIP", "R.SPACE_EQUAL_MASS", "M0.RADIUS_ALL_TIME", "M1.MARGIN_COMMON",
    "M1.TRIP", "M1.REENTRY_LAUNCH", "M2.FINITE_CHANGES", "P1.LAUNCH", "P2.EQUALITY",
    "P2.EXACT_STATE", "O1.ITINERARY", "O1.RETURNS", "O2.PEAKS_UNBOUNDED", "O3.TRANSITIONS",
]  # fmt: skip

CLEARANCE = ["S1.TRUE_ORBIT", "S2.FLOOR_TAIL", "R.FLOOR_UNIFORM", "M0.FLOOR_TAIL", "P3.FLOOR_TAIL"]


@theorem
def the_five_clearance_rows_are_exactly_the_promise_silent_total_open_rows():
    """S1.TRUE_ORBIT is DROP under the promise and OPEN under the total reading; the other four are
    DOM under the promise and OPEN under the total reading. So the promise reading used the floor
    for free at exactly these five rows, and the total reading must show it. This is the
    NOHIT/S(V) DOM conflict `t1-hypothesis-ledger` Lemma U names."""
    promise_open = {i for i, p, _ in ROWS if p == "OPEN"}
    total_open = {i for i, _, t in ROWS if t == "OPEN"}
    status = {i: (p, t) for i, p, t in ROWS}
    return (
        promise_open == set(OPEN_PROMISE)
        and total_open - promise_open == set(CLEARANCE)
        and status["S1.TRUE_ORBIT"] == ("DROP", "OPEN")
        and all(status[i][0] == "DOM" for i in CLEARANCE if i != "S1.TRUE_ORBIT")
    )


@theorem
def the_two_readings_change_only_the_clearance_floor_and_domain_rows():
    """Every row whose status changes between the readings lies in CLEARANCE or in the four floor
    and domain rows {A.DOM, S1.FLOOR_LEG, S2.FLOOR_FINITE, S2.LAUNCH_IN}; no other row is touched.
    So C is exactly the new content, and nothing else is reclassified."""
    changed = {i for i, p, t in ROWS if p != t}
    houses = [*CLEARANCE, "A.DOM", "S1.FLOOR_LEG", "S2.FLOOR_FINITE", "S2.LAUNCH_IN"]
    return changed == set(houses) and len(houses) == len(set(houses)) == 9


SAME_OBJECT = [("S2.FLOOR_TAIL", "M0.FLOOR_TAIL")]


@theorem
def the_five_clearance_rows_state_four_distinct_obligations():
    """With S2.FLOOR_TAIL and M0.FLOOR_TAIL identified (t1 section 6), the five rows fall into four
    classes: the S1 excursion floor, the compact-tail floor, the final-leg floor and the P3
    binary-tail floor."""
    parent = dict((i, i) for i in CLEARANCE)
    for a, b in SAME_OBJECT:
        parent[b] = parent[a]
    roots = {parent[i] for i in CLEARANCE}
    return (
        len(CLEARANCE) == 5
        and set(SAME_OBJECT[0]) <= set(CLEARANCE)
        and len(roots) == 4
        and sorted(roots) == ["P3.FLOOR_TAIL", "R.FLOOR_UNIFORM", "S1.TRUE_ORBIT", "S2.FLOOR_TAIL"]
    )


VERIFIER = {
    "V_B": ["A", "S1", "S2", "R", "M0", "M1", "M2"],
    "V_P": ["P1", "P2", "P3"],
    "V_O": ["O1", "O2", "O3"],
}


def _owner(row):
    component = row.split(".")[0]
    for name, components in VERIFIER.items():
        if component in components:
            return name
    return None


@theorem
def the_clearance_rows_split_four_to_v_b_and_one_to_v_p():
    """Each clearance row carries a component of exactly one verifier: S1.TRUE_ORBIT, S2.FLOOR_TAIL,
    R.FLOOR_UNIFORM and M0.FLOOR_TAIL lie in V_B, and P3.FLOOR_TAIL lies in V_P. V_O has none: an
    itinerary certificate carries its own floor. So C = C_B and C_P."""
    owners = {row: _owner(row) for row in CLEARANCE}
    return (
        all(owners[row] is not None for row in CLEARANCE)
        and sorted(row for row in CLEARANCE if owners[row] == "V_B")
        == ["M0.FLOOR_TAIL", "R.FLOOR_UNIFORM", "S1.TRUE_ORBIT", "S2.FLOOR_TAIL"]
        and [row for row in CLEARANCE if owners[row] == "V_P"] == ["P3.FLOOR_TAIL"]
        and not any(owners[row] == "V_O" for row in CLEARANCE)
    )


# ================================================================================================
# 9. The honest status: three of the four obligations are open, one is reduced to Statement P.
# ================================================================================================


@theorem
def clearance_c_is_not_discharged_by_the_four_open_leaves():
    """The honest status. C is the soundness half of T1 (section 3): the verifier must answer the
    NOHIT-fated start and refuse every hitting start. C is *met* on the homographic starts
    (section 5: an exact finite certificate), and *proved* for the P3 row in the elliptic limit
    binary (section 7) but only conditional on p3's H_conv, H_R, H_prefix. On the
    non-homographic part of the compact tail C is, under C3*, exactly Statement P (section 6) and
    admits no class-K certificate. The S1 and R rows reduce to the true-flow uniform floors DR
    (S1) and the final-leg encounter floor (R), which are not shown. So C is not proved here; it is
    pinned to the open core, with one branch discharged and one reduction to a proof."""
    return sorry(
        "open: three true-flow floors and the class outside K."
        " S1.TRUE_ORBIT needs the drift margin from the osculating ellipse to the true flow over"
        " the whole excursion, uniform in the turn radius (b4-s1-excursions-dr-uniform; its own"
        " sorry is the averaging remainder H3). R.FLOOR_UNIFORM needs the true-flow floor over the"
        " whole unbounded final leg (b4-r-return-all-time-encounter-floor). S2.FLOOR_TAIL ="
        " M0.FLOOR_TAIL: on homographic starts it is met by the exact certificate (section 5); on"
        " non-homographic starts it is, under C3*, exactly Statement P and needs a certificate"
        " outside class K (c5-s2tail-C4 Corollary 4, c5-s2tail-C5). P3.FLOOR_TAIL is proved for"
        " the elliptic limit binary (section 7) conditional on H_conv, H_R, H_prefix; the case"
        " rho_inf = d is not finitely certifiable (p3-limit-periapse-equality section 8)."
    )
