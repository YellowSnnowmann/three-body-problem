"""An exact sufficient condition for permanent escape and no subsequent hit.

The inputs are exact starting rows and a later box on their motion, in physical
units with G = 1. Checking arrival in the box and safety up to then are separate
joins. This module checks rational inequalities. The following hand proof joins
them to Newton's equations. I read note 15, tree_escapes_sooner and the interval
code of what_could_be_kept_map. No external papers are used.

Write r for the pair gap and R for the third body's distance from the pair centre.
Let S be R at the box time, v = R' then, M total mass, m pair mass, c third mass,
A the product of the two pair masses and n = A/m, f = cm/M the reduced masses.
The pair masses are mp and mq with p ≥ q. Write s for inner angular momentum and h
for outer *specific* angular momentum. Conservation gives s + f h constant.
Here E is the total energy in the centre frame. Subscripts zero refer to the box time.

Try r < a and |s - s₀| < L, with pa < S. Then |h| ≥ k = max(0,|h₀| - L/f).
Define C(R) = q/(R - pa) + p/(R + qa). For R ≥ S the outer potential magnitude
is at most f M C(R), and the inward pull per unit outer mass at most -M C'(R).
Indeed the distances have squares R² + p²r² - 2Rpr t and R² + q²r² + 2Rqr t
for some cosine t. For inverse first or second powers, the weighted sum is
convex in t, so maximal at an endpoint. At t = 1 the power series in r/R
has coefficients proportional to qp^j + p(-q)^j ≥ 0. At t = -1 the odd
coefficients change sign. Thus t = 1 and r = a bound both weighted sums.
In particular, C(R) - 1/R = p q a²/[R (R - pa) (R + qa)]. The first loss
in the radial work estimate is quadratic in the pair size.

R'' ≥ k²/R³ + M C'(R). Integrate on any outward segment. With x = S/R, set
Q = k²/S² and w² = v² + Q - 2M C(S). Then

    R'² ≥ w² + 2M C(R) - Q x² ≥ w²(1-x) + b² x.

One may use b² = v² - 2M(C(S) - 1/S) by C(R) ≥ 1/R. One may also use
b² = v² when Q ≥ 2M(-S C'(S) - C(S)). Indeed g(x) = C(S/x)/x is convex
by its nonnegative series, so x C(S) - C(R) ≤ x(1-x) g'(1). The correction
terms C(S) - 1/S and -S C'(S) - C(S) decrease with S by the same series.
Use lower bounds for Q and v and upper bounds for C(S) and both corrections.

Require v, w and b strictly positive. As in note 15, differentiate the third's
field along the pair segment. Projecting perpendicular to the pair bounds
the torque by 3 n c a² T/(2R³). Here T is the sum for u = p,q of the integrals
of (1 - z a/S)^(-3) from z = 0 to u. Indeed the field derivative in a unit
direction has perpendicular part of size 3|cos θ sin θ|/distance³ and each
segment point has distance ≥ R - z a. Substitute x = S/R. Total spin loss is
at most n c a² T/S² times

    (3/2) integral_0^1 x / sqrt(w²(1-x)+b²x) dx = (b + 2w)/(b + w)².

The integral follows by substituting the square root, or directly if b = w.
Using smaller positive b and w only increases the integral. This bound
must be strictly below L.

The outer kinetic energy is f(R'² + |h|²/R²)/2. The first integrated inequality
therefore gives outer energy ≥ f w²/2, so pair energy ≤ -P = E - f w²/2.
Require P > 0 and l = |s₀| - L > 0. The transverse pair kinetic energy gives

    P r² - A r + l²/(2n) ≤ 0.

Use a lower bound on P and on l here. Put D = A + sqrt(A² - 2 P l²/n).
The lesser root l²/(n D) must exceed the hit distance and the greater root
D/(2 P) must be below a. An upper bound for D suffices for both.
Also require S - pa above the hit distance. Starting with r < a and v > 0,
these strict bounds prevent a first failure of either trial bound or of R' > 0.
All distances stay above a positive floor, so energy bounds the relative speeds
and the solution continues for ever. R increases at least linearly.
The loop proposes a and L by increasing trial values. Only a simultaneous
strict check, made before either trial value changes, returns a certificate.
"""

from dataclasses import dataclass
from fractions import Fraction

import what_could_be_kept_map as kept


@dataclass(frozen=True)
class Departure:
    """Bounds from the box time forward, with zero-based leaver index."""

    leaver: int
    speed: Fraction
    pair_min: Fraction
    pair_max: Fraction
    far_min: Fraction
    spin_loss: Fraction


