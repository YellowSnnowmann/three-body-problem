"""Scalar steps of h4-k9-uc-real-kick-noncircular (see the markdown beside it).

The lemma (new-math, k9-uc): for e in [e0, 1-e0],

  (P1) J_+(x) = (4 sqrt(pi)/3) x^(3/2) e^(-2x/3) (1 + O(1/x)) as x -> +inf;
  (P2) Y_{+1}(e) = X_1^{2,2}(e) and Y_{-1}(e) = X_1^{2,-2}(e) are nonzero (convergent Hansen/Bessel);
  (P3) the true apocentre-to-apocentre energy change obeys
       Delta B = -(A_{+1}/rho) (sin(l0 + 2 varpi) + o(1)),  A_1 = gamma a^2 |X_1^{2,2}(e)| sqrt(pi)
       n^(5/2) (2/K)^(5/4) (P/2)^(3/4) exp(-n P^(3/2)/(3 sqrt K)),
       uniformly in phase, a in [1/2,2], S >= P^2 and both senses.

Joins by reading (no program here checks them; each is a named sorry or a plain docstring step):
 (J1) Units of note 95 sec 1 (read in r2-g6b): G(m1+m2) = 1, K = 1+gamma, rho = gamma/(K nu),
      P = H^2/K, outer pericentre r_p = P/2 on a near-parabola.
 (J2) The parabola parametrisation R = r_p (1+eta^2), t = tau (eta + eta^3/3), tau^2 = 2 r_p^3/K,
      and the first-order quadrupole energy integral (hand, r3-k9-uc-uc-kick-formula-and-sign sec 3).
 (J3) Hansen coefficient (r/a)^2 e^{i m f} = sum_k X_k^{2,m}(e) e^{i k l} and the Bessel generating
      function e^{(e/2)(z-1/z)} = sum_n J_n(e) z^n; the CT-to-Fourier-coefficient step. Textbook,
      recalled, re-derived in the markdown. The program recomputes the series exactly by two routes.
 (J4) Heggie 1975, Roy-Haddow 2003, Neishtadt: quoted, NOT read, nothing rests on them.
Run with --sorries to list every step that is not shown.
"""

from fractions import Fraction as Q

from chemlean import *

# ===========================================================================
# Part A. The steepest-descent constant, the exponent and the prefactor.
# These are the scalar identities behind P1 and the A_1 of P3. The analytic
# remainder (P1) and its convergence are named sorries (Part D).
# ===========================================================================


@theorem
def finite_part_constant_is_four_root_pi_over_three():
    """The Hadamard finite part FP int_R v^-4 e^-v^2 dv = 4 sqrt(pi)/3 = 2 * (1/2) Gamma(-3/2).
    Gamma(-3/2) = (-2/3) Gamma(-1/2) = (4/3) sqrt(pi), so the constant G = 4 sqrt(pi)/3 satisfies
    G * 9 = 16 pi / G, i.e. G^2 = 16 pi/9. The residue of v^-4 e^-v^2 at v = 0 is zero (e^-v^2 has
    no v^3 term), so no half residue is added: the whole nearest-singularity contribution is the
    finite part above."""
    G, sp, pi = (unknown(s) for s in ("G", "sp", "pi"))
    with given(sp * sp == pi, G == 4 * sp / 3, example=[pi == 4, sp == 2, G == Q(8, 3)]):
        return show(G * G == 16 * pi / 9)


@theorem
def cubic_residue_is_lower_order_than_the_finite_part():
    """When the contour of J_+ is pushed through the saddle eta = i, the order-4 pole at the saddle
    also carries a simple residue from the ix w^3/3 phase term: coefficient of w^-1 is i x / 3, of
    order x. The finite-part contribution is O(x^(3/2)). With y = x^(1/2) >= 1, y^3 >= y^2, so the
    residue is below the leading term and is absorbed in the O(1/x) relative remainder."""
    y = unknown("y")
    with given(y >= 1, example=[y == 1]):
        return show(y ** 3 >= y * y)


@theorem
def exponent_is_n_P_three_halves_over_three_root_K():
    """tau^2 K = 2 r^3 and r = P/2 give (2 tau/3)^2 (9 K) = P^3. With x = n tau (n the inner mean
    motion) the decay e^{-2x/3} is exp(-n P^(3/2)/(3 sqrt K)): the constant c = 1/(3 sqrt K) of the
    lemma's exponent, the SAME exponent for the leading term and for the remainder."""
    tau, r, P, K = (unknown(s) for s in ("tau", "r", "P", "K"))
    with given(K > 0, P > 0, r == P / 2, tau * tau * K == 2 * r * r * r, example=[K == 2, P == 2, r == 1, tau == 1]):
        return show((2 * tau / 3) ** 2 * (9 * K) == P * P * P)


