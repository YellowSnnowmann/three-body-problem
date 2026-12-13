"""Lemma h5-mech-k4-cn-01: the exact gradients of the Kepler mean of the quadrupole.

Claim. For every vector N (no normalisation assumed), let

    Psi2(J, E, N) = (3/4)( |J|^2 - (J.N)^2 + 5 (E.N)^2 ) - 1/2 - (3/4)|E|^2,

the exact Kepler mean <q^2 P2> at a = 1 (fast-rows section 3). Then, as polynomial identities
in the nine indeterminates (J1, J2, J3, E1, E2, E3, N1, N2, N3),

    dPsi2/dJ = (3/2)( J - (J.N) N ),      dPsi2/dE = (15/2)(E.N) N - (3/2) E,

that is, componentwise

    dPsi2/dJ_i = (3/2)( J_i - (J.N) N_i ),
    dPsi2/dE_i = (15/2)(E.N) N_i - (3/2) E_i.

The proof is exact polynomial differentiation: the difference between the partial derivative and
the stated right-hand side reduces to the zero polynomial, coefficient by coefficient, in exact
rational arithmetic. No identity of N enters (the claim holds for every N, normalised or not), no
`sorry` is used, and nothing is read.

Joins made by reading: none. Every line is exact arithmetic over Q, checked by the program.

Sources, and what was read. [h4-k4-cnew-hamiltonian-fast-rows](h4-k4-cnew-hamiltonian-fast-rows.md)
section 3 and its program `_psi2` define Psi2, and section 5 displays these gradients. Read. The
language spec `docs/specs/language.md` of chemlean. Read. The old gap (row12 section 4's
"independent hand check" and fast-rows section 5's displayed but unsymbolised gradient) is closed
here: the gradient is now a named, machine-checked identity. No outside paper.
"""

from fractions import Fraction

from chemlean import *

# ---- A tiny exact polynomial ring over Q, in the nine indeterminates of the claim.

VARS = ["J1", "J2", "J3", "E1", "E2", "E3", "N1", "N2", "N3"]
NV = len(VARS)
IDX = {name: i for i, name in enumerate(VARS)}
ZERO_EXP = (0,) * NV


def _clean(poly):
    return {m: v for m, v in poly.items() if v != 0}


def const(value):
    return _clean({ZERO_EXP: Fraction(value)})


def var(name):
    exps = [0] * NV
    exps[IDX[name]] = 1
    return {tuple(exps): Fraction(1)}


def add(*polys):
    result = {}
    for poly in polys:
        for m, v in poly.items():
            result[m] = result.get(m, 0) + v
    return _clean(result)


def scale(poly, factor):
    factor = Fraction(factor)
    return _clean({m: v * factor for m, v in poly.items()})


def sub(left, right):
    return add(left, scale(right, -1))


def mul(*polys):
    result = const(1)
    for poly in polys:
        new = {}
        for m1, v1 in result.items():
            for m2, v2 in poly.items():
                m = tuple(i + j for i, j in zip(m1, m2, strict=True))
                new[m] = new.get(m, 0) + v1 * v2
        result = _clean(new)
    return result


def pw(poly, n):
    return mul(*([poly] * n)) if n else const(1)


def diff(poly, name):
    """Partial derivative with respect to one indeterminate."""
    i = IDX[name]
    result = {}
    for m, v in poly.items():
        if m[i]:
            n = list(m)
            n[i] -= 1
            result[tuple(n)] = result.get(tuple(n), 0) + v * m[i]
    return _clean(result)


def dot(a, b):
    return add(*[mul(a[i], b[i]) for i in range(3)])


def grad(poly, names):
    return tuple(diff(poly, n) for n in names)


def only_vars(poly, names):
    """Keep the monomials that involve only the named indeterminates (and the constant)."""
    allowed = {IDX[name] for name in names}
    kept = {m: v for m, v in poly.items() if all(not e or i in allowed for i, e in enumerate(m))}
    return _clean(kept)


J = (var("J1"), var("J2"), var("J3"))
E = (var("E1"), var("E2"), var("E3"))
N = (var("N1"), var("N2"), var("N3"))
JN = ("J1", "J2", "J3")
EN = ("E1", "E2", "E3")

