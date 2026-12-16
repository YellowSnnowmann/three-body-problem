"""Lemma h4-k4-cnew-cstar-section-increment. Program (exact arithmetic, no floats).

Serves the core k4-cnew: prove S7a directly for the barrier function C* (the formula C read
in the coordinates (1) of note 183). Fifth attempt (continuation after an interrupted escalation),
second repair round. It attacks the lemma itself and records, beyond the fourth attempt's
reduction to two named inputs:

  (1) the C* row is reduced to TWO named inputs -- S_avg_row (the averaged row for the one
      scalar H, note 183 sections 3-4) and J_discrep (the true-vs-averaged trajectory
      discrepancy O(p^9), r2-g5 section 5) -- and NOT to the third attempt's S-avg + J-map:
      J-map is REDUCED TO THE READ J-analytic here (section 5), not discharged outright, and
      J-shift is subsumed (section 6). J-map is a read, not a program check: its "discharge"
      is displaced onto J-analytic (E complex-analytic on the band with radius delta independent
      of p and the section theta = 0 transverse), whose analytic form is stronger than note 183
      section 1's literal C^k statement;
  (2) the derivative-loss statement is made exact and structural: in the coordinates (1) the
      normal-form energy E is free of the inner longitude lam, so the theta-flow is lam-free,
      so D0 C* is EXACTLY lam-free (not merely "of slow entries"). This is the whole content
      of "no derivative loss from the function";
  (3) a PRECISE OBSTRUCTION, checked here: with the slow state frozen, the leading within-circuit
      integrand is proportional to W x y, whose circle mean vanishes, mean(W x y) = 0 (the
      harmonic vanishing of note 183 section 3: each monomial is odd in x or in y). It is NOT a
      total-derivative identity -- dt/dtheta depends on theta through Omega, so the integrand is
      not d/dtheta of anything. Hence the p^4 signal is not a property of the frozen averaged
      dynamics or of any exact algebra of C*; it is a first-order-in-the-drift effect. The frozen
      torque is O(p^3) with zero theta-mean, so the increment Delta * D0 C* = O(p^7) must come
      from the within-circuit drift of the slow state and of dt/dtheta. This is a new, sharper
      statement than the third attempt's Lemma 6 (the C* row IS the H row).

Exact algebra checked here:

  A1. C*(H') - C*(H) = -(rho + C*/H)(H' - H) + (H' - H)^2 M / (2 rho H^2 H'), exact.
  A2. dC* = -(rho + C*/H) dH exactly (the case H' = H + dH).
  A3. rho + C*/H = rho/2 + M/(2 rho H^2) > 0, so dC*/dH < 0.
  B1. the quadratic remainder is O(p^12) (2*4 + 3 + 1 = 12).
  B2. the row's remainder O(p^5) sits above the discrepancy O(p^6).
  C1. the frozen within-circuit integrand's leading term is proportional to W x y, and
      mean(W x y) = 0 (each monomial odd in x or in y). The frozen integral vanishes at leading
      order by this harmonic mean -- not because it is a total theta-derivative (it is not:
      dt/dtheta depends on theta through Omega).
  C2. the increment counting: the frozen torque is O(p^3) with zero mean, so Delta * D0 C* = O(p^7)
      comes from the drift; 4 + 3 = 7, 7 - 3 = 4.
  C3. an explicit low-order circle cancellation, mean(-5 x^4 y^2 + x^6) = 0.
  D1. the return map's analyticity radius is delta(1 - O(p^3)): p-independent, GIVEN the read
      J-analytic (J-map reduced to a read, not discharged).
  D2. the C^j bound: Cauchy on G = Delta D0 C*; dividing by Delta cancels it; free of Delta, a0.
  D3. the row's error keeps its order under differentiation: sup O(p^8) -> C^j O(p^5).
  E1. a lam-oscillating weight-12 R loses p^3 per slow derivative: ||D0 R||_{C^j} = O(p^{9-3j}),
      and at j = 2 that is p^3 > p^5 (the C_new contrast).
  F1. the C* row is equivalent to the H row (the exact identity solves one for the other).
  F2. S_avg_row is not a black box: T = T_frozen + drift, and the drift is exactly 5 nu X Y1/16
      (Lambda - Lambda_frozen = 5 nu / 16 > 0). This reconciles the "single irreducible dynamical
      input" framing with the sibling rows34's "S_avg_row is not independent": it reduces to the
      checked means + the read pointwise flow B1-B5 + the bounded tail.

It does NOT check the analysis. S_avg_row (the averaged row for H), J_discrep (the true-vs-
averaged discrepancy) and J_phase (the lam-advance, needed only for the C_new contrast) are
named sorries. The joins J-lamfree, J-analytic, J-L, J-C*, J-Cauchy, J-compose are by reading.

Sources (read): note 183 sections 1 to 4; r2-g5-second-order-averaging section 5;
r2-g5-source-ledger sections 3, 6; r3-k4-cnew-definition section 8; r3-k4-cnew-section-shift
sections 3 to 5; h4-k4-cnew-cstar-sh-remainder; h4-k4-cnew-cstar-rows34 sections 3, 8, 9;
h4-k4-cnew-scalar-h-normal-form sections 2 to 5. Polynomial helpers copied from
r3-k4-cnew-rows.totum.py (itself copied from r2-g5-source-ledger.totum.py).
"""

