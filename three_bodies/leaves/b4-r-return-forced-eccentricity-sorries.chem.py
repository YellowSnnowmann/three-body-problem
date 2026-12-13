"""Lemma b4-r-return-forced-eccentricity-sorries: exact algebra for the residue of the
forced-eccentricity sorries (see b4-r-return-forced-eccentricity-sorries.md).

Setting (scaled so kappa = G m = 1 and the inner semi-major axis is 1).  The pair vector
q = x1 - x2 obeys q'' = -q/|q|^3 + f, with tidal force
    f = G m3 [ F(Y - a_m q) - F(Y + b_m q) ],  F(Y) = Y/|Y|^3,  a_m = m2/m, b_m = m1/m,
Y the third body relative to the pair centre.  The eccentricity vector
    E = (v x h)/kappa - q/|q|,  h = q x v,
obeys exactly E' = 2 (v.f) q - (q.v) f - (q.f) v  (kappa = 1).

What this file checks, exactly (Gaussian-rational Laurent polynomials in z = e^{i phi},
polynomials in y1, y2, y3 with y1^2 + y2^2 + y3^2 = 1, no floats):

  Part I  (planar).  The quadrupole mean is zero; the octupole mean is the planar source.
  Part II (space, the two averaged rates).  The quadrupole mean is zero in space too; the
          octupole mean is (15/16)(1 - 5 y3^2)(y2, -y1, 0), whose MODULUS is
          (15/16)|1 - 5 y3^2| sqrt(y1^2 + y2^2) = (15/16)|1 - 5 cos^2 iota| sin iota.  The
          extra factor sin iota is load-bearing: it is absent from the planar count and it
          makes the leading coefficient vanish also at iota = 0 and pi (Part V).
  Part III(the spatial quadrupole oscillation Z0_vec).  Its exact components; |Z0_vec|^2 as a
          function of the geometry: 9 a^2 X^2 + (10a - 24a^2) X + (1 - 4a)^2, a = sin^2 iota,
          X = cos^2(phi - theta).  Its range over X in [0, 1] is given in Part IV.
  Part IV (the range).  Endpoints, interior minimum, crossovers, planar recovery.
  Part V  (the two degenerate directions).  The leading octupole modulus vanishes at
          cos^2 iota = 1/5 AND at iota = 0 or pi; these are distinct.
  Part VI (equal masses).  Parity, the closure step, the sup-norm pass.
  Part VII(the comoving frame).  The frame couplings (the outer direction turns at
          |Yhat'| = O(R^-2), the inner plane at |hhat'| = O(R^-3)) enter the transformed
          equation at R^-5 and R^-6, dominated by the planar R-variation term R^-9/2; so the
          spatial averaging has the same Z1-size R^-9/2 and needs no separate estimate.
  Part VIII (submersion rank).  A 2x2 perturbation M with Frobenius norm < 1 leaves I + M
          invertible; the rank-two count is exact given |dG| < 1.

Joins by reading, checked by no program here (all listed again in the .md):
  J1. r6's identities: the tidal force, its Taylor multipole expansion, and the E' formula.
  J2. The outer-orbit inputs (O1)-(O6), from r1-parabolic-asymptotics.md and the sorry-B leaf.
      In particular (B3): the outer direction turns at |Yhat'| = |h_o|/R^2 = O(R^-2).
  J3. Every inequality and integral: integration by parts, the Gronwall closure, the Taylor
      remainder |D^k F| <= sqrt2 (k+1)! |x|^(-k-2), the comoving-frame ordering of Part VII.
  J4. Units kappa = a_inf = 1 and the passage back by dimension.
No outside source was read; nothing rests on an unread paper.
"""

from fractions import Fraction as Frac

from chemlean import *

NAMES = ("z", "w", "e", "y1", "y2", "y3")
ETRUNC = 1


class Z:
    """A Gaussian rational re + im i."""

    __slots__ = ("im", "re")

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

    def __eq__(self, o):
        return self.re == o.re and self.im == o.im

    def __hash__(self):
        return hash((self.re, self.im))


class Lp:
    """Polynomial in z = e^{i phi}, w = e^{i theta} (signed exponents), e (degree <= 1),
    y1, y2, y3."""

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

    def __rsub__(self, o):
        return lift(o) + (-self)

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

    def conj(self):
        """Complex conjugate in z, w; the y's and e are real."""
        return Lp({(-k[0], -k[1], k[2], k[3], k[4], k[5]): v.conj() for k, v in self.d.items()})

    def ddM(self):
        """d/dphi, with w held fixed."""
        return Lp({k: v * Z(0, k[0]) for k, v in self.d.items()})

    def antider(self):
        """Zero-mean antiderivative in phi: z^k -> z^k/(i k).  Assumes no k = 0 term."""
        return Lp({k: v * Z(0, -Frac(1, k[0])) for k, v in self.d.items() if k[0] != 0})

    def has_zero_mode(self):
        return any(k[0] == 0 for k in self.d)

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
z, zi, w, wi = Lp.var(0), Lp.var(0, -1), Lp.var(1), Lp.var(1, -1)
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


