"""Scalar checks for lemma h41-section-chart-uniform (see h41-section-chart-uniform.md).

Joins by reading or by hand, not checked here:
  J1  Definitions of notes 95 section 1 and 183 section 2 (units, k, m, c, l, f, g, C, chi) as written.
  J2  Kepler facts, standard: the exact identities 1/R = K(1+A.N)/H^2 and B = K^2(|A|^2-1)/(2H^2)
      of note 95 section 2, the area law and the mean of (1+e cos)^-2.
  J3  Hand calculus of section 3 of the md: Newton's equations in Jacobi form, the mean value
      inequality for G(x) = x/|x|^3, the identity rho dB/dt = V.dPsi/dY, and the continuity
      (bootstrap) argument over one arc.  Only their algebra is checked below.
  J4  Hand proof of the differentiated comparison lemma (md section 6), standard.
Named sorries (unshown, listed by --sorries): S4a and S6c.
This file checks only algebra; it proves no dynamics.  No float run.
"""

from chemlean import *


@theorem
def dC_dH_is_negative_and_at_least_half_rho():
    """C = (Lsq-1)/(2 rho H) - rho H / 2.  dC/dH = -(Lsq-1)/(2 rho H^2) - rho/2.
    With Lsq >= 1 each term is <= 0 and the second is -rho/2, so dC/dH <= -rho/2 < 0."""
    Lsq, rho, H, A = (unknown(n) for n in ("Lsq", "rho", "H", "A"))
    with given(rho > 0, H > 0, Lsq >= 1, A == Lsq - 1):
        first = A / (2 * rho * H * H)
        return show(first >= 0) and show(-first - rho / 2 <= -rho / 2) and show(-first - rho / 2 < 0)


@theorem
def H_is_the_inverse_of_C_in_closed_form():
    """If S^2 = C^2 + A, S >= 0, A = Lsq - 1 >= 0 and H = (S - C)/rho then rho H^2 + 2 C H = A/rho."""
    C, S, A, rho = (unknown(n) for n in ("C", "S", "A", "rho"))
    with given(rho > 0, A >= 0, S >= 0, S * S == C * C + A):
        H = (S - C) / rho
        return show(rho * H * H + 2 * C * H == A / rho) and show(H >= 0)


@theorem
def the_slope_of_H_in_C_is_between_minus_two_over_rho_and_zero():
    """dH/dC = (C/S - 1)/rho.  Since C^2 <= S^2 we have -S <= C <= S, so -2 <= C/S - 1 <= 0."""
    C, S, A = (unknown(n) for n in ("C", "S", "A"))
    with given(S > 0, A >= 0, S * S == C * C + A):
        return show(C * C <= S * S) and show(C <= S) and show(-S <= C)


@theorem
def the_frame_vectors_are_orthonormal_to_k():
    """k.k = m.m = 1, k.m = c.  Then (k - c m).m = 0, (m - c k).k = 0 and |k - c m|^2 = 1 - c^2.
    So f = (k - c m)/l and i = (m - c k)/l are unit vectors, f is perpendicular to m, i to k."""
    c = unknown("c")
    kk, mm, km = exact(1), exact(1), c
    return show(km - c * mm == 0) and show(km - c * kk == 0) and show(kk - 2 * c * km + c * c * mm == 1 - c * c)


@theorem
def g_lies_in_the_inner_plane():
    """g = m x f is perpendicular to k: g.k = (m x f).k = m.(f x k) and f x k is along m x k,
    so g.k = 0 requires f in span(k, m), true by definition.  Scalar part: the triple product with
    two dependent vectors vanishes: (k - c m) x k = -c (m x k), then m.(m x k) = 0."""
    c, mxk_dot_m = unknown("c"), unknown("t")
    with given(mxk_dot_m == 0):
        return show(-c * mxk_dot_m == 0)


@theorem
def the_lagrange_identity_for_the_eccentric_longitude():
    """(kappa cosF + eta sinF)^2 + (kappa sinF - eta cosF)^2 = kappa^2 + eta^2."""
    ka, et, cf, sf = (unknown(n) for n in ("ka", "et", "cf", "sf"))
    with given(cf * cf + sf * sf == 1):
        lhs = (ka * cf + et * sf) ** 2 + (ka * sf - et * cf) ** 2
        return show(lhs == ka * ka + et * et)


