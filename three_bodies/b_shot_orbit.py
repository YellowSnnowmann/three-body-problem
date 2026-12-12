"""A finite-budget shooting test for the unequal masses in notes 15, 16, 18 and 19.

The joins by reading are the uniform exterior safety bounds in the notes and the
enclosures returned by settled_by._advance and run.now(). Keep the pair fixed.
Use only exact integers and fractions, including when testing the sign of R'.
"""

from fractions import Fraction
from functools import cache

import any_start_map
from b_shoot import analytic_bracket, bracket_threshold
from chemlean import quantity


@cache
def _solver():
    if "any" not in any_start_map.LOADED:
        any_start_map.load()
    return any_start_map.LOADED["any"]


def _relative(vectors):
    """Body 3 relative to the centre of masses 1 and 3."""
    return [
        (c.least - (a.most + 3 * b.most) / 4, c.most - (a.least + 3 * b.least) / 4)
        for a, b, c in zip(*vectors, strict=True)
    ]


def _dot(a, b):
    lower, upper = 0, 0
    for u, v in zip(a, b, strict=True):
        products = [i * j for i in u for j in v]
        lower += min(products)
        upper += max(products)
    return lower, upper


def _radial_test(bodies):
    """Given an outward state, compare R R'^2 with 6 and 24 without taking roots."""
    y = _relative([b.place for b in bodies])
    v = _relative([b.velocity for b in bodies])
    r2_lo, r2_hi = _dot(y, y)
    lo, hi = _dot(y, v)
    if lo <= 0 or r2_lo <= 0:
        return None
    if hi**4 < 36 * r2_lo:
        return "return"
    if lo**4 > 576 * r2_hi:
        return "escape"
    if lo**4 > 9 * r2_hi:
        # R'^2 > 3/R. While ascending, R'' >= -12/R^2, so the first
        # possible turn is more than one second away for R >= 100.
        return "advance"
    return None


def shot(S, speed, budget):
    """Classify one exterior ascent, or return None when the budget runs out.

    First test the work bounds in notes 16 and 18. Otherwise use at most budget
    accepted steps, each at most one physical second. The bit budget grows
    with the step budget. A precision failure always gives None.
    """
    if any(not isinstance(x, int | Fraction) for x in (S, speed)):
        raise TypeError("give the section and speed as fractions")
    S, speed = Fraction(S), Fraction(speed)
    if S < 100 or speed <= 0 or not 6 <= S * speed**2 <= 24:
        raise ValueError("require S >= 100 and 6 <= S w^2 <= 24 with w positive")
    if not isinstance(budget, int) or budget < 0:
        raise ValueError("budget must be a nonnegative integer")
    e = S * speed**2 / 12 - 1
    bound = Fraction(17, 6) * (60 / (13 * S)) ** 2
    if abs(e) > bound:
        return "escape" if e > 0 else "return"
    if S >= 10**8:
        corrected = e - Fraction(3, 64) / S**2
        if abs(corrected) > 310000 / S**3:
            return "escape" if corrected > 0 else "return"
    if not budget:
        return None
    rows = [
        (1, (-Fraction(3, 4), 0), (0, -Fraction(3, 2))),
        (3, (Fraction(1, 4), 0), (0, Fraction(1, 2))),
        (2, (S, 0), (speed, 0)),
    ]
    model = _solver()
    start = model._tree.start(rows)
    bits = 160 + budget.bit_length() ** 2
    near = quantity("0.0001 m")
    try:
        with model._ell._keep(bits):
            run = model._settled._Watched(start.bodies, start.strength, bits)
            step_cap = model._settled._horizon(run, quantity("1 s"))
            close = (near / run.length).value
            for _ in range(budget):
                decision = _radial_test(run.now())
                if decision != "advance":
                    return decision
                run, hit = model._settled._advance(
                    run, run.passed + step_cap, close, near, lambda: None
                )
                if hit is not None:
                    raise ArithmeticError("hit contradicts the exterior bounds")
            decision = _radial_test(run.now())
            return None if decision == "advance" else decision
    except model._ell._Lost:
        return None


def narrow(S, max_budget, bits=128):
    """Keep certified endpoints around a transition, unique only under note 16's conditions."""
    low, high = analytic_bracket(S, bits=bits)
    return bracket_threshold(
        low, high, lambda speed, budget: shot(S, speed, budget), max_budget=max_budget
    )


def planar_phase(S, speed, direction):
    """Note 19 for the circular 1,3 binary and mass 2 on a planar radial ray.

    The initial inner position and velocity are (1,0) and (0,2) relative
    to each other. Return means re-entry only. The analytic error bound
    and the no-hit test in the note are joined by reading.
    """
    x, y = direction
    if any(isinstance(t, bool) or not isinstance(t, int | Fraction) for t in (S, speed, x, y)):
        raise TypeError("use rational inputs")
    S, speed, x, y = map(Fraction, (S, speed, x, y))
    if x**2 + y**2 != 1:
        raise ValueError("expected a planar unit direction")
    if S < 10**40 or speed <= 0 or not 6 <= S * speed**2 <= 24:
        raise ValueError("require S >= 10^40 and 6 <= S v^2 <= 24 with v positive")
    mean = S * speed**2 / 12 - 1 - Fraction(3, 64) / S**2
    corrected = mean - Fraction(27, 128) * x * y * speed / S**3
    if abs(corrected) <= 10**15 / S**4:
        return None
    return "escape" if corrected > 0 else "return"
