"""Micro-obligation g2134, serving consumer S2X-08 (child s2-transversal-exit-section, parent S2).

Canonical micro-obligation g2134, exact text from shard-1.json at gid g2134.

Exact hypotheses:
  * C_j is the set of v with some t having R_j(t) = v and R_j'(t) = 0;
  * S is not in C_j;
  * R_j(t0) = S.
Exact conclusion: R_j'(t0) != 0.
Single step: if R_j'(t0) = 0 then t0 puts S in C_j, contradiction.

How the claim is carried.  chemlean has no set type and no quantifier
(docs/specs/language.md): `given` and `show` speak only of polynomial comparisons
between real unknowns.  So the membership bit of S in C_j is carried by an
indicator iC in {0, 1}, the law iC * (1 - iC) == 0 being what it means for iC to
be the indicator of a set.  The real numbers are

    S   = the section radius,
    v0  = R_j(t0),
    q   = R_j'(t0),

and the two symbol bindings v0 = R_j(t0), q = R_j'(t0) name the values of the
labelled radius and of its derivative at t0.

The definition of C_j, instantiated at the value S and at the time t0, says:

    if R_j(t0) = S and R_j'(t0) = 0 then S is in C_j,

that is, (v0 = S and q = 0) -> iC = 1.  For a 0/1 indicator iC this is exactly
the one polynomial inequality

    (v0 - S)^2 + q^2 + iC^2 > 0:

where iC = 1 it holds; where iC = 0 it says v0 and q are not both zero (v0 = S
or q != 0), which is the contrapositive of the witness implication.  It is the
definition's instance, not an added hypothesis and not the conclusion: no given
below is `q != 0`.

What this program checks:
  * `the_indicator_is_zero_or_one`: the indicator law leaves iC = 0 or iC = 1.
  * `the_witness_at_t0_puts_S_in_C`: under v0 = S, the indicator law and the
    definition's instance, if q = 0 then iC = 1.  This is the first half of the
    single step: a zero derivative at t0 would put S in C_j.
  * `g2134`: under exactly the three stated hypotheses (v0 = S, iC = 0, and the
    definition's instance), q != 0.  The sign of q is split into q >= 0 and
    q < 0; in each path the definition's instance and iC = 0 force q != 0.
  * `the_three_propositions_have_eight_cases`, `g2134_propositional_core`: the
    same implication over every truth assignment of the three propositions
    A = "R_j(t0) = S", B = "R_j'(t0) = 0" and M = "S in C_j", with the
    definition read as A and B imply M.  This is the Boolean skeleton, checked
    without any encoding of the reals.
  * three controls, each showing one antecedent is load bearing.
  * `a_finite_model_...` and `a_finite_model_...`: a concrete finite model in
    which C_j is expanded by the program from a table of times, values and
    derivatives, so the definition is computed and not written by hand.

What this program does NOT claim: it closes no node and no consumer.  The
identification of the atom B with "R_j'(t0) = 0", and the instantiation of the
set-builder definition of C_j at t0, are readings of the stated definition, named
in m2-g2134.md.  No sorry, no float, no cited source, no A06/A15, no wave-integral
composition, and no composition with another leaf is used.
"""

from itertools import product

from chemlean import *

# Symbol bindings of the micro-obligation.
S = unknown("S")  # the section radius
v0 = unknown("v0")  # R_j(t0)
q = unknown("q")  # R_j'(t0)
iC = unknown("iC")  # indicator of "S is in C_j"

# The definition of C_j at the value S and the time t0, as a polynomial inequality.
# Under the indicator law it is exactly (v0 = S and q = 0) -> iC = 1.
WITNESS_IMPLIES_MEMBERSHIP = (v0 - S) ** 2 + q**2 + iC**2 > 0


@theorem
def the_indicator_is_zero_or_one():
    """iC * (1 - iC) == 0  ==>  iC == 0 or iC == 1.

    The indicator law says a membership bit is 0 or 1.  It is a fact about the
    encoding of a set, not a hypothesis about C_j.
    """
    with given(iC * (1 - iC) == 0):
        if iC == 0:
            return show(iC == 0)
        return show(iC == 1)


