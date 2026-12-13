"""Exact one-pair handover gate for note 107.

The endpoint inequalities and their mechanical meaning are joins by reading
in note 107. I read the Hill test and the diameter estimate of note 92.
The input is exact and the energy bound is rounded outward. A returned gate
applies whenever the two distances lie in the indicated ratio band.
The optional replay uses the ellipsoid steps and strict hit check of
b_forward_fates. Their connection to the trajectory is by reading.
No external sources are used.
"""

from dataclasses import dataclass
from fractions import Fraction as F

from b_critical_energy import _fraction
from j_monotone_map import angular_momentum_squared
from what_could_be_kept_map import energy


@dataclass(frozen=True)
class Gate:
    """The certified middle body, ratio, binding fraction and radius gap."""

    middle: int
    ratio: F
    binding_fraction: F
    gap: F


def gate(rows, middle, cutoff, *, excess=0):
    """Return a strict exact gate for the chosen middle body, or None.

    Rows are exact ``(mass, position, velocity)`` triples in two or three
    dimensions. ``cutoff`` is a rational in ``(0, 1)``. The larger distance from
    middle may be at most 1 + excess times the smaller one.
    """
    if isinstance(middle, bool) or not isinstance(middle, int) or middle not in range(3):
        raise ValueError("middle must be an integer from 0 through 2")
    excess = _fraction(excess)
    if excess < 0:
        raise ValueError("nonnegative excess required")
    t = _fraction(cutoff)
    if not 0 < t < 1:
        raise ValueError("cutoff must lie strictly between 0 and 1")
    try:
        rows = tuple(rows)
    except TypeError as exc:
        raise ValueError("expected three body rows") from exc
    dims = {len(v) for _, p, u in rows for v in (p, u)}
    if len(rows) != 3 or dims not in ({2}, {3}):
        raise ValueError("expected three bodies in two or three dimensions")
    rows = tuple(
        (_fraction(mass), tuple(map(_fraction, position)), tuple(map(_fraction, velocity)))
        for mass, position, velocity in rows
    )
    if any(mass <= 0 for mass, _, _ in rows):
        raise ValueError("positive masses required")

    j, k = (index for index in range(3) if index != middle)
    masses = tuple(row[0] for row in rows)
    mi, mj, mk = masses[middle], masses[j], masses[k]
    m = mj + mk
    M = m + mi
    A = mj * mk
    B = mi * m
    n = A / m
    try:
        W = -energy(rows).hi
    except ZeroDivisionError:
        return None
    if W <= 0:
        return None
    L2 = angular_momentum_squared(rows)
    K = 2 * W * M * L2
    far = B * (1 + excess) ** 2
    for y in (t, 2 + excess):
        if (A / y + B) ** 2 * (A * y**2 + far) >= K:
            return None

    z = min(t, M / (2 * mi))
    C = far + n * (M * z - mi * z**2)
    binding_fraction = 1 - (A + B) ** 2 * C / K
    if binding_fraction <= 0:
        return None
    D = far + A * t**2
    denominator = 1 - B**2 * D / K
    if denominator <= 0:
        return None
    bound = A / (W * denominator)
    return Gate(middle, t, binding_fraction, bound)


def confinement(rows, middle, cutoff, floor=F(1, 1000)):
    """Return the confined pair, width and optional diameter through any safe prefix.

    None means the exchange gate or initial separation check was inconclusive.
    Neither a width nor a diameter certifies that all future gaps stay safe.
    """
    from b_confined_pair import _diameter_from_width

    rows = tuple(rows)
    result = gate(rows, middle, cutoff)
    d = _fraction(floor)
    if d <= 0:
        raise ValueError("positive floor required")
    if result is None or d <= result.gap:
        return None

    def square(i, j):
        return sum((x - y) ** 2 for x, y in zip(rows[i][1], rows[j][1], strict=True))

    i = middle
    j, k = sorted((x for x in range(3) if x != i), key=lambda x: square(i, x))
    if min(square(i, j), square(j, k)) < d**2 or square(i, j) >= square(i, k):
        return None
    m, n, c = (F(rows[x][0]) for x in (i, j, k))
    binding = -energy(rows).hi
    # The gate bound implies binding > n*c/d.
    width = m * (n + c) / (binding - n * c / d)
    radius2 = sum(
        (z - (m * x + n * y) / (m + n)) ** 2
        for x, y, z in zip(rows[i][1], rows[j][1], rows[k][1], strict=True)
    )
    bound = _diameter_from_width(m, n, c, d, radius2, width, binding)
    return (i, j), width, bound


def replay_scaled_hits():
    """Recompute the two short hit prefixes used in note 107, section 4."""
    import any_start_map
    import b_forward_fates as forward

    forward._load()
    solver = any_start_map.LOADED["any"]
    original = any_start_map.draw("litmas", 1059)
    for scale, steps in ((16, 5), (13, 6)):
        rows = [(m, [x / scale**2 for x in p], [scale * x for x in u]) for m, p, u in original]
        start, _, near = solver._read(rows, None, "1/1000", solver._G)
        with solver._ell._keep(160):
            run = solver._settled._Watched(start.bodies, start.strength, 160)
            close = (near / run.length).value
            for _ in range(steps):
                run, hit = solver._settled._advance(run, None, close, near, lambda: None)
                if hit is not None:
                    break
            pair, low, high = forward._strict_hit(hit, f"1059 scaled by {scale}")
            if pair != (0, 1) or run.steps != steps:
                raise ArithmeticError("different scaled endpoint")
            print(scale, steps, pair, run.clock().value, low, high)


if __name__ == "__main__":
    replay_scaled_hits()
