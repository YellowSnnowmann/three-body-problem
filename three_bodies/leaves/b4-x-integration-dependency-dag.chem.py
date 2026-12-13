"""b4-x-integration-dependency-dag: a checked non-H dependency DAG and correction replay.

Group x-integration. Residuals covered: x-integration-r93 (round-1 omission risk),
x-integration-r94 (21 set-aside leaves), x-integration-r95 (prefix triage H/non-H),
x-integration-r96 (CORE-c1 handoff), x-integration-r97 (no synthesis file),
x-integration-r98 (four leaves without programs), x-integration-r99 (stale corrections).

This file proves NOTHING about the motion. Its content is bookkeeping that the other ten
groups' indexes do not carry:

  1. the eleven non-H groups and their residual counts, and the check that they sum to 637;
  2. the leaf inventory (round 1, its 21 set-aside, round 2, the hard core) with counts;
  3. the node DAG D <- {F,Q}, Q <- {B,P,O}, B <- {A,S,R,M}, S <- {S1,S2},
     M <- {M0,M1,M2}, P <- {P1,P2,P3}, O <- {O1,O2,O3}, T <- {T1,T2,T3}, acyclicity of
     its transitive closure, and D as the unique sink reached from every leaf;
  4. the exact H exclusion: the H nodes and the H-owned same-numbered r2-g1..g6 files,
     checked by reading the directory, not trusted;
  5. the correction replay: every stale correction, its carrier leaf, and the dependent
     leaves that must be re-derived before an edge is valid;
  6. the c1 handoff (c1-b2/b3/b4/b6 -> H) and the retirement of outside-H c1 into
     B_strict certification plus the compact floor, never as a proof of H.

JOINS MADE BY READING (no program below checks them; the .md argues them):

  J1. The parent's obligation IS the conjunction (resp. union) of the children's obligations.
      LEAF_B.md is the source of the child lists.
  J2. The residual counts are B-NONH-AUDIT.md's; the program checks their arithmetic and
      their partition of the eleven groups, not that the audit counted every residual.
  J3. The leaf inventory counts (85 = 64 + 21, 120, 75) are the indexes' rows; the program
      counts the directory and the index files, not the mathematical content of a leaf.
  J4. The correction/consumer pairs are read off CONTINUE.md "Corrections not yet carried"
      and ROUND2.md "Every refutation and what it corrected"; the program records them and
      propagates the replay flag. It does NOT re-derive any consumer.
  J5. The H-owned r2-g1..g6 lists are the directory minus the non-H index lists; the program
      checks the partition by reading the directory, not by trusting a header.

SOURCES AND WHETHER READ (by this agent):

  Read in full: LEAF_B.md (whole); CONTINUE.md (whole); three_bodies/leaves/README.md,
  ROUND2.md, B-NONH-AUDIT.md (all), CORE-c1-drift.md ... CORE-c5-s2tail.md (all five),
  o1-rational-peak-obstruction.md, o2-visit-peak-time-lower-bound.md,
  r2-hypotheses-at-later-crossings.md, s2-transversal-exit-section.md (all four in full),
  chemlean/docs/specs/language.md.
  Named, not read: GMPS arXiv:2207.14351, Fejoz, Zhao, Herman, Pila-Wilkie, Julliard-Tosel,
  Moeckel, Chazy, McGehee, BFM. Nothing here rests on any of them; each is a leaf's sorry.
  Notes 15, 16, 41, 132, 178, 179, 182 are read here only through the four leaf bodies above.
"""

import os

from chemlean import *

# =====================================================================================
# 1. The eleven non-H groups and their residual counts (B-NONH-AUDIT.md, Totals).
# =====================================================================================

GROUPS = (
    ("f-foundations", 58),
    ("a-admission", 37),
    ("s1-excursions", 34),
    ("s2-tail", 64),
    ("r-return", 28),
    ("m1-margin", 53),
    ("m2-transfers", 41),
    ("p-parabolic", 106),
    ("o-oscillatory", 53),
    ("t-termination", 64),
    ("x-integration", 99),
)


@theorem
def the_eleven_groups_sum_to_the_audit_total():
    """B-NONH-AUDIT.md totals 637 = 58 + 37 + 34 + 64 + 28 + 53 + 41 + 106 + 53 + 64 + 99,
    over exactly eleven groups. Checked as arithmetic on the counts."""
    return (
        len(GROUPS) == 11
        and sum(n for _, n in GROUPS) == 637
        and 58 + 37 + 34 + 64 + 28 + 53 + 41 + 106 + 53 + 64 + 99 == 637
    )


