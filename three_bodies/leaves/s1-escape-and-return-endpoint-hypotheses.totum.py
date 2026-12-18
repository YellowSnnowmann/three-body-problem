"""Leaf S1: what S1 hands to S2 (endpoint hypotheses and a margin that degrades additively).

Hand joins (no program checks them):
- J-DR (2026-12-17). DR, `drift_over_excursion`, calls `dr_uniform_in_B` of
  b4-m1-margin-c1-drift-uniform-in-b, which states it with gamma = 3/2: for S >= S*, from a launch
  (R = S, R' >= 0, the pair nearest) to the first return, |a(t) - a(t0)| <= C_a S^-3 and
  | |s|(t) - |s|(t0) | <= C_s S^-3/2, constants not depending on the turn radius B. Its launch
  hypotheses follow from an admitted launch of section 3 of the md: a(t0) in [a_lo+da, a_hi-da];
  e(t0) <= 1 - eta with eta = 1 - sqrt(1 - d/a_hi), from J >= 0 and d <= a <= a_hi (as
  `eccentricity_cap_from_J` gives 1 - e^2 >= d/a); |h(t0)| <= h_max from the conserved angular
  momentum (c1, section 3); and S >= S*, the section radius chosen once for all trips (md,
  section 6, item 4). It needs no NOHIT. c1's own joins are relied on.
- r(t) >= a(1-e) at every time, for the osculating ellipse of the pair at that time
  (the position lies on its own osculating ellipse). Textbook Kepler.
- |s|^2 = kappa a (1-e^2) for that ellipse. Textbook.
- The drift hypotheses DR (|a(t)-a_launch| <= da, |s(t)-s_launch| <= ds) are not shown here.
  They were the named sorry `drift_over_excursion`; it now calls c1 (J-DR).
- s1_hands_over_margin joins its parts with `and`; the instantiation of the generic theorems at
  |s|(t0), |s|(t), a(t0), a(t), J(t) is by reading. DR is read under NOHIT on the excursion.
Scalar steps only. The step from vectors to magnitudes is read.
"""

from totum import *

# DR, the one-excursion drift (J-DR).
_c1 = use("b4-m1-margin-c1-drift-uniform-in-b")


@theorem
def threshold_identity():
    # J a = kappa (p - d)(apo - d), with p = a(1-e), apo = a(1+e)
    kappa, a, d, e = [unknown(n) for n in ("kappa", "a", "d", "e")]
    with given(a > 0):
        J = kappa * a * (1 - e**2) - kappa * d * (2 - d / a)
        return show(J * a == kappa * (a * (1 - e) - d) * (a * (1 + e) - d))


@theorem
def pericentre_branch():
    # same statement as in s1-far-gaps-and-pair-identity.totum.py, restated so this file stands alone
    kappa, a, d, e = [unknown(n) for n in ("kappa", "a", "d", "e")]
    with given(a > 0, kappa > 0, e >= 0, d <= a, d > 0):
        J = kappa * a * (1 - e**2) - kappa * d * (2 - d / a)
        with given(J >= 0):
            return show(a * (1 - e) >= d)


@theorem
def margin_from_J_given_pericentre():
    # a(1-e) >= d, 0 <= e < 1, d > 0 gives  a(1-e) - d >= J / (2 kappa)
    # because 2 kappa A - J = kappa A (A + 2d) / a >= 0, with A = a(1-e) - d
    kappa, a, d, e = [unknown(n) for n in ("kappa", "a", "d", "e")]
    with given(a > 0, kappa > 0, e >= 0, e < 1, d > 0, a * (1 - e) - d >= 0):
        J = kappa * a * (1 - e**2) - kappa * d * (2 - d / a)
        A = a * (1 - e) - d
        return show(2 * kappa * A - J == kappa * A * (A + 2 * d) / a) and show(
            A >= J / (2 * kappa)
        )


@theorem
def margin_from_J():
    # J >= 0, d <= a, 0 <= e < 1, d > 0  gives  a(1-e) - d >= J / (2 kappa)
    kappa, a, d, e = [unknown(n) for n in ("kappa", "a", "d", "e")]
    with given(a > 0, kappa > 0, e >= 0, e < 1, d > 0, d <= a):
        J = kappa * a * (1 - e**2) - kappa * d * (2 - d / a)
        with given(J >= 0):
            return pericentre_branch() and margin_from_J_given_pericentre()