@theorem
def kepler_derivative_is_at_least_one_minus_e():
    """lambda = F - kappa sinF + eta cosF, dlambda/dF = 1 - (kappa cosF + eta sinF).
    With kappa^2 + eta^2 <= e^2, 0 <= e < 1: (kappa cosF + eta sinF)^2 <= e^2, so the slope is >= 1 - e."""
    ka, et, cf, sf, e, w = (unknown(n) for n in ("ka", "et", "cf", "sf", "e", "w"))
    with given(cf * cf + sf * sf == 1, ka * ka + et * et <= e * e, e >= 0, e < 1, w == ka * cf + et * sf):
        sq = w * w
        lag = (ka * sf - et * cf) ** 2
        if w > e:
            # then w^2 > e^2, against w^2 <= kappa^2 + eta^2 <= e^2
            return show(sq > e * e) and show(sq <= e * e)
        return show(sq + lag == ka * ka + et * et) and show(1 - w >= 1 - e)


@theorem
def the_band_keeps_the_outer_eccentricity_inside_zero_one():
    """e^2 = 1 - 2t/(rho K), 2d <= t <= 6d, 24 d <= rho K.  Then e^2 >= 1/2 (12 d/(rho K) <= 1/2) and 1 - e^2 >= 4d/(rho K)."""
    t, d, rK = (unknown(n) for n in ("t", "d", "rK"))
    with given(d > 0, rK > 0, t >= 2 * d, t <= 6 * d, 24 * d <= rK):
        e2 = 1 - 2 * t / rK
        return show(e2 >= exact("1/2")) and show(1 - e2 >= 4 * d / rK) and show(e2 <= 1)


@theorem
def the_return_time_in_physical_units_is_two_pi_omega_zero():
    """T = (Q^2/H) * J with J = 2 pi (1-e^2)^(-3/2) (area law, Q = H^2/K = 1/p^2, H^2 = K/p^2).
    Squared and without 2 pi: (Q^2/H)^2 (1-e^2)^(-3) = p^-6 Omega0^2 with Omega0^2 = K^2 rho^3/(8 t^3),
    when 1-e^2 = 2t/(rho K).  This is the formula of note 184 section 3, rederived."""
    p, K, Q, H = (unknown(n) for n in ("p", "K", "Q", "H"))
    with given(p > 0, K > 0, H > 0, K == H * H * p * p, Q * p * p == 1):
        # (Q^2/H)^2 (rho K / 2t)^3 p^6 = K^2 rho^3 / (8 t^3)  is  Q^4 K p^6 = H^2 after clearing
        return show(Q**4 * K * p**6 == H * H)


@theorem
def the_physical_return_time_is_not_bounded_uniformly_in_d():
    """Omega0^2 * 8 t^3 = K^2 rho^3.  On t <= 6 d, t^3 <= 216 d^3, so Omega0^2 * 1728 d^3 >= K^2 rho^3:
    p^3 T / (2 pi) = Omega0 >= sqrt(K^2 rho^3/1728) d^(-3/2) -> infinity as d -> 0.
    So no constant independent of d bounds the C^0 norm of p^3 T on the band."""
    O, K, rho, t, d = (unknown(n) for n in ("O", "K", "rho", "t", "d"))
    with given(d > 0, t > 0, t <= 6 * d, K > 0, rho > 0, O > 0, O * O * 8 * t**3 == K * K * rho**3, example=[d == 1, t == 1, K == 1, rho == 2, O == 1]):
        return show(t**3 <= 216 * d**3) and show(O * O * 1728 * d**3 >= K * K * rho**3)


@theorem
def the_t_derivative_grows_one_power_of_one_over_d_faster():
    """Omega0 = c t^(-3/2) gives dOmega0/dt = -(3/2) Omega0 / t, and t <= 6 d gives
    |dOmega0/dt| >= Omega0 / (4 d).  So the k-th t-derivative is of size d^(-3/2-k)."""
    O, t, d = (unknown(n) for n in ("O", "t", "d"))
    with given(d > 0, t > 0, t <= 6 * d, O > 0):
        return show(3 * O / (2 * t) >= O / (4 * d))


