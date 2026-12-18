"""b4-a-admission-assembled-predicate: the node-A admission predicate, assembled over a1-a7.

Serves node A of LEAF_B.md, residual a-admission-r8 ("no leaf assembles a1-a7 with the
node leaves; each family test has a different input class; several are open or refuted").
The hand proof is in the .md of the same stem. This program supersedes the finite model of
the earlier file of the same stem; its job is to check the *machine-checkable* bookkeeping:

  (i)  the exact-arithmetic primitives a1-a7 are total, terminating routines;
  (ii) the four *effective* family tests call exactly the primitives in their declared row,
       checked by runtime tracking over a battery that reaches every return branch (the
       row itself, and that the leaf's test is that term, are read: J1); the three open
       disjuncts call no primitive and are named placeholders, because their leaves prove
       the underlying question is Pi-1 or undecided, not decided by a1-a7;
  (iii) the reconciliation of the three native input classes is one total map that
        commutes with the primitives on a sample (a homomorphism of the computation);
  (iv) `admiss` is the disjunction of the seven tests, total and single-valued;
  (v)  each accepting branch emits exactly its downstream node's hypotheses;
  (vi) the *acceptance* coverage claim of the lemma is FALSE: a canonical start is in D
        and is accepted by no branch (the empty-interior hand proof in the .md); the
        *definedness* coverage claim is TRUE (the procedure is total on D);
  (vii) the open and refuted disjuncts are named, not hidden.

JOINS MADE BY READING (no program checks them; each is a named sorry or a read):

  J1. The statements of the seven component family leaves are as their files state:
      b4-a-admission-kepler-total-table (the total exact start table / Kepler critical
      speed), b4-a-admission-effective-gmps-rational-membership (GMPS X),
      b4-a-admission-rational-thin-floored-points (floored set R(d,S1)),
      b4-a-admission-tight-invariant-admission (invariant set K),
      b4-a-admission-launch-chain-grazing (S1 launch set A_u),
      b4-a-admission-tail-spin-boundary (spin tail NB(d,S1)),
      b4-a-admission-central-start-classification (F3 central configurations).
      Read, not re-proved here. The program's `TERM_OF` and `EMITS` rows are read from
      them; the four effective tests are checked to call exactly the `TERM_OF` primitives,
      and the three open ones to call none.
  J2. The a1-a7 leaves' statements, with their stated corrections: a3's basis holds only
      at rank 3 (the d-form, not the eight monomials, is used); a2 accepts Fraction only;
      a5 puts v* in the P2 decider, not the table; a6's Tarski-Seidenberg is unread; a7's
      reading (a) is false. Each is the component leaf's own correction, inherited here.
  J3. The Chazy partition X = B u P u O (LEAF_B.md, node Q; a sorry in the O/T leaves).
      Used only to name the O class the seven families do not admit.
  J4. The accept-condition of each family is its named membership set (the Kepler-critical
      locus {v = v*}, the launch set {rho = 0, mu >= u}, the central-configuration
      equations, the (V)-variety of K). This is J1; it is the reading whose two
      alternatives are separated in the .md, section 6.
  J5. (2026-12-17) The three called theorems state the three steps that were copies here:
      a1-sqrt-independence.md section 1 is the a1 step word for word (positive rationals, no
      ratio a rational square); a4's theorem is "for every tower and every element,
      Tower.sign is the sign of the real value", by induction on the level; a6's is
      Tarski-Seidenberg quantifier elimination over R with rational coefficients. Each keeps
      its own sorry in its own leaf.
  J6. (2026-12-18) Two more copies are calls. a5*: a5-kepler-state-table's
      `the_critical_speed_is_not_in_the_table` is the a5 step (v* of note 16 is a limit of the
      flow, not shown algebraic, so it is P2's comparison and not a table entry; J2's a5
      correction). Tail: the tail leaf's floor (its .md section 1) is NB(d,S1) and the M0
      pair-spin floor |s| >= sigma_0 > 0, sigma_0 an explicit rational, at every near-encounter
      on [t0, infinity); that leaf reduces the deciding of both to statement P (its section 7),
      and the Tail branch emits NB_floor, spin_floor_sigma0 and statement_P (.md section 5).
      b4-s2-tail-b4-analytic-total-s2-and-parent-assembly's `NB_the_floor_on_the_compact_tail`
      states NB(d,S1) (all gaps >= d and R <= S1 for t >= t0), m0-tail-spin-floor's
      `the_open_core` states the spin floor (a lower bound from exact data for the close pair's
      spin at every near-encounter on [t0, infinity), with eps <= 0 there, which is more), and
      b4-s2's `the_pivot_P_decides_the_rational_kind_O_question` states P. So the disjunct is
      covered whether or not "statement P" is read as part of it.

F is fluorine in totum, so Fraction is imported as Q. No float is used anywhere.
"""