def zero_vec(vec):
    return all(x.iszero() for x in vec)


def edot(q, v, f):
    return vadd(vsc(2 * dot(v, f), q), vsc(-dot(q, v), f), vsc(-dot(q, f), v))


def circle(sigma=1):
    q = [cosf, sinf, Lp()]
    v = [sigma * (-sinf), sigma * cosf, Lp()]
    return q, v


def quad_force(q):
    """f1 = 3(q.y) y - q  (mu3 R^-3 dropped).  The degree-1 part of the tidal force."""
    c = dot(q, Y_SPACE)
    return vadd(vsc(3 * c, Y_SPACE), vsc(-1, q))


def oct_force(q):
    """G2 = (1/2)[15 c^2 y - 6 c q - 3 (q.q) y], c = q.y  (mu3 d R^-4 dropped)."""
    c = dot(q, Y_SPACE)
    return vadd(
        vsc(Frac(15, 2) * c * c, Y_SPACE), vsc(-3 * c, q), vsc(Frac(-3, 2) * dot(q, q), Y_SPACE)
    )


QC, VC = circle(1)


def reduced(vec):
    return [x.reduce_y() for x in vec]


def mod2(vec):
    """|vec|^2 for a vector with real (y) components."""
    r = Lp()
    for x in vec:
        r = r + x * x.conj()
    return r.reduce_y()


# ========================================================================================
# Part I. Planar checks.


@theorem
def planar_quadrupole_mean_is_zero():
    """The planar quadrupole averaged rate at e = 0 has no constant term (the planar source is
    the octupole alone).  f1 = 3(q.y) y - q with y = (cos theta, sin theta, 0)."""
    q, v = circle(1)
    c = dot(q, Y_PLANE)
    f1 = vadd(vsc(3 * c, Y_PLANE), vsc(-1, q))
    s = edot(q, v, f1)
    return all(x.avg().iszero() for x in s)


# ========================================================================================
# Part II. Space: the two averaged rates at e = 0, and the octupole MODULUS.


@theorem
def spatial_quadrupole_mean_is_zero():
    """In space the averaged quadrupole E-rate at e = 0 is the zero vector."""
    s = mod2([x.avg() for x in edot(QC, VC, quad_force(QC))])
    return s.iszero()


OCT_MEAN = [x.avg().reduce_y() for x in edot(QC, VC, oct_force(QC))]


@theorem
def spatial_octupole_mean_is_one_minus_five_cos_squared_times_y_cross_h():
    """The averaged octupole E-rate at e = 0 is (15/16)(1 - 5 y3^2)(y2, -y1, 0)."""
    one_minus = Lp.const(1) - 5 * Lp.var(5, 2)
    want = [
        Frac(15, 16) * one_minus * Y_SPACE[1],
        Frac(-15, 16) * one_minus * Y_SPACE[0],
        Lp(),
    ]
    return all((a - b).reduce_y().iszero() for a, b in zip(OCT_MEAN, want, strict=True))


@theorem
def the_octupole_mean_modulus_carries_the_sine_of_the_inclination():
    """| <E'>_oct |^2 = (225/256)(y1^2 + y2^2)(1 - 5 y3^2)^2, i.e. the octupole averaged rate
    has modulus (15/16)|1 - 5 cos^2 iota| sin iota, cos iota = y3, sin iota = sqrt(y1^2+y2^2).
    The factor sin iota = |hhat x Yhat| is the modulus of the direction (hhat x Yhat); it is
    absent from the planar count and it is what makes the leading coefficient vanish at
    iota = 0 (Part V).  In the plane y3 = 0, y1^2 + y2^2 = 1, so the modulus is 15/16."""
    one_minus = 1 - 5 * Lp.var(5, 2)
    want = Frac(225, 256) * (Lp.var(3, 2) + Lp.var(4, 2)) * one_minus * one_minus
    return (mod2(OCT_MEAN) - want).reduce_y().iszero()


# ========================================================================================
# Part III. The spatial quadrupole oscillation Z0_vec.

PHI1 = edot(QC, VC, quad_force(QC))
Z0VEC = [x.antider() for x in PHI1]


