"""Scalar checks for lemma h4-k3-twist-exact-shift-and-theta
(see h4-k3-twist-exact-shift-and-theta.md).

The program checks exact algebra and the order count of the chart-shift identity
p^2 (D_B - D) = U + F + rho (B - B_phys), the dipole/quadrupole algebra of Psi, the
circular quadrupole mean, the leading Theta at the section, its sign, the relative
size x = p^4 Theta/D against p^4/d from above and below, the exact twist factor
(1+x)^(3/2), the attained coefficient, the power of q0 - 1 behind the error, and the
eccentric-anomaly (Kepler) regularisation of the outer clock.
It proves no dynamics and no asymptotics; every O(.) is a hand estimate stated in the md.

The multipole sign is (-s)^l in the Legendre expansion of 1/|Y + s q|, so the octupole
coefficient is nu (alpha - beta).  The frozen round-3 leaves chart-split and band-recentering
carry the opposite +s^3 convention; only this leaf is corrected, and no result of this leaf
depends on the sign.

The escalation adds the sharp W-power ledger of the pole question (F4): the eccentric-anomaly
integrand of a relative correction W^k has X-power 1-k in X = 1 - e cos E, so it is bounded in X
iff k <= 1 (an X-pole appears only for k >= 2, and its integral still converges); the d-free cost
threshold is separate, at k >= 0.  A single negative power W^-1 costs the relative error p^4/(C d)
against the exact W^-2, while k >= 0 costs at most C p^4.  It is the exact threshold of the
O(p^4) versus O(p^4/d) dichotomy.  It also separates the two error forms of the task: the value
comparison with Omega_0(t) carries the energy window eta p^2, every j,z-derivative does not.

The exponent of q0 - 1 is settled here, and the previous reading is refuted.  Note 183
section 2 states p^2 Q = 1 + O(p^2) with Q = H^2/K, i.e. q0 = p^2 Q = 1 + O(p^2); the
band relation C = sigma p + p^2 v (v bounded) gives the same, because it pins H = sqrt(K)/p
+ O(p).  The earlier reading H = sqrt(K)/p + O(1), which gives q0 = 1 + O(p), is a valid
upper bound but not sharp, and the claim "not O(p^2)" is false.  Theorem
`q0_minus_one_is_order_p_squared_in_the_band` and its neighbours below prove this.

Joins by reading or by hand, not checked here (each is a named sorry below):
  U-A   Note 185 (1) / note 95 s.1, read: E = -1/(2 I^2) + rho B + U + F in the transformed
        chart, U = -<Psi> + O(p^12 xi^3), F = O(exp(-b0/p^3) xi^3), bounds with derivatives
        after extracting xi^3.  Also note 95 s.1: Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R].
        Note 185 (1) itself is derived from note 52 s.1/3/4, so naming U-A as note 185 (1) is weaker
        than naming note 52's statements; the deeper N185-3/N185-4 leaves read note 52 s.1/3/4.
  CHG   Note 185 s.2, read: the changes of N, zeta, xi between physical and transformed charts are
        O(p^7 xi^4), O(p^7 xi^4), O(p^7 xi^5), with derivatives.  Gives rho(B-B_phys)/p^6 = O(p^3).
  CHART Note 185 s.3 / h62, read: q0 and the frame are analytic in the slow state for |c| <= 1/2,
        q0 = 1 + O(p^2), and p H is bounded.  This is the input that sharpens the q0 exponent.
  N185-3 Note 185 s.3, read: with F omitted the slow variables at fixed psi are smooth in the
        section data (t,z) through xi = 0, with d-free C^8 norms (via CHART, RATES, KIN, FLOW).
        Supplies the C^8 norm of Theta in (t,z), and the exact clock.
  N185-4 Note 185 (4), read: e - e0 = p^4 W^3 g with g smooth and W = W0(1 + O(p^4 W0^2));
        supplies the smooth W in the C^8 norm of Theta.
Hand joins (standard analysis, not machine-checked):
  H-LEG  Legendre expansion of 1/|Y + s q| in r/R (r/R = O(p^2)); coefficients checked below.
  H-MEAN circular mean of q q; the eccentric correction is even in b, so O(p^4); octupole mean O(p^8).
  H-DPRIME  D'(t) = 1 + O(p^2) on the band, so D lies in [c d, C d].
  H-KEP  The Kepler mean <W^-2> = (1-e^2)^(-3/2).  Its two ingredients are checked below:
        the eccentric-anomaly factorisation W = (1-e^2)/(1-e cos E), and the algebraic identity
        (1-e^2)/W^2 = 1/W - e (sin psi / W)'  (so the mean reduces to the classical <1/W>).
        The integration itself is a hand step, stated in the md.
Named sorries (listed by --sorries): U-A, CHG, CHART, N185-3, N185-4.
This file proves no dynamics.  No float is used.
"""

from chemlean import *


# -------------------------------------------------------------- the exact chart shift


