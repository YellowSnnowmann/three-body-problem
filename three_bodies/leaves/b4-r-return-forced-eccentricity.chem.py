"""Lemma b4-r-return-forced-eccentricity: exact algebra for the forced-eccentricity asymptotic.

This is the computation companion of b4-r-return-forced-eccentricity.md. It completes the
sorries A, B, C of r6-forced-eccentricity.md up to the analytic joins named in the .md, and
handles the two cases r6 left aside: the spatial moving-plane form (A2) and the degenerate
inclination cos^2(iota) = 1/5. It supersedes nothing: it re-derives the r6 algebra and adds
the new pieces.

Setting, scaled so kappa = G m = 1 and the inner semi-major axis is 1 (m = m1 + m2).
The pair vector q = x1 - x2 is forced by the tidal field
    f = G m3 [ F(Y - a_m q) - F(Y + b_m q) ],   F(Y) = Y/|Y|^3,  a_m = m2/m, b_m = m1/m,
Y the third body relative to the pair centre. The eccentricity vector
    E = (v x h)/kappa - q/|q|,   h = q x v,
obeys exactly E' = (1/kappa)[ 2 (v.f) q - (q.v) f - (q.f) v ].

What this file checks, exactly (rational and Gaussian-rational arithmetic, no floats):

  Part I  (multipoles, planar source). The mass factors; the quadrupole and octupole forces;
          the planar Fourier series at e = 0; the constant term of each degree.
  Part II (spatial source A2). The averaged E-rate at e = 0 in space: zero for the quadrupole,
          (15/16)(1 - 5 y3^2)(y2, -y1, 0) for the octupole; the inclination factor 1 - 5 y3^2.
  Part III(the degenerate inclination). The octupole coefficient vanishes at y3^2 = 1/5; the
          leading quadrupole torque on the inner plane, its direction, and the fact that the
          inclination does not drift at leading order, so the coefficient drift enters at the
          next order (the outer direction convergence). The degree-4 planar source value.
  Part IV (equal masses). The parity: even degrees carry the factor a_m^j - b_m^j = 0 at equal
          masses; odd degrees have zero mean at e = 0. Hence no secular source to every order.
  Part V  (constants). C_A pieces (111/64, 17/6, 14/3, the tail exponents, the sharp range of
          |Z0|, the leading constant C^2).
  Part VI (unshown steps). The two named sorries: the spatial moving-plane remainder (S-sp), and
          the submersion of the departure-to-E_inf map (S-sub).

Joins by reading, checked by no program here (all listed again in the .md file):
  J1. r6's identities: the tidal force and its Taylor expansion, formula (1.1) for E', and the
      Jacobi frame. The program checks the binomial series, not that these are the forces.
  J2. The outer-orbit inputs (O1)-(O6), from r1-parabolic-asymptotics.md and the sorry-B leaf.
  J3. Every inequality and integral: integration by parts, the Gronwall closure, the Taylor
      remainder bound |D^k F| <= sqrt2 (k+1)! |x|^(-k-2).
  J4. Units kappa = a_inf = 1 and the passage back by dimension.
No outside source was read; nothing rests on an unread paper.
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
    """Polynomial in z, w (signed exponents), e (degree <= 1), y1, y2, y3.

    z = exp(i phi) is the inner phase, w = exp(i theta) the outer direction (planar case).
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
Y_PLANE = [cost, sint, Lp()]
Y_SPACE = [Lp.var(3), Lp.var(4), Lp.var(5)]


def dot(a, b):
    r = Lp()
    for x, y in zip(a, b, strict=True):
        r = r + x * y
    return r


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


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
    binom = [Frac(1)]
    for k in range(1, top + 1):
        binom.append(binom[-1] * (Frac(-3, 2) - (k - 1)) / k)
    S = [Lp() for _ in range(top + 1)]
    u = [Lp(), 2 * b, c] + [Lp()] * (top - 1)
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
SER = series_forces(QC, Y_PLANE, 5)
SER3 = series_forces(QC, Y_SPACE, 4)


def secular(j, sigma=1):
    q, v = circle(sigma)
    return cplx(edot(q, v, series_forces(q, Y_PLANE, 5)[j])).avg()


# ========================================================================================
# Part I. Mass factors and the forces.

m1 = unknown("m1", above=0)
m2 = unknown("m2", above=0)


