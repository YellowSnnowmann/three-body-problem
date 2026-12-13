"""Scalar steps of r3-k9-uc-uc-kick-formula-and-sign (see the markdown beside it).

Joins by reading (no program here checks them; each is a named sorry or a plain `given`):
 (J1) Units and symbols of note 95 sec 1, as in r2-g6b-low-spin-plunge-Uc: G(m1+m2) = 1, K = 1 + gamma,
      E = eps + rho B - Psi conserved, P = H^2/K, outer pericentre r_p = P/2 on a near-parabola.
 (J2) The first-order energy-change integral for the quadrupole tide, and the parabola parametrisation
      R = r_p (1 + eta^2), t = tau (eta + eta^3/3), tau^2 = 2 r_p^3 / K. Hand derivation in the markdown.
 (J3) Heggie 1975, Roy and Haddow 2003, Petrosky and Broucke: quoted, NOT read; nothing rests on them.
 (J4) The step from the first-order formula to the real three-body orbit is a named sorry (part 4).
Run with --sorries to list every step that is not shown.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Part 1. The nearest singularity: where the exponent 2/3 and the power P^(3/2) come from.
# On the imaginary axis eta = i y, e^{i w t} = exp(-w tau (y - y^3/3)). The rate phi(y) = y - y^3/3
# has its maximum 2/3 at y = 1, which is also the pole of the integrand (the singularity of the fall).
# ---------------------------------------------------------------------------


@theorem
def decay_rate_on_the_imaginary_axis_is_at_most_two_thirds():
    """2/3 - (y - y^3/3) = (1-y)^2 (y+2)/3 >= 0 for y >= 0: the rate is largest at y = 1, where it is 2/3."""
    y = unknown("y")
    with given(y >= 0, example=[y == 1]):
        return all(
            [
                show(2 / 3 - (y - y * y * y / 3) == (1 - y) ** 2 * (y + 2) / 3),
                show((1 - y) ** 2 * (y + 2) / 3 >= 0, using=[(1 - y) ** 2]),
            ]
        )


@theorem
def exponent_is_P_three_halves_over_three_root_K():
    """With tau^2 = 2 r^3 / K and r = P/2: (2 tau / 3)^2 9 K = P^3. So the decay e^{-w 2 tau/3} is
    exp(-w P^(3/2) / (3 sqrt K)): c = w / (3 sqrt K) in the markdown."""
    tau, r, P, K = (unknown(s) for s in ("tau", "r", "P", "K"))
    with given(K > 0, P > 0, r == P / 2, tau * tau * K == 2 * r * r * r, example=[K == 2, P == 2, r == 1, tau == 1]):
        return show((2 * tau / 3) ** 2 * (9 * K) == P * P * P, using=[tau * tau * K, r])


@theorem
def prefactor_square_step():
    """A0 r^3 = tau w^3 and w^2 = n tau give A0^2 r^6 = n^3 tau^5."""
    tau, r, n, w, A0 = (unknown(s) for s in ("tau", "r", "n", "w", "A0"))
    with given(A0 * r ** 3 == tau * w ** 3, w * w == n * tau, example=[A0 == 1, r == 1, tau == 1, w == 1, n == 1]):
        return all(
            [
                show(A0 * A0 * r ** 6 == tau * tau * w ** 6, using=[A0 * r ** 3 + tau * w ** 3]),
                show(tau * tau * w ** 6 == n ** 3 * tau ** 5, using=[w ** 4 + n * tau * w * w + n * n * tau * tau]),
            ]
        )


@theorem
def prefactor_fourth_power_step():
    """From B = A0^2 r^6 = n^3 tau^5 and tau^2 K = 2 r^3: A0^4 r^12 K^5 = 32 n^6 r^15."""
    tau, r, n, K, B = (unknown(s) for s in ("tau", "r", "n", "K", "B"))
    with given(B == n ** 3 * tau ** 5, tau * tau * K == 2 * r ** 3, example=[B == 1, r == 1, tau == 1, K == 2, n == 1]):
        return show(B * B * K ** 5 == 32 * n ** 6 * r ** 15, using=[B + n ** 3 * tau ** 5, tau ** 8 * K ** 4 + 2 * r ** 3 * tau ** 6 * K ** 3 + 4 * r ** 6 * tau ** 4 * K ** 2 + 8 * r ** 9 * tau * tau * K + 16 * r ** 12])


@theorem
def prefactor_grows_like_P_three_quarters():
    """A0 = tau r^-3 x^(3/2) (x = n tau = w^2): A0^4 K^5 = 4 n^6 P^3 when r = P/2. So A(P) carries P^(3/4) beside
    the exponential: the m of the statement is 3/4 at first order. (Two algebra steps above, then the division.)"""
    A, r, P, n, K = (unknown(s) for s in ("A", "r", "P", "n", "K"))
    # A stands for A0^4.
    with given(r > 0, r == P / 2, A * r ** 12 * K ** 5 == 32 * n ** 6 * r ** 15, example=[A == 1, r == 1, P == 2, n == 1, K == 2]):
        return all(
            [
                show(A * K ** 5 == 32 * n ** 6 * r ** 15 / r ** 12, using=[r ** 12]),
                show(32 * n ** 6 * r ** 15 / r ** 12 == 4 * n ** 6 * P ** 3, using=[r]),
            ]
        )


# ---------------------------------------------------------------------------
# Part 2. Energy bookkeeping and the sign.
# ---------------------------------------------------------------------------


@theorem
def outer_kick_is_minus_inner_kick_over_rho():
    """E = eps + rho B - Psi conserved: rho (B1 - B0) = -(eps1 - eps0) + (Psi1 - Psi0). At two apocentres
    Psi is of order r^2/R^3, so rho delta(B) = -delta(eps) up to that. A kick delta(B) > 0 is a binary that tightens."""
    rho, B0, B1, e0, e1, p0, p1, E = (unknown(s) for s in ("rho", "B0", "B1", "e0", "e1", "p0", "p1", "E"))
    with given(
        e0 + rho * B0 - p0 == E, e1 + rho * B1 - p1 == E,
        example=[rho == 1, B0 == 1, B1 == 2, e0 == 1, e1 == 0, p0 == 1, p1 == 1, E == 1],
    ):
        return show(rho * (B1 - B0) == -(e1 - e0) + (p1 - p0), using=[e0 + rho * B0 - p0, e1 + rho * B1 - p1])


@theorem
def a_sinusoid_with_a_nonzero_coefficient_takes_both_signs():
    """f(phi) = a cos(phi) + b sin(phi) with (a, b) != 0. Put c^2 = a^2 + b^2, c > 0. At (cos, sin) = (a/c, b/c)
    f = c > 0, at the opposite point f = -c < 0. This is the 'both signs' of the lemma, once the first-order
    kick is a sinusoid (k = 1 harmonic dominates, markdown sec 4)."""
    a, b, c = (unknown(s) for s in ("a", "b", "c"))
    with given(c > 0, c * c == a * a + b * b, example=[a == 3, b == 4, c == 5]):
        return all(
            [
                show(a * (a / c) + b * (b / c) == c, using=[c * c]),
                show(a * (-a / c) + b * (-b / c) == -c, using=[c * c]),
                show((a / c) ** 2 + (b / c) ** 2 == 1, using=[c * c]),
            ]
        )


@theorem
def kick_beats_binding_and_overshoots_zero():
    """If A m >= |B| (m = max f > 0, f(phi) ranges over [-m, m]) and B < 0 then B + A m >= 0 and B - A m <= 2B < 0.
    By the intermediate value theorem some phase gives B' = B + A f in (-eta, 0) for any eta in (0, |B|]... here only the
    two ends are shown."""
    A, m, B = (unknown(s) for s in ("A", "m", "B"))
    with given(A > 0, m > 0, B < 0, A * m >= -B, example=[A == 1, m == 2, B == -1]):
        return all(
            [
                show(B + A * m >= 0, using=[A * m + B]),
                show(B - A * m <= 2 * B, using=[A * m + B]),
            ]
        )


@theorem
def threshold_between_kick_and_binding():
    """With A = a0 e^{-X} (X = c P^(3/2)) and |B| = K/S: A >= |B| iff a0 S >= K e^X. In the lemma's range
    X <= (1/2) ln S the kick beats the binding when a0 sqrt(S) >= K, the same threshold as r2-g6b sec 3.
    Here the algebra with Z = e^X: a0 S >= K Z  gives  a0 / Z >= K / S."""
    a0, S, K, Z = (unknown(s) for s in ("a0", "S", "K", "Z"))
    with given(a0 > 0, S > 0, K > 0, Z > 0, a0 * S >= K * Z, example=[a0 == 2, S == 4, K == 1, Z == 2]):
        return show(a0 / Z >= K / S, using=[a0 * S - K * Z])


# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# Part 4. Named steps that are not shown.
# ---------------------------------------------------------------------------


@theorem
def first_order_integral_asymptotics():
    """NOT shown (hand sketch in the markdown sec 4, float check to x = 40). With x = w tau:
    J(x) = int e^{i x (eta + eta^3/3)} (1 + i eta)^(-4) d eta = (4 sqrt(pi)/3) x^(3/2) e^{-2x/3} (1 + O(1/x)),
    and the same integral with (1 - i eta)^(-4) and w > 0 is O(x^(-1/2) e^{-2x/3})."""
    return sorry("steepest descent through the saddle eta = i that is also the pole: finite part of int v^-4 e^-v^2 dv = 4 sqrt(pi)/3")


@theorem
def first_hansen_coefficient_is_nonzero():
    """NOT shown (float: Y_1(e) in [-1.53, -0.15] on e in [0.05, 0.99], negative throughout).
    Y_1(e) = < (r/a)^2 e^{2 i theta} e^{-i l} >_l is nonzero for every e in (0, 1)."""
    return sorry("Y_1(e) < 0 for all e in (0,1), (r/a)^2 e^(2 i theta) Fourier coefficient at k = 1")


@theorem
def real_orbit_follows_the_first_order_formula_to_relative_error_o_one():
    """NOT shown, and not shown by anything in this repo or in the read literature. The true change of the
    osculating inner energy between two far apocentres equals the first-order integral times (1 + o(1)),
    uniformly in the inner phase, as P -> infinity. This is an exponential-asymptotics statement: the algebraic
    errors of any perturbation order are larger than the term itself. Needs complex-time analytic continuation of
    the true three-body flow to the strip |Im t| < 2 tau / 3 (1 - o(1)) with a bound there."""
    return sorry("lower bound with the right constant for an exponentially small energy change of the real orbit")


@theorem
def tide_terms_are_removed_by_measuring_at_apocentres():
    """NOT shown (a short hand estimate: at R >= S/2 the osculating inner energy differs from the adiabatic one by
    O(gamma r^2 / R^3) = O(S^-3), far below |B| rho ~ 1/S). Stated as a sorry until the bootstrap of
    r2-g6b `fall_tracks_kepler_to_first_pericentre` is available."""
    return sorry("algebraic tide terms at apocentre are O(S^-3), mean zero or not")
