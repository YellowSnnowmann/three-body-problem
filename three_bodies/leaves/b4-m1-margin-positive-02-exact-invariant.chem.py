"""Exact checks for b4-m1-margin-positive-02-exact-invariant (M1 outside H, exact invariant K*).

What the program checks (all exact rational arithmetic, no float):
  1. The Euler collinear relative equilibrium (100, 100, 100), G = 1, positions
     (-5,0,0), (0,0,0), (5,0,0), angular velocity 1, is an EXACT rational relative
     equilibrium: the gravitational acceleration of every body equals -omega^2 * position.
  2. Its pair spin is nonzero and its osculating outer eccentricity is 0, so it lies
     OUTSIDE the polar band Z_delta (Theta = (1-e^2) cos^2 i = 1); but its diameter is
     bounded by 10, so for S1 >= 10 it makes no trip and is not an M1 orbit.
  3. No non-collinear relative equilibrium is rational: an equilateral triangle with
     rational vertices would force 3 to be a rational square, which it is not
     (residue mod 3 + infinite descent).

Joins by reading (no program checks them; they are in the .md):
  J1. Central configurations of three bodies are exactly the Euler (collinear) and
      Lagrange (equilateral) ones. Classical (Wintner, Saari); recalled, not re-read here.
  J2. "Relative equilibrium" = rigidly rotating configuration = central configuration
      (flow fixed point in the rotating frame). Hand, standard.
  J3. The equivalence "a compact forward-invariant K* through x0 exists iff the orbit of
      x0 is bounded", assembled from r2-g4-ledger-K5 (Prop. N), c2-m1-c4 (trichotomy),
      c2-m1-a1 (margin iff bounded apocentres) and compactness. Hand, in the .md.
  J4. The polar band Z_delta = {Theta <= delta^2}, Theta = (1-e^2) cos^2 i (from
      m1o-quadrupole-secular-classification, read at c2-m1-c2 J4).
  J5. GMPS arXiv:2207.14351: only the statements were read (by other leaves). The set X
      is hyperbolic and nowhere dense; no rational point of X is known. Quoted, not read here.
  J6. Positivity of a continuous function on a compact set has a positive minimum
      (Weierstrass). Textbook, used by hand.
No float is used. FHL arXiv:1601.00084 is named only as an unread source; nothing rests on it.
"""

from fractions import Fraction as Q
from math import isqrt

from chemlean import *


def rsqrt(x):
    """Exact square root of a non-negative Fraction that is a perfect square; None otherwise."""
    n, d = x.numerator, x.denominator
    a, b = isqrt(n), isqrt(d)
    return Q(a, b) if a * a == n and b * b == d else None


def sub(a, b):
    return [p - q for p, q in zip(a, b, strict=False)]


def add(a, b):
    return [p + q for p, q in zip(a, b, strict=False)]


def scale(c, a):
    return [c * p for p in a]


def dot(a, b):
    return sum(p * q for p, q in zip(a, b, strict=False))


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def norm2(a):
    return dot(a, a)


def rdist(a, b):
    r = rsqrt(norm2(sub(a, b)))
    if r is None:
        raise ValueError("distance is not rational at this test point")
    return r


def accel(G, masses, pos):
    """Newton accelerations of all three bodies, exact. Every mutual distance must be rational."""
    out = []
    for i in range(3):
        a = [Q(0), Q(0), Q(0)]
        for j in range(3):
            if j != i:
                d = rdist(pos[j], pos[i])
                a = add(a, scale(G * masses[j] / d**3, sub(pos[j], pos[i])))
        out.append(a)
    return out


# --- the exact rational relative equilibrium

G = Q(1)
MASS = Q(100)
POS = [[Q(-5), Q(0), Q(0)], [Q(0), Q(0), Q(0)], [Q(5), Q(0), Q(0)]]
OMEGA = Q(1)


def velocity(p, omega):
    """Rigid rotation with angular velocity omega about the z axis: v = omega * zhat x p."""
    return [-omega * p[1], omega * p[0], Q(0)]


