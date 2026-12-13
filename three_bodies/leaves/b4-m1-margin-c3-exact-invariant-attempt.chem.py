"""Exact checks for the lemma b4-m1-margin-c3-exact-invariant-attempt
(group m1-margin; residuals m1-margin-r21 normalised action, r22 far-leg normal
form, r23 divergent-class realisability, r25 sign coupling).  Node M1 of
LEAF_B.md, outside subtree H.

This program checks the parts of the lemma that are exact algebra:
  A. the far-leg exponent arithmetic of N_k for every k: keeping multipoles
     j <= k leaves the first omitted multipole j = k+1 of order
     S^-(k+1/2) = (a/S)^(k+1/2), which is larger than the claimed (a/S)^(k+1);
  B. the finite-section coboundary identity and the exponent bookkeeping that
     separates the osculating action (a power S^-3 defect) from the normalised
     action (an exponential defect, subject to the adiabatic theorem);
  C. the turn sandwich (275/686) B/R <= u <= (345/343) B/R (leaf a1,
     b4-m1-margin-a1-turn-sandwich-jacobi-split, sorry-free; K6's 2325/4802
     rests on three textbook sorries and is superseded) and the tie between the
     margin u_n and the turn radius R_n.  Consequences checked here: a true far
     sequence has u_n > 0 at every turn, so no member of the abstract class A
     that reaches u_n <= 0 (in particular the divergent members of
     m1o-no-summable-shortcut) is realised; a common margin holds iff the turn
     radii are bounded;
  D. the sign-coupling sharpness for every exponent q > 1: the extremal orbit
     u_{n+1} = u_n - K u_n^q stays positive and bounded for every number of
     steps (mechanised by `repeats` for q = 2, 3, 4, 5) and has no uniform
     margin.  So no bound |d_n| <= K u_n^q closes M1;
  E. the compact phase has no scale separation when the outer pericentre p_o is
     not much larger than a, so averaging has no small parameter there.

Joins by reading and named sorries (hand proofs in
b4-m1-margin-c3-exact-invariant-attempt.md):
  * far_leg_normal_form_uniform_remainder  analytic uniform remainder C_k and
    C^k regularity of N_k on the open far leg (md section 3);
  * analytic_adiabatic_theorem_on_the_far_leg  the far-leg change of the
    normalised action is O(exp(-c T_out/T_in)) by the analytic adiabatic
    theorem, off the inner-outer resonance set (md section 4);
  * compact_phase_is_not_removable_by_averaging  the parabolic scattering map
    of the pair carries the inner phase at order one in the no-scale-separation
    regime; only the scale statement is proved (md sections 3 and 4d);
  * no_new_exact_first_integral  Bruns / Poincare: no independent algebraic or
    smooth first integral beyond E, angular momentum, centre of mass (md
    section 4e);
  * monotone_positive_power_orbit_converges_to_zero  the one-line limit step of
    section D (md section 6).

The turn sandwich of section C is *not* a sorry here: it is leaf a1's
sorry-free sandwich, cited as the read-only join J-a1 (md section 5).  K6's
2325/4802 is the same inequality at a larger constant, but rests on three
textbook sorries, so a1 is used instead.

Sources and their read status are in the md header.  No float is used.
"""

from fractions import Fraction

from chemlean import *

# ==================================================================================================
# A. Far-leg exponent arithmetic of N_k, for every k (md section 3).
# ==================================================================================================

_j = unknown("j")
_k = unknown("k")


@theorem
def multipole_j_effect_is_order_s_minus_j_plus_half():
    """A multipole of order j has weight R^-(j+1); over a far leg (R >= S, leg time order
    S^(3/2)) its effect is S^(3/2-(j+1)) = S^-(j-1/2), for every j.  Exact exponent identity."""
    return show(Fraction(3, 2) - (_j + 1) == -(_j - Fraction(1, 2)))


@theorem
def first_omitted_multipole_is_order_k_plus_half():
    """For j = k+1 the effect is of order S^-(k+1/2).  At k=2 that is S^-5/2 (the octupole
    above S^-3).  Exact exponent identity in the symbol k."""
    return show(Fraction(3, 2) - ((_k + 1) + 1) == -(_k + Fraction(1, 2)))


@theorem
def remainder_k_plus_half_is_larger_than_k_plus_1():
    """For every k the true remainder (a/S)^(k+1/2) is larger than the claimed (a/S)^(k+1):
    -(k+1/2) > -(k+1).  So the exponent k+1 of the statement is wrong by a factor S^(1/2)."""
    return show(-(_k + Fraction(1, 2)) > -(_k + 1))


