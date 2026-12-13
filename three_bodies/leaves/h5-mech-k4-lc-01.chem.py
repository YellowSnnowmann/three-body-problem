"""Jordan's inequality in chemlean: a continuum trig-convexity bound is outside the prover.

The obligation (serves core k4-cnew; source h4-k4-cnew-covariance-and-sign section 5,
Prop D(ii), and map-covariance-sign section 6):

    Jordan.  sin x >= (2/pi) x for 0 <= x <= pi/2.
    Consequence.  |sin 2*delta| >= (4/pi) |delta| for |delta| <= pi/4.

Prop D(ii) uses the consequence to turn the threshold on the phase distance delta into the
threshold on X Y1: with s = X Y1 = (r2/2) sin 2*delta (r2 = |A|^2), the chord gives
|s| >= (2 r2/pi) |delta| >= (r2/2) |delta|, and then |delta| >= 4 M p / (Lambda r2) gives
Lambda |s| >= 2 M p.  The last algebraic step is checked here; the chord itself is not.

This program cannot prove the chord, because it cannot be *stated*: chemlean's `sin` and
`cos` are numeric evaluators with error bounds, and a symbolic angle is refused before any
proof begins; the proof surface has no quantifier over a real interval and no concavity or
monotonicity rule.  The whole obligation is carried as the named `sorry` below.  This
program checks the boundary that makes it unstatalbe, the exact fragments that do exist,
and the algebraic threshold step that consumes the chord.  It does not weaken the
obligation, add an axiom, or use a float.

What is checked, exactly:

  * the tool boundary: a wave of an unknown is refused; a wave of a number is an inexact
    quantity; pi is inexact; the atom reader knows no trig atom; the proof surface has no
    trigonometric, interval or concavity rule and no interval/quantifier type; `turn` is
    exact only at a rational share;
  * the exact fragments: sin 0 = 0 and sin(pi/2) = 1 through the exact quarter turn
    `turn(1/4)`, which are the two ends of the chord; that the quarter turn is *not*
    reachable through the numeric sine (its bounds overlap 1); pi < 4, hence 4/pi >= 1;
    a finite sample of points where the inequality and its doubled-angle form hold; and the
    exact threshold step from the chord bound to Lambda |s| >= 2 M p.

The fragments are not the obligation and are not offered as it.  The joins by reading are
listed in the markdown beside this file; in short: (J1) chemlean's `sin`, `cos`, `pi`,
`turn` and `phase` are the real radian functions of the markdown, not some other wave;
(J2) the obligation text is the one read from the source proof section 5 and the task;
(J3) the algebraic threshold step is the one Prop D(ii) uses, with r2 = |A|^2; (J4) the
documented steps, motions and rules are the whole proof surface.
"""

import inspect
import re

import chemlean
from chemlean import *
from chemlean.certificates import _MOTIONS, _STEPS, _read_atoms
from chemlean.prover import Unknown

# The documented proof steps, motions and rules (chemlean docs/specs/certificates.md).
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
WAVE_NAMES = ("sin", "cos", "pi", "turn", "phase")
ABSENT_WAVE_NAMES = ("tan", "asin", "acos", "atan", "sinh", "cosh", "tanh")
INTERVAL_OR_QUANTIFIER_NAMES = (
    "derivative",
    "differentiate",
    "Function",
    "Set",
    "Map",
    "forall",
    "ForAll",
    "continuous",
    "continuous_on",
    "C1",
    "differentiable",
    "concave",
    "concavity",
    "monotone",
    "interval",
)


def _message(call):
    """The message of the error a call raises, or an empty string if it raises none."""
    try:
        call()
    except Exception as error:
        return str(error)
    return ""


# ------------------------------------------------------- the obligation, left open


@theorem
def sorry_jordans_inequality_and_the_doubled_angle_bound():
    """The whole obligation: sin x >= (2/pi) x on [0, pi/2], the consequence
    |sin 2 d| >= (4/pi)|d| on |d| <= pi/4, and the sign clause sign(sin 2 d) = sign(d) on
    |d| < pi/2.

    chemlean cannot state it.  `sin`/`cos` of an unknown are refused (`functions.py` reads
    the argument through `as_quantity`, which is None for an unknown); `sin`/`cos`/`pi` of
    a nonzero exact number carry error balls, so an equality is an error unless the bounds
    settle it, and even sin(pi/2) = 1 is not settled numerically (checked below).  The
    chord, the doubled-angle bound and the sign clause are statements about a continuum:
    there is no quantifier over a real interval on the proof surface, no concavity or
    monotonicity rule, and no derivative of a named function.  The statements are true and
    are not in doubt; they are outside the language.
    """
    return sorry(
        "Jordan's inequality sin x >= (2/pi) x on [0, pi/2], the consequence "
        "|sin 2 d| >= (4/pi) |d| for |d| <= pi/4, and the sign clause "
        "sign(sin 2 d) = sign(d) for |d| < pi/2: chemlean has no exact wave of a variable, "
        "no quantifier over a real interval, no concavity/mean-value rule and no derivative "
        "of a named function, so the chord cannot be written, let alone proved"
    )