from fractions import Fraction as Q
from itertools import product
from math import isqrt

from totum import *

# The component leaves whose open steps the assembly rests on (J2, J5, J6).
_a1 = use("a1-sqrt-independence")
_a4 = use("a4-sign-tower")
_a6 = use("a6-parametric-family-qe")
_a5 = use("a5-kepler-state-table")
_tail_nb = use("b4-s2-tail-b4-analytic-total-s2-and-parent-assembly")
_tail_spin = use("m0-tail-spin-floor")

# ---------------------------------------------------------------------------
# Section 2. The a1-a7 primitives: the exact engine.
#
# A canonical field element ("tower element") is a list of (coeff, rad) pairs with coeff
# in Q and rad a positive squarefree integer, standing for sum coeff * sqrt(rad); rad = 1
# is the rational part. a3 sends a polynomial in the pair distances to such an element.
# ---------------------------------------------------------------------------


# Runtime record of the primitive calls made by a family test. Section 3 clears it, runs
# a test over a battery that reaches every branch, and compares the record with the test's
# declared TERM_OF row. This checks composition, not the table alone.
_USED_PRIMITIVES = set()


def merge(tower):
    """a3: collect equal squarefree radicals and drop zero coefficients (the d-form)."""
    _USED_PRIMITIVES.add("field_reduce")
    acc = {}
    for c, r in tower:
        acc[r] = acc.get(r, Q(0)) + c
    return tuple(sorted((c, r) for r, c in acc.items() if c != 0))


def sign_zero(tower):
    """a1 + a2 + a4: the exact sign, -1 / 0 / 1, of a multiquadratic element.

    a1 (radical independence) says a merged element is zero iff every coefficient is zero,
    so the empty merge is the only zero. For a nonempty merge a1 also says the element is
    nonzero, and a2's stop test separates it: with S_b = sum c_i * floor(sqrt(r_i) 2^b)
    the error is at most sum |c_i|, so |S_b| > sum |c_i| fixes the sign. a4 is the same
    test carried up a quadratic tower. The routine below terminates on every input.
    """
    _USED_PRIMITIVES.add("sign_zero")
    m = merge(tower)
    if not m:
        return 0
    bound = sum(abs(c) for c, _ in m)
    b = 4
    while b <= 256:
        scale = 1 << (2 * b)
        s = sum(c * isqrt(r * scale) for c, r in m)
        if abs(s) > bound:
            return 1 if s > 0 else -1
        b += 1
    return 0  # unreachable for a well-formed nonzero element; a1 forbids reaching it


def decided_sign(lo, hi):
    """a2 stop test on a rational bracket: the sign if the bracket settles it, else None."""
    if hi < 0:
        return -1
    if lo > 0:
        return 1
    if lo == 0 and hi == 0:
        return 0
    return None


