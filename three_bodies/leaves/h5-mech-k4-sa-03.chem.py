"""Lemma h5-mech-k4-sa-03: the circle-mean identity A{K,G} = {K, A G}.

Obligation (h4-k4-cnew-row12-hamiltonian-derivation.md section 7, the S-avg sorry;
h4-k4-cnew-hamiltonian-fast-rows.md JA; r2-g5-second-order-averaging.md sections 2-3).  Let
phi_t be the flow of a canonical (Hamiltonian) system, and let the circle mean of a function G be

    A G = (1/2 pi) int_0^{2 pi} G(phi_t) dt.

Let K be a first integral of the flow: K(phi_t) = K for every t.  Then

    A{K,G} = {K, A G}

for every G, where {.,.} is the Poisson bracket.

This program CANNOT prove that statement.  chemlean has no function type, no flow, no pullback,
no Poisson bracket and no integral, so neither A G nor {K,G} is a term of the language.  The
markdown beside this file gives the complete paper proof and the precise certificate a chemlean
pull request must add.  What this program does check, exactly, with no float and no sorry:

  1. the absence, by inspecting the running chemlean surface (atom kinds, steps, rules, names);
  2. the algebraic slice the mean step needs: the bracket is bilinear, a derivation in its second
     argument, skew-symmetric, and kills constants, checked exhaustively on monomial bases and on
     large exact coefficient instances;
  3. a nondegenerate exact model of the whole identity on R^4 with the standard bracket: the flow
     rotates the first plane, the circle mean is the actual integral above (computed in closed
     form), and K = x2 and K = x2^2 + y2^2 are independent first integrals.  The identity is
     checked exactly for every monomial G up to degree 3, and on 8 of 35 of those monomials both
     sides are nonzero, so the check is not the trivial 0 = 0 of the 2-D case;
  4. the consequence used by the averaging: if A F = 0 then A{K,F} = {K,A F} = 0.

No `sorry`, no float, no new rule, no claim bent.  Nothing here is evidence for a three-body
claim; the S-avg (JA) step stays open.

Joins by reading, which no program here checks (also listed in the markdown):
  R0  the running chemlean is the editable checkout named by pyproject.toml; this program checks
      the running module's surfaces, not the text of a specification;
  R1  `_STEPS`, `_MOTIONS` and the nine rule names are the language's whole proof and statement
      surface; the program checks them against the documented finite lists;
  R2  the paper proof in the markdown, and the claim that the R^4 model is an instance of it
      with the actual integral.  The gap between the model and the general statement is the
      missing rule, not something this program closes.
"""

from fractions import Fraction
from math import comb

import chemlean
from chemlean import *
from chemlean.certificates import _MOTIONS, _STEPS, _read_atoms
from chemlean.prover import Unknown

# ---------------------------------------------------------------- a small exact polynomial ring
#
# Four indeterminates x1, y1, x2, y2 with rational coefficients.  A polynomial is a dictionary
# from exponent tuples (a, b, c, d) to Fraction.  The standard bracket on R^4 is
#
#     {f, g} = f_x1 g_y1 - f_y1 g_x1 + f_x2 g_y2 - f_y2 g_x2.
#
# The flow phi_t rotates the (x1, y1) plane by t, and leaves (x2, y2) fixed.  Its circle mean is
# computed exactly from the integral of cos^m t sin^n t over [0, 2 pi].  All arithmetic is exact.


def _clean(poly):
    return {m: c for m, c in poly.items() if c != 0}


def add(*polys):
    total = {}
    for poly in polys:
        for m, c in poly.items():
            total[m] = total.get(m, Fraction(0)) + c
    return _clean(total)


def scale(poly, factor):
    factor = Fraction(factor)
    return _clean({m: c * factor for m, c in poly.items()})


def mul(*polys):
    total = {ZERO: Fraction(1)}
    for poly in polys:
        new = {}
        for m, c in total.items():
            for n, d in poly.items():
                e = tuple(i + j for i, j in zip(m, n, strict=True))
                new[e] = new.get(e, Fraction(0)) + c * d
        total = _clean(new)
    return total


def sub(left, right):
    return add(left, scale(right, -1))


def diff(poly, i):
    """Partial derivative with respect to the i-th indeterminate."""
    out = {}
    for m, c in poly.items():
        if m[i]:
            n = list(m)
            n[i] -= 1
            n = tuple(n)
            out[n] = out.get(n, Fraction(0)) + c * m[i]
    return _clean(out)