@theorem
def the_chi_clock_return_is_two_pi_up_to_the_frame_rate():
    """theta' = 1 - Omega in the chi clock with |Omega| <= w0 < 1 and theta(0) = 0.  The first chi
    with theta = P (P = 2 pi) is chi1, and P = integral of theta', so chi1 (1 - w0) <= P <= chi1 (1 + w0).
    Then chi1 lies in [P/(1 + w0), P/(1 - w0)].  Scalar form."""
    P, X, w0 = unknown("P"), unknown("chi1"), unknown("w0")
    with given(P > 0, X > 0, w0 >= 0, w0 < 1, X * (1 - w0) <= P, P <= X * (1 + w0)):
        return show(X <= P / (1 - w0)) and show(X >= P / (1 + w0))


x_, y_, w_, P_ = (unknown(n) for n in ("x", "y", "w", "P"))


@theorem
def the_section_angle_obeys_the_exact_rate_law():
    """N = x f + y g with x^2 + y^2 = 1 (N is in the outer plane, f, g, m orthonormal).
    dN/dt = w m x N with w = H/R^2 (exact, as dN/dt = (h x N)/R^2).  With P = g.df/dt,
    f.dg/dt = -P, f.df/dt = g.dg/dt = 0, m x f = g and m x g = -f:
      dx/dt = N'.f + N.f' = -w y + y P,    dy/dt = N'.g + N.g' = w x - x P.
    Hence dtheta/dt = x y' - y x' = w - P exactly, and dtheta/dchi = 1 - Omega, Omega = P/w."""
    with given(x_ * x_ + y_ * y_ == 1):
        xd = -w_ * y_ + y_ * P_
        yd = w_ * x_ - x_ * P_
        return show(x_ * yd - y_ * xd == w_ - P_)


@theorem
def the_tidal_gradient_has_operator_norm_at_most_two():
    """DG(x) v = (v - 3 (e.v) e)/|x|^3 for G(x) = x/|x|^3, e = x/|x|.  With n = |v|^2, a = e.v:
    |v - 3 a e|^2 = n - 6 a^2 + 9 a^2 = n + 3 a^2 <= 4 n by Cauchy-Schwarz a^2 <= n.
    So |DG(x)| <= 2/|x|^3."""
    n, a = unknown("n"), unknown("a")
    with given(n >= 0, a * a <= n):
        return show(n - 6 * a * a + 9 * a * a == n + 3 * a * a) and show(n + 3 * a * a <= 4 * n)


@theorem
def the_separation_cubed_is_at_least_an_eighth():
    """If R >= 2 r >= 0 then R - r >= R/2, so (R - r)^3 >= R^3/8 (and (R - r)^4 >= R^4/16)."""
    R, r, u = unknown("R"), unknown("r"), unknown("u")
    with given(r >= 0, R >= 2 * r, u == R - r):
        return show(u >= R / 2) and show(u**3 >= R**3 / 8) and show(u**4 >= R**4 / 16)


@theorem
def the_frame_rate_is_at_most_six_times_the_direction_rates():
    """f = (k - c m)/l.  f' = (k' - c' m - c m')/l + (k - c m) c c'/l^3 and |k - c m| = l, so
    |f'| <= (|k'| + |c'| + |c| |m'|)/l + |c| |c'|/l^2, and |c'| <= |k'| + |m'|.
    With K1 = |k'|, M1 = |m'|, cc = |c| <= 1/2 and il = 1/l <= 2: |f'| <= 6 (|k'| + |m'|)."""
    K1, M1, c1, cc, il = (unknown(n) for n in ("K1", "M1", "c1", "cc", "il"))
    with given(K1 >= 0, M1 >= 0, c1 >= 0, c1 <= K1 + M1, cc >= 0, cc <= exact("1/2"), il > 0, il <= 2):
        return show((K1 + c1 + cc * M1) * il + cc * c1 * il * il <= 6 * (K1 + M1))


@theorem
def the_inverse_lengths_are_of_order_p():
    """iR = 1/R, iH = 1/H, kap = 1/sqrt(K).  From 1/R = K(1 + A.N)/H^2 <= K(1+|A|)/H^2, |A| <= 1 and
    H >= sqrt(K)/(2p):  1/R <= 8 p^2 and 1/(R H) <= 16 p^3 / sqrt(K).  No d appears."""
    iR, iH, K, A, p, kap = (unknown(n) for n in ("iR", "iH", "K", "A", "p", "kap"))
    with given(
        K > 0, kap > 0, kap * kap * K == 1, p > 0, A >= 0, A <= 1, iH > 0, iR > 0,
        iR <= K * (1 + A) * iH * iH, iH <= 2 * p * kap,
        example=[K == 1, kap == 1, p == 1, A == 0, iH == 1, iR == 1],
    ):
        return show(iR <= 8 * p * p) and show(iR * iH <= 16 * p**3 * kap)


