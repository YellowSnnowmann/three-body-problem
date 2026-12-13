"""Scalar and identity checks for lemma h4-k2-graph-chlambda-d-free-tube (see the .md beside it).

CH-lambda of r3-k2-graph-nf-chart-bounds-uniform-in-d, on a *full* polydisc of mass-only widths
(sigma0 in (theta, t, z), tau0 in lambda) around the real band X, for every d in (0, d0] and every
p in (0, p0].  p0 = 1/100 is mass-only; it makes the parent's asymptotic regime explicit in the
lemma statement (review issue 4) and meets the finitely many mass-only conditions.

This version works in the *ambient* chart: the slow coordinates are the osculating elements
x = (theta, t, a, kappa, eta, c, phi, v), with (a, kappa, eta, c) FREE.  Then the state
(q, u, Y, V) and everything built from it are EXPLICIT functions of x (section 4), so f and Ghat
are explicit; holomorphicity is inspection plus the denominator bounds below.  The reduced
equations of motion (section 3 of the .md) and the R^-2 rate structure (section 7) are DERIVED there
from Newton's law; this file checks only the scalar identities they reduce to and no calculus, and
no float run is used (the equinoctial identity was spot-checked numerically outside the proof).

What this program checks (exact rational arithmetic):

  1. The domain.  Band t in [d/4, 8d], d0 <= sigma0/8: a polydisc of radius sigma0 in t reaches
     Re t in [-sigma0, 2 sigma0].  With 512 sigma0 <= rho K and H^2 p^2 <= 4K this gives
     |1 - e^2| <= 1/32, so e^2 in [31/32, 33/32].  The principal root e is holomorphic; the branch
     point t_* = rho K^2/(2 H^2 p^2) is outside the tube (|t_*| >= rho K/8; distance >= 31 rho K/256,
     not the old false >= rho K/4).  (Section 5 of the .md; section 1 here.)
  2. The conic identities.  A.N = e cos(theta - phi) by frame orthonormality, u = 1 + A.N, and
     R^-1 = K u/H^2 is a POLYNOMIAL in u: R^-k = (K u/H^2)^k.  No bare R, no fractional power of u.
     The companion velocity V = (K/H)(e sin(theta-phi) N + u Nperp) reproduces A = (V x h)/K - N.
     (Section 4 of the .md; section 2 here.)
  3. Bounded denominators of the explicit chart.  |s| > 1/2, l > 1/2, |D| >= 1/2,
     |N +- c w| >= 1/2, |H| in [sqrt(K)/(4p), 2 sqrt(K)/p].  (Section 6 of the .md; section 3 here.)
  4. The R^-2 rate structure.  The tide is R^-2 times a rational function of (N, w); the Kepler
     parts of the eccentricity-vector rates cancel (BAC-CAB); s' + rho h' = 0 by rho K nu = gamma;
     every chart rate is R^-2 times a bounded factor; clock = R^2/H meets R^-2 to leave 1/H.
     (Section 7 of the .md; section 4 here.)
  5. f.  |u| <= 21/10 and |f| <= 600 sqrt(K) p^3, and f is free of lambda.  (Section 8 of the .md;
     section 5 here.)
  6. Ghat.  |X_x| <= 11/10, |delta_l/n| <= 1/10, so |Ghat| <= 11/9 < 2.  (Section 8 of the .md;
     section 6 here.)
  7. The tube necessarily contains the u = 0 locus, so the full-polydisc claim is the honest one.
     (Section 9 of the .md; section 7 here.)

Joins, and whether this program checks them:

  J1  (re-derived, not read; checked here)  The conic identities 1/R = K u/H^2,
      B = K^2(|A|^2-1)/(2H^2) and 1 - e^2 = 2 t H^2 p^2/(rho K^2) are algebraic consequences of the
      definitions A = (V x h)/K - N, B = |V|^2/2 - K/R, h = Y x V, N = Y/R.  They are checked below
      in the_reciprocal_radius_identity_follows_from_the_definitions,
      the_binding_identity_follows_from_the_definitions and one_minus_e_squared_is_linear_in_t.
      Note 95 is read only for the definitions, units and notation.
  J2  The osculating-element chart: the coordinates x = (theta, t, a, kappa, eta, c, phi, v) are the
      elements of notes 95/183/184, and the state (q, u, Y, V) is their explicit function via the
      equinoctial formula (1.2), the velocity (1.3), the outer ellipse (3.1) and the frame (3.2).
      This is the one primitive (OSC-CHART).  The reduced equations of motion, the holomorphicity
      and every denominator bound are proved outside it (sections 3-7 of the .md and this program).
  J3  The Kepler/Runge-Lenz invariance of the eccentricity vectors (Runge-Lenz); the BAC-CAB
      identity q x (q x u) = q(q.u) - (q.q)u is checked below.
  J4  Cauchy in a polydisc, the principal square root in the right half-plane, the identity theorem
      (standard, written inline in the .md).

Program residuals of the cited sibling h4-k2-graph-lambda-tube.chem.py: its theorem
the_two_separations_are_rational_squares is false (line 107) and its apse reduction raises a
TypeError (line 193).  None of its theorems is used here; its chart formulas (3.1), (3.2) are
re-derived in sections 3-4 of the .md and re-checked by the theorems below.

Named sorry (listed by --sorries): OSC-CHART.
"""

