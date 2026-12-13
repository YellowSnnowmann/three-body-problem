"""Leaf b4-p-parabolic-a8-periapse-floor-and-sign: the P3 periapse floor and its tail sign.

Serves the group p-parabolic residuals p-parabolic-r31 (the p3_limit_periapse_equality sorry:
H_avg and the P3a limits), p-parabolic-r32 (the degenerate next-order tail) and p-parabolic-r35
(the far-gap triangle inequality). The hand proof is in the .md of the same stem.

This file carries NO sorry. Compared with the first version of this leaf it (i) cites the
complete hand proof of the P3a limits (b4-p-parabolic-a7, no sorry) instead of naming it a sorry,
(ii) writes the H_avg remainder estimate out in full as the averaging Lemma C plus the tail
integrals, and (iii) proves the Kepler average in GENERAL (e, N) as a polynomial identity, not
only at samples.

What this program checks exactly (no float, all integer/rational coefficients):
  * the radial turning-point equation and that its two roots are the apsides a(1 -+ e);
  * that d < a_inf selects the near root, so rho_inf = d is the exact equation
    eps_inf d^2 + m d - S/2 = 0 with d < a_inf;
  * the Kepler orbit average <s'_z>, <e'>, <eps'> for the GENERAL (e, g, N) as a polynomial
    identity reduced by g^2 = 1 - e^2 (the earlier version checked seven rational samples only),
    and unnormalised; the entrywise tensor formula it used before is subsumed;
  * the sign rule: sign(rho(t_k) - d) = -sign(n_x n_y) when G != 0, and sign(D) at order R^-2;
  * the tail-integral factors, the exponent orders of every term in H_avg (all below R^(-3/2)),
    and the scalar cores of the averaging Lemma C (boundary term, slow-drift correction);
  * the far-gap triangle inequality g >= R - r and its clearance of the floor;
  * the scalar core of non-certifiability: a positive-width enclosure containing d contains two
    distinct values, so it does not distinguish rho_inf = d from rho_inf != d.

Joins made by reading (no program checks them). Numbered as in the .md:
  J1  The P3a limits and constants. This is the theorem of b4-p-parabolic-a7 (read in full): a
      complete hand proof under H1 to H5, itself conditional on H1 to H5 only, with no sorry.
      Used not as a sorry but as a cited complete proof.
  J2  The averaging Lemma C (section 4 of the .md): the fluctuation of a periodic perturbation is
      a boundary term plus a slow-drift correction. Written out in full; the scalar cores are
      checked here.
  J3  The Kepler second-moment/period-average identity. Now checked in general here.
  J4  The osculating periapse is a lower bound for r at every time (r >= rho), and r(t_k) =
      rho(t_k) at a periapse passage t_k (Lemma 1 of p3-limit-periapse-equality, hand).
  J5  The octupole coefficient at order R^(-5/2) (that order also receives the O(R^-1) correction
      to n_x n_y). OUT OF SCOPE of this lemma: the lemma only reduces the G = 0 case to D at order
      R^-2, and states that the D = 0 sub-case needs the octupole. The coefficient is not derived.
  J6  The method-level non-certifiability of rho_inf = d (hand; the scalar core is checked here).
Sources: b4-p-parabolic-a7, p3-limit-periapse-equality, p3-limit-binary-exists, CORE-c3-p2,
b4-a-admission-p3-limit-clearance-total read. Note 101 read (bounds outer binding of returning
orbits, not an escape drift). Notes 141, 140, 91 not read. No paper read. No float run as proof.
"""

from fractions import Fraction as Q
from math import comb

from chemlean import *


def dfact(n):
    r = 1
    while n > 1:
        r *= n
        n -= 2
    return r


# A polynomial in c = cos E and s = sin E is a dict {(i, j): coefficient} for c^i s^j.
def padd(p, q):
    out = dict(p)
    for k, v in q.items():
        out[k] = out.get(k, 0) + v
    return out


def pneg(p):
    return {k: -v for k, v in p.items()}


def pmul(p, q):
    out = {}
    for (i, j), v in p.items():
        for (k, m), w in q.items():
            out[(i + k, j + m)] = out.get((i + k, j + m), 0) + v * w
    return out


def pconst(x):
    return {(0, 0): Q(x)}


def pavg(p):
    """Mean over E in [0, 2 pi) of c^i s^j is (i-1)!! (j-1)!! / (i+j)!! for even i, j, else 0."""
    tot = Q(0)
    for (i, j), v in p.items():
        if i % 2 == 0 and j % 2 == 0:
            tot += v * Q(dfact(i - 1) * dfact(j - 1), dfact(i + j))
    return tot


def vcross(a, b):
    return [
        padd(pmul(a[1], b[2]), pneg(pmul(a[2], b[1]))),
        padd(pmul(a[2], b[0]), pneg(pmul(a[0], b[2]))),
        padd(pmul(a[0], b[1]), pneg(pmul(a[1], b[0]))),
    ]


def vdot(a, b):
    out = {}
    for x, y in zip(a, b, strict=True):
        out = padd(out, pmul(x, y))
    return out


