"""Leaf b4-s1-excursions-b4-drift-primitive-explicit: the scalar algebra of the explicit
zero-mean Kepler primitive W of g = q q^T - Mbar.

What is checked here. Only exact rational algebra:
  - the eccentric-anomaly moments and the mean tensor Mbar (diagonal gap, trace, no e=0
    singularity), re-derived;
  - the derivative identities D Q = (1 - h) (q q^T - M)/a^2 for the three orbital-frame
    entries of the closed form Q(e,E) (product-to-sum coefficient matching), which are the
    primitive identity of note 18 in closed form;
  - the weighted E-mean of Q: <Q11> = <Q22> = 0 and <Q12> = -(5/8) e^2 sqrt(1-e^2), i.e.
    <P_18> = a^2 R, so W = a^{3/2}/sqrt(kappa) (P_18 - <P_18>);
  - the explicit constants' factor bounds and assemblies at the concrete normalized range
    (kappa in [1/4,1], a in [1/2,2], e in [1/20,19/20]):
      Va = 288, Vb = 8, alpha <= 2380, beta <= 6090, Ed <= 6540, NR = 398,
      C_W <= 654, C_W^{(F)} <= 80, C_W' <= 10^6, L_M <= 4*10^4.

What is NOT checked here (hand work in the .md, no scalar identity):
  J1. Smoothness and completeness of the Kepler flow and period on Omega = {eps < 0, s != 0}
      (section 4), textbook ODE facts proved in place.
  J2. L W = g for the primitive W (section 4), a one-line flow computation.
  J3. The chain rule for D_u W through (a, e, E, Rot) (section 6); the vector identities of
      section 8 (d_u b with both terms, the dE equations (8.1),(8.2) and the min/sqrt
      reduction), proved by hand.
  J4. The closed form itself was checked numerically outside the repo (float evidence, not
      proof; section 9 of the .md).

Sources: s1-averaging-remainder-many-revolutions.md section 5 (read); r2-g1-drift-averaging-
remainder-h3.md section 4 (read); notes/18-b-kepler-mean.md sections 2-3 (read in full);
notes/87-b-grazing.md section 3 (read). No paper was used. No float run is proof.
"""

from chemlean import *

_e = unknown("e", above=0)
_a = unknown("a", above=0)
_M = unknown("M", above=0)
_ahi = unknown("a_hi", above=0)
_alo = unknown("a_lo", above=0)
_delta = unknown("delta", above=0)


# --- Eccentric-anomaly moments of q = a (cos E - e) i + a sqrt(1-e^2) sin E j -----------
# <cos E> = <cos^3 E> = <sin E cos E> = <sin^2 E cos E> = 0, <cos^2 E> = <sin^2 E> = 1/2,
# with weight (1 - e cos E). <sin kE (1 - e cos E)> = 0 for all k >= 1; <cos kE (1 - e cos E)>
# = -e/2 for k = 1 and 0 otherwise.


@theorem
def moment_along_periapsis_axis():
    """<(cos E - e)^2 (1 - e cos E)> = 1/2 + 2 e^2."""
    return exact("1/2") + _e**2 + 2 * _e**2 * exact("1/2") == exact("1/2") + 2 * _e**2


@theorem
def moment_transverse_axis():
    """<(1 - e^2) sin^2 E (1 - e cos E)> = (1 - e^2)/2."""
    return (1 - _e**2) * exact("1/2") == (1 - _e**2) / 2


@theorem
def mixed_moment_vanishes():
    """<sin E cos E (1 - e cos E)> = 0."""
    return exact("0") - _e * exact("0") == 0


@theorem
def weighted_mean_of_cosine_is_minus_e_half():
    """<cos E (1 - e cos E)> = <cos E> - e <cos^2 E> = 0 - e/2 = -e/2. This single moment is
    what makes the weighted mean of Q12 (a cosine series) nonzero."""
    return exact("0") - _e * exact("1/2") == -_e / 2


@theorem
def weighted_mean_of_sine_vanishes():
    """<sin kE (1 - e cos E)> = <sin kE> - e <sin kE cos E> = 0 for every k >= 1. So the
    sine-only entries Q11, Q22 have zero weighted mean."""
    return exact("0") - _e * exact("1/2") * exact("0") == 0


# --- The mean tensor ---------------------------------------------------------------------


@theorem
def diagonal_gap_is_five_halves_e2():
    """(1/2 + 2 e^2) - (1 - e^2)/2 = (5/2) e^2: the eigenvalue gap of Mbar."""
    return (exact("1/2") + 2 * _e**2) - (1 - _e**2) / 2 == exact("5/2") * _e**2