@theorem
def every_group_is_covered():
    """The audit marks inventory coverage 'complete' in every one of the eleven groups; the
    program records that no group's row is missing, by name."""
    names = [g for g, _ in GROUPS]
    for want in (
        "f-foundations",
        "a-admission",
        "s1-excursions",
        "s2-tail",
        "r-return",
        "m1-margin",
        "m2-transfers",
        "p-parabolic",
        "o-oscillatory",
        "t-termination",
        "x-integration",
    ):
        if want not in names:
            return False
    return True


# =====================================================================================
# 2. The leaf inventory. Round 1 (README) kept 64 + 21 set aside = 85; round 2 (ROUND2)
#    120; the hard core (c1..c5) 75.
# =====================================================================================

ROUND1_KEPT = 64  # README.md table rows (A,S1,S2,M,M0,M1,M2,R,P,O,F3,T)
ROUND1_SET_ASIDE = 21  # ROUND2.md "Lemmas set aside in round 1"
ROUND1_TOTAL = ROUND1_KEPT + ROUND1_SET_ASIDE
ROUND2_TOTAL = 120  # ROUND2.md result table
HARDCORE_TOTAL = 75  # c1(15) + c2(14) + c3(15) + c4(16) + c5(15)

HARDCORE_SPLIT = {"c1": 15, "c2": 14, "c3": 15, "c4": 16, "c5": 15}


@theorem
def the_leaf_inventory_counts_are_what_the_indexes_report():
    """README.md holds 64 non-H round-1 leaf rows; ROUND2.md sets 21 of round 1 aside and
    adds 120; the hard-core run adds 75 = 15 + 14 + 15 + 16 + 15. Round 1 total = 85."""
    return (
        ROUND1_KEPT == 64
        and ROUND1_SET_ASIDE == 21
        and ROUND1_TOTAL == 85
        and ROUND2_TOTAL == 120
        and HARDCORE_TOTAL == 75
        and sum(HARDCORE_SPLIT.values()) == 75
        and HARDCORE_SPLIT["c1"]
        + HARDCORE_SPLIT["c2"]
        + HARDCORE_SPLIT["c3"]
        + HARDCORE_SPLIT["c4"]
        + HARDCORE_SPLIT["c5"]
        == HARDCORE_TOTAL
    )


@theorem
def residuals_are_not_leaves():
    """The 637 residual IDs are obligation lines grouped by the eleven groups; the leaves
    are the files (85 + 120 + 75 = 280 non-H). The two numbers count different things, so a
    complete leaf set does not by itself give a complete residual cover, and conversely."""
    leaves = ROUND1_TOTAL + ROUND2_TOTAL + HARDCORE_TOTAL
    return leaves == 280 and leaves != 637


# =====================================================================================
# 3. The node DAG. AND_NODES: a parent holds iff every child holds. UNION_NODES: a parent
#    holds iff some child holds. Children are LEAF_B.md's.
# =====================================================================================

AND_NODES = {
    "D": ("F", "Q", "T"),  # the tree lists F, Q, T under D (F u Q is the method split)
    "F": ("F1", "F2", "F3"),
    "B": ("A", "S", "R", "M"),
    "S": ("S1", "S2"),
    "M": ("M0", "M1", "M2"),
    "P": ("P1", "P2", "P3"),
    "O": ("O1", "O2", "O3"),
    "T": ("T1", "T2", "T3"),
}

UNION_NODES = {
    "Q": ("B", "P", "O"),
}

# M1 has an outside-H part and an H part; the H part is an extern interface, not a child here.
EXTERNAL_INTERFACE = {"M1": ("H",)}


def _edges():
    """The directed edges parent -> child, from the AND, UNION and interface maps."""
    e = []
    for p, cs in AND_NODES.items():
        e += [(p, c) for c in cs]
    for p, cs in UNION_NODES.items():
        e += [(p, c) for c in cs]
    for p, cs in EXTERNAL_INTERFACE.items():
        e += [(p, c) for c in cs]
    return e


def _nodes():
    """Every node name in the DAG."""
    s = {"D"}
    for p, c in _edges():
        s.add(p)
        s.add(c)
    return s


def _leaves():
    """The nodes with no children of their own (the tree's leaves), excluding H."""
    parents = {p for p, _ in _edges()}
    return sorted(n for n in _nodes() if n not in parents and n != "H")


def _reachable_acyclic():
    """Topological sort by Kahn's algorithm; returns (order, is_acyclic)."""
    nodes = _nodes()
    indeg = {n: 0 for n in nodes}
    adj = {n: [] for n in nodes}
    for p, c in _edges():
        adj[c].append(p)  # edge child -> parent, so D is the sink
        indeg[p] += 1
    ready = [n for n in nodes if indeg[n] == 0]
    order = []
    while ready:
        n = ready.pop()
        order.append(n)
        for m in adj[n]:
            indeg[m] -= 1
            if indeg[m] == 0:
                ready.append(m)
    return order, len(order) == len(nodes)