xx, yy, zz, ww = (unknown(n) for n in ("x", "y", "z", "w"))
x1, y1, x2, y2 = (unknown(n) for n in ("x1", "y1", "x2", "y2"))


@theorem
def raise_a_factor():
    """If w <= x z, x <= y and z >= 0, then w <= y z."""
    with given(xx <= yy, zz >= 0, ww <= xx * zz):
        return show(ww <= yy * zz)


@theorem
def product_of_bounds():
    """0 <= x1 <= y1 and 0 <= x2 <= y2 give x1 x2 <= y1 y2."""
    with given(x1 >= 0, x2 >= 0, x1 <= y1, x2 <= y2):
        return show(x1 * x2 <= y1 * y2)


Om, iR, iH, iS, sd, hd, r, ga, Kn, p, kap = (
    unknown(n) for n in ("Om", "iR", "iH", "iS", "sd", "hd", "r", "ga", "Kn", "p", "kap")
)


@theorem
def the_frame_angle_rate_is_of_order_p_cubed_uniformly_in_d():
    """Omega = (R^2/H) g.f' and |f'| <= 6(|s'|/|s| + |h'|/H)  (k' <= s'/|s|, m' <= h'/H).
    Force bounds (md section 3): |s'| <= 16 gamma r^2/R^3 and |h'| <= 16 K nu r^2/R^3.
    With r <= 3/2, |s| >= 1/2, p <= 1, 1/H <= 2 p kap and 1/(R H) <= 16 p^3 kap:
        |Omega| <= 6912 (gamma + K nu kap) kap p^3.
    The constant depends only on the masses.  d does not enter."""
    with given(
        iR > 0, iH > 0, iS > 0, iS <= 2, sd >= 0, hd >= 0, r > 0, r <= exact("3/2"), ga > 0, Kn > 0,
        p > 0, p <= 1, kap > 0,
        Om * iR * iR <= 6 * (sd * iS + hd * iH) * iH,
        sd <= 16 * ga * r * r * iR**3,
        hd <= 16 * Kn * r * r * iR**3,
        iH <= 2 * p * kap,
        iR * iH <= 16 * p**3 * kap,
        example=[iR == 1, iH == 1, iS == 1, sd == 0, hd == 0, r == 1, ga == 1, Kn == 1, p == 1, kap == 1, Om == 0],
    ):
        S = ga * iS + Kn * iH
        s0 = show(Om <= 96 * r * r * S * iR * iH)
        s1 = show(S <= 2 * ga + 2 * Kn * kap)
        s2 = show(Om <= 216 * S * iR * iH)
        first = raise_a_factor.where([(xx, iR * iH), (yy, 16 * p**3 * kap), (zz, 216 * S), (ww, Om)])
        second = raise_a_factor.where(
            [(xx, S), (yy, 2 * ga + 2 * Kn * kap), (zz, 3456 * p**3 * kap), (ww, Om)]
        )
        s3 = show(Om <= 6912 * (ga + Kn * kap) * p**3 * kap, using=[first, second])
        return s0 and s1 and s2 and s3


V, K, sK, X1, P, D = (unknown(n) for n in ("V", "K", "sK", "X1", "P", "D"))


@theorem
def the_outer_speed_is_of_order_p():
    """With B <= 0, |V|^2 = 2B + 2K/R <= 2K/R <= 16 K p^2, so |V| <= 4 sqrt(K) p."""
    with given(
        K > 0, sK > 0, sK * sK == K, p > 0, V >= 0, iR > 0, V * V <= 2 * K * iR, iR <= 8 * p * p,
        example=[K == 1, sK == 1, p == 1, V == 1, iR == 1],
    ):
        return show(V <= 4 * sK * p, using=[V - 4 * sK * p])