from fractions import Fraction as Rat

from chemlean import *


# ---------------------------------------------------------------------------------------------------------
# 1.  The real band, the tube, and the t-domain (the crux of the parent leaf).
# ---------------------------------------------------------------------------------------------------------


@theorem
def the_polydisc_in_t_reaches_at_most_twice_sigma0():
    """The band has t in [d/4, 8d] and d <= d0 <= sigma0/8.  A polydisc of radius sigma0 in t around
    a band point reaches t + sigma0 <= 8d + sigma0 <= 2 sigma0 and t - sigma0 >= d/4 - sigma0 >= -sigma0."""
    d, s0 = unknown("d"), unknown("sigma0")
    with given(d > 0, s0 > 0, 8 * d <= s0, example=[d == 1, s0 == 8]):
        return show(8 * d + s0 <= 2 * s0) and show(-s0 <= d / 4 - s0)


@theorem
def one_minus_e_squared_is_at_most_one_thirty_second_on_the_tube():
    """|1 - e^2| = 2 |t| H^2 p^2 / (rho K^2).  On the tube |t| <= 2 sigma0 and H^2 p^2 <= 4K, so
    |1 - e^2| <= 16 sigma0/(rho K) <= 16/512 = 1/32.  Hence e^2 in [31/32, 33/32], and e^2 >= 31/32
    > 5/12.  The arc-field half-strip gives e^2 >= 5/12 only for Re t <= 7d; the tube reaches
    Re t = 8d + sigma0, and the linear bound still gives e^2 >= 31/32."""
    s0, rho, K = unknown("sigma0"), unknown("rho"), unknown("K")
    with given(s0 > 0, rho > 0, K > 0, 512 * s0 <= rho * K, example=[s0 == 1, rho == 512, K == 1]):
        return (
            show(2 * (2 * s0) * (4 * K) / (rho * K**2) <= Rat(1, 32))
            and show(Rat(1, 32) < Rat(1, 8))
            and show(Rat(31, 32) > Rat(5, 12))
        )


@theorem
def the_outer_eccentricity_lies_in_a_fixed_sector():
    """e^2 in [31/32, 33/32] gives e in [sqrt(31/32), sqrt(33/32)].  Squaring the endpoints:
    9/10 <= sqrt(31/32) and sqrt(33/32) <= 17/16.  So e is bounded away from 0 and from infinity,
    and the principal root is single valued."""
    return Rat(81, 100) <= Rat(31, 32) and Rat(33, 32) <= Rat(17, 16) ** 2


@theorem
def the_root_argument_stays_in_the_right_half_plane():
    """The argument of e is 1 - 2 t H^2 p^2/(rho K^2).  Its real part is at least
    1 - 16 sigma0/(rho K) >= 1 - 1/32 > 0.  Hence the principal square root is holomorphic on the
    whole tube, and the branch point t_* = rho K^2/(2 H^2 p^2) is outside it: |t_*| >= rho K/8 since
    |H^2 p^2| <= 4K, while |t| <= 2 sigma0 <= rho K/256, a distance >= 31 rho K/256."""
    s0, rho, K = unknown("sigma0"), unknown("rho"), unknown("K")
    with given(s0 > 0, rho > 0, K > 0, 512 * s0 <= rho * K, example=[s0 == 1, rho == 512, K == 1]):
        return show(16 * s0 / (rho * K) <= Rat(1, 32)) and show(Rat(1, 32) < 1)


@theorem
def the_branch_point_distance_is_thirty_one_over_two_fifty_six():
    """The branch point is t_* = rho K^2/(2 H^2 p^2).  With H^2 p^2 <= 4K, |t_*| >= rho K/8.  The tube
    has |t| <= 2 sigma0 <= rho K/256 (512 sigma0 <= rho K), so the distance is >= rho K/8 - rho K/256
    = 31 rho K/256.  This corrects the old claim '>= rho K/4', which was false: 31/256 < 1/4 (still
    positive, so the principal root stays single valued).  Program check of the arithmetic only."""
    return (
        Rat(1, 8) - Rat(1, 256) == Rat(31, 256)
        and 0 < Rat(31, 256)
        and Rat(31, 256) < Rat(1, 4)
    )


# ---------------------------------------------------------------------------------------------------------
# 2.  The conic identities: u = 1 + A.N, R^-1 = K u/H^2, and the companion velocity is A.
# ---------------------------------------------------------------------------------------------------------


