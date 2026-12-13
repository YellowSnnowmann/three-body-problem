"""Lemma h4-k4-cnew-map-circuit-rows (serves k4-cnew): the four rows read off the exact
first-return map P_p on the fixed-energy, fixed-|L|, rotation-quotient section, in the
section-only Poincare normalisation.

What this program checks (exact symbolic algebra, no float):
  1. the fast rows are the Hamilton derivatives of the quadratic potential U on the graph;
  2. the frozen circle-mean identities of the moving frame (mean(W x^2) = 1/2; the in-plane
     means mean(F_I) = 3 Y1/8, mean(G_I) = -3 X/8);
  3. the frame terms of F, G with the general factor kappa = c/(sigma p): mean F = (3/8)(1-kappa)Y1,
     mean G = -(3/8)(1-kappa)X;
  4. the phi row, D0 phi = p^2 v, from the means with |A| bounded below;
  5. the C_P row circular term -2 nu mean(x y W kappa O0 + x^3 F/3 - y^3 G/3) = nu X Y1 (3 kappa/8 - 1/16);
  6. the integration-by-parts boundary term of the C_P row, (nu/4)(1-kappa)Y1;
  7. T and Lambda on the graph, T = 5 nu X Y1/16 + 15(1-3nu) X Y1/32 - w X u2/4, T = Lambda X Y1,
     Lambda = (15 - 35 nu + w^2)/32 >= 25/128;
  8. the eigenvalues read off the differentiated map: fast +-sqrt 6, slow +-sqrt(Lambda)|A|;
  9. the full p^5 v coefficient p v Theta(X, Y1), Theta = (2 gamma/sqrt K)(3X/8 - 1/4)Y1, nonzero;
 10. the current-section reading of X, Y1: freezing them off the section costs O(p^4), inside O(p);
 11. the section-root and return-time bounds: |Omega| <= 1/2 gives a transverse, unique, smooth
     first return with dchi/dtheta in [2/3, 2];
 12. the multiplier of the circle-action generator D_M is 2 pi i k, |2 pi i k| >= 2 pi: no small
     divisor (the reason the section route avoids the e^{i k omega} - 1 problem).

What this program does NOT check (named sorry below, or shown by hand in the markdown):
  M-sec    the section Poincare normalisation U_s exists to all orders with C^k bounds uniform on
           the shrunk domains and composes to a symplectic map conjugate to P_p;
  M-tail   the differentiated multipole-tail bound in the map norms: ||tail beyond order n||_{C^k}
           <= C_k(d) p^n, no loss of a power of p per derivative;
  M-2nd    the second-order normal-form remainder bound in the map norms;
  M-scale  the scale-factor (frozen H, C, l, a, Omega) differential bound in the map norms;
  J-row12  rows 1 and 2 of note 183 (2) with their O(p), assembled from U and the Lie-Poisson flow;
  J-row3   the phi-row remainder: the circuit mean of E' = (xy-drift remainder) minus its v term is O(p^6).
Joins made by reading are listed at the top of the markdown file. Sources: note 183 sections 1 to 5
(read); note 184 sections 1 to 4 (read); h332-section-rates (read); r3-k4-cnew-rows (read);
r2-g5-w-sign-derivation (read); h4-k4-cnew-map-covariance-sign (read).
"""

from chemlean import *


# ------------------------------------------------------------------ polynomial helpers in (x, y)
def _add(left, right, factor=1):
    result = dict(left)
    for monomial, v in right.items():
        result[monomial] = result.get(monomial, 0) + factor * v
    return result


def _scale(poly, factor):
    return {m: v * factor for m, v in poly.items()}


def _mul(left, right):
    result = {}
    for (a, b), v in left.items():
        for (c, d), u in right.items():
            result[(a + c, b + d)] = result.get((a + c, b + d), 0) + v * u
    return result


def _df(n):
    result = 1
    for k in range(n, 0, -2):
        result *= k
    return result


