"""Exact parts of lemma h4-k2-graph-exp-remainder (see the .md beside it).

This leaf attacks E1 of the exp-small-drift leaf: in the lambda clock, after
n = floor(c/p^3) Newton steps the slow-field remainder is |R| <= C p^3 exp(-c0/p^3)
on a tube of mass-only width, with c0 = 3 sigma0/(6400 (m+1) C_M) free of d, for every
d in (0, d0].

E1 = CH-lambda + AVG + one scalar check (section 2 of the .md).  CH-lambda is the
holomorphy and mass-boundedness of
  f = K^2 u^2/(H^3 n(a))   and   Ghat = X_x/(1 + delta_l/n(a))
on a complex tube U of mass-only radius around the real band, for every d in (0, d0].

New in this version, over the previous attempt:
  * the CORRECT tide form.  The inner tide is calF(N, w) = G(N - alpha w) - G(N + beta_m w)
    with G(x) = x/|x|^3, so its denominator is |N -+ c w|^3 -- the BILINEAR norm of
    N -+ c w, NOT a scalar factor (1 -+ alpha w)^-3 (which would need w parallel to N).
    The previous version (and the parallel lambda-tube leaf) carried the scalar form;
    the conclusion (bounded denominators) survives, because |N -+ c w|^2 >= 3/16 on the
    tube (the Hermitian norm of N is at most 3/2 there, arc-field section 3).  These poles
    are OUTSIDE the tube.
  * the u = 0 set is INSIDE the tube.  1 - e is of order p^2 d, so a zero of
    u = 1 + e cos(theta - phi) sits at theta - phi = pi -+ i arccosh(1/e) with
    arccosh(1/e) <= sigma0: the polydisc of radius sigma0 in theta CONTAINS a zero of u.
    So the winding worry is real in ONE sense (u does vanish) and absent in the sense that
    matters: u enters f, X_x, delta_l only in NONNEGATIVE powers (f is quadratic in u; the
    clock collapses R^2/H R^-2 = 1/H; the Kepler part of the bias rate cancels).  So there
    is no pole and no branch, and R = H^2/(K u) is never needed.
  * the chart question.  E1's "normal-form chart" is the AVERAGING OUTPUT built by AVG;
    its INPUT chart is the explicit chart (lambda, t_B, z) of h41.  The normal-form chart of
    note 183 (S4a) enters only E3, the real/normal comparison.  So the frame/row blocks do
    NOT rest on S4a.
  * the section interface IC is made precise: note 184 section 3 (read) gives the section
    coordinates as (lambda, t, z = (u1, u2, phi, v)), i.e. FIVE slow coordinates (u1, u2,
    phi, v) with t as the band coordinate; the leaves' x has EIGHT slow components
    (theta, t, a, kappa, eta, c, phi, v), of which a = a(t), kappa = p^2 u1, eta = p^2 u2 are
    dependent.  So the "polydisc of radius sigma0 in every variable" is a formal object.

What this file checks exactly (no float run):
  * the frame reconstruction identities;
  * the frame denominators are mass-only;
  * the CORRECT tide form: (N -+ c w).(N -+ c w) = 1 -+ 2 c (N.w) + c^2 (w.w), and its
    modulus is bounded below by (3/16)^{1/2} (so no tide pole is in the tube);
  * the u = 0 sharpness: a zero of u is at imaginary distance <= sigma0;
  * the winding-absence algebra: w linear in u, clock R^-2 = 1/H, the Kepler cancellation,
    and Re(e^2) >= 31/32;
  * the outer polydisc arithmetic; the inner Kepler contraction and collision floor;
  * the exponent arithmetic of E1 and the cofactor scalar check for every m >= 1;
  * the H6 cutoff beta = c0 - 17a/2 > 6a.

Named sorries (listed by --sorries): CHART, AVG, IC, E2, E3.

Joins by reading, not checked here:
  J1  r2-g2-arc-field-bounds-chi-clock.md sections 0 to 4 (read): the exact field in the
      chi clock, (R^2/H) P = (1/H) F(N, w), (R^2/H) Theta = (1/H) Theta(N, w),
      1/R = K u/H^2, 1 - e^2 = -2 B H^2/K^2, and the classification of the x-rows into
      kinds 1, 2, 3 (this is CH_rates).
  J2  h41-section-chart-uniform.md sections 2, 3 (read): the explicit chart
      (lambda, t_B, z); |L| = rho sqrt(K)/p; H >= sqrt(K)/(2p); the frame (k, m, c, l,
      f, g); the slice {g = g0}; the Kepler eccentric longitude; dtheta/dchi = 1 - Omega.
  J3  r2-g2-joint-regime-d-equals-p-to-s.md section 4 (read): the lambda-clock
      factorisation lambda' = (R^2/H)(n(a) + delta_l), f = K^2 u^2/(H^3 n(a)),
      Ghat = X_x/(1 + delta_l/n(a)).
  J4  r2-g2-one-frequency-averaging-explicit.md (read): the one Newton step, the kernel,
      Cauchy, the Neumann series, injectivity (AVG).
  J5  r2-g2-corrected-interface-contract.md section 1 (read): the EXPLICIT chart
      (lambda, t_B, z) has mass-only C^8 norm; the normal-form chart differs from it by
      a near-identity map with C^9 error, and THAT is S4a.
  J6  the Kepler element map (h41 section 2, h4-k2-graph-lambda-tube section 1): standard.
  J7  H^2 p^2 <= 4K on the tube (from H <= 2 sqrt(K)/p), used in the outer arithmetic.
  J8  -q x s / r^3 = (q/r)' for s = q x v follows from q x (q x v) = q(q.v) - |q|^2 v
      (checked) and d/dt(q/r) = v/r - q(q.v)/r^3 (standard).
  J9  note 184 section 3 (read): the section coordinates (lambda, t, (u1, u2, phi, v)); this
      is the dimension input of IC.  (Note 183 not reopened; S4a not used.)
  J10 the QUANTITATIVE row bounds |X_x| <= 11/10 and |delta_l/n(a)| <= 1/10 (equivalently
      Re(1 + f g1) >= 9/10) on the tube, READ as the mass-only tame bounds of arc-field
      sections 2 to 4 and joint-regime section 4, with the constants widened to 11/10 and
      1/10; NOT re-derived here.  Used in the assembly to get |Ghat| <= 11/9 < 2.
  J11 that (O), (K), (F), (W) and CHART EXHAUST the inputs of X_x (section 8) is a READING of
      the arc-field kind-1/2/3 classification (J1), not a machine check.
  Neishtadt 1984 and Arnold-Kozlov-Neishtadt: NOT read.  Nothing here rests on them.
"""

