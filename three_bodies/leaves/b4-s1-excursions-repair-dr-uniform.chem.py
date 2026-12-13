"""Leaf b4-s1-excursions-repair-dr-uniform: scalar algebra of DR uniform in the turn radius B,
over one excursion and over the true final leg, with the loss and the one-trip threshold.

This is the repair of `b4-s1-excursions-dr-uniform.chem.py` (which carried the `sorry`
`two_sided_spin_sharpness_H3`). Three changes versus it:
  * the sharpness theorem H3 is off the path of the upper bound, the loss and the threshold; it is
    dropped, so this program has no `sorry`;
  * the spin constant is built from the *spin-force* coefficient CF in |s'| <= CF/R^3, with
    CF = C1 r_+^2 (two powers of r, r_+ = 2 a_hi), not C1 r_+ (one power);
  * the axis bound is checked *for real*: the previous version's `axis_drift_bound` returned the
    identity `X == X` and proved nothing. Here it shows |a - a0| <= 2 a_hi^2 deps / kappa from
    the exact identity and the two one-sided inequalities (two cases).

Notation. y = S^(-1/2), so S^(-3/2) = y^3 and S^(-3) = y^6. S is the section radius, the same at
launch and at re-entry (by reading LEAF_B.md). The constants carry the general-mass tidal factors
of b4-s1-excursions-repair-source-inputs s.5-6: |T| <= C1 r/R^3 with C1 = 2 m3/s^3,
|Psi*| <= C4 r^2/R^3 with C4 = m3/s^3, |grad_Y Psi*| <= C5 r^2/R^4 with C5 = 3 m3/s^4, s = 1-theta
and r <= theta R. Nothing here depends on the turn radius B, the launch speed v0, the outer energy,
the elapsed time or the trip index.

Joins made by reading, NOT checked here (see the .md beside this file): Input C (multivariable
calculus: the chain rule, the product rule, the FTC on a segment, and Taylor's theorem with
integral remainder) gives the field-derivative norms, the tidal bounds and the outer remainder;
Input C plus the Kepler/Osculating identities give eps = -kappa/(2a) and |s|^2 = kappa a (1-e^2);
Lemma I (the radial clock R'' = -Lambda/R^2 with Lambda > 0, the speed drop W <= 3.2 y) is a hand
proof; and the vector-to-magnitude step is the reverse triangle inequality plus the FTC.
chemlean has no reals beyond the rationals, no vectors or matrices, no integrals and no limits, so
none of these can be stated, let alone checked, in a program; that is the precise obstruction to a
strict closure, and it is written out in the .md.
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
CF = unknown("CF", above=0)  # |s'| <= CF / R^3 (the spin-force coefficient)
Cs = unknown("Cs", above=0)
Ca = unknown("Ca", above=0)
CL = unknown("CL", above=0)
j = unknown("j", above=0)
Loss = unknown("Loss", above=0)
J0 = unknown("J0")
J2 = unknown("J2")
m3 = unknown("m3", above=0)
theta = unknown("theta")
s = unknown("s", above=0)  # s = 1 - theta, the tidal gap fraction
C1 = unknown("C1", above=0)
C4 = unknown("C4", above=0)
C5 = unknown("C5", above=0)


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
    """REAL check (the previous version proved X == X): from kappa (a - a0) = 2 a a0 (eps - eps0),
    a, a0 <= ahi and |eps - eps0| <= deps, both kappa (a - a0) <= 2 ahi^2 deps and
    kappa (a0 - a) <= 2 ahi^2 deps hold; so |a - a0| <= 2 ahi^2 deps / kappa =: da."""
    with given(
        2 * a * e == -kappa,
        2 * a0 * e0 == -kappa,
        a <= ahi,
        a0 <= ahi,
        e - e0 <= deps,
        e0 - e <= deps,
        kappa > 0,
        a > 0,
        a0 > 0,
        deps >= 0,
        example=[kappa == 2, a == 1, a0 == 2, e == -1, e0 == exact("-1/2"), ahi == 2, deps == 1],
    ):
        prod = show(a * a0 <= ahi**2)
        first = show(a - a0 <= 2 * ahi**2 * deps / kappa, using=[prod])
        second = show(a0 - a <= 2 * ahi**2 * deps / kappa, using=[prod])
        return first and second


@theorem
def axis_stays_bounded():
    """a(t) <= a_hi is not circular on the shrunk interval. If deps <= kappa/(4 a0) then
    eps(t) <= eps0 + deps < 0, so the pair stays bound and a(t) <= 2 a(t0); with the shrunk
    interval a0 + 2 a0 <= a_hi this gives a(t) <= a_hi. (The shrunk interval is the one the
    parent r2-g1-drift-uniform-S-star s.1 uses; without it a0 near a_hi only gives a(t) <= 2 a0.)"""
    with given(
        2 * a * e == -kappa,
        2 * a0 * e0 == -kappa,
        e - e0 <= deps,
        4 * a0 * deps <= kappa,
        2 * a0 <= ahi,
        example=[kappa == 4, a == 1, a0 == 1, e == -2, e0 == -2, deps == 1, ahi == 2],
    ):
        e_neg = show(e <= e0 + deps)
        e_bound = show(e <= -kappa / (4 * a0))
        return show(a <= 2 * a0, using=[e_neg, e_bound]) and show(a <= ahi)


@theorem
def axis_drift_bound_no_circle():
    """On the whole admitted set, not only the shrunk interval. If deps <= kappa/(4 a0) then
    axis_stays_bounded gives a <= 2 a0, so a a0 <= 2 a0^2 <= 2 ahi^2 and the exact identity gives
    |a - a0| <= 4 ahi^2 deps / kappa. So DR holds with C_a = 4 ahi^2 C_eps / kappa when the
    launched axis a0 is anywhere in [a_lo, a_hi] (a factor 2 over the shrunk-interval constant).
    This removes the imprecision of the previous version, which claimed the shrunk interval was
    not needed while only proving a <= 2 a0."""
    with given(
        2 * a * e == -kappa,
        2 * a0 * e0 == -kappa,
        a <= 2 * a0,
        a0 <= ahi,
        e - e0 <= deps,
        e0 - e <= deps,
        kappa > 0,
        a > 0,
        a0 > 0,
        deps >= 0,
        example=[
            kappa == 2,
            a == 2,
            a0 == 1,
            e == exact("-1/2"),
            e0 == -1,
            ahi == 1,
            deps == 1,
        ],
    ):
        prod = show(a * a0 <= 2 * ahi**2)
        first = show(a - a0 <= 4 * ahi**2 * deps / kappa, using=[prod])
        second = show(a0 - a <= 4 * ahi**2 * deps / kappa, using=[prod])
        return first and second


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
# 3. The spin drift ds: upper bound from |s'| <= CF / R^3 (corrected power of r).
# ---------------------------------------------------------------------------


@theorem
def spin_drift_upper():
    """| |s(t)| - |s(t0)| | <= |s(t) - s(t0)| <= int |s'| dt <= CF I3. With I3 <= 3.3 y^3 this is
    ds <= Cs y^3, Cs = (33/10) CF. Uniform in B, v0, outer energy, duration, trip index."""
    with given(
        ds <= CF * I3,
        exact("33/10") * y**3 >= I3,
        CF > 0,
        y > 0,
        example=[CF == 1, ds == 1, I3 == 1, y == 1],
    ):
        inner = CF * (exact("33/10") * y**3) >= CF * I3
        return show(ds <= exact("33/10") * CF * y**3, using=[inner])


@theorem
def spin_force_coefficient():
    """|s'| = |q x T| <= r |T| <= C1 r^2/R^3 (two powers of r). With r <= r_+ = 2 a_hi this is
    CF = C1 r_+^2 = 4 C1 a_hi^2. With C1 = 2 m3/s^3, s = 1 - theta, this is
    CF = 8 m3 a_hi^2/s^3. This is the correction of the sibling leaves' one-power r."""
    with given(
        C1 * (2 * ahi) ** 2 == CF,
        2 * m3 / s**3 == C1,
        example=[m3 == 1, s == exact("1/2"), ahi == 1, C1 == 16, CF == 64],
    ):
        return show(4 * C1 * ahi**2 == CF) and show(8 * m3 * ahi**2 / s**3 == CF)