# ----------------------------------------------- the tool boundary, machine-witnessed


@theorem
def a_wave_refuses_an_unknown():
    """`sin(theta)` and `cos(theta)` for a symbolic angle are refused before they exist."""
    theta = unknown("theta")
    sine = _message(lambda: sin(theta))
    cosine = _message(lambda: cos(theta))
    return "not an exact number or quantity" in sine and "not an exact number or quantity" in cosine


@theorem
def a_wave_of_a_number_carries_a_bound():
    """`sin(1)` and `cos(1)` are quantities with an error ball, not exact numbers."""
    return (
        sin(exact(1)).ball is not None
        and cos(exact(1)).ball is not None
        and isinstance(sin(exact(1)), Quantity)
    )


@theorem
def the_doubled_angle_bound_cannot_be_stated_for_a_symbolic_delta():
    """`sin(2*delta) >= (4/pi)*delta` for an unknown delta is refused at the sine."""
    delta = unknown("delta")
    return "not an exact number or quantity" in _message(lambda: sin(2 * delta))


@theorem
def pythagoras_with_waves_is_an_error_not_a_theorem():
    """`cos(1)^2 + sin(1)^2 == 1` is refused because the bounds overlap."""
    return "bounds overlap" in _message(lambda: cos(exact(1)) ** 2 + sin(exact(1)) ** 2 == 1)


@theorem
def pi_is_inexact_and_is_not_an_exact_fraction():
    """`pi` carries an error ball; it is not an exact chemlean number."""
    return chemlean.pi.ball is not None and type(chemlean.pi).__name__ == "_Pi"


@theorem
def the_atom_reader_knows_no_trigonometric_atom():
    """Atoms are `unknown`, `root` and `inverse`; `cos`, `sin` and `angle` are refused."""
    read = _read_atoms([{"name": "a"}, {"root": [["1", []]]}, {"inverse": [["1", []]]}])
    kinds = [atom.kind for atom in read]
    refused = [
        _message(lambda: _read_atoms([{"cos": []}])),
        _message(lambda: _read_atoms([{"sin": []}])),
        _message(lambda: _read_atoms([{"angle": []}])),
    ]
    return kinds == ["unknown", "root", "inverse"] and all(
        "nothing is known of atoms of the kind" in message for message in refused
    )


@theorem
def the_proof_surface_has_no_trigonometric_or_interval_rule():
    """The running module's rule table holds exactly the nine documented rules, and the
    twelve steps and five motions are the documented lists; no name is trigonometric,
    interval, concave or monotone."""
    from chemlean import certificates

    words = (*DOCUMENTED_STEPS, *DOCUMENTED_MOTIONS, *DOCUMENTED_RULES)
    forbidden = ("sin", "cos", "trig", "interval", "concave", "monotone", "forall")
    # `_check` dispatches through a literal `rules = {...}` table; read it from the source
    # so that an extra rule, such as a trigonometric one, would be seen.
    source = inspect.getsource(certificates._check)
    table = source[source.index("rules = {") : source.index("}", source.index("rules = {"))]
    dispatched = set(re.findall(r'"([a-z_]+)":', table))
    return (
        set(_STEPS) == DOCUMENTED_STEPS
        and tuple(_MOTIONS) == DOCUMENTED_MOTIONS
        and dispatched == set(DOCUMENTED_RULES)
        and all(hasattr(certificates, f"_check_{name}") for name in DOCUMENTED_RULES)
        and not any(word in name for name in words for word in forbidden)
    )


@theorem
def the_surface_has_no_interval_or_quantifier_type():
    """None of the listed function, interval, quantifier or derivative names is exported."""
    surface = set(chemlean.__all__)
    return (
        all(name not in surface for name in INTERVAL_OR_QUANTIFIER_NAMES)
        and Unknown.as_quantity(unknown("x")) is None
        and type(unknown("y")).__name__ == "Unknown"
    )


@theorem
def the_trigonometric_names_that_do_exist():
    """chemlean offers sin, cos, pi, turn and phase, and no tan, inverse or hyperbolic wave."""
    return all(hasattr(chemlean, name) for name in WAVE_NAMES) and all(
        not hasattr(chemlean, name) for name in ABSENT_WAVE_NAMES
    )


