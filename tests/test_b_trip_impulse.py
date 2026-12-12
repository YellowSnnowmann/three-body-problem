"""Exact checks for the orbit-averaged tidal torque in note 18."""

import sys
from fractions import Fraction as F
from math import factorial
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_trip_impulse as impulse
import what_could_be_kept_map as kept

Iv = kept._Iv


def _scale(k, vector):
    return tuple(k * x for x in vector)


def _dot(a, b):
    return sum((x * y for x, y in zip(a, b, strict=True)), F(0))


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _polynomial_product(one, two):
    out = {}
    for (p, q), x in one.items():
        for (r, s), y in two.items():
            key = (p + r, q + s)
            out[key] = out.get(key, F(0)) + x * y
    return out


def _polynomial_sum(one, two):
    out = dict(one)
    for powers, coefficient in two.items():
        out[powers] = out.get(powers, F(0)) + coefficient
    return out


def _polynomial_scale(k, polynomial):
    return {powers: k * coefficient for powers, coefficient in polynomial.items()}


def _mean_monomial(cos_power, sin_power):
    """Exact average of cos(E)^p sin(E)^q over one revolution."""
    if cos_power % 2 or sin_power % 2:
        return F(0)
    k, ell = cos_power // 2, sin_power // 2
    return F(
        factorial(2 * k) * factorial(2 * ell),
        4 ** (k + ell) * factorial(k) * factorial(ell) * factorial(k + ell),
    )


def _kepler_coordinate_polynomials(axis, eccentricity, e_axis, p_axis):
    root = F(4, 5)  # sqrt(1-(3/5)^2), exact
    coordinates = []
    for x, y in zip(e_axis, p_axis, strict=True):
        coordinates.append(
            {
                (1, 0): axis * x,
                (0, 0): -axis * eccentricity * x,
                (0, 1): axis * root * y,
            }
        )
    return coordinates, {(0, 0): F(1), (1, 0): -eccentricity}


def _integrate_polynomial(polynomial):
    return sum(
        (coefficient * _mean_monomial(*powers) for powers, coefficient in polynomial.items()),
        F(0),
    )


def _explicit_kepler_second_moment(axis, eccentricity, e_axis, p_axis):
    """Integrate r r^T (1-e cos E) dE/(2 pi) by Fourier moments."""
    coordinates, time_weight = _kepler_coordinate_polynomials(axis, eccentricity, e_axis, p_axis)
    moment = [[F(0) for _ in range(3)] for _ in range(3)]
    for i in range(3):
        for j in range(3):
            product = _polynomial_product(coordinates[i], coordinates[j])
            product = _polynomial_product(product, time_weight)
            moment[i][j] = _integrate_polynomial(product)
    return moment


def _explicit_kepler_cubic_torque(axis, eccentricity, e_axis, p_axis, direction):
    """Fourier mean of (5(r·N)^2-|r|^2) cross r with N over one Kepler period."""
    coordinates, time_weight = _kepler_coordinate_polynomials(axis, eccentricity, e_axis, p_axis)
    radial = {}
    radius_square = {}
    for coordinate, component in zip(coordinates, direction, strict=True):
        radial = _polynomial_sum(radial, _polynomial_scale(component, coordinate))
        radius_square = _polynomial_sum(radius_square, _polynomial_product(coordinate, coordinate))
    scalar = _polynomial_sum(
        _polynomial_scale(5, _polynomial_product(radial, radial)),
        _polynomial_scale(-1, radius_square),
    )
    cross_rows = ((1, 2), (2, 0), (0, 1))
    expected = []
    for i, j in cross_rows:
        cross_component = _polynomial_sum(
            _polynomial_scale(direction[j], coordinates[i]),
            _polynomial_scale(-direction[i], coordinates[j]),
        )
        integrand = _polynomial_product(_polynomial_product(scalar, cross_component), time_weight)
        expected.append(_integrate_polynomial(integrand))
    return tuple(expected)


def _torque_inputs(direction, spin, ecc, axis, mass=F(1)):
    return (
        tuple(Iv(value) for value in direction),
        tuple(Iv(value) for value in spin),
        tuple(Iv(value) for value in ecc),
        Iv(axis),
        mass,
    )


def _assert_encloses(intervals, expected):
    assert len(intervals) == len(expected)
    for interval, value in zip(intervals, expected, strict=True):
        assert interval.lo <= value <= interval.hi
        assert interval.hi - interval.lo < F(1, 10**30)


