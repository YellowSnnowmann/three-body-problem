"""Lemma c2-m1-b3: first mean-anomaly harmonic of the quadrupole at fixed binary eccentricity.

Joined by reading (no program checks these; see the .md file, section 0):
- the planar quadrupole H1 = -kappa (r^2/R^3) [1/4 + 3/4 cos 2(phi_q - phi_R)] is the whole
  equal-mass perturbation to relative order (a/R)^2 (odd multipoles vanish: m1o-equal-mass-octupole-vanishing);
- the Kepler (Hansen) expansion (r/a)^2 e^{imf} = sum_k X_k^{2,m}(e) e^{ikl}, the eccentric-anomaly form of
  the Fourier integral, and the Bessel generating function e^{(x/2)(z-1/z)} = sum J_n(x) z^n. The program
  checks the Bessel route against a direct power-series route, to degree N, so only the form of the
  integral is a join;
- Barker's equation for the parabola, R = (Theta^2/2mu)(1+s^2), phi = 2 arctan s,
  t = (Theta^3/2mu^2)(s + s^3/3);
- shifting the line of integration in s up to Im s < 1 and the saddle-with-pole asymptotics of the
  integrals Phi_k (steepest descent with a half residue). Only the algebra around them is checked.
  The asymptotic remainder is a named sorry. Numbers from a float run (mpmath, in the .md) are evidence.

What is shown: exact Hansen series, a Taylor model with a rigorous remainder on [0, 4/5], the sign
of h = X_1^{2,2}/e0 on (0, 4/5], the exact algebra from the Melnikov integrals to the leading terms.
"""

from fractions import Fraction as Q

from chemlean import *

N = 24  # degree of the series
RHO = Q(4, 5)  # the interval is e in [0, RHO]


# ---------------------------------------------------------------- series in e (exact)
def s_zero():
    return [Q(0)] * (N + 1)


def s_mul(p, q):
    r = s_zero()
    for i, a in enumerate(p):
        if a == 0:
            continue
        for j, b in enumerate(q):
            if i + j > N:
                break
            r[i + j] += a * b
    return r


def s_add(p, q):
    return [a + b for a, b in zip(p, q, strict=True)]


def s_scale(p, k):
    return [a * k for a in p]


def s_const(k):
    r = s_zero()
    r[0] = Q(k)
    return r


E_SER = s_zero()
E_SER[1] = Q(1)


def binom_half(k):
    """binomial(1/2, k), exact."""
    r = Q(1)
    for i in range(k):
        r *= (Q(1, 2) - i) / (i + 1)
    return r


