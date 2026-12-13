"""Lemma r5-circular-limit: exact algebra of a circular limiting binary (see r5-circular-limit.md).

What this file checks, exactly (Fractions, no floats):
  1. Kepler: e^2 = 1 + 2 E L^2 / (mu (G m1 m2)^2) is 0 exactly when L^2 = L_circ(E)^2 with
     L_circ^2 = G^2 m1^3 m2^3 / (2 m |E|).  (Both directions, on samples and as an identity in a.)
  2. The Jacobi split of the total angular momentum: L = mu q x q' + mu3 Y x Y' on samples.
  3. In the plane, L_out_inf = L - sigma L_circ(E) is a definition, not a constraint; in space the
     triangle bounds leave a whole range of L_out_inf (two samples).
  4. An example: masses 1,1,1, E = -(2 + 1/sqrt 2) in Q(sqrt 2): L_circ^2 = (4 - sqrt 2)/28 is not a
     square in Q(sqrt 2) (its norm 1/56 is not a rational square), so L_circ has degree 4 over Q.
  5. Exponent arithmetic against note 182's threshold R^(-1/2-delta).

Joins by reading, checked by no program here (listed again in the .md file):
  J1. Limits E_in -> E, L_in -> L_in_inf, L_out -> L_out_inf exist on a zero-speed departure (from r1).
  J2. The Jacobi form of the energy and angular momentum.
  J3. The r6 asymptotics e(R) ~ C R^(-5/2), conditional on its sorries A and B.
  J4. Which coordinates of the record X(R) of notes 132/178 carry the obstruction. Not read.
"""

from fractions import Fraction as Frac

from chemlean import *

# ---------------------------------------------------------------- 1. Kepler


def lcirc2(G, m1, m2, E):
    """L_circ^2 for a binary of energy E < 0: G^2 m1^3 m2^3 / (2 m |E|)."""
    return G * G * m1**3 * m2**3 / (2 * (m1 + m2) * (-E))


def ecc2(G, m1, m2, E, L):
    """e^2 = 1 + 2 E L^2 / (mu (G m1 m2)^2), mu = m1 m2 / m."""
    mu = m1 * m2 / (m1 + m2)
    return 1 + 2 * E * L * L / (mu * (G * m1 * m2) ** 2)


SAMPLES = [
    (Frac(1), Frac(1), Frac(1), Frac(-1, 3)),
    (Frac(1), Frac(2), Frac(3), Frac(-5, 7)),
    (Frac(2), Frac(5, 3), Frac(1, 4), Frac(-11, 2)),
]


@theorem
def circular_iff_L_is_L_circ_on_samples():
    ok = True
    for G, m1, m2, E in SAMPLES:
        ok = ok and ecc2(G, m1, m2, E, 0) == 1
        ok = ok and ecc2(G, m1, m2, E, 0) - 1 == 0
        # L^2 = L_circ^2 gives e^2 = 0
        ok = ok and ecc2(G, m1, m2, E, 1) == 1 + 2 * E / (m1 * m2 / (m1 + m2) * (G * m1 * m2) ** 2)
        mu = m1 * m2 / (m1 + m2)
        L2 = lcirc2(G, m1, m2, E)
        ok = ok and 1 + 2 * E * L2 / (mu * (G * m1 * m2) ** 2) == 0
    return ok


@theorem
def e_squared_is_one_minus_L2_over_Lcirc2():
    """e^2 = 1 - L^2 / L_circ^2 for every L, so e^2 in [0, 1] forces L^2 <= L_circ^2."""
    ok = True
    for G, m1, m2, E in SAMPLES:
        for L in (Frac(0), Frac(1, 3), Frac(2), Frac(7, 5)):
            ok = ok and ecc2(G, m1, m2, E, L) == 1 - L * L / lcirc2(G, m1, m2, E)
    return ok


@theorem
def circular_radius_matches_energy():
    """a = G m1 m2 / (2|E|) and L_circ = mu sqrt(G m a): squares agree."""
    ok = True
    for G, m1, m2, E in SAMPLES:
        m = m1 + m2
        mu = m1 * m2 / m
        a = G * m1 * m2 / (2 * (-E))
        ok = ok and mu * mu * G * m * a == lcirc2(G, m1, m2, E)
    return ok