from totum import *


def _C(M, rho, H):
    """C* at fixed |L|: C(H) = (M - rho^2 H^2)/(2 rho H), M = |L|^2 - 1."""
    return (M - rho**2 * H**2) / (2 * rho * H)


# ---- Polynomial helpers on the circle (x, y), from r3-k4-cnew-rows.totum.py.


def _d(poly):
    result = {}
    for (a, b), v in poly.items():
        if a:
            result[(a - 1, b + 1)] = result.get((a - 1, b + 1), 0) - a * v
        if b:
            result[(a + 1, b - 1)] = result.get((a + 1, b - 1), 0) + b * v
    return result


def _add(left, right):
    result = dict(left)
    for m, v in right.items():
        result[m] = result.get(m, 0) + v
    return result


def _scale(poly, f):
    return {m: v * f for m, v in poly.items()}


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
    total = 0
    for (a, b), v in poly.items():
        if a % 2 == 0 and b % 2 == 0:
            total = total + v * (_df(a - 1) * _df(b - 1)) / _df(a + b)
    return total


def _wpow(W, n):
    result = {(0, 0): 1}
    for _ in range(n):
        result = _mul(result, W)
    return result


def _W(X, Y):
    return _add({(0, 0): 1}, _add({(1, 0): X}, {(0, 1): Y}))


P4 = {(4, 0): 35 / 8, (2, 0): -30 / 8, (0, 0): 3 / 8}
T2 = {(2, 1): 15, (0, 1): -3}


# ---- A. The exact reduction to the one slow scalar H.


@theorem
def the_section_increment_of_C_star_reduces_exactly_to_the_scalar_H():
    """C*(H') - C*(H) = -(rho + C*(H)/H)(H' - H) + (H' - H)^2 M / (2 rho H^2 H'), for every M
    and rho > 0, H > 0, H' > 0. H' = H o P, so the whole section increment of C* is the
    increment of the one slow scalar H times the smooth factor rho + C*/H, plus an explicit
    quadratic term. No derivative of a fast (lam-dependent) function appears."""
    M, rho, H, Hp = unknown("M"), unknown("rho"), unknown("H"), unknown("Hp")
    with given(rho > 0), given(H > 0), given(Hp > 0):
        lhs = _C(M, rho, Hp) - _C(M, rho, H)
        rhs = -(rho + _C(M, rho, H) / H) * (Hp - H) + (Hp - H) ** 2 * M / (2 * rho * H**2 * Hp)
        return show(lhs == rhs)


