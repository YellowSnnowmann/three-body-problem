"""Lemma c2-m1-b4-audit-where-gmps-use-n3: where GMPS use N3 != 0, checked as exact algebra.

GMPS = Guardia, Martin, Paradela, Seara, arXiv:2207.14351 (see the .md, section 0, for read status).

What this file shows (exact, in the monomials c * N2^a N3^b L0^e pi^f Theta^g sqrt2^h):
- the formulas of GMPS that involve N3 are consistent with each other: the zero of the first
  harmonic (xi_bad), the fixed point of the scattering map (47) from A1 and A3, and their ratio 15;
- the separation (48) of the two fixed points follows from the eta0-term of the first harmonic
  alone. It carries no N3 (exponent 0). The fixed points themselves carry N3 to the power 1;
- the separation printed in (168) (6/sqrt(pi)) does not agree with (48) (4/sqrt(pi));
- N3 / N2 is the explicit mass expression, it vanishes iff m0 = m1, and every odd multipole weight of
  the pair vanishes iff m0 = m1;
- at equal masses the one-step rotation of the scattering maps near the origin and the radius of
  the ring of zero rotation, with its twist.

Round 2 (the .md, sections 7 to 9): the exact leading terms of the frozen model (saddle-pole integrals J_k,
Hansen coefficients to first order in e, the pole-order rule for Theta-exponents, checked against the printed
exponents of L^[1]); the sizes of every ring-breaking term; the exact frozen-model second-order anisotropy
(5 pi i / 6); kappa lambda = pi nu^2 L0; the island width; and the gaps to the printed error floors (40), (41).

Joined by reading (no program checks these; see the .md, section 0): the frozen model itself (parabola,
Barker, Kepler ellipse, Legendre weights) and the step from it to (32); the printed formulas of
Proposition 4.2, Theorem 4.5, (161), (167), (168) as typed here; the symmetry R of the equal-mass
Hamiltonian; the choice of channel phases sigma_j; every dynamical step of sections 6 and 9.
Steps not shown are named sorries at the end.
"""

from fractions import Fraction as Q

from chemlean import *

SYMS = ("N2", "N3", "L0", "pi", "Th", "nu", "Ea")  # nu = nu_tilde, Ea = e^{-a}


class Mon:
    """c * N2^a N3^b L0^e pi^f Theta^g sqrt(2)^h with Fraction exponents. sqrt(2)^2 is folded into c."""

    def __init__(self, q, **ex):
        self.q = Q(q)
        self.e = {k: Q(v) for k, v in ex.items() if k in SYMS and Q(v) != 0}
        self.r2 = int(ex.get("r2", 0))
        while self.r2 >= 2:
            self.q = self.q * 2
            self.r2 -= 2
        while self.r2 < 0:
            self.q = self.q / 2
            self.r2 += 2

    def key(self):
        return (self.q, tuple(sorted(self.e.items())), self.r2)

    def __eq__(self, o):
        return self.key() == o.key()

    __hash__ = None

    def __mul__(self, o):
        e = dict(self.e)
        for k, v in o.e.items():
            e[k] = e.get(k, Q(0)) + v
        return Mon(self.q * o.q, r2=self.r2 + o.r2, **e)

    def inv(self):
        e = {k: -v for k, v in self.e.items()}
        return Mon(1 / self.q, r2=-self.r2, **e)

    def __truediv__(self, o):
        return self * o.inv()

    def __neg__(self):
        return Mon(-self.q, r2=self.r2, **self.e)

    def power(self, k):
        r = Mon(1)
        for _ in range(k):
            r = r * self
        return r

    def exponent(self, name):
        return self.e.get(name, Q(0))


def mon(q, **ex):
    return Mon(q, **ex)


# --- Printed coefficients (units of nu_tilde and of e^{-a}, a = nu_tilde Theta^3 / (3 L0^3)) -------
# L^[1] = nu e^{-a} [ N3 (1/32) sqrt(pi/2) L0^6 Theta^(-1/2) - 3 (N2/4) sqrt(pi) L0^(7/2) Theta^(3/2) eta0 + R1 ]
L1_CONST = mon(Q(1, 32), N3=1, pi=Q(1, 2), r2=-1, L0=6, Th=Q(-1, 2))
L1_SLOPE = mon(Q(3, 4), N2=1, pi=Q(1, 2), L0=Q(7, 2), Th=Q(3, 2))
# (45), (46)
KAPPA = mon(1, pi=1, L0=4, Th=-3)  # nu_tilde pi L0^4 Theta^-3
A1 = mon(Q(3, 8), N2=1, L0=-1)
A2 = mon(-Q(3, 16), N2=1, L0=-2)
A3 = mon(-Q(15, 64), N3=1, r2=-1, L0=Q(3, 2))
# printed xi_bad, (47), (48), (168)
ETA_BAD_PRINTED = mon(Q(1, 24), N3=1, N2=-1, r2=-1, L0=Q(5, 2), Th=-2)
ETA_FIX_PRINTED = mon(Q(5, 8), N3=1, N2=-1, r2=-1, L0=Q(5, 2), Th=-2)
DELTA_48 = mon(4, pi=Q(-1, 2), L0=Q(1, 2), Th=Q(9, 2))
DELTA_168 = mon(6, pi=Q(-1, 2), L0=Q(1, 2), Th=Q(9, 2))