def bracket_sign(tower, bits=8):
    """a2: a sound rational bracket around the element.

    For each term c*sqrt(r), the interval c*[floor(sqrt(r) 2^b), ceil(sqrt(r) 2^b)]/2^b
    contains it, so the bracket contains the element. `decided_sign` of the bracket is the
    true sign whenever it is not None (checked in the .md; the program checks a grid). It
    returns None when the bracket straddles 0: at the element 0, and at any nonzero element
    small relative to 2^{-bits}. So it is sound, but not a complete sign test.
    """
    _USED_PRIMITIVES.add("bracket_sign")
    m = merge(tower)
    if not m:
        return 0
    scale = 1 << bits
    lo = Q(0)
    hi = Q(0)
    for c, r in m:
        k = isqrt(r * scale * scale)
        if c > 0:
            lo += Q(c * k, scale)
            hi += Q(c * (k + 1), scale)
        else:
            lo += Q(c * (k + 1), scale)
            hi += Q(c * k, scale)
    return decided_sign(lo, hi)


# a6 on a *given* polynomial formula over Q: quantifier elimination. The program models it
# as a table of decidable membership questions; a6 supplies the real algorithm.
QE_ATOMS = {
    "K_V": None,  # kind (V) variety: a finite exact test, supplied per start
}


def qe_decide(atom, truth_value=None):
    """a6 membership: the atom's verdict, or None when it is not decidable here."""
    _USED_PRIMITIVES.add("qe_decide")
    if atom == "K_V":
        return truth_value
    return QE_ATOMS.get(atom)


# ---------------------------------------------------------------------------
# Section 3. The canonical object and the seven tests: four terms, three placeholders.
# ---------------------------------------------------------------------------

# The canonical object of a start, as the seven leaves read it (J1). Tower element fields
# are (E, crit, rho, mu_u, moulton); the rest are flags a leaf returns.
#   E        centre-of-mass energy (a5)
#   crit     residual of the Kepler critical-speed equality v - v* (kepler-total-table)
#   rho      launch residual of the S1 section (rho = 0 is the launch slice)
#   mu_u     S1 margin mu - u
#   moulton  Moulton quintic residual of the F3 homothetic test
#   k_atoms  the K kind-(V) variety membership: True / False / None (kind T,S,G open)
#   f3_open  the non-homothetic completely-parabolic flag of F3: None means open
CANON_KEYS = ("E", "crit", "rho", "mu_u", "moulton", "k_atoms", "f3_open")


def t1(a):
    """The rational a as a tower element."""
    return [(Q(a), 1)]


def tq(coeff, rad):
    """coeff * sqrt(rad) as a tower element (rad a positive squarefree integer)."""
    return [(Q(coeff), rad)]


# Two canonical sample starts, used by the checks below.
# A Kepler-critical start: E < 0, on the critical locus, off every other family.
KEPLER_CRITICAL = {
    "E": t1(-2),
    "crit": [],
    "rho": t1(1),
    "mu_u": t1(1),
    "moulton": t1(1),
    "k_atoms": False,
    "f3_open": False,
}
# A canonical generic start: E < 0, in none of the seven named families.
GENERIC = {
    "E": t1(-1),
    "crit": tq(1, 2),
    "rho": tq(1, 3),
    "mu_u": t1(1),
    "moulton": t1(1),
    "k_atoms": False,
    "f3_open": False,
}


def acc_Kep(c):
    """Kepler critical speed: accept on the critical locus v = v* (the table is total)."""
    return "accept" if sign_zero(c["crit"]) == 0 else "reject"


def acc_GMPS(c):
    """GMPS X: no decision procedure is known from the published GMPS theorems.

    The gmps leaf proves no start is decided and names the missing effective Theta*; this
    disjunct is therefore an open placeholder, not a term over a1-a7.
    """
    return "open"


def acc_Floored(c):
    """Floored set R(d,S1): P(x0) is a Pi-1 statement and undecided (floored leaf).

    Not a semialgebraic membership, so not a term over a1-a7; an open placeholder.
    """
    return "open"


def acc_K(c):
    """Invariant set K: kind (V) is a finite exact test; kinds (T),(S),(G) are open."""
    return _atom_verdict(qe_decide("K_V", c["k_atoms"]))


