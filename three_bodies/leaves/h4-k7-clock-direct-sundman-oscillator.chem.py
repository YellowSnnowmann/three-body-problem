"""Scalar and algebraic checks for h4-k7-clock-direct-sundman-oscillator.

The proof is the markdown beside this file.  This program checks the arithmetic and the
algebra of the clock theorem and nothing else: the exact constants, the forcing bound, the
clock error bound, the time bound, the turn integrals' arithmetic, the amplitude identity,
the polar-angle minimum and the hit test.  It states no sorry and imports no sibling leaf;
`--sorries` is empty.

chemlean has no integrals and no derivative of a function, so the calculus (the clock
inversion, Duhamel, the two integrations, the integrals over a turn, and the polar angle)
is a hand proof in the markdown.  Those are the only steps this program does not carry,
and they are named there.

Every number below is exact rational; no float and no measurement is used.
"""

from chemlean import *

C204 = exact("204/100")  # the bootstrap radius bound r < 2.04
F392 = exact("392/10")  # the forcing bound |f| < 39.2 lambda
LAM_MAX = exact("1/1000")  # lambda <= 1/1000
PI16 = exact("31416/10000")  # pi < 3.1416
T653 = exact("653/100")  # 6.53
S1008 = exact("1008/1000")  # r |u| < 1.008


# ---------------------------------------------------------------- 0. exact constants

assert 15 * C204 + C204**3 < F392, "15*2.04 + 2.04^3 = 39.089664 < 39.2"
assert exact("39089664/1000000") == 15 * C204 + C204**3
assert exact("1568/10") == 4 * F392 and 4 * F392 <= 157, "4*39.2 = 156.8 <= 157"
assert 2 * PI16 * (1 + F392 * LAM_MAX) < T653, "2*3.1416*(1+39.2/1000) < 6.53"
assert T653 < 7, "6.53 < 7"


# ---------------------------------------------------------------- 1. the forcing bound


@theorem
def forcing_bound_upper():
    """Bootstrap: |1 - rho| <= 15 lam, 0 < r <= 2.04, |B| <= lam r^2.  Then
    f = (1 - rho) r + r B <= 39.2 lam."""
    flam, rho, fr, Bf = (unknown(n) for n in ("flam", "rho", "fr", "Bf"))
    with given(
        flam >= 0,
        1 - rho <= 15 * flam,
        rho - 1 <= 15 * flam,
        fr > 0,
        fr <= C204,
        Bf <= flam * fr**2,
        -Bf <= flam * fr**2,
    ):
        f = (1 - rho) * fr + fr * Bf
        return show(
            f <= F392 * flam,
            using=[
                (15 * flam - (1 - rho)) * fr,
                (C204 - fr) * 15 * flam,
                fr * (flam * fr**2 - Bf),
                flam * (C204 - fr) * (C204**2 + C204 * fr + fr**2),
            ],
        )


@theorem
def forcing_bound_lower():
    """The same hypotheses give f >= -39.2 lam."""
    flam, rho, fr, Bf = (unknown(n) for n in ("flam", "rho", "fr", "Bf"))
    with given(
        flam >= 0,
        1 - rho <= 15 * flam,
        rho - 1 <= 15 * flam,
        fr > 0,
        fr <= C204,
        Bf <= flam * fr**2,
        -Bf <= flam * fr**2,
    ):
        f = (1 - rho) * fr + fr * Bf
        return show(
            -f <= F392 * flam,
            using=[
                (15 * flam - (rho - 1)) * fr,
                (C204 - fr) * 15 * flam,
                fr * (flam * fr**2 + Bf),
                flam * (C204 - fr) * (C204**2 + C204 * fr + fr**2),
            ],
        )


