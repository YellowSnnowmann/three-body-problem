"""Micro-obligation g0385, row SH-08 for child s1-escape-and-return-endpoint-hypotheses
(see m2-g0385.md).

The exact claim, and nothing else:

    kappa > 0, d > 0, a >= d;
    J = s^2 - 2*kappa*d + kappa*d^2/a,  J >= j
      ==>  s^2 >= kappa*d + j.

The single step, written out:

    s^2 = J + 2*kappa*d - kappa*d^2/a
        >= j + kappa*d + kappa*d*(1 - d/a)
        >= j + kappa*d,          using a >= d.

The program checks the two halves separately and then adds them: the substitution of the J-identity
into J >= j, and the nonnegativity of kappa*d*(1 - d/a) under kappa > 0, d > 0, a >= d.

Joins made by reading: none. The claim is one algebraic implication over the reals, shown by
chemlean's prover. There is no flow, no join, no cited source, no integral (A06), no trigonometry
(A15) and no wave composition. No float run is used.

The fraction kappa*d^2/a has to be defined, so `a` is declared `above=0`. That is not an extra
antecedent: a >= d and d > 0 already give a > 0, so the cases covered are exactly those of the
micro-implication. The five explicit antecedents in the `given` are exactly its hypotheses.

The `example` in the `given` is a witness for the prover's case search, not an assumption: with the
J-identity pinning J, the random case search cannot draw an exact solution, so one satisfying case
is named. It is checked against every given and the conclusion.
"""

from chemlean import *

_kappa = unknown("kappa")
_d = unknown("d")
_a = unknown("a", above=0)
_J = unknown("J")
_j = unknown("j")
_s = unknown("s")

# One case meeting every given and the conclusion: kappa = 1, d = 1, a = 2, s = 3, j = 0, so
# J = 9 - 2 + 1/2 = 15/2, and s^2 = 9 >= kappa*d + j = 1. A witness for the case search only.
_CASE = [
    _kappa == 1,
    _d == 1,
    _a == 2,
    _s == 3,
    _j == 0,
    _J == exact("15/2"),  # noqa: SIM300 (the unknown stands on the left, as in the claim)
]


@theorem
def g0385_spin_floor_from_the_J_bound():
    """kappa > 0, d > 0, a >= d, J = s^2 - 2*kappa*d + kappa*d^2/a, J >= j:
    s^2 >= kappa*d + j.

    Lower: substituting the J-identity into J >= j gives
        s^2 - 2*kappa*d + kappa*d^2/a >= j.
    Gap: kappa*d - kappa*d^2/a = kappa*d*(1 - d/a) >= 0, since kappa > 0, d > 0 and a >= d make
    d/a <= 1. Adding the two gives s^2 - kappa*d >= j, which is the conclusion.
    """
    with given(
        _kappa > 0,
        _d > 0,
        _a >= _d,
        _J == _s**2 - 2 * _kappa * _d + _kappa * _d**2 / _a,  # noqa: SIM300 (as stated)
        _J >= _j,  # noqa: SIM300 (the unknown stands on the left, as in the claim)
        example=_CASE,
    ):
        lower = show(_s**2 - 2 * _kappa * _d + _kappa * _d**2 / _a >= _j)
        gap = show(_kappa * _d - _kappa * _d**2 / _a >= 0)
        return lower and gap and show(_s**2 >= _kappa * _d + _j)