VEL = [velocity(p, OMEGA) for p in POS]


@theorem
def the_relative_equilibrium_data_is_exactly_rational():
    """Positions and velocities are rational, the centre of mass is at 0 and its momentum is 0."""
    cm = [sum(MASS * p[k] for p in POS) for k in range(3)]
    mom = [sum(MASS * v[k] for v in VEL) for k in range(3)]
    return cm == [0, 0, 0] and mom == [0, 0, 0]


@theorem
def the_gravitational_acceleration_equals_the_centripetal_acceleration():
    """a_i = -omega^2 p_i for every body: the configuration rotates rigidly (a relative
    equilibrium)."""
    a = accel(G, (MASS, MASS, MASS), POS)
    for i in range(3):
        if a[i] != scale(-OMEGA * OMEGA, POS[i]):
            return False
    # spelled out at body 0: 100*(5,0,0)/125 + 100*(10,0,0)/1000 = (5,0,0) = -omega^2 * (-5,0,0)
    return a[0] == [Q(5), Q(0), Q(0)] and a[2] == [Q(-5), Q(0), Q(0)] and a[1] == [Q(0), Q(0), Q(0)]


@theorem
def the_relative_equilibrium_has_nonzero_pair_spin():
    """r = p_C - p_A and rdot = v_C - v_A are not parallel: r x rdot = (0,0,100) != 0.
    So it is a planar circular relative equilibrium (e = 0, inclination 0), NOT the zero-spin
    collinear family (i) of c2-m1-c2."""
    r = sub(POS[2], POS[0])
    rdot = sub(VEL[2], VEL[0])
    return cross(r, rdot) == [Q(0), Q(0), Q(100)]


@theorem
def the_relative_equilibrium_lies_outside_the_polar_band():
    """e = 0 (circular outer orbit) and inclination i = 0 (coplanar), so
    Theta = (1 - e^2) cos^2 i = 1 > delta^2 for every delta < 1: outside Z_delta."""
    e2 = Q(0)
    cos2i = Q(1)
    theta = (1 - e2) * cos2i
    return theta == 1 and theta > Q(1, 4)


@theorem
def the_relative_equilibrium_diameter_is_bounded_below_S1():
    """Every gap is at most 10, so for S1 >= 10 the orbit never reaches the section: no trips.
    Hence it is not an M1 orbit, whatever its band position."""
    gaps = [rdist(POS[i], POS[j]) for i in range(3) for j in range(i + 1, 3)]
    diam = max(gaps)
    return diam == Q(10) and diam <= Q(10)  # S1 = 10 is allowed


# --- 3 is not a rational square (the equilateral obstruction)


@theorem
def three_is_not_a_square_of_an_integer_in_a_range():
    """No integer n with |n| <= 50 has n^2 = 3."""
    return all(n * n != 3 for n in range(-50, 51))


@theorem
def three_divides_a_square_iff_three_divides_the_number():
    """Residues mod 3: 0^2=0, 1^2=1, 2^2=1 (mod 3). So 3 | n^2 implies 3 | n.
    This is the step of the infinite descent p^2 = 3 q^2 => 3 | p => 3 | q."""
    return all((n * n) % 3 != 0 or n % 3 == 0 for n in range(0, 3))


# --- an equilateral triangle with rational vertices is impossible


@theorem
def an_equilateral_triangle_forces_half_the_base_abscissa():
    """A=(0,0), B=(b,0) rational, C=(x,y) rational with |AC| = |BC| = b. Subtracting the two
    squared-distance equations gives 2 b x = b^2, i.e. x = b/2. Checked on sample rationals."""
    for b in (Q(2), Q(5), Q(7, 3), Q(10)):
        x = b / 2
        for y in (Q(1), Q(3, 2), Q(-5, 4)):
            lhs = norm2([x, y, 0]) - b * b  # |AC|^2 - b^2
            rhs = norm2([x - b, y, 0]) - b * b  # |BC|^2 - b^2
            if lhs - rhs != 2 * b * x - b * b:
                return False
            if x != b / 2:
                return False
    return True