from fractions import Fraction as Rat

from chemlean import *

PI_UP = Rat(31416, 10000)


# ==========================================================================================
# 1.  The frame reconstruction identities (the content of (F))
# ==========================================================================================


@theorem
def the_frame_polynomial_identity():
    """(s c + rho H)^2 + s^2 (1 - c^2) = s^2 + (rho H)^2 + 2 rho s H c.  The algebraic core of
    |m| = 1: with L^2 = s^2 + (rho H)^2 + 2 rho s H c and m = mu nL + (s l/|L|) j,
    mu = (s c + rho H)/|L|, l^2 = 1 - c^2, the two components of m have squared lengths
    mu^2 and s^2 l^2/L^2, whose sum is this identity divided by L^2."""
    s, h, rho, c = (unknown(v) for v in ("s", "h", "rho", "c"))
    with given(s > 0, h > 0, rho > 0, example=[s == 1, h == 1, rho == 1, c == 0]):
        return show(
            (s * c + rho * h) ** 2 + s**2 * (1 - c**2)
            == s**2 + (rho * h) ** 2 + 2 * rho * s * h * c
        )


@theorem
def the_reconstructed_normal_is_a_unit_vector():
    """Given the spin triangle L2 = s^2 + (rho H)^2 + 2 rho s H c, l2 = 1 - c^2 and
    mu2 L2 = (s c + rho H)^2, the reconstructed m has |m|^2 = mu2 + s^2 l2/L2 = 1."""
    s, h, rho, c, L2, l2, mu2 = (unknown(v) for v in ("s", "h", "rho", "c", "L2", "l2", "mu2"))
    with given(
        s > 0,
        h > 0,
        rho > 0,
        L2 > 0,
        mu2 > 0,
        s**2 + (rho * h) ** 2 + 2 * rho * s * h * c == L2,
        l2 == 1 - c**2,
        mu2 * L2 == (s * c + rho * h) ** 2,
        example=[s == 1, h == 1, rho == 1, c == 0, L2 == 2, l2 == 1, mu2 == Rat(1, 2)],
    ):
        return show(mu2 + s**2 * l2 / L2 == 1)


@theorem
def the_reconstructed_inner_direction_is_a_unit_vector():
    """k = (|L| nL - rho H m)/s has |k|^2 = (L2 - (rho H)^2 - 2 rho H s c)/s^2 = 1, using
    L2 = s^2 + (rho H)^2 + 2 rho s H c and rho H |L| (nL.m) = rho H (s c + rho H)."""
    s, h, rho, c, L2, k2 = (unknown(v) for v in ("s", "h", "rho", "c", "L2", "k2"))
    with given(
        s > 0,
        h > 0,
        rho > 0,
        L2 > 0,
        k2 > 0,
        s**2 + (rho * h) ** 2 + 2 * rho * s * h * c == L2,
        k2 * s**2 == L2 - (rho * h) ** 2 - 2 * rho * h * s * c,
        example=[s == 1, h == 1, rho == 1, c == 0, L2 == 2, k2 == 1],
    ):
        return show(k2 == 1)


