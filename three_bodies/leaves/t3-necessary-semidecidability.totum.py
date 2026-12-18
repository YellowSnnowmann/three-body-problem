from totum import *

# Lemma t3-necessary-semidecidability: bookkeeping for the arithmetical classes
# and a finite check of the dovetail argument.
#
# Since 2026-12-17 this program has no sorry of its own. Its three inputs J1, J2,
# J3 call checked theorems or the open steps of T2 (md section 9):
#   J1 `flow_computable_on_X` calls T2's validated Taylor integration
#      (t2-finite-checkability-of-witnesses, Theorems 1 and 2), so it rests on
#      three named sorries of that program, already open under T2;
#   J2 `escape_two_quantifiers` and J3 `chazy_trichotomy_on_X` call theorems of
#      fact_what_is_left (a part of the general theorem, with no sorry).
#
# JOINS BY READING (no program checks them; md section 9 has them in full):
#   J1-T2. The search that makes the size a computable real: list the witness
#       chains of t2 in a fixed order, run its verifier (finitely many rational
#       operations), and stop at the first accepted chain whose last box gives the
#       size within 2^-n. It halts by Theorem 2 (X gives the motion on [0, t] with
#       every gap at least the hit distance d > 0), and its answer is right by
#       Theorem 1. The same search for every start, so the bound is uniform.
#   J2-W. The two-quantifier test, re-derived from fact_what_is_left with
#       a = 2 rho0 and b = max(S1, 20 rho0) + 2 rho0 (numbers of the start): the
#       case argument of md section 9 joins the checked far-body theorems.
#   J3-W. fact_what_is_left's setting is X: E < 0, no two bodies within the hit
#       distance d > 0, nobody leaves with speed to spare. Its kind 1 is B, its
#       kind 2 lies in P (the far body's R tends to infinity) and its kind 3 is O.
#   J4. That the prefix strings below are the right reading of the md definitions.
# Sources: notes/5 section 4 (read), notes/27 (header lines read), LEAF_B.md T3
# row (read), fact_what_is_left (read, its docstrings and the theorems called),
# t2-finite-checkability-of-witnesses sections 1 and 2 (read). Nothing else.

# J2, J3: the classification below zero, a part of the general theorem (no sorry).
_left = use("../fact_what_is_left")
# J1: T2's validated Taylor integration (its sorries are open under T2 already).
_t2 = use("t2-finite-checkability-of-witnesses")

# A prefix is a string over "E" (exists) and "A" (forall) followed by a matrix
# level: "D" decidable, "S" Sigma_1 (open condition), "P" Pi_1 (closed condition).
# Class of a formula = ("S" or "P", n) read as Sigma_n or Pi_n, after merging
# neighbouring equal quantifiers and absorbing the matrix.


def level(prefix, matrix):
    """Return (kind, n) with kind 'S' or 'P' for the prefix over the matrix."""
    # Start from the matrix: D is Delta_0, S is Sigma_1, P is Pi_1.
    kind, n = {"D": ("S", 0), "S": ("S", 1), "P": ("P", 1)}[matrix]
    for q in reversed(prefix):
        want = "S" if q == "E" else "P"
        if n == 0:
            kind, n = want, 1
        elif kind == want:
            pass  # same quantifier is absorbed
        else:
            kind, n = want, n + 1
    return kind, n


def neg(c):
    return ("P" if c[0] == "S" else "S", c[1])


# B: exists R forall t [size(t) <= R]  (closed, Pi_1)
assert level("EA", "P") == ("S", 2)
# size > R is open: Sigma_1. Unbounded: forall R exists t [size > R]
assert level("AE", "S") == ("P", 2)
# liminf finite: exists R forall T exists t [size < R]
assert level("EAE", "S") == ("S", 3)
# direct O is the intersection of a Pi_2 and a Sigma_3 set: Pi_2 is inside
# Sigma_3, so O is Sigma_3 (and inside Delta_4)
# direct P: forall R exists T forall t [size >= R]  (closed)
assert level("AEA", "P") == ("P", 3)
# P by the two-quantifier test: exists pair, T; forall t [closed]
assert level("EEA", "P") == ("S", 2)
# O from the partition: complement of (B or P), both Sigma_2
assert neg(("S", 2)) == ("P", 2)
# a Sigma_1 set: exists w [decidable]
assert level("E", "D") == ("S", 1)
# a decision method makes everything Delta_1: Sigma_1 and Pi_1 at once
assert level("E", "D") == ("S", 1) and neg(level("E", "D")) == ("P", 1)

# Finite check of the dovetail argument. A "kind" is B, P or O. A semi-decider
# for a kind is a function from a start to the number of steps after which it
# halts, or None. Given three semi-deciders that halt exactly on their own kind
# (within X), the dovetail decides, and the halting kind is unique.
KINDS = ["B", "P", "O"]
X = list(range(12))
truth = {x: KINDS[x % 3] for x in X}


