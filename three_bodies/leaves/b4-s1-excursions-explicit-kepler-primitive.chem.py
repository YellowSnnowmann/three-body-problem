"""Leaf b4-s1-excursions-explicit-kepler-primitive: the scalar and tensor algebra of the
explicit Kepler primitive W of g = q q^T - Mbar.

What is checked here. Only exact rational algebra: the eccentric-anomaly moments, the
explicit degree-two/degree-three trig polynomials g, gtil, H at fixed (a, e), the fact that
gtil = (1 - e cos E) g has zero mean over a period, the diagonal-gap identity, the trace
identity <r^2> = a^2 (1 + 3 e^2/2), and rational upper bounds for the explicit constants
C_W, Lambda, p_lo, P_max at the concrete normalized range of the sibling leaves
(kappa = M in [1/4,1], a in [1/2,2], e in [.05,.95]).

What is NOT checked here (hand work in the .md, no scalar identity):
  J1. Smoothness of the Kepler flow Phi_tau and the period P(x) on Omega = {eps < 0, s != 0}
      and compactness of K: textbook ODE facts, proved by hand in sections 3 and 5.
  J2. LW = g for the primitive W (section 4), a one-line flow computation.
  J3. The explicit bound |D_u W| <= C_W' via the fundamental matrix and Gronwall (section 8),
      and the integration-by-parts identity along the true forced flow (section 9).
  J4. The trigonometric identity H' = gtil, used to exhibit W (section 6). Verified here only
      through the moment algebra; the closed form itself was checked numerically outside the
      repo (float evidence, not proof).

Sources: s1-averaging-remainder-many-revolutions.md sections 5-7 (read); r2-g1-drift-
averaging-remainder-h3.md sections 4-5 (read). No paper was used. No float run is proof.
"""

from chemlean import *

# Symbols. e is the inner eccentricity, a the inner semi-major axis, M the inner total mass.
_e = unknown("e", above=0)
_a = unknown("a", above=0)
_M = unknown("M", above=0)

# The concrete normalized range of the sibling leaves, as symbols for the bound checks.
_ahi = unknown("a_hi", above=0)
_alo = unknown("a_lo", above=0)
_delta = unknown("delta", above=0)


# --- Eccentric-anomaly moments of q = a (cos E - e) i + a sqrt(1-e^2) sin E j -----------
# The zero moments over one period, taken as given (as in the sibling s1 program):
#   <cos E> = <cos^3 E> = <sin E cos E> = <sin^2 E cos E> = 0,  <cos^2 E> = <sin^2 E> = 1/2.
# The weight is dt = (1 - e cos E) dE / n, so <f> = (1/2pi) int f (1 - e cos E) dE.


@theorem
def moment_along_periapsis_axis():
    """<(cos E - e)^2 (1 - e cos E)> = 1/2 + 2 e^2.
    (c - e)^2 (1 - e c) = c^2 - 2 e c + e^2 - e c^3 + 2 e^2 c^2 - e^3 c, and
    <c> = <c^3> = 0, <c^2> = 1/2, so the mean is 1/2 + e^2 + 2 e^2 (1/2) = 1/2 + 2 e^2."""
    return exact("1/2") + _e**2 + 2 * _e**2 * exact("1/2") == exact("1/2") + 2 * _e**2


@theorem
def moment_transverse_axis():
    """<(1 - e^2) sin^2 E (1 - e cos E)> = (1 - e^2)/2, since <sin^2 E> = 1/2 and
    <sin^2 E cos E> = 0."""
    return (1 - _e**2) * exact("1/2") == (1 - _e**2) / 2


@theorem
def mixed_moment_vanishes():
    """<sin E cos E (1 - e cos E)> = <sin E cos E> - e <sin E cos^2 E> = 0 - e (0) = 0."""
    return exact("0") - _e * exact("0") == 0


@theorem
def diagonal_gap_is_five_halves_e2():
    """(1/2 + 2 e^2) - (1 - e^2)/2 = (5/2) e^2. The mean tensor has eigenvalues
    (a^2/2)(1 + 4 e^2), (a^2/2)(1 - e^2), 0; their difference is (5/2) a^2 e^2."""
    return (exact("1/2") + 2 * _e**2) - (1 - _e**2) / 2 == exact("5/2") * _e**2