@theorem
def spin_constant_box():
    """In the note-87 box CF = 48: Cs = (33/10) CF = 158.4 <= 160. This is the matched spin
    constant of the pointwise leaf (`ds <= 160 S^-3/2`)."""
    with given(
        CF == 48,
        Cs == exact("33/10") * CF,
        example=[CF == 48, Cs == exact("792/5")],
    ):
        return show(Cs <= 160)


# ---------------------------------------------------------------------------
# 4. The energy drift constant: the scalar combination behind C_eps.
# ---------------------------------------------------------------------------


@theorem
def energy_drift_constant():
    """|eps - eps0| <= 2 C4 r_+^2 S^-3 + C5 r_+^2 int|V|dt/R^4 with r_+ = 2 a_hi. With
    C4 = m3/s^3, C5 = 3 m3/s^4, s = 1 - theta, int|V|dt/R^4 <= 2 S^-3 (the radial part
    (2/3) S^-3 dominates the |h| part for large S), and the normalised box m3 <= 1, a_hi <= 2,
    theta <= 1/10 (so s >= 9/10), the S^-3 coefficient is at most C_eps = 270. This is the
    normalised constant of Theorem A."""
    with given(
        m3 > 0,
        m3 <= 1,
        ahi > 0,
        ahi <= 2,
        s >= exact("9/10"),
        m3 / s**3 == C4,
        3 * m3 / s**4 == C5,
        example=[
            m3 == 1,
            s == exact("9/10"),
            ahi == 2,
            exact("1000/729") == C4,
            exact("10000/2187") == C5,
        ],
    ):
        return show(2 * C4 * 4 * ahi**2 + C5 * 4 * ahi**2 * 2 <= 270)


