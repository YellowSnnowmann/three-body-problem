"""Leaf b4-m1-margin-c4-corrected-planar-reduction: the corrected planar excursion/return map on the
4D section, the compact-phase jump and A6, the dressed-margin coboundary and residual, sublemma 1
(the AV third moment, octupole S^-5/2), and the outer-leg remainder. Serves node M1 of LEAF_B.md
outside H (planar and equal-inner-mass). Residual ids m1-margin-r31, r32, r33. Kind: new-math /
integration.

Run:
    uv run chemlean three_bodies/leaves/b4-m1-margin-c4-corrected-planar-reduction.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-c4-corrected-planar-reduction.chem.py

WHAT IS CHECKED HERE (chemlean, exact arithmetic):
  T-exp   the exponent identity of the corrected excursion map: T * eps * delta^N = eps delta^(N-1)
          = S^(-3(N+1)/2); checked at N = 0, 1, 2 and generally;
  T-dim   the section dimension count 8 - 2 - 1 - 1 = 4 (the full 4D section, not a 2D annulus);
  T-flowint  A6 (L~ = L + s kept by the return map F) makes L~ a constant of the orbit: L_n - L_0
          = -(s_n - s_0) and |L_n - L_0| <= 2 c1 S^-3. Checked on an exact chain (this is the
          obstruction sharpened: A6 is a conservation law, not bookkeeping). The flow-extension of
          L~ (that it is a first integral of the continuous flow) is the hand join J-NOINT, NOT
          machine-checked; the program checks only the telescope and the pinning arithmetic;
  T-birk  conditional on the OPEN A6: A6 forces the Birkhoff sums of the per-trip action change
          D_n = L(F x_n) - L(x_n) to be bounded: |sum_{n<N} D_n| = |s_N - s_0| <= 2 c1 S^-3,
          uniformly in N, strictly stronger than the pointwise |D_n| = O(S^-3);
  T-cesaro  conditional on the OPEN A6: the Cesaro mean of D_n is O(S^-3 / N) -> 0: A6 forces a
          hidden cancellation of the per-trip action change;
  T-A6n   conditional on the OPEN A6: |kappa| <= |Delta_F L| + |rho| <= 2 c1 S^-3 + Cp S^-3
          = (2 c1 + Cp) S^-3;
  T-A6c   the cohomological rearrangement L~ = L + s kept by F <=> s(Fx) - s(x) = -(L(Fx) - L(x));
  T-cob   the first-order drift is the coboundary g_E - g_L: Delta L = (m_red/n)(g_E - g_L) and
          dI/dL = n/m_red give Delta I = g_E - g_L (md section 4);
  T-dIdL  dI/dL = n/m_red (H_K = m_red I, n = dH_K/dL);
  T-res   N legs each with residual <= C S^-9/2 give a sum linear in N (diverges);
  T-src9  the S^-9/2 residual has a boundary source eps delta and a genuine secular source eps^2 T,
          both equal to S^-9/2. This body checks ONLY the exponent identity. The boundary half is
          hand-argued to be a coboundary and the secular half is NOT shown to be one: whether it
          telescopes is OPEN (hand join J-SEC9), so the boundary-difference strengthening is not
          established;
  T-asym  the order-N normal form has remainder eps delta^N -> 0 but never terminates, so the
          normal form is asymptotic, not convergent: no exact integral is produced by it;
  T-leg4  the Legendre weight of the tide: k = 2 -> 1, k = 3 -> beta - alpha (zero iff m_i = m_j);
  T-quad  the quadrupole mean torque (15/2) a^2 e^2 cos th sin th, exact on the grid;
  T-oct   the octupole mean torque (15/16) e (35 e^2 sin^2 th - 27 e^2 - 1) sin th, exact on the grid;
  T-rad4  integral R^-4 dt = (2 sqrt 2/(5 sqrt gamma)) S^-5/2 (coefficient checked by its square);
  T-mom3  the mean of q^(tensor 3): the y-odd components vanish; <x^3> and <x y^2> are nonzero;
  T-octexp the octupole weight R^-4 gives S^-5/2 against the quadrupole R^-3 at S^-3/2;
  T-rem   the outer-leg remainder 12 M0 alpha beta r^2/(theta R)^4 has impulse O(S^-5/2) and a
          pair effect O(S^-7/2), below the S^-3 first-order drift.

WHAT IS NOT PROVED HERE (named `sorry`; the .md states each and cites the leaf):
  S-JOC   the Lie-series order count with Cauchy estimates, constants independent of S (J-OC);
  S-JMey  Meyer-Marsden reduction by SO(2) (J-Mey);
  S-JPoi  the Poincare section preserves the induced form (J-Poi);
  S-JSEC  the section transport between the true and normal-form sections (J-SEC);
  S-JREV  the normal form commutes with the reversing symmetry (J-REV);
  S-JE    the dressed-margin identity u_N - u_0 = (g_N - g_0) + sum kappa_n + sum r_n (J-E);
  S-A6    the exact second integral A6 itself: OPEN, not refuted;
  S-hoavg the order-2 dressing makes the S^-9/2 residual a boundary difference: OPEN;
  S-AV3   sublemma 1: the AV corrector for q^(tensor 3) with D_u G bounded on the box: OPEN;
  S-C     the compact-phase map C (node S2);
  S-LEG   the leg residual bound |Ibar(E) - Ibar(L)| <= C S^-9/2 (J-LEG);
  S-remexp the precise exponent of the leg-remainder effect on the pair (hand join; §6: the crude
          S^-7/2 is not subleading to the S^-9/2 residual, so §4's true-motion bound is open);
  S-PB    Poincare-Bruns (no new analytic integral of the full flow), quoted, not read.

JOINS MADE BY READING (see the .md): J-OC, J-Mey, J-Poi, J-SEC, J-REV, J-E, J-AV, J-LEG, J-NOINT.
HAND JOINS NOT MACHINE-CHECKED: J-SEC9 (secular residual telescopes? OPEN), S-remexp, the split
in T-src9, and the flow-extension in T-flowint (J-NOINT). No float is used in any claim.
"""

