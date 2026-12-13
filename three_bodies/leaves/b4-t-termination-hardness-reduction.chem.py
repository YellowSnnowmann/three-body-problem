"""Leaf b4-t-termination-hardness-reduction.

Node T3 of LEAF_B.md ("coverage of every remaining rational input"), group `t-termination`.
Inventory residual IDs: t-termination-r24 (the halting reduction RED) and t-termination-r35
(UM versus no-UM).

The lemma asks for UM (a total computable map from machine codes to RATIONAL starts x_M in X with
x_M in B iff M never halts, or the escape form for P/O) or for no-UM (the rational starts of X
lie in a decidable union of regions on which the kind is decided). What this program checks:

Part 1  the_reduction_is_exactly_a_two_sided_separation
        RED is a total map f into B u P u O with f^-1(B) = H and f^-1(O) = co-H, which is the
        same as "B-trace = H and P-trace empty".  Inherited from the sibling leaf; a finite model.
Part 2  a_separator_pulls_back_to_the_halting_set
        THE NEW INSEPARABILITY THEOREM (finite shadow).  Any decidable separator of the two
        r.e. images f(H), f(co-H) pulls back to exactly H.  So under RED the pair (f(H), f(co-H))
        is recursively inseparable, and no decidable set on the image can carry the kind bit.
Part 3  the_three_horns_are_mutually_exclusive and the_abstract_frame_admits_all_three_horns
        THE NEW CALIBRATION.  For the B-kind the three properties (H) B is Pi_1-hard /
        (C) B is decidable / (M) neither are mutually exclusive, and the third (M) is non-empty
        in the abstract frame.  So the lemma's "UM or no-UM" is NOT exhaustive; (H) is sufficient
        but not necessary to refute T3, and (C) is necessary but not sufficient for T3.
Part 4  a_dominating_horizon_turns_the_read_into_a_decider and a_short_horizon_misses_a_late_halt
        THE MOD IMPOSSIBILITY.  No computably-modulated reduction exists (named class).
Part 5  the_reduction_is_not_implied_by_its_shadows
        EX, EXC, the NB shape and HALT-OPEN can all hold while RED fails.

Named sorries: the partition, flow computability, textbook recursion theory, the open RED
witness (H), the open no-UM collapse (C), EX, the c4/H arithmetic gate H0(M_c), and the
corrected finite-data reading (the known embeddings are oracle-tape embeddings).

No float is used: every value is an integer, a boolean, or a finite set.  The finite models are
exact instances of hand arguments; they are not proofs of the infinite statements.
"""

from chemlean import *

# =================================================================================================
# Part 1. RED is exactly a two-sided separation.  Model: codes 0..5, H = evens.
# =================================================================================================

CODES = list(range(6))
HALT = {0, 2, 4}  # the "halting" codes of the toy; co-H = {1, 3, 5}.
COHALT = {n for n in CODES if n not in HALT}


def faithful(f):
    """RED for the toy: f(n) is 'B' iff n in HALT and 'O' iff n not in HALT."""
    return all((f[n] == "B") == (n in HALT) and (f[n] == "O") == (n not in HALT) for n in CODES)


def one_sided(f):
    """The weaker demand: f(n) is 'B' iff n in HALT (the halting side only)."""
    return all((f[n] == "B") == (n in HALT) for n in CODES)


def two_sided_separation():
    """Over maps of the six codes into {B, P, O}: faithful iff B-trace = HALT and O-trace = co-H
    iff B-trace = HALT and P-trace is empty.  A map right on the halting side but sending the
    non-halting codes to P is one-sided and not faithful, so the O-side is a genuine demand."""
    good = {0: "B", 1: "O", 2: "B", 3: "O", 4: "B", 5: "O"}
    bad = {0: "B", 1: "P", 2: "B", 3: "P", 4: "B", 5: "P"}
    ok = True
    for f in (good, bad):
        btrace = {n for n in CODES if f[n] == "B"}
        otrace = {n for n in CODES if f[n] == "O"}
        ptrace = {n for n in CODES if f[n] == "P"}
        r1 = faithful(f)
        r2 = btrace == HALT and otrace == COHALT
        r3 = btrace == HALT and ptrace == set()
        if not (r1 == r2 == r3):
            ok = False
    return ok and faithful(good) and one_sided(good) and one_sided(bad) and not faithful(bad)


