"""Leaf p3-limit-periapse-equality: the sign of the periapse tail when rho_inf = d.

Joins made by reading (no program checks them). Numbered as in p3-limit-periapse-equality.md.
  J1  The periapse distance of the k-th passage equals the osculating periapse a(1-e) at the apse
      time (q.u = 0 at a minimum of r, so r is a root of the osculating radial quadratic).
  J2  Hypotheses H1 to H5 and the limits of p3-limit-binary-exists (itself conditional, hand).
  J3  The remainder estimate H_avg: the oscillating part of rho_dot is O(R^-3) and its integral over
      the tail is O(R^-3), the octupole and a-drift parts are O(R^(-5/2)) and below. Not shown.
  J4  The Kepler orbit average is by time (weight dM = (1 - e cos E) dE). The general (e, N) form of
      the average is by hand; only the samples below are checked.
  J5  R' = sqrt(2K/R) (1 + O(1/R)), N - N_inf = O(R^-1/2), h converges. From the P3a leaf, hand.
  J6  The R^-2 coefficient (9.1) of the degenerate case, derived by hand once, unchecked.
Sources: note 101 read in full (it bounds outer binding of returning orbits, not an escape drift).
Notes 141, 140, 91: not read. No paper read.

What this file checks exactly: the Kepler orbit average of the Runge-Lenz drift under the quadrupole
tide at four rational (e, N) pairs, and that the averaged energy drift is zero there. Also the
turning-point equation for the floor, the integral constants, and the sign lemma for the tail.
Samples are checks of a formula, not a proof for all (e, N). A float run (RK4, evidence only) agreed
with the sign and size to a few percent; it is not part of this file.
"""

from fractions import Fraction as Q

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
        for (k, l), w in q.items():
            out[(i + k, j + l)] = out.get((i + k, j + l), 0) + v * w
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


def vadd(a, b):
    return [padd(x, y) for x, y in zip(a, b)]


def vscale(p, a):
    return [pmul(p, x) for x in a]


def vdot(a, b):
    out = {}
    for x, y in zip(a, b):
        out = padd(out, pmul(x, y))
    return out


def vcross(a, b):
    return [
        padd(pmul(a[1], b[2]), pneg(pmul(a[2], b[1]))),
        padd(pmul(a[2], b[0]), pneg(pmul(a[0], b[2]))),
        padd(pmul(a[0], b[1]), pneg(pmul(a[1], b[0]))),
    ]


def averaged_drifts(e, g, N):
    """Orbit average of (A_x', eps') for q'' = -q/r^3 + U, U = 3 (q.N) N - q, with m = a = m3 = R = 1.
    Axes: x towards periapse, z along the spin. q = (c - e, g s, 0), r = 1 - e c, u r = (-s, g c, 0),
    spin vector (0, 0, g) constant. A' = U x s + u x (q x U) = U x s + q (u.U) - U (u.q).
    Every u carries one 1/r and the time weight dM = r dE removes it exactly."""
    c, s = {(1, 0): Q(1)}, {(0, 1): Q(1)}
    r = padd(pconst(1), pneg(pmul(pconst(e), c)))
    q = [padd(c, pconst(-e)), pmul(pconst(g), s), {}]
    w = [pneg(s), pmul(pconst(g), c), {}]  # u r
    qN = vdot(q, [pconst(n) for n in N])
    U = [padd(pmul(pmul(pconst(3), qN), pconst(n)), pneg(x)) for n, x in zip(N, q)]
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
]


@theorem
def the_orbit_averaged_eccentricity_drift_is_minus_15_over_2_e_g_nx_ny():
    """<e'> = -(15/2) (m3 a^(3/2) / (sqrt(m) R^3)) e sqrt(1-e^2) n_x n_y, with n_x = N.e_hat (periapse
    direction) and n_y = N.(s_hat x e_hat). Checked exactly here with m = a = m3 = R = 1 at four
    rational (e, N). The same formula in terms of the argument of periapse w and the inclination i of the
    spin to N is -(15/4) e g sin(2w) sin^2(i), w measured from the node as in the .md file."""
    for e, g, N in CASES:
        ax, _ = averaged_drifts(e, g, N)
        if ax != -Q(15, 2) * e * g * N[0] * N[1]:
            return False
    return True


@theorem
def the_orbit_averaged_energy_drift_is_zero():
    """<eps'> = <u.U> = 0 at the same samples. So a = -m/(2 eps) has no R^-3 secular drift."""
    return all(averaged_drifts(e, g, N)[1] == 0 for e, g, N in CASES)


@theorem
def the_sign_changes_with_the_sign_of_the_product_nx_ny():
    """Mirror N_y -> -N_y in the last two samples: the average flips sign, as the formula says."""
    a1, _ = averaged_drifts(*CASES[2][:2], CASES[2][2])
    a2, _ = averaged_drifts(*CASES[3][:2], CASES[3][2])
    return a1 == -a2 and a1 != 0


