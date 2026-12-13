"""Three independent boundaries of the prover's language, checked (see the markdown beside it).

The markdown shows that the clock layer's analytic steps are outside chemlean for THREE
independent reasons, not one: no integral/derivative former or rule; no exact trigonometric
function of a variable; and no solution type with uniform quantification. This program machine
witnesses the first two outright and the third by its vocabulary and its atom reader. None of
these checks is itself a theorem of chemlean's rule set; each is a Python-level fact about the
running tool, which is the point.

Its new content against the earlier attempt at this file is the second boundary: a wave of a
number carries an error, so a wave comparison is not a theorem but an error; an unknown cannot be
an argument of a wave at all; and the only exact circular values are the turns at a rational
share. So a chemlean rule for the integral would not by itself reach the clock layer.

It has no sorry, and it cannot state the impossibility, because the impossibility is a statement
about the language and not a formula in it. Nothing here is evidence for a three-body claim.

Joins by reading, which no program here checks:
  R0  the term and rule grammars are exactly those of `certificates.py` / `certificates.md` at
      chemlean commit 4146822; this program checks identity with the running module, not the text.
  R1  the semantics: that these finite syntactic objects denote real numbers and motions.
  R2  the closed list of wave and turn names is the language's whole trigonometric surface; the
      program checks that these five names are present, and reads the vocabulary for the rest.
"""

import ast
import inspect
import os
import textwrap
import traceback

import chemlean
from chemlean import *
from chemlean.certificates import _MOTIONS, _STEPS, _read_atoms
from chemlean.prover import Unknown

x, u, v = unknown("x"), unknown("u"), unknown("v")
nonneg = unknown("nonneg", above=0)

# The documented step, motion and rule sets (chemlean/docs/specs/certificates.md).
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
DOCUMENTED_RULES = (
    "numbers",
    "cases",
    "each_n",
    "lasts",
    "happens",
    "settles",
    "repeats",
    "joined",
    "reaches",
)

# Names that would have to exist for the calculus layer, the exact trigonometric layer, or a type
# of functions and proofs. The program checks that the surface has none of them.
INTEGRAL_NAMES = ("integral", "integrate", "antiderivative", "quadrature", "primitive")
DERIVATIVE_NAMES = ("derivative", "differentiate", "gradient", "d")
TYPE_NAMES = (
    "Function",
    "Set",
    "Map",
    "forall",
    "forall_",
    "proves",
    "provable",
    "derivable",
    "theorem_holds",
    "proof",
)
# The language's whole trigonometric surface (docs/specs/language.md, "Vocabulary").
TRIG_NAMES = ("sin", "cos", "pi", "phase", "turn")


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


def _error_origin(call):
    """The base name of the file whose code raised the error, or an empty string if none."""
    try:
        call()
    except Exception as error:
        frames = traceback.extract_tb(error.__traceback__)
        return os.path.basename(frames[-1].filename) if frames else ""
    return ""


def _ball(*values):
    """Whether any of these values carries an error bound (so it is inexact)."""
    return any(getattr(value, "ball", None) is not None for value in values)


# ---- boundary one: no integral and no derivative of a function ----


@theorem
def the_vocabulary_has_no_integral_and_no_generic_derivative():
    """No name in `chemlean.__all__` is an integral, and none is a derivative of a function."""
    surface = set(chemlean.__all__)
    return all(name not in surface for name in INTEGRAL_NAMES) and all(
        name not in surface for name in DERIVATIVE_NAMES
    )


@theorem
def the_rule_sets_are_exactly_the_documented_ones():
    """`_STEPS` and `_MOTIONS` in the running module equal the sets this program copies from docs.

    The spec is `docs/specs/certificates.md` ("Steps" and "Rules"); that these constants are its
    lists is the read R0, the same identification as everywhere else in this file.
    """
    return set(_STEPS) == DOCUMENTED_STEPS and tuple(_MOTIONS) == DOCUMENTED_MOTIONS


@theorem
def the_rules_are_exactly_the_documented_nine():
    """Each of the nine rules of `certificates.md` ("Rules") is exactly the running dispatch.

    The nine are the dispatch dictionary of `certificates.py:704 _check`, each reached through its
    `_check_<rule>`. The program reads that dictionary out of the source of the running function
    and compares its keys with the nine; a tenth rule, or a renamed one, makes this false. The
    five about a motion are `_MOTIONS`; the other four are about claims at one moment, a bound for
    every `n`, and an induction over steps.
    """
    from chemlean import certificates

    tree = ast.parse(textwrap.dedent(inspect.getsource(certificates._check)))
    dispatched = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Dict):
            keys = {
                key.value
                for key in node.keys
                if isinstance(key, ast.Constant) and isinstance(key.value, str)
            }
            if keys == set(DOCUMENTED_RULES):
                dispatched = keys
    checkers = all(hasattr(certificates, f"_check_{name}") for name in DOCUMENTED_RULES)
    return (
        checkers and dispatched == set(DOCUMENTED_RULES) and set(_MOTIONS) <= set(DOCUMENTED_RULES)
    )


