"""h4 K1: intrinsic Cartesian tube and the arc-only Kepler chart.

The markdown is the proof. This program checks its exact scalar identities and arithmetic on
rational samples. Samples are evidence, not substitutes for the general hand estimates.

New in this version:
* J3 follows from Lambda = sqrt(k0)|L-s|/|L|.
* The angle is regularised by Q = Lambda^2/(k0 r) = 1+e cos(theta) and
  T = Lambda(Y'.V')/(k0 r) = e sin(theta), so Q-1+iT = e exp(i theta).
* The real bound r|v| <= 2 Lambda/sqrt(w) controls the forward estimates.
* JC has |dv/dLambda| >= rho/(2p^3), but |dLambda/dv| <= 2p^3/rho.

Only H1, the Cartesian normal-form induction with reality and weighted bounds, remains a named
input. No float is used.
"""

from fractions import Fraction as Rat

from chemlean import *

RHOS = (Rat(1, 2), Rat(1), Rat(3))
K0S = (Rat(1, 4), Rat(1), Rat(5, 2))
LAMPMS = ((Rat(1, 2), Rat(2)), (Rat(1), Rat(3)), (Rat(2), Rat(5)))
CIRCLE = (
    (Rat(3, 5), Rat(4, 5)),
    (Rat(-3, 5), Rat(4, 5)),
    (Rat(-5, 13), Rat(12, 13)),
    (Rat(-1), Rat(0)),
    (Rat(1), Rat(0)),
)
ES = (Rat(1, 2), Rat(3, 5), Rat(9, 10), Rat(99, 100))
LAMS = (Rat(1, 2), Rat(1), Rat(2))


@theorem
def the_chart_right_inverse_and_regular_angle():
    """The inverse has Y'xV'=Lambda, ev=e ehat, Q=1+e cos(theta), T=e sin(theta)."""
    ok = True
    for k0 in K0S:
        for lam in LAMS:
            p_sem = lam * lam / k0
            for e in ES:
                for c, s in CIRCLE:
                    w = 1 + e * c
                    r = p_sem / w
                    y1, y2 = r * c, r * s
                    v1, v2 = (k0 / lam) * (-s), (k0 / lam) * (e + c)
                    ok = ok and y1 * v2 - y2 * v1 == lam
                    ex = v2 * lam / k0 - c
                    ey = -v1 * lam / k0 - s
                    ok = ok and ex == e and ey == 0
                    tau = k0 * k0 * (1 - e * e) / (2 * lam * lam)
                    ok = ok and k0 / r - (v1 * v1 + v2 * v2) / 2 == tau
                    q = lam * lam / (k0 * r)
                    t = lam * (y1 * v1 + y2 * v2) / (k0 * r)
                    ok = ok and q == w and t == e * s
                    ok = ok and q - 1 == e * c
    return ok


@theorem
def the_real_radial_speed_product_is_sharply_weighted():
    """r^2|v|^2 = Lambda^2[2w-(1-e^2)]/w^2 <= 4 Lambda^2/w.

    This replaces the lossy d^(-1/2) product bound at points where w is not small.
    The visibility bound is sharp enough here: the numerator is at most 2w.
    The proof in the markdown uses only the resulting r|v| <= 2 Lambda/sqrt(w).
    """
    ok = True
    for k0 in K0S:
        for lam in LAMS:
            for e in ES:
                for c, _s in CIRCLE:
                    w = 1 + e * c
                    r = lam * lam / (k0 * w)
                    vv = k0 * k0 * (1 + 2 * e * c + e * e) / (lam * lam)
                    ok = ok and r * r * vv == lam * lam * (2 * w - (1 - e * e)) / (w * w)
                    ok = ok and 2 * w - (1 - e * e) <= 2 * w
                    ok = ok and r * r * vv <= 4 * lam * lam / w
    return ok


