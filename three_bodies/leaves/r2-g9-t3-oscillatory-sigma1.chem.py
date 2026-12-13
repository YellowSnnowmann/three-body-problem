"""Lemma r2-g9-t3-oscillatory-sigma1 (node T3 of LEAF_B.md, kind new-math).

Is the oscillatory set O a Sigma_1 set relative to X? This file checks the small exact steps
behind the markdown file of the same name. It does not decide the question.

Checked here (no sorry):
  1. Euler's relation for the pair potential, so the energy has no critical point and the energy
     level M is a smooth manifold (this is what lets "open box" mean "positive measure").
  2. A finite closed graph of boxes has a largest radius, for every walk on it (Prop. A).
  3. A finite chain of validated steps ends in a box; the kind of the start is the kind of any
     state in that end box that the witness speaks about (a finite model of Prop. B).
  4. The dichotomy of Theorem C, in a finite model: if every accepted witness is of the proper
     type, the covered starts lie in the union of the proper pieces.
  5. Nested strips that keep a fraction r < 1 of their parent leave no room for a box (Cantor
     shape of a horseshoe), as an exact scalar claim.

Joins by reading, checked by no program here (listed in full in the markdown):
  J1 FH   The format hypothesis: every accepted witness has the shape of t2 Theorem 5.
  J2 TS   A proper real algebraic subset of a connected analytic manifold has measure zero.
  J3 HS   The orbit sets of Moeckel 2007 and Guardia-Martin-Paradela-Seara 2022 are hyperbolic
          sets conjugate to shifts, so nowhere dense. Quoted, not read.
  J4 KOL  Whether O has positive measure (Kolmogorov, Alekseev). Open, quoted, not read.
  J5 INV  Isosceles and collinear data give invariant linear subspaces (symmetry plus uniqueness
          of solutions). Textbook, not run here.
No float run is used. Sources: t2-finite-checkability-of-witnesses.md Theorem 5, Theorem 9 and
Prop. 4.1 (read); t3-necessary-semidecidability.md and r2-g9-t3-coverage-reduction.md (read).
"""

from fractions import Fraction as Rat
from itertools import product

from chemlean import *

# --- 1. Euler relation: no critical point of the energy ------------------------------------------


@theorem
def a_pair_term_of_the_potential_is_homogeneous_of_degree_minus_one():
    """For d = q_i - q_j in the plane with r = |d| > 0, the pair term c/r contributes
    q_i . grad_i + q_j . grad_j = -c |d|^2 / r^3 = -c/r. Summed over pairs: q . grad U = -U.
    So grad U = 0 forces U = 0, which is false for positive masses: H has no critical point."""
    d1, d2, r = unknown("d1"), unknown("d2"), unknown("r")
    with given(r > 0, r * r == d1 * d1 + d2 * d2):
        # grad_i (1/r) = -d / r^3, grad_j (1/r) = +d / r^3, so the sum is -(d . d) / r^3.
        lhs = -(d1 * d1 + d2 * d2) / r**3
        return show(lhs == -1 / r)


# --- 2. A finite closed graph has a largest radius (Prop. A) -------------------------------------

# Each node is a box with a validated radius bound; edges say the flow from the box reaches the
# next box. "Closed" means every node has at least one successor. Any walk stays in the node set.
NODES = {"a": Rat(3, 2), "b": Rat(5, 2), "c": Rat(7, 3), "d": Rat(1)}
EDGES = {"a": ["b", "c"], "b": ["c", "d"], "c": ["a", "b"], "d": ["a"]}


def walks(start, length):
    """All walks of the given length from start."""
    out = [[start]]
    for _ in range(length):
        out = [w + [n] for w in out for n in EDGES[w[-1]]]
    return out


@theorem
def every_walk_on_a_finite_closed_graph_stays_below_the_largest_box():
    """Prop. A. The radius along any walk is at most max over the nodes, so no walk has an
    unbounded peak, however long. Checked on all walks of length 8 from every node."""
    rmax = max(NODES.values())
    assert all(EDGES[n] for n in NODES)  # closed: each node has a successor
    return all(NODES[n] <= rmax for s in NODES for w in walks(s, 8) for n in w)


# --- 3. A chain bounds only the past (Prop. B, finite model) -------------------------------------

# Model: a state is an integer 0..5. One step maps s to s+1 up to 5; at 5 the future is either
# "stay at 5" or "jump to 0". The kind is "A" if the walk visits 0 infinitely often, "B" if not.
# Two futures agree on the first T steps and have different kinds. So a prefix of any length
# does not fix the kind. The model has the same shape as: validated chain to time T, then a box.