@theorem
def the_drift_vanishes_when_nx_or_ny_is_zero():
    """N along the periapse direction, or N along the spin: the leading drift is exactly zero."""
    for e, g in ((Q(3, 5), Q(4, 5)), (Q(5, 13), Q(12, 13))):
        for N in ((Q(1), Q(0), Q(0)), (Q(0), Q(1), Q(0)), (Q(0), Q(0), Q(1))):
            if averaged_drifts(e, g, N)[0] != 0:
                return False
    return True


m_, eps_, e_, rho_, S_, d_ = [unknown(n) for n in ("m", "eps", "e", "rho", "S", "d")]


@theorem
def the_turning_point_equation_at_the_limit_periapse():
    """eps < 0, e^2 = 1 + 2 eps S/m^2, S = |s|^2 > 0, rho = a (1 - e), a = -m/(2 eps):
    then S = 2 m rho + 2 eps rho^2. So rho = d holds iff eps d^2 + m d - S/2 = 0 and d < a (strict, since e_inf > 0 separates the roots).
    The root a (1 - e) is the smaller one because the two roots sum to 2a."""
    with given(m_ > 0, eps_ < 0, S_ > 0, e_ >= 0, e_ < 1, example=[m_ == 1, eps_ == -1, S_ == 1 / 2, e_ == 0]):
        with given(e_**2 == 1 + 2 * eps_ * S_ / m_**2, example=[m_ == 1, eps_ == -1, S_ == 1 / 2, e_ == 0]):
            return show(S_ == 2 * m_ * (-m_ * (1 - e_) / (2 * eps_)) + 2 * eps_ * (-m_ * (1 - e_) / (2 * eps_)) ** 2)


@theorem
def the_integral_constants():
    """int_R^inf rho^-3 / sqrt(2K/rho) = (2/3) rho^(-3/2)/sqrt(2K): (3/2)(2/3) = 1.
    int rho^(-2)/sqrt(2K/rho): int rho^(-3/2) = 2 R^(-1/2): (-1/2)(-2) = 1.
    int rho^(-7/2) rho^(1/2)... = int rho^-3 = R^-2/2: (-2)(-1/2) = 1."""
    return Q(3, 2) * Q(2, 3) == 1 and Q(-1, 2) * -2 == 1 and -2 * Q(-1, 2) == 1


x_, B_, eta_, err_, dl_ = [unknown(n) for n in ("x", "B", "eta", "err", "dl")]


@theorem
def a_nonzero_leading_coefficient_fixes_the_sign_of_the_tail():
    """x = R^(-3/2) > 0, B > 0 the size of the leading coefficient, |err| <= eta x with eta < B.
    If rho_inf = d the gap is delta = -s B x + err for s = +1 (drift G > 0) or s = -1 (G < 0).
    Then delta < 0 for s = +1 and delta > 0 for s = -1, for every x. So the sign is constant."""
    with given(x_ > 0, B_ > 0, eta_ < B_, err_ <= eta_ * x_, example=[x_ == 1, B_ == 2, eta_ == 1, err_ == 1]):
        return show(-B_ * x_ + err_ < 0)


@theorem
def the_other_sign():
    """Mirror case: delta = B x + err with err >= -eta x, eta < B gives delta > 0."""
    with given(x_ > 0, B_ > 0, eta_ < B_, err_ >= -eta_ * x_, example=[x_ == 1, B_ == 2, eta_ == 1, err_ == -1]):
        return show(B_ * x_ + err_ > 0)


@theorem
def a_cancelling_leading_term_does_not_help():
    """If rho_inf - d = D > 0 and |tail| <= eta x with x -> 0, the sign is that of D for x small:
    D + tail >= D - eta x > 0 once x < D/eta. Strict inequality is the case P3 strict clearance covers."""
    with given(dl_ > 0, eta_ > 0, x_ > 0, example=[dl_ == 2, eta_ == 1, x_ == 1]):
        with given(x_ * eta_ < dl_, example=[dl_ == 2, eta_ == 1, x_ == 1]):
            return show(dl_ - eta_ * x_ > 0)


@theorem
def p3_limit_periapse_equality():
    """Tail sign at rho_inf = d. Conditional on H1 to H5 (P3a), e_inf > 0, and the remainder
    estimate H_avg. The numbers, the orbit average and the sign lemma are checked above."""
    return sorry(
        "H_avg and the P3a limits: hand proof of the remainder estimate that the oscillating part, "
        "the a-drift and the octupole are o(R^(-3/2)) in the tail integral (section 5 of the .md)"
    )


@theorem
def the_degenerate_case_needs_the_next_order():
    """If n_x n_y = 0 at the limit or e_inf = 0 or the spin direction is not defined, the R^(-3/2)
    coefficient is zero. The sign then depends on the R^-2 term from the drift of N (proportional to h_inf)
    and, when that also vanishes, on terms of order R^(-5/2) (octupole) that are not computed here."""
    return sorry("second and third order tail coefficients: stated in the .md, not derived or checked")