def poisson(f, g):
    first = sub(mul(diff(f, 0), diff(g, 1)), mul(diff(f, 1), diff(g, 0)))
    second = sub(mul(diff(f, 2), diff(g, 3)), mul(diff(f, 3), diff(g, 2)))
    return add(first, second)


ZERO = (0, 0, 0, 0)


def mono(a=0, b=0, c=0, d=0):
    return {(a, b, c, d): Fraction(1)}


def basis(maximum):
    """Every monomial x1^a y1^b x2^c y2^d of total degree at most `maximum`."""
    out = []
    for a in range(maximum + 1):
        for b in range(maximum + 1 - a):
            for c in range(maximum + 1 - a - b):
                for d in range(maximum + 1 - a - b - c):
                    out.append(mono(a, b, c, d))
    return out


X1, Y1, X2, Y2 = mono(1), mono(0, 1), mono(0, 0, 1), mono(0, 0, 0, 1)
ONE = mono()
H = scale(add(mul(X1, X1), mul(Y1, Y1)), Fraction(1, 2))


def _double_factorial(n):
    """n!! for an even n >= 0, with (-1)!! = 1."""
    result = 1
    for k in range(n, 0, -2):
        result *= k
    return result


def _circle_integral(m, n):
    """(1/2 pi) int_0^{2 pi} cos^m(t) sin^n(t) dt, exactly."""
    if m % 2 or n % 2:
        return Fraction(0)
    return Fraction(_double_factorial(m - 1) * _double_factorial(n - 1), _double_factorial(m + n))


def mean_rot(poly):
    """The circle mean of `poly` under the rotation of the (x1, y1) plane, exactly.

    Expand x1 -> x1 cos t - y1 sin t and y1 -> x1 sin t + y1 cos t in every monomial, then
    integrate each cos^m(t) sin^n(t) coefficient over one full turn.
    """
    out = {}
    for (a, b, c, d), coefficient in poly.items():
        for i in range(a + 1):
            for j in range(b + 1):
                sign = (-1) ** (a - i)
                weight = coefficient * comb(a, i) * comb(b, j) * sign
                averaged = _circle_integral(i + b - j, a - i + j)
                if weight and averaged:
                    e = (i + j, a + b - i - j, c, d)
                    out[e] = out.get(e, Fraction(0)) + weight * averaged
    return _clean(out)


def compose_quarter_turn(poly):
    """Substitute (x1, y1) -> (-y1, x1): the flow at t = pi/2."""
    out = {}
    for (a, b, c, d), coefficient in poly.items():
        e = (b, a, c, d)
        out[e] = out.get(e, Fraction(0)) + coefficient * (-1) ** a
    return _clean(out)


def angular(poly):
    """The derivative along the rotation of the first plane: x1 d/dy1 - y1 d/dx1."""
    return sub(mul(X1, diff(poly, 1)), mul(Y1, diff(poly, 0)))


# ---------------------------------------------------------------- names the language lacks

MEAN_NAMES = (
    "mean",
    "average",
    "flow",
    "flow_map",
    "pullback",
    "pushforward",
    "compose_flow",
    "integral",
    "integrate",
    "poisson",
    "bracket",
    "lie_bracket",
    "first_integral",
    "canonical",
    "symplectic",
    "hamiltonian",
    "vector_field",
    "derivative",
    "gradient",
)
TYPE_NAMES = (
    "Function",
    "Map",
    "Flow",
    "Set",
    "forall",
    "forall_",
    "continuous",
    "continuous_on",
    "smooth",
    "C1",
    "differentiable",
    "integrable",
)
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
    try:
        call()
    except Exception as error:
        return str(error)
    return ""


def _error_name(call):
    try:
        call()
    except Exception as error:
        return type(error).__name__
    return ""


@theorem
def the_vocabulary_has_no_flow_mean_bracket_or_function_name():
    """No name in `chemlean.__all__` denotes a flow, a mean, a bracket or a function type."""
    surface = set(chemlean.__all__)
    return all(name not in surface for name in (*MEAN_NAMES, *TYPE_NAMES))


