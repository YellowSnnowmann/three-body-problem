"""Witnesses that the K7-I13 change-of-variables / periodicity obligation is outside chemlean.

The exact obligation this leaf was asked to prove, as ledger row K7-I13 abstracts it, is the pair:

  (CV)  for a strictly increasing angle clock theta on [0, t] (with theta' > 0, so the inverse
        rate exists) and the elapsed-time integrand phi = 1,
            int_0^t ds = int_{theta(0)}^{theta(t)} (ds/dtheta) dtheta;
  (P)   for the non-negative 2 pi-periodic majorant U of the angle alone, with
        dt/dtheta <= U(theta) on the arc W = image[0, t_m] of length at most 2 pi,
            int_W (dt/dtheta) dtheta <= int_0^{2 pi} U(theta) dtheta.

The displayed bound <= int_0^{2 pi} U is implied by the pointwise majorant (which is sufficient,
not necessary); without any majorant the inequality is false in general, so this program records
both the substitution identity and the majorant/periodicity bound, and assumes neither silently.
The source's literal equations (13)-(14) carry the extra factor 1/0.962832; this program states
the ledger's abstract form, with U itself the majorant.

This program does NOT prove that obligation, and it does not weaken it.  It shows, with exact
checks and no `sorry`, that the running prover cannot even state it: there is no term former for a
definite integral, no function type carrying theta, its inverse s, the rate ds/dtheta, or a
periodic U, no substitution step, and no rule comparing an arc integral with a full-period one.
`change` is the forward chain rule along declared rates; it never inverts a derivative.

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

# The documented step and motion sets of chemlean at the pinned checkout (commit 4146822).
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

# Names a definite-integral term former or rule would have to carry.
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
# Names a periodic or monotone function, an arc, or its length would carry.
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
# Names a function, set, interval or proof type would have to carry, so that theta, s and U could
# be arguments.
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

    `int_W (dt/dtheta) dtheta` and `int_0^{2 pi} U(theta) dtheta`, and the change of variables
    that equates the time and angle forms, have no spelling: neither the integral nor the
    substitution nor a periodic object is named.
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

    A definite integral, a C^1 clock with its inverse rate, a periodic majorant U and an arc of
    length at most 2 pi would each have to be a new atom kind.  `_read_atoms` refuses all of them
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

    There is no `substitute`, `reparametrise`, `ftc` or `full_period` step or motion.  The sets are
    closed, so a conclusion about a changed variable or an arc integral has no step to derive it.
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

    `change(x**2, [(x, v)]) == 2 x v`.  It has no inverse: it cannot read ds/dtheta off a change
    of variable, and without a declared rate it refuses outright.  So it cannot turn
    `int_0^t ds` into `int (ds/dtheta) dtheta`.
    """
    return (
        change(x**2, [(x, v)]) == 2 * x * v
        and change(x, [(x, v)]) == v
        and isinstance(change(x, [(x, v)]), Unknown)
        and _error_name(lambda: change(x)) == "TypeError"
    )


@theorem
def a_clock_its_inverse_and_its_rate_are_not_values_of_the_language():
    """An atom is one real number, not a function: `Unknown.as_quantity` gives no value.

    So `theta in C^1`, its inverse s, the rate ds/dtheta and a periodic U are not terms the
    language can hold; the two sides of (CV) and (P) cannot even be written.
    """
    F = unknown("F")
    return Unknown.as_quantity(F) is None and type(F).__name__ == "Unknown"


@theorem
def no_function_or_proof_type_is_named():
    """No name in `chemlean.__all__` is a function, set or proof type."""
    surface = set(chemlean.__all__)
    return all(name not in surface for name in FUNCTION_NAMES)


# ---- 3. a wave of a symbolic angle is refused; periodicity has no exact carrier ----


@theorem
def a_wave_of_a_symbolic_angle_is_refused():
    """`sin` and `cos` take a number, not an unknown; `sin(pi)` is an inexact error ball.

    The periodic majorant U(theta) is a function of a symbolic angle.  chemlean refuses
    `sin(unknown)` and `cos(unknown)`, and gives only a bounded Quantity for `sin(pi)`, so even a
    concrete periodic integrand cannot be formed exactly.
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

    It then has to *give* `I_time == I_angle`, and `show(I_time == I_angle)` merely returns that
    hypothesis.  This is not a proof of (CV): the hypothesis is the obligation itself.
    """
    I_time, I_angle = (unknown(name) for name in ("I_time", "I_angle"))
    with given(I_time == I_angle):
        return show(I_time == I_angle)


@theorem
def assuming_the_periodic_arc_bound_is_vacuous():
    """The only encoding of (P) takes I_arc and I_full as unknowns and gives `I_arc <= I_full`.

    `show(I_arc <= I_full)` returns that hypothesis.  Again the hypothesis is the obligation;
    nothing about the pointwise majorant, nonnegativity or periodicity is used, because none can
    be stated.
    """
    I_arc, I_full = (unknown(name) for name in ("I_arc", "I_full"))
    with given(I_arc <= I_full):
        return show(I_arc <= I_full)


@theorem
def the_two_relations_are_not_identities_of_independent_reals():
    """Neither (CV) nor (P) is algebra: independent reals violate both.

    Take I_time = 1, I_angle = 0: then I_time != I_angle.  Take I_arc = 1, I_full = 0: then
    I_arc <= I_full is false.  So neither relation follows from the ring laws alone; the analytic
    content (substitution, the majorant, nonnegativity, periodicity) is exactly what is missing.
    """
    return exact(1) != exact(0) and not (exact(1) <= exact(0))


# Prints:
#
#     h5-mech-k3-k7-i13: change of variables and periodicity are outside the prover (left open)
#
@main
def main():
    print(
        "h5-mech-k3-k7-i13: change of variables and periodicity are outside the prover (left open)"
    )