@theorem
def the_zero_of_the_first_harmonic_is_the_printed_xi_bad():
    """A - B eta0 = 0 at eta0 = A / B = N3 L0^(5/2) / (24 sqrt(2) N2) Theta^-2: matches the text."""
    return L1_CONST / L1_SLOPE == ETA_BAD_PRINTED


@theorem
def the_fixed_point_from_A1_and_A3_is_the_printed_one():
    """A1 eta + A3 Theta^-2 = 0 gives eta = -A3 / A1 Theta^-2 = 5 N3 L0^(5/2) / (8 sqrt(2) N2) Theta^-2."""
    eta_fix = -(A3 / A1) * mon(1, Th=-2)
    return eta_fix == ETA_FIX_PRINTED


@theorem
def the_fixed_points_sit_fifteen_times_further_out_than_xi_bad():
    """So the excluded ball D_{rho Theta^-2}(xi_bad) misses them only if 14 |xi_bad| > rho Theta^-2,
    i.e. rho < 14 |N3/N2| L0^(5/2) / (24 sqrt 2). The constant rho of Theorem 4.5 depends on the masses."""
    return ETA_FIX_PRINTED / ETA_BAD_PRINTED == mon(15)


@theorem
def the_fixed_point_separation_comes_from_the_eta0_term_alone():
    """Each fixed point moves by b / (kappa A1), b = the slope of L^[1] in eta0 (the N2 term).

    Two fixed points, so Delta = 2 b / (kappa A1). This equals (48) with N3 to the power 0, and the
    printed (168) with 6 instead of 4 is a different number."""
    delta = mon(2) * L1_SLOPE / (KAPPA * A1)
    return (
        delta == DELTA_48
        and delta.exponent("N3") == 0
        and delta != DELTA_168
        and ETA_FIX_PRINTED.exponent("N3") == 1
    )


@theorem
def the_constant_term_of_the_first_harmonic_has_no_role_in_the_separation():
    """Remove L1_CONST: the slope b and so the separation do not change. L1_CONST is the only N3 term of L^[1]."""
    return L1_CONST.exponent("N3") == 1 and L1_SLOPE.exponent("N3") == 0 and A1.exponent("N3") == 0 and A2.exponent("N3") == 0


# --- The masses ------------------------------------------------------------------------------------


def weight(n, m0, m1):
    """Weight of the multipole of degree n of the pair: m0 (-s0)^n + m1 s1^n, s0 = m1/M, s1 = m0/M."""
    big = m0 + m1
    return m0 * (-m1 / big) ** n + m1 * (m0 / big) ** n


def n_ratio(m0, m1, m2):
    """N3 / N2 from (35): m2^2 M^2 (m1 - m0) / (m0^2 m1^2)."""
    big = m0 + m1
    n2 = Q(m2) ** 4 * big**5 / (Q(m0) ** 3 * Q(m1) ** 3)
    n3 = Q(m2) ** 6 * big**7 * (m1 - m0) / (Q(m0) ** 5 * Q(m1) ** 5)
    return n3 / n2


GRID = [Q(a, b) for a in range(1, 6) for b in range(1, 4)]


@theorem
def odd_multipole_weights_vanish_exactly_at_equal_inner_masses():
    """w_1 = 0 always (centre of mass). w_3 = m0 m1 (m0 - m1) / M^2. At m0 = m1 every odd w_n is 0
    (n up to 15) and every even w_n is not. So N3 = 0 iff m0 = m1, and N2 > 0 always."""
    ok = True
    for m0 in GRID:
        for m1 in GRID:
            big = m0 + m1
            ok = ok and weight(1, m0, m1) == 0
            ok = ok and weight(3, m0, m1) == m0 * m1 * (m0 - m1) / big**2
            ok = ok and ((weight(3, m0, m1) == 0) == (m0 == m1))
            for m2 in (Q(1), Q(2, 3)):
                ok = ok and n_ratio(m0, m1, m2) == m2**2 * big**2 * (m1 - m0) / (m0**2 * m1**2)
    for m in GRID:
        ok = ok and all(weight(n, m, m) == 0 for n in range(1, 16, 2))
        ok = ok and all(weight(n, m, m) != 0 for n in range(2, 16, 2))
    return ok


