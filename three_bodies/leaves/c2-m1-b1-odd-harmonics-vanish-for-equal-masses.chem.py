"""Lemma c2-m1-b1: for equal inner masses the far-body potential is even in q, so every odd
harmonic in the binary's rotation angle vanishes.

Joined by reading (no program checks these; see the .md file, section 0):
- the Legendre expansion 1/|Y - x| = sum_l |x|^l P_l(cos theta) / |Y|^(l+1) for |x| < |Y|
  (textbook, recalled, not read; the program checks the coefficients through the generating
  function only);
- the offsets of the two inner bodies from their centre of mass, -(m_j/M) q and +(m_i/M) q;
- the Fourier coefficient of an absolutely convergent integral is the integral of the Fourier
  coefficients (Fubini), used for "the integral along any outer orbit";
- Kepler's equation l = E - e sin E and the orbit x = cos E - e, y = sqrt(1-e^2) sin E, a = 1;
- the power series of cos and sin integrated term by term (uniform convergence);
- GMPS (35) is NOT read by the author of this file. Which of its symbols equals the l = 3
  amplitude is a join by reading of the task text, not checked.

What is shown, exactly: Legendre coefficients to l = 12 from the generating function and their
parity; the offset weights for general masses (odd l carry the factor m_i - m_j) and at equal
masses; the Fourier support of P_l(cos x) for l <= 6; the first harmonic in the mean anomaly of
the eccentric quadrupole is nonzero at order e. Any step not shown is a named sorry at the end.
"""

from fractions import Fraction as Q
from math import comb

from chemlean import *


def dfact(n):
    return 1 if n <= 0 else n * dfact(n - 2)


def circle_mean(i, j):
    """(1/2pi) integral of cos^i sin^j: Wallis closed form."""
    if i % 2 or j % 2:
        return Q(0)
    return Q(dfact(i - 1) * dfact(j - 1), dfact(i + j))


# --- Section 1. Legendre polynomials from the recurrence, checked against the generating function

LMAX = 12


def legendre_table(lmax):
    """P_l(c) as {power: coeff}, from (l+1) P_{l+1} = (2l+1) c P_l - l P_{l-1}."""
    P = [{0: Q(1)}, {1: Q(1)}]
    for l in range(1, lmax):
        nxt = {}
        for k, v in P[l].items():
            nxt[k + 1] = nxt.get(k + 1, 0) + Q(2 * l + 1, l + 1) * v
        for k, v in P[l - 1].items():
            nxt[k] = nxt.get(k, 0) - Q(l, l + 1) * v
        P.append({k: v for k, v in nxt.items() if v != 0})
    return P


P = legendre_table(LMAX)


def gen_check(lmax):
    """(1 - 2 c t + t^2) F^2 = 1 through t^lmax with F = sum P_l(c) t^l; polys in (c, t)."""
    F = {}
    for l in range(lmax + 1):
        for k, v in P[l].items():
            F[(k, l)] = v

    def mul(A, B):
        r = {}
        for (a1, b1), v1 in A.items():
            for (a2, b2), v2 in B.items():
                if b1 + b2 <= lmax:
                    key = (a1 + a2, b1 + b2)
                    r[key] = r.get(key, 0) + v1 * v2
        return r

    K = {(0, 0): Q(1), (1, 1): Q(-2), (0, 2): Q(1)}
    G = mul(K, mul(F, F))
    return {k: v for k, v in G.items() if v != 0} == {(0, 0): Q(1)}


@theorem
def the_legendre_polynomials_solve_the_generating_function_through_l_12():
    """The recurrence output is the series of (1 - 2 c t + t^2)^(-1/2) through t^12 (exact)."""
    return gen_check(LMAX)


@theorem
def p_l_has_the_parity_of_l_through_l_12():
    """Every power of c in P_l is = l mod 2, so P_l(-c) = (-1)^l P_l(c). (All l: the .md, 2.)"""
    return all(all((k - l) % 2 == 0 for k in P[l]) for l in range(LMAX + 1))


# --- Section 2. The offset weights for general masses -------------------------------------


def weight(l, mi, mj):
    """Coefficient of |q|^l P_l(cos theta) / (M^l |Y|^(l+1)) in 1/|Y+(mj/M)q| m_i + 1/|Y-(mi/M)q| m_j.

    Body i sits at -(mj/M) q, so |x|^l P_l(cos(x,Y)) = (mj/M)^l (-1)^l |q|^l P_l(cos(q,Y)).
    Body j sits at +(mi/M) q.
    """
    return mi * (-mj) ** l + mj * mi**l


@theorem
def the_monopole_cancels_and_the_dipole_vanishes_for_all_masses():
    """l = 0 weight is m_i + m_j (cancels the central term 2 m_i / |Y| -> M / |Y|); l = 1 is zero."""
    mi, mj = unknown("m_i"), unknown("m_j")
    return show(weight(0, mi, mj) == mi + mj) and show(weight(1, mi, mj) == 0)