@theorem
def the_chart_shift_is_exactly_the_mean_quadrupole_plus_the_outer_change():
    """Exact identity.  p^2 D = -1/(2 I^2) - E (definition of D, note 185 s.1); E = -1/(2 I^2) + rho B + U + F
    (note 185 (1), transformed chart); p^2 D_B = -rho B_phys (definition of D_B).  Then
    p^2 (D_B - D) = U + F + rho (B - B_phys).  k stands for 1/(2 I^2), rB for rho B, rBp for rho B_phys."""
    E, k, rB, rBp, U, F, p2, D, DB = (unknown(v) for v in ("E", "k", "rB", "rBp", "U", "F", "p2", "D", "DB"))
    with given(
        p2 > 0,
        p2 * D == -k - E,
        E == -k + rB + U + F,
        p2 * DB == -rBp,
        example=[p2 == 1, D == 0, DB == 0, E == 0, k == 0, rB == 0, U == 0, F == 0, rBp == 0],
    ):
        return show(p2 * (DB - D) == U + F + (rB - rBp))


@theorem
def the_shift_equals_theta_once_the_outer_change_is_small():
    """With D_B - D = p^4 Theta (definition of Theta) and the outer change rho(B-B_phys) + F = p^6 R_outer,
    the identity of the previous theorem gives p^2 * p^4 Theta = U + p^6 R_outer, i.e. Theta = U/p^6 + R_outer.
    Here R_outer = O(p^3) by CHG (F is exponentially small).  Exact rearrangement, the order is in the md."""
    Theta, p2, U, p6, R, DB, D = (unknown(v) for v in ("Theta", "p2", "U", "p6", "R", "DB", "D"))
    with given(
        p2 > 0,
        p6 == p2**3,
        DB - D == p2**2 * Theta,
        p2 * (DB - D) == U + p6 * R,
        example=[p2 == 1, p6 == 1, U == 0, R == 0, Theta == 0, DB == 0, D == 0],
    ):
        return show(Theta == U / p6 + R)


# -------------------------------------------------------------- the quadrupole/dipole algebra


@theorem
def the_dipole_cancels_and_the_quadrupole_coefficient_is_nu():
    """Psi = lambda [alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R].  With
    1/|Y + s q| = iR - s n iR^2 + s^2 P iR^3 - s^3 O iR^4 + ... (n = N.q, P = r^2 P2, O = r^3 P3, iR = 1/R;
    the sign of the s^l term is (-1)^l) and alpha + beta = 1: the monopole and the dipole cancel, the
    quadrupole coefficient is alpha beta = nu, the octupole coefficient is nu (alpha - beta)."""
    a, b, iR, n, P, O = (unknown(v) for v in ("a", "b", "iR", "n", "P", "O"))
    with given(a + b == 1, example=[a == exact("1/2"), b == exact("1/2"), iR == 1, n == 0, P == 0, O == 0]):
        s1, s2 = b, -a
        sum_ = a * (iR - s1 * n * iR**2 + s1**2 * P * iR**3 - s1**3 * O * iR**4) + b * (
            iR - s2 * n * iR**2 + s2**2 * P * iR**3 - s2**3 * O * iR**4
        )
        return show(sum_ - iR == a * b * P * iR**3 + a * b * (a - b) * O * iR**4)


@theorem
def the_circular_mean_of_the_quadrupole():
    """For q = a (cos L e1 + sin L e2), the mean of (q.N)^2 over L is (a^2/2)(n1^2 + n2^2) (H-MEAN), with
    n1^2 + n2^2 + n3^2 = 1, n3 = k.N.  Then <r^2 P2(q.N/r)> = (3/2) <(q.N)^2> - a^2/2 = (a^2/4)(1 - 3 n3^2)."""
    a2, n1, n2, n3, m = (unknown(v) for v in ("a2", "n1", "n2", "n3", "m"))
    with given(
        n1 * n1 + n2 * n2 + n3 * n3 == 1,
        m == a2 / 2 * (n1 * n1 + n2 * n2),
        example=[n1 == 1, n2 == 0, n3 == 0, a2 == 1, m == exact("1/2")],
    ):
        return show(exact("3/2") * m - a2 / 2 == a2 / 4 * (1 - 3 * n3 * n3))


@theorem
def at_the_section_minus_the_mean_quadrupole_is_gamma_a2_two_minus_three_c2_over_four():
    """At the section x = cos theta = +-1 (theta = 0 or pi), k.N = l x with l^2 = 1 - c^2 (note 183 s.2).
    So <r^2 P2> = (a^2/4)(1 - 3 l^2 x^2) = (a^2/4)(3 c^2 - 2), i.e. <Psi> = -gamma a^2 (2 - 3 c^2)/4 * iR^3, and
    U = -<Psi> = gamma a^2 (2 - 3 c^2)/4 * iR^3."""
    g, a2, l, x, c, iR = (unknown(v) for v in ("g", "a2", "l", "x", "c", "iR"))
    with given(x * x == 1, l * l == 1 - c * c, example=[x == 1, l == 1, c == 0, g == 1, a2 == 1, iR == 1]):
        return show(-g * a2 / 4 * (1 - 3 * (l * x) ** 2) * iR**3 == g * a2 * (2 - 3 * c * c) / 4 * iR**3)