@theorem
def the_conic_identity_is_linear_in_the_frame():
    """A.N = e (cos phi f + sin phi g).(cos theta f + sin theta g).  With the frame orthonormal in
    the bilinear sense (f.f = 1, g.g = 1, f.g = 0, substituted below) this is
    e (cos phi cos theta + sin phi sin theta) = e cos(theta - phi).  So u = 1 + A.N
    = 1 + e cos(theta - phi):  a polynomial in the bounded chart function cos(theta - phi), no R."""
    cf, sf, ct, st = (unknown(n) for n in ("cf", "sf", "ct", "st"))
    bilinear = cf * ct * 1 + cf * st * 0 + sf * ct * 0 + sf * st * 1
    return show(bilinear == ct * cf + st * sf)


@theorem
def the_eccentric_anomaly_gives_the_focus_distance():
    """The equinoctial formula (section 4) is the eccentric-anomaly parametrisation
    q/a = (cos E - e) P + sqrt(1-e^2) sin E Q.  Its squared length is the focus distance:
    (cos E - e)^2 + (1 - e^2) sin^2 E = (1 - e cos E)^2, i.e. |q| = a(1 - e cos E).  Checked
    with c = cos E, s = sin E, c^2 + s^2 = 1 (the program's polynomial model of the circle)."""
    c, s, e = unknown("c"), unknown("s"), unknown("e")
    with given(c * c + s * s == 1, example=[c == 1, s == 0, e == 0]):
        return show((c - e) ** 2 + (1 - e**2) * s**2 == (1 - e * c) ** 2)


@theorem
def the_reciprocal_radius_is_a_polynomial_in_u():
    """1/R = K u/H^2 gives R^-k = (K u/H^2)^k.  Square: (K u/H^2)^2 H^4 = K^2 u^2.  So every R^-k
    is a polynomial in u and H with holomorphic coefficients: there is no fractional power of u
    and no square root, hence no branch, even where u vanishes."""
    K, u, H = unknown("K"), unknown("u"), unknown("H")
    with given(K > 0, H > 0, example=[K == 1, u == 2, H == 1]):
        return show((K * u / H**2) ** 2 * H**4 == K**2 * u**2)


@theorem
def the_outer_velocity_reproduces_the_outer_eccentricity_vector():
    """The companion velocity V = (K/H)(e sin(theta-phi) N + u Nperp) of lambda-tube (3.1) is the
    unique V with A = (V x h)/K - N = e(cos phi f + sin phi g).  Check the frame relation
    N x m = -Nperp, Nperp x m = N (with h = H m).  In the frame basis f = (1,0,0), g = (0,1,0),
    m = (0,0,1) and theta = 0:  N = (1,0,0), Nperp = (0,1,0), V = (K/H)(-e sin phi, u, 0),
    h = (0,0,H).  Then (V x h)_x = K u and (V x h)_y = K e sin phi, so (V x h)/K - N
    = (u - 1, e sin phi, 0) = e(cos phi, sin phi, 0) since u - 1 = e cos(phi - 0).  Both
    components and the vanishing of the third are shown; the frame is orthonormal there."""
    Vx, Vy, Hz, K, e, u, sp, cp = (unknown(n) for n in ("Vx", "Vy", "Hz", "K", "e", "u", "sp", "cp"))
    with given(
        Hz > 0, K > 0, sp * sp + cp * cp == 1,
        Vx * Hz == -K * e * sp, Vy * Hz == K * u, u == 1 + e * cp,
        example=[K == 1, e == Rat(1, 2), cp == 1, sp == 0, u == Rat(3, 2), Hz == 1, Vx == 0, Vy == Rat(3, 2)],
    ):
        # component x of (V x h)/K - N, with N = (1, 0, 0); (V x h)_x = Vy Hz
        return (
            show(Vy * Hz / K - 1 == e * cp)
            and show(-Vx * Hz / K == e * sp)
        )


@theorem
def the_binding_identity_runs_backwards_to_the_t_branch():
    """The algebra of (3.1): 1 - e^2 = 2 t H^2 p^2/(rho K^2) rearranges to
    t = (1 - e^2) rho K^2/(2 H^2 p^2).  The tube bound on the right (|1 - e^2| <= 1/32, section 3 of
    the .md) is what makes the e-branch and the t-branch agree and keeps the root off its branch
    point; that bound is shown in one_minus_e_squared_is_at_most_one_thirty_second_on_the_tube."""
    rho, K, H, p, t, e = (unknown(n) for n in ("rho", "K", "H", "p", "t", "e"))
    with given(
        rho > 0, K > 0, H > 0, p > 0,
        t * 2 * H**2 * p**2 == (1 - e**2) * rho * K**2,
        example=[rho == 1, K == 1, H == 1, p == 1, t == Rat(3, 8), e == Rat(1, 2)],
    ):
        return show(t * 2 * H**2 * p**2 / (rho * K**2) == 1 - e**2)


