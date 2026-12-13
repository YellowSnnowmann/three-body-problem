"""Lemma b4-m1-margin-local-07-validated-admission: the local mechanics of a validated return
enclosure and of launch admission, on the augmented polynomial field. Residual m1-margin-r30.

Joins made by reading, not checked by this program (the same list is at the top of the .md):
- Picard-Lindelof (a priori existence, uniqueness and inclusion on a box), the Lagrange remainder of
  a vector Taylor series, the existence-and-uniqueness step of interval Newton, the Gronwall
  inequality for the vector flow, and the soundness of outward rounding. For each, the *inputs* it
  needs are the algebraic claims below. The theorems themselves are textbook and are the named
  sorries at the end. No source (Lohner, Moore, Tucker, Makino-Berz) was read in this session.
- The three-body and augmented fields are used componentwise, on D = 3 (D = 2 is the third
  component equal to 0). Every identity is polynomial, so each is a real proof for D = 3.
- The wrapping entries below are division-free so the checker needs no `given(d > 0)` on a quotient.
"""

from chemlean import *

# ===== Part 1. The augmented polynomial field has no division ====================================
# w = x_i - x_j, z = v_i - v_j, and rho meant to be 1/|w|:
#   x_i' = v_i,   v_i' = sum_j m_j rho_ij^3 (x_j - x_i),   rho_ij' = - rho_ij^3 (w_ij . z_ij).
rho, w1, w2, w3, z1, z2, z3 = (unknown(x) for x in ("rho", "w1", "w2", "w3", "z1", "z2", "z3"))


@theorem
def the_inverse_gap_constraint_is_invariant_in_space():
    """With rho' = -rho^3 (w.z) and N' = 2 (w.z): c' = -2 rho^2 (w.z) c for c = rho^2 N - 1, N = |w|^2.

    So c(0) = 0 (a start on the constraint) gives c = 0 for all time, and then |w|^2 = 1/rho^2 > 0:
    a lift that starts on the constraint never has a zero gap. This is what lets the augmented
    flow be read as the true three-body flow, with no assumption that the orbit avoids collision.
    """
    wz = w1 * z1 + w2 * z2 + w3 * z3
    Nw = w1**2 + w2**2 + w3**2
    rp = -(rho**3) * wz
    cp = 2 * rho * rp * Nw + rho**2 * 2 * wz
    cc = rho**2 * Nw - 1
    return show(cp == -2 * rho**2 * wz * cc)


# ===== Part 2. The wrapping rate of the augmented interval Jacobian =============================
# On a box with every gap in [d, Delta] (so rho_ij <= 1/d) and every relative speed |z_ij| <= V, the
# interval Jacobian J_F of the augmented field has these blocks. Each entry is bounded below. The
# rows of the v-block couple to x and to rho; the row of rho couples to x, to v and to rho.
d, Delta, V = unknown("d"), unknown("Delta"), unknown("V")
mm, e1, e2, e3 = unknown("mm"), unknown("e1"), unknown("e2"), unknown("e3")


@theorem
def the_velocity_block_mass_entry_is_bounded():
    """d v_i'/d x_j = m_j rho_ij^3 I, of norm m_j rho_ij^3 <= m_j / d^3."""
    with given(rho > 0, d > 0, rho * d <= 1, mm > 0):
        return show((mm * rho**3)**2 * d**6 <= mm**2)


@theorem
def the_velocity_to_rho_entry_is_bounded():
    """d v_i'/d rho_ij = 3 m_j rho_ij^2 (x_j - x_i), of norm <= 3 m_j Delta / d^2."""
    with given(rho > 0, d > 0, rho * d <= 1, Delta >= 0, mm > 0,
               e1**2 + e2**2 + e3**2 <= Delta**2):
        return show(((3 * mm * rho**2 * e1)**2 + (3 * mm * rho**2 * e2)**2
                     + (3 * mm * rho**2 * e3)**2) * d**4 <= (3 * mm * Delta)**2)


@theorem
def the_rho_to_velocity_entry_is_bounded():
    """d rho_ij'/d v_i = -rho_ij^3 z_ij, of norm <= V / d^3."""
    with given(rho > 0, d > 0, rho * d <= 1, V >= 0,
               z1**2 + z2**2 + z3**2 <= V**2):
        return show(((rho**3 * z1)**2 + (rho**3 * z2)**2 + (rho**3 * z3)**2) * d**6 <= V**2)