# -------------------------------------------------------------- Theta leading term and sign


@theorem
def theta_leading_term_is_gamma_a2_two_minus_three_c2_w_cubed_over_four_q0_cubed():
    """U = gamma a^2 (2 - 3 c^2)/4 * R^-3 with R^-3 = p^6 xi^3 = p^6 W^3/q0^3 (xi = W/q0).  So
    U = p^6 Theta with 4 q0^3 Theta = gamma a^2 (2 - 3 c^2) W^3.  At c = 0, a^2 = 1, q0 = 1 this is
    Theta = gamma W0^3/2.  With a^2 = 1 + O(p^2), (2 - 3c^2)/2 = 1 + O(p^2), W = W0(1 + O(p^4)), and
    q0 = 1 + O(p^2) (F1: the band pins q0 - 1 = O(p^2); note 183 s.2 states p^2 Q = 1 + O(p^2)), this is
    Theta = (gamma/2)(W0^3/q0^3)(1 + O(p^2)) = (gamma/2) W0^3 (1 + O(p^2)).  The earlier reading
    q0 = 1 + O(p), which gives (gamma/2) W0^3 (1 + O(p)), is a valid but non-sharp upper bound and is
    withdrawn.  The q0 power is checked separately below."""
    g, a2, c, q0, W, Th, p6, U = (unknown(v) for v in ("g", "a2", "c", "q0", "W", "Th", "p6", "U"))
    with given(
        q0 > 0,
        p6 > 0,
        4 * q0**3 * Th == g * a2 * (2 - 3 * c * c) * W**3,
        U == p6 * Th,
        example=[g == 1, a2 == 1, c == 0, q0 == 1, W == 1, Th == exact("1/2"), p6 == 1, U == exact("1/2")],
    ):
        lead = g / 2 * W**3
        return show(U == p6 * g * a2 * (2 - 3 * c * c) * W**3 / (4 * q0**3)) and show(
            Th == lead * a2 * (2 - 3 * c * c) / (2 * q0**3)
        )


@theorem
def theta_leading_coefficient_is_half_gamma_w0_cubed():
    """The clean leading value: at the periapsis section with c = 0, a^2 = 1, q0 = 1, 4 q0^3 Theta = g a^2
    (2 - 3c^2) W^3 gives 4 Theta = 2 g W0^3, i.e. Theta = g W0^3/2 = (gamma/2) W0^3."""
    g, Th, W0 = (unknown(v) for v in ("g", "Th", "W0"))
    with given(4 * Th == 2 * g * W0**3, example=[g == 1, Th == exact("1/2"), W0 == 1]):
        return show(Th == g * W0**3 / 2)


@theorem
def the_theta_is_positive_at_a_periapsis_section():
    """Near periapsis cos(psi) >= 0, 0 <= e <= 1, so W = 1 + e cos psi >= 1 and W^3 >= 1.  With c^2 <= 1/3
    (c = sigma p + O(p^2)), a^2 > 0, gamma > 0, q0 > 0:  4 q0^3 Theta = gamma a^2 (2 - 3c^2) W^3 >= gamma a^2,
    hence Theta > 0.  So Theta is not identically zero and D_B > D at the section."""
    e, cp, W, g, a2, c, q0, Th = (unknown(v) for v in ("e", "cp", "W", "g", "a2", "c", "q0", "Th"))
    with given(
        e >= 0, e <= 1, cp >= 0, cp <= 1, W == 1 + e * cp, g > 0, a2 > 0, q0 > 0, 3 * c * c <= 1,
        4 * q0**3 * Th == g * a2 * (2 - 3 * c * c) * W**3,
        example=[e == 0, cp == 0, W == 1, g == 1, a2 == 1, c == 0, q0 == 1, Th == exact("1/2")],
    ):
        return show(W >= 1) and show(W**3 >= 1) and show(2 - 3 * c * c >= 1) and show(4 * q0**3 * Th >= g * a2) and show(Th > 0)


# -------------------------------------------------------------- x = p^4 Theta/D and p^4/d


@theorem
def the_relative_shift_is_nu_w_cubed_over_one_minus_e0_squared():
    """1 - e0^2 = u2 with u2 rho K = 2 q0 D (note 185 (3), U omitted).  With 4 q0^3 Theta = gamma a^2 (2 - 3c^2) W^3
    and gamma = rho K nu:  x = p^4 Theta/D = p^4 nu a^2 (2 - 3c^2) W^3/(2 q0^2 u2).  At a^2 = 1, c = 0, q0 = 1
    this is x = p^4 nu W0^3/u2, i.e. nu p^4 W0^3/(1 - e0^2).  Kept q0: x = p^4 nu W0^3/(q0^2 (1-e0^2))(1+O(p^2))."""
    g, a2, c, W, q0, Th, rK, nu, u2, D, p4, x = (
        unknown(v) for v in ("g", "a2", "c", "W", "q0", "Th", "rK", "nu", "u2", "D", "p4", "x")
    )
    with given(
        q0 > 0, rK > 0, u2 > 0, D > 0, p4 > 0,
        rK * nu == g,
        u2 * rK == 2 * q0 * D,
        4 * q0**3 * Th == g * a2 * (2 - 3 * c * c) * W**3,
        x * D == p4 * Th,
        example=[g == 1, a2 == 1, c == 0, W == 1, q0 == 1, Th == exact("1/2"), rK == 1, nu == 1, u2 == 1, D == exact("1/2"), p4 == 1, x == 1],
    ):
        return (
            show(2 * q0**2 * u2 * x * rK == p4 * nu * a2 * (2 - 3 * c * c) * W**3 * rK)
            and show(2 * q0**2 * u2 * x == p4 * nu * a2 * (2 - 3 * c * c) * W**3)
            and show(x == p4 * nu * a2 * (2 - 3 * c * c) * W**3 / (2 * q0**2 * u2))
        )