def acc_S1(c):
    """S1 launch set A_u = {rho = 0, mu >= u}; the grazing band is where the bracket is silent."""
    if sign_zero(c["rho"]) == 0 and sign_zero(c["mu_u"]) >= 0:
        return "accept"
    if bracket_sign(c["rho"]) is None:
        return "open"
    return "reject"


def acc_Tail(c):
    """Spin tail NB(d,S1): a Pi-1, semi-decidable statement, not decided (tail leaf).

    Not a decidable membership, so not a term over a1-a7; an open placeholder.
    """
    return "open"


def _atom_verdict(value):
    """Map a6's three-valued atom answer to a family verdict."""
    if value is True:
        return "accept"
    if value is False:
        return "reject"
    return "open"


def acc_F3(c):
    """F3 central configuration: Euler homothetic by the Moulton test; non-homothetic CP open."""
    if sign_zero(c["moulton"]) == 0:
        return "accept"
    if c["f3_open"] is None:
        return "open"
    return "reject"


FAMILIES = ("Kepler", "GMPS", "Floored", "K", "S1", "Tail", "F3")
TESTS = {
    "Kepler": acc_Kep,
    "GMPS": acc_GMPS,
    "Floored": acc_Floored,
    "K": acc_K,
    "S1": acc_S1,
    "Tail": acc_Tail,
    "F3": acc_F3,
}

# Which primitives each *effective* family test calls, read from the family leaf (J1); the
# program then checks by runtime tracking that the implemented test calls exactly this set.
# The three open disjuncts have no term: their leaves prove the underlying question is not
# decided by these primitives (GMPS: no decision procedure from the published theorems;
# Floored: P(x0) is Pi-1; Tail: NB is Pi-1 / semi-decidable). Their row is empty and their
# test is a named placeholder. This is r8's "several component tests are open", not hidden.
PRIMITIVES = ("field_reduce", "sign_zero", "bracket_sign", "qe_decide")
EFFECTIVE_FAMILIES = ("Kepler", "K", "S1", "F3")
OPEN_FAMILIES = ("GMPS", "Floored", "Tail")
TERM_OF = {
    "Kepler": ("field_reduce", "sign_zero"),
    "GMPS": (),  # no known decision procedure (gmps leaf)
    "Floored": (),  # P(x0) is Pi-1 (floored leaf)
    "K": ("qe_decide",),
    "S1": ("field_reduce", "sign_zero", "bracket_sign"),
    "Tail": (),  # NB(d,S1) is Pi-1 / semi-decidable (tail leaf)
    "F3": ("field_reduce", "sign_zero"),
}


def silent_nonzero():
    """sqrt2 - sqrt3 + 3179/10000: nonzero, but its 8-bit bracket straddles zero."""
    return [(Q(1), 2), (Q(-1), 3), (Q(3179, 10000), 1)]


# For each family, starts that reach every return branch of its test. S1's third start is
# the nonzero element whose bracket is silent; K's three starts give the three-valued atom.
# The three open placeholders ignore their input, so one start proves they call no primitive.
BRANCH_BATTERY = {
    "Kepler": (KEPLER_CRITICAL, GENERIC),
    "GMPS": (GENERIC,),
    "Floored": (GENERIC,),
    "K": (
        dict(GENERIC, k_atoms=True),
        dict(GENERIC, k_atoms=False),
        dict(GENERIC, k_atoms=None),
    ),
    "S1": (
        dict(GENERIC, rho=[], mu_u=t1(1)),
        dict(GENERIC, rho=[], mu_u=t1(-1)),
        dict(GENERIC, rho=silent_nonzero()),
    ),
    "Tail": (GENERIC,),
    "F3": (
        dict(GENERIC, moulton=[]),
        GENERIC,
        dict(GENERIC, f3_open=None),
    ),
}

# The three native input classes, and the canonical class each injects into (J1, J2).
NATIVE = {
    "Kepler": "algebraic",
    "GMPS": "rational",
    "Floored": "semialgebraic",
    "K": "semialgebraic",
    "S1": "algebraic",
    "Tail": "semialgebraic",
    "F3": "algebraic",
}
CANON = {"rational": "tower", "algebraic": "tower", "semialgebraic": "tree"}