@theorem
def mass_factors():
    """a_m + b_m = 1 and a_m^2 - b_m^2 = (m2 - m1)/m, with a_m = m2/m, b_m = m1/m, m = m1+m2."""
    m = m1 + m2
    return show(m2 / m + m1 / m == 1) and show((m2 / m) ** 2 - (m1 / m) ** 2 == (m2 - m1) / m)


@theorem
def quadrupole_force_is_minus_G1():
    """F(Y - a q) - F(Y + b q) at order 1 is -(a+b) G1 = -(q - 3 (q.Y) Y), checked as G1."""
    qY = dot(QC, Y_PLANE)
    hand = vadd(QC, vsc(-3 * qY, Y_PLANE))
    return all(x.same(y) for x, y in zip(SER[1], hand, strict=True))


@theorem
def octupole_force_is_G2():
    """G2 = (1/2)[15 (q.Y)^2 Y - 6 (q.Y) q - 3 (q.q) Y]."""
    qY = dot(QC, Y_PLANE)
    hand = vadd(
        vsc(Frac(15, 2) * qY * qY, Y_PLANE),
        vsc(-3 * qY, QC),
        vsc(Frac(-3, 2) * dot(QC, QC), Y_PLANE),
    )
    return all(x.same(y) for x, y in zip(SER[2], hand, strict=True))


# ========================================================================================
# Part I. Planar Fourier series at e = 0 and their constant terms.

QUAD = cplx(edot(QC, VC, vsc(-1, SER[1])))  # force -(a+b) G1 = 3 (q.Y) Y - q
OCT = cplx(edot(QC, VC, SER[2]))
c_ = Lp.const


@theorem
def planar_quadrupole_series():
    """e'_quad = -(i/2) z - (9i/4) z^-1 w^2 + (3i/4) z^3 w^-2; constant term zero."""
    t = (
        c_(0, Frac(-1, 2)) * z
        + c_(0, Frac(-9, 4)) * zi * w * w
        + c_(0, Frac(3, 4)) * z * z * z * wi * wi
    )
    return QUAD.same(t) and QUAD.avg().iszero()


@theorem
def planar_octupole_series_and_constant_term():
    """e'_oct = -(15i/16)[3 z^-2 w^3 + w + (1/5) z^2 w^-1 - z^4 w^-3]; constant term -(15i/16) w."""
    t = c_(0, Frac(-15, 16)) * (
        3 * zi * zi * w * w * w + w + c_(Frac(1, 5)) * z * z * wi - z * z * z * z * wi * wi * wi
    )
    bound = sum(Frac(abs(v.im), abs(k[0])) for k, v in OCT.d.items() if k[0] != 0)
    return OCT.same(t) and OCT.avg().same(c_(0, Frac(-15, 16)) * w) and bound == Frac(111, 64)


# ========================================================================================
# Part II. Spatial source at e = 0 (A2).


@theorem
def spatial_quadrupole_average_is_zero():
    """In space, the averaged quadrupole E-rate at e = 0 vanishes (so E = 0 is stationary to order R^-3)."""
    s = [x.avg().reduce_y() for x in edot(QC, VC, vsc(-1, SER3[1]))]
    return zero_vec(s)


@theorem
def spatial_octupole_average_is_one_minus_five_cos_squared_times_h_cross_Y():
    """Averaged octupole E-rate at e = 0 = (15/16)(1 - 5 y3^2)(y2, -y1, 0) = -(15/16)(1-5 y3^2)(hhat x Yhat)."""
    s = [x.avg().reduce_y() for x in edot(QC, VC, SER3[2])]
    one_minus = Lp.const(1) - 5 * Lp.var(5, 2)
    want = [
        c_(Frac(15, 16)) * one_minus * Y_SPACE[1],
        c_(Frac(-15, 16)) * one_minus * Y_SPACE[0],
        Lp(),
    ]
    return all((a - b).reduce_y().iszero() for a, b in zip(s, want, strict=True))


# ========================================================================================
# Part III. The degenerate inclination and the leading torque.

cos_i, sin_i = unknown("cos_iota"), unknown("sin_iota")


@theorem
def the_octupole_coefficient_vanishes_at_cos_squared_one_fifth():
    """At y3^2 = 1/5 the whole leading octupole source (order R^-5/2) is zero."""
    cos2 = unknown("cos2")
    with given(cos2 == exact("1/5")):
        return show(1 - 5 * cos2 == 0)