@theorem
def the_reconstructed_inclination_is_c():
    """k.m = (|L| (nL.m) - rho H)/s = (s c + rho H - rho H)/s = c, with
    |L| (nL.m) = mu |L| = s c + rho H."""
    s, rho, h, c, km = (unknown(v) for v in ("s", "rho", "h", "c", "km"))
    with given(
        s > 0,
        rho > 0,
        h > 0,
        km * s == (s * c + rho * h) - rho * h,
        example=[s == 1, rho == 1, h == 1, c == Rat(1, 3), km == Rat(1, 3)],
    ):
        return show(km == c)


# ==========================================================================================
# 2.  The frame denominators are mass-only
# ==========================================================================================


@theorem
def the_frame_denominators_are_mass_only():
    """On the band and on a mass-only polydisc each varying denominator of the frame is bounded
    below by a mass-only constant: |s| >= 1/2, l^2 = 1 - c^2 >= 3/8 (on the tube
    |c| <= 3/4 + sigma0 <= 19/25, since sigma0 <= 1/100), |L| = rho sqrt(K)/p,
    H in [sqrt(K)/(4p), 2 sqrt(K)/p].  So 1/|s| <= 2, 1/l < 2, |1/H| <= 4p/sqrt(K)."""
    s, c, cabs = (unknown(v) for v in ("s", "c", "cabs"))
    with given(
        s >= Rat(1, 2),
        cabs == abs(c),
        cabs <= Rat(19, 25),
        example=[s == Rat(1, 2), c == 0, cabs == 0],
    ):
        within = show(1 / s <= 2)
        lincl = show(1 - cabs**2 >= Rat(3, 8))
        return within and lincl


# ==========================================================================================
# 3.  The correct tide form, and its denominators (the (W) block, corrected)
# ==========================================================================================


@theorem
def the_tide_denominator_is_the_bilinear_norm_not_a_scalar_factor():
    """The inner tide is calF(N, w) = G(N - alpha w) - G(N + beta_m w), G(x) = x/|x|^3, so its
    denominator is the bilinear norm |N -+ c w|^3.  With N.N = 1,
    (N + c w).(N + c w) = 1 + 2 c (N.w) + c^2 (w.w), NOT a scalar factor (1 + c w)^2 (that
    would force w parallel to N).  Shown here: the expansion identity with N.N = 1."""
    n1, n2, n3, w1, w2, w3, c = (unknown(v) for v in ("n1", "n2", "n3", "w1", "w2", "w3", "c"))
    nn = n1 * n1 + n2 * n2 + n3 * n3
    nw = n1 * w1 + n2 * w2 + n3 * w3
    ww = w1 * w1 + w2 * w2 + w3 * w3
    with given(nn == 1, example=[n1 == 1, n2 == 0, n3 == 0, w1 == 0, w2 == 0, w3 == 0, c == 0]):
        lhs = (n1 + c * w1) ** 2 + (n2 + c * w2) ** 2 + (n3 + c * w3) ** 2
        return show(lhs == 1 + 2 * c * nw + c * c * ww)


@theorem
def the_tide_denominators_are_bounded_below():
    """On the tube |c| <= 1 and |w| <= 1/4, and with the HERMITIAN norm of N = cos theta f +
    sin theta g at most 3/2 (arc-field section 3, |Im theta| <= 1/4), the bilinear bracket of
    the previous theorem obeys, in modulus,
    |1 + 2 c (N.w) + c^2 (w.w)| >= 1 - 2 |c| |N.w| - |c|^2 |w.w|
    >= 1 - 3 |c| |w| - |c|^2 |w|^2 >= 3/16, since |N.w| <= |N| |w| <= (3/2)|w|.  (On the REAL
    set |N| = 1 and the bracket obeys 1 - 2 |c| |w| >= 1/2; the complex transport costs the
    Hermitian factor 3/2 and gives 3/16.)  So the modulus of G(N -+ c w) is bounded below by
    (3/16)^{1/2}: the tide poles (at |w| ~ 1) are OUTSIDE the tube.  This is the corrected (W)
    denominator content."""
    cabs, wabs = (unknown(v) for v in ("cabs", "wabs"))
    with given(
        cabs >= 0,
        cabs <= 1,
        wabs >= 0,
        wabs <= Rat(1, 4),
        example=[cabs == 1, wabs == Rat(1, 4)],
    ):
        return show(1 - 3 * cabs * wabs - cabs * cabs * wabs * wabs >= Rat(3, 16))


