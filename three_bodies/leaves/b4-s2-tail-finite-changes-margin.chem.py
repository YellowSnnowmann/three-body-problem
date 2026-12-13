"""Leaf b4-s2-tail-finite-changes-margin: the finite-accounting route for S2's tail.

Node b4-s2-tail, group s2-tail.  Covers residual ids s2-tail-r37 (turn-margin formula / m2
sandwich), s2-tail-r38 (K3), s2-tail-r39 (K4 ledger: finite pair changes or a summable loss).

The lemma bundles K4 with the turn-margin formula (M2f) and K3.  M2f and K3 are kept (they are
exact); the work of this rewrite is a **precise obstruction for K4**, in place of the earlier
reduction.

  (M2f) the turn margin obeys (37/50) B_k/R <= u <= (101/100) B_k/R, from the Jacobi energy split
        (J-split) and the Taylor remainder of the tide (J-taylor);
  (K3)  a diameter bound gives a common margin u_* = (37/50) B_min/D, and a common margin gives the
        ceiling R <= (101/100) B_max/u_*; the kink case is closed beyond S1 (J-kink);
  (K4)  the obstruction.  Route A (a computable finite N_ch) is false as a universal statement (the
        figure-eight).  Route B (a summable loss at the changes) is not a smaller obligation: read
        at the turns it is *equivalent to the margin dichotomy* MG <=> BR, and read at the changes
        with the loss clamped it is *false* (the figure-eight drops its pair energy at every change,
        recurrently).  Either way K4 closes nothing that the margin core does not already own.

What is checked here (exact algebra, no float):
- the M2f constants and the sandwich (r37), and that 37/50 and 101/100 sharpen K3's edges;
- K3 both directions with those constants (r38);
- route B read at the turns: a carry that loses a total below u0 keeps the margin above zero
  (`route_b_keeps_the_margin_positive`);
- the converse: a positive margin u* is itself a one-step summable loss of total u0 - u* < u0
  (`a_positive_margin_is_a_one_step_summable_loss`); together these are the equivalence
  route B <=> MG;
- route A implies route B (finite changes give a finite, hence summable, total loss);
- a loss that recurs at every change drives the carry below zero
  (`a_recurrent_loss_uses_up_the_margin`, the refutation of the clamped change-frame route B);
- a period all of whose jumps drop the pair energy has a positive clamped period loss
  (`a_period_of_negative_jumps_has_a_positive_clamped_sum`).

Joins that no program checks (each a `sorry` below):
- J-split, J-taylor: the two calculus steps of M2f (m2-turn-margin-formula sections 1-2);
- H5: the figure-eight has six pair changes a period (QUOTED, not read);
- H6: at every figure-eight change the pair energy falls (float evidence, recurrence is structural);
- H-no-turn: the figure-eight never reaches the section (float evidence);
- B6: the loss sum over the changes (K4 section 6) -- shown here to be ill-posed, not merely open;
- H, RETURN: the K3 interfaces;
- J-open: the margin dichotomy's open half, Q_II = BR = statement P = Herman.

Sources (read/quoted status in the .md): m2-turn-margin-formula.md, r2-g4-ledger-K3,
r2-g4-ledger-K4, b4-s1-excursions-k3-turn-margin.md,
b4-s2-tail-b4-finite-turn-margin-no-carry.md, c5-s2tail-B4/B5, CORE-c5-s2tail.md.
No outside paper is used except the quoted figure-eight.  No float in any claim.
"""

from fractions import Fraction

from chemlean import *

u0 = unknown("u0")


@theorem
def the_lower_and_upper_multiples_are_exact():
    """M2f.  The turn-margin formula reads u between (1 - 1/100 - 1/4) w and (1 + 1/100) w,
    w = B_k/R.  1 - 1/100 - 1/4 = 37/50 = 0.74, and 1 + 1/100 = 101/100 = 1.01; both are exact."""
    return (
        show(1 - Fraction(1, 100) - Fraction(1, 4) == Fraction(37, 50))
        and show(1 + Fraction(1, 100) == Fraction(101, 100))
        and show(Fraction(37, 50) > 0)
        and show(Fraction(37, 50) < Fraction(101, 100))
    )