from fractions import Fraction

from chemlean import *

# eps = S^-3 (tide size), delta = S^-3/2 (adiabatic ratio), T = S^3/2 (leg time).
eps = Fraction(-3)
delta = Fraction(-3, 2)
LEGT = Fraction(3, 2)


# =============================================================================================
# T-exp. The exponent identity of the corrected excursion map.
# =============================================================================================
@theorem
def T_excursion_map_error_exponent():
    """The N-th order normal-form remainder acts on a slow variable as T * eps * delta^N with
    T = C/delta, so the exponent is -3 - 3N/2 + 3/2 = -3(N+1)/2. Checked at N = 0, 1, 2 and generally."""

    def exponent(N):
        return eps + delta * N + Fraction(3, 2)  # eps * delta^N * delta^-1

    at = {0: Fraction(-3, 2), 1: Fraction(-3), 2: Fraction(-9, 2)}
    return all(exponent(N) == -Fraction(3, 2) * (N + 1) for N in range(8)) and all(
        exponent(N) == at[N] for N in at
    )


# =============================================================================================
# T-dim. The section is 4-dimensional, not a 2D annulus.
# =============================================================================================
@theorem
def T_section_is_four_dimensional():
    """Planar phase space 8; fix J (2: J and the rotation/frame), fix E (1), cut R = S (1).
    8 - 2 - 1 - 1 = 4. The section Sigma_S is 4-dimensional with coordinates (L, l, G, g')."""
    return 8 - 2 - 1 - 1 == 4


