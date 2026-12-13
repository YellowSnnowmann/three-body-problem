"""Scalar and algebraic checks for h4-k3-twist-eccentric-anomaly-integrand.

Third pass; see the .md.

The stated formula is refuted (re-checked): the exact eccentric-anomaly density is
p^3 dt/dE = K (rho/(2D))^(3/2) (1 - e cos E), not K^(1/2) (1 - e^2)^(1/2).  New in this pass:
the exact pole criterion (the psi-density relative error as an exact function of the shift
delta = e - e_f, and its apocentre value), the sufficiency (U divisible by xi^3 gives
delta = O(p^4 W^3), hence no 1/W), the sharpness (a W-independent delta gives a genuine
1/W = 1/d enhancement at apocentre), the energy-identity reduction of the xi-power of U,
and the chart squeeze.  It proves no dynamics and no analysis: the smoothness, the C^8
order counts and the signs are hand arguments in the .md.  No floats.

Joins by reading (each a named sorry below):
  U-A     Note 185 (1) / note 52, read: with F omitted U = p^6 xi^3 u, u smooth with bounded
          derivatives, xi = W/q0; U is the inner mean of the quadrupole of the tidal potential.
          This is the load-bearing dynamical input to the no-pole result;
          N185-3 supplies the separate q0 drift.
  N185-3  The leaf r3-k3-twist-N185-3-smooth-slow-flow, section 5(b), read (source: note 185
          section 4, NOT section 3): q0 - q_f = O(p^4) over one circuit, smooth in (t, z);
          this drives e0 - e_f = O(p^4 d).
The route through N185-3 also carries its upstream reads CHART, RATES, KIN, FLOW (and IFT via the
N185-4 leaf), SLOW, ETA-SMOOTH, G6 (via the C8 return-time leaf) and CHG (note 185 section 2).
Named sorries (listed by --sorries): U-A, N185-3.
"""

from chemlean import *


@theorem
def w_relates_the_anomalies_inversely():
    """Kepler (standard; no paper read for it): cos psi = (cos E - e)/(1 - e cos E). Hence
    W = 1 + e cos psi = (1 - e^2)/(1 - e cos E), and 1/W = (1 - e cos E)/(1 - e^2).
    Checked as the cleared identity (1 + e cpsi)(1 - e cE) = 1 - e2, with e2 = e^2."""
    cpsi, cE, e, e2 = (unknown(v) for v in ("cpsi", "cE", "e", "e2"))
    with given(
        e2 == e * e, cpsi * (1 - e * cE) == cE - e, example=[cpsi == 0, cE == 0, e == 0, e2 == 0]
    ):
        return show((1 + e * cpsi) * (1 - e * cE) == 1 - e2)


@theorem
def one_minus_e_cos_E_has_no_zero():
    """0 <= e < 1 and -1 <= cos E <= 1 give 1 - e cos E >= 1 - e > 0. So
    1/W = (1 - e cos E)/(1 - e^2)
    is a constant times a trigonometric polynomial in E with a positive denominator; nothing
    singular is introduced by the change of variable E <-> psi."""
    e, cE = unknown("e"), unknown("cE")
    with given(e >= 0, e < 1, cE >= -1, cE <= 1, example=[e == 0, cE == 0]):
        return show(1 - e * cE >= 1 - e) and show(1 - e > 0)


