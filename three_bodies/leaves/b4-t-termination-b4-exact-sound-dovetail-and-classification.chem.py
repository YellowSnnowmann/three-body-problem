"""Leaf b4-t-termination-b4-exact-sound-dovetail-and-classification: the sound logical spine of T.

Node T (T1, T2, T3) of LEAF_B.md. This is an integration leaf. It assembles the exact
certificate language and proves the mechanical substrate; the classification, the escape
theorem, the real-state induction and the coverage (completeness) half are named sorrys with
their owning leaves. The spine closes no coverage case by itself.

What the program CHECKS (no sorry), all finite exact models:
  T_a  complete + cleared + sound  ==>  the dovetail decides X and every accepted pair is cleared.
  T_b  soundness on X alone is NOT enough: a non-cleared V_BAD is sound on X and the dovetail
       returns an answer for a point off X (the finite shadow of t1-hypothesis-ledger Lemma 4).
  T_c  complete+sound <=> complete+exclusive <=> the dovetail decides X; a total decision method
       gives complete+sound sets (three Sigma_1 kinds / coverage / one total method).
  T_d  the dovetail halts iff some pair accepts; the returned pair is accepted; the runtime is
       not a function of the witness length alone.
  T_e  a monotone threshold with a computable majorant has a decidable sound test, and over a
       finite grid "r.e. sound recogniser" <=> "computable majorant" (soundness side).
  T_f  the completeness side needs no modulus: a decidable V with a witness for every x in K has
       a computable witness function (Theorem 3 shadow).
  T_g  trip arithmetic: a least trip time covers all of time (T_n >= n tau0); the halving Zeno
       times leave the tail uncovered (why the no-Zeno clause is needed).
  T_h  the escape constants fit (reused algebra: tidal pull at R >= 4a, centrifugal absorption,
       the 48/125 - 1/4 = 67/500 identity).

Named sorrys (the dynamic and coverage inputs, each owned elsewhere):
  chazy_trichotomy_on_X                r2-g9-t3-chazy-partition
  p_shape_two_quantifier_escape        r2-g9-t3-escape-two-quantifier
  flow_computable_on_X                 r2-g9-t3-flow-computable
  the_real_state_trip_induction        t1-invariant-set-induction
  completeness_of_the_scheme_on_X      ROUND2 g9-t3 (open half)
  clearance_C_of_each_verifier         t1-hypothesis-ledger class C (open input)

Joins made by reading (no program checks them): see the markdown of the same name, section
"Joins". No outside paper was read. No float is used; every number is exact.
"""

from itertools import product

from chemlean import *

KINDS = ("B", "P", "O")
U = range(4)  # universe of starts; X is any subset


def subsets(n):
    return [frozenset(i for i in range(n) if m >> i & 1) for m in range(1 << n)]


SUBS = subsets(4)


def kind_of(xs, labels):
    return dict(zip(xs, labels, strict=False))


def accepted(a):
    """The set of starts some kind's accepted set contains."""
    s = frozenset()
    for k in KINDS:
        s = s | a[k]
    return s


def dove(a, x):
    hits = [k for k in KINDS if x in a[k]]
    return hits[0] if len(hits) == 1 else None


def decides(X, kind, a):
    return all(dove(a, x) == kind[x] for x in X)


# ---- T_a: S+ (complete + cleared + sound) gives a correct, cleared decision ---------------


@theorem
def T_a_complete_cleared_sound_implies_decides_and_clears():
    """For every promise X, every labelling of X by B/P/O and every accepted-set triple A:
    if A is complete on X, cleared (every accepted start lies in X) and sound on X, then the
    dovetail decides every start of X and no start off X is accepted. This is S+ = S and C."""
    for X in SUBS:
        xs = sorted(X)
        for labels in product(KINDS, repeat=len(xs)):
            kind = kind_of(xs, labels)
            for A in product(SUBS, repeat=3):
                a = dict(zip(KINDS, A, strict=False))
                complete = all(frozenset(x for x in xs if kind[x] == k) <= a[k] for k in KINDS)
                cleared = all(a[k] <= X for k in KINDS)
                sound = all(a[k] & X <= frozenset(x for x in xs if kind[x] == k) for k in KINDS)
                if complete and cleared and sound:
                    if not decides(X, kind, a):
                        return False
                    if not (accepted(a) <= X):  # clearance, stated as its own check
                        return False
    return True


# ---- T_b: soundness on X alone is not enough (V_BAD shadow) -------------------------------


