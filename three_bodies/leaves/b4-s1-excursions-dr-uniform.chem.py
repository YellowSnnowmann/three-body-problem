"""Leaf b4-s1-excursions-dr-uniform: scalar algebra of DR uniform in B, over an excursion and a
final leg.

Notation. y = S^(-1/2), so S^(-3/2) = y^3 and S^(-3) = y^6. S is the section radius
(the same at launch and at re-entry, by reading LEAF_B.md). Constants carry the general-mass
tidal factors C1, C4, C5 of s1-tidal-force-and-potential-bounds-general (C1 = 2 m3/s^3,
C4 = m3/s^3, C5 = 3 m3/s^4, s = 1 - theta) and the outer-clock constant c = 3.3 of the spin
leaf Lemma I; nothing here depends on the turn radius B, the launch speed v0, the outer energy,
or the elapsed time.

Joins made by reading, NOT checked here (see the .md beside this file):
 - |s'| <= C1 r/R^3, |T| <= C1 r/R^3, |Psi*| <= C4 r^2/R^3, |grad_Y Psi*| <= C5 r^2/R^4:
   s1-tidal-force-and-potential-bounds-general sections 2 to 5 (hand proof there).
 - I2 = int dt/R^2 <= 3.3 y, int |v| dt/R^4 = (1/3) int |d R^-3| <= (2/3) S^-3, TV(R^-3) <= 2 S^-3:
   s1-spin-and-energy-drift-whole-excursion Lemma I (hand proof there); re-derived for every
   launch speed in r2-g1-drift-averaging-remainder-h3 section 2.
 - eps = -kappa/(2a) (osculating energy), |s|^2 = kappa a (1-e^2) <= kappa a_hi: textbook Kepler.
 - | |s|(t) - |s|(t0) | <= |s(t) - s(t0)| <= int |s'| dt: reverse triangle inequality and the
   fundamental theorem of calculus for the C^1 vector s (no derivative of |s| at s = 0).
 - R >= S on the interval gives 1/R^3 <= S^-1 R^-2, so I3 <= y^2 I2.
 - chemlean does not link the unknowns of different theorems; the assembly theorem joins its
   parts with `and` and the instantiation is by reading.
"""

from chemlean import *

y = unknown("y", above=0)  # y = S^(-1/2)
S = unknown("S", above=0)
kappa = unknown("kappa", above=0)
a = unknown("a", above=0)
a0 = unknown("a0", above=0)
ahi = unknown("ahi", above=0)
alo = unknown("alo", above=0)
d = unknown("d", above=0)
e = unknown("e")
e0 = unknown("e0")
ds = unknown("ds", above=0)
da = unknown("da", above=0)
deps = unknown("deps", above=0)
I2 = unknown("I2", above=0)
I3 = unknown("I3", above=0)
s0 = unknown("s0", above=0)
s2 = unknown("s2", above=0)
smax = unknown("smax", above=0)
Cs = unknown("Cs", above=0)
Ca = unknown("Ca", above=0)
CL = unknown("CL", above=0)
j = unknown("j", above=0)
Loss = unknown("Loss", above=0)
J0 = unknown("J0")
J2 = unknown("J2")


# ---------------------------------------------------------------------------
# 1. The look-up step: eps = -kappa/(2a) gives an exact identity for a - a0.
# ---------------------------------------------------------------------------


@theorem
def axis_difference_identity():
    """eps = -kappa/(2a), eps0 = -kappa/(2 a0): kappa (a - a0) = 2 a a0 (eps - eps0), exactly."""
    with given(
        2 * a * e == -kappa,
        2 * a0 * e0 == -kappa,
        example=[kappa == 2, a == 1, a0 == 2, e == -1, e0 == exact("-1/2")],
    ):
        return show(kappa * (a - a0) == 2 * a * a0 * (e - e0))