@theorem
def the_tide_is_within_a_hundredth_of_the_kepler_term():
    """Under R >= 8r the tide bound is B_k r^2/(4 (R - r)^3).  R - r >= 7R/8 and r <= R/8 give
    r^2/(R-r)^3 <= (1/64)(512/343)/R = 8/(343 R), so the tide is <= 2 B_k/(343 R), and 2/343 <=
    1/100.  This is the constant of m2-turn-margin-formula (T2)."""
    return show(Fraction(1, 64) * Fraction(512, 343) == Fraction(8, 343)) and show(
        Fraction(2, 343) <= Fraction(1, 100)
    )


@theorem
def the_turn_margin_is_between_two_multiples_of_the_kepler_term():
    """M2f.  At a turn the pull is Phi = w + tau with w = B_k/R and |tau| <= w/100, and the outer
    kinetic energy is Tout = f h^2/(2 R^2) with 0 <= Tout <= w/4.  Then u = Phi - Tout obeys
    37/50 w <= u <= 101/100 w.  Linear in (tau, Tout, w); no gate, no pair history, no count."""
    w, tau, Tout, u = (unknown(n) for n in ("w", "tau", "Tout", "u"))
    with given(
        w > 0,
        tau >= -w / 100,
        tau <= w / 100,
        Tout >= 0,
        Tout <= w / 4,
        u == w + tau - Tout,
        example=[w == 1, tau == 0, Tout == 0, u == 1],
    ):
        return show(u >= (Fraction(37, 50)) * w) and show(u <= (Fraction(101, 100)) * w)


@theorem
def the_turn_margin_formula_sharpens_the_k3_edge():
    """The tide-based lower edge 37/50 is at least K3's crude edge 104/441, and the ceiling 101/100
    is at most K3's crude ceiling 8/7.  So M2f is the tighter of the two two-sided pinches."""
    return show(Fraction(37, 50) >= Fraction(104, 441)) and show(
        Fraction(101, 100) <= Fraction(8, 7)
    )


@theorem
def the_sharp_turn_lower_edge_is_104_over_441():
    """K3 section 3.  At a far turn the potential edge is 8 B/(9 R) and the kinetic edge is
    32 B/(49 R); so the margin edge is (8/9 - 32/49) B/R, and the exact value is 104/441 > 0."""
    return show(Fraction(8, 9) - Fraction(32, 49) == Fraction(104, 441)) and show(
        Fraction(104, 441) > 0
    )


@theorem
def a_diameter_bound_gives_the_common_margin():
    """K3 direction A, sharpened by M2f.  u R >= (37/50) B_min at every turn and R <= D give
    u >= (37/50) B_min / D > 0 at every turn: one common margin for all turns, from the diameter
    bound alone.  No P/e term, no pair floor."""
    u, R, Bmin, D = (unknown(n) for n in ("u", "R", "Bmin", "D"))
    with given(
        R > 0,
        R <= D,
        u * R >= (Fraction(37, 50)) * Bmin,
        Bmin > 0,
        example=[R == 10, D == 20, Bmin == 1, u == Fraction(1, 5)],
    ):
        return show(u >= (Fraction(37, 50)) * Bmin / D) and show((Fraction(37, 50)) * Bmin / D > 0)