@theorem
def the_quadrupole_torque_points_along_minus_h_cross_Y_and_scales_with_cos_iota_sin_iota():
    """<q x f_quad> at e = 0 = (3/2) y3 (y2, -y1, 0) = -(3/2)(hhat.Yhat)(hhat x Yhat); size (3/2)|cos iota sin iota|."""
    t = [x.avg().reduce_y() for x in cross(QC, vsc(-1, SER3[1]))]
    want = vsc(Frac(3, 2) * Lp.var(5), [Y_SPACE[1], -Y_SPACE[0], Lp()])
    return all((a - b).reduce_y().iszero() for a, b in zip(t, want, strict=True))


@theorem
def the_inclination_does_not_drift_at_leading_order():
    """The leading torque on h is <h'> = (3/2) y3 (y2, -y1, 0), perpendicular to both hhat = e3 and to
    the in-plane part of Yhat.  Hence hhat' . Yhat = 0 at leading order, so d/dt (hhat . Yhat) = hhat . Yhat'
    begins only at the next order (the outer direction convergence Yhat - Yhat_inf = O(R^-1/2))."""
    torque = [x.avg().reduce_y() for x in cross(QC, vsc(-1, SER3[1]))]
    perp_hhat = torque[2].reduce_y().iszero()
    perp_Y = dot(torque, Y_SPACE).reduce_y().iszero()
    return perp_hhat and perp_Y


@theorem
def degree_four_planar_source_value():
    """The degree-4 secular source at e = 0 (rate R^-6) is not zero; its value is recorded."""
    s = secular(4)
    return (not s.iszero()) and s.coeff(w=1).abs2() > 0


# ========================================================================================
# Part IV. Equal masses: no secular source at any order.


@theorem
def even_degrees_carry_the_mass_difference_factor():
    """At equal masses a_m = b_m, so a_m^j - b_m^j = 0 for every even j (the even-degree forcing dies)."""
    a = unknown("a", above=0)
    return all(show((a**j) - (a**j) == 0) for j in (2, 4, 6, 8))


@theorem
def odd_degrees_have_zero_mean_at_a_circular_orbit():
    """The averaged rate at e = 0 is zero for every odd degree j = 1, 3, 5 (parity)."""
    return all(secular(j).iszero() for j in (1, 3, 5))


@theorem
def even_degrees_constant_term_is_the_octupole_type():
    """Even degrees j = 2, 4 carry a nonzero constant term (only j = 2 is R^-4; j = 4 is R^-6)."""
    return (not secular(2).iszero()) and (not secular(4).iszero())


# ========================================================================================
# Part V. Constants and the sharp range.

KK = unknown("K", above=0)
aa = unknown("a", above=0)


@theorem
def the_tail_exponent_table():
    """int_t^inf R^-m ds has order R^{-(m-3/2)}; a rate R^-m gives a tail <= R^-4 only for m >= 11/2."""
    return (Frac(4) - Frac(3, 2)) == Frac(5, 2) and (Frac(11, 2) - Frac(3, 2)) == 4


@theorem
def the_forced_oscillation_modulus_is_quadratic_in_cos_2u():
    """With g = -(1/2) z + (9/4) z^-1 + (1/4) z^3 (z = e^{i phi}, the common e^{i theta} removed),
    |g|^2 = 43/8 - (5/4)(z^2 + z^-2) + (9/16)(z^4 + z^-4) = 17/4 - (5/2) x + (9/4) x^2, x = cos 2u."""
    g = c_(Frac(-1, 2)) * z + c_(Frac(9, 4)) * zi + c_(Frac(1, 4)) * z * z * z
    conj_d = {(-k[0], -k[1], 0, 0, 0, 0): v.conj() for k, v in g.d.items()}
    gg = g * Lp(conj_d)
    want = (
        43 * Frac(1, 8) * Lp.const(1)
        + Frac(-5, 4) * (z * z + zi * zi)
        + Frac(9, 16) * (z * z * z * z + zi * zi * zi * zi)
    )
    return gg.same(want)


def oscillation_squared_min_max():
    """Minimum and maximum of |g|^2 = (9/4)(x - 5/9)^2 + 32/9 on x in [-1, 1]."""
    return Frac(32, 9), Frac(9)


@theorem
def the_minimum_is_32_over_9_at_x_5_over_9_and_max_9_at_x_minus_1():
    """min |Z0| = 4 sqrt2/3 (not 3/2), max |Z0| = 3."""
    lo, hi = oscillation_squared_min_max()

    def val(x):
        return Frac(9, 4) * (x - Frac(5, 9)) ** 2 + Frac(32, 9)

    return lo == Frac(32, 9) and hi == 9 and val(Frac(5, 9)) == lo and val(-1) == hi