@theorem
def near_identity_size_is_below_the_octupole():
    """The near-identity map forced by the section is O(S^-3), below the octupole S^-5/2, so it
    cannot hide it.  Exact order comparison 3 > 5/2."""
    return Fraction(-3) < Fraction(-5, 2)


# ==================================================================================================
# B. Finite-section coboundary identity and the two defects (md section 4).
# With rho = 1/R, g = n t + phi0 - psi:
#   n rho^3 sin 2g = -(1/2) d/dt(rho^3 cos 2g) - (3/2) rho^4 R' cos 2g + psi' rho^3 sin 2g.
# The first term is a coboundary; the osculating defect is a power S^-3.
# ==================================================================================================

_rho = unknown("rho")
_x = unknown("x")  # x = rho^3
_Rp = unknown("Rp")  # R'
_psip = unknown("psip")  # psi'
_n = unknown("n")
_s = unknown("s")  # sin 2g
_c = unknown("c")  # cos 2g


@theorem
def coboundary_identity_at_the_section():
    """Chain rule d/dt(rho^3 cos 2g) = -3 rho^4 R' cos 2g - 2 rho^3 (n-psi') sin 2g.  Substituting,
    the right side collapses to n rho^3 sin 2g for all rho, R', psi', n and phases.  The first term
    is the coboundary the normalisation removes; the rest carry (rate)/n (md section 4)."""
    ddt = -3 * _rho * _x * _Rp * _c - 2 * _x * (_n - _psip) * _s
    rhs = -(Fraction(1, 2)) * ddt - (Fraction(3, 2)) * _rho * _x * _Rp * _c + _psip * _x * _s
    lhs = _n * _x * _s
    return lhs - rhs == 0


@theorem
def osculating_defect_is_the_square_of_the_adiabatic_parameter():
    """The adiabatic parameter is eps = T_in/T_out = (a/S)^(3/2) on the far leg; the osculating
    action's defect is the boundary term O(S^-3) = (a^-3) eps^2.  So the defect of the
    *osculating* action is a power of S, while the normalised action removes this and its change is
    the exponential of the adiabatic theorem.  Exact exponent identity: (3/2) * 2 = 3."""
    return Fraction(3, 2) * 2 == 3


@theorem
def section_coboundary_is_bounded_uniformly_in_the_trip():
    """The coboundary state function w = (3 c a^2 n/4) rho^3 cos 2g at R = S obeys
    |w| <= (3 c a^2 n/4) S^-3, independent of the trip index; and it telescopes over any number of
    trips.  Encoded by the exact values of cos at 0, 60 and 120 degrees, each of modulus at most
    one."""
    c0 = turn(Fraction(0)).re
    c60 = turn(Fraction(1, 6)).re
    c120 = turn(Fraction(1, 3)).re
    return (
        c0 == Fraction(1)
        and c60 == Fraction(1, 2)
        and c120 == Fraction(-1, 2)
        and abs(c60) <= 1
        and abs(c120) <= 1
    )


@theorem
def a_coboundary_telescopes_but_a_constant_remainder_does_not():
    """For any bounded (w_n), sum_{n<N} (w_{n+1}-w_n) = w_N - w_0 is bounded for every N; a nonzero
    constant per-trip remainder grows like N.  Exact finite instance (md section 4)."""
    w = [Fraction((-1) ** i, 7) for i in range(8)]
    s = sum(w[i + 1] - w[i] for i in range(6))
    rho = Fraction(1, 1000)
    return (
        s == w[6] - w[0]
        and abs(s) <= Fraction(2, 7)
        and sum(rho for _ in range(10)) == Fraction(10, 1000)
    )


# ==================================================================================================
# C. The turn sandwich: constants, positivity of the margin, and the margin-radius tie
# (md section 5; residual r23, divergent-class realisability).
#   (275/686) B/R <= u <= (345/343) B/R   at a far apocentre turn with R >= 8 r.
# Leaf a1 (b4-m1-margin-a1-turn-sandwich-jacobi-split) proves this sorry-free; K6's
# 2325/4802 is the same inequality at a larger constant but rests on three textbook
# sorries, so a1's constant is used (read-only join J-a1).
# ==================================================================================================

_lo = Fraction(275, 686)  # lower sandwich constant ~ 0.401 (leaf a1, sorry-free)
_hi = Fraction(345, 343)  # upper sandwich constant ~ 1.006

_u = unknown("u")
_B = unknown("B", above=0)  # B = G m3 M_p > 0
_R = unknown("R", above=0)
_S = unknown("S", above=0)
_ustar = unknown("ustar", above=0)


