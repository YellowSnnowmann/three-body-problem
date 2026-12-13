"""Leaf b4-s1-excursions-true-outer-clock: the scalar steps of the true outer clock.

Only scalar algebra is checked here. The analysis itself (the radial identity
R'' = |h|^2/R^3 - mt/R^2 + N.U, the reduced energy Phi = v^2/2 - gamma/R, the
clock identity dt/R^2 = -dv/(Lambda mt), the swept-angle bound Theta <= 2 pi,
and the ODE extension facts) is in the .md and stands as the read-only joins
J0-J3 there. The program has no `sorry`.

Every inequality is written without a division, so no denominator can vanish:
a bound `X <= c/S` is written `X*S <= c`.

Joins made by reading (no program checks them):
- J0: Y'' = -mt N/R^2 + U, |U| <= CU R^-4  =>  R'' = |h|^2/R^3 - mt/R^2 + N.U,
  h' = Y x U. One-line vector identities.
- J1: Theta = int |N'| dt = int d theta <= 2 pi < 7 for one excursion or final leg.
- J2: standard ODE smoothness/extension while the gaps stay bounded below.
- J3: Kepler elements of the inner pair (eps = -kappa/(2a), |s|^2 = kappa a (1-e^2)).

Sources (all read; see the .md header): r2-g1-drift-hyperbolic-and-no-return,
r2-g1-drift-averaging-remainder-h3, r2-g1-drift-bootstrap-nohit,
r2-g1-drift-h-and-outer-bound-uniform, m1o-reentry-same-pair-gap-floor. No paper.
"""

from chemlean import *


@theorem
def gamma_floor_case_A():
    """R'' <= -gamma/R^2 with gamma = mt - 4 Hh^2/S - CU/S^2, Hh = |h| bound.
    If 16 Hh^2 <= mt S and 4 CU <= mt S^2 then gamma >= mt/2, i.e.
    mt S^2 >= 8 Hh^2 S + 2 CU (multiplied by S^2)."""
    mt, S, Hh2, CU = [unknown(n) for n in ("mt", "S", "Hh2", "CU")]
    with given(mt > 0, S > 0, Hh2 >= 0, CU >= 0, 16 * Hh2 <= mt * S, mt * S**2 >= 4 * CU):
        a = show(8 * Hh2 * S <= mt * S**2 / 2)
        b = show(mt * S**2 / 2 >= 2 * CU)
        return a and b and show(mt * S**2 >= 8 * Hh2 * S + 2 * CU)


@theorem
def case_A_h_implies_kepler_threshold():
    """Case A (16 Hh^2 <= mt S) gives h^2 <= mt S/2: 2 Hh^2 <= mt S."""
    mt, S, Hh2 = [unknown(n) for n in ("mt", "S", "Hh2")]
    with given(mt > 0, S > 0, Hh2 >= 0, 16 * Hh2 <= mt * S):
        return show(2 * Hh2 <= mt * S)


@theorem
def case_B_h_lower():
    """Case B (16 Hh^2 >= mt S) gives |h|^2 >= mt S/16."""
    mt, S, Hh2 = [unknown(n) for n in ("mt", "S", "Hh2")]
    with given(mt > 0, S > 0, Hh2 >= 0, 16 * Hh2 >= mt * S):
        return show(16 * Hh2 >= mt * S)


@theorem
def launch_speed_square_bound():
    """Reduced energy: Phi(t0) = v0^2/2 - gamma/S <= eps (the apocentre value
    -gamma/B <= 0 is dropped), with 2 eps S <= gamma. Then v0^2 S <= 3 gamma."""
    v02, gamma, S, eps = [unknown(n) for n in ("v02", "gamma", "S", "eps")]
    with given(
        gamma > 0,
        S > 0,
        v02 >= 0,
        eps >= 0,
        2 * eps * S <= gamma,
        v02 * S - 2 * gamma <= 2 * S * eps,
    ):
        return show(v02 * S <= 3 * gamma)