@theorem
def the_atom_kinds_are_exactly_three():
    """`_read_atoms` reads an unknown, a root and an inverse, and refuses any other kind.

    The example kind `integral` stands for the term former the language does not have: it is
    refused with "nothing is known of atoms of the kind integral".
    """
    read = _read_atoms(
        [
            {"name": "a"},
            {"name": "b", "above": "0"},
            {"root": [["1", []]]},
            {"inverse": [["1", []]]},
        ]
    )
    kinds = [atom.kind for atom in read]
    elsewhere = _message(lambda: _read_atoms([{"integral": []}]))
    return kinds == ["unknown", "unknown", "root", "inverse"] and (
        "nothing is known of atoms of the kind integral" in elsewhere
    )


@theorem
def the_only_derivative_is_the_chain_rule_for_a_formula():
    """`change` is the chain rule: of a polynomial, and of a root via the inverse of the root."""
    return change(x**2, [(x, v)]) == 2 * x * v and change(sqrt(nonneg), [(nonneg, v)]) == v / (
        2 * sqrt(nonneg)
    )


@theorem
def there_is_no_integral_and_no_derivative_name_to_call():
    """`integral` and `derivative` are undefined names: a NameError, not a value."""
    return (
        _error_name(lambda: integral(x, 0, 1)) == "NameError"
        and _error_name(lambda: derivative(x)) == "NameError"
    )


# ---- boundary two: no exact trigonometric function of a variable ----


@theorem
def a_wave_refuses_an_unknown():
    """`sin` and `cos` of an unknown are not terms: each is refused before it is built.

    This is why the turn-integrals statement, whose integrand is `1 + a cos u + b sin u` for a
    variable `u`, cannot even be written: the wave of the variable is refused. The boundary bites
    at the statement, not only at the proof.
    """
    words = {"sin": sin, "cos": cos}
    return all(
        "not an exact number or quantity" in _message(lambda f=f: f(u)) for f in words.values()
    )


@theorem
def a_wave_of_a_number_is_inexact():
    """`sin`, `cos`, `exp` of a number carry an error; so does `pi`. None is an exact number.

    A comparison of two inexact numbers settles only when their bounds settle it, so a wave can
    never enter an exact formula. `sin(exact(1))` and `cos(exact(1))` each have a ball; `pi` does.
    """
    return _ball(sin(exact(1)), cos(exact(1)), exp(exact(1)), chemlean.pi) and not _ball(exact(1))


@theorem
def pythagoras_with_waves_is_an_error_not_a_theorem():
    """`cos(1)**2 + sin(1)**2 == 1` is an error: their bounds overlap, so equality cannot settle.

    This is the clock's polar identity (S7, and step A4 of the continuation leaf). With waves of a
    *number* it is already unprovable; with a *variable* it is not even statable (`a_wave_refuses_
    an_unknown`). So S7 is blocked by this boundary whatever happens to the integral.
    """
    return "bounds overlap" in _message(lambda: cos(exact(1)) ** 2 + sin(exact(1)) ** 2 == 1)


@theorem
def even_a_wave_equals_itself_is_an_error():
    """`sin(1) == sin(1)` is an error, not True: an inexact number does not equal itself.

    Together with the previous check this shows the boundary is not about *values* being right or
    wrong; the language has no exact equality for a wave at all.
    """
    return "bounds overlap" in _message(lambda: sin(exact(1)) == sin(exact(1)))


@theorem
def a_root_of_a_number_is_inexact_even_when_squared():
    """`sqrt(2)**2 == 2` is an error. `sqrt` of a number is inexact; only a `root` *atom* is exact.

    The language's exact square roots are the `root` atoms of a formula (`sqrt(nonneg)` above, an
    `Unknown`), not `sqrt` of a number. So the exact fragment and the numerical fragment are
    genuinely different parts of the language.
    """
    return "bounds overlap" in _message(lambda: sqrt(exact(2)) ** 2 == 2)


@theorem
def pi_is_inexact_and_is_not_an_exact_fraction():
    """`pi` carries an error, and it differs from the exact fraction `22/7` (a settled False).

    So no exact chemlean number is `pi`, and `2 pi` — the value of the clock's first turn integral
    — is not a chemlean number either. `22/7` is only an upper bound (`pi < 22/7`), carried into
    the proofs as a `given`.
    """
    return _ball(chemlean.pi) and (chemlean.pi == exact("22/7")) is False