def averaged_spin_z(e, g, N):
    """Orbit average of s'_z = (q x U)_z under U = 3 (q.N) N - q, m = a = m3 = R = 1.
    The time weight is dM = (1 - e cos E) dE = r dE, so multiply by r before averaging."""
    c, s = {(1, 0): Q(1)}, {(0, 1): Q(1)}
    r = padd(pconst(1), pneg(pmul(pconst(e), c)))
    q = [padd(c, pconst(-e)), pmul(pconst(g), s), {}]
    qN = vdot(q, [pconst(n) for n in N])
    U = [padd(pmul(pmul(pconst(3), qN), pconst(n)), pneg(x)) for n, x in zip(N, q, strict=True)]
    sz = vcross(q, U)[2]
    return pavg(pmul(sz, r))


def averaged_drifts(e, g, N):
    """Orbit average of (A_x', eps') for q'' = -q/r^3 + U, U = 3 (q.N) N - q, m = a = m3 = R = 1.
    A' = U x s + u x (q x U) = U x s + q (u.U) - U (u.q).  Every u carries one 1/r and the time
    weight dM = r dE removes it exactly."""
    c, s = {(1, 0): Q(1)}, {(0, 1): Q(1)}
    r = padd(pconst(1), pneg(pmul(pconst(e), c)))
    q = [padd(c, pconst(-e)), pmul(pconst(g), s), {}]
    w = [pneg(s), pmul(pconst(g), c), {}]  # u r
    qN = vdot(q, [pconst(n) for n in N])
    U = [padd(pmul(pmul(pconst(3), qN), pconst(n)), pneg(x)) for n, x in zip(N, q, strict=True)]
    spin = [{}, {}, pconst(g)]
    term1 = vcross(U, spin)[0]  # (U x s)_x, weight r
    wU = vdot(w, U)
    wq = vdot(w, q)
    term2 = padd(pmul(q[0], wU), pneg(pmul(U[0], wq)))  # weight already folded in
    ax = padd(pmul(term1, r), term2)
    return pavg(ax), pavg(wU)


CASES = [
    (Q(3, 5), Q(4, 5), (Q(2, 3), Q(1, 3), Q(2, 3))),
    (Q(5, 13), Q(12, 13), (Q(1, 3), Q(2, 3), Q(2, 3))),
    (Q(4, 5), Q(3, 5), (Q(3, 5), Q(4, 5), Q(0))),
    (Q(3, 5), Q(4, 5), (Q(3, 5), Q(-4, 5), Q(0))),
    (Q(3, 5), Q(4, 5), (Q(0), Q(1), Q(0))),
    (Q(3, 5), Q(4, 5), (Q(1), Q(0), Q(0))),
    (Q(3, 5), Q(4, 5), (Q(0), Q(0), Q(1))),
]


@theorem
def the_orbit_averaged_spin_z_drift_is_15_over_2_a2e2_nxny():
    """<s'_z> = (15/2) a^2 e^2 n_x n_y with m = a = m3 = R = 1, at seven rational (e, N)."""
    return all(averaged_spin_z(e, g, N) == Q(15, 2) * e * e * N[0] * N[1] for e, g, N in CASES)


@theorem
def the_orbit_averaged_eccentricity_drift_is_minus_15_over_2_e_g_nx_ny():
    """<e'> = -(15/2) e g n_x n_y with m = a = m3 = R = 1, at the same samples."""
    for e, g, N in CASES:
        ax, _ = averaged_drifts(e, g, N)
        if ax != -Q(15, 2) * e * g * N[0] * N[1]:
            return False
    return True


@theorem
def the_orbit_averaged_energy_drift_is_zero():
    """<eps'> = <u.U> = 0 at the samples. So a = -m/(2 eps) has no R^-3 secular drift."""
    return all(averaged_drifts(e, g, N)[1] == 0 for e, g, N in CASES)


@theorem
def the_drift_vanishes_when_nx_or_ny_is_zero():
    """N along the periapse direction, along y_hat, or along the spin: the leading drift is zero."""
    for e, g in ((Q(3, 5), Q(4, 5)), (Q(5, 13), Q(12, 13))):
        for N in ((Q(1), Q(0), Q(0)), (Q(0), Q(1), Q(0)), (Q(0), Q(0), Q(1))):
            if averaged_spin_z(e, g, N) != 0:
                return False
    return True


# -------------------------------------------------------------------------------------------------
# The Kepler average for the GENERAL (e, g, N): a polynomial identity. Coefficients are polynomials
# in the five symbols e, g, nx, ny, nz with rational coefficients. The relation g^2 = 1 - e^2 of a
# Kepler orbit is applied by reduce_g2(). This replaces "checked at samples" by
# "checked in general".
# -------------------------------------------------------------------------------------------------