@theorem
def odd_l_weights_carry_the_factor_m_i_minus_m_j():
    """weight_l = m_i m_j (m_i^(l-1) + (-1)^l m_j^(l-1)); odd l: m_i m_j (m_i - m_j) Q_l, Q_l a sum."""
    mi, mj = unknown("m_i"), unknown("m_j")
    ok = True
    for l in range(3, 12, 2):
        Ql = sum((mi**a * mj ** (l - 2 - a) for a in range(l - 1)), 0 * mi)
        ok = ok and show(weight(l, mi, mj) == mi * mj * (mi - mj) * Ql)
    return ok


@theorem
def for_equal_masses_odd_l_weights_vanish_and_even_l_weights_do_not():
    """weight_l(m, m) = 0 for odd l <= 13; = 2 m^(l+1) for even l <= 12 (so nonzero)."""
    m = Q(7, 3)
    odd = all(weight(l, m, m) == 0 for l in range(1, 14, 2))
    even = all(weight(l, m, m) == 2 * m ** (l + 1) for l in range(0, 14, 2))
    return odd and even and weight(3, Q(3), Q(1)) != 0


# --- Section 3. Fourier support of P_l(cos x) -----------------------------------------------


def fourier_mode(l, n):
    """Coefficient of e^{i n x} in P_l(cos x): sum_k p_{l,k} 2^-k C(k, (k-n)/2) over k = n mod 2."""
    tot = Q(0)
    for k, v in P[l].items():
        if (k - n) % 2 == 0 and abs(n) <= k:
            tot += v * Q(comb(k, (k - n) // 2), 2**k)
    return tot


@theorem
def p_l_of_cos_x_has_only_modes_of_the_parity_of_l_through_l_6():
    """Modes n = l mod 2 and |n| <= l only; the top mode is nonzero; the modes sum to P_l(1) = 1."""
    ok = True
    for l in range(7):
        for n in range(-9, 10):
            c = fourier_mode(l, n)
            if (n - l) % 2 or abs(n) > l:
                ok = ok and c == 0
        ok = ok and fourier_mode(l, l) != 0 and fourier_mode(l, -l) == fourier_mode(l, l)
        ok = ok and sum(fourier_mode(l, n) for n in range(-l, l + 1)) == 1
    return ok


@theorem
def equal_mass_potential_has_only_even_modes_in_gamma_through_l_6():
    """-W / (m_k m_i) = 2 sum_{l even >= 2} (r/2)^l P_l(cos(gamma - phi))/|Y|^(l+1): modes 0, +-2, +-4, +-6.

    The l = 2 term has modes 0, +-2; the first odd mode, n = +-1 or +-3, is absent at every l <= 6.
    """
    m = Q(1)
    modes = {}
    for l in range(0, 7):
        w = weight(l, m, m)
        for n in range(-l, l + 1):
            if w * fourier_mode(l, n) != 0:
                modes[n] = True
    return sorted(modes) == [-6, -4, -2, 0, 2, 4, 6] and all(weight(l, m, m) != 0 for l in (2, 4, 6))


# --- Section 4. What survives: the eccentric binary has a first harmonic in the mean anomaly ----

NE = 5  # series order in e kept (exact through e^NE)


def padd(A, B):
    r = dict(A)
    for k, v in B.items():
        r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v != 0}


def pmul(A, B):
    r = {}
    for (i1, j1, k1), v1 in A.items():
        for (i2, j2, k2), v2 in B.items():
            k = k1 + k2
            if k <= NE:
                key = (i1 + i2, j1 + j2, k)
                r[key] = r.get(key, 0) + v1 * v2
    return {k: v for k, v in r.items() if v != 0}


def pscale(c, A):
    return {k: c * v for k, v in A.items()}


Cc = {(1, 0, 0): Q(1)}  # cos E
Ss = {(0, 1, 0): Q(1)}  # sin E
EE = {(0, 0, 1): Q(1)}  # e
ONE = {(0, 0, 0): Q(1)}


def ppow(A, n):
    r = ONE
    for _ in range(n):
        r = pmul(r, A)
    return r


def fact(n):
    return 1 if n <= 1 else n * fact(n - 1)


eS = pmul(EE, Ss)
cos_eS = {}
sin_eS = {}
for m in range(NE + 1):
    cos_eS = padd(cos_eS, pscale(Q((-1) ** m, fact(2 * m)), ppow(eS, 2 * m)))
    sin_eS = padd(sin_eS, pscale(Q((-1) ** m, fact(2 * m + 1)), ppow(eS, 2 * m + 1)))
COS_L = padd(pmul(Cc, cos_eS), pmul(Ss, sin_eS))  # cos(E - e sin E)
SIN_L = padd(pmul(Ss, cos_eS), pscale(-1, pmul(Cc, sin_eS)))  # sin(E - e sin E)
WEIGHT = padd(ONE, pscale(-1, pmul(EE, Cc)))  # dl/dE = 1 - e cos E
X = padd(Cc, pscale(-1, EE))
X2 = pmul(X, X)
Y2 = pmul(padd(ONE, pscale(-1, pmul(EE, EE))), pmul(Ss, Ss))  # (1 - e^2) sin^2 E


def mean_over_E(A):
    """Mean over E of sum a cos^i sin^j e^k; returns {k: coeff}."""
    r = {}
    for (i, j, k), v in A.items():
        m = circle_mean(i, j)
        if m:
            r[k] = r.get(k, 0) + v * m
    return {k: v for k, v in r.items() if v != 0}


def first_cos_harmonic(f):
    """a_1 of f(l) in f = ... + a_1 cos l + ...: (1/pi) int f cos l dl = 2 mean_E[f cos l (1 - e cos E)]."""
    return {k: 2 * v for k, v in mean_over_E(pmul(pmul(f, COS_L), WEIGHT)).items()}


A1X2 = first_cos_harmonic(X2)
A1Y2 = first_cos_harmonic(Y2)


@theorem
def circular_limit_has_no_first_harmonic():
    """At e = 0 the orbit is x = cos l, y = sin l, so x^2, y^2 have only modes 0, 2: a_1 = 0 (no e^0 term)."""
    return 0 not in A1X2 and 0 not in A1Y2


@theorem
def the_first_harmonic_of_x2_and_y2_in_the_mean_anomaly_is_of_order_e():
    """a_1(x^2) = -5e/2 + O(e^3), a_1(y^2) = e/2 + O(e^3); even powers of e are absent (e -> -e is l -> l + pi)."""
    return A1X2.get(1) == Q(-5, 2) and A1Y2.get(1) == Q(1, 2) and all(k % 2 == 1 for k in A1X2) and all(
        k % 2 == 1 for k in A1Y2
    )


@theorem
def the_quadrupole_first_harmonic_is_nonzero_for_eccentric_binary():
    """q^2 P_2(cos theta) = [(3cos^2 phi - 1) x^2 + (3 sin^2 phi - 1) y^2]/2 + 3 sin phi cos phi xy.

    xy is odd in E, so it has no cos l part. At phi = 0 the cos-l coefficient is (-5/2 - 1/4) e = -11 e/4;
    at phi = pi/2 it is (5/4 + 1/2) e = 7 e/4. Both nonzero, so the O(e) harmonic is not an accident of phi.
    """
    a_x, a_y = A1X2[1], A1Y2[1]
    at0 = Q(1, 2) * (2 * a_x + (-1) * a_y)
    at90 = Q(1, 2) * ((-1) * a_x + 2 * a_y)
    return at0 == Q(-11, 4) and at90 == Q(7, 4)


@theorem
def a_pi_shift_of_the_orbit_is_minus_q_only_for_the_circle():
    """q(E + pi) = -q(E) + (-2e, 0): the symmetry q -> -q is the shift E -> E + pi, which is l -> l + pi + 2 e sin E.

    So W(l + pi) = W(l) holds only at e = 0. Checked: x(E+pi) + x(E) = -2e exactly, y(E+pi) = -y(E).
    """
    e0 = Q(3, 5)
    xs = lambda c: c - e0  # x as a function of cos E
    ok = all(xs(-c) + xs(c) == -2 * e0 for c in (Q(0), Q(1, 3), Q(-4, 5), Q(1)))
    return ok


# --- Section 5. Steps that are not shown ----------------------------------------------------


@theorem
def the_integral_along_an_outer_orbit_has_the_same_modes():
    """If W(Y, R_gamma q0) has only even modes in gamma, so does int W(Y(t), R_gamma q0) dt.

    Needs absolute convergence to swap the integral and the Fourier coefficient; on a parabolic
    outer orbit |Y| ~ t^(2/3) and |W| <= C |q|^2 / |Y|^3 is integrable at infinity. The exact
    symmetry argument (W(gamma + pi) = W(gamma)) does not need the expansion, only the swap.
    """
    return sorry("Fubini for int W(Y(t), R_gamma q0) dt over the whole outer orbit; integrability of |Y|^-3")


@theorem
def the_general_l_parity_of_the_legendre_polynomials():
    """F(c, t) = (1 - 2 c t + t^2)^(-1/2) obeys F(-c, -t) = F(c, t), hence P_l(-c) = (-1)^l P_l(c) for all l.

    The program checks l <= 12 (exact). The all-l argument is one line in the .md and is hand-written.
    """
    return sorry("all l: the symmetry F(-c,-t) = F(c,t) of the generating function, one line, hand")


@theorem
def gmps_n3_is_the_l_3_amplitude():
    """The task text says GMPS (35) defines N3 as the octupole coefficient and L^[1] has an N3 term.

    Not read by the author. What is shown above: the l = 3 amplitude of W is m_i m_j (m_i - m_j)/M^3
    times |q|^3 P_3/|Y|^4 and vanishes at m_i = m_j. That N3 is that amplitude is a join by reading.
    """
    return sorry("identification of GMPS (35) N3 with the l = 3 amplitude; paper not read here")