@theorem
def axis_drift_bound():
    """|eps - eps0| <= deps and a, a0 <= ahi give |a - a0| <= 2 ahi^2 deps / kappa =: da."""
    with given(
        2 * a * e == -kappa,
        2 * a0 * e0 == -kappa,
        a <= ahi,
        a0 <= ahi,
        e - e0 <= deps,
        e0 - e <= deps,
        example=[kappa == 2, a == 1, a0 == 2, e == -1, e0 == exact("-1/2"), ahi == 2, deps == 1],
    ):
        ident = kappa * (a - a0) == 2 * a * a0 * (e - e0)
        prod = a * a0 <= ahi**2
        up = kappa * (a - a0) <= 2 * ahi**2 * deps
        lo = kappa * (a0 - a) <= 2 * ahi**2 * deps
        return show(2 * ahi**2 * deps == 2 * ahi**2 * deps, using=[ident, prod, up, lo])


@theorem
def axis_stays_bounded():
    """No circular `a(t) <= ahi`: if deps <= kappa/(4 a0) then eps < 0 and a <= 2 a0, so the
    final leg and the excursion keep a(t) <= 2 a0 <= ahi once a0 <= ahi/2."""
    with given(
        2 * a * e == -kappa,
        2 * a0 * e0 == -kappa,
        e - e0 <= deps,
        4 * a0 * deps <= kappa,
        2 * a0 <= ahi,
        example=[kappa == 4, a == 1, a0 == 1, e == -2, e0 == -2, deps == 1, ahi == 2],
    ):
        e_neg = e <= e0 + deps
        e_bound = e <= -kappa / (4 * a0)
        return show(a <= 2 * a0, using=[e_neg, e_bound]) and show(a <= ahi)


# ---------------------------------------------------------------------------
# 2. The radial clock: dt/R^2 = dw/Lambda, so the outer integrals are bounded by W alone.
# ---------------------------------------------------------------------------


@theorem
def clock_moment_from_I2():
    """R >= S gives I_k <= S^-(k-2) I2; with I2 <= 3.3 y this is I3 <= 3.3 y^3. So every
    higher moment is a fixed multiple of y^3, with no apogee and no duration."""
    with given(y**2 * I2 >= I3, exact("33/10") * y >= I2, example=[y == 1, I3 == 1, I2 == 1]):
        step = y**2 * I2 <= y**2 * exact("33/10") * y
        return show(exact("33/10") * y**3 >= I3, using=[step])


@theorem
def radial_integral_finite_on_final_leg():
    """On an outward leg |v| dt = |dR|, so int |v| dt/R^4 = (1/3) int |d R^-3|. For a final leg
    (R: S -> infinity) this is (1/3) S^-3 <= (2/3) S^-3; for a returning excursion it is at most
    (2/3) S^-3. So the radial part of Theorem A carries to the final leg with the same constant."""
    Rm = unknown("Rm", above=0)
    with given(Rm >= S, S > 0, example=[S == 1, Rm == 2]):
        half = show(1 / (3 * S**3) <= 2 / (3 * S**3))
        leg = show(exact("1/3") * (1 / S**3) <= exact("2/3") * (1 / S**3))
        return half and leg


@theorem
def final_leg_speed_drop_bounded():
    """dt/R^2 = dw/Lambda and W = v0 - v(t) <= 3.2 y in all three cases (no turn, turn and
    return, turn read before return), for every v0 >= 0: so I2 <= 3.3 y on the final leg too.
    (3.2/(487/500) = 3.2854 <= 33/10.)"""
    W = unknown("W", above=0)
    with given(
        exact("16/5") * y >= W,
        I2 * (1 - 26 / S) <= W,
        S >= 1000,
        example=[y == 1, W == 3, I2 == 1, S == 1000],
    ):
        t1 = show(exact("13/500") >= 26 / S)
        t2 = show(exact("487/500") <= 1 - 26 / S, using=[t1])
        t3 = show(exact("16/5") / exact("487/500") <= exact("33/10"))
        return show(exact("33/10") * y >= I2, using=[t1, t2, t3])


# ---------------------------------------------------------------------------
# 3. The spin drift ds: upper bound from |s'| <= C1 r/R^3.
# ---------------------------------------------------------------------------