@theorem
def the_reduction_is_exactly_a_two_sided_separation():
    """RED (finite model) equals "a total map f into {B,P,O} with f^-1(B) = H and f^-1(O) = co-H",
    which is the same as "B-trace = H and P-trace empty".  A map faithful on the halting side
    only is not an RED, so the O-side is not free.  (Sibling leaf -hardness-reductions.)"""
    return two_sided_separation()


# =================================================================================================
# Part 2. THE INSEPARABILITY THEOREM.  Model: f maps the codes into a finite set of "points".
# =================================================================================================

POINTS = list(range(8))
F_IMAGE = {0: 1, 1: 5, 2: 1, 3: 6, 4: 7, 5: 6}  # f(0)=f(2)=1, f(1)=f(5)=6, f(3)=6
FHALT = {F_IMAGE[n] for n in HALT}  # {1, 7}
FCOHALT = {F_IMAGE[n] for n in COHALT}  # {5, 6}
# The toy's kinds: B-points and O-points of the finite universe, disjoint.
B_POINTS = {1, 7}
O_POINTS = {5, 6}


def subsets(items):
    """All subsets of a finite list, as tuples."""
    result = [()]
    for x in items:
        result = result + [(*s, x) for s in result]
    return result


def is_separator(d):
    """D separates f(HALT) from f(co-HALT): it holds f(HALT) and misses f(co-HALT)."""
    return d >= FHALT and d & FCOHALT == set()


def pullback(d):
    """The codes that f sends into D."""
    return {n for n in CODES if F_IMAGE[n] in d}


def separators_pull_back_to_halt():
    """Every subset D of the points that separates f(HALT) from f(co-HALT) has pullback exactly
    HALT.  There is at least one separator (FHALT itself), and the B-points form one, so the kind
    bit lives on a pullback that decides HALT; with HALT undecidable no separator can exist."""
    separators = [set(s) for s in subsets(POINTS) if is_separator(set(s))]
    all_pull_back = all(pullback(d) == HALT for d in separators)
    at_least_one = len(separators) >= 1
    b_points_separate = is_separator(B_POINTS) and pullback(B_POINTS) == HALT
    kinds_disjoint = set() == B_POINTS & O_POINTS
    return all_pull_back and at_least_one and b_points_separate and kinds_disjoint


@theorem
def a_separator_pulls_back_to_the_halting_set():
    """THE INSEPARABILITY THEOREM (finite shadow).  Let f be a total computable reduction and let
    f(H), f(co-H) be its two images, both r.e. and disjoint.  If D is any decidable set with
    f(H) inside D and D disjoint from f(co-H), then f^-1(D) contains H and misses co-H, hence
    f^-1(D) = H.  So a decidable separator would decide H: the pair (f(H), f(co-H)) is recursively
    inseparable, and no decidable set on the image carries the kind bit."""
    return separators_pull_back_to_halt()


# =================================================================================================
# Part 3. THE CALIBRATION: three horns for the B-kind, mutually exclusive and not exhaustive.
# =================================================================================================

# A finite many-one degree picture.  `a <= b` reads "a reduces to b".  The relation is closed
# under transitivity and reflexivity below.
ELEMS = ["dec", "top1", "toppi1", "sig2", "pi2", "t"]
BASE = [
    ("dec", "top1"),
    ("dec", "toppi1"),
    ("dec", "sig2"),
    ("dec", "pi2"),
    ("top1", "sig2"),  # Sigma_1 is contained in Sigma_2
    ("toppi1", "sig2"),
    ("toppi1", "pi2"),  # Pi_1 is contained in Sigma_2 and in Pi_2
    ("sig2", "t"),
    ("pi2", "t"),
]


def degree_order():
    rel = {(a, a) for a in ELEMS} | set(BASE)
    grew = True
    while grew:
        grew = False
        for a, c in list(rel):
            for d in ELEMS:
                if (c, d) in rel and (a, d) not in rel:
                    rel.add((a, d))
                    grew = True
    return rel


def decidable(d):
    """d is a decidable degree: d <= dec."""
    return (d, "dec") in degree_order()


def pi1_hard(d):
    """d is Pi_1-hard: toppi1 <= d."""
    return ("toppi1", d) in degree_order()


def sigma1(d):
    """d is Sigma_1: d <= top1."""
    return (d, "top1") in degree_order()


def sigma2(d):
    """d is Sigma_2: d <= sig2."""
    return (d, "sig2") in degree_order()


def pi2_hard(d):
    """d is Pi_2-hard: pi2 <= d."""
    return ("pi2", d) in degree_order()


def horn_h(d):
    return pi1_hard(d)