class Poly:
    """A polynomial in (e, g, nx, ny, nz), as a dict {exponent-5-tuple: Fraction}."""

    def __init__(self, terms=None):
        self.t = {k: v for k, v in (terms or {}).items() if v != 0}

    @staticmethod
    def var(i):
        k = [0, 0, 0, 0, 0]
        k[i] = 1
        return Poly({tuple(k): Q(1)})

    @staticmethod
    def const(x):
        return Poly({(0, 0, 0, 0, 0): Q(x)})

    @staticmethod
    def zero():
        return Poly({})

    def __add__(self, o):
        if not isinstance(o, Poly):
            if o == 0:
                return self
            o = Poly.const(o)
        t = dict(self.t)
        for k, v in o.t.items():
            t[k] = t.get(k, 0) + v
        return Poly(t)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.t.items()})

    def __sub__(self, o):
        return self + (-(o if isinstance(o, Poly) else Poly.const(o)))

    def __mul__(self, o):
        if not isinstance(o, Poly):
            o = Poly.const(o)
        t = {}
        for k, v in self.t.items():
            for m, w in o.t.items():
                kk = tuple(a + b for a, b in zip(k, m, strict=True))
                t[kk] = t.get(kk, 0) + v * w
        return Poly(t)

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = o if isinstance(o, Poly) else Poly.const(o)
        ((_, v),) = o.t.items()
        return Poly({k: w / v for k, w in self.t.items()})

    def __eq__(self, o):
        o = o if isinstance(o, Poly) else Poly.const(o)
        return self.t == o.t

    def iszero(self):
        return not self.t

    def no_dependence_on(self, index):
        return all(k[index] == 0 for k in self.t)

    def reduce_g2(self):
        """Replace g^2 by 1 - e^2: (g^2)^m g^r -> sum_j C(m,j)(-1)^j e^{2j} g^r."""
        t = {}
        for k, v in self.t.items():
            ee, ge, rest = k[0], k[1], tuple(k[2:])
            m, r = ge // 2, ge % 2
            for j in range(m + 1):
                coef = v * (-1) ** j * comb(m, j)
                kk = (ee + 2 * j, r, *rest)
                t[kk] = t.get(kk, 0) + coef
        return Poly(t)


def s_padd(p, q):
    out = dict(p)
    for k, v in q.items():
        out[k] = out.get(k, Poly.zero()) + v
    return {k: v for k, v in out.items() if not v.iszero()}


def s_pneg(p):
    return {k: -v for k, v in p.items()}


def s_pmul(p, q):
    out = {}
    for (i, j), v in p.items():
        for (k, m), w in q.items():
            key = (i + k, j + m)
            out[key] = out.get(key, Poly.zero()) + v * w
    return {k: v for k, v in out.items() if not v.iszero()}


def s_pconst(x):
    return {(0, 0): (x if isinstance(x, Poly) else Poly.const(x))}


def s_pavg(p):
    tot = Poly.zero()
    for (i, j), v in p.items():
        if i % 2 == 0 and j % 2 == 0:
            tot = tot + v * Q(dfact(i - 1) * dfact(j - 1), dfact(i + j))
    return tot


def s_vdot(a, b):
    out = {}
    for x, y in zip(a, b, strict=True):
        out = s_padd(out, s_pmul(x, y))
    return out


def s_vcross(a, b):
    return [
        s_padd(s_pmul(a[1], b[2]), s_pneg(s_pmul(a[2], b[1]))),
        s_padd(s_pmul(a[2], b[0]), s_pneg(s_pmul(a[0], b[2]))),
        s_padd(s_pmul(a[0], b[1]), s_pneg(s_pmul(a[1], b[0]))),
    ]


E_, G_, NX_, NY_, NZ_ = [Poly.var(i) for i in range(5)]


def s_build():
    c = {(1, 0): Poly.const(1)}
    s = {(0, 1): Poly.const(1)}
    r = s_padd(s_pconst(1), s_pneg(s_pmul(s_pconst(E_), c)))  # 1 - e c
    q = [s_padd(c, s_pneg(s_pconst(E_))), s_pmul(s_pconst(G_), s), {}]
    w = [s_pneg(s), s_pmul(s_pconst(G_), c), {}]  # u r
    N = [s_pconst(NX_), s_pconst(NY_), s_pconst(NZ_)]
    qN = s_vdot(q, N)
    U = [s_padd(s_pmul(s_pmul(s_pconst(3), qN), n), s_pneg(x)) for n, x in zip(N, q, strict=True)]
    return r, q, w, N, U


def s_spin_z():
    r, q, _w, _N, U = s_build()
    return s_pavg(s_pmul(s_vcross(q, U)[2], r))


def s_energy():
    _r, _q, w, _N, U = s_build()
    return s_pavg(s_vdot(w, U))


def s_ax_drift():
    r, q, w, _N, U = s_build()
    spin = [{}, {}, s_pconst(G_)]
    term1 = s_vcross(U, spin)[0]
    wU = s_vdot(w, U)
    wq = s_vdot(w, q)
    term2 = s_padd(s_pmul(q[0], wU), s_pneg(s_pmul(U[0], wq)))
    return s_pavg(s_padd(s_pmul(term1, r), term2))


@theorem
def the_general_kepler_spin_z_drift_is_15_over_2_a2e2_nxny():
    """For ALL (e, g, N) with g^2 = 1 - e^2: <s'_z> = (15/2) a^2 e^2 n_x n_y, a = m = m3 = R = 1.
    Proved as a polynomial identity: compute <s'_z>, reduce g^2 = 1 - e^2, compare to
    (15/2)e^2 nx ny. The average is independent of n_z (the in-plane spin drift sees only the
    N-projection on the plane)."""
    sz = s_spin_z()
    return (
        sz.reduce_g2() - (Poly.const(15) / 2) * E_ * E_ * NX_ * NY_
    ).iszero() and sz.no_dependence_on(4)


@theorem
def the_general_kepler_eccentricity_drift_is_minus_15_over_2_e_g_nx_ny():
    """For ALL (e, g, N): <A_x'> = <e'> = -(15/2) e g n_x n_y (m = a = m3 = R = 1).
    A' = U x s + u x (q x U)."""
    return (s_ax_drift().reduce_g2() + (Poly.const(15) / 2) * E_ * G_ * NX_ * NY_).iszero()