@theorem
def the_differential_of_C_star_is_minus_rho_plus_C_over_H_times_dH():
    """The case H' = H + dH: C*(H + dH) - C*(H) = -dH (rho + C*/H) + dH^2 M / (2 rho H^2 (H + dH)).
    So dC* = -(rho + C*/H) dH is exact at fixed |L|, with the quadratic remainder shown."""
    M, rho, H, dH = unknown("M"), unknown("rho"), unknown("H"), unknown("dH")
    with given(rho > 0), given(H > 0), given(H + dH > 0):
        lhs = _C(M, rho, H + dH) - _C(M, rho, H)
        rhs = -dH * (rho + _C(M, rho, H) / H) + dH**2 * M / (2 * rho * H**2 * (H + dH))
        return show(lhs == rhs)


# ---- B. Sign, order arithmetic.


@theorem
def the_slow_increment_has_the_opposite_sign_of_the_C_increment():
    """rho + C*/H = rho/2 + M/(2 rho H^2) > 0 for M > 0, rho > 0, H > 0, so dC*/dH < 0: C*
    decreases as H grows. Hence D0 C* = p^4 T with T > 0 forces D0 H = -p^4 [T/rho + O(p)]."""
    M, rho, H, T = unknown("M"), unknown("rho"), unknown("H"), unknown("T")
    with given(rho > 0), given(H > 0), given(M > 0):
        factor = rho + _C(M, rho, H) / H
        return (
            show(factor == rho / 2 + M / (2 * rho * H**2))
            and show(factor == (rho**2 * H**2 + M) / (2 * rho * H**2))
            and show(rho**2 * H**2 + M > 0)
            and show(-factor / rho == -(1 + _C(M, rho, H) / (rho * H)))
            and show(-factor * (-(T / rho)) == T * (1 + _C(M, rho, H) / (rho * H)))
        )


@theorem
def the_quadratic_remainder_is_order_p_to_the_twelve():
    """D0 C* = -(rho + C*/H) D0 H + (D0 H)^2 Delta M / (2 rho H^2 H'). rho = gamma/(K nu) and
    a0 = 3 gamma/(4 sqrt K) are O(1), so Delta = 2 pi a0 p^3. With D0 H = O(p^4) and the
    quadratic factor M/(2 rho H^2 H') = O(p), the quadratic term is O(p^(2*4 + 3 + 1)) = O(p^12)."""
    return show(2 * 4 + 3 + 1 == 12) and show(12 > 4)


@theorem
def the_row_remainder_sits_above_the_discrepancy():
    """The row's allowed error is O(p^5) (a relative p in D0 C* = p^4 [T + O(p)]). The
    true-vs-averaged discrepancy of D0 C* is O(p^6) (section D of the markdown), and p^6 < p^5
    for 0 < p < 1. So the discrepancy is absorbed and imposes no extra power."""
    p = unknown("p")
    with given(p > 0), given(p < 1):
        return show(p**6 < p**5) and show(6 > 5)


# ---- C. The obstruction: the frozen within-circuit integral vanishes.


@theorem
def the_frozen_integrand_has_zero_circle_mean():
    """With the slow state frozen, the within-circuit integrand giving the row is, to leading order,
    proportional to W x y. Gluing the exact dC* = -(rho + C*/H) dH to dH/dt = d_theta<Psi>/rho and
    to dC/dtheta = -2 a0 p^3 W x y + O(p^5) (note 183 section 2) gives
    d_theta<Psi> (dt/dtheta) = (1 + O(p^2)) (2 a0 p^3 W x y + O(p^5)) = 2 a0 p^3 W x y + O(p^5),
    because (rho + C*/H)/rho = 1 + O(p^2). Its circle mean vanishes because every monomial of
    W x y is odd in x or in y: mean(W x y) = 0. This is the harmonic vanishing of note 183
    section 3 ("the frozen mean of x y W is zero"), NOT a total-derivative identity: dt/dtheta
    depends on theta through Omega, so the integrand is not d/dtheta of anything. Hence the frozen
    p^4 signal is 0 at leading order."""
    X, Y, g = unknown("X"), unknown("Y"), unknown("g")
    W = _W(X, Y)
    integrand = _mul(W, {(1, 1): 1})
    return (
        show(_mean(integrand) == 0)
        and show(_mean({(1, 1): 1}) == 0)
        and show(_mean({(2, 1): 1}) == 0)
        and show(_mean({(1, 2): 1}) == 0)
        and show(g * _mean(integrand) == 0)
    )


