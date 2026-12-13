"""Scalar steps of h4-k9-uc-exit-trapping-or-return (see the markdown beside it).

Fifth draft, after the second repair pass.  The proof is a hand argument; this program checks only
exact algebra: the exit energy, the escape threshold, the trapping and return constants, the
middle-range arithmetic, the corrected Lemma F (class drift), the interval algebra of the
obstruction, and three new exact steps of the mechanism-uniqueness and two-threshold results.  It
checks no analysis, no dynamics, no integration and no intermediate value theorem.

Units and symbols (join J1).  G(m1+m2) = 1, K = 1 + gamma = total mass, gamma = m3/(m1+m2),
nu = m1 m2, rho = gamma/(K nu) > 0.  B = |V|^2/2 - K/R is the osculating outer binding, eps the
inner osculating energy, and Psi = (gamma/nu)(sum_i m_i/|Y - x_i| - 1/R).  The total energy per nu
is E = eps + rho B - Psi, conserved (join J2).  Only this exact identity is used below.  The outer
angular momentum is h = |Y x Y'| = |Y x V|, and P = h^2/K is the outer semi-latus rectum (J1).

Joins by reading or by hand (no program here checks them):
 (J1) Jacobi coordinates, units and symbols, as read in r2-g6b-low-spin-plunge-Uc.md sec 0, 1:
      G(m1+m2) = 1, K = 1+gamma, E = eps + rho B - Psi, h^2 = |Y x V|^2 = S T, P = S T/K = h^2/K.
      The first-plunge threshold is P0(mu, S, sense), a function of the inner floor margin mu
      and of the prograde/retrograde sense (H-ROUND3 corr. 5; r3-k9-uc-uc-p0-threshold-computation).
 (J2) E is a first integral of the exact three-body equations (Jacobi decomposition, energy
      conservation).  The program uses only the algebraic consequence rho B = E - eps + Psi.
 (J3) Certified finite integration and enclosures on [0, H] (the exact test of
      r3-k9-uc-uc-near-exact-test-and-statement and h4-k9-uc-validated-first-encounter): the
      state at a rational T1 is enclosed and CLEAR gives all pair distances > 1 on [0, H].
 (J4) |Psi| <= 8 gamma r^2/R^3 and |Y''+K F(Y)| <= Co r^2/R^4 with Co = 8 K cF, cF <= sqrt 90,
      for r <= R/2.  Hand calculus (md sec 3); a named sorry below.
 (J5) The trapping Lemma A of r3-k9-uc-uc-escape-open-set-and-refutation sec 2, read here and
      re-run in md sec 4: H1-H3 and S1-S3 at T1 give existence, NOHIT forever,
      R(t) >= R1+(3v/4)(t-T1), and lim |Y'| >= 3v/4 > 0.
 (J6) The openness Lemma B and the rational-density argument of the same leaf sec 3, 4, read: the
      set of launches reaching T1 with H2, H3 strictly is open in the slice, and a non-empty open
      subset of a rational slice contains a rational point.
 (J7) The half-period bound pi K/(2 beta)^(3/2) of a bound outer orbit, and the comparison that a
      radial motion with binding magnitude at least beta turns within it (hand, md sec 7).
 (J8) The tide-work integral W <= C rbar^2/(beta0^(3/2) R1^(9/2)) with C = 8 sqrt(2) pi cF K^(5/2);
      hand (md sec 7), a named sorry.
 (J9) The comparison of md sec 8 (Lem F): int_rev R^-3 dt <= 2 pi (1 + x)/(sqrt K P^(3/2)) with
      x = O(rbar^2/P^2), the excess of the perturbed revolution over its osculating Kepler value.
      A named sorry; the algebra it feeds is checked here.
 (J10) The first-plunge floor threshold P0(mu, S, sense) of the p0 leaf is set by the POWER-LAW
      periapsis drift delta(P) ~ P^(-2.4), not by the exponential kick, and grows without bound as
      the floor margin mu -> 0.  Float evidence there, a named sorry here; nothing in the escape
      branch is asserted without it.
Run with --sorries to list every step that is not shown.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Part 1. The exact exit energy.  E = eps + rho B - Psi solves for B, and the signed kick is the
# change of B between launch and exit.
# ---------------------------------------------------------------------------


@theorem
def energy_identity_solves_for_the_outer_binding():
    """If rho > 0 and E = eps + rho B - Psi then rho B = E - eps + Psi.  This is the exit
    computation: the true outer binding is read from the conserved E, the enclosed inner energy
    eps and the tidal potential Psi, not from the osculating B at pericentre."""
    E, eps, rho, B, Psi = (unknown(x) for x in ("E", "eps", "rho", "B", "Psi"))
    with given(
        rho > 0,
        E == eps + rho * B - Psi,
        example=[E == 0, eps == 0, rho == 1, B == 0, Psi == 0],
    ):
        return show(rho * B == E - eps + Psi)


@theorem
def signed_kick_is_minus_the_inner_change_plus_the_tide():
    """With E conserved and read at the launch (0) and the exit (1):
    rho (B1 - B0) = -(eps1 - eps0) + (Psi1 - Psi0).  The signed kick: a tightening of the inner
    pair (eps1 < eps0) raises B, and the tidal potentials are carried apart."""
    E, eps0, eps1, rho, B0, B1, Psi0, Psi1 = (
        unknown(x) for x in ("E", "eps0", "eps1", "rho", "B0", "B1", "Psi0", "Psi1")
    )
    with given(
        rho > 0,
        E == eps0 + rho * B0 - Psi0,
        E == eps1 + rho * B1 - Psi1,
        example=[E == 0, eps0 == 0, eps1 == 0, rho == 1, B0 == 0, B1 == 0, Psi0 == 0, Psi1 == 0],
    ):
        return show(rho * (B1 - B0) == -(eps1 - eps0) + (Psi1 - Psi0))


@theorem
def net_binding_rise_is_the_inner_tightening():
    """Over a full outer period the apocentre tides cancel (Psi1 = Psi0), leaving
    rho (B1 - B0) = -(eps1 - eps0): the net binding rise equals the inner tightening over rho.
    So no agent other than the inner energy exchange moves the NET binding; the direct tidal work
    over a period cancels to it (this is why the exponential kick is intrinsic)."""
    eps0, eps1, rho, B0, B1, Psi0, Psi1 = (
        unknown(x) for x in ("eps0", "eps1", "rho", "B0", "B1", "Psi0", "Psi1")
    )
    with given(
        rho > 0,
        Psi1 == Psi0,
        rho * (B1 - B0) == -(eps1 - eps0) + (Psi1 - Psi0),
        example=[eps0 == 0, eps1 == 0, rho == 1, B0 == 0, B1 == 0, Psi0 == 0, Psi1 == 0],
    ):
        return show(rho * (B1 - B0) == -(eps1 - eps0))


@theorem
def exit_binding_enclosure():
    """If E, eps and Psi lie in intervals of half-widths eE, eeps, ePsi about E0, eps0, Psi0, then
    the exit binding B = (E - eps + Psi)/rho lies in the interval of half-width (eE+eeps+ePsi)/rho
    about B0 = (E0 - eps0 + Psi0)/rho.  This is the certified exit computation used below."""
    E, E0, eE, eps, eps0, eeps, Psi, Psi0, ePsi, rho, B, B0 = (
        unknown(x)
        for x in ("E", "E0", "eE", "eps", "eps0", "eeps", "Psi", "Psi0", "ePsi", "rho", "B", "B0")
    )
    with given(
        rho > 0,
        eE >= 0,
        eeps >= 0,
        ePsi >= 0,
        E0 - eE <= E,
        E <= E0 + eE,
        eps0 - eeps <= eps,
        eps <= eps0 + eeps,
        Psi0 - ePsi <= Psi,
        Psi <= Psi0 + ePsi,
        E == eps + rho * B - Psi,
        B0 * rho == E0 - eps0 + Psi0,
        example=[
            E == 0,
            E0 == 0,
            eE == 0,
            eps == 0,
            eps0 == 0,
            eeps == 0,
            Psi == 0,
            Psi0 == 0,
            ePsi == 0,
            rho == 1,
            B == 0,
            B0 == 0,
        ],
    ):
        return all(
            [
                show(rho * B >= E0 - eps0 + Psi0 - (eE + eeps + ePsi)),
                show(rho * B <= E0 - eps0 + Psi0 + (eE + eeps + ePsi)),
            ]
        )


# ---------------------------------------------------------------------------
# Part 2. The escape branch.  At the exit, R'^2 = 2 B + 2 K/R - L^2/R^2 with L = |Y x V|.  A
# checked radial speed v > 0 with 8 K' <= v^2 R1 gives S1 of the trapping lemma, and S1 itself
# forces B1 > 0.
# ---------------------------------------------------------------------------


@theorem
def radial_speed_from_the_exit_binding():
    """If B >= Blo and L^2 <= L2hi then R'^2 = 2B + 2K/R1 - L^2/R1^2 >= vv with
    vv = 2 Blo + 2K/R1 - L2hi/R1^2.  (R1 > 0.)  This is the checked lower bound v = sqrt(vv)."""
    B, Blo, K, R1, L2, L2hi = (unknown(x) for x in ("B", "Blo", "K", "R1", "L2", "L2hi"))
    with given(
        R1 > 0,
        B >= Blo,
        L2 <= L2hi,
        example=[B == 0, Blo == 0, K == 1, R1 == 1, L2 == 0, L2hi == 0],
    ):
        return show(2 * B + 2 * K / R1 - L2 / (R1 * R1) >= 2 * Blo + 2 * K / R1 - L2hi / (R1 * R1))


@theorem
def radial_speed_check_gives_S1():
    """If vv = 2 Blo + 2K/R1 - L2hi/R1^2 and 2 Blo R1^2 + 2K R1 - L2hi >= 8 K' R1, then
    vv R1 >= 8 K'.  This is S1 of the trapping lemma with v = sqrt(vv)."""
    Blo, K, R1, L2hi, Kp = (unknown(x) for x in ("Blo", "K", "R1", "L2hi", "Kp"))
    with given(
        R1 > 0,
        2 * Blo * R1 * R1 + 2 * K * R1 - L2hi >= 8 * Kp * R1,
        example=[Blo == 4, K == 1, R1 == 1, L2hi == 0, Kp == 1],
    ):
        return show((2 * Blo + 2 * K / R1 - L2hi / (R1 * R1)) * R1 >= 8 * Kp)