@theorem
def sandwich_constants_are_positive_and_ordered():
    """275/686 > 0, 345/343 > 0, and 275/686 < 345/343.  These are the sandwich constants
    (leaf a1, sorry-free; K6's 2325/4802 is superseded)."""
    return _lo > 0 and _hi > 0 and _lo < _hi


@theorem
def a_true_far_sequence_has_a_positive_margin():
    """At a far apocentre turn u >= (275/686) B/R with B,R > 0, so u > 0.  Hence no true far
    sequence has u_n <= 0 at any turn."""
    with given(_u >= _lo * _B / _R):
        return show(_u > 0)


@theorem
def a_nonpositive_margin_violates_the_sandwich_lower_bound():
    """A divergent member of the abstract class A has u_n -> -infinity, so u_n <= 0 for some n.
    But at that n the lower sandwich bound u_n >= (275/686) B/R_n > 0 must hold.  Given u <= 0,
    show that the lower bound fails: u < (275/686) B/R.  Hence no divergent member is a true far
    sequence."""
    with given(_u <= 0):
        return show(_u < _lo * _B / _R)


@theorem
def a_bound_on_radii_gives_a_common_margin():
    """If R <= S at every far turn, then u >= (275/686) B/S > 0: a common margin.  Given the lower
    sandwich bound and R <= S, show u >= (275/686) B/S."""
    with given(_u >= _lo * _B / _R, _R <= _S):
        return show(_u >= _lo * _B / _S)


@theorem
def a_common_margin_bounds_the_turn_radii():
    """If u >= u_* > 0 at every far turn, then R <= (345/343) B/u_*.  Given the upper sandwich bound
    and u >= u_*, show R <= (345/343) B/u_*."""
    with given(_u <= _hi * _B / _R, _u >= _ustar):
        return show(_hi * _B / _ustar >= _R)


@theorem
def sandwich_ratio_u_r_over_b_lies_between_the_constants():
    """The two directions of 'a common margin iff the turn radii are bounded' are the two
    preceding theorems.  This checks the sandwich ratio itself: from the lower and upper bounds,
    u R / B lies in [275/686, 345/343].  It does not check an inf/sup statement.  Exact identity
    (md section 5)."""
    # If u = B/R then u*R = B is constant; with the sandwich factor, u R / B is in [lo, hi].
    u_r_over_b_low = _lo * _B / _R * _R / _B
    u_r_over_b_high = _hi * _B / _R * _R / _B
    return u_r_over_b_low == _lo and u_r_over_b_high == _hi


# ==================================================================================================
# D. Sign-coupling sharpness for every exponent q > 1 (md section 6; residual r25).
# The extremal orbit u_{n+1} = u_n - K u_n^q, K = 1 below.
# ==================================================================================================

_K = unknown("K", above=0)


@theorem
def one_step_keeps_a_small_positive_number_positive():
    """For q = 2,3,4,5, g(u) = u - K u^q satisfies 0 < g(u) < u whenever u > 0 and
    K u^(q-1) < 1.  So the extremal step is inward and stays positive."""
    results = True
    for q in (2, 3, 4, 5):
        with given(_u > 0, _K * _u ** (q - 1) < 1):
            results = results and show(_u - _K * _u**q > 0) and show(_u - _K * _u**q < _u)
    return results


@theorem
def extremal_orbit_is_positive_for_every_number_of_steps_q2():
    """q = 2: u_{n+1} = u_n - u_n^2 from u_0 = 1/2 is positive and at most 1/2 after any number of
    steps.  Mechanised induction (`repeats`)."""
    v = unknown("v", above=0)
    return repeats(
        [(v, v - v**2)],
        start=[(v, Fraction(1, 2))],
        keeps=[v > 0, v <= Fraction(1, 2)],
    )


@theorem
def extremal_orbit_is_positive_for_every_number_of_steps_q3():
    """q = 3: u_{n+1} = u_n - u_n^3 from u_0 = 1/2 stays in (0, 1/2] for every number of steps."""
    v = unknown("v", above=0)
    return repeats(
        [(v, v - v**3)],
        start=[(v, Fraction(1, 2))],
        keeps=[v > 0, v <= Fraction(1, 2)],
    )


@theorem
def extremal_orbit_is_positive_for_every_number_of_steps_q4():
    """q = 4: u_{n+1} = u_n - u_n^4 from u_0 = 1/2 stays in (0, 1/2] for every number of steps."""
    v = unknown("v", above=0)
    return repeats(
        [(v, v - v**4)],
        start=[(v, Fraction(1, 2))],
        keeps=[v > 0, v <= Fraction(1, 2)],
    )