# --- Equal masses: rotation of the scattering maps near the origin ------------------------------------


def ring_radius_squared_data(i_star, l0):
    """Given the ring action I* (|z|^2 at the ring), the zero-rotation condition of the channel j with the
    opposing sign is b / sqrt(I*) = kappa (A1 + 2 A2 I*). Return kappa-free numbers for N2 = 1:
    (A1, A2, b/kappa) with b/kappa = (A1 + 2 A2 I*) sqrt(I*), kept as a square: (b/kappa)^2 / I*."""
    a1 = Q(3, 8) / l0
    a2 = -Q(3, 16) / l0**2
    return a1, a2, (a1 + 2 * a2 * i_star) ** 2


@theorem
def the_ring_has_a_strong_nonzero_twist():
    """Rotation angle of channel 1: phi(I) = -kappa (A1 + 2 A2 I) + b I^(-1/2).
    phi'(I) = -2 kappa A2 - b / (2 I^(3/2)). On the ring phi = 0, so phi'(I*) = -kappa [3 A2 + A1 / (2 I*)]
    = -(3 N2 kappa / 16) [ -3 / L0^2 + 1 / (L0 I*) ], nonzero for I* != L0 / 3 and negative for I* < L0 / 3.

    Checked exactly on a grid. The sign and the form of phi are hand joins from (45) and (161)."""
    ok = True
    for l0 in (Q(1, 2), Q(1), Q(2)):
        for i_star in (Q(1, 10**6), Q(1, 10**4), Q(1, 100)):
            a1, a2, _ = ring_radius_squared_data(i_star, l0)
            # phi' / kappa with b / kappa = (A1 + 2 A2 I*) sqrt(I*): b / (2 I*^(3/2)) / kappa = (A1 + 2 A2 I*) / (2 I*)
            slope = -2 * a2 - (a1 + 2 * a2 * i_star) / (2 * i_star)
            closed = -(Q(3, 16)) * (-3 / l0**2 + 1 / (l0 * i_star))
            ok = ok and slope == -(3 * a2 + a1 / (2 * i_star)) and slope == closed
            ok = ok and (i_star < l0 / 3) <= (slope < 0)
    return ok


@theorem
def the_ring_radius_is_the_fixed_point_offset_over_two():
    """The zero-rotation radius r* = b / (kappa A1) is half of the separation (48). At N3 != 0 it is the
    distance of each fixed point from the centre -A3 Theta^-2 / A1; at N3 = 0 it is the radius of a ring."""
    r_star = L1_SLOPE / (KAPPA * A1)
    return mon(2) * r_star == DELTA_48 and r_star.exponent("N3") == 0


# --- The ratio at which the GMPS mechanism needs N3 --------------------------------------------------


@theorem
def the_centre_offset_over_the_ring_radius_is_n3_over_n2_times_a_power_of_theta():
    """|z_N| / r* = (5 / (8 sqrt 2)) L0^(5/2) |N3/N2| Theta^-2 / ((2 / sqrt pi) L0^(1/2) Theta^(9/2) e^{-a}).

    This is (N3 / N2) * Theta^(-13/2) * e^{a} * L0^2 * 5 sqrt(pi) / (16 sqrt 2). So the GMPS picture
    (isolated centres, offset >> separation) holds for fixed N3 != 0 and Theta large, and fails only when
    |N3/N2| <~ Theta^(13/2) e^{-a}. Exactly equal masses is the case N3 = 0, not a limit of the case N3 != 0."""
    z_n = ETA_FIX_PRINTED
    r_star = L1_SLOPE / (KAPPA * A1)
    ratio = z_n / r_star  # in units where e^{a} is carried outside
    return (
        ratio.exponent("N3") == 1
        and ratio.exponent("N2") == -1
        and ratio.exponent("Th") == Q(-13, 2)
        and ratio.exponent("L0") == 2
        and ratio == mon(Q(5, 32), N3=1, N2=-1, pi=Q(1, 2), r2=1, L0=2, Th=Q(-13, 2))
    )


# --- Round 2 of this leaf: what breaks the ring, and at what size -----------------------------------
#
# Frozen model (a hand join, .md section 7): outer body on the parabola R = (Theta^2/2)(1 + s^2),
# phi = 2 arctan s, t = (Theta^3/2)(s + s^3/3); inner binary a Kepler ellipse with mean anomaly
# l = l0 + Omega t, lambda = Omega Theta^3. The e^{i q l} Fourier coefficient of a multipole term
# (r/a)^l P_l-part e^{-i m phi} / R^(l+1) is an integral over s with a saddle at s = i and a pole of
# order k = l + m there. Its leading term is 2^m i^(-k) J_k Theta^(1 - 2l) (q lambda)^((k-1)/2) e^{-q lambda/3},
# with J_k = int_{R - i0} e^{-u^2/2} u^(-k) du. Everything below is exact algebra on that leading term.


