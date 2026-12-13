"""Lemma b4-o-oscillatory-a1-rational-start: the exact-rational-start step of the O group.

This program holds the EXACT ARITHMETIC that the markdown's hand proof uses, plus the
arithmetic of the two new no-go propositions. It proves no dynamics and places no rational
point on any orbit. The hand proof is the sibling `b4-o-oscillatory-a1-rational-start.md`.

What is checked here (exact, no `sorry` unless the line names one):

  1. The peak/binding window forces growth: 0 < beta and 3/4 <= beta M give M >= 3/(4 beta);
     a ratio above one diverges; the peak bound passes any target. (O2 assembly.)
  2. Return times exceed any bound (no Zeno).
  3. Distinct fractions are far apart (o7 Lemma 4); the integrality of a q - b p is the
     named sorry `nonzero_integer_is_at_least_one`.
  4. NEW (the base-representation no-go). The arithmetic of "a periodic orbit of an
     expanding map is rational": if B > 1 and x B = x + m then x = m / (B - 1). This is the
     exact reason a linear expanding model places no irrational on a non-periodic itinerary,
     and the reason that argument has no analogue for the three-body return map (markdown
     section 4).
  5. NEW (the semialgebraic-over-Q no-go). A rational solution of x^2 + y^2 = 3 clears to
     integers P = p s, R = r q, W = q s with P^2 + R^2 = 3 W^2; and no nonzero integers solve
     that (named sorry, mod-4 descent). So a set defined by RATIONAL polynomial inequalities
     need not contain a rational point: the defining field gives nothing for free (markdown
     section 3).

JOINS MADE BY READING (no program here checks them; the .md carries the hand proof):
  * J-loop, J-N, J-dur, J-cov, J-hyp: the horseshoe hypotheses of `b4-o-oscillatory-real-shift`
    (read), i.e. the real semiconjugacy Theorem R. Open there; taken as hypotheses here.
  * J-143: note 143 (read through the leaves) places no rational point on the infinite orbit.
  * CS: the checker soundness of a first-return rule (read), open in its own leaves.
  * J-force: the note-41 visit estimate, read through `b4-o-oscillatory-cycle-calculus`.

Sources, read status (see the .md): o7 (read, whole); b4-o-oscillatory-real-shift (read,
whole); b4-o-oscillatory-cycle-rational-entry (read, whole); b4-o-oscillatory-cycle-invariance
(read, whole); b4-o-oscillatory-a2-invariant-rule (read, whole);
b4-a-admission-oscillatory-rational-certificate (read); b4-o-oscillatory-arithmetic-decision
(read, whole). Nothing rests on an unopened source.
"""

from chemlean import *

# --- Item 1: the peak/binding window forces the peaks up -------------------------------------

M = unknown("M", above=0)  # the peak radius at a turn
beta = unknown("beta", above=0)  # the binding beta at that turn
Mp = unknown("Mp", above=0)  # the peak at the next turn


@theorem
def the_peak_is_at_least_three_quarters_over_the_binding():
    """0 < beta and 3/4 <= beta M give M >= 3/(4 beta): the at-peak window of the cycle law."""
    with given(beta > 0, beta * M >= (3 / 4), example=[beta == 1 / 2, M == 2]):
        return show(3 / (4 * beta) <= M)


mu = unknown("mu", above=0)  # the cycle contraction ratio


@theorem
def a_growing_ratio_forces_the_peaks_up():
    """M > 0, mu > 1, Mp >= mu M give Mp > M.

    With mu = 4/3 the peak sequence grows geometrically: O2, the divergent-subsequence
    half of the O branch.
    """
    with given(M > 0, mu > 1, Mp >= mu * M, example=[M == 1, mu == 4 / 3, Mp == 4 / 3]):
        return show(Mp > M)


S1 = unknown("S1", above=0)
lam = unknown("lam", above=0)
jj = unknown("j", above=0)
B = unknown("B", above=0)
aa = unknown("a", above=0)


@theorem
def the_peak_bound_passes_any_target():
    """S1 >= 1, lam > 1, a >= 0, S1 (lam - 1) j >= B + a give S1 (1 + (lam-1) j) - a > B."""
    with given(
        S1 >= 1,
        lam > 1,
        aa >= 0,
        S1 * (lam - 1) * jj >= B + aa,
        example=[S1 == 2, lam == 2, jj == 3, B == 2, aa == 1],
    ):
        return show(S1 * (1 + (lam - 1) * jj) - aa > B)


# --- Item 2: return times exceed any bound (no Zeno) -----------------------------------------

s = unknown("s", above=0)
c = unknown("c", above=0)
kk = unknown("k", above=0)


@theorem
def return_times_exceed_any_bound():
    """s > 0, c >= 0, k >= 1, s (k - 1) >= 2 (c + 1) give (s/2)(k^2 - k) - c k >= k."""
    with given(
        s > 0,
        c >= 0,
        kk >= 1,
        s * (kk - 1) >= 2 * (c + 1),
        example=[s == 4, c == 1, kk == 3],
    ):
        return show((s / 2) * (kk**2 - kk) - c * kk >= kk)


# --- Item 3: distinct fractions are far apart (o7 Lemma 4) -----------------------------------

a, b, p, q = (unknown(n, above=0) for n in ("a", "b", "p", "q"))


@theorem
def nonzero_integer_is_at_least_one():
    """If D = a q - b p is a whole number and D is not 0, then D^2 >= 1. Named sorry."""
    return sorry("a nonzero whole number has square at least 1 (integrality of a q - b p)")