# =============================================================================================
# T-flowint. A6 makes L~ a flow integral (hand deduction mod J-NOINT).
# =============================================================================================
@theorem
def T_A6_is_a_flow_integral():
    """A6 keeps L~ = L + s under the return map F, so L~ is constant along the orbit x_n = F^n x.
    Hence L_n - L_0 = -(s_n - s_0): the pair action is pinned to within 2 sup|s| = 2 c1 S^-3. The
    further step that the flow-extension of L~ (its value at the section crossing of a flow point)
    is a first integral of the continuous flow is a HAND deduction depending on J-NOINT (pi and the
    first-return time continuous); it is not checked here. This body checks only the telescope and
    the pinning on an exact chain with c1 S^-3 = 1/100 and |L_n - L_0| <= 1/100."""
    C = Fraction(5)  # the common level of L~
    draws = [
        Fraction(0),
        Fraction(1, 100),
        Fraction(-8, 1000),
        Fraction(5, 1000),
        Fraction(-1, 200),
    ]
    Ls = [C + d for d in draws]  # L_n = the pair action at the n-th return
    ss = [C - L for L in Ls]  # s_n = C - L_n, the dressing; L~_n = L_n + s_n = C for all n
    within = all(-Fraction(1, 100) <= s <= Fraction(1, 100) for s in ss)
    kept = all(
        Ls[n] + ss[n] == Ls[0] + ss[0] for n in range(len(Ls))
    )  # L~ constant along the orbit
    tel = all((Ls[n] - Ls[0]) == -(ss[n] - ss[0]) for n in range(len(Ls)))
    pinned = all(-Fraction(2, 100) <= Ls[n] - Ls[0] <= Fraction(2, 100) for n in range(len(Ls)))
    return within and kept and tel and pinned


# =============================================================================================
# T-birk, T-cesaro. A6 forces bounded Birkhoff sums and vanishing Cesaro mean.
# =============================================================================================
@theorem
def T_A6_bounded_birkhoff_sums():
    """Conditional on the OPEN A6. D_n = L(F x_n) - L(x_n). Then sum_{n<N} D_n = L_N - L_0
    = -(s_N - s_0), so |sum_{n<N} D_n| <= 2 c1 S^-3 for every N (A6 gives sup|s| <= c1 S^-3).
    Pointwise |D_n| = O(S^-3) alone would only give O(N S^-3); A6 gives the uniform bound. Checked
    for many N exactly."""
    C = Fraction(5)
    draws = [Fraction(0)] + [
        Fraction((-1) ** k * (k + 1), 2000) for k in range(1, 13)
    ]  # |draw| <= 13/2000
    Ls = [C + d for d in draws]
    ss = [C - L for L in Ls]
    c1S3 = Fraction(1, 100)
    ok_within = all(-c1S3 <= s <= c1S3 for s in ss)

    def partial(N):
        return sum(Ls[n + 1] - Ls[n] for n in range(N))

    ok_birk = all(partial(N) == -(ss[N] - ss[0]) for N in range(len(Ls))) and all(
        -(2 * c1S3) <= partial(N) <= 2 * c1S3 for N in range(len(Ls))
    )
    return ok_within and ok_birk


@theorem
def T_A6_cesaro_mean_vanishes():
    """Conditional on the OPEN A6. |(1/N) sum_{n<N} D_n| <= 2 c1 S^-3 / N -> 0: A6 forces the
    Cesaro mean of the per-trip action change to vanish, a hidden cancellation at the strong-tide
    compact passage. Checked: the bound strictly decreases and is below 2 c1 S^-3 for every N >= 1."""
    bound = [Fraction(2, 100) / N for N in range(1, 40)]
    return all(bound[i] > bound[i + 1] for i in range(len(bound) - 1)) and all(
        b <= Fraction(2, 100) for b in bound
    )


# =============================================================================================
# T-A6n. A6 necessity arithmetic.
# =============================================================================================
@theorem
def T_A6_necessity():
    """Conditional on the OPEN A6. Under A6, |Delta_F L| <= 2 c1 S^-3 (A6 keeps L~ = L + s,
    |s| <= c1 S^-3) and |rho| = |L(P x) - L(x)| <= Cp S^-3 (excursion drift, Theorem M). Splitting
    Delta_F L = kappa_n + rho_n gives |kappa_n| <= 2 c1 S^-3 + Cp S^-3 = (2 c1 + Cp) S^-3. Written
    multiplied through by the positive S^3 (no negative power of the unknown)."""
    c1, Cp, S = unknown("c1"), unknown("Cp"), unknown("S")
    DF, kappa, rho = unknown("DF"), unknown("kappa"), unknown("rho")
    with given(
        S > 0,
        c1 > 0,
        Cp > 0,
        kappa + rho == DF,
        2 * c1 >= DF * S**3,
        -2 * c1 <= DF * S**3,
        rho * S**3 >= -Cp,
        rho * S**3 <= Cp,
        example=[S == 8, c1 == 1, Cp == 1, kappa == 0, rho == 0, DF == 0],
    ):
        return show(kappa * S**3 <= (2 * c1 + Cp)) and show(kappa * S**3 >= -(2 * c1 + Cp))