def _relative(box, i, j, k, alpha, beta):
    first, second, third = box[i], box[j], box[k]
    gap = [y - x for x, y in zip(first, second, strict=True)]
    away = [z - (alpha * x + beta * y) for x, y, z in zip(first, second, third, strict=True)]
    return gap, away


def _trial(masses, positions, velocities, energy, k, d):
    i, j = sorted((p for p in range(3) if p != k), key=masses.__getitem__, reverse=True)
    m, c = masses[i] + masses[j], masses[k]
    total, product = m + c, masses[i] * masses[j]
    alpha, beta = masses[i] / m, masses[j] / m
    n, f = product / m, c * m / total
    gap, away = _relative(positions, i, j, k, alpha, beta)
    rate, velocity = _relative(velocities, i, j, k, alpha, beta)
    radius = kept._dot(away, away).root()
    s = radius.lo
    r = kept._dot(gap, gap).root().hi
    if s <= alpha * r + d or r <= d:
        return None
    v = (kept._dot(away, velocity) / radius).lo
    if v <= 0 or kept._dot(velocity, velocity).hi * radius.hi <= 2 * total:
        return None
    spin = n * kept._cross_square(gap, rate).root().lo
    h = kept._cross_square(away, velocity).root().lo

    # Trial bounds only grow. A failed search or insufficient precision is inconclusive.
    a, loss = kept._up(r * 1001 / 1000), Fraction(0)
    for _ in range(16):
        if s - alpha * a <= d or loss >= spin:
            return None
        lower = kept._down(max(0, h - loss / f) ** 2 / radius.hi**2)
        near, far = s - alpha * a, s + beta * a
        potential = beta / near + alpha / far
        w2 = v**2 + lower - 2 * total * potential
        correction = 2 * total * (s * (beta / near**2 + alpha / far**2) - potential)
        b2 = v**2 if lower >= correction else v**2 - 2 * total * (potential - 1 / s)
        if min(w2, b2) <= 0:
            return None
        w, b = kept._Iv(w2).root().lo, kept._Iv(b2).root().lo
        if min(w, b) <= 0:
            return None
        torque = sum(u * (2 - u * a / s) / (2 * (1 - u * a / s) ** 2) for u in (alpha, beta))
        drift = kept._up(n * c * a**2 * torque * (b + 2 * w) / (s**2 * (b + w) ** 2))
        binding = kept._down(f * w2 / 2 - energy)
        if binding <= 0:
            return None
        moment = (spin - loss) ** 2 / n
        discriminant = product**2 - 2 * binding * moment
        if discriminant < 0:
            return None
        denom = product + kept._Iv(discriminant).root().hi
        lo = kept._down(moment / denom)
        hi = kept._up(denom / (2 * binding))
        if lo <= d:
            return None
        if drift < loss and hi < a:
            return Departure(k, min(w, b), lo, hi, near, drift)
        if drift >= loss:
            loss = kept._up(drift * 1001 / 1000)
        if hi >= a:
            a = kept._up(hi * 1001 / 1000)
    return None


def departure(rows, positions, velocities, d=Fraction(1, 1000)):
    """Certify escape for a box on the input motion or return None if inconclusive.

    rows has three (mass, position, velocity) triples at the start. The two
    later boxes each have three vectors of (lower, upper) pairs. All inputs
    must be integers or fractions. A certificate covers only times from the
    later box, assuming it encloses the state on the given motion.
    """
    masses, p, u, energy = _inputs(rows, positions, velocities, d)
    for k in range(3):
        result = _trial(masses, p, u, energy, k, d)
        if result is not None:
            return result
    return None


def _inputs(rows, positions, velocities, d):
    if any(len(seq) != 3 for seq in (rows, positions, velocities)):
        raise ValueError("expected three bodies")
    vectors = [v for _, p, u in rows for v in (p, u)]
    dims = {len(v) for seq in (vectors, positions, velocities) for v in seq}
    if len(dims) != 1 or not dims <= {2, 3}:
        raise ValueError("expected a common dimension of two or three")
    values = [d, *(x for m, p, u in rows for x in (m, *p, *u))]
    values.extend(x for seq in (positions, velocities) for v in seq for pair in v for x in pair)
    if any(not isinstance(x, int | Fraction) for x in values):
        raise TypeError("use integers or fractions")
    masses = [Fraction(row[0]) for row in rows]
    if min(masses) <= 0 or d <= 0:
        raise ValueError("expected positive masses and hit distance")
    energy = kept.energy(rows).hi
    p, u = (
        [[kept._Iv(lo, hi) for lo, hi in vector] for vector in seq]
        for seq in (positions, velocities)
    )
    return masses, p, u, energy