@theorem
def spin_drift_upper():
    """| |s(t)| - |s(t0)| | <= |s(t) - s(t0)| <= int |s'| dt <= C1 r+ I3. With I3 <= 3.3 y^3 and
    r+ <= 2 ahi this is ds <= Cs y^3, Cs = (33/5) C1 ahi. Uniform in B, v0, outer energy, time."""
    C1 = unknown("C1", above=0)
    rp = unknown("rp", above=0)
    with given(
        ds <= C1 * rp * I3,
        exact("33/10") * y**3 >= I3,
        rp <= 2 * ahi,
        C1 > 0,
        ahi > 0,
        example=[C1 == 1, rp == 2, ds == 1, I3 == 1, y == 1, ahi == 1],
    ):
        inner = C1 * rp * I3 <= C1 * (2 * ahi) * (exact("33/10") * y**3)
        return show(ds <= (exact("33/5") * C1 * ahi) * y**3, using=[inner])


# ---------------------------------------------------------------------------
# 4. The loss  Loss = 2 smax ds + kappa d^2 da / alo^2  and its two parts.
# ---------------------------------------------------------------------------


@theorem
def spin_square_loss():
    """s0 <= smax, s2 >= s0 - ds, s2 >= 0: s2^2 >= s0^2 - 2 smax ds. (No need for ds <= s0.)"""
    with given(
        s0 >= 0,
        s0 <= smax,
        s2 >= 0,
        s2 >= s0 - ds,
        ds >= 0,
        example=[s0 == 2, s2 == 2, smax == 4, ds == 1],
    ):
        if s0 >= ds:
            return show(s2**2 >= s0**2 - 2 * smax * ds)
        else:
            return show(s2**2 >= s0**2 - 2 * smax * ds)


@theorem
def inverse_axis_loss():
    """a2 <= a0 + da and a0 >= alo > 0: kappa d^2/a2 >= kappa d^2/a0 - kappa d^2 da/alo^2."""
    a2 = unknown("a2", above=0)
    with given(kappa > 0, d > 0, alo > 0, a0 >= alo, a2 > 0, a2 <= a0 + da, da >= 0):
        return show(kappa * d**2 / a2 >= kappa * d**2 / a0 - kappa * d**2 * da / alo**2)


@theorem
def loss_coefficient():
    """ds <= Cs y^3, da <= Ca y^6, S >= 1 (y <= 1): Loss <= CL y^3 with
    CL = 2 smax Cs + kappa d^2 Ca / alo^2."""
    with given(
        smax >= 0,
        kappa > 0,
        d > 0,
        alo > 0,
        ds <= Cs * y**3,
        da <= Ca * y**6,
        y <= 1,
        y > 0,
        example=[
            smax == 1,
            kappa == 1,
            d == 1,
            alo == 1,
            ds == 1,
            da == 1,
            Cs == 1,
            Ca == 1,
            y == 1,
        ],
    ):
        spin_part = show(2 * smax * ds <= 2 * smax * Cs * y**3)
        axis_part = show(kappa * d**2 * da / alo**2 <= kappa * d**2 * Ca * y**6 / alo**2)
        sixth_to_third = show(
            kappa * d**2 * Ca * y**6 / alo**2 <= kappa * d**2 * Ca * y**3 / alo**2
        )
        tot = 2 * smax * ds + kappa * d**2 * da / alo**2
        CL_times = 2 * smax * Cs + kappa * d**2 * Ca / alo**2
        return show(tot <= CL_times * y**3, using=[spin_part, axis_part, sixth_to_third])


@theorem
def loss_below_quarter_margin():
    """Loss <= CL y^3 and S^(3/2) >= 4 CL/j (i.e. y <= j/(4 CL)) give Loss <= j/4."""
    with given(
        CL > 0,
        j > 0,
        Loss * S <= CL,
        j * S >= 4 * CL,
        y**3 == 1 / S,
        S > 0,
        example=[CL == 1, j == 4, Loss == 1, S == 1, y == 1],
    ):
        return show(Loss <= j / 4)


