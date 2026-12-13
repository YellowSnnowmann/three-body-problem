"""Lemma r2-g10-textbook-validated-enclosure-width: the discrete core, by induction.

What this program shows (all exact, no floats):

  1. `discrete_gronwall_by_induction`: if w_{k+1} <= (1 + lh) w_k + b, with lh = lambda h >= 0 and
     b >= 0, and Q_k is any row with Q_0 = 1 and Q_{k+1} = E Q_k where E >= 1 + lh, then
     w_k <= Q_k (w_0 + k b) for every k. Proved by chemlean's `repeats`.
     With E = exp(lambda h) this is w_N <= exp(lambda T)(w_0 + N b), and with b = C h^(p+1) + eps it
     is the summed form of the lemma: exp(lambda T)(delta + N eps + C h^p T).
  2. `bootstrap_step_keeps_the_a_priori_bound`: one step of the quadratic (mean value form) recursion
     w' <= (1 + lh + kappa w) w + b, under w <= rho, stays in the bound with E >= 1 + lh + kappa rho.
  3. `rounding_alone_forces_n_eps`: if each step widens by at least e, the width after n steps is at
     least w_0 + n e. So n eps = T eps / h must tend to 0: the literal "(delta, eps, h) -> 0" is
     not enough.

Joins by reading, checked by no program here (the markdown lists all of them, J1 to J7):
- J1. The step enclosure obeys the width recursion (S2 of the markdown). Named sorry.
- J2. A priori enclosure exists for small h (Picard, S0). Named sorry.
- J3. Taylor remainder lies in the hull of f^[p+1] over the a priori box (S1). Named sorry.
- J4. E^N = exp(lambda T) for E = exp(lambda h), N h = T, and E >= 1 + lambda h. Textbook.
- J5. The induction of theorem 2 over k, with the guard Q_k (w_0 + k b) <= rho for k <= N, is by
  reading: monotone in k, so the guard at k = N is enough. Theorem 2 is one step only.
- J6. The epsilon-delta choice of h0, rho, theta in the markdown (Theorem 3).
- No source was read. Lohner, Makino-Berz, Tucker, Neumaier are recalled from memory, not read.
- A float run is not used anywhere in this file.
"""

from chemlean import *

w, w0, b, lh, E, Q, n, s = [unknown(x) for x in ("w", "w0", "b", "lh", "E", "Q", "n", "s")]


@theorem
def discrete_gronwall_by_induction():
    """w' = (1+lh) w + b - s with 0 <= s <= (1+lh) w + b (so w' >= 0): w_k <= Q_k (w0 + k b)."""
    with given(lh >= 0, b >= 0, w0 >= 0, E >= 1 + lh):
        return repeats(
            [(w, (1 + lh) * w + b - s), (Q, E * Q), (n, n + 1)],
            start=[(w, w0), (Q, 1), (n, 0)],
            keeps=[w >= 0, Q >= 1, n >= 0, w <= Q * (w0 + n * b)],
            new=[s],
            each=[s >= 0, s <= (1 + lh) * w + b],
        )


kap, rho = unknown("kap"), unknown("rho")
w1 = unknown("w1")


@theorem
def bootstrap_step_keeps_the_a_priori_bound():
    """One step of w' <= (1 + lh + kap w) w + b, given w <= rho and the bound at k, gives it at k+1."""
    with given(
        lh >= 0,
        kap >= 0,
        b >= 0,
        w0 >= 0,
        Q >= 1,
        n >= 0,
        w >= 0,
        E >= 1 + lh + kap * rho,
        w <= rho,
        w <= Q * (w0 + n * b),
        w1 >= 0,
        w1 <= (1 + lh + kap * w) * w + b,
        example=[lh == 0, kap == 0, b == 0, w0 == 0, Q == 1, n == 0, w == 0, E == 1, rho == 0, w1 == 0],
    ):
        return show(w1 <= (E * Q) * (w0 + (n + 1) * b))


e, wn = unknown("e"), unknown("wn")


@theorem
def rounding_alone_forces_n_eps():
    """If every step widens by at least e >= 0, then wn >= w0 + n e: n eps must tend to 0."""
    with given(e >= 0, w0 >= 0):
        return repeats(
            [(wn, wn + e + s), (n, n + 1)],
            start=[(wn, w0), (n, 0)],
            keeps=[wn >= w0 + n * e],
            new=[s],
            each=[s >= 0],
        )


@theorem
def step_width_recursion_of_the_mean_value_form():
    """S2: width(S_h(X)) <= (1 + (L + C2 h) h + K h w) w + C h^(p+1) + eps. Hand proof in the md."""
    return sorry("step_width_recursion_of_the_mean_value_form")


@theorem
def a_priori_enclosure_exists_for_small_h():
    """S0: for X within rho of the trajectory and h M <= r/2 the Picard box X + [0,h][-M,M] works."""
    return sorry("a_priori_enclosure_exists_for_small_h")


@theorem
def taylor_remainder_lies_in_the_hull_of_the_next_coefficient():
    """S1: phi_h(x) - Phi_p(x) = h^(p+1) times an average of f^[p+1] over the flow arc. Textbook."""
    return sorry("taylor_remainder_lies_in_the_hull_of_the_next_coefficient")


@theorem
def power_of_the_growth_factor_is_exp_lambda_T():
    """J4: E = exp(lambda h) >= 1 + lambda h and E^N = exp(lambda T) when N h = T. Textbook."""
    return sorry("power_of_the_growth_factor_is_exp_lambda_T")