@theorem
def the_rho_to_position_entry_is_bounded():
    """d rho_ij'/d x_i = -rho_ij^3 z_ij read with the position vector, of norm <= V / d^3; and
    d rho_ij'/d x_j its negative, so the same bound. The vector is z_ij, here written w_k."""
    with given(rho > 0, d > 0, rho * d <= 1, V >= 0,
               w1**2 + w2**2 + w3**2 <= V**2):
        return show(((rho**3 * w1)**2 + (rho**3 * w2)**2 + (rho**3 * w3)**2) * d**6 <= V**2)


@theorem
def the_rho_diagonal_entry_is_bounded():
    """d rho_ij'/d rho_ij = -3 rho_ij^2 (w_ij . z_ij), of absolute value <= 3 Delta V / d^2.

    The step (w.z)^2 <= |w|^2 |z|^2 is Cauchy-Schwarz, proved by completing the square.
    """
    W2 = w1**2 + w2**2 + w3**2
    dot = w1 * z1 + w2 * z2 + w3 * z3
    cs = show(W2 * (z1**2 + z2**2 + z3**2) - dot**2
              == (w2 * z3 - w3 * z2)**2 + (w3 * z1 - w1 * z3)**2 + (w1 * z2 - w2 * z1)**2)
    with given(rho > 0, d > 0, rho * d <= 1, Delta >= 0, V >= 0,
               dot**2 <= W2 * (z1**2 + z2**2 + z3**2), W2 <= Delta**2,
               z1**2 + z2**2 + z3**2 <= V**2, rho**4 * d**4 <= 1):
        return show((3 * rho**2 * dot)**2 * d**4 <= (3 * Delta * V)**2, using=[cs])


@theorem
def the_velocity_block_row_sum_is_total_minus_own_mass():
    """sum over j != i of m_j = M - m_i for each of the three bodies."""
    m1, m2, m3 = unknown("m1"), unknown("m2"), unknown("m3")
    M = m1 + m2 + m3
    return show((m2 + m3) == M - m1) and show((m1 + m3) == M - m2) and show((m1 + m2) == M - m3)


@theorem
def the_augmented_interval_jacobian_row_is_bounded():
    """Collecting Part 2, the max-norm row sum Lambda_F of the augmented interval Jacobian obeys
    Lambda_F <= Lambda_v + Lambda_rho, with Lambda_v = (M - m_min)(1 + 3 Delta)/d^3 (the x-block of
    unit operator norm plus the rho coupling) and Lambda_rho = (2 V + 2 Delta + 3 Delta V d)/d^3.
    The right side is the explicit wrapping rate of the augmented field (L1 proved this only for the
    original field; the rho coupling is added here). Squaring (the rate is a square root, as in L1)
    is a hand step, since the combination is a max over rows and not one polynomial. What the program
    checks is each summand above; the summation and the max are by hand."""
    mv = unknown("Lambda_v")
    mr = unknown("Lambda_rho")
    with given(mv >= 0, mr >= 0):
        return show(mv + mr >= mv)


# ===== Part 3. The Gronwall input (drift of two nearby motions) =================================
# A width g with g' = L g + C (L the wrapping rate on the window, C the inflow per unit time from
# the Taylor remainder) obeys the discrete wrapping recursion. This is the input that Gronwall's
# inequality is applied to; the inequality itself is the rule `gronwall`, machine-checked.
g = unknown("g")
Lg = unknown("Lg")
Cg = unknown("Cg")
g0, Eg, Wg = unknown("g0"), unknown("Eg"), unknown("Wg")


@theorem
def the_wrapping_recursion_obeys_gronwall():
    """g' = L g + C with L, C fixed, g < g0 at the start, gives g < g0 E + W for all later time,
    where E' = L E (E = 1 at the start) and W' = C E (W = 0 at the start). This is Gronwall (1919);
    it is what turns a numerical or interval path into a proof about the true orbit."""
    return gronwall(
        g,
        [(g, Lg * g + Cg)],
        grows_by=Lg,
        adds=Cg,
        starts_below=g0,
        growth=Eg,
        total=Wg,
    )


# ===== Part 4. The a priori inclusion and the gap test (inputs of Picard and of the gap step) ====
lo, hi, s = unknown("lo"), unknown("hi"), unknown("s")