@theorem
def S1_forces_the_true_binding_to_be_positive():
    """If R' >= v > 0, v^2 R1 >= 8 K' >= 8 K, and R'^2 R1^2 = 2B R1^2 + 2K R1 - L^2 with L^2 >= 0,
    then B >= 3K/R1 > 0.  So the trapping hypothesis S1 already contains "the signed kick exceeds
    the binding"."""
    v, R1, K, Kp, B, R2, L2 = (unknown(x) for x in ("v", "R1", "K", "Kp", "B", "R2", "L2"))
    with given(
        v > 0,
        R1 > 0,
        K > 0,
        R2 >= v * v,
        v * v * R1 >= 8 * Kp,
        Kp >= K,
        R2 * R1 * R1 == 2 * B * R1 * R1 + 2 * K * R1 - L2,
        L2 >= 0,
        example=[v == 1, R1 == 8, K == 1, Kp == 1, B == 3, R2 == exact("25/4"), L2 == 0],
    ):
        return show(B >= 3 * K / R1)


@theorem
def escape_threshold_in_the_binding():
    """S1 written as a lower bound on the true exit binding: R'^2 R1^2 = 2B R1^2 + 2K R1 - L^2 and
    R'^2 R1 >= 8 K' give B >= (4K' - K)/R1 + L^2/(2 R1^2) >= 3K/R1 > 0 when K' >= K."""
    B, R1, K, Kp, R2, L2 = (unknown(x) for x in ("B", "R1", "K", "Kp", "R2", "L2"))
    with given(
        R1 > 0,
        R2 * R1 * R1 == 2 * B * R1 * R1 + 2 * K * R1 - L2,
        R2 * R1 >= 8 * Kp,
        example=[B == 3, R1 == 1, K == 1, Kp == 1, R2 == 8, L2 == 0],
    ):
        return show(B >= (4 * Kp - K) / R1 + L2 / (2 * R1 * R1))