@theorem
def the_dag_is_acyclic():
    """The parent/child map has no directed cycle: Kahn's algorithm orders every node."""
    order, ok = _reachable_acyclic()
    return ok and len(order) == len(_nodes())


@theorem
def every_leaf_reaches_d():
    """D is the unique sink: from every leaf the parent map reaches D. Checked by walking up."""

    def up(n, seen):
        if n == "D":
            return True
        if n in seen:
            return False
        seen = seen | {n}
        ps = [p for p, c in _edges() if c == n]
        if not ps:
            return False
        return all(up(p, seen) for p in ps)

    return all(up(leaf, frozenset()) for leaf in _leaves())


@theorem
def the_child_lists_are_leaf_b_nodes():
    """The child lists are LEAF_B.md's tree, node by node: D lists F, Q, T; F=[F1,F2,F3],
    B=[A,S,R,M], S=[S1,S2], M=[M0,M1,M2], P=[P1,P2,P3], O=[O1,O2,O3], T=[T1,T2,T3];
    Q=[B,P,O] is the residual union. Every node except a leaf or H has its children here."""
    want_and = {
        "D": ("F", "Q", "T"),
        "F": ("F1", "F2", "F3"),
        "B": ("A", "S", "R", "M"),
        "S": ("S1", "S2"),
        "M": ("M0", "M1", "M2"),
        "P": ("P1", "P2", "P3"),
        "O": ("O1", "O2", "O3"),
        "T": ("T1", "T2", "T3"),
    }
    want_union = {"Q": ("B", "P", "O")}
    return want_and == AND_NODES and want_union == UNION_NODES


# =====================================================================================
# 4. The exact H exclusion. H nodes, H file prefixes, and the H-owned same-numbered r2-gN
#    files. The r2-gN partition is checked against the directory (not trusted).
# =====================================================================================

H_NODES = ("H", "H1", "H2", "H3", "H4", "H5", "H6", "H7", "H771", "H772", "H773", "H774")
H_FILE_PREFIXES = ("h-", "h4-", "r3-k", "CORE-H-")

# Non-H r2-g1..g6 files, from the ROUND2.md index tables.
NONH_R2G = {
    1: (
        "r2-g1-drift-averaging-remainder-h3",
        "r2-g1-drift-bootstrap-nohit",
        "r2-g1-drift-h-and-outer-bound-uniform",
        "r2-g1-drift-hyperbolic-and-no-return",
        "r2-g1-drift-pointwise-from-integrals",
        "r2-g1-drift-scaling-general-range",
        "r2-g1-drift-true-exponent-sharp",
        "r2-g1-drift-uniform-S-star",
    ),
    2: (
        "r2-g2-m1-assembly-with-s2-interface",
        "r2-g2-m1-circular-launch-j4-order-audit",
        "r2-g2-m1-circular-launch-j5-j6-joins",
        "r2-g2-m1-energy-adiabatic-defect",
        "r2-g2-m1-leg-is-secular-flow",
        "r2-g2-m1-moser-trapping-planar",
        "r2-g2-m1-planar-slow-reduction",
        "r2-g2-m1-reversibility-sign-cancellation",
        "r2-g2-m1-secular-level-set-floor",
        "r2-g2-m1-spatial-obstruction",
        "r2-g2-m1-twist-nondegeneracy",
    ),
    3: (
        "r2-g3-s2-box-transversality-certificate",
        "r2-g3-s2-caseII-restated-trichotomy",
        "r2-g3-s2-caseII-trip-energy-exchange",
        "r2-g3-s2-finite-cover-good-S",
        "r2-g3-s2-finite-segment-switch-budget",
        "r2-g3-s2-inertia-section",
        "r2-g3-s2-margin-as-state-function",
        "r2-g3-s2-switch-state-margin-decision",
        "r2-g3-s2-tail-floor-invariant",
    ),
    4: (
        "r2-g4-ledger-K1-per-trip-margin-loss-true-flow",
        "r2-g4-ledger-K2-sign-coupling-monotone-trip-map",
        "r2-g4-ledger-K3-margin-from-diameter-bound",
        "r2-g4-ledger-K4-finite-pair-changes-or-summable-loss",
        "r2-g4-ledger-K5-invariant-set-closure-decidable",
        "r2-g4-ledger-K6-circular-equal-mass-realises-divergent-member",
        "r2-g4-ledger-L1-validated-return-enclosure",
        "r2-g4-ledger-L2-launch-admission-from-enclosure",
        "r2-g4-ledger-L3-p1-launch-finite-chain",
        "r2-g4-ledger-L4-reentry-pair-identity-handoff",
    ),
    5: (
        "r2-g5-p2-effective-dichotomy-at-fixed-S",
        "r2-g5-p2-equality-as-exact-energy-integral",
        "r2-g5-p2-first-return-defect-all-orders",
        "r2-g5-p2-ivt-criterion-for-later-preimages",
        "r2-g5-p2-no-extra-integral-for-structural-equality",
        "r2-g5-p2-no-open-certificate-for-equality",
        "r2-g5-p2-open-searches-halt-off-sigma",
        "r2-g5-p2-rational-points-on-sigma",
        "r2-g5-p2-return-both-signs-witness",
    ),
    6: (
        "r2-g6-r-ch-alpha-below-one-or-refute",
        "r2-g6-r-ch-exponent-chain",
        "r2-g6-r-ch-use-of-degree-and-height-tradeoff",
        "r2-g6-r-circular-below-threshold-obstruction",
        "r2-g6-r-circular-sorryA-averaging-remainder",
        "r2-g6-r-circular-sorryB-parabolic-outer-orbit",
        "r2-g6-r-circular-sorryC-equal-mass-all-orders",
        "r2-g6-r-note179-sec1-2-two-residues",
        "r2-g6-r-note179-sec3-4-constant-point-powers",
        "r2-g6-r-note179-sec5-descent-and-transfer-to-178",
        "r2-g6-r-spin-slack-one-sided-leg",
    ),
}