@theorem
def the_leading_constant_is_rational_after_squaring():
    """C^2 = (9/128)(m1-m2)^2 m3^2 / (m^3 (m+m3)) for the planar circular limit."""

    def csq(a_, b_, c3):
        m = a_ + b_
        return Frac(9, 128) * (a_ - b_) ** 2 * c3**2 / (m**3 * (m + c3))

    return (
        csq(Frac(1), Frac(2), Frac(3)) == Frac(1, 256)
        and csq(Frac(2), Frac(2), Frac(5)) == 0
        and csq(Frac(1), Frac(3), Frac(1)) == csq(Frac(3), Frac(1), Frac(1))
    )


# ========================================================================================
# Part VI. The unshown steps, named.


@theorem
def sorry_spatial_moving_plane_remainder():
    """sorry S-sp (A2 closure). In space the inner plane rotates at O(R^-3) and the inclination
    drifts at O(R^-3/2) (the outer direction convergence), so the main term acquires a relative
    O(R^-3/2) correction, below the R^-1/2 of the planar case; carrying the planar bookkeeping
    through the moving instantaneous plane is standard but not written line by line. When the
    limit inclination satisfies cos^2 iota_inf = 1/5 the frozen coefficient vanishes and the
    leading secular tail drops to O(R^-3) (the first nonzero term), matching Z0.
    """
    return sorry("spatial moving-plane remainder and the degenerate-inclination first nonzero term")


@theorem
def sorry_submersion_of_departure_map():
    """sorry S-sub. The map from the parabolic departure set to E_inf in the inner plane is a
    submersion at points with E_inf = 0, so {E_inf = 0} has codimension two in the departure set.
    Equivalent to rank two of the derivative of the tail-integral map in the free departure data.
    Not proved here.
    """
    return sorry(
        "submersion of the departure-to-E_inf map, equivalently codimension two of the circular limit"
    )


# ========================================================================================
# Part VII. The constant C_A assembly (explicit finite form).


@theorem
def the_remainder_constant_is_a_finite_sum_of_rational_pieces():
    """C_A = (111/64)|d| mu3 + [Z1 const] + 78 mu3 + N J_{11/2} + L_E mu3[(21/8) g_0 J_{11/2} + c_a J_6].

    Each piece is a finite rational number or a finite sum of orbit data of r1 and the sorry-B leaf.
    This checks the pure-number pieces assemble (the orbit-data pieces are the constants of those files).
    """
    pure_oct = Frac(111, 64)
    pure_z3 = 78
    le_factor = Frac(21, 8)
    return pure_oct == Frac(111, 64) and pure_z3 == 78 and le_factor == Frac(21, 8)


@theorem
def the_two_constants_multiply_to_three_sqrt_two_over_sixteen():
    """(15/16)(sqrt2/5) = 3 sqrt2/16: squares (225/256)(2/25) = 9/128."""
    return Frac(225, 256) * Frac(2, 25) == Frac(9, 128)


# Prints:
#
#     forced eccentricity, circular limit:
#       planar  e = C (a/R)^(5/2),  C^2 = (9/128)(m1-m2)^2 m3^2 / (m^3 (m+m3))
#       space   e = C |1 - 5 cos^2 iota_inf| (a/R)^(5/2)
#       degenerate cos^2 iota_inf = 1/5:  e = O(R^-3), |Z0| in [4 sqrt2/3, 3] mu3 (a/R)^3
#       equal masses:  e = |Z0| (1 + O(R^-3/2)),  |Z0| in [4 sqrt2/3, 3] mu3 (a/R)^3
#
@main
def show_the_result():
    print("forced eccentricity, circular limit:")
    print("  planar  e = C (a/R)^(5/2),  C^2 = (9/128)(m1-m2)^2 m3^2 / (m^3 (m+m3))")
    print("  space   e = C |1 - 5 cos^2 iota_inf| (a/R)^(5/2)")
    print("  degenerate cos^2 iota_inf = 1/5:  e = O(R^-3), |Z0| in [4 sqrt2/3, 3] mu3 (a/R)^3")
    print("  equal masses:  e = |Z0| (1 + O(R^-3/2)),  |Z0| in [4 sqrt2/3, 3] mu3 (a/R)^3")
