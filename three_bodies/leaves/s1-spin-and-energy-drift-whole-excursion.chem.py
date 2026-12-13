from chemlean import *

# Lemma s1-spin-and-energy-drift-whole-excursion.  See the .md beside this file.
#
# This program checks only the SCALAR arithmetic of the proof. Notation: y = S^(-1/2),
# so 1/S = y^2. Normalised range of note 87 section 1: S >= 10^12, so y <= 10^-6.
#
# Joins by reading, NOT checked here (each is a hypothesis of a theorem below):
#  J1. R'' = -Lambda/R^2 with |Lambda - 1| <= 26/S while R >= S. (note 87 section 2)
#  J2. d(v^2/2) = Lambda d(1/R), hence |v^2 - v0^2 - 2(1/R - 1/S)| <= 52/S^2 per leg.
#  J3. the tidal potential bounds |Psi*| <= 32/R^3, |grad_Y Psi*| <= 300/R^4. (note 87 s.2)
#  J4. the averaging estimates of note 87 section 3 in terms of I2, I3, I4 and the
#      variation of R^-3 only.  Here I_k = integral of dt/R^k.
#  J5. |s0| >= 1/5, |s|^2 = |s0|^2 + A + rho with |rho| <= 10^5 y^5 (J4).

y = unknown("y", above=0)
W = unknown("W", above=0)
v0 = unknown("v0", above=0)
vr = unknown("vr", above=0)
I2 = unknown("I2", above=0)


@theorem
def escape_leg_speed_drop():
    """No turn: 0 <= W <= v0 and W v0 <= 2/S + 52/S^2 give W <= (3/2) y. Any v0 >= 0."""
    with given(y <= exact("1e-6"), W <= v0, W * v0 <= 2 * y**2 + 52 * y**4,
              example=[y == exact("1e-7"), W == exact("1e-9"), v0 == exact("1e-8")]):
        sq = W**2 <= W * v0  # W >= 0 times W <= v0
        small = 52 * y**4 <= exact("1/10") * y**2  # y^2 <= 10^-12
        # W^2 <= 2 y^2 + 0.1 y^2 <= (9/4) y^2 = ((3/2) y)^2
        return show(W**2 <= (3 * y / 2) ** 2, using=[sq, small])


@theorem
def return_leg_launch_speed():
    """A turn occurs, so v0^2 <= 2/S + 52/S^2; hence v0 <= (3/2) y."""
    with given(y <= exact("1e-6"), v0**2 <= 2 * y**2 + 52 * y**4,
              example=[y == exact("1e-7"), v0 == exact("1e-7")]):
        small = 52 * y**4 <= exact("1/10") * y**2
        return show(v0**2 <= (3 * y / 2) ** 2, using=[small])


@theorem
def return_leg_speed_drop():
    """Return: vr^2 <= v0^2 + 104/S^2 gives vr <= v0 + 11 y^2, so W = v0 + vr <= 3.2 y."""
    with given(
        y <= exact("1e-6"),
        v0 <= 3 * y / 2,
        vr**2 <= v0**2 + 104 * y**4,
        example=[y == exact("1e-7"), v0 == exact("1e-7"), vr == exact("1e-7")],
    ):
        sq = (v0 + 11 * y**2) ** 2 >= v0**2 + 104 * y**4  # 121 y^4 >= 104 y^4, cross term >= 0
        tiny = 11 * y**2 <= exact("1/50") * y  # y <= 10^-6
        return show((v0 + 11 * y**2) ** 2 >= vr**2 and v0 + (v0 + 11 * y**2) <= exact("16/5") * y,
                    using=[sq, tiny])


@theorem
def angular_integral_bound():
    """I2 = integral dw/Lambda <= W/(1 - 26/S) <= 3.3 y, when W <= 3.2 y."""
    with given(y <= exact("1e-6"), I2 * (1 - 26 * y**2) <= W, W <= exact("16/5") * y,
              example=[y == exact("1e-7"), I2 == exact("1e-7"), W == exact("1e-7")]):
        slack = I2 * (1 - 26 * y**2) >= I2 * exact("99/100")
        return show(I2 <= exact("33/10") * y, using=[slack])