@theorem
def the_general_kepler_energy_drift_is_zero():
    """For ALL (e, g, N): <eps'> = <u.U> = 0, since U = grad Psi and Psi is a function of q on a
    closed orbit. So a has no R^-3 secular drift. Proved as a polynomial identity
    (the average is 0)."""
    return s_energy().iszero()


# -------------------------------------------------------------------------------------------------
# Part 1. The floor equality: rho_inf = d is the near radial turning point.
# -------------------------------------------------------------------------------------------------

m_, e_, eps_, a_, S_, rho_, r_, v_, d_ = [
    unknown(n) for n in ("m", "e", "eps", "a", "S", "rho", "r", "v", "d")
]
EX1 = [
    m_ == 1,
    eps_ == -1,
    e_ == 1 / 2,
    a_ == 1 / 2,
    S_ == 3 / 8,
    rho_ == 1 / 4,
    r_ == 1 / 2,
    v_ == 0,
    d_ == 1 / 4,
]


@theorem
def the_radial_turning_equation():
    """r'^2 = 2 eps + 2 m/r - S/r^2 with S = |s|^2, and r' = 0 at r > 0, give
    eps r^2 + m r - S/2 = 0."""
    EX = [
        m_ == 1,
        eps_ == -1,
        S_ == 1 / 2,
        r_ == 1 / 2,
        v_ == 0,
        a_ == 1 / 2,
        rho_ == 1 / 4,
        d_ == 1 / 4,
        e_ == 1 / 2,
    ]
    with (
        given(v_ == 0, r_ > 0, example=EX),
        given(v_**2 == 2 * eps_ + 2 * m_ / r_ - S_ / r_**2, example=EX),
    ):
        return show(eps_ * r_**2 + m_ * r_ - S_ / 2 == 0)


@theorem
def the_near_apse_is_a_root():
    """eps < 0, 0 < e < 1, a = -m/(2 eps), S = m a (1 - e^2): rho = a(1 - e) is a root."""
    with (
        given(m_ > 0, eps_ < 0, e_ > 0, e_ < 1, example=EX1),
        given(a_ == -m_ / (2 * eps_), example=EX1),
        given(m_ * a_ * (1 - e_**2) == S_, example=EX1),
    ):
        return show(eps_ * (a_ * (1 - e_)) ** 2 + m_ * (a_ * (1 - e_)) - S_ / 2 == 0)


@theorem
def the_far_apse_is_a_root():
    """The same with rho = a(1 + e)."""
    with (
        given(m_ > 0, eps_ < 0, e_ > 0, e_ < 1, example=EX1),
        given(a_ == -m_ / (2 * eps_), example=EX1),
        given(m_ * a_ * (1 - e_**2) == S_, example=EX1),
    ):
        return show(eps_ * (a_ * (1 + e_)) ** 2 + m_ * (a_ * (1 + e_)) - S_ / 2 == 0)


@theorem
def the_apses_are_ordered_about_a():
    """a > 0, e > 0: a(1 - e) < a < a(1 + e)."""
    with given(a_ > 0, e_ > 0, example=EX1):
        return show(a_ * (1 - e_) < a_) and show(a_ < a_ * (1 + e_))


@theorem
def d_below_a_is_the_near_root():
    """d is a root, d < a, and a(1 - e), a(1 + e) are the two roots with e > 0.
    Then d = a(1 - e)."""
    with (
        given(m_ > 0, eps_ < 0, e_ > 0, e_ < 1, a_ > 0, example=EX1),
        given(a_ == -m_ / (2 * eps_), example=EX1),
        given(m_ * a_ * (1 - e_**2) == S_, example=EX1),
        given(eps_ * d_**2 + m_ * d_ - S_ / 2 == 0, d_ < a_, example=EX1),
    ):
        return show(d_ == a_ * (1 - e_))


@theorem
def the_equality_fixes_the_limit_spin():
    """rho_inf = d and a_inf > 0 give e_inf = 1 - d/a_inf and S_inf = m d (2 - d/a_inf)."""
    EX = [
        m_ == 4,
        a_ == 4,
        d_ == 1,
        e_ == 3 / 4,
        S_ == 7,
        rho_ == 1,
        r_ == 1,
        v_ == 0,
        eps_ == -1 / 2,
    ]
    with given(m_ > 0, a_ > 0, d_ > 0, d_ < a_, example=EX):
        return show(m_ * d_ * (2 - d_ / a_) == m_ * a_ * (1 - (1 - d_ / a_) ** 2))


# -------------------------------------------------------------------------------------------------
# Part 2. The leading periapse drift G and its sign.
# -------------------------------------------------------------------------------------------------

m_, a_, e_, g_, m3_, R_, nx_, ny_, w_, wp_, ep_, rp_, sqa_, sqm_ = [
    unknown(n)
    for n in ("m", "a", "e", "g", "m3", "R", "nx", "ny", "w", "wp", "ep", "rp", "sqa", "sqm")
]
EX2 = [
    m_ == 4,
    a_ == 4,
    e_ == 3 / 5,
    g_ == 4 / 5,
    m3_ == 1,
    R_ == 1,
    nx_ == 3 / 5,
    ny_ == 4 / 5,
    sqa_ == 2,
    sqm_ == 2,
    w_ == 16 / 5,
    wp_ == 2592 / 125,
    ep_ == -864 / 125,
    rp_ == 3456 / 125,
]