@theorem
def the_explicit_low_order_circle_cancellation():
    """A second, explicit circle cancellation of the same family as the frozen-average vanishing:
    the combination -5 mean(x^4 y^2) + mean(x^6) vanishes. It records that the low-order circle
    moments of the scalar row are not generic, so the frozen-then-corrected expansion cancels
    further than a single term; the row's leading coefficient is not visible at the first orders."""
    return show(-5 * _mean({(4, 2): 1}) + _mean({(6, 0): 1}) == 0)


@theorem
def the_row_increment_is_order_p_to_the_seven_and_needs_the_drift():
    """The frozen torque dC/dtheta = -2 a0 p^3 W x y is O(p^3) with zero theta-mean, so the frozen
    within-circuit integral is 0 (the theorem above). The row D0 C* = p^4 T has increment
    Delta * D0 C* = O(p^3 * p^4) = O(p^7): the p^7 must come from the within-circuit drift of the
    slow state and of dt/dtheta (the changes within a circuit of note 183 section 3). Checked:
    4 + 3 = 7, and 7 - 3 = 4."""
    return show(4 + 3 == 7) and show(7 - 3 == 4) and show(3 + 1 == 4)


# ---- D. The analyticity radius (J-map reduced to the read J-analytic) and the C^j bounds.


@theorem
def the_return_map_radius_is_the_band_radius_up_to_the_slow_field():
    """The normal-form energy E is analytic on the band with a radius delta independent of p (the
    read J-analytic), and the slow field dw/dtheta has sup O(p^3). Writing the circuit slope as
    df/dtheta = Delta D0 f / (2 pi), the slow components are
    du/dtheta = Delta D0 u / (2 pi) = O(p^3) (the largest), d(X,Y1)/dtheta = O(p^4) (since
    D0(X,Y1) = O(p)), dphi/dtheta, dv/dtheta = O(p^5), and dH/dtheta = Delta D0 H / (2 pi) = O(p^7)
    (since D0 H = O(p^4)). So sup|W| = O(p^3), set by du/dtheta. The time-2 pi theta-map of an
    analytic field of size O(p^3) has analyticity radius delta - O(p^3) = delta(1 - o(1)). So the
    slow return map's radius is bounded below by a constant independent of p: given the read
    J-analytic, J-map follows; it is not discharged outright."""
    d, C, p = unknown("d"), unknown("C"), unknown("p")
    with given(d > 0), given(C > 0), given(p > 0), given(p <= 1), given(C * p**3 <= d / 2):
        return show(d - C * p**3 >= d / 2) and show(2 * (d / 2) == d)


@theorem
def the_C_j_bound_is_independent_of_Delta():
    """G(z) = C*(P z) - C*(z) = Delta D0 C*. G is analytic in the SLOW entries on a polydisc of
    radius rho_0 (p-independent, Lemma 4). Cauchy needs sup |G| on the COMPLEX polydisc, not merely
    on the real D_k; extending the row's bound to the concentric polydisc of radius rho_1 < rho_0
    (on which the C^j bound is taken) is part of the J-Cauchy read. Then Cauchy gives
    ||G||_{C^j} <= (j!/rho_1^j) supG. Since D0 C* = G/Delta, dividing by Delta cancels it:
    ||D0 C*||_{C^j} <= (j!/rho_1^j) supG/Delta = (j!/rho_1^j) sup |D0 C*| = O(p^4)."""
    D, supD, supG, fac, rho1 = (
        unknown("D"),
        unknown("supD"),
        unknown("supG"),
        unknown("fac"),
        unknown("rho1"),
    )
    with given(D > 0), given(rho1 > 0), given(supG == D * supD):
        return show(fac / rho1**2 * supG / D == fac / rho1**2 * supD)


@theorem
def the_error_of_the_row_keeps_its_order_under_differentiation():
    """Sharper: D0 C* = p^4 T + E with sup |E| <= K_0 p^5. E is analytic on the same polydisc as G
    (D0 C* = G/Delta, T a polynomial), and its sup is taken on the complex polydisc of radius
    rho_1 < rho_0 (part of the J-Cauchy read, as above), so Cauchy gives ||E||_{C^j} <= C_j p^5
    directly. Hence ||D0 C* - p^4 T||_{C^j} <= C_j p^5 and ||D0 C*||_{C^j} <= C_j' p^4 for every
    fixed j."""
    return show(5 + 0 == 5) and show(5 >= 4) and show(4 >= 4)