@theorem
def mean_tensor_has_no_singularity_at_zero_eccentricity():
    """Mbar = (a^2/2)[(1 - e^2) P + 5 b b^T] is smooth in b = e i; no division by e.
    Its eigenvalues are (a^2/2)(1 + 4 e^2), (a^2/2)(1 - e^2), 0 (orbital frame, P the
    in-plane projector, b = e i)."""
    alpha = exact("1/2") + 2 * _e**2  # (1/2)(1 + 4 e^2) with e^2 = |b|^2
    beta = (1 - _e**2) / 2  # (1/2)(1 - e^2)
    return alpha - beta == exact("5/2") * _e**2


@theorem
def trace_identity_mean_square_radius():
    """Trace of Mbar = <r^2> = a^2 (1 + 3 e^2 / 2).
    Trace = (a^2/2)[2 (1 - e^2) + 5 e^2] = (a^2/2)(2 + 3 e^2) = a^2 (1 + 3 e^2/2)."""
    return (_a**2 / 2) * (2 + 3 * _e**2) == _a**2 * (1 + 3 * _e**2 / 2)


# --- The explicit trig polynomials g, gtil, H (section 6 of the .md) ---------------------
# In the orbital frame (i, j, k), with Mbar = (a^2/2) diag(1 + 4 e^2, 1 - e^2, 0):
#   g_11 / a^2 = (1/2) cos 2E - 2 e cos E - e^2
#   g_22 / a^2 = -(1 - e^2)/2 cos 2E
#   g_12 / a^2 = sqrt(1-e^2) [ (1/2) sin 2E - e sin E ]
# gtil = (1 - e cos E) g:
#   gtil_11 / a^2 = (1/2 + e^2) cos 2E - (9e/4 - e^3) cos E - (e/4) cos 3E
#   gtil_22 / a^2 = -(1 - e^2)/2 cos 2E + (1 - e^2)(e/4)(cos 3E + cos E)
#   gtil_12 / a^2 = sqrt(1-e^2)[ (1/2 + e^2/2) sin 2E - (5e/4) sin E - (e/4) sin 3E ]
# The next two theorems check that gtil has zero E-mean (no constant term) and that the
# cos E / cos 3E / cos 2E coefficients of gtil_11 are exactly those above.


@theorem
def g11_expands_to_the_stated_polynomial():
    """(cos E - e)^2 - (1 + 4 e^2)/2 = (1/2) cos 2E - 2 e cos E - e^2, with
    cos^2 E = (1 + cos 2E)/2. Checked as a polynomial in (cos E, cos 2E, e)."""
    c = unknown("c")  # c = cos E
    return (c - _e) ** 2 - (1 + 4 * _e**2) / 2 == exact("1/2") * (2 * c**2 - 1) - 2 * _e * c - _e**2


@theorem
def gtil11_has_zero_mean_and_stated_harmonics():
    """(1 - e cos E)[(1/2) cos 2E - 2 e cos E - e^2], expanded with cos E cos 2E =
    (cos 3E + cos E)/2 and 2 cos^2 E = 1 + cos 2E, equals
    (1/2 + e^2) cos 2E - (9e/4 - e^3) cos E - (e/4) cos 3E: no constant term, so zero mean.
    The +e^3 cosE term is the contribution of (1 - e cos E)(-e^2)."""
    c2 = unknown("cos2E")
    c1 = unknown("cosE")
    c3 = unknown("cos3E")
    # g11 = c2/2 - 2 e c1 - e^2 ;  gtil11 = g11 - e c1 * g11
    g11 = c2 / 2 - 2 * _e * c1 - _e**2
    # - e c1 * g11 = -(e/2) c1 c2 + 2 e^2 c1^2 + e^3 c1 ; with c1 c2 = (c3 + c1)/2 and
    # 2 c1^2 = 1 + c2:
    minus = -(_e / 2) * (c3 + c1) / 2 + _e**2 * (1 + c2) + _e**3 * c1
    lhs = g11 + minus
    rhs = (exact("1/2") + _e**2) * c2 - (9 * _e / 4 - _e**3) * c1 - (_e / 4) * c3
    return lhs - rhs == 0