@theorem
def forcing_bound_is_below_39_089664():
    """(15 c + c^3) lam with c = 2.04 and lam <= 1/1000 is < 39.089664 lambda < 39.2 lambda."""
    flam, fc = unknown("flam"), unknown("fc")
    with given(
        flam > 0, flam <= LAM_MAX, fc > 0, fc <= C204, example=[flam == LAM_MAX, fc == C204]
    ):
        return show(
            (15 * fc + fc**3) * flam < F392 * flam, using=[flam * (F392 - (15 * C204 + C204**3))]
        )


# ---------------------------------------------------------------- 2. the clock error bound


@theorem
def clock_error_is_at_most_156_8_lambda():
    """|delta| <= 39.2 lam * int_0^tau |sin| <= 39.2 lam * 4 = 156.8 lam <= 157 lam."""
    elam, Eerr = unknown("elam"), unknown("Eerr")
    with given(elam >= 0, Eerr >= 0, Eerr <= 4 * F392 * elam):
        return show(Eerr <= 157 * elam, using=[157 * elam - Eerr])


# ---------------------------------------------------------------- 3. the time bound


@theorem
def total_time_of_one_turn_is_below_6_53():
    """0 <= lam <= 1/1000 and pi < 3.1416 give 2 pi (1 + 39.2 lam) < 6.53."""
    tlam, tpi = unknown("tlam"), unknown("tpi")
    with given(tlam >= 0, tlam <= LAM_MAX, tpi > 0, tpi < PI16, example=[tlam == 0, tpi == 3]):
        return show(2 * tpi * (1 + F392 * tlam) < T653, using=[PI16 - tpi])


@theorem
def clock_must_reach_a_full_turn():
    """7 = t(T*) and t(tau1) <= 2 pi (1 + 39.2 lam) < 6.53 < 7 with t increasing give T* > 2 pi."""
    t7, tbound = unknown("t7"), unknown("tbound")
    with given(t7 <= tbound, tbound < T653, example=[t7 == 6, tbound == 6]):
        return show(t7 < 7)


# ---------------------------------------------------------------- 4. the amplitude identity


@theorem
def amplitude_identity_from_rho_zero():
    """rho(0) = 1, i.e. 2 - usq r0 = r0, and the Lagrange identity y0^2 + s0^2 = r0^2 usq
    (y0 = q0.u0, s0 = q0 x u0) give (r0 - 1)^2 + y0^2 = 1 - s0^2."""
    r0, usq, y0, s0 = (unknown(n) for n in ("r0", "usq", "y0", "s0"))
    with given(r0 > 0, 2 - usq * r0 == r0, y0**2 + s0**2 == r0**2 * usq):
        return show((r0 - 1) ** 2 + y0**2 == 1 - s0**2)


@theorem
def lagrange_identity_in_the_plane():
    """(q.u)^2 + (q x u)^2 = |q|^2 |u|^2, an exact polynomial identity in the plane."""
    q1, q2, u1, u2 = (unknown(n) for n in ("q1", "q2", "u1", "u2"))
    with given(example=[q1 == 1, q2 == 2, u1 == 0, u2 == 3]):
        return show(
            (q1 * u1 + q2 * u2) ** 2 + (q1 * u2 - q2 * u1) ** 2 == (q1**2 + q2**2) * (u1**2 + u2**2)
        )


@theorem
def amplitude_is_at_most_one():
    """(r0 - 1)^2 + y0^2 = 1 - s0^2 gives s0^2 <= 1 and e0^2 = 1 - s0^2 <= 1."""
    e0sq, s0sq = unknown("e0sq"), unknown("s0sq")
    with given(e0sq == 1 - s0sq, e0sq >= 0, s0sq >= 0, example=[e0sq == 1, s0sq == 0]):
        return show(s0sq <= 1) and show(e0sq <= 1)


# ---------------------------------------------------------------- 5. the polar-angle minimum


