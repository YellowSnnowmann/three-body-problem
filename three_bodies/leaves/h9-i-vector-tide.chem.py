"""Pointwise three-dimensional vector tide estimate for h8 section 5."""

from chemlean import *

_cy1, _cy2, _cy3, _cq1, _cq2, _cq3, _cR, _cr = (
    unknown(v) for v in ("cY1", "cY2", "cY3", "cq1", "cq2", "cq3", "cR", "cr")
)


@theorem
def the_three_dimensional_cauchy_schwarz_identity():
    """Lagrange's identity gives both signs of |Y.q| <= |Y| |q|."""
    dot = _cy1 * _cq1 + _cy2 * _cq2 + _cy3 * _cq3
    squares = [
        (_cy1 * _cq2 - _cy2 * _cq1) ** 2,
        (_cy1 * _cq3 - _cy3 * _cq1) ** 2,
        (_cy2 * _cq3 - _cy3 * _cq2) ** 2,
    ]
    ex = [
        _cy1 == 1,
        _cy2 == 0,
        _cy3 == 0,
        _cq1 == 0,
        _cq2 == 0,
        _cq3 == 0,
        _cR == 1,
        _cr == 0,
    ]
    with given(
        _cR >= 0,
        _cr >= 0,
        _cR**2 == _cy1**2 + _cy2**2 + _cy3**2,
        _cr**2 == _cq1**2 + _cq2**2 + _cq3**2,
        example=ex,
    ):
        lagrange = show(_cR**2 * _cr**2 - dot**2 == sum(squares))
        with given(_cR**2 * _cr**2 - dot**2 == sum(squares), example=ex):
            upper = show(dot <= _cR * _cr)
            lower = show(-dot <= _cR * _cr)
        return lagrange and upper and lower


_y1, _y2, _y3, _q1, _q2, _q3, _R, _r, _A, _B, _al, _be, _lam, _Psi = (
    unknown(v)
    for v in (
        "Y1",
        "Y2",
        "Y3",
        "q1",
        "q2",
        "q3",
        "R",
        "r",
        "A",
        "B",
        "alpha",
        "beta",
        "lambda",
        "Psi",
    )
)
_dot = _y1 * _q1 + _y2 * _q2 + _y3 * _q3
_Y2 = _y1**2 + _y2**2 + _y3**2
_qnorm = _q1**2 + _q2**2 + _q3**2
_example = [
    _y1 == 2,
    _y2 == 0,
    _y3 == 0,
    _q1 == 0,
    _q2 == 0,
    _q3 == 0,
    _R == 2,
    _r == 0,
    _A == 2,
    _B == 2,
    _al == exact("1/2"),
    _be == exact("1/2"),
    _lam == 1,
    _Psi == 0,
]
_cauchy_here = the_three_dimensional_cauchy_schwarz_identity.where(
    [
        (_cy1, _y1),
        (_cy2, _y2),
        (_cy3, _y3),
        (_cq1, _q1),
        (_cq2, _q2),
        (_cq3, _q3),
        (_cR, _R),
        (_cr, _r),
    ]
)


@theorem
def the_shifted_denominators_are_at_least_half_R():
    """The two exact norm-square expansions imply A,B >= R/2."""
    with given(
        _R > 0,
        _r >= 0,
        _A >= 0,
        _B >= 0,
        _al > 0,
        _be > 0,
        _al + _be == 1,
        _r <= _R / 2,
        _R**2 == _Y2,
        _r**2 == _qnorm,
        _Y2 + 2 * _be * _dot + _be**2 * _qnorm == _A**2,
        _Y2 - 2 * _al * _dot + _al**2 * _qnorm == _B**2,
        example=_example,
    ):
        cauchy_hi = show(_dot <= _R * _r, using=[_cauchy_here])
        cauchy_lo = show(-_dot <= _R * _r, using=[_cauchy_here])
        beta_small = show(_be <= 1)
        alpha_small = show(_al <= 1)
        with given(
            _dot <= _R * _r,
            -_dot <= _R * _r,
            _be <= 1,
            _al <= 1,
            example=_example,
        ):
            plus = show(_R - _be * _r <= _A) and show(_A >= _R / 2)
            minus = show(_R - _al * _r <= _B) and show(_B >= _R / 2)
        return cauchy_hi and cauchy_lo and beta_small and alpha_small and plus and minus


_dR, _dr, _dA, _dB, _dal, _dbe, _ddot = (
    unknown(v) for v in ("dR", "dr", "dA", "dB", "dalpha", "dbeta", "ddot")
)
_dexample = [
    _dR == 2,
    _dr == 0,
    _dA == 2,
    _dB == 2,
    _dal == exact("1/2"),
    _dbe == exact("1/2"),
    _ddot == 0,
]


@theorem
def the_distance_differences_have_the_h8_bounds():
    """Difference of squares gives both signed H8 distance-difference bounds."""
    with given(
        _dR > 0,
        _dr >= 0,
        _dA >= _dR / 2,
        _dB >= _dR / 2,
        _dal > 0,
        _dbe > 0,
        _dal + _dbe == 1,
        _dr <= _dR / 2,
        _dA**2 == _dR**2 + 2 * _dbe * _ddot + _dbe**2 * _dr**2,
        _dB**2 == _dR**2 - 2 * _dal * _ddot + _dal**2 * _dr**2,
        _ddot <= _dR * _dr,
        -_ddot <= _dR * _dr,
        example=_dexample,
    ):
        plus_hi = show(_dR - _dA <= (4 * _dbe + _dbe**2) * _dr)
        plus_lo = show(_dA - _dR <= (4 * _dbe + _dbe**2) * _dr)
        minus_hi = show(_dR - _dB <= (4 * _dal + _dal**2) * _dr)
        minus_lo = show(_dB - _dR <= (4 * _dal + _dal**2) * _dr)
        return plus_hi and plus_lo and minus_hi and minus_lo


