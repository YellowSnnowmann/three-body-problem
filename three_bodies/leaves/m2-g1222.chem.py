"""Leaf m2-g1222: S outside B = Bcrit union Bjump is outside both parts.

Micro-obligation g1222, serving consumer S2X-09 (child s2-transversal-exit-section, parent S2),
the row recorded in m1-extract-s2-transversal-exit-section.md line 86.

Exact hypotheses: B = Bcrit union Bjump; S not in B.

Exact conclusion: S not in Bcrit and S not in Bjump.

Single step: if S were in either part it would be in the union. This is the Boolean schema
"not (c or j) implies (not c and not j)", where c names "S in Bcrit" and j names "S in Bjump",
and the union indicator is read by the definition of union.

Joins made by reading (no program checks them): none beyond the definition of union. By
definition S in Bcrit union Bjump exactly when (S in Bcrit) or (S in Bjump). Reading that one
definition turns the set statement into the Boolean schema that the first theorem checks on
all four rows; nothing else is assumed. This is the same definitional unfolding the accepted
pure-logic leaves m2-g2844 (union and intersection) and m2-g1859 (set membership) make.
There is no sorry, no hand join beyond that definition, no cited source, no integral (A06), no
trigonometry (A15), no wave-integral composition, no float, and no hidden desired conclusion
in a given. The propositional theorem carries no `given` at all.

Chemlean has no set type and no quantifier (docs/specs/language.md): `given` and `show` speak
only of polynomial comparisons between real unknowns. So the machine-checked object is the
two-proposition truth table, and the set-membership phrasing is its definitional instance.
That reading is named in the .md and in the returned evidence; no node is closed and no strict
closure is declared.
"""

from chemlean import *

ROWS = ((False, False), (False, True), (True, False), (True, True))
"""All four assignments of (S in Bcrit, S in Bjump)."""


def union_member(crit, jump):
    """S in (Bcrit union Bjump), read by the definition of union: (S in Bcrit) or (S in Bjump)."""
    return crit or jump


def implies(a, b):
    """`a` implies `b`, as a truth value."""
    return (not a) or b


@theorem
def g1222_outside_the_union_is_outside_both_parts():
    """For every truth assignment (crit, jump): not (crit or jump) implies (not crit and not jump).

    This is the whole propositional content of the step: if S is not in the union, then S is in
    neither part. The four rows are every case:

        crit=False jump=False: not union=True  -> (not crit and not jump)=True    holds
        crit=False jump=True : not union=False -> guard false, implication true  holds
        crit=True  jump=False: not union=False -> guard false, implication true  holds
        crit=True  jump=True : not union=False -> guard false, implication true  holds

    On the one row where the hypothesis holds, both negations hold; on the others the hypothesis
    fails, so the implication is vacuously true. This is the exact micro-implication, not a
    weakened one-way form: the conclusion is the conjunction of both negations.
    """
    return all(
        implies(not union_member(crit, jump), (not crit) and (not jump)) for crit, jump in ROWS
    )


@theorem
def g1222_the_table_has_all_four_cases():
    """The table holds every case of the two membership propositions.

    Two propositions have two choices each, 2 * 2 = 4 assignments, and ROWS lists four distinct
    pairs each drawn from (True, False). So no truth assignment is left out and no case is
    dropped by the truth-table theorem above.
    """
    every_pair_is_boolean = all(
        crit in (True, False) and jump in (True, False) for crit, jump in ROWS
    )
    all_four_present = set(ROWS) == {
        (True, True),
        (True, False),
        (False, True),
        (False, False),
    }
    return len(ROWS) == 4 and len(set(ROWS)) == 4 and every_pair_is_boolean and all_four_present


# --- Negative controls: neither premise alone supplies the conclusion. ---


@theorem
def g1222_the_complement_hypothesis_is_load_bearing():
    """Without "S not in B", the union definition alone does not give the conclusion.

    On the row crit=True, jump=False the union contains S (union_member is True), so the
    hypothesis "S not in B" fails, and the conclusion's first conjunct "S not in Bcrit" is
    false. Thus the definition B = Bcrit union Bjump by itself does not supply the negations;
    the hypothesis "S not in B" is used.
    """
    crit, jump = True, False
    return union_member(crit, jump) and not ((not crit) and (not jump))


@theorem
def g1222_the_union_definition_is_load_bearing():
    """Without the union definition, "S not in B" alone does not give the conclusion.

    Take crit=True, jump=False, and read B as any set that does not contain S: then "S not in B"
    holds while "S not in Bcrit" is false. This assignment also violates the union relation
    B = Bcrit union Bjump (the program checks that the relation fails here). So the definition
    is what ties B to the two parts; neither premise alone supplies the conclusion.
    """
    crit, jump, b = True, False, False
    union_relation = b == (crit or jump)
    return (not b) and not ((not crit) and (not jump)) and not union_relation


# --- A concrete finite model of the union, and a negative control. ---

BCRIT = (1, 3, 5)
"""A finite model of Bcrit: three section radii."""
BJUMP = (2, 4)
"""A finite model of Bjump: two more section radii."""
BUNION = tuple(sorted(set(BCRIT) | set(BJUMP)))
"""The model of B = Bcrit union Bjump, computed by the program, not by hand: {1, 2, 3, 4, 5}."""


@theorem
def g1222_a_concrete_point_outside_the_union_is_outside_both_parts():
    """In the finite model, S = 7 is not in B, and so is in neither Bcrit nor Bjump.

    The union B is expanded by the program from BCRIT and BJUMP. The point 7 is in none of
    BCRIT, BJUMP or their union, so the hypothesis "S not in B" holds and both conclusions hold.
    """
    S = 7
    return (S not in BUNION) and (S not in BCRIT) and (S not in BJUMP)


@theorem
def g1222_a_concrete_point_in_a_part_lies_in_the_union():
    """Negative control: S = 3 is in Bcrit, hence in B, so the hypothesis fails.

    This shows the hypothesis "S not in B" is load-bearing in the concrete model too: a point
    that lies in one part lies in the union, and the conclusion's first conjunct is false.
    """
    S = 3
    return (S in BCRIT) and (S in BUNION) and not ((S not in BCRIT) and (S not in BJUMP))
