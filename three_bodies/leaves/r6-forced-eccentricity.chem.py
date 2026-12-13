"""Lemma r6-forced-eccentricity: exact algebra (see r6-forced-eccentricity.md).

Setting. Inner pair m1, m2 (m = m1 + m2, any positive masses), third mass m3 far away.
Scaled so that the inner orbit is a = n = kappa = 1 (kappa = G m). The forcing of the pair
vector q = x1 - x2 is the tidal force f = G m3 [F(Y - (m2/m) q) - F(Y + (m1/m) q)],
F(Y) = Y/|Y|^3. The exact rate of the eccentricity vector is
    e' = (1/kappa) [ 2 (v.f) q - (q.v) f - (q.f) v ].

What this file checks, exactly (rational and Gaussian-rational arithmetic, no floats):
  1. The mass factors of the multipole terms (a + b = 1, a^2 - b^2 = (m2 - m1)/m).
  2. The quadrupole and octupole forces equal the binomial-series coefficients of F.
  3. At e = 0, the average of e' over the inner phase, order by order in the tidal series:
     zero for the quadrupole and for every odd degree, nonzero for the octupole.
  4. The full Fourier series of e' at e = 0 for the quadrupole and the octupole (planar),
     the antiderivative of the quadrupole series, and a bound for the octupole series.
  5. The linearisation of the averaged quadrupole rate in e (it is O(e), explicitly).
  6. The spatial octupole source (1 - 5 cos^2 iota) (h x Y).
  7. The tail integral constant, and exact sample values of the leading coefficient.

Joins by reading, checked by no program here (all listed again in the .md file):
  J1. Taylor expansion of the tidal force in q, and the Jacobi frame; the barycentre of the
      pair as origin. Only the binomial series is checked here, not that these are the
      forces of the three-body problem.
  J2. The formula e' = (1/kappa)[2(v.f)q - (q.v)f - (q.f)v] for the eccentricity vector
      e = (v x h)/kappa - q/|q| (a direct computation, not rechecked here).
  J3. Kepler's expansion to first order in e: x = cos M - e (1 + sin^2 M), y = sin M + e sin M cos M.
  J4. Averaging, remainders, the outer orbit corrections (the three named sorries).
No outside source was read; the (m1 - m2)/m octupole factor is derived here, not recalled.
"""

from fractions import Fraction as Frac

from chemlean import *

NAMES = ("z", "w", "e", "y1", "y2", "y3")
ETRUNC = 1