@theorem
def escape_needs_the_tail_below_the_binding():
    """If the enclosed lower bound Blo on the true exit binding exceeds the tidal tail bound
    Tt >= 0 (|B - Blo| <= Tt), then B > 0.  The escape condition is Blo > Tt, the true binding
    above the tail, not B_osculating > 0 at one instant."""
    Blo, Tt, B = (unknown(x) for x in ("Blo", "Tt", "B"))
    with given(
        Tt >= 0,
        Blo > Tt,
        B - Blo <= Tt,
        Blo - B <= Tt,
        example=[Blo == 1, Tt == exact("1/2"), B == 1],
    ):
        return show(B > 0)


# ---------------------------------------------------------------------------
# Part 3. The trapping constants S2 and S3.
# ---------------------------------------------------------------------------


@theorem
def inner_drift_is_below_the_margin():
    """If 16 m w <= d v R1^2 (all positive) then the integral of 16 m w/R^3 over R >= R1+(v/2)t,
    which is 16 m w/(v R1^2), is at most d.  This is S2 and S3."""
    m, w, d, v, R1 = (unknown(x) for x in ("m", "w", "d", "v", "R1"))
    with given(m > 0, w > 0, d > 0, v > 0, R1 > 0, 16 * m * w <= d * v * R1**2):
        return show(16 * m * w / (v * R1**2) <= d)


@theorem
def radial_speed_loss_is_at_most_a_quarter_of_v():
    """If 8 M' <= v^2 R1 then 2 M'/(v R1) <= v/4: the tide costs at most a quarter of v."""
    M, v, R1 = (unknown(x) for x in ("M", "v", "R1"))
    with given(M > 0, v > 0, R1 > 0, 8 * M <= v**2 * R1):
        return show(2 * M / (v * R1) <= v / 4)


# ---------------------------------------------------------------------------
# Part 4. The return branch.  B0 <= -3K/(4S); half-kick and drift-corrected apocentre bounds.
# ---------------------------------------------------------------------------


@theorem
def launch_binding_is_below_minus_three_quarters_K_over_S():
    """At an apocentre launch B0 = T/(2S) - K/S with 0 <= T <= K/2, so B0 <= -3K/(4S) < 0.  The
    bound T <= K/2 is part of the launch class Lambda, so it is inherited by U_c-mid."""
    T, S, K, B0 = (unknown(x) for x in ("T", "S", "K", "B0"))
    with given(
        S > 0,
        K > 0,
        T >= 0,
        T <= K / 2,
        2 * B0 * S == T - 2 * K,
        example=[T == 0, S == 1, K == 1, B0 == -1],
    ):
        return all([show(B0 <= -3 * K / (4 * S)), show(B0 < 0)])


@theorem
def half_kick_keeps_the_binding_negative():
    """If Delta <= -B0/2 and B1 = B0 + Delta then B1 <= B0/2 <= -3K/(8S): the weak bound."""
    B0, Delta, B1, S, K = (unknown(x) for x in ("B0", "Delta", "B1", "S", "K"))
    with given(
        S > 0,
        K > 0,
        B1 == B0 + Delta,
        Delta <= -B0 / 2,
        4 * B0 * S <= -3 * K,
        example=[B0 == -1, Delta == 1 / 2, B1 == -1 / 2, S == 1, K == 1],
    ):
        return show(B1 <= -3 * K / (8 * S))


@theorem
def half_kick_gives_the_sharper_negative_binding():
    """If B1 = B0 + Delta with Delta <= B0/2 and 4 B0 S <= -3K (B0 < 0), then 8 B1 S <= -9K, i.e.
    B1 <= 3B0/2 <= -9K/(8S).  This is the sharpened negative bound of sec 6."""
    B0, Delta, B1, S, K = (unknown(x) for x in ("B0", "Delta", "B1", "S", "K"))
    with given(
        S > 0,
        K > 0,
        B1 == B0 + Delta,
        Delta <= B0 / 2,
        4 * B0 * S <= -3 * K,
        example=[B0 == -1, Delta == -1, B1 == -2, S == 1, K == 1],
    ):
        return show(8 * B1 * S <= -9 * K)


