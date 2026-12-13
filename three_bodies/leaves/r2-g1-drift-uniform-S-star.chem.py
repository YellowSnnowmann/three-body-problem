"""Leaf r2-g1-drift-uniform-S-star: one S makes the drift lemma DR a common margin for a single trip.

Hand joins (no program checks them):
- DR itself (|a(t)-a(t0)| <= da, ||s|(t)-|s|(t0)| <= ds, with da <= Ca S^-3/2, ds <= Cs S^-3/2, for every
  S >= S*, uniform in the turn radius B, under NOHIT) is the named sorry `DR_uniform_in_B`.
  The exponent 3/2 and the constants Ca, Cs are the ones the task calls C_L; they are not derived here.
- T below is S^(3/2). "S >= (4 CL/j)^(2/3)" is the same as "T >= 4 CL/j" because x -> x^(3/2) is increasing.
- Instantiation of the generic theorems at s0=|s|(t0), s2=|s|(t), a0=a(t0), a2=a(t), J(t) is by reading
  (chemlean does not link the unknowns of different theorems).
- r(t) >= a(1-e) (osculating ellipse), s^2 = kappa a (1-e^2): textbook, as in s1-escape-and-return.
- s0^2 = kappa a0 (1-e0^2) <= kappa ahi, so smax = sqrt(kappa ahi) bounds the launch spin.
- The sum of losses over trips and who supplies a fresh j* are by hand (section 4 of the .md).
"""

from chemlean import *


@theorem
def loss_below_quarter_margin():
    # Loss <= CL / T with T = S^(3/2).  S >= S0 gives T j >= 4 CL, so Loss <= j / 4.
    CL, T, j, L = [unknown(n) for n in ("CL", "T", "j", "L")]
    with given(CL >= 0, j > 0, T > 0, T * j >= 4 * CL, L >= 0, L * T <= CL):
        return show(L <= j / 4)


@theorem
def loss_coefficient():
    # Loss = 2 smax ds + kappa d^2 da / alo^2 with ds T <= Cs, da T <= Ca gives Loss T <= CL,
    # CL = 2 smax Cs + kappa d^2 Ca / alo^2.
    smax, ds, da, Cs, Ca, kappa, d, alo, T = [
        unknown(n) for n in ("smax", "ds", "da", "Cs", "Ca", "kappa", "d", "alo", "T")
    ]
    with given(
        smax >= 0, kappa > 0, d > 0, alo > 0, T > 0, ds >= 0, da >= 0, ds * T <= Cs, da * T <= Ca
    ):
        loss = 2 * smax * ds + kappa * d**2 * da / alo**2
        CL = 2 * smax * Cs + kappa * d**2 * Ca / alo**2
        return show(loss * T <= CL)


@theorem
def spin_square_loss_no_floor():
    # s0 >= 0 launch spin, s0 <= smax, s2 >= 0, s2 >= s0 - ds.  No need for ds <= s0.
    s0, s2, ds, smax = [unknown(n) for n in ("s0", "s2", "ds", "smax")]
    with given(ds >= 0, s0 >= 0, s0 <= smax, s2 >= 0, s2 >= s0 - ds):
        if s0 >= ds:
            return show(s2**2 >= s0**2 - 2 * smax * ds)
        else:
            # s2 >= 0 and s0 < ds: s0^2 - 2 smax ds <= s0^2 - 2 s0 ds < 0 <= s2^2
            return show(s2**2 >= s0**2 - 2 * smax * ds)


@theorem
def inverse_axis_loss():
    kappa, a0, a2, alo, d, da = [unknown(n) for n in ("kappa", "a0", "a2", "alo", "d", "da")]
    with given(kappa > 0, d > 0, alo > 0, a0 >= alo, a2 > 0, a2 <= a0 + da, da >= 0):
        return show(kappa * d**2 / a2 >= kappa * d**2 / a0 - kappa * d**2 * da / alo**2)


@theorem
def margin_halved_not_lost():
    # J0 >= j, J2 >= J0 - Loss, Loss <= j/4  give  J2 >= j/2 (indeed 3j/4).
    j, J0, J2, L = [unknown(n) for n in ("j", "J0", "J2", "L")]
    with given(j > 0, J0 >= j, L >= 0, L <= j / 4, J2 >= J0 - L):
        return show(J2 >= 3 * j / 4) and show(J2 >= j / 2)