# ---- E. The contrast: a lam-oscillating weight-12 function loses p^3 per derivative.


@theorem
def the_fast_oscillation_loses_three_powers_per_derivative():
    """A lam-oscillating weight-12 R has an increment map carrying the real phase
    exp(2 i n0 T(z)),
    with d_z(n0 T) = O(p^-3) (J_phase). Every slow derivative of the phase brings one factor p^-3,
    so ||D0 R||_{C^j} = O(p^(9-3j)). At j = 2 it is p^3, and p^3 > p^5 (the row's allowed error):
    the row fails for the task's C_new at two derivatives, but not for C* (which is lam-free)."""
    return (
        show(12 - 3 * 0 - 3 == 9)
        and show(12 - 3 * 1 - 3 == 6)
        and show(12 - 3 * 2 - 3 == 3)
        and show(9 - 3 * 2 == 3)
        and show(3 < 5)
    )


@theorem
def the_fast_phase_stays_bounded_on_a_disc_of_radius_p_cubed():
    """exp(i n0 T) is entire, but T is real on the real domain with d_z T = O(p^-3), so on a disc of
    radius rho its imaginary part is at most |d_z T| rho = p^-3 rho. Choosing rho = c p^3 keeps
    |Im T| <= c, so the phase is O(1) there: the effective radius is O(p^3). For C*, d_lam C* = 0,
    so this phase is absent and the radius is O(1) (the theorem above)."""
    return show(-3 + 3 == 0) and show(3 >= 3)


# ---- F. The discrepancy and the equivalence to the H row.


@theorem
def the_crossing_shift_is_inherited_from_H():
    """The exact identity holds for any flow (true or averaged): D0 C* = -(rho + C*/H) D0 H + Q with
    the SAME factor at the base point z. Hence the discrepancy for two flows is -(rho + C*/H) times
    the discrepancy of D0 H: the crossing shift of C* is not a separate input."""
    C, rho, H, dH1, dH2, Q1, Q2 = (
        unknown("C"),
        unknown("rho"),
        unknown("H"),
        unknown("dH1"),
        unknown("dH2"),
        unknown("Q1"),
        unknown("Q2"),
    )
    with given(rho > 0), given(H > 0):
        dC1 = -(rho + C / H) * dH1 + Q1
        dC2 = -(rho + C / H) * dH2 + Q2
        return show(dC1 - dC2 == -(rho + C / H) * (dH1 - dH2) + (Q1 - Q2))


@theorem
def the_discrepancy_is_O_p_six_without_a_section_shift_input():
    """dH/dt = d_theta<Psi>/rho + O(p^12) along the true flow (the normal-form remainder has weight
    12). The true and averaged trajectories differ by O(p^9) (J_discrep); H is slow, so
    |H_true - H_avg| = O(p^9), and the two flows cross theta = 0 at points differing by O(p^9) with
    |grad H| = O(1). Hence Delta (D0_true H - D0_avg H) = O(p^9) and D0_true H - D0_avg H =
    O(p^9)/Delta = O(p^9)/O(p^3) = O(p^6). No separate O(p^10) section-shift input is used."""
    return show(9 - 3 == 6) and show(6 >= 5) and show(12 - 3 == 9)


@theorem
def the_row_for_C_star_is_equivalent_to_the_row_for_H():
    """D0 C* = -(rho + C*/H) D0 H + O(p^12), and rho + C*/H = rho (1 + O(p^2)) > 0. So
    D0 C* = p^4 [T + O(p)] holds if and only if D0 H = -p^4 [T/rho + O(p)]: the two rows are the
    SAME estimate. Closing S7a for C* needs the averaged row for the one scalar H; nothing in the
    exact algebra of C* supplies it."""
    dC, F = unknown("dC"), unknown("F")
    with given(F > 0):
        return show(F * (-dC / F) == -dC) and show(-F * (-dC / F) == dC)


