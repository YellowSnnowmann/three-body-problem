"""Micro-obligation g3186 for consumer T-M03 (child T under parent D in LEAF_B.md).

Canonical micro-obligation g3186, serving row T-M03 of the mechanical micro-ledger for child T
(`m1-extract-t.md`, "Case T1: the logical and set-algebraic core").  Exact hypotheses: finite
components; sigma: A_i subset Q_i for every i; alpha: (Q_1 & ... & Q_n) subset GOOD[k].  Exact
conclusion: S+(V_k): (A_1 & ... & A_n) subset GOOD[k].  Single step: T-M02 puts the
A-intersection inside the Q-intersection; T-M01 with alpha then gives the conclusion.

How the claim is carried
------------------------
chemlean has no set type and no quantifier over an index set: `given` and `show` speak of
polynomial comparisons between real unknowns (docs/specs/language.md, `prover.py`).  So set
membership at a point is carried by an indicator, exactly as in the accepted pure-set leaves
m2-g0952 and m2-g3942.  At a fixed point x:

    iA_i = 1 if x is in A_i, else 0;   iQ_i = 1 if x is in Q_i, else 0;

and `iS * (1 - iS) == 0` is what it means for iS to be an indicator of a set (a Boolean 0/1
quantity).  It is the encoding of "set", not an extra hypothesis about any A_i or Q_i.  An
inclusion S subset T at x is `iS <= iT`.  The intersection indicator of finitely many sets is
the product of their indicators, and the empty intersection is the whole universe, indicator 1.

The three pieces, each machine checked below:

  * T-M01 (`t_m01_subset_relation_is_transitive`): if iA <= iB and iB <= iC then iA <= iC.
    Order transitivity of inclusion, at the point.
  * T-M02 (`one_component_inclusion_is_kept_by_the_intersection_product` and
    `t_m02_componentwise_inclusion_passes_to_the_intersection`): if every component has
    ia <= iq, then the running A-intersection indicator stays at most the running
    Q-intersection indicator.  The second theorem is an induction (`repeats`) over the
    components: it covers every finite number of components, not a fixed one.  The per-component
    sigma is exactly its `each`: indicator laws ia*(1-ia)==0, iq*(1-iq)==0 and ia <= iq.
  * T-M03 (`g3186`): the two facts the single step composes are (i) the A-intersection lies
    inside the Q-intersection, which is T-M02's conclusion, and (ii) alpha, the Q-intersection
    lies inside GOOD[k].  Their composition is T-M01 transitivity: the A-intersection lies
    inside GOOD[k].  This theorem is the exact micro-implication at the point; its two givens
    are exactly the two facts the ledger's single step puts together.

T-M02 is proved in this same file from the componentwise inclusions, so the composition does
not assume sigma's conclusion: sigma enters through T-M02, alpha is the second given, and the
desired conclusion is not any given.  `g3186` is an order statement over arbitrary reals, so it
holds for every point and every value of the indicators.

What this program does NOT claim
--------------------------------
It does not prove any dynamics, any certificate format, any field-theoretic or analytic fact of
child T, and it closes no node.  It proves only the finite set-algebraic implication T-M03.  No
`sorry`, no cited source, no hand join of unproved mathematics, no A06 integral, no A15
trigonometry, no wave-integral composition, and no float.  The only use of a proved lemma is the
composition the ledger names: T-M02 and T-M01 are re-proved here, not imported.

Joins made by reading
---------------------
No program checks these, and no unproved mathematics rests on them: the indicator encoding of
membership at a point, the product form of a finite-intersection indicator, and the reading of
"componentwise inclusion passes to the intersection" as the pointwise statement T-M02.  These
are definitions and the meaning of the hypotheses, not new assumptions.
"""

from itertools import product

from chemlean import *

# ================================================================================================
# T-M01: the subset relation is transitive.
# ================================================================================================


@theorem
def t_m01_subset_relation_is_transitive():
    """A subset B and B subset C imply A subset C, at a point.

    With indicators at the point x: iA <= iB and iB <= iC, hence iA <= iC.  This is row T-M01 of
    the ledger: order transitivity for the assembly.  It holds for every real triple; no
    indicator law is needed.
    """
    iA, iB, iC = unknown("iA"), unknown("iB"), unknown("iC")
    with given(iA <= iB, iB <= iC):
        return show(iA <= iC)


# ================================================================================================
# T-M02: componentwise inclusion passes to the finite intersection.
# ================================================================================================


@theorem
def one_component_inclusion_is_kept_by_the_intersection_product():
    """The one-component step of T-M02.

    Running intersection indicators iA, iQ and one new component's indicators ia, iq are Boolean.
    If iA <= iQ and ia <= iq then iA * ia <= iQ * iq.  The new A-intersection indicator is
    iA * ia and the new Q-intersection indicator is iQ * iq; the step keeps the order.
    """
    iA, iQ, ia, iq = unknown("iA"), unknown("iQ"), unknown("ia"), unknown("iq")
    with given(
        iA * (1 - iA) == 0,
        iQ * (1 - iQ) == 0,
        ia * (1 - ia) == 0,
        iq * (1 - iq) == 0,
        iA <= iQ,
        ia <= iq,
    ):
        return show(iA * ia <= iQ * iq)