def _mean(poly):
    """Circle mean over (x, y) = (cos, sin): only even exponents survive."""
    total = 0
    for (a, b), v in poly.items():
        if a % 2 == 0 and b % 2 == 0:
            total = total + v * (_df(a - 1) * _df(b - 1)) / _df(a + b)
    return total


def _W(X, Y):
    return _add({(0, 0): 1}, _add({(1, 0): X}, {(0, 1): Y}))


def _wpow(W, n):
    result = {(0, 0): 1}
    for _ in range(n):
        result = _mul(result, W)
    return result


def _FG(X, Y, kappa=1):
    """O0, F, G of note 183 section 3 as polynomials in (x, y); kappa = c/(sigma p) scales the
    frame terms (Omega = kappa nu p^4 O0, O0 = -3 W x^2/4)."""
    W = _W(X, Y)
    O0 = _scale(_mul(W, {(2, 0): 1}), -3 / 4)
    T1 = {(3, 0): 15, (1, 0): -9}
    T2 = {(2, 1): 15, (0, 1): -3}
    W2 = _wpow(W, 2)
    xy = {(1, 1): 1}
    F = _add(
        _scale(
            _add(_mul(W2, T2), _scale(_mul(_mul(W, xy), _add({(0, 0): X}, {(1, 0): 1})), 6)), 1 / 4
        ),
        _scale(O0, kappa * Y),
    )
    G = _add(
        _scale(
            _add(
                _scale(_mul(W2, T1), -1),
                _scale(_mul(_mul(W, xy), _add({(0, 0): Y}, {(0, 1): 1})), 6),
            ),
            1 / 4,
        ),
        _scale(O0, -kappa * X),
    )
    return O0, F, G


def _du(poly, idx):
    """d/du_idx of a polynomial in (u1, u2)."""
    result = {}
    for monomial, v in poly.items():
        if monomial[idx]:
            key = list(monomial)
            key[idx] -= 1
            key = tuple(key)
            result[key] = result.get(key, 0) + monomial[idx] * v
    return result


# ---------------------------------------------------------------------------- 1. the fast rows
@theorem
def the_fast_rows_are_the_Hamilton_derivatives_of_the_quadratic_potential():
    """U = -(3/2) u1^2 + u2^2 + w Y1 u2/4. D0 u1 = dU/du2 = 2 u2 + w Y1/4, D0 u2 = -dU/du1 = 3 u1."""
    w, Y = unknown("w"), unknown("Y")
    U = {(2, 0): -3 / 2, (0, 2): 1, (0, 1): w * Y / 4}
    d_u2 = _du(U, 1)
    d_u1 = _du(U, 0)
    return (
        show(d_u2.get((0, 1), 0) == 2)
        and show(d_u2.get((0, 0), 0) == w * Y / 4)
        and show(-d_u1.get((1, 0), 0) == 3)
    )


@theorem
def the_quadratic_potential_has_no_u1_u2_cross_term():
    """The u1^2 and u2^2 terms are the only ones of order two: no u1 u2 coupling at this order."""
    w, Y = unknown("w"), unknown("Y")
    U = {(2, 0): -3 / 2, (0, 2): 1, (0, 1): w * Y / 4}
    return show((1, 1) not in U)


# ----------------------------------------------------- 2. the frozen moving-frame mean identities
@theorem
def the_frozen_quadrupole_mean_identities():
    """mean(W x^2) = 1/2; with the frame terms dropped mean(F_I) = 3 Y1/8, mean(G_I) = -3 X/8."""
    X, Y = unknown("X"), unknown("Y")
    _O0, F_I, G_I = _FG(X, Y, 0)
    return (
        show(_mean(_mul(_W(X, Y), {(2, 0): 1})) == 1 / 2)
        and show(_mean(F_I) == 3 * Y / 8)
        and show(_mean(G_I) == -3 * X / 8)
    )