@theorem
def the_exact_E_density_is_not_the_stated_prefactor():
    """Kepler dt/dE = a^(3/2)(1 - e cos E)/sqrt(K). With H^2 = K a (1-e^2) = q0/p^2 and
    1 - e^2 = 2 q0 D/(rho K), one has p^2 a = rho K/(2 D), so
    p^3 dt/dE = K (rho/(2D))^(3/2)(1 - e cos E).
    Checked cleared of the half-power: p^6 a^3 (8 D^3) = K^3 rho^3, i.e.
    p^6 a^3 / K = K^2 rho^3/(8 D^3).
    The stated prefactor K^(1/2)(1-e^2)^(1/2) has the wrong K-power and no (1 - e cos E) factor, so
    the stated formula is false."""
    p2, a, q0, e2, D, rho, K = (unknown(v) for v in ("p2", "a", "q0", "e2", "D", "rho", "K"))
    with given(
        p2 > 0,
        a > 0,
        q0 > 0,
        D > 0,
        rho > 0,
        K > 0,
        e2 < 1,
        a * (1 - e2) * p2 == q0,
        (1 - e2) * rho * K == 2 * q0 * D,
        example=[p2 == 1, a == 1, q0 == 1, e2 == 0, exact("1/2") == D, rho == 1, K == 1],
    ):
        first = show((p2 * a) * (2 * D) == rho * K)
        return first and show(
            p2**3 * a**3 * (8 * D**3) == K**3 * rho**3, using=[(p2 * a) * (2 * D) == rho * K]
        )


@theorem
def the_d_power_of_the_density_is_minus_three_halves():
    """1 - e^2 = 2 q0 D/(rho K), D = d j, 1 <= j <= 6, 1/2 <= q0 <= 2, give
    d <= (1-e^2) rho K <= 24 d.
    The exact density p^3 dt/dE = q0^(3/2) K^(-1/2)(1-e^2)^(-3/2)(1 - e cos E) thus carries the
    NEGATIVE d-power d^(-3/2), not the stated positive d^(1/2)."""
    e2, q0, D, rho, K, d, j = (unknown(v) for v in ("e2", "q0", "D", "rho", "K", "d", "j"))
    with given(
        d > 0,
        rho > 0,
        K > 0,
        q0 >= exact("1/2"),
        q0 <= 2,
        j >= 1,
        j <= 6,
        d * j == D,
        (1 - e2) * rho * K == 2 * q0 * D,
        example=[e2 == 0, q0 == 1, exact("1/2") == D, rho == 1, K == 1, d == exact("1/2"), j == 1],
    ):
        return show((1 - e2) * rho * K >= d) and show((1 - e2) * rho * K <= 24 * d)


@theorem
def the_anomaly_jacobian_is_W_over_root_one_minus_e2():
    """dpsi/dE = sqrt(1-e^2)/(1 - e cos E) = W/sqrt(1 - e^2), since W = (1-e^2)/(1-e cos E).
    Checked cleared: (dpsi/dE)(1 - e cos E) = sqrt-part, i.e. with sq = 1 - e2 and s = sqrt(sq),
    dpsi = s/(1 - e cos E) and W (1 - e cos E) = 1 - e2 imply dpsi * s = W. The point: the
    moving-anomaly Jacobian is the source of an extra factor W."""
    dpsi, cE, e, e2, s, W = (unknown(v) for v in ("dpsi", "cE", "e", "e2", "s", "W"))
    with given(
        e2 == e * e,
        s * s == 1 - e2,
        W * (1 - e * cE) == 1 - e2,
        dpsi * (1 - e * cE) == s,
        example=[dpsi == 1, cE == 0, e == 0, e2 == 0, s == 1, W == 1],
    ):
        return show(dpsi * s * (1 - e * cE) == W * (1 - e * cE))


@theorem
def the_psi_density_relative_error_is_exact_in_delta():
    """dt/dpsi = q0^(3/2)/(sqrt(K) W^2) (exact; H/R^2 with H^2 = K a(1-e^2)). Against a
    reference with frozen eccentricity e_f (W_f = 1 + e_f cos psi) the exact ratio at fixed psi is
    (q0/q_f)^(3/2) (W_f/W)^2. The eccentricity part, cleared, is
    W_f^2 - (1 + e cos psi)^2 = -cos psi (2 W_f delta + delta^2 cos psi), delta = e - e_f.
    So W_f/W = (1 + (W_f - W)/W), and the W_f - W is exactly the linear-in-delta numerator."""
    Wf, e, ef, c, de = (unknown(v) for v in ("Wf", "e", "ef", "c", "de"))
    with given(
        Wf == 1 + ef * c,
        e == ef + de,
        example=[Wf == 2, e == 1, ef == 1, c == 1, de == 0],
    ):
        return show(Wf**2 - (1 + e * c) ** 2 == -c * (2 * Wf * de + de * de * c))


