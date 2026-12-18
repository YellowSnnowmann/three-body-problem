"""Checks for H332: the two section rates of note 183 (2) (leaf h332).

Joins by reading. J2 and J3 are named sorries at the end: that dH/dt = d_theta <Psi>/rho with
<Psi> the circular quadrupole mean, up to relative O(p^4); the rate d(X,Y1)/dtheta =
nu p^4 (F_I, G_I) + O(p^6) in-plane and Omega = -2 a0 p^3 c W x^2 + O(p^6). J1, J4 and J5 are
not sorries of their own since 2026-12-18; each calls the theorems named below, and reads:
  * J1 (a) the circuits of the setting S(M) lie in a band of note 183, 0 < b0 <= -B/p^2 <= b1
        < K/2 (note 184 section 1: -rho B/p^2 in [d, 6 d], 12 d < rho K), where the H21 leaf
        h21-return-map-differentiated states the normal form (1) (N1) and the C^9 bound O(p^n)
        of its remainder D in the chart zeta (N2), its two sorries, which J1 calls;
  * J1 (b) the bracket sizes in that chart (h21-return-map-differentiated section 7): the outer
        pairs have the factor p/rho, the inner pairs the factor 1. C, phi and I have bounded
        derivatives in that chart (its section 3: C = |s| c + p (|s|^2 - 1)/(2 rho H~), phi =
        arg A with |A| >= 1/sqrt 6 by S(M)); C and phi feel the spin (through |s| and k) as well
        as the outer pair, so both kinds of pairs enter. With |dD| <= cD p^n (D here is the
        O(p^n) remainder, not the p^12 D of note 183) the part of the rate of C, phi and I that
        D gives is at most G p^n in time t, G a constant of the band (Cauchy-Schwarz over the
        pairs); and dt/dtheta = R^2/(H (1 - Omega)) <= cT/p^3;
  * J1 (c) the part of the change of C (or phi, or I) over a circuit that D gives is q of
        `a_rate_of_at_most_m_moves_a_quantity_by_at_most_m_theta`, with theta from 0 to 2 pi;
        pn and pN are p^n and p^N, and n >= N + 3 with p <= 1 gives pn <= p^3 pN;
  * J4 the setting S(M) of the markdown, section 1, holds on the circuit: |c| <= M p,
        |b| <= M p^2, |I - 1| <= M p^2, 1/sqrt 6 <= |A| <= 1 - eps; |s|^2 = I^2 (1 - |b|^2)
        (Kepler: |s|^2 = a (1 - e^2), a = I^2, e = |b|; h311 section 1 (a)); a = I^2 is fixed
        by the truncated system (I is a first integral, as N1 has no lambda) and moved by D by
        at most C p^N per circuit (J1 at I); H: h22-spin's checked J2 theorems at cc = 2 M (the
        bootstrap of section 3) and m = 3/2 (|s| <= 1 + 4 M p^2 <= 3/2 for 8 M p^2 <= 1), with
        |L| = rho sqrt K/p and |L|^2 = |s|^2 + 2 rho H c |s| + rho^2 H^2, read as in h22-spin;
  * J5 (a) below weight 12 the truncated normal form is -1/(2 I^2) + rho B - <Psi>, <Psi> the
        inner mean of Psi (the H21 order counts of h21-equivariant-normal-form, and N1), and
        the outer equations of the energy eps + rho B - Psi of note 95 for the pair (Y, rho V)
        give the force grad <Psi>/rho, up to weight 12, that is relative p^6;
  * J5 (b) dtheta/dchi = 1 - Omega exactly ((E3) of h22-spin, kinematic); Omega is J3's, so
        |Omega| <= (4 a0 M' + c6) p^4 on the circuit (|c| <= M' p with M' = 2 M, 0 <= W <= 2,
        x^2 <= 1); theta and Omega are those of `the_outer_angle_runs_at_one_minus_omega`,
        from theta = chi = 0, and a circuit ends at theta = 2 pi, so chi = 2 pi (1 + O(p^4))
        once (4 a0 M' + c6) p^4 <= 1/2.
This file checks only exact algebra (the identity for dC, the prefactor, the circle means),
the scalar inequalities of the size bookkeeping in h332-section-rates.md, and the two motions
above (`lasts`). It proves no other dynamics, and no float run is used.
"""

