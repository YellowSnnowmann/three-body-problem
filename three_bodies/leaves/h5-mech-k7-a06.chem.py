"""Witnesses that K7-A06 (FTC part 2 and additivity) is outside chemlean's language.

The obligation this leaf was asked to prove is exactly:

  for F in C^1([a, b]), scalar or vector-valued componentwise,
    (FTC-2)   int_a^b F'(t) dt = F(b) - F(a);
  and, for a < b < c and an integrable g,
    (add)     int_a^b g + int_b^c g = int_a^c g.

This program does NOT prove that obligation, and it does not weaken it.  It shows, with exact
checks, that the running prover cannot state it: there is no term former for an integral, no
function type for F or F', no step or rule that concludes an integral, and `change` is the
polynomial chain rule along declared rates, never an inverse of differentiation.  The one `sorry`
below names the whole obligation.  The markdown beside this file names the precise missing
certificate and leaves the obligation open.

Theorems named `assuming_..._is_vacuous` are deliberately vacuous: they show that the only
encoding available in the exact fragment is to take the integral as an independent unknown and
*assume* the equality.  They prove nothing about integrals, and are labelled as such.

The one `sorry` names the whole obligation, so a parent's `--sorries` sees that K7-A06 is open.
The library module `lib/foundations/calculus.chem.py` does define `integral` and `derivative`;
the program checks what they are -- a truncated `Series` and a quadrature carrying an error
bound, compared with `agrees`, which is weaker than equality.  Neither can carry a fact about an
arbitrary C^1 function, so neither reaches the obligation.

No float and no measurement is used.  Every number is an exact rational, and the library's error
bounds are rationals too.
"""

import chemlean
from chemlean import *
from chemlean.certificates import _MOTIONS, _STEPS, _read_atoms
from chemlean.library import use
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
# Names a derivative of an arbitrary function would have to carry.
DERIVATIVE_NAMES = ("derivative", "differentiate", "d", "D")
# Names a function, set or proof type would have to carry, so that F and F' could be arguments.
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


# ---- 0. the open obligation, named as a sorry ----


@theorem
def ftc_two_and_additivity_are_the_open_obligation():
    """For C^1 F, int_a^b F'(t) dt = F(b) - F(a); and int_a^b g + int_b^c g = int_a^c g.

    The first is FTC part 2, scalar or vector-valued componentwise; the second is finite
    additivity for a < b < c.  The statement needs a function F, its derivative F', a
    regularity hypothesis C^1([a,b]), and a term former int_a^b.  chemlean has none of these:
    no integral term former, no function or C^1 type, and no integration step or rule.  So the
    obligation cannot be written, let alone proved, and this is the named `sorry`.  It stands
    for the whole obligation, not a case or a reduction.  K7-A05 is the same certificate family.
    """
    return sorry(
        "FTC part 2: int_a^b F'(t) dt = F(b) - F(a) for C^1 F, componentwise for vectors, "
        "plus finite additivity int_a^b g + int_b^c g = int_a^c g for a < b < c; chemlean "
        "has no integral term former, no function or C^1 type and no integration step, so the "
        "statement cannot be written, let alone proved"
    )


# ---- 1. no integral term former, and no derivative of an arbitrary function ----


@theorem
def the_vocabulary_has_no_integral_or_arbitrary_derivative():
    """No name in `chemlean.__all__` (the checker's surface) denotes an integral or derivative.

    `int_a^b F'` has no spelling here: the two names it needs are absent from the checker's
    surface.  The library module checked in section 2 does define `integral` and `derivative`,
    but they are not names the certificate checker can read, as that section shows.
    """
    surface = set(chemlean.__all__)
    return all(name not in surface for name in INTEGRAL_NAMES) and all(
        name not in surface for name in DERIVATIVE_NAMES
    )


@theorem
def an_integral_term_is_a_name_error_not_a_formula():
    """Calling an integral is a NameError; it never builds a term the checker can read."""
    return _error_name(lambda: integral(x, 0, 1)) == "NameError"


@theorem
def the_atom_reader_refuses_an_integral_atom():
    """The atom reader accepts only unknown, root and inverse; an integral atom is refused.

    This is the route a term former would have to take: an integral would be a new atom kind.
    `_read_atoms` refuses it with "nothing is known of atoms of the kind integral".
    """
    said = _message(lambda: _read_atoms([{"integral": []}]))
    return "nothing is known of atoms of the kind integral" in said


@theorem
def the_step_and_motion_sets_are_closed_and_contain_no_integration():
    """The twelve steps and five motions are exactly the documented ones; none integrates.

    There is no `ftc`, no `integral`, no `additive` step or motion.  The sets are closed, so a
    conclusion about an integral has no step to derive it.
    """
    steps = set(_STEPS)
    motions = tuple(_MOTIONS)
    named = steps | set(motions)
    return (
        steps == DOCUMENTED_STEPS
        and motions == DOCUMENTED_MOTIONS
        and not any("integr" in name.lower() or "ftc" in name.lower() for name in named)
    )


# ---- 2. the library calculus is a Series and a bounded quadrature, not an exact FTC ----

# `lib/foundations/calculus.chem.py`, reached through `use`; checked as a program in its own right.
library = use("calculus")