# =============================================================================================
# T-A6c. The cohomological rearrangement.
# =============================================================================================
@theorem
def T_A6_coboundary():
    """L~ = L + s is kept by F iff (L + s)(F x) = (L + s)(x), i.e. s(F x) - s(x) = -(L(F x) - L(x)).
    The equation is solvable with sup|s| <= c1 S^-3 only if the right side D = L o F - L is O(S^-3)."""
    LFx, Lx, sFx, sx = unknown("LFx"), unknown("Lx"), unknown("sFx"), unknown("sx")
    with given((LFx + sFx) - (Lx + sx) == 0):
        return show(sFx - sx == -(LFx - Lx))


# =============================================================================================
# T-cob, T-dIdL. The first-order drift is the coboundary g_E - g_L.
# =============================================================================================
@theorem
def T_coboundary_first_order_drift():
    """Delta L = (m_red/n)(g_E - g_L) (md section 4: L' = m_red d_l g and n d_l chi = m_red g, so
    Delta L = (m_red/n)[g]_L^E). With dI/dL = n/m_red, Delta I = (n/m_red) Delta L = g_E - g_L."""
    mred, n, dL, gE, gL = unknown("mred"), unknown("n"), unknown("dL"), unknown("gE"), unknown("gL")
    with given(
        n > 0,
        mred > 0,
        dL * n == mred * (gE - gL),
        example=[mred == 2, n == 3, gE == 1, gL == 0, dL == Fraction(2, 3)],
    ):
        return show(n / mred * dL == gE - gL)


@theorem
def T_dL_dI_consistency():
    """H_K = m_red I, so n = dH_K/dL = m_red dI/dL, i.e. dI/dL = n/m_red. This is the factor that
    turns the boundary term of L into the boundary term g_E - g_L of I."""
    mred, n, dIdL = unknown("mred"), unknown("n"), unknown("dIdL")
    with given(mred > 0, n == mred * dIdL, example=[mred == 2, dIdL == Fraction(3, 2), n == 3]):
        return show(dIdL == n / mred)


# =============================================================================================
# T-res, T-src9, T-asym. The residual, its two sources, and the asymptotic normal form.
# =============================================================================================
@theorem
def T_residual_sum_is_linear_in_N():
    """Each leg spends time of order S^3/2 in S <= R <= 2S whatever its peak, so int R^-6 dt over the
    leg is at least c S^-9/2 with c independent of the peak. N legs give at least N c S^-9/2: linear
    in N, so the residual route does not close M1 without the order-2 boundary difference."""
    c = Fraction(1, 100)
    return all(sum(c for _ in range(N)) == N * c for N in (1, 10, 1000))


@theorem
def T_two_sources_of_S_minus_9_over_2():
    """The S^-9/2 residual has two sources of one order: the boundary/non-adiabatic source eps delta
    and the second-order secular source eps^2 T. With eps = S^-3, delta = S^-3/2, T = S^3/2 both are
    S^-9/2 (eps T = delta). This body checks ONLY the exponent identity. The boundary source is
    hand-argued to be the coboundary [w G]; whether the secular source integral (D_z<W_k>.F) dt
    telescopes is OPEN (hand join J-SEC9), so the boundary-difference strengthening is NOT
    established (md section 4)."""
    return eps + delta == Fraction(-9, 2) and 2 * eps + LEGT == Fraction(-9, 2)


@theorem
def T_nonautonomous_normal_form_is_asymptotic():
    """The order-N normal form of the non-autonomous leg has remainder eps delta^N = S^(-3-3N/2),
    which tends to 0 as N grows but is never 0: the normal form is asymptotic, not convergent. So no
    exact integral is produced by truncating the series; the order-2 'boundary difference' hope
    needs the non-autonomous form (1) at order 2, which is not written out."""
    rem = {N: eps + delta * N for N in range(10)}
    return (
        all(rem[N] < 0 for N in rem)
        and all(rem[N] > rem[N + 1] for N in range(9))
        and (rem[0] == -3)
    )