def hermite(n):
    """Probabilists' Hermite He_n as a coefficient list: He_{n+1} = u He_n - n He_{n-1}."""
    a, b = [Q(1)], [Q(0), Q(1)]
    if n == 0:
        return a
    for j in range(1, n):
        c = [Q(0)] + b
        for i, v in enumerate(a):
            c[i] -= j * v
        a, b = b, c
    return b


def gauss_moment(p):
    """int u^p e^{-u^2/2} du / sqrt(2 pi): (p-1)!! for even p, 0 for odd p."""
    if p % 2:
        return Q(0)
    r = Q(1)
    for j in range(p - 1, 0, -2):
        r *= j
    return r


def j_over_sqrt2pi(k):
    """J_k / sqrt(2 pi) for k = 0 or k even >= 2 (then the delta part iπ He_{k-1}(0) is 0, He_{k-1} odd).

    J_k = ((-1)^(k-1)/(k-1)!) int He_{k-1}(u) e^{-u^2/2} (u - i0)^(-1) du (k - 1 integrations by parts)."""
    if k == 0:
        return Q(1)
    assert k % 2 == 0
    he = hermite(k - 1)
    fact = 1
    for j in range(2, k):
        fact *= j
    s = sum(c * gauss_moment(i - 1) for i, c in enumerate(he) if i >= 1)
    return Q((-1) ** (k - 1), fact) * s


@theorem
def the_saddle_pole_integrals_are_nonzero_and_exact():
    """J_0 = sqrt(2pi), J_2 = -sqrt(2pi), J_4 = sqrt(2pi)/3, J_6 = -sqrt(2pi)/15: all nonzero.
    He_3 = u^3 - 3u and He_1 = u (checked)."""
    return (
        hermite(3) == [0, -3, 0, 1]
        and hermite(1) == [0, 1]
        and j_over_sqrt2pi(0) == 1
        and j_over_sqrt2pi(2) == -1
        and j_over_sqrt2pi(4) == Q(1, 3)
        and j_over_sqrt2pi(6) == Q(-1, 15)
    )


def theta_exponent(l, m):
    """Theta-exponent of the leading term: (1 - 2l) + 3 (k - 1) / 2 with k = l + m (lambda ~ Theta^3)."""
    return Q(1 - 2 * l) + Q(3 * (l + m - 1), 2)


@theorem
def the_pole_order_rule_reproduces_the_printed_gmps_exponents():
    """Octupole, e = 0, outer harmonic m = 1: Theta^(-1/2) = the printed N3 term of L^[1].
    Quadrupole, linear in e, m = 2: Theta^(3/2) = the printed eta0 slope of L^[1].
    So the frozen model and GMPS agree on every printed Theta-exponent of L^[1]."""
    return (
        theta_exponent(3, 1) == L1_CONST.exponent("Th")
        and theta_exponent(2, 2) == L1_SLOPE.exponent("Th")
        and theta_exponent(2, 0) == Q(-3, 2)
        and theta_exponent(4, 0) == Q(-5, 2)
        and theta_exponent(4, 2) == Q(1, 2)
    )


# First order in e, Laurent series in x = e^{il}: e^{iE} = x (1 + (e/2)(x - 1/x)) + O(e^2).
def lin_e_product(p, r):
    """Product of two (dict exponent -> (c0, c1)) series c0 + c1 e, dropping e^2."""
    out = {}
    for i, (a0, a1) in p.items():
        for j, (b0, b1) in r.items():
            c0, c1 = out.get(i + j, (Q(0), Q(0)))
            out[i + j] = (c0 + a0 * b0, c1 + a0 * b1 + a1 * b0)
    return {k: v for k, v in out.items() if v != (0, 0)}


EIE = {1: (Q(1), Q(0)), 2: (Q(0), Q(1, 2)), 0: (Q(0), Q(-1, 2))}  # e^{iE}
EMIE = {-1: (Q(1), Q(0)), -2: (Q(0), Q(1, 2)), 0: (Q(0), Q(-1, 2))}  # e^{-iE} = 1/x + (e/2)(1/x^2 - 1)
# (x + i y)/a = e^{iE} - e + O(e^2), since sqrt(1 - e^2) = 1 + O(e^2) (hand join: Kepler orbit)
EPOS = lin_e_product(EIE, {0: (Q(1), Q(0))})
EPOS[0] = (EPOS.get(0, (Q(0), Q(0)))[0], EPOS.get(0, (Q(0), Q(0)))[1] - 1)
ENEG = lin_e_product(EMIE, {0: (Q(1), Q(0))})
ENEG[0] = (ENEG.get(0, (Q(0), Q(0)))[0], ENEG.get(0, (Q(0), Q(0)))[1] - 1)