from totum import *

_h21_normal_form = use("h21-equivariant-normal-form")
_h21_return_map = use("h21-return-map-differentiated")
_h22_spin = use("h22-spin-rate-and-frame-lock")

x, y, X, Y = (unknown(n) for n in ("x", "y", "X", "Y"))


def moment(a, b):
    if a % 2 or b % 2:
        return 0
    d = lambda n: 1 if n <= 0 else n * d(n - 2)
    return d(a - 1) * d(b - 1) / d(a + b)


def circle_mean(poly):
    """Mean over the circle of sum coeff x^a y^b, poly = {(a, b): coeff}."""
    return sum(c * moment(a, b) for (a, b), c in poly.items())


def add(p, q):
    r = dict(p)
    for k, c in q.items():
        r[k] = r.get(k, 0) + c
    return r


def mul(p, q):
    r = {}
    for (a, b), c in p.items():
        for (e, f), d in q.items():
            r[(a + e, b + f)] = r.get((a + e, b + f), 0) + c * d
    return r


def scale(p, s):
    return {k: c * s for k, c in p.items()}


px, py, one = {(1, 0): 1}, {(0, 1): 1}, {(0, 0): 1}
pW = add(one, add(scale(px, X), scale(py, Y)))
pxy = mul(px, py)
pT1 = mul(add(scale(mul(px, px), 15), scale(one, -9)), px)
pT2 = mul(add(scale(mul(px, px), 15), scale(one, -3)), py)
# In-plane rates of A in the inertial sense, per nu p^4 (note 183 F, G without the O0 terms).
pF = scale(add(mul(mul(pW, pW), pT2), scale(mul(mul(pW, pxy), add(scale(one, X), px)), 6)), 1 / 4)
pG = scale(
    add(scale(mul(mul(pW, pW), pT1), -1), scale(mul(mul(pW, pxy), add(scale(one, Y), py)), 6)),
    1 / 4,
)


# ---- the C-slope: structure -------------------------------------------------


@theorem
def the_frozen_torque_has_zero_circle_mean():
    """mean(x y W) = 0 for every X, Y1: the only fact the first estimate needs."""
    return show(circle_mean(mul(pxy, pW)) == 0)


@theorem
def the_slope_of_C_in_H_is_exact():
    """C = (Lsq - 1 - rho^2 H^2)/(2 rho H) gives dC/dH = -(rho + C/H) exactly."""
    L, r, H = unknown("L"), unknown("r"), unknown("H")
    with given(r > 0, H > 0):
        C = (L - 1 - r**2 * H**2) / (2 * r * H)
        slope = -(L - 1) / (2 * r * H**2) - r / 2
        return show(slope == -(r + C / H))


@theorem
def C_equals_c_times_s_plus_a_small_term():
    """|L|^2 = S^2 + 2 rho H c S + rho^2 H^2 gives C = c S + (S^2 - 1)/(2 rho H)."""
    c, S, r, H = (unknown(n) for n in ("c", "S", "r", "H"))
    with given(r > 0, H > 0):
        Lsq = S**2 + 2 * r * H * c * S + r**2 * H**2
        C = (Lsq - 1 - r**2 * H**2) / (2 * r * H)
        return show(C == c * S + (S**2 - 1) / (2 * r * H))


@theorem
def the_slope_prefactor_has_no_v_in_it():
    """(3 g/2) K / H^3, H = s/(p eta), K = s^2, equals 2 a0 p^3 eta^3, a0 = 3 g/(4 s).

    eta = p H/sqrt K is the only scale factor: the prefactor of dC/dtheta is
    -2 a0 p^3 eta^3 a^2 l^2 (1 + C/(rho H))/(1 - Omega), a function of
    C, H, l, Omega alone, so v enters only through c = O(p).
    """
    g, s, p, eta = (unknown(n) for n in ("g", "s", "p", "eta"))
    with given(g > 0, s > 0, p > 0, eta > 0):
        H = s / (p * eta)
        a0 = 3 * g / (4 * s)
        return show((3 * g / 2) * s**2 / H**3 == 2 * a0 * p**3 * eta**3)


