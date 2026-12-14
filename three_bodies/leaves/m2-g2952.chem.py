"""Leaf m2-g2952: neither clause of O alone pins the class O (micro-obligation g2952 for Q-M09).

Serves micro-obligation g2952 for Q-M09, a micro-row of child Q ("separate the remaining
negative-energy motions") under parent D of `three_bodies/general_theorem.chem.py`.

Model. The pair (sup, inf) records whether `limsup S` and `liminf S` are finite ('f') or infinite
('i'). Since `liminf S <= limsup S`, the pair ('f', 'i') is not feasible, so the feasible pairs
are exactly ('f', 'f'), ('i', 'f'), ('i', 'i') (row Q-M01). O is the predicate
[sup = 'i' and inf = 'f'] (the class shape named in Q-M09).

The claim, exactly the micro-obligation's conclusion over that finite domain:

    (exists p: sup(p) = 'i' and not O(p)) and (exists p: inf(p) = 'f' and not O(p)).

The one step is a finite check: the witness ('i', 'i') gives the first conjunct and the witness
('f', 'f') gives the second.

Joins made by reading (no program here checks them):

- That 'f'/'i' are the finiteness flags of `limsup S` and `liminf S`, and that `liminf <= limsup`
  excludes ('f', 'i'), is the read join J-A of `r2-g9-t3-chazy-partition` and row Q-M01 of
  `m1-extract-q.md`. The program below takes the three feasible pairs as its domain; it does not
  prove that any orbit realizes a pair, and it does not identify the flags with limits of S.

Nothing here is a float, a cited source, an A06/A15 dependency, a wave composition, or a `sorry`.
Every case of the finite domain is enumerated.
"""

from itertools import product

from chemlean import *

# The two finiteness flags: 'f' = finite, 'i' = infinite.
_FINITE = "f"
_INFINITE = "i"

# The three feasible flag pairs of Q-M01 (liminf <= limsup excludes ('f', 'i')).
_FEASIBLE = (("f", "f"), ("i", "f"), ("i", "i"))


def _is_o(pattern):
    """The class-O predicate: O = [sup = i and inf = f]."""
    return pattern[0] == _INFINITE and pattern[1] == _FINITE


@theorem
def the_three_feasible_patterns_are_exactly_the_q_m01_patterns():
    """Check the domain: the feasible pairs under liminf <= limsup are exactly the three named.

    Of the four flag pairs, only ('f', 'i') is excluded by liminf <= limsup, leaving exactly
    ('f', 'f'), ('i', 'f'), ('i', 'i').
    """
    all_pairs = set(product("fi", repeat=2))
    excluded = {p for p in all_pairs if p[0] == _FINITE and p[1] == _INFINITE}
    return show(set(_FEASIBLE) == all_pairs - excluded) and show(len(_FEASIBLE) == 3)


@theorem
def the_pattern_infinite_sup_infinite_inf_is_a_non_o_witness_for_sup_infinite():
    """Witness ('i', 'i'): feasible, sup = 'i', and not O because inf = 'i', not 'f'.

    This supplies the first conjunct: some feasible pattern has sup = 'i' and is not O.
    """
    p = ("i", "i")
    return show(p in _FEASIBLE) and show(p[0] == _INFINITE) and show(not _is_o(p))


@theorem
def the_pattern_finite_sup_finite_inf_is_a_non_o_witness_for_inf_finite():
    """Witness ('f', 'f'): feasible, inf = 'f', and not O because sup = 'f', not 'i'.

    This supplies the second conjunct: some feasible pattern has inf = 'f' and is not O.
    """
    p = ("f", "f")
    return show(p in _FEASIBLE) and show(p[1] == _FINITE) and show(not _is_o(p))


@theorem
def exists_a_feasible_pattern_with_infinite_sup_that_is_not_o():
    """The first conjunct of Q-M09, by the finite check over the three feasible patterns.

    The witness ('i', 'i') is in the domain and is not O, so the existential holds.
    """
    return show(any(p[0] == _INFINITE and not _is_o(p) for p in _FEASIBLE))


@theorem
def exists_a_feasible_pattern_with_finite_inf_that_is_not_o():
    """The second conjunct of Q-M09, by the finite check over the three feasible patterns.

    The witness ('f', 'f') is in the domain and is not O, so the existential holds.
    """
    return show(any(p[1] == _FINITE and not _is_o(p) for p in _FEASIBLE))


@theorem
def every_feasible_pattern_records_its_flags_and_its_o_value():
    """Finite total table: every feasible pattern, its two flags, and whether it is O.

    O holds only at ('i', 'f'); the other two feasible patterns are not O. No case is dropped.
    """
    table = [(p, p[0], p[1], _is_o(p)) for p in _FEASIBLE]
    expected = [
        (("f", "f"), "f", "f", False),
        (("i", "f"), "i", "f", True),
        (("i", "i"), "i", "i", False),
    ]
    return show(table == expected)


@theorem
def neither_sup_infinite_nor_inf_finite_alone_is_the_class_o():
    """Q-M09: (exists p: sup = i and not O) and (exists p: inf = f and not O).

    The two conjuncts are proved above, each by an explicit feasible witness: ('i', 'i') for the
    first and ('f', 'f') for the second. This is the micro-obligation g2952.
    """
    return (
        exists_a_feasible_pattern_with_infinite_sup_that_is_not_o()
        and exists_a_feasible_pattern_with_finite_inf_that_is_not_o()
    )
