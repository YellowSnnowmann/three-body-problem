"""Enclose the entire Cartesian state on the way back through a distant section.

Note 51 joins the interval code to the mechanical estimates of notes
37, 49 and 50. I read b_trip_clock, b_inner_phase and the interval and
Jacobi helpers they use. The force estimates, the branch of the Kepler
equation and the prefix of the actual motion are hand joins. The initial
draw uses floats to choose fractions. All box operations are rational.
"""

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction as F
from math import factorial

import any_start_map
import b_transit
import b_transit_sample as sample
import b_trip_clock
import what_could_be_kept_map as kept
from b_departure import _inputs, _relative
from b_transit import PI
from what_could_be_kept_map import _Iv as Iv

Vector = tuple[Iv, ...]


def _cross(x, y):
    return tuple(x[i] * y[j] - x[j] * y[i] for i, j in ((1, 2), (2, 0), (0, 1)))


def _linear(a, x, b, y):
    return tuple(a * i + b * j for i, j in zip(x, y, strict=True))


def _norm(x):
    return sum(i.square() for i in x).root()


def _widen(x, radius):
    return tuple(i.widen(radius) for i in x)


def _trig(x, sine):
    """Sine or cosine at a single argument in [0,4], in radians."""
    if not 0 <= x <= 4:
        raise ValueError("trig argument out of range")
    square = Iv(x).square()
    p = Iv(1)
    for j in reversed(range(3 if sine else 2, 41, 2)):
        p = 1 - p * square / (j * (j - 1))
    value = x * p if sine else p
    return value.widen(F(4**40, factorial(40))).meet(Iv(-1, 1))


def _inverse(mean, e):
    """Bracket the solution of eta - e sin eta = mean on [0, pi]."""
    if not (0 <= mean <= PI.lo and 0 <= e < 1):
        raise ValueError("expected one positive half-turn of an elliptic orbit")
    lo, hi = F(0), F(4)
    for _ in range(48):
        mid = (lo + hi) / 2
        residual = mid - e * _trig(mid, True) - mean
        if residual.lo > 0:
            hi = mid
        elif residual.hi < 0:
            lo = mid
        else:
            gap = max(residual.hi, -residual.lo) / (1 - e)
            return Iv(lo, hi).meet(Iv(mid).widen(gap))
    return Iv(lo, hi)


def _anomaly(turns, e):
    """Return the sign and absolute eccentric anomaly on one open half-turn."""
    shift = (turns.lo + F(1, 2)) // 1
    sign = 1 if turns.lo > shift else -1
    mean = 2 * PI * sign * (turns - shift)
    if mean.lo <= 0 or mean.hi >= PI.lo:
        raise ArithmeticError("phase interval reaches a binary extremum")
    lo, hi = _inverse(mean.lo, e.lo), _inverse(mean.hi, e.hi)
    return sign, Iv(lo.lo, hi.hi)


def _pieces(sign, angle, count):
    """Enclose cosine and signed sine on each slice of the anomaly."""
    if not 0 <= angle.lo <= angle.hi <= PI.lo:
        raise ArithmeticError("anomaly may cross the end of the half-turn")
    left = angle.lo
    cs, sn = _trig(left, False), _trig(left, True)
    for i in range(1, count + 1):
        right = angle.lo + i * (angle.hi - angle.lo) / count
        cr, sr = _trig(right, False), _trig(right, True)
        sine = sn.hull(sr)
        if 2 * left <= PI.hi and 2 * right >= PI.lo:
            sine = sine.hull(Iv(1))
        yield cs.hull(cr), sign * sine
        left, cs, sn = right, cr, sr


def _outer(y, v, section, total, binding, dh, dd):
    """Invert the outer eccentricity vector at the section, using negative R'."""
    h0 = _cross(y, v)
    h = _widen(h0, dh)
    h2 = _norm(h0).widen(dh).square()
    angular = h2 / (total * section)
    rate2 = (2 - angular) * total / section - 2 * binding
    ecc2 = 1 - 2 * binding * h2 / total**2
    if rate2.lo <= 0 or ecc2.lo <= 0:
        raise ArithmeticError("need a transverse return with nonzero outer eccentricity")
    rate = -rate2.root()
    start = _linear(1 / total, _cross(v, h0), -1 / section, y)
    ecc = _widen(start, dd)
    direction = _linear((angular - 1) / ecc2, ecc, rate / (total * ecc2), _cross(h, ecc))
    return tuple(section * x for x in direction), _linear(
        rate, direction, 1 / section, _cross(h, direction)
    )