@theorem
def crude_energy_bound():
    """Without Theorem A, |eps'| <= 240/R^3 (H1 of the source-inputs leaf) integrates with
    I3 <= 3.3 S^-3/2 to |eps - eps0| <= 240 * 3.3 S^-3/2 = 792 S^-3/2. So the crude route gives
    the task's stated exponent 3/2 on the axis too, at the cost of the constant 792."""
    depsc = unknown("depsc", above=0)
    with given(depsc == 240 * exact("33/10") * y**3, y > 0, example=[y == 1, depsc == 792]):
        return show(depsc <= 792 * y**3)


# ---------------------------------------------------------------------------
# 5. The loss  Loss = 2 smax ds + kappa d^2 da / alo^2  and its two parts.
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
    """ds <= Cs y^3, da <= Ca y^6, y <= 1 (S >= 1), CL = 2 smax Cs + kappa d^2 Ca / alo^2:
    Loss = 2 smax ds + kappa d^2 da / alo^2 <= CL y^3."""
    with given(
        smax >= 0,
        kappa > 0,
        d > 0,
        alo > 0,
        ds <= Cs * y**3,
        da <= Ca * y**6,
        y <= 1,
        y > 0,
        2 * smax * Cs + kappa * d**2 * Ca / alo**2 == CL,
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
            CL == 3,
        ],
    ):
        spin_part = show(2 * smax * ds <= 2 * smax * Cs * y**3)
        axis_part = show(kappa * d**2 * da / alo**2 <= kappa * d**2 * Ca * y**6 / alo**2)
        sixth_to_third = show(
            kappa * d**2 * Ca * y**6 / alo**2 <= kappa * d**2 * Ca * y**3 / alo**2
        )
        tot = 2 * smax * ds + kappa * d**2 * da / alo**2
        return show(tot <= CL * y**3, using=[spin_part, axis_part, sixth_to_third])


@theorem
def loss_below_quarter_margin():
    """With T = S^(3/2): Loss <= CL / T and T >= 4 CL / j give Loss <= j / 4. (T = S^(3/2) is
    increasing in S, so T >= 4 CL / j is S >= (4 CL / j)^(2/3): the stated threshold.)"""
    T = unknown("T", above=0)
    with given(
        CL > 0,
        j > 0,
        T > 0,
        Loss <= CL / T,
        T * j >= 4 * CL,
        example=[CL == 1, j == 4, Loss == exact("1/10"), T == 4],
    ):
        return show(Loss <= j / 4)


