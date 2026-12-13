"""K7-I18: int_0^{2 pi} |sin(2 tau - a)| d tau = 4 for every real a -- the tool boundary.

This is ledger row K7-I18 of K7-MICRO-LEDGER.md, the turn integral J3 of
h4-k7-clock-binet-timing.md, whose old name is `sorry_turn_integral_abs_cos`.  The exact
obligation is: for every real a,

    int_0^{2 pi} |sin(2 tau - a)| d tau = 4.

chemlean cannot state it, so this program cannot prove it.  The proof fragment has atoms of
exactly three kinds -- unknown, root, inverse -- and formulas that are exact polynomials in
them.  There is no term former for a definite integral and no bound integration variable, so
the statement itself has no formula.  Two further refusals live on the statements side:

  * `sin` and `cos` of a variable are refused ("not an exact number or quantity"), so even
    inside a hypothetical integral the integrand `|sin(2 tau - a)|` cannot be built from a
    bound variable tau;
  * a wave of a number carries an error, so a wave comparison never settles to an exact
    equality, and `turn` is exact only at a rational share of a whole turn.

The `sorry` below is the whole obligation, not a reduction and not a special case.  What the
program does check is the boundary that makes the `sorry` unavoidable: no surface name denotes
an integral, the certificate reader refuses an integral atom, the step and motion grammars are
exactly the documented ones and none is an integral rule, a wave refuses a variable, and
`change` is the chain rule along declared rates, so declaring F' = |sin(2 tau - a)| would
assume the conclusion.

Every number here is exact.  No float, no new rule, no claim bent.
"""

import chemlean
from chemlean import *
from chemlean.certificates import _MOTIONS, _STEPS, _read_atoms
from chemlean.prover import Unknown

INTEGRAL_NAMES = ("integral", "integrate", "antiderivative", "quadrature", "primitive")
TRIG_NAMES = ("sin", "cos", "pi", "phase", "turn")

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


def _ball(*values):
    """Whether any of these values carries an error bound (so it is inexact)."""
    return any(getattr(value, "ball", None) is not None for value in values)


# --------------------------------------------------------- the open obligation


@theorem
def sorry_turn_integral_abs_cos():
    """For every real a, int_0^{2 pi} |sin(2 tau - a)| d tau = 4.

    The statement needs a definite-integral term former with a bound variable tau, an exact
    wave of a variable (for the integrand), and a substitution/periodicity certificate for
    u = 2 tau - a.  chemlean has none of these, so the row stays open and this is the named
    `sorry`.
    """
    return sorry(
        "K7-I18: int_0^{2 pi} abs(sin(2 tau - a)) d tau = 4 for every real a; chemlean has "
        "no integral term former, no bound integration variable, no exact wave of a variable, "
        "and no substitution or periodicity rule, so the statement cannot be written, let "
        "alone proved"
    )


# ------------------------------------------------ boundary: no integral at all


@theorem
def the_vocabulary_has_no_integral_name():
    """No name in `chemlean.__all__` denotes an integral."""
    surface = set(chemlean.__all__)
    return all(name not in surface for name in INTEGRAL_NAMES)


@theorem
def integral_is_an_undefined_name():
    """`integral` is not a name: calling it raises a NameError, not a value."""
    return _error_name(lambda: integral(0, 1)) == "NameError"


@theorem
def the_atom_reader_refuses_an_integral_atom():
    """`_read_atoms` reads unknown and root atoms and refuses an integral atom.

    The example kind `integral` stands for the term former the language does not have: it is
    refused with "nothing is known of atoms of the kind integral".
    """
    read = _read_atoms([{"name": "a"}, {"name": "b", "above": "0"}, {"root": [["1", []]]}])
    kinds = [atom.kind for atom in read]
    refused = _message(lambda: _read_atoms([{"integral": []}]))
    return kinds == ["unknown", "unknown", "root"] and (
        "nothing is known of atoms of the kind integral" in refused
    )


@theorem
def no_step_is_an_integral_rule():
    """The certificate step and motion grammars are exactly the documented ones.

    Twelve steps and five motions; none forms, evaluates, substitutes in, or shifts the
    period of an integral.  So the definite-integral certificate of the markdown is a rule
    that would have to be added, not one that is present.
    """
    return set(_STEPS) == DOCUMENTED_STEPS and tuple(_MOTIONS) == DOCUMENTED_MOTIONS


# ------------------------------------ boundary: no exact wave of a variable