@theorem
def the_relative_shift_is_comparable_to_p4_over_d_above_and_below():
    """Theta in [tlo, thi], D in [dlo, dhi], x = p4 Theta/D, with dlo >= c1 d, dhi <= c2 d (D lies in [c1 d, c2 d]
    on the band by H-DPRIME).  Then  p4 tlo/(c2 d) <= x <= p4 thi/(c1 d).  So with constants
    k1 = tlo/c2, k2 = thi/c1 > 0: k1 p4/d <= x <= k2 p4/d.  These are the bounds 'from below and above'."""
    Th, tlo, thi, D, dlo, dhi, c1, c2, d, p4, x = (
        unknown(v) for v in ("Th", "tlo", "thi", "D", "dlo", "dhi", "c1", "c2", "d", "p4", "x")
    )
    with given(
        d > 0, p4 > 0, c1 > 0, c2 > 0, D > 0,
        tlo > 0, Th >= tlo, Th <= thi,
        D >= dlo, D <= dhi, dlo >= c1 * d, dhi <= c2 * d,
        x * D == p4 * Th,
        example=[Th == 1, tlo == 1, thi == 1, D == 1, dlo == 1, dhi == 1, c1 == 1, c2 == 1, d == 1, p4 == 1, x == 1],
    ):
        lower = show(x >= p4 * tlo / (c2 * d))
        upper = show(x <= p4 * thi / (c1 * d))
        lower2 = show(x >= (tlo / c2) * p4 / d)
        upper2 = show(x <= (thi / c1) * p4 / d)
        return lower and upper and lower2 and upper2


# -------------------------------------------------------------- the exact twist factor


@theorem
def the_ratio_of_the_twists_is_exactly_one_plus_x_to_the_three_halves():
    """P(D) = K I^-3 (rho/(2D))^(3/2), so P(D)/P(D_B) = (D_B/D)^(3/2) = (1 + x)^(3/2) with x = p^4 Theta/D,
    D_B = D + p^4 Theta.  So p^3 omega = P(D_B)(1 + x)^(3/2).  Exact, no approximation."""
    D, DB, x, Th, p4, P, PB = (unknown(v) for v in ("D", "DB", "x", "Th", "p4", "P", "PB"))
    with given(
        D > 0, p4 > 0,
        DB == D + p4 * Th,
        x * D == p4 * Th,
        example=[D == 1, DB == 1, x == 0, Th == 0, p4 == 1, P == 1, PB == 1],
    ):
        return show(DB == D * (1 + x))


@theorem
def the_exact_factor_is_squeezed_by_three_halves_x():
    """x >= 0 and R = (1 + x)^(3/2):  (1 + 3x/2)^2 <= (1 + x)^3 <= (1 + 3x/2 + 3x^2/8)^2.  So
    1 + (3/2)x <= (1 + x)^(3/2) <= 1 + (3/2)x + (3/8)x^2."""
    x = unknown("x")
    with given(x >= 0):
        lo = 1 + exact("3/2") * x
        hi = 1 + exact("3/2") * x + exact("3/8") * x**2
        return show(lo**2 <= (1 + x) ** 3) and show((1 + x) ** 3 <= hi**2)


@theorem
def the_attained_leading_coefficient_is_three_halves_nu_p4_w0_cubed_over_u_squared():
    """x = p^4 nu W0^3/(q0^2 u2)(1 + O(p^2)) (previous theorem), u2 = 1 - e0^2.  So
    (3/2) x = (3/2) nu p^4 W0^3/(q0^2 u2)(1 + O(p^2)); with q0^2 = 1 + O(p^2) (F1) this is
    (3/2) nu p^4 W0^3/(1 - e0^2)(1 + O(p^2)).  At q0 = 1, u2 = 1 - e0^2 the coefficient is
    (3/2) nu p^4 W0^3/(1 - e0^2), positive for every e in (0,1) and every phi, hence attained.
    (Here e0 is the centred eccentricity: u2 = 1 - e0^2.  The physical e differs by e - e0 = O(p^4),
    which changes the leading coefficient by a relative O(x) = O(p^4/d), an O(x^2) correction to
    (3/2)x.)"""
    x, nu, p4, W0, q0, u2, e0sq = (unknown(v) for v in ("x", "nu", "p4", "W0", "q0", "u2", "e0sq"))
    with given(
        q0 > 0, u2 > 0, p4 > 0,
        u2 == 1 - e0sq,
        2 * q0**2 * u2 * x == p4 * nu * W0**3,
        example=[nu == 1, p4 == 1, W0 == 1, q0 == 1, u2 == 1, x == exact("1/2"), e0sq == 0],
    ):
        return show(x == p4 * nu * W0**3 / (2 * q0**2 * u2)) and show(
            exact("3/2") * x == exact("3/2") * nu * p4 * W0**3 / (2 * q0**2 * (1 - e0sq))
        )