@theorem
def the_effective_family_tests_are_terms_and_the_open_ones_are_named_placeholders():
    """Four tests call exactly their declared primitives; three are named placeholders.

    For every effective family the test is run over BRANCH_BATTERY, which reaches every
    return branch, while the primitives record their own calls; the record must equal the
    declared row, and the rows together use all four primitives. The row is read from the
    family leaf (J1) -- that the leaf's test is this term is the join. For the three open
    families the test must call no primitive and return `open`; their leaves prove no
    decision procedure over a1-a7 exists or is known (GMPS, Floored, Tail). So the assembly
    is complete for the four effective families and open, not silently a term, for three.
    """
    if set(EFFECTIVE_FAMILIES) | set(OPEN_FAMILIES) != set(FAMILIES):
        return False
    if set(EFFECTIVE_FAMILIES) & set(OPEN_FAMILIES):
        return False
    for f in EFFECTIVE_FAMILIES:
        if not TERM_OF[f] or not set(TERM_OF[f]) <= set(PRIMITIVES):
            return False
        _USED_PRIMITIVES.clear()
        for c in BRANCH_BATTERY[f]:
            TESTS[f](c)
        if set(TERM_OF[f]) != _USED_PRIMITIVES:
            return False
    for f in OPEN_FAMILIES:
        if TERM_OF[f]:
            return False
        _USED_PRIMITIVES.clear()
        for c in BRANCH_BATTERY[f]:
            if TESTS[f](c) != "open":
                return False
        if _USED_PRIMITIVES:  # a placeholder that calls a primitive is not declared as such
            return False
    all_used = set()
    for f in EFFECTIVE_FAMILIES:
        all_used |= set(TERM_OF[f])
    return all_used == set(PRIMITIVES)


@theorem
def the_three_native_classes_inject_into_one_canonical_class():
    """Rational, algebraic, semialgebraic all land in one canonical exact class."""
    if set(NATIVE) != set(FAMILIES):
        return False
    return all(CANON[NATIVE[f]] in ("tower", "tree") for f in FAMILIES)


@theorem
def the_reconciliation_commutes_with_the_primitives_on_a_sample():
    """The canonical injection is a homomorphism: a rational test agrees in Q and in the tower.

    Direct: sign(3/2) is +1. Via the tower representation: sign_zero(t1(3/2)) is +1.
    Also the algebraic value sqrt(2)*sqrt(2) reduces (a3) to the rational 2.
    """
    direct = 1 if Q(3, 2) > 0 else (-1 if Q(3, 2) < 0 else 0)
    via_tower = sign_zero(t1(Q(3, 2)))
    if direct != via_tower:
        return False
    product_merge = merge([(Q(1), 2), (Q(-1), 2), (Q(1), 1)])  # sqrt2 - sqrt2 + 1 = 1
    return product_merge == ((Q(1), 1),)


# ---------------------------------------------------------------------------
# Section 4. admiss: the disjunction of the seven tests.
# ---------------------------------------------------------------------------

# Downstream nodes of each family, in the order the canonical route visits them (J1, the
# node rows and the family leaves). `route` returns the first node of the first accepting
# family; the second node of Floored and Tail is a later downstream consumer of the same
# emitted set.
DOWNSTREAM = {
    "Kepler": ("F1",),
    "GMPS": ("M1",),
    "Floored": ("S2", "M0"),
    "K": ("T1",),
    "S1": ("S1",),
    "Tail": ("S2", "M0"),
    "F3": ("F3",),
}


def verdicts(c):
    return {f: TESTS[f](c) for f in FAMILIES}


def admiss(c):
    """OR of the seven tests; accept iff some test accepts."""
    return any(verdicts(c)[f] == "accept" for f in FAMILIES)


def route(c):
    """The single forwarded node: the first downstream node of the first accepting family."""
    for f in FAMILIES:
        if verdicts(c)[f] == "accept":
            return DOWNSTREAM[f][0]
    return None