@theorem
def the_library_derivative_acts_on_a_truncated_series():
    """The library `derivative` consumes and returns a `Series`, not an arbitrary function.

    `variables` fixes a point and a truncation order; `derivative` shifts powers of that series.
    It needs the function's Taylor coefficients at a point, which is exactly what an arbitrary
    C^1 function does not supply.  So it cannot differentiate `F` in `F in C^1([a,b])`.
    """
    (t,) = library.variables(exact(2), order=4)
    d = library.derivative(t**3, 0)
    return (
        isinstance(d, library.Series) and d.value == 12 and d.terms.get((2,)) == 3 and d.order == 3
    )


@theorem
def the_library_integral_is_a_bounded_quadrature():
    """The library `integral` returns a `Quantity` with a nonzero error bound, not an identity.

    `integral(f, start, end)` sums each piece from a Taylor series at its centre and adds a
    remainder times an unknown sign.  The result is an error ball; `agrees(area, log(2))` only
    says no difference was found.  That is a bound on a smooth Python callable, not the exact
    `int_a^b F' = F(b) - F(a)` for an arbitrary C^1 `F`.
    """
    area = library.integral(lambda t: 1 / t, exact(1), exact(2))
    return isinstance(area, Quantity) and area.error != 0 and agrees(area, log(2))


@theorem
def the_library_fundamental_theorem_is_agreement_within_error():
    """The library `fundamental_theorem` returns an `agrees` check, which is not equality.

    It forms `int_a^b f'` numerically from the series and asks whether it could equal
    `f(b) - f(a)` within the combined error.  `agrees` says only that no difference was found,
    so this is a bounded check for a smooth Python callable -- never an exact FTC-2.
    """
    return library.fundamental_theorem(lambda t: t**7, exact(-1), exact(2))


@theorem
def agrees_permits_an_inexact_value():
    """`agrees` is weaker than `==`: an inexact quantity with error 1/100 agrees with 1.

    This is the relation the library's FTC check uses.  Passing it does not make the two sides
    equal; it says their error balls overlap.  An identity claim cannot rest on it.
    """
    loose = Quantity.bounded(exact(1), (0,) * 7, exact("1/100"))
    return loose.error != 0 and agrees(loose, exact(1))


# ---- 3. `change` differentiates a formula; it does not integrate ----


@theorem
def change_is_the_chain_rule_along_declared_rates():
    """`change` returns a derivative of a polynomial along declared rates, exactly.

    `change(x**2, [(x, v)]) == 2 x v` and `change(x, [(x, v)]) == v`.  This is a forward
    derivative with the rates supplied by hand; it is never an inverse of differentiation, so it
    cannot produce `int_a^b F'` from `F'`.
    """
    return (
        change(x**2, [(x, v)]) == 2 * x * v
        and change(x, [(x, v)]) == v
        and isinstance(change(x, [(x, v)]), Unknown)
    )


@theorem
def a_C1_function_and_its_endpoints_are_not_values_of_the_language():
    """An atom is one real number, not a function: `Unknown.as_quantity` gives no value.

    So `F in C^1([a, b])` is not a statement the language can hold, and `F'` is not a term.
    Without the function, FTC-2's two sides cannot even be written.
    """
    F = unknown("F")
    return Unknown.as_quantity(F) is None and type(F).__name__ == "Unknown"


@theorem
def no_function_or_proof_type_is_named():
    """No name in `chemlean.__all__` is a function, set or proof type."""
    surface = set(chemlean.__all__)
    return all(name not in surface for name in FUNCTION_NAMES)


# ---- 4. the only exact encodings are vacuous assumptions ----


@theorem
def assuming_ftc_two_is_vacuous():
    """The only encoding of `int_a^b F' = F(b) - F(a)` takes the integral as an unknown Int.

    It then has to *give* `Fb - Fa == Int`, and `show(Fb - Fa == Int)` merely returns that
    hypothesis.  This is not a proof of FTC-2: the hypothesis is the obligation itself.
    """
    Int, Fb, Fa = (unknown(name) for name in ("Int", "Fb", "Fa"))
    with given(Fb - Fa == Int):
        return show(Fb - Fa == Int)


@theorem
def assuming_additivity_is_vacuous():
    """The only encoding of `int_a^b + int_b^c = int_a^c` takes the three integrals as unknowns.

    It gives `Iac == Iab + Ibc`, and `show(Iab + Ibc == Iac)` returns that hypothesis.  Again
    the hypothesis is the obligation; nothing about integration is proved.
    """
    Iab, Ibc, Iac = (unknown(name) for name in ("Iab", "Ibc", "Iac"))
    with given(Iac == Iab + Ibc):
        return show(Iab + Ibc == Iac)


@theorem
def the_two_equalities_are_not_identities_of_independent_reals():
    """Neither equality is algebra: independent reals violate both.

    Take I = 0, Fb = 1, Fa = 0: then I != Fb - Fa.  Take Iab = 0, Ibc = 0, Iac = 1: then
    Iab + Ibc != Iac.  So the equalities cannot be derived from the ring laws alone; the
    integral content is exactly what is missing.
    """
    return exact(0) != exact(1) - exact(0) and exact(0) + exact(0) != exact(1)


# Prints:
#
#     h5-mech-k7-a06: FTC-2 and additivity are outside the prover (obligation left open)
#
@main
def main():
    print("h5-mech-k7-a06: FTC-2 and additivity are outside the prover (obligation left open)")