# -------------------------------------------------------------- the exponent of q0 - 1 (corrected)


@theorem
def the_c_relation_gives_q0_minus_one_exactly():
    """Note 183 s.2 defines C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H), so rho^2 H^2 + 2 rho C H = |L|^2 - 1.
    With |L|^2 = rho^2 K/p^2 (the definition p = rho sqrt(K)/|L|) and q0 = p^2 H^2/K, divide by K and
    multiply by p^2:  rho^2 q0 + 2 rho C H p^2/K = rho^2 - p^2/K, i.e.  K rho^2 (q0 - 1) = -p^2 (1 + 2 rho C H).
    This is exact; it is the identity that carries the band relation C = O(p) into the exponent of q0 - 1."""
    L2, rho, K, H, C, p, q0 = (unknown(v) for v in ("L2", "rho", "K", "H", "C", "p", "q0"))
    with given(
        rho > 0, K > 0, p > 0,
        L2 * p**2 == rho**2 * K,
        rho**2 * H**2 + 2 * rho * C * H == L2 - 1,
        q0 * K == p**2 * H**2,
        example=[L2 == 1, rho == 1, K == 1, H == 0, C == 0, p == 1, q0 == 0],
    ):
        return show(K * rho**2 * (q0 - 1) == -p**2 * (1 + 2 * rho * C * H))


@theorem
def two_rho_sigma_root_k_is_one():
    """sigma = nu sqrt(K)/(2 gamma) and rho = gamma/(K nu) (notes 95, 183).  With r = sqrt(K),
    2 gamma sigma = nu r, so 2 rho sigma = 2 (gamma/(K nu)) (nu r/(2 gamma)) = r/K and 2 rho sigma r = 1.
    This is the constant 2 rho sigma sqrt(K) that appears in the band value of 2 rho C H."""
    rho, K, gam, nu, sig, r = (unknown(v) for v in ("rho", "K", "gam", "nu", "sig", "r"))
    with given(
        rho > 0, K > 0, gam > 0, nu > 0, r > 0,
        rho * K * nu == gam, 2 * gam * sig == nu * r, r * r == K,
        example=[rho == 1, K == 1, gam == 1, nu == 1, sig == exact("1/2"), r == 1],
    ):
        return show(2 * rho * sig * r == 1)


@theorem
def the_band_makes_two_rho_c_h_equal_one_plus_p_g():
    """C = sigma p + p^2 v (band, note 183 s.2 / note 184 (2)) and p H = r + p w (p H bounded), with
    2 rho sigma r = 1 (previous theorem):  2 rho C H = 2 rho sigma (r + p w) + 2 rho p^2 v H
    = 1 + p (2 rho sigma w + 2 rho p v H).  Pure algebra, no division.  So 1 + 2 rho C H = 2 + p g with
    g = 2 rho sigma w + 2 rho p v H."""
    rho, C, H, p, sig, v, r, w = (unknown(v) for v in ("rho", "C", "H", "p", "sig", "v", "r", "w"))
    with given(
        C == sig * p + p**2 * v,
        p * H == r + p * w,
        2 * rho * sig * r == 1,
        example=[rho == 1, C == exact("1/2"), H == 1, p == 1, sig == exact("1/2"), v == 0, r == 1, w == 0],
    ):
        return show(2 * rho * C * H == 1 + p * (2 * rho * sig * w + 2 * rho * p * v * H))


@theorem
def q0_minus_one_is_order_p_squared_in_the_band():
    """With the exact identity K rho^2 (q0 - 1) = -p^2 (1 + Q), Q = 2 rho C H, and the band value Q = 1 + p g
    with |g| <= G0 (previous theorem):  K rho^2 (q0 - 1) = -2 p^2 - p^3 g, so |K rho^2 (q0-1) + 2 p^2| <= G0 p^3.
    Hence q0 - 1 = -2 p^2/(K rho^2) + O(p^3): q0 = 1 + O(p^2), not merely 1 + O(p)."""
    K, rho, q0, p, Q, g, G0 = (unknown(v) for v in ("K", "rho", "q0", "p", "Q", "g", "G0"))
    with given(
        K > 0, rho > 0, p > 0, G0 > 0,
        K * rho**2 * (q0 - 1) == -p**2 * (1 + Q),
        Q == 1 + p * g,
        g <= G0, g >= -G0,
        example=[K == 1, rho == 1, q0 == -3, p == 1, Q == 3, g == 2, G0 == 2],
    ):
        exact_ = show(K * rho**2 * (q0 - 1) == -2 * p**2 - p**3 * g)
        upper = show(K * rho**2 * (q0 - 1) <= -2 * p**2 + G0 * p**3)
        lower = show(K * rho**2 * (q0 - 1) >= -2 * p**2 - G0 * p**3)
        return exact_ and upper and lower