@theorem
def a_common_margin_gives_the_radius_ceiling():
    """K3 direction B, sharpened by M2f.  u >= u* > 0 and the upper half u R <= (101/100) B_k give
    R <= (101/100) B_k/u* <= (101/100) B_max/u*.  This ceiling makes a common margin equivalent to
    bounded turn radii; the tide form has no additive P/e term."""
    u, R, Bk, Bmax, ustar = (unknown(n) for n in ("u", "R", "Bk", "Bmax", "ustar"))
    with given(
        R > 0,
        Bk > 0,
        Bmax > 0,
        Bk <= Bmax,
        ustar > 0,
        u >= ustar,
        u * R <= (Fraction(101, 100)) * Bk,
        example=[R == 2, Bk == 100, Bmax == 200, ustar == 1, u == 1],
    ):
        return show((Fraction(101, 100)) * Bk / ustar >= R) and show(
            (Fraction(101, 100)) * Bmax / ustar >= R
        )


@theorem
def route_b_keeps_the_margin_positive():
    """K4, route B, turn reading: direction one.  Let U be a carried lower bound for the margin,
    with U + S = u_0 (S the total loss) and 0 <= S <= s_max < u_0.  Then U >= u_0 - s_max > 0.
    A summable loss of total below the initial margin keeps the margin above zero at every turn.
    This is the *only* direction in which route B is used."""
    u, s, smax = (unknown(n) for n in ("u", "s", "s_max"))
    with given(
        u + s == u0,
        s >= 0,
        s <= smax,
        smax < u0,
        example=[u0 == 1, u == Fraction(1, 2), s == Fraction(1, 2), smax == Fraction(3, 4)],
    ):
        return show(u >= u0 - smax) and show(u > 0)


@theorem
def a_positive_margin_is_a_one_step_summable_loss():
    """K4, route B, turn reading: direction two, the converse.  A common margin u* > 0 is itself a
    summable loss: charge eps = u_0 - u* once (eps >= 0, eps < u_0 because u* > 0) and the carried
    value is u_0 - eps = u* <= u at every turn.  So whenever the margin is bounded below at every
    turn, a loss sequence with sum < u_0 exists.  Together with `route_b_keeps_the_margin_positive`
    this is the equivalence route B <=> MG: route B is exactly the margin dichotomy."""
    ustar, u, eps = (unknown(n) for n in ("ustar", "u", "eps"))
    with given(
        u0 > 0,
        ustar > 0,
        ustar <= u0,
        u >= ustar,
        eps == u0 - ustar,
        example=[u0 == 1, ustar == Fraction(1, 4), u == Fraction(1, 2), eps == Fraction(3, 4)],
    ):
        return show(eps >= 0) and show(eps < u0) and show(u0 - eps <= u)


@theorem
def a_recurrent_loss_uses_up_the_margin():
    """K4, the refutation of the change-frame route B.  If a loss of at least c > 0 is charged at
    each of `count` changes, the running loss S is at least `count` * c; for `count` large enough
    `count` * c >= u_0, S >= u_0 and the carry u_0 - S <= 0.  Hence a loss that recurs at every
    change with a fixed floor cannot be carried: the clamped per-change loss is not summable.  The
    figure-eight realises it (H6): every change drops the pair energy, recurrently."""
    c, count, s = (unknown(n) for n in ("c", "count", "s"))
    with given(c > 0, example=[c == 1, count == 4, s == 4]):
        return for_each_n(count, s >= u0, each=[s >= count * c], large=[count * c - u0 >= 0])


@theorem
def a_period_of_negative_jumps_has_a_positive_clamped_sum():
    """K4.  If a period has p >= 1 pair changes and each jump J_i = E_old - E_new is at least j > 0
    (each change lowers the pair energy, i.e. drops the margin), then the clamped period loss
    sum_i max(0, J_i) is at least p * j > 0.  So the clamped change-frame loss has a strictly
    positive period sum, and by `a_recurrent_loss_uses_up_the_margin` it diverges each period."""
    j, p, cap = (unknown(n) for n in ("j", "p", "cap"))
    with given(
        j > 0,
        p >= 1,
        cap >= p * j,
        example=[j == Fraction(1, 10), p == 6, cap == Fraction(3, 5)],
    ):
        return show(p * j > 0) and show(cap > 0)