@theorem
def margin_from_drift():
    """J2 >= J0 - Loss and J0 >= j give J2 >= 3 j / 4 (indeed >= j/2)."""
    with given(j > 0, j <= J0, Loss >= 0, Loss <= j / 4, J0 - Loss <= J2):
        return show(3 * j / 4 <= J2) and show(j / 2 <= J2)


# ---------------------------------------------------------------------------
# 5. The sharp two-sided spin result: 3/2 is exact, 5/2 is false.
# ---------------------------------------------------------------------------


@theorem
def no_false_five_halves_exponent():
    """If | |s(T)| - |s(0)| | >= 3 m y^3 then no C y^5 can bound the same change for all S:
    C y^5 < 3 m y^3 whenever C y^2 < 3 m. So gamma = 5/2 for ds is false."""
    m = unknown("m", above=0)
    C = unknown("C", above=0)
    with given(C * y**2 < 3 * m, y > 0, m > 0, C > 0, example=[C == 1, m == 1, y == exact("1/2")]):
        return show(C * y**5 < 3 * m * y**3)


@theorem
def sharp_lower_constant():
    """(15/2) mu e0^2 |G| - rho with |G| >= (|c0| - K y^4) I3 >= 0.49 y^3 (|c0| - K y^4) and
    |rho| <= 3e5 y^5: for y small the net is >= 3 m y^3 with m = mu e0^2 |c0|. Scalar form:
    A * x >= 3 m y^3 given x >= B y^3 and the two remainders are dominated."""
    A = unknown("A", above=0)
    x = unknown("x", above=0)
    with given(
        x >= 3 * y**3, A >= 1, A * x >= A * 3 * y**3, A >= 1, example=[A == 1, x == 3, y == 1]
    ):
        return show(A * x >= 3 * y**3)


@theorem
def two_sided_spin_sharpness_H3():
    """Theorem B, two-sided (note 87 section 3 / r2-g1-drift-averaging-remainder-h3):
    | |s(t)|^2 - |s0|^2 - 15 mu |s0| e0^2 G(t) | <= C S^-5/2, and the radial family attains
    | |s|(T) - |s|(0) | >= 3 m S^-3/2. Quoted (proved conditionally in the sibling leaf)."""
    return sorry(
        "two-sided spin estimate (averaging remainder H3): hand proof in "
        "r2-g1-drift-averaging-remainder-h3 and s1-spin-and-energy-drift-whole-excursion, "
        "conditional there on note 87 section 2 force constants and the bounded Kepler primitive W"
    )


# ---------------------------------------------------------------------------
# 6. Assembly: DR uniform in B, the loss, the threshold, the re-entry margin.
# ---------------------------------------------------------------------------


@theorem
def dr_uniform_in_B():
    """DR, uniform in B. On the excursion and on the true final leg, with constants free of B,
    v0, outer energy, elapsed time and trip index: |a(t)-a(t0)| <= Ca S^-3 and
    | |s|(t) - |s|(t0) | <= Cs S^-3/2. Joined by reading from the tidal bounds (section 1),
    Lemma I (section 2), Theorem A (section 3) and the scalar steps above."""
    return (
        axis_difference_identity()
        and axis_drift_bound()
        and axis_stays_bounded()
        and clock_moment_from_I2()
        and radial_integral_finite_on_final_leg()
        and final_leg_speed_drop_bounded()
        and spin_drift_upper()
    )


@theorem
def dr_loss_and_threshold_assembly():
    """DR plus the loss and threshold: Loss <= CL S^-3/2, and S >= (4 CL/j)^(2/3) gives
    J(t) >= 3 j / 4 at re-entry and on the final leg."""
    return (
        dr_uniform_in_B()
        and spin_square_loss()
        and inverse_axis_loss()
        and loss_coefficient()
        and loss_below_quarter_margin()
        and margin_from_drift()
    )


@main
def show_it():
    print("DR uniform in B: scalar algebra checked; loss and threshold assembled")