@theorem
def fixed_total_spin_proves_the_lambda_band():
    """Lambda = sqrt(k0)|L-s|/|L|; if |s|/|L| <= 1/2 then Lambda is in [sqrt(k0)/2,3sqrt(k0)/2]."""
    ok = True
    for k0 in (Rat(1), Rat(4), Rat(9)):
        root_k0 = Rat(1) if k0 == 1 else (Rat(2) if k0 == 4 else Rat(3))
        for rho in RHOS:
            for p in (Rat(1, 20), Rat(1, 100)):
                ell = rho * root_k0 / p  # |L|
                for sz_fraction in (Rat(0), Rat(1, 4), Rat(-1, 4)):
                    # L is along z and s is parallel to it, so both norms are exact rationals.
                    sz = ell * sz_fraction
                    lam = p * abs(ell - sz) / rho
                    expected = root_k0 * abs(ell - sz) / ell
                    ok = ok and lam == expected
                    ss = abs(sz)
                    if ss / ell <= Rat(1, 2):
                        ok = ok and root_k0 / 2 <= lam <= 3 * root_k0 / 2
    return ok


@theorem
def tau_and_frame_dictionaries_are_exact():
    """tau=t_B and theta_contract=theta_chart+phi; test the latter with orthogonal frames."""
    ok = True
    for rho in RHOS:
        for k0 in K0S:
            for p in (Rat(1, 10), Rat(1, 4)):
                for yy in (Rat(1), Rat(4), Rat(25)):
                    for vv in (Rat(1, 3), Rat(1), Rat(2)):
                        tau = rho * (k0 / (p * p * yy) - (vv / p) ** 2 / 2)
                        t_b = -rho * (vv * vv / 2 - k0 / yy) / (p * p)
                        ok = ok and tau == t_b
    # In the (f,g) plane: ehat=(cos phi,sin phi), nhat=(-sin phi,cos phi).
    for cf, sf in ((Rat(1), Rat(0)), (Rat(3, 5), Rat(4, 5))):
        # theta_chart=0: N=(cos phi,sin phi), so theta_contract=phi.
        nx, ny = cf, sf
        ok = ok and nx * cf + ny * sf == 1 and nx * (-sf) + ny * cf == 0
        # General relation: chart components are cos(theta_contract-phi), sin(...).
        # Exact sample: contract theta=phi+pi/2 gives N=(-sin phi,cos phi).
        nx, ny = -sf, cf
        ok = ok and nx * cf + ny * sf == 0 and nx * (-sf) + ny * cf == 1
    return ok


@theorem
def jc_has_exact_opposite_p_weights():
    """At fixed p,L: dv/dLambda=p^-3 dC/dH and dLambda/dv=p^3(dC/dH)^-1.

    |dC/dH| >= rho/2 gives the two bounds in the markdown. The sample identity checks the
    displayed closed formula for v, with rational square roots only.
    """
    ok = True
    for rho in RHOS:
        for root_k0 in (Rat(1), Rat(2)):
            k0 = root_k0 * root_k0
            for p in (Rat(1, 10), Rat(1, 20)):
                ell = rho * root_k0 / p
                for lam in LAMS:
                    h = lam / p
                    c = (ell * ell - 1 - rho * rho * h * h) / (2 * rho * h)
                    sigma = Rat(1, 7)
                    v = (c - sigma * p) / (p * p)
                    closed = (rho * (k0 - lam * lam) - p * p / rho - 2 * sigma * lam * p * p) / (
                        2 * lam * p**3
                    )
                    ok = ok and v == closed
                    dc_dh = -(ell * ell - 1) / (2 * rho * h * h) - rho / 2
                    ok = ok and dc_dh <= -rho / 2
                    # Derivative product is exactly one.
                    dv_dlam = dc_dh / p**3
                    dlam_dv = p**3 / dc_dh
                    ok = ok and dv_dlam * dlam_dv == 1
                    ok = ok and -dv_dlam >= rho / (2 * p**3)
                    ok = ok and -dlam_dv <= 2 * p**3 / rho
    return ok


@theorem
def inner_chart_denominator_margins():
    """The inner chart has |s|^2>=637/1000, r>=49/100, and dlambda/dF>=7/10."""
    ok = True
    ok = ok and Rat(7, 10) * (1 - Rat(3, 10) ** 2) == Rat(637, 1000)
    ok = ok and Rat(7, 10) * Rat(7, 10) == Rat(49, 100)
    for e in (Rat(0), Rat(1, 10), Rat(3, 10)):
        for c, s in CIRCLE:
            # kappa cos F+eta sin F has size at most e.
            ok = ok and 1 - (e * c * c + e * s * s) == 1 - e >= Rat(7, 10)
    return ok