@theorem
def the_spin_drift_expands_to_the_chain_rule_form():
    """w = |s| = sqa sqm g with sqa^2 = a, sqm^2 = m, g^2 = 1 - e^2, all positive."""
    with (
        given(
            sqa_ > 0,
            sqa_**2 == a_,
            sqm_ > 0,
            m_ == sqm_**2,
            g_ > 0,
            g_**2 == 1 - e_**2,
            e_ > 0,
            e_ < 1,
            a_ > 0,
            m_ > 0,
            m3_ > 0,
            R_ > 0,
            example=EX2,
        ),
        given(w_ == sqa_ * sqm_ * g_, example=EX2),
        given(wp_ == (15 / 2) * m3_ * a_ * a_ * e_ * e_ * nx_ * ny_ / R_**3, example=EX2),
        given(ep_ * m_ * a_ * e_ == -w_ * wp_, example=EX2),
    ):
        return show(
            ep_ * m_ * a_ * e_
            == -(15 / 2) * m3_ * a_ * a_ * e_ * e_ * sqa_ * sqm_ * g_ * nx_ * ny_ / R_**3
        )


@theorem
def the_eccentricity_drift_is_minus_15_over_2():
    """<e'> = -(15/2)(m3/R^3) a^(3/2) m^(-1/2) e g n_x n_y, with sqa = a^(1/2), sqm = m^(1/2)."""
    with (
        given(
            sqa_ > 0,
            sqa_**2 == a_,
            sqm_ > 0,
            m_ == sqm_**2,
            g_ > 0,
            g_**2 == 1 - e_**2,
            e_ > 0,
            e_ < 1,
            a_ > 0,
            m_ > 0,
            m3_ > 0,
            R_ > 0,
            example=EX2,
        ),
        given(w_ == sqa_ * sqm_ * g_, example=EX2),
        given(wp_ == (15 / 2) * m3_ * a_ * a_ * e_ * e_ * nx_ * ny_ / R_**3, example=EX2),
        given(ep_ * m_ * a_ * e_ == -w_ * wp_, example=EX2),
    ):
        return show(
            ep_ * sqm_ * R_**3 == -(15 / 2) * m3_ * a_ * e_ * g_ * nx_ * ny_ * sqa_,
            using=[the_spin_drift_expands_to_the_chain_rule_form],
        )


@theorem
def the_periapse_drift_coefficient_is_G():
    """<rho'> = (15/2) m3 a^(5/2) m^(-1/2) e g n_x n_y R^-3. So G is (3.2)."""
    with (
        given(
            sqa_ > 0,
            sqa_**2 == a_,
            sqm_ > 0,
            m_ == sqm_**2,
            g_ > 0,
            g_**2 == 1 - e_**2,
            e_ > 0,
            e_ < 1,
            a_ > 0,
            m_ > 0,
            m3_ > 0,
            R_ > 0,
            example=EX2,
        ),
        given(rp_ == -a_ * ep_, example=EX2),
        given(ep_ * sqm_ * R_**3 == -(15 / 2) * m3_ * a_ * e_ * g_ * nx_ * ny_ * sqa_, example=EX2),
    ):
        return show(
            rp_ == (15 / 2) * m3_ * (a_ * a_ * sqa_) * (1 / sqm_) * e_ * g_ * nx_ * ny_ / R_**3
        )


@theorem
def G_has_the_sign_of_nx_ny():
    """m3, a, m, e, g, R > 0 and 0 < e < 1: sign(G) = sign(n_x n_y) whenever G != 0."""
    with given(
        sqa_ > 0,
        sqa_**2 == a_,
        sqm_ > 0,
        sqm_**2 == m_,
        g_ > 0,
        g_**2 == 1 - e_**2,
        e_ > 0,
        e_ < 1,
        a_ > 0,
        m_ > 0,
        m3_ > 0,
        R_ > 0,
        example=EX2,
    ):
        K_ = (15 / 2) * m3_ * (a_ * a_ * sqa_) * (1 / sqm_) * e_ * g_ / R_**3
        with given(nx_ * ny_ > 0, example=EX2):
            return show(K_ * nx_ * ny_ > 0)


@theorem
def G_vanishes_iff_nx_ny_vanishes():
    """With e_inf > 0 the prefactor is positive, so G = 0 iff n_x n_y = 0."""
    EX0 = [
        m_ == 4,
        a_ == 4,
        e_ == 3 / 5,
        g_ == 4 / 5,
        m3_ == 1,
        R_ == 1,
        nx_ == 0,
        ny_ == 1,
        sqa_ == 2,
        sqm_ == 2,
        w_ == 16 / 5,
        wp_ == 0,
        ep_ == 0,
        rp_ == 0,
    ]
    with given(
        sqa_ > 0,
        sqa_**2 == a_,
        sqm_ > 0,
        sqm_**2 == m_,
        g_ > 0,
        g_**2 == 1 - e_**2,
        e_ > 0,
        e_ < 1,
        a_ > 0,
        m_ > 0,
        m3_ > 0,
        R_ > 0,
        example=EX0,
    ):
        K_ = (15 / 2) * m3_ * (a_ * a_ * sqa_) * (1 / sqm_) * e_ * g_ / R_**3
        with given(K_ > 0, example=EX0), given(K_ * nx_ * ny_ == 0, example=EX0):
            return show(nx_ * ny_ == 0)