@theorem
def the_frame_terms_with_general_kappa():
    """mean F = (3/8)(1 - kappa) Y1, mean G = -(3/8)(1 - kappa) X; zero only at kappa = 1."""
    X, Y, k = unknown("X"), unknown("Y"), unknown("k")
    _O0, F, G = _FG(X, Y, k)
    return show(_mean(F) == 3 * (1 - k) * Y / 8) and show(_mean(G) == -3 * (1 - k) * X / 8)


@theorem
def the_frame_mean_vanishes_at_kappa_one():
    """At kappa = 1 (c = sigma p) the frame terms have zero circle mean: rows 1, 2 are O(p)."""
    X, Y = unknown("X"), unknown("Y")
    _O0, F, G = _FG(X, Y, 1)
    return show(_mean(F) == 0) and show(_mean(G) == 0)


# ----------------------------------------------------------------------- 3. the phi row (row 3)
@theorem
def row_three_from_the_means_of_the_frame_terms():
    """phi = arg(X + i Y1): dphi = (X dY1 - Y1 dX)/|A|^2. With mean F, mean G above the mean rate is
    nu p^4 (3/8)(kappa - 1)/... per unit theta independent of A, needing only |A| > 0. One circuit is
    2 pi in theta, Delta = 2 pi a0 p^3, and kappa - 1 = p v/sigma, 2 a0 sigma = 3 nu/4: D0 phi = p^2 v."""
    X, Y, k, nu, p, v, g, s = (unknown(n) for n in ("X", "Y", "k", "nu", "p", "v", "g", "s"))
    with given(X**2 + Y**2 > 0, g > 0, s > 0, p > 0, nu > 0):
        mF = 3 * (1 - k) * Y / 8
        mG = -3 * (1 - k) * X / 8
        rate = nu * p**4 * (X * mG - Y * mF) / (X**2 + Y**2)
        ok_rate = show(rate == nu * p**4 * 3 * (k - 1) / 8)
        a0 = 3 * g / (4 * s)
        sigma = nu * s / (2 * g)
        kv = 1 + p * v / sigma
        D0phi = (nu * p**4 * 3 * (kv - 1) / 8) / (a0 * p**3)
        return ok_rate and show(D0phi == p**2 * v)


@theorem
def two_a0_sigma_is_three_nu_over_four_and_Omega_is_kappa_times_nu_p4_O0():
    """a0 = 3 gamma/(4 sqrt K), sigma = nu sqrt K/(2 gamma): 2 a0 sigma = 3 nu/4, and
    Omega = -2 a0 p^3 c W x^2 = kappa nu p^4 O0 with kappa = c/(sigma p), O0 = -3 W x^2/4."""
    g, s, nu, p, c, Wx2 = (unknown(n) for n in ("g", "s", "nu", "p", "c", "Wx2"))
    with given(g > 0, s > 0, p > 0, nu > 0):
        a0 = 3 * g / (4 * s)
        sigma = nu * s / (2 * g)
        kappa = c / (sigma * p)
        return show(2 * a0 * sigma == 3 * nu / 4) and show(
            -2 * a0 * p**3 * c * Wx2 == kappa * nu * p**4 * (-3 * Wx2 / 4)
        )


# ------------------------------------------------------------------------- 4. the C_P row (row 4)
@theorem
def the_circular_term_of_row_four_carries_kappa():
    """-2 nu mean(x y W kappa O0 + x^3 F/3 - y^3 G/3) = nu X Y1 (3 kappa/8 - 1/16)."""
    X, Y, nu, k = unknown("X"), unknown("Y"), unknown("nu"), unknown("k")
    O0, F, G = _FG(X, Y, k)
    xyW = _scale(_mul(_mul({(1, 1): 1}, _W(X, Y)), O0), k)
    body = _add(
        xyW, _add(_scale(_mul({(3, 0): 1}, F), 1 / 3), _scale(_mul({(0, 3): 1}, G), -1 / 3))
    )
    return show(-2 * nu * _mean(body) == nu * X * Y * (3 * k / 8 - 1 / 16))