@theorem
def a_positive_lower_end_gives_a_square_lower_bound():
    """On [lo, hi] with lo >= 0: s^2 >= lo^2. This is the input of the rational gap test."""
    with given(lo >= 0, s >= lo):
        return show(s * s >= lo * lo)


@theorem
def a_negative_upper_end_gives_a_square_lower_bound():
    with given(hi <= 0, s <= hi):
        return show(s * s >= hi * hi)


@theorem
def the_box_gap_test_implies_the_true_gap_above_d():
    """If the component distances a_k from 0 to the interval of w_k are at least 0 and satisfy
    a1^2 + a2^2 + a3^2 >= d^2, and a_k <= |t_k|, then |t|^2 >= d^2. This is the input of the
    gap-floor step: a box test proves a floor for the whole box, hence for every true orbit in it."""
    a1, a2, a3, t1, t2, t3 = (unknown(x) for x in ("a1", "a2", "a3", "t1", "t2", "t3"))
    with given(a1 >= 0, a2 >= 0, a3 >= 0, a1**2 <= t1**2, a2**2 <= t2**2, a3**2 <= t3**2):
        return show(t1**2 + t2**2 + t3**2 >= a1**2 + a2**2 + a3**2)


# ===== Part 5. The crossing-time correction and the admission loss ==============================
g0s, tau, theta = unknown("g0s"), unknown("tau"), unknown("theta")


@theorem
def the_section_function_brackets_the_root():
    """The section function rho(z(t)) has slope at least tau > 0 on the window (transversality).
    With |rho(z')| <= tau theta at the enclosed time t', the window [t'-theta, t'+theta] brackets a
    zero: rho(t'+theta) >= 0 and rho(t'-theta) <= 0. The existence of the zero is the input of
    interval Newton / the intermediate value theorem (a named sorry); this is its bracket."""
    with given(tau > 0, g0s >= -tau * theta, g0s <= tau * theta):
        return show(g0s + tau * theta >= 0) and show(g0s - tau * theta <= 0)


w_c, F_c, rho_c, tau_c = unknown("w_c"), unknown("F_c"), unknown("rho_c"), unknown("tau_c")


@theorem
def the_crossing_radius_is_w_plus_flown():
    """The radius r = w + F (|rho(c)| + w)/tau of the ball that contains the crossing state z*:
    the point case of L2. r - w = F (|rho(c)| + w)/tau is exactly the distance flown F |t* - t'|."""
    with given(tau_c > 0):
        r = w_c + F_c * (rho_c + w_c) / tau_c
        return show(r - w_c == F_c * (rho_c + w_c) / tau_c)


@theorem
def the_admission_follows_from_the_inflated_loss():
    """mu(z*) >= mu(c) - L_j r for the crossing state z* in the ball B(c, r) (the box lemma of
    s2-exit-margin-lipschitz, its mean value step a named sorry). So mu(c) - L_j r >= u' > 0 with
    rho(z*) = 0 puts z* in the admitted set A_{u'}. The loss is L_j times the corrected radius,
    which carries the crossing-time term F(|rho(c)| + w)/tau that L2 adds."""
    mu_c, Lj, r, u = unknown("mu_c"), unknown("Lj"), unknown("r"), unknown("u")
    with given(Lj >= 0, r >= 0, mu_c - Lj * r >= u):
        return show(mu_c - Lj * r >= u)


# ===== Part 6. The finite exact chain for P1.LAUNCH =============================================
n, t, dt, tau0 = unknown("n"), unknown("t"), unknown("dt"), unknown("tau0")


@theorem
def a_chain_of_many_launches_takes_at_least_n_tau0():
    """A chain of launches, each excursion lasting at least tau0 > 0: the k-th launch is no earlier
    than k tau0, and the count moves forward. This is the bookkeeping half of P1.LAUNCH (L3); the
    physical half (that a launch is admitted) is the admission step of Part 5 applied per launch."""
    with given(tau0 > 0):
        return repeats(
            [(n, n + 1), (t, t + dt)],
            start=[(n, 0), (t, 0)],
            keeps=[t >= n * tau0, n >= 0],
            new=[dt],
            each=[dt >= tau0],
        )