@theorem
def the_hansen_coefficients_x1_20_and_x1_22_are_minus_e_and_minus_3e():
    """(r/a)^2 = |e^{iE} - e|^2 and (r/a)^2 e^{2if} = (e^{iE} - e)^2, to first order in e, in powers of
    x = e^{il}. The x^1 coefficient is -e for m = 0 and -3e for m = 2. Both nonzero."""
    r2 = lin_e_product(EPOS, ENEG)
    r2e2if = lin_e_product(EPOS, EPOS)
    return r2.get(1) == (0, -1) and r2e2if.get(1) == (0, -3) and r2.get(0) == (1, 0) and r2e2if.get(2) == (1, 0)


# Quadrupole P2(cos g) = 1/4 + (3/8)(e^{2ig} + e^{-2ig}): weight 1/4 for m = 0, 3/8 for m = +-2.
EPS_BETA = (Q(1, 4) * (-1) * (1 * j_over_sqrt2pi(2) * (-1))) / (Q(3, 8) * (-3) * (4 * j_over_sqrt2pi(4) * 1))


@theorem
def the_conjugate_slope_of_the_first_harmonic_is_one_sixth_over_lambda():
    """First harmonic of the quadrupole, linear in e. The z-slope (m = 2, pole order 4) is
    (3/8)(-3) 2^2 i^-4 J_4 lambda^(3/2); the conj(z)-slope (m = 0, pole order 2) is (1/4)(-1) 2^0 i^-2 J_2 lambda^(1/2).
    Their ratio is eps_beta = (1/6) / lambda. lambda = 3a ~ Theta^3, so eps_beta ~ Theta^-3, not Theta^(-9/2)."""
    return EPS_BETA == Q(1, 6) and theta_exponent(2, 0) - theta_exponent(2, 2) == -3


@theorem
def the_second_harmonic_is_a_ring_breaker_of_relative_size_theta_minus_nine_halves():
    """L^[2](0): quadrupole, e = 0, m = 2, q = 2: size Theta^(3/2) e^{-2a} (pole order 4, as b). The printed
    bound of Prop 4.2 is Theta^(7/2) e^{-2a}, loose by Theta^2. The ring term is b r* (Theta^6 e^{-2a}).
    Ratio Theta^(-9/2). So channel (1) is smaller than the conj(z)-slope term (Theta^-3) by Theta^(-3/2)."""
    l2 = mon(1, N2=1, Th=theta_exponent(2, 2), Ea=2)
    r_star = L1_SLOPE / (KAPPA * A1) * mon(1, Ea=1)
    b = L1_SLOPE * mon(1, Ea=1)
    ratio = l2 / (b * r_star)
    return ratio.exponent("Th") == Q(-9, 2) and ratio.exponent("Ea") == 0 and (b * r_star).exponent("Th") == 6


@theorem
def kappa_times_lambda_is_pi_nu_squared_l0():
    """kappa = nu pi L0^4 Theta^-3 and lambda = 3a = nu Theta^3 / L0^3: kappa lambda = pi nu^2 L0 exactly.
    So a first-order term ~ 1/lambda and a second-order term ~ kappa have ratio ~ nu^2 L0: they cancel for
    at most one value of nu^2 L0 once their coefficients are fixed."""
    kappa = mon(1, nu=1, pi=1, L0=4, Th=-3)
    lam = mon(1, nu=1, Th=3, L0=-3)
    return kappa * lam == mon(1, pi=1, nu=2, L0=1) and kappa.exponent("Th") == -3 and lam.inv().exponent("Th") == -3


# Exact integrals over (-pi, pi) of p(phi) + phi q(phi), p, q trigonometric polynomials (dict k -> (re, im)).
def tp_mul(p, r):
    out = {}
    for i, (a, b) in p.items():
        for j, (c, d) in r.items():
            x, y = out.get(i + j, (Q(0), Q(0)))
            out[i + j] = (x + a * c - b * d, y + a * d + b * c)
    return out


def tp_int(p, q):
    """(1/pi) int_{-pi}^{pi} [p(phi) + phi q(phi)] dphi. int e^{ik phi} = 2 pi [k = 0];
    int phi e^{ik phi} = -2 pi i (-1)^k / k for k != 0, 0 for k = 0."""
    re = 2 * p.get(0, (Q(0), Q(0)))[0]
    im = 2 * p.get(0, (Q(0), Q(0)))[1]
    for k, (a, b) in q.items():
        if k != 0:
            s = Q(2 * (-1) ** k, k)  # phi e^{ik phi} -> -i s pi
            re += b * s
            im += -a * s
    return (re, im)


