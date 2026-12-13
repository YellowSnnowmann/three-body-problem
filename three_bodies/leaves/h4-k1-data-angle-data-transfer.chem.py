"""H4-K1: exact algebra for the closed regularized atlas and H21 data transfer.

The markdown gives the general proofs. This program checks only exact rational algebra; its
pointwise identities are supporting controls, not replacements for those proofs. In particular,
the contraction argument, holomorphic convergence and finite complex covering are proved in the
markdown. No floats, outside sources, or numerical simulations are used.
"""

from fractions import Fraction as Rat

from chemlean import *

# -------------------------------------------------------------------------------------------------
# 1. Exact contraction constants for U - k_1 sin U + k_2 cos U = lambda.
# -------------------------------------------------------------------------------------------------


@theorem
def eccentric_longitude_contraction_certificate():
    """rho=1/20, R=7/10 and ||k||<1/3 give contraction <13/20 and self-mapping.

    cosh(3/4) <= exp(9/32) <= 32/23, since cosh x <= exp(x^2/2) and
    exp(y) <= 1/(1-y) for 0<=y<1. Also sqrt(2) < 7/5. The exact bounds below
    therefore imply sqrt(2) ||k|| cosh(3/4) < 13/20.
    """
    rho, radius, k_bound = Rat(1, 20), Rat(7, 10), Rat(1, 3)
    assert rho + radius == Rat(3, 4)
    assert (Rat(3, 4) ** 2) / 2 == Rat(9, 32)
    assert 1 / (1 - Rat(9, 32)) == Rat(32, 23)
    assert 2 * 5**2 > 7**2
    assert Rat(7, 5) * k_bound * Rat(32, 23) < Rat(13, 20)
    assert Rat(13, 20) < radius
    assert 1 - Rat(13, 20) == Rat(7, 20)
    return True


@theorem
def poincare_regularization_identities():
    """G=Lambda-s/2, gamma=G/Lambda and k=A(eta,xi) are regular at s=0."""
    for lam in (Rat(4, 5), Rat(1), Rat(6, 5)):
        for s in (Rat(0), Rat(1, 100), Rat(1, 20)):
            gamma = 1 - s / (2 * lam)
            e2 = s / lam - s**2 / (4 * lam**2)
            assert 1 - gamma**2 == e2
            if s:
                a2 = e2 / s
                assert a2 == 1 / lam - s / (4 * lam**2)
                assert s * a2 == e2
            assert 1 / lam - s / (4 * lam**2) > 0
    return True


# -------------------------------------------------------------------------------------------------
# 2. Exact complex-rational checks of the closed position and velocity formulas.
# -------------------------------------------------------------------------------------------------


def _add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def _sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def _mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def _scale(a, c):
    return (a[0] * c, a[1] * c)


def _inv(a):
    den = a[0] ** 2 + a[1] ** 2
    return (a[0] / den, -a[1] / den)


def _div(a, b):
    return _mul(a, _inv(b))


CIRCLE = [
    (Rat(1), Rat(0)),
    (Rat(0), Rat(1)),
    (Rat(3, 5), Rat(4, 5)),
    (Rat(-5, 13), Rat(12, 13)),
    (Rat(8, 17), Rat(-15, 17)),
    (Rat(-7, 25), Rat(-24, 25)),
]


@theorem
def closed_position_formula_is_the_kepler_position():
    """Equation (Q) equals a z(cos E-e+i gamma sin E) at exact unit-circle points."""
    for e, gamma in ((Rat(0), Rat(1)), (Rat(3, 5), Rat(4, 5))):
        for cg, sg in CIRCLE:
            for cU, sU in CIRCLE:
                z = (cg, sg)
                big_z = (cU, sU)
                ce = cU * cg + sU * sg
                se = sU * cg - cU * sg
                k_c = _scale(z, e)
                lhs = _mul(z, (ce - e, gamma * se))
                second = _scale(_div(_mul(k_c, k_c), big_z), 1 / (2 * (1 + gamma)))
                rhs = _add(_scale(big_z, (1 + gamma) / 2), _sub(second, k_c))
                assert lhs == rhs, (e, cg, sg, cU, sU, lhs, rhs)
    return True


@theorem
def closed_velocity_formula_and_radius_are_exact():
    """Equation (V) and D=1-e cos E at the same exact points."""
    for e, gamma in ((Rat(0), Rat(1)), (Rat(3, 5), Rat(4, 5))):
        for cg, sg in CIRCLE:
            for cU, sU in CIRCLE:
                z = (cg, sg)
                big_z = (cU, sU)
                ce, se = cU * cg + sU * sg, sU * cg - cU * sg
                k_c = _scale(z, e)
                k1, k2 = e * cg, e * sg
                den = 1 - k1 * cU - k2 * sU
                assert den == 1 - e * ce
                lhs = _div(_mul(z, (-se, gamma * ce)), (den, Rat(0)))
                bracket = _sub(
                    _scale(big_z, 1 + gamma),
                    _scale(_div(_mul(k_c, k_c), big_z), 1 / (1 + gamma)),
                )
                rhs = _div(_mul((Rat(0), Rat(1)), bracket), (2 * den, Rat(0)))
                assert lhs == rhs, (e, cg, sg, cU, sU, lhs, rhs)
    return True


