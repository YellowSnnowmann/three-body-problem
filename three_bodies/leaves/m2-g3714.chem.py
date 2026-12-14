"""Leaf m2-g3714: membership in the union minus one part.

Micro-obligation g3714, consumer R7-E16 (child r7-soft-exclusion-impossible of
parent R).  Ledger entry: undefined.  Ledger row R7-E16 in
three_bodies/leaves/m1-extract-r7-soft-exclusion-impossible.md.

Exact hypotheses: sets Z, Q; point p.  There is no arithmetic side condition:
the identity is unconditional.
Exact conclusion: p in (Z union Q) minus Q  iff  (p in Z and p not in Q).
Single step: the finite Boolean truth table

    ((z or q) and not q)  iff  (z and not q),

with z read as "p in Z" and q read as "p in Q".

Joins made by reading (no program checks them): none beyond the definition of
membership itself.  For a fixed point p and sets Z, Q, whether p lies in a set
built from Z and Q by union and difference depends on nothing but the two
truth values z = (p in Z) and q = (p in Q); so the four rows of the table are
every case.  That reading is what the set-builder identity means; it is not an
extra hypothesis and it is not a source.  No float is used, no earlier theorem
is called, and no A06 integral, A15 trigonometry or wave-composition step
enters.
"""

from chemlean import *


def _in_union_minus_Q(z, q):
    """Membership of p in (Z union Q) minus Q, from the two membership bits.

    p lies in Z union Q exactly when z or q holds; p lies in the difference
    exactly when, in addition, p does not lie in Q, i.e. not q.
    """
    return (z or q) and not q


def _in_Z_and_not_in_Q(z, q):
    """Membership of p in Z and not in Q, from the same two membership bits."""
    return z and not q


@theorem
def the_membership_truth_table_holds():
    """All four truth-value rows agree: ((z or q) and not q) iff (z and not q).

    The two membership bits z and q each range over True and False, so there are
    four rows.  Each side is evaluated independently on each row; the theorem
    records the whole table and returns true only when both sides agree on all
    four rows and the rows are exactly the four assignments.
    """
    rows = []
    for z in (True, False):
        for q in (True, False):
            left = _in_union_minus_Q(z, q)
            right = _in_Z_and_not_in_Q(z, q)
            if left != right:
                return False
            rows.append((z, q, left, right))
    return rows == [
        (True, True, False, False),
        (True, False, True, True),
        (False, True, False, False),
        (False, False, False, False),
    ]


def _subsets(items):
    """Every subset of the frozenset `items`, as frozensets."""
    out = [frozenset()]
    for item in items:
        out = out + [sub | {item} for sub in out]
    return out


@theorem
def the_set_identity_holds_for_every_subset_of_a_three_point_universe():
    """Independent finite check on the set-builder encoding.

    For every Z and Q subset of the three-point universe {p, x, y}, and every
    point p in that universe, p in (Z | Q) - Q iff (p in Z and p not in Q).
    This checks that the Python union and difference really are the set
    operations of the claim.  It is a finite cross-check of the encoding, not
    the general proof: the general proof is the truth table
    `the_membership_truth_table_holds`, because the identity of the two sides
    depends only on the membership bits.  No case of that table is dropped.
    """
    universe = ("p", "x", "y")
    for z_set in _subsets(universe):
        for q_set in _subsets(universe):
            for point in universe:
                left = point in (z_set | q_set) - q_set
                right = (point in z_set) and (point not in q_set)
                if left != right:
                    return False
    return True


@theorem
def the_truth_table_is_the_whole_content_of_the_set_identity():
    """The four rows, written out, with the set reading named on each side.

    Row (z, q) = (True, True): p in Z and p in Q.  Then p is in Z union Q but p
    is in Q, so p is not in the difference; and p in Z and p not in Q is false.
    Row (True, False): p in Z and p not in Q.  Then p is in the union and not in
    Q, so p is in the difference; and the right side is true.
    Row (False, True): p not in Z and p in Q.  The right side is false, and p is
    not in the difference because p is in Q.
    Row (False, False): p not in Z and p not in Q.  The right side is false, and
    p is not in the union, so p is not in the difference.

    This restates the checked table in set words; it is the same claim as
    `the_membership_truth_table_holds`, not a new or weaker one.  No case is
    omitted: the four rows are every assignment of the two membership bits.
    """
    expected_rows = [
        (True, True, False),
        (True, False, True),
        (False, True, False),
        (False, False, False),
    ]
    for z, q, expected in expected_rows:
        if _in_union_minus_Q(z, q) != expected:
            return False
        if _in_Z_and_not_in_Q(z, q) != expected:
            return False
    return True