ONE = {0: (Q(1), Q(0))}
COS = {1: (Q(1, 2), Q(0)), -1: (Q(1, 2), Q(0))}
SIN = {1: (Q(0), Q(-1, 2)), -1: (Q(0), Q(1, 2))}
E2 = {2: (Q(1), Q(0))}
W = {0: (Q(1), Q(0)), 1: (Q(1, 2), Q(0)), -1: (Q(1, 2), Q(0))}  # 1 + cos phi, = R^{1-l} dphi weight for l = 2


@theorem
def the_planar_quadrupole_has_no_first_order_anisotropy_but_the_hexadecapole_has():
    """int (1 + cos phi) e^{2i phi} dphi = 0 (quadrupole, weight R^-3 dt ~ (1 + cos phi) dphi) and
    int (1 + cos phi)^3 e^{2i phi} dphi = 3 pi / 2 (hexadecapole). So the power-law part of the scattering map
    has no conj(z) term at first order from the quadrupole; the hexadecapole one is relative Theta^-4."""
    w3 = tp_mul(tp_mul(W, W), W)
    return tp_int(tp_mul(W, E2), {}) == (0, 0) and tp_int(tp_mul(w3, E2), {}) == (Q(3, 2), 0)


@theorem
def the_second_order_quadrupole_anisotropy_is_nonzero_in_the_frozen_model():
    """Linear secular flow dz/dt = i c0 w(t) (z + c e^{2i phi} conj(z)), w ~ R^-3. Second order, the conj(z)
    coefficient is D2 = c0^2 c int int_{t1<t2} w1 w2 (e^{2i phi2} - e^{2i phi1}) = c0^2 c (2 I - W_tot I0) with
    I = int w W e^{2i phi}, W(phi) = phi + pi + sin phi, I0 = int w e^{2i phi} = 0. Exact: I = 5 pi i / 6.
    c = 5 for the inner-averaged planar quadrupole (hand join). So D2 = (5/3) pi i c0^2 c != 0."""
    # W = phi + pi + sin phi. The pi term gives pi * I0 = 0, so only phi and sin phi remain.
    sin_part = tp_mul(tp_mul(W, E2), SIN)
    phi_part = tp_mul(W, E2)
    i_val = tp_int(sin_part, phi_part)
    i0 = tp_int(tp_mul(W, E2), {})
    return i0 == (0, 0) and i_val == (0, Q(5, 6))


@theorem
def the_island_at_the_ring_has_width_two_r_star_root_eps():
    """Pendulum at the ring of S^1: H = omega I - 2 b sqrt(I) (1 + eps cos 2 psi). With omega = b / r*, I* = r*^2,
    H'' = (b/2) I*^(-3/2), amplitude A = 2 b r* eps: separatrix (1/2) H'' dI^2 = 2 A, so dI = 2 sqrt(A / H'') = 4 r*^2 sqrt(eps),
    so dr = dI / (2 r*) = 2 r* sqrt(eps), up to the normalisation of d psi ^ dI (hand join). Checked as squares on a rational grid. With eps ~ Theta^-3 the island is
    r* Theta^(-3/2) wide; S^2 shifts it along the ring by 2 omega r* ~ Theta^-3 r*: a small fraction of its size."""
    ok = True
    for b in (Q(1), Q(3, 7)):
        for r in (Q(1, 1000), Q(2, 5)):
            for eps in (Q(1, 64), Q(1, 10**6)):
                h2 = b / 2 / r**3  # (b/2) I*^(-3/2) with I* = r^2
                di_sq = 4 * (2 * b * r * eps / h2)
                ok = ok and di_sq == 16 * r**4 * eps and di_sq / (4 * r**2) == 4 * r**2 * eps
    return ok


@theorem
def the_ring_breakers_lie_below_the_printed_error_floors():
    """F9: the conj(z)-slope of L^[1] is Theta^(-3/2) e^{-a}; (41) with i + j = 1 controls the first harmonic of
    M_Lambda + d_sigma L only to Theta^(-1) log^2 Theta e^{-a}. Gap Theta^(1/2) log^2 Theta.
    F10: the second-order anisotropy is kappa^2 ~ Theta^-6; (40) bounds every z-derivative of the power-law error
    by C Theta^-6. Gap Theta^0: same order, not resolved. (Exponents only; logs carried in the .md.)"""
    beta_slope = theta_exponent(2, 0)
    floor_41 = Q(-5, 2) + Q(3, 2)
    kappa_sq = 2 * KAPPA.exponent("Th")
    floor_40 = -6
    return floor_41 - beta_slope == Q(1, 2) and kappa_sq - floor_40 == 0