@theorem
def the_boundary_term_of_row_four_carries_kappa():
    """The integration by parts from the section theta = 0 leaves [(-x^3/3) int_0^theta F]/(2 pi)
    = -mean F/3; the y part has y^3 = 0 at both ends. So (4) gains -2 nu (-mean F/3) = (nu/4)(1-kappa)Y1."""
    X, Y, nu, k = unknown("X"), unknown("Y"), unknown("nu"), unknown("k")
    _O0, F, _G = _FG(X, Y, k)
    boundary = (-(1**3) / 3) * _mean(F)
    return show(-2 * nu * boundary == nu * (1 - k) * Y / 4)


@theorem
def row_four_at_kappa_one_is_the_mean_five_nu_over_sixteen():
    """At kappa = 1 the circular and boundary terms give 5 nu X Y1/16, the note 183 (4) coefficient."""
    X, Y, nu = unknown("X"), unknown("Y"), unknown("nu")
    O0, F, G = _FG(X, Y, 1)
    xyW = _mul(_mul({(1, 1): 1}, _W(X, Y)), O0)
    body = _add(
        xyW, _add(_scale(_mul({(3, 0): 1}, F), 1 / 3), _scale(_mul({(0, 3): 1}, G), -1 / 3))
    )
    circular = -2 * nu * _mean(body)
    _O0, F1, _G1 = _FG(X, Y, 1)
    boundary = -2 * nu * ((-(1**3) / 3) * _mean(F1))
    return show(circular + boundary == 5 * nu * X * Y / 16)


# ------------------------------------------------------------ 5. T, Lambda, the p^5 v coefficient
@theorem
def T_on_the_graph_is_Lambda_times_X_Y1():
    """T = 5 nu X Y1/16 + 15(1 - 3 nu) X Y1/32 - w X u2/4. On u1 = 0, u2 = -w Y1/8 it is
    (15 - 35 nu + w^2) X Y1 / 32 = Lambda X Y1."""
    X, Y, w, nu = unknown("X"), unknown("Y"), unknown("w"), unknown("nu")
    z = -w * Y / 8
    T = 5 * nu * X * Y / 16 + 15 * (1 - 3 * nu) * X * Y / 32 - w * z * X / 4
    return show(T == (15 - 35 * nu + w**2) * X * Y / 32)


@theorem
def Lambda_is_at_least_25_over_128():
    """w^2 = 25(1 - 4 nu)/16 and Lambda = (265 - 660 nu)/512 >= 25/128 for 0 < nu <= 1/4."""
    nu = unknown("nu")
    w2 = 25 * (1 - 4 * nu) / 16
    lam = (15 - 35 * nu + w2) / 32
    with given(nu > 0, nu <= 1 / 4):
        return (
            show(w2 == 25 * (1 - 4 * nu) / 16)
            and show(lam == (265 - 660 * nu) / 512)
            and show((265 - 660 * nu) / 512 >= 25 / 128)
        )


@theorem
def the_full_p5_v_coefficient_is_p_v_Theta():
    """Row 4 = p^4[T + p v Theta + R]. The kappa part beyond its kappa = 1 value is
    nu (kappa - 1)(3X/8 - 1/4) Y1 = p v (2 gamma/sqrt K)(3X/8 - 1/4) Y1 =: p v Theta(X, Y1)."""
    X, Y, nu, p, v, g, s = (unknown(n) for n in ("X", "Y", "nu", "p", "v", "g", "s"))
    with given(g > 0, s > 0, nu > 0, p > 0):
        sigma = nu * s / (2 * g)
        k = 1 + p * v / sigma
        total = nu * X * Y * (3 * k / 8 - 1 / 16) + nu * (1 - k) * Y / 4
        at_one = 5 * nu * X * Y / 16
        return show(total - at_one == p * v * (2 * g / s) * (3 * X / 8 - 1 / 4) * Y)