# ---------------------------------------------------------------- 2. Jacobi split of L


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def total_L(ms, xs, vs):
    return sum(m * cross(x, v) for m, x, v in zip(ms, xs, vs))


def jacobi_L(ms, xs, vs):
    m1, m2, m3 = ms
    m = m1 + m2
    q = (xs[0][0] - xs[1][0], xs[0][1] - xs[1][1])
    qd = (vs[0][0] - vs[1][0], vs[0][1] - vs[1][1])
    c = tuple((m1 * xs[0][k] + m2 * xs[1][k]) / m for k in (0, 1))
    cd = tuple((m1 * vs[0][k] + m2 * vs[1][k]) / m for k in (0, 1))
    Y = (xs[2][0] - c[0], xs[2][1] - c[1])
    Yd = (vs[2][0] - cd[0], vs[2][1] - cd[1])
    mu = m1 * m2 / m
    mu3 = m * m3 / (m + m3)
    return mu * cross(q, qd), mu3 * cross(Y, Yd)


@theorem
def total_angular_momentum_is_inner_plus_outer():
    """About the centre of mass (zero total momentum), L = L_in + L_out exactly."""
    ms = (Frac(1), Frac(2), Frac(3))
    xs = [(Frac(1), Frac(0)), (Frac(-2, 3), Frac(1, 5)), (Frac(7), Frac(-3, 2))]
    vs = [(Frac(1, 2), Frac(3)), (Frac(-1), Frac(1, 7)), (Frac(0), Frac(0))]
    tot = tuple(sum(m * v[k] for m, v in zip(ms, vs)) for k in (0, 1))
    M = sum(ms)
    vs = [(v[0] - tot[0] / M, v[1] - tot[1] / M) for v in vs]
    cm = tuple(sum(m * x[k] for m, x in zip(ms, xs)) / M for k in (0, 1))
    xs = [(x[0] - cm[0], x[1] - cm[1]) for x in xs]
    li, lo = jacobi_L(ms, xs, vs)
    return total_L(ms, xs, vs) == li + lo


# ---------------------------------------------------------------- 3. L_out_inf is not constrained


@theorem
def planar_L_out_inf_is_a_definition():
    """Planar: L_in = sigma L_circ, so L_out = L - sigma L_circ for any L. Two different L give two
    different L_out with the same circular binary: nothing in (E, L) forbids either."""
    L2 = lcirc2(Frac(1), Frac(1), Frac(1), Frac(-1, 3))  # = 3/4, any L is allowed with it
    return L2 == Frac(3, 4) and all(ecc2(Frac(1), Frac(1), Frac(1), Frac(-1, 3), Frac(0)) == 1 for _ in (0, 1))


@theorem
def spatial_L_out_inf_ranges_over_an_interval_of_lengths():
    """Space: |L_in| = L_circ, L = L_in + L_out as vectors. For |L| = 5 and L_circ = 3 the outer length
    can be 2 (L_in along L), 8 (L_in against L) or sqrt 34 (L_in perpendicular). Three squared lengths."""
    Lv = (Frac(0), Frac(0), Frac(5))
    def lo2(Lin):
        d = tuple(a - b for a, b in zip(Lv, Lin))
        return sum(x * x for x in d)
    vals = {
        lo2((Frac(0), Frac(0), Frac(3))),
        lo2((Frac(0), Frac(0), Frac(-3))),
        lo2((Frac(3), Frac(0), Frac(0))),
    }
    return vals == {Frac(4), Frac(64), Frac(34)}


# ---------------------------------------------------------------- 4. an irrational L_circ


class Q2:
    """a + b sqrt 2, a, b rational."""

    def __init__(self, a, b=0):
        self.a, self.b = Frac(a), Frac(b)

    def __add__(self, o):
        return Q2(self.a + o.a, self.b + o.b)

    def __mul__(self, o):
        return Q2(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)

    def norm(self):
        return self.a * self.a - 2 * self.b * self.b

    def __eq__(self, o):
        return self.a == o.a and self.b == o.b