# =============================================================================================
# T-leg4. The Legendre weight of the tide.
# =============================================================================================
al, be = unknown("al", above=0), unknown("be", above=0)


@theorem
def T_octupole_weight_is_mass_asymmetry():
    """The Legendre term of order n of W has coefficient mu r^n R^-(n+1) (beta^(n-1) + (-1)^n
    alpha^(n-1)). With alpha + beta = 1: n = 2 gives 1, n = 3 gives beta^2 - alpha^2 = beta - alpha
    (zero iff m_i = m_j), n = 4 gives beta^3 + alpha^3 = 1 - 3 alpha beta > 0."""
    with given(al + be == 1):
        return (
            show(be + al == 1)
            and show(be**2 - al**2 == be - al)
            and show(be**3 + al**3 == 1 - 3 * al * be)
        )


# =============================================================================================
# The Kepler mean machinery (as in r2-g2-m1-leg-is-secular-flow.chem.py).
# =============================================================================================
class Poly:
    """Polynomial in (c, s) = (cos E, sin E) with Fraction coefficients, as {(i, j): coef}."""

    def __init__(self, d=None):
        self.d = {k: v for k, v in (d or {}).items() if v != 0}

    def __add__(self, o):
        r = dict(self.d)
        for k, v in o.d.items():
            r[k] = r.get(k, 0) + v
        return Poly(r)

    def __sub__(self, o):
        return self + o.scale(-1)

    def scale(self, k):
        return Poly({m: k * v for m, v in self.d.items()})

    def __mul__(self, o):
        r = {}
        for (i, j), v in self.d.items():
            for (k, m), w in o.d.items():
                r[(i + k, j + m)] = r.get((i + k, j + m), 0) + v * w
        return Poly(r)

    def at(self, c, s):
        return sum(v * c**i * s**j for (i, j), v in self.d.items())


C = Poly({(1, 0): Fraction(1)})
SN = Poly({(0, 1): Fraction(1)})
ONE = Poly({(0, 0): Fraction(1)})


def circle_mean(p):
    """Mean over E of c^i s^j: (i-1)!!(j-1)!!/(i+j)!! for i, j even, else 0. Exact."""

    def dfact(n):
        r = 1
        while n > 1:
            r *= n
            n -= 2
        return r

    total = Fraction(0)
    for (i, j), v in p.d.items():
        if i % 2 == 0 and j % 2 == 0:
            total += v * Fraction(dfact(i - 1) * dfact(j - 1), dfact(i + j))
    return total


def kepler_poly(e, b, a=1):
    """x = a (c - e), y = a b s in the frame (P, Q); b^2 = 1 - e^2; weight w = 1 - e c = dl/dE."""
    xx = (C - ONE.scale(e)).scale(a)
    yy = SN.scale(a * b)
    w = ONE - C.scale(e)
    return xx, yy, w


def quadrupole_mean_torque(e, b, th_c, th_s):
    """Mean over l of q x grad_q [(3 (q.N)^2 - q^2)/2], z-part, N = (th_c, th_s) in (P, Q)."""
    X, Y, w = kepler_poly(e, b)
    qn = X.scale(th_c) + Y.scale(th_s)
    tz = (qn * (X.scale(th_s) - Y.scale(th_c))).scale(3)
    return circle_mean(tz * w)


def octupole_mean_torque(e, b, th_c, th_s):
    """Mean over l of q x grad_q W3, z-part, W3 = (5/2)(q.N)^3 - (3/2) r^2 (q.N); a = 1.
    grad_q W3 = (15/2)(q.N)^2 N - (3/2) r^2 N - 3 (q.N) q, so the z-part of q x grad is
    ((15/2)(q.N)^2 - (3/2) r^2) (x N_y - y N_x)."""
    X, Y, w = kepler_poly(e, b)
    qn = X.scale(th_c) + Y.scale(th_s)
    r2 = X * X + Y * Y
    cr = X.scale(th_s) - Y.scale(th_c)
    tz = (qn * qn).scale(Fraction(15, 2)) * cr - r2.scale(Fraction(3, 2)) * cr
    return circle_mean(tz * w)


