"""Leaf m1-f-f2-01: a test with room is said by bounds that are tight enough.

This is the micro-obligation F2-01 from the extraction ledger
`three_bodies/leaves/m1-extract-f.md` (section F2): the order step that turns a
true margin with room into a positive bound. It is the only obligation this file
proves.

Hypotheses (exactly the micro-implication antecedents):
    value >= room
    room > 0
    bound >= value - error
    error < room

Conclusion:
    bound > 0

Single step supplied: bound >= value - error > room - room = 0.
The middle inequality uses error < room and value >= room; no other fact is
needed.

JOINS BY READING (no program here checks them): none. The `show` below is the
prover's own ordered-field step on the quantities. The same order step is stated
as `a_test_that_holds_with_room_is_said_by_bounds_that_are_tight_enough` in
`three_bodies/the_loner_is_found.chem.py`; that statement was read, not its
proof, and nothing is imported from that file.
Sources: the ledger row F2-01 and the named theorem of
`the_loner_is_found.chem.py`, read. No paper is used, and no float is used.
"""

from chemlean import *

value = unknown("value", "m/s")
bound = unknown("bound", "m/s")
room = unknown("room", "m/s")
error = unknown("error", "m/s")


@theorem
def a_test_that_holds_with_room_is_said_by_bounds_that_are_tight_enough():
    """Given value >= room > 0, bound >= value - error and error < room: bound > 0.

    The step is bound >= value - error > room - room = 0, where the strict middle
    inequality is value - error > value - room >= room - room = 0.
    """
    with given(value >= room, room > 0, bound >= value - error, error < room):
        return show(bound > 0)
