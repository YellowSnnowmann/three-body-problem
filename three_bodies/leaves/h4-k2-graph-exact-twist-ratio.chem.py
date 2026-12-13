"""Scalar steps of leaf h4-k2-graph-exact-twist-ratio.

The analytic proof is in the accompanying markdown. Chemlean has no
derivatives or integrals, so this program checks exact arithmetic only.

Only two upstream inputs remain as `sorry`:

* input_normal_form_data (ND): the fixed-tube analytic normal form
  U = p^6 xi^3 u and F = exp(-b0/p^3) xi^3 f, with U independent of the
  inner mean longitude, -<Psi> independent of outer velocity, and the
  p^12 improvement of note 185.
* input_regular_divided_rows (ROWS): the explicit leading divided field
  (2u2+wY1/4, 3u1, v, Lambda X Y1), Lambda > 0, smooth through e = 1.

Proved here by hand from ND, and no longer inputs: SLOW, N185-4,
ETA_SMOOTH, I3, and the small exact lift C0m. In particular I3 is the
implicit zero of the angle-free averaged map, not the invariant graph.

Checked numerically:
  (1) the model twist ratio is at most 5 on I0 = [31/10, 39/10];
  (2) the kappa and threshold arithmetic, including 1/420 and 1/150;
  (3) the five-derivative Leibniz bound 64 B p^-3 d^(-3/2);
  (4) the no-pole cancellation d/W_f <= 1/c;
  (5) the spin-chart linearisation, divided root identity, clock/frame
      power counts, and nonzero implicit-zero determinants;
  (6) m >= 11, offset 51/100, and both signs of the chart slope bound.
"""

from chemlean import *

# ------------------------------------------------------------------ model twist


def _coefficient(k):
    """|d^k/dj^k j^(-3/2)| = c_k j^(-3/2-k)."""
    c = 1
    for i in range(k):
        c = c * (3 + 2 * i) / 2
    return c


@theorem
def the_model_twist_ratio_is_at_most_five():
    """For omega_model = A j^(-3/2), every ratio through order five is <= 5.
    The scale A, and hence p and d, cancels. Exact fractions."""
    ok = True
    for k in range(1, 6):
        ratio_squared = (_coefficient(k) / (3 / 2)) ** 2 * (39 / 10) ** 5 / (31 / 10) ** (3 + 2 * k)
        ok = ok and ratio_squared <= 25
    return ok and ((_coefficient(5) / (3 / 2)) ** 2 * (39 / 10) ** 5 / (31 / 10) ** 13 >= 17)


@theorem
def the_worst_model_ratio_is_below_five():
    """The first and largest squared model ratios are in [17,25]."""
    q = []
    for k in range(1, 6):
        ratio_squared = (_coefficient(k) / (3 / 2)) ** 2 * (39 / 10) ** 5 / (31 / 10) ** (3 + 2 * k)
        q.append(ratio_squared)
    return show(q[0] <= 25) and show(q[4] <= 25) and show(q[4] >= 17)


@theorem
def a_relative_remainder_of_one_tenth_keeps_kappa_below_six():
    """M <= 5m0+m0/10 and m >= m0-m0/10 imply M/m <= 17/3 < 6."""
    big, small, mm = unknown("M_tw"), unknown("m"), unknown("m_model")
    with given(mm > 0, big <= 5 * mm + mm / 10, small >= mm - mm / 10):
        return show(big <= 6 * small) and show(big * 3 <= 17 * small)


@theorem
def the_kappa_six_thresholds_are_one_over_420_and_one_over_150():
    """N <= 1/(60 kappa+60) and density variation <= 1/(25 kappa), kappa=6."""
    return show(60 * 6 + 60 == 420) and show(25 * 6 == 150)


# ------------------------------------------------------------- twist size


@theorem
def the_five_derivative_twist_size_is_64_b_p_minus_three_d_minus_three_halves():
    """The order-five Leibniz sum is at most 64 B when |P^m|<=B and
    |s_i|<=2. The common p^-3 d^(-3/2) factor pulls out."""
    b = unknown("B", above=0)
    ps = [unknown(f"P{m}") for m in range(6)]
    ss = [unknown(f"s{m}") for m in range(6)]
    binom = [1, 5, 10, 10, 5, 1]
    hyps = []
    for m in range(6):
        hyps += [ps[m] <= b, ps[m] >= -b]
    for i in range(6):
        hyps += [ss[i] <= 2, ss[i] >= -2]
    with given(*hyps):
        total = sum(binom[m] * ps[m] * ss[5 - m] for m in range(6))
        return show(total <= 64 * b) and show(total >= -64 * b)