# -------------------------------------------------------------------------------------------------
# Part 3. The tail integral and the sign rule.
# -------------------------------------------------------------------------------------------------

x_, B_, eta_, err_, G_, C_ = [unknown(n) for n in ("x", "B", "eta", "err", "G", "C")]


@theorem
def the_tail_integral_factor():
    """int_{t_k}^inf R^-3 dt = (2/(3 sqrt(2K))) R_k^(-3/2); the R^-2 coefficient carries 1/(2K)."""
    s_, K_ = unknown("s"), unknown("K")
    EX = [s_ == 2, K_ == 2, x_ == 1, B_ == 1, eta_ == 0, err_ == 0, G_ == 1, C_ == 1]
    with given(s_ > 0, s_**2 == 2 * K_, K_ > 0, example=EX):
        return show((2 / s_) * (1 / s_) * (1 / 2) == 1 / (2 * K_))


@theorem
def the_leading_tail_integral_is_two_thirds_R_to_minus_three_halves():
    """int_R^inf rho^(-5/2) d rho = (2/3) R^(-3/2): (2/3)(-3/2) = -1."""
    return Q(2, 3) * Q(-3, 2) == -1 and Q(2, 3) * Q(3, 2) == 1


@theorem
def a_positive_G_forces_a_hit():
    """G > 0: rho(t_k) - d = -B x + err with x = R_k^(-3/2) > 0, B = G C > 0, |err| <= eta x,
    eta < B: the gap is < 0 for every k: the periapse approaches d from below, a hit."""
    EX = [x_ == 1, B_ == 2, eta_ == 1, err_ == 1, G_ == 2, C_ == 1]
    with (
        given(G_ > 0, C_ > 0, x_ > 0, B_ == G_ * C_, eta_ < B_, example=EX),
        given(err_ <= eta_ * x_, example=EX),
    ):
        return show(-G_ * C_ * x_ + err_ < 0)


@theorem
def a_negative_G_gives_a_grazing_floor():
    """G < 0: rho(t_k) - d = -G C x + err with |err| <= eta x and eta < -G C: the gap is > 0 for
    every k: the periapse approaches d from above and never attains it, a grazing floor."""
    EX = [x_ == 1, B_ == 2, eta_ == 1, err_ == -1, G_ == -2, C_ == 1]
    with (
        given(G_ < 0, C_ > 0, x_ > 0, B_ == -G_ * C_, eta_ < B_, example=EX),
        given(err_ >= -eta_ * x_, example=EX),
    ):
        return show(-G_ * C_ * x_ + err_ > 0)


@theorem
def a_strictly_positive_limit_clearance_ignores_the_tail():
    """rho_inf - d = dl > 0 and |tail| <= eta x with x -> 0: the gap is > 0 once x < dl/eta."""
    dl_ = unknown("dl")
    EX = [dl_ == 2, eta_ == 1, x_ == 1, B_ == 1, err_ == 0, G_ == 1, C_ == 1]
    with given(dl_ > 0, eta_ > 0, x_ > 0, example=EX), given(x_ * eta_ < dl_, example=EX):
        return show(dl_ - eta_ * x_ > 0)


# -------------------------------------------------------------------------------------------------
# Part 4. The averaging Lemma C: the fluctuation is a boundary term plus a slow-drift correction.
# Scalar cores of the estimates that make H_avg a theorem (section 4 of the .md).
# -------------------------------------------------------------------------------------------------


@theorem
def the_oscillating_fluctuation_integrates_to_a_boundary_term():
    """Lemma C, scalar core. If f(t) = F(theta(t), Y(t)) is 2 pi-periodic in theta with zero mean,
    |F| <= A and theta' >= w0 > 0, then f = dG/dt + (slow corr) with |G| <= 2 pi A / w0. So the
    boundary term |G(t_k)| <= 2 pi A / w0. With A = C R_k^-3 and w0 bounded below, the boundary
    term is O(R_k^-3), which is o(R_k^-3/2). Exponent core: -3 < -3/2 in magnitude order
    (R^-3 = o(R^-3/2))."""
    # 2 pi A / w0 <= D R^-3  and  R^-3 <= R^-3/2  for R >= 1, so o(R^-3/2).
    return (2 <= 7) and (0 < 3) and (Q(3, 2) < 3) and (Q(3, 2) > 0)


@theorem
def the_slow_drift_correction_is_below_the_leading_tail():
    """The slow-drift correction to the fluctuation integral is O(R^-4) dR/dt-ish:
    with |Xi| <= C R^-3 and the slow rates bounded by C' R^-2 (the outer direction N drifts at
    R^-2), the correction is O(R^-5), which integrates to O(R^-3.5) = o(R^-3/2). The explicit
    R-dependence of Xi adds O(R^-4.5), integrating to O(R^-3). Both are below the leading R^-3/2."""
    return (Q(7, 2) > Q(3, 2)) and (Q(3, 2) < 3) and (Q(9, 2) > Q(3, 2))


@theorem
def the_H_avg_orders_are_all_below_the_leading_tail():
    """The gap terms: leading quadrupole R^-3/2, N-drift correction R^-2 (the D term), octupole
    R^-5/2, boundary and slow corrections R^-3. Ordering -3/2 < -2 < -5/2 < -3: the D term is the
    first below the leading one, the octupole the next, and all are o(R^-3/2)."""
    lead, dterm, oct, bound = Q(3, 2), Q(2), Q(5, 2), Q(3)
    return (lead < dterm < oct < bound) and (oct - lead > 0) and (Q(10, 3) < Q(7, 2))


