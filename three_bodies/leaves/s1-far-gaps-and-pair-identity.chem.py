"""Leaf S1: far gaps and the osculating pair threshold.

Joins made by reading (no program checks them):
- Kepler facts for the osculating ellipse with negative energy: |s|^2 = kappa a (1 - e^2),
  0 <= e < 1, and the minimum of r over one Kepler orbit is p = a(1 - e). Textbook; read.
- max(m1, m2)/M bounds both m1/M and m2/M. Read.
The vector facts of part (a) are no longer read from components. They are written on actual
vectors with the `vector`, `dot`, `cross` and `norm_squared` words of ADR 42, and checked there.
The scalar theorems are kept because later leaves name them.
No outside sources are used.
"""

from chemlean import *

# ---------------------------------------------------------------- (a) far gaps


@theorem
def jacobi_gap_to_body_one():
    # one component: x3 - x1 == Y + m2/M * q
    x1, x2, x3, m1, m2 = [unknown(n) for n in ("x1", "x2", "x3", "m1", "m2")]
    with given(m1 > 0, m2 > 0):
        M = m1 + m2
        q = x2 - x1
        Y = x3 - (m1 * x1 + m2 * x2) / M
        return show(x3 - x1 == Y + m2 / M * q)


@theorem
def jacobi_gap_to_body_two():
    x1, x2, x3, m1, m2 = [unknown(n) for n in ("x1", "x2", "x3", "m1", "m2")]
    with given(m1 > 0, m2 > 0):
        M = m1 + m2
        q = x2 - x1
        Y = x3 - (m1 * x1 + m2 * x2) / M
        return show(x3 - x2 == Y - m1 / M * q)


@theorem
def coefficients_below_one():
    m1, m2 = unknown("m1"), unknown("m2")
    with given(m1 > 0, m2 > 0):
        return show(m2 / (m1 + m2) < 1) and show(m1 / (m1 + m2) < 1)


Y1, Y2, Y3 = unknown("Y1"), unknown("Y2"), unknown("Y3")
q1, q2, q3 = unknown("q1"), unknown("q2"), unknown("q3")
_dot = Y1 * q1 + Y2 * q2 + Y3 * q3
_YY = Y1**2 + Y2**2 + Y3**2
_qq = q1**2 + q2**2 + q3**2

# Unknowns of the two scalar steps that the vector chain applies with `.where`. They stand at
# module level so that a vector theorem can put vector formulas in for exactly these names.
_cR, _cr, _cd, _clag, _cw = [unknown(n) for n in ("cR", "cr", "cd", "clag", "cw")]
_vR, _vr, _vc, _vg, _vd = [unknown(n) for n in ("vR", "vr", "vc", "vg", "vd")]


@theorem
def lagrange_identity():
    # |Y|^2 |q|^2 - (Y.q)^2 = |Y x q|^2
    cx, cy, cz = Y2 * q3 - Y3 * q2, Y3 * q1 - Y1 * q3, Y1 * q2 - Y2 * q1
    return show(_YY * _qq - _dot**2 == cx**2 + cy**2 + cz**2)


@theorem
def scaled_sum_square():
    # |r Y + R q|^2 = 2 R r (R r + Y.q) when R^2 = |Y|^2 and r^2 = |q|^2
    R, r = unknown("R"), unknown("r")
    with given(R**2 == _YY, r**2 == _qq):
        w = (r * Y1 + R * q1) ** 2 + (r * Y2 + R * q2) ** 2 + (r * Y3 + R * q3) ** 2
        return show(w == 2 * R * r * (R * r + _dot))


@theorem
def cauchy_schwarz_lower():
    # Y.q >= -R r, for R = |Y|, r = |q|
    # Scalar form. lag stands for |Y x q|^2 >= 0 and w for |rY + Rq|^2 >= 0; the two
    # equalities are lagrange_identity and scaled_sum_square (substitution read).
    with given(_cR >= 0, _cr >= 0, _clag >= 0, _cw >= 0):
        with given((_cR * _cr) ** 2 - _cd**2 == _clag, _cw == 2 * _cR * _cr * (_cR * _cr + _cd)):
            if _cR * _cr > 0:
                return show(_cd >= -_cR * _cr)
            else:
                return show(_cd >= -_cR * _cr, using=[_cd])


@theorem
def gap_square_expansion():
    # |Y + c q|^2 = |Y|^2 + 2 c Y.q + c^2 |q|^2, by components
    c = unknown("c")
    g2 = (Y1 + c * q1) ** 2 + (Y2 + c * q2) ** 2 + (Y3 + c * q3) ** 2
    return show(g2 == _YY + 2 * c * _dot + c**2 * _qq)