@theorem
def a_remainder_pole_would_add_its_exponent_to_the_three_halves():
    """A d^-sigma remainder would change the twist exponent to 3/2+sigma."""
    b, r, dsig = unknown("B", above=0), unknown("r", above=0), unknown("ds", above=0)
    with given(r * dsig >= 1):
        return show(64 * b * (1 + r * dsig) <= 128 * b * r * dsig)


# -------------------------------------------------- no-pole cancellation


@theorem
def the_weight_correction_has_no_pole_of_order_one_over_d():
    """At order one, N' (1/W)+N(1/W)' is at most 2 p4 Kw/c when
    |N|,|N'|<=p4 d, reciprocal derivatives<=Kw/W, and W>=c d."""
    p4, dd, wf, c, kw = (unknown(x, above=0) for x in ("p4", "d", "W_f", "c", "Kw"))
    n0, n1, w0, w1 = (unknown(x) for x in ("N", "N1", "W0", "W1"))
    with given(
        wf >= c * dd,
        n0 <= p4 * dd,
        n0 >= -p4 * dd,
        n1 <= p4 * dd,
        n1 >= -p4 * dd,
        w0 <= kw / wf,
        w0 >= -kw / wf,
        w1 <= kw / wf,
        w1 >= -kw / wf,
    ):
        return show(n1 * w0 + n0 * w1 <= 2 * p4 * kw / c) and show(
            n1 * w0 + n0 * w1 >= -2 * p4 * kw / c
        )


@theorem
def the_five_derivative_weight_correction_has_no_pole():
    """The same cancellation at order five has binomial sum 32."""
    p4, dd, wf, c, kw = (unknown(x, above=0) for x in ("p4", "d", "W_f", "c", "Kw"))
    ns = [unknown(f"N{a}") for a in range(6)]
    ws = [unknown(f"W{b}") for b in range(6)]
    binom = [1, 5, 10, 10, 5, 1]
    hyps = [wf >= c * dd]
    for a in range(6):
        hyps += [ns[a] <= p4 * dd, ns[a] >= -p4 * dd]
    for b in range(6):
        hyps += [ws[b] <= kw / wf, ws[b] >= -kw / wf]
    with given(*hyps):
        total = sum(binom[a] * ns[a] * ws[5 - a] for a in range(6))
        return show(total <= 32 * p4 * kw / c) and show(total >= -32 * p4 * kw / c)


@theorem
def the_cancellation_is_exactly_the_d_over_wf_ratio():
    """W_f >= c d is exactly the ratio bound d/W_f <= 1/c."""
    dd, wf, c = unknown("d", above=0), unknown("W_f", above=0), unknown("c", above=0)
    with given(wf >= c * dd):
        return show(dd / wf <= 1 / c)


@theorem
def the_relative_remainder_of_the_prefactor_is_at_most_one_tenth_for_small_p():
    """The additive remainder is <= C_k p^2 m_model <= m_model/10."""
    rest, ck, p, mm = (
        unknown("rest_k"),
        unknown("C_k", above=0),
        unknown("p", above=0),
        unknown("m_model"),
    )
    with given(mm > 0, rest <= ck * p**2 * mm, ck * p**2 <= 1 / 10):
        return show(rest <= mm / 10)


# ------------------------------------------------------ new derived inputs


@theorem
def the_spin_quadratic_has_a_regular_positive_root():
    """At C=p^2|s|^2=0, x=sqrt(K) and d/dx of the spin quadratic is
    2sqrt(K), nonzero. Hence the chart is regular at p=0."""
    cc, yy, xx, kk, rr = (unknown(z) for z in ("C", "y", "x", "K", "rho"))
    with given(cc == 0, yy == 0, kk > 0, rr > 0, xx > 0, xx * xx == kk):
        return show(2 * xx != 0) and show(xx * xx + 2 * cc * xx / rr + yy / rr**2 - kk == 0)