@theorem
def amplitude_lower_bound_is_minus_e0():
    """k = 1 + a cos + b sin with a^2 + b^2 = e0^2 satisfies a cos + b sin >= -e0 for every
    angle: (a^2 + b^2)(c^2 + s^2) - (a c + b s)^2 = (a s - b c)^2 >= 0 gives
    (a c + b s)^2 <= e0^2, and a positive e0 turns that into a c + b s >= -e0."""
    ka, kb, ke0, kc, ks = (unknown(n) for n in ("ka", "kb", "ke0", "kc", "ks"))
    with given(
        ke0 > 0,
        ka**2 + kb**2 == ke0**2,
        kc**2 + ks**2 == 1,
        example=[ka == 1, kb == 0, ke0 == 1, kc == 1, ks == 0],
    ):
        return show((ka * kc + kb * ks) ** 2 <= ke0**2)


@theorem
def minimum_of_the_gap_is_attained():
    """At the opposite phase (c e0, s e0) = (-a, -b) the value is 1 - e0:
    (1 + a c + b s) e0 = e0 - e0^2."""
    kA, kB, kc, ks, ke0 = (unknown(n) for n in ("kA", "kB", "kc", "ks", "ke0"))
    with given(
        ke0 > 0,
        kA**2 + kB**2 == ke0**2,
        kc * ke0 == -kA,
        ks * ke0 == -kB,
        example=[kA == 1, kB == 0, ke0 == 1, kc == -1, ks == 0],
    ):
        return show((1 + kA * kc + kB * ks) * ke0 == ke0 - ke0**2)


@theorem
def minimum_of_the_gap_within_one_turn():
    """r* = k* + delta* with k* = 1 - e0 and delta* <= 157 lam give r* <= 1 - e0 + 157 lam."""
    rstar, kstar, dstar, me0, mlam = (
        unknown(n) for n in ("rstar", "kstar", "dstar", "me0", "mlam")
    )
    with given(rstar == kstar + dstar, kstar == 1 - me0, dstar <= 157 * mlam):
        return show(rstar <= 1 - me0 + 157 * mlam)


@theorem
def hit_test_contrapositive_axis_units():
    """If every gap stays >= d > 0 then the pair gap at t_m is >= d, and it is
    <= 1 - e0 + 157 lam.  So d <= 1 - sqrt(1 - |s0|^2) + 157 lam."""
    dhit, crstar, ce0, clam = (unknown(n) for n in ("dhit", "crstar", "ce0", "clam"))
    with given(dhit > 0, crstar >= dhit, crstar <= 1 - ce0 + 157 * clam):
        return show(dhit <= 1 - ce0 + 157 * clam)


# ---------------------------------------------------------------- 6. the turn-integral arithmetic
# The turn integrals themselves (int_0^{2 pi} k = 2 pi, int_0^{2 pi} |sin| = 4, and
# int_0^tau (1 - cos) = tau - sin tau <= 2 pi) are hand proofs in the markdown: chemlean has
# no integral.  The only number they leave is 4, and 4 * 39.2 = 156.8 is checked in section 0.


@theorem
def turn_integral_of_the_linear_combination():
    """int_0^{2 pi} (1 + a cos u + b sin u) du = 2 pi.  The antiderivative is
    F(u) = u + a sin u - b cos u; with sin(2 pi) = sin 0 = 0 and cos(2 pi) = cos 0 = 1,
    F(2 pi) - F(0) = 2 pi + a(s2 - s0) - b(c2 - c0) = 2 pi."""
    k_a, k_b, s2, s0, c2, c0, piv = (
        unknown(n) for n in ("k_a", "k_b", "s2", "s0", "c2", "c0", "piv")
    )
    with given(
        s2 == 0,
        s0 == 0,
        c2 == 1,
        c0 == 1,
        example=[k_a == 1, k_b == 1, piv == 6, s2 == 0, s0 == 0, c2 == 1, c0 == 1],
    ):
        return show((piv + k_a * s2 - k_b * c2) - (k_a * s0 - k_b * c0) == piv)


# Prints:
#
#     h4-k7-clock-direct-sundman-oscillator: scalar clock checks pass
#
@main
def main():
    print("h4-k7-clock-direct-sundman-oscillator: scalar clock checks pass")