@theorem
def the_outer_binding_moves_by_order_p_six_in_one_revolution():
    """rho dB/dt = V.dPsi/dY exactly, |dPsi/dY| <= 192 gamma r^2/R^4, dt = (R^2/H) dchi.
    So rho |B(chi) - B(0)| <= D with D <= chi1 sup(|V| (1/H) 192 gamma r^2 / R^2), chi1 <= 2P, P = 2 pi.
    Then D <= 2 P * 221184 gamma p^6.  No d appears."""
    with given(
        K > 0, sK > 0, sK * sK == K, kap * sK == 1, p > 0, V >= 0, iR > 0, iH > 0, ga > 0,
        r > 0, r <= exact("3/2"), V <= 4 * sK * p, iR <= 8 * p * p, iH <= 2 * p * kap,
        X1 > 0, P > 0, X1 <= 2 * P,
        D <= X1 * (V * iH) * 192 * ga * (r * r) * (iR * iR),
        example=[K == 1, sK == 1, kap == 1, p == 1, V == 1, iR == 1, iH == 1, ga == 1, r == 1, X1 == 1, P == 1, D == 0],
    ):
        pb = product_of_bounds
        u1 = pb.where([(x1, V), (y1, 4 * sK * p), (x2, iH), (y2, 2 * p * kap)])
        u2 = pb.where([(x1, iR), (y1, 8 * p * p), (x2, iR), (y2, 8 * p * p)])
        u3 = pb.where([(x1, r), (y1, exact("3/2")), (x2, r), (y2, exact("3/2"))])
        u4 = pb.where([(x1, X1), (y1, 2 * P), (x2, V * iH), (y2, 8 * p * p)])
        u5 = pb.where([(x1, X1 * (V * iH)), (y1, 16 * P * p * p), (x2, r * r), (y2, exact("9/4"))])
        u6 = pb.where([(x1, X1 * (V * iH) * (r * r)), (y1, 36 * P * p * p), (x2, iR * iR), (y2, 64 * p**4)])
        return show(D <= 221184 * 2 * P * ga * p**6, using=[u1, u2, u3, u4, u5, u6])


@theorem
def the_outer_orbit_stays_closed_over_the_arc():
    """-rho B0 >= d p^2 at the section and rho |B - B0| <= Cb p^6 on the arc.  If 2 Cb p^4 <= d then
    -rho B >= d p^2 / 2 > 0 on the whole arc, so |A| < 1 and R <= K/(-B) <= 2 rho K/(d p^2).
    This is the only place where p0 depends on d: p0^4 = d/(2 Cb)."""
    rho, B0, B, Cb, d = (unknown(n) for n in ("rho", "B0", "B", "Cb", "d"))
    with given(
        rho > 0, p > 0, d > 0, Cb > 0, -rho * B0 >= d * p * p, rho * (B - B0) <= Cb * p**6, 2 * Cb * p**4 <= d,
        example=[rho == 1, p == 1, d == 4, Cb == 1, B0 == -4, B == -4],
    ):
        return show(-rho * B >= d * p * p / 2) and show(B < 0)


@theorem
def a_rate_of_order_R_to_minus_three_moves_by_order_p_cubed():
    """If |dX/dt| <= M/R^3 then over the arc |X(chi) - X(0)| <= M integral of dchi/(R H)
    <= M chi1 16 p^3 kap <= 32 P M kap p^3.  This covers s, h direction (k, m, c), the inner energy
    and the inner eccentricity vector (md section 3, with M depending only on the masses)."""
    M, Dx, w = unknown("M"), unknown("Dx"), unknown("w")
    with given(M > 0, P > 0, X1 > 0, X1 <= 2 * P, w >= 0, w <= 16 * p**3 * kap, kap > 0, p > 0, Dx <= M * X1 * w):
        u = product_of_bounds.where([(x1, X1), (y1, 2 * P), (x2, w), (y2, 16 * p**3 * kap)])
        return show(Dx <= 32 * P * M * kap * p**3, using=[u])


@theorem
def joins_of_the_remaining_steps():
    """The steps that are not shown, named so --sorries lists them."""
    return sorry(
        "S4a: the normal form of note 183 (or the exterior chart of note 185 section 3) has, in the chi clock on the whole return arc, a remainder vector field of C^9 size at most C_n d^-B_n p^n in (lambda, t, z), with the change of coordinates C^9-close to the identity, for every order n"
    ) and sorry(
        "S6c: the C^9 constants of S4a are the same for every (E, L) with |E+1/2| <= d p^2, because the canonical change is built on phase space before E and L are fixed"
    )