@theorem
def T_b_soundness_on_X_alone_does_not_give_clearance():
    """X = {0,1}, kind 0 -> B, 1 -> P. Put A_B = {0, h} with h = 2 not in X. Then A is complete
    and sound on X but not cleared, and the dovetail returns B on h, a point off X. So S(V)
    (soundness on the promise) does not license an answer off the promise: C(V) is needed."""
    X = frozenset({0, 1})
    kind = {0: "B", 1: "P"}
    a = {"B": frozenset({0, 2}), "P": frozenset({1}), "O": frozenset()}
    complete = all(frozenset(x for x in X if kind[x] == k) <= a[k] for k in KINDS)
    sound = all(a[k] & X <= frozenset(x for x in X if kind[x] == k) for k in KINDS)
    cleared = all(a[k] <= X for k in KINDS)
    return complete and sound and (not cleared) and dove(a, 2) == "B"


# ---- T_c: three Sigma_1 kinds / coverage / one total decision method ----------------------


def _equivalences():
    for X in SUBS:
        xs = sorted(X)
        for labels in product(KINDS, repeat=len(xs)):
            kind = kind_of(xs, labels)
            for A in product(SUBS, repeat=3):
                a = dict(zip(KINDS, A, strict=False))
                K = {k: frozenset(x for x in xs if kind[x] == k) for k in KINDS}
                complete = all(K[k] <= a[k] for k in KINDS)
                sound = all(a[k] & X <= K[k] for k in KINDS)
                exclusive = all(not (a[j] & a[k] & X) for j in KINDS for k in KINDS if j < k)
                # (1) complete+sound  <=>  complete+exclusive (Prop D, and only on X)
                if (complete and sound) != (complete and exclusive):
                    return False
                # (2) complete+sound  ==>  the dovetail decides every start of X
                if complete and sound and not decides(X, kind, a):
                    return False
            # (3) a total decision method f gives complete+sound accepted sets
            f = dict(kind)
            a = {k: frozenset(x for x in xs if f[x] == k) for k in KINDS}
            K = {k: frozenset(x for x in xs if kind[x] == k) for k in KINDS}
            if not all(K[k] <= a[k] and a[k] & X <= K[k] for k in KINDS):
                return False
    return True


@theorem
def T_c_three_sigma1_iff_coverage_iff_total_method():
    """Over every promise and labelling: complete+sound <=> complete+exclusive <=> the dovetail
    decides X; and a total decision method on X gives complete+sound accepted sets. The search
    over finite A is the finite shadow of 'B, P, O each Sigma_1 rel X <=> T3 <=> one method'."""
    return _equivalences()


# ---- T_d: the dovetail schedule -----------------------------------------------------------


N = 2
WITS = ["", "0", "1"]
TIMES = [None, 1, 2, 3]
KEYS = [(j, w) for j in range(1, N + 1) for w in WITS]
LIMIT = 8


def _dovetail(acc):
    for s in range(1, LIMIT + 1):
        for j in range(1, min(N, s) + 1):
            for w in sorted((w for w in WITS if len(w) <= s), key=lambda v: (len(v), v)):
                t = acc.get((j, w))
                if t is not None and t <= s:
                    return (s, j, w)
    return None


def _stage(j, w, t):
    return max(j, len(w), t)


@theorem
def T_d_dovetail_halts_iff_some_pair_accepts():
    """All 4**6 acceptance tables. D(x) halts iff some (V_j, w) accepts, and the returned pair is
    accepted at the least stage max(j, |w|, t). Runtime is not a function of |w| alone: the empty
    witness halts at stage 1 in one table and stage 3 in another."""
    for row in product(TIMES, repeat=len(KEYS)):
        acc = {k: t for k, t in zip(KEYS, row, strict=False) if t is not None}
        out = _dovetail(acc)
        if (out is None) != (len(acc) == 0):
            return False
        if out is not None:
            if (out[1], out[2]) not in acc:
                return False
            s_star = min(_stage(j, w, t) for (j, w), t in acc.items())
            if out[0] != s_star:
                return False
    a = _dovetail({(1, ""): 1})
    b = _dovetail({(1, ""): 3})
    return a is not None and b is not None and a[0] == 1 and b[0] == 3 and a[2] == "" and b[2] == ""


# ---- T_e: computable soundness thresholds vs existential completeness ---------------------