@theorem
def middle_range_exit_binding_is_within_three_halves():
    """If B1 = B0 + Delta with B0/2 < Delta <= -B0 and B0 < 0, then B1 <= 0 and 2 B1 > 3 B0, i.e.
    B1 in (3B0/2, 0] = (-3|B0|/2, 0].  The middle range is within three halves of zero and its
    negative end has no uniform bound as B1 -> 0^-."""
    B0, Delta, B1 = (unknown(x) for x in ("B0", "Delta", "B1"))
    with given(
        B0 < 0,
        B1 == B0 + Delta,
        Delta > B0 / 2,
        Delta <= -B0,
        example=[B0 == -1, Delta == exact("-1/4"), B1 == exact("-5/4")],
    ):
        return all([show(B1 <= 0), show(2 * B1 > 3 * B0)])


@theorem
def drift_corrected_binding_forces_a_turn_and_bounds_the_apocentre():
    """If B1 <= -beta0, the outward-leg tide changes B by at most W with W <= beta0/2, and at the
    next apocentre 2 B R^2 + 2 K R - L2 = 0 with B <= B1 + W, L2 >= 0, then B <= -beta0/2 < 0 and
    R <= 2K/beta0.  The turn exists because B < 0 forces R' to vanish."""
    B1, beta0, W, B, R, K, L2 = (unknown(x) for x in ("B1", "beta0", "W", "B", "R", "K", "L2"))
    with given(
        beta0 > 0,
        K > 0,
        R > 0,
        B1 <= -beta0,
        W <= beta0 / 2,
        B <= B1 + W,
        L2 >= 0,
        2 * B * R * R + 2 * K * R - L2 == 0,
        example=[B1 == -1, beta0 == 1, W == exact("1/2"), B == -1, R == 1, K == 1, L2 == 0],
    ):
        return all([show(B <= -beta0 / 2), show(B < 0), show(R <= 2 * K / beta0)])


@theorem
def uniform_apocentre_bound_from_the_drift_corrected_binding():
    """With beta0 = 9K/(8S), R <= 2K/beta0 becomes R <= 16S/9 < 2S.  One-step bound, not a
    contraction (16/9 > 1)."""
    beta0, K, S, R = (unknown(x) for x in ("beta0", "K", "S", "R"))
    with given(
        beta0 > 0,
        K > 0,
        S > 0,
        8 * beta0 * S == 9 * K,
        R * beta0 <= 2 * K,
        example=[beta0 == exact("9/8"), K == 1, S == 1, R == exact("16/9")],
    ):
        return all([show(R <= 16 * S / 9), show(16 * S / 9 < 2 * S)])


@theorem
def apocentre_radius_is_at_most_K_over_beta():
    """At the next apocentre R' = 0, so 2 B R^2 + 2 K R - L^2 = 0.  If B <= -beta < 0 and L^2 >= 0,
    then R <= K/beta."""
    B, beta, R, K, L2 = (unknown(x) for x in ("B", "beta", "R", "K", "L2"))
    with given(
        beta > 0,
        R > 0,
        K > 0,
        B <= -beta,
        2 * B * R * R + 2 * K * R - L2 == 0,
        L2 >= 0,
        example=[B == -1, beta == 1, R == 1, K == 1, L2 == 0],
    ):
        return show(R <= K / beta)


@theorem
def negative_binding_survives_a_small_drift():
    """If B1 <= -beta, |B - B1| <= W and W <= beta/2, then B <= -beta/2 < 0."""
    B1, B, beta, W = (unknown(x) for x in ("B1", "B", "beta", "W"))
    with given(
        beta > 0,
        B1 <= -beta,
        B - B1 <= W,
        W <= beta / 2,
        example=[B1 == -1, B == -1, beta == 1, W == exact("1/2")],
    ):
        return all([show(B <= -beta / 2), show(B < 0)])


@theorem
def drift_work_rearranged():
    """The work bound is W = C/(beta^(3/2) R1^(9/2)), so W^2 beta^3 R1^9 = C^2.  W <= beta/2 is
    4 C^2 <= beta^5 R1^9; both sides nonnegative.  C = 8 sqrt(2) pi cF K^(5/2) rbar^2 (md sec 7),
    cF <= sqrt 90; this theorem checks only the rearrangement."""
    beta, R1, C, W = (unknown(s) for s in ("beta", "R1", "C", "W"))
    with given(
        beta > 0,
        R1 > 0,
        C > 0,
        W >= 0,
        W * W * beta**3 * R1**9 == C * C,
        4 * C * C <= beta**5 * R1**9,
        example=[beta == 4, R1 == 1, C == 8, W == 1],
    ):
        return show(W <= beta / 2)


# ---------------------------------------------------------------------------
# Part 5. Lemma F (corrected).  |dh/dt| <= Co rbar^2/R^3, int_rev R^-3 dt <= 2 pi (1+x)/(sqrt K
# P^(3/2)), class drift 2w + w^2.  ORDER rbar^2/P^2; the constant 32 pi cF holds only at x = 0.
# ---------------------------------------------------------------------------