def _inner(q, u, m, turns, g, ds, de, slices):
    """Use eccentricity and angular momentum to orient the returning Kepler ellipse."""
    s0 = _cross(q, u)
    s = _widen(s0, ds)
    start = _linear(1 / m, _cross(u, s0), -1 / _norm(q), q)
    e = _norm(start).widen(de).meet((1 - (g * _norm(s0).widen(ds) / m).square()).root())
    if e.lo <= 0 or e.hi >= 1:
        raise ArithmeticError("pericentre axis or ellipticity unresolved")
    axis = tuple(z / e for z in _widen(start, de))
    second = tuple(z * g / m for z in _cross(s, axis))
    a = m / g.square()
    sign, angle = _anomaly(turns, e)
    for cs, sn in _pieces(sign, angle, slices):
        speed = g / (1 - e * cs)
        position = _linear(a * (cs - e), axis, a * sn, second)
        velocity = _linear(-speed * sn, axis, speed * cs, second)
        yield position, velocity


def _hull(vectors):
    return tuple(
        Iv(min(t.lo for t in group), max(t.hi for t in group))
        for group in zip(*vectors, strict=True)
    )


def _tides(q, u, y, section, alpha, beta):
    """Excess potential, binary power and spin rate, up to positive factors."""
    radius = _norm(q)
    w = tuple(x / radius for x in q)
    direction = tuple(x / section for x in y)
    z = kept._dot(w, direction)
    delta = radius / section
    x, t = 2 * z + beta * delta, -2 * z + alpha * delta
    b = (1 + beta * delta * x).root()
    a = (1 + alpha * delta * t).root()

    def remainder(h):
        return (2 + h) / (2 * h * (1 + h).square())

    potential = beta * x.square() * remainder(b) + alpha * t.square() * remainder(a) - F(1, 2)
    diff = (a.square() + a * b + b.square()) * (2 * z + (beta - alpha) * delta)
    diff /= (a + b) * a * b * (a * b).square()
    scale = alpha / (a * a.square()) + beta / (b * b.square())
    work = kept._dot(u, direction) * diff - kept._dot(u, w) * scale
    torque = kept._dot(_cross(q, u), _cross(w, direction)) * diff
    return potential, work, torque


def _signs(values):
    return "".join("+" if x.lo > 0 else "-" if x.hi < 0 else "?" for x in values)


@dataclass(frozen=True)
class Reentry:
    """Jacobi vectors and centre-frame coordinates in original body order."""

    far: int
    elapsed: Iv
    q: Vector
    u: Vector
    y: Vector
    v: Vector
    position: tuple[Vector, ...]
    velocity: tuple[Vector, ...]
    launch_signs: str
    return_signs: str


@dataclass(frozen=True)
class _TripInputs:
    """Exact shared input bounds extracted from a verified trip record."""

    clock: b_trip_clock.Clock
    trip: b_transit.Transit
    i: int
    j: int
    m: F
    c: F
    n: F
    f: F
    alpha: F
    beta: F
    q: list[Iv]
    u: list[Iv]
    y: list[Iv]
    v: list[Iv]
    h: F
    pull: F
    both: F
    binding: Iv
    dh: F
    dd: F
    g: Iv
    de: F