EB = [  # (e, b) with b^2 = 1 - e^2
    (Fraction(3, 5), Fraction(4, 5)),
    (Fraction(5, 13), Fraction(12, 13)),
    (Fraction(8, 17), Fraction(15, 17)),
    (Fraction(7, 25), Fraction(24, 25)),
    (Fraction(20, 29), Fraction(21, 29)),
    (Fraction(12, 37), Fraction(35, 37)),
]
TH = [
    (Fraction(3, 5), Fraction(-4, 5)),
    (Fraction(5, 13), Fraction(12, 13)),
    (Fraction(8, 17), Fraction(15, 17)),
]


@theorem
def T_quadrupole_mean_torque_formula():
    """<3 (q.N)(q x N)>_z = (15/2) a^2 e^2 cos(th) sin(th) (used in md section 5). Exact on 6 values
    of e and 3 directions. The torque is a polynomial in (c, s) of degree 5, so its mean is exact;
    the identity in e is a polynomial identity of degree 4 in (e, b) on the circle, and 6 values of
    e do NOT make a proof of it (the leg leaf proves it). A check only."""
    for e, b in EB:
        for tc, ts in TH:
            if quadrupole_mean_torque(e, b, tc, ts) != Fraction(15, 2) * e * e * tc * ts:
                return False
    return True


@theorem
def T_octupole_mean_torque_formula():
    """<q x grad W3>_z = (15/16) e (35 e^2 sin^2 th - 27 e^2 - 1) sin th, a = 1, N = (cos th, sin th)
    in (P, Q). It is NOT zero in general. Exact on the grid (a check, evidence only, not a proof):
    the polynomial identity in e is derived symbolically in the leg leaf."""
    for e, b in EB:
        for tc, ts in TH:
            want = Fraction(15, 16) * e * (35 * e * e * ts * ts - 27 * e * e - 1) * ts
            if octupole_mean_torque(e, b, tc, ts) != want:
                return False
    e, b = EB[0]
    return octupole_mean_torque(e, b, TH[0][0], TH[0][1]) != 0


# =============================================================================================
# T-rad4. The radial integral of R^-4.
# =============================================================================================
@theorem
def T_radial_Rminus4_integral():
    """On the radial Kepler leg (R'^2 = 2 gamma/R), integral R^-4 dt = 2 integral_S^inf R^-4
    sqrt(R/(2 gamma)) dR = (2/sqrt(2 gamma)) (2/5) S^-5/2 = (2 sqrt 2/(5 sqrt gamma)) S^-5/2.
    Coefficient checked by its square at gamma = 1: (4/(5 sqrt 2))^2 = 8/25 = (2 sqrt 2/5)^2."""
    return show(Fraction(4, 5) ** 2 / 2 == Fraction(8, 25)) and show(
        Fraction(2, 5) ** 2 * 2 == Fraction(8, 25)
    )


# =============================================================================================
# T-mom3. The mean of the third moment.
# =============================================================================================
def third_moment_means(e, b):
    X, Y, w = kepler_poly(e, b)
    return {
        "xxx": circle_mean(X * X * X * w),
        "xxy": circle_mean(X * X * Y * w),
        "xyy": circle_mean(X * Y * Y * w),
        "yyy": circle_mean(Y * Y * Y * w),
    }


@theorem
def T_third_moment_odd_components_vanish():
    """q^(tensor 3): the components with an odd power of y (x^2 y, y^3) have zero mean over the mean
    anomaly (odd in s). <x^3> and <x y^2> are nonzero in general. Exact on the grid."""
    for e, b in EB:
        m = third_moment_means(e, b)
        if m["xxy"] != 0 or m["yyy"] != 0:
            return False
    e, b = EB[0]
    return third_moment_means(e, b)["xxx"] != 0 and third_moment_means(e, b)["xyy"] != 0


# =============================================================================================
# T-octexp. The octupole weight R^-4 gives S^-5/2.
# =============================================================================================
@theorem
def T_octupole_is_five_halves():
    """The quadrupole weight R^-3 has integral ~ S^-3/2 (the leg time tau); the octupole weight R^-4
    has integral ~ S^-5/2. Ratio S^-1. So the octupole contribution to the leg map is of exact order
    S^-5/2 for unequal masses, against the quadrupole's S^-3/2."""
    quad = Fraction(3, 2)
    oct_ = Fraction(5, 2)
    return oct_ - quad == 1 and oct_ == Fraction(5, 2)