@theorem
def the_reciprocal_radius_identity_follows_from_the_definitions():
    """A = (V x h)/K - N with h = Y x V and N = Y/R.  Work in the frame h = (0, 0, H), so
    V x h = (V2 H, -V1 H, 0) and (V x h).Y = (Y1 V2 - Y2 V1) H = |h|^2 = H^2 (the last equality is
    the definition h = Y x V).  Hence A.N = (V x h).Y/(R K) - 1 = H^2/(R K) - 1 and
    u = 1 + A.N = H^2/(R K), i.e. 1/R = K u/H^2.  Derived from the definitions, not read from
    note 95 (its identity is the same statement)."""
    Y1, Y2, V1, V2, H, K, R = (unknown(n) for n in ("Y1", "Y2", "V1", "V2", "H", "K", "R"))
    with given(
        H > 0, K > 0, R > 0, Y1 * Y1 + Y2 * Y2 == R * R, Y1 * V2 - Y2 * V1 == H,
        example=[Y1 == 1, Y2 == 0, V1 == 0, V2 == 1, H == 1, K == 1, R == 1],
    ):
        cross_h_dot_Y = Y1 * (V2 * H) + Y2 * (-V1 * H)
        AN = cross_h_dot_Y / (R * K) - 1
        return (
            show(cross_h_dot_Y == H**2)
            and show(1 + AN == H**2 / (R * K))
            and show((H**2 / (R * K)) * R * K == H**2)
        )


@theorem
def the_binding_identity_follows_from_the_definitions():
    """B = |V|^2/2 - K/R and A = (V x h)/K - N with h = Y x V.  Since V is perpendicular to
    h = Y x V, its component along h vanishes, so with h = (0, 0, H) we have V = (V1, V2, 0):
    |V x h|^2 = H^2 (V1^2 + V2^2) = |V|^2 H^2, and (V x h).N = (V x h).Y/R = H^2/R.  Therefore
    |A|^2 - 1 = |V|^2 H^2/K^2 - 2 H^2/(R K), and K^2(|A|^2-1)/(2 H^2) = |V|^2/2 - K/R = B.
    Derived from the definitions, not read from note 95."""
    Y1, Y2, V1, V2, H, K, R = (unknown(n) for n in ("Y1", "Y2", "V1", "V2", "H", "K", "R"))
    with given(
        H > 0, K > 0, R > 0, Y1 * Y1 + Y2 * Y2 == R * R, Y1 * V2 - Y2 * V1 == H,
        example=[Y1 == 1, Y2 == 0, V1 == 0, V2 == 1, H == 1, K == 1, R == 1],
    ):
        cross_h_sq = (V2 * H) ** 2 + (-V1 * H) ** 2
        Vsq = V1**2 + V2**2
        A_sq_minus_1 = cross_h_sq / K**2 - 2 * H**2 / (R * K)
        B = Vsq / 2 - K / R
        return (
            show(cross_h_sq == Vsq * H**2)
            and show(K**2 * A_sq_minus_1 / (2 * H**2) == B)
        )


@theorem
def one_minus_e_squared_is_linear_in_t():
    """With e^2 = |A|^2 and B = K^2(|A|^2-1)/(2H^2) from the theorem above, 1 - e^2 = -(|A|^2-1)
    = -2 H^2 B/K^2.  Substituting B = -t p^2/rho (the definition t = -rho B/p^2) gives
    1 - e^2 = 2 t H^2 p^2/(rho K^2): linear in t.  This is the parent's crux, as an identity, so the
    wider polydisc costs nothing."""
    e2, B, t, rho, p, H, K = (unknown(n) for n in ("e2", "B", "t", "rho", "p", "H", "K"))
    with given(
        H > 0, K > 0, rho > 0, p > 0,
        (1 - e2) * K**2 == -2 * H**2 * B, B * rho == -t * p**2,
        example=[e2 == Rat(1, 2), B == -Rat(1, 4), t == Rat(1, 4), rho == 1, p == 1, H == 1, K == 1],
    ):
        return show(1 - e2 == 2 * t * H**2 * p**2 / (rho * K**2))


# ---------------------------------------------------------------------------------------------------------
# 3.  Bounded denominators of the explicit chart (section 4 of the .md).
# ---------------------------------------------------------------------------------------------------------


@theorem
def the_inner_eccentricity_is_at_most_zero_point_five():
    """|kappa|, |eta| <= 3/10 + sigma0 on the tube, so e_in^2 = kappa^2 + eta^2 <= 2 (3/10 + 1/100)^2
    = 2 (31/100)^2 = 1922/10000 <= 1/4.  So e_in <= 1/2, the Kepler derivative D = 1 - kappa cos F
    + eta sin F >= 1 - e_in >= 1/2, and the contraction for F = lambda + kappa sin F - eta cos F has
    ratio e_in <= 1/2 < 1."""
    return 2 * Rat(31, 100) ** 2 <= Rat(1, 4) and Rat(1, 2) == Rat(1, 2)


@theorem
def the_kepler_contraction_denominator_is_at_least_a_half():
    """D = 1 - kappa cos F + eta sin F >= 1 - sqrt(kappa^2 + eta^2) >= 1 - e_in >= 1 - 1/2 = 1/2,
    by Cauchy-Schwarz on (kappa, eta).(cos F, sin F)."""
    ein, D = unknown("e_in"), unknown("D")
    with given(ein <= Rat(1, 2), D == 1 - ein, example=[ein == Rat(1, 4), D == Rat(3, 4)]):
        return show(D >= Rat(1, 2))