@theorem
def u_vanishes_inside_the_theta_polydisc():
    """1 - e <= sigma0^2/4 gives 1/e <= 1 + 2 (1 - e) <= 1 + sigma0^2/2 <= cosh(sigma0)
    (cosh(sigma0) >= 1 + sigma0^2/2 for sigma0 > 0).  So a zero of u = 1 + e cos(theta - phi),
    at cos(theta - phi) = -1/e i.e. theta - phi = pi -+ i arccosh(1/e), has imaginary distance
    arccosh(1/e) <= sigma0: the polydisc of radius sigma0 in theta CONTAINS a zero of u."""
    s0, de, e_inv = (unknown(v) for v in ("s0", "de", "e_inv"))
    with given(
        s0 > 0,
        de >= 0,
        de <= s0**2 / 4,
        e_inv <= 1 + 2 * de,
        example=[s0 == 1, de == 0, e_inv == 1],
    ):
        return show(e_inv <= 1 + s0**2 / 2)


# ==========================================================================================
# 4.  The winding-absence algebra
# ==========================================================================================


@theorem
def the_separation_ratio_is_linear_in_u():
    """w = q/R and 1/R = K u/H^2 give w H^2 = q K u exactly: the separation ratio is LINEAR in
    u, so no power of u is negative in w.  (R K u = H^2 and w R = q, so w H^2 = w R K u = q K u.)"""
    w, q, kk, u, H2, R = (unknown(v) for v in ("w", "q", "kk", "u", "H2", "R"))
    with given(
        R * kk * u == H2,
        w * R == q,
        R != 0,
        example=[w == 1, q == 1, kk == 1, u == 1, H2 == 1, R == 1],
    ):
        return show(w * H2 == q * kk * u)


@theorem
def the_reciprocal_radius_squared_is_a_polynomial_in_u():
    """R K u = H^2 gives R^2 K^2 u^2 = H^4, i.e. R^-2 = K^2 u^2/H^4: every R^-2 is a
    polynomial in u, with no negative power and no fractional power of u."""
    R, kk, u, H2 = (unknown(v) for v in ("R", "kk", "u", "H2"))
    with given(R * kk * u == H2, example=[R == 1, kk == 1, u == 1, H2 == 1]):
        return show(R * R * kk * kk * u * u == H2 * H2)


@theorem
def the_clock_collapses_against_the_inverse_square():
    """clock = R^2/H and R^2 (1/R^2) = 1 give clock (1/R^2) = 1/H: the double pole of the
    clock at u = 0 is cancelled by the R^-2 of every tide term, leaving the bounded
    holomorphic 1/H."""
    R2, invR2, clock, h = (unknown(v) for v in ("R2", "invR2", "clock", "h"))
    with given(
        R2 * invR2 == 1,
        clock * h == R2,
        h != 0,
        example=[R2 == 4, invR2 == Rat(1, 4), clock == 2, h == 2],
    ):
        return show(clock * invR2 == 1 / h)


@theorem
def the_tide_vanishes_with_u():
    """The inner tide calF(N, w) = G(N - alpha w) - G(N + beta_m w) is analytic at w = 0 with
    calF(N, 0) = 0 (both arguments equal N there); with w = q K u/H^2 it is O(u).  Encoded:
    calF = w c1 and w H2 = q K u, so calF H2 = q K u c1, i.e. calF is O(u)."""
    calF, w, c1, q, kk, u, H2 = (unknown(v) for v in ("calF", "w", "c1", "q", "kk", "u", "H2"))
    with given(
        calF == w * c1,
        w * H2 == q * kk * u,
        example=[calF == 0, w == 0, c1 == 1, q == 1, kk == 1, u == 0, H2 == 1],
    ):
        return show(calF * H2 == q * kk * u * c1)


@theorem
def the_kepler_part_of_the_eccentricity_rate_cancels():
    """q x (q x v) = q (q.v) - (q.q) v (first component; q = (a, b, d), v = (e, f, g)).  With
    s = q x v this is (-q/|q|^3) x s = -q (q.v)/|q|^3 + v/|q| = (q/|q|)', so the Kepler parts
    of dot b cancel exactly and dot b carries only the tide."""
    a, b, d, e, f, g = (unknown(v) for v in ("a", "b", "d", "e", "f", "g"))
    with given(example=[a == 1, b == 0, d == 0, e == 1, f == 0, g == 0]):
        lhs = b * (a * f - b * e) - d * (d * e - a * g)
        rhs = a * (a * e + b * f + d * g) - (a**2 + b**2 + d**2) * e
        return show(lhs == rhs)


@theorem
def the_root_argument_stays_in_the_right_half_plane():
    """1 - e^2 = c t with |c t| <= 1/32 (section 6.1: one_minus_e_squared_is_at_most_one_32nd),
    so Re(1 - e^2) = 1 - Re(c t) >= 1 - |c t| >= 31/32 > 0: the principal square root
    e = sqrt(1 - c t) is holomorphic on the whole polydisc, with |e| >= sqrt(31/32)."""
    ct = unknown("ct")
    with given(abs(ct) <= Rat(1, 32), example=[ct == Rat(1, 32)]):
        return show(1 - ct >= Rat(31, 32))


# ==========================================================================================
# 5.  The outer block (O): the polydisc arithmetic
# ==========================================================================================


