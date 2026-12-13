"""h5-mech-k4-sa-04: the zero-mean primitive on the circle.

Obligation, from r2-g5-second-order-averaging.md section 2 ("Primitive") and
h4-k4-cnew-covariance-and-sign.md section 2.  For every C^1 function f on the phase space with
zero mean along the orbits of the circle action g_s, and with |f| <= a, put

    chi f(z) = -(1/2 pi) int_0^{2 pi} (pi - s) f(g_s z) ds.

Then

    (P1)  d/ds (chi f)(g_s z) = f(g_s z),
    (P2)  A chi f = 0,  where A is the mean over g_s,
    (P3)  |chi f| <= (1/2 pi) a int_0^{2 pi} |pi - s| ds = (pi/2) a.

The C^1 regularity is a hypothesis of the obligation, not derived here: differentiation under
the integral (P1) and integration by parts on [0, 2 pi] are statements about C^1 functions.
Neither source leaf states it, so it is made explicit here.

The constants pi^2 and pi/2 are not rationals.  What is exact and rational is the
coefficient arithmetic that produces them, with pi carried as a positive symbol; the program
checks that arithmetic.  What the program cannot express is the integral itself: chemlean has
no term former for an integral, no function type, and no way to state a property of an
arbitrary f.  So P1, P2 and P3 are left open as four named `sorry`s, each with its exact
missing certificate, and the program checks the exact kernel that the missing rule would
consume:

  * the weight w(s) = |pi - s| has derivative (pi - s) on [0, pi] and (s - pi) on [pi, 2 pi];
  * the two pieces meet in derivative 0 at the seam s = pi;
  * the two definite weight integrals are each pi^2/2 by the endpoint arithmetic of FTC2, and
    their sum is pi^2;
  * the normalisation (1/(2 pi)) * pi^2 is pi/2;
  * the integration-by-parts boundary term -2 pi f normalises to f, and the interior term
    2 pi (A f) normalises to -(A f); with A f = 0 the derivative is exactly f;
  * the circle mean of the primitive reproduces A f, so A f = 0 gives A chi f = 0;
  * the sup-norm constant is (1/(2 pi)) * pi^2 * a = (pi/2) a.

The program also machine-witnesses the tool boundary: the proof surface has no integral term
former, no function or quantifier type, and only single-real-number atoms (section 4 of the
markdown).  That boundary is a property of the running chemlean, not of the mathematics.

Joins by reading (no program checks these; also listed at the top of the .md beside this file):

  * J1.  g_s is the circle action of h4-k4-cnew-covariance-and-sign, a one-parameter group,
        with g_0 = id and g_{2 pi} = id.  The program carries the values f(g_s z) as unknowns;
        the group law and the period are the source leaf's setup, not re-derived here.
  * J2.  f has zero mean along the orbits: (A f)(z) = (1/2 pi) int_0^{2 pi} f(g_s z) ds = 0
        for every z.  This is a hypothesis of the obligation, not a conclusion.
  * J3.  |f| <= a is the sup norm over the phase space, a >= 0; and f is C^1, made explicit
        here as a hypothesis because the analytic steps need it and neither source states it.
  * J4.  pi is carried as a positive unknown `P`.  The program never evaluates it, and the
        identities are rational-function identities in P.  That the actual pi is the half
        turn is not needed for the arithmetic; it is needed only to read the answer pi/2.
  * J5.  The analytic steps themselves -- a definite-integral term former, FTC2, additivity,
        differentiation under the integral, integration by parts, Fubini, translation
        invariance of the mean, the triangle inequality for integrals, and exact pi -- are
        named `sorry`s, not assumed as axioms.

No float appears.  Every number is an exact integer or fraction.  No claim is weakened.
"""

import chemlean
from chemlean import *
from chemlean.certificates import _MOTIONS, _STEPS, _read_atoms
from chemlean.prover import Unknown

# The documented proof surface (chemlean docs/specs/certificates.md), for the barrier checks.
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
INTEGRAL_NAMES = ("integral", "integrate", "antiderivative", "quadrature", "primitive")
TYPE_NAMES = (
    "Function",
    "Set",
    "Map",
    "forall",
    "forall_",
    "proves",
    "provable",
    "derivable",
    "proof",
)

