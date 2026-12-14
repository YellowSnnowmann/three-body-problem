"""Micro-obligation g1330 for consumer T-M05 under child T (parent D). See m2-g1330.md.

The exact claim, from the ledger row T-M05 (m1-extract-t.md, section "Case T1"; the same text is
carried in shard-1.json at gid g1330):

    H: Two atoms A, B; a certificate concludes B from the implication A => B alone.
    C: B is not entailed: the assignment A=false, B=false satisfies A => B and not B;
       B follows only with A independently established.
    Step: Two-row truth table: modus ponens needs both premises.

The obligation is propositional logic on two atoms, so its whole content is a truth table with
2^2 = 4 rows. The program enumerates all four assignments and proves, by exact boolean evaluation:

  * the implication A => B alone does not entail B: A=false, B=false is a model of A => B and of
    not B, so non-entailment is exhibited by a countermodel, not asserted;
  * modus ponens holds: every assignment making both A => B and A true makes B true;
  * modus ponens needs both premises: neither A => B alone nor A alone entails B;
  * the implication alone does not establish A either, so A must be established independently.

No `given` block carries B, and no desired conclusion sits among the antecedents. Every one of the
four assignments is checked, so no case is taken by hand and none is dropped.

JOINS MADE BY READING: none of mathematical content. The semantic reading of "entailed" for
propositional atoms (every truth assignment making the premises true makes the conclusion true)
is the meaning of the obligation itself, and the two-atom truth table is complete, which is the
meaning of "two atoms". There is no sorry, no cited source, no integral (A06), no trigonometry
(A15), no wave-integral composition, and no float run.
"""

from itertools import product

from chemlean import *

ATOMS = ("A", "B")


def implies(p, q):
    """Material implication p => q on booleans."""
    return (not p) or q


def every_assignment():
    """All 2^2 = 4 truth assignments to the two atoms A, B."""
    return [dict(zip(ATOMS, values, strict=True)) for values in product([False, True], repeat=2)]


def models(*premises):
    """The assignments making every premise true. Each premise is a predicate of (A, B)."""
    return [w for w in every_assignment() if all(premise(w["A"], w["B"]) for premise in premises)]


def entails(premises, conclusion):
    """Semantic entailment: the conclusion is true in every model of the premises."""
    return all(conclusion(w["A"], w["B"]) for w in models(*premises))


def the_implication(a, b):
    """The premise A => B."""
    return implies(a, b)


def atom_A(a, b):
    """The premise A."""
    return a


def atom_B(a, b):
    """The conclusion B."""
    return b


# --- 1. The whole case space ---------------------------------------------------------------


@theorem
def there_are_exactly_four_truth_assignments():
    """The two atoms A, B give four distinct assignments; this is the complete case space."""
    assignments = every_assignment()
    seen = {(w["A"], w["B"]) for w in assignments}
    return len(assignments) == 4 and len(seen) == 4


# --- 2. Non-entailment: the countermodel ---------------------------------------------------


@theorem
def the_assignment_A_false_B_false_satisfies_the_implication_and_not_B():
    """The named countermodel: A=false, B=false makes A => B true and B false."""
    return the_implication(False, False) and not atom_B(False, False)


@theorem
def the_assignment_A_false_B_false_also_has_not_A():
    """The same row has A false, so A => B alone establishes neither A nor B."""
    return the_implication(False, False) and not atom_A(False, False)


@theorem
def the_implication_alone_does_not_entail_B():
    """Non-entailment in the exact sense: some model of A => B makes B false."""
    return not entails([the_implication], atom_B)


@theorem
def the_implication_alone_does_not_establish_A():
    """A is not entailed by A => B either, so A has to be established independently."""
    return not entails([the_implication], atom_A)


@theorem
def the_exact_model_counts_show_the_gap():
    """A => B has three models and B has two; exactly one model of A => B has B false."""
    implication_models = models(the_implication)
    b_models = models(atom_B)
    false_b_models = [w for w in implication_models if not w["B"]]
    return len(implication_models) == 3 and len(b_models) == 2 and len(false_b_models) == 1


# --- 3. Modus ponens, and why it needs both premises ---------------------------------------


@theorem
def modus_ponens_holds():
    """Modus ponens: every model of both A => B and A makes B true."""
    return entails([the_implication, atom_A], atom_B)


@theorem
def modus_ponens_needs_both_premises():
    """Neither premise alone entails B; the two together do. This is the two-row truth table."""
    return (
        not entails([the_implication], atom_B)
        and not entails([atom_A], atom_B)
        and entails([the_implication, atom_A], atom_B)
    )


@theorem
def A_alone_does_not_entail_B():
    """The other half of "needs both premises": A=true, B=false satisfies A and not B."""
    return atom_A(True, False) and not atom_B(True, False)


@theorem
def the_two_rows_with_A_true_are_the_modus_ponens_table():
    """With A true there are exactly two rows: B true makes A => B true, B false makes it false.
    So once A holds, the implication is equivalent to B."""
    rows = [w for w in every_assignment() if w["A"]]
    return len(rows) == 2 and all(implies(w["A"], w["B"]) == w["B"] for w in rows)


@theorem
def only_one_of_those_rows_meets_both_premises():
    """Of the two rows with A true, only B=true also satisfies A => B; there B is true."""
    rows = [w for w in every_assignment() if w["A"] and the_implication(w["A"], w["B"])]
    return len(rows) == 1 and rows[0]["B"] is True


@theorem
def the_modus_ponens_setup_is_not_vacuous():
    """A=true, B=true satisfies A => B, A and B, so the modus ponens case is inhabited."""
    return the_implication(True, True) and atom_A(True, True) and atom_B(True, True)


# Prints:
#
#     assignments = 4, models of A => B = 3, models of B = 2, modus ponens models = 1
#
@main
def show_truth_table():
    implication_models = models(the_implication)
    b_models = models(atom_B)
    modus_ponens_models = models(the_implication, atom_A)
    print(
        f"assignments = {len(every_assignment())}, models of A => B = {len(implication_models)}, "
        f"models of B = {len(b_models)}, modus ponens models = {len(modus_ponens_models)}"
    )
