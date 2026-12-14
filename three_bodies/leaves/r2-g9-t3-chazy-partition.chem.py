from itertools import product

from chemlean import *

# Lemma r2-g9-t3-chazy-partition: B, P, O cover X, and on X "size -> infinity" is
# exactly "one body leaves a bound pair with limit speed 0".
#
# JOINS BY READING (no program here checks them; the .md lists them with proofs):
#   J-A. The three kinds are the three cases of (limsup size, liminf size) in
#        [0, inf]. The model `the_cover_is_the_case_split` checks the case split
#        over the four possible pairs of "finite or infinite"; that size is
#        continuous and these are its limits is by reading.
#   J-B. The unique close pair is constant from some time on: the half-line is
#        connected and is the union of three disjoint closed sets. Topology,
#        textbook, sorry `a_connected_half_line_has_one_close_pair`.
#   J-C. The Jacobi split of the energy, E = E_pair + h - c. Vector calculus,
#        sorry `the_jacobi_split_of_the_energy`.
#   J-D. That the unknowns here (a, E_pair, h, c) are those of the .md.
#   J-E. A solution with no collision for t >= 0 exists for all t >= 0
#        (Painleve, three bodies: only collisions are singularities).
#        Not used by any program; it is the meaning of "no collision at t >= 0".
#   J-F. That `fact_what_is_left.the_three_kinds_below_zero` (not called here, a leaf
#        folder cannot `use` it) proves the far-body steps that the .md quotes.
# Sources: fact_what_is_left.chem.py, general_theorem.chem.py (read, statements
# and docstrings). Chazy 1922, Alekseev, Marchal-Saari 1976, Saari-Xia: NOT READ,
# cited from memory, nothing here rests on them.

_J = "kg m^2 s^-2"
_E = unknown("E", _J)
_Ep = unknown("E_pair", _J)
_h = unknown("h comma outer kinetic energy", _J)
_c = unknown("c comma pull of the far body", _J)
_d = unknown("delta", _J, above=0)
_W = unknown("W equals minus E", _J, above=0)


@theorem
def the_cover_is_the_case_split():
    """B, O, P are the three cases of (limsup, liminf) of the size, and exactly one holds.

    Model: limsup and liminf are each finite ('f') or infinite ('i'), and liminf <= limsup, so the
    pair ('f','i') does not occur. B: limsup finite. O: limsup infinite, liminf finite. P: liminf
    infinite (then limsup is). Each possible pair is in exactly one kind.
    """
    ok = True
    for sup, inf in product("fi", repeat=2):
        if inf == "i" and sup == "f":
            continue
        kinds = [sup == "f", sup == "i" and inf == "f", inf == "i"]
        ok = ok and sum(kinds) == 1
    return ok


@theorem
def a_connected_half_line_has_one_close_pair():
    """J-B. Three disjoint closed sets cover [T, inf): at most one is not empty."""
    return sorry(
        "textbook: a connected space is not a union of two disjoint non-empty closed sets;"
        " apply it to one set and the union of the other two"
    )


@theorem
def the_jacobi_split_of_the_energy():
    """J-C. E = E_pair + h - c, with h >= 0 and c = G m3 (m1 / r13 + m2 / r23) >= 0."""
    return sorry(
        "vector calculus: T = (mu / 2)|r'|^2 + (nu / 2)|R'|^2 for the Jacobi vectors r and R,"
        " and U = G m1 m2 / r12 + c"
    )


@theorem
def the_pair_is_bound_once_the_far_body_is_far():
    """With E < 0 and c <= -E / 2: E_pair = E - h + c <= E / 2 < 0. The pair is bound."""
    with given(_Ep == _E - _h + _c, _h >= 0, _c >= 0, _W == -_E, _c <= _W / 2):
        return show(_Ep <= -_W / 2) and show(_Ep < 0 * _W)


@theorem
def with_limit_speed_zero_the_pair_energy_tends_to_E():
    """If h <= delta and c <= delta, then E - delta <= E_pair <= E + delta."""
    with given(_Ep == _E - _h + _c, _h >= 0, _c >= 0, _h <= _d, _c <= _d):
        return show(_Ep <= _E + _d) and show(_Ep >= _E - _d)


@theorem
def the_partition_below_zero_given_the_hand_joins():
    """The pieces of this file together. The repo's own proof of the three kinds
    (`fact_what_is_left.the_three_kinds_below_zero`, no sorry there) cannot be `use`d from a leaf
    folder; the .md reads it and lists what it takes."""
    return (
        the_cover_is_the_case_split()
        and the_pair_is_bound_once_the_far_body_is_far()
        and with_limit_speed_zero_the_pair_energy_tends_to_E()
        and a_connected_half_line_has_one_close_pair()
        and the_jacobi_split_of_the_energy()
    )
