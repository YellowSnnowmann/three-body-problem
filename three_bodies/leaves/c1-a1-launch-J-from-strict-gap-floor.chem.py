"""Leaf c1-a1-launch-J-from-strict-gap-floor: a strict gap floor over the next inner period gives a launch margin.

Hand joins (no program checks them; the .md lists them in full):
- H1. Equations of motion q'' = -kappa q/r^3 + T and the tide bound |T| <= 16 m_k r / R^3 for r <= R/2
  (theta = 1/2 case of item 1 of s1-tidal-force-and-potential-bounds-general), read from that leaf.
- H2. Volterra comparison: |e(t)| <= tau (cosh(sqrt(L) t) - 1) / L when |e''| <= L |e| + tau and
  e(t0) = e'(t0) = 0. Named sorry `volterra_comparison`, shown by hand in the .md.
- H3. Bootstrap (continuity) closing, and Kepler facts: r_K >= q = a(1-e) over a full period, Q = a(1+e) >= a,
  s^2 = kappa a (1-e^2), period 2 pi sqrt(a^3/kappa), norm of the Kepler Jacobian 2 kappa / rho^3.
- H4. Instantiation of generic theorems at the named quantities (chemlean does not link unknowns).
"""

from chemlean import *


@theorem
def J_factorisation():
    # J = s^2 - 2 kappa d + kappa d^2 / a, with s^2 = kappa a (1 - e^2), equals (kappa/a)(q - d)(Q - d),
    # q = a(1-e), Q = a(1+e).
    kappa, a, d, e = [unknown(n) for n in ("kappa", "a", "d", "e")]
    with given(kappa > 0, a > 0, d > 0):
        s2 = kappa * a * (1 - e**2)
        J = s2 - 2 * kappa * d + kappa * d**2 / a
        q = a * (1 - e)
        Q = a * (1 + e)
        return show(J == kappa / a * (q - d) * (Q - d))


@theorem
def margin_from_pericentre_gap():
    # q - d >= eta > 0, Q = a (1+e) >= a, a >= alo >= d:  J >= kappa (1 - d/alo) eta.
    kappa, a, d, e, alo, eta = [unknown(n) for n in ("kappa", "a", "d", "e", "alo", "eta")]
    with given(kappa > 0, d > 0, alo >= d, a >= alo, e >= 0, e < 1, eta > 0):
        q = a * (1 - e)
        Q = a * (1 + e)
        with given(q - d >= eta):
            J = kappa / a * (q - d) * (Q - d)
            step1 = show((Q - d) / a >= 1 - d / a)
            step2 = show(1 - d / a >= 1 - d / alo)
            step3 = show(1 - d / alo >= 0)
            return (
                step1
                and step2
                and step3
                and show(J >= kappa * (1 - d / alo) * eta)
            )


@theorem
def pericentre_from_period_floor():
    # Kepler pericentre q is attained at some time of the period. True distance there is >= d + delta,
    # the position error there is <= err, so q >= d + delta - err.
    q, rtrue, d, delta, err = [unknown(n) for n in ("q", "rtrue", "d", "delta", "err")]
    with given(rtrue >= d + delta, err >= 0, q >= rtrue - err):
        return show(q >= d + delta - err)


@theorem
def tide_constant_at_three_quarters_S():
    # r <= 3 ahi, R >= 3 S / 4:  16 m r / R^3 <= (1024/9) m ahi / S^3.
    m, ahi, S, r, R = [unknown(n) for n in ("m", "ahi", "S", "r", "R")]
    with given(m >= 0, ahi > 0, S > 0, r >= 0, r <= 3 * ahi, R >= 3 * S / 4):
        return show(16 * m * r / R**3 <= exact("1024") / 9 * m * ahi / S**3)


@theorem
def far_body_stays_far():
    # R'(t0) >= 0, R'' >= -16 mtot / S^2 on the period (while R >= S/2), 0 <= t <= Tm:
    # R >= S - 8 mtot Tm^2 / S^2 >= 3 S / 4  once S^3 >= 32 mtot Tm^2.
    S, mtot, Tm = [unknown(n) for n in ("S", "mtot", "Tm")]
    with given(S > 0, mtot >= 0, Tm >= 0, S**3 >= 32 * mtot * Tm**2):
        return show(S - 8 * mtot * Tm**2 / S**2 >= 3 * S / 4)


@theorem
def pair_stays_inside_cone():
    # r <= r_K + eps <= 2 ahi + ahi = 3 ahi (eps <= ahi), R >= S/2, S >= 12 ahi:  r <= R/2.
    ahi, S, R, r = [unknown(n) for n in ("ahi", "S", "R", "r")]
    with given(ahi > 0, R >= S / 2, S >= 12 * ahi, r <= 3 * ahi):
        return show(r <= R / 2)