_iR, _ir, _iA, _iB, _ial, _ibe = (unknown(v) for v in ("iR", "ir", "iA", "iB", "ialpha", "ibeta"))
_iexample = [
    _iR == 2,
    _ir == 0,
    _iA == 2,
    _iB == 2,
    _ial == exact("1/2"),
    _ibe == exact("1/2"),
]


@theorem
def the_inverse_distance_differences_have_the_h8_bounds():
    """The denominator lower bounds convert distance bounds to inverse bounds."""
    with given(
        _iR > 0,
        _ir >= 0,
        _iA >= _iR / 2,
        _iB >= _iR / 2,
        _ial > 0,
        _ibe > 0,
        _iR - _iA <= (4 * _ibe + _ibe**2) * _ir,
        _iA - _iR <= (4 * _ibe + _ibe**2) * _ir,
        _iR - _iB <= (4 * _ial + _ial**2) * _ir,
        _iB - _iR <= (4 * _ial + _ial**2) * _ir,
        example=_iexample,
    ):
        plus_hi = show(1 / _iA - 1 / _iR <= (8 * _ibe + 2 * _ibe**2) * _ir / _iR**2)
        plus_lo = show(-(1 / _iA - 1 / _iR) <= (8 * _ibe + 2 * _ibe**2) * _ir / _iR**2)
        minus_hi = show(1 / _iB - 1 / _iR <= (8 * _ial + 2 * _ial**2) * _ir / _iR**2)
        minus_lo = show(-(1 / _iB - 1 / _iR) <= (8 * _ial + 2 * _ial**2) * _ir / _iR**2)
        return plus_hi and plus_lo and minus_hi and minus_lo


@theorem
def the_weighted_inverse_differences_cancel_to_the_h8_constant():
    """First-order cancellation and the two inverse bounds give the exact constant 18."""
    with (
        given(
            _iR > 0,
            _ir >= 0,
            _iA >= _iR / 2,
            _iB >= _iR / 2,
            _iA > 0,
            _iB > 0,
            _ial > 0,
            _ibe > 0,
            _ial + _ibe == 1,
            example=_iexample,
        ),
        given(
            1 / _iA - 1 / _iR <= (8 * _ibe + 2 * _ibe**2) * _ir / _iR**2,
            -(1 / _iA - 1 / _iR) <= (8 * _ibe + 2 * _ibe**2) * _ir / _iR**2,
            1 / _iB - 1 / _iR <= (8 * _ial + 2 * _ial**2) * _ir / _iR**2,
            -(1 / _iB - 1 / _iR) <= (8 * _ial + 2 * _ial**2) * _ir / _iR**2,
            example=_iexample,
        ),
    ):
        cancellation = show(
            _ial / _iA + _ibe / _iB - 1 / _iR
            == _ial * (1 / _iA - 1 / _iR) + _ibe * (1 / _iB - 1 / _iR)
        )
        bracket = _ial * (1 / _iA - 1 / _iR) + _ibe * (1 / _iB - 1 / _iR)
        upper = show(bracket <= 18 * _ial * _ibe * _ir / _iR**2)
        lower = show(-bracket <= 18 * _ial * _ibe * _ir / _iR**2)
        return cancellation and upper and lower


_distances_here = the_distance_differences_have_the_h8_bounds.where(
    [
        (_dR, _R),
        (_dr, _r),
        (_dA, _A),
        (_dB, _B),
        (_dal, _al),
        (_dbe, _be),
        (_ddot, _dot),
    ]
)
_inverses_here = the_inverse_distance_differences_have_the_h8_bounds.where(
    [(_iR, _R), (_ir, _r), (_iA, _A), (_iB, _B), (_ial, _al), (_ibe, _be)]
)
_weighted_here = the_weighted_inverse_differences_cancel_to_the_h8_constant.where(
    [(_iR, _R), (_ir, _r), (_iA, _A), (_iB, _B), (_ial, _al), (_ibe, _be)]
)


@theorem
def the_pointwise_vector_tide_has_the_exact_h8_bound():
    """Explicit R^3 components and norm definitions imply |Psi| <= 18 ab lambda r/R^2."""
    with (
        given(
            _R > 0,
            _r >= 0,
            _A > 0,
            _B > 0,
            _al > 0,
            _be > 0,
            _lam > 0,
            _al + _be == 1,
            _r <= _R / 2,
            _R**2 == _Y2,
            _r**2 == _qnorm,
            _Y2 + 2 * _be * _dot + _be**2 * _qnorm == _A**2,
            _Y2 - 2 * _al * _dot + _al**2 * _qnorm == _B**2,
            example=_example,
        ),
        given(_Psi == _lam * (_al / _A + _be / _B - 1 / _R), example=_example),
    ):
        steps = [
            _cauchy_here,
            the_shifted_denominators_are_at_least_half_R.where([]),
            _distances_here,
            _inverses_here,
            _weighted_here,
        ]
        upper = show(_Psi <= 18 * _al * _be * _lam * _r / _R**2, using=steps)
        lower = show(-_Psi <= 18 * _al * _be * _lam * _r / _R**2, using=steps)
        return upper and lower


# Prints:
#
#     explicit three-dimensional pointwise vector tide bound
#
@main
def summary():
    print("explicit three-dimensional pointwise vector tide bound")