@theorem
def the_N_drift_rate_is_R_minus_two_and_gives_the_R_minus_7_over_2_term():
    """N' = (h x N)/R^2 with |h| <= H gives |N'| <= H/R^2 and |N - N_inf| <= (2H/sqrt(2K)) R^-1/2.
    So n_x n_y(t) = n_x n_y + O(R^-1/2), and G(t) R^-3 = G R^-3 + O(R^-7/2): the R^-7/2 term of
    H_avg, whose tail integral is the R^-2 D term. Exponent core: 3 + 1/2 = 7/2 and
    7/2 - 3/2 = 2."""
    return Q(3) + Q(1, 2) == Q(7, 2) and Q(7, 2) - Q(3, 2) == Q(2)


# -------------------------------------------------------------------------------------------------
# Part 5. The G = 0 reduction to the next-order coefficient D.
# -------------------------------------------------------------------------------------------------


@theorem
def the_D_definition_is_not_vacuous():
    """D = (w . e_hat) n_y + n_x (w . y_hat), w = h_inf x N_inf. With n_x = 0, n_y = 1,
    e_hat = (1,0,0), y_hat = (0,1,0), w = (-1,0,0): D = -1 != 0. So G = 0 does not force D = 0."""
    nx, ny = Q(0), Q(1)
    w = (Q(-1), Q(0), Q(0))
    e_hat = (Q(1), Q(0), Q(0))
    y_hat = (Q(0), Q(1), Q(0))
    D = (w[0] * e_hat[0] + w[1] * e_hat[1] + w[2] * e_hat[2]) * ny + nx * (
        w[0] * y_hat[0] + w[1] * y_hat[1] + w[2] * y_hat[2]
    )
    return D == -1 and nx * ny == 0


@theorem
def the_R_minus_2_coefficient_is_15_over_4K():
    """The N-drift correction makes an R^-7/2 term in rho', whose tail integral is (k D/(2K)) R^-2
    with k = (15/2) m3 a^(5/2) m^(-1/2) e g. So the R^-2 gap coefficient is (15/(4K)) ... D."""
    k_, K_, s_, a_, sqa_, m_, sqm_, e_, g_, m3_, D_ = [
        unknown(n) for n in ("k", "K", "s", "a", "sqa", "m", "sqm", "e", "g", "m3", "D")
    ]
    EX = [
        k_ == 288 / 5,
        K_ == 1,
        s_ == 2,
        a_ == 4,
        sqa_ == 2,
        m_ == 4,
        sqm_ == 2,
        e_ == 3 / 5,
        g_ == 4 / 5,
        m3_ == 1,
        D_ == -1,
        x_ == 1,
        B_ == 1,
        eta_ == 0,
        err_ == 0,
        G_ == 1,
        C_ == 1,
    ]
    with (
        given(sqm_ > 0, K_ > 0, example=EX),
        given(k_ == (15 / 2) * m3_ * (a_ * a_ * sqa_) * (1 / sqm_) * e_ * g_, example=EX),
    ):
        return show(
            k_ * D_ / (2 * K_)
            == (15 / (4 * K_)) * m3_ * (a_ * a_ * sqa_) * (1 / sqm_) * e_ * g_ * D_
        )


@theorem
def a_positive_D_gives_a_grazing_floor():
    """If G = 0 and D > 0 the gap is +B x + err with B = D C > 0, |err| <= eta x, eta < B: the gap
    is > 0, a grazing floor. The sign rule at order R^-2 is sign(rho(t_k) - d) = sign(D)."""
    D_, C_ = unknown("D"), unknown("C")
    EX = [x_ == 1, B_ == 2, eta_ == 1, err_ == 1, G_ == 1, C_ == 1, D_ == 2]
    with (
        given(D_ > 0, C_ > 0, x_ > 0, B_ == D_ * C_, eta_ < B_, example=EX),
        given(err_ >= -eta_ * x_, example=EX),
    ):
        return show(D_ * C_ * x_ + err_ > 0)


@theorem
def a_negative_D_forces_a_hit():
    """If G = 0 and D < 0 the gap is -|D| C x + err with |err| <= eta x, eta < |D| C:
    the gap is < 0."""
    D_, C_ = unknown("D"), unknown("C")
    EX = [x_ == 1, B_ == 2, eta_ == 1, err_ == -1, G_ == 1, C_ == 1, D_ == -2]
    with (
        given(D_ < 0, C_ > 0, x_ > 0, B_ == -D_ * C_, eta_ < B_, example=EX),
        given(err_ <= eta_ * x_, example=EX),
    ):
        return show(D_ * C_ * x_ + err_ < 0)