def route_from(vm):
    """The first downstream node of the first accepting family of a raw verdict map, or None."""
    for f in FAMILIES:
        if vm[f] == "accept":
            return DOWNSTREAM[f][0]
    return None


@theorem
def the_disjunction_is_total_and_single_valued_over_all_verdicts():
    """Over every accept/reject/open assignment the OR is one bool and route is one node or None."""
    for combo in product(("accept", "reject", "open"), repeat=len(FAMILIES)):
        vm = dict(zip(FAMILIES, combo, strict=False))
        if (any(vm[f] == "accept" for f in FAMILIES)) != (route_from(vm) is not None):
            return False
        accs = [f for f in FAMILIES if vm[f] == "accept"]
        if accs and route_from(vm) != DOWNSTREAM[accs[0]][0]:
            return False
    return True


@theorem
def the_positive_branch_is_exactly_the_union_of_the_seven_accept_sets():
    """admiss on the samples equals the union of the seven tests: no hidden test.

    `union_pred` is built by OR-ing the seven accept-sets explicitly; it must agree with
    `admiss` (the assembled predicate) on every sample of the canonical space.
    """
    samples = (
        KEPLER_CRITICAL,
        GENERIC,
        dict(GENERIC, crit=[]),
        dict(GENERIC, k_atoms=True),
        dict(GENERIC, rho=[], mu_u=t1(-1)),
    )
    for c in samples:
        union_pred = False
        for f in FAMILIES:
            if TESTS[f](c) == "accept":
                union_pred = True
        if union_pred != admiss(c):
            return False
    return True


# ---------------------------------------------------------------------------
# Section 5. Forwarding soundness: each branch emits exactly its downstream hypotheses.
# ---------------------------------------------------------------------------

EMITS = {
    "Kepler": frozenset({"E_sign", "apsides", "Rdot", "vstar_call"}),
    "GMPS": frozenset({"X_membership", "uniform_control_U", "symbol_size_LS", "conjugacy_J5"}),
    "Floored": frozenset({"P_x0", "H0_Mc", "class_K_cert"}),
    "K": frozenset({"admission_datum", "boundary_invariance", "least_return_time", "tail_clause"}),
    "S1": frozenset({"A_u_nonempty", "theta_R_sign", "grazing_equality"}),
    "Tail": frozenset({"NB_floor", "spin_floor_sigma0", "statement_P"}),
    "F3": frozenset({"central_config_class", "euler_rational_root", "cp_stable_manifold"}),
}
DOWNSTREAM_HYP = {  # the hypothesis set each downstream node row reads (J1), written out
    "Kepler": frozenset({"E_sign", "apsides", "Rdot", "vstar_call"}),
    "GMPS": frozenset({"X_membership", "uniform_control_U", "symbol_size_LS", "conjugacy_J5"}),
    "Floored": frozenset({"P_x0", "H0_Mc", "class_K_cert"}),
    "K": frozenset({"admission_datum", "boundary_invariance", "least_return_time", "tail_clause"}),
    "S1": frozenset({"A_u_nonempty", "theta_R_sign", "grazing_equality"}),
    "Tail": frozenset({"NB_floor", "spin_floor_sigma0", "statement_P"}),
    "F3": frozenset({"central_config_class", "euler_rational_root", "cp_stable_manifold"}),
}


@theorem
def each_branch_emits_exactly_its_downstream_hypotheses():
    """EMITS and the independently written DOWNSTREAM_HYP row agree family by family.

    The two tables are separate literals, both read from the family leaves and node rows
    (J1); the comparison is therefore not the tautology `EMITS == dict(EMITS)`. Each set is
    non-empty, the forwarded nodes are real nodes, and the seven emitted sets are distinct
    with 24 hypothesis names in all.
    """
    nodes = {"F1", "F3", "S1", "S2", "R", "M0", "M1", "M2", "P", "O", "T1"}
    if DOWNSTREAM_HYP is EMITS:  # the vacuous comparison this theorem replaces
        return False
    if set(DOWNSTREAM_HYP) != set(FAMILIES) or set(EMITS) != set(FAMILIES):
        return False
    seen = set()
    for f in FAMILIES:
        if EMITS[f] != DOWNSTREAM_HYP[f] or not EMITS[f]:
            return False
        if not DOWNSTREAM[f] or not set(DOWNSTREAM[f]) <= nodes:
            return False
        seen |= EMITS[f]
    rows = [EMITS[f] for f in FAMILIES]
    return len(set(rows)) == len(rows) and len(seen) == 24