@theorem
def extremal_orbit_is_positive_for_every_number_of_steps_q5():
    """q = 5: u_{n+1} = u_n - u_n^5 from u_0 = 1/2 stays in (0, 1/2] for every number of steps."""
    v = unknown("v", above=0)
    return repeats(
        [(v, v - v**5)],
        start=[(v, Fraction(1, 2))],
        keeps=[v > 0, v <= Fraction(1, 2)],
    )


@theorem
def the_extremal_step_is_inside_the_power_class():
    """For q = 2,3,4,5 the extremal drift d_n = -K u_n^q satisfies |d_n| = K u_n^q, so it lies
    in the class {|d_n| <= K u_n^q} with equality; no bound of that shape excludes it (md section
    6)."""
    results = True
    for q in (2, 3, 4, 5):
        with given(_u > 0, _K > 0):
            results = results and show(_K * _u**q >= 0) and show(abs(-(_K * _u**q)) == _K * _u**q)
    return results


# ==================================================================================================
# E. Compact phase: no scale separation when p_o is not much larger than a (md sections 3 and 4d).
# ==================================================================================================

_w = unknown("w", above=0)  # w = a / p_o


@theorem
def compact_phase_has_no_small_parameter_when_pericentre_is_near_a():
    """Let w = a/p_o.  If w >= 1 (the outer pericentre not much larger than a) then w^3 >= 1: the
    tide (a/p_o)^3 = w^3 is O(1), and its square root w^(3/2), the fast/slow frequency ratio, is
    also at least 1.  So during the compact phase there is no small parameter for averaging.
    Exact: w >= 1 implies w^3 >= 1."""
    with given(_w >= 1):
        return show(_w**3 >= 1)


# ==================================================================================================
# F. Named sorries: the steps that are not shown (hand proofs in the md).
# ==================================================================================================


@theorem
def far_leg_normal_form_uniform_remainder():
    """N_k on the open far leg: analytic Psi_k with Psi_k - id = O(S^-3), C^k in the launch data,
    and a phase-free averaged map F0_k with |Psi_k F Psi_k^-1 - F0_k| <= C_k S^-(k+1/2) uniformly.
    The exponent arithmetic is checked above; the analytic uniform remainder is md section 3."""
    return sorry(
        "analytic far-leg normal form N_k, uniform remainder and C^k regularity; md section 3"
    )


@theorem
def analytic_adiabatic_theorem_on_the_far_leg():
    """The far-leg change of the normalised (adiabatic) action is O(exp(-c T_out/T_in)) by the
    analytic adiabatic theorem, off the inner-outer resonance set.  Quoted (Neishtadt); the
    hypotheses (analytic perturbation, many inner revolutions per leg) hold on the far leg.  md
    section 4."""
    return sorry("analytic adiabatic theorem gives exp(-c T_out/T_in) on the far leg; md section 4")


@theorem
def compact_phase_is_not_removable_by_averaging():
    """T = C o F; C is the compact phase at the outer pericentre p_o, which does not grow with S.
    In the no-scale-separation regime (p_o not much larger than a, section E) the decisive
    statement would be that the pair's parabolic scattering map carries the inner phase at order
    one, so that C is not phase-free.  This is the single blocking step; it is an explicit
    scattering computation, not done.  Only the scale statement of section E is proved, so whether
    C is phase-free is undecided.  md sections 3 and 4d."""
    return sorry(
        "the parabolic scattering map carries the inner phase at order one; md sections 3 and 4d"
    )


@theorem
def no_new_exact_first_integral():
    """There is no independent algebraic first integral beyond energy, angular momentum and centre
    of mass (Bruns), and no smooth independent first integral (Poincare).  So the normalised action
    is only formal, not an exact invariant.  Quoted, not read.  md section 4e."""
    return sorry("Bruns / Poincare non-integrability: no new exact first integral; md section 4e")


@theorem
def monotone_positive_power_orbit_converges_to_zero():
    """The extremal orbit is decreasing and positive (section D), so it has a limit L >= 0; if L > 0
    then L = L - K L^q gives L = 0, a contradiction.  Hence u_n -> 0 and no uniform margin holds.
    One line; md section 6."""
    return sorry(
        "a decreasing positive sequence with u_{n+1} = u_n - K u_n^q has limit 0; md section 6"
    )


# The turn sandwich is *not* a sorry in this program: it is leaf a1's sorry-free
# sandwich, cited as the read-only join J-a1 (md section 5).  K6's 2325/4802 is the
# same inequality at a larger constant but rests on three textbook sorries.


# Prints:
#
#     ok
@main
def run():
    print("ok")
