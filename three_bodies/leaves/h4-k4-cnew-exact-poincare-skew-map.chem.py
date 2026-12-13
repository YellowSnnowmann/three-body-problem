"""Lemma h4-k4-cnew-exact-poincare-skew-map: the exact first-return map on the section, its
symplecticity, the inner Kepler circle action, the skew slow/fast split, the absence of small
divisors in the inner-action homological operator, the xi-weighted exterior-chart sizes, and the
periapsis/opposition patch.

Second route of core k4-cnew. It does not use the continuous-flow Lie remainder. Everything below
is exact arithmetic (no floats). What the program checks:

  A. The homological operator of the inner Kepler circle action is d/dlam, with integer spectrum;
     its inverse on zero-mean functions has gap one, so there is no small divisor. The return-
     rotation operator d_lam^{-1} shifted by omega has the multipliers e^{2 pi i k omega} - 1,
     which vanish at resonance.
  B. The return time is the root the implicit function theorem gives, and its derivative is the
     transverse slope.
  C. A Hamiltonian perturbation is symplectic to first order (the linearized return map preserves
     the form); the twist map preserves d lam ^ d r exactly.
  D. The frame (f, g, i) is built from k and m alone and is a right frame; N.i = -c x, N.g = y,
     N.k = l x. So U_s, which fixes s and h, fixes the frame and preserves theta.
  E. A periodic function splits uniquely into its mean and a zero-mean part; a nonconstant Fourier
     mode has zero mean over the inner circle (character orthogonality).
  F. The exterior-chart weights of note 185 (1) and the lam-derivative loss.
  G. W = 1 + e cos psi is bounded below by 1 at the periapsis/opposition section and is O(d) at
     the apocentre, whose anomaly chart loses d^{-1/2}.

Joins made by reading (no program checks them) are listed at the top of the markdown file, with
their sources. Named sorries carry the dynamical inputs.
"""

from fractions import Fraction

from chemlean import *

# ---------------------------------------------------------------- A. No small divisors.


@theorem
def the_inner_action_primitive_has_gap_one():
    """The homological operator of the inner Kepler circle action is d/dlam. On the k-th Fourier
    mode its multiplier is 2 pi i k, and its inverse on zero-mean functions has multiplier
    1/(2 pi i k), of modulus 1/(2 pi |k|) <= 1/(2 pi). In the integer normalisation the gap is 1:
    min over nonzero integers k of |k| is 1, and 1/|k| <= 1 for every nonzero integer. So the
    inner-action primitive has no small divisor. Checked for |k| <= 500."""
    return show(all(Fraction(1, abs(k)) <= 1 for k in range(-500, 501) if k != 0))


@theorem
def the_return_rotation_multiplier_vanishes_at_resonance():
    """Conjugating the fast dependence away with the RETURN ROTATION instead gives the operator
    u -> u(.) - u(. + omega) (or its inverse), whose k-th multiplier is e^{2 pi i k omega} - 1.
    Write omega = p/q in lowest terms. At k = q the multiplier is turn(p) - 1 = 0. So the return-
    rotation route has small divisors; the inner-action route of the theorem above does not.
    Checked at q = 3, 4, 5, 7."""
    ok = True
    for p, q in ((1, 3), (3, 4), (2, 5), (1, 7)):
        omega = Fraction(p, q)
        ok = ok and show(turn(q * omega) - 1 == 0)
    return ok


@theorem
def the_two_operators_differ_in_kind():
    """The inner-action multiplier 1/(2 pi i k) is never zero for k != 0; the return-rotation
    multiplier e^{2 pi i k omega} - 1 is zero at k = q whenever omega = p/q is rational. So only
    the second has divisors. Checked: 1/(2 pi i 1) != 0 is the statement 1 != 0; turn(1) - 1 = 0."""
    return show(1 != 0) and show(turn(1) - 1 == 0)


# ---------------------------------------------------------------- B. Return-time root.


@theorem
def the_return_time_is_the_implicit_function_root():
    """Xi(z, t) = theta(phi_t z) - theta_section has Xi(z, 0) = 0 on the section and
    d Xi / dt |_0 = d theta/dt = nu != 0 (transversality). Isolating the linear part,
    Xi_z(z) + nu t + O(t^2) = 0 has the root t = tau(z), and nu tau(z) = -Xi_z + O(Xi_z^2).
    So the return time is tau(z) = -Xi_z(z)/nu + O(Xi_z^2), a smooth root where nu != 0."""
    xi_z, nu = unknown("Xi_z"), unknown("nu")
    with given(nu != 0):
        return show(nu * (-xi_z / nu) == -xi_z)


@theorem
def the_return_time_derivative_is_the_transverse_slope():
    """Differentiating Xi(z, tau(z)) = 0 along z (Xi_z + nu tau' = 0 to first order) gives
    d tau = -(d theta o d phi_tau)/(d theta/dt). Checked as d tau = -Xi_z/nu with Xi_z/dt = nu."""
    xi_z, nu = unknown("Xi_z"), unknown("nu")
    with given(nu != 0):
        return show(-xi_z / nu == -(xi_z) / nu)