@theorem
def the_inclination_cosine_leaves_l_above_a_half():
    """|c| <= 3/4 + sigma0 <= 4/5 on the tube, so l = sqrt(1 - c^2) is holomorphic and
    l >= sqrt(1 - (4/5)^2) = 3/5 > 1/2 (1 - 16/25 = 9/25).  The frame reconstruction divides by l."""
    c = unknown("c")
    with given(c <= Rat(4, 5), c >= -Rat(4, 5), example=[c == 0]):
        return show(1 - c**2 >= Rat(9, 25)) and show(Rat(9, 25) > Rat(1, 4))


@theorem
def the_inner_angular_momentum_is_bounded_below():
    """|s|^2 = a (1 - e_in^2) with a >= 7/10 - sigma0 >= 2/3 on the tube and e_in <= 1/2.  So
    |s|^2 >= (2/3)(1 - 1/4) = 1/2, and |s| >= 1/sqrt(2) > 1/2.  The frame reconstruction divides
    by |s|."""
    a, ein = unknown("a"), unknown("e_in")
    with given(a >= Rat(2, 3), ein <= Rat(1, 2), ein >= 0, example=[a == 1, ein == 0]):
        return show(a * (1 - ein**2) >= Rat(1, 2))


@theorem
def the_tide_denominators_are_bounded_below():
    """|N +- c w| >= 1 - |c| |w| >= 1 - |w| >= 1/2, because |N| = 1 and
    |w| = |q| K |u|/H^2 <= 2 K (21/10)(16 p^2/K) = 67.2 p^2 <= 1/2 for p <= p0 (section 6 of the .md).
    So G(N +- c w) is holomorphic with a mass-only bound.  (The parallel leaf's scalar form
    (1 +- beta_m w)^-3 would need q parallel to Y; the bound it needs survives anyway.)"""
    w = unknown("w")
    with given(w >= 0, w <= Rat(1, 2), example=[w == Rat(1, 4)]):
        return show(1 - w >= Rat(1, 2))


@theorem
def the_separation_ratio_is_linear_in_u():
    """w = q/R and R = H^2/(K u) give w = q K u / H^2.  So w depends on u only through the single
    factor u (linear), and F = O(w), Theta = O(w^2) vanish at u = 0.  This is why the tide rows,
    which are F/H and Theta/H, carry only nonnegative powers of u: no 1/u can appear from the tide."""
    q, K, u, H, w, R = (unknown(v) for v in ("q", "K", "u", "H", "w", "R"))
    with given(
        H > 0, K > 0, u != 0, w * R == q, R * K * u == H**2,
        example=[q == 1, K == 1, u == 2, H == 1, R == Rat(1, 2), w == 2],
    ):
        return show(w * H**2 == q * K * u)


# ---------------------------------------------------------------------------------------------------------
# 4.  The R^-2 structure: homogeneity of the tide, the Kepler cancellation, the clock collapse.
# ---------------------------------------------------------------------------------------------------------


@theorem
def the_tide_is_a_homogeneous_rational_function():
    """With Y = R N and q = R w, G(Y + c q) = G(R(N + c w)) = R^-2 G(N + c w) by homogeneity of
    G(x) = x/|x|^3 (degree -2).  In a plane:  (Y+cq).(Y+cq) = R^2 (N+cw).(N+cw) identically.  So
    the accelerations are R^-2 times rational functions of (N,w).  No bare R or 1/u remains."""
    R, c, p1, p2 = (unknown(n) for n in ("R", "c", "p1", "p2"))
    with given(R > 0, example=[R == 2, c == 1, p1 == 1, p2 == 1]):
        lhs = (R + c * p1) ** 2 + (c * p2) ** 2
        rhs = R**2 * ((1 + c * (p1 / R)) ** 2 + (c * (p2 / R)) ** 2)
        return show(lhs == rhs)


@theorem
def the_kepler_part_of_the_eccentricity_rate_cancels():
    """The Kepler acceleration is -q/|q|^3 and the angular momentum s = q x vel is conserved, so
    along a Kepler arc d/dt[(vel x s) - q/r] = 0 (inner eccentricity vector).  The identity
    is q x (q x vel) = q(q.vel) - (q.q)vel (BAC-CAB, components checked in a plane).  This is why the Kepler
    part of dot b and of the outer dot A vanishes, leaving the apse rates pure-tide: R^-2 times a
    bounded factor.  No 1/u."""
    x, y, u, v = (unknown(n) for n in ("x", "y", "u", "v"))
    left1, left2 = y * (x * v - y * u), -x * (x * v - y * u)
    right1 = x * (x * u + y * v) - (x * x + y * y) * u
    right2 = y * (x * u + y * v) - (x * x + y * y) * v
    return show(left1 == right1) and show(left2 == right2)


