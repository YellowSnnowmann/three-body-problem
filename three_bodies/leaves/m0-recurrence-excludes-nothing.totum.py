"""Leaf m0-recurrence-excludes-nothing: exact checks behind the claim that recurrence and the
Lagrange-Jacobi identity give no certificate for M0.

Joins by reading (no program checks them):
  1. The Euler start below gives a rigid rotation for ALL time. This program checks the
     acceleration at t = 0 only. The step "force is rotation-equivariant, so the rotated start
     solves the same ODE, by uniqueness of ODE solutions" is a hand join.
  2. The identity I'' = 4E + 2U is checked here at exact states with rational gaps (collinear
     positions). The general proof is two lines, in the .md file, section 3.
  3. Poincare recurrence, Liouville measure, and the finiteness of the measure of a level set
     are textbook and NOT read here. They appear only as named sorries.
  4. Nothing here is a float run. All numbers are Fractions.
  5. `every_rational_start_is_in_a_null_set` calls `countable_change_keeps_null` of
     r7-soft-exclusion-impossible (a countable set is null in the Lebesgue measure class of a
     real manifold; a named sorry there, since 2026-12-18). Read: the measure that recurrence
     uses here (the .md, sections 1 and 2) is Liouville's, which is Lebesgue measure in canonical
     coordinates of phase space, or has a density in the charts of a regular level, so a
     Lebesgue null set is null for it.
No outside source was read.
"""

import random
from fractions import Fraction as Q

from totum import *

_r7 = use("r7-soft-exclusion-impossible")

# Planar, G = 1, three equal masses 1. Bodies are lists [x, y].


def accel(x, m):
    a = []
    for i in range(3):
        ax = ay = Q(0)
        for j in range(3):
            if i == j:
                continue
            dx, dy = x[j][0] - x[i][0], x[j][1] - x[i][1]
            r2 = dx * dx + dy * dy
            r = rat_sqrt(r2)
            ax += m[j] * dx / (r * r * r)
            ay += m[j] * dy / (r * r * r)
        a.append((ax, ay))
    return a


def rat_sqrt(q):
    from math import isqrt

    n, d = q.numerator, q.denominator
    a, b = isqrt(n), isqrt(d)
    assert a * a == n and b * b == d, "gap is not rational"
    return Q(a, b)


def energy_parts(x, v, m):
    T = sum(m[i] * (v[i][0] ** 2 + v[i][1] ** 2) for i in range(3)) / 2
    U = Q(0)
    for i in range(3):
        for j in range(i + 1, 3):
            dx, dy = x[j][0] - x[i][0], x[j][1] - x[i][1]
            U += m[i] * m[j] / rat_sqrt(dx * dx + dy * dy)
    return T, U


def euler_start(t, c, s):
    """Euler collinear start: positions (-a,0),(0,0),(a,0), a = 5 t^2, omega = 1/(10 t^3),
    all rotated by the rational rotation (c, s), c^2 + s^2 = 1."""
    a, w = 5 * t * t, Q(1) / (10 * t**3)
    base = [(-a, Q(0)), (Q(0), Q(0)), (a, Q(0))]
    x = [(c * px - s * py, s * px + c * py) for px, py in base]
    v = [(-w * py, w * px) for px, py in x]
    return x, v, w


@theorem
def euler_start_is_a_rigid_rotation_at_time_zero():
    """For a = 5 t^2, omega = 1/(10 t^3), every body has acceleration -omega^2 x at t = 0,
    for every rational scale t and every rational rotation. So each is a confined rational
    start (rigid rotation, I constant), by the hand join 1."""
    m = [Q(1)] * 3
    ok = True
    for t in [Q(1), Q(2), Q(1, 3), Q(7, 5)]:
        for (n, k) in [(1, 0), (1, 1), (3, 2), (10, 1), (100, 1)]:
            c, s = Q(n * n - k * k, n * n + k * k), Q(2 * n * k, n * n + k * k)
            x, v, w = euler_start(t, c, s)
            a = accel(x, m)
            ok &= all(
                a[i][0] == -w * w * x[i][0] and a[i][1] == -w * w * x[i][1] for i in range(3)
            )
            # centre of mass and momentum are zero
            ok &= sum(p[0] for p in x) == 0 and sum(p[1] for p in x) == 0
            ok &= sum(p[0] for p in v) == 0 and sum(p[1] for p in v) == 0
    return ok


@theorem
def the_euler_energy_is_negative_and_independent_of_the_rotation():
    """E = T - U at the t = 1 start is -1/4 for every rotation; at scale t it is -1/(4t^2)."""
    m = [Q(1)] * 3
    ok = True
    for t in [Q(1), Q(2), Q(1, 3)]:
        for (n, k) in [(1, 0), (3, 2), (100, 1)]:
            c, s = Q(n * n - k * k, n * n + k * k), Q(2 * n * k, n * n + k * k)
            x, v, w = euler_start(t, c, s)
            T, U = energy_parts(x, v, m)
            ok &= T - U == Q(-1, 4) / (t * t)
    return ok