# =============================================================================================
# T-rem. The outer-leg remainder.
# =============================================================================================
@theorem
def T_remainder_impulse_and_leg_map_order():
    """The remainder 12 M0 alpha beta r^2/(theta R)^4 has impulse <= 12 M0 alpha beta (4 a_0)^2/theta^4
    * integral R^-4 dt = O(S^-5/2). Its effect on the pair's slow variables is O(S^-5 * S^3/2) =
    O(S^-7/2) (tide change dW2 ~ R^-4 * delta Y ~ S^-5, times the leg time S^3/2). That is below
    the S^-3 first-order drift, but NOT below the S^-9/2 residual of md section 4; the true-motion
    version of that residual bound is open (hand join S-remexp). Exponent bookkeeping, all exponents
    of S as positives."""
    r4 = Fraction(-5, 2)  # integral R^-4 dt ~ S^-5/2
    dY = Fraction(-1)  # delta Y ~ S^-1 (outer position deviation)
    tide = Fraction(-4)  # dW2/dY ~ R^-4 = S^-4
    T = Fraction(3, 2)  # leg time S^3/2
    dW2 = tide + dY  # S^-5
    pair_effect = dW2 + T  # S^-7/2
    return (
        r4 == Fraction(-5, 2)
        and dW2 == Fraction(-5)
        and pair_effect == Fraction(-7, 2)
        and pair_effect < -3
    )


# =============================================================================================
# The unshown steps. Each names a precise input, proved in the cited leaf or by hand in the .md.
# =============================================================================================
@theorem
def S_JOC_lie_series_order_count_with_cauchy():
    """The Lie-series order count with Cauchy estimates, constants independent of S. Planar leaf
    section 6 (J-OC). The constants exist by compactness, not computed."""
    return sorry(
        "the Lie-series order count with Cauchy estimates, uniform in S (planar leaf J-OC)"
    )


@theorem
def S_JMey_meyer_marsden_reduction():
    """Meyer-Marsden reduction by SO(2) for the planar three-body problem (J-Mey). Textbook, recalled."""
    return sorry("Meyer-Marsden reduction by SO(2), planar (J-Mey)")


@theorem
def S_JPoi_poincare_section_preserves_the_form():
    """A map that transports points along the flow between transversal sections preserves the
    restriction of omega_E to the sections (J-Poi). Textbook; planarly proved in the planar leaf."""
    return sorry("the Poincare map preserves the induced form (J-Poi)")


@theorem
def S_JSEC_section_transport():
    """The transport between the true section {R = S} and the normal-form section (J-SEC)."""
    return sorry("the section transport between the true and normal-form sections (J-SEC)")


@theorem
def S_JREV_normal_form_commutes_with_reversal():
    """The normal-form transformation commutes with the reversing symmetry rho, so Phi_{N,L} is
    exactly reversible (J-REV)."""
    return sorry("the normal form commutes with the reversing symmetry (J-REV)")


@theorem
def S_JE_dressed_margin_identity():
    """At re-entries u_N - u_0 = (g_N - g_0) + sum_{n<N} kappa_n + sum_{n<N} r_n, |g_n| <= C S^-3,
    |r_n| <= C S^-9/2, kappa_n the compact-phase dressed jump (J-E; energy leaf section 6)."""
    return sorry("the dressed-margin identity with the compact-phase jump (J-E)")


@theorem
def S_A6_exact_second_integral():
    """A6: a continuous L~ = L + O(S^-3) kept by both P and C, with regular compact levels
    T^2 x [G_1, G_2]. OPEN, not refuted (assembly section 5; Theorem N gives its necessity;
    the md identifies it, by a hand deduction mod J-NOINT, with a first integral of the flow)."""
    return sorry("A6, the exact second integral of the planar return map (OPEN)")