def _trip_inputs(record):
    """Return the shared exact bounds used by reentry and note 105.

    The interface joins the trip clock and section verification to the
    Cartesian record by reading; its component enclosures are computed here.
    """
    clock = b_trip_clock.clock(record)
    trip = sample.verify(record)
    rows = any_start_map.draw("litmas", record["number"])
    boxes = [sample._decode(record[key]) for key in ("position", "velocity")]
    masses, pos, vel, _ = _inputs(rows, *boxes, sample.D)
    if len(pos[0]) != 3:
        raise ValueError("expected a spatial state")
    k = trip.far
    i, j = (t for t in range(3) if t != k)
    m, c = masses[i] + masses[j], masses[k]
    total = m + c
    n, f = masses[i] * masses[j] / m, m * c / total
    alpha, beta = masses[i] / m, masses[j] / m
    q, y = _relative(pos, i, j, k, alpha, beta)
    u, v = _relative(vel, i, j, k, alpha, beta)
    sec = trip.section
    a, s = trip.pair_max, sec.lo
    shape = 1 - a / s
    potential = total * (n / m) * a**2 / shape**3
    force = 3 * potential / shape
    tide = 2 * c * a / shape**3
    h = _norm(_cross(y, v)).hi + trip.spin_loss / f
    pull = total - h**2 / s - force / s**2
    if pull <= 0:
        raise ArithmeticError("unresolved inward pull")
    # Integrate R^-3 on each leg, using the actual enclosure of the maximum.
    gap = 1 / s - 1 / trip.maximum
    leg = ((2 * gap / pull).root() * (gap / 3 + 1 / trip.maximum)).hi
    both = min(2 * leg, clock.elapsed.hi / s**3)
    work = force * ((1 / s**3 - 1 / trip.maximum.hi**3) / 3 + h * leg / s**2)
    binding = clock.binding.widen(work)
    dh = min(trip.spin_loss / f, F(3, 2) * potential * both)
    dd = force / total * (1 / s**2 - 1 / trip.maximum.hi**2 + 2 * h * both / s)
    cost = f / n * (potential / s**3 + work)
    g = (-2 * (kept.energy(rows) + f * clock.binding) / n).widen(2 * cost).root()
    if g.lo <= 0:
        raise ArithmeticError("unresolved inner binding")
    de = 2 * tide * both / g.lo
    return _TripInputs(
        clock,
        trip,
        i,
        j,
        m,
        c,
        n,
        f,
        alpha,
        beta,
        q,
        u,
        y,
        v,
        h,
        pull,
        both,
        binding,
        dh,
        dd,
        g,
        de,
    )


def reentry(record, *, slices=16):
    """Enclose all coordinates at the return of a spatial trip of note 37."""
    if type(slices) is not int or slices < 1:
        raise ValueError("positive integer slice count required")
    inputs = _trip_inputs(record)
    clock, trip = inputs.clock, inputs.trip
    k = trip.far
    i, j, m, c = inputs.i, inputs.j, inputs.m, inputs.c
    n, f, alpha, beta = inputs.n, inputs.f, inputs.alpha, inputs.beta
    q, u, y, v = inputs.q, inputs.u, inputs.y, inputs.v
    binding, dh, dd, g, de = inputs.binding, inputs.dh, inputs.dd, inputs.g, inputs.de
    sec = trip.section
    total = m + c
    y1, v1 = _outer(y, v, sec, total, binding, dh, dd)
    pieces = list(_inner(q, u, m, clock.phase.turns, g, dh * f / n, de, slices))
    q1, u1 = (_hull(vectors) for vectors in zip(*pieces, strict=True))
    launch = _tides(q, u, y, sec, alpha, beta)
    final = _hull(_tides(x, w, y1, sec, alpha, beta) for x, w in pieces)

    def centred(inner, outer):
        bodies = {
            i: _linear(-beta, inner, -c / total, outer),
            j: _linear(alpha, inner, -c / total, outer),
            k: tuple(z * m / total for z in outer),
        }
        return tuple(bodies[t] for t in range(3))

    return Reentry(
        k,
        clock.elapsed,
        q1,
        u1,
        y1,
        v1,
        centred(q1, y1),
        centred(u1, v1),
        _signs(launch),
        _signs(final),
    )


def _jacobi(rows, record, k):
    boxes = [sample._decode(record[key]) for key in ("position", "velocity")]
    masses, pos, vel, _ = _inputs(rows, *boxes, sample.D)
    i, j = (t for t in range(3) if t != k)
    m = masses[i] + masses[j]
    pair = (i, j, k, masses[i] / m, masses[j] / m)
    q, y = _relative(pos, *pair)
    u, v = _relative(vel, *pair)
    return q, u, y, v