def make_semi(kind):
    # halts on its own kind after (x + 1) steps, never on the others
    return lambda x: (x + 1) if truth[x] == kind else None


semis = {k: make_semi(k) for k in KINDS}


def dovetail(x):
    """Run the three searches step by step; answer the first that halts."""
    for step in range(1, 100):
        for k in KINDS:
            h = semis[k](x)
            if h is not None and h <= step:
                return k
    return None


assert all(dovetail(x) == truth[x] for x in X)

# Conversely a decision method f gives the semi-decider "halt iff f(x) == k".
f = lambda x: truth[x]
assert all((f(x) == k) == (semis[k](x) is not None) for x in X for k in KINDS)

# Two semi-deciders are not enough: with only B and P, an O start never halts.
only_two = [x for x in X if semis["B"](x) is None and semis["P"](x) is None]
assert only_two == [x for x in X if truth[x] == "O"]


@theorem
def decision_iff_three_semideciders():
    """Finite model of the dovetail: three semi-deciders give a decision, and back."""
    return all(dovetail(x) == truth[x] for x in X)


@theorem
def flow_computable_on_X():
    """The size at a rational time is a computable real, uniformly, for starts in X.

    Since 2026-12-17 this is T2's validated Taylor integration (join J1-T2): Theorem 1 of
    t2-finite-checkability-of-witnesses (an accepted chain encloses the true motion: the Taylor
    recurrence, the Picard inclusion and the interval extension) and its Theorem 2 (for a motion
    on [0, t] with every gap at least a floor, there are accepted chains of every width eps > 0).
    It rests on the three named sorries of those theorems, which are open under T2."""
    return (
        _t2.taylor_recurrence_is_the_derivative_of_the_flow()
        and _t2.picard_inclusion_gives_existence_and_containment()
        and _t2.interval_extension_encloses_the_range()
        and _t2.validated_chains_exist_with_width_tending_to_zero()
    )


@theorem
def escape_two_quantifiers():
    """For a start in X (E < 0, no hit), escape iff exists pair and T with r <= a and R >= b
    for all t >= T.

    As everywhere in this lemma, the start is in X: no hit at any t >= 0 (a motion that hits
    ends there, so "for all t >= T" asks for no hit), and the step is used only on X (md
    section 3). Since 2026-12-17 the dynamics are the checked theorems of fact_what_is_left, with
    a = 2 rho0, rho0 = G (m1 m2 + m1 m3 + m2 m3) / |E|, and b = max(S1, 20 rho0) + 2 rho0, where
    S1 = max(8 rho, 2 C / K) is the size beyond which the far body is pulled back
    (rho = 2 rho0, K = G M, C = 6 K rho + jm^2, jm^2 the largest over the three pairs of the
    far-body spin bound). All are numbers of the start, rational for a rational start. The near
    pair stays within 2 rho0 and cannot change while the size is at least 20 rho0
    (`far_body_cannot_change`); beyond S1 the far body turns back below S1 or goes out for ever
    (`a_far_body_goes_out_or_turns_back`). The case argument is the join J2-W (md section 9)."""
    return (
        _left.far_body_cannot_change()
        and _left.with_a_great_size_the_other_two_are_far()
        and _left.the_spin_of_the_far_body_is_bounded()
        and _left.the_pull_of_the_pair_is_near_G_M_over_R_squared()
        and _left.the_far_body_is_pulled_as_by_one_mass()
        and _left.a_far_body_goes_out_or_turns_back()
    )


@theorem
def the_three_kinds_by_size_are_disjoint_and_cover():
    """Section 1 defines B by "the size is bounded" (limsup finite), P by "the size tends to
    infinity" (liminf infinite), and O by "limsup infinite and liminf finite". As liminf <=
    limsup, a bounded size does not tend to infinity. Over every truth value of the two, with
    that rule, exactly one of B, P, O holds. Each kind depends on these two truth values only, so
    the four pairs (one of them excluded) are every case."""
    for bounded in (True, False):
        for tends in (True, False):
            if bounded and tends:
                continue  # liminf <= limsup: a bounded size does not tend to infinity
            kinds = (bounded, tends, (not bounded) and (not tends))
            if sum(kinds) != 1:
                return False
    return True


@theorem
def chazy_trichotomy_on_X():
    """X is the disjoint union of B, P, O.

    Since 2026-12-17: they cover X with the dynamics of Chazy's classification, as
    fact_what_is_left shows with no sorry (E < 0, no hit, nobody leaves with speed to spare: kind
    1, 2 or 3; kind 2 is one body that leaves with its speed tending to 0, the same body from some
    time on, the other two within 2 rho0), and they are disjoint by the order check above. The
    match of the kinds with B, P, O is the join J3-W (md section 9)."""
    return _left.the_three_kinds_below_zero() and the_three_kinds_by_size_are_disjoint_and_cover()