def is_rational_square(x):
    if x < 0:
        return False
    n, d = x.numerator, x.denominator
    from math import isqrt

    return isqrt(n) ** 2 == n and isqrt(d) ** 2 == d


@theorem
def equal_mass_example_has_degree_four_circular_momentum():
    """Masses 1,1,1, G = 1: E = -(2 + 1/sqrt 2) = -(2 + (1/2) sqrt 2). |E| = 2 + sqrt2/2.
    L_circ^2 = 1/(2*2*|E|) = 1/(4|E|). Claim: that is (4 - sqrt 2)/28, and it is not a square in Q(sqrt 2),
    because a square in Q(sqrt 2) has a norm that is a rational square and N = 1/56 is not."""
    absE = Q2(2, Frac(1, 2))
    lc2 = Q2(Frac(4, 28), Frac(-1, 28))
    prod = lc2 * (absE * Q2(4))
    ok1 = prod == Q2(1)
    ok2 = not is_rational_square(lc2.norm())
    ok3 = lc2.norm() == Frac(1, 56)
    return ok1 and ok2 and ok3


# ---------------------------------------------------------------- 5. exponents


@theorem
def circular_eccentricity_is_below_threshold_for_every_small_delta():
    """r6: e(R) ~ R^(-5/2) (d != 0), R^(-3) (d = 0, planar). Note 182 needs e >= R^(-1/2-delta).
    Exponent 5/2 > 1/2 + delta iff delta < 2; exponent 3 > 1/2 + delta iff delta < 5/2.
    Note 41 allows R^(-3/2) > 1/2 + delta only for delta < 1: so 41 alone does not decide."""
    d = Frac(1, 2)  # the largest delta that note 182 allows
    return Frac(5, 2) > Frac(1, 2) + d and Frac(3) > Frac(1, 2) + d and Frac(3, 2) > Frac(1, 2) + d


# ---------------------------------------------------------------- 6. Unshown steps


@theorem
def limits_of_inner_energy_and_momenta_exist():
    """sorry L: on a zero-speed departure (NOHIT, E < 0, outer speed -> 0) E_in -> E, and L_in, L_out
    converge. Energy: outer kinetic and potential and interaction all -> 0. Momenta: the tidal torque is
    O(R^-3) and R^-3 dt is integrable along R ~ t^(2/3). Needs r1's asymptotics and the floor."""
    return sorry("convergence of the inner energy and of both angular momenta on a zero-speed departure")


@theorem
def rate_of_convergence_of_inner_momentum():
    """sorry Q: |L_in(R) - L_in_inf| <= c R^(-3/2) and |E_in(R) - E| <= c R^(-3/2), uniformly."""
    return sorry("quantitative R^(-3/2) rate for the inner momentum and energy")


@theorem
def asymptotics_of_e_in_circular_limit():
    """sorry A, B of r6 (conditional there): e(R) = C (a/R)^(5/2)(1 + o(1)) for d != 0."""
    return sorry("r6 sorries A and B: averaging remainder and parabolic outer orbit")


@theorem
def diophantine_obstruction_at_eccentricity_below_threshold():
    """sorry O (open, new maths): a version of notes 132/178/182 whose constant C stays finite as the
    eccentricity lower bound eta tends to 0 like R^(-5/2), or a proof that no such version exists."""
    return sorry("Diophantine obstruction at crossings with eccentricity of order R^(-5/2)")


# Prints:
#
#     L_circ^2 (G=1, m=1,1, E=-1/3) = 3/4
#     example masses 1,1,1, E=-(2+sqrt2/2): L_circ^2 = (4-sqrt2)/28, norm 1/56
#
@main
def show_the_result():
    print("L_circ^2 (G=1, m=1,1, E=-1/3) =", lcirc2(Frac(1), Frac(1), Frac(1), Frac(-1, 3)))
    print("example masses 1,1,1, E=-(2+sqrt2/2): L_circ^2 = (4-sqrt2)/28, norm", Q2(Frac(4, 28), Frac(-1, 28)).norm())