@theorem
def the_old_h_bound_only_gives_order_p_and_is_not_sharp():
    """The earlier reading took H = sqrt(K)/p + h with h = O(1).  That gives K (q0 - 1) = p (2 r h + p h^2),
    which is only O(p) when h is bounded by a constant: a valid upper bound.  But the band pins
    2 r h = -2 p/(K rho^2) + O(p^2), so h = O(p) and the true order is O(p^2).  Checked: if
    |2 r h + p h^2| <= b p then q0 - 1 is O(p^2)."""
    K, r, h, p, q0, b = (unknown(v) for v in ("K", "r", "h", "p", "q0", "b"))
    with given(
        K > 0, p > 0, b > 0,
        K * (q0 - 1) == p * (2 * r * h + p * h**2),
        2 * r * h + p * h**2 <= b * p,
        2 * r * h + p * h**2 >= -b * p,
        example=[K == 1, r == 1, h == 0, p == 1, q0 == 1, b == 1],
    ):
        return show(q0 - 1 <= b * p**2 / K) and show(q0 - 1 >= -b * p**2 / K)


# -------------------------------------------------------------- the eccentric-anomaly (Kepler) regularisation


@theorem
def the_eccentric_anomaly_factorises_one_over_w():
    """With E the eccentric anomaly and psi the true anomaly of the outer Kepler ellipse, the standard
    relation is cos psi (1 - e cos E) = cos E - e.  Then
    W = 1 + e cos psi = (1 - e cos E + e cos E - e^2)/(1 - e cos E) = (1 - e^2)/(1 - e cos E),
    i.e. 1/W = (1 - e cos E)/(1 - e^2) exactly.  The only degenerate factor is (1 - e^2); the numerator
    is a bounded trigonometric polynomial in E, so 1/W has no pole in the regularised variable."""
    e, cE, cpsi = (unknown(v) for v in ("e", "cosE", "cospsi"))
    with given(
        cpsi * (1 - e * cE) == cE - e,
        example=[e == exact("1/2"), cE == 0, cpsi == -exact("1/2")],
    ):
        return show((1 + e * cpsi) * (1 - e * cE) == 1 - e * e)


@theorem
def the_w_integrand_in_the_eccentric_anomaly_has_only_the_half_power_degeneracy():
    """dpsi/dE = s2/(1 - e cos E) with s2 = sqrt(1-e^2) (Kepler), and W = (1-e^2)/(1 - e cos E) (previous
    theorem).  Then W^-2 (dpsi/dE) = (1 - e cos E) s2/(1-e^2)^2, which with s2 = sqrt(1-e^2) is
    (1 - e cos E)/(1 - e^2)^(3/2): a bounded trigonometric polynomial in E over the scalar (1-e^2)^(3/2),
    so no pole.  Checked without roots as the polynomial identity psi1 (1-e^2)^2 = W^2 (1 - e cos E) s2."""
    e, cE, W, psi1, s2 = (unknown(v) for v in ("e", "cosE", "W", "psi1", "s2"))
    one_minus = 1 - e * e
    with given(
        W * (1 - e * cE) == one_minus,
        psi1 * (1 - e * cE) == s2,
        s2 * s2 == one_minus,
        example=[e == exact("3/5"), cE == 0, W == exact("16/25"), psi1 == exact("4/5"), s2 == exact("4/5")],
    ):
        return show(psi1 * one_minus**2 == W**2 * (1 - e * cE) * s2)


@theorem
def the_exact_circle_identity_for_the_period_mean():
    """The exact algebraic identity behind <W^-2> = (1-e^2)^(-3/2): with W = 1 + e cos psi and y = sin psi,
    (1 - e^2)/W^2 = 1/W - e d/dpsi(y/W), and d/dpsi(y/W) = (cos psi + e)/W^2.  Checked here without a
    derivative as 1/W - e (cos psi + e)/W^2 = (1 - e^2)/W^2.  The mean of the derivative term is zero; the
    classical <1/W> = (1-e^2)^(-1/2) then gives <W^-2> = (1-e^2)^(-3/2).  The integration is a hand step."""
    e, W, cpsi = (unknown(v) for v in ("e", "W", "cospsi"))
    with given(
        W > 0,
        W == 1 + e * cpsi,
        example=[e == exact("1/2"), W == 1, cpsi == 0],
    ):
        return show(1 / W - e * (cpsi + e) / W**2 == (1 - e * e) / W**2)