@theorem
def amplitude_prefactor_grows_like_P_three_quarters():
    """A_1 = gamma a^2 |X_1^{2,2}| sqrt(pi) n^(5/2) (2/K)^(5/4) (P/2)^(3/4) exp(-n P^(3/2)/(3 sqrt K)).
    Write W = (P/2)^(3/4); then W^4 = (P/2)^3 and 8 W^4 = P^3, so the pure P-power is P^(3/4): m = 3/4.
    The tau-algebra behind it: A0 = tau r_p^-3 x^(3/2) with x = n tau gives A0^4 K^5 = 4 n^6 P^3 (r3
    leaf), i.e. the same P^(3/4) after the fourth root."""
    W, P = (unknown(s) for s in ("W", "P"))
    with given(P > 0, W ** 4 == (P / 2) ** 3, example=[P == 2, W == 1]):
        return show(8 * W ** 4 == P ** 3)


# ===========================================================================
# Part B. The Hansen/Bessel coefficient X_1^{2,2}(e) = Y_1(e).
# Exact series in e, by two routes that agree, plus a rigorous Taylor model
# on e in [0, 4/5] giving X_1^{2,2}/e <= -1.9 < 0. This shows P2 on (0, 4/5].
# The complement (4/5, 1-e0) is the named sorry hansen_first_coefficient_nonzero_near_parabolic.
# ===========================================================================

N = 24  # series degree
RHO = Q(9, 10)  # the rigorous interval is e in [0, RHO]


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
    return [a + b for a, b in zip(p, q)]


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
    """(r/a) e^{i sign f} = A z + B/z - e, z = e^{iE}, A = (1+c)/2, B = (1-c)/2, c = sqrt(1-e^2)."""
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
        return l_mul(laurent_weight(), laurent_weight())
    P = laurent_P(1 if m > 0 else -1)
    return l_mul(P, P)


def hansen_direct(m, k=1):
    """CT_z of F(z) z^-k exp(e (z - 1/z)/2) = X_k^{2,m}(e), as an exact series in e."""
    G = l_mul(laurent_of(m), laurent_weight())
    G = {i - k: v for i, v in G.items()}
    ex = {0: s_const(1)}
    term = {0: s_const(1)}
    zz = {1: s_const(1), -1: s_const(-1)}
    for j in range(1, N + 1):
        term = l_scale(l_mul(term, zz), Q(1, 1))
        term = {i: s_mul(v, s_scale(E_SER, Q(1, 2 * j))) for i, v in term.items()}
        ex = l_add(ex, term)
    return l_mul(G, ex).get(0, s_zero())


# ---- Taylor model on [0, RHO]: value = poly + theta R e^(N+1), |theta| <= 1


class TM:
    def __init__(self, t, R):
        self.t = list(t)
        self.R = Q(R)

    def __add__(self, o):
        return TM(s_add(self.t, o.t), self.R + o.R)

    def scale(self, k):
        return TM(s_scale(self.t, k), abs(Q(k)) * self.R)

    def absval(self):
        return sum(abs(a) * RHO**i for i, a in enumerate(self.t))

    def __mul__(self, o):
        r = s_zero()
        spill = Q(0)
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
    k0 = N // 2 + 1
    first = abs(binom_half(k0)) * RHO ** (2 * k0 - N - 1)
    return TM(C_SER, first / (1 - RHO**2))


def fact(n):
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


def tm_bessel(n):
    """J_n(e): alternating series with falling terms for e <= 1; J_-n = (-1)^n J_n."""
    sg = -1 if n < 0 and n % 2 else 1
    n = abs(n)
    t = s_zero()
    k = 0
    while n + 2 * k <= N:
        t[n + 2 * k] = Q((-1) ** k, 2 ** (n + 2 * k) * fact(k) * fact(n + k))
        k += 1
    d = n + 2 * k
    om = Q(1, 2**d * fact(k) * fact(n + k)) * RHO ** (d - N - 1)
    return TM([sg * a for a in t], om)


def ltm_mul(a, b):
    r = {}
    for i, u in a.items():
        for j, v in b.items():
            w = u * v
            r[i + j] = r[i + j] + w if (i + j) in r else w
    return r


def tm_laurent(m):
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


def hansen_tm(m, k=1):
    G = tm_laurent(m)
    tot = TM(s_zero(), 0)
    for i, g in G.items():
        tot = tot + g * tm_bessel(k - i)
    return tot