x = unknown("x")


# ---- The weight |P - s|: antiderivatives on the two halves. ----


@theorem
def the_weight_is_P_minus_s_on_the_first_half():
    """On s <= P, d/ds (P s - s^2/2) = P - s = |P - s|.

    The atom w is the absolute value of P - s: w >= 0 and w^2 = (P - s)^2.  With s <= P the
    sign is settled, so P - s = w.  The derivative is `change`'s exact chain rule along ds = 1,
    with P held fixed.
    """
    P, s, w = unknown("P"), unknown("s"), unknown("w")
    with given(
        P > 0,
        s <= P,
        w >= 0,
        w * w == (P - s) * (P - s),
        example=[P == 3, s == 1, w == 2],
    ):
        return show(change(P * s - s * s / 2, [(s, 1)]) == w)


@theorem
def the_weight_is_s_minus_P_on_the_second_half():
    """On s >= P, d/ds (s^2/2 - P s) = s - P = |P - s|.

    The same absolute-value atom, now on the other sign.  The antiderivative differs from the
    first half by a constant; that constant is irrelevant, because each half contributes its
    own definite integral.
    """
    P, s, w = unknown("P"), unknown("s"), unknown("w")
    with given(
        P > 0,
        s >= P,
        w >= 0,
        w * w == (s - P) * (s - P),
        example=[P == 3, s == 4, w == 1],
    ):
        return show(change(s * s / 2 - P * s, [(s, 1)]) == w)


@theorem
def the_two_pieces_meet_in_derivative_at_the_seam():
    """At s = P both derivative expressions are 0, which is |P - s| there.

    This is the seam arithmetic the sign split needs: the two half-primitives agree in
    derivative, so the two definite integrals add without a jump.
    """
    P, s = unknown("P"), unknown("s")
    with given(s == P, example=[P == 3, s == 3]):
        return show(change(P * s - s * s / 2, [(s, 1)]) == 0) and show(
            change(s * s / 2 - P * s, [(s, 1)]) == 0
        )


# ---- The weight integral: FTC2 endpoint arithmetic and the value P^2. ----


@theorem
def the_two_halves_of_the_weight_integral_are_each_half_P_squared():
    """The FTC2 endpoint arithmetic of the two halves.

    The first half is [P s - s^2/2]_0^P = P^2/2; the second is [s^2/2 - P s]_P^{2P} = P^2/2.
    Their sum is P^2, which is int_0^{2 pi} |pi - s| ds with P = pi.  Only the substitution of
    the endpoints is checked; the step from a primitive to the definite integral is the missing
    rule named below.
    """
    P = unknown("P")
    first = (P * P - P * P / 2) - (0 - 0)
    second = ((2 * P) * (2 * P) / 2 - P * (2 * P)) - (P * P / 2 - P * P)
    return show(first == P * P / 2) and show(second == P * P / 2) and show(first + second == P * P)


@theorem
def the_weight_takes_the_endpoint_values_zero_P_two_P():
    """|P - 0| = P, |P - P| = 0, |P - 2 P| = P.

    The three endpoint values are what the sign split substitutes.  The zero at the seam is
    the one that lets the two halves add cleanly.
    """
    P, w0, wp, w2 = unknown("P"), unknown("w0"), unknown("wp"), unknown("w2")
    with given(
        P > 0,
        w0 >= 0,
        w0 * w0 == P * P,
        wp >= 0,
        wp * wp == 0,
        w2 >= 0,
        w2 * w2 == P * P,
        example=[P == 3, w0 == 3, wp == 0, w2 == 3],
    ):
        return show(wp == 0) and show(w0 == w2)


@theorem
def the_normalisation_of_the_weight_integral_is_P_over_two():
    """(1/(2 P)) * P^2 = P/2, the exact factor that turns the weight integral into pi/2."""
    P = unknown("P")
    with given(P > 0, example=[P == 3]):
        return show((1 / (2 * P)) * (P * P) == P / 2)


# ---- Integration by parts: the boundary term and the interior mean term. ----