@theorem
def the_circular_quadrupole_torque_is_proportional_to_x_y():
    """d_theta of (1 - 3 l^2 x^2) on the circle (x' = -y) is 6 l^2 x y."""
    l2 = unknown("l2")
    return show(-6 * l2 * x * (-y) == 6 * l2 * x * y)


# ---- the phi-rate: the two moment identities -------------------------------


@theorem
def the_frame_term_has_circle_mean_one_half():
    """mean(W x^2) = 1/2 for every X, Y1, so mean(Omega) = -a0 p^3 c exactly."""
    return show(circle_mean(mul(pW, mul(px, px))) == 1 / 2)


@theorem
def the_inertial_apsidal_rate_is_a_rotation_at_three_eighths():
    """mean(F_I) = 3 Y1/8 and mean(G_I) = -3 X/8, so X mean(G) - Y1 mean(F) = -3 |A|^2/8.

    Hence mean of (X G - Y1 F)/|A|^2 is -3/8 for every |A| > 0: the pericentre
    turns at -(3 nu/8) p^4 per radian of theta, the same for all A.
    """
    mF, mG = circle_mean(pF), circle_mean(pG)
    return (
        show(mF == 3 / 8 * Y)
        and show(mG == -3 / 8 * X)
        and show(X * mG - Y * mF == -3 / 8 * (X**2 + Y**2))
    )


@theorem
def the_two_constants_agree():
    """2 a0 sigma = 3 nu/4, a0 sigma = 3 nu/8, with a0 = 3 g/(4 s), sigma = nu s/(2 g)."""
    g, n, s = unknown("g"), unknown("n"), unknown("s")
    with given(g > 0, n > 0, s > 0):
        a0 = 3 * g / (4 * s)
        sigma = n * s / (2 * g)
        return show(a0 * sigma == 3 * n / 8) and show(2 * a0 * sigma == 3 * n / 4)


# ---- size bookkeeping (scalar inequalities) --------------------------------


@theorem
def the_bound_on_c_closes_by_bootstrap():
    """|c0| <= M p and |c - c0| <= 2 pi B p^3 <= 7 B p^3, with 7 B p^2 <= M, give |c| <= 2 M p."""
    M, B, p = unknown("M"), unknown("B"), unknown("p")
    with given(M > 0, B > 0, p > 0, 7 * B * p**2 <= M):
        return show(M * p + 7 * B * p**3 <= 2 * M * p)


@theorem
def the_circuit_budget_for_C_is_p_to_the_fourth():
    """Deviation (2 K1 + K K2) p^7 over a circuit, divided by 2 pi a0 p^3, is O(p^4).

    Lambda0 <= K p^3, |Lambda - Lambda0| <= K1 p^7, |W| <= 2, |W - W0| <= K2 p^4.
    """
    K, K1, K2, a0, p = (unknown(n) for n in ("K", "K1", "K2", "a0", "p"))
    pi_ = unknown("pi_")
    with given(a0 > 0, p > 0, pi_ > 0):
        dev = (2 * K1 + K * K2) * p**7
        return show(pi_ * 2 * dev / (pi_ * 2 * a0 * p**3) == (2 * K1 + K * K2) / a0 * p**4)


@theorem
def the_remainder_of_one_is_negligible_in_both_rows():
    """A remainder p^N per circuit gives p^(N-3) in D0; N = 8 gives p^5 <= p^4, N = 6 gives p^3."""
    p = unknown("p")
    with given(p > 0, p <= 1):
        return (
            show(p**8 / p**3 == p**5)
            and show(p**5 <= p**4)
            and show(p**6 / p**3 == p**3)
            and show(p**9 / p**3 == p**6)
            and show(p**6 <= p**5)
        )


@theorem
def the_phi_row_error_terms_are_p_cubed():
    """Relative p^2 on a size-p^4 term is p^6 per circuit; /p^3 gives p^3. p^8/p^3 = p^5 <= p^3."""
    p = unknown("p")
    with given(p > 0, p <= 1):
        return show(p**6 / p**3 == p**3) and show(p**8 / p**3 == p**5) and show(p**5 <= p**3)


# ---- J1: the remainder of (1) moves C, phi and I by p^N per circuit (2026-12-18) ------------