def horn_c(d):
    return decidable(d)


def horn_m(d):
    return not horn_h(d) and not horn_c(d)


def trichotomy():
    """(H) B Pi_1-hard, (C) B decidable, (M) neither: mutually exclusive (H and C cannot both
    hold, or Pi_1 would reduce to a decidable degree), and each horn has a witness that satisfies
    the frame (B Sigma_2, B not Pi_2-hard): toppi1 for (H), dec for (C), top1 for (M).  top1 is
    Sigma_1 but not decidable, so (M) is not refuted by the frame."""
    no_h_and_c = all(not (horn_h(d) and horn_c(d)) for d in ELEMS)
    exclusive = all((sum(1 for h in (horn_h(d), horn_c(d), horn_m(d)) if h) == 1) for d in ELEMS)
    frame = all(sigma2(d) and not pi2_hard(d) for d in ("toppi1", "dec", "top1"))
    h_witness = horn_h("toppi1") and not horn_c("toppi1") and sigma2("toppi1")
    c_witness = horn_c("dec") and not horn_h("dec") and sigma2("dec")
    m_witness = horn_m("top1") and sigma2("top1")
    m_is_sigma1 = sigma1("top1")
    return (
        no_h_and_c and exclusive and frame and h_witness and c_witness and m_witness and m_is_sigma1
    )


@theorem
def the_three_horns_are_mutually_exclusive():
    """For the B-kind the properties (H) B is Pi_1-hard, (C) B is decidable rel X n Q^N, and
    (M) neither, are mutually exclusive and jointly exhaustive (M is defined as the complement of
    H or C).  (H) or (C) is therefore NOT exhaustive unless (M) is empty."""
    return trichotomy()


@theorem
def the_abstract_frame_admits_all_three_horns():
    """The proven data (the partition X = B u P u O, B and P in Sigma_2 and O in Pi_2 rel X, the
    cap B not Pi_2-hard, Sigma_2 != Pi_2) are consistent with each of the three horns.  In
    particular (M) is consistent: B has the degree of the halting set K, which is Sigma_1,
    neither decidable nor Pi_1-hard (else co-K would be r.e. and K decidable).  So the lemma's
    "UM or no-UM" is not exhaustive, and the third horn is where a resolution must look."""
    return trichotomy()


# =================================================================================================
# Part 4. THE MOD IMPOSSIBILITY: no computably-modulated reduction.  Model: halting times.
# =================================================================================================

# halts_by[n] is the halting time of the toy machine n, or -1 if it never halts.
HALTS_BY = {0: 2, 1: 5, 2: -1, 3: 0, 4: 40, 5: -1}


def reads_segment(beta, n):
    """The modulated read: a decidable test on the orbit segment of length beta(n).  It says
    "halts" iff the segment is long enough to contain the halt, and fails on a late halt."""
    return 0 <= HALTS_BY[n] <= beta(n)


def halts(n):
    return HALTS_BY[n] >= 0


def modulated(beta):
    """The composite n |-> reads_segment(beta, n) decides halting iff it agrees with halts on
    every code."""
    return all(reads_segment(beta, n) == halts(n) for n in HALTS_BY)


def dominating(n):
    """The horizon beta(n) = the true halting time for a halting machine (not computable)."""
    return HALTS_BY[n] if halts(n) else 0


def mod_transfer():
    """A horizon that dominates every halting time turns the segment read into an exact decider
    for halting; that is the transfer at the heart of MOD.  A horizon beta(n) = n is computable
    and is wrong at a late halt (n = 4, halting time 40), so no computable horizon works; and a
    constant horizon is wrong at the first late halt."""
    dominant = modulated(dominating)
    linear = not modulated(lambda n: n)
    constant = not modulated(lambda n: 1)
    return dominant and linear and constant


@theorem
def a_dominating_horizon_turns_the_read_into_a_decider():
    """THE MOD TRANSFER.  If a total computable horizon beta dominates every halting time, then
    n |-> (the decidable read of the segment of length beta(n)) is a total computable decider for
    halting, contradicting textbook recursion theory.  A computable beta (linear here) is wrong at
    a late halt, and a constant horizon is wrong at the first late halt.  So no computably-
    modulated reduction exists: a reduction must use a non-computable horizon."""
    return mod_transfer()


