from chemlean import *

# Lemma t3-necessary-semidecidability: bookkeeping for the arithmetical classes
# and a finite check of the dovetail argument.
#
# JOINS BY READING (no program checks them):
#   J1. That the size at a rational time is a computable real, uniformly in the
#       start, on X (needs the orbit to exist). Sorry `flow_computable_on_X`.
#   J2. The two-quantifier test for escape (note 5, section 4, claim in the proof
#       of Theorem 6). Sorry `escape_two_quantifiers`. Header and proof read, the
#       constants (a, b, h) were not re-derived.
#   J3. The Chazy trichotomy of X into B, P, O. Taken as the hypothesis.
#   J4. That the prefix strings below are the right reading of the md definitions.
# Sources: notes/5 section 4 (read), notes/27 (header lines read), LEAF_B.md T3
# row (read). Nothing else.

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
    """The size at a rational time is a computable real, uniformly, for starts in X."""
    return sorry(
        "flow_computable_on_X: validated Taylor integration of an analytic "
        "field on its interval of existence (J1); X promises existence"
    )


@theorem
def escape_two_quantifiers():
    """For E < 0, escape iff exists pair and T with r <= a and R >= b for all t >= T."""
    return sorry(
        "escape_two_quantifiers: note 5 section 4 claim, constants a, b, h "
        "not re-derived here (J2)"
    )


@theorem
def chazy_trichotomy_on_X():
    """X is the disjoint union of B, P, O."""
    return sorry("chazy_trichotomy_on_X: hypothesis J3, Chazy classification for E < 0")