@theorem
def the_witness_at_t0_puts_S_in_C():
    """v0 = S, iC a 0/1 indicator, and the definition's instance at t0 give
    q = 0  ==>  iC = 1.

    This is the first half of the single step: t0 is a time with R_j(t0) = S, so
    if also R_j'(t0) = q = 0 then t0 is a witness for S in C_j.  The definition
    of C_j, instantiated at v = S and t = t0, is the last given.  Nothing else is
    assumed; the conclusion is not an antecedent.
    """
    with given(
        v0 == S,
        iC * (1 - iC) == 0,
        WITNESS_IMPLIES_MEMBERSHIP,
    ):
        if q == 0:
            return show(iC == 1)
        return show(q != 0)


@theorem
def g2134():
    """v0 = S, S not in C_j, and C_j's definition at t0  ==>  q != 0, i.e. R_j'(t0) != 0.

    The three hypotheses are exactly the micro-implication's:
      * `v0 == S` is R_j(t0) = S;
      * `iC * (1 - iC) == 0` is the indicator law for the membership bit of S
        in C_j (the encoding of "C_j is a set", not an added hypothesis);
      * `iC == 0` is S not in C_j;
      * `WITNESS_IMPLIES_MEMBERSHIP` is the definition of C_j, instantiated at
        the value S and the time t0: a witness with R_j(t0) = S and q = 0 would
        put S in C_j.

    The single step: suppose q = 0.  Then `the_witness_at_t0_puts_S_in_C` puts S
    in C_j, i.e. iC = 1, contradicting iC = 0.  The program runs the
    contrapositive directly: from iC = 0 the definition's instance leaves
    q^2 > 0, so q is nonzero.  The sign of q is split into q >= 0 and q < 0;
    these are every real case, and in each q is nonzero.
    """
    with given(
        v0 == S,
        iC * (1 - iC) == 0,
        iC == 0,
        WITNESS_IMPLIES_MEMBERSHIP,
    ):
        if q >= 0:
            return show(q > 0) and show(q != 0)
        return show(q < 0) and show(q != 0)


# --- The Boolean skeleton, checked independently of the real encoding. ------------------------

A_B_CASES = tuple(product((False, True), repeat=3))
"""All 2^3 = 8 truth assignments of A, B, M, where
A = "R_j(t0) = S", B = "R_j'(t0) = 0", M = "S in C_j"."""


def implies(antecedent, consequent):
    """Material implication on truth values."""
    return (not antecedent) or consequent


def witness_gives_membership(a, b, m):
    """The definition of C_j at t0, read on propositions: (A and B) implies M."""
    return implies(a and b, m)


@theorem
def the_three_propositions_have_eight_cases():
    """A, B, M have 2 * 2 * 2 = 8 assignments, and A_B_CASES lists eight distinct ones.

    So every truth assignment of the three propositions is present and no case is
    dropped by the truth-table theorem below.
    """
    every_value_is_boolean = all(
        a in (True, False) and b in (True, False) and m in (True, False) for a, b, m in A_B_CASES
    )
    all_eight_present = set(A_B_CASES) == set(product((False, True), repeat=3))
    return (
        len(A_B_CASES) == 8
        and len(set(A_B_CASES)) == 8
        and every_value_is_boolean
        and all_eight_present
    )


@theorem
def g2134_propositional_core():
    """For every truth assignment (A, B, M): A and (A and B -> M) and not M imply not B.

    This is the single step with no real numbers: A is given (R_j(t0) = S), M is
    false (S not in C_j), and the definition is the implication A and B -> M.
    Then B must be false, i.e. R_j'(t0) != 0.  The definition is an implication,
    not the negation of B, so B is not hidden in the premises; the controls below
    show each premise is needed.
    """
    return all(
        implies(
            a and witness_gives_membership(a, b, m) and (not m),
            not b,
        )
        for a, b, m in A_B_CASES
    )


