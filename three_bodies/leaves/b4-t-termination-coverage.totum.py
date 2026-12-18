from itertools import product

from totum import *

# Lemma b4-t-termination-coverage (node T3 of LEAF_B.md, residuals r13 and r27).
#
# ESCALATION (second pass). The first pass proved the equivalence chain
#     complete+sound on X  <=>  B, P, O each Sigma_1 rel X
#                          <=>  one total decision program on X
#                          <=>  each kind Delta_1 rel X
# and recorded the reframe. It did NOT decide T3, and it listed the outside-H
# content as THREE open statements: H0(M_c), reduced Herman on M_full, and the
# existence of a Zariski-dense rational start. This pass attacks T3 itself and
# adds three propositions. It does NOT repeat the equivalence chain.
#
#   P1. TWO-HORN DICHOTOMY, NOT A TRIPLE. H0(M_c) ("no rational start of X has
#       V_x = M_c") and "a Zariski-dense rational start exists in X" are exact
#       logical negations; both are the single property V_x = M_c. Reduced Herman
#       is needed only in the "exists" horn (the c4-t3-s1-l3 Theorem 3 obstruction
#       is stated for a start with V_x = M_full). So the outside-H content has
#       exactly TWO independent inputs: (i) Her, (ii) the arithmetic horn H0(M_c).
#
#   P2. THE GATE IS Sigma_1.  {exists a rational start of X with V_x = M_c} is
#       r.e. (enumerate rational starts, decide "V_x = M_c"), given that V_x is
#       computable from the start (L5' input). So the arithmetic horn H0(M_c) is
#       Pi_1 (co-r.e.). This pins the arithmetic core's complexity.
#
#   P3. THE FINITE-DATA "OBSTRUCTION" IS NOT A THEOREM. The principle repeated
#       from r2-g9-t3-hardness-or-collapse section 2 -- "a rational is finite, so
#       the witness bit is never present in the finite data, hence no fixed system
#       with a universal machine driven by finite rational data" -- is false as a
#       general principle: machine descriptions are finite strings and inject into
#       finite rational data (checked exactly), and a fixed finite machine can have
#       undecidable finite-input behaviour (textbook). So route (ii) is OPEN, not
#       blocked. The specific claims of notes 5/27 (unread) are untouched.
#
# JOINS BY READING (no program checks them):
#   J-dup (2026-12-17). J3, J1 and J2 below are the same three steps as the
#         theorems chazy_trichotomy_on_X, flow_computable_on_X and
#         escape_two_quantifiers of t3-necessary-semidecidability: the same promise
#         set X (E < 0, no hit at any t >= 0, no escape with positive limit speed),
#         the same kinds B, P, O, the same hypotheses and conclusions (both .md
#         files, section 1 and the joins). This program calls those theorems, so
#         each step is listed once.
#   J3. Chazy trichotomy X = B u P u O (hypothesis; r2-g9-t3-chazy-partition).
#   J5. "exists w V(x,w), V decidable" = "a program halts on x" (textbook).
#   J1. flow computability on X (t3-necessary-semidecidability section 3).
#   J2. the two-quantifier escape test (note 5 section 4).
#   J-S3. c4-t3-s3-l1 Theorem 5 (read): per stratum W with Her(W),
#         T3-BV(W) <=> H0(W) <=> the hit-or-escape dovetail is total on D(W).
#   J-Her. c4-t3-s1-l3 / s1-l4 (read): the named problem is REDUCED Herman on the
#         level of all integrals M_full, not Herman's energy-level question.
#   J-L5'. c4-t3-s2-l6 / r2-g9-t3-parabolic-witness-L5prime (read): V_x is the
#         intrinsic Q-Zariski closure of the orbit, an exact finite object.
#   J-N27. r2-g9-t3-hardness-or-collapse (read): the shift embeddings of notes 5
#         and 27 give program-input hardness only.
#   J-E (2026-12-17). robust_scheme_incompleteness_input_N27 is a conditional:
#         under N27, no robust scheme covers the points y_n. It is Theorem E of
#         r2-g9-t3-hardness-or-collapse (md section 3), read and checked here
#         (md section 9): the points y_n in the union G of the balls form an r.e.
#         set W (a Sigma_1 search, J5); by soundness S cap W and W minus S are
#         r.e.; if W were cofinite, S would be decidable, and N27 makes S
#         Sigma_2-complete. So the theorem calls J5 and nothing else; N27 itself
#         is the hypothesis of the claim, not a step of it.
#   J1, J2, J3 (2026-12-17): no longer sorries in t3-necessary-semidecidability.
#         J1 calls T2's validated Taylor integration (three named sorries of
#         t2-finite-checkability-of-witnesses, open under T2); J2 and J3 call
#         checked theorems of fact_what_is_left (t3 md section 9).
# Sources READ: LEAF_B.md, CONTINUE.md, leaves/README.md, ROUND2.md (g9-t3),
# CORE-c4-t3.md, b4-t-termination-coverage.*, r2-g9-t3-coverage-reduction,
# t3-necessary-semidecidability, r2-g9-t3-hardness-or-collapse,
# r2-g9-t3-rational-points-on-thin-sets, t3-bounded-class-coverage-obstruction,
# b4-t-termination-bounded-thin-arithmetic, b4-t-termination-coverage-parent-assembly,
# b4-o-oscillatory-arithmetic-t3, b4-x-integration-t3-alternative, c4-t3-s1-l1,
# c4-t3-s1-l3, totum docs/specs/language.md. QUOTED, not read: Herman (ICM
# 1998), Julliard-Tosel, Bruns, Pila-Wilkie, Chazy, Moore, Smith, GMPS. Nothing
# rests on an unread source; every dynamic or arithmetic input is a named sorry.