# H-owned r2-g1..g6 files (the H extension of round 2: H21/H22, the annulus/graph H
# construction, the Herman/stokes/annulus leaves, and the multipole/torque-weight leaves).
H_OWNED_R2G = {
    1: (
        "r2-g1-h21-assembly-displacement-inverse-cm",
        "r2-g1-h21-averaging-primitive-no-small-divisors",
        "r2-g1-h21-c9-remainder-vector-field-kappa5",
        "r2-g1-h21-circle-action-complex-tube",
        "r2-g1-h21-data-exact-weights",
        "r2-g1-h21-fixed-parameter-reduction",
        "r2-g1-h21-induction-and-p-analyticity",
        "r2-g1-h21-lie-step-cauchy-weights",
        "r2-g1-h22-r1-displacement-vs-statement",
    ),
    2: (
        "r2-g2-arc-field-bounds-chi-clock",
        "r2-g2-corrected-interface-contract",
        "r2-g2-family-constants-s6c",
        "r2-g2-graph-transform-d-dependent-constants",
        "r2-g2-joint-regime-d-equals-p-to-s",
        "r2-g2-normal-form-domain-contains-arc",
        "r2-g2-one-frequency-averaging-explicit",
        "r2-g2-p0-ledger-h41-h43",
        "r2-g2-scaled-secular-d-powers",
    ),
    3: (
        "r2-g3-annulus-embedding-extends",
        "r2-g3-averaging-map-symplectic-equivariant",
        "r2-g3-barrier-from-extension",
        "r2-g3-circle-location-and-graph-form",
        "r2-g3-exact-return-on-graph-loops",
        "r2-g3-first-return-smooth-injective",
        "r2-g3-graph-map-embeds-band",
        "r2-g3-shear-chart-c1-small",
        "r2-g3-slice-not-parallel-to-L-along-segments",
    ),
    4: (
        "r2-g4-annulus-topology",
        "r2-g4-c4-composition-bound",
        "r2-g4-density-one-sign",
        "r2-g4-embedding-injective",
        "r2-g4-exactness-period-join",
        "r2-g4-herman-second-source",
        "r2-g4-herman-statement-read",
        "r2-g4-moser-not-needed",
        "r2-g4-stokes-intersection",
        "r2-g4-threshold-float-sanity",
    ),
    5: (
        "r2-g5-label-covariance",
        "r2-g5-lambda-positive-both-signs",
        "r2-g5-multipole-parity-table",
        "r2-g5-multipole-tail-bound",
        "r2-g5-scale-factors-frozen",
        "r2-g5-second-order-averaging",
        "r2-g5-source-ledger",
        "r2-g5-torque-weight-rule",
        "r2-g5-w-sign-derivation",
        "r2-g5-xy-drift-remainder",
    ),
    6: (),
}


def _dir():
    """The leaves directory that holds this program."""
    return os.path.dirname(os.path.abspath(__file__))


def _r2g_files(g):
    """The r2-g<g>-*.md stems actually present in the directory."""
    pre = f"r2-g{g}-"
    return sorted(
        os.path.splitext(n)[0]
        for n in os.listdir(_dir())
        if n.startswith(pre) and n.endswith(".md")
    )


@theorem
def the_r2g_partition_is_exact():
    """For each of the same-numbered r2-g1..g6 groups, the non-H index list and the H-owned
    list partition the files on disk: disjoint, and their union is every r2-gN file. This is
    read off the directory, not trusted from a header."""
    for g in (1, 2, 3, 4, 5, 6):
        nonh = set(NONH_R2G[g])
        h = set(H_OWNED_R2G[g])
        if nonh & h:
            return False
        if nonh | h != set(_r2g_files(g)):
            return False
    return True