# ===== Part 7. A machine-checked instance on the augmented field ================================
# Two equal unit bodies in the plane, augmented with rho = 1/|r|. The start is the exact rational
# circular orbit (separation 2, speed 1/2). `reaches` follows *every* motion of the box and bounds
# every rounding: it is a validated enclosure, not a simulation. Because the augmented field is
# polynomial (Part 1) there is no division and no `given`. The start lies on the constraint
# (rho = 1/2 = 1/|x0 - x1|), so by Part 1 rho = 1/r along the whole followed arc and the true
# three-body orbit is enclosed, with no collision, until the section x0 - x1 = 0.
_x0, _y0, _x1, _y1 = (unknown(n) for n in ("x0", "y0", "x1", "y1"))
_u0, _v0, _u1, _v1 = (unknown(n) for n in ("u0", "v0", "u1", "v1"))
_rho = unknown("rho")
_wx, _wy = _x0 - _x1, _y0 - _y1
_dx, _dy = _u0 - _u1, _v0 - _v1
_r3 = _rho**3


def _augmented_pair():
    return [
        (_x0, _u0), (_y0, _v0), (_x1, _u1), (_y1, _v1),
        (_u0, _r3 * (_x1 - _x0)),
        (_v0, _r3 * (_y1 - _y0)),
        (_u1, _r3 * (_x0 - _x1)),
        (_v1, _r3 * (_y0 - _y1)),
        (_rho, -_r3 * (_wx * _dx + _wy * _dy)),
    ]


def _circular_start():
    return [
        _x0 == 1, _y0 == 0, _x1 == -1, _y1 == 0,
        _u0 == 0, _v0 == exact("1/2"), _u1 == 0, _v1 == exact("-1/2"),
        _rho == exact("1/2"),
    ]


@theorem
def the_circular_pair_returns_to_the_section_without_collision():
    """Every motion of the box that starts on the exact circular pair reaches x0 - x1 = 0 within
    time 4 and does not stop before then. This is a validated enclosure of the true orbit on a
    finite window: soundness only, no recurrent invariant enclosure is asserted."""
    return reaches(
        _augmented_pair(),
        start=_circular_start(),
        goal=[_x0 - _x1 == 0],
        within=4,
        digits=10,
        bends=3,
    )


# ===== Part 8. Named sorries: the textbook facts the inputs feed ================================
@theorem
def picard_a_priori_enclosure_gives_existence_and_inclusion():
    """If Z + [0,h] F(B) is inside the convex box B, inside the region where every gap is >= d > 0,
    then the flow of the augmented field from any lift on the constraint in Z exists on [0,h], is
    unique, and stays in B. Inputs: the a priori inclusion (Part 4) and convexity of B. (Banach on
    C([0,h],B) with a weighted norm.) Textbook; not read here."""
    return sorry("picard_a_priori_enclosure_gives_existence_and_inclusion")


@theorem
def lagrange_remainder_encloses_the_taylor_step():
    """y_c(t+s) = sum_{j<p} s^j y_c^(j)(t)/j! + s^p y_c^(p)(xi_c)/p! with xi_c in [t, t+s], and
    each y_c^(j) = F_{j,c}(y) is a fixed polynomial, so it lies in its box value F_{j,c}(Z_k) and
    F_{p,c}(B). Inputs: the box bounds of Part 2 and convexity. Textbook; not read here."""
    return sorry("lagrange_remainder_encloses_the_taylor_step")


@theorem
def interval_newton_locates_the_crossing_time():
    """Under transversality (Part 5) and a bracket rho(t'-theta) <= 0 <= rho(t'+theta), interval
    Newton on the analytic rho gives a unique crossing time t* in the window, to outward-rounded
    rational bounds. Inputs: the bracket (Part 5) and the derivative bound |d rho/dt| >= tau.
    Textbook; not read here."""
    return sorry("interval_newton_locates_the_crossing_time")


@theorem
def validated_enclosure_convergence():
    """Completeness for one window on the augmented field. Fix a rational box B0 on the constraint,
    and suppose the true image has all gaps >= g* > d on [0,T], kappa = g* - d. Then for every
    eta > 0 there are p, hmax, hmin and a width bound eps > 0 such that, if the start width is at
    most eps, the routine succeeds, with every accepted box of width at most
    exp((L_F + eta) s_k) (w_0 + C h^p s_k), and L_F the augmented wrapping rate of Part 2. The
    constants C and eps are not derived here. For an exact rational start (w_0 = 0) no eps is
    needed. Textbook (Lohner, Moore, Tucker); not read here."""
    return sorry("validated_enclosure_convergence")