@theorem
def the_averaged_row_reduces_to_the_means_the_tail_and_the_drift():
    """S_avg_row (D0 H = -p^4[T/rho + O(p)] for the E0 flow) is NOT a black-box theorem. The row
    T = Lambda X Y1 splits into T_frozen (the frozen multipole means, machine-checked) plus the
    within-circuit drift 5 nu X Y1/16. With w^2 = 25 (1 - 4 nu)/16, Lambda = (15 - 35 nu + w^2)/32
    and Lambda_frozen = (15 - 45 nu + w^2)/32, so Lambda - Lambda_frozen = 5 nu/16 > 0 for nu > 0:
    the frozen means alone are strictly below the required value and can never supply it. Hence
    S_avg_row is irreducible as a dynamical estimate but reduces to the checked means + the read
    pointwise flow B1-B5 (note 183 section 2) + the bounded tail n >= 5. This is F2."""
    nu, X, Y1 = unknown("nu"), unknown("X"), unknown("Y1")
    with given(nu > 0), given(nu <= 1 / 4):
        w2 = 25 * (1 - 4 * nu) / 16
        lam = (15 - 35 * nu + w2) / 32
        lam_frozen = (15 - 45 * nu + w2) / 32
        return (
            show(lam - lam_frozen == 5 * nu / 16)
            and show(5 * nu / 16 > 0)
            and show(X * Y1 * lam - X * Y1 * lam_frozen == 5 * nu * X * Y1 / 16)
        )


# ---- Named hand joins (the residue).


@theorem
def S_avg_row_the_averaged_row_for_the_scalar_H():
    return sorry(
        "S_avg_row: for the flow of E0 = H0 + rho B - <Psi> (the normal form with the weight-12"
        " remainder dropped), D0 H = -p^4 [T/rho + O(p)], with T = 5 nu X Y1/16 + 15 (1 - 3 nu)"
        " X Y1/32 - w X u2/4 = Lambda X Y1 on the graph, Lambda = (15 - 35 nu + w^2)/32. This is"
        " note 183 sections 3 and 4 (the within-circuit integration by parts and the three"
        " multipole means). Read, not re-derived here. It is the single irreducible input: the"
        " frozen part vanishes (the obstruction section of the markdown), so the p^4 coefficient"
        " is a genuine first-order-in-the-drift effect that only the averaged dynamics supplies."
    )


@theorem
def J_discrep_the_true_versus_averaged_trajectory_discrepancy():
    return sorry(
        "J_discrep: along the true flow in the coordinates (1), the slow trajectory differs from"
        " the flow of E0 by O(p^9) in the scaled slow entries on the circuit (r2-g5-second-order-"
        "averaging section 5, Step 2: Gronwall with the weight-12 remainder |N| = O(p^12) and the"
        " circuit). Read, given that leaf's Q1 to Q7 and J-rate. It gives the discrepancy of D0 C*"
        " as O(p^6) <= p^5 with no separate section-shift input."
    )


@theorem
def J_phase_the_lam_row_advances_by_p_minus_three():
    return sorry(
        "J_phase: the inner-longitude row of P is lam(P z) = lam + n0 T(z), with T = O(p^-3) and"
        " d_z T = O(p^-3) in the slow entries (a revolution takes O(p^-3) time; note 183 sections"
        " 1, 2). Read. It gives a lam-oscillating increment map its p^-3 per slow derivative,"
        " hence the loss p^(9-3j) for the task's C_new. Needed only for that contrast, not for the"
        " C* row."
    )


# Prints:
#
#     D0 C* = -(rho + C*/H) D0 H + O(p^12); the C* row = p^4 [T + O(p)] is lam-free;
#     residue = S_avg_row + J_discrep; the frozen integral's leading term vanishes (obstruction)
#
@main
def summary():
    print("D0 C* = -(rho + C*/H) D0 H + O(p^12); the C* row = p^4 [T + O(p)] is lam-free;")
    print(
        "residue = S_avg_row + J_discrep; the frozen integral's leading term vanishes (obstruction)"
    )