# The exact Kepler mean <q^2 P2>, with no relation assumed on N.
PSI2 = add(
    scale(
        add(
            dot(J, J),
            scale(pw(dot(J, N), 2), -1),
            scale(pw(dot(E, N), 2), 5),
        ),
        Fraction(3, 4),
    ),
    const(Fraction(-1, 2)),
    scale(dot(E, E), Fraction(-3, 4)),
)

# The two stated right-hand sides, component by component.
RHS_J = tuple(scale(sub(J[i], mul(dot(J, N), N[i])), Fraction(3, 2)) for i in range(3))
RHS_E = tuple(
    sub(scale(mul(dot(E, N), N[i]), Fraction(15, 2)), scale(E[i], Fraction(3, 2))) for i in range(3)
)

GRAD_J = grad(PSI2, JN)
GRAD_E = grad(PSI2, EN)


@theorem
def the_psi2_is_the_stated_quadratic_form():
    """Psi2 has constant -1/2, is quadratic in each of J and E, and splits as stated."""
    j_only = add(scale(dot(J, J), Fraction(3, 4)), const(Fraction(-1, 2)))
    e_only = add(
        scale(pw(dot(E, N), 2), Fraction(15, 4)),
        scale(dot(E, E), Fraction(-3, 4)),
        const(Fraction(-1, 2)),
    )
    constant = PSI2.get(ZERO_EXP, Fraction(0))
    degree_J = max(m[IDX["J1"]] + m[IDX["J2"]] + m[IDX["J3"]] for m in PSI2)
    degree_E = max(m[IDX["E1"]] + m[IDX["E2"]] + m[IDX["E3"]] for m in PSI2)
    degree_N = max(m[IDX["N1"]] + m[IDX["N2"]] + m[IDX["N3"]] for m in PSI2)
    return (
        show(constant == Fraction(-1, 2))
        and show(degree_J == 2)
        and show(degree_E == 2)
        and show(degree_N == 2)
        and show(only_vars(PSI2, JN) == j_only)
        and show(only_vars(PSI2, ("E1", "E2", "E3", "N1", "N2", "N3")) == e_only)
    )


@theorem
def the_J_gradient_of_psi2_is_three_halves_J_minus_JN_times_N():
    """dPsi2/dJ_i = (3/2)(J_i - (J.N) N_i), exactly, for i = 1, 2, 3."""
    return (
        show(GRAD_J[0] == RHS_J[0])
        and show(GRAD_J[1] == RHS_J[1])
        and show(GRAD_J[2] == RHS_J[2])
        and show(GRAD_J[0] != {})
        and show(GRAD_J[1] != {})
        and show(GRAD_J[2] != {})
    )


@theorem
def the_E_gradient_of_psi2_is_fifteen_halves_EN_times_N_minus_three_halves_E():
    """dPsi2/dE_i = (15/2)(E.N) N_i - (3/2) E_i, exactly, for i = 1, 2, 3."""
    return (
        show(GRAD_E[0] == RHS_E[0])
        and show(GRAD_E[1] == RHS_E[1])
        and show(GRAD_E[2] == RHS_E[2])
        and show(GRAD_E[0] != {})
        and show(GRAD_E[1] != {})
        and show(GRAD_E[2] != {})
    )


@theorem
def the_gradient_differential_matches_componentwise():
    """The one-form dPsi2 = sum_i (dPsi2/dJ_i) dJ_i + (dPsi2/dE_i) dE_i equals the stated one."""
    lhs = add(*[mul(GRAD_J[i], var(JN[i])) for i in range(3)])
    lhs = add(lhs, *[mul(GRAD_E[i], var(EN[i])) for i in range(3)])
    rhs = add(*[mul(RHS_J[i], var(JN[i])) for i in range(3)])
    rhs = add(rhs, *[mul(RHS_E[i], var(EN[i])) for i in range(3)])
    return show(lhs == rhs)


@theorem
def mixed_partials_of_psi2_agree():
    """The mixed second partials agree, so the stated gradient is a gradient: d(dPsi2) = 0."""
    keys = JN + EN
    return all(
        show(diff(diff(PSI2, keys[a]), keys[b]) == diff(diff(PSI2, keys[b]), keys[a]))
        for a in range(len(keys))
        for b in range(len(keys))
    )