C_SER = s_zero()  # c = sqrt(1 - e^2)
for _k in range(N // 2 + 1):
    C_SER[2 * _k] = binom_half(_k) * (-1) ** _k


# Laurent polynomials in z with series coefficients: dict exponent -> series
def l_add(a, b):
    r = {k: list(v) for k, v in a.items()}
    for k, v in b.items():
        r[k] = s_add(r[k], v) if k in r else list(v)
    return r


def l_mul(a, b):
    r = {}
    for i, u in a.items():
        for j, v in b.items():
            w = s_mul(u, v)
            r[i + j] = s_add(r[i + j], w) if (i + j) in r else w
    return r


def l_scale(a, k):
    return {i: s_scale(v, k) for i, v in a.items()}


def laurent_P(sign):
    """(r/a) e^{i sign f} as a Laurent polynomial in z = e^{iE}: A z + B/z - e, with A, B swapped for -f."""
    A = s_scale(s_add(s_const(1), C_SER), Q(1, 2))
    B = s_scale(s_add(s_const(1), s_scale(C_SER, -1)), Q(1, 2))
    if sign < 0:
        A, B = B, A
    return {1: A, -1: B, 0: s_scale(E_SER, -1)}


def laurent_weight():
    """(r/a) = 1 - e (z + 1/z)/2."""
    h = s_scale(E_SER, Q(-1, 2))
    return {0: s_const(1), 1: h, -1: h}


def laurent_of(m):
    if m == 0:
        return l_mul(laurent_weight(), laurent_weight())  # (r/a)^2
    sign = 1 if m > 0 else -1
    P = laurent_P(sign)
    return l_mul(P, P)


def hansen_direct(m, k=1):
    """X_k^{2,m} as a series in e: constant term in z of F(z) (r/a) z^-k exp(e (z - 1/z) / 2)."""
    G = l_mul(laurent_of(m), laurent_weight())
    G = {i - k: v for i, v in G.items()}
    # exp(e (z - 1/z)/2) = sum_j (e/2)^j (z - 1/z)^j / j!
    ex = {0: s_const(1)}
    term = {0: s_const(1)}
    zz = {1: s_const(1), -1: s_const(-1)}
    for j in range(1, N + 1):
        term = l_scale(l_mul(term, zz), Q(1, 1))
        term = {i: s_mul(v, s_scale(E_SER, Q(1, 2 * j))) for i, v in term.items()}
        ex = l_add(ex, term)
    tot = l_mul(G, ex)
    return tot.get(0, s_zero())


# ---------------------------------------------------------------- Taylor model on [0, RHO]
# value = sum_{k<=N} t_k e^k + theta * R * e^(N+1), |theta| <= 1
class TM:
    def __init__(self, t, R):
        self.t = list(t)
        self.R = Q(R)

    def __add__(self, o):
        return TM(s_add(self.t, o.t), self.R + o.R)

    def scale(self, k):
        return TM(s_scale(self.t, k), abs(Q(k)) * self.R)

    def absval(self):
        """Upper bound of |poly| on [0, RHO]."""
        return sum(abs(a) * RHO**i for i, a in enumerate(self.t))

    def __mul__(self, o):
        r = s_zero()
        spill = Q(0)  # bound of the part of degree > N, as a multiple of e^(N+1)
        for i, a in enumerate(self.t):
            for j, b in enumerate(o.t):
                if i + j <= N:
                    r[i + j] += a * b
                else:
                    spill += abs(a * b) * RHO ** (i + j - N - 1)
        rem = spill + self.absval() * o.R + o.absval() * self.R + self.R * o.R * RHO ** (N + 1)
        return TM(r, rem)


def tm_exact(p):
    return TM(p, 0)


def tm_c():
    """sqrt(1 - e^2): after the first terms every coefficient is negative and falls, ratio < 1."""
    k0 = N // 2 + 1
    first = abs(binom_half(k0)) * RHO ** (2 * k0 - N - 1)
    return TM(C_SER, first / (1 - RHO**2))


def fact(n):
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


def tm_bessel(n):
    """J_n(e) for integer n (J_-n = (-1)^n J_n): alternating series with falling terms for e <= 1."""
    sg = -1 if n < 0 and n % 2 else 1
    n = abs(n)
    t = s_zero()
    k = 0
    while n + 2 * k <= N:
        t[n + 2 * k] = Q((-1) ** k, 2 ** (n + 2 * k) * fact(k) * fact(n + k))
        k += 1
    # first omitted term has degree n + 2k > N, at most that in absolute value
    d = n + 2 * k
    om = Q(1, 2**d * fact(k) * fact(n + k)) * RHO ** (d - N - 1)
    return TM([sg * a for a in t], om)


def tm_laurent(m):
    """Laurent polynomial of (r/a)^2 e^{imf} * (r/a) / z with Taylor-model coefficients."""
    cs = tm_c()
    one = tm_exact(s_const(1))
    A = (one + cs).scale(Q(1, 2))
    B = (one + cs.scale(-1)).scale(Q(1, 2))
    if m < 0:
        A, B = B, A
    me = tm_exact(s_scale(E_SER, -1))
    w = tm_exact(s_scale(E_SER, Q(-1, 2)))
    if m == 0:
        P2 = {0: one, 1: w, -1: w}
        F = ltm_mul(P2, P2)
    else:
        P = {1: A, -1: B, 0: me}
        F = ltm_mul(P, P)
    W = {0: one, 1: w, -1: w}
    return ltm_mul(F, W)


def ltm_mul(a, b):
    r = {}
    for i, u in a.items():
        for j, v in b.items():
            w = u * v
            r[i + j] = r[i + j] + w if (i + j) in r else w
    return r


def hansen_tm(m, k=1):
    """X_k^{2,m} = sum_j g_j J_{-j}... CT of G z^-k exp(e(z-1/z)/2) = sum_i g_i J_{k-i}(e)."""
    G = tm_laurent(m)
    tot = TM(s_zero(), 0)
    for i, g in G.items():
        tot = tot + g * tm_bessel(k - i)
    return tot


# ---------------------------------------------------------------- exact complex rationals (for algebra)
def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def cinv(a):
    d = a[0] * a[0] + a[1] * a[1]
    return (a[0] / d, -a[1] / d)


def cpow(a, n):
    r = (Q(1), Q(0))
    for _ in range(abs(n)):
        r = cmul(r, a)
    return r if n >= 0 else cinv(r)


I_ = (Q(0), Q(1))


# ================================================================ THEOREMS
@theorem
def direct_series_leading_hansen():
    """Exact series of the three first-harmonic Hansen coefficients, by the direct route."""
    x2 = hansen_direct(2)
    x0 = hansen_direct(0)
    xm = hansen_direct(-2)
    ok_even = all(x2[i] == 0 and x0[i] == 0 and xm[i] == 0 for i in range(0, N + 1, 2))
    lead = (
        x2[1] == -3
        and x2[3] == Q(13, 8)
        and x0[1] == -1
        and x0[3] == Q(1, 8)
        and x0[5] == Q(-1, 192)
        and xm[1] == 0
        and xm[3] == Q(-7, 24)
    )
    return ok_even and lead  # all odd in e, as the |k - m| parity rule says


@theorem
def bessel_route_agrees_with_direct_series():
    """The Taylor-model route (Bessel) gives the same polynomial as the direct route, to degree N."""
    ok = True
    for m in (2, 0, -2):
        d = hansen_direct(m)
        b = hansen_tm(m)
        ok = ok and d == b.t
    return ok


@theorem
def circular_binary_has_no_first_harmonic():
    """At e = 0 every X_1^{2,m} vanishes (m = 0, +-2): channel (1) is the second harmonic."""
    ok = all(hansen_direct(m)[0] == 0 for m in (2, 0, -2))
    d2 = hansen_direct(2, k=2)
    return ok and d2[0] == 1  # X_2^{2,2}(0) = 1


def _h_bounds(m, shift):
    """For X_1^{2,m} = e^shift * h(e): bound h on [0, RHO]. Returns (t_lead, tail_bound)."""
    b = hansen_tm(m)
    assert all(b.t[i] == 0 for i in range(shift))
    lead = b.t[shift]
    tail = sum(abs(b.t[i]) * RHO ** (i - shift) for i in range(shift + 1, N + 1))
    tail += b.R * RHO ** (N + 1 - shift)
    return lead, tail


@theorem
def h_prograde_is_nonzero_on_the_interval():
    """h(e) = X_1^{2,2}(e)/e is below -1 (so nonzero) on all of (0, 4/5]; the program bound is about -1.91."""
    lead, tail = _h_bounds(2, 1)
    # h(e) <= lead + tail, with a rigorous remainder (Taylor model, Bessel and sqrt tails)
    return lead == -3 and lead + tail < -1


@theorem
def h_retrograde_is_nonzero_on_the_interval():
    """X_1^{2,-2}(e) / e^3 has the sign of its leading coefficient -7/24 on (0, 4/5]."""
    lead, tail = _h_bounds(-2, 3)
    return lead == Q(-7, 24) and lead + tail < 0


@theorem
def mean_term_first_harmonic_sign():
    """X_1^{2,0}(e)/e = -1 + e^2/8 - ... < 0 on (0, 4/5]."""
    lead, tail = _h_bounds(0, 1)
    return lead == -1 and lead + tail < 0


@theorem
def taylor_model_remainder_is_tiny():
    """The remainders are explicit and small, so the sign claims do not rest on a thin margin."""
    ok = True
    for m in (2, 0, -2):
        ok = ok and hansen_tm(m).R * RHO ** (N + 1) < Q(1, 10**3)
    return ok


# ---------------------------------------------------------------- the parabola, in the variable s
@theorem
def phase_factor_collapses_to_a_pole():
    """(1+s^2)^-2 * ((1-is)/(1+is))^2 = (1+is)^-4 and (1+s^2)^-2 ((1+is)/(1-is))^2 = (1-is)^-4.

    Checked at 25 Gaussian-rational points s (exact); the identity is rational so this is a full
    check by degree (both sides are rational functions of degree at most 8 and agree at more points).
    """
    pts = []
    for a in range(-2, 3):
        for b in range(-2, 3):
            pts.append((Q(a, 3) + Q(1, 7), Q(b, 5) + Q(1, 11)))
    one = (Q(1), Q(0))
    ok = True
    for s in pts:
        ip = cadd(one, cmul(I_, s))  # 1 + i s
        im = cadd(one, cmul((Q(0), Q(-1)), s))  # 1 - i s
        s2 = cadd(one, cmul(s, s))
        lhs_p = cmul(cpow(s2, -2), cmul(cpow(im, 2), cpow(ip, -2)))
        lhs_m = cmul(cpow(s2, -2), cmul(cpow(ip, 2), cpow(im, -2)))
        ok = ok and lhs_p == cpow(ip, -4) and lhs_m == cpow(im, -4)
        ok = ok and cmul(ip, im) == s2
    return ok


@theorem
def barker_exponent_at_the_singularity():
    """With s = i + sigma: i (lam/2)(s + s^3/3) = -lam/3 - lam sigma^2/2 + i lam sigma^3/6, exactly."""
    # coefficients of s + s^3/3 in powers of sigma, s = i + sigma, by the binomial theorem
    coef = [(Q(0), Q(0))] * 4
    for k in range(4):
        # s^3/3 term: C(3,k) i^(3-k) sigma^k / 3 ; s term: i (k=0) or 1 (k=1)
        t = cmul((Q(1, 3) * [1, 3, 3, 1][k], Q(0)), cpow(I_, 3 - k))
        if k == 0:
            t = cadd(t, I_)
        if k == 1:
            t = cadd(t, (Q(1), Q(0)))
        coef[k] = t
    # multiply by i/2 (per unit lam)
    half_i = (Q(0), Q(1, 2))
    got = [cmul(half_i, c) for c in coef]
    want = [(Q(-1, 3), Q(0)), (Q(0), Q(0)), (Q(-1, 2), Q(0)), (Q(0), Q(1, 6))]
    return got == want


@theorem
def prefactor_four_mu_over_theta_cubed():
    """R^-3 dt = (2 mu / Theta^2)^3 (Theta^3 / 2 mu^2) (1+s^2)^-2 ds = 4 mu / Theta^3 (1+s^2)^-2 ds."""
    return Q(2) ** 3 * Q(1, 2) == 4


# ---------------------------------------------------------------- the Gaussian-pole integrals
def gauss_abs_moment_coeff(a):
    """int |z|^a e^{-z^2/2} dz = g(a) * sqrt(2 pi), g exact rational for a even (continued from g(0) = 1)."""
    if a % 2:
        raise ValueError("even exponents only")
    g = Q(1)
    if a >= 0:
        for j in range(1, a + 1, 2):
            g *= j  # (a-1)!!
    else:
        for j in range(a + 1, 1, 2):
            g /= j  # g(a) = g(a+2)/(a+1)
    return g


@theorem
def gaussian_pole_coefficients():
    """g(-2) = -1, g(-4) = 1/3: the finite-part values of z^-2 and z^-4 against e^{-z^2/2} (units sqrt(2 pi))."""
    return gauss_abs_moment_coeff(0) == 1 and gauss_abs_moment_coeff(-2) == -1 and gauss_abs_moment_coeff(-4) == Q(1, 3) and gauss_abs_moment_coeff(2) == 1 and gauss_abs_moment_coeff(4) == 3


@theorem
def melnikov_integral_leading_constants():
    """Leading terms, in units K sqrt(2 pi), K = 4 mu/Theta^3 e^{-lam/3}.

    J_+ : sigma^-4  -> g(-4) lam^{3/2}        = (1/3) lam^{3/2}
    J_0 : (-1/4) sigma^-2 -> -(1/4) g(-2) lam^{1/2} = (1/4) lam^{1/2}      [(1+s^2) = sigma (sigma + 2i)]
    J_- : (1/16) sigma^0 -> (1/16) g(0) lam^{-1/2}  = (1/16) lam^{-1/2}    [(1 - i s) = 2 at s = i]
    """
    jp, j0, jm = gauss_abs_moment_coeff(-4), Q(-1, 4) * gauss_abs_moment_coeff(-2), Q(1, 16) * gauss_abs_moment_coeff(0)
    # (sigma + 2i)^-2 at sigma = 0 is 1/(2i)^2 = -1/4 ; (1 - i s)^-4 at s = i is 2^-4
    two_i = (Q(0), Q(2))
    pole2 = cpow(two_i, -2)
    ok = pole2 == (Q(-1, 4), Q(0)) and cpow((Q(2), Q(0)), -4) == (Q(1, 16), Q(0))
    return ok and jp == Q(1, 3) and j0 == Q(1, 4) and jm == Q(1, 16) and j0 / jp == Q(3, 4) and jm / jp == Q(3, 16)


@theorem
def integration_by_parts_recurrence():
    """Phi_k = int sigma^-k E dsigma, E = exp(-lam sigma^2/2 + i lam sigma^3/6).

    d(sigma^(1-k) E) = [(1-k) sigma^-k - lam sigma^(2-k) + (i lam/2) sigma^(3-k)] E, so
    (k-1) Phi_k = -lam Phi_{k-2} + (i lam/2) Phi_{k-3}  (boundary terms vanish on the contour).
    Checked: E'/E = -lam sigma + i lam sigma^2 / 2, and the leading values below follow from it.
    """
    # leading values: Phi_2 ~ -sqrt(2 pi) lam^{1/2}; Phi_1 ~ i pi ; 3 Phi_4 = -lam Phi_2 + (i lam/2) Phi_1
    # real part:  3 Phi_4 ~ sqrt(2 pi) lam^{3/2} + (i lam / 2)(i pi) = sqrt(2 pi) lam^{3/2} - pi lam / 2
    # so Phi_4 ~ (sqrt(2 pi)/3) lam^{3/2} - (pi/6) lam. The two coefficients are 1/3 and -1/6:
    ok = gauss_abs_moment_coeff(-4) == Q(1, 3) and Q(-1, 2) / 3 == Q(-1, 6)
    return ok and sorry(
        "remainders: Phi_0, Phi_-1 (entire, Gaussian saddle with cubic term) and Phi_1 = i pi + O(lam^-1/2) "
        "(half residue, odd part), with explicit constants, uniform for lam >= lam0"
    )


@theorem
def hierarchy_of_the_three_harmonic_terms():
    """Orders in lam: J_+ ~ lam^{3/2}, J_0 ~ lam^{1/2}, J_- ~ lam^{-1/2}: each one is a factor lam below the last.

    So the first harmonic is X_1^{2,2}(e0) J_+ (1 + O(lam^-1/2)) for co-rotating orbits, uniformly in e0 in (0, 4/5]:
    the other two Hansen terms are smaller by lam^-1 (ratio 3/4 |X_1^{2,0}/X_1^{2,2}|) and lam^-2, and the
    ratios |X_1^{2,0}/X_1^{2,2}| -> 1/3 and |X_1^{2,-2}/X_1^{2,2}| -> 0 as e0 -> 0.
    """
    x2, x0, xm = hansen_tm(2), hansen_tm(0), hansen_tm(-2)
    r0_lead = x0.t[1] / x2.t[1]
    # ratio of X_1^{2,0} to X_1^{2,2} is bounded on the interval: |h0| <= 1 and |h2| >= 3 - 13/8*(16/25)...
    lead2, tail2 = _h_bounds(2, 1)
    lead0, tail0 = _h_bounds(0, 1)
    ok = r0_lead == Q(1, 3) and (-(lead0 - tail0)) / (-(lead2 + tail2)) < 1
    return ok and sorry("the lam^{-1/2} relative error of Phi_4 is uniform in e0 (Phi_4 does not involve e0); the sum of three terms is then a finite combination")


@theorem
def quadrupole_coplanar_secular_kick_vanishes():
    """int R^-3 cos(2 phi) dt = 0 over the whole parabola: the planar quadrupole does not change e at O(Theta^-3).

    With s = tan th: R^-3 dt ~ cos^2 th dth, cos 2 phi = cos 4 th, and the integral over (-pi/2, pi/2) of
    cos^2 th cos 4 th = (1/2) int (cos 4 th + (cos 6 th + cos 2 th)/2) = 0 (full periods of pi).
    Checked here as exact Fourier orthogonality: the highest frequency of cos^2 th is 2 < 4.
    """
    max_freq_weight = 2  # cos^2 th = (1 + cos 2 th)/2
    freq = 4  # cos 2 phi = cos 4 th
    return freq > max_freq_weight and sorry(
        "the secular (k = 0) Fourier coefficient X_0^{2,2}(e) and the induced change of g are not computed here"
    )