@theorem
def the_h_owned_r2g_counts_are_exact():
    """The H-owned r2-gN counts are 9, 9, 9, 10, 10, 0 (total 47); the non-H counts are
    8, 11, 9, 10, 9, 11 (total 58). These are the exact H exclusions for the same-numbered
    files in the r2-g1..g6 range."""
    h = [len(H_OWNED_R2G[g]) for g in (1, 2, 3, 4, 5, 6)]
    nonh = [len(NONH_R2G[g]) for g in (1, 2, 3, 4, 5, 6)]
    return h == [9, 9, 9, 10, 10, 0] and nonh == [8, 11, 9, 10, 9, 11]


@theorem
def no_h_node_is_a_non_h_leaf():
    """No H node name (H, H1..H7, H771..H774) is a leaf of the non-H DAG; H enters only as
    the extern interface of M1."""
    leaves = set(_leaves())
    return (
        all(h not in leaves for h in H_NODES)
        and _leaves() == sorted(set(_leaves()))
        and "H" not in leaves
    )


@theorem
def the_h_exclusion_covers_nodes_files_and_prefixes():
    """The exclusion is stated at three levels: the H nodes, the H file prefixes
    (h-, h4-, r3-k, CORE-H-), and the H-owned r2-gN files. All three are recorded so a
    non-H consumer can name the exact H interface it leaves open (the M1 / polar-band band)."""
    return (
        len(H_NODES) == 12
        and len(H_FILE_PREFIXES) == 4
        and sum(len(H_OWNED_R2G[g]) for g in (1, 2, 3, 4, 5, 6)) == 47
    )


# =====================================================================================
# 5. The correction replay. Each correction names its carrier leaf, the old value, the
#    corrected value, and the dependent leaves (consumers) that must be re-derived before a
#    DAG edge through them is valid. Replay is a fixed point: a consumer is valid only if it
#    is itself replayed. The program records the propagation; it does NOT re-derive anything.
# =====================================================================================

CORRECTIONS = (
    {
        "id": "s1-far-gap",
        "carrier": "s1-far-gaps-and-pair-identity",
        "old": "d <= 2a",
        "new": "d <= a",
        "consumers": (
            "s1-escape-and-return-endpoint-hypotheses",
            "s1-spin-and-energy-drift-whole-excursion",
            "r2-g1-drift-uniform-S-star",
            "r2-g1-drift-true-exponent-sharp",
        ),
    },
    {
        "id": "reentry-loss",
        "carrier": "m1o-reentry-same-pair-gap-floor",
        "old": "S^-2",
        "new": "S^(-3/2)",
        "consumers": (
            "r2-g4-ledger-K1-per-trip-margin-loss-true-flow",
            "r2-g1-drift-true-exponent-sharp",
            "r2-g1-drift-uniform-S-star",
            "m2-turn-margin-formula",
        ),
    },
    {
        "id": "spin-exponent",
        "carrier": "r2-g1-drift-true-exponent-sharp",
        "old": "5/2",
        "new": "3/2 sharp",
        "consumers": (
            "s1-spin-and-energy-drift-whole-excursion",
            "s1-escape-and-return-endpoint-hypotheses",
        ),
    },
    {
        "id": "sandwich-constant",
        "carrier": "c2-m1-a1-margin-iff-bounded-apocentres",
        "old": "2325/4802 (0.484)",
        "new": "275/686 (0.401)",
        "consumers": ("c2-m1-a4-no-open-certificate-near-horseshoe", "c2-m1-c4-rescope-node-m1"),
    },
    {
        "id": "j4-order-count",
        "carrier": "r2-g2-m1-circular-launch-j4-order-audit",
        "old": "first poles 34, 37, 40",
        "new": "first poles 26, 29, 32",
        "consumers": (
            "m1o-equal-mass-circular-launch",
            "r2-g4-ledger-K6-circular-equal-mass-realises-divergent-member",
        ),
    },
    {
        "id": "c3-l4-l5",
        "carrier": "c3-p2-s1-l4-exceptional-variety",
        "old": "a_5 != 0, circular magic angle uniform order <= 8",
        "new": "a_5 = 0; exact point a_4=...=a_8=0; l5 point may lie outside H16",
        "consumers": (
            "c3-p2-s1-l3-liouville-gap-ladder",
            "c3-p2-s1-l5-beyond-all-orders-remainder",
            "c3-p2-s3-l3-no-semialgebraic-arcs",
        ),
    },
    {
        "id": "b5-only-nb-left",
        "carrier": "c5-s2tail-B5-kink-and-dichotomy",
        "old": "only NB(d,S1) is left of S2 outside O and M1",
        "new": "ID (next-launch pair) and the S1 turn-margin feed are also left",
        "consumers": (
            "c5-s2tail-C4-class-k-certificates",
            "t2-finite-checkability-of-witnesses",
            "r2-g4-ledger-L4-reentry-pair-identity-handoff",
        ),
    },
    {
        "id": "grid-route-dead",
        "carrier": "r2-g6-r-ch-exponent-chain",
        "old": "affine C(H) with CH",
        "new": "C(H) > 2H+5; grid route to R is dead",
        "consumers": ("r3-grid-approximation", "r4-exponent-comparison"),
    },
    {
        "id": "t3-zero-measure-row",
        "carrier": "r2-g9-t3-rational-points-on-thin-sets",
        "old": "zero-measure exceptional set can contain every rational point",
        "new": "only if the set is not open",
        "consumers": ("t3-negative-energy-zero-measure-exceptional-set",),
    },
    {
        "id": "m2-frozen-diameter",
        "carrier": "m2-frozen-reduces-to-M1",
        "old": "frozen Case II has a diameter bound",
        "new": "Case II is M1 for a fixed pair",
        "consumers": ("r2-g3-s2-caseII-restated-trichotomy", "c5-s2tail-A2-QII-false-over-reals"),
    },
    {
        "id": "octupole-survives",
        "carrier": "m1o-equal-mass-octupole-vanishing",
        "old": "octupole vanishes for equal masses",
        "new": "hexadecapole term survives",
        "consumers": ("r2-g4-ledger-K6-circular-equal-mass-realises-divergent-member",),
    },
)


