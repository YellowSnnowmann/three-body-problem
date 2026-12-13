"""Witnesses that K7-I13 (change of variables and periodicity) is outside chemlean.

The obligation this leaf was asked to prove is exactly:

  (CV)  if theta is C^1 and strictly increasing and s is continuous, then
          int_0^t phi(s) ds
            = int_{theta(0)}^{theta(t)} phi(s) * (ds/dtheta) dtheta;
  (P)   if k >= 0 is 2 pi-periodic, then the integral of k over an arc of length at most
          2 pi is at most int_0^{2 pi} k.

This program does NOT prove that obligation, and it does not weaken it.  It shows, with exact
checks and no `sorry`, that the running prover cannot state it: there is no term former for a
definite integral, no function type carrying theta, its inverse s, its derivative ds/dtheta
or a periodic k, no substitution step, and no rule comparing an arc integral with a full-period
one.  `change` is the forward chain rule along declared rates; it never inverts a derivative.
The only monotone-sounding names, `kept`, `rising` and `reasons`, search a declared polynomial
rate system; they take rate pairs, not functions, so they cannot hold a C^1 clock, its inverse,
or a periodic integrand either.  The markdown beside this file states the exact mathematics,
names the precise missing certificate, and leaves the obligation open.

Theorems named `assuming_..._is_vacuous` are deliberately vacuous: they show that the only
encoding in the exact fragment takes the two sides as independent unknowns and *assumes* the
relation.  They prove nothing and are labelled as such.

No float and no measurement is used.  Every number is an exact rational.
"""

import chemlean
from chemlean import *
from chemlean.certificates import _MOTIONS, _STEPS, _read_atoms
from chemlean.prover import Unknown

x, v = unknown("x"), unknown("v")

# The documented step and motion sets of chemlean/docs/specs/certificates.md at the pinned
# checkout (commit 4146822).
DOCUMENTED_STEPS = {
    "given",
    "moving",
    "above",
    "exists",
    "sum",
    "absurd",
    "equal",
    "nonzero",
    "factors",
    "square",
    "use",
    "kept",
}
DOCUMENTED_MOTIONS = ("lasts", "happens", "settles", "joined", "reaches")

# Names a term former or a rule for the definite integral would have to carry.
INTEGRAL_NAMES = (
    "integral",
    "Integral",
    "integrate",
    "antiderivative",
    "primitive",
    "quadrature",
    "integral_between",
)
# Names a change of variables / substitution would have to carry.
SUBSTITUTION_NAMES = (
    "substitute",
    "substitution",
    "change_of_variables",
    "change_of_variable",
    "reparametrise",
    "reparametrize",
)
# Names a periodic or monotone function, interval length, or full-period integral would carry.
PERIODIC_NAMES = (
    "periodic",
    "Periodic",
    "period",
    "arc",
    "monotone",
    "monotonic",
    "increasing",
    "strictly_increasing",
)
# Names a function, set, interval or proof type would have to carry, so that theta, s, k and
# their derivatives could be arguments.
FUNCTION_NAMES = ("Function", "Map", "forall", "forall_", "proves", "provable", "proof")


def _message(call):
    """The message of the error a call raises, or an empty string if it raises none."""
    try:
        call()
    except Exception as error:
        return str(error)
    return ""


def _error_name(call):
    """The type name of the error a call raises, or an empty string if it raises none."""
    try:
        call()
    except Exception as error:
        return type(error).__name__
    return ""


# ---- 1. no integral, substitution or periodicity construct in the surface ----


@theorem
def the_vocabulary_has_no_integral_substitution_or_periodic_name():
    """No name in `chemlean.__all__` denotes an integral, a substitution, or periodicity.

    `int_0^t phi(s) ds` and `int_{theta(0)}^{theta(t)} phi(s) (ds/dtheta) dtheta` have no
    spelling: neither the integral nor the substitution it uses is named.
    """
    surface = set(chemlean.__all__)
    return (
        all(name not in surface for name in INTEGRAL_NAMES)
        and all(name not in surface for name in SUBSTITUTION_NAMES)
        and all(name not in surface for name in PERIODIC_NAMES)
    )


@theorem
def an_integral_term_is_a_name_error_not_a_formula():
    """Calling an integral is a NameError; it never builds a term the checker can read."""
    return _error_name(lambda: integral(x, 0, 1)) == "NameError"


@theorem
def the_atom_reader_refuses_integral_function_periodic_and_monotone_atoms():
    """The atom reader accepts only unknown, root and inverse; every new kind is refused.

    An integral, a C^1 function with its derivative, a periodic function and a strictly
    increasing clock would each have to be a new atom kind.  `_read_atoms` refuses all of them
    with "nothing is known of atoms of the kind <kind>".
    """
    kinds = ("integral", "function", "periodic", "increasing", "monotone", "interval")
    said = [_message(lambda kind=kind: _read_atoms([{kind: []}])) for kind in kinds]
    return all(
        f"nothing is known of atoms of the kind {kind}" in message
        for kind, message in zip(kinds, said, strict=True)
    )


@theorem
def the_step_and_motion_sets_are_closed_and_contain_no_substitution_or_periodicity():
    """The twelve steps and five motions are exactly the documented ones; none substitutes.

    There is no `substitute`, `reparametrise` or `full_period` step or motion.  The sets are
    closed, so a conclusion about a changed variable or an arc integral has no step to derive
    it.
    """
    steps = set(_STEPS)
    motions = tuple(_MOTIONS)
    named = steps | set(motions)
    forbidden = ("integr", "ftc", "substitut", "period", "monoton", "increas", "change")
    return (
        steps == DOCUMENTED_STEPS
        and motions == DOCUMENTED_MOTIONS
        and not any(part in name.lower() for name in named for part in forbidden)
    )