@theorem
def the_blown_up_energy_variable_gives_w_equal_w0_times_s():
    """If delta=p4 W0^3 d1 and S=1+p4 W0^2 c d1, then
    1+(e0+delta)c = W0 S, using W0=1+e0 c. No W0 division occurs."""
    p4, w0, cc, d1, e0 = (unknown(z) for z in ("p4", "W0", "c", "d1", "e0"))
    delta = p4 * w0**3 * d1
    ss = 1 + p4 * w0**2 * cc * d1
    with given(w0 == 1 + e0 * cc):
        return show(1 + (e0 + delta) * cc == w0 * ss)


@theorem
def the_canonical_velocity_clock_correction_is_p10_xi2():
    """deltaY=p^11xi^3, R=p^-2xi^-1, H=p^-1 gives
    |Y deltaY|/H = p^10xi^2, the kappa in the psi clock."""
    return (11 - 2 == 9) and (9 - (-1) == 10) and (3 - 1 == 2)


@theorem
def the_frame_rate_per_time_is_p6_xi3():
    """A frame rate p^3xi per chi times dchi/dtime=p^3xi^2 is p^6xi^3."""
    pp, xx = unknown("p", above=0), unknown("xi", above=0)
    per_chi = pp**3 * xx
    clock = pp**3 * xx**2
    return show(per_chi * clock == pp**6 * xx**3)


@theorem
def the_divided_zero_jacobian_is_uniformly_invertible():
    """det[[0,2],[3,0]]=-6 and det[[0,1],[Lambda e^2,0]]
    =-Lambda e^2, nonzero for Lambda>0 and e != 0."""
    lam, ee = unknown("Lambda", above=0), unknown("e", above=0)
    return show(0 * 0 - 2 * 3 == -6) and show(-lam * ee**2 < 0)


# -------------------------------------------------------- slope and offset


@theorem
def the_min_slope_becomes_at_least_eleven_for_small_p():
    """m >= 9m_model/10 and m_model >= 110/9 imply m >= 11."""
    mm, m = unknown("m_model"), unknown("m")
    with given(mm >= 110 / 9, m >= 9 * mm / 10):
        return show(m >= 11)


@theorem
def the_offset_is_at_most_51_hundredths():
    """Nearest-integer offset plus |e1|<=1/100 is at most 51/100."""
    off, e1, r = unknown("off"), unknown("e1"), unknown("r")
    with given(off <= 1 / 2, off >= -1 / 2, e1 <= 1 / 100, e1 >= -1 / 100, r == off + e1):
        return show(r <= 51 / 100) and show(r >= -51 / 100)


@theorem
def the_chart_slope_in_j_is_at_least_ten_for_either_twist_sign():
    """If |omega0'|>=11 and |e1_j|<=1/100, then |r_j|>=1099/100>=10."""
    w, e1j, rj = unknown("omega_prime"), unknown("e1_j"), unknown("r_j")
    with given(w >= 11, e1j <= 1 / 100, e1j >= -1 / 100, rj == w + e1j):
        positive = show(rj >= 1099 / 100) and show(rj >= 10)
    with given(w <= -11, e1j <= 1 / 100, e1j >= -1 / 100, rj == w + e1j):
        negative = show(rj <= -1099 / 100) and show(-rj >= 10)
    return positive and negative


# ---------------------------------------------------------------- inputs


@theorem
def input_normal_form_data():
    """ND: on a fixed complex tube with d-free Cauchy bounds,
    U=-<Psi>+p^12 U_r=p^6xi^3u is independent of inner longitude,
    -<Psi> is independent of outer velocity, and
    F=exp(-b0/p^3)xi^3f. The inner angle is mean anomaly from a chart-fixed
    direction; the change is rotation equivariant and conserves L.
    Source: notes 52 and 185, read. Not reproved in this leaf."""
    return sorry("ND: fixed-tube analytic normal form U=p^6 xi^3 u and F=exp(-b0/p^3) xi^3 f")


@theorem
def input_regular_divided_rows():
    """ROWS: at either alignment the angle-free divided field has leading part
    (2u2+wY1/4,3u1,v,Lambda X Y1), Lambda=(15-35nu+w^2)/32>0, smooth through
    e=1. Source: note 183 (2),(5), read. Not reproved in this leaf."""
    return sorry("ROWS: explicit regular divided rows of note 183 (2),(5)")


# Prints:
#
#     ok: exact twist arithmetic and the derived-input scalar identities;
#         only ND and ROWS remain as sorries
#
@main
def report():
    print("ok: exact twist arithmetic and the derived-input scalar identities;")
    print("    only ND and ROWS remain as sorries")