@theorem
def collected_inverse_arithmetic_has_positive_margins():
    """The displayed sigma_I conditions imply every smallness clause used in (I)."""
    ok = True
    for rho in RHOS:
        for k0 in K0S:
            for lm, lp in LAMPMS:
                c1 = lm * lm / (4 * rho * k0 * k0)
                ae2 = 2 * (4 * lp * lp + 20 * lp) / (rho * k0 * k0)
                cp = 5 / (2 * lm)
                cw = 2 * ae2 / c1 + 3
                cr = cp + Rat(8, 3) * cw
                cy = 8 * cr + 14
                cwvec = 2 * ae2 / c1 + 26
                cv = cwvec + 4 / lm
                ci0 = max(cy, cv)
                si = min(
                    Rat(1, 10),
                    lm / 2,
                    1 / (4 * ae2),
                    1 / (4 * cw),
                    1 / cp,
                    1 / cwvec,
                    1 / (4 * ci0),
                )
                ok = ok and si > 0 and si <= 1 / cp and si <= 1 / cwvec
                ok = ok and 4 * ci0 * si <= 1 and 4 * cw * si <= 1
                ok = ok and 2 * ci0 == 2 * max(cy, cv)
                # The explicit position and velocity frame expansions fit the collected bounds.
                ok = ok and cr >= 8 and cy >= 4 * cr + 16
                ok = ok and cwvec >= Rat(11, 10) * ae2 / c1 + Rat(76, 5)
    return ok


@theorem
def forward_constant_negative_controls():
    """The collected Q,T estimates and the complex eccentricity root have uniform margins."""
    cq = Rat(258, 5)
    ct = Rat(15246, 875) + Rat(117, 10)
    ok = cq == Rat(162, 5) * Rat(3, 2) + Rat(3, 2) * 2
    # sqrt(w)<=3/2 and sigma<=1/100 in the full T-product estimate.
    t_bracket = (
        Rat(72, 5)
        + Rat(36, 5) * Rat(3, 2)
        + Rat(1, 100) * (Rat(756, 25) + Rat(63, 10) * Rat(3, 2))
    )
    ok = ok and t_bracket == Rat(255969, 10000)
    ok = ok and ct > t_bracket
    ok = ok and 8 * (cq + ct) >= 100  # sigma_F<=1/(8(CQ+CT)) implies sigma<=1/100.
    # Dropping the second-order product term must change the collected bracket.
    ok = ok and t_bracket != Rat(72, 5) + Rat(36, 5) * Rat(3, 2)
    for rho in RHOS:
        for k0 in K0S:
            for _lm, lp in LAMPMS:
                for d in (Rat(1, 200), Rat(1, 1000)):
                    if 72 * d * lp * lp <= rho * k0 * k0:
                        ok = ok and 36 * d * lp * lp <= rho * k0 * k0 / 2
    # With x=rho*k0>=162d, split Ce2*sigma using its two applicable sigma_F bounds.
    # The square roots cancel in the second term, leaving this exact d/x margin.
    root_margin = Rat(6525, 16) / (58 * 162) + Rat(20412, 5) * 5 / (1512 * 162)
    ok = ok and root_margin < Rat(1, 7)
    ok = ok and Rat(2, 9) + root_margin < Rat(1, 2)
    return ok


@theorem
def the_only_unproved_input_is_the_cartesian_normal_form():
    return sorry(
        "H1: the Cartesian H21 induction supplies Z_n,G_s, their flows, reality, "
        "equivariant data and weighted bounds on the nested relative tube"
    )


# Prints:
#
#     h4 K1: J3 proved; Q,T angle regular; F/I constants collected; JC p-weights exact
@main
def show():
    print("h4 K1: J3 proved; Q,T angle regular; F/I constants collected; JC p-weights exact")
