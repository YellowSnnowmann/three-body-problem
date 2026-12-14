"""Leaf m2-g0366: exactly one of Dense and H0 := not Dense holds; the pair is a dichotomy.

Canonical micro-obligation g0366, consumer rows T-M13 (child T) and T3-15 (child T3).
Ledger entry: OMITTED-LEDGER, exact text in shard-1.json at gid g0366; the row is T-M13 in
three_bodies/leaves/m1-extract-t.md.  The route it records is the theorem
`the_outside_h_content_is_a_two_horn_dichotomy_not_a_triple` in
three_bodies/leaves/b4-t-termination-coverage.chem.py, read for the claim only and not
imported.

Exact hypotheses: Dense any predicate on rational starts; H0 := not Dense.
Exact conclusion: Exactly one of Dense, H0 holds; {Dense, H0} is a dichotomy.
Single step: Truth table of one atom.

Joins made by reading (no program checks them): none.  A predicate on rational starts is
truth-valued, so at any fixed start its value is one of the two booleans False and True.  The
two-row truth table below is therefore exhaustive over every predicate and every start.  No
source is read or quoted, no float is used, no A06/A15 step and no wave-integral composition is
involved, no other leaf is imported, and there is no `sorry`.

The micro-implication has no numeric antecedents: its only hypothesis is that Dense is a
Boolean-valued predicate, and H0 is a definition, not an assumption.  So the theorems below
carry no `given`.  The truth table is exhaustive by the definition of a truth value, and the
desired conclusion cannot be hidden among assumptions because there are none.
"""

from chemlean import *

# The two possible truth values of one atom.  A predicate on rational starts has, at each
# rational start, exactly one of these as its value.
TRUTH_VALUES = (False, True)


def _h0(dense):
    """H0 := not Dense."""
    return not dense


# -------------------------------------------------------------------------------------------
# Row by row: the truth table of the one atom.
# -------------------------------------------------------------------------------------------


@theorem
def the_one_atom_has_exactly_two_rows():
    """A truth-valued atom has exactly the two rows Dense = True and Dense = False."""
    return len(TRUTH_VALUES) == 2 and not TRUTH_VALUES[0] and TRUTH_VALUES[1]


@theorem
def the_first_row_dense_true_gives_h0_false():
    """Row Dense = True: H0 = not Dense = False, so exactly one of Dense, H0 holds."""
    dense = True
    h0 = _h0(dense)
    return dense and not h0 and (dense or h0) and not (dense and h0)


@theorem
def the_second_row_dense_false_gives_h0_true():
    """Row Dense = False: H0 = not Dense = True, so exactly one of Dense, H0 holds."""
    dense = False
    h0 = _h0(dense)
    return (not dense) and h0 and (dense or h0) and not (dense and h0)


# -------------------------------------------------------------------------------------------
# The truth table, exhaustive over the one atom: exactly one of Dense, H0 holds on every row.
# -------------------------------------------------------------------------------------------


@theorem
def exactly_one_holds_on_every_row():
    """Over both truth values of the one atom, exactly one of Dense, H0 holds.

    This is the exclusive disjunction Dense xor H0, checked on the two rows of the truth
    table.  Since a predicate's value at any start is one of the two booleans, the check is
    exhaustive over every predicate and every rational start.
    """
    for dense in TRUTH_VALUES:
        h0 = _h0(dense)
        exactly_one = (dense or h0) and not (dense and h0)
        if not exactly_one:
            return False
    return True


@theorem
def the_two_horns_cover_every_case():
    """Dichotomy, coverage half: Dense or H0 holds on every row, so no case escapes."""
    for dense in TRUTH_VALUES:
        h0 = _h0(dense)
        if not (dense or h0):
            return False
    return True


@theorem
def the_two_horns_never_overlap():
    """Dichotomy, exclusivity half: Dense and H0 never hold together on any row."""
    for dense in TRUTH_VALUES:
        h0 = _h0(dense)
        if dense and h0:
            return False
    return True


@theorem
def the_pair_dense_h0_is_a_dichotomy():
    """The whole micro-implication: exactly one of Dense, H0 holds; {Dense, H0} is a dichotomy.

    A dichotomy is a partition into two parts: every case falls in one part (coverage) and no
    case falls in both (exclusivity), which together say that exactly one holds.  Checked over
    both truth values of the single atom.
    """
    for dense in TRUTH_VALUES:
        h0 = _h0(dense)
        covered = dense or h0
        exclusive = not (dense and h0)
        if not (covered and exclusive):
            return False
    return True


@theorem
def every_predicate_and_start_lies_in_exactly_one_horn():
    """For every predicate on rational starts and every rational start, exactly one holds.

    At a fixed rational start the predicate's truth value is one of False and True, so ranging
    over both values ranges over every predicate at every start.  The conclusion does not
    mention the start, so quantifying over the value is the whole quantifier: the assertion is
    the schematic statement "for all Dense, exactly one of Dense, H0".
    """
    for dense in TRUTH_VALUES:
        h0 = _h0(dense)
        if not ((dense or h0) and not (dense and h0)):
            return False
    return True