@theorem
def turn_is_exact_at_a_rational_share_and_refuses_a_large_denominator():
    """`turn(1/3)` is an exact Algebraic; `turn(1/1009)` is refused as too slow."""
    third = turn(exact("1/3"))
    refused = _message(lambda: turn(exact("1/1009")))
    return (
        type(third).__name__ == "Algebraic"
        and type(third.re).__name__ == "Algebraic"
        and "cannot hold 1009 steps around the circle" in refused
    )


# ------------------------------------- the exact fragments (not the obligation)


@theorem
def the_chord_endpoints_are_exact():
    """sin 0 = 0, and sin(pi/2) = 1, cos(pi/2) = 0 through the exact quarter turn.

    These are the two ends of the chord from (0,0) to (pi/2,1).  `sin(0)` is exact; the
    quarter turn is the point (0,1) of the exact unit circle, so `turn(1/4).im == 1` and
    `turn(1/4).re == 0`.  This is the endpoint data of Jordan's inequality, not the chord.
    """
    quarter = turn(exact("1/4"))
    return sin(0) == 0 and quarter.re == 0 and quarter.im == 1


@theorem
def the_quarter_turn_is_not_reachable_through_the_numeric_sine():
    """`sin(pi/2) == 1` is an error (the bounds overlap); `agrees` only says consistent.

    So the endpoint at pi/2 is exact only through `turn`, not through the numeric `sin`.
    """
    return "bounds overlap" in _message(lambda: sin(chemlean.pi / 2) == 1) and agrees(
        sin(chemlean.pi / 2), 1
    )


@theorem
def pi_is_below_four_so_the_chord_constant_is_at_least_one():
    """pi < 4, hence 4/pi >= 1 and 2/pi >= 1/2.

    This is the rational weakening that turns `|sin 2 d| >= (4/pi)|d|` into
    `|sin 2 d| >= |d|`, hence `|s| >= (r2/2)|d|`.  pi is a ball here, but its bound
    settles the comparison.
    """
    return chemlean.pi < 4 and 4 / chemlean.pi >= 1 and 2 / chemlean.pi >= exact("1/2")


@theorem
def the_inequality_holds_at_a_finite_sample_of_points():
    """sin x >= 2x/pi at x = 0, 1/8, 1/4, 1/2, 3/4, 1, 5/4, 3/2 (all below pi/2).

    Each comparison is settled by exact ball arithmetic on the numeric sine.  This is a
    finite list, not the continuum, and is not offered as the proof.
    """
    points = ("0", "1/8", "1/4", "1/2", "3/4", "1", "5/4", "3/2")
    return all(sin(exact(q)) >= 2 * exact(q) / chemlean.pi for q in points)


@theorem
def the_doubled_angle_bound_holds_at_a_finite_sample_of_deltas():
    """|sin 2 d| >= (4/pi)|d| at d = 0, 1/8, 1/4, 1/3, 1/2, 3/4 (all at most pi/4).

    Again a finite list through the numeric sine, not the continuum.
    """
    deltas = ("0", "1/8", "1/4", "1/3", "1/2", "3/4")
    return all(abs(sin(2 * exact(q))) >= 4 * abs(exact(q)) / chemlean.pi for q in deltas)


@theorem
def the_chord_bound_carries_the_threshold_step():
    """|s| >= r2 d / 2 and d >= 4 M p / (Lambda r2) give Lambda |s| >= 2 M p.

    This is the exact algebraic step of Prop D(ii) that consumes the chord, with the
    chord's conclusion written as the rational, non-transcendental hypothesis
    `a >= r2 d / 2` (obtained from `|sin 2 d| >= (4/pi)|d|` and 4/pi >= 1 above).
    All letters are nonnegative as given; no transcendental coefficient appears.
    """
    L = unknown("L")
    r2 = unknown("r2")
    d = unknown("d")
    M = unknown("M")
    p = unknown("p")
    a = unknown("a")
    with given(L > 0, r2 > 0, d > 0, M > 0, p > 0, a >= r2 * d / 2, L * r2 * d >= 4 * M * p):
        return show(L * a >= 2 * M * p)


@theorem
def the_threshold_step_is_vacuous_without_the_chord():
    """Giving `a >= r2 d / 2` and showing it back proves only the hypothesis.

    Without the chord there is nothing that relates `a = |X Y1|` to `d`; the surrogate is
    the only bridge, and it is exactly the open obligation.  This theorem rests on its
    assumption and is not a proof of Jordan's inequality.
    """
    r2 = unknown("r2")
    d = unknown("d")
    a = unknown("a")
    with given(r2 > 0, d > 0, a >= r2 * d / 2):
        return show(a >= r2 * d / 2)


# Prints:
#
#     lc-01: Jordan's chord is outside the exact fragment; its endpoint, sample and
#     threshold fragments are checked
#
@main
def main():
    print(
        "lc-01: Jordan's chord is outside the exact fragment; its endpoint, sample and "
        "threshold fragments are checked"
    )