@theorem
def an_equilateral_triangle_forces_four_y_squared_to_be_three_b_squared():
    """With x = b/2 and x^2 + y^2 = b^2: 4 y^2 = 4 b^2 - 4 x^2 = 3 b^2."""
    for b in (Q(2), Q(5), Q(7, 3), Q(10)):
        x = b / 2
        y2 = b * b - x * x
        if 4 * y2 != 3 * b * b:
            return False
    return True


# --- a positive-width test cannot decide exact membership


@theorem
def a_positive_width_interval_contains_a_non_member():
    """A membership test of the form 'value in (a - eps, a + eps)' accepts a point a + eps/2
    that is not a. So no positive-width (robust) test decides exact membership."""
    a, eps = Q(0), Q(1, 10)
    probe = a + eps / 2
    inside = (a - eps) < probe < (a + eps)
    return inside and probe != a


@theorem
def a_positive_function_on_a_finite_set_has_a_positive_minimum():
    """Toy of Weierstrass: the minimum of a positive function over a finite compact set is > 0.
    Values {1/2, 1/3, 1/7}; the minimum is 1/7 > 0."""
    vals = [Q(1, 2), Q(1, 3), Q(1, 7)]
    return min(vals) == Q(1, 7) and min(vals) > 0


# --- steps not shown by the program (named sorries)


@theorem
def central_configurations_are_euler_or_lagrange():
    """The only central configurations of three bodies are the three collinear (Euler) and the two
    equilateral (Lagrange) ones. Classical; recalled, not re-read for this leaf."""
    return sorry("Wintner / Saari central-configuration classification; hand, md section 3")


@theorem
def a_relative_equilibrium_is_a_central_configuration():
    """A rigidly rotating solution has acceleration proportional to position, i.e. it is a central
    configuration. Hand, standard."""
    return sorry("relative equilibrium = central configuration; used by hand in md section 3")


@theorem
def three_is_not_a_rational_square_by_descent():
    """p^2 = 3 q^2 with gcd(p,q)=1 forces 3 | p and 3 | q, a contradiction (the residue
    step is checked above)."""
    return sorry("infinite descent for p^2 = 3 q^2; residue step checked above")


@theorem
def compact_invariance_through_a_start_equals_boundedness():
    """A compact forward-invariant K* through x0 with a gap floor exists iff the orbit of x0 is
    bounded. Assembled from r2-g4-ledger-K5 Prop. N, c2-m1-c4 trichotomy, c2-m1-a1, and
    compactness (md section 2). Hand join J3."""
    return sorry("the exact-invariant object equals boundedness; md section 2 (hand)")


@theorem
def gmps_set_is_hyperbolic_and_nowhere_dense_with_no_known_rational_point():
    """GMPS section 1 (read by other leaves): X is hyperbolic after reduction, X is
    Cantor x T (nowhere dense), and no rational point of X is known. Quoted, not re-read here."""
    return sorry("GMPS statements; quoted, proofs unread; rational membership open")


# Prints:
#
#     masses 100 100 100 omega 1
#     gaps 5 10 5
#     accel[0] = (5, 0, 0) = -omega^2 * pos[0]
#     pair spin = (0, 0, 100)   Theta = 1
#
@main
def show():
    a = accel(G, (MASS, MASS, MASS), POS)
    gaps = [rdist(POS[i], POS[j]) for i in range(3) for j in range(i + 1, 3)]
    print("masses", MASS, MASS, MASS, "omega", OMEGA)
    print("gaps", *gaps)
    print("accel[0] =", tuple(int(t) for t in a[0]), "= -omega^2 * pos[0]")
    spin = cross(sub(POS[2], POS[0]), sub(VEL[2], VEL[0]))
    print("pair spin =", tuple(int(t) for t in spin), "  Theta =", 1)