@theorem
def S_higher_order_averaging_residual_boundary_difference():
    """Proposed strengthening (not claimed): with the order-2 dressing g2 the leg residual is
    g2_E - g2_L + O(smaller), so the S^-9/2 residual also telescopes. OPEN: the order-2 Lie series
    for the non-autonomous problem (the Y(t)-dependent form) is not written out, and the residual
    has a genuine secular source eps^2 T that does not telescope (T-src9)."""
    return sorry("the order-2 dressing makes the S^-9/2 residual a boundary difference (OPEN)")


@theorem
def S_lemma_av_for_the_third_moment():
    """Sublemma 1: Lemma AV for q^(tensor 3) along the periodic Kepler flow, with the corrector G
    and D_u G bounded on the box Z(e_-, e_+). This turns the octupole's absolute S^-4 bound into the
    averaged S^-5/2 term. OPEN (leg leaf sublemma 1; energy leaf J-AV)."""
    return sorry("sublemma 1: the AV corrector for q^(tensor 3) with D_u G bounded (OPEN)")


@theorem
def S_compact_phase_map_C():
    """The compact-phase map C: Sigma^- -> Sigma^+ (inbound to next outbound crossing, same pair
    nearest). Node S2. Not shown here."""
    return sorry("the compact-phase map C (node S2)")


@theorem
def S_leg_residual_bound_nine_halves():
    """|Ibar(E) - Ibar(L)| <= C S^-9/2 on one outer leg under the Theorem A box (J-LEG)."""
    return sorry("the leg residual bound |Ibar(E) - Ibar(L)| <= C S^-9/2 (J-LEG)")


@theorem
def S_remainder_pair_effect_exponent():
    """The precise exponent of the leg-remainder effect on the pair's slow variables (whether S^-7/2
    or smaller once the tide integral is done against the true Y(t) with the averaging applied)."""
    return sorry("the precise exponent of the leg-remainder effect on the pair (hand join)")


@theorem
def S_poincare_bruns_no_new_analytic_integral():
    """Poincare (1890) / Bruns (1887): the planar three-body problem has no analytic first integral
    beyond E, J and the momentum/COM integrals. Quoted from the leaves, not read here. It applies to
    the full flow and to analytic integrals, so it does not decide A6 (a continuous integral of the
    reduced return map); nothing here rests on it beyond naming the classical obstruction."""
    return sorry("Poincare-Bruns, no new analytic integral of the full flow (quoted, not read)")


# =============================================================================================
# Prints: the final message.
# =============================================================================================
# Prints:
#
#     b4-m1-margin-c4-corrected-planar-reduction: the corrected planar excursion map on the 4D
#     section (error S^-3(N+1)/2), the compact-phase jump and A6. A6 makes L~ a flow integral (hand
#     deduction mod J-NOINT, T-flowint); conditional on A6 it forces bounded Birkhoff sums (T-birk)
#     and vanishing Cesaro mean (T-cesaro) -- the precise obstruction. The first-order S^-3 drift is
#     the coboundary g_E - g_L (proved); the S^-9/2 residual has a secular source not shown to
#     telescope (T-src9, J-SEC9 open), so the boundary-difference strengthening is unestablished and
#     the fallback N S^-9/2 stands; sublemma 1 (the AV third moment, octupole S^-5/2) is conditional;
#     the outer-leg remainder is O(S^-5/2). 13 named sorries.
#
@main
def run():
    print(
        "b4-m1-margin-c4-corrected-planar-reduction: the corrected planar excursion map on the 4D "
        "section (error S^-3(N+1)/2), the compact-phase jump and A6. A6 makes L~ a flow integral "
        "(hand deduction mod J-NOINT, T-flowint); conditional on A6 it forces bounded Birkhoff sums "
        "(T-birk) and vanishing Cesaro mean (T-cesaro) -- the precise obstruction. The first-order "
        "S^-3 drift is the coboundary g_E - g_L (proved); the S^-9/2 residual has a secular source "
        "not shown to telescope (T-src9, J-SEC9 open), so the boundary-difference strengthening is "
        "unestablished and the fallback N S^-9/2 stands; sublemma 1 (the AV third moment, octupole "
        "S^-5/2) is conditional; the outer-leg remainder is O(S^-5/2). 13 named sorries."
    )