@theorem
def reverse_triangle():
    # g = |Y + c q| >= R - c r, from Y.q >= -R r and c >= 0
    with given(_vR >= 0, _vr >= 0, _vc >= 0, _vg >= 0, _vd >= -_vR * _vr):
        with given(_vg**2 == _vR**2 + 2 * _vc * _vd + _vc**2 * _vr**2):
            return show(_vg >= _vR - _vc * _vr)


@theorem
def far_gap_bound():
    # R >= rmax + d, 0 <= r <= rmax, 0 <= c <= 1  gives  R - c r >= d
    R, r, rmax, d, c = [unknown(n) for n in ("R", "r", "rmax", "d", "c")]
    with given(r >= 0, r <= rmax, c >= 0, c <= 1, R >= rmax + d):
        return show(R - c * r >= d)


@theorem
def far_gap_bound_sharp():
    # The sharper radius: R >= c rmax + d already suffices.
    R, r, rmax, d, c = [unknown(n) for n in ("R", "r", "rmax", "d", "c")]
    with given(r >= 0, r <= rmax, c >= 0, R >= c * rmax + d):
        return show(R - c * r >= d)


# ------------------------------------------- (a) the same facts on vectors

# ADR 42: a vector is written out entry by entry, and a claim about one is a scalar claim in
# the entries. The gap identities and the reverse triangle are now stated on the vectors
# themselves, so no reading joins a scalar theorem to a component of q or Y.

_X1 = vector(unknown("x11"), unknown("x12"), unknown("x13"))
_X2 = vector(unknown("x21"), unknown("x22"), unknown("x23"))
_X3 = vector(unknown("x31"), unknown("x32"), unknown("x33"))
_Y = vector(Y1, Y2, Y3)
_Q = vector(q1, q2, q3)


@theorem
def jacobi_gap_to_body_one_vector():
    # x3 - x1 = Y + (m2/M) q, as vectors
    m1, m2 = unknown("m1"), unknown("m2")
    with given(m1 > 0, m2 > 0):
        M = m1 + m2
        q = _X2 - _X1
        Y = _X3 - (_X1 * m1 + _X2 * m2) / M
        return show(Y + q * (m2 / M) == _X3 - _X1)


@theorem
def jacobi_gap_to_body_two_vector():
    # x3 - x2 = Y - (m1/M) q, as vectors
    m1, m2 = unknown("m1"), unknown("m2")
    with given(m1 > 0, m2 > 0):
        M = m1 + m2
        q = _X2 - _X1
        Y = _X3 - (_X1 * m1 + _X2 * m2) / M
        return show(Y - q * (m1 / M) == _X3 - _X2)


@theorem
def lagrange_identity_vector():
    # |Y x q|^2 = |Y|^2 |q|^2 - (Y.q)^2, as vectors
    return show(
        norm_squared(cross(_Y, _Q)) == norm_squared(_Y) * norm_squared(_Q) - dot(_Y, _Q) ** 2
    )


@theorem
def scaled_sum_square_vector():
    # |q R + Y r|^2 = 2 R r (R r + Y.q) when R^2 = |Y|^2 and r^2 = |q|^2, as vectors
    R, r = unknown("R"), unknown("r")
    with given(norm_squared(_Y) == R**2, r**2 == norm_squared(_Q)):
        return show(norm_squared(_Q * R + _Y * r) == 2 * R * r * (R * r + dot(_Y, _Q)))


@theorem
def cauchy_schwarz_lower_vector():
    # Y.q >= -R r, as vectors, with the scalar step put in by `.where`. The two equalities it
    # needs are lagrange_identity_vector and scaled_sum_square_vector; the checker now shows
    # the substitution instead of a reader making it.
    R, r = unknown("R"), unknown("r")
    with given(R >= 0, r >= 0, norm_squared(_Y) == R**2, r**2 == norm_squared(_Q)):
        return show(
            dot(_Y, _Q) >= -R * r,
            using=[
                cauchy_schwarz_lower.where(
                    [
                        (_cR, R),
                        (_cr, r),
                        (_cd, dot(_Y, _Q)),
                        (_clag, norm_squared(cross(_Y, _Q))),
                        (_cw, norm_squared(_Q * R + _Y * r)),
                    ]
                )
            ],
        )


@theorem
def gap_square_expansion_vector():
    # |Y + c q|^2 = |Y|^2 + 2 c Y.q + c^2 |q|^2, as vectors
    c = unknown("c")
    return show(
        norm_squared(_Y + _Q * c)
        == norm_squared(_Y) + 2 * c * dot(_Y, _Q) + c**2 * norm_squared(_Q)
    )