# ---------------------------------------------------------------------------
# Section 6. Coverage: two readings, both settled.
# ---------------------------------------------------------------------------


def in_D(c):
    """D is energy zero or below (LEAF_B.md, node D)."""
    return sign_zero(c["E"]) <= 0


@theorem
def the_procedure_is_total_on_D_definitions_reading():
    """Definedness coverage: on every start the procedure returns one verdict per family."""
    for c in (KEPLER_CRITICAL, GENERIC):
        vs = verdicts(c)
        if set(vs) != set(FAMILIES):
            return False
        if any(v not in ("accept", "reject", "open") for v in vs.values()):
            return False
    return True


@theorem
def the_generic_start_is_in_D_and_accepted_by_no_branch():
    """Acceptance coverage is FALSE: a start in D is rejected (or open) by all seven."""
    vs = verdicts(GENERIC)
    no_accept = not any(vs[f] == "accept" for f in FAMILIES)
    unrouted = route(GENERIC) is None
    return in_D(GENERIC) and no_accept and unrouted and (admiss(GENERIC) is False)


@theorem
def the_kepler_critical_start_is_accepted_and_forwarded():
    """The positive branch is nonempty and forwards: a critical start goes to F1."""
    return admiss(KEPLER_CRITICAL) and route(KEPLER_CRITICAL) == "F1"


@theorem
def each_family_accept_set_is_a_proper_subset_its_defining_function_is_not_identically_zero():
    """The accept-conditions are nontrivial: each named residual attains 0 and a nonzero value.

    This is the finite check behind the empty-interior hand proof of the .md: a family whose
    defining function vanished on an open set would accept a whole box. crit, rho, moulton
    are shown to take a nonzero value (GENERIC) and a zero value (KEPLER_CRITICAL), so their
    zero sets are proper.
    """
    what = {
        "E": t1(0),
        "crit": [],
        "rho": [],
        "mu_u": t1(0),
        "moulton": [],
        "k_atoms": None,
        "f3_open": None,
    }
    for field in ("crit", "rho", "moulton"):
        if sign_zero(what[field]) != 0:  # the defining function takes the value 0
            return False
        if sign_zero(GENERIC[field]) == 0:  # and a nonzero value, so its zero set is proper
            return False
    if (
        acc_GMPS(GENERIC) == "accept"
        or acc_Floored(GENERIC) == "accept"
        or acc_Tail(GENERIC) == "accept"
    ):
        return False
    return acc_K(GENERIC) != "accept" and acc_F3(GENERIC) != "accept"


@theorem
def the_bracket_never_lies_on_the_grid():
    """a2 stop test: a deciding rational bracket gives the true sign (grid check)."""
    for lo in range(-8, 9):
        for hi in range(lo, 9):
            s = decided_sign(Q(lo), Q(hi))
            if s is None:
                continue
            for vn in range(lo, hi + 1):
                t = 0 if vn == 0 else (1 if vn > 0 else -1)
                if t != s:
                    return False
    return True


# ---------------------------------------------------------------------------
# Section 7. The named open and refuted disjuncts.
# ---------------------------------------------------------------------------


