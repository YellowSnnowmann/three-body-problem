"""Checks for r2-g3-first-return-smooth-injective (serves h42 J5 and h5 Z4).

Round 2, second pass. The section is the circle-valued outer angle theta = 0 (mod 2 pi) of
note 183 section 2. The missing idea: theta increases along the whole circuit, because its
rate is the exact kinematic sum (outer angular rate) - (frame turning rate) + (remainder),
and the first term dominates. So the lift of theta is strictly increasing, the first return
is the time at which the lift reaches 2 pi, and the backward return is the same time.

Joins made by reading, not checked by any program (the markdown lists them as R1 to R7):
  - R1: phi^t is the smooth flow of the averaged Hamiltonian (1) of note 183; L is conserved;
        the flow commutes with simultaneous rotation, and theta, H, L are rotation invariant.
  - R2: h = Y x V, A = V x h/K - N, N = Y/R (note 95 section 1, read).
  - R3: in the chart of (1), Y' = V + e_Y with |e_Y| R / H <= 1/4 on the band (the note gives O(p^10))
        (quoted from note 183 section 1: the p^12 D and O(p^n) terms; the only V terms).
  - R4: |dk/dchi| <= C1 p^3 and |dm/dchi| <= C2 p^5 on the band
        (quoted from note 183 section 2: the leading spin rate and dm/dchi = O(p^5)).
  - R5: on the band B: |c| <= 1/2, |s| >= 1/2, |A| <= A1 < 1, H > 0, R > 0.
  - R6: one circuit from B' (B shrunk by a fixed margin) stays in B
        (quoted from note 184 section 3 and h42 J6, J7: slow variables move O(p^3) per circuit).
  - R7: the slice theta_g of h42 J4: theta_g(R_b y) = theta_g(y) + b on D, and B lies in D.
Textbook, named sorry below: the implicit function theorem; the lift of a circle path.
"""

from chemlean import *


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


Y = tuple(unknown(n) for n in ("Y1", "Y2", "Y3"))
V = tuple(unknown(n) for n in ("V1", "V2", "V3"))


# ---------------------------------------------------------------------------
# Section 1. Why a real sigma fails (kept from the first pass).
# ---------------------------------------------------------------------------


@theorem
def a_positive_rate_at_the_start_forbids_a_first_zero_with_positive_rate():
    """Real sigma: f(0) = 0, f'(0) > 0, no zero in (0,T). Then f > 0 on (0,T) and f'(T) <= 0.

    Scalar form of the last step in the linear model f(T - h) = -h f'(T), h > 0, f(T - h) > 0.
    """
    fp, h, val = (unknown(n) for n in ("fp", "h", "val"))
    with given(h > 0, val == -h * fp, val > 0):
        return show(fp < 0)


# ---------------------------------------------------------------------------
# Section 3. The rate of theta along the flow, exactly.
# ---------------------------------------------------------------------------


@theorem
def angle_in_a_turning_frame():
    """N = x f + y g, x = cos theta, y = sin theta, (f, g, m) orthonormal and moving.

    Write f' = a g + b m and g' = -a f + e m (orthonormality), so a = g.f'. Then
    N' = (x' - a y) f + (y' + a x) g + (b x + e y) m and m x N = x g - y f, hence
    (m x N).N' = -y (x' - a y) + x (y' + a x) = theta' + a, using x' = -y theta', y' = x theta'.
    So theta' = (m x N).N' - g.f'.
    """
    x, y, thd, a = (unknown(n) for n in ("x", "y", "thd", "a"))
    with given(x * x + y * y == 1):
        xd, yd = -y * thd, x * thd
        return show(-y * (xd - a * y) + x * (yd + a * x) == thd + a)


@theorem
def outer_angular_rate_is_h_over_r_squared():
    """(h x Y).V = |h|^2 and (h x Y).Y = 0, with h = Y x V (Lagrange's identity).

    With N = Y/R, m = h/H: (m x N).N' = (h x Y).Y'/(H R^2) - (h x Y).Y R'/(H R^3). When Y' = V
    the first term is |h|^2/(H R^2) = H/R^2 and the second is zero.
    """
    h = cross(Y, V)
    hY = cross(h, Y)
    return show(dot(hY, V) == dot(h, h)) and show(dot(hY, Y) == 0)