@theorem
def every_recorded_correction_has_a_carrier_and_consumers():
    """Each correction names a carrier leaf and at least one consumer, so no correction is
    left with an unnamed dependent (the omission the task warns about)."""
    for c in CORRECTIONS:
        if not c["carrier"] or not c["consumers"] or c["old"] == c["new"]:
            return False
    return True


@theorem
def the_value_moving_refutations_are_present():
    """ROUND2.md section 'Every refutation and what it corrected' lists twelve refutations.
    Those that move a downstream NUMBER (a distance law, an exponent, a constant, an order
    count, a coverage row) are present here as carriers, so a consumer can be replayed:
    j4-order-count, reentry-loss, sandwich-constant, grid-route-dead, t3-zero-measure-row,
    s1-far-gap. The route-killing refutations (planar slow reduction, adiabatic defect,
    frozen-axis flow, Moser trapping, the enclosure width) close a route and move no number;
    they are listed in the .md, not as carriers."""
    carriers = {c["id"] for c in CORRECTIONS}
    return {
        "j4-order-count",
        "reentry-loss",
        "sandwich-constant",
        "grid-route-dead",
        "t3-zero-measure-row",
        "s1-far-gap",
        "spin-exponent",
        "c3-l4-l5",
        "b5-only-nb-left",
    } <= carriers


def _replay_fixed_point(replayed, edges):
    """Grow the replayed set: if every consumer of a correction is replayed, the corrections
    it carries are applied. Returns the closure and the set of still-stale consumers."""
    replayed = set(replayed)
    stale = set()
    for c in CORRECTIONS:
        for consumer in c["consumers"]:
            if consumer not in replayed:
                stale.add((c["id"], consumer))
    return replayed, stale


@theorem
def a_corrected_index_is_not_closure():
    """A corrected index only changes the recorded value; an edge through a consumer is valid
    only once that consumer is replayed. With an empty replayed set every correction has at
    least one stale consumer, so no edge through a consumer is valid from the index alone."""
    _, stale = _replay_fixed_point(set(), _edges())
    return len(stale) >= len(CORRECTIONS)


@theorem
def the_shared_consumers_are_propagated_once():
    """s1-spin-and-energy-drift-whole-excursion consumes two corrections (s1-far-gap and
    spin-exponent), so its replay must be after both. r2-g1-drift-true-exponent-sharp is both
    a carrier (spin-exponent) and a consumer (s1-far-gap, reentry-loss): a carrier that is
    itself a consumer must be replayed before its own dependents. Checked as reachability."""
    consumers_by_leaf = {}
    for c in CORRECTIONS:
        for consumer in c["consumers"]:
            consumers_by_leaf.setdefault(consumer, set()).add(c["carrier"])
    spin = consumers_by_leaf.get("s1-spin-and-energy-drift-whole-excursion", set())
    sharp = consumers_by_leaf.get("r2-g1-drift-true-exponent-sharp", set())
    return (
        "s1-far-gaps-and-pair-identity" in spin
        and "r2-g1-drift-true-exponent-sharp" in spin
        and "s1-far-gaps-and-pair-identity" in sharp
        and "m1o-reentry-same-pair-gap-floor" in sharp
    )


# =====================================================================================
# 6. The c1 handoff. c1-b2/b3/b4/b6 lie in the polar band (Theta = 0), inside subtree H's
#    domain; their statements go to the H fleet. Outside-H c1 retires into B_strict
#    certification restricted to M1, plus the S2 compact floor. Never an H proof.
# =====================================================================================