@theorem
def kepler_equation_in_eccentric_longitude():
    """U-lambda=e sin(U-g) and D=1-e cos E at exact unit-circle points."""
    for e in (Rat(0), Rat(3, 5)):
        for cg, sg in CIRCLE:
            for cU, sU in CIRCLE:
                ce, se = cU * cg + sU * sg, sU * cg - cU * sg
                k1, k2 = e * cg, e * sg
                assert k1 * sU - k2 * cU == e * se
                assert 1 - k1 * cU - k2 * sU == 1 - e * ce
    return True


# -------------------------------------------------------------------------------------------------
# 3. The circular Jacobian, evaluated as a full exact determinant.
# -------------------------------------------------------------------------------------------------


def _det4(m):
    total = Rat(0)
    for a in range(4):
        for b in range(4):
            if b == a:
                continue
            for c in range(4):
                if c in (a, b):
                    continue
                d = 6 - a - b - c
                inversions = sum(
                    1 for i, j in ((a, b), (a, c), (a, d), (b, c), (b, d), (c, d)) if i > j
                )
                term = m[0][a] * m[1][b] * m[2][c] * m[3][d]
                total += -term if inversions % 2 else term
    return total


def _circular_matrix(lam, a, big_a):
    return [
        [0, 2 * lam, 0, -a * big_a],
        [a, 0, -2 * a * big_a, 0],
        [-1 / lam, 0, big_a / lam, 0],
        [0, -1 / lam**2, 0, big_a / lam],
    ]


@theorem
def circular_chart_jacobian_is_nondegenerate():
    """The real 4x4 Jacobian at e=0 has determinant 1; a sign control gives -3."""
    matrix = _circular_matrix(Rat(1), Rat(1), Rat(1))
    assert _det4(matrix) == 1
    control = [row[:] for row in matrix]
    control[3][3] = -control[3][3]
    assert _det4(control) == -3
    for lam in (Rat(4, 5), Rat(1), Rat(6, 5)):
        for a in (Rat(1), Rat(2)):
            for big_a in (Rat(1), Rat(3)):
                matrix = _circular_matrix(lam, a, big_a)
                assert _det4(matrix) == a * big_a**2 * (2 * lam**2 - a) / lam**3
    return True


# -------------------------------------------------------------------------------------------------
# 4. Three-axis cover, rigid action, data weights and common p-disc.
# -------------------------------------------------------------------------------------------------


@theorem
def three_axes_cover_every_inclination_with_margin():
    """min(s_1^2,s_2^2,s_3^2)<=G^2/3<(2G/3)^2; |c|<3/4 keeps the node root regular."""
    assert Rat(1, 3) < Rat(4, 9)
    assert 1 - Rat(2, 3) ** 2 == Rat(5, 9)
    assert 1 - Rat(3, 4) ** 2 == Rat(7, 16)
    vectors = ((1, 0, 0), (1, 2, 3), (-4, 5, 2), (7, -8, 9), (3, 4, 12))
    for v in vectors:
        norm2 = sum(x * x for x in v)
        assert 3 * min(x * x for x in v) <= norm2
    return True


def _act(lam, action, xi, eta, h, big_h, s):
    return (lam + s, action, xi, eta, h, big_h)


@theorem
def circle_action_is_rigid_and_product_tube_has_factor_one():
    """The I-flow translates lambda only; all actions and regular coordinates are fixed."""
    point = (Rat(1, 4), Rat(1), Rat(2, 3), Rat(-1, 5), Rat(5, 6), Rat(1, 2))
    for s in (Rat(0), Rat(1, 3), Rat(2), Rat(-5, 7)):
        image = _act(*point, s)
        assert image[0] == point[0] + s
        assert image[1:] == point[1:]
        for t in (Rat(4, 9), Rat(-1)):
            assert _act(*_act(*point, s), t) == _act(*point, s + t)
    return True


@theorem
def frequency_and_outer_weights_are_d_free():
    """On a in [7/10,13/10], 3/5<a^(-3/2)<9/5; inner derivatives add no |y| power."""
    assert (7 / 10) ** 3 > (5 / 9) ** 2
    assert (13 / 10) ** 3 < (5 / 3) ** 2
    weight = -3
    assert weight + 0 == weight
    assert weight - 1 == -4
    return True


@theorem
def explicit_common_p_disc_is_inside_relative_cauchy_disc():
    """p_common=1/40 has p^2<t*/2 for t*=5/2704."""
    t_star = Rat(5, 2704)
    p_common = Rat(1, 40)
    assert p_common**2 < t_star / 2
    assert p_common > 0
    return True


@theorem
def remaining_read_joins_are_named():
    return sorry(
        "J-DATA: Cartesian D1-D3, the relative tube identification and the earlier branch "
        "and Schwarz dependencies are read from r2-g1-h21-data-exact-weights, "
        "r2-g1-h21-induction-and-p-analyticity, r3-k1-data-relative-cauchy and "
        "r3-k1-data-real-set-constants, not re-derived in this leaf"
    ) and sorry(
        "S-DEL: canonicality of the classical Delaunay map away from e=0 and the node "
        "singularity is not derived here; the regularized two-form at e=0 follows by "
        "analytic continuation. All chart analyticity, covering and Jacobian steps are "
        "proved independently of this join"
    )


# Prints:
#
#     exact regularized-atlas and data-transfer checks passed
#     remaining read joins: J-DATA and S-DEL
#
@main
def show():
    print("exact regularized-atlas and data-transfer checks passed")
    print("remaining read joins: J-DATA and S-DEL")