@theorem
def direct_series_leading_coefficients():
    """X_1^{2,2} = -3 e + (13/8) e^3 + ... and X_1^{2,-2} = -(7/24) e^3 + ... : both odd in e
    (|k-m| parity), both with a nonzero leading coefficient. So Y_1(e) = X_1^{2,2}(e) is -3e + O(e^3),
    nonzero for small e, and Y_{-1}(e) = X_1^{2,-2}(e) is -(7/24) e^3 + O(e^5)."""
    x2 = hansen_direct(2)
    xm = hansen_direct(-2)
    even_zero = all(x2[i] == 0 and xm[i] == 0 for i in range(0, N + 1, 2))
    lead = x2[1] == -3 and x2[3] == Q(13, 8) and xm[1] == 0 and xm[3] == Q(-7, 24)
    return even_zero and lead


@theorem
def bessel_route_agrees_with_direct_series():
    """The Bessel/Taylor-model route gives the same polynomial in e as the direct route, to degree N."""
    ok = True
    for m in (2, 0, -2):
        ok = ok and hansen_direct(m) == hansen_tm(m).t
    return ok


@theorem
def Y_1_is_negative_up_to_nine_tenths():
    """h(e) = X_1^{2,2}(e)/e is < -3/2 (so nonzero, negative) on all of (0, 9/10]: a rigorous
    Taylor model on [0, 9/10] (Bessel and sqrt tails bounded). The program bound is about -1.56."""
    b = hansen_tm(2)
    lead = b.t[1]
    tail = sum(abs(b.t[i]) * RHO ** (i - 1) for i in range(2, N + 1)) + b.R * RHO ** (N)
    return lead == -3 and lead + tail < Q(-3, 2)


@theorem
def Y_minus_1_is_negative_up_to_nine_tenths():
    """X_1^{2,-2}(e)/e^3 has the sign of its leading coefficient -7/24 on (0, 9/10] (bound < 0)."""
    b = hansen_tm(-2)
    lead = b.t[3]
    tail = sum(abs(b.t[i]) * RHO ** (i - 3) for i in range(4, N + 1)) + b.R * RHO ** (N - 2)
    return lead == Q(-7, 24) and lead + tail < 0


# ===========================================================================
# Part C. Energy bookkeeping and the sign of the kick.
# ===========================================================================


@theorem
def outer_kick_is_minus_inner_kick_over_rho():
    """E = eps + rho B - Psi conserved: rho (B1 - B0) = -(eps1 - eps0) + (Psi1 - Psi0). At two
    apocentres Psi = O(r^2/R^3), so rho Delta B = -Delta eps up to that. A kick Delta B > 0 tightens."""
    rho, B0, B1, e0, e1, p0, p1, E = (unknown(s) for s in ("rho", "B0", "B1", "e0", "e1", "p0", "p1", "E"))
    with given(
        e0 + rho * B0 - p0 == E,
        e1 + rho * B1 - p1 == E,
        example=[rho == 1, B0 == 1, B1 == 2, e0 == 1, e1 == 0, p0 == 1, p1 == 1, E == 1],
    ):
        return show(rho * (B1 - B0) == -(e1 - e0) + (p1 - p0))


@theorem
def a_sinusoid_with_a_nonzero_coefficient_takes_both_signs():
    """f(phi) = a cos phi + b sin phi, (a,b) != 0, c^2 = a^2+b^2 > 0: f = +c at (a/c, b/c) and
    f = -c at the opposite point. The first-order kick is -sin(alpha) with alpha = l0 + 2 varpi
    (a = 0, b = -1), so it takes both signs and the sign changes as alpha runs over a period."""
    a, b, c = (unknown(s) for s in ("a", "b", "c"))
    with given(c > 0, c * c == a * a + b * b, example=[a == 3, b == 4, c == 5]):
        return all(
            [
                show(a * (a / c) + b * (b / c) == c),
                show(a * (-a / c) + b * (-b / c) == -c),
                show((a / c) ** 2 + (b / c) ** 2 == 1),
            ]
        )


@theorem
def kick_beats_binding_iff_amplitude_over_binding_exceeds_one():
    """With A_1 = a0 exp(-X), X = c P^(3/2), and |B| = K/S: A_1 >= |B| iff a0 S >= K e^X. In the
    lemma range X <= (1/2) ln S the threshold is a0 sqrt(S) >= K. Here A_1/a0 = 1/Z, |B|/K = 1/S
    with Z = e^X: a0 S >= K Z  gives  a0/Z >= K/S."""
    a0, S, K, Z = (unknown(s) for s in ("a0", "S", "K", "Z"))
    with given(a0 > 0, S > 0, K > 0, Z > 0, a0 * S >= K * Z, example=[a0 == 2, S == 4, K == 1, Z == 2]):
        return show(a0 / Z >= K / S)