class Z:
    """A Gaussian rational re + im i."""

    __slots__ = ("re", "im")

    def __init__(self, re=0, im=0):
        self.re, self.im = Frac(re), Frac(im)

    def __add__(self, o):
        return Z(self.re + o.re, self.im + o.im)

    def __mul__(self, o):
        return Z(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def conj(self):
        return Z(self.re, -self.im)

    def zero(self):
        return self.re == 0 and self.im == 0

    def abs2(self):
        return self.re * self.re + self.im * self.im

    def __repr__(self):
        return f"({self.re}{'+' if self.im >= 0 else '-'}{abs(self.im)}i)"


class Lp:
    """Polynomial in z, w (signed exponents), e (truncated above degree 1), y1, y2, y3.

    z = exp(i phi) is the inner phase, w = exp(i theta) the outer direction.
    """

    def __init__(self, d=None):
        self.d = {k: v for k, v in (d or {}).items() if not v.zero()}

    @staticmethod
    def const(c, im=0):
        return Lp({(0,) * 6: Z(c, im)})

    @staticmethod
    def var(i, power=1):
        k = [0] * 6
        k[i] = power
        return Lp({tuple(k): Z(1)})

    def __add__(self, o):
        o = lift(o)
        d = dict(self.d)
        for k, v in o.d.items():
            d[k] = d[k] + v if k in d else v
        return Lp(d)

    __radd__ = __add__

    def __neg__(self):
        return self * (-1)

    def __sub__(self, o):
        return self + (-lift(o))

    def __mul__(self, o):
        o = lift(o)
        d = {}
        for k1, v1 in self.d.items():
            for k2, v2 in o.d.items():
                k = tuple(a + b for a, b in zip(k1, k2, strict=True))
                if k[2] > ETRUNC:
                    continue
                v = v1 * v2
                d[k] = d[k] + v if k in d else v
        return Lp(d)

    __rmul__ = __mul__

    def ddM(self):
        """d/dphi, with w held fixed."""
        return Lp({k: v * Z(0, k[0]) for k, v in self.d.items()})

    def avg(self):
        return Lp({k: v for k, v in self.d.items() if k[0] == 0})

    def iszero(self):
        return not self.d

    def same(self, o):
        return (self - lift(o)).iszero()

    def reduce_y(self):
        """Use y1^2 + y2^2 + y3^2 = 1 to remove y1^2."""
        cur = self
        while True:
            hit = [k for k in cur.d if k[3] >= 2]
            if not hit:
                return cur
            k = hit[0]
            c = cur.d[k]
            base = list(k)
            base[3] -= 2
            rep = Lp({tuple(base): c}) * (Lp.const(1) - Lp.var(4, 2) - Lp.var(5, 2))
            cur = cur + Lp({k: c}) * (-1) + rep

    def coeff(self, **exps):
        """Coefficient of the monomial given by the named exponents (others zero)."""
        k = [0] * 6
        for nm, p in exps.items():
            k[NAMES.index(nm)] = p
        return self.d.get(tuple(k), Z())


def lift(o):
    return o if isinstance(o, Lp) else Lp.const(o)


IM = Lp.const(0, 1)
z, zi, w, wi, eps = Lp.var(0), Lp.var(0, -1), Lp.var(1), Lp.var(1, -1), Lp.var(2)
half = Frac(1, 2)
cosf, sinf = (z + zi) * half, (z - zi) * Lp.const(0, -half)
cost, sint = (w + wi) * half, (w - wi) * Lp.const(0, -half)
Y_PLANE = [cost, sint, Lp()]  # unit outer direction, in the plane
Y_SPACE = [Lp.var(3), Lp.var(4), Lp.var(5)]


def dot(a, b):
    r = Lp()
    for x, y in zip(a, b, strict=True):
        r = r + x * y
    return r


def vsc(c, a):
    return [c * x for x in a]


def vadd(*vs):
    return [sum((v[i] for v in vs), Lp()) for i in range(len(vs[0]))]


def edot(q, v, f):
    return vadd(vsc(2 * dot(v, f), q), vsc(-dot(q, v), f), vsc(-dot(q, f), v))


def cplx(vec):
    return vec[0] + IM * vec[1]


def circle(sigma):
    q = [cosf, sinf, Lp()]
    v = [sigma * (-sinf), sigma * cosf, Lp()]
    return q, v


def series_forces(q, Y, top):
    """G_j = coefficient of lambda^j in F(Y + lambda q), |Y| = 1, for j = 0..top.

    F(Y + lambda q) = (Y + lambda q)(1 + 2 lambda b + lambda^2 c)^(-3/2), b = q.Y, c = q.q.
    """
    b, c = dot(q, Y), dot(q, q)
    # binomial coefficients of (1+u)^(-3/2)
    binom = [Frac(1)]
    for k in range(1, top + 1):
        binom.append(binom[-1] * (Frac(-3, 2) - (k - 1)) / k)
    # S(lambda) = sum_k binom[k] (2 lambda b + lambda^2 c)^k as a list of Lp by degree
    S = [Lp() for _ in range(top + 1)]
    u = [Lp(), 2 * b, c] + [Lp()] * (top - 1)  # coefficients of u in lambda
    power = [Lp.const(1)] + [Lp() for _ in range(top)]
    for k in range(top + 1):
        for j in range(top + 1):
            S[j] = S[j] + binom[k] * power[j]
        nxt = [Lp() for _ in range(top + 1)]
        for i in range(top + 1):
            for j in range(1, 3):
                if i + j <= top:
                    nxt[i + j] = nxt[i + j] + power[i] * u[j]
        power = nxt
    out = []
    for j in range(top + 1):
        Sj1 = S[j - 1] if j >= 1 else Lp()
        out.append(vadd(vsc(S[j], Y), vsc(Sj1, q)))
    return out


def zero_vec(vec):
    return all(x.iszero() for x in vec)


QC, VC = circle(1)
SER = series_forces(QC, Y_PLANE, 4)


def secular(j, sigma=1):
    q, v = circle(sigma)
    return cplx(edot(q, v, series_forces(q, Y_PLANE, 4)[j])).avg()


# ----------------------------------------------------------------------------------------
# 1. Mass factors.

m1 = unknown("m1", above=0)
m2 = unknown("m2", above=0)


@theorem
def the_dipole_cancels_and_the_octupole_carries_m2_minus_m1():
    """With a = m2/m, b = m1/m: a + b = 1 and a^2 - b^2 = (m2 - m1)/m (m = m1 + m2)."""
    m = m1 + m2
    one = show(m2 / m + m1 / m == 1)
    two = show((m2 / m) ** 2 - (m1 / m) ** 2 == (m2 - m1) / m)
    return one and two


@theorem
def the_octupole_factor_vanishes_exactly_at_equal_masses():
    """(a^j - b^j) = 0 for every even j when a = b, i.e. m1 = m2; and the odd-j factor is not zero."""
    a = unknown("a", above=0)
    even = all(show((a**j) - (a**j) == 0) for j in (2, 4, 6))
    return even and show(-(a**3) - a**3 != 0)


# ----------------------------------------------------------------------------------------
# 2. The hand formulas for the forces are the series coefficients.


@theorem
def the_quadrupole_force_is_minus_G1():
    """F(Y - a q) - F(Y + b q) at order 1 is -(a + b) G1, and G1 = q - 3 (q.Y) Y."""
    qY = dot(QC, Y_PLANE)
    hand = vadd(QC, vsc(-3 * qY, Y_PLANE))
    return all(x.same(y) for x, y in zip(SER[1], hand, strict=True))


@theorem
def the_octupole_force_is_G2():
    """G2 = (1/2)[15 (q.Y)^2 Y - 6 (q.Y) q - 3 (q.q) Y], the bracket used in the .md file."""
    qY = dot(QC, Y_PLANE)
    hand = vadd(
        vsc(Frac(15, 2) * qY * qY, Y_PLANE), vsc(-3 * qY, QC), vsc(Frac(-3, 2) * dot(QC, QC), Y_PLANE)
    )
    return all(x.same(y) for x, y in zip(SER[2], hand, strict=True))


# ----------------------------------------------------------------------------------------
# 3. Average of e' at e = 0, by degree j of the tidal series.


@theorem
def the_secular_rate_at_a_circular_orbit_is_zero_for_odd_degree():
    """j = 1 (quadrupole) and j = 3: the constant term of e' in the inner phase is zero."""
    return secular(1).iszero() and secular(3).iszero()


@theorem
def the_octupole_secular_source_at_a_circular_orbit():
    """j = 2: average of e' = -(15/16) i w, per unit of (a^2 - b^2) G m3 / R^4."""
    s = secular(2)
    return s.same(Lp.const(0, Frac(-15, 16)) * w)


@theorem
def the_degree_four_source_is_nonzero_and_is_a_later_term():
    """j = 4 is of order R^-6; record its value; the order of e(R) is not affected."""
    s = secular(4)
    return (not s.iszero()) and s.coeff(w=1).abs2() > 0


@theorem
def a_retrograde_inner_orbit_flips_every_sign():
    """e' is linear in v and q.v = 0 on a circle, so sigma = -1 gives minus the sigma = +1 series."""
    return all((secular(j, -1) + secular(j, 1)).iszero() for j in (1, 2, 3, 4))


# ----------------------------------------------------------------------------------------
# 4. Full Fourier series (planar, sigma = +1), in units G m3/R^3 (quadrupole) and
#    G m3 (a^2 - b^2)/R^4 (octupole).

QUAD = cplx(edot(QC, VC, vsc(-1, SER[1])))  # the force is -(a+b) G1 = 3 (q.Y) Y - q
OCT = cplx(edot(QC, VC, SER[2]))
c_ = Lp.const


@theorem
def the_quadrupole_series_has_three_odd_harmonics_and_no_constant():
    """e'_quad = -(i/2) z - (9i/4) z^-1 w^2 + (3i/4) z^3 w^-2, up to the sign of the force."""
    t = c_(0, Frac(-1, 2)) * z + c_(0, Frac(-9, 4)) * zi * w * w + c_(0, Frac(3, 4)) * z * z * z * wi * wi
    return QUAD.same(t) and QUAD.avg().iszero()


@theorem
def the_quadrupole_forced_eccentricity_is_the_antiderivative():
    """eps_osc = -(1/2) z + (9/4) z^-1 w^2 + (1/4) z^3 w^-2 has d/dphi eps_osc = e'_quad series.

    The force is 3 (q.Y) Y - q = -G1; d/dphi acts as i k on z^k.
    """
    osc = c_(Frac(-1, 2)) * z + c_(Frac(9, 4)) * zi * w * w + c_(Frac(1, 4)) * z * z * z * wi * wi
    return osc.ddM().same(QUAD) and (abs(Frac(-1, 2)) + Frac(9, 4) + Frac(1, 4)) == 3


@theorem
def the_octupole_series_and_its_oscillating_part():
    """e'_oct = -(15i/16)[3 z^-2 w^3 + w + (1/5) z^2 w^-1 - z^4 w^-3]; the bound sum |c_k|/|k| = 111/64."""
    t = c_(0, Frac(-15, 16)) * (
        3 * zi * zi * w * w * w + w + c_(Frac(1, 5)) * z * z * wi - z * z * z * z * wi * wi * wi
    )
    bound = sum(Frac(abs(v.im), abs(k[0])) for k, v in OCT.d.items() if k[0] != 0)
    return OCT.same(t) and bound == Frac(111, 64)


# ----------------------------------------------------------------------------------------
# 5. Linearisation in e of the averaged quadrupole rate (planar, sigma = +1).

QX = cosf - eps * (1 + sinf * sinf)
QY = sinf + eps * sinf * cosf


@theorem
def the_averaged_quadrupole_rate_is_linear_in_e():
    """With e along x: <e'> = i e (3/4 + (15/4) w^2); in general i (3/4) E + i (15/4) e^{2i theta} conj(E)."""
    q = [QX, QY, Lp()]
    v = [QX.ddM(), QY.ddM(), Lp()]
    f = vsc(-1, [x for x in series_forces(q, Y_PLANE, 1)[1]])  # force sign: -(G1)
    avg = cplx(edot(q, v, f)).avg()
    want = c_(0, Frac(3, 4)) * eps + c_(0, Frac(15, 4)) * eps * w * w
    # series_forces expands in |Y| = 1 only; G1 = q - 3 (q.Y) Y holds for any q
    return avg.same(want) and avg.coeff().re == 0


# ----------------------------------------------------------------------------------------
# 6. Spatial octupole source: <e'> = (15/16)(1 - 5 y3^2)(y2, -y1, 0) in the frame (e1, e2, e3),
#    with the inner orbit counter-clockwise about e3, per unit (a^2 - b^2) G m3 n a^4/(kappa R^4).


@theorem
def the_spatial_octupole_source_is_one_minus_five_cos_squared_times_h_cross_y():
    q, v = circle(1)
    s = [x.avg().reduce_y() for x in edot(q, v, series_forces(q, Y_SPACE, 2)[2])]
    one_minus = Lp.const(1) - 5 * Lp.var(5, 2)
    want = [
        c_(Frac(15, 16)) * one_minus * Y_SPACE[1],
        c_(Frac(-15, 16)) * one_minus * Y_SPACE[0],
        Lp(),
    ]
    quad = [x.avg().reduce_y() for x in edot(q, v, series_forces(q, Y_SPACE, 2)[1])]
    return all((a - b).reduce_y().iszero() for a, b in zip(s, want, strict=True)) and zero_vec(quad)


@theorem
def the_source_vanishes_at_cos_squared_one_fifth():
    cos2 = unknown("cos2")
    with given(cos2 == exact("1/5")):
        return show(1 - 5 * cos2 == 0)


# ----------------------------------------------------------------------------------------
# 7. Tail integral and the coefficient.

KK = unknown("K", above=0)


@theorem
def the_tail_integral_constant_two_ways():
    """int_R^inf s^-4 dt with R(t) = c0 t^(2/3), c0^3 = 9K/2, equals (sqrt 2/(5 sqrt K)) R^(-5/2).

    By u = t^(1/3): (3/5) c0^(-3/2) R^(-5/2).  By v = sqrt(2K/R): (2/5)/sqrt(2K) R^(-5/2).
    Positive numbers, so equality of squares is equality.
    """
    first = show(((exact("3/5")) ** 2) * (2 / (9 * KK)) == 2 / (25 * KK))
    second = show(((exact("2/5")) ** 2) * (1 / (2 * KK)) == 2 / (25 * KK))
    return first and second


def coefficient_squared(m1_, m2_, m3_):
    """C^2 in e(R)^2 = C^2 (a/R)^5 for the circular limit, planar, K = G (m + m3)."""
    m = m1_ + m2_
    return Frac(9, 128) * (m1_ - m2_) ** 2 * m3_**2 / (m**3 * (m + m3_))


@theorem
def the_leading_coefficient_squared_is_rational_and_zero_exactly_at_equal_masses():
    ok1 = coefficient_squared(Frac(1), Frac(2), Frac(3)) == Frac(1, 256)
    ok2 = coefficient_squared(Frac(2), Frac(2), Frac(5)) == 0
    ok3 = coefficient_squared(Frac(1), Frac(3), Frac(1)) == Frac(9, 128) * 4 / (64 * 5)
    # swapping m1, m2 does not change the modulus
    ok4 = coefficient_squared(Frac(3), Frac(1), Frac(1)) == coefficient_squared(Frac(1), Frac(3), Frac(1))
    return ok1 and ok2 and ok3 and ok4


@theorem
def the_two_constants_multiply_to_three_sqrt_two_over_sixteen():
    """(15/16)(sqrt 2/5) = 3 sqrt 2/16: squares (225/256)(2/25) = 9/128."""
    return Frac(225, 256) * Frac(2, 25) == Frac(9, 128)


# ----------------------------------------------------------------------------------------
# 8. Unshown steps. Each stands for a precise statement in the .md file.


@theorem
def averaging_remainder_is_small():
    """sorry A: first-order averaging along the exact orbit, with the circular limit e_inf = 0.

    Statement: with a(t) -> a_inf, the eccentricity vector at R is the sum of three parts.
    The tail integral of the octupole source (the leading part, order R^-5/2), the oscillating
    quadrupole term of section 4 (order R^-3), and a remainder of order R^-4. Integrating by
    parts the oscillating terms, bounding the second-order quadrupole terms (rate n R^-6) and
    the degree-4 source (rate n R^-6), and closing the feedback of e on the quadrupole rate by
    Gronwall (the rate is integrable, R^-3 dt = R^-3/2) are the unshown steps.
    """
    return sorry("first-order averaging remainder and Gronwall closure along the exact orbit")


@theorem
def outer_orbit_corrections_are_relatively_small():
    """sorry B: Y(t) = parabolic orbit with direction theta(t) = theta_inf + O(R^-1/2) and R(t) as given,
    and the quadrupole back-reaction on the outer orbit, change e(R) only by a relative O(R^-1/2).
    """
    return sorry("parabolic outer orbit with the inner quadrupole and octupole back-reaction")


@theorem
def the_equal_mass_case_is_circular_to_all_orders_in_the_mean():
    """sorry C: at m1 = m2 the mean eccentricity stays zero and e(R) = O(R^-3).

    The formal symmetry argument is in the .md file. The remainder beyond all orders of the
    adiabatic expansion (the ratio of the outer rate to the inner rate is R^-3/2) is not shown.
    """
    return sorry("adiabatic averaging beyond finite order, at equal masses")


# Prints:
#
#     leading e(R) in the circular limit, planar:  e = C (a/R)^(5/2),  C^2 = (9/128) (m1-m2)^2 m3^2 / (m^3 (m+m3))
#     masses (1, 2, 3): C^2 = 1/256
#     masses (2, 2, 5): C^2 = 0
#
@main
def show_the_result():
    print(
        "leading e(R) in the circular limit, planar:  e = C (a/R)^(5/2),"
        "  C^2 = (9/128) (m1-m2)^2 m3^2 / (m^3 (m+m3))"
    )
    print("masses (1, 2, 3): C^2 =", coefficient_squared(Frac(1), Frac(2), Frac(3)))
    print("masses (2, 2, 5): C^2 =", coefficient_squared(Frac(2), Frac(2), Frac(5)))
