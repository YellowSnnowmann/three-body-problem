"""Leaf m2-g2955: a maximum of three numbers is at most D if and only if each of them is.

Serves micro-obligation g2955 for WLO-08, a leaf of `what_is_left_is_open` (parent D of
`three_bodies/general_theorem.chem.py`, sorry at line 328). The claim is the defining property of
a maximum of a finite set, for the three pairwise distances r12, r13, r23 and the size diam.

Joins made by reading (no program here checks them):

- The source leaf defines `diam = max(r12, max(r13, r23))`. The program below uses exactly that
  expression with chemlean's own `max`, so the definition is not a hand join: `max` takes cases,
  and each path is one of the three numbers being the largest.
- That r12, r13, r23 are pairwise distances is not used. The claim is about three real numbers,
  and holds for every choice of them; a fortiori it holds for distances. No sign, positivity or
  triangle hypothesis is taken, so no antecedent beyond the definition of diam is added.

Nothing here is a float, a source, or a sorry. The two directions of the "if and only if" are
separate theorems, and the last theorem joins them. Every path is checked by chemlean.
"""

from chemlean import *

# Three pairwise distances and the size D, all exact numbers of the same kind (length).
_r12, _r13, _r23 = (unknown(name, "m") for name in ("r12", "r13", "r23"))
_D = unknown("D", "m")


@theorem
def the_maximum_is_at_most_D_means_each_is():
    """Forward: if diam = max(r12, max(r13, r23)) <= D then r12, r13 and r23 are each <= D.

    `max` takes cases: on every path diam is one of the three numbers and the other two are at
    most it. So each is at most diam, and diam is at most D.
    """
    diam = max(_r12, max(_r13, _r23))
    with given(diam <= _D):
        return show(_r12 <= _D) and show(_r13 <= _D) and show(_r23 <= _D)


@theorem
def each_is_at_most_D_means_the_maximum_is():
    """Backward: if r12 <= D and r13 <= D and r23 <= D then diam = max(r12, max(r13, r23)) <= D.

    On every path `max` returns one of the three numbers, and that one is at most D by what is
    given.
    """
    diam = max(_r12, max(_r13, _r23))
    with given(_r12 <= _D, _r13 <= _D, _r23 <= _D):
        return show(diam <= _D)


@theorem
def the_maximum_is_at_most_D_if_and_only_if_each_is():
    """diam <= D if and only if r12 <= D and r13 <= D and r23 <= D.

    The two implications proved above, put together: (A -> B) and (B -> A) is A iff B. This is the
    micro-obligation g2955 for WLO-08.
    """
    return the_maximum_is_at_most_D_means_each_is() and each_is_at_most_D_means_the_maximum_is()


@theorem
def the_maximum_of_the_three_is_the_largest_distance():
    """Consistency check on the definition: diam is at least each of the three, and equals one.

    Not part of the obligation; it records that `max` on this path is the largest of the three
    numbers, so the two directions above are about the quantity named in the source.
    """
    diam = max(_r12, max(_r13, _r23))
    return show(diam >= _r12) and show(diam >= _r13) and show(diam >= _r23)