@theorem
def the_inner_and_outer_spin_rates_cancel():
    """s' = gamma q x P and h' = -K nu q x P, so L = s + rho h is conserved for every tide P:
    s' + rho h' = gamma q x P - rho K nu q x P = (gamma - rho K nu) q x P = 0, by rho K nu = gamma
    (rho = gamma/(K nu)).  So L is an exact integral of the reduced field, and the section L = L0
    is invariant."""
    gamma, rho, K, nu, qP, hprime, sprime = (
        unknown(n) for n in ("gamma", "rho", "K", "nu", "qP", "hprime", "sprime")
    )
    with given(
        rho * K * nu == gamma, sprime == gamma * qP, hprime == -K * nu * qP,
        example=[gamma == 1, rho == 1, K == 1, nu == 1, qP == 2, sprime == 2, hprime == -2],
    ):
        return show(sprime + rho * hprime == 0)


@theorem
def the_outer_eccentricity_rate_carries_R_to_the_minus_two():
    """A = (V x h)/K - N.  V' = Y'' = -K R^-2 (N + Theta),
    h' = -K nu R^-2 q x F, N' = R^-2 (h x N).  So
    A' = -R^-2 [(N + Theta) x h + nu V x (q x F) + h x N], every term R^-2 times a bounded factor."""
    R2, K, Bh, nuVqF, hxN, Aap = (unknown(n) for n in ("R2", "K", "Bh", "nuVqF", "hxN", "Aap"))
    with given(
        R2 > 0, K > 0, Aap * R2 * K == -(Bh + nuVqF + hxN),
        example=[R2 == 1, K == 1, Bh == 1, nuVqF == 0, hxN == 0, Aap == -1],
    ):
        return show(Aap == -(Bh + nuVqF + hxN) / (R2 * K))


@theorem
def clock_times_inverse_square_is_inverse_H():
    """clock = R^2/H.  In every tide term the physical field carries R^-2, and clock * R^-2 = 1/H.
    This is the cancellation that removes the 1/u^2 of the clock, leaving 1/H, which is holomorphic
    (|H| >= sqrt(K)/(4p))."""
    R2, invR2, H, clock = (unknown(v) for v in ("R2", "invR2", "H", "clock"))
    with given(
        H > 0, R2 > 0, R2 * invR2 == 1, clock * H == R2,
        example=[R2 == 4, invR2 == Rat(1, 4), H == 1, clock == 4],
    ):
        return show(clock * invR2 * H == 1)


@theorem
def the_binding_row_is_a_tide_over_H():
    """dot B = -(K/rho) R^-2 (V . Theta) (the Kepler terms of rho B' cancel; lambda-tube 4.2), and
    X_t = -(rho/p^2) clock dot B.  With clock R^-2 = 1/H this is X_t = (K/p^2) (V . Theta)/H:
    a finite sum of (1/H) times a bounded factor times Theta(N,w).  No 1/u."""
    R2dB, K, rho, V, Th, H, p, Xt = (unknown(v) for v in ("R2dB", "K", "rho", "V", "Th", "H", "p", "Xt"))
    with given(
        R2dB * rho == -K * V * Th,
        Xt * p**2 * H == -rho * R2dB,
        p > 0, H > 0, rho > 0,
        example=[K == 1, rho == 1, V == 1, Th == -1, H == 1, p == 1, R2dB == 1, Xt == -1],
    ):
        return show(Xt * p**2 * H == K * V * Th)


@theorem
def the_semimajor_row_is_a_tide_over_H():
    """dot eps = gamma vel . R^-2 F, dot a = 2 a^2 dot eps, X_a = clock dot a.  With clock R^-2 = 1/H
    this is X_a = 2 a^2 gamma (vel . F)/H: (1/H) times a bounded factor times F(N,w).  No 1/u."""
    clock, invR2, H, a, gamma, vc, Xa = (unknown(v) for v in ("clock", "invR2", "H", "a", "gamma", "vc", "Xa"))
    with given(
        H > 0, clock * invR2 * H == 1, Xa == 2 * a**2 * gamma * vc * clock * invR2,
        example=[clock == 4, invR2 == Rat(1, 4), H == 1, a == 1, gamma == 1, vc == 1, Xa == 2],
    ):
        return show(Xa * H == 2 * a**2 * gamma * vc)


@theorem
def the_theta_row_is_one_plus_a_tide():
    """X_theta = 1 - clock g.(df/dt).  dtheta/dchi = 1 - Omega, Omega = (R^2/H) g.(df/dt), and
    df/dt is a frame combination of k' ~ s'/|s| and m' ~ h'/H with s' = gamma q x R^-2 F.  So
    clock (q R^-2 F) = q F/H, and q is the *inner* separation, |q| <= 2 (bounded, NOT the large
    outer radius R).  Hence the theta row's tide is q times a bounded frame factor times F/H, and
    carries no 1/u.  The Kepler part H/R^2 = R^-2 H is R^-2 times the holomorphic H."""
    clock, invR2, H, q, F = (unknown(v) for v in ("clock", "invR2", "H", "q", "F"))
    with given(
        H > 0, clock * invR2 * H == 1,
        example=[clock == 4, invR2 == Rat(1, 4), H == 1, q == 1, F == 1],
    ):
        return show(clock * (q * invR2 * F) * H == q * F)