def _check_bracket(record, before, after):
    """Compare a direct ellipsoid bracket with the clock prediction."""
    result = reentry(record)
    trip = sample.verify(record)
    section = trip.section
    rows = any_start_map.draw("litmas", record["number"])
    masses = [F(row[0]) for row in rows]
    products = [masses[i] * masses[j] for i, j in kept.PAIRS]
    reduced = [masses[i] * masses[j] / (masses[i] + masses[j]) for i, j in kept.PAIRS]
    energy = kept.energy(rows).hi
    if energy >= 0:
        raise ArithmeticError("expected negative energy")
    speed = Iv(2 * sum(products) / (sample.D * min(reduced))).root().hi
    t1, t2 = (F(r["time"]) - F(record["time"]) for r in (before, after))
    if not result.elapsed.lo <= t1 < t2 <= result.elapsed.hi:
        raise ArithmeticError("time bracket outside prediction")
    q, u, y, v = _jacobi(rows, before, result.far)
    end = _jacobi(rows, after, result.far)
    if _norm(y).lo <= section.hi or _norm(end[2]).hi >= section.lo:
        raise ArithmeticError("no strict inward bracket")

    # Check back to the earliest return from note 37, without using the refined clock.
    dt = t1 - trip.elapsed.lo
    small = sum(products) / -energy
    gap = section.lo / 2 - small
    if gap <= small or _norm(q).hi >= small or dt < 0:
        raise ArithmeticError("unclear separation of the outer body")
    acceleration = sum(masses) / gap**2
    outer_speed = _norm(v).hi + acceleration * dt
    if outer_speed * dt >= section.lo / 2:
        raise ArithmeticError("outer radius might have halved")
    change = outer_speed**2 + (_norm(y).hi + outer_speed * dt) * acceleration
    if kept._dot(y, v).hi + dt * change >= 0:
        raise ArithmeticError("an earlier crossing is possible")

    # Enclose motion from the lower end of the bracket through the root.
    acceleration = 2 * sum(masses) / sample.D**2
    direct = _widen(q + y, speed * (t2 - t1)) + _widen(u + v, acceleration * (t2 - t1))
    predicted = result.q + result.y + result.u + result.v
    if not all(p.lo <= x.lo <= x.hi <= p.hi for p, x in zip(predicted, direct, strict=True)):
        raise ArithmeticError("direct box outside prediction")
    return Iv(t1, t2)


def replay(record):
    """Check by running the original solver all the way back through the section."""
    any_start_map.load()
    mod = any_start_map.LOADED["any"]
    rows = any_start_map.draw("litmas", record["number"])
    start, _, near = mod._read(rows, None, "1/1000", mod._G)
    bits = record["bits"]
    trip = sample.verify(record)

    def box(run):
        now = run.now()
        return dict(
            time=str(run.clock().value),
            steps=run.steps,
            position=sample._encode(sample._bounds(now, "place")),
            velocity=sample._encode(sample._bounds(now, "velocity")),
        )

    def radius(run):
        return _norm(_jacobi(rows, box(run), trip.far)[2])

    def advance(run, horizon=None):
        new, hit = mod._settled._advance(run, horizon, close, near, lambda: None)
        if hit is not None:
            raise ArithmeticError("uncertified separation")
        return new

    with mod._ell._keep(bits):
        run = mod._settled._Watched(start.bodies, start.strength, bits)
        close = (near / run.length).value
        for _ in range(record["steps"]):
            run = advance(run)
        if any(record[k] != v for k, v in box(run).items()):
            raise ArithmeticError("changed prefix")
        launch = run.clock().value
        while run.clock().value < launch + trip.elapsed.lo:
            before = mod._settled._saved(run)
            run = advance(run)
        while radius(run).lo > trip.section.hi:
            if run.clock().value > launch + trip.elapsed.hi:
                raise ArithmeticError("missed section")
            before = run
            run = advance(mod._settled._saved(before))
        if radius(before).lo <= trip.section.hi or radius(run).hi >= trip.section.lo:
            raise ArithmeticError("uncertain bracket")
        while run.clock().value - before.clock().value > F(1, 10**13):
            mid = advance(mod._settled._saved(before), (before.passed + run.passed) / 2)
            if radius(mid).lo > trip.section.hi:
                before = mid
            elif radius(mid).hi < trip.section.lo:
                run = mid
            else:
                raise ArithmeticError("uncertain side of section")
        return _check_bracket(record, box(before), box(run))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay-short", action="store_true", help="Replay the short trip of 554")
    parser.add_argument("--replay-1965", action="store_true", help="Replay draw 1965")
    options = parser.parse_args()
    print("Draw, steps, upper bounds on diameters x 10⁶ in q, u, Y, V, tide signs out and in")
    for row in json.loads(sample.DATA.read_text()):
        result = reentry(row)
        widths = []
        for vector in (result.q, result.u, result.y, result.v):
            diameter = _norm(tuple(Iv(x.hi - x.lo) for x in vector)).hi
            widths.append(-((-(10**6) * diameter) // 1))
        print(row["number"], row["steps"], *widths, result.launch_signs, result.return_signs)
        if (options.replay_short and row["steps"] == 20032) or (
            options.replay_1965 and row["number"] == 1965
        ):
            bracket = replay(row)
            print("Elapsed, direct x 10¹²", sample._interval(bracket.lo, bracket.hi, 10**12))