_th = unknown("theta")  # the outer angle: a circuit runs from theta = 0 to theta = 2 pi
_q = unknown("q")  # the part of the change of C, phi or I that the remainder D gives
_qrate = unknown("qdot")  # its rate in theta: any number at each moment, at most m in size
_q0 = unknown("q0")  # its value at theta = 0
_mm = unknown("m")  # the bound on its rate


@theorem
def a_rate_of_at_most_m_moves_a_quantity_by_at_most_m_theta():
    """J1, the mean value inequality, by `lasts`: if q' = qdot and |qdot| <= m at every moment,
    then q0 - m theta <= q <= q0 + m theta at every later theta of a motion that starts at
    theta = 0 with q = q0. Both claims hold at the start, and their rates qdot + m and m - qdot
    are not below zero. qdot has no rate of its own, so it may be another number at each moment."""
    return lasts(
        [(_th, 1), (_q, _qrate)],
        always=[],
        never_falls=[_q - _q0 + _mm * _th >= 0, _q0 + _mm * _th - _q >= 0],
        throughout=[_qrate <= _mm, _qrate >= -_mm],
    )


@theorem
def the_remainder_moves_a_slow_quantity_by_p_to_the_n_over_a_circuit():
    """J1, the sizes. If D gives a slow quantity (C, phi or I) the rate f with |f| <= G pn in
    time t (pn = p^n), and dt/dtheta = s with 0 < s <= cT/p^3, then its rate in theta is at most
    m = G cT pn/p^3 in size; with pn <= p^3 pN (n >= N + 3, p <= 1) the move over a circuit,
    at most 2 pi m (above), is at most 2 pi G cT pN. The outer pairs alone (factor p/rho, sizes
    gC/p and cD pn) give 2 gC cD/rho (checked here)."""
    p, rho, g, cd, ct = (unknown(n) for n in ("p", "rho", "gC", "cD", "cT"))
    big, pn, pN, tp = (unknown(n) for n in ("G", "pn", "pN", "2pi"))
    f, s, fc = unknown("f"), unknown("s"), unknown("fC")
    one = [p == exact("1/2"), rho == 1, g == 1, cd == 1, ct == 1, big == 1, pn == exact("1/64")]
    one += [pN == exact("1/8"), tp == 6]
    with given(
        p > 0, p <= 1, rho > 0, g > 0, cd > 0, ct > 0, big > 0, pn > 0, pN > 0, tp > 0, example=one
    ):
        top = (p / rho) * 2 * (g / p) * (cd * pn)
        bracket = show(top == (2 * g * cd / rho) * pn)
        with given(fc <= top, -fc <= top, example=[*one, fc == 0]):
            sized = show(fc <= (2 * g * cd / rho) * pn) and show(-fc <= (2 * g * cd / rho) * pn)
        m = big * ct * pn / p**3
        with given(
            pn <= p**3 * pN,
            f <= big * pn,
            -f <= big * pn,
            s > 0,
            s <= ct / p**3,
            example=[*one, f == 0, s == 1],
        ):
            rate = show(f * s <= m, using=[s * f <= s * (big * pn), s * (big * pn) <= m]) and show(
                -f * s <= m, using=[s * (-f) <= s * (big * pn), s * (big * pn) <= m]
            )
            circuit = show(tp * m <= tp * big * ct * pN)
        return bracket and sized and rate and circuit


@theorem
def j1_the_remainder_moves_c_phi_and_i_by_p_to_the_n_per_circuit():
    """J1: the remainder of the normal form (1) of note 183, of order n chosen from N, moves C,
    phi and I by at most C_{d,N} p^N per circuit. It is H21's statement (N1, N2 of
    h21-return-map-differentiated, its two sorries) with the two checked steps above: the
    sizes of the rates that D gives, and the mean value inequality over the circuit. The
    readings are J1 (a) to (c) of the module docstring."""
    return (
        _h21_return_map.truncated_hamiltonian_is_polynomial_in_p_with_smooth_coefficients()
        and _h21_return_map.remainder_has_c9_bounds_in_unscaled_inner_and_scaled_outer_variables()
        and a_rate_of_at_most_m_moves_a_quantity_by_at_most_m_theta()
        and the_remainder_moves_a_slow_quantity_by_p_to_the_n_over_a_circuit()
    )


