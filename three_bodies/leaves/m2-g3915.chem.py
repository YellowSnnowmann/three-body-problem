"""Leaf m2-g3915. The pair end sits between R - r and R + r.

Micro-obligation g3915, consumer R-E03 of node R under parent B ("Safe and bounded").
Exact hypotheses (the shard text):

    q = x_j - x_i; r = |q|;
    c = (m_i x_i + m_j x_j) / M_p;
    Y = x_k - c; R = |Y|;
    w_i = x_i - c; w_j = x_j - c;
    |w_i| <= r; |w_j| <= r; r < R;
    d_i = |x_i - x_k|; d_j = |x_j - x_k|.

Exact conclusion:

    R - r <= d_i <= R + r  and  R - r <= d_j <= R + r.

WHAT THIS PROGRAM CHECKS (exact symbolic algebra, no float):

  * the definitional identity x_i - x_k = (x_i - c) - (x_k - c) = w_i - Y, and the same
    for j, in `the_pair_ends_are_the_centre_offsets_apart`;
  * d^2 = R^2 + |w|^2 - 2 Y.w for each end, from d = |w - Y| and R = |Y|;
  * the Lagrange identity |Y x w|^2 = |Y|^2 |w|^2 - (Y.w)^2, and |Y x w|^2 >= 0, hence
    (Y.w)^2 <= (R |w|)^2 <= (R r)^2;
  * a_smaller_square_is_a_smaller_number: y >= 0 and x^2 <= y^2 give x <= y and -x <= y;
  * the squared band (R - r)^2 <= d^2 <= (R + r)^2;
  * the unsquared band R - r <= d <= R + r, by square monotonicity with nonnegative sides
    (R - r >= 0 because r < R, and R + r >= 0).

Everything is finite algebra checked by `show` and one `.where` use of the square lemma.

WHAT IT TAKES AS READ (joins by reading, no program here checks them):

  J1. The vectors Y, w_i, w_j named here are the orbit's centre-relative vectors
      Y = x_k - c, w_i = x_i - c, w_j = x_j - c. The program treats them as arbitrary
      vectors, so the conclusion holds for every configuration that meets the scalar
      antecedents; this is the instantiation of the leaf in the R ledger, not a gap in
      the bound.
  J2. |w_i| is written as the nonnegative number m_i with m_i^2 = |w_i|^2, and likewise
      m_j; this is the convention that a length is a number n >= 0 with n^2 the sum of
      the squares. The antecedents |w_i| <= r and |w_j| <= r are exactly m_i <= r and
      m_j <= r.
  J3. The pair-gap definitions r = |q| and c = (m_i x_i + m_j x_j) / M_p are not used
      beyond the stated antecedents |w_i| <= r, |w_j| <= r and r < R. The proof is
      therefore stronger than needed on that point; no case is dropped.

No source is cited. This is a candidate check for g3915, not a strict closure of node R.
"""

from chemlean import *


def _vector(name):
    return [unknown(f"{name}{i}") for i in (1, 2, 3)]


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def _sub(a, b):
    return [x - y for x, y in zip(a, b, strict=True)]


def _cross(a, b):
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def _square(a):
    return _dot(a, a)


_x, _y = unknown("x"), unknown("y")


@theorem
def a_smaller_square_is_a_smaller_number():
    """y >= 0 and x^2 <= y^2 give x <= y and -x <= y. Used for the square-root step."""
    with given(_y >= 0, _x**2 <= _y**2, example=[_x == 1, _y == 2]):
        return show(_x <= _y) and show(-_x <= _y)


@theorem
def a_cross_square_is_not_negative():
    """|a x b|^2 >= 0. Its three terms are squares, so the sum cannot be below zero."""
    a, b = _vector("a"), _vector("b")
    return show(_square(_cross(a, b)) >= 0)


@theorem
def the_lagrange_identity():
    """|a x b|^2 = |a|^2 |b|^2 - (a.b)^2, in the components."""
    a, b = _vector("a"), _vector("b")
    return show(_square(_cross(a, b)) == _square(a) * _square(b) - _dot(a, b) ** 2)


@theorem
def the_pair_ends_are_the_centre_offsets_apart():
    """x_i - x_k = w_i - Y and x_j - x_k = w_j - Y, since w_i = x_i - c and Y = x_k - c
    (and the same for j). This is the definitional substitution the leaf uses; it is
    checked here rather than joined."""
    xi, xj, xk, c = _vector("xi"), _vector("xj"), _vector("xk"), _vector("c")
    wi, wj, Y = _sub(xi, c), _sub(xj, c), _sub(xk, c)
    left = show(_sub(xi, xk) == _sub(wi, Y))
    right = show(_sub(xj, xk) == _sub(wj, Y))
    return left and right