@theorem
def t_m02_componentwise_inclusion_passes_to_the_intersection():
    """For every finite number of components, (A_1 & ... & A_n) subset (Q_1 & ... & Q_n).

    The running A-intersection indicator starts at 1 (the empty intersection is the whole
    universe) and is multiplied by each new component's A indicator; the running Q-intersection
    indicator does the same with the Q indicators.  The induction keeps two things: the order
    iA <= iQ, and the Boolean indicator laws.  The per-component `each` is exactly sigma together
    with the indicator definitions: ia*(1-ia) == 0, iq*(1-iq) == 0 and ia <= iq.  `repeats`
    proves the kept claims after any number of steps, so this covers every finite n, not a fixed
    one.  No assumption about positivity, nonemptiness or the size of the universe is used.
    """
    iA, iQ, ia, iq = unknown("iA"), unknown("iQ"), unknown("ia"), unknown("iq")
    return repeats(
        [(iA, iA * ia), (iQ, iQ * iq)],
        start=[(iA, 1), (iQ, 1)],
        keeps=[iA <= iQ, iA * (1 - iA) == 0, iQ * (1 - iQ) == 0],
        new=[ia, iq],
        each=[ia * (1 - ia) == 0, iq * (1 - iq) == 0, ia <= iq],
    )


# ================================================================================================
# T-M03: the exact micro-implication, the composition of T-M02 and T-M01 with alpha.
# ================================================================================================


@theorem
def g3186():
    """Sigma and alpha imply S+(V_k): the A-intersection lies inside GOOD[k].

    At a point x write

        iA_inter = [x in A_1 & ... & A_n],
        iQ_inter = [x in Q_1 & ... & Q_n],
        iGOOD    = [x in GOOD[k]].

    T-M02, proved above for every finite n, gives the first given: iA_inter <= iQ_inter.  That is
    "T-M02 puts the A-intersection inside the Q-intersection".  Alpha is the second given:
    iQ_inter <= iGOOD.  T-M01 transitivity then gives iA_inter <= iGOOD, which is S+(V_k): every
    point of the A-intersection is in GOOD[k].  The conclusion is not assumed: it follows from
    the two givens, and neither given states it.
    """
    iA_inter, iQ_inter, iGOOD = unknown("iA_inter"), unknown("iQ_inter"), unknown("iGOOD")
    with given(iA_inter <= iQ_inter, iQ_inter <= iGOOD):
        return show(iA_inter <= iGOOD)


# ================================================================================================
# The exact micro-implication at two and three components, with sigma and alpha as givens.
# ================================================================================================
# These instantiate the same statement with every antecedent written out for a concrete finite n,
# so the reader can see sigma and alpha literally in the givens and the conclusion derived.


@theorem
def the_micro_implication_at_two_components():
    """n = 2: from A_1 <= Q_1, A_2 <= Q_2 and (Q_1 & Q_2) <= GOOD, conclude
    (A_1 & A_2) <= GOOD.

    Indicators a1,q1,a2,q2,g.  Sigma is a1 <= q1 and a2 <= q2; alpha is q1*q2 <= g; the
    conclusion is a1*a2 <= g.  Only the indicator laws (the encoding of set membership) are
    added.  This is the literal micro-implication for n = 2.
    """
    a1, q1, a2, q2, g = (unknown(n) for n in ("a1", "q1", "a2", "q2", "g"))
    with given(
        a1 * (1 - a1) == 0,
        q1 * (1 - q1) == 0,
        a2 * (1 - a2) == 0,
        q2 * (1 - q2) == 0,
        g * (1 - g) == 0,
        a1 <= q1,
        a2 <= q2,
        q1 * q2 <= g,
    ):
        return show(a1 * a2 <= g)


@theorem
def the_micro_implication_at_three_components():
    """n = 3: from A_i <= Q_i (i = 1, 2, 3) and (Q_1 & Q_2 & Q_3) <= GOOD, conclude
    (A_1 & A_2 & A_3) <= GOOD.

    The three-component product inequality is shown in two steps: first the A-product is at most
    the Q-product, then the Q-product is at most GOOD (alpha).  The conclusion is not assumed.
    """
    a1, q1, a2, q2, a3, q3, g = (unknown(n) for n in ("a1", "q1", "a2", "q2", "a3", "q3", "g"))
    with given(
        a1 * (1 - a1) == 0,
        q1 * (1 - q1) == 0,
        a2 * (1 - a2) == 0,
        q2 * (1 - q2) == 0,
        a3 * (1 - a3) == 0,
        q3 * (1 - q3) == 0,
        g * (1 - g) == 0,
        a1 <= q1,
        a2 <= q2,
        a3 <= q3,
        q1 * q2 * q3 <= g,
    ):
        return show(a1 * a2 * a3 <= q1 * q2 * q3) and show(q1 * q2 * q3 <= g)


# ================================================================================================
# Controls: both antecedents are load bearing, and no case is weakened.
# ================================================================================================