@theorem
def the_apocentre_error_is_the_shift_over_the_width():
    """At apocentre (cos psi = -1, W_f = 1 - e_f =: w) the exact psi-density relative error is
    (w^2 - (1-e)^2)/(1-e)^2 with 1 - e = w - delta, i.e. delta (2 w - delta)/(w - delta)^2.
    Cleared: w^2 - (w - delta)^2 = delta (2 w - delta). This is O(W^(s-1)) whenever delta = O(W^s):
    bounded iff s >= 1."""
    w, de = unknown("w"), unknown("de")
    with given(example=[w == 1, de == 0]):
        return show(w**2 - (w - de) ** 2 == de * (2 * w - de))


@theorem
def a_uniform_shift_gives_a_one_over_width_pole():
    """If the shift delta does not vanish at apocentre and is at most half the width w (so both
    ends are physical), then the apocentre relative error delta(2w-delta)/(w-delta)^2 is at least
    (3/2) delta / w. With delta bounded below by a fixed d0 and w <= c d, this is at least
    (3/2) d0/(c d): a genuine 1/W = 1/d enhancement. Sharpness of the W-power in delta, under the
    explicit hypothesis that delta has a nonzero W-independent part."""
    w, de = unknown("w"), unknown("de")
    with given(w > 0, de >= 0, de <= w / 2, example=[w == 1, de == 0]):
        return show(de * (2 * w - de) >= exact("3/2") * de * w) and show((w - de) ** 2 <= w * w)


@theorem
def the_conic_identity_shifts_e_by_U_over_p_squared():
    """Note 185 (3): e^2 - e0^2 = -2 q0 U/(rho K p^2). Cleared of p:
    (e^2 - e0^2) rho K p^2 = -2 q0 U. (U is the inner-mean perturbation of note 185 (1).)"""
    e, e0, q0, U, p, rho, K = (unknown(v) for v in ("e", "e0", "q0", "U", "p", "rho", "K"))
    with given(
        (e * e - e0 * e0) * (rho * K * p * p) == -2 * q0 * U,
        example=[e == 1, e0 == 1, q0 == 1, U == 0, p == 1, rho == 1, K == 1],
    ):
        return show((e * e - e0 * e0) * (rho * K * p * p) + 2 * q0 * U == 0)


@theorem
def xi_cubed_in_U_is_the_cubic_eccentricity_shift():
    """U = p^6 xi^3 u with xi = W/q0. Substituting into (e^2-e0^2) rho K p^2 = -2 q0 U gives, with
    xi q0 = W, the cleared form (e^2 - e0^2) rho K q0^2 = -2 p^4 W^3 u. So e - e0 =
    -2 p^4 W^3 u /((e+e0) rho K q0^2). This is exactly the W^3 of N185-4, and the single place a
    positive W-power enters delta e. The converse: dropping xi^3 (u only O(1)) gives e - e0 = O(p^4)
    with no W-power -> a pole (the previous theorem)."""
    e, e0, q0, U, p, xi, W, u, rho, K = (
        unknown(v) for v in ("e", "e0", "q0", "U", "p", "xi", "W", "u", "rho", "K")
    )
    with given(
        p > 0,
        p * p > 0,
        rho > 0,
        K > 0,
        p**6 * xi**3 * u == U,
        xi * q0 == W,
        (e * e - e0 * e0) * (rho * K * p * p) == -2 * q0 * U,
        example=[
            e == 1,
            e0 == 1,
            q0 == 1,
            U == 0,
            p == 1,
            xi == 1,
            W == 1,
            u == 0,
            rho == 1,
            K == 1,
        ],
    ):
        step = show(U * q0**3 == p**6 * W**3 * u)
        cleared = show(
            (e * e - e0 * e0) * rho * K * q0 * q0 * (p * p) == -2 * p**6 * W**3 * u, using=[step]
        )
        return cleared and show(
            (e * e - e0 * e0) * rho * K * q0 * q0 == -2 * p**4 * W**3 * u, using=[cleared]
        )