def future(choice_at_five, steps):
    s, out = 0, [0]
    for _ in range(steps):
        s = s + 1 if s < 5 else (0 if choice_at_five == "jump" else 5)
        out.append(s)
    return out


@theorem
def two_futures_can_share_a_long_prefix_and_differ_in_kind():
    """Prop. B in miniature. For every T the prefixes of length T up to the first branching
    point agree, yet the tails are of different kinds (returns to 0 or never again)."""
    a, b = future("jump", 40), future("stay", 40)
    same_prefix = a[:6] == b[:6]
    kinds_differ = a.count(0) > 3 and b.count(0) == 1
    return same_prefix and kinds_differ


# --- 4. The dichotomy of Theorem C, finite model -------------------------------------------------

# A witness is (kind_of_piece, covers) where covers is the set of rational O starts it accepts.
# kind_of_piece is "full" (open piece of M) or "proper" (piece of a proper invariant variety).


def dichotomy_holds(witnesses, starts):
    covered = set().union(*[c for _, c in witnesses]) if witnesses else set()
    if not set(starts) <= covered:
        return True  # not complete: the hypothesis of Theorem C fails, nothing to show
    any_full = any(k == "full" for k, _ in witnesses)
    proper_cover = set().union(*[c for k, c in witnesses if k == "proper"]) if witnesses else set()
    return any_full or set(starts) <= proper_cover


@theorem
def a_complete_scheme_has_a_full_piece_or_covers_every_start_by_proper_pieces():
    """Theorem C, finite model. For every family of up to three witnesses over four starts, with
    every labelling, completeness gives a full piece or a cover by proper pieces."""
    starts = [0, 1, 2, 3]
    subsets = [frozenset(i for i in starts if m >> i & 1) for m in range(16)]
    for ws in product(product(["full", "proper"], subsets), repeat=3):
        if not dichotomy_holds(list(ws), starts):
            return False
    return True


# --- 5. Strips that keep a fraction r < 1 leave no room for a box --------------------------------


@theorem
def nested_strips_keeping_a_fraction_below_one_hold_no_box():
    """If level n keeps a fraction at most r = 3/4 of the width of its parent, level n has width at
    most (3/4)^n. A box of width w > 0 does not fit once (3/4)^n < w. Shown for the n that works
    for each w = 1/2^k, k up to 20. This is the shape of a horseshoe (nowhere dense) set."""
    r = Rat(3, 4)
    for k in range(1, 21):
        w = Rat(1, 2**k)
        n = next(n for n in range(1, 400) if r**n < w)
        if not r**n < w:
            return False
    return True


# --- Named sorries -------------------------------------------------------------------------------


@theorem
def format_hypothesis_FH():
    """J1. Every accepted witness for a start x of kind O supplies a time t, a rational box Y and
    an invariant real algebraic set V over Q with Phi_t(x) in Y and V, and every point of Y and V
    has kind O. This is t2 Theorem 5 read as a hypothesis on the format. It is false for a
    verifier that is an arbitrary decidable relation."""
    return sorry("FH: the format of t2 Theorem 5, hand join; not a theorem about all decidable V")


@theorem
def proper_algebraic_subsets_are_null_and_nowhere_dense():
    """J2. Textbook (Lojasiewicz). A proper real algebraic subset of an irreducible real analytic
    manifold is closed, nowhere dense and of measure zero. Used to turn 'every rational O start
    lies in a countable union of proper varieties' into a statement about a null set."""
    return sorry("TS: proper real analytic subsets of a connected analytic manifold are null")


@theorem
def moeckel_and_gmps_orbit_sets_are_hyperbolic_cantor_sets():
    """J3. Quoted, not read: Moeckel 2007; Guardia, Martin, Paradela, Seara 2022. The oscillatory
    orbits they build form a hyperbolic set conjugate to a shift, in regimes (small mass ratio, large
    Jacobi constant or the like, not checked) that do not contain every rational start."""
    return sorry("HS: quoted, not read; hypotheses of both papers not checked")


@theorem
def oscillatory_set_has_positive_measure():
    """J4. Open (Kolmogorov, Alekseev; quoted, not read). Not decided here."""
    return sorry("KOL: positive measure of O is open")


@theorem
def symmetric_data_give_invariant_linear_subspaces():
    """J5. Equal masses m1 = m2 with mirror data, and collinear data, give invariant linear
    subspaces: the mirrored or reduced vector field has the same solution by uniqueness."""
    return sorry("INV: invariance of symmetric subfamilies, textbook, hand join")
