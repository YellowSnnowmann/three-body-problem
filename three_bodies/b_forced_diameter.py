"""Exact constants for the forced-pair diameter bounds in notes 96 and 102.

Joins by reading: the identities for the constants and the conditional
diameter theorems are in notes 96 and 102. Note 96 assumes an initial scaled
pair radius at most 2, a met distance floor, pair specific angular momentum
squared at most ``4*G*(m1+m2)*cutoff``, initial outer radius at most
``maximum_initial_radius``, and negative centre energy with magnitude at
least ``threshold``. ``diameter_until_breach`` checks these conditions.
Note 102 replaces the initial outer-radius condition by a lower bound on
outer binding, which ``circuit_diameter_until_breach`` checks. Both return
the bound up to the first breach of the distance floor. For weaker outer
binding, note 102 also gives the alternatives in circuit_obstruction.
No external sources are used.
"""

from fractions import Fraction
from math import isqrt
from typing import NamedTuple


def _rational(value, name):
    """Convert an integer or Fraction to Fraction, rejecting inexact inputs."""
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise TypeError(f"{name} must be an integer or Fraction, not {type(value).__name__}")
    return Fraction(value)


def _forced_bounds(masses, gravity, cutoff, h_squared, *, circuit):
    masses = tuple(_rational(mass, f"mass {i}") for i, mass in enumerate(masses))
    if len(masses) != 3:
        raise ValueError("exactly three masses are required")
    gravity = _rational(gravity, "gravity")
    cutoff = _rational(cutoff, "cutoff")
    h_squared = _rational(h_squared, "h_squared")
    if any(mass <= 0 for mass in masses):
        raise ValueError("masses must be positive")
    if gravity <= 0 or cutoff <= 0 or h_squared <= 0:
        raise ValueError("gravity, cutoff, and h_squared must be positive")

    m1, m2, m3 = masses
    if m1 == m2:
        return None
    pair_mass = m1 + m2
    gamma = m3 / pair_mass
    K = 1 + gamma
    nu = m1 * m2 / pair_mass**2
    lambda_ = gamma / nu
    delta = (m1 - m2) / pair_mass
    C = max(Fraction(10), lambda_, K, 1 / nu, 1 / gamma, 1 / abs(delta))
    P = h_squared / (gravity * sum(masses) * cutoff)
    H = isqrt(P.numerator // P.denominator)
    if circuit:
        if H < C**1000:
            return None
        eta = C ** (-120) / H**3
        limit = C**125 * H**3
    else:
        if H < C**160:
            return None
        eta = C ** (-70) / H**5
        limit = C**75 * H**5

    threshold = gravity * m1 * m2 / cutoff * (Fraction(1, 2) - eta)
    diameter = cutoff * (limit + 4)
    result = {
        "P": P,
        "H": H,
        "C": C,
        "eta": eta,
        "threshold": threshold,
        "diameter": diameter,
    }
    if not circuit:
        result["maximum_initial_radius"] = 3 * P * cutoff
    else:
        result["minimum_outer_binding"] = gravity * pair_mass / cutoff * eta
    return result


def forced_bounds(masses, gravity, cutoff, h_squared):
    """Return note 96 constants, or None for equal masses or small H.

    ``masses`` lists pair masses first and third mass last. ``h_squared`` is
    the physical specific outer angular momentum squared, ``|Y cross V|^2``.
    """
    return _forced_bounds(masses, gravity, cutoff, h_squared, circuit=False)


def circuit_bounds(masses, gravity, cutoff, h_squared):
    """Return exact constants for the circuit diameter bound in note 102."""
    return _forced_bounds(masses, gravity, cutoff, h_squared, circuit=True)


class _PairData(NamedTuple):
    pair: tuple[int, int]
    masses: tuple[Fraction, Fraction, Fraction]
    inner_spin: tuple[Fraction, ...]
    outer_position: tuple[Fraction, ...]
    outer_speed_squared: Fraction
    h_squared: Fraction
    binding_terms: list[tuple[Fraction, Fraction]]

    def binding_at_least(self, threshold):
        from b_high_binding import _sign

        return _sign([*self.binding_terms, (-threshold, Fraction(1))]) >= 0


def _pair_candidates(rows, gravity, cutoff):
    """Jacobi data and exact centre binding for notes 96, 102 and 103.

    Try pairs meeting the common gap, radius and spin tests. Inputs are
    physical units. Planar data are embedded in three dimensions.
    """
    from b_high_binding import _cross as cross
    from b_high_binding import _diff as difference
    from b_high_binding import _dot as dot

    try:
        rows = tuple(tuple(row) for row in rows)
    except TypeError as exc:
        raise ValueError("three body rows are required") from exc
    if len(rows) != 3 or any(len(row) != 3 for row in rows):
        raise ValueError("three (mass, position, velocity) rows are required")
    dims = {len(row[1]) for row in rows} | {len(row[2]) for row in rows}
    if len(dims) != 1 or dims.pop() not in (2, 3):
        raise ValueError("positions and velocities must share dimension two or three")

    masses = tuple(_rational(row[0], f"mass {i}") for i, row in enumerate(rows))
    positions = tuple(
        tuple(_rational(x, f"position {i}") for x in row[1]) + (Fraction(0),) * (3 - len(row[1]))
        for i, row in enumerate(rows)
    )
    velocities = tuple(
        tuple(_rational(x, f"velocity {i}") for x in row[2]) + (Fraction(0),) * (3 - len(row[2]))
        for i, row in enumerate(rows)
    )
    gravity = _rational(gravity, "gravity")
    cutoff = _rational(cutoff, "cutoff")
    if any(mass <= 0 for mass in masses) or gravity <= 0 or cutoff <= 0:
        raise ValueError("masses, gravity, and cutoff must be positive")

    total_mass = sum(masses)
    centre_velocity = tuple(
        sum(m * v[k] for m, v in zip(masses, velocities, strict=True)) / total_mass
        for k in range(3)
    )
    kinetic = (
        sum(
            m * dot(difference(v, centre_velocity), difference(v, centre_velocity))
            for m, v in zip(masses, velocities, strict=True)
        )
        / 2
    )
    edges = {}
    for i, j in ((0, 1), (0, 2), (1, 2)):
        displacement = difference(positions[j], positions[i])
        edges[i, j] = dot(displacement, displacement)
    if min(edges.values()) < cutoff**2:
        return
    binding = [(gravity * masses[a] * masses[b] / r2, r2) for (a, b), r2 in edges.items()]
    binding.append((-kinetic, Fraction(1)))

    for (i, j), pair_r2 in edges.items():
        if pair_r2 > 4 * cutoff**2:
            continue
        k = 3 - i - j
        pair_mass = masses[i] + masses[j]
        pair_q = difference(positions[j], positions[i])
        pair_u = difference(velocities[j], velocities[i])
        spin = cross(pair_q, pair_u)
        spin_squared = dot(spin, spin)
        if spin_squared > 4 * gravity * pair_mass * cutoff:
            continue

        pair_centre = tuple(
            (masses[i] * positions[i][axis] + masses[j] * positions[j][axis]) / pair_mass
            for axis in range(3)
        )
        pair_centre_velocity = tuple(
            (masses[i] * velocities[i][axis] + masses[j] * velocities[j][axis]) / pair_mass
            for axis in range(3)
        )
        outer_position = difference(positions[k], pair_centre)
        outer_velocity = difference(velocities[k], pair_centre_velocity)
        outer_spin = cross(outer_position, outer_velocity)
        h_squared = dot(outer_spin, outer_spin)
        if not h_squared:
            continue

        yield _PairData(
            (i, j),
            (masses[i], masses[j], masses[k]),
            spin,
            outer_position,
            dot(outer_velocity, outer_velocity),
            h_squared,
            binding,
        )


def _test_rows(rows, gravity, cutoff, *, test):
    """Apply the chosen test of note 96 or 102 to each possible pairing."""
    from b_high_binding import _dot

    circuit = test != "arc"
    for data in _pair_candidates(rows, gravity, cutoff):
        bounds = _forced_bounds(data.masses, gravity, cutoff, data.h_squared, circuit=circuit)
        if bounds is None:
            continue

        outer_radius_squared = _dot(data.outer_position, data.outer_position)
        result = bounds["diameter"]
        if circuit:
            # Compare GM/R with |V|²/2 plus a positive multiple of the binding unit.
            # Squaring both positive sides keeps equality at each endpoint exact.
            gm_squared = (gravity * sum(data.masses)) ** 2
            half_speed_squared = data.outer_speed_squared / 2
            unit = bounds["minimum_outer_binding"]
            boundary = outer_radius_squared * (half_speed_squared + unit) ** 2
            if test == "obstruction":
                if gm_squared > boundary:
                    continue
                quarter = outer_radius_squared * (half_speed_squared + unit / 4) ** 2
                result = "hit" if gm_squared >= quarter else "hit_or_escape"
            elif gm_squared < boundary:
                continue
        elif outer_radius_squared > bounds["maximum_initial_radius"] ** 2:
            continue

        if data.binding_at_least(bounds["threshold"]):
            return result
    return None


def diameter_until_breach(rows, gravity=1, cutoff=Fraction(1, 1000)):
    """Check note 96's hypotheses and return its bound, or None."""
    return _test_rows(rows, gravity, cutoff, test="arc")


def circuit_diameter_until_breach(rows, gravity=1, cutoff=Fraction(1, 1000)):
    """Check note 102's hypotheses and return its bound, or None."""
    return _test_rows(rows, gravity, cutoff, test="circuits")


def circuit_obstruction(rows, gravity=1, cutoff=Fraction(1, 1000)):
    """Exclude STAY by note 102 for weak outer binding, or return None.

    'hit' proves a strict breach. 'hit_or_escape' proves that if all gaps
    respect the floor then the third body tends to infinity. It does not
    determine whether that escape has positive limiting speed.
    """
    return _test_rows(rows, gravity, cutoff, test="obstruction")