@theorem
def the_outer_tube_is_within_twice_sigma0():
    """The outer band is d/4 <= t <= 8d.  Take sigma0 = rho K/512 and 8d <= sigma0, so the band
    top is at most sigma0.  A polydisc of radius sigma0 in t reaches |t| <= 8d + sigma0
    <= 2 sigma0 and the band bottom d/4 - sigma0 >= -sigma0.  (Arithmetic only.)"""
    s0, d, abs_t = (unknown(v) for v in ("s0", "d", "abs_t"))
    with given(
        s0 > 0,
        8 * d <= s0,
        abs_t <= 8 * d + s0,
        example=[s0 == 1, d == Rat(1, 8), abs_t == 2],
    ):
        return show(abs_t <= 2 * s0)


@theorem
def one_minus_e_squared_is_at_most_one_32nd():
    """1 - e^2 = 2 t H^2 p^2/(rho K^2).  On the tube |t| <= 2 sigma0 and |H^2 p^2| <= 4K
    (H <= 2 sqrt(K)/p), so |1 - e^2| <= 2 (2 sigma0)(4K)/(rho K^2) = 16 sigma0/(rho K)
    <= 1/32 when sigma0 <= rho K/512.  Also |e| <= 17/16 from e^2 <= 33/32."""
    s0, rhoK, absval = (unknown(v) for v in ("s0", "rhoK", "absval"))
    with given(
        s0 > 0,
        rhoK > 0,
        512 * s0 <= rhoK,
        absval * rhoK <= 16 * s0,
        example=[s0 == 1, rhoK == 512, absval == Rat(1, 32)],
    ):
        return show(absval <= Rat(1, 32))


@theorem
def u_is_at_most_twenty_one_tenths():
    """u = 1 + e cos(theta - phi), |e cos(theta - phi)| <= |e| cosh sigma0
    <= (17/16)(1 + sigma0^2), sigma0 <= 1/100: |u| <= 1 + (17/16)(10001/10000)
    = 330017/160000 < 21/10."""
    return Rat(330017, 160000) <= Rat(21, 10)


@theorem
def f_is_at_most_600_sqrt_K_p_cubed():
    """|f| = K^2 |u|^2 |1/H|^3 / |n(a)| <= K^2 (21/10)^2 (4p/sqrt K)^3 2
    = 128 (441/100) sqrt(K) p^3 = 564.48 sqrt(K) p^3 <= 600 sqrt(K) p^3.  C_f = 600 sqrt(K)."""
    rank = unknown("rank")  # rank = p/sqrt(K) in [0, 1]
    with given(rank >= 0, rank <= 1, example=[rank == 0]):
        return show(Rat(441, 100) * 128 * rank**3 <= 600 * rank * rank * rank)


# ==========================================================================================
# 6.  The inner Kepler block (K)
# ==========================================================================================


@theorem
def the_inner_eccentricity_gives_a_kepler_contraction():
    """On the real arc |b| <= 1/5, and a mass-only polydisc keeps |b| <= 1/4.  So Kepler's
    equation F -> lambda + kappa sin F - eta cos F is a contraction with constant
    e_in = |b| <= 1/4 < 1: the eccentric longitude F, and with it q, q', is holomorphic on a
    mass-only strip in lambda."""
    e_in = unknown("e_in")
    with given(e_in > 0, e_in <= Rat(1, 4), example=[e_in == Rat(1, 4)]):
        return show(e_in < 1)


@theorem
def the_inner_collision_stays_at_mass_only_distance():
    """On the real arc the inner separation is r >= 1/2; a phase polydisc of radius sigma0 moves
    q by at most L sigma0, L mass-only.  So r >= 1/2 - L sigma0 >= 1/4 once L sigma0 <= 1/4:
    the inner element map (q, q') -> (a, kappa, eta), algebraic in (q, q') with the only
    singularity |q| = 0, is holomorphic with mass-only bounds, and with it DPhi_in."""
    r0, L, s0, r = (unknown(v) for v in ("r0", "L", "s0", "r"))
    with given(
        r0 >= Rat(1, 2),
        L >= 0,
        s0 > 0,
        L * s0 <= Rat(1, 4),
        r >= r0 - L * s0,
        example=[r0 == Rat(1, 2), L == 1, s0 == Rat(1, 4), r == Rat(1, 4)],
    ):
        return show(r >= Rat(1, 4))


# ==========================================================================================
# 7.  The section dimension (IC, made precise)
# ==========================================================================================


@theorem
def the_section_loses_three_dependent_directions():
    """Note 184 section 3 (read): coordinates on the section are (lambda, t, (u1, u2, phi, v)),
    so five slow coordinates.  The leaves' x has eight (theta, t, a, kappa, eta, c, phi, v):
    a = a(t), kappa = p^2 u1, eta = p^2 u2 are three dependent directions (a from
    I = I_inf + p^2 t, kappa/eta from b = p^2 (u1 i + u2 g)).  8 - 3 = 5."""
    m_leaf, m_sec = (unknown(v) for v in ("m_leaf", "m_sec"))
    with given(m_leaf == 8, m_sec == 5, example=[m_leaf == 8, m_sec == 5]):
        return show(m_leaf - 3 == m_sec)