@theorem
def the_frozen_shift_over_the_width_is_relative_p4():
    """e0 - e_f = O(p^4 d) (from q0 - q_f = O(p^4) and D = d j). With W_f >= c d, the relative
    factor X = (e0 - e_f) cos psi / W_f satisfies |X| <= (C/c) p^4. A t-derivative costs one d,
    so d_t X = O(p^4)/W_f = O(p^4/d); the j-derivative d_j X = d d_t X = O(p^4) is again d-free.
    So the only d-powers left are d^{-1} in d_t, cancelled by the j-derivative."""
    de, Wf, C, c, p4, d = (unknown(v) for v in ("de", "Wf", "C", "c", "p4", "d"))
    with given(
        C > 0,
        c > 0,
        p4 > 0,
        d > 0,
        Wf > 0,
        de <= C * p4 * d,
        -de <= C * p4 * d,
        Wf >= c * d,
        example=[de == 0, Wf == 1, C == 1, c == 1, p4 == 1, d == 1],
    ):
        return (
            show(de / Wf <= C / c * p4)
            and show(-de / Wf <= C / c * p4)
            and show(d * (C / c * p4 / d) == C / c * p4)
        )


@theorem
def the_chart_squeeze():
    """For x >= 0, 1 + (3/2) x <= (1 + x)^(3/2) <= 1 + (3/2) x + (3/8) x^2. Both sides positive, so
    this is the squared form (1 + (3/2)x)^2 <= (1+x)^3 <= (1 + (3/2)x + (3/8)x^2)^2. Used for the
    chart factor (1 + x)^(3/2) with x = p^4 Theta/D."""
    x = unknown("x")
    with given(x >= 0, example=[x == 0]):
        return show((1 + 3 * x / 2) ** 2 <= (1 + x) ** 3) and show(
            (1 + x) ** 3 <= (1 + 3 * x / 2 + 3 * x * x / 8) ** 2
        )


@theorem
def the_model_mismatch_is_at_least_three_halves_x():
    """Reading the model Omega0 = K(rho/(2s))^(3/2) at s = D_B instead of s = D gives the factor
    (D_B/D)^(3/2) = (1 + x)^(3/2), x = p^4 Theta/D >= 0. Then (1+x)^(3/2) >= 1 + (3/2)x, i.e.
    the mismatch is attained, of size x ~ p^4/d. Clearing with y = sqrt(1+x) >= 1: the two
    inequalities are y^3 >= 1 + 3(y^2 - 1)/2 and (1 + (3/2)x)^2 <= (1+x)^3, and
    2 y^3 - 2 - 3(y^2 - 1) = (y - 1)^2 (2y + 1) >= 0."""
    x = unknown("x")
    with given(x >= 0, example=[x == 0]):
        return show(2 * (1 + x) ** 3 - 2 - 3 * ((1 + x) ** 2 - 1) >= 0) and show(
            (1 + 3 * x / 2) ** 2 <= (1 + x) ** 3
        )


@theorem
def joins_of_the_remaining_steps():
    """Steps not shown here, named so --sorries lists them."""
    return sorry(
        "U-A: note 185 (1) and note 52, read not rederived: with F omitted U = p^6 xi^3 u, "
        "u smooth with bounded derivatives through xi = 0; U is the inner mean of the "
        "quadrupole of the tidal potential (leading term 1/R^3 = p^6 xi^3). This is the "
        "load-bearing dynamical input to the no-pole result; N185-3 supplies the q0 drift"
    ) and sorry(
        "N185-3: the leaf r3-k3-twist-N185-3-smooth-slow-flow section 5(b), read not "
        "rederived (source: note 185 section 4, not section 3): q0 - q_f = O(p^4) over one "
        "circuit, smooth in the section data (t, z), bounded t-derivatives through t = 0. "
        "Drives e0 - e_f = O(p^4 d); carries the upstream reads CHART, RATES, KIN, FLOW"
    )