@theorem
def inner_gap_from_margin():
    # J >= j/2, d <= a, 0 <= e < 1: a(1-e) - d >= j / (4 kappa).
    kappa, a, d, e, j = [unknown(n) for n in ("kappa", "a", "d", "e", "j")]
    with given(a > 0, kappa > 0, e >= 0, e < 1, d > 0, d <= a, j > 0):
        J = kappa * a * (1 - e**2) - kappa * d * (2 - d / a)
        with given(J >= j / 2):
            A = a * (1 - e) - d
            pericentre = show(a * (1 - e) >= d)
            return (
                pericentre
                and show(2 * kappa * A - J == kappa * A * (A + 2 * d) / a)
                and show(A >= j / (4 * kappa))
            )


@theorem
def spin_floor_from_margin():
    kappa, a, d, s, j = [unknown(n) for n in ("kappa", "a", "d", "s", "j")]
    with given(kappa > 0, d > 0, a >= d, j > 0):
        J = s**2 - 2 * kappa * d + kappa * d**2 / a
        with given(J >= j / 2):
            return show(s**2 >= kappa * d + j / 2)


@theorem
def eccentricity_cap_from_margin():
    # s^2 = kappa a (1-e^2) >= kappa d + j/2:  1 - e^2 >= d / a.
    kappa, a, d, e, j = [unknown(n) for n in ("kappa", "a", "d", "e", "j")]
    with given(kappa > 0, a > 0, d > 0, j > 0):
        s2 = kappa * a * (1 - e**2)
        with given(s2 >= kappa * d + j / 2):
            return show(1 - e**2 >= d / a)


@theorem
def inverse_axis_cap():
    # a <= ahi gives d / a >= d / ahi, so 1 - e^2 >= d / a >= d / ahi
    a, ahi, d = [unknown(n) for n in ("a", "ahi", "d")]
    with given(a > 0, a <= ahi, d > 0):
        return show(d / a >= d / ahi)


@theorem
def far_gap_at_S0():
    # S >= 2 ahi + d, r <= 2 ahi: R - r >= d  (re-entry far gaps, as in s1-far-gaps)
    S, r, ahi, d = [unknown(n) for n in ("S", "r", "ahi", "d")]
    with given(r <= 2 * ahi, S >= 2 * ahi + d):
        return show(S - r >= d)


@theorem
def inherited_margin_after_n_trips():
    # If a trip may only be assumed to hand on the re-entry margin, j_{n+1} >= j_n - L with a fixed
    # section S (so a fixed L > 0), then n trips guarantee only j_1 - n L, which is <= 0 for n >= j_1/L.
    j1, L, n = [unknown(k) for k in ("j1", "L", "n")]
    with given(j1 > 0, L > 0, n * L >= j1):
        return show(j1 - n * L <= 0)


@theorem
def fresh_margin_each_trip():
    # If every launch has j_n >= jstar, the one-trip result applies to each trip: re-entry >= jstar/2.
    jn, jstar, J2 = [unknown(k) for k in ("jn", "jstar", "J2")]
    with given(jstar > 0, jn >= jstar, J2 >= 3 * jn / 4):
        return show(J2 >= jstar / 2)


@theorem
def DR_uniform_in_B():
    """DR, uniform in B, with the exponent 3/2: da <= Ca S^-3/2 and ds <= Cs S^-3/2 for S >= S*."""
    return sorry(
        "pointwise drift of a and |s| over one excursion, uniform in the turn radius B, "
        "da, ds <= C S^-3/2 for all S >= S*, under NOHIT (derived conditionally in r2-g1-drift-pointwise-from-integrals "
        "and r2-g1-drift-scaling-general-range, not linked here)"
    )


@theorem
def uniform_S_star_one_trip():
    """Assembly (joined by reading): the one-trip conclusions at every S >= S0, all constants free of B."""
    return (
        DR_uniform_in_B()
        and loss_coefficient()
        and loss_below_quarter_margin()
        and spin_square_loss_no_floor()
        and inverse_axis_loss()
        and margin_halved_not_lost()
        and inner_gap_from_margin()
        and spin_floor_from_margin()
        and eccentricity_cap_from_margin()
        and inverse_axis_cap()
        and far_gap_at_S0()
    )