# ==========================================================================================
# 7b.  The assembly division |Ghat| <= 2, from the READ row bounds (J10)
# ==========================================================================================


@theorem
def ghat_is_bounded_by_two():
    """|Ghat| = |X_x| / |1 + f g1|, and Ghat = X_x/(1 + delta_l/n(a)).  With the READ bounds
    |X_x| <= 11/10 and |delta_l/n(a)| <= 1/10 (J10; the second gives |1 + f g1| >= 9/10),
    |Ghat| <= (11/10)/(9/10) = 11/9 < 2 = g0.  So the assembly's division is exact arithmetic on
    the read constants; the constants themselves are J10."""
    xa, da, ga = (unknown(v) for v in ("xa", "da", "ga"))
    with given(
        xa >= 0,
        xa <= Rat(11, 10),
        da >= Rat(9, 10),
        ga * da == xa,
        example=[xa == Rat(11, 10), da == Rat(9, 10), ga == Rat(11, 9)],
    ):
        return show(ga <= 2)


# ==========================================================================================
# 8.  The exponent arithmetic of E1, and the cofactor scalar check for every m >= 1
# ==========================================================================================


def cofactor_ratio(m, x, pi_):
    """Upper bound of beta_hat'/beta_hat for one Newton step, x = n delta, mu = 4 x.  Pieces
    (r3-k2-graph-nf-chart-bounds-uniform-in-d section 4): Lie 4 pi m mu; dP
    pi (m+1) mu/(1 - rho); T pi^2 mu^2 (m+2)/(1 - rho)^2; all times 2/(1 - eta),
    eta = m pi mu, rho = pi mu."""
    mu = 4 * x
    rho = pi_ * mu
    eta = m * pi_ * mu
    bracket = 4 * pi_ * m + pi_ * (m + 1) / (1 - rho) + pi_**2 * mu * (m + 2) / (1 - rho) ** 2
    return 2 * mu * bracket / (1 - eta), rho, eta


@theorem
def the_cofactor_ratio_is_at_most_one_32nd_on_the_finite_range():
    """Exact evaluation of the sibling's cofactor_ratio over 1 <= m <= 3000, pi at its upper
    end: r <= 1/32, and rho, eta <= 1/100.  A finite exact check (no float); complete for the
    application (m = 8, or the section m = 5).  Later theorems give the bound for all m."""
    for m in range(1, 3001):
        x = Rat(1, 6400 * (m + 1))
        if 200 * (m + 1) * x != Rat(1, 32):
            return False
        r, rho, eta = cofactor_ratio(m, x, PI_UP)
        if not r <= Rat(1, 32):
            return False
        if not (rho <= Rat(1, 100) and eta <= Rat(1, 100)):
            return False
        r2, _, _ = cofactor_ratio(m, x / 2, PI_UP)
        if not r2 <= r:
            return False
    return True


@theorem
def mu_times_m_is_at_most_one_over_1600():
    """mu = 1/(1600 (m+1)), m >= 1: mu m = m/(1600 (m+1)) <= 1/1600."""
    m, mu = (unknown(v) for v in ("m", "mu"))
    with given(m >= 1, mu * 1600 * (m + 1) == 1, example=[m == 1, mu == Rat(1, 3200)]):
        return show(mu * m <= Rat(1, 1600))


@theorem
def mu_times_m_plus_1_is_one_over_1600():
    """mu = 1/(1600 (m+1)): mu (m+1) = 1/1600 exactly."""
    m, mu = (unknown(v) for v in ("m", "mu"))
    with given(m >= 1, mu * 1600 * (m + 1) == 1, example=[m == 1, mu == Rat(1, 3200)]):
        return show(mu * (m + 1) == Rat(1, 1600))


@theorem
def m_plus_2_is_at_most_three_halves_of_m_plus_1():
    """m >= 1: m + 2 <= (3/2)(m + 1)."""
    m = unknown("m")
    with given(m >= 1, example=[m == 1]):
        return show(m + 2 <= 3 * (m + 1) / 2)


@theorem
def mu_squared_times_m_plus_2_is_at_most_three_over_2_1600_squared():
    """mu = 1/(1600 (m+1)), m >= 1: mu <= 1/1600 and m + 2 <= (3/2)(m+1), so
    mu^2 (m+2) <= (3/2) mu mu(m+1) = (3/2) mu/1600 <= 3/(2 1600^2)."""
    m, mu = (unknown(v) for v in ("m", "mu"))
    with given(
        m >= 1,
        mu * 1600 * (m + 1) == 1,
        mu <= Rat(1, 1600),
        m + 2 <= 3 * (m + 1) / 2,
        example=[m == 1, mu == Rat(1, 3200)],
    ):
        return show(mu**2 * (m + 2) <= Rat(3, 2 * 1600**2))