@theorem
def the_outer_clock_is_exactly_q0_to_the_three_halves_over_root_k_p_cubed_w_squared():
    """dchi/dtime = sqrt(K q0) p^3 xi^2 with xi = W/q0 (note 185 s.3, the outer clock).  So
    dtime/dchi = q0^2/(sqrt(K q0) p^3 W^2).  Squared, to avoid the root: (q0^2/(s p^3 W^2))^2 = q0^3/(K p^6 W^4)
    when s^2 = K q0.  So the time integrand carries W^-2 exactly and nothing worse; every correction multiplies
    a nonnegative power of W (the W^-2 is the outer clock, not a perturbation)."""
    q0, K, p, W, s = (unknown(v) for v in ("q0", "K", "p", "W", "s"))
    with given(
        K > 0, q0 > 0, p > 0, W > 0, s > 0, s * s == K * q0,
        example=[q0 == 1, K == 1, p == 1, W == 1, s == 1],
    ):
        return show((q0**2 / (s * p**3 * W**2)) ** 2 == q0**3 / (K * p**6 * W**4))


# -------------------------------------------------------------- the period prefactor and the frame scale


@theorem
def the_period_prefactor_cancels_the_inner_action_cube():
    """Write Q = (rho/(2D))^(3/2).  P(D) = K I^-3 Q and Omega_0(D) = K Q (the outer Kepler period scalar).
    The return time T = 2 pi I^3 omega carries I^3, while the twist main term P carries I^-3; they cancel:
    I^3 P(D) = K Q = Omega_0(D), so 2 pi I^3 P(D) = 2 pi Omega_0(D) exactly, with no I left.  This is the
    exact step behind 'T = 2 pi I^3 omega against P(D)' in the md."""
    K, Iact, Q, P, O0 = (unknown(v) for v in ("K", "Iact", "Q", "P", "O0"))
    with given(
        K > 0, Iact > 0,
        O0 == K * Q,
        Iact**3 * P == K * Q,
        example=[K == 1, Iact == 1, Q == 1, P == 1, O0 == 1],
    ):
        return show(Iact**3 * P == O0)


@theorem
def the_frame_contribution_is_below_p4_over_d():
    """Frame/apsidal-difference term.  At an apocentric section A_apo <= p^5 / sqrt(d) (so A_apo s <= p^5
    with s = sqrt(d)), at a periapsis section A_per <= p^5 d^(3/2) = p^5 s^3.  On the band s <= 1 and
    p s <= 1.  Then A d <= p^4 for both, i.e. each is at most p^4/d: the frame term lies inside the
    p^4/d shift scale and adds no p^3 or p^4 term of its own."""
    p, s, a_apo, a_per, p4 = (unknown(v) for v in ("p", "s", "a_apo", "a_per", "p4"))
    with given(
        p > 0, s > 0, s <= 1, p * s <= 1,
        a_apo * s <= p**5, a_per <= p**5 * s**3,
        p4 == p**2 * p**2,
        example=[p == exact("1/2"), s == 1, a_apo == exact("1/32"), a_per == exact("1/32"), p4 == exact("1/16")],
    ):
        return show(a_apo * s * s <= p4) and show(a_per * s * s <= p4)


# -------------------------------------------------------------- the sharp W-power ledger (F4)


@theorem
def the_eccentric_anomaly_writes_the_correction_in_X_and_U():
    """Exact Kepler exponent bookkeeping.  Put X = 1 - e cos E > 0 and U = 1 - e^2 > 0, so
    W = U/X and dpsi/dE = sqrt(U)/X, i.e. W = U X^-1 and (dpsi/dE)^2 = U X^-2.  The twist
    integrand of a relative correction W^k is W^(k-2) dpsi = U^(k-3/2) X^(1-k) dE; squared,
    (W^(k-2) dpsi/dE)^2 = U^(2k-3) X^(2-2k).  Checked at k = 2, 1, 0, -1: the X-power in the
    integrand is 1-k, bounded (since X <= 1 + e) iff k <= 1, and an X-pole at X = 1 - e iff
    k >= 2 (its integral still converges, to a factor U^(3/2)).  So a relative correction is
    bounded in X iff its W-power is at most one (k <= 1); the d-free cost threshold is separate,
    at k = 0 (see a_single_minus_one_power_of_w_costs_p4_over_d)."""
    W, q, X, U = (unknown(v) for v in ("W", "q", "X", "U"))
    with given(
        U > 0, W > 0, X > 0, q > 0,
        W * X == U,
        q * q * X * X == U,
        example=[W == 2, U == 1, X == exact("1/2"), q == 2],
    ):
        k2 = show((W**0 * q) ** 2 == U**1 * X ** (-2))
        k1 = show((W ** (-1) * q) ** 2 == U ** (-1))
        k0 = show((W ** (-2) * q) ** 2 == U ** (-3) * X**2)
        km1 = show((W ** (-3) * q) ** 2 == U ** (-5) * X**4)
        return k2 and k1 and k0 and km1