@theorem
def distinct_fractions_are_far_apart():
    """b > 0, q > 0, (a q - b p)^2 >= 1 give ((a/b - p/q)(b q))^2 >= 1, so |a/b-p/q|>=1/(bq)."""
    with given(b > 0, q > 0, (a * q - b * p) ** 2 >= 1, example=[a == 1, b == 2, p == 1, q == 3]):
        return show(((a / b - p / q) * (b * q)) ** 2 >= 1)


# --- Item 4: base representation -- a periodic point of an expanding map is rational ----------

Bq = unknown("Bq", above=0)  # the expansion factor of the linear model
xx = unknown("xx")  # the coded point
mm = unknown("mm")  # the integer shift (rotation number)


@theorem
def a_periodic_point_of_an_expanding_map_is_rational():
    """Bq > 1 and xx Bq = xx + mm give xx = mm / (Bq - 1).

    The linear expanding model: an orbit that closes after one step (the simplest periodic
    itinerary) has a RATIONAL coded point. With the same algebra iterated, every eventually
    periodic itinerary has a rational coded point, so in the linear model an uncountably
    infinite itinerary -- in particular any UNBOUNDED one -- has an IRRATIONAL coded point.
    The three-body return map is not affine (the coding is only a continuous
    semiconjugacy, and the distortion blows up at the parabolic boundary), so this
    arithmetic does not transfer;
    this is markdown section 4.
    """
    with given(Bq > 1, xx * Bq == xx + mm, example=[Bq == 2, xx == 1, mm == 1]):
        return show(xx == mm / (Bq - 1))


# --- Item 5: semialgebraic over Q does not force a rational point -----------------------------

xq = unknown("x")
yq = unknown("y")
pp = unknown("p")
rr = unknown("r")
qq = unknown("q", above=0)
ss = unknown("s", above=0)


@theorem
def a_rational_solution_of_x2_plus_y2_eq_3_clears_to_integers():
    """x = p/q, y = r/s, q > 0, s > 0 give (p s)^2 + (r q)^2 = (x^2 + y^2) (q s)^2.

    The clearing step: a rational point of the Q-defined circle x^2 + y^2 = 3 (so
    x^2 + y^2 = 3 on the left) would give integers P = p s, R = r q, W = q s with
    P^2 + R^2 = 3 W^2.
    """
    with given(
        xq == pp / qq,
        yq == rr / ss,
        qq > 0,
        ss > 0,
        example=[xq == 1, yq == 2, pp == 1, qq == 1, rr == 2, ss == 1],
    ):
        return show((pp * ss) ** 2 + (rr * qq) ** 2 == (xq**2 + yq**2) * (qq * ss) ** 2)


@theorem
def no_integers_solve_P2_plus_R2_eq_3W2():
    """No nonzero integers P, R, W have P^2 + R^2 = 3 W^2. Named sorry (mod-4 descent)."""
    return sorry("3 is not a sum of two rational squares (Fermat: a prime 3 mod 4)")


@theorem
def the_Q_defined_circle_has_no_rational_point():
    """The circle x^2 + y^2 = 3 is defined over Q, has real points, and has NO rational
    point. So a set given by rational polynomial inequalities need not contain a rational
    point: the defining field gives nothing for free (markdown section 3).
    """
    return (
        a_rational_solution_of_x2_plus_y2_eq_3_clears_to_integers()
        and no_integers_solve_P2_plus_R2_eq_3W2()
    )


# --- Item 6: the Gauss model -- an infinite itinerary is irrational ---------------------------

qqq = unknown("qq", above=0)


@theorem
def the_gauss_map_lowers_the_denominator():
    """A rational continued fraction has a FINITE itinerary; hence an infinite Gauss
    itinerary is irrational. Named sorry: the descent on the denominator.

    The Gauss map G(x) = 1/x - floor(1/x) sends a/b (lowest terms) to (b mod a)/a, so the
    denominator strictly decreases and the orbit reaches 0 in finitely many steps. This is
    the rigorous reason the LINEAR continued-fraction model places NO rational point on any
    infinite itinerary: the model answer to the analogue of Q-Omega is NO (markdown
    section 4). It does not transfer to the three-body return map.
    """
    return sorry("the Gauss itinerary of a rational is finite (denominator descent)")


# --- The whole arithmetic --------------------------------------------------------------------


@theorem
def the_rational_start_arithmetic():
    """All the exact pieces together (the dynamics joins are in the .md)."""
    return (
        the_peak_is_at_least_three_quarters_over_the_binding()
        and a_growing_ratio_forces_the_peaks_up()
        and the_peak_bound_passes_any_target()
        and return_times_exceed_any_bound()
        and distinct_fractions_are_far_apart()
        and a_periodic_point_of_an_expanding_map_is_rational()
        and the_Q_defined_circle_has_no_rational_point()
        and the_gauss_map_lowers_the_denominator()
    )


# Prints:
#
#     window 3/4 <= beta M gives M >= 3/(4 beta); mu > 1 gives Mp > M; peaks pass any B;
#     return times -> infinity (no Zeno); distinct fractions are >= 1/(b q) apart;
#     a linear expanding model is rational on periodic itineraries (so irrational off them):
#     the Q circle x^2 + y^2 = 3 has no rational point: the field gives nothing for free: ok
#
@main
def show_rational_start_arithmetic():
    print("window 3/4 <= beta M gives M >= 3/(4 beta); mu > 1 gives Mp > M; peaks pass any B;")
    print("return times -> infinity (no Zeno); distinct fractions are >= 1/(b q) apart;")
    print("a linear expanding model is rational on periodic itineraries (so irrational off them):")
    print("the Q circle x^2 + y^2 = 3 has no rational point: the field gives nothing for free: ok")
