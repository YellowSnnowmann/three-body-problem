"""Two exact starts differing only in the sign of the binary radial velocity.

See note 44. The hand joins are the rotating Euler solution, the motion
inside the ellipsoid steps and the future bounds of b_departure. I read
the step interface in b_level_escape and the estimates in b_departure.
The tests here check rational data, with no external physical inputs.
"""

from fractions import Fraction as F

import b_departure
import b_level_escape
import b_match_level
import what_could_be_kept_map as kept


def _check(condition):
    if not condition:
        raise ArithmeticError("radial flip test failed")


def twins():
    """Construct the bounded and escaping starts, checking the central shape."""
    masses = (F(6341, 8200), F(1777, 8200), F(1, 100))
    x = (F(0), F(1), F(3, 2))
    initial = [(m, (r, F(0)), (r / 2, r)) for m, r in zip(masses, x, strict=True)]
    changed = b_level_escape.reflect(initial, (1, 0, 0))
    k = F(859, 900)
    for i in range(3):
        pull = sum(masses[j] * (x[j] - x[i]) / abs(x[j] - x[i]) ** 3 for j in range(3) if j != i)
        centre = sum(m * r for m, r in zip(masses, x, strict=True))
        _check(pull == -k * (x[i] - centre))
    _check(k > F(5, 8) and 1 / (2 * k) > F(1, 2) and k / (k - F(5, 8)) < 3)
    for rows, radial in ((initial, F(1, 2)), (changed, F(-1, 2))):
        _check(kept.energy(rows).hi < 0)
        _check(b_match_level.levels(rows)[0].qualifies())
        _check([tuple(p) for _, p, _ in rows] == [(r, 0) for r in x])
        v = [u for _, _, u in rows]
        _check(v[1][0] - v[0][0] == radial)
        _check([u[1] for u in v] == list(x))
        _check(tuple(v[2]) == (F(3, 4), F(3, 2)))
        _check(masses[0] * v[0][0] + masses[1] * v[1][0] == masses[1] / 2)
    return initial, changed


def check_escape():
    """Run the twenty accepted steps and the permanent escape test."""
    _, changed = twins()
    box = b_level_escape._box(changed, 20, 96)
    result = b_departure.departure(changed, *box)
    _check(result is not None and result.leaver == 2)
    _check(result.speed > F(56, 100) and result.pair_min > F(67, 100) and result.far_min > 4)
    return result


if __name__ == "__main__":
    check_escape()
    print("Binary radial speed +1/2 gives a bounded Euler motion.")
    print("With -1/2, body 2 escapes with radial speed above 0.56 after step 20.")