@theorem
def reverse_triangle_vector():
    # |Y + c q| >= R - c r, as vectors, from the vector Cauchy step and the two scalar steps.
    R, r, c = unknown("R"), unknown("r"), unknown("c")
    with given(
        R >= 0,
        r >= 0,
        c >= 0,
        norm_squared(_Y) == R**2,
        r**2 == norm_squared(_Q),
        example=[R == 2, r == 3, c == 1, Y1 == 2, Y2 == 0, Y3 == 0, q1 == 3, q2 == 0, q3 == 0],
    ):
        g = sqrt(norm_squared(_Y + _Q * c))
        return show(
            g >= R - c * r,
            using=[
                cauchy_schwarz_lower.where(
                    [
                        (_cR, R),
                        (_cr, r),
                        (_cd, dot(_Y, _Q)),
                        (_clag, norm_squared(cross(_Y, _Q))),
                        (_cw, norm_squared(_Q * R + _Y * r)),
                    ]
                ),
                norm_squared(_Y + _Q * c)
                == norm_squared(_Y) + 2 * c * dot(_Y, _Q) + c**2 * norm_squared(_Q),
                reverse_triangle.where(
                    [(_vR, R), (_vr, r), (_vc, c), (_vg, g), (_vd, dot(_Y, _Q))]
                ),
            ],
        )


# The far-gap radii far_gap_bound and far_gap_bound_sharp are scalar and stay scalar. Putting a
# vector gap identity and reverse_triangle_vector together with them, to conclude that a body's
# distance is at least d, is the instantiation a parent leaf makes; it is not a vector fact.

# ------------------------------------------------- (b) the osculating threshold

kappa, a, d, e = [unknown(n) for n in ("kappa", "a", "d", "e")]


def _J():
    # J = |s|^2 - kappa d (2 - d/a), with |s|^2 = kappa a (1-e^2). Call it where a > 0 is given.
    return kappa * a * (1 - e**2) - kappa * d * (2 - d / a)


_p = a * (1 - e)  # pericentre
_P = a * (1 + e)  # apocentre


@theorem
def threshold_factorisation():
    with given(a > 0):
        return show(_J() == kappa / a * ((a - d) ** 2 - a**2 * e**2))


@theorem
def apsidal_factorisation():
    # J = (kappa/a) (p - d) (P - d): J is the product of the two apsidal margins.
    with given(a > 0):
        return show(_J() == kappa / a * (_p - d) * (_P - d))


@theorem
def note_87_form():
    # The form used in note 87 section 5: J = kappa (p - d)(2 - (p + d)/a).
    with given(a > 0):
        return show(_J() == kappa * (_p - d) * (2 - (_p + d) / a))


@theorem
def pericentre_branch_converse():
    # Necessary direction, no condition on d against a: p >= d gives J >= 0.
    with given(a > 0, kappa > 0, e >= 0, e < 1, d > 0, _p >= d):
        return show(_J() >= 0)


@theorem
def pericentre_branch():
    # d <= a: J >= 0 gives p >= d.
    with given(a > 0, kappa > 0, e >= 0, d <= a, d > 0):
        with given(_J() >= 0):
            return show(_p >= d)


@theorem
def pericentre_branch_below_apocentre():
    # Sharper: d < P = a(1+e) is enough. J >= 0 gives p >= d.
    with given(a > 0, kappa > 0, e >= 0, d < _P, d > 0):
        with given(_J() >= 0):
            return show(_p >= d)


@theorem
def near_miss_bound_note_89():
    # The step of note 89 section 5: p >= d - delta gives J >= -2 kappa delta.
    delta = unknown("delta")
    with given(a > 0, kappa > 0, e >= 0, e < 1, d > 0, delta >= 0, _p >= d - delta):
        if _p >= d:
            return show(_J() >= 0) and show(_J() >= -2 * kappa * delta)
        else:
            return show(_J() >= -2 * kappa * delta, using=[kappa * (_p - d)])


@theorem
def apocentre_branch_is_a_counterexample():
    # a = 1, e = 1/2, d = 3/2 = a(1+e) <= 2a: J = 0 but r_min = 1/2 < d.
    k, aa, dd, ee = 1, 1, exact("3/2"), exact("1/2")
    J = k * aa * (1 - ee**2) - k * dd * (2 - dd / aa)
    return show(J == 0) and show(aa * (1 - ee) < dd)


@theorem
def strict_counterexample():
    # a = 1, e = 1/2, d = 7/4 < 2a: J = 5/16 > 0 but r_min = 1/2 < d.
    k, aa, dd, ee = 1, 1, exact("7/4"), exact("1/2")
    J = k * aa * (1 - ee**2) - k * dd * (2 - dd / aa)
    return show(J == exact("5/16")) and show(aa * (1 - ee) < dd) and show(dd < 2 * aa)