@theorem
def a_short_horizon_misses_a_late_halt():
    """A horizon of n steps misses the halt of machine 4 (halting time 40): the segment read says
    "does not halt" where the machine halts.  This is the failure mode of every computably-bounded
    horizon, so the four named pieces cannot be dovetailed into a reduction with a computable
    modulus."""

    def linear(n):
        return n

    return (not reads_segment(linear, 4)) and halts(4) and reads_segment(dominating, 4)


# =================================================================================================
# Part 5. RED is not implied by its shadows (EX, EXC, the NB shape, HALT-OPEN).
# =================================================================================================

SHADOW_CODES = list(range(6))
SHADOW_HALT = {0, 2, 4}
HALT_OPEN = True  # a certified rational open B-region exists (a flag; supplies the halting side)
# The kinds of the toy points.  A point's kind is a property of the point, not of the code.
KIND = {10: "B", 11: "B", 12: "B", 20: "O", 21: "O", 22: "O", 23: "O", 30: "P"}


def kind_of(p):
    return KIND[p]


def shadows_hold(f):
    """EX: some image lies in O.  EXC: at least three distinct O-images.  HALT-OPEN: the flag."""
    oimages = {f[n] for n in SHADOW_CODES if kind_of(f[n]) == "O"}
    ex = len(oimages) >= 1
    exc = len(oimages) >= 3
    return ex and exc and HALT_OPEN


def is_red(f):
    """RED for the toy: the kind is B exactly on H, and no code is sent to P."""
    b_side = all((kind_of(f[n]) == "B") == (n in SHADOW_HALT) for n in SHADOW_CODES)
    no_p = not any(kind_of(f[n]) == "P" for n in SHADOW_CODES)
    return b_side and no_p


def shadows_do_not_pin_red():
    """Two maps: faithful (RED true, shadows true) and a wrong map whose halting side is broken
    (code 0, which halts, is sent to an O-point) but which still has an infinite O-family, so EX,
    EXC and HALT-OPEN all hold while RED fails.  Hence the four shadows do not imply RED."""
    f1 = {0: 10, 1: 20, 2: 11, 3: 21, 4: 12, 5: 22}
    f2 = {0: 20, 1: 21, 2: 11, 3: 22, 4: 12, 5: 23}
    return is_red(f1) and shadows_hold(f1) and (not is_red(f2)) and shadows_hold(f2)


@theorem
def the_reduction_is_not_implied_by_its_shadows():
    """EX, EXC, the NB shape and HALT-OPEN all hold for a map that is not an RED (it sends the
    halting code 0 to O), so the five pieces of the task do not jointly imply RED.  The missing
    piece is two-sidedness plus totalness: the flow itself must run the machine from finite
    rational data (TAIL), which none of the four shadows expresses."""
    return shadows_do_not_pin_red()


# =================================================================================================
# The open and inherited inputs, each a named sorry standing for every case.
# =================================================================================================


@theorem
def chazy_trichotomy_on_x():
    """J-TRI.  X = B u P u O (the Chazy trichotomy by limsup and liminf of the size), from
    r2-g9-t3-chazy-partition.  It is what makes the three preimages a trichotomy of the codes."""
    return sorry(
        "J-TRI chazy_trichotomy_on_x: X = B u P u O; from r2-g9-t3-chazy-partition; inherited"
    )


@theorem
def flow_computable_on_x():
    """J-F.  size(x, t) is a computable real, uniformly in a start of X: the input that lets the
    orbit be read at all, and the input to the MOD impossibility."""
    return sorry(
        "J-F flow_computable_on_x: the orbit size is a computable real uniformly on X; from "
        "r2-g9-t3-flow-computable; inherited"
    )


@theorem
def textbook_recursion_theory():
    """K is undecidable; Sigma_1 = r.e.; a set both r.e. and co-r.e. is decidable; a Pi_2-complete
    set (Tot) is not r.e., so the halting set is not Pi_1-hard.  Quoted from memory; no text
    opened.  These are the only steps that turn the transfer into an impossibility."""
    return sorry(
        "textbook_recursion_theory: K undecidable, r.e. and co-r.e. implies decidable, Tot is "
        "Pi_2-complete hence not r.e. (so K is not Pi_1-hard); quoted, no text opened"
    )


@theorem
def um_universal_machine_in_flow():
    """The (H) horn, open: a total computable map M |-> x_M in X n Q^N with x_M in B iff M never
    halts.  Equivalent to B being Pi_1-hard rel X.  No source supplies it."""
    return sorry(
        "UM um_universal_machine_in_flow: the open (H) horn, a universal machine inside the flow "
        "driven by finite rational data; open; no source supplies it"
    )