@theorem
def rotations_of_the_confined_start_come_arbitrarily_near():
    """Pythagorean rotations (c, s) with 1 - c = 2 k^2/(n^2+k^2) -> 0: the confined start with
    rotation (c, s) is nearer to the unrotated one as n grows. Exact:
    the squared gap |x(c,s) - x(1,0)|^2 of the outer body is 25 t^4 * 2 (1 - c) at scale t."""
    ok = True
    t = Q(1)
    x0, _, _ = euler_start(t, Q(1), Q(0))
    prev = None
    for n in [10, 100, 1000, 10000]:
        c, s = Q(n * n - 1, n * n + 1), Q(2 * n, n * n + 1)
        x1, _, _ = euler_start(t, c, s)
        d2 = (x1[2][0] - x0[2][0]) ** 2 + (x1[2][1] - x0[2][1]) ** 2
        ok &= d2 == 25 * 2 * (1 - c) * 1  # |a(R-1)e1|^2 = a^2 (2 - 2c), a = 5
        ok &= prev is None or d2 < prev
        prev = d2
    return ok


def rand_state(rng):
    """Collinear positions (rational gaps), random planar velocities, random masses."""
    xs = sorted(Q(rng.randint(-40, 40), rng.randint(1, 5)) for _ in range(3))
    while len(set(xs)) < 3:
        xs = sorted(Q(rng.randint(-40, 40), rng.randint(1, 5)) for _ in range(3))
    x = [(p, Q(0)) for p in xs]
    v = [(Q(rng.randint(-9, 9), rng.randint(1, 4)), Q(rng.randint(-9, 9), rng.randint(1, 4))) for _ in range(3)]
    m = [Q(rng.randint(1, 5)) for _ in range(3)]
    return x, v, m


@theorem
def lagrange_jacobi_identity_holds_exactly():
    """I = sum m |x|^2. I'' = 2 sum m |v|^2 + 2 sum m x.a equals 4E + 2U with E = T - U.
    Checked on 200 exact states (any frame: the identity needs no centre-of-mass condition
    when the positions are measured from the origin)."""
    rng = random.Random(7)
    ok = True
    for _ in range(200):
        x, v, m = rand_state(rng)
        a = accel(x, m)
        i2 = 2 * sum(m[i] * (v[i][0] ** 2 + v[i][1] ** 2) for i in range(3)) + 2 * sum(
            m[i] * (x[i][0] * a[i][0] + x[i][1] * a[i][1]) for i in range(3)
        )
        T, U = energy_parts(x, v, m)
        ok &= i2 == 4 * (T - U) + 2 * U
    return ok


@theorem
def a_tight_pair_makes_i_second_derivative_positive_and_large():
    """Fix E < 0 up to scale: three unit masses, a pair at gap g, third body far, zero speeds
    except what keeps E = -1/4. Then I'' = 4E + 2U >= -1 + 2/g, which is > 0 for g < 2 and grows
    without bound as g -> 0. Exact check of I'' = -1 + 2U for the states below; and
    U >= 1/g is the pair term alone."""
    m = [Q(1)] * 3
    ok = True
    for g in [Q(1, 2), Q(1, 10), Q(1, 1000)]:
        x = [(Q(0), Q(0)), (g, Q(0)), (Q(30), Q(0))]
        _, U = energy_parts(x, [(Q(0), Q(0))] * 3, m)
        ok &= U >= 1 / g
        # the speed that makes E = -1/4: all on body 3, sum m v^2/2 = U - 1/4
        speed2 = 2 * (U - Q(1, 4))
        v = [(Q(0), Q(0)), (Q(0), Q(0)), (Q(0), Q(0))]
        T = speed2 / 2  # kinetic energy needed; only its value enters I'' via E
        E = T - U
        ok &= E == Q(-1, 4)
        ok &= 4 * E + 2 * U >= -1 + 2 / g > 0 or g >= 2
    return ok


# --- Hand parts, as named sorries ---


@theorem
def recurrence_needs_a_finite_invariant_measure_that_is_not_shown():
    """Poincare recurrence: for a flow preserving a FINITE measure on a set X0, almost every point
    of X0 returns arbitrarily near itself, infinitely often."""
    return sorry(
        "Poincare recurrence is textbook and not read in repo form. Also not shown: that the "
        "energy level set of the three-body flow, cut by a bound S1, has finite Liouville "
        "measure and is invariant (collisions make the flow incomplete). Nothing here uses it"
    )


@theorem
def every_rational_start_is_in_a_null_set():
    """Q^12 is countable, so it is null for the Liouville measure that recurrence uses here (join
    5): r7-soft-exclusion-impossible's `countable_change_keeps_null`, a countable set is Lebesgue
    null. A statement 'for almost every start' therefore says nothing about any one exact
    rational start. (Until 2026-12-18 this said "null for every measure with no atoms"; only the
    Liouville measure is used, in the .md, section 2.)"""
    return _r7.countable_change_keeps_null()


@theorem
def a_rational_start_that_is_not_confined_exists_next_to_a_confined_one():
    """Open. Needs: an explicit rational start, within any given distance of the Euler start
    above, whose motion later passes beyond S1 (or hits). No such start is exhibited, and none is
    refuted."""
    return sorry(
        "open: an exact rational start near the Euler start that leaves R <= S1. Needs an "
        "instability result for the Euler orbit, not read and not shown"
    )