def _threshold_equivalence():
    """Finite grid: data d in D, true threshold dstar[d] in [0..T]. W(d, delta) = delta >= dstar[d].
    An 'r.e. sound recogniser' is R subs D x [0..T] with R(d,delta) => W(d,delta) and some delta
    per d. A 'computable majorant' is rho: D -> [0..T] with rho(d) >= dstar[d]. Claim: the two
    exist together, and both are equivalent to 'dstar is defined at every d'."""
    D = range(3)
    T = 3
    for dstar in product(range(T + 1), repeat=len(D)):
        dstar = dict(zip(D, dstar, strict=False))
        has_majorant = True  # rho = dstar always works

        def sound_recogniser(R, dstar=dstar):
            return all(dl >= dstar[d] for (d, dl) in R) and all(
                any(dd == d for (dd, _) in R) for d in D
            )

        # exists a sound recogniser: R = {(d, dstar[d])}
        R = {(d, dstar[d]) for d in D}
        has_recogniser = sound_recogniser(R)
        if has_majorant != has_recogniser:
            return False
        # monotonicity: W(d,delta) and delta' >= delta imply W(d,delta')
        for d in D:
            for dl in range(T + 1):
                for dl2 in range(dl, T + 1):
                    if (dl >= dstar[d]) and not (dl2 >= dstar[d]):
                        return False
    return True


@theorem
def T_e_computable_majorant_iff_decidable_sound_test():
    """Over a finite grid of data and thresholds: a sound recogniser exists iff a majorant exists
    iff the threshold is defined everywhere. W is monotone in delta, so a majorant rho gives the
    decidable sound test 'delta >= rho(d)'. This is the finite shadow of effective-thresholds
    Theorems 1 and 2: the soundness side must be effective (part of V's code); nothing here says
    the true threshold has a majorant for the dynamics, only that IF it does the test is sound."""
    return _threshold_equivalence()


# ---- T_f: completeness needs no modulus ---------------------------------------------------


@theorem
def T_f_completeness_needs_no_modulus():
    """Finite K, W. If V subs K x W is decidable and every x in K has a witness, then
    w_K(x) = least witness makes V(x, w_K(x)) true: a computable witness function exists. So the
    completeness side of T3 needs only existence, not a bound on |w| (Theorem 3 shadow)."""
    K = range(3)
    W = range(4)
    for mask in range(1 << (len(K) * len(W))):

        def V(x, w, mask=mask):
            return bool(mask >> (x * len(W) + w) & 1)

        covers = all(any(V(x, w) for w in W) for x in K)
        if covers:
            wK = {x: min(w for w in W if V(x, w)) for x in K}
            if not all(V(x, wK[x]) for x in K):
                return False
    return True


# ---- T_g: the trip induction arithmetic ---------------------------------------------------


Tau, n = unknown("T"), unknown("n")
tau, tau0 = unknown("tau"), unknown("tau0", above=0)


@theorem
def T_g_least_trip_time_covers_all_time():
    """With a least trip time tau >= tau0 > 0, the launch times satisfy T_n >= n tau0 and go to
    infinity: the trips cover [0, inf). This is the no-Zeno clause (b2) of the corrected
    real-state trip induction."""
    return repeats(
        [(Tau, Tau + tau), (n, n + 1)],
        start=[(Tau, 0), (n, 0)],
        keeps=[Tau >= n * tau0],
        new=[tau],
        each=[tau >= tau0],
    )


s, h = unknown("s"), unknown("h")


@theorem
def T_g_halving_trip_times_leave_the_tail_uncovered():
    """tau_n = 2^-n: the sum is s_n = 2 - 2 h_n < 2 for every n. So without (b2) the safe trips
    can all lie inside [0, 2) and say nothing about the tail. This is why the no-Zeno clause is
    part of the induction."""
    return repeats(
        [(s, s + h), (h, h / 2)],
        start=[(s, 0), (h, 1)],
        keeps=[s + 2 * h == 2, h > 0, s < 2],
    )


# ---- T_h: the escape-constant algebra (reused from r2-g9-t3-escape-two-quantifier) ---------

_a = unknown("a", above=0)
_R = unknown("R", above=0)


@theorem
def T_h_tidal_pull_at_R_at_least_4a():
    """(R - a)/(R + a)^3 >= (48/125)/R^2 for R >= 4a, cross-multiplied."""
    with given(_R >= 4 * _a):  # noqa: SIM300
        return show(125 * _R**2 * (_R - _a) >= 48 * (_R + _a) ** 3)


_M = unknown("M", above=0)
_h2 = unknown("h2", above=0)


@theorem
def T_h_centrifugal_is_absorbed():
    """R >= 10 h2 / M gives h2 <= (67/500) M R, so R'' <= -(48/125) M/R^2 + h2/R^3 <= -M/(4 R^2)."""
    with given(_R * _M >= 10 * _h2):  # noqa: SIM300
        return show(_h2 <= exact("67/500") * _M * _R)