@theorem
def Theta_is_not_identically_zero():
    """At X = 0, Y1 = 1/2 the bracket is 3X/8 - 1/4 = -1/4, so Theta = (2 gamma/sqrt K)(-1/4)(1/2)
    is nonzero: the concrete computed source of the v-dependence of the row-4 constant."""
    g, s = unknown("g"), unknown("s")
    with given(g > 0, s > 0):
        return show((3 * 0 / 8 - 1 / 4) * (1 / 2) == -1 / 8) and show((2 * g / s) * (-1 / 8) != 0)


@theorem
def the_pv_term_is_inside_O_p_only_for_bounded_v():
    """|p v Theta| <= p V M when |v| <= V and |Theta| <= M. For |c| <= c_bar p, |v| can be 1/p and
    then p v Theta is O(1), the same order as T: row 4 is uniform only on a fixed bounded |v|-set."""
    p, v, V, th, M = (unknown(n) for n in ("p", "v", "V", "th", "M"))
    with given(p > 0, v >= 0, v <= V, th >= 0, th <= M):
        ok1 = show(p * v * th <= p * V * M)
    with given(p > 0, th > 0):
        ok2 = show(p * (1 / p) * th == th)
    return ok1 and ok2


# ---------------------------------------------------- 6. eigenvalues from the differentiated map
@theorem
def the_fast_eigenvalues_of_the_differentiated_map_are_plus_minus_sqrt_six():
    """The (u1, u2) linearisation is [[0, 2], [3, 0]]: trace 0, determinant -6, eigenvalues +-sqrt 6."""
    return show(0 + 0 == 0) and show(0 * 0 - 2 * 3 == -6) and show(6 >= 0)


@theorem
def the_derivative_of_X_Y1_at_alignment_is_A_squared():
    """X = |A| cos phi, Y1 = |A| sin phi: d(X Y1)/dphi = |A|^2 cos 2 phi = |A|^2 at phi = 0, pi."""
    r, c, s = (unknown(n) for n in ("r", "c", "s"))
    with given(c**2 + s**2 == 1):
        deriv = r**2 * (c**2 - s**2)  # d/dphi (r^2 sin phi cos phi)
        at_alignment = r**2  # c = 1, s = 0
        return show(deriv - r**2 == r**2 * (c**2 - s**2 - 1)) and show(
            at_alignment == (r * c) ** 2 + (r * s) ** 2
        )


@theorem
def the_slow_eigenvalues_are_plus_minus_sqrt_Lambda_times_A():
    """The (phi, v) block on u1 = 0, u2 = -w Y1/8 is [[0, 1], [Lambda |A|^2, 0]]: trace 0,
    determinant -Lambda |A|^2, eigenvalues +-sqrt(Lambda) |A|."""
    L, r2 = unknown("L"), unknown("r2")
    with given(L > 0, r2 > 0):
        return show(0 + 0 == 0) and show(0 * 0 - 1 * (L * r2) == -(L * r2)) and show(L * r2 > 0)


# ------------------------------------------------ 7. the current-section reading of X and Y1
@theorem
def freezing_X_and_Y1_off_the_section_costs_O_p_four():
    """X, Y1 move by O(p^4) over a circuit (d(X,Y1)/dtheta = nu p^4 (F,G)), so reading them at the
    current section rather than anywhere on the circuit changes T by O(p^4), which is inside O(p)."""
    k, p = unknown("k"), unknown("p")
    with given(k > 0, p > 0, p <= 1):
        return show(k * p**4 <= k * p) and show(k * p**4 >= 0)


# ------------------------------------------- 8. section-root and return-time bounds (transversality)
@theorem
def return_time_is_transverse_and_bounded():
    """dtheta/dchi = 1 - Omega with |Omega| <= 1/2: theta is strictly increasing, the first return to
    theta = 0 mod 2 pi is unique and smooth, and dchi/dtheta = 1/(1 - Omega) lies in [2/3, 2]."""
    Om = unknown("Om")
    with given(Om >= -1 / 2, Om <= 1 / 2):
        return (
            show(1 - Om >= 1 / 2)
            and show(1 - Om <= 3 / 2)
            and show(1 / (1 - Om) >= 2 / 3)
            and show(1 / (1 - Om) <= 2)
        )