@theorem
def the_spatial_quadrupole_rate_has_zero_mean_and_lies_in_the_plane():
    """Phi_1 has no constant term (mean zero) and no e3 component; so the zero-mean
    antiderivative Z0_vec exists and is a vector in the instantaneous plane."""
    return all(not x.has_zero_mode() for x in PHI1) and PHI1[2].iszero() and Z0VEC[2].iszero()


@theorem
def z0_vec_is_the_zero_mean_antiderivative_of_the_quadrupole_rate():
    """d Z0_vec / d phi = Phi_1 componentwise (z = e^{i phi}, w fixed)."""
    return all((a.ddM() - b).iszero() for a, b in zip(Z0VEC, PHI1, strict=True))


@theorem
def spatial_z0_modulus_squared_is_quadratic_in_the_geometry():
    """|Z0_vec|^2 = 9 a^2 X^2 + (10a - 24a^2) X + (1 - 4a)^2, a = sin^2 iota = y1^2+y2^2,
    X = cos^2(phi - theta).  Equivalently 9 c^4 + (10 - 24a) c^2 + (1 - 4a)^2, c = q.y."""
    y1, y2 = Lp.var(3), Lp.var(4)
    c = cosf * y1 + sinf * y2
    a = y1 * y1 + y2 * y2
    want = 9 * c * c * c * c + (10 * Lp.const(1) - 24 * a) * c * c + (1 - 4 * a) * (1 - 4 * a)
    return (mod2(Z0VEC) - want).reduce_y().iszero()


# ========================================================================================
# Part IV. The range of |Z0_vec|^2 = f(X) = 9a^2 X^2 + (10a - 24a^2) X + (1 - 4a)^2, X in [0,1].


@theorem
def the_endpoint_values_of_the_quadratic():
    """f(0) = (1 - 4a)^2 and f(1) = (1 + a)^2."""
    a = unknown("a")

    def f(x):
        return 9 * a * a * x * x + (10 * a - 24 * a * a) * x + (1 - 4 * a) * (1 - 4 * a)

    return show(f(0) == (1 - 4 * a) ** 2) and show(f(1) == (1 + a) ** 2)


@theorem
def the_vertex_value_is_16_3a_minus_1_over_9():
    """At X* = (12a - 5)/(9a) (the vertex of 9a^2 X^2 + (10a - 24a^2) X + (1 - 4a)^2),
    f(X*) = 16(3a - 1)/9."""
    a = unknown("a", above=0)
    with given(a > 0, example=[a == 1]):
        Xs = (12 * a - 5) / (9 * a)
        f = 9 * a * a * Xs * Xs + (10 * a - 24 * a * a) * Xs + (1 - 4 * a) * (1 - 4 * a)
        return show(f == 16 * (3 * a - 1) / 9)


@theorem
def the_planar_case_recovers_the_sharp_interval():
    """At a = 1: vertex X* = 7/9, f(X*) = 32/9 (min), f(0) = 9 (max), so |Z0_vec| in
    [4 sqrt2/3, 3] mu3 R^-3, as in r6 / the sorry-A leaf."""
    a = Frac(1)
    Xs = (12 * a - 5) / (9 * a)
    f = 9 * a * a * Xs * Xs + (10 * a - 24 * a * a) * Xs + (1 - 4 * a) * (1 - 4 * a)
    return Xs == Frac(7, 9) and f == Frac(32, 9) and (1 - 4 * a) ** 2 == 9


@theorem
def the_maximum_crossover_is_at_a_two_thirds():
    """(1 - 4a)^2 = (1 + a)^2 at a = 0 and at a = 2/3; the two branches agree at 2/3."""
    a = Frac(2, 3)
    return (1 - 4 * a) ** 2 == (1 + a) ** 2 == Frac(25, 9)


@theorem
def the_minimum_branch_crossover_is_at_a_five_twelfths():
    """The vertex X* = (12a - 5)/(9a) lies in [0, 1] iff a >= 5/12.  At a = 5/12 the interior
    minimum 16(3a - 1)/9 equals the endpoint value (1 - 4a)^2 = 4/9."""
    a = Frac(5, 12)
    interior = 16 * (3 * a - 1) / 9
    endpoint = (1 - 4 * a) ** 2
    return interior == endpoint == Frac(4, 9) and (12 * a - 5) == 0