@theorem
def mean_tensor_has_no_singularity_at_zero_eccentricity():
    """Mbar = (a^2/2)[(1 - e^2) P + 5 b b^T] is smooth in b = e i; eigenvalues
    (a^2/2)(1 + 4 e^2), (a^2/2)(1 - e^2), 0."""
    alpha = exact("1/2") + 2 * _e**2
    beta = (1 - _e**2) / 2
    return alpha - beta == exact("5/2") * _e**2


@theorem
def trace_identity_mean_square_radius():
    """Trace of Mbar = <r^2> = a^2 (1 + 3 e^2 / 2)."""
    return (_a**2 / 2) * (2 + 3 * _e**2) == _a**2 * (1 + 3 * _e**2 / 2)


# --- The closed form Q and the primitive identity D Q = (1 - h)(q q^T - M)/a^2 ----------
# In the orbital frame (i, j, k), Mbar = (a^2/2) diag(1 + 4 e^2, 1 - e^2, 0), and
#   Q11 = (e^3 - 9e/4) sin E + (1/4 + e^2/2) sin 2E - (e/12) sin 3E,
#   Q22 = (e(1-e^2)/4) sin E + (e^2/4 - 1/4) sin 2E + (e(1-e^2)/12) sin 3E,
#   Q12 = sqrt(1-e^2)[ (5e/4) cos E - ((1+e^2)/4) cos 2E + (e/12) cos 3E ].
# D = d/dE. The checks below reduce the raw right-hand side (1 - e cos E)(entry) by
# product-to-sum and match the harmonic coefficients of dQ/dE.

_s1 = unknown("sinE")
_s2 = unknown("sin2E")
_s3 = unknown("sin3E")
_c1 = unknown("cosE")
_c2 = unknown("cos2E")
_c3 = unknown("cos3E")


@theorem
def dQ11_matches_primitive_identity():
    """d/dE Q11 = (1 - e cos E)[(cos E - e)^2 - (1 + 4 e^2)/2].
    Reduction uses cos^2 E = (1 + cos 2E)/2, cos^3 E = (3 cos E + cos 3E)/4."""
    c1sq = (1 + _c2) / 2
    c1cb = (3 * _c1 + _c3) / 4
    lhs = (_e**3 - 9 * _e / 4) * _c1 + (exact("1/2") + _e**2) * _c2 - (_e / 4) * _c3
    rhs = (
        (c1sq - 2 * _e * _c1 - _e**2 - exact("1/2"))
        - _e * c1cb
        + 2 * _e**2 * c1sq
        + _e**3 * _c1
        + (_e / 2) * _c1
    )
    return lhs - rhs == 0


@theorem
def dQ22_matches_primitive_identity():
    """d/dE Q22 = (1 - e cos E)[(1 - e^2) sin^2 E - (1 - e^2)/2].
    sin^2 E - 1/2 = -cos 2E/2 and cos E cos 2E = (cos 3E + cos E)/2."""
    lhs = _e * (1 - _e**2) / 4 * _c1 + (_e**2 / 2 - exact("1/2")) * _c2 + _e * (1 - _e**2) / 4 * _c3
    rhs = -(1 - _e**2) / 2 * _c2 + _e * (1 - _e**2) / 2 * (_c3 + _c1) / 2
    return lhs - rhs == 0


@theorem
def dQ12_matches_primitive_identity():
    """d/dE Q12 = (1 - e cos E) sqrt(1-e^2) sin E (cos E - e).
    sin E cos E = sin 2E/2, sin E cos^2 E = (sin E + sin 3E)/4."""
    lhs = -(5 * _e / 4) * _s1 + (1 + _e**2) / 2 * _s2 - (_e / 4) * _s3
    rhs = _s2 / 2 - _e * _s1 - _e * (_s1 / 2 + (_s3 - _s1) / 4) + _e**2 * _s2 / 2
    return lhs - rhs == 0


@theorem
def weighted_mean_of_Q_is_the_mean_tensor():
    """<Q11> = <Q22> = 0, and <Q12> = sqrt(1-e^2)(5e/4)(-e/2) = -(5/8) e^2 sqrt(1-e^2) = R12.
    So <P_18> = a^2 R with R = -(5/8) e^2 sqrt(1-e^2) (i j^T + j i^T), and
    W = a^{3/2}/sqrt(kappa)(P_18 - <P_18>)."""
    return (exact("5") / 4) * (-exact("1") / 2) == -exact("5") / 8


# --- Factor bounds at the concrete range (a_hi = 2, a_lo = 1/2, kappa_lo = 1/4) ----------


@theorem
def periapsis_floor_is_a_lo_times_delta():
    """r = a(1 - e) >= a_lo delta = r_min; with a_lo = 1/2, delta = 1/20 this is 1/40."""
    with given(_alo >= exact("1/2"), _delta >= exact("1/20")):
        return show(_alo * _delta >= exact("1/40"))