@theorem
def class_parameter_is_the_squared_angular_momentum():
    """P K = h^2 when P = S T/K and h^2 = S T.  P is the squared angular momentum over K."""
    P, S, T, K, h2 = (unknown(x) for x in ("P", "S", "T", "K", "h2"))
    with given(P * K == S * T, h2 == S * T, example=[P == 1, S == 1, T == 2, K == 2, h2 == 2]):
        return show(P * K == h2)


@theorem
def class_parameter_change_scales_with_the_angular_square_change():
    """K (P2 - P1) = h2^2 - h1^2 when P K = h^2 at both ends."""
    P1, P2, h1, h2, K = (unknown(x) for x in ("P1", "P2", "h1", "h2", "K"))
    with given(
        P1 * K == h1**2,
        P2 * K == h2**2,
        example=[h1 == 1, h2 == 2, K == 1, P1 == 1, P2 == 4],
    ):
        return show((P2 - P1) * K == h2**2 - h1**2)


@theorem
def relative_class_change_is_twice_the_relative_angular_change():
    """(P - P0)/P0 = 2 (d/h0) + (d/h0)^2 with P = h^2/K."""
    h0, d = (unknown(x) for x in ("h0", "d"))
    with given(h0 > 0, example=[h0 == 1, d == 1]):
        return show(((h0 + d) ** 2 - h0**2) / h0**2 == 2 * (d / h0) + (d / h0) ** 2)


@theorem
def relative_class_drift_is_bounded_by_twice_the_relative_angular_drift():
    """If h > 0, |d| <= w h, P K = h^2 and P1 K = (h+d)^2, then |P1 - P|/P <= 2 w + w^2."""
    h, d, w, K, P, P1 = (unknown(x) for x in ("h", "d", "w", "K", "P", "P1"))
    with given(
        h > 0,
        K > 0,
        P > 0,
        P * K == h**2,
        P1 * K == (h + d) ** 2,
        w >= 0,
        d <= w * h,
        -d <= w * h,
        example=[h == 1, d == 0, w == 0, K == 1, P == 1, P1 == 1],
    ):
        return all(
            [
                show((P1 - P) / P <= 2 * w + w * w),
                show((P - P1) / P <= 2 * w + w * w),
            ]
        )


@theorem
def relative_angular_drift_from_the_revolution_integral():
    """Let w = |dh|/h be the relative angular drift, h^2 = K P, and Ahi = int_rev R^-3 dt satisfy
    Ahi h P = 2 PI (1+x).  If |dh| <= Co rbar^2 Ahi then w K P^2 <= 2 PI Co rbar^2 (1+x)."""
    Co, rbar, K, P, x, h, Ahi, w, PI = (
        unknown(s) for s in ("Co", "rbar", "K", "P", "x", "h", "Ahi", "w", "PI")
    )
    with given(
        Co > 0,
        rbar > 0,
        K > 0,
        P > 0,
        x >= 0,
        h > 0,
        h * h == K * P,
        Ahi * h * P == 2 * PI * (1 + x),
        w * h <= Co * rbar**2 * Ahi,
        example=[Co == 1, rbar == 1, K == 1, P == 1, x == 0, h == 1, Ahi == 2, w == 2, PI == 1],
    ):
        return show(w * K * P * P <= 2 * PI * Co * rbar**2 * (1 + x))


@theorem
def bounded_angular_drift_bounds_the_class_drift():
    """If |d| <= D, P0 K = h0^2 and P K = (h0+d)^2, then |P - P0| K <= 2 h0 D + D^2."""
    h0, d, D, K, P0, P = (unknown(x) for x in ("h0", "d", "D", "K", "P0", "P"))
    with given(
        K > 0,
        h0 > 0,
        D >= 0,
        d <= D,
        -D <= d,
        P0 * K == h0**2,
        P * K == (h0 + d) ** 2,
        example=[h0 == 1, d == 0, D == 1, K == 1, P0 == 1, P == 1],
    ):
        return all(
            [
                show((P - P0) * K <= 2 * h0 * D + D * D),
                show((P0 - P) * K <= 2 * h0 * D + D * D),
            ]
        )


@theorem
def class_interval_survives_a_small_relative_drift():
    """If Plo < P0 (1 - e0), P0 (1 + e0) <= Phi, P0 > 0 and |e| <= e0, then Plo < P0 (1 + e)
    <= Phi."""
    Plo, P0, Phi, e, e0 = (unknown(x) for x in ("Plo", "P0", "Phi", "e", "e0"))
    with given(
        P0 > 0,
        e0 >= 0,
        -e0 <= e,
        e <= e0,
        Plo < P0 * (1 - e0),
        P0 * (1 + e0) <= Phi,
        example=[Plo == exact("1/4"), P0 == 1, Phi == 2, e == 0, e0 == exact("1/2")],
    ):
        return all([show(Plo < P0 * (1 + e)), show(P0 * (1 + e) <= Phi)])


@theorem
def class_drift_is_worst_at_the_lower_edge():
    """e0(P) = Kappa rbar^2/P^2 is decreasing in P, so on P >= P0 the worst case is P0:
    e0 <= Kappa rbar^2/P0^2.  The whole class is invariant only when rbar^2 << P0^2."""
    Kappa, rbar, P0, P, e0, e0max = (
        unknown(x) for x in ("Kappa", "rbar", "P0", "P", "e0", "e0max")
    )
    with given(
        Kappa > 0,
        rbar > 0,
        P0 > 0,
        P >= P0,
        e0 * P * P == Kappa * rbar**2,
        e0max * P0 * P0 == Kappa * rbar**2,
        example=[Kappa == 1, rbar == 1, P0 == 1, P == 2, e0 == exact("1/4"), e0max == 1],
    ):
        return show(e0 <= e0max)