@theorem
def margin_from_drift():
    """J2 >= J0 - Loss and J0 >= j give J2 >= 3 j / 4 (indeed >= j/2)."""
    with given(j > 0, j <= J0, Loss >= 0, Loss <= j / 4, J0 - Loss <= J2):
        return show(3 * j / 4 <= J2) and show(j / 2 <= J2)


# ---------------------------------------------------------------------------
# 6. The explicit constants, matched to Theorem A (270 S^-3) and Lemma I (3.3 S^-1/2).
# ---------------------------------------------------------------------------


@theorem
def constants_matched():
    """Ceps = 270 (Theorem A), c = 33/10 (Lemma I):
    Ca = 2 ahi^2 * 270 / kappa;   Cs = (33/10) CF = (33/10) * 4 C1 ahi^2;
    CL = 2 smax Cs + kappa d^2 Ca / alo^2 = (33/5) smax * 4 C1 ahi^2 + 540 ahi^2 d^2 / alo^2."""
    with given(
        kappa > 0,
        smax >= 0,
        CF > 0,
        Ca == 2 * ahi**2 * exact("270") / kappa,
        Cs == exact("33/10") * CF,
        2 * smax * Cs + kappa * d**2 * Ca / alo**2 == CL,
        example=[
            kappa == 1,
            ahi == 1,
            d == 1,
            alo == 1,
            smax == 1,
            CF == 1,
            Ca == 540,
            Cs == exact("33/10"),
            exact("33/5") + 540 == CL,
        ],
    ):
        return show(exact("33/5") * smax * CF + 540 * ahi**2 * d**2 / alo**2 == CL)


@theorem
def count_matching():
    """The matched constants are exactly those of Theorem A (270) and Lemma I (3.3): the
    coefficients in CL are 33/5 = 2 * 33/10 (from Lemmas I) and 540 = 2 * 270 (from Theorem A)."""
    with given(
        example=[exact("33/5") == 2 * exact("33/10"), 540 == 2 * 270],
    ):
        return show(exact("33/5") == 2 * exact("33/10")) and show(540 == 2 * 270)


# ---------------------------------------------------------------------------
# 7. Assembly: DR uniform in B, the loss, the threshold, the re-entry margin.
# ---------------------------------------------------------------------------


@theorem
def dr_uniform_in_B():
    """DR, uniform in B. On the excursion and on the true final leg, with constants free of B,
    v0, outer energy, elapsed time and trip index: |a(t)-a(t0)| <= Ca S^-3 and
    | |s|(t) - |s|(t0) | <= Cs S^-3/2. Joined by reading from Input C (tidal bounds and the
    outer remainder), Lemma I (radial clock) and Theorem A (energy), through the scalar steps
    above."""
    return (
        axis_difference_identity()
        and axis_drift_bound()
        and axis_stays_bounded()
        and axis_drift_bound_no_circle()
        and clock_moment_from_I2()
        and radial_integral_finite_on_final_leg()
        and final_leg_speed_drop_bounded()
        and spin_drift_upper()
        and spin_force_coefficient()
        and spin_constant_box()
        and energy_drift_constant()
        and crude_energy_bound()
    )


@theorem
def dr_loss_and_threshold_assembly():
    """DR plus the loss and threshold: Loss <= CL S^-3/2 with CL = (33/5) smax CF + 540 ahi^2
    d^2/alo^2, and S >= (4 CL/j)^(2/3) gives J(t) >= 3 j / 4 at re-entry and on the final leg."""
    return (
        dr_uniform_in_B()
        and spin_square_loss()
        and inverse_axis_loss()
        and loss_coefficient()
        and constants_matched()
        and count_matching()
        and loss_below_quarter_margin()
        and margin_from_drift()
    )


# Prints:
#
#     DR uniform in B (repaired): scalar algebra checked, no sorry
#
@main
def show_it():
    print("DR uniform in B (repaired): scalar algebra checked, no sorry")