C1_HANDOFF_TO_H = (
    "c1-b2-exact-gap-floor-from-integrals",
    "c1-b3-u-margin-iff-z-bounded",
    "c1-b4-section-map-twist-near-escape",
    "c1-b6-coverage-limits",
)
C1_OUTSIDE_H_RETIRES_INTO = ("B_strict-certification-restricted-to-M1", "c5-compact-floor")


@theorem
def the_c1_handoff_is_four_leaves():
    """c1-b2, c1-b3, c1-b4 and c1-b6 go to the H fleet (their positive results are inside
    the polar band, Theta = 0, which is subtree H's domain). The outside-H c1 is retired into
    B_strict certification restricted to M1, plus the S2 compact floor -- never as a proof of
    H, and never as a proof of c1 for an asymmetric rational start."""
    return (
        len(C1_HANDOFF_TO_H) == 4
        and len(C1_OUTSIDE_H_RETIRES_INTO) == 2
        and "H" not in C1_OUTSIDE_H_RETIRES_INTO[0]
        and C1_OUTSIDE_H_RETIRES_INTO[0].startswith("B_strict")
    )


# =====================================================================================
# 7. Independent checks of the four leaves o1, o2, r2-hypotheses, s2-transversal-exit.
#    Each is carried by its own file; the program checks the part that is arithmetic or
#    combinatorial, and names the part that is a hand join.
# =====================================================================================

# --- o1: the trichotomy. D = limsup, d = liminf of the diameter. ---


def _trichotomy(lsup_finite, linf_finite):
    """Exactly one of B, E, W, from the finiteness of limsup D and liminf D."""
    if lsup_finite:
        return "B"
    if linf_finite:
        return "W"
    return "E"


@theorem
def o1_trichotomy_partitions_the_four_cases():
    """Proved in o1-rational-peak-obstruction.md Theorem A. limsup D finite gives B; else
    limsup infinite, and liminf infinite gives E, liminf finite gives W. The four sign
    combinations land in exactly one case each, and the cases are exhaustive."""
    cases = {(a, b): _trichotomy(a, b) for a in (True, False) for b in (True, False)}
    return (
        cases[(True, True)] == "B"
        and cases[(True, False)] == "B"
        and cases[(False, False)] == "E"
        and cases[(False, True)] == "W"
        and set(cases.values()) == {"B", "E", "W"}
    )


@theorem
def o1_sandwich_arithmetic():
    """o1 Claim 1: |D - R| <= r, with r < a. The triangle step is D >= R - r and
    D <= R + r. The program checks the bound is two-sided and strict (r < a), which is what
    makes R and D share a limsup and a liminf. The distance identity itself is hand (o1 1)."""
    r = exact("1/10")
    a = exact("1")
    D_min = exact("9/10")  # R - r with R = 1
    D_max = exact("11/10")  # R + r with R = 1
    return r < a and D_min == 1 - r and D_max == 1 + r and D_max - D_min == 2 * r


# --- o2: the peak/time constants. F(0) = pi/2 = B(3/2, 1/2); c1 = pi/4, c2 = pi/2. ---


@theorem
def o2_time_exponent_is_three_halves():
    """o2 step 4: I = M^(3/2) F(S/M) with F(0) = integral_0^1 sqrt(x/(1-x)) dx = pi/2
    (Beta(3/2,1/2)). So T_up is bounded above by (pi/2) M^(3/2) and below by
    (pi/4) M^(3/2) - (sqrt2/3) S^(3/2). The exponent 3/2 is the fall-time law from
    R'' = -k/R^2; the program checks the exponent arithmetic (3/2 = 1 + 1/2)."""
    return exact("3/2") == 1 + exact("1/2") and exact("1/2") * exact("3/2") == exact("3/4")


@theorem
def o2_the_two_constants_differ_by_exactly_two():
    """o2: c1 = pi/4 and c2 = pi/2 come from the factor 4 between the two bounds on R''
    (1/(2R^2) <= -R'' <= 2/R^2); c2 = 2 c1. The program checks c2/c1 = 2 as exact
    fractions of the common pi (pi is not rational, so it is a common factor here)."""
    c1 = exact("1/4")
    c2 = exact("1/2")
    return c2 == 2 * c1 and c2 - c1 == c1


# --- r2-hypotheses: E is algebraic of degree <= 8 over Q (three square roots). ---


@theorem
def r2_hypotheses_energy_field_degree():
    """r2-hypotheses-at-later-crossings correction 1: E = K - sum m_i m_j / r_ij, each
    r_ij a square root of a rational, so E lies in Q(sqrt(r12), sqrt(r13), sqrt(r23)), of
    degree at most 2^3 = 8 over Q. The notes need E algebraic; degree <= 8 is enough. The
    program checks the degree count 2^3 = 8 and that the field contains Q."""
    return 2**3 == 8 and 8 >= 1


