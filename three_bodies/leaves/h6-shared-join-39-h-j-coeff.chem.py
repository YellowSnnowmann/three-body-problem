"""Exact checks for the shared join h6-shared-join-39-h-j-coeff (see the .md beside this file).

The cluster is two definitional facts of the polar chart of note 183 (1), used by
h4-k4-cnew-physical-per-circuit-impossible in its sections 1, 2 and 6:

  (S1)  sigma := nu sqrt(K) / (2 gamma),  hence  2 gamma sigma = nu sqrt(K);
  (S2)  v := (C - sigma p)/p^2 with sigma p constant across a circuit, and
        D0 X := (X_1 - X_0)/Delta, hence  D0 v = D0 C / p^2.

Both are exact coefficient algebra. The program checks, for every case (unknowns, no floats):

  1. `2 gamma sigma = nu sqrt(K)` and `gamma sigma = nu sqrt(K)/2` from the definition of sigma
     (`two_gamma_sigma_is_nu_sqrt_K`);
  2. the normal-form coefficient `(3/4) gamma sigma W^3 = (3/8) nu sqrt(K) W^3` that the
     consumer's section 2 reads off with `2 gamma sigma = nu sqrt K`
     (`the_normal_form_coefficient_is_three_eighths_nu_sqrt_K_W_cubed`);
  3. the static difference `v_old - v* = (C_old - C*)/p^2` when both v's subtract the same
     `sigma p` (`the_static_difference_of_v_is_the_difference_of_C_over_p_squared`), the
     consumer's section 6;
  4. the per-circuit identity `D0 v = D0 C / p^2` for an arbitrary section quantity C and an
     arbitrary positive section spacing Delta
     (`the_D0_increment_of_v_is_the_D0_increment_of_C_over_p_squared`), the consumer's (2.3);
  5. the linearity of D0 that the same definition gives,
     `D0 C_old - D0 C* = D0 (C_old - C*)`
     (`the_D0_increment_of_a_difference_is_the_difference_of_the_D0_increments`), the
     consumer's (2.2) and section 8.

The spacing is `Delta = 2 pi a0 p^3` with `a0 > 0` in the consumer. Nothing here needs the value
of `Delta` or of `pi`: the identity holds for every positive `Delta`, so substituting the
consumer's `Delta` is a definitional unfolding done by reading, and `pi` (inexact in chemlean)
never enters the arithmetic. There is no sorry, no read join and no open reduction.
"""

from chemlean import *

# ---- 1. sigma: the definition and its linear form ----------------------------------------------


@theorem
def two_gamma_sigma_is_nu_sqrt_K():
    """sigma := nu sqrt(K)/(2 gamma) with K > 0, gamma > 0. Then 2 gamma sigma = nu sqrt(K)
    and gamma sigma = nu sqrt(K)/2. This is the consumer's section 2 "using 2 gamma sigma =
    nu sqrt K", and its section 1 definition of sigma."""
    K, gamma, nu = unknown("K"), unknown("gamma"), unknown("nu")
    with given(K > 0, gamma > 0, nu > 0):
        sigma = nu * sqrt(K) / (2 * gamma)
        return show(2 * gamma * sigma == nu * sqrt(K)) and show(gamma * sigma == nu * sqrt(K) / 2)


@theorem
def the_normal_form_coefficient_is_three_eighths_nu_sqrt_K_W_cubed():
    """(3/4) gamma sigma W^3 = (3/8) nu sqrt(K) W^3, using 2 gamma sigma = nu sqrt K.

    This is the consumer's section 2 normal-form route: with P0 = gamma p^6 W^3 and c = sigma p,
    (3/4) P0 c = (3/4) gamma sigma W^3 p^7 = (3 nu sqrt K/8) W^3 p^7. W is any real."""
    K, gamma, nu, W = unknown("K"), unknown("gamma"), unknown("nu"), unknown("W")
    with given(K > 0, gamma > 0, nu > 0):
        sigma = nu * sqrt(K) / (2 * gamma)
        return show((3 / 4) * gamma * sigma * W**3 == (3 / 8) * nu * sqrt(K) * W**3)


# ---- 2. v: the static difference and the per-circuit increment ---------------------------------


@theorem
def the_static_difference_of_v_is_the_difference_of_C_over_p_squared():
    """v_old - v* = (C_old - C*)/p^2 when v_old = (C_old - sigma p)/p^2 and
    v* = (C* - sigma p)/p^2 subtract the same sigma p. This is the consumer's section 6, and
    the "delta divided by p^2" of its section 8.

    sp_old and sp_star are the values of sigma p at the two quantities; the hypothesis
    sp_old == sp_star is exactly "sigma p is constant". p > 0 so the division is legal."""
    p, sp_old, sp_star, C_old, C_star = (
        unknown("p"),
        unknown("sp_old"),
        unknown("sp_star"),
        unknown("C_old"),
        unknown("C_star"),
    )
    with given(p > 0, sp_old == sp_star):
        v_old = (C_old - sp_old) / p**2
        v_star = (C_star - sp_star) / p**2
        return show(v_old - v_star == (C_old - C_star) / p**2)


@theorem
def the_D0_increment_of_v_is_the_D0_increment_of_C_over_p_squared():
    """D0 v = D0 C / p^2, where D0 X = (X_1 - X_0)/Delta and v = (C - sigma p)/p^2 with sigma p
    the same at the two consecutive sections.

    Proof by unfolding. D0 v = (v_1 - v_0)/Delta, and step 3 gives
    v_1 - v_0 = (C_1 - C_0)/p^2; dividing by Delta and moving the constant p^-2 through the
    quotient gives D0 v = ((C_1 - C_0)/Delta)/p^2 = D0 C / p^2. Delta > 0 is any positive
    spacing, in particular the consumer's Delta = 2 pi a0 p^3."""
    p, Delta, sp0, sp1, C0, C1 = (
        unknown("p"),
        unknown("Delta"),
        unknown("sp0"),
        unknown("sp1"),
        unknown("C0"),
        unknown("C1"),
    )
    with given(p > 0, Delta > 0, sp0 == sp1):
        v0 = (C0 - sp0) / p**2
        v1 = (C1 - sp1) / p**2
        D0_C = (C1 - C0) / Delta
        D0_v = (v1 - v0) / Delta
        return show(D0_v == D0_C / p**2)


@theorem
def the_D0_increment_of_a_difference_is_the_difference_of_the_D0_increments():
    """D0 C_old - D0 C* = D0 (C_old - C*) for D0 X = (X_1 - X_0)/Delta.

    This is the linearity the consumer's (2.2) uses to write
    D0 C_old - D0 C* = (delta_1 - delta_0)/Delta with delta = C_old - C*, and section 8 sums."""
    Delta, C_old0, C_old1, C_star0, C_star1 = (
        unknown("Delta"),
        unknown("C_old0"),
        unknown("C_old1"),
        unknown("C_star0"),
        unknown("C_star1"),
    )
    with given(Delta > 0):
        D0_old = (C_old1 - C_old0) / Delta
        D0_star = (C_star1 - C_star0) / Delta
        D0_difference = ((C_old1 - C_star1) - (C_old0 - C_star0)) / Delta
        return show(D0_old - D0_star == D0_difference)


@main
def run():
    print(
        "shared join 39: sigma = nu sqrt(K)/(2 gamma), (3/4) gamma sigma = (3/8) nu sqrt(K),"
        " v_old - v* = (C_old - C*)/p^2, D0 v = D0 C/p^2, and D0 C_old - D0 C* = D0(C_old - C*)"
    )
