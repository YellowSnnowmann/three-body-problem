"""Micro-obligation g1382 for consumer M1O-B3 under child `m1o-outside-band-lyapunov`.

Ledger: OMITTED-LEDGER: exact text in shard-1.json at gid g1382.  The same row is
transcribed in `m1-extract-m1o-outside-band-lyapunov.md`, Group B, row M1O-B3.

Exact hypotheses: a_n >= a_0 - m for all n.
Exact conclusion: a_0 - a_N <= m for all N.
Single step: substitute n = N and rearrange.

The obligation is a change of index.  For an arbitrary index N the hypothesis,
taken at n = N, is

    a_N >= a_0 - m.

Reading the same inequality from the other side gives

    a_0 - a_N <= m,

which is the conclusion at N.  The index N is arbitrary, so the conclusion holds
for every N.  The family a_n is used only at the two indices 0 and N; no other
property of it, and no arithmetic on the index, enters.

A limit of the language, not a step of the proof.  chemlean has one kind of
`unknown`: a single real number.  It has no binder for an index or for a family
of numbers, and its only "for each n" rule, `for_each_n`, is an Archimedean
argument about a number that passes every bound, not universal instantiation.
The program therefore states the scalar form of the step at a generic index,
written N: the instance `a_N >= a_0 - m`, for arbitrary real `a_0`, `a_N` and
`m`, and from it derives `a_0 - a_N <= m`.  Passing from the hypothesis "for all
n" to this instance is the substitution n = N that the step names.  Because N is
arbitrary and no arithmetic is done on the index, generalising back gives the
conclusion "for all N".  The substitution and the generalisation are the two
halves of the quantifier rule; neither adds a mathematical assumption.

Joins made by reading (no program checks them): none of mathematics.  The one
reading is the schematic treatment of the index quantifier described above.  The
inequality itself is exact order arithmetic on the three real unknowns.  There
is no `sorry`, no hand join, no cited source, no A06 integral, no A15
trigonometry, no wave-integral composition, and no float.  The desired
conclusion is not among the givens: the given is the hypothesis instance
`a_N >= a_0 - m`, and `a_0 - a_N <= m` is derived from it.
"""

from chemlean import *

# a_0 and a_N are the values of the family at the two indices the step uses; m is the
# margin.  All three are arbitrary reals, as in the micro-obligation.  a_1 is a second
# arbitrary index value, used only to show that the step does not depend on which N is
# chosen.
a_0 = unknown("a_0")
a_N = unknown("a_N")
a_1 = unknown("a_1")
m = unknown("m")

# A case meeting the hypothesis: a_0 = 3, a_N = 1 and m = 2 give a_N = a_0 - m.
A_CASE_MEETING_THE_HYPOTHESIS = [a_0 == 3, a_N == 1, m == 2]


@theorem
def the_hypothesis_instance_rearranges_to_the_bound():
    """Under a_N >= a_0 - m, conclude a_0 - a_N <= m.

    This is the single step at the generic index N.  The hypothesis and the
    conclusion are one inequality read from its two sides; the given is the
    hypothesis instance at n = N, not the conclusion.  It holds for every real
    a_0, a_N and m, with no sign or bound assumed.
    """
    with given(a_N >= a_0 - m, example=A_CASE_MEETING_THE_HYPOTHESIS):
        return show(a_0 - a_N <= m)


@theorem
def g1382():
    """g1382 exactly as the ledger states it, read at a generic index.

    Hypotheses: a_n >= a_0 - m for all n.  Conclusion: a_0 - a_N <= m for all
    N.  Substitute n = N in the hypothesis and rearrange; the result is the
    conclusion at N, and N is arbitrary.
    """
    with given(a_N >= a_0 - m, example=A_CASE_MEETING_THE_HYPOTHESIS):
        return show(a_0 - a_N <= m)


@theorem
def the_same_step_at_a_second_index():
    """The same substitution at the independent index 1, with the same a_0 and m.

    If the hypothesis also holds at n = 1, namely a_1 >= a_0 - m, then reading it
    from the other side gives the conclusion at index 1, a_0 - a_1 <= m.  That the
    step works at an unrelated index shows it uses no property of N.
    """
    with given(a_1 >= a_0 - m, example=[a_0 == 3, a_1 == 2, m == 2]):
        return show(a_0 - a_1 <= m)


@main
def show_it():
    print("g1382 checked")