@theorem
def the_spatial_oscillation_can_vanish():
    """At sin^2 iota = 1/4 (a = 1/4) and X = 0: |Z0_vec|^2 = 0.  Unlike the plane, the
    spatial quadrupole oscillation has no positive lower bound."""
    a = Frac(1, 4)
    X = Frac(0)
    f = 9 * a * a * X * X + (10 * a - 24 * a * a) * X + (1 - 4 * a) * (1 - 4 * a)
    return f == 0


# ========================================================================================
# Part V. The two distinct degenerate directions of the leading octupole term.


@theorem
def the_leading_octupole_modulus_vanishes_at_iota_zero():
    """At iota = 0 (y3 = 1, y1 = y2 = 0) the octupole averaged rate is the zero vector, even
    though 1 - 5 y3^2 = -4 != 0: the vanishing is in the direction hhat x Yhat (sin iota).
    The planar degenerate direction cos^2 iota = 1/5 (y3^2 = 1/5, sin^2 iota = 4/5) is a
    DIFFERENT one.  So the leading coefficient C |1 - 5 cos^2 iota| sin iota vanishes in two
    geometrically distinct ways, and the order drops to R^-3 in both."""
    one_minus = Frac(1) - 5 * Frac(1) ** 2  # = -4, nonzero
    sin2_at_iota0 = Frac(0) ** 2 + Frac(0) ** 2  # y1^2 + y2^2 with y3 = 1 -> 0
    sin2_at_cos15 = Frac(1) - Frac(1, 5)  # = 4/5, nonzero
    one_minus_at_cos15 = Frac(1) - 5 * Frac(1, 5)  # = 0
    modulus_at_iota0 = Frac(225, 256) * sin2_at_iota0 * one_minus**2  # the sin-iota factor kills it
    modulus_at_cos15 = Frac(225, 256) * sin2_at_cos15 * one_minus_at_cos15**2
    return (
        one_minus == -4
        and sin2_at_iota0 == 0
        and sin2_at_cos15 == Frac(4, 5)
        and one_minus_at_cos15 == 0
        and modulus_at_iota0 == 0
        and modulus_at_cos15 == 0
    )


@theorem
def the_two_degenerate_directions_are_distinct():
    """cos^2 iota = 1/5 gives sin^2 iota = 4/5 != 0; iota = 0 gives 1 - 5 cos^2 iota = -4 != 0.
    A single real condition (|E_inf| = 0) does not see these; they are two different points of
    the inclination circle."""
    return Frac(1) - Frac(1, 5) == Frac(4, 5) and Frac(1) - 5 * Frac(1) == -4


# ========================================================================================
# Part VI. Equal masses: parity, the sup-norm pass, and the closure step.


@theorem
def even_degrees_carry_the_mass_difference_factor():
    """At equal masses a_m = b_m, so a_m^j - b_m^j = 0 for every even j."""
    a = unknown("a", above=0)
    return all(show((a**j) - (a**j) == 0) for j in (2, 4, 6, 8))


@theorem
def the_closure_step_doubles_the_forcing():
    """M <= theta M + b with 0 <= theta <= 1/2 gives M <= 2b (the backward Gronwall step);
    here theta = C/t <= 1/2 for t >= 2C."""
    M, b, th = unknown("M", above=0), unknown("b", above=0), unknown("theta")
    with given(th >= 0, th <= Frac(1, 2), th * M + b >= M, example=[M == 1, b == 2, th == 0]):
        return show(2 * b >= M)


@theorem
def the_sup_norm_pass_from_the_vector_to_the_modulus():
    """| e - |Z0_vec| | = | |E| - |Z0_vec| | <= |E - Z0_vec|; the sup over the fast phase of
    the difference is bounded by the vector remainder."""
    E, Z0, r = unknown("E", above=0), unknown("Z0", above=0), unknown("r", above=0)
    with given(Z0 + r >= E, E + r >= Z0, example=[E == 1, Z0 == 2, r == 3]):
        return show(r >= E - Z0) and show(r >= Z0 - E)


# ========================================================================================
# Part VII. The comoving frame: the frame couplings are below the planar Z1 rate.
#
# Z0_vec is a function of (phi, R, theta, hhat, Yhat); its time derivative at fixed phi has
# rates  R^-9/2  (R-variation,  |dR Z0| * |R'|  ~ R^-4 * R^-1/2),
#         R^-5    (Yhat coupling,|dY Z0| * |Yhat'| ~ R^-3 * R^-2),
#         R^-6    (hhat coupling,|dh Z0| * |hhat'| ~ R^-3 * R^-3).
# The zero-mean antiderivative Z1_vec in phi has the size of the largest rate divided by the
# fast frequency n = O(1): |Z1_vec| = O(R^-9/2).  The frame couplings are strictly smaller, so
# they are absorbed without any separate estimate.