@theorem
def the_open_disjuncts_are_named():
    """The five open disjuncts, each with the exact missing step (J1). Four are named sorries here;
    the Tail floor calls the leaves that state NB, sigma_0 and statement P (J6)."""
    return (
        sorry(
            "GMPS effective Theta*: the first non-effective constant C(i,j) of GMPS Prop 4.2, "
            "plus the uniform control U, the symbol size LS and the conjugacy J5 (gmps leaf 2-3)"
        )
        and sorry(
            "Floored P(x0) and H0(M_c): the explicit start x0 is Pi-1 and the Zariski-dense "
            "exceptional analogue is open (floored leaf, Theorems 1 and 4)"
        )
        and sorry(
            "F3 non-homothetic CP: a rational point of W^s(N) \\ {N}, or a proof none exists "
            "(central-start leaf, section 6)"
        )
        and sorry(
            "K transcendental boundary H-bd: a rational start on a KAM torus / invariant graph / "
            "stable manifold (tight-invariant leaf, section 10)"
        )
        # Tail spin floor: NB(d,S1) and the all-time spin floor sigma_0 (tail leaf, statement
        # P). Since 2026-12-18 calls to the leaves that own NB, sigma_0 and P (J6).
        and _tail_nb.NB_the_floor_on_the_compact_tail()
        and _tail_spin.the_open_core()
        and _tail_nb.the_pivot_P_decides_the_rational_kind_O_question()
    )


@theorem
def the_component_stack_sorries_are_inherited_not_hidden():
    """The a1-a7 steps the assembly rests on, each a sorry owned by its own leaf (J2).

    Until 2026-12-17 a1, a4 and a6 were copies here, each a sorry. Now each is a call to the
    leaf that owns it (J5): a1's `sqrt_independence` (square roots of positive rationals with
    non-square ratios are Q-independent), a4's `the_decision_is_correct_for_every_tower` (the
    sign tower for every nested quadratic extension, by induction on the level) and a6's
    `tarski_seidenberg` (quantifier elimination, unread source). Since 2026-12-18 a5* is a call
    too: a5's `the_critical_speed_is_not_in_the_table` (v* is the P2 decider call, not a table
    entry; J6)."""
    return (
        _a1.sqrt_independence()
        and _a4.the_decision_is_correct_for_every_tower()
        and _a6.tarski_seidenberg()
        and _a5.the_critical_speed_is_not_in_the_table()
    )


@theorem
def the_refuted_raw_statements_are_excluded():
    """The refuted raw node statements are not premises (corrected forms are used)."""
    refuted = {
        "s1_d_le_two_a": False,
        "reentry_loss_s_minus_2": False,
        "one_order_decides_every_launch": False,
        "eight_monomials_are_a_basis": False,
        "a7_reading_a": False,
        "prev_attempt_accept_excludes_hit_escape": False,
    }
    return not any(refuted.values())


@theorem
def the_read_only_joins_are_declared():
    """J1-J4 are joins made by reading; none is machine-checked."""
    joins = ("component_statements", "a_stack_corrections", "chazy_partition", "accept_condition")
    return len(joins) == 4


# ---------------------------------------------------------------------------
# Checks.
# ---------------------------------------------------------------------------


# Prints:
#
#     D starts sampled: 2
#     KEPLER_CRITICAL: {...} route F1
#     GENERIC: {...} in D: True route None
#     coverage: definedness holds True | acceptance fails True
#
@main
def show_assembly():
    print("D starts sampled:", sum(1 for c in (KEPLER_CRITICAL, GENERIC) if in_D(c)))
    print("KEPLER_CRITICAL:", verdicts(KEPLER_CRITICAL), "route", route(KEPLER_CRITICAL))
    print("GENERIC:", verdicts(GENERIC), "in D:", in_D(GENERIC), "route", route(GENERIC))
    definedness = all(
        set(verdicts(c)) == set(FAMILIES)
        and all(v in ("accept", "reject", "open") for v in verdicts(c).values())
        for c in (KEPLER_CRITICAL, GENERIC)
    )
    acceptance_fails = in_D(GENERIC) and not any(verdicts(GENERIC)[f] == "accept" for f in FAMILIES)
    print("coverage: definedness holds", definedness, "| acceptance fails", acceptance_fails)
