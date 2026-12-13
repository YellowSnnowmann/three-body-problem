from chemlean import *

# Lemma r2-g1-drift-scaling-general-range.  See the .md beside this file.
#
# This program checks only SCALAR arithmetic. Notation: y = S~^(-1/2) with S~ = S / a0, so
# 1/S~ = y^2. rho >= 1 stands for max(1, (H+1)/5) where |h0| <= H in normalised units, and the
# size condition is S~ >= 10^12 rho^2, that is rho * y <= 10^-6.
#
# Joins by reading, NOT checked here (each named sorry below, or a hand join in the .md):
#  J1. Newton's equations are invariant under x -> x/a0, t -> t / sqrt(a0^3 / GM) (hand).
#  J2. note 87 section 2 force bounds, used as given, with the element box replaced by
#      "a <= 2" only (they need r <= 2a <= 4 and nothing else). See sorry
#      note_87_section_2_bounds_use_only_r_le_4.
#  J3. note 18 sections 2 and 3 bounds on M, W1 (read in full here). See sorry
#      note_18_primitive_bounds_have_no_eccentricity_factor.
#  J4. Lemma I of the s1 leaf (outer integrals), by hand there. Only its scalar steps are
#      re-checked here, with lam = |Lambda - 1| S <= 26 rho^2 in place of 26.
#  J5. The first-failure (bootstrap) argument and the averaging chain (md sections 3 and 4).

y = unknown("y", above=0)
rho = unknown("rho")
W = unknown("W", above=0)
v0 = unknown("v0", above=0)
vr = unknown("vr", above=0)
I2 = unknown("I2", above=0)

SMALL = exact("1/1000000")  # rho * y <= 10^-6


@theorem
def kepler_scaling_fixes_the_acceleration_scale():
    """With T0^2 GM = a0^3, a length a0 and time T0 give a0 / T0^2 = GM / a0^2. So Newton's law keeps its form."""
    a0 = unknown("a0", above=0)
    GM = unknown("GM", above=0)
    T0 = unknown("T0", above=0)
    with given(T0**2 * GM == a0**3, example=[a0 == 1, GM == 1, T0 == 1]):
        return show(a0 * a0**2 == GM * T0**2)


@theorem
def physical_spin_term_from_normalised_term():
    """Gam_n = (T0/a0^2)(a0^3/T0) Gam = a0 Gam (s0 and dt/R^3 rescaled); A = Gam_n * a0^4/T0^2 = GM a0^2 Gam."""
    a0 = unknown("a0", above=0)
    GM = unknown("GM", above=0)
    T0 = unknown("T0", above=0)
    Gam = unknown("Gam")
    with given(T0**2 * GM == a0**3, example=[a0 == 1, GM == 1, T0 == 1, Gam == 1]):
        lhs = (T0 / a0**2) * (a0**3 / T0) * Gam * (a0**4 / T0**2)
        return show(lhs * T0**2 == a0**5 * Gam and a0**5 * Gam == GM * a0**2 * Gam * T0**2)


@theorem
def energy_scale_conversion():
    """270 (normalised) -> 270 GM a0^2 / S^3 in physical units: (GM/a0) (a0/S)^3 = GM a0^2 / S^3."""
    a0 = unknown("a0", above=0)
    GM = unknown("GM", above=0)
    S = unknown("S", above=0)
    return show((GM / a0) * (a0 / S) ** 3 == GM * a0**2 / S**3)


@theorem
def perpendicular_speed_bound_has_no_eccentricity():
    """With u^2 = kappa (2/r - 1/a): r^2 u^2 <= kappa a for every r, a > 0. So r|u| <= sqrt(kappa a), e free."""
    r = unknown("r", above=0)
    a = unknown("a", above=0)
    k = unknown("k", above=0)
    u2 = unknown("u2", above=0)
    with given(a * r**2 * u2 == k * (2 * r * a - r**2), example=[r == 1, a == 1, k == 1, u2 == 1]):
        step = k * (a - r) ** 2 >= 0
        ident = a * (k * a - r**2 * u2) == k * (a - r) ** 2
        return show(r**2 * u2 <= k * a, using=[step, ident])