@theorem
def the_only_exact_circular_values_are_turns_at_a_rational_share():
    """`turn(1/4).im == 1` and `turn(1/6).im**2 == 3/4` are exact; a turn carries no error.

    A turn is a point of the circle at an exact rational *share* of a whole turn, so its real and
    imaginary parts are exact algebraic numbers. This is the one exact circular object.
    """
    return (
        turn(exact("1/4")).im == 1
        and turn(exact("1/6")).im ** 2 == exact("3/4")
        and getattr(turn(exact("1/4")), "ball", None) is None
    )


@theorem
def an_exact_turn_refuses_a_share_it_cannot_hold():
    """`turn(1/1009)` is refused ("too slow"); its message points to `phase`, which has an error.

    So the exact circular values are a *countable* set of shares, not the continuous circle of
    angles the clock differentiates. `phase(angle)` reaches a general angle but is inexact.
    """
    said = _message(lambda: turn(exact("1/1009")))
    return "too slow" in said and "phase" in said


@theorem
def phase_of_an_angle_is_inexact():
    """`phase(exact(1))` has an inexact imaginary part: `phase(1).im == 0` is a settled False."""
    return _ball(phase(exact(1)).im) and (phase(exact(1)).im == 0) is False


@theorem
def the_trigonometric_names_are_present():
    """The five names `sin`, `cos`, `pi`, `phase`, `turn` are the language's trigonometric surface.

    The program checks that all five are reachable without an explicit import. That no *other*
    member of the surface is a trigonometric function is the finite read R2: the checks above fix
    what each of the five is (two inexact waves, an inexact constant, an inexact phase, an exact
    turn), and the vocabulary holds no sixth wave.
    """
    surface = set(chemlean.__all__)
    return all(name in surface for name in TRIG_NAMES)


# ---- boundary three: no solution type, no uniform quantification ----


@theorem
def an_unknown_is_one_number_not_a_function():
    """An atom is a single real number: `Unknown.as_quantity` gives no value ("no one number").

    There is no function, set or solution type, so the clock's hypothesis "q, u is a `C^2`
    collision-free solution of `q'' = -q/|q|^3 + T`" — a statement about functions and their
    derivatives — is not a formula, and there is nothing to plug the wave or the integral into.
    """
    return (
        Unknown.as_quantity(x) is None
        and type(x).__name__ == "Unknown"
        and type(sqrt(nonneg)).__name__ == "Unknown"
    )


@theorem
def the_vocabulary_has_no_function_set_or_proof_name():
    """No name in `chemlean.__all__` is a function type, a set, a quantifier, or a proof predicate.

    This is the boundary that makes the impossibility a metatheorem: the language cannot name its
    own formulas, rules or derivations, so it cannot state (or prove) a fact about them.
    """
    surface = set(chemlean.__all__)
    return all(name not in surface for name in TYPE_NAMES)


@theorem
def a_formula_and_an_inexact_quantity_are_different_kinds():
    """`sqrt` of a non-negative unknown is a formula (an `Unknown`); a wave of a number is not."""
    return (
        isinstance(sqrt(nonneg), Unknown)
        and isinstance(sin(exact(1)), Quantity)
        and not (isinstance(sin(exact(1)), Unknown))
    )


# ---- the two boundaries bite the same statement, in two different places ----


@theorem
def the_turn_integrals_statement_is_refused_twice_independently():
    """Statement (i) of the turn-integrals leaf is `int_0^{2 pi} (1 + a cos u + b sin u) du = 2 pi`.

    Forming it needs `cos u` and `sin u` for a variable `u`, which the language refuses, AND an
    integral, whose atom kind it refuses. The two refusals are different and neither implies the
    other: adding an integral rule removes the second and leaves the first. So the remedy the
    earlier attempt named is not sufficient. The program also checks that the two errors are raised
    in two different files of the running module, `functions.py` and `certificates.py`, so the
    code-path separation is machine-witnessed here and not only read.
    """
    no_wave = "not an exact number or quantity" in _message(lambda: cos(u))
    no_integral = "nothing is known of atoms of the kind integral" in _message(
        lambda: _read_atoms([{"integral": []}])
    )
    wave_from = _error_origin(lambda: cos(u))
    atom_from = _error_origin(lambda: _read_atoms([{"integral": []}]))
    return (
        no_wave
        and no_integral
        and wave_from == "functions.py"
        and atom_from == "certificates.py"
        and wave_from != atom_from
    )