@theorem
def the_pair_end_sits_between_R_minus_r_and_R_plus_r():
    """R = |Y|, d_i = |w_i - Y|, d_j = |w_j - Y|, |w_i| <= r, |w_j| <= r, r < R give

        R - r <= d_i <= R + r   and   R - r <= d_j <= R + r.

    For one end: d^2 = R^2 + |w|^2 - 2 Y.w. The Lagrange identity and |Y x w|^2 >= 0 give
    (Y.w)^2 <= R^2 |w|^2 <= R^2 r^2, so |Y.w| <= R r. Hence
    (R - r)^2 <= d^2 <= (R + r)^2, and square monotonicity with nonnegative sides gives
    the unsquared bounds. The two ends are identical computations."""
    Y, wi, wj = _vector("Y"), _vector("wi"), _vector("wj")
    R, r = unknown("R"), unknown("r")
    di, dj, mi, mj = unknown("di"), unknown("dj"), unknown("mi"), unknown("mj")
    with given(
        _square(Y) == R**2,
        _square(wi) == mi**2,
        _square(wj) == mj**2,
        _square(_sub(wi, Y)) == di**2,
        _square(_sub(wj, Y)) == dj**2,
        R >= 0,
        r >= 0,
        mi >= 0,
        mj >= 0,
        mi <= r,
        mj <= r,
        r < R,
        di >= 0,
        dj >= 0,
        example=[
            R == 10,
            r == 6,
            mi == 3,
            mj == 4,
            di == 7,
            dj == 6,
            Y[0] == 10,
            Y[1] == 0,
            Y[2] == 0,
            wi[0] == 3,
            wi[1] == 0,
            wi[2] == 0,
            wj[0] == 4,
            wj[1] == 0,
            wj[2] == 0,
        ],
    ):
        # --- body i ---
        idi = show(di**2 == R**2 + mi**2 - 2 * _dot(Y, wi))
        lidi = show(
            _square(_cross(Y, wi)) == R**2 * mi**2 - _dot(Y, wi) ** 2,
            using=[the_lagrange_identity],
        )
        cidi = show(
            _dot(Y, wi) ** 2 <= (R * mi) ** 2,
            using=[lidi, a_cross_square_is_not_negative],
        )
        ri = a_smaller_square_is_a_smaller_number.where([(_x, _dot(Y, wi)), (_y, R * mi)])
        upi = show(di**2 <= (R + r) ** 2, using=[ri])
        dni = show(di**2 >= (R - r) ** 2, using=[ri])
        loi = show(
            R - r <= di,
            using=[
                ri,
                di**2 >= (R - r) ** 2,
                a_smaller_square_is_a_smaller_number.where([(_x, R - r), (_y, di)]),
            ],
        )
        hii = show(
            di <= R + r,
            using=[
                ri,
                di**2 <= (R + r) ** 2,
                a_smaller_square_is_a_smaller_number.where([(_x, di), (_y, R + r)]),
            ],
        )
        # --- body j ---
        idj = show(dj**2 == R**2 + mj**2 - 2 * _dot(Y, wj))
        lidj = show(
            _square(_cross(Y, wj)) == R**2 * mj**2 - _dot(Y, wj) ** 2,
            using=[the_lagrange_identity],
        )
        cidj = show(
            _dot(Y, wj) ** 2 <= (R * mj) ** 2,
            using=[lidj, a_cross_square_is_not_negative],
        )
        rj = a_smaller_square_is_a_smaller_number.where([(_x, _dot(Y, wj)), (_y, R * mj)])
        upj = show(dj**2 <= (R + r) ** 2, using=[rj])
        dnj = show(dj**2 >= (R - r) ** 2, using=[rj])
        loj = show(
            R - r <= dj,
            using=[
                rj,
                dj**2 >= (R - r) ** 2,
                a_smaller_square_is_a_smaller_number.where([(_x, R - r), (_y, dj)]),
            ],
        )
        hij = show(
            dj <= R + r,
            using=[
                rj,
                dj**2 <= (R + r) ** 2,
                a_smaller_square_is_a_smaller_number.where([(_x, dj), (_y, R + r)]),
            ],
        )
        return all([idi, lidi, cidi, upi, dni, loi, hii, idj, lidj, cidj, upj, dnj, loj, hij])
