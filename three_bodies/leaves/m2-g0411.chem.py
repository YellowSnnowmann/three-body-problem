"""Micro-obligation g0411 for consumer M1O-A2 under child m1o-outside-band-lyapunov.

Canonical micro-obligation g0411, ledger row M1O-A2 of
m1-extract-m1o-outside-band-lyapunov.md (Group A), whose exact text is also in shard-1.json at
gid g0411. See m2-g0411.md.

Exact hypotheses: 0 < R^p <= B^p;  C > 0.
Exact conclusion: C / R^p >= C / B^p.
Single step: on positives the reciprocal reverses the order, then multiply by C > 0.

What the step uses.  The reciprocal rule needs R^p and B^p positive, and the multiplier needs
C > 0; the order of the two power values enters only as R^p <= B^p.  The base R, the base B and
the exponent p appear nowhere else: the claim is a statement about the two positive scalars
R^p and B^p and the positive scalar C.  So the two power values are named `Rp` (= R^p) and
`Bp` (= B^p), and the theorem is stated for arbitrary positive `Rp`, `Bp` with `Rp <= Bp` and
`C > 0`.  This is not a weakening: chemlean forms the power of an unknown only for a whole-number
exponent (see the spec), so a symbolic exponent cannot be written into the program, and it need
not be, because the single step never looks at p.  Every instance for an integer p and positive
bases is the substitution Rp := R^p, Bp := B^p of the one universal theorem below; passing from
the universal statement to a substitution instance is instantiation, not a join.  A literal
whole-exponent instance (p = 3) is also checked in `the_literal_power_form_at_p_three`, so the
power syntax of the row appears in the program as well.

Joins made by reading (no program checks them): none.  The single step is exact order arithmetic
on real unknowns, carried out by the existing chemlean proof search (`show`) with no new rule.
There is no `sorry`, no hand join, no cited source, no integral (A06), no trigonometry (A15), no
wave-integral composition, and no float.  The desired conclusion is not among the givens: neither
`C / Rp >= C / Bp`, nor `1 / Rp >= 1 / Bp`, nor `(1 / Rp) * C >= (1 / Bp) * C` is assumed; all
three are derived from `Rp > 0`, `Rp <= Bp` and `C > 0` alone.
"""

from chemlean import *

# Rp names R^p and Bp names B^p.  See the module docstring: the step uses only that both are
# positive and ordered, so these two values are the theorem's real unknowns.
Rp = unknown("R^p")
Bp = unknown("B^p")
C = unknown("C")

# A case meeting every hypothesis: R^p = 2, B^p = 8, C = 3.  It witnesses that the `given` block
# is satisfiable; it is not an assumption and supplies no step of any proof.
A_CASE_MEETING_THE_HYPOTHESES = [
    Rp == 2,
    Bp == 8,
    C == 3,
]


# --- The two halves of the single step -----------------------------------------------------


@theorem
def the_reciprocal_reverses_on_positives():
    """Under 0 < R^p <= B^p: 1 / R^p >= 1 / B^p.

    The first half of the single step.  Both power values are positive, so taking reciprocals
    reverses the order without changing strictness.  `C > 0` is carried among the antecedents
    exactly as the micro-implication states it, although this half does not need it.
    """
    with given(
        Rp > 0,
        Rp <= Bp,
        C > 0,
        example=A_CASE_MEETING_THE_HYPOTHESES,
    ):
        return show(1 / Rp >= 1 / Bp)


@theorem
def multiplying_by_the_positive_C_keeps_the_order():
    """Under 0 < R^p <= B^p and C > 0: (1 / R^p) * C >= (1 / B^p) * C.

    The second half of the single step: multiply the reciprocal bound by the positive C, which
    preserves the order.  The product is written in the same order as the claim's quotient.
    """
    with given(
        Rp > 0,
        Rp <= Bp,
        C > 0,
        example=A_CASE_MEETING_THE_HYPOTHESES,
    ):
        return show((1 / Rp) * C >= (1 / Bp) * C)


# --- The micro-implication -----------------------------------------------------------------


@theorem
def g0411():
    """g0411 exactly as the ledger states it: 0 < R^p <= B^p and C > 0 give C / R^p >= C / B^p.

    Antecedents: `Rp > 0`, `Rp <= Bp`, `C > 0`, where Rp = R^p and Bp = B^p.  Conclusion:
    `C / Rp >= C / Bp`.  The proof is the single step: reciprocal reverses on the positives,
    then multiply by C > 0.  It holds for every positive Rp, Bp with Rp <= Bp and every C > 0,
    so every integer p and every positive base pair is covered by substitution.  Neither the
    conclusion nor either half of the step is among the givens.
    """
    with given(
        Rp > 0,
        Rp <= Bp,
        C > 0,
        example=A_CASE_MEETING_THE_HYPOTHESES,
    ):
        return show(C / Rp >= C / Bp)


@theorem
def g0411_both_halves_at_once():
    """The same antecedents give both halves and the conclusion together.

    An independent check of the chain on one path: from `Rp > 0`, `Rp <= Bp`, `C > 0`, the
    reciprocal bound `1 / Rp >= 1 / Bp`, the multiplied bound
    `(1 / Rp) * C >= (1 / Bp) * C`, and the quotient `C / Rp >= C / Bp`.  All three follow from
    the antecedents alone; none is given.
    """
    with given(
        Rp > 0,
        Rp <= Bp,
        C > 0,
        example=A_CASE_MEETING_THE_HYPOTHESES,
    ):
        return (
            show(1 / Rp >= 1 / Bp) and show((1 / Rp) * C >= (1 / Bp) * C) and show(C / Rp >= C / Bp)
        )


# --- The literal power form for a whole exponent -------------------------------------------


@theorem
def the_literal_power_form_at_p_three():
    """The claim in its literal power syntax at p = 3: 0 < R^3 <= B^3 and C > 0 give C/R^3 >= C/B^3.

    This is one whole-exponent instance of the row, written with real bases R, B and actual
    cubes, to show that the power form of `0 < R^p <= B^p` and `C / R^p >= C / B^p` is the same
    statement the universal theorem proves with Rp := R^3, Bp := B^3.  The exponent is the exact
    whole number 3, which chemlean forms.  It is an instance, not a substitute for the general
    theorem above, which covers every integer p.
    """
    R, B = unknown("R"), unknown("B")
    with given(
        R**3 > 0,
        R**3 <= B**3,
        C > 0,
        example=[R == 2, B == 3, C == 1],
    ):
        return show(C / R**3 >= C / B**3)


@theorem
def the_antecedents_have_a_model():
    """R^p = 2, B^p = 8, C = 3 satisfies 0 < R^p <= B^p and C > 0, and C/R^p >= C/B^p.

    A witness that the antecedent set is consistent, so no step of the proofs above is vacuous
    on the whole hypothesis set.  The numbers are exact; this is a check of one instance, not the
    proof, which is `g0411` and its two halves.
    """
    rp, bp, c = exact("2"), exact("8"), exact("3")
    return show(rp > 0) and show(rp <= bp) and show(c > 0) and show(c / rp >= c / bp)


@main
def show_it():
    print("g0411 checked")