@theorem
def a_single_minus_one_power_of_w_costs_p4_over_d():
    """The relative cost of a W^k correction to the twist integral is
    (int W^(k-2) dpsi)/(int W^-2 dpsi).  At k = 0 it is 1 (the exact W^-2, the main term).  At
    k = -1 it is Q = (1 + e^2/2)/U with U = 1 - e^2, since int (1 - e cos E)^2 dE over the period
    is 2 pi (1 + e^2/2) and int W^-2 dpsi = 2 pi U^(-3/2).  Given U <= C d this is at least
    1/(C d): a single negative power of W turns the relative error from O(p^4) into O(p^4/d).
    Exact threshold: k >= 0 costs at most C p^4; k <= -1 costs at least p^4/(C d)."""
    U, C, d, e2, Q = (unknown(v) for v in ("U", "C", "d", "e2", "Q"))
    with given(
        U > 0, U <= 1, C > 0, d > 0, U <= C * d,
        e2 == 1 - U,
        Q * U == 1 + e2 / 2,
        example=[U == exact("1/2"), C == 1, d == exact("1/2"), e2 == exact("1/2"), Q == exact("5/2")],
    ):
        rel = show(Q >= 1 / U)
        flr = show(Q >= 1 / (C * d))
        return rel and flr


@theorem
def the_value_error_carries_the_energy_window_and_the_derivative_error_does_not():
    """The exact scalar relating P(D(t)) to Omega_0(t) is c(t) = Inf * phi(t) with Inf = 1 + eta p^2
    (independent of t) and phi = (1 + p^2 t/2)^(-3/2).  Then c - 1 = (Inf - 1) + Inf (phi - 1):
    the value keeps the t-free part eta p^2, the t-derivative kills it.  With |phi - 1| <= 12 p^2 d,
    Inf <= 2, |phi_t| <= p^2 and t = d j (0 <= j <= 6): the value error is at most eta p^2 + 24 p^2 d
    (it carries eta), while the j-derivative is d Inf phi_t, bounded by 2 p^2 d (no pure eta).  So
    the C^0 (value) error is O(p^2 (d + eta)) and the C^8 (every j,z-derivative) error is O(p^2 d)."""
    et, p2, d, j, t, Inf, B, Bt, A = (
        unknown(v) for v in ("eta", "p2", "d", "j", "t", "Inf", "B", "Bt", "A")
    )
    with given(
        p2 > 0, p2 <= 1, d > 0, d <= 1, t == d * j, j >= 0, j <= 6, et >= 0,
        Inf == 1 + et * p2, Inf <= 2, A == Inf - 1,
        B <= 12 * p2 * d, B >= -12 * p2 * d,
        Bt <= p2, Bt >= -p2,
        example=[et == 1, p2 == exact("1/4"), d == exact("1/2"), j == 1, t == exact("1/2"), Inf == exact("5/4"), A == exact("1/4"), B == 0, Bt == 0],
    ):
        e_et = show(A == et * p2)
        val = show(A + Inf * B <= et * p2 + 24 * p2 * d)
        val2 = show(A + Inf * B >= -(et * p2 + 24 * p2 * d))
        der = show(d * Inf * Bt <= 2 * p2 * d)
        der2 = show(d * Inf * Bt >= -2 * p2 * d)
        return e_et and val and val2 and der and der2


# -------------------------------------------------------------- the remaining joins


@theorem
def joins_of_the_remaining_steps():
    """Steps not shown here, named so --sorries lists them."""
    return (
        sorry(
            "U-A: note 185 (1) and note 95 s.1, read not rederived: E = -1/(2 I^2) + rho B + U + F with "
            "U = -<Psi> + O(p^12 xi^3), F = O(exp(-b0/p^3) xi^3), derivatives bounded on a smaller fixed domain "
            "after extracting xi^3; Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R], lambda = gamma/nu; "
            "note 185 (1) itself is derived from note 52 s.1/3/4"
        )
        and sorry(
            "CHG: note 185 s.2, read not rederived: the changes of N, zeta, xi between the physical and "
            "transformed charts are O(p^7 xi^4), O(p^7 xi^4), O(p^7 xi^5) with derivatives; hence "
            "rho(B - B_phys)/p^6 = O(p^3) at the section"
        )
        and sorry(
            "CHART: note 185 s.3 / h62, read not rederived: q0 and the frame are analytic in the slow state "
            "for |c| <= 1/2, q0 = 1 + O(p^2), and p H is bounded.  This is what sharpens the q0 exponent "
            "from O(p) to O(p^2) (note 183 s.2 states p^2 Q = 1 + O(p^2) directly)"
        )
        and sorry(
            "N185-3: note 185 s.3, read not rederived: with F omitted the slow variables at fixed "
            "psi are smooth in the section data (t,z) through xi = 0, with d-free C^8 norms.  "
            "In its own leaf it reduces to U-A, CHART, RATES, KIN, FLOW and also carries LOCK "
            "(h22 (L), the C^0 remark on delta) and FRAME-LON; FRAME-LON is an unchecked hand "
            "step with no source, and interface (d) rests on it.  This supplies the C^8 norm of "
            "Theta in (t,z) and the exact outer clock"
        )
        and sorry(
            "N185-4: note 185 (4), read not rederived: e - e0 = p^4 W^3 g with g smooth and "
            "W = W0(1 + O(p^4 W0^2)); in its own leaf it reduces to U-A, CHART, IFT, FLOW.  "
            "This supplies the smooth W in the C^8 norm of Theta, and (with W^3 in the "
            "numerator) no negative power of W in the correction"
        )
    )