@theorem
def the_boundary_contribution_normalises_to_f():
    """The IBP boundary term is -2 P f; multiplied by -(1/(2 P)) it is f.

    The boundary values of the weight P - s are P at s = 0 and -P at s = 2 P; with the period
    f(g_{2 P} z) = f(g_0 z) = f they combine to -2 P f, not to zero.
    """
    P, f = unknown("P"), unknown("f")
    with given(P > 0, example=[P == 3, f == 5]):
        boundary = ((P - 2 * P) * f) - ((P - 0) * f)
        return show((-(1 / (2 * P))) * boundary == f)


@theorem
def the_interior_contribution_normalises_to_the_mean():
    """The IBP interior term is 2 P (A f); multiplied by -(1/(2 P)) it is -(A f)."""
    P, M = unknown("P"), unknown("M")
    with given(P > 0, example=[P == 3, M == 7]):
        interior = (2 * P) * M
        return show((-(1 / (2 * P))) * interior == -M)


@theorem
def the_boundary_and_the_zero_mean_give_exactly_f():
    """With A f = 0 the two contributions sum to f: d/ds (chi f)(g_s z) = f(g_s z).

    This is the exact scalar content of the integration by parts.  The boundary term gives f;
    the interior term gives -(A f), which the zero-mean hypothesis kills.
    """
    P, f, M = unknown("P"), unknown("f"), unknown("M")
    with given(P > 0, M == 0, example=[P == 3, f == 5, M == 0]):
        boundary = ((P - 2 * P) * f) - ((P - 0) * f)
        interior = (2 * P) * M
        return show((-(1 / (2 * P))) * (boundary + interior) == f)


@theorem
def a_zero_mean_kills_every_weighted_interior_value():
    """If A f = 0, then every weighted interior value (P - s) A f is 0."""
    P, s, M = unknown("P"), unknown("s"), unknown("M")
    with given(P > 0, M == 0, example=[P == 3, s == 1, M == 0]):
        return show((P - s) * M == 0)


@theorem
def the_circle_mean_of_the_primitive_reproduces_the_mean_of_f():
    """(1/(2 P)) * (2 P) = 1: the inner circle average reproduces A f at each s.

    This is the scalar content of the Fubini step in A chi f = 0; the swap of the two circle
    integrals and the translation invariance are part of the missing rule.
    """
    P = unknown("P")
    with given(P > 0, example=[P == 3]):
        return show((1 / (2 * P)) * (2 * P) == 1)


# ---- The bound: the exact sup-norm constant. ----


@theorem
def the_bound_constant_is_P_over_two():
    """(1/(2 P)) * P^2 * a = (P/2) a: the exact sup-norm constant of |chi f| <= (pi/2) a."""
    P, a = unknown("P"), unknown("a")
    with given(P > 0, a >= 0, example=[P == 3, a == 2]):
        return show((1 / (2 * P)) * (P * P) * a == (P / 2) * a)


# ---- The tool boundary: the running prover has no integral term former. ----


def _message(call):
    """The message of the error a call raises, or an empty string if it raises none."""
    try:
        call()
    except Exception as error:
        return str(error)
    return ""


def _ball(value):
    """Whether this value carries an error bound, so it is inexact."""
    return getattr(value, "ball", None) is not None


@theorem
def the_vocabulary_has_no_integral_name():
    """No name in `chemlean.__all__` is an integral, an antiderivative or a primitive."""
    surface = set(chemlean.__all__)
    return all(name not in surface for name in INTEGRAL_NAMES)


@theorem
def the_proof_surface_has_no_integral_step():
    """`_STEPS` and `_MOTIONS` in the running module equal the documented proof surface."""
    return set(_STEPS) == DOCUMENTED_STEPS and tuple(_MOTIONS) == DOCUMENTED_MOTIONS


@theorem
def the_atom_reader_knows_no_integral_atom():
    """`_read_atoms` refuses an atom of kind `integral`: "nothing is known of atoms ..."."""
    message = _message(lambda: _read_atoms([{"integral": []}]))
    return "nothing is known of atoms of the kind integral" in message


@theorem
def an_unknown_is_one_number_not_a_function():
    """An atom is a single real number; there is no function type to hold f or chi f."""
    return Unknown.as_quantity(x) is None and type(x).__name__ == "Unknown"


@theorem
def the_vocabulary_has_no_function_or_quantifier_name():
    """No name in `chemlean.__all__` is a function type, a set, or a quantifier."""
    surface = set(chemlean.__all__)
    return all(name not in surface for name in TYPE_NAMES)