# ---------------------------------------------------------------------------
# Part 6. Lemma M (middle-range non-emptiness).  B1 = B0 + Delta, B0 = -b < 0.  A POSITIVE kick
# 0 < Delta < b gives B1 in (-b, 0) and a LARGER apocentre.  The IVT is a hand join; the interval
# algebra and the apocentre comparison are checked.
# ---------------------------------------------------------------------------


@theorem
def a_middle_range_kick_gives_a_larger_apocentre():
    """B1 = B0 + Delta with B0 = -b < 0.  A POSITIVE kick 0 < Delta < b gives B1 in (-b, 0), so
    |B1| = b - Delta < b and the radial osculating apocentre K/(-B1) = K/(b - Delta) exceeds K/b.
    (A NEGATIVE kick gives |B1| > b and an apocentre BELOW K/b: that is the return branch.)"""
    B0, b, Delta, B1, K, R = (unknown(x) for x in ("B0", "b", "Delta", "B1", "K", "R"))
    with given(
        b > 0,
        B0 == -b,
        B1 == B0 + Delta,
        Delta > 0,
        Delta < b,
        K > 0,
        R * (-B1) == K,
        example=[
            B0 == -1,
            b == 1,
            Delta == exact("1/4"),
            B1 == exact("-3/4"),
            K == 1,
            R == exact("4/3"),
        ],
    ):
        return show(R > K / b)


@theorem
def middle_range_interval_is_straddled_by_the_kick_range():
    """The two-sided kick Delta(phi) = c f(phi) + rem(phi), c = A_1/rho > 0, f = -sin, |rem| <=
    delta c.  Then Delta(3 pi/2) >= c(1 - delta) and Delta(pi/2) <= -c(1 - delta).  If
    b <= c(1 - delta) the endpoints bracket (0, b).  The existence of a phase attaining a value in
    (0, b) is the intermediate value theorem, a hand join."""
    c, delta, b = (unknown(x) for x in ("c", "delta", "b"))
    with given(
        c > 0,
        delta >= 0,
        b > 0,
        b <= c * (1 - delta),
        example=[c == 4, delta == exact("1/4"), b == 1],
    ):
        return all(
            [
                show(c - delta * c >= b),
                show(-(c - delta * c) <= -b),
                show(b / 2 > 0),
                show(b / 2 < b),
            ]
        )


@theorem
def a_middle_range_kick_reaches_the_square_of_the_launch_radius():
    """Exact algebra behind Lemma M' (md sec 7).  The launch apocentre S has binding magnitude
    b = (K - T/2)/S and h^2 = S T (J1), with T <= K/2.  A middle-range kick Delta = b - e
    (0 < e <= b) leaves |B1| = e, and the kicked outer apocentre is the larger root R of
    2 e R^2 - 2 K R + h^2 = 0.  If e S^(c-1) <= b with c >= 2 then 2 e S^(2c) <= 2 b S^(1+c)
    = 2 K S^c - T S^c <= 2 K S^c - S T = 2 K S^c - h^2, so the polynomial at S^c is <= 0, S^c lies
    between its roots, and R >= S^c.  This theorem checks the c = 2 inequality
    2 e S^4 - 2 K S^2 + h^2 <= 0; the root comparison is a hand join.  (c is written as the
    concrete power 2 because chemlean needs a literal exponent.  This is a finite-horizon
    one-return statement; NOHIT-forever still needs the trapping branch.)"""
    b, e, K, S, T, h2 = (unknown(x) for x in ("b", "e", "K", "S", "T", "h2"))
    with given(
        b > 0,
        K > 0,
        S >= 1,
        T >= 0,
        2 * T <= K,
        b * S == K - T / 2,
        h2 == S * T,
        e > 0,
        e * S <= b,
        example=[b == 1, K == 1, S == 1, T == 0, h2 == 0, e == 1],
    ):
        return show(2 * e * S**4 - 2 * K * S**2 + h2 <= 0)


# ---------------------------------------------------------------------------
# Part 7. The obstruction: case-two launches do not refute the radius bound at any power above
# the first, so a witness must be case one (escape) or case three (middle range).
# ---------------------------------------------------------------------------


@theorem
def case_two_never_reaches_a_higher_power_of_the_launch_radius():
    """A case-two launch has next apocentre S1 <= 16 S/9.  If S >= 16/9 then 16 S/9 <= S^2, so
    S1 <= S^2: a case-two launch does not reach the square of the launch radius before its first
    return.  Whether its iteration does is KM."""
    S, S1 = (unknown(x) for x in ("S", "S1"))
    with given(
        S >= exact("16/9"),
        S1 * 9 <= 16 * S,
        example=[S == 2, S1 == exact("32/9")],
    ):
        return show(S1 <= S * S)


# ---------------------------------------------------------------------------
# Part 8. Mechanism uniqueness (new).  B = |V|^2/2 - K/R >= -K/R at every time.  An unbounded
# NOHIT orbit therefore has limsup B >= 0: the outer binding must rise from B0 <= -3K/(4S) toward
# zero.  No non-kick route to the refutation exists.
# ---------------------------------------------------------------------------