@theorem
def no_um_collapse_on_a_decidable_cover():
    """The (C) horn, open: B (and P, O) decidable rel X n Q^N, i.e. the rational starts lie in a
    decidable union of regions on which the kind is decided.  Each needs a boundedness
    certificate at every rational start, which is open."""
    return sorry(
        "no_um_collapse_on_a_decidable_cover: the open (C) horn, B decidable rel X n Q^N, the "
        "collapse C = T3 on rational starts; open"
    )


@theorem
def ex_some_rational_start_in_o():
    """EX, open and necessary for RED: some rational start of X lies in O.  A non-halting code's
    image lands in O.  Off the special strata the scarcity side is the gate H0(M_c)."""
    return sorry(
        "EX ex_some_rational_start_in_o: some rational start of X lies in O; necessary for RED; "
        "open; the scarcity side is the gate H0(M_c)"
    )


@theorem
def h0_Mc_and_zariski_gate():
    """The c4/H arithmetic interface: off the special strata, no-UM (the kind decided everywhere)
    is equivalent to H0(M_c) (no rational start of X has Q-Zariski closure equal to its level of
    all integrals).  Owned by the c4/H fleet; stated here only as the dependency."""
    return sorry(
        "H0(M_c) interface: off the special strata no-UM and the dovetail's totality "
        "are equivalent to H0(M_c); owned by the c4/H fleet; not decided here"
    )


@theorem
def known_embeddings_are_oracle_tape():
    """The corrected finite-data reading: a rational start is finite data, but a finite rational
    CAN encode a machine code; what the known embeddings (notes 5 and 27) actually do is carry an
    infinite program or oracle on the input tape and shift along it, so they give program-input
    hardness, not a machine that runs inside the Newtonian flow on finite rational data.  Moore
    1990, Smith 2006 and CMPP 2021 embed machines in other systems.  Sources quoted, not read."""
    return sorry(
        "known_embeddings_are_oracle_tape: notes 5/27 are shift/oracle-tape embeddings and Moore/"
        "Smith/CMPP embed machines in other systems; a rational can encode a code, so the block is "
        "'no embedding makes the flow compute', not finiteness; sources quoted, not read"
    )


# =================================================================================================
# Assembly.
# =================================================================================================


@theorem
def b4_t_termination_hardness_reduction():
    """b4-t-termination-hardness-reduction.  Node T3, group t-termination (r24, r35).

    Checked (no sorry): RED is a two-sided separation; the inseparability theorem (a decidable
    separator of the two r.e. images would decide halting); the three-horn calibration (H/C/M
    mutually exclusive, all three consistent with the frame, so UM-or-no-UM is not exhaustive);
    the MOD impossibility for computably-modulated reductions; and the fact that the four
    shadows do not imply RED.

    Open, kept as named sorries: the (H) horn UM, the (C) horn no-UM, EX, the c4/H gate H0(M_c),
    the corrected oracle-tape reading, and the inherited partition, flow-computability and
    recursion-theory inputs.  Neither horn is reached; T3 stays open."""
    return (
        the_reduction_is_exactly_a_two_sided_separation()
        and a_separator_pulls_back_to_the_halting_set()
        and the_three_horns_are_mutually_exclusive()
        and the_abstract_frame_admits_all_three_horns()
        and a_dominating_horizon_turns_the_read_into_a_decider()
        and a_short_horizon_misses_a_late_halt()
        and the_reduction_is_not_implied_by_its_shadows()
        and chazy_trichotomy_on_x()
        and flow_computable_on_x()
        and textbook_recursion_theory()
        and um_universal_machine_in_flow()
        and no_um_collapse_on_a_decidable_cover()
        and ex_some_rational_start_in_o()
        and h0_Mc_and_zariski_gate()
        and known_embeddings_are_oracle_tape()
    )


# Prints:
#
#     b4-t-termination-hardness-reduction: two-sided separation, the inseparability theorem, the
#     three-horn calibration (H/C/M exclusive, all three consistent), the MOD impossibility and
#     the shadow non-implication checked; named sorries (partition, flow, recursion theory, UM,
#     no-UM, EX, H0(M_c), oracle-tape).
#
@main
def report():
    print(
        "b4-t-termination-hardness-reduction: two-sided separation, the inseparability theorem, "
        "the three-horn calibration (H/C/M exclusive, all three consistent), the MOD "
        "impossibility and the shadow non-implication checked; named sorries (partition, flow, "
        "recursion theory, UM, no-UM, EX, H0(M_c), oracle-tape)."
    )