@theorem
def energy_drift_constant():
    """|eps-eps0| <= 64 S^-3 + 300 (2/3 S^-3 + 5 S^-3 I2) <= 270 S^-3, for I2 <= 3.3 y."""
    with given(y <= exact("1e-6"), I2 <= exact("33/10") * y,
              example=[y == exact("1e-7"), I2 == exact("1e-7")]):
        x3 = y**6
        radial = 300 * exact("2/3") * x3  # 200 x3: int |v| dt/R^4 over two monotone legs
        tang = 300 * 5 * x3 * I2  # |h| <= 5, int dt/R^5 <= S^-3 I2
        step = tang <= 300 * 5 * x3 * exact("33/10") * y
        return show(64 * x3 + radial + 300 * 5 * x3 * exact("33/10") * y <= 270 * x3, using=[step])


s0 = unknown("s0", above=0)
s = unknown("s", above=0)
x = unknown("x")


@theorem
def sqrt_lower_bound():
    """s^2 = s0^2 + x with |x| <= s0^2/2 gives s >= s0 + x/(2 s0) - x^2/(2 s0^3)."""
    with given(s**2 == s0**2 + x, x >= -(s0**2) / 2, x <= s0**2 / 2,
              example=[s0 == 1, x == 0, s == 1]):
        c = s0 + x / (2 * s0) - x**2 / (2 * s0**3)
        # s^2 - c^2 = x^4/(4 s0^6) ... see md: s0^2 t^2 (3/4 + t/2 - t^2/4) with t = x/s0^2, >= 0
        t = x / s0**2
        poly = s0**2 * t**2 * (exact("3/4") + t / 2 - t**2 / 4) >= 0
        ident = s**2 - c**2 == s0**2 * t**2 * (exact("3/4") + t / 2 - t**2 / 4)
        pos = c <= s or c <= 0
        return show(s >= c, using=[poly, ident, pos])


@theorem
def spin_constant():
    """rho/(2 s0) with |rho| <= 1e5 y^5, s0 >= 1/5, plus the quadratic term, is <= 3e5 y^5."""
    with given(y <= exact("1e-6"), s0 >= exact("1/5"), example=[y == exact("1e-7"), s0 == 1]):
        lin = exact("100000") * y**5 / (2 * s0) <= exact("250000") * y**5
        # |x| <= |A| + |rho| <= 21 y^3 + 1e5 y^5 <= 22 y^3 ; x^2/(2 s0^3) <= 484 y^6 * 62.5
        quad = (22 * y**3) ** 2 / (2 * s0**3) <= exact("484") * y**6 * exact("125") / 2
        small = exact("484") * y**6 * exact("125") / 2 <= exact("50000") * y**5
        return show(
            exact("100000") * y**5 / (2 * s0) + (22 * y**3) ** 2 / (2 * s0**3) <= exact("300000") * y**5,
            using=[lin, quad, small],
        )


@theorem
def averaging_remainder_note_87_section_3():
    """H3: the |s|^2 remainder after averaging is <= 1e5 y^5 using only I2, I3, I4, |h| I2, TV(R^-3)."""
    return sorry(
        "note 87 section 3 (with note 18 tensors M, W1) re-read with I_k as the only outer inputs; "
        "not re-derived, note 18 sections 2-3 not read"
    )


@theorem
def quartic_equals_true_integral():
    """Corollary C: G(t) differs from the quartic in w by C y^5 for every v0 (note 87 s.4 with v0 W <= 5/S)."""
    return sorry("constants of note 87 section 4 not recomputed for v0 above 2/sqrt(S)")


@main
def show_it():
    print("scalar arithmetic of s1-spin-and-energy-drift-whole-excursion checked")