@theorem
def the_numeric_majorant_is_below_499_over_500():
    """The three rational majorants of the one-step ratio, pi at its upper end and
    1/(1-rho) <= 1000/999 (rho < 1/1000):
    256 pi/1600 + 64 pi/(1600 (1-rho)) + 96 pi^2/(2 1600^2 (1-rho)^2) <= 499/500.
    Since eta < 1/500, this is 64 mu bracket <= 1 - eta, i.e. Theta_step <= 1/32 for every
    m >= 1."""
    l1 = (256 * PI_UP) / 1600
    l2 = (64 * PI_UP) / (1600 * Rat(999, 1000))
    l3 = (96 * PI_UP**2) / (1600**2 * Rat(999, 1000) ** 2)
    return l1 + l2 + l3 <= Rat(499, 500)


@theorem
def the_choice_of_n_gives_theta_at_most_one_32nd():
    """n = floor(c/p^3), c = sigma0/(6400 (m+1) C_M), delta = C_M p^3/sigma0.  Then
    n delta <= (c/p^3) C_M p^3/sigma0 = 1/(6400 (m+1)), so Theta = 200 (m+1) n delta <= 1/32."""
    m, c, p, p3, s0, CM, n, delta, Th = (
        unknown(v) for v in ("m", "c", "p", "p3", "s0", "CM", "n", "delta", "Th")
    )
    with given(
        m >= 1,
        p > 0,
        p3 == p * p * p,
        s0 > 0,
        CM > 0,
        c * 6400 * (m + 1) * CM == s0,
        delta * s0 == CM * p3,
        n * p3 <= c,
        Th == 200 * (m + 1) * n * delta,
        example=[
            m == 1,
            c == 1,
            p == 1,
            p3 == 1,
            s0 == 12800,
            CM == 1,
            n == 1,
            delta == Rat(1, 12800),
            Th == Rat(1, 32),
        ],
    ):
        return show(Th <= Rat(1, 32))


@theorem
def thirty_two_to_the_minus_n_is_below_e_to_the_minus_3n():
    """e < 2.72 and 2.72^3 < 32, so e^3 < 32 and 32^(-n) <= e^(-3n).  (e < 2.72 is the
    textbook value 2.718281...; the cube is exact.)"""
    return Rat(272, 100) ** 3 < 32


@theorem
def the_three_in_the_exponent_costs_three_units_of_n():
    """3n >= 3c/p^3 - 3, so e^(-3n) <= e^3 exp(-3c/p^3).  Exponent bookkeeping only:
    (-3 n) = -(3c/p^3 - 3) at the floor n = c/p^3 - 1, i.e. -(3c/p^3) + 3."""
    c, p = (unknown(v) for v in ("c", "p"))
    with given(c > 0, p > 0, example=[c == 3, p == 1]):
        return show(-(3 * c / p**3 - 3) == -3 * c / p**3 + 3)


@theorem
def b0_equals_three_c_is_free_of_d():
    """b0 = 3c and c = sigma0/(6400 (m+1) C_M).  sigma0, C_M and m are mass-only, so b0 is
    free of d (and of p).  b0 6400 (m+1) C_M = 3 sigma0."""
    s0, CM, m, c, b0 = (unknown(v) for v in ("s0", "CM", "m", "c", "b0"))
    with given(
        m >= 1,
        s0 > 0,
        CM > 0,
        c * 6400 * (m + 1) * CM == s0,
        b0 == 3 * c,
        example=[m == 1, s0 == 3, CM == 1, c == Rat(3, 12800), b0 == Rat(9, 12800)],
    ):
        return show(b0 * 6400 * (m + 1) * CM == 3 * s0)


# ==========================================================================================
# 9.  The H6 cutoff: beta = c0 - 17a/2 > 6a
# ==========================================================================================


@theorem
def the_h6_cutoff_makes_beta_exceed_six_a():
    """a = c0/N_H with N_H >= 18.  beta = c0 - 17a/2.  beta > 6a iff c0 > (29/2) a iff
    N_H > 29/2, which N_H >= 18 gives.  So the Faa di Bruno q = 4 route (needing beta > 6a)
    is met by the H6 cutoff with no further condition."""
    c0, a, NH, beta = (unknown(v) for v in ("c0", "a", "NH", "beta"))
    with given(
        c0 > 0,
        NH >= 18,
        a * NH == c0,
        beta == c0 - Rat(17, 2) * a,
        example=[c0 == 18, NH == 18, a == 1, beta == Rat(19, 2)],
    ):
        return show(beta > 6 * a)


# ==========================================================================================
# 10.  Steps not shown.
# ==========================================================================================