@theorem
def route_a_implies_route_b():
    """K4.  Finitely many changes (N <= N_max), each losing at most L_max, give a total loss
    s <= N_max L_max < infinity; the terms past the last change are zero.  So route A supplies a
    summable loss, and route A is an instance of route B.  (This is why a refutation of route B does
    not need a separate refutation of route A among the bounded orbits.)"""
    s, N, L, Nmax, Lmax = (unknown(n) for n in ("s", "N", "L", "N_max", "L_max"))
    with given(
        s >= 0,
        L >= 0,
        N >= 0,
        s <= N * L,
        Nmax >= N,
        Lmax >= L,
        Nmax >= 0,
        Lmax >= 0,
        example=[s == 2, N == 2, L == 1, Nmax == 3, Lmax == 2],
    ):
        return show(s <= Nmax * Lmax)


@theorem
def route_b_bounds_every_turn_radius():
    """K4, why route B is not a smaller obligation.  Route B, by `route_b_keeps_the_margin_positive`
    above, gives u >= u* > 0 at every turn; the upper half of M2f, u R <= (101/100) B_max, gives the
    ceiling R <= (101/100) B_max/u* at every turn.  So route B implies the bounded-turn-radius half
    of the margin dichotomy -- which is precisely the open core Q_II = BR = statement P = Herman.
    Proving route B is therefore proving the core, not a route around it."""
    u, R, Bmax, ustar = (unknown(n) for n in ("u", "R", "Bmax", "ustar"))
    with given(
        R > 0,
        Bmax > 0,
        ustar > 0,
        u >= ustar,
        u * R <= (Fraction(101, 100)) * Bmax,
        example=[R == 2, Bmax == 200, ustar == 1, u == 1],
    ):
        return show((Fraction(101, 100)) * Bmax / ustar >= R)


@theorem
def the_margin_is_read_at_the_turn_state_alone():
    """The turn margin (37/50) B_k/R_n, and the sharper (2/21) c_min/R_n of the B4/B5 pinch, is read
    off the turn state alone: no previous turn, no change time and no change count N_ch enters.
    So K4 (finiteness or summability of the changes) is not needed to state the margin; it is only
    needed for the pair identity at the next launch (ID), a different consumer."""
    u, R, Bmin, Nch = (unknown(n) for n in ("u", "R", "B_min", "N_ch"))
    with given(
        R > 0,
        Bmin > 0,
        u * R >= (Fraction(37, 50)) * Bmin,
        Nch >= 0,
        example=[R == 10, Bmin == 1, u == Fraction(1, 10), Nch == 5],
    ):
        return show(u >= (Fraction(37, 50)) * Bmin / R)


@theorem
def the_jacobi_energy_split_at_a_turn():
    """J-split.  In the centre frame E = E_pair + (f/2)|Y'|^2 - Phi, Phi = m_k(m_i/d_i + m_j/d_j),
    so u = E_pair - E = Phi - (f/2)|Y'|^2.  At a turn R' = 0, so |Y'| = h/R and the outer kinetic
    term is f h^2/(2 R^2).  Hand calculus, m2-turn-margin-formula section 1, B4 J1/J2; not
    re-derived here."""
    return sorry(
        "hand calculus: the Jacobi energy split and the turn form of the outer kinetic term"
    )


@theorem
def the_taylor_remainder_of_the_tide():
    """J-taylor.  The Hessian of 1/|x| has operator norm 2/|x|^3; Taylor to order two along the
    segment gives |tau| <= B_k alpha beta r^2/(R - rho r)^3 <= B_k r^2/(4 (R - r)^3).  Hand
    calculus, m2-turn-margin-formula section 2.  Not re-derived."""
    return sorry("hand calculus: Taylor remainder of the tide with the Hessian bound of 1/|x|")