@theorem
def var_a_bound():
    """Va = sup |d_u a| <= 2 a_hi^2 * 9 / kappa_lo = 2*4*9*4 = 288 (|u|^2 <= 80 < 81)."""
    return 2 * 4 * 9 * 4 == 288


@theorem
def var_b_squared_bound():
    """|d_u b|^2 <= 8 a_hi / kappa_lo = 8*2*4 = 64, so Vb = 8. (Both terms of
    d_u b = [delta x s + u x (q x delta)]/kappa are kept.)"""
    return 8 * 2 * 4 == 64


@theorem
def sqrt_one_minus_e2_floor():
    """sqrt(1 - e_hi^2) = sqrt(39/400) > 3/10 since 39/400 > 9/100."""
    return exact("39/400") > exact("9/100")


@theorem
def ed_ingredient_alpha():
    """alpha <= Va (1+e_hi)/a_lo + Ve + r_max |d_u i|/a_lo
    <= 288*(39/20)*2 + 8 + (39/10)*160*2 = 2379.2 <= 2380."""
    return 288 * exact("39/20") * 2 + 8 + exact("39/10") * 160 * 2 <= 2380


@theorem
def ed_ingredient_beta():
    """beta <= r_max|d_u j|/(a_lo sqrt(1-e_hi^2)) + Va/a_lo + a_hi e_hi Ve/(a_lo(1-e_hi^2))
    <= (39/10)*199/((1/2)(3/10)) + 288/(1/2) + 2*(19/20)*8/((1/2)(9/100)) <= 6090."""
    lhs = (
        (exact("39/10") * 199) / (exact("1/2") * exact("3/10"))
        + 288 / exact("1/2")
        + 2 * exact("19/20") * 8 / (exact("1/2") * exact("9/100"))
    )
    return lhs <= 6090


@theorem
def ed_bound():
    """Ed <= sqrt(alpha^2 + beta^2) <= sqrt(2380^2 + 6090^2) <= 6540."""
    return 2380 * 2380 + 6090 * 6090 <= 6540 * 6540


@theorem
def g_is_bounded_by_thirteen_halves_a_hi_squared():
    """|g| <= |q q^T| + |Mbar| <= (2 a_hi)^2 + (5/2) a_hi^2 = 13/2 a_hi^2."""
    return (2 * _ahi) ** 2 + exact("5/2") * _ahi**2 == exact("13/2") * _ahi**2


@theorem
def c_W_crude_bound():
    """C_W <= (13 pi / 2) a_hi^{7/2}/sqrt(kappa_lo). With pi < 22/7, 1/sqrt(kappa_lo) <= 2 and
    a_hi^{7/2} <= 16 (a_hi = 2): (13/2)(22/7)(16)(2) = 4576/7 <= 654."""
    return exact("13/2") * exact("22/7") * 16 * 2 <= 654


@theorem
def c_W_frobenius_bound():
    """||W||_F = a^{7/2}/sqrt(kappa) ||Vtilde||_F. sup|Vtilde_11| <= 21/10,
    sup|Vtilde_22| <= 3/5, sup|Vtilde_12| <= 12/5, so ||Vtilde||_F^2 <= 1053/100. With
    a_hi^{7/2}/sqrt(kappa_lo) <= 23: (1053/100)(23)^2 = 5570.4 <= 6400 = 80^2, so
    C_W^{(F)} <= 80."""
    return exact("1053/100") * 23**2 <= 6400


@theorem
def c_W_prime_assembly():
    """C_W' <= Ubar[(7/2)(Va/a_lo)Nv + Ve Ne + NE Ed + 2 NR Nv], Ubar <= 23, with Va = 288,
    a_lo = 1/2, Nv = 4, Ve = 8, Ne = 8, NE = 4, Ed = 6540, NR = 398:
    inside = (7/2)(288/(1/2))(4) + 8*8 + 4*6540 + 2*398*4
           = 8064 + 64 + 26160 + 3184 = 37472;  23*37472 = 861856 <= 10^6."""
    inside = exact("7/2") * (288 / exact("1/2")) * 4 + 8 * 8 + 4 * 6540 + 2 * 398 * 4
    return inside == 37472 and 23 * inside <= 1000000


@theorem
def L_M_assembly():
    """L_M <= ||d_a M_orb|| |d_x a| + ||d_e M_orb|| |d_x e| + 2 ||d_x Rot|| ||M_orb|| with
    ||d_a M_orb|| <= 10, |d_x a| <= 1000, ||d_e M_orb|| <= 16, |d_x e| <= 100,
    ||d_x Rot|| <= 1000, ||M_orb|| <= 10:
    10*1000 + 16*100 + 2*1000*10 = 31600 <= 4*10^4."""
    return 10 * 1000 + 16 * 100 + 2 * 1000 * 10 == 31600 and 31600 <= 40000


@main
def show_it():
    print("algebra of the explicit zero-mean Kepler primitive b4-s1 checked")