@theorem
def osculating_conic_radius():
    """A = V x h/K - N gives K R (1 + A.N) = |h|^2 exactly (note 95 line 112).

    K (A.Y) = (V x h).Y - K |Y|^2/R = |h|^2 - K R, using R^2 = |Y|^2.
    """
    h = cross(Y, V)
    K, R = unknown("K"), unknown("R")
    YY = dot(Y, Y)
    with given(K > 0, R > 0, R * R == YY):
        AY = dot(cross(V, h), Y) / K - YY / R
        return show(K * R + K * AY == dot(h, h))


@theorem
def turning_rate_lower_bound_from_the_conic():
    """K R W = H^2 with W = 1 + A.N >= 1 - A1 > 0 gives H^4 >= K^2 (1 - A1)^2 R^2,

    that is H/R^2 >= K^2 (1 - A1)^2 / H^3 (divide by H^3 R^2 > 0).
    """
    H, K, R, W, A1 = (unknown(n) for n in ("H", "K", "R", "W", "A1"))
    with given(H > 0, K > 0, R > 0, A1 < 1, W >= 1 - A1, K * R * W == H * H):
        return show(H**4 >= K * K * (1 - A1) ** 2 * R * R)


@theorem
def frame_turning_through_spin_and_orbit_normal():
    """f = (k - c m)/l gives g.f' = (g.k' - c g.m')/l (g.f = g.m = 0). With |c| <= 1/2, l >= 1/2:

    |g.k' - c g.m'| <= kd + md/2, so |g.f'| <= 2 kd + md. Upper side shown; the lower side is the
    same with gk, gm negated.
    """
    gk, gm, c, l, kd, md = (unknown(n) for n in ("gk", "gm", "c", "l", "kd", "md"))
    with given(gk <= kd, -kd <= gk, gm <= md, -md <= gm, c <= 1 / 2, -1 / 2 <= c, l >= 1 / 2, kd >= 0, md >= 0):
        return show(gk - c * gm <= kd + md / 2) and show(-(gk - c * gm) <= kd + md / 2)


@theorem
def rate_stays_positive():
    """theta' = w (1 - Omega) + e with w = H/R^2 > 0, |Omega| <= 1/2, |e| <= w/4 gives theta' >= w/4."""
    w, Om, e = (unknown(n) for n in ("w", "Om", "e"))
    with given(w > 0, Om <= 1 / 2, -Om <= 1 / 2, e <= w / 4, -e <= w / 4):
        return show(w * (1 - Om) + e >= w / 4) and show(w * (1 - Om) + e <= 7 * w / 4)


@theorem
def quoted_sizes_make_the_turning_small():
    """|Omega| <= 2 |dk/dchi| + |dm/dchi| <= 2 C1 p^3 + C2 p^5 <= 1/2 once C1 p^3 <= 1/8 and C2 p^5 <= 1/4."""
    p, C1, C2 = (unknown(n) for n in ("p", "C1", "C2"))
    with given(p > 0, C1 >= 0, C2 >= 0, C1 * p**3 <= 1 / 8, C2 * p**5 <= 1 / 4):
        return show(2 * C1 * p**3 + C2 * p**5 <= 1 / 2)


# ---------------------------------------------------------------------------
# Section 4. Monotone lift: first return, its time bounds, the backward return.
# ---------------------------------------------------------------------------


@theorem
def monotone_lift_has_no_earlier_crossing():
    """Lift Theta(0) = 0, Theta(T) = 2 pi, Theta' >= k > 0. For 0 < r < T: 0 < Theta(r) < 2 pi.

    Mean value form: Theta(r) >= k r and Theta(T) - Theta(r) >= k (T - r).
    """
    k, r, T, th, twopi = (unknown(n) for n in ("k", "r", "T", "th", "twopi"))
    with given(
        k > 0, r > 0, T > r, th >= k * r, twopi - th >= k * (T - r),
        example=[k == 1, r == 1, T == 3, th == 1, twopi == 3],
    ):
        return show(th > 0) and show(th < twopi)


@theorem
def return_time_bounds():
    """k_min T <= Theta(T) = 2 pi <= k_max T, so 2 pi / k_max <= T <= 2 pi / k_min."""
    kmin, kmax, T, twopi = (unknown(n) for n in ("kmin", "kmax", "T", "twopi"))
    with given(kmin > 0, kmax >= kmin, T > 0, kmin * T <= twopi, twopi <= kmax * T):
        return show(T <= twopi / kmin) and show(T >= twopi / kmax)