@theorem
def spin_square_loss():
    s, s2, ds, smax = [unknown(n) for n in ("s", "s2", "ds", "smax")]
    with given(ds >= 0, s >= ds, s <= smax, s2 >= s - ds):
        return show(s2**2 >= s**2 - 2 * smax * ds)


@theorem
def inverse_axis_loss():
    kappa, a, a2, alo, d, da = [unknown(n) for n in ("kappa", "a", "a2", "alo", "d", "da")]
    with given(kappa > 0, d > 0, alo > 0, a >= alo, a2 > 0, a2 <= a + da, da >= 0):
        return show(kappa * d**2 / a2 >= kappa * d**2 / a - kappa * d**2 * da / alo**2)


@theorem
def J_loss_under_drift():
    # J = s^2 - 2 kappa d + kappa d^2 / a.  Drift |s'-s| <= ds, a' <= a + da.
    # Loss in J is at most 2 smax ds + kappa d^2 da / alo^2. Sum of the two steps above.
    L1, L2, x, y = [unknown(n) for n in ("L1", "L2", "x", "y")]
    with given(x >= 0, y >= 0):
        return (
            spin_square_loss()
            and inverse_axis_loss()
            and show((x - L1) + (y - L2) >= (x + y) - (L1 + L2))
        )


@theorem
def spin_floor_from_J():
    # J >= j and a >= d give s^2 >= kappa d + j: spin bounded away from zero
    kappa, a, d, s, j = [unknown(n) for n in ("kappa", "a", "d", "s", "j")]
    with given(kappa > 0, d > 0, a >= d):
        J = s**2 - 2 * kappa * d + kappa * d**2 / a
        with given(J >= j):
            return show(s**2 >= kappa * d + j)


@theorem
def eccentricity_cap_from_J():
    # s^2 = kappa a (1-e^2) and s^2 >= kappa d + j: 1 - e^2 >= d / a
    kappa, a, d, e, j = [unknown(n) for n in ("kappa", "a", "d", "e", "j")]
    with given(kappa > 0, a > 0, d > 0, j >= 0):
        s2 = kappa * a * (1 - e**2)
        with given(s2 >= kappa * d + j):
            return show(1 - e**2 >= d / a)


@theorem
def far_gap_from_section():
    # R >= 2 ahi + d and r <= 2 ahi (r <= a(1+e) < 2a) give R - c r >= d for c in [0,1]
    R, r, ahi, d, c = [unknown(n) for n in ("R", "r", "ahi", "d", "c")]
    with given(r >= 0, r <= 2 * ahi, c >= 0, c <= 1, R >= 2 * ahi + d):
        return show(R - c * r >= d)


@theorem
def handover_margin():
    # Launch has J >= jl. Drift costs at most loss. Then the whole excursion has J >= jl - loss
    # and the inner gap is at least d + (jl - loss) / (2 kappa).
    kappa, d, jl, loss, J = [unknown(n) for n in ("kappa", "d", "jl", "loss", "J")]
    with given(kappa > 0, d > 0, jl > loss, loss >= 0, J >= jl - loss):
        return show(J / (2 * kappa) >= (jl - loss) / (2 * kappa)) and show(
            d + J / (2 * kappa) > d
        )


@theorem
def no_hit_without_NOHIT_on_inner_gap():
    # with the pointwise drift hypotheses the margin gives r > d at every time
    d, p, r, m = [unknown(n) for n in ("d", "p", "r", "m")]
    with given(m > 0, p >= d + m, r >= p):
        return show(r > d)


@theorem
def drift_over_excursion():
    """DR. Over one excursion from launch (R = S, outward) to re-entry (R = S, inward) the pair elements
    stay within da and ds of their launch values at every time, with da, ds <= C S^-gamma.

    Pointwise drift of the pair semimajor axis and spin over an excursion, uniform in the turn
    radius, under NOHIT on the excursion. A sorry until 2026-12-17; now `dr_uniform_in_B` of
    b4-m1-margin-c1-drift-uniform-in-b, with gamma = 3/2 (J-DR). It rests on the two named sorries
    of s1-tidal-force-and-potential-bounds-general (lines 193, 205), which that program's
    `calculus_segment_bounds` calls.
    """
    return _c1.dr_uniform_in_B()


@theorem
def s1_hands_over_margin():
    """If DR holds then the re-entry state meets the S2 admission hypotheses with loss as above."""
    return drift_over_excursion() and J_loss_under_drift() and margin_from_J() and handover_margin()