@theorem
def outer_binding_is_bounded_below_by_minus_K_over_R():
    """B = V2/2 - K/R with V2 = |V|^2 >= 0 gives B >= -K/R; at a time with R >= Rstar, B >=
    -K/Rstar.  This is the pointwise floor on the osculating binding."""
    V2, K, R, B, Rstar = (unknown(x) for x in ("V2", "K", "R", "B", "Rstar"))
    with given(
        V2 >= 0,
        K > 0,
        R > 0,
        Rstar > 0,
        R >= Rstar,
        B * R == V2 * R / 2 - K,
        example=[V2 == 0, K == 1, R == 1, B == -1, Rstar == exact("1/2")],
    ):
        return all([show(B >= -K / R), show(B >= -K / Rstar)])


@theorem
def unbounded_radius_forces_the_binding_to_rise():
    """If B0 <= -3K/(4S) at launch and at a later time R >= 2S with B >= -K/R there, then
    B - B0 >= K/(4S) > 0: a NOHIT launch that reaches R >= 2S has raised its outer binding by at
    least K/(4S).  The rise is supplied by the tidal energy exchange, which is the only agent that
    moves the NET binding (signed_kick_is_minus_the_inner_change_plus_the_tide)."""
    B0, B, S, K, R = (unknown(x) for x in ("B0", "B", "S", "K", "R"))
    with given(
        S > 0,
        K > 0,
        R > 0,
        4 * B0 * S <= -3 * K,
        R >= 2 * S,
        B * R >= -K,
        example=[B0 == -1, B == 0, S == 1, K == 1, R == 2],
    ):
        return all([show(B - B0 >= K / (4 * S)), show(K / (4 * S) > 0)])


@theorem
def no_net_binding_change_without_an_inner_tightening():
    """Aperiodic consequence of energy conservation: if the apocentre tides cancel (Psi1 = Psi0)
    and the inner energy did not fall (eps1 >= eps0), then rho (B1 - B0) <= 0: the binding cannot
    rise.  So escape requires eps1 < eps0, i.e. an inner tightening."""
    eps0, eps1, rho, B0, B1, Psi0, Psi1 = (
        unknown(x) for x in ("eps0", "eps1", "rho", "B0", "B1", "Psi0", "Psi1")
    )
    with given(
        rho > 0,
        Psi1 == Psi0,
        eps1 >= eps0,
        rho * (B1 - B0) == -(eps1 - eps0) + (Psi1 - Psi0),
        example=[eps0 == 0, eps1 == 0, rho == 1, B0 == 0, B1 == 0, Psi0 == 0, Psi1 == 0],
    ):
        return show(rho * (B1 - B0) <= 0)


# ---------------------------------------------------------------------------
# Part 9. Two independent thresholds (new).  Escape in U_c-mid needs the first plunge hit-free
# (P > P0, a POWER-LAW threshold in the floor margin mu, join J10) and the kick above the binding
# (A(P) >= K/S, an EXPONENTIAL threshold).  P0 grows as mu -> 0, so a critical floor margin below
# which no escape launch exists.
# ---------------------------------------------------------------------------


@theorem
def escape_needs_the_floor_threshold_below_the_kick_threshold():
    """If the kick amplitude A is antitone in P, and A(P) >= K/S is required for escape, then at
    the floor threshold A(P0) >= A(P) >= K/S: escape in U_c-mid requires A(P0) >= K/S.  Hence the
    escape window (P0, P_esc] (P_esc solving A(P_esc) = K/S) is non-empty only when P0 < P_esc."""
    A0, A, K, S = (unknown(x) for x in ("A0", "A", "K", "S"))
    with given(
        K > 0,
        S > 0,
        A0 >= A,
        A * S >= K,
        example=[A0 == 1, A == 1, K == 1, S == 1],
    ):
        return all([show(A0 >= K / S), show(A0 > 0)])


@theorem
def escape_window_closes_when_the_kick_threshold_falls_below_the_floor_threshold():
    """If the kick threshold falls below the floor threshold (P_esc < P0) then every P in U_c-mid
    (P > P0) has A(P) < K/S when A is antitone: no escape, the window is empty, and (R-bound) is
    not refuted this way.  Scalar content: with P >= P0, A <= A0 and A0 S < K, A S < K."""
    P0, P, A0, A, K, S = (unknown(x) for x in ("P0", "P", "A0", "A", "K", "S"))
    with given(
        K > 0,
        S > 0,
        P >= P0,
        A <= A0,
        A0 * S < K,
        example=[P0 == 1, P == 1, A0 == exact("1/2"), A == exact("1/2"), K == 1, S == 1],
    ):
        return all([show(A < K / S), show(A * S < K)])


@theorem
def a_critical_floor_margin_exists():
    """If the floor threshold P0 is nondecreasing as the margin mu decreases (a smaller margin
    needs a larger P0) and P_esc is fixed, then {mu : P0(mu) < P_esc} is an up-set: if P0(mu) <
    P_esc then every larger margin mu' (with P0(mu') <= P0(mu)) has P0(mu') < P_esc.  So there is a
    critical margin mu_c; below it no escape launch of U_c-mid exists."""
    q0, q1, Pesc = (unknown(x) for x in ("q0", "q1", "Pesc"))
    with given(
        q1 <= q0,
        q0 < Pesc,
        example=[q0 == 1, q1 == 1, Pesc == 2],
    ):
        return all([show(q1 < Pesc), show(q0 < Pesc)])