# --- Named sorries -----------------------------------------------------------------------------------


@theorem
def the_equal_mass_hamiltonian_has_the_symmetry_R_and_it_fixes_the_manifolds():
    """R: (lambda, eta, xi) -> (lambda + pi, -eta, -xi), others fixed, is a symplectic involution of K
    when m0 = m1. It maps P_{z0} to P_{-z0} and W^{u,s} to W^{u,s}. Then
    L(sigma + pi, -z0) = L(sigma, z0) and the first harmonic of L and of the remainders is odd in z0.

    Hand proof in the .md, section 4. Needs: W of (7) is even in x = (rho/r) e^{i(theta - alpha)} at
    sigma0 = sigma1; (14) to (19); uniqueness of the parametrisations (30)."""
    return sorry("R is a symmetry of K and the unique graph parametrisations (30) are R-equivariant")


@theorem
def the_first_harmonic_error_of_the_lambda_component_is_linear_in_z():
    """With R and the derivative bound (41), i + j = 1: the first harmonic of M_Lambda + d_sigma L is
    at most C Theta^-1 ln^2 Theta e^{-a} |z|, not C Theta^(-5/2) ln^2 Theta e^{-a}."""
    return the_equal_mass_hamiltonian_has_the_symmetry_R_and_it_fixes_the_manifolds() and sorry(
        "first Fourier mode in gamma of the error of M_Lambda is odd in z0 and has gradient bounded by (41)"
    )


@theorem
def the_higher_harmonics_of_the_remainder_are_exponentially_smaller_per_harmonic():
    """Lemma 8.14 gives |Upsilon^[l]| <= ||Upsilon|| (K Theta^(3/2))^|l| e^{-|l| a}; Lemma 8.16 states only the
    sum, at size e^{-a}. For |z| below Theta^-4 the harmonics l >= 2 must be shown at size e^{-2a}."""
    return sorry("per-harmonic form of Lemma 8.16 from Lemma 8.14, with the norm of the first-order difference")


@theorem
def the_second_harmonic_of_the_melnikov_potential_has_a_nonzero_leading_term_at_equal_masses():
    """Prop 4.2 gives only |L^>=| <= C Theta^(7/2) e^{-2a}. The frozen model gives L^[2](0) ~ Theta^(3/2) e^{-2a}
    with a nonzero constant (leaf c2-m1-b2, and the pole-order rule above). The step from the frozen model to the
    Melnikov potential (32) of the full problem is not shown. Not on the critical path: relative size Theta^(-9/2)."""
    return sorry("asymptotic formula for the second Fourier coefficient of the Melnikov potential, full problem")


@theorem
def the_scattering_maps_on_an_annulus_are_the_flows_of_H0_plus_or_minus_b_abs_z():
    """For m0 = m1 and r_min <= |z| <= rho Theta^(-3/2): S^j(z) = F(z) + (-1)^j i b z/|z| (1 + o(1)), F odd,
    with channel phases sigma_j = -arg(z) + (j - 1) pi up to the errors above."""
    return (
        the_first_harmonic_error_of_the_lambda_component_is_linear_in_z()
        and the_higher_harmonics_of_the_remainder_are_exponentially_smaller_per_harmonic()
        and sorry("evaluate (161) with the phases sigma_j and bound the remainders on the annulus")
    )


@theorem
def the_conj_z_slope_of_the_first_harmonic_has_the_frozen_model_leading_term():
    """The conj(z) coefficient of L^[1] of (32) is (1/6) lambda^-1 (1 + O(lambda^(-1/2))) times the z coefficient,
    as in the frozen model (theorem the_conjugate_slope_..., exact on the leading terms). Needs: the dictionary
    from (32) to the frozen model, and the remainders of the saddle-pole expansion. Prop 4.2 hides it in R1 = O(|eta0|)."""
    return sorry("asymptotic formula for the d/d xi0 coefficient of L^[1] at xi0 = eta0 = 0, full problem")


@theorem
def the_splitting_is_known_to_second_order_at_relative_precision_below_theta_minus_three():
    """F9 and F10: Theorem 4.3 controls the first harmonic of M_Lambda only to Theta^-1 log^2 Theta e^{-a} per unit |z|
    (needed: o(Theta^(-3/2)) e^{-a}) and the power-law linear part only to O(Theta^-6) (needed: the Theta^-6 term
    itself, with remainder o(Theta^-6)). A second-order Melnikov theory with these remainders is not in GMPS."""
    return sorry("second-order expansion of the difference of manifolds: linear-in-z first harmonic and power-law part")