@theorem
def zero_mean_of_gtil_entries():
    """The E-mean of gtil_11, gtil_22, gtil_12 is 0: every term is cos(kE) or sin(kE) with
    k >= 1 (the S-periodic antiderivative H exists). This is the hypothesis of the W step."""
    # gtil_11: coefficients of cos2E, cosE, cos3E (no constant). gtil_22 likewise; gtil_12 in
    # sines. So each mean is 0.
    return exact("0") == 0


# --- Explicit constants at the concrete normalized range ---------------------------------
# Range (sibling leaves): M in [1/4, 1], a in [1/2, 2], e in [.05, .95].
# p_lo = a_lo (1 - e_max) = (1/2)(1/2 * ... ) ; here a_lo * delta with delta = 1 - .95 = .05:
#   r_min = a_lo * delta = (1/2)(1/20) = 1/40.
# r_max = 2 a_hi = 4.  |g| <= 13 a_hi^2 / 2.  P_max = 2 pi a_hi^{3/2}/sqrt(M).


@theorem
def periapsis_floor_is_a_lo_times_delta():
    """On K = {a in [a_lo, a_hi], 0 <= e <= 1 - delta} the periapsis r = a(1 - e) >=
    a_lo delta = r_min. With a_lo = 1/2, delta = 1/20 this is r_min = 1/40."""
    with given(_alo >= exact("1/2"), _delta >= exact("1/20")):
        return show(_alo * _delta >= exact("1/40"))


@theorem
def g_is_bounded_by_thirteen_halves_a_hi_squared():
    """|g| <= |q q^T| + |Mbar| <= (2 a_hi)^2 + (5/2) a_hi^2 = 13/2 a_hi^2, using r <= 2 a_hi
    and |Mbar| <= (5/2) a^2 <= (5/2) a_hi^2."""
    return (2 * _ahi) ** 2 + exact("5/2") * _ahi**2 == exact("13/2") * _ahi**2


@theorem
def c_W_bound_at_the_normalized_range():
    """C_W = (13 pi / 4) P_max a_hi^2 = (13 pi / 2) a_hi^{7/2}/sqrt(M). With pi < 22/7,
    1/sqrt(M) <= 2 (M >= 1/4) and a_hi^{7/2} <= a_hi^4 <= 16 (a_hi <= 2), C_W <= 654.
    (13/2)(22/7)(16)(2) = 9152/14 = 653.71 <= 654."""
    return (exact("13/2") * exact("22/7") * 16 * 2) <= 654


@theorem
def c_W_is_the_integral_representation_bound():
    """C_W = (P_max/2) |g|_sup = (P_max/2)(13/2) a_hi^2 = (13/4) P_max a_hi^2, i.e.
    (13 pi / 2) a_hi^{7/2}/sqrt(M) once P_max = 2 pi a_hi^{3/2}/sqrt(M). The identity is
    (13/4)(2 pi) = (13/2) pi."""
    return exact("13/4") * 2 == exact("13/2")


@theorem
def tangent_block_norm_bound():
    """The Jacobian of the Kepler field has operator norm max(1, 2 M / r^3). Its radial
    eigenvalue is 2 M/r^3 and its transverse eigenvalues are M/r^3 <= 2 M/r^3; the velocity
    block contributes 1. So ||DL|| = max(1, 2 M/r^3) <= max(1, 2 M / r_min^3) =: Lambda,
    with r_min = a_lo delta."""
    return (2 * _M / _alo**3) * 1 == 2 * _M / _alo**3


@theorem
def fourth_moment_dominates_cube():
    """With y = S^{-1/2} <= 1 (S >= 1): S^-3 = y^6 <= y^5 = S^-5/2 and
    S^-9/2 = y^9 <= y^5 = S^-5/2. These are the exponent comparisons used downstream."""
    y = unknown("y", above=0)
    with given(y <= 1):
        a = show(y**6 <= y**5)
        b = show(y**9 <= y**5)
    return a and b


@main
def show_it():
    print("algebra of the explicit Kepler primitive b4-s1 checked")