# ---- J4: the sizes on a circuit of the setting S(M) (2026-12-18) -------------------------


@theorem
def the_inner_spin_is_one_up_to_order_p_squared():
    """J4: S^2 = I^2 (1 - e^2) with |I - 1| <= u, 0 <= e <= u and u <= 1/2 give |S - 1| <= 4 u.
    With u = M p^2 this is |s| = 1 + O(p^2), and |s| <= 3/2 once 8 M p^2 <= 1."""
    s, i, e, u = unknown("S"), unknown("I"), unknown("e"), unknown("u")
    with given(
        s >= 0,
        u >= 0,
        u <= exact("1/2"),
        i - 1 <= u,
        1 - i <= u,
        e >= 0,
        e <= u,
        s**2 == i**2 * (1 - e**2),
        example=[s == 1, i == 1, e == 0, u == 0],
    ):
        return show(s - 1 <= 4 * u) and show(1 - s <= 4 * u)


@theorem
def j4_the_sizes_on_a_circuit_of_the_setting():
    """J4: |s| = 1 + O(p^2), b = O(p^2), a = I^2 fixed, H = sqrt K/p (1 + O(p^2)) and
    1/sqrt 6 <= |A| <= 1 - eps(d), on a circuit of the setting S(M). b and |A| are S(M) itself;
    |s| is checked above; a is fixed up to J1 at I; H is h22-spin's checked J2, with
    |pH/sqrt K - 1| <= (4 M m/(rho sqrt K) + m^2/(rho^2 K)) p^2, m = 3/2. The readings are J4
    of the module docstring. The constants depend on eps(d) (h22 J6)."""
    return (
        the_inner_spin_is_one_up_to_order_p_squared()
        and _h22_spin.the_spin_identity_in_the_scaled_ratio()
        and _h22_spin.the_outer_spin_ratio_is_one_up_to_order_p_squared()
        and _h22_spin.the_small_terms_are_order_p_squared()
        and j1_the_remainder_moves_c_phi_and_i_by_p_to_the_n_per_circuit()
    )


# ---- J5: the outer force, and the length of a circuit in chi (2026-12-18) ----------------


@theorem
def j3_the_in_plane_rate_and_omega():
    """J3, a named sorry (it was one in `h332_section_rates`; J5 uses it for Omega)."""
    return sorry(
        "J3: d(X,Y1)/dtheta = nu p^4 (F_I, G_I) + O(p^6) in-plane, and Omega = -2 a0 p^3 c W x^2 "
        "+ O(p^6), given c = O(p) (h22 sections 4 and 6)"
    )


_chi = unknown("chi")  # the outer clock of h22: dchi = (H/R^2) dt
_ang = unknown("theta")  # the outer angle in the frame
_om = unknown("Omega")  # g.f', any number at each moment, at most mO in size
_mo = unknown("mO")


@theorem
def the_outer_angle_runs_at_one_minus_omega():
    """J5, by `lasts`: if theta' = 1 - Omega in chi and |Omega| <= mO at every moment, then
    (1 - mO) chi <= theta <= (1 + mO) chi at every later chi of a motion that starts at
    theta = chi = 0. The rates of the two claims, Omega' = mO - Omega and mO + Omega, are not
    below zero."""
    return lasts(
        [(_chi, 1), (_ang, 1 - _om)],
        always=[],
        never_falls=[_ang - (1 - _mo) * _chi >= 0, (1 + _mo) * _chi - _ang >= 0],
        throughout=[_om <= _mo, _om >= -_mo],
    )


@theorem
def a_circuit_takes_chi_two_pi_up_to_two_m():
    """J5: (1 - m) chi <= 2 pi <= (1 + m) chi at the end of a circuit, with 0 <= m <= 1/2, gives
    |chi - 2 pi| <= 2 m (2 pi): chi = 2 pi (1 + O(p^4)) when m = O(p^4)."""
    chi, tp, m = unknown("chi"), unknown("2pi"), unknown("m")
    with given(
        tp > 0,
        m >= 0,
        m <= exact("1/2"),
        chi >= 0,
        (1 - m) * chi <= tp,
        tp <= (1 + m) * chi,
        example=[tp == 6, m == 0, chi == 6],
    ):
        return show(
            chi - tp <= 2 * m * tp, using=[chi * (1 - m) <= tp, m * (chi - tp) <= m * tp]
        ) and show(tp - chi <= 2 * m * tp)