@theorem
def the_atom_kinds_are_three_and_refuse_a_flow_or_mean_atom():
    """`_read_atoms` reads only an unknown, a root and an inverse; a flow or mean atom is refused.

    A formula is a polynomial in these atoms (certificates.py:134 `_read_atoms`; the refusal is
    certificates.py:146).  So `A G` and `{K, G}` are not terms: no atom kind holds them, and
    there is no binder for the flow parameter or the integration variable.
    """
    read = _read_atoms([{"name": "a"}, {"root": [["1", []]]}, {"inverse": [["1", []]]}])
    kinds = [atom.kind for atom in read]
    refused_flow = _message(lambda: _read_atoms([{"flow": []}]))
    refused_mean = _message(lambda: _read_atoms([{"mean": []}]))
    return (
        kinds == ["unknown", "root", "inverse"]
        and "nothing is known of atoms of the kind flow" in refused_flow
        and "nothing is known of atoms of the kind mean" in refused_mean
    )


@theorem
def the_step_and_rule_sets_are_exactly_the_documented_ones():
    """`_STEPS`, `_MOTIONS` and the rule dispatch are exactly the documented lists, no mean rule.

    The nine rule names are read off the dispatch's own key tuple in `_check.__code__` (the dict
    literal at certificates.py:704), and behaviourally: `_check` accepts each documented rule and
    refuses an unknown one with "there is no rule ...".  So the dispatch has no hidden mean, flow or
    bracket rule beyond the documented nine.
    """
    from types import SimpleNamespace

    from chemlean import certificates
    from chemlean.certificates import _check

    key_tuples = [c for c in _check.__code__.co_consts if isinstance(c, tuple)]
    dispatched = set(key_tuples[0]) if len(key_tuples) == 1 else set()

    def accepts(rule):
        try:
            _check(SimpleNamespace(rule=rule), {}, [])
        except Exception as error:
            return "there is no rule" not in str(error)
        return True

    return (
        set(_STEPS) == DOCUMENTED_STEPS
        and tuple(_MOTIONS) == DOCUMENTED_MOTIONS
        and dispatched == set(DOCUMENTED_RULES)
        and all(hasattr(certificates, f"_check_{name}") for name in DOCUMENTED_RULES)
        and all(accepts(name) for name in DOCUMENTED_RULES)
        and not any(accepts(name) for name in ("mean", "flow", "bracket", "pullback", "poisson"))
        and not any(
            word in ("mean", "flow", "bracket", "pullback", "poisson")
            for word in (*DOCUMENTED_STEPS, *DOCUMENTED_RULES, *DOCUMENTED_MOTIONS)
        )
    )


@theorem
def an_unknown_is_one_number_and_there_is_no_function_type():
    """`unknown` is one real number, not a function; there is no flow, C^1 or continuity type."""
    surface = set(chemlean.__all__)
    return (
        Unknown.as_quantity(unknown("x")) is None
        and type(unknown("y")).__name__ == "Unknown"
        and all(name not in surface for name in TYPE_NAMES)
    )


@theorem
def there_is_no_flow_mean_or_bracket_name_to_call():
    """`mean`, `flow` and `bracket` are undefined names: a NameError, not a value."""
    return (
        _error_name(lambda: mean(unknown("G"))) == "NameError"
        and _error_name(lambda: flow(unknown("phi"))) == "NameError"
        and _error_name(lambda: bracket(unknown("K"), unknown("G"))) == "NameError"
    )


# ---------------------------------------------------------------- the algebraic slice
#
# The mean step uses only that the bracket is linear in each argument, a derivation in its
# second argument, skew-symmetric, and zero on constants.  These identities are checked here on
# every monomial pair up to degree 3, and on large exact coefficient instances.  The bracket is
# defined by the displayed formula, so they are consequences of differentiation; the program
# checks them exactly rather than quoting the formula.


@theorem
def the_bracket_is_bilinear_on_every_monomial_pair_up_to_degree_three():
    """{K, aG + bH} = a{K,G} + b{K,H} and {aF + bG, H} = a{F,H} + b{G,H}, exactly."""
    a, b = Fraction(2, 3), Fraction(-5, 2)
    everything = basis(3)
    return all(
        show(
            poisson(f, add(scale(g, a), scale(h, b)))
            == add(scale(poisson(f, g), a), scale(poisson(f, h), b))
        )
        and show(
            poisson(add(scale(f, a), scale(g, b)), h)
            == add(scale(poisson(f, h), a), scale(poisson(g, h), b))
        )
        for f in everything
        for g in everything
        for h in everything
    )