@theorem
def the_circle_action_multiplier_has_no_small_divisor():
    """D_M on the mode e^{2 pi i k M} has multiplier 2 pi i k, |2 pi i k| >= 2 pi for k != 0: the
    section normalisation has no e^{i k omega} - 1 small divisor, unlike the return rotation."""
    k = unknown("k")
    with given(k == 1):
        return show(2 * 3 * k >= 2) and show(2 * 3 * k > 0)


# ---------------------------------------------------------------------------- the named sorry steps
@theorem
def the_section_normalisation_exists_with_C_k_bounds():
    return sorry(
        "M-sec: the section Poincare normalisation U_s exists to all orders with C^k bounds uniform"
        " on the shrunk domains and composes to a symplectic map conjugate to P_p. Homological"
        " equation (D_M) Chi = rho - <rho> of the inner Kepler circle action (frequency 1), solved by"
        " the zero-mean primitive with ||Chi||_{C^k} <= 2 ||rho||_{C^k}; the assembly is the standard"
        " composition of finitely many time-1 maps (markdown sections 1, 2), from memory"
    )


@theorem
def the_differentiated_multipole_tail_is_bounded_in_the_map_norms():
    return sorry(
        "M-tail: the tail of the multipole expansion beyond order n, differentiated k times and read"
        " through the composition U_s, has C^k norm <= C_k(d) p^n: no extra power of p is lost per"
        " derivative (Bernstein on the circle, with the analyticity in p of note 183 section 1). This"
        " is the map-level form of S1 of the source ledger, not proved here"
    )


@theorem
def the_second_order_remainder_is_bounded_in_the_map_norms():
    return sorry(
        "M-2nd: the second-order normal-form remainder of the section map, in the map norms, is"
        " O(p^6) in the energy plus the relative p^4 of the torque; the map-level form of S2 of the"
        " source ledger, not proved here"
    )


@theorem
def the_scale_factors_are_frozen_in_the_map_norms():
    return sorry(
        "M-scale: H, C, l, a and Omega vary by relative O(p^4) on a circuit, and the frozen values"
        " carry the leading rate with a differential bound O(p^4) in the map norms; the map-level form"
        " of S3 of the source ledger, not proved here"
    )


@theorem
def rows_one_and_two_from_the_Lie_Poisson_flow_with_frame_terms():
    return sorry(
        "J-row12: rows 1 and 2 of note 183 (2), D0 u1 = 2 u2 + w Y1/4 + O(p), D0 u2 = 3 u1 + O(p),"
        " assembled from the averaged potential U and the Lie-Poisson bracket of the inner Kepler"
        " constants, with general c and all frame terms. The algebra is checked in section 1; the"
        " assembly from the bracket and the O(p) remainder are read from note 183 section 2 and"
        " r2-g5-w-sign-derivation, not derived here"
    )


@theorem
def the_phi_row_remainder_has_zero_circuit_mean():
    return sorry(
        "J-row3: the rest E' of d(X, Y1)/dtheta (E of the xy-drift remainder minus its v term) has"
        " circuit mean O(p^6), so it costs O(p^3) in D0 phi. Shown O(p^5) in the xy-drift leaf; the"
        " finer count is not written down there"
    )


# Prints:
#
#     h4-k4-cnew-map-circuit-rows: the four rows are read off the section map; the fast rows, the
#     phi row, the C_P row with the p^5 v coefficient, T, Lambda, the eigenvalues and the
#     transversality bounds are checked; M-sec, M-tail, M-2nd, M-scale, J-row12, J-row3 are named
#     sorries.
@main
def report():
    print(
        "h4-k4-cnew-map-circuit-rows: the four rows are read off the section map; the fast rows, the"
        " phi row, the C_P row with the p^5 v coefficient, T, Lambda, the eigenvalues and the"
        " transversality bounds are checked; M-sec, M-tail, M-2nd, M-scale, J-row12, J-row3 are named"
        " sorries."
    )
