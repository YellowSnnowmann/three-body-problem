"""K7-A07 (Leibniz) is not expressible in chemlean: the missing certificate, machine-witnessed.

The obligation is the Leibniz rule for an integral depending on a parameter.  In the source
proof (h4-k7-clock-direct-sundman-oscillator.md, section 8) the integrated-twice identity
differentiates

    Gd(T) = int_0^T f(z) (1 - cos(T - z)) dz

and needs Gd'(T) = f(T)(1 - cos 0) + int_0^T f(z) sin(T - z) dz.  The general statement is:

    if f is continuous on [a, b] and phi is C^1 on [0, b - a], then
    G(T) = int_a^T f(z) phi(T - z) dz is C^1 and
    G'(T) = f(T) phi(0) + int_a^T f(z) phi'(T - z) dz.

This program cannot prove that statement, because the statement cannot be *written*: chemlean
has no term former for an integral, no function type, and no Leibniz rule.  It checks the
absence precisely, and it checks the trap that would otherwise look like a proof: `change`
returns whatever rate is declared for an unknown, so declaring G's rate to be the right-hand
side of the Leibniz formula reproduces the formula by definition and proves nothing.

No `sorry`, no float, no new rule, no claim bent.  Nothing here is evidence for a three-body
claim; it is a precise account of what a chemlean pull request has to add.

Joins by reading, which no program here checks (also in the markdown beside it):
  R0  the running chemlean is commit 4146822; this program checks the running module's surfaces,
      not the text of certificates.md.
  R1  `_STEPS`, `_MOTIONS` and the nine rule names are the language's whole proof and statement
      surface; the program checks them against the documented finite lists.
  R2  the mathematical content of the obligation; it is stated and proved on paper in the
      markdown, and is exactly what the missing certificate must carry.
"""

import chemlean
from chemlean import *
from chemlean.certificates import _MOTIONS, _STEPS, _read_atoms
from chemlean.prover import Unknown

# Names that would have to exist for the integral term former, a generic derivative, a function
# type, or the Leibniz statement itself.  The program checks that the surface has none of them.
INTEGRAL_NAMES = (
    "integral",
    "integrate",
    "antiderivative",
    "quadrature",
    "primitive",
    "leibniz",
    "fubini",
)
DERIVATIVE_NAMES = ("derivative", "differentiate", "gradient")
TYPE_NAMES = (
    "Function",
    "Set",
    "Map",
    "forall",
    "forall_",
    "continuous",
    "continuous_on",
    "integrable",
    "C1",
    "differentiable",
)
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


# ---- no integral term former, and no function type for phi ----


@theorem
def the_vocabulary_has_no_integral_or_leibniz_name():
    """No name in `chemlean.__all__` denotes an integral, a generic derivative or Leibniz."""
    surface = set(chemlean.__all__)
    return all(name not in surface for name in (*INTEGRAL_NAMES, *DERIVATIVE_NAMES))


@theorem
def the_atom_kinds_are_three_and_refuse_an_integral():
    """`_read_atoms` reads only an unknown, a root and an inverse; it refuses `integral`.

    A formula is a polynomial in these atoms (certificates.py:134 `_read_atoms`; the refusal is
    certificates.py:146).  So `int_a^T f(z) phi(T-z) dz` is not a term: there is no atom kind
    that can hold it, and no binder for the variable z or the parameter T.
    """
    read = _read_atoms(
        [
            {"name": "a"},
            {"root": [["1", []]]},
            {"inverse": [["1", []]]},
        ]
    )
    kinds = [atom.kind for atom in read]
    refused = _message(lambda: _read_atoms([{"integral": []}]))
    return kinds == ["unknown", "root", "inverse"] and (
        "nothing is known of atoms of the kind integral" in refused
    )


@theorem
def the_step_and_rule_sets_are_exactly_the_documented_ones():
    """`_STEPS`, `_MOTIONS` and the nine rules are the documented finite lists, with no Leibniz.

    The proof steps are certificates.py:514 `_STEPS`; the statement rules are the dispatch of
    certificates.py:704 `_check`.  Neither list names an integral, a derivative of a function,
    or the Leibniz rule.  So no proof step and no rule can derive the obligation.
    """
    from chemlean import certificates

    return (
        set(_STEPS) == DOCUMENTED_STEPS
        and tuple(_MOTIONS) == DOCUMENTED_MOTIONS
        and all(hasattr(certificates, f"_check_{name}") for name in DOCUMENTED_RULES)
        and not any(
            "integr" in word or "leibniz" in word
            for word in (*DOCUMENTED_STEPS, *DOCUMENTED_RULES, *DOCUMENTED_MOTIONS)
        )
    )


@theorem
def an_unknown_is_one_number_and_there_is_no_function_type():
    """`unknown` is one real number, not a function; there is no C^1 or continuity certificate.

    `Unknown.as_quantity` gives no value (prover.py:196), so a formula cannot hold the function
    `phi`, its derivative `phi'`, or the hypothesis that `phi` is C^1.  Those are exactly the
    data the Leibniz statement is about.
    """
    surface = set(chemlean.__all__)
    return (
        Unknown.as_quantity(unknown("x")) is None
        and type(unknown("y")).__name__ == "Unknown"
        and all(name not in surface for name in TYPE_NAMES)
    )


@theorem
def there_is_no_integral_or_leibniz_name_to_call():
    """`integral` and `leibniz` are undefined names: a NameError, not a value."""
    return (
        _error_name(lambda: integral(unknown("z"), exact(0), exact(1))) == "NameError"
        and _error_name(lambda: leibniz(unknown("G"))) == "NameError"
    )


# ---- `change` is a chain rule along declared rates, not a derivative of an integral ----


@theorem
def change_is_the_chain_rule_along_declared_rates():
    """`change(x**2, [(x, v)])` is exactly `2 x v`: the chain rule of prover.py:372."""
    x, v = unknown("x"), unknown("v")
    return show(change(x**2, [(x, v)]) == 2 * x * v)


@theorem
def a_declared_rate_is_restated_not_derived():
    """For any unknown `G` and any formula `R`, `change(G, [(G, R)])` is `R`.

    This is the circularity the obligation must avoid.  `change` takes the rate of an unknown as
    given (`rates` is a declaration, prover.py:1891); it never derives one.  So a proof of the
    Leibniz formula that introduces `G` as an unknown and declares `G'` to be its right-hand side
    shows only `R == R`.  Checked exactly, with `G` a single unknown and `R` any formula: the rate
    key must be a single unknown, not a composite formula or a number, and the rate itself must be
    a formula.  `_rates` (prover.py:1832) refuses each of those, and a second rate for one unknown.
    """
    G, R, v = unknown("G"), unknown("R"), unknown("v")
    return (
        show(change(G, [(G, R)]) == R)
        and show(change(G, [(G, G**2)]) == G**2)
        and _error_name(lambda: change(G, [(G + 1, v)])) == "ChemError"
        and _error_name(lambda: change(G, [(exact(1), v)])) == "ChemError"
        and _error_name(lambda: change(G, [(G, "speed")])) == "ChemError"
        and _error_name(lambda: change(G, [(G, R), (G, v)])) == "ChemError"
    )


@theorem
def an_undeclared_unknown_does_not_change():
    """An unknown with no declared rate is constant: `change(G, [])` is zero.

    This is the other half of the same fact: `change` knows only what it is told.  It has no
    access to a formula's definition as an integral, so it cannot recover Leibniz from one.
    """
    G = unknown("G")
    return show(change(G, []) == 0)