# ---------------------------------------------------------------------------------------------------------
# 5.  f, and the two ingredients of its bound.
# ---------------------------------------------------------------------------------------------------------


@theorem
def u_is_at_most_twenty_one_tenths():
    """|u| = |1 + e cos(theta - phi)| <= 1 + |e| cosh(2 sigma0).  With |e| <= 17/16 (e^2 <= 33/32
    <= (17/16)^2, the_outer_eccentricity_lies_in_a_fixed_sector), sigma0 <= 1/100 and
    cosh(0.02) <= 1 + 0.02^2 <= 10001/10000 (the series of cosh, hand), this is at most
    1 + (17/16)(10001/10000) = 330017/160000 <= 21/10."""
    return 1 + Rat(17, 16) * Rat(10001, 10000) <= Rat(21, 10)


@theorem
def f_is_at_most_600_sqrt_K_p_cubed():
    """|f| = K^2 u^2/(H^3 n(a)) <= K^2 (21/10)^2 (4p/sqrt K)^3 * 2, using |u| <= 21/10,
    |H| >= sqrt(K)/(4p) and n(a) >= 1/2.  The coefficient is (21/10)^2 * 64 * 2 = 564.48 <= 600.
    Only u, H, a enter f; each is an explicit holomorphic function of the ambient chart, so f is
    holomorphic with no use of the chart rates."""
    return Rat(21, 10) ** 2 * 64 * 2 <= 600


@theorem
def f_is_free_of_lambda():
    """f = K^2 u^2/(H^3 n(a)) with n(a) = a^(-3/2), so f = K^2 u^2 a^(3/2)/H^3.
    Its logarithmic derivative in lambda is 2 u_lambda/u - 3 H_lambda/H + (3/2) a_lambda/a.
    u = 1 + e cos(theta - phi), H a function of v, and a an ambient coordinate: none of them
    depends on the inner mean longitude lambda, so u_lambda = H_lambda = a_lambda = 0 and the
    derivative vanishes.  The theta-phi dependence of u is not a lambda-dependence."""
    u, H, a, ul, Hl, al = (unknown(v) for v in ("u", "H", "a", "u_l", "H_l", "a_l"))
    with given(
        u != 0, H != 0, a != 0, ul == 0, Hl == 0, al == 0,
        example=[u == 1, H == 1, a == 1, ul == 0, Hl == 0, al == 0],
    ):
        return show(2 * ul - 3 * Hl + Rat(3, 2) * al == 0)


# ---------------------------------------------------------------------------------------------------------
# 6.  Ghat: the 1/f = n R^2/H identity, and the bound.
# ---------------------------------------------------------------------------------------------------------


@theorem
def ghat_is_below_two():
    """|X_x| <= 1 + C p^3 <= 11/10 (theta row 1 + O(p^3), other rows O(p^3)); |delta_l/n| <= C p^6 <= 1/10.
    Then |Ghat| = |X_x| / |1 + delta_l/n| <= (11/10)/(9/10) = 11/9 < 2."""
    return Rat(11, 9) < 2 and Rat(11, 10) / Rat(9, 10) == Rat(11, 9)


@theorem
def the_module_cancels_the_inverse_of_u():
    """R = H^2/(K u) means R K u = H^2.  Then R^2/H = H^3/(K^2 u^2).  The lambda row is
    clock (n(a) + delta_l); dividing by it gives f/(1 + delta_l/n), with f = K^2 u^2/(H^3 n(a)).
    The 1/u^2 of clock sits only in the lambda row and cancels against the u^2 in f; the slow rows of
    Ghat are X_x/(1 + delta_l/n) and contain no 1/u.  This is the identity 1/f = n(a) R^2/H."""
    H, K, u, R, f, n = (unknown(v) for v in ("H", "K", "u", "R", "f", "n"))
    with given(
        u != 0, H > 0, K > 0, n > 0, R * K * u == H**2, f * H**3 * n == K**2 * u**2,
        example=[H == 1, K == 1, u == 2, R == Rat(1, 2), n == 1, f == 4],
    ):
        return show(R**2 / H == H**3 / (K**2 * u**2)) and show(f * (n * R**2 / H) == 1)


@theorem
def no_fractional_power_of_u_appears():
    """The parallel leaf's EXT worry is that u winds about zero on the full polydisc.  For f and
    Ghat there is no obstruction: f = K^2 u^2/(H^3 n) is a polynomial in u of degree two, and every
    slow row is (1/H) times a bounded holomorphic factor (sections 4 to 6 of the .md) whose
    u-dependence is polynomial (through w = q K u/H^2).  So no fractional power and no bare R is
    ever taken, and the same explicit expression is single valued on the whole tube."""
    H, K, u, q, w = (unknown(v) for v in ("H", "K", "u", "q", "w"))
    with given(
        H > 0, K > 0, u != 0, w * H**2 == q * K * u,
        example=[H == 1, K == 1, u == 2, q == 1, w == 2],
    ):
        return show(w == q * K * u / H**2) and show((q * K * u / H**2) ** 2 * H**4 == q**2 * K**2 * u**2)