@theorem
def joins_of_the_remaining_steps():
    """Steps that are not shown, named so that --sorries lists them."""
    return (
        sorry(
            "CHART (the explicit chart, read): the parent's phase coordinates are the EXPLICIT "
            "chart (lambda, t_B, z) of h41 section 2 (mass-only C^8 norm, r2-g2-corrected-"
            "interface-contract section 1), in which X_x and delta_l are the exact reduced rates "
            "built, by the chain rule, from the explicit chart functions q, V, s, h, the frame "
            "(k,m,c,l,f,g), H, e, A, N, b and the tides calF(N,w), Theta(N,w) (arc-field sections "
            "2 to 4).  The frame (section 4 of the .md), the row shape (section 5, with the "
            "CORRECT tide form calF = G(N - alpha w) - G(N + beta_m w)) and the outer/Kepler "
            "blocks are proved in this leaf; what is READ is that the chart functions are the "
            "explicit rational functions of h41 and that the field in these coordinates is their "
            "chain-rule derivative.  S4a (the note-183 normal form) is NOT needed here: it is the "
            "difference between the explicit chart and the normal-form chart and enters only E3."
        )
        and sorry(
            "AVG: the analytic steps of the one-Newton-step lemma (r2-g2-one-frequency-averaging-"
            "explicit sections 3 to 5): the kernel K1 to K3; Cauchy in the weighted polydisc, the "
            "weighted operator norm bound, the Neumann series and the two Taylor disc estimates; "
            "injectivity, holomorphy of the pull-back and composition of the n charts.  Standard "
            "and written inline there, not machine checked."
        )
        and sorry(
            "IC (the section interface).  Note 184 section 3 (read) gives the section coordinates "
            "as (lambda, t, (u1, u2, phi, v)): FIVE slow coordinates with t the band coordinate.  "
            "The leaves' x has EIGHT slow components (theta, t, a, kappa, eta, c, phi, v), of "
            "which a = a(t) (I = I_inf + p^2 t), kappa = p^2 u1, eta = p^2 u2 (b = p^2(u1 i + "
            "u2 g)) are three dependent directions; so the 'polydisc of radius sigma0 in every "
            "variable' U_{sigma0,tau0}(X) is a formal object over an over-parametrised space.  "
            "Either reading must be told apart: if the phase variables are the normal-form "
            "coordinates of note 183, expressing the physical frame needs S4a.  E1 as posed uses "
            "the explicit chart; the pull-back of CH-lambda to the genuine section coordinates is "
            "this interface.  It does not change the RATE: the scalar check (section 8 of the .md) "
            "holds for every m >= 1, so m = 5 or 8 or the formal 8 all give Theta <= 1/32."
        )
        and sorry(
            "E2: the normal-form field has no j component, so the normal-form return map is "
            "(lambda + omega0(j), j).  The Newton scheme of r2-g2 gives a lambda-free "
            "drift Fhat_n, not necessarily with zero j-component (r2-g2 section 9, NF-ham). "
            "A Lie-scheme normal form whose Hamiltonian is lambda-free would give "
            "j' = -dK_nf/dlambda = 0; the estimates are not written.  The alternative "
            "(J-flux) gives only mean e2 = O(N^2), not zero.  Open."
        )
        and sorry(
            "E3: the real return map and the normal return map differ in C^5 in (lambda, j), in j "
            "units, by at most C p^-m d^(-17/2) times the remainder.  Needs the f-module (MOD-est) "
            "and the tau-clock comparison CMP-k of r2-g2-joint-regime sections 5 and 6; both are "
            "named sorries there.  This is the ONLY place S4a is needed."
        )
    )


# Prints:
#
#     E1 = CH-lambda + AVG + one scalar check.  CH-lambda is proved from (CHART) the explicit
#     chart: the frame block (F), the CORRECTED row block (W) (calF = G(N - alpha w) -
#     G(N + beta_m w), denominators |N -+ c w|^2 >= 3/16; u DOES vanish inside the polydisc but only
#     in nonnegative powers) and the outer/Kepler blocks (O), (K).  E1's normal-form chart is the
#     AVG output; S4a enters only E3.  Residual: AVG and the section interface IC (note 184: the
#     section is 6-dimensional, the leaves' x over-parametrises by 3).  b0 free of d; H6 gives
#     beta > 6a.
#
@main
def summary():
    print(
        "E1 = CH-lambda + AVG + one scalar check.  CH-lambda is proved from (CHART) the explicit "
        "chart: the frame block (F), the CORRECTED row block (W) (calF = G(N - alpha w) - "
        "G(N + beta_m w), denominators |N -+ c w|^2 >= 3/16; u DOES vanish inside the polydisc but "
        "only in nonnegative powers) and the outer/Kepler blocks (O), (K).  E1's normal-form chart "
        "is the AVG output; S4a enters only E3.  Residual: AVG and the section interface IC "
        "(note 184: the section is 6-dimensional, the leaves' x over-parametrises by 3).  b0 free "
        "of d; H6 gives beta > 6a."
    )