@theorem
def escape_leg_speed_drop_general_h():
    """No turn. W <= v0 and W v0 <= 2 y^2 + 52 rho^2 y^4 give W <= (3/2) y, for rho y <= 10^-6."""
    with given(rho >= 1, rho * y <= SMALL, W <= v0, W * v0 <= 2 * y**2 + 52 * rho**2 * y**4,
               example=[rho == 1, y == exact("1e-7"), W == exact("1e-9"), v0 == exact("1e-8")]):
        sq = W**2 <= W * v0
        small = 52 * rho**2 * y**4 <= exact("1/10") * y**2  # (rho y)^2 <= 10^-12
        return show(W**2 <= (3 * y / 2) ** 2, using=[sq, small])


@theorem
def return_leg_launch_speed_general_h():
    """A turn occurs, so v0^2 <= 2 y^2 + 52 rho^2 y^4, hence v0 <= (3/2) y."""
    with given(rho >= 1, rho * y <= SMALL, v0**2 <= 2 * y**2 + 52 * rho**2 * y**4,
               example=[rho == 1, y == exact("1e-7"), v0 == exact("1e-7")]):
        small = 52 * rho**2 * y**4 <= exact("1/10") * y**2
        return show(v0**2 <= (3 * y / 2) ** 2, using=[small])


@theorem
def return_leg_speed_drop_general_h():
    """vr^2 <= v0^2 + 104 rho^2 y^4 gives vr <= v0 + 11 rho y^2, so W = v0 + vr <= 3.2 y."""
    with given(
        rho >= 1,
        rho * y <= SMALL,
        v0 <= 3 * y / 2,
        vr**2 <= v0**2 + 104 * rho**2 * y**4,
        example=[rho == 1, y == exact("1e-7"), v0 == exact("1e-7"), vr == exact("1e-7")],
    ):
        sq = (v0 + 11 * rho * y**2) ** 2 >= v0**2 + 104 * rho**2 * y**4
        tiny = 11 * rho * y**2 <= exact("1/50") * y  # rho y <= 10^-6
        return show((v0 + 11 * rho * y**2) ** 2 >= vr**2 and v0 + (v0 + 11 * rho * y**2) <= exact("16/5") * y,
                    using=[sq, tiny])


@theorem
def angular_integral_bound_general_h():
    """I2 (1 - 26 rho^2 y^2) <= W <= 3.2 y gives I2 <= 3.3 y."""
    with given(rho >= 1, rho * y <= SMALL, I2 * (1 - 26 * rho**2 * y**2) <= W, W <= exact("16/5") * y,
               example=[rho == 1, y == exact("1e-7"), I2 == exact("1e-7"), W == exact("1e-7")]):
        slack = I2 * (1 - 26 * rho**2 * y**2) >= I2 * exact("99/100")
        return show(I2 <= exact("33/10") * y, using=[slack])


@theorem
def energy_drift_constant_general_h():
    """|h| <= 5 rho gives 64 y^6 + 200 y^6 + 300 (5 rho) y^6 (3.3 y) <= 270 y^6."""
    with given(rho >= 1, rho * y <= SMALL, I2 <= exact("33/10") * y,
               example=[rho == 1, y == exact("1e-7"), I2 == exact("1e-7")]):
        x3 = y**6
        step = 300 * 5 * rho * x3 * I2 <= 300 * 5 * rho * x3 * exact("33/10") * y
        small = 300 * 5 * rho * exact("33/10") * y <= 6  # rho y <= 10^-6
        return show(64 * x3 + 200 * x3 + 300 * 5 * rho * x3 * exact("33/10") * y <= 270 * x3, using=[step, small])


@theorem
def a_stays_below_one_and_a_tenth_of_a_percent():
    """With eps0 = -kappa/2 and |eps - eps0| <= 270 y^6: a = kappa/(2|eps|) <= 1.0001 if 540 y^6 <= kappa/10^4."""
    k = unknown("k", above=0)
    big = unknown("big", above=0)  # |eps|
    with given(k <= 1, y**2 <= 4 * k * exact("1e-12"), big >= k / 2 - 270 * y**6,
               example=[k == 1, y == exact("1e-7"), big == 1]):
        y6 = y**6 <= 64 * k**3 * exact("1e-36")
        low = 540 * y**6 <= k * exact("1e-4")
        # 2 big >= k - 540 y^6 >= k (1 - 10^-4): a = k/(2 big) <= 1/(1 - 10^-4) <= 1.0001
        return show(2 * big * exact("10001") >= k * exact("10000"), using=[y6, low])