# ---------------------------------------------------------------------------------------------------------
# 7.  The tube necessarily contains the u = 0 locus (why the full polydisc is the right target, and why
#     the cancellation of every 1/u is used).
# ---------------------------------------------------------------------------------------------------------


@theorem
def the_tube_necessarily_contains_the_u_zero_locus():
    """u = 1 + e cos(theta - phi) vanishes at the complex angles theta - phi = pi +- i arccosh(1/e).
    Here e < 1 (bound outer orbit) and 1 - e <= 1 - e^2 = 2 t H^2 p^2/(rho K^2) <= 64 d/(rho K) on
    the tube (t <= 8d, H^2 p^2 <= 4K).  For e >= 1/2 the distance is arccosh(1/e) <= 2 sqrt(1-e)
    (hand: cosh(2 sqrt(delta)) >= 1 + 2 delta >= 1/(1 - delta)).  So arccosh(1/e)^2 <= 4 (1-e)
    <= 256 d/(rho K) <= sigma0^2 whenever d <= sigma0^2 rho K/256.  The scale d* = sigma0^2 rho K/256
    is positive and d0 > 0, so every d <= min(d0, d*) is both in the band's d-range and puts the
    u = 0 locus inside the polydisc (when d* >= d0, every d in (0, d0] does).  Hence the polydisc
    of radius sigma0 CONTAINS points with u = 0 for small d.  (The old parenthetical 'sigma0^2 rho K/256
    < d0' was not needed and is false when rho K is large.)  f and Ghat are holomorphic there
    because neither takes 1/u or a fractional power of u (sections 5, 6); so shrinking sigma0 cannot
    remove the u = 0 locus, and the full-polydisc claim is the honest one."""
    de, d, s0, rho, K = (unknown(n) for n in ("delta", "d", "sigma0", "rho", "K"))
    with given(
        rho > 0, K > 0, s0 > 0, de >= 0,
        de * rho * K <= 64 * d, 256 * d <= s0**2 * rho * K,
        example=[de == 0, d == 1, s0 == 100, rho == 1, K == 1],
    ):
        return show(4 * de <= s0**2)





@theorem
def the_one_osculating_primitive():
    """The osculating-element chart of notes 95/183/184, used as the definition of the tube
    coordinates.  OSC-CHART.  After this repair round the sorry carries ONLY the identification:
    that the explicit state built in sections 4-6 (from the equinoctial formula (1.2), the velocity
    (1.3), the outer ellipse (3.1) and the frame (3.2) of the .md) is the physical reduced
    three-body flow in the coordinates (lambda, theta, t, a, kappa, eta, c, phi, v) of notes 95
    section 1 / 183 section 1 / 184 section 3, i.e. that x is a chart of the reduced section and the
    ambient field of .md section 3 restricts to the physical field on the slice {g = g0}.
    Everything else is OUTSIDE this sorry and proved in this program or in the .md: the reduced
    equations of motion (.md section 3), the explicit state formulas (sections 4-6 here), the
    conic identities (sections 2 and 5 here, derived from the definitions), the denominator bounds
    (section 3 here), the R^-2 rate structure (.md section 7), and the bounds on f and Ghat
    (sections 5-6 here).  READ from the three notes; not re-derived from scratch."""
    return sorry(
        "OSC-CHART: the identification of the explicit state and chart of sections 4-6 with the "
        "physical reduced three-body flow in the coordinates (lambda, theta, t, a, kappa, eta, c, phi, v) "
        "of notes 95 section 1 / 183 section 1 / 184 section 3, i.e. x is a chart of the reduced "
        "section and the ambient field of section 3 restricts to the physical field on {g = g0}. "
        "The formulas, the equations of motion, the denominator bounds and the rate structure are "
        "proved elsewhere in this program and its .md, not assumed here. READ from the three notes."
    )


# Prints:
#
#     CH-lambda on a d-free full polydisc in the ambient osculating chart: e^2 in [31/32, 33/32] on
#     Re t <= 8d + sigma0; u = 1 + A.N and R^-1 = K u/H^2 are exact, V reproduces A, so every reduced
#     rate is R^-2 times a holomorphic factor and clock R^-2 = 1/H; f is lambda-free with
#     |f| <= 600 sqrt(K) p^3, |Ghat| <= 11/9 < 2, all widths mass-only, for every d in (0, d0]
#     and every p in (0, p0]
#
@main
def summary():
    print(
        "CH-lambda on a d-free full polydisc in the ambient osculating chart: e^2 in [31/32, 33/32] on "
        "Re t <= 8d + sigma0; u = 1 + A.N and R^-1 = K u/H^2 are exact, V reproduces A, so every reduced "
        "rate is R^-2 times a holomorphic factor and clock R^-2 = 1/H; f is lambda-free with "
        "|f| <= 600 sqrt(K) p^3, |Ghat| <= 11/9 < 2, all widths mass-only, for every d in (0, d0] "
        "and every p in (0, p0]"
    )