@theorem
def pi_carries_an_error_in_chemlean():
    """`chemlean.pi` is an inexact quantity, not an exact fraction, so it cannot name 2 pi."""
    return _ball(chemlean.pi)


# ---- The four open steps, and the assembled obligation. ----


@theorem
def sorry_the_weight_integral_is_P_squared():
    """int_0^{2 P} |P - s| ds = P^2, with P = pi.

    Missing certificate: a definite-integral term former, FTC2 on each of the two sign pieces,
    additivity at the split s = P, and exact pi.  The antiderivatives, the seam and the
    endpoint arithmetic are checked above; the integral equality itself cannot be written in
    chemlean.
    """
    return sorry(
        "int_0^{2 pi} |pi - s| ds = pi^2 needs a definite-integral term former, FTC2 on "
        "each sign piece, additivity at s = pi, and an exact pi"
    )


@theorem
def sorry_the_primitive_differentiates_to_f():
    """d/ds (chi f)(g_s z) = f(g_s z).

    Missing certificate: the integral term former for chi f, differentiation under the
    integral sign for C^1 f, integration by parts on [0, 2 pi], periodicity g_{2 pi} = id, and
    the zero mean A f = 0.  The boundary and interior coefficients are checked above.
    """
    return sorry(
        "d/ds (chi f)(g_s z) = f(g_s z) needs an integral term former, differentiation "
        "under the integral for C^1 f, integration by parts with g_{2 pi} = id, and A f = 0"
    )


@theorem
def sorry_the_primitive_has_zero_mean():
    """A chi f = 0.

    Missing certificate: the integral term former, Fubini for the two circle integrals,
    translation invariance of the mean, and A f = 0.
    """
    return sorry(
        "A chi f = 0 needs an integral term former, Fubini for the two circle integrals, "
        "translation invariance of the mean, and A f = 0"
    )


@theorem
def sorry_the_primitive_bound_is_pi_over_two():
    """|chi f| <= (pi/2) a, the exact bound with no loss of width.

    Missing certificate: the integral term former, the triangle inequality |int f| <= int |f|,
    monotonicity of the integral, the sup bound |f| <= a, and the weight integral P^2.  The
    normalisation and the constant are checked above.
    """
    return sorry(
        "|chi f| <= (pi/2) a needs an integral term former, |int f| <= int |f|, "
        "monotonicity, the sup bound |f| <= a, and int_0^{2 pi} |pi - s| ds = pi^2"
    )


@theorem
def the_primitive_obligation_assembled():
    """The obligation P1-P3, assembled from the checked kernel and the four open steps.

    Everything except the four steps that need an integral term former is proved above.  This
    theorem states the whole obligation, so `--sorries` reports exactly the four open steps and
    no fifth obligation hides between them.
    """
    return (
        the_weight_is_P_minus_s_on_the_first_half()
        and the_weight_is_s_minus_P_on_the_second_half()
        and the_two_pieces_meet_in_derivative_at_the_seam()
        and the_two_halves_of_the_weight_integral_are_each_half_P_squared()
        and the_weight_takes_the_endpoint_values_zero_P_two_P()
        and the_normalisation_of_the_weight_integral_is_P_over_two()
        and the_boundary_contribution_normalises_to_f()
        and the_interior_contribution_normalises_to_the_mean()
        and the_boundary_and_the_zero_mean_give_exactly_f()
        and a_zero_mean_kills_every_weighted_interior_value()
        and the_circle_mean_of_the_primitive_reproduces_the_mean_of_f()
        and the_bound_constant_is_P_over_two()
        and the_vocabulary_has_no_integral_name()
        and the_proof_surface_has_no_integral_step()
        and the_atom_reader_knows_no_integral_atom()
        and an_unknown_is_one_number_not_a_function()
        and the_vocabulary_has_no_function_or_quantifier_name()
        and pi_carries_an_error_in_chemlean()
        and sorry_the_weight_integral_is_P_squared()
        and sorry_the_primitive_differentiates_to_f()
        and sorry_the_primitive_has_zero_mean()
        and sorry_the_primitive_bound_is_pi_over_two()
    )