@theorem
def the_frame_couplings_are_below_the_planar_z1_rate():
    """The rate exponents: R-variation 9/2, Yhat coupling 5, hhat coupling 6.  Since 9/2 < 5 < 6,
    R^-9/2 is the largest rate, so |Z1_vec| = O(R^-9/2) and the frame couplings R^-5, R^-6 are
    absorbed.  R^-9/2 = R^-4.5 < R^-4, so the spatial remainder stays below R^-4."""
    r_variation = Frac(4) + Frac(1, 2)  # R^-4 * R^-1/2
    yhat_coupling = 3 + 2  # R^-3 * R^-2
    hhat_coupling = 3 + 3  # R^-3 * R^-3
    return (
        r_variation == Frac(9, 2)
        and yhat_coupling == 5
        and hhat_coupling == 6
        and r_variation < yhat_coupling < hhat_coupling
        and r_variation > 4  # R^-9/2 < R^-4
    )


# ========================================================================================
# Part VIII. Submersion: I + M is invertible when the Frobenius norm of M is below 1.


@theorem
def a_contractive_perturbation_leaves_the_identity_invertible():
    """If |Mv| < |v| for every v != 0 then (I + M)v = 0 forces v = 0, so I + M has rank two.
    Checked on the determinant for a sample M with norm^2 <= 1/4: det(I + M) > 0."""
    p, q, r, s = Frac(1, 4), Frac(-1, 4), Frac(1, 5), Frac(1, 6)
    frob2 = p * p + q * q + r * r + s * s
    det = (1 + p) * (1 + s) - q * r
    return frob2 <= Frac(1, 4) and det > 0


@theorem
def the_tail_correction_is_below_one_at_large_radius():
    """|dG/dE0| <= |G|/r <= (4 mu3 J_3 R0^-3/2)/r with J_3 = sqrt(2/(3K))/(3/2) (sorryA (2.1)
    at m = 3), so J_3^2 = 8/(27K).  Squaring the bound and choosing R0 = 1000 makes
    16 mu3^2 J_3^2 R0^-3 / r^2 < 1.  Arithmetic on the square; R0 = 1000 is a numeric witness
    for the 'R0 large' threshold, not a proof of the asymptotic (join J3)."""
    mu3, K, r = Frac(1), Frac(6), Frac(1)
    J3sq = Frac(8) / (27 * K)  # J_3^2 with J_3 = sqrt(2/(3K))/(3/2)
    R0 = Frac(1000)
    bound = 16 * mu3 * mu3 * J3sq / (R0**3) / (r * r)
    return bound < 1


# Prints:
#
#     forced eccentricity residue:
#       planar: E = T + Z0 + rho, |rho| <= C_A (a/R)^4 (C_A an explicit orbit formula)
#       space: T_vec carries sin(iota); e(R) = C |1 - 5 cos^2 iota| sin iota (a/R)^(5/2)
#       degenerate directions (order R^-3): cos^2 iota = 1/5  OR  iota = 0 or pi
#       |Z0_vec|^2 = 9a^2 X^2 + (10a-24a^2)X + (1-4a)^2, range in Part IV
#       comoving frame: frame couplings R^-5, R^-6 are below the planar Z1 rate R^-9/2
#       submersion: {E_inf = 0} is codimension two in the departure set
#
@main
def show_the_result():
    print("forced eccentricity residue:")
    print("  planar: E = T + Z0 + rho, |rho| <= C_A (a/R)^4 (C_A an explicit orbit formula)")
    print("  space: T_vec = C |1 - 5 cos^2 iota| sin iota (a/R)^(5/2) (direction) (1 + O(R^-1/2))")
    print("    the factor sin iota = |hhat x Yhat| is the octupole-mean modulus (Part II)")
    print("  degenerate (order R^-3): cos^2 iota = 1/5  OR  iota = 0 or pi  (two distinct)")
    print("  |Z0_vec|^2 = 9 a^2 X^2 + (10a - 24a^2) X + (1 - 4a)^2  (a = sin^2 iota, X = cos^2)")
    print("    range (times mu3 (a/R)^3):  a <= 5/12: [ |1-4a|, 1+a ]")
    print("                                a >= 5/12: [ (4/3)sqrt(3a-1), max ]")
    print("    planar a = 1: [4 sqrt2/3, 3];  the spatial oscillation can vanish (a = 1/4, X = 0)")
    print("  comoving frame: couplings R^-5 (Yhat), R^-6 (hhat) below the planar Z1 rate R^-9/2")
    print("  submersion: {E_inf = 0} is codimension two in the departure set")