# ---- 2. `change` differentiates forward along declared rates; it does not substitute ----


@theorem
def change_is_the_forward_chain_rule_and_needs_declared_rates():
    """`change` returns a forward derivative along rates supplied by hand, exactly.

    `change(x**2, [(x, v)]) == 2 x v`.  It has no inverse: it cannot read `ds/dtheta` off a
    change of variable, and without a declared rate it refuses outright.  So it cannot turn
    `int phi(s) ds` into `int phi(s(theta)) (ds/dtheta) dtheta`.
    """
    return (
        change(x**2, [(x, v)]) == 2 * x * v
        and change(x, [(x, v)]) == v
        and isinstance(change(x, [(x, v)]), Unknown)
        and _error_name(lambda: change(x)) == "TypeError"
    )


@theorem
def a_C1_function_its_inverse_and_its_derivative_are_not_values_of_the_language():
    """An atom is one real number, not a function: `Unknown.as_quantity` gives no value.

    So `theta in C^1`, its inverse `s`, the rate `ds/dtheta` and a periodic `k` are not terms
    the language can hold; the two sides of (CV) and (P) cannot even be written.
    """
    F = unknown("F")
    return Unknown.as_quantity(F) is None and type(F).__name__ == "Unknown"


@theorem
def no_function_or_proof_type_is_named():
    """No name in `chemlean.__all__` is a function, set or proof type."""
    surface = set(chemlean.__all__)
    return all(name not in surface for name in FUNCTION_NAMES)


@theorem
def the_monotone_search_helpers_are_rate_searches_not_function_constructs():
    """The only monotone-sounding names are searches over a declared polynomial rate system.

    `kept`, `rising` and `reasons` are the surface names that speak of quantities that are
    conserved, only rise, or explain why something lasts. Each takes a list of rate pairs
    `[(x, v), ...]`, searches sums of products of `x, v, ...` whose rate is zero or of known
    sign, and returns `Unknown` formulas or `Claim`s that must still be shown. None takes a
    function, an inverse or an integrand. `rising` refuses anything but a rate list, asking to
    "say how each unknown changes as pairs", so a strictly increasing clock and a substitution
    are not expressible through these helpers.
    """
    surface = set(chemlean.__all__)
    found = rising([(x, v)])
    return (
        all(name in surface for name in ("kept", "rising", "reasons"))
        and isinstance(found, list)
        and all(isinstance(one, Unknown) for one in found)
        and _error_name(lambda: rising(None)) == "ChemError"
        and "pairs" in _message(lambda: rising(None))
        and _error_name(lambda: reasons([(x, v)], always=[], start=[])) == "ChemError"
    )


# ---- 3. a wave of a symbolic angle is refused; periodicity has no exact carrier ----


@theorem
def a_wave_of_a_symbolic_angle_is_refused():
    """`sin` and `cos` take a number, not an unknown; `sin(pi)` is an inexact error ball.

    The periodic majorant `k(theta)` and the turn integrals `int_0^{2 pi} k` are functions of a
    symbolic angle.  chemlean refuses `sin(unknown)` and gives only a bounded Quantity for
    `sin(pi)`, so even a concrete periodic integrand cannot be formed exactly.
    """
    return (
        _error_name(lambda: sin(x)) == "ChemError"
        and _error_name(lambda: cos(x)) == "ChemError"
        and type(sin(pi)).__name__ == "Quantity"
    )


# ---- 4. the only exact encodings are vacuous assumptions ----


@theorem
def assuming_the_change_of_variables_identity_is_vacuous():
    """The only encoding of (CV) takes both integrals as unknowns I_time and I_angle.

    It then has to *give* `I_time == I_angle`, and `show(I_time == I_angle)` merely returns
    that hypothesis.  This is not a proof of (CV): the hypothesis is the obligation itself.
    """
    I_time, I_angle = (unknown(name) for name in ("I_time", "I_angle"))
    with given(I_time == I_angle):
        return show(I_time == I_angle)


@theorem
def assuming_the_periodic_arc_bound_is_vacuous():
    """The only encoding of (P) takes I_arc and I_full as unknowns and gives `I_arc <= I_full`.

    `show(I_arc <= I_full)` returns that hypothesis.  Again the hypothesis is the obligation;
    nothing about periodicity or nonnegativity is used, because neither can be stated.
    """
    I_arc, I_full = (unknown(name) for name in ("I_arc", "I_full"))
    with given(I_arc <= I_full):
        return show(I_arc <= I_full)


@theorem
def the_two_relations_are_not_identities_of_independent_reals():
    """Neither (CV) nor (P) is algebra: independent reals violate both.

    Take I_time = 1, I_angle = 0: then I_time != I_angle.  Take I_arc = 1, I_full = 0: then
    I_arc <= I_full is false.  So neither relation follows from the ring laws alone; the
    analytic content (substitution, nonnegativity, periodicity) is exactly what is missing.
    """
    return exact(1) != exact(0) and not (exact(1) <= exact(0))


# Prints:
#
#     h5-mech-k7-i13: change of variables and periodicity are outside the prover (left open)
#
@main
def main():
    print("h5-mech-k7-i13: change of variables and periodicity are outside the prover (left open)")