@theorem
def omega_is_order_p_to_the_fourth():
    """J5: Omega = -2 a0 p^3 c W x^2 + e6 with |e6| <= c6 p^6 (J3), |c| <= M p, 0 <= W <= 2,
    0 <= x^2 <= 1 and p <= 1 give |Omega| <= (4 a0 M + c6) p^4."""
    names = ("Omega", "a0", "p", "c", "W", "x2", "e6", "c6", "M")
    om, a0, p, c, w, x2, e6, c6, mm = (unknown(n) for n in names)
    zero = [a0 == 1, p == 1, mm == 0, c6 == 0, c == 0, w == 0, x2 == 0, e6 == 0, om == 0]
    with given(
        a0 > 0,
        p > 0,
        p <= 1,
        mm >= 0,
        c6 >= 0,
        c <= mm * p,
        -c <= mm * p,
        w >= 0,
        w <= 2,
        x2 >= 0,
        x2 <= 1,
        e6 <= c6 * p**6,
        -e6 <= c6 * p**6,
        om == -2 * a0 * p**3 * c * w * x2 + e6,
        example=zero,
    ):
        cw = c * w * x2
        return show(
            om <= (4 * a0 * mm + c6) * p**4, using=[-cw <= 2 * mm * p, p**6 <= p**4]
        ) and show(-om <= (4 * a0 * mm + c6) * p**4, using=[cw <= 2 * mm * p, p**6 <= p**4])


@theorem
def j5_the_outer_force_and_the_length_of_a_circuit():
    """J5: the outer force is the gradient of the inner mean of Psi over rho, and the circuit
    takes chi = 2 pi (1 + O(p^4)). The force is H21's (the order counts of
    h21-equivariant-normal-form and N1 of h21-return-map-differentiated, which rest on their
    named sorries); the length is checked above from (E3) and J3's Omega (a named sorry). The
    readings are J5 (a) and (b) of the module docstring."""
    return (
        _h21_normal_form.h21_order_counts()
        and _h21_return_map.truncated_hamiltonian_is_polynomial_in_p_with_smooth_coefficients()
        and j3_the_in_plane_rate_and_omega()
        and omega_is_order_p_to_the_fourth()
        and the_outer_angle_runs_at_one_minus_omega()
        and a_circuit_takes_chi_two_pi_up_to_two_m()
    )


@theorem
def h332_section_rates():
    """D0 C = O(p^4) and D0 phi = C - sigma p + O(p^3), with c = O(p) and no bound on v.

    Shown: the exact algebra, the two circle-mean identities, the size bookkeeping, and since
    2026-12-18 J1, J4 and J5 from H21's sorries, J3 and checked steps (module docstring).
    Not shown: the named joins J2 and J3.
    """
    return (
        the_frozen_torque_has_zero_circle_mean()
        and the_slope_of_C_in_H_is_exact()
        and C_equals_c_times_s_plus_a_small_term()
        and the_slope_prefactor_has_no_v_in_it()
        and the_circular_quadrupole_torque_is_proportional_to_x_y()
        and the_frame_term_has_circle_mean_one_half()
        and the_inertial_apsidal_rate_is_a_rotation_at_three_eighths()
        and the_two_constants_agree()
        and the_bound_on_c_closes_by_bootstrap()
        and the_circuit_budget_for_C_is_p_to_the_fourth()
        and the_remainder_of_one_is_negligible_in_both_rows()
        and the_phi_row_error_terms_are_p_cubed()
        and j1_the_remainder_moves_c_phi_and_i_by_p_to_the_n_per_circuit()
        and sorry(
            "J2: dH/dt = d_theta <Psi>/rho, <Psi> the circular quadrupole mean, with relative error O(p^4) (octupole x b, b^2, hexadecapole), no relative O(p^2) term that is not a multiple of x y W"
        )
        and j3_the_in_plane_rate_and_omega()
        and j4_the_sizes_on_a_circuit_of_the_setting()
        and j5_the_outer_force_and_the_length_of_a_circuit()
    )