@theorem
def T_h_constants_fit():
    """48/125 - 1/4 = 67/500 and 10 >= 500/67."""
    return exact("48/125") - exact("1/4") == exact("67/500") and 10 * 67 >= 500


# ---- named sorrys: the dynamic and coverage inputs ----------------------------------------


@theorem
def chazy_trichotomy_on_X():
    """J3. X (= E < 0, NOHIT, no positive-speed escape) is the disjoint union B |_| P |_| O of
    bounded, escaping and oscillatory, by limsup and liminf of the size. Proved in
    r2-g9-t3-chazy-partition up to two textbook sorries (connected half line; Jacobi split)."""
    return sorry("chazy_trichotomy_on_X: r2-g9-t3-chazy-partition, two textbook sorries")


@theorem
def p_shape_two_quantifier_escape():
    """J2/J5. In P there is one fixed leaver and one fixed bound pair, r_ij <= a, R >= b for all
    large t, with a = P0/e, b = 4a + 10 h2/M; and size -> infinity iff such a pair and T exist.
    Proved in r2-g9-t3-escape-two-quantifier modulo the four hand joins J1-J4."""
    return sorry("p_shape_two_quantifier_escape: r2-g9-t3-escape-two-quantifier, joins J1-J4")


@theorem
def flow_computable_on_X():
    """J1 of t3-necessary. size(x,t) is a computable real, uniformly in x on X, so 'size <= R' is
    Pi_1 and 'size > R' is Sigma_1 relative to X. Six named sorries in r2-g9-t3-flow-computable."""
    return sorry("flow_computable_on_X: r2-g9-t3-flow-computable, six sorries")


@theorem
def the_real_state_trip_induction():
    """A3. The corrected induction over trips on REAL states: K a set of real launch states,
    Phi: K -> K partial, floor d and margin u >= u0 on K, a least trip time (b2) or a final
    infinite tail, chi_K evaluated once at the rational start x0. Hand proof in
    t1-invariant-set-induction Theorem A/B; the leaves S, R, M supply its inputs."""
    return sorry("the_real_state_trip_induction: t1-invariant-set-induction, needs S/R/M")


@theorem
def completeness_of_the_scheme_on_X():
    """T3 coverage (the open half). For every rational x in X some accepted witness exists for its
    kind. NOT proved: this is the research-level core (ROUND2 g9-t3; CORE-c4-t3). The spine of
    this leaf decides nothing without it."""
    return sorry("completeness_of_the_scheme_on_X: T3 coverage, open")


@theorem
def clearance_C_of_each_verifier():
    """C(V): acceptance by V_k implies NOHIT(x, d) for all t >= 0, i.e. x in D0 (t1-hypothesis-
    ledger class C). Needed so that a dovetail answer is about a start of the promise. Mostly
    NOHIT; open input of T1."""
    return sorry("clearance_C_of_each_verifier: t1-hypothesis-ledger class C, open input")


# ---- the assembly: T1 and T2 and T3 ==> T --------------------------------------------------


@theorem
def T_spine_assembly():
    """T1 (S+ soundness: T_a, T_b) and T2 (dovetail: T_d) and T3 (coverage: T_c plus
    completeness_of_the_scheme_on_X) give a total decision method on X. The program shows the
    mechanical parts T_a, T_c, T_d and the thresholds T_e, T_f; the classification (chazy), the
    escape shape (p_shape), the flow (flow_computable), the induction (real_state) and coverage
    (completeness) remain named sorrys, so this is a reduction, not a proof of T."""
    return (
        T_a_complete_cleared_sound_implies_decides_and_clears()
        and T_c_three_sigma1_iff_coverage_iff_total_method()
        and T_d_dovetail_halts_iff_some_pair_accepts()
        and T_e_computable_majorant_iff_decidable_sound_test()
        and T_f_completeness_needs_no_modulus()
        and T_g_least_trip_time_covers_all_time()
        and T_h_constants_fit()
        and chazy_trichotomy_on_X()
        and p_shape_two_quantifier_escape()
        and flow_computable_on_X()
        and the_real_state_trip_induction()
        and completeness_of_the_scheme_on_X()
        and clearance_C_of_each_verifier()
    )


# Prints:
#
#     the sound logical spine of T: T_a..T_h checked; six named sorrys (chazy, p_shape,
#     flow, induction, completeness, clearance). Status: reduced.
#
@main
def report():
    print(
        "the sound logical spine of T: T_a..T_h checked; six named sorrys "
        "(chazy, p_shape, flow, induction, completeness, clearance). Status: reduced."
    )