@theorem
def g2134_the_value_equality_is_load_bearing():
    """Without A (R_j(t0) = S) the other premises admit B true.

    Row A = False, B = True, M = False: the definition's instance is vacuous, the
    membership hypothesis M = False holds, yet B is true.  So the value equality
    at t0 is used.
    """
    a, b, m = False, True, False
    return witness_gives_membership(a, b, m) and (not m) and b


@theorem
def g2134_the_outside_hypothesis_is_load_bearing():
    """Without M = False (S not in C_j) the other premises admit B true.

    Row A = True, B = True, M = True: A holds and the definition's instance holds,
    but B is true because the conclusion is only reached when S is outside C_j.
    """
    a, b, m = True, True, True
    return a and witness_gives_membership(a, b, m) and b and m


@theorem
def g2134_the_definition_is_load_bearing():
    """Without the definition's instance the premises A and not M admit B true.

    Row A = True, B = True, M = False: with A true and M false, B = true satisfies
    both membership premises, so the witness implication (A and B -> M) is what
    rules B = true out.  It is the given the single step uses.
    """
    a, b, m = True, True, False
    return a and (not m) and b and (not witness_gives_membership(a, b, m))


# --- A concrete finite model: C_j expanded by the program. -----------------------------------

TIMES = (exact("0"), exact("1"), exact("2"), exact("3"), exact("4"))
"""Five exact times of the model."""
VALUES = (exact("2"), exact("1"), exact("3"), exact("3"), exact("5"))
"""R_j at the times in TIMES."""
DERIVATIVES = (exact("1"), exact("0"), exact("-1"), exact("0"), exact("2"))
"""R_j' at the times in TIMES."""


def critical_values(times, values, derivatives):
    """C_j for the finite table: the set of values at times whose derivative is zero.

    The set-builder definition is expanded by the program over the finite table:
    v is in C_j exactly when some listed time has R_j(t) = v and R_j'(t) = 0.
    """
    return frozenset(
        value for _, value, rate in zip(times, values, derivatives, strict=True) if rate == 0
    )


def model_membership(section, times, values, derivatives):
    """Whether the section value is in C_j, computed from the definition."""
    return section in critical_values(times, values, derivatives)


@theorem
def a_finite_model_satisfies_the_hypotheses_and_the_conclusion():
    """S = 5, t0 = 4: R_j(4) = 5, R_j'(4) = 2, and 5 is not a critical value.

    The program expands C_j from the table: only t = 1 and t = 3 have derivative 0,
    with values 1 and 3, so C_j = {1, 3}.  Thus S = 5 is outside C_j, R_j(4) = 5,
    and R_j'(4) = 2 != 0.  Both membership premises hold and the conclusion holds.
    """
    section = exact("5")
    t0 = 4  # index of time 4
    return (
        VALUES[t0] == section
        and DERIVATIVES[t0] != 0
        and critical_values(TIMES, VALUES, DERIVATIVES) == frozenset({exact("1"), exact("3")})
        and not model_membership(section, TIMES, VALUES, DERIVATIVES)
    )


@theorem
def a_finite_model_with_a_critical_section_fails_the_outside_hypothesis():
    """Negative control: S = 1 is in C_j, and the derivative at t = 1 is zero.

    The program expands C_j = {1, 3}.  S = 1 lies in C_j, so the hypothesis "S not
    in C_j" fails, and at the critical time t = 1, R_j'(1) = 0, so the conclusion
    would be false.  This shows the outside hypothesis is not redundant in the
    concrete model either.
    """
    section = exact("1")
    t0 = 1  # index of time 1
    return (
        model_membership(section, TIMES, VALUES, DERIVATIVES)
        and DERIVATIVES[t0] == 0
        and VALUES[t0] == section
    )


# Prints:
#
#     g2134 checked
#
@main
def show_it():
    print("g2134 checked")