# ---------------------------------------------------------------------------
# Part 10. Named steps that are not shown by the program.
# ---------------------------------------------------------------------------


@theorem
def tidal_potential_taylor_bound():
    """Proved by hand in the md sec 3 (not checkable here): for r <= R/2, |Psi| <= 8 gamma r^2/R^3
    and |Y'' + K F(Y)| <= Co r^2/R^4 with Co = 8 K cF, cF = sup_{|z|=1} |D^2 F| <= sqrt 90."""
    return sorry(
        "Taylor remainder bounds on the tidal potential and force, r <= R/2 (hand calculus)"
    )


@theorem
def half_period_bounds_the_time_to_the_apocentre():
    """Proved by hand in the md sec 7 (not checkable here): a motion with R >= R1 and binding
    magnitude at least beta reaches its next apocentre within the Kepler half period
    pi K/(2 beta)^(3/2)."""
    return sorry(
        "comparison of the outward leg with the bound Kepler orbit; time <= pi K/(2 beta)^(3/2)"
    )


@theorem
def kepler_revolution_integral_comparison():
    """NOT shown (join J9, the corrected Lemma F).  int_rev R^-3 dt <= 2 pi (1 + x)/(sqrt K
    P^(3/2)) with x = O(rbar^2/P^2), the excess of the perturbed revolution over its osculating
    Kepler value.  The previous draft claimed the exact Kepler value; that holds only for the
    osculating ellipse."""
    return sorry(
        "revolution integral <= Kepler value times (1 + O(rbar^2/P^2)); perturbed Binet + Gronwall"
    )


@theorem
def certified_exit_state_from_the_exact_test():
    """NOT shown (join J3, the exact test of r3-k9-uc-uc-near-exact-test-and-statement sec 3 and
    h4-k9-uc-validated-first-encounter): a finite rational computation encloses the state at a
    rational time T1 in the horizon H, certifies CLEAR, and encloses eps, s, R, R', L and Psi."""
    return sorry(
        "certified finite integration with enclosures; exact-test / validated-first-encounter leaf"
    )


@theorem
def an_exit_state_meeting_the_escape_condition_exists():
    """NOT shown.  Some launch of U_c-mid has, at an outgoing time T1 after the first pericentre,
    an enclosed exit state with B_lo above the escape threshold and the inner margin kept.  This
    is the quantitative kick lemma with the right phase, and it is the SINGLE hypothesis of the
    reduction: route (R1).  It is the conjunction of (i) the effective threshold P0 below the
    kick threshold (join J10) and (ii) the real-kick remainder (Rem) with the exact exponent,
    uniform in phase.  Route (R2) is the finite enclosure of the exact-test leaf.
    Without one of them the refutation of (R-bound) is conditional."""
    return sorry(
        "quantitative kick lemma: effective P0 below P_esc and the exact-exponent lower bound, "
        "with a positive-sign phase; open"
    )


@theorem
def tide_work_over_the_outward_leg_is_small():
    """Proved by hand in the md sec 7.  The total change W of the outer binding over the leg to
    the next apocentre is at most C rbar^2/(beta0^(3/2) R1^(9/2)) with C = 8 sqrt(2) pi cF K^(5/2),
    cF <= sqrt 90.  (The half period uses the smallest binding magnitude on the leg, |B| >= beta0/2,
    giving leg time pi K/beta0^(3/2).)"""
    return sorry("tide work over the outward leg <= C rbar^2/(beta0^(3/2) R1^(9/2)); hand integral")


@theorem
def intermediate_value_in_the_launch_phase():
    """NOT shown (a hand join; Lemma M).  (i) Delta(phi) is continuous in the launch phase and
    equals c f(phi) + rem(phi) with |rem| <= delta c, so with b <= c(1 - delta) it attains a
    value in (0, b) by the IVT.  (ii) The osculating apocentre
    g(beta) = (K + sqrt(K^2 - 2 beta h^2))/(2 beta) is strictly decreasing in the binding
    magnitude beta, so |B1| < b gives apocentre above S = g(b)."""
    return sorry(
        "Delta(phi) continuous and attains (0, b); osculating apocentre decreases in the binding "
        "(Lemma M, hand joins)"
    )


@theorem
def middle_range_has_no_uniform_apocentre_bound():
    """NOT shown (the residual KM).  In the middle range B1 <= 0 with |B1| -> 0 allowed; the
    osculating apocentre K/|B1| is unbounded as B1 -> 0^-.  Whether a return launch after CLEAR is
    bounded or unbounded is the open decision problem KM (`kepler_map_decision_problem_O3`); by
    Lemma F its parameter P is fixed, so it is a Kepler-map-type problem in (B, phase)."""
    return sorry("middle range: no uniform apocentre bound and no certified escape (KM)")


@theorem
def floor_threshold_p0_is_set_by_the_power_law_periapsis_drift():
    """NOT shown (join J10, the p0 leaf).  The first-plunge floor threshold P0(mu, S, sense) is
    set by the POWER-LAW periapsis drift delta(P) ~ P^(-2.4), not by the exponential kick, and
    grows without bound as the floor margin mu -> 0 (its sorry
    `pmin_threshold_is_unbounded_over_inner_orbits_with_floor`).  Float evidence only there; the
    escape branch's threshold ordering rests on it."""
    return sorry(
        "P0(mu, S, sense) set by the power-law periapsis drift; grows as mu -> 0; float, p0 leaf"
    )