@theorem
def the_bracket_is_a_derivation_in_its_second_argument_on_monomials():
    """{K, G H} = {K,G} H + G {K,H} for every monomial triple up to degree 3, exactly."""
    everything = basis(3)
    return all(
        show(poisson(f, mul(g, h)) == add(mul(poisson(f, g), h), mul(g, poisson(f, h))))
        for f in everything
        for g in everything
        for h in everything
    )


@theorem
def the_bracket_is_skew_symmetric_and_kills_constants_on_monomials():
    """{F,G} = -{G,F}, {F,1} = 0 and {1,G} = 0 for every monomial up to degree 3."""
    everything = basis(3)
    skew = all(
        show(poisson(f, g) == scale(poisson(g, f), -1)) for f in everything for g in everything
    )
    constants = all(show(poisson(f, ONE) == {}) and show(poisson(ONE, f) == {}) for f in everything)
    return skew and constants


@theorem
def a_large_exact_instance_of_the_bilinear_slice():
    """One nonzero exact instance with coefficients in Q, so the checks are not all zero."""
    f = add(mul(X1, mul(X1, Y2)), scale(mul(X1, mul(X2, Y2)), Fraction(-7, 3)), scale(Y1, 5))
    g = add(mul(Y2, mul(Y2, X2)), scale(mul(X1, Y1), Fraction(4, 5)), ONE)
    h = add(scale(mul(mul(X1, X2), mul(Y1, Y2)), Fraction(3, 7)), scale(X2, -2), Y2)
    a, b = Fraction(11, 4), Fraction(-3, 8)
    lhs = poisson(f, add(scale(g, a), scale(h, b)))
    rhs = add(scale(poisson(f, g), a), scale(poisson(f, h), b))
    return show(lhs != {}) and show(lhs == rhs)


# ---------------------------------------------------------------- the exact R^4 model
#
# The rotation of the first plane is the Hamiltonian flow of H = (x1^2 + y1^2)/2.  K = x2 and
# K = x2^2 + y2^2 are first integrals of that flow, independent of H, so {K,.} is not the flow
# derivative and the identity is not the trivial mean of a total derivative.  In two dimensions
# every first integral is a function of the Hamiltonian, so a 4-D model is the smallest one that
# is not degenerate.


@theorem
def the_first_plane_rotation_is_the_hamiltonian_flow_of_half_the_radius_squared():
    """{H, G} = x1 dG/dy1 - y1 dG/dx1 for every monomial G up to degree 4, exactly."""
    return all(show(poisson(H, g) == angular(g)) for g in basis(4))


@theorem
def the_quarter_turn_preserves_the_bracket_on_monomial_pairs():
    """{F o R, G o R} = {F,G} o R for every monomial pair up to degree 3, with R the pi/2 turn."""
    everything = basis(3)
    return all(
        show(
            poisson(compose_quarter_turn(f), compose_quarter_turn(g))
            == compose_quarter_turn(poisson(f, g))
        )
        for f in everything
        for g in everything
    )


@theorem
def the_independent_first_integrals_are_fixed_by_the_flow():
    """K = x2 and K = x2^2 + y2^2 are invariant under the quarter turn and commute with H."""
    k2 = add(mul(X2, X2), mul(Y2, Y2))
    return (
        show(compose_quarter_turn(X2) == X2)
        and show(compose_quarter_turn(k2) == k2)
        and show(poisson(H, X2) == {})
        and show(poisson(H, k2) == {})
    )


@theorem
def the_circle_mean_of_the_model_flow_is_linear_and_normalised():
    """A 1 = 1, A x1 = 0, A x1 y1 = 0, A x1^2 = (x1^2 + y1^2)/2, exactly (the true integral)."""
    return (
        show(mean_rot(ONE) == ONE)
        and show(mean_rot(X1) == {})
        and show(mean_rot(mul(X1, Y1)) == {})
        and show(mean_rot(mul(X1, X1)) == scale(add(mul(X1, X1), mul(Y1, Y1)), Fraction(1, 2)))
    )


@theorem
def the_continuous_mean_identity_for_K_equals_x2():
    """A{x2, G} = {x2, A G} for every monomial G up to degree 3, with A the exact integral."""
    return all(show(mean_rot(poisson(X2, g)) == poisson(X2, mean_rot(g))) for g in basis(3))