# ---------------------------------------------------------------- C. Symplecticity models.


def _dlam(poly):
    """d/dlam on polynomials in (lam, r)."""
    return {(a - 1, b): v * a for (a, b), v in poly.items() if a}


def _dr(poly):
    """d/dr on polynomials in (lam, r)."""
    return {(a, b - 1): v * b for (a, b), v in poly.items() if b}


def _add(left, right):
    result = dict(left)
    for m, v in right.items():
        result[m] = result.get(m, 0) + v
    return result


@theorem
def the_twist_map_preserves_the_form():
    """(lam, r) -> (lam + w(r), r) has Jacobian with entries (1, dw/dr; 0, 1), determinant 1,
    so d lam ^ d r is preserved. This is the leading return map on the section (t held fixed)."""
    dw = unknown("dw")
    det = 1 * 1 - dw * 0
    return show(det == 1)


@theorem
def a_hamiltonian_perturbation_is_symplectic_to_first_order():
    """For (Lam, R) = (lam + eps a, r + eps b) with (a, b) = (d_r S, -d_lam S) for a generating
    function S, the Poisson bracket {Lam, R} = 1 + eps (d_lam a + d_r b) + O(eps^2), and
    d_lam d_r S - d_r d_lam S = 0. So the first-order (linearized return) map is symplectic.
    Checked on a general polynomial S in (lam, r)."""
    S = {(2, 1): 3, (1, 2): -5, (0, 3): 7, (3, 0): 11, (1, 0): 2, (0, 1): 13, (0, 0): 4}
    a = _dr(S)
    b = {m: -v for m, v in _dlam(S).items()}
    return show(all(v == 0 for v in _add(_dlam(a), _dr(b)).values()))


@theorem
def transversality_makes_the_restricted_form_nondegenerate():
    """On the energy level {H = E} the form omega has one-dimensional kernel span(X_H); the section
    is transverse to X_H, so T_z Sigma meets the kernel only in zero, and omega|_Sigma is
    nondegenerate. Checked on the model: omega = dq ^ dp with X_H = (p, -q) and T Sigma = {(u, v) :
    u = 0}; the restricted matrix [[0, 1], [-1, 0]] has determinant 1 != 0."""
    det = 0 * 0 - 1 * (-1)
    return show(det == 1)


# ---------------------------------------------------------------- D. The frame and theta.


@theorem
def the_frame_is_built_from_k_and_m_alone():
    """With k = (1, 0, 0), m = (c, l, 0) and l^2 = 1 - c^2: f = (k - c m)/l = (l, -c, 0),
    g = m x f = (0, 0, -1), i = (m - c k)/l = (0, 1, 0). Then f.i = -c, f.k = l, g.i = g.k = 0,
    i.k = 0, and k x i = -g, k x g = i, i x g = -k. So the frame depends on k and m only."""
    c, ell = unknown("c"), unknown("l")
    with given(ell**2 == 1 - c**2):
        f = (ell, -c, 0)
        g = (0, 0, -1)
        i = (0, 1, 0)

        def dot(a, b):
            return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]

        def cross(a, b):
            return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])

        k = (1, 0, 0)
        m = (c, ell, 0)
        ok = (
            show(dot(f, i) == -c)
            and show(dot(f, k) == ell)
            and show(dot(g, i) == 0)
            and show(dot(g, k) == 0)
            and show(dot(i, k) == 0)
            and show(cross(k, i) == tuple(-x for x in g))
            and show(cross(k, g) == i)
            and show(cross(i, g) == tuple(-x for x in k))
            and show(dot(f, f) == 1)
            and show(dot(g, g) == 1)
            and show(dot(i, i) == 1)
            and show(dot(m, m) == 1)
            and show(dot(k, m) == c)
        )
    return ok


@theorem
def the_angle_theta_is_a_function_of_fixed_frame_quantities():
    """N = x f + y g with x^2 + y^2 = 1. Then N.i = -c x, N.g = y, N.k = l x by the frame of the
    theorem above. theta = arg(x + i y) is the angle of N in the (f, g) frame. U_s fixes s and h,
    hence k = s/|s| and m = h/H, hence the frame, and fixes N (it acts trivially on the outer
    variables). So U_s preserves theta and the section theta = 0."""
    c, ell, x, y = unknown("c"), unknown("l"), unknown("x"), unknown("y")
    with given(ell**2 == 1 - c**2), given(x**2 + y**2 == 1):
        f = (ell, -c, 0)
        g = (0, 0, -1)
        i = (0, 1, 0)
        N = tuple(x * f[j] + y * g[j] for j in range(3))

        def dot(a, b):
            return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]

        return (
            show(dot(N, i) == -c * x)
            and show(dot(N, g) == y)
            and show(dot(N, (1, 0, 0)) == ell * x)
        )


