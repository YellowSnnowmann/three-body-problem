"""Leaf m2-g0006: D's halting stage is not a function of the shortest witness length alone.

Micro-obligation g0006, consumer T2-M09 under child T2 of LEAF_B.md.
Ledger entry: undefined.

Exact hypotheses: the tables a = {(1, ""): 1} and b = {(1, ""): 3}; both have shortest accepted
witness "" with |w| = 0.

Exact conclusion: D halts at stage max(1, 0, 1) = 1 on a and at stage max(1, 0, 3) = 3 on b,
both returning witness ""; so no function of the shortest witness length alone fixes the stage.

Single step: evaluate the two cost indices; equal witness lengths with unequal stages is the
counterexample.

Joins made by reading (no program checks them): none. The two tables are the antecedents and are
written below as Python dictionaries. D's stage on a finite acceptance table is the least cost
index max(j, |w|, t) over its accepted pairs, the formula stated in the obligation; each table
has one accepted pair, so its stage is the value of its one cost index. The witness D returns is
the witness of the accepted pair carrying that least index. That is the whole of the object
here. No source, no float, no A06, no A15, no wave composition and no other leaf enters, and
there is no sorry.
"""

from chemlean import *

# The two tables exactly as stated in the micro-obligation.
A = {(1, ""): 1}
B = {(1, ""): 3}


def cost_index(j, w, t):
    """max(j, |w|, t): the stage at which the pair (j, w) accepting after t steps is found."""
    return max(j, len(w), t)


def halting_stage(table):
    """The least cost index over the accepted pairs: D's halting stage on this table."""
    return min(cost_index(j, w, t) for (j, w), t in table.items())


def returned_witness(table):
    """The witness of an accepted pair attaining the least cost index, in shortlex order."""
    stage = halting_stage(table)
    at_stage = [w for (j, w), t in table.items() if cost_index(j, w, t) == stage]
    return min(at_stage, key=lambda w: (len(w), w))


def shortest_accepted_witness(table):
    """The shortest accepted witness, with ties broken in shortlex order."""
    return min((w for (j, w) in table), key=lambda w: (len(w), w))


@theorem
def the_cost_index_of_table_a_is_one():
    """max(1, |""|, 1) = max(1, 0, 1) = 1."""
    return cost_index(1, "", A[(1, "")]) == 1 and max(1, 0, 1) == 1


@theorem
def the_cost_index_of_table_b_is_three():
    """max(1, |""|, 3) = max(1, 0, 3) = 3."""
    return cost_index(1, "", B[(1, "")]) == 3 and max(1, 0, 3) == 3


@theorem
def table_a_halts_at_stage_one():
    """Table a has one accepted pair, whose cost index is 1, so D halts on a at stage 1."""
    return halting_stage(A) == 1


@theorem
def table_b_halts_at_stage_three():
    """Table b has one accepted pair, whose cost index is 3, so D halts on b at stage 3."""
    return halting_stage(B) == 3


@theorem
def both_tables_return_the_empty_witness():
    """Both tables return the witness ""."""
    return returned_witness(A) == "" and returned_witness(B) == ""


@theorem
def both_tables_have_the_empty_shortest_accepted_witness():
    """The shortest accepted witness is "" for both tables, so its length is 0 for both."""
    return (
        shortest_accepted_witness(A) == ""
        and shortest_accepted_witness(B) == ""
        and len(shortest_accepted_witness(A)) == 0
        and len(shortest_accepted_witness(B)) == 0
    )


@theorem
def the_two_stages_are_unequal():
    """The halting stages are 1 and 3, and 1 != 3."""
    return halting_stage(A) == 1 and halting_stage(B) == 3 and halting_stage(A) != halting_stage(B)


@theorem
def no_value_can_be_both_stages():
    """For every real v, (v - 1)**2 + (v - 3)**2 > 0, so no single value equals both 1 and 3.

    A function of the shortest witness length alone would return one value v at length 0 for
    both tables. That value would equal both stages, 1 and 3, which this rules out.
    """
    v = unknown("v")
    return show((v - 1) ** 2 + (v - 3) ** 2 > 0)


@theorem
def runtime_is_not_a_function_of_witness_length_alone():
    """Same shortest accepted witness "" of length 0, but stages 1 and 3 and both return ""."""
    return (
        shortest_accepted_witness(A) == shortest_accepted_witness(B) == ""
        and len(shortest_accepted_witness(A)) == len(shortest_accepted_witness(B)) == 0
        and halting_stage(A) == 1
        and halting_stage(B) == 3
        and halting_stage(A) != halting_stage(B)
        and returned_witness(A) == ""
        and returned_witness(B) == ""
    )


# Prints:
#
#     g0006 checked
#
@main
def show_it():
    print("g0006 checked")