@theorem
def a_wave_refuses_a_variable():
    """`sin` and `cos` of an unknown are refused before a term is built.

    This is the second, independent boundary.  Even with a definite-integral term former, the
    integrand `|sin(2 tau - a)|` needs the wave of a bound variable tau, and `functions.py`
    `_plain` refuses it: it is "not an exact number or quantity".
    """
    u = unknown("u")
    words = {"sin": sin, "cos": cos}
    return all(
        "not an exact number or quantity" in _message(lambda f=f: f(u)) for f in words.values()
    )


@theorem
def a_wave_of_a_number_is_inexact():
    """`sin`, `cos` and `pi` of a number carry an error bound; an exact number does not."""
    return _ball(sin(exact(1)), cos(exact(1)), chemlean.pi) and not _ball(exact(1))


@theorem
def a_wave_equality_is_an_error_not_a_theorem():
    """`sin(1) == sin(1)` is an error: two inexact numbers do not settle to equality.

    So no exact identity about a wave can be proved at a symbolic angle; the equality of the
    obligation is beyond the numeric fragment as well.
    """
    return "bounds overlap" in _message(lambda: sin(exact(1)) == sin(exact(1)))


@theorem
def a_variable_is_one_number_not_a_function():
    """An atom is a single real number (`as_quantity` gives no value), not an integrand.

    In the core formula fragment there is no function or solution type, so a bound integration
    variable and its integrand are not formulas, and there is nothing to substitute into or
    integrate over.  The calculus library in `src/lib/foundations/calculus.chem.py` does have
    a `Series` type, but a series is a truncated expansion around a numeric centre, not an
    exact wave of a bound variable, so it does not reach the obligation either (markdown,
    section 4).
    """
    u = unknown("u")
    return Unknown.as_quantity(u) is None and type(u).__name__ == "Unknown"


@theorem
def the_trigonometric_names_are_present():
    """The names `sin`, `cos`, `pi`, `phase`, `turn` are present in `chemlean.__all__`.

    The surface has more names than these (`amplitude`, `arrival`, `rising`, `anticlockwise`);
    this checks only that the five the obligation needs are present.
    """
    surface = set(chemlean.__all__)
    return all(name in surface for name in TRIG_NAMES)


# ------------------------------------ boundary: the chain rule cannot derive it


@theorem
def change_echoes_a_declared_rate_and_forms_no_integral():
    """`change(F, [(F, h)]) == h`: the rate is what was declared, not a derivative of an integral.

    Declaring F' = |sin(2 tau - a)| is assuming the antiderivative step the obligation needs.
    `change` returns the declared rate and never forms an integral or a substitution.
    """
    big_f, small_h = unknown("F"), unknown("h")
    return change(big_f, [(big_f, small_h)]) == small_h


@theorem
def the_substitution_is_affine_with_slope_two():
    """`u = 2 tau - a` is affine with `du/dtau = 2 > 0`, so `d tau = du / 2`.

    The slope is the chain rule along `tau' = 1`, exact; it is positive, so the orientation
    is kept and the absolute Jacobian is `2`.  This is the algebraic skeleton of the
    substitution rule, not the rule itself.
    """
    tau, a = unknown("tau"), unknown("a")
    return change(2 * tau - a, [(tau, 1)]) == 2 and abs(exact(2)) == 2


@theorem
def four_periods_fill_the_circle():
    """`[0, 2 pi]` is four periods of `|sin(2 tau - a)|`, whose period is `pi / 2`.

    With any positive period `P`, the count `(4 P) / P = 4` is an exact rational identity;
    the period of the integrand is `P = pi / 2`.
    """
    period = unknown("period", above=0)
    return (4 * period) / period == 4


@theorem
def four_periods_each_of_value_one_give_four():
    """`(1/2) * 4 * 2 = 4`: four `tau`-periods, each `(1/2) int_0^{pi} |sin u| du = 1`.

    The base ridge value `int_0^{pi} |sin u| du = 2` is the missing certificate of section 5;
    here only its exact arithmetic shadow is checked.
    """
    return exact("1/2") * 4 * 2 == 4


@theorem
def abs_of_a_formula_is_a_root_atom_not_an_analytic_absolute_value():
    """`abs` of a nonnegative formula is `sqrt(formula^2)`, an exact root atom.

    This is the one piece the language *does* have: `abs` of a symbolic formula is a root, so
    the obstacle is not `abs` itself.  The obstacle is that the wave inside it cannot be
    formed at a bound variable, and that no integral is formed around it.
    """
    nonneg = unknown("nonneg", above=0)
    return abs(nonneg) == sqrt(nonneg**2) and type(abs(nonneg)).__name__ == "Unknown"