def test_non_circular_tilted_kepler_mean_and_torque_sign():
    # The ellipse has a=25/4, e=3/5, and h=2 along z. Its periapse axis is
    # tilted in the xy plane; N is tilted out of that plane.
    axis, ecc_size, mass = F(25, 4), F(3, 5), F(1)
    e_axis = (F(3, 5), F(4, 5), F(0))
    p_axis = (F(-4, 5), F(3, 5), F(0))
    ecc = _scale(ecc_size, e_axis)
    spin = (F(0), F(0), F(2))
    direction = (F(3, 5), F(0), F(4, 5))

    moment = _explicit_kepler_second_moment(axis, ecc_size, e_axis, p_axis)
    mn = tuple(sum((moment[i][j] * direction[j] for j in range(3)), F(0)) for i in range(3))
    expected = _cross(mn, direction)
    actual = impulse._torque(*_torque_inputs(direction, spin, ecc, axis, mass))

    _assert_encloses(actual, expected)
    assert expected[0] > 0 and expected[1] < 0 and expected[2] < 0
    assert actual[0].lo > 0 and actual[1].hi < 0 and actual[2].hi < 0


def test_cubic_orbit_mean_matches_independent_fourier_integral():
    axis, ecc_size, mass = F(25, 4), F(3, 5), F(1)
    e_axis = (F(3, 5), F(4, 5), F(0))
    p_axis = (F(-4, 5), F(3, 5), F(0))
    ecc = _scale(ecc_size, e_axis)
    spin = (F(0), F(0), F(2))
    direction = (F(3, 5), F(0), F(4, 5))

    expected = _explicit_kepler_cubic_torque(axis, ecc_size, e_axis, p_axis, direction)
    actual = impulse._octupole(*_torque_inputs(direction, spin, ecc, axis, mass))

    _assert_encloses(actual, expected)


def test_torque_is_even_in_direction_spin_sign_and_eccentricity_sign():
    direction = (F(3, 5), F(0), F(4, 5))
    spin = (F(0), F(0), F(2))
    ecc = (F(9, 25), F(12, 25), F(0))
    axis = F(25, 4)
    base = impulse._torque(*_torque_inputs(direction, spin, ecc, axis))

    for d, h, e in (
        (_scale(-1, direction), spin, ecc),
        (direction, _scale(-1, spin), ecc),
        (direction, spin, _scale(-1, ecc)),
    ):
        other = impulse._torque(*_torque_inputs(d, h, e, axis))
        for left, right in zip(base, other, strict=True):
            assert left.lo <= right.hi and right.lo <= left.hi


def test_circular_orbit_has_zero_torque_for_in_plane_direction():
    actual = impulse._torque(
        *_torque_inputs((F(1), F(0), F(0)), (F(0), F(0), F(2)), (F(0), F(0), F(0)), F(4))
    )
    for component in actual:
        assert component.lo <= 0 <= component.hi
        assert component.hi - component.lo < F(1, 10**30)


def test_impulse_rejects_bad_slice_counts_before_reading_record():
    class UnreadRecord:
        def __getattribute__(self, name):
            raise AssertionError(f"record accessed before slices validation: {name}")

    for slices in (0, -1, True, F(3, 2), "16"):
        with pytest.raises((TypeError, ValueError)):
            impulse.impulse(UnreadRecord(), slices=slices)


def test_two_leg_signs_and_outward_bounds():
    import json

    expected = {
        (380, 20480): ("---", 3671, 3738),
        (554, 20032): ("+-+", 52398, 71055),
        (554, 28672): ("+-+", 10582, 11017),
        (1181, 20480): ("++-", 1966, 2095),
        (1625, 20480): ("+++", -779, -691),
        (1867, 20480): ("+-+", 13469, 13641),
        (1922, 20480): ("-++", -8643, -8480),
        (1965, 20480): ("+--", -881, -285),
    }
    for record in json.loads(impulse.box.sample.DATA.read_text()):
        signs, low, high = expected.pop((record["number"], record["steps"]))
        result = impulse.impulse(record)
        assert impulse.box._signs(result.spin) == signs
        assert result.spin_square.lo > 0 if low > 0 else result.spin_square.hi < 0
        assert low <= result.pericentre.lo * 10**9 <= result.pericentre.hi * 10**9 <= high
    assert not expected


def test_intervening_loss_on_draw_554():
    import json

    records = sorted(
        (row for row in json.loads(impulse.box.sample.DATA.read_text()) if row["number"] == 554),
        key=lambda row: row["steps"],
    )

    def periapse(row):
        data = impulse.box._trip_inputs(row)
        spin = impulse._cross(data.q, data.u)
        assert data.trip.far == 0
        ecc = impulse._linear(
            1 / data.m, impulse._cross(data.u, spin), -1 / impulse._norm(data.q), data.q
        )
        return data.m * (1 - impulse._norm(ecc)) / data.g.square()

    first, second = map(periapse, records)
    passage = second - first - impulse.impulse(records[0]).pericentre
    assert F(-29, 1000) < passage.lo <= passage.hi < F(-28, 1000)