@theorem
def without_sigma_alpha_alone_does_not_give_the_conclusion():
    """Alpha alone is not enough.

    Two components on the ledger's four states.  A_1 = {B0, H1}, Q_1 = {B0};
    A_2 = {B0, H1, P0}, Q_2 = {B0, P0}; GOOD[B] = {B0}.  The claimed properties intersect to
    {B0}, so alpha holds: (Q_1 & Q_2) <= GOOD[B].  But sigma fails at component 1 (H1 is accepted
    and not in Q_1), and the composite accepts H1 and P0, outside GOOD[B].  So the conclusion
    fails.  This is ledger row T-M04: sigma is required, alpha alone is not a route.
    """
    a1, q1 = frozenset({"B0", "H1"}), frozenset({"B0"})
    a2, q2 = frozenset({"B0", "H1", "P0"}), frozenset({"B0", "P0"})
    good = frozenset({"B0"})
    alpha = (q1 & q2) <= good
    sigma = (a1 <= q1) and (a2 <= q2)
    conclusion = (a1 & a2) <= good
    return alpha and (not sigma) and (not conclusion)


@theorem
def without_alpha_sigma_alone_does_not_give_the_conclusion():
    """Sigma alone is not enough.

    Take both components sound and accepting {B0, H1} for kind B, with GOOD[B] = {B0}.  Sigma
    holds (each accept set equals its claimed property), but alpha fails: (Q_1 & Q_2) =
    {B0, H1} is not inside {B0}.  The A-intersection is {B0, H1}, outside GOOD[B].  So the
    conclusion fails without alpha.
    """
    a1 = q1 = frozenset({"B0", "H1"})
    a2 = q2 = frozenset({"B0", "H1"})
    good = frozenset({"B0"})
    sigma = (a1 <= q1) and (a2 <= q2)
    alpha = (q1 & q2) <= good
    conclusion = (a1 & a2) <= good
    return sigma and (not alpha) and (not conclusion)


@theorem
def the_induction_needs_the_componentwise_inclusion():
    """Dropping one component's sigma breaks the T-M02 step.

    Running indicators iA = iQ = 1 and a new component with ia = 1, iq = 0.  All four are Boolean,
    the running order iA <= iQ holds, but ia <= iq fails.  Then the new A-product is 1 while the
    new Q-product is 0, so the order iA*ia <= iQ*iq fails: componentwise inclusion is load
    bearing at every step.
    """
    iA, iQ, ia, iq = exact("1"), exact("1"), exact("1"), exact("0")
    return (
        iA * (1 - iA) == 0
        and iQ * (1 - iQ) == 0
        and ia * (1 - ia) == 0
        and iq * (1 - iq) == 0
        and iA <= iQ
        and not (ia <= iq)
        and not (iA * ia <= iQ * iq)
    )


# ================================================================================================
# A finite check over every subset of a small universe, for several finite component counts.
# ================================================================================================
# This is evidence about the encoding, not the proof.  The proof is T-M02's induction above,
# which covers every finite n, plus T-M01.  The loop walks every accept set and property set on
# a four-state universe for n = 1, 2 (as the ledger's route does) and on a two-state universe for
# n = 3, 4, so it also checks counts the ledger's four-state two-component check does not.


def _subsets(items):
    """Every subset of a finite iterable, as a tuple of frozensets."""
    items = tuple(items)
    return tuple(
        frozenset(items[i] for i in range(len(items)) if (mask >> i) & 1)
        for mask in range(2 ** len(items))
    )


def _intersection(sets):
    """The intersection of a tuple of sets; the empty tuple gives the whole universe later."""
    out = None
    for s in sets:
        out = s if out is None else (out & s)
    return out


def _every_case_of_one_universe(universe, counts):
    """Check the micro-implication for every family size in `counts` and every assignment of
    accept sets, property sets and GOOD set on `universe`.  Returns the number of cases checked,
    or -1 on a counterexample.  A counterexample has sigma and alpha true and the conclusion
    false; none may occur."""
    subsets = _subsets(universe)
    whole = frozenset(universe)
    seen = 0
    for n in counts:
        for accepts in product(subsets, repeat=n):
            for claims in product(subsets, repeat=n):
                sigma = all(a <= q for a, q in zip(accepts, claims, strict=False))
                if not sigma:
                    continue
                q_inter = _intersection(claims) if claims else whole
                a_inter = _intersection(accepts) if accepts else whole
                for good in subsets:
                    if (q_inter <= good) and not (a_inter <= good):
                        return -1
                    seen += 1
    return seen


@theorem
def every_finite_universe_case_holds():
    """Check, not proof: no counterexample on a four-state universe with n = 1, 2 components, or
    on a two-state universe with n = 3, 4 components, over every accept set, property set and
    GOOD set.

    The four-state two-component sweep is the ledger's stated chemlean route.  The extra counts
    on the two-state universe check that the statement is not an artifact of n = 2.  The general
    proof is T-M02's induction plus T-M01; this loop is finite evidence."""
    four = _every_case_of_one_universe(("B0", "P0", "O0", "H1"), (1, 2))
    two = _every_case_of_one_universe(("B0", "P0"), (3, 4))
    return four > 0 and two > 0