@theorem
def speed_drop_amgm():
    """No-turn (escape) sub-case: dv = v0 - v_inf >= 0 and dv(v0+v_inf)S <= 2 gamma.
    Then dv^2 S <= dv(v0+v_inf) S <= 2 gamma (since dv <= v0+v_inf)."""
    v0, vinf, dv, gamma, S = [unknown(n) for n in ("v0", "vinf", "dv", "gamma", "S")]
    with given(
        v0 >= 0,
        vinf >= 0,
        dv >= 0,
        gamma > 0,
        S > 0,
        dv == v0 - vinf,
        dv * (v0 + vinf) * S <= 2 * gamma,
    ):
        a = show(dv <= v0 + vinf)
        return a and show(dv**2 * S <= 2 * gamma)


@theorem
def case_A_speed_drop_bound():
    """Turn sub-case: v0^2 S <= 3 gamma, v_r^2 S <= 3 gamma, v0 v_r S <= 3 gamma
    (the last is AM-GM on the two squares). Then (v0+v_r)^2 S <= 12 gamma, i.e.
    the total speed drop is at most 2 sqrt(3 gamma/S)."""
    v0, vr, gamma, S = [unknown(n) for n in ("v0", "vr", "gamma", "S")]
    with given(
        v0 >= 0,
        vr >= 0,
        gamma > 0,
        S > 0,
        v0**2 * S <= 3 * gamma,
        vr**2 * S <= 3 * gamma,
        v0 * vr * S <= 3 * gamma,
    ):
        return show((v0 + vr) ** 2 * S <= 12 * gamma)


@theorem
def case_A_I2_square():
    """I_2 <= (2/mt)(total speed drop) <= (4/mt) sqrt(3 gamma/S). Squared and
    cleared: I_2^2 mt^2 S <= 48 gamma. With gamma <= mt this gives I_2^2 mt S <= 48."""
    I2, mt, gamma, S = [unknown(n) for n in ("I2", "mt", "gamma", "S")]
    with given(
        I2 >= 0,
        mt > 0,
        gamma > 0,
        S > 0,
        gamma <= mt,
        I2**2 * mt**2 * S <= 48 * gamma,
    ):
        return show(I2**2 * mt * S <= 48)


@theorem
def case_B_I2_square():
    """Case B: dt = R^2 d theta/|h|, |h| >= h_lo = sqrt(mt S)/4, Theta <= 7.
    I_2 = int d theta/|h| <= Theta/h_lo, so I_2^2 mt S <= 49 * 16 = 784."""
    Th, h2, mt, S = [unknown(n) for n in ("Th", "h2", "mt", "S")]
    with given(Th >= 0, Th <= 7, h2 > 0, mt > 0, S > 0, 16 * h2 >= mt * S):
        return show(Th**2 * mt * S <= 784 * h2)


@theorem
def powers_from_I2():
    """If I_3 S <= I_2 and I_4 S^2 <= I_2 (R >= S) and I_2^2 S <= K2sq, then
    I_3^2 S^3 <= K2sq and I_4^2 S^5 <= K2sq: the S^(-3/2) and S^(-5/2) forms."""
    I2, I3, I4, S, K2sq = [unknown(n) for n in ("I2", "I3", "I4", "S", "K2sq")]
    with given(
        I2 >= 0,
        I3 >= 0,
        I4 >= 0,
        S > 0,
        K2sq >= 0,
        I3 * S <= I2,
        I4 * S**2 <= I2,
        K2sq >= I2**2 * S,
    ):
        a = show(K2sq >= I3**2 * S**3)
        b = show(K2sq >= I4**2 * S**5)
        return a and b


@theorem
def W_constant():
    """int |R'| R^-4 dt <= (2/3) S^-3 and int |N'| R^-3 dt <= 7 S^-3 give
    W <= (23/3) S^-3 <= 8 S^-3."""
    return show(exact("2/3") + 7 <= 8) and show(exact("23/3") <= 8)


@theorem
def constant_headroom():
    """The case-A bound I_2^2 mt S <= 48 is below the stated K^2 = 784."""
    return show(48 <= 784)


@main
def summary():
    print("true outer clock: gamma >= mt/2; I2^2 mt S <= 48 (case A) or")
    print("784 (case B, times h2); I3, I4 follow by R >= S; W <= 8 S^-3.")