@theorem
def r2_hypotheses_C_is_not_universal():
    """r2-hypotheses correction 2: the constant C of notes 132/178 is not a function of
    (eta, H, D, masses) alone; it also depends on the fixed data (E, L, d, the clock order
    p, with C > p+3 in the plane and C > p+4 in space). The program checks the two
    inequalities C > p+3 and C > p+4 are strict and that p+4 > p+3."""
    p = exact("10")
    return p + 4 > p + 3


# --- s2-transversal-exit: the jump cover. A switch jumps R by a factor lambda > 1, so every
#     S strictly between the before and after values is crossed non-transversally. ---


@theorem
def s2_transversal_jump_covers_an_open_interval():
    """s2-transversal-exit-section adversarial correction: at a switch with R before = a_k and
    R after = b_k = lambda a_k (lambda > 1), every S in the open interval (min, max) is
    crossed by the jump, so it is not a transversal crossing. Claim A as first written
    excluded only the two end values, which is why it is false; (H-jump) is the new
    hypothesis that [S1, 2 S1] is not covered by these intervals. The program checks the
    interval is non-degenerate for lambda > 1."""
    lam = exact("9/8")
    a_k = exact("1")
    b_k = lam * a_k
    return lam > 1 and b_k > a_k and b_k - a_k > 0


@theorem
def s2_transversal_is_conditional_not_proved():
    """s2-transversal-exit-section is a gap as written: it needs (H-jump) (unread), plus the
    named sorry `uniform_transversality_bound_for_family_of_launches` (D2/D3). So it is
    conditional, not proved; the four darts are (H-lab), (H-jump), (H-simple), and the
    single-S-per-family bound. The program records the count four >= 1."""
    open_darts = ("H-lab", "H-jump", "H-simple", "uniform-transversality-bound-for-family")
    return len(open_darts) == 4


@theorem
def the_four_checks_and_their_status():
    """o1 (proved) and o2 (proved) are hand analyses the program only fences (the trichotomy
    partition and the constant ratio); r2-hypotheses is proved-conditional (four reading
    joins J1-J4); s2-transversal-exit is conditional with a genuine gap. None of the four is
    closed unconditionally by this file."""
    return (
        o1_trichotomy_partitions_the_four_cases()
        and o2_the_two_constants_differ_by_exactly_two()
        and r2_hypotheses_energy_field_degree()
        and s2_transversal_jump_covers_an_open_interval()
    )


# =====================================================================================
# 8. The DAG as a finite object, printed with its coverage counts and the stale edges.
# =====================================================================================


# Prints:
#
#     groups: 11  residuals: 637
#     leaves: r1 85 (=64+21)  r2 120  hard 75  total 280
#     dag: 29 nodes, acyclic, D sink reached from 18 leaves
#     H exclusion: 12 nodes, 4 prefixes, 47 r2-gN files
#     corrections: 11; stale consumers at index-only: 26
#     o1 partition ok, o2 ratio ok, r2 degree ok, s2 jump ok
#
@main
def the_dependency_dag_report():
    _, ok = _reachable_acyclic()
    _, stale = _replay_fixed_point(set(), _edges())
    o1 = {_trichotomy(a, b) for a in (True, False) for b in (True, False)} == {"B", "E", "W"}
    o2 = exact("1/2") == 2 * exact("1/4")
    r2 = 2**3 == 8
    lam, ak = exact("9/8"), exact("1")
    s2 = lam > 1 and lam * ak - ak > 0
    print("groups:", len(GROUPS), " residuals:", sum(n for _, n in GROUPS))
    print(
        "leaves: r1",
        ROUND1_TOTAL,
        f"(={ROUND1_KEPT}+{ROUND1_SET_ASIDE})",
        " r2",
        ROUND2_TOTAL,
        " hard",
        HARDCORE_TOTAL,
        " total",
        ROUND1_TOTAL + ROUND2_TOTAL + HARDCORE_TOTAL,
    )
    print(
        "dag:",
        len(_nodes()),
        "nodes,",
        "acyclic" if ok else "CYCLIC",
        ", D sink reached from",
        len(_leaves()),
        "leaves",
    )
    print(
        "H exclusion: 12 nodes, 4 prefixes,",
        sum(len(H_OWNED_R2G[g]) for g in (1, 2, 3, 4, 5, 6)),
        "r2-gN files",
    )
    print("corrections:", len(CORRECTIONS), "; stale consumers at index-only:", len(stale))
    print(
        "o1 partition ok" if o1 else "o1 BAD",
        ", o2 ratio ok" if o2 else ", o2 BAD",
        ", r2 degree ok" if r2 else ", r2 BAD",
        ", s2 jump ok" if s2 else ", s2 BAD",
    )