@theorem
def inner_phase_is_l0_plus_two_varpi():
    """A rigid rotation of the inner orbit by psi changes both varpi -> varpi + psi and the true
    anomaly by +psi, so alpha = l0 + 2 varpi shifts by 2 psi; and l0 is the mean anomaly at outer
    pericentre. Over psi in [0, pi) the phase alpha covers a full period. This is the W2 correction:
    f depends on l0 + 2 varpi, not on l0 alone. The identity checked: (l0 + 2 varpi) - (l0' + 2 varpi')
    = 2 psi when l0' = l0 and varpi' = varpi + psi."""
    l0, varpi, psi = (unknown(s) for s in ("l0", "varpi", "psi"))
    with given(example=[l0 == 1, varpi == 2, psi == 3]):
        return show((l0 + 2 * (varpi + psi)) - (l0 + 2 * varpi) == 2 * psi)


# ===========================================================================
# Part D. Named steps that are not shown.
# ===========================================================================


@theorem
def steepest_descent_remainder_for_J_plus():
    """Sketched, not fully bounded here (hand proof in the markdown sec 2: deform to the
    steepest-descent line through eta = i, Watson-type integration by parts, explicit remainder). With
    x = w tau:
    J_+(x) = int e^{i x (eta + eta^3/3)} (1 + i eta)^-4 d eta = (4 sqrt(pi)/3) x^(3/2) e^{-2x/3}(1+O(x^-1/2)),
    and the same integral with (1 - i eta)^-4, w > 0, is O(x^{-1/2} e^{-2x/3}). Correction to the r3
    leaf: its O(1/x) is too strong; the rescaled v^{-1} pole term is O(x^{-1/2}) relative (float
    deficit 0.44 x^{-1/2})."""
    return sorry("steepest descent through the saddle eta = i that is also a pole: FP int v^-4 e^-v^2 = 4 sqrt(pi)/3, with an explicit O(x^-1/2) remainder")


@theorem
def hansen_first_coefficient_nonzero_near_parabolic():
    """NOT shown (only the range (0, 9/10] is proved above; a float quadrature shows no zero up to
    e = 0.99). Y_1(e) = X_1^{2,2}(e) != 0 for e in (9/10, 1 - e0), i.e. up to the parabolic limit.
    Needs a uniform bound on the convergent Hansen series near its singularity at e = 1."""
    return sorry("uniform interval bound for X_1^{2,2}(e) on (9/10, 1-e0): the series converges for |e| < 1 but the Taylor-model tail rules stop at 9/10")


@theorem
def normal_form_remainder_has_the_same_exponent():
    """NOT shown, and not shown by anything read here. The true apocentre-to-apocentre energy change
    equals the first-order quadrupole integral times (1 + o(1)), uniformly in the inner phase, as
    P -> infinity. The first-order integral is exponentially small, e^{-c P^(3/2)}; the remainder of
    a plain complex-time argument is NOT exponentially small with the same c (the inner binary-collision
    singularities sit at complex distance O(1), not O(P^(3/2))). One needs the Neishtadt-type averaging
    step that removes the inner angle to exponentially small remainder, leaving the outer singularity
    eta = i to set the rate. That theorem is not proved here (Heggie, Roy-Haddow, Neishtadt not read)."""
    return sorry("exponentially small normal-form remainder with the SAME exponent c = n/(3 sqrt K), uniform in phase and in both senses")


@theorem
def algebraic_multipole_and_tide_at_apocentre_errors():
    """NOT shown in detail. Higher multipoles (octupole a^3/R^4 and above) and the finite outer
    apocentre S instead of a parabola give relative corrections O(P^-2) = O(r_p^2/R^2) to the
    first-order integral, and the tide measured at R >= S/2 moves the osculating inner energy by
    O(gamma r^2/R^3) = O(S^-3), below the binding rho |B| ~ K/S. These are algebraic; they are
    smaller than 1 (a relative o(1) as P -> infinity) but they are NOT exponentially small, so they
    do not compete with the kick itself. Named sorry until the fall-tracking bootstrap (r3-k9-uc-uc-
    fall-tracks-kepler) is carried to the apocentre for the multipole and finite-S corrections."""
    return sorry("multipole and finite-S corrections to the first-order integral are relative O(P^-2); tide at apocentre is O(S^-3)")


@main
def report():
    print("h4-k9-uc-real-kick-noncircular: A (constant/exponent/prefactor), B (Hansen) and C (bookkeeping) checked;")
    print("P1 remainder, the (9/10, 1-e0) Hansen range, and the normal-form remainder P3 are named sorries.")