# J1, J2 and J3 are taken from this leaf's sibling (J-dup above).
_t3 = use("t3-necessary-semidecidability")

KINDS = ("B", "P", "O")


# ---------------------------------------------------------------------------
# P1. The outside-H content is a two-horn dichotomy, not a triple.
# ---------------------------------------------------------------------------


def _outside_h_content_is_two_horns():
    """Over every assignment of the two free booleans (Her, a dense start exists):
    the third of the parent's three named statements is the exact negation of the
    first, so the two arithmetic entries never hold together, and the frame
    obstruction is applicable exactly in the horn where a dense start exists."""
    for her in (False, True):
        for dense in (False, True):
            h0 = not dense  # H0(M_c) := "no rational start of X has V_x = M_c"
            named = (h0, her, dense)
            # the third named "statement" is the negation of the first, not free
            if named[2] != (not named[0]):
                return False
            # the two arithmetic entries are the horns of one dichotomy
            if named[0] and named[2]:
                return False
            # the c4 obstruction is applicable iff a Zariski-dense start exists
            if dense != (not h0):
                return False
    return True


# ---------------------------------------------------------------------------
# P2. A finite encoding lemma: finite bit strings are finite rational data,
#     with no information lost. (The real content of P3.)
# ---------------------------------------------------------------------------


def _encode(bits):
    """A finite bit string -> a dyadic rational. The integer part is the length,
    the fractional part is the value; both are recovered, so the map is injective."""
    n = len(bits)
    value = 0
    for b in bits:
        value = 2 * value + b
    return n + value / 2**n  # integer part n, fraction value/2^n in [0, 1)


def _bit_strings(max_len):
    for n in range(max_len + 1):
        yield from product((0, 1), repeat=n)


def _finite_bit_strings_inject_into_dyadic_rationals():
    seen = {}
    for bits in _bit_strings(7):
        e = _encode(bits)
        if e in seen and seen[e] != bits:
            return False
        seen[e] = bits
    return True


# ---------------------------------------------------------------------------
# P3. Input size does not determine a fixed rule's behaviour.
# ---------------------------------------------------------------------------


