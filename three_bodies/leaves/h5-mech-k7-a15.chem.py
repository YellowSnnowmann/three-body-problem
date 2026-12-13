"""K7-A15 in chemlean: the trig circle at a symbolic angle is outside the prover.

The obligation is the trigonometric circle of h4-k7-clock-direct-sundman-oscillator.md
section 12 (ledger row K7-A15): (cos)' = -sin, (sin)' = cos, cos^2 + sin^2 = 1, the
angle-addition formulae, period 2*pi, the endpoint values cos(0) = cos(2*pi*k) = 1 and
sin(0) = sin(2*pi*k) = 0, and equivalently that every unit vector is (cos t, sin t).

This program cannot prove that obligation, because the obligation cannot be *stated*:
chemlean's `sin` and `cos` are numeric evaluators with error bounds, and a symbolic angle
is refused before any proof begins.  The whole obligation is carried as the named `sorry`
below; this program checks the boundary that makes it unavoidable, and the exact fragments
that do exist.  It does not weaken the obligation, add an axiom, or use a float.

What is checked, exactly:

  * the tool boundary: a wave of an unknown is refused; a wave of a number is an inexact
    quantity; Pythagoras with waves is an error, not a theorem; pi is inexact; the atom
    reader knows no trig atom; the proof surface has no trigonometric rule and no function
    or derivative type; turn is exact only at a rational share, and phase carries a bound;
  * the exact fragments: cos 0 = 1 and sin 0 = 0 exactly; the declared-rate derivative
    rows and the zero rate of cos^2 + sin^2; invariance of the circle under those rates;
    preservation of the circle by a rotation; the circle, addition, period and endpoint
    values on concrete rational shares of a turn, through the exact `turn`.

The fragments are not the obligation and are not offered as it.  The joins made by reading,
which no program here checks, are:

  * R0 (the tool identification): the term and rule grammars, the numeric wave code and
    the exact `turn` are those of the running chemlean checkout at commit 4146822e,
    reached through pyproject.toml as /home/ubuntu/work/chemlean.  The program checks
    identity with the running module, not with its documentation.
  * R1 (semantics): an `unknown` denotes one real number; a formula denotes the polynomial
    in those numbers; a claim is a comparison to zero; `change` is the chain rule along
    declared rates; `lasts` propagates a motion whose rates are declared.
  * R2 (the obligation text): the clauses are read from the source proof section 12, the
    ledger row K7-A15, and the task.
  * R3 (the closed surface): that the twelve steps, five motions and nine rules are the
    language's whole proof surface is read from docs/specs/certificates.md and
    certificates.py; the program checks the documented finite lists and that no trig name
    is among them.  That the surface names are exhaustive is read from `chemlean.__all__`.
  * R4 (the `turn` vocabulary): `turn(q).re` and `turn(q).im` are taken to be the cosine
    and sine of `2*pi*q`, a reading of docs/specs/language.md "Exact amplitudes"; the
    program checks the algebra of turns, not that they are the trigonometric point.
"""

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
# A broad trigonometric vocabulary: the wave functions, their inverses and hyperbolics,
# the circle constants, and the two exact-angle objects.  The surface should contain
# exactly WAVE_NAMES from this list and none of the others.
TRIG_CANDIDATES = (
    "sin",
    "cos",
    "tan",
    "cot",
    "sec",
    "csc",
    "arcsin",
    "arccos",
    "arctan",
    "atan2",
    "sinh",
    "cosh",
    "tanh",
    "pi",
    "tau",
    "turn",
    "phase",
)
TYPE_NAMES = (
    "derivative",
    "differentiate",
    "Function",
    "Set",
    "Map",
    "forall",
    "continuous",
    "continuous_on",
    "C1",
    "differentiable",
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
def sorry_trig_circle_at_a_symbolic_angle():
    """The whole of K7-A15, at a symbolic angle: derivative rows, circle, addition,
    period 2*pi, endpoint values, and every unit vector being (cos t, sin t).

    chemlean cannot state it.  `sin`/`cos` of an unknown are refused (`functions.py` reads
    the argument through `as_quantity`, which is None for an unknown); `sin`/`cos` of a
    nonzero number and `pi` carry error balls, so an equality is an error unless the bounds
    settle it (the exact number 0 is the one exception, handled as F3 below);
    there is no term former for a derivative of a named function; and there is no function,
    angle or unit-vector type for the parametrisation clause.  The statement is true and is
    not in doubt; it is outside the language.
    """
    return sorry(
        "the trig circle at a symbolic angle: (cos)' = -sin, (sin)' = cos, "
        "cos^2 + sin^2 = 1, the angle-addition formulae, period 2*pi, the endpoints "
        "cos(2*pi*k) = 1 and sin(2*pi*k) = 0, and every unit vector is (cos t, sin t); "
        "chemlean has no exact wave of a variable, no derivative of a named function and "
        "no function/angle type, so the statement cannot be written, let alone proved"
    )


# ----------------------------------------------- the tool boundary, machine-witnessed


@theorem
def a_wave_refuses_an_unknown():
    """`cos(theta)` and `sin(theta)` for a symbolic angle are refused before they exist."""
    theta = unknown("theta")
    cosine = _message(lambda: cos(theta))
    sine = _message(lambda: sin(theta))
    return "not an exact number or quantity" in cosine and "not an exact number or quantity" in sine


@theorem
def a_wave_of_a_number_carries_a_bound():
    """`sin(1)` and `cos(1)` are quantities with an error ball, not exact numbers."""
    return (
        sin(exact(1)).ball is not None
        and cos(exact(1)).ball is not None
        and isinstance(sin(exact(1)), Quantity)
    )


@theorem
def pythagoras_with_waves_is_an_error_not_a_theorem():
    """`cos(1)^2 + sin(1)^2 == 1` is refused because the bounds overlap."""
    return "bounds overlap" in _message(lambda: cos(exact(1)) ** 2 + sin(exact(1)) ** 2 == 1)


@theorem
def cos_of_two_pi_is_not_one_in_the_exact_fragment():
    """`cos(2*pi) == 1` is refused: pi is inexact, so 2*pi and cos of it are too."""
    return "bounds overlap" in _message(lambda: cos(2 * chemlean.pi) == 1)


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
def the_proof_surface_has_no_trigonometric_rule():
    """The twelve steps, five motions and nine rules are the documented lists, with no
    trigonometric step, motion or rule."""
    from chemlean import certificates

    words = (*DOCUMENTED_STEPS, *DOCUMENTED_MOTIONS, *DOCUMENTED_RULES)
    return (
        set(_STEPS) == DOCUMENTED_STEPS
        and tuple(_MOTIONS) == DOCUMENTED_MOTIONS
        and all(hasattr(certificates, f"_check_{name}") for name in DOCUMENTED_RULES)
        and not any("sin" in word or "cos" in word or "trig" in word for word in words)
    )


@theorem
def the_surface_has_no_function_angle_or_derivative_type():
    """No name on chemlean's surface denotes a function, angle, derivative or C^1 map."""
    surface = set(chemlean.__all__)
    return (
        all(name not in surface for name in TYPE_NAMES)
        and Unknown.as_quantity(unknown("x")) is None
        and type(unknown("y")).__name__ == "Unknown"
    )


@theorem
def the_trigonometric_names_that_do_exist():
    """The surface's trigonometric names are exactly sin, cos, pi, turn and phase.

    Those five exist, and no other name in the broad trigonometric vocabulary
    TRIG_CANDIDATES (wave, inverse, hyperbolic, circle constant, exact angle) is on the
    surface.  What is read, not checked, is that TRIG_CANDIDATES itself is exhaustive.
    """
    surface = set(chemlean.__all__)
    present = {name for name in TRIG_CANDIDATES if name in surface}
    return all(hasattr(chemlean, name) for name in WAVE_NAMES) and present == set(WAVE_NAMES)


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


@theorem
def phase_of_an_angle_carries_a_bound():
    """`phase(angle)` is inexact: its real part has an error ball."""
    return phase(exact(1)).re.ball is not None


@theorem
def assuming_the_circle_at_a_symbolic_angle_is_vacuous():
    """Giving `c^2 + s^2 = 1` and showing it back proves nothing.

    This is the only route the present language leaves for the circle at a symbolic angle:
    the identity is the hypothesis.  The theorem rests on its assumption, by construction,
    and is not offered as a proof of K7-A15.
    """
    c, s = unknown("c"), unknown("s")
    with given(c * c + s * s == 1):
        return show(c * c + s * s == 1)


# ------------------------------------- the exact fragments (not the obligation)


@theorem
def cos_zero_is_one_and_sin_zero_is_zero():
    """The one symbolic endpoint that is exact: the angle 0."""
    return cos(0) == 1 and sin(0) == 0


@theorem
def declared_rates_give_the_trig_derivative_rows():
    """With the rates declared as ct' = -st and st' = ct, `change` returns them exactly.

    This is a restatement of the declared rates, not a derivative of the builtin `cos` and
    `sin`.  It is the form the downstream clock leaves use.
    """
    ct, st = unknown("ct"), unknown("st")
    rates = [(ct, -st), (st, ct)]
    return show(change(ct, rates) == -st) and show(change(st, rates) == ct)


@theorem
def the_circle_rate_is_zero_under_the_rotation_rows():
    """d/dt (ct^2 + st^2) = 2 ct (-st) + 2 st ct = 0, exactly."""
    ct, st = unknown("ct"), unknown("st")
    return show(change(ct * ct + st * st, [(ct, -st), (st, ct)]) == 0)


@theorem
def the_circle_is_invariant_under_the_rotation_rates():
    """A pair with ct' = -st, st' = ct that starts on the circle stays on it.

    `lasts` propagates the two one-sided inequalities; the start condition is the given.
    This is the ODE form of the circle, not the builtin waves.
    """
    ct, st = unknown("ct"), unknown("st")
    with given(ct * ct + st * st == 1):
        return lasts(
            [(ct, -st), (st, ct)],
            always=[],
            never_falls=[ct * ct + st * st - 1 >= 0, 1 - ct * ct - st * st >= 0],
        )


@theorem
def a_rotation_preserves_the_circle():
    """(a c - b s)^2 + (a s + b c)^2 = (a^2 + b^2)(c^2 + s^2), the rotation identity."""
    c, s, a, b = (unknown(n) for n in ("c", "s", "a", "b"))
    out = a * c - b * s
    up = a * s + b * c
    return show(out * out + up * up == (a * a + b * b) * (c * c + s * s))


@theorem
def the_circle_on_concrete_rational_shares():
    """cos^2 + sin^2 = 1 at shares 1/2, 1/3, 1/4, 1/5, 1/6, 1/7, 2/5 and 3/8 of a turn.

    The shares are exact; `turn(q).re` and `turn(q).im` are the exact cosine and sine of
    2*pi*q.  This is a finite list, not every angle.
    """
    shares = ("1/2", "1/3", "1/4", "1/5", "1/6", "1/7", "2/5", "3/8")
    return all(
        turn(exact(q)).re * turn(exact(q)).re + turn(exact(q)).im * turn(exact(q)).im == 1
        for q in shares
    )


@theorem
def the_addition_formula_on_concrete_rational_shares():
    """turn(a) turn(b) = turn(a + b), the addition formula at exact shares.

    Checked for (1/7, 2/7), (1/3, 1/6) and (1/5, 3/10).  The identity is exact because a
    turn is an exact algebraic number, not a ball.
    """
    pairs = (("1/7", "2/7"), ("1/3", "1/6"), ("1/5", "3/10"))
    return all(turn(exact(a)) * turn(exact(b)) == turn(exact(a) + exact(b)) for a, b in pairs)


@theorem
def the_period_on_concrete_rational_shares():
    """turn(q + 1) = turn(q) and turn(q + 3) = turn(q): period one turn, hence 2*pi."""
    shares = ("0", "1/7", "1/3", "2/5")
    return all(
        turn(exact(q) + 1) == turn(exact(q)) and turn(exact(q) + 3) == turn(exact(q))
        for q in shares
    )


@theorem
def the_endpoint_values_at_whole_turns():
    """turn(k) = 1 for integer k: cos(2*pi*k) = 1 and sin(2*pi*k) = 0 at whole turns."""
    turns = (0, 1, 2, 7, -1, -5)
    return all(turn(k) == 1 and turn(k).re == 1 and turn(k).im == 0 for k in turns)


# Prints:
#
#     a15-mech: the trig circle is outside the exact fragment; its fragments are checked
#
@main
def main():
    print("a15-mech: the trig circle is outside the exact fragment; its fragments are checked")