@theorem
def backward_lift_reaches_minus_two_pi_only_at_T():
    """z = R_{-a} phi^T x. Backward lift of z: Theta_z(-r) = Theta_x(T - r) - 2 pi (theta is rotation
    invariant). With Theta_x strictly increasing and Theta_x(0) = 0: Theta_x(u) > 0 for u > 0 and
    Theta_x(u) < 0 for u < 0 (mean value), so Theta_z(-r) = -2 pi forces u = T - r = 0.
    """
    k, u, th = (unknown(n) for n in ("k", "u", "th"))
    with given(k > 0, u > 0, th >= k * u):
        pos = show(th != 0)
    with given(k > 0, u < 0, th <= k * u):
        neg = show(th != 0)
    return pos and neg


@theorem
def inverse_rotation_bookkeeping():
    """Psi(z) = R_{-theta_g(w)} w, w = phi^{-T} z = R_{-a} x, theta_g(x) = 0, a = theta_g(phi^T x).

    theta_g(w) = theta_g(x) - a = -a, so Psi(Phi x) = R_{a} R_{-a} x = x: the angles add to 0.
    """
    a, tx = unknown("a"), unknown("tx")
    with given(tx == 0):
        thw = tx - a
        return show(-thw + (-a) == 0)


# ---------------------------------------------------------------------------
# Section 5. Size and 2 pi normalisation (leading order, R2 and note 184 s3).
# ---------------------------------------------------------------------------


@theorem
def leading_rate_is_root_k_p_cubed_w_squared():
    """Q = H^2/K, Q p^2 = 1 (leading), R = Q/W: (H/R^2)^2 = H^2 W^4/Q^4 = K W^4 p^6."""
    H, K, Q, W, p = (unknown(n) for n in ("H", "K", "Q", "W", "p"))
    with given(K > 0, Q > 0, p > 0, Q * p * p == 1, H * H == K * Q):
        return show(H * H * W**4 / Q**4 == K * W**4 * p**6)


@theorem
def one_circuit_in_inner_turns_is_omega0_over_p_cubed():
    """Kepler: T = 2 pi a_out^(3/2)/sqrt(K), p^2 a_out -> r = rho K/(2t) (note 184 s3), inner period 2 pi.

    So w = T/(2 pi) inner turns has (p^3 w)^2 = r^3/K, and Omega0^2 = K^2 (rho/(2t))^3. Equal.
    """
    rho, K, t = (unknown(n) for n in ("rho", "K", "t"))
    with given(rho > 0, K > 0, t > 0):
        r = rho * K / (2 * t)
        return show(r**3 / K == K * K * (rho / (2 * t)) ** 3)


@theorem
def first_return_is_smooth_and_a_diffeomorphism():
    """Summary: on the section over B', T is smooth, Phi is smooth into the section, Psi o Phi = id
    and Phi o Psi = id, so Phi is injective and a diffeomorphism onto its open image."""
    return (
        a_positive_rate_at_the_start_forbids_a_first_zero_with_positive_rate()
        and angle_in_a_turning_frame()
        and outer_angular_rate_is_h_over_r_squared()
        and osculating_conic_radius()
        and turning_rate_lower_bound_from_the_conic()
        and frame_turning_through_spin_and_orbit_normal()
        and rate_stays_positive()
        and quoted_sizes_make_the_turning_small()
        and monotone_lift_has_no_earlier_crossing()
        and return_time_bounds()
        and backward_lift_reaches_minus_two_pi_only_at_T()
        and inverse_rotation_bookkeeping()
        and sorry(
            "implicit function theorem (textbook): G(x,r) = Theta(x,r) - 2 pi is smooth with G_r >= kappa > 0, "
            "so its unique root T(x) is smooth; the same for the backward root"
        )
        and sorry(
            "path lifting (textbook): r -> theta(phi^r x) in R/2piZ has a unique continuous real lift Theta "
            "from 0, smooth in (x, r) as the integral of theta'"
        )
        and sorry(
            "R3, R4 quoted from note 183 s1-2: |e_Y| R/H <= 1/4, |dk/dchi| <= C1 p^3, |dm/dchi| <= C2 p^5 on B"
        )
        and sorry("R6 quoted from note 184 s3 and h42 J6/J7: one circuit from B' stays in B")
    )
