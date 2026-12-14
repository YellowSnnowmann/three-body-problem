"""Micro-obligation g0592, row Q-M05 for the child Q under parent D (see m2-g0592.md).

The exact claim, and nothing else:

    E_pair = E - h + c,  h >= 0,  c >= 0,  h <= delta,  c <= delta,  delta >= 0
      ==>  E - delta <= E_pair <= E + delta.

The single step is substitution and the order axioms over the reals:

    E_pair = E - h + c <= E + c <= E + delta,
    E_pair = E - h + c >= E - h >= E - delta.

Joins made by reading: none. The claim is one linear implication over the reals, shown directly by
chemlean's prover. There is no flow, no join, no cited source, no integral (A06), no trigonometry
(A15) and no wave composition. No float run is used. The desired conclusion is not placed among
the givens: the only antecedents are the six listed above, exactly as the micro-implication states
them. The bound `delta >= 0` is carried because it is one of those antecedents; the two
inequalities do not use it (see the note in the companion file).
"""

from chemlean import *

_E = unknown("E")
_h = unknown("h")
_c = unknown("c")
_delta = unknown("delta")
_E_pair = unknown("E_pair")


@theorem
def g0592_pair_energy_lies_within_delta_of_E():
    """E_pair = E - h + c, h >= 0, c >= 0, h <= delta, c <= delta, delta >= 0:
    E - delta <= E_pair <= E + delta.

    Upper bound: E_pair = E - h + c <= E + c <= E + delta, since -h <= 0 and c <= delta.
    Lower bound: E_pair = E - h + c >= E - h >= E - delta, since c >= 0 and h <= delta.
    """
    with given(
        _E_pair == _E - _h + _c,
        _h >= 0,
        _c >= 0,
        _h <= _delta,
        _c <= _delta,
        _delta >= 0,
    ):
        return show(_E - _delta <= _E_pair) and show(_E_pair <= _E + _delta)