@theorem
def spin_remainder_budget_per_unit_s0():
    """rho1 <= 7920 y^5 + 3.04e5 y^6 <= 7921 y^5 for y <= 10^-6 (T1 term plus the M, W1 terms)."""
    with given(y <= exact("1e-6"), example=[y == exact("1e-7")]):
        return show(7920 * y**5 + exact("304000") * y**6 <= 7921 * y**5)


@theorem
def spin_remainder_budget_small_kappa():
    """sk = sqrt(kappa) <= 1 and y <= 2e-6 sk (that is y^2 <= 4 kappa 10^-12). Then the M and W1 costs
    24000 y^6/sk (m' term 23600/sk, w1 term 240/sk) and the D1 cost 41700 y^9/sk^2 together stay below y^5."""
    sk = unknown("sk", above=0)
    with given(sk <= 1, y <= 2 * exact("1e-6") * sk, example=[sk == 1, y == exact("1e-7")]):
        a1 = 24000 * y**6 <= 24000 * y**5 * 2 * exact("1e-6") * sk
        a2 = 41700 * y**9 <= 41700 * y**5 * (2 * exact("1e-6") * sk) ** 2 * y**2
        b2 = y**2 <= 4 * exact("1e-12") * sk**2
        return show(24000 * y**6 / sk + 41700 * y**9 / sk**2 <= y**5, using=[a1, a2, b2])


@theorem
def spin_remainder_total_for_s0_at_most_one():
    """|rho| <= 7921 y^5 |s0| + 25091 y^6 <= 7950 y^5 for |s0| <= 1 and y <= 10^-6."""
    s0 = unknown("s0", above=0)
    with given(y <= exact("1e-6"), s0 <= 1, example=[y == exact("1e-7"), s0 == 1]):
        return show(7921 * y**5 * s0 + 25091 * y**6 <= 7950 * y**5)


@theorem
def tidal_spin_integral_bound():
    """15 mu * (1/2) |s0| e0^2 * 3.3 y^3 = 24.75 mu e0^2 |s0| y^3 <= 24.75 |s0| y^3 for mu, e0^2 <= 1."""
    mu = unknown("mu", above=0)
    e2 = unknown("e2", above=0)
    s0 = unknown("s0", above=0)
    with given(mu <= 1, e2 <= 1, example=[mu == 1, e2 == 1, s0 == 1]):
        return show(15 * mu * exact("1/2") * s0 * e2 * exact("33/10") * y**3 <= exact("99/4") * s0 * y**3)


s0 = unknown("s0", above=0)
x = unknown("x")
s = unknown("s", above=0)


@theorem
def sqrt_lower_bound():
    """s^2 = s0^2 + x with |x| <= s0^2/2 gives s >= s0 + x/(2 s0) - x^2/(2 s0^3)."""
    with given(s**2 == s0**2 + x, x >= -(s0**2) / 2, x <= s0**2 / 2,
               example=[s0 == 1, x == 0, s == 1]):
        c = s0 + x / (2 * s0) - x**2 / (2 * s0**3)
        t = x / s0**2
        poly = s0**2 * t**2 * (exact("3/4") + t / 2 - t**2 / 4) >= 0
        ident = s**2 - c**2 == s0**2 * t**2 * (exact("3/4") + t / 2 - t**2 / 4)
        pos = c <= s or c <= 0
        return show(s >= c, using=[poly, ident, pos])


