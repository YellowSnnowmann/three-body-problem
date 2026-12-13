"""Checks for H332: the two section rates of note 183 (2) (leaf h332).

Joins by reading (nothing here checks them, they are the named sorries at the
end): the normal form (1) of note 183 section 1 and the C^8 size of its
remainder (note 184 section 3); that dH/dt = d_theta <Psi>/rho with <Psi> the
circular quadrupole mean, up to relative O(p^4); the rate d(X,Y1)/dtheta =
nu p^4 (F_I, G_I) + O(p^6) in-plane; Omega = -2 a0 p^3 c W x^2 + O(p^6);
|s| = 1 + O(p^2); c = O(p). This file checks only exact algebra (the identity
for dC, the prefactor, the circle means) and the scalar inequalities of the
size bookkeeping in h332-section-rates.md. It proves no dynamics, and no float
run is used.
"""

from chemlean import *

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


@theorem
def h332_section_rates():
    """D0 C = O(p^4) and D0 phi = C - sigma p + O(p^3), with c = O(p) and no bound on v.

    Shown: the exact algebra, the two circle-mean identities, the size bookkeeping.
    Not shown: the named joins below.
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
        and sorry("J1: normal form (1) of note 183 section 1 with the C^8 remainder of note 184 section 3: after n is chosen from N, the remainder moves C and phi by at most C_{d,N} p^N per circuit")
        and sorry("J2: dH/dt = d_theta <Psi>/rho, <Psi> the circular quadrupole mean, with relative error O(p^4) (octupole x b, b^2, hexadecapole), no relative O(p^2) term that is not a multiple of x y W")
        and sorry("J3: d(X,Y1)/dtheta = nu p^4 (F_I, G_I) + O(p^6) in-plane, and Omega = -2 a0 p^3 c W x^2 + O(p^6), given c = O(p) (h22 sections 4 and 6)")
        and sorry("J4: |s| = 1 + O(p^2), b = O(p^2), a fixed, H = sqrt K/p (1 + O(p^2)), 1/sqrt 6 <= |A| <= 1 - eps(d) (h22 J6: no uniformity as |A| -> 1)")
        and sorry("J5: the outer force is the gradient of the inner mean of Psi over rho, and the circuit takes chi = 2 pi (1 + O(p^4))")
    )
