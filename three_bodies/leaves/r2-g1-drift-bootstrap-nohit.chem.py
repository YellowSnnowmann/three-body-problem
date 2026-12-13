"""Leaf r2-g1-drift-bootstrap-nohit: scalar steps of the first-failure bootstrap for g1-drift.

Hand joins (no program checks them; the markdown lists them with sources):
- The vector facts: eps' = u.T, s' = q x T, h' = Y x U, R'' = |h|^2/R^3 + N.Y''.
- The force bounds |T| <= 16 m3 r/R^3, |U| <= 12 m_tot r^2/R^4 (leaf s1-tidal-force-and-potential-bounds-general,
  hand proof, one named sorry there).
- Kepler facts for the osculating ellipse of the pair.
- The monotone-leg time integral (the Beta-type bound) is the named sorry `leg_time_integral`.
- The continuity (first failure) argument and extension of maximal solutions are by hand.
"""

from chemlean import *


@theorem
def eccentricity_from_spin_square():
    # 1 - e^2 >= eta - eta^2/4 gives e <= 1 - eta/2   (0 <= e, 0 < eta <= 1)
    e, eta = unknown("e"), unknown("eta")
    with given(e >= 0, eta > 0, eta <= 1, 1 - e**2 >= eta - eta**2 / 4):
        return show(e <= 1 - eta / 2)


@theorem
def launch_spin_square_floor():
    # e0 <= 1 - eta, 0 < eta <= 1 gives 1 - e0^2 >= 2 eta - eta^2 >= eta
    e, eta = unknown("e"), unknown("eta")
    with given(e >= 0, eta > 0, eta <= 1, e <= 1 - eta):
        return show(1 - e**2 >= 2 * eta - eta**2) and show(2 * eta - eta**2 >= eta)


@theorem
def required_shrink_factor():
    # The target 1-e^2 >= eta - eta^2/4 needs only 3/4 of the launch value 2 eta - eta^2.
    eta = unknown("eta")
    with given(eta > 0, eta <= 1):
        return show(eta - eta**2 / 4 <= (3 / 4) * (2 * eta - eta**2))


@theorem
def spin_and_axis_factor():
    # (1 - 1/20)^2 * (1 / (1 + 1/9)) = 0.8122... >= 3/4
    x, y = unknown("x"), unknown("y")
    with given(x >= 0, x <= 1 / 20, y >= 0, y <= 1 / 9):
        return show((1 - x) ** 2 / (1 + y) >= 3 / 4)


@theorem
def spin_square_floor():
    # st >= (1-x) s0 >= 0 gives st^2 >= (1-x)^2 s0^2
    st, s0, x = unknown("st"), unknown("s0"), unknown("x")
    with given(x >= 0, x <= 1 / 20, s0 >= 0, st >= (1 - x) * s0):
        return show(st**2 >= (1 - x) ** 2 * s0**2)


@theorem
def eccentricity_closure():
    # st^2 >= (1-x)^2 s0^2, at <= (1+y) a0, s0^2 = kappa a0 f0
    # give st^2 >= (3/4) f0 kappa at, i.e. st^2 / (kappa at) >= (3/4) f0
    kappa, a0, at, y, x, f0, sq0, sqt = [
        unknown(n) for n in ("kappa", "a0", "at", "y", "x", "f0", "sq0", "sqt")
    ]
    with given(
        kappa > 0, a0 > 0, at > 0, at <= (1 + y) * a0, y >= 0, y <= 1 / 9, x >= 0, x <= 1 / 20,
        f0 >= 0, sq0 == kappa * a0 * f0, sqt >= (1 - x) ** 2 * sq0,
        example=[kappa == 1, a0 == 1, at == 1, y == 0, x == 0, f0 == 1, sq0 == 1, sqt == 1],
    ):
        step1 = show((1 - x) ** 2 >= 361 / 400)
        step2 = show(sqt >= (361 / 400) * kappa * a0 * f0)
        step3 = show(kappa * at <= (10 / 9) * kappa * a0)
        step4 = show(sqt >= (3 / 4) * f0 * (kappa * at))
        return step1 and step2 and step3 and step4 and show(sqt / (kappa * at) >= (3 / 4) * f0)


@theorem
def axis_drift_from_energy_drift():
    # a = -kappa/(2 eps): a - a0 = 2 a a0 (eps - eps0) / kappa   (eps, eps0 < 0)
    kappa, a, a0, e, e0 = [unknown(n) for n in ("kappa", "a", "a0", "e", "e0")]
    with given(kappa > 0, a > 0, a0 > 0):
        eps = -kappa / (2 * a)
        eps0 = -kappa / (2 * a0)
        return show(a - a0 == 2 * a * a0 * (eps - eps0) / kappa)


@theorem
def radial_acceleration_sign():
    # Lambda >= 1 - 4 h^2/(mt S) - 48 a^2/S^2. With mt S >= 16 h^2 and S >= 14 a the two losses are each at most 1/4,
    # so Lambda >= 1/2. Written without division.
    mt, S, hm, ah = [unknown(n) for n in ("mt", "S", "hm", "ah")]
    with given(mt > 0, S > 0, hm >= 0, ah > 0, mt * S >= 16 * hm**2, S >= 14 * ah):
        return show(4 * hm**2 <= (1 / 4) * (mt * S)) and show(48 * ah**2 <= (1 / 4) * S**2)


@theorem
def speed_square_lower_bound():
    # |R''| >= mt/(2 rho^2) on the leg gives v^2/2 >= (mt/2)(1/R - 1/B): the integral of 1/(2 rho^2) is 1/(2R) - 1/(2B)
    mt, R, B = [unknown(n) for n in ("mt", "R", "B")]
    with given(mt > 0, R > 0, B >= R):
        return show(mt * (1 / R - 1 / B) >= 0) and show(
            1 / R - 1 / B == (B - R) / (R * B)
        )


@theorem
def nearest_pair_and_hysteresis():
    # r < 2 ahi (r <= a(1+e) < 2a), other gap >= R - 2 ahi, R >= 2 ahi (1 + H), H >= 1:
    # other gap >= H * 2 ahi > H r / 1 >= r, so the pair is strictly nearest and no switch at ratio H fires.
    R, r, ahi, H = [unknown(n) for n in ("R", "r", "ahi", "H")]
    with given(ahi > 0, r >= 0, r < 2 * ahi, H >= 1, R >= 2 * ahi * (1 + H)):
        return show(R - 2 * ahi >= 2 * ahi * H) and show(R - 2 * ahi > H * r)


@theorem
def leg_time_integral():
    """On one monotone leg from R = S to the turn B (B = infinity allowed), with v^2 >= mt (1/R - 1/B),
    int dt / R^3 <= 9 S^(-3/2) / sqrt(mt). Substituting R = B x it is B^(-3/2) int_{S/B}^1 x^(-5/2) (1-x)^(-1/2) dx
    over sqrt(mt), and the Beta-type integral is bounded by hand (split at x = 1/2).
    """
    return sorry(
        "int_{x0}^1 x^(-5/2) (1-x)^(-1/2) dx <= 9 x0^(-3/2) for 0 < x0 <= 1 (hand: split at x = 1/2; float sup of the ratio is 2 sqrt2 / 3)"
    )


@theorem
def bootstrap_closure_scalars():
    return (
        eccentricity_from_spin_square()
        and launch_spin_square_floor()
        and required_shrink_factor()
        and spin_and_axis_factor()
        and spin_square_floor()
        and eccentricity_closure()
        and axis_drift_from_energy_drift()
        and radial_acceleration_sign()
    )