@theorem
def closing_gives_positive_margin():
    # C S^-3 <= eps/2, eps = min(delta/2, ahi) <= delta/2:  delta - C S^-3 >= 3 delta / 4 > 0.
    delta, eps, x = [unknown(n) for n in ("delta", "eps", "x")]
    with given(delta > 0, eps > 0, eps <= delta / 2, x >= 0, x <= eps / 2):
        return show(delta - x >= 3 * delta / 4) and show(delta - x > 0) and show(x < eps)


@theorem
def tide_error_constant():
    # tau0 = (1024/9) m ahi S^-3, L = 2 kappa / d^3.  tau0 (cosh(z) - 1)/L = C_T S^-3 with
    # C_T = (512/9) m ahi d^3 (cosh z - 1) / kappa.
    m, ahi, d, kappa, S, c = [unknown(n) for n in ("m", "ahi", "d", "kappa", "S", "c")]
    with given(m >= 0, ahi > 0, d > 0, kappa > 0, S > 0, c >= 1):
        tau0 = exact("1024") / 9 * m * ahi / S**3
        L = 2 * kappa / d**3
        CT = exact("512") / 9 * m * ahi * d**3 * (c - 1) / kappa
        return show(tau0 * (c - 1) / L == CT / S**3)


@theorem
def hyperbolic_argument_of_cosh():
    # sqrt(L) Tm = sqrt(2 kappa / d^3) * 2 pi sqrt(ahi^3 / kappa) = 2 pi sqrt(2) (ahi/d)^(3/2).
    # Squared form: L Tm^2 = 8 pi^2 (ahi/d)^3 (with Tm^2 = 4 pi^2 ahi^3 / kappa).
    kappa, d, ahi, pi = [unknown(n) for n in ("kappa", "d", "ahi", "pi")]
    with given(kappa > 0, d > 0, ahi > 0):
        L = 2 * kappa / d**3
        Tm2 = 4 * pi**2 * ahi**3 / kappa
        return show(L * Tm2 == 8 * pi**2 * (ahi / d) ** 3)


@theorem
def converse_gap_from_margin():
    # Converse at one launch: J >= j > 0, q - d = J a / (kappa (Q - d)), Q <= 2 ahi, a >= alo.
    # (q - d)(Q - d) >= j a / kappa  and 0 < Q - d <= 2 ahi  give  q - d >= j alo / (2 kappa ahi).
    kappa, j, a, alo, ahi, qd, Qd = [unknown(n) for n in ("kappa", "j", "a", "alo", "ahi", "qd", "Qd")]
    with given(kappa > 0, j > 0, alo > 0, a >= alo, ahi >= a, Qd > 0, Qd <= 2 * ahi):
        with given(qd * Qd * kappa >= j * a, example=[kappa == 1, j == 1, alo == 1, a == 1, ahi == 1, Qd == 1, qd == 1]):
            return show(qd >= j * alo / (2 * kappa * ahi))


@theorem
def volterra_comparison():
    """|e''| <= L |e| + tau, e(t0) = e'(t0) = 0 gives |e(t)| <= tau (cosh(sqrt(L)(t-t0)) - 1)/L."""
    return sorry(
        "Volterra comparison: |e(t)| <= int (t-s)(L|e|+tau) ds; the minimal solution of the majorant "
        "u'' = L u + tau, u(0)=u'(0)=0 is tau (cosh(sqrt(L) t) - 1)/L; iterate the positive kernel. By hand in the .md."
    )


@theorem
def tide_bound_from_s1():
    """|T| <= 16 m_k r / R^3 when r <= R/2 (s1 tidal leaf, item 1 at theta = 1/2)."""
    return sorry(
        "s1-tidal-force-and-potential-bounds-general, item 1: |T| <= C1 r / R^3, C1 = 2 m3 / (1-theta)^3; "
        "re-proved by hand in section 4 step 1 of the .md (||DF|| = 2/|z|^3, interval of length 1, |z| >= R/2)"
    )


@theorem
def launch_J_from_strict_gap_floor():
    """Assembly (by reading): J(launch) >= kappa (1 - d/alo)(delta - C_T S^-3) for S >= S_0."""
    return (
        tide_bound_from_s1()
        and volterra_comparison()
        and J_factorisation()
        and margin_from_pericentre_gap()
        and pericentre_from_period_floor()
        and tide_constant_at_three_quarters_S()
        and far_body_stays_far()
        and pair_stays_inside_cone()
        and closing_gives_positive_margin()
        and tide_error_constant()
        and hyperbolic_argument_of_cosh()
        and converse_gap_from_margin()
    )