@theorem
def the_continuous_mean_identity_for_K_equals_x2_squared_plus_y2_squared():
    """A{K, G} = {K, A G} for K = x2^2 + y2^2 and every monomial G up to degree 3, exactly."""
    k = add(mul(X2, X2), mul(Y2, Y2))
    return all(show(mean_rot(poisson(k, g)) == poisson(k, mean_rot(g))) for g in basis(3))


@theorem
def the_mean_identity_is_not_trivial_on_the_model():
    """On G = x1^2 y2 and G = x1^2 x2 y2 both sides are nonzero and equal.

    The 2-D rotation with K = |x|^2 is degenerate: {K, G} is the flow derivative of G, whose mean
    is always zero.  These two instances show the 4-D model is not that case.
    """
    g1 = mul(mul(X1, X1), Y2)
    g2 = mul(mul(X1, X1), mul(X2, Y2))
    g3 = mul(mul(X1, X1), Y2)
    left1, right1 = mean_rot(poisson(X2, g1)), poisson(X2, mean_rot(g1))
    left2, right2 = mean_rot(poisson(X2, g2)), poisson(X2, mean_rot(g2))
    left3 = mean_rot(poisson(add(mul(X2, X2), mul(Y2, Y2)), g3))
    right3 = poisson(add(mul(X2, X2), mul(Y2, Y2)), mean_rot(g3))
    return (
        show(left1 != {})
        and show(left1 == right1)
        and show(left2 != {})
        and show(left2 == right2)
        and show(left3 != {})
        and show(left3 == right3)
    )


@theorem
def the_mean_bracket_vanishes_when_the_second_argument_has_zero_mean():
    """If A F = 0 then A{K,F} = {K,A F} = 0, on a nondegenerate zero-mean generator.

    This is A{rho B, G_s} = 0 whenever A G_s = 0, with K = rho B the invariant first integral and
    F = G_s the zero-mean generator.  Checked exactly with K = x2 and
    F = ((x1^2 - y1^2)/2) y2, for which A F = 0 but {K,F} = (x1^2 - y1^2)/2 is not zero, so the
    instance is not the degenerate case {K,F} = 0.
    """
    f = mul(scale(sub(mul(X1, X1), mul(Y1, Y1)), Fraction(1, 2)), Y2)
    mean_f = mean_rot(f)
    bracket_kf = poisson(X2, f)
    left = mean_rot(bracket_kf)
    right = poisson(X2, mean_f)
    return (
        show(mean_f == {}) and show(bracket_kf != {}) and show(left == {}) and show(left == right)
    )


@theorem
def the_second_slot_step_needs_the_invariant_in_the_second_slot():
    """The false step {A rho B, G_s} = {rho B, A G_s} is exhibited and refuted in the model.

    The second-slot form A{F,K} = {A F,K} needs K invariant.  Applying it with F = rho B and
    K = G_s is invalid because G_s is not invariant.  With rho B = x2 and
    G_s = ((x1^2 - y1^2)/2) y2 we have A G_s = 0 and A{rho B, G_s} = 0, but
    {A rho B, G_s} = {x2, G_s} = (x1^2 - y1^2)/2 is not zero.  So the first-slot form (K = rho B
    invariant, G = G_s) is the correct route used in section 4, not this second-slot step.
    """
    f = mul(scale(sub(mul(X1, X1), mul(Y1, Y1)), Fraction(1, 2)), Y2)
    correct = mean_rot(poisson(X2, f))
    wrong = poisson(mean_rot(X2), f)
    return (
        show(mean_rot(X2) == X2)
        and show(mean_rot(f) == {})
        and show(correct == {})
        and show(wrong != {})
        and show(correct != wrong)
    )


# ---------------------------------------------------------------- the circular route


@theorem
def a_declared_rate_is_restated_not_derived():
    """For any formula G and any rate R, `change(G, [(G, R)])` is R, not a proof of anything.

    This is the trap the missing rule must avoid: declaring the mean of a bracket, or the rate
    of an unknown, to be the conclusion only restates the declaration.
    """
    g, r = unknown("G"), unknown("R")
    return show(change(g, [(g, r)]) == r)


@theorem
def an_undeclared_unknown_does_not_change():
    """An unknown with no declared rate is constant, so `change` cannot derive a mean or a flow."""
    g = unknown("G")
    return show(change(g, []) == 0)