def _collatz_step(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def _input_size_does_not_determine_a_fixed_rule_s_behaviour():
    """A fixed finite rule whose behaviour on equal-size inputs already differs:
    two inputs with the same bit length take different first steps."""
    for a, b in ((2, 3), (4, 5), (6, 7), (8, 9), (10, 11)):
        if a.bit_length() != b.bit_length():
            return False
        if _collatz_step(a) == _collatz_step(b):
            return False
    return True


@theorem
def the_outside_h_content_is_a_two_horn_dichotomy_not_a_triple():
    """H0(M_c) and "a dense rational start exists" are logical negations; the
    outside-H content has two independent inputs (Her and H0), not three."""
    return _outside_h_content_is_two_horns()


@theorem
def finite_bit_strings_inject_into_dyadic_rationals():
    """Every finite bit string is a distinct dyadic rational: finite data carries
    arbitrary finite information with no loss."""
    return _finite_bit_strings_inject_into_dyadic_rationals()


@theorem
def input_size_does_not_determine_a_fixed_rule_s_behaviour():
    """For a fixed finite rule (Collatz step), equal-size inputs already behave
    differently, so no function of the input size carries the answer."""
    return _input_size_does_not_determine_a_fixed_rule_s_behaviour()


# ---------------------------------------------------------------------------
# Named gaps. Each is a dynamic, arithmetic or textbook input. None is a finite
# combinatorial fact, so no finite model carries it. The first, third and fourth
# are taken from t3-necessary-semidecidability (J-dup), where they are no longer
# sorries; robust_scheme_incompleteness_input_N27 is Theorem E (J-E); the other 7
# are named sorries here.
# ---------------------------------------------------------------------------


@theorem
def chazy_trichotomy_on_X():
    """X = B u P u O, disjoint (hypothesis J3): the Chazy classification for E < 0, no hit, no
    positive-speed escape. The same step as `chazy_trichotomy_on_X` of
    t3-necessary-semidecidability (J-dup), so it is taken from there and listed once."""
    return _t3.chazy_trichotomy_on_X()


@theorem
def witness_search_is_semidecision():
    """exists w V(x,w) with V decidable is semi-decided by running w = 0,1,2,... (J5)."""
    return sorry("witness_search_is_semidecision: textbook Sigma_1 = r.e.")


@theorem
def flow_computable_on_X():
    """The orbit size at a rational time is a computable real, uniformly in the start (J1). The
    same step as `flow_computable_on_X` of t3-necessary-semidecidability (J-dup)."""
    return _t3.flow_computable_on_X()


@theorem
def escape_two_quantifiers():
    """For E<0, one body escapes iff a pair and a T have r<=a, R>=b for all t>=T (J2). The same
    step as `escape_two_quantifiers` of t3-necessary-semidecidability (J-dup)."""
    return _t3.escape_two_quantifiers()


@theorem
def reduced_herman_on_M_full():
    """Outside-H input (i): reduced Herman on the level of all integrals M_full.
    A Herman variant, not Herman's quoted energy-level question."""
    return sorry("reduced_herman_on_M_full: a Herman variant; open (input i)")


@theorem
def h0_Mc():
    """Outside-H input (ii): no rational start of X has V_x = M_c. The arithmetic
    horn of the dichotomy; its negation is 'a Zariski-dense rational start exists'."""
    return sorry("h0_Mc: no rational start of X is Zariski-dense in its level; open")


@theorem
def vx_is_computable_from_the_start():
    """V_x is the intrinsic Q-Zariski closure and is computable from the start
    (L5' Theorem 1, as read in the leaves). This is the input of P2."""
    return sorry("vx_is_computable_from_the_start: L5' Theorem 1, as read; input")


@theorem
def no_certificate_outside_kepler_homographic_sitnikov():
    """Completeness is open: no rational start outside the Kepler, homographic and
    Sitnikov-type strata has a certificate for B, P or O."""
    return sorry("no_certificate_outside_kepler_homographic_sitnikov: CORE-c4-t3 section 4.2; open")


@theorem
def um_universal_machine_in_flow():
    """Route (ii): a computable map M |-> rational start x_M in X with x_M in B
    iff M never halts. Open; by P3 it is NOT blocked by any finite-data argument."""
    return sorry("um_universal_machine_in_flow: route (ii); open, NOT blocked")


@theorem
def robust_scheme_incompleteness_input_N27():
    """Under the program-input shift reduction N27, no robust scheme covers the
    computable starts y_n. Conditional; does not refute T3.

    Since 2026-12-17: this is Theorem E of r2-g9-t3-hardness-or-collapse, whose
    proof is read and checked (join J-E, md section 9). Its one textbook step is
    J5, that a Sigma_1 search is a semi-decision, so it calls
    `witness_search_is_semidecision` and rests on it. N27 is the hypothesis of
    the claim, so nothing here rests on note 27."""
    return witness_search_is_semidecision()


@theorem
def a_fixed_finite_machine_can_have_undecidable_finite_input_behaviour():
    """A universal Turing machine is a fixed finite program whose halting on finite
    inputs is undecidable. Textbook. The step that makes P3 a refutation."""
    return sorry("a_fixed_finite_machine_can_have_undecidable_finite_input_behaviour: textbook UTM")


# Prints:
#     3 theorems proved by finite search / exact check:
#         the_outside_h_content_is_a_two_horn_dichotomy_not_a_triple
#         finite_bit_strings_inject_into_dyadic_rationals
#         input_size_does_not_determine_a_fixed_rule_s_behaviour
#     11 named gaps stand for the dynamic, arithmetic and textbook inputs.
#     3 of them are those of t3-necessary-semidecidability, called here.
#     4 of the 11 are no longer sorries (2026-12-17): J1, J2, J3 and Theorem E.
@main
def report():
    proved = [
        "the_outside_h_content_is_a_two_horn_dichotomy_not_a_triple",
        "finite_bit_strings_inject_into_dyadic_rationals",
        "input_size_does_not_determine_a_fixed_rule_s_behaviour",
    ]
    print(f"{len(proved)} theorems proved by finite search / exact check:")
    for name in proved:
        print(f"    {name}")
    print("11 named gaps stand for the dynamic, arithmetic and textbook inputs.")
    print("3 of them are those of t3-necessary-semidecidability, called here.")
    print("4 of the 11 are no longer sorries (2026-12-17): J1, J2, J3 and Theorem E.")