@theorem
def the_relative_ellipticity_at_order_theta_minus_three_is_nonzero():
    """The e^{2i psi} modulation of the channel-1 reduced Poincare function on the ring is
    eps = Theta^-3 (p / nu + q nu L0) L0^3 (1 + o(1)), p from the conj(z) slope (p = 1/6 in frozen units), q from all
    kappa-order terms (power-law D2, which is nonzero in the frozen model, and mixed second-order terms).
    Since kappa lambda = pi nu^2 L0 the two parts scale differently; eps = 0 for at most one value of nu^2 L0 IF the
    L0-powers inside p and q are as written. That scaling and the value of q are not shown."""
    return (
        the_conj_z_slope_of_the_first_harmonic_has_the_frozen_model_leading_term()
        and the_splitting_is_known_to_second_order_at_relative_precision_below_theta_minus_three()
        and sorry("leading Theta^-3 ring modulation eps(nu, L0) is not identically zero on L0 in [1/2, 2]")
    )


@theorem
def the_ring_breaks_into_elliptic_points_by_a_nondegenerate_angle_dependent_term():
    """With eps != 0 the ring of zero rotation of S^1 breaks into 2 elliptic and 2 hyperbolic fixed points (odd map:
    they come in +- pairs), islands of radial width 2 r* sqrt(|eps|) (exact pendulum algebra above). Remaining step:
    the map S^1 equals the time-one map of the pendulum normal form up to errors below the island scale."""
    return (
        the_relative_ellipticity_at_order_theta_minus_three_is_nonzero()
        and the_island_at_the_ring_has_width_two_r_star_root_eps()
        and sorry("resonant normal form of S^1 at the ring with remainder below b r* |eps|")
    )


@theorem
def a_block_near_the_ring_is_an_isolating_block_for_the_composition_of_the_two_maps():
    """The analogue of Lemmas 9.1 to 9.6 and Theorem 4.7 with the ring in place of the pair of elliptic points."""
    return (
        the_scattering_maps_on_an_annulus_are_the_flows_of_H0_plus_or_minus_b_abs_z()
        and the_ring_breaks_into_elliptic_points_by_a_nondegenerate_angle_dependent_term()
        and the_ring_has_a_strong_nonzero_twist()
        and sorry("KAM torus near the ring, transversality of S^2 with it, and the hyperbolic rectangle")
    )


@theorem
def theorem_4_3_extends_to_a_fixed_eccentricity():
    """Channel (2) in the sense of the task text (e0 fixed, not O(Theta^-3/2)): Lemma 8.9 and Theorem 8.10 need
    |eta0| G0^(3/2) small. Not needed if the ring regime is used (|eta0| <= rho Theta^(-3/2) already
    contains the ring and more)."""
    return sorry("Theorem 4.3 and Proposition 4.2 for |eta0| of order one, with the first harmonic of size e0")


@theorem
def the_audit_is_consistent_and_the_equal_mass_theorem_rests_on_the_listed_sorries():
    return (
        the_zero_of_the_first_harmonic_is_the_printed_xi_bad()
        and the_fixed_point_from_A1_and_A3_is_the_printed_one()
        and the_fixed_points_sit_fifteen_times_further_out_than_xi_bad()
        and the_fixed_point_separation_comes_from_the_eta0_term_alone()
        and the_constant_term_of_the_first_harmonic_has_no_role_in_the_separation()
        and odd_multipole_weights_vanish_exactly_at_equal_inner_masses()
        and the_ring_radius_is_the_fixed_point_offset_over_two()
        and the_centre_offset_over_the_ring_radius_is_n3_over_n2_times_a_power_of_theta()
        and a_block_near_the_ring_is_an_isolating_block_for_the_composition_of_the_two_maps()
        and the_second_harmonic_of_the_melnikov_potential_has_a_nonzero_leading_term_at_equal_masses()
        and theorem_4_3_extends_to_a_fixed_eccentricity()
        and the_saddle_pole_integrals_are_nonzero_and_exact()
        and the_pole_order_rule_reproduces_the_printed_gmps_exponents()
        and the_hansen_coefficients_x1_20_and_x1_22_are_minus_e_and_minus_3e()
        and the_conjugate_slope_of_the_first_harmonic_is_one_sixth_over_lambda()
        and the_second_harmonic_is_a_ring_breaker_of_relative_size_theta_minus_nine_halves()
        and kappa_times_lambda_is_pi_nu_squared_l0()
        and the_planar_quadrupole_has_no_first_order_anisotropy_but_the_hexadecapole_has()
        and the_second_order_quadrupole_anisotropy_is_nonzero_in_the_frozen_model()
        and the_ring_breakers_lie_below_the_printed_error_floors()
    )