@theorem
def the_figure_eight_has_six_pair_changes_a_period():
    """H5.  The figure-eight of Chenciner and Montgomery (equal masses, G = 1) is periodic and
    collision-free with E < 0, so NOHIT holds; the middle body passes from one pair to the other six
    times a period, so the nearest pair changes infinitely often.  Hence no computable finite N_ch
    exists from E < 0, NOHIT and the masses alone: K4 route A is false as a universal statement.
    QUOTED from the theorem, NOT read; the float run in r2-g4-ledger-K4 and the run repeated in this
    leaf are evidence only."""
    return sorry("quoted: Chenciner-Montgomery figure-eight, six pair changes per period; not read")


@theorem
def every_figure_eight_change_drops_the_pair_margin():
    """H6.  At every figure-eight pair change the pair energy of the outgoing pair is strictly above
    that of the incoming pair, equivalently the carried margin u = E_pair - E drops by a strictly
    positive J.  The float run of this leaf (DOP853, rtol/atol 1e-13) finds J in [1e-5, 5e-5] at
    every change, with a positive total of about 1.3e-4 per period, recurring each period.  FLOAT
    EVIDENCE only, not proof; it is the witness that makes the clamped change-frame loss of B6
    diverge (`a_recurrent_loss_uses_up_the_margin`)."""
    return sorry(
        "float evidence: the figure-eight drops its pair energy at every change, recurrently"
    )


@theorem
def the_figure_eight_never_reaches_the_section():
    """H-no-turn.  On the figure-eight the three Jacobi distances R_k stay in about [1.50, 1.63],
    the largest; Rmax stays below any admissible section S >= S1.  So the figure-eight has *no
    turns*, its turn margin is vacuous, and its whole content is the pair changes and the compact
    tail.  FLOAT EVIDENCE only, not proof.  It shows the turn-margin route cannot stand in for the
    tail certificate even on a textbook orbit."""
    return sorry("float evidence: the figure-eight stays inside the section, so it has no turns")


@theorem
def the_loss_sum_over_the_changes_is_summable():
    """B6, and why it cannot be the surviving form of K4.  As written it reads: there exist
    eps_i >= 0 with eps_i >= max(0, J_i) + (drift of the held pair's margin over [t_i, t_{i+1}]),
    sum eps_i < u_0.  It is not well posed: with the drift taken signed, the period sum over a
    periodic orbit is sum_i max(0, -J_i), which is 0 when every jump drops the margin (the
    figure-eight), so it holds exactly when the margin is bounded below -- i.e. it *is* the open
    core (`route_b_keeps_the_margin_positive`, `a_positive_margin_is_a_one_step_summable_loss`);
    with the drift clamped, the period sum is sum_i max(0, J_i) > 0 for the figure-eight and
    diverges (`a_period_of_negative_jumps_has_a_positive_clamped_sum`,
    `a_recurrent_loss_uses_up_the_margin`).  Kept, marked OPEN / ill posed; superseded by MG."""
    return sorry(
        "ill posed: B6 reads at the turns as the open core MG, and clamped as false (K4 B6)"
    )


@theorem
def uniform_safe_prefix_diameter_and_return():
    """H and RETURN.  H: one D_max with diam <= D_max on every safe prefix (uniform in prefix).
    RETURN: every excursion beyond S1 ends in a turn.  Neither is proved here; K3's two directions
    rest on them.  Beyond S1 the kink case is closed by B5 section 3 (strict nearest pair), so
    RETURN is about Rmax and needs no fixed pair."""
    return sorry("interfaces: H (uniform safe-prefix diameter) and RETURN (every excursion turns)")


@theorem
def the_bounded_turn_radius_core():
    """J-open.  sup_n R_n < infinity for every exact rational start of the fibre with E < 0, NOHIT,
    NFD (Q_II = BR = statement P = Herman).  OPEN.  It is the half of the margin dichotomy that
    route B, by `route_b_bounds_every_turn_radius`, is equivalent to."""
    return sorry("open: Q_II = BR = statement P = Herman, the bounded turn-radius core")