@theorem
def spin_floor_error_for_s0_at_least_y():
    """|s0| >= y, |s0| <= 1, |x| <= 25 y^3 |s0| and |rho| <= 7921 y^5 |s0| + 25091 y^6 give
    |rho|/(2 s0) + x^2/(2 s0^3) <= 17000 y^5."""
    with given(y <= exact("1e-6"), s0 >= y, s0 <= 1, example=[y == exact("1e-7"), s0 == 1]):
        # y^6 <= y^5 s0, so 25091 y^6/(2 s0) <= 12546 y^5.  x^2/(2 s0^3) <= 625 y^6 s0^2/(2 s0^3) <= 313 y^5.
        a1 = 25091 * y**6 <= 25091 * y**5 * s0
        a2 = 625 * y**6 * s0**2 <= 625 * y**5 * s0**3
        lin = (7921 * y**5 * s0 + 25091 * y**6) <= (7921 + 25091) * y**5 * s0
        return show(
            (7921 * y**5 * s0 + 25091 * y**6) / 2 + 625 * y**6 * s0**2 / 2 <= exact("17000") * y**5 * s0,
            using=[a1, a2, lin],
        )


@theorem
def no_collision_floor():
    """|s0| >= 320 y^3 gives 24.8 y^3 |s0| + 25091 y^6 <= |s0|^2 / 2, so |x| <= s0^2/2 on the excursion."""
    y3 = unknown("y3", above=0)
    with given(s0 >= 320 * y3, example=[y3 == exact("1e-18"), s0 == 1]):
        return show(exact("248/10") * y3 * s0 + 25091 * y3**2 <= s0**2 / 2)


@theorem
def eccentricity_cap_persists():
    """e0 <= 1 - eta means q0 = 1 - e0^2 >= 2 eta - eta^2. If the spin drift costs at most eta/5 in q, then
    q >= eta - eta^2/4, i.e. e <= 1 - eta/2."""
    eta = unknown("eta", above=0)
    q0 = unknown("q0")
    q = unknown("q")
    drop = unknown("drop", above=0)
    with given(eta <= 1, q0 >= 2 * eta - eta**2, drop <= eta / 5, q * exact("10001") >= (q0 - drop) * exact("10000"),
               example=[eta == 1, q0 == 1, q == 1, drop == exact("1/10")]):
        return show(q >= eta - eta**2 / 4)


@theorem
def eccentricity_threshold_arithmetic():
    """w = y^3 / sqrt(kappa) <= eta/1000 gives 24.8 w + 25091 w^2 <= eta/5 (the drop in 1 - e^2)."""
    eta = unknown("eta", above=0)
    w = unknown("w", above=0)
    with given(eta <= 1, w <= eta / 1000, example=[eta == 1, w == exact("1/1000")]):
        sq = w**2 <= w * eta / 1000
        return show(exact("248/10") * w + 25091 * w**2 <= eta / 5, using=[sq])


@theorem
def spin_floor_from_eccentricity_cap():
    """e0 <= 1 - eta gives |s0|^2 = kappa (1 - e0^2) >= kappa eta (a0 = 1, eta <= 1)."""
    eta = unknown("eta", above=0)
    k = unknown("k", above=0)
    e0 = unknown("e0", above=0)
    with given(eta <= 1, e0 <= 1 - eta, example=[eta == exact("1/2"), k == 1, e0 == exact("1/2")]):
        return show(k * (1 - e0**2) >= k * eta)


@theorem
def note_87_section_2_bounds_use_only_r_le_4():
    """Estimates T, s', T1, U, Lambda, Psi* of note 87 section 2 need r <= 4 and R >= S, not the box in e."""
    return sorry(
        "note 87 section 2 constants (12, 48, 300, 60, 26, 32, 300) quoted. Hand check that each is "
        "derived from r <= 2a <= 4 alone (the only e-dependent inputs are r >= .025 and |u| <= 20, used "
        "only in |eps'|, |b'|, which Theorem A and the bootstrap here do not need)"
    )


@theorem
def note_18_primitive_bounds_have_no_eccentricity_factor():
    """|M| <= 3a^2, |M'| <= 72 a^2 delta, |W1| <= 10 a^(7/2)/sqrt(kappa), |W1' - (qq - M)| <= 420 a^(7/2) delta/sqrt(kappa)."""
    return sorry(
        "note 18 sections 2 and 3 read in full; the identity D P = (1-h)(qq - M) is checked by "
        "b_kepler_mean.chem.py (run: ok), but the product-rule bounds of section 3 are by hand there "
        "and not recomputed here"
    )


@main
def show_it():
    print("scalar arithmetic of r2-g1-drift-scaling-general-range checked")