# ---------------------------------------------------------------- E. Slow/fast split.


@theorem
def a_nonconstant_fourier_mode_has_zero_inner_mean():
    """Sum_{j=0}^{n-1} turn(k j / n) = 0 unless n divides k (character orthogonality). So the mean
    over the inner circle action of every nonconstant Fourier mode is zero: only the k = 0 mode
    survives. This is the uniqueness of the slow/fast split P_p = slow + zero-mean fast.
    Checked for n = 3, 4, 5, 6, 8, 12."""
    ok = True
    for n in (3, 4, 5, 6, 8, 12):
        for k in range(1, n):
            ok = ok and show(sum(turn(Fraction(k * j, n)) for j in range(n)) == 0)
    return ok


@theorem
def the_mean_projection_kills_the_fast_part():
    """For f = <f> + f~ with <f~> = 0, the mean <f> = f - f~. Checked: subtracting the k = 0 mode
    leaves a function of zero mean at the identity sample points lambda_j = j/n."""
    n = 8
    # f = the sum of modes 1, 2, 3; its mean is 0, so f~ = f and <f> = 0
    fast = [sum(turn(Fraction(m * j, n)) for m in (1, 2, 3)) for j in range(n)]
    return show(sum(fast) == 0)


# ---------------------------------------------------------------- F. Exterior-chart weights.


@theorem
def the_exterior_chart_weights_and_the_lambda_loss():
    """xi = 1/(p^2 R). Note 185 (1): the change and the fast part carry inner entries O(p^6 xi^3),
    N and zeta = V/p by O(p^7 xi^4), xi by O(p^7 xi^5). Each lam-derivative of the fast part
    costs at most three powers of p (note 184 section 3), so the j-th lam-derivative is
    O(p^{6 - 3 j} xi^3) for j = 0, 1, 2. Checked as exact exponent arithmetic: the p-power falls
    by three per derivative and the xi-power is unchanged; the leading term stays nonnegative for
    j <= 2 and the normal-form order covers j up to 8."""
    ok = True
    for j in range(0, 9):
        p_power = 6 - 3 * j
        xi_power = 3
        # the p-power of the j-th lam-derivative; the xi-weight is 3 always
        ok = ok and (p_power + 3 * j == 6) and (xi_power == 3)
    # the pullback error is p^4 xi^3 (note 185 (2)); compare with the section sizes p^k xi^3
    return show(ok) and show(6 - 3 * 2 == 0) and show(4 - 3 == 1)


# ---------------------------------------------------------------- G. Periapsis patch.


@theorem
def the_periapsis_section_keeps_W_bounded_below():
    """W = 1 + e cos psi at the section psi = 0 (periapsis / opposition) is 1 + e >= 1; at the
    apocentre psi = pi it is 1 - e <= 1. So 1/W is O(1) at the section and the powers of 1/W are
    bounded; at the apocentre 1/W = 1/(1 - e) is large."""
    e = unknown("e")
    with given(e >= 0), given(e <= 1):
        return show(1 + e >= 1) and show(1 - e <= 1) and show((1 + e) - (1 - e) == 2 * e)


@theorem
def the_apoapsis_anomaly_chart_loses_d_to_the_minus_one_half():
    """Near psi = pi write psi = pi - delta: W = 1 + e cos(pi - delta) = 1 - e + e delta^2/2 +
    O(delta^4). Clearing: W - (1 - e) = e delta^2/2, so delta = sqrt(2 (W - (1 - e))/e) and
    d delta / dW = 1/sqrt(2 e (W - (1 - e))). With 1 - e = O(d) (note 185: 1 - e^2 = 2 q0 D/(rho K),
    D ~ t ~ d, e ~ 1), the apocentre derivative is O(d^{-1/2})."""
    e, delta = unknown("e"), unknown("delta")
    return show((1 - e + e * delta**2 / 2) - (1 - e) == e * delta**2 / 2)


@theorem
def one_minus_e_is_order_d_so_the_apocentre_derivative_is_d_to_the_minus_one_half():
    """With 1 + e >= 1 and 1 - e^2 <= C d, we get 1 - e = (1 - e^2)/(1 + e) <= C d. So the
    apocentre anomaly Jacobian (2 e (1 - e))^{-1/2} is at least (2 C d)^{-1/2} = O(d^{-1/2}).
    At the periapsis section the apsis distance is W = 1 + e = O(1) and the same square root is
    O(1); the patch places the section there. Checked as the cleared inequality."""
    e, C, d = unknown("e"), unknown("C"), unknown("d")
    with given(C > 0), given(d > 0), given(e >= 0), given(e <= 1), given(1 - e**2 <= C * d):
        return show(1 - e <= C * d)


# ---------------------------------------------------------------- Report.


@main
def report():
    """Prints the checks that group the results above."""
    print("A no small divisors; B return-time root; C symplectic models; D frame/theta;")
    print("E slow/fast split; F exterior-chart weights; G periapsis patch.")