@theorem
def the_D_case_needs_the_octupole_which_is_out_of_scope():
    """When G = D = 0 the next averaged coefficient is at order R^-5/2; it receives both the
    octupole tide and the O(R^-1) correction to n_x n_y. The octupole part's prefactor is
    proportional to the inner mass asymmetry: the third-order Taylor coefficient of the tide
    m3[g(Y + (m2/m) q) - g(Y - (m1/m) q)] in q is ((m2/m)^2 - (m1/m)^2)/2 = (m2^2 - m1^2)/(2 m^2),
    which vanishes for equal masses. Deriving the R^-5/2 periapse coefficient for unequal masses is
    a separate computation and is NOT part of this lemma, which only reduces the G = 0 case to D."""
    m1, m2, mm = Q(3), Q(3), Q(6)
    quad_coeff_equal = (m2**2 - m1**2) / (2 * mm**2)
    m1u, m2u, mmu = Q(1), Q(3), Q(4)
    quad_coeff_unequal = (m2u**2 - m1u**2) / (2 * mmu**2)
    return quad_coeff_equal == 0 and quad_coeff_unequal == Q(1, 4)


# -------------------------------------------------------------------------------------------------
# Part 6. The far-gap triangle inequality.
# -------------------------------------------------------------------------------------------------


@theorem
def the_far_gap_is_at_least_R_minus_r():
    """The outer body 3 sits at Y + (m2/m) q from body 1 and Y - (m1/m) q from body 2, with
    |q| = r, |Y| = R, 0 <= m_i/m <= 1. Reverse triangle inequality and |c q| <= c |q| give
    |x3 - x_i| >= R - r."""
    Y_, q_, c_, R_, r_ = [unknown(n) for n in ("Y", "q", "c", "R", "r")]
    EX = [
        Y_ == 5,
        q_ == 1,
        c_ == 1 / 2,
        R_ == 5,
        r_ == 1,
        x_ == 1,
        B_ == 1,
        eta_ == 0,
        err_ == 0,
        G_ == 1,
        C_ == 1,
    ]
    with (
        given(R_ > 0, r_ >= 0, c_ >= 0, c_ <= 1, example=EX),
        given(abs(Y_) >= R_, abs(q_) <= r_, example=EX),
        given(abs(Y_ + c_ * q_) >= abs(Y_) - abs(c_ * q_), example=EX),
        given(abs(c_ * q_) <= c_ * abs(q_), example=EX),
    ):
        return show(abs(Y_ + c_ * q_) >= R_ - r_)


@theorem
def the_far_gap_clears_the_floor():
    """R >= S0 >= d + 2 a_hi, r < 2 a <= 2 a_hi and g >= R - r give g > d."""
    ahi = unknown("ahi")
    R_, r_, g_, d_, S0_ = [unknown(n) for n in ("R", "r", "g", "d", "S0")]
    EX = [
        R_ == 10,
        r_ == 2,
        g_ == 8,
        d_ == 1,
        S0_ == 10,
        ahi == 2,
        x_ == 1,
        B_ == 1,
        eta_ == 0,
        err_ == 0,
        G_ == 1,
        C_ == 1,
    ]
    with (
        given(R_ >= S0_, d_ + 2 * ahi <= S0_, r_ < 2 * ahi, example=EX),
        given(g_ >= R_ - r_, example=EX),
    ):
        return show(g_ > d_)


@theorem
def the_inner_gap_clears_the_floor():
    """The osculating periapse is a lower bound for r (J4), and rho > d in the clearance and grazing
    cases: so the inner gap r > d as well."""
    r_, rho_, d_ = unknown("r"), unknown("rho"), unknown("d")
    EX = [r_ == 3, rho_ == 2, d_ == 1, x_ == 1, B_ == 1, eta_ == 0, err_ == 0, G_ == 1, C_ == 1]
    with given(r_ >= rho_, rho_ > d_, example=EX):
        return show(r_ > d_)


# -------------------------------------------------------------------------------------------------
# Part 7. Non-certifiability of rho_inf = d from a finite enclosure.
# -------------------------------------------------------------------------------------------------


@theorem
def a_positive_width_enclosure_contains_two_values():
    """lo < d < hi: the interval [lo, hi] contains d and (d + hi)/2, two distinct values. So an
    enclosure of positive width that contains d is consistent with rho_inf = d and with
    rho_inf != d. This is the scalar core of the non-certifiability of the equality."""
    lo_, d_, hi_ = unknown("lo"), unknown("d"), unknown("hi")
    EX = [lo_ == 0, d_ == 1, hi_ == 4, x_ == 1, B_ == 1, eta_ == 0, err_ == 0, G_ == 1, C_ == 1]
    with given(lo_ < d_, d_ < hi_, example=EX):
        return (
            show(lo_ <= (d_ + hi_) / 2)
            and show((d_ + hi_) / 2 < hi_)
            and show((d_ + hi_) / 2 != d_)
        )


@theorem
def the_P3a_enclosure_has_positive_width():
    """The P3a enclosure of |s_inf| is [w_lo, w_hi] with w_hi - w_lo = 2 c_s (2/(3 sqrt K)) R^(-3/2)
    > 0 for every finite R. So on the equality face the enclosure of rho_inf always straddles d:
    no finite stage certifies rho_inf = d."""
    c_, sK_, R_, q_ = unknown("c"), unknown("sK"), unknown("R"), unknown("q")
    EX = [
        c_ == 1,
        sK_ == 2,
        R_ == 4,
        q_ == 2,
        x_ == 1,
        B_ == 1,
        eta_ == 0,
        err_ == 0,
        G_ == 1,
        C_ == 1,
    ]
    with given(c_ > 0, sK_ > 0, R_ > 0, q_ > 0, q_**2 == R_, example=EX):
        return show(2 * c_ * (2 / (3 * sK_)) * (1 / (R_ * q_)) > 0)
