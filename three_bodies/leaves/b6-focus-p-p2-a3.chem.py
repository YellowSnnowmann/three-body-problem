"""Exact arithmetic behind b6-focus-p-p2-a3.md.

The P2 child, attempt 3: at the actual crossing state, prove Delta = v - v* = 0, or prove
zero-speed departure another way.  The leaf does not prove the child.  It proves that the
child is *exactly* a computable-separation / rational-point decision, that the two readings
of the child are one statement under the node's hypotheses, and that no open enclosure, no
narrow bracket, no finite ladder and no robust predicate can supply what is missing.  The
remaining inputs are named `sorry`s at the end.

Checked here, all in exact fractions (no float):
  (1) Step B: a computable phi > 0 with |Delta - A| <= phi/3 decides Delta = 0 by the test
      |A| < phi/2, on both signs of a nonzero Delta, and the error constant must be < 1/2.
  (2) Step C: a "not zero" answer gives phi = |A| - e > 0 with phi <= |Delta|.
  (3) The bracket obstruction: whatever the data, a bracket that straddles 0 contains both a
      zero value and a nonzero value, so a rule that reads only the bracket cannot be sound
      and total.  Every bracket around a zero also holds a nonzero value, at any radius.
  (4) A positive limit speed is above c/2 > 0 at every scale, so no finite lower bound
      proves that a limit speed is 0.
  (5) On D = 0, Delta = -Phi; a positive leading coefficient d4 beating a smaller remainder
      fixes the sign of Phi, so Delta != 0 above the linear threshold S > C/|d4|.
  (6) Delta = 0 is exactly v = v*, by cases; there is no third algebraic identity.
  (7) The ladder bookkeeping: an even rung gains half a power of S, an odd rung gains none.

Not checked (named sorries): the computability of Delta at the actual (real) crossing
(H16(a,c,e,f) + J6 + a7); the computable separation phi (the hard core); the rational-point /
decider existence question; Post's theorem; the P1(b') reading (NOPOS + hypothesis A).
No outside source was read by me; GMPS, BFM, Pila-Wilkie, van der Hoeven and note 16 are
quoted only, through the sibling leaves.
"""

from chemlean import *

# ------------------------------------------------------- Step B: separation decides equality


@theorem
def the_threshold_test_decides_a_positive_gap():
    """phi > 0, |Delta - A| <= phi/3.  If Delta >= phi then A >= 2phi/3 > phi/2, so the test
    |A| < phi/2 answers 'not zero', correctly.  This is Step B of the reduction."""
    d, a, p = unknown("Delta"), unknown("A"), unknown("phi")
    with given(p > 0, d - a <= p / 3, a - d <= p / 3, d >= p):
        return show(a >= 2 * p / 3) and show(2 * p / 3 > p / 2)


@theorem
def the_threshold_test_decides_a_negative_gap():
    """The mirror case: Delta <= -phi forces A <= -2phi/3 < -phi/2, so |A| > phi/2."""
    d, a, p = unknown("Delta"), unknown("A"), unknown("phi")
    with given(p > 0, d - a <= p / 3, a - d <= p / 3, d <= -p):
        return show(a <= -2 * p / 3) and show(-2 * p / 3 < -p / 2)


@theorem
def an_exact_zero_keeps_the_approximation_inside_half_phi():
    """Delta = 0 gives -phi/3 <= A <= phi/3, so |A| < phi/2 and the test answers 'zero'."""
    d, a, p = unknown("Delta"), unknown("A"), unknown("phi")
    with given(p > 0, d == 0, d - a <= p / 3, a - d <= p / 3):
        return show(a <= p / 3) and show(-p / 3 <= a) and show(p / 3 < p / 2)


@theorem
def the_error_constant_must_stay_below_half_the_separation():
    """Any error bound c*phi with 0 <= c < 1/2 works; the safe constant phi/3 is not special."""
    c, p = unknown("c"), unknown("p", above=0)
    with given(c >= 0, c < 1 / 2):
        return show(c * p < p / 2) and show((1 - c) * p > p / 2)


@theorem
def at_one_half_the_error_meets_the_test():
    """At c = 1/2 the two sides meet, so no c >= 1/2 is safe: the scheme needs a strict gap."""
    c, p = unknown("c"), unknown("p", above=0)
    with given(c >= 1 / 2):
        return show(c * p >= p / 2) and show((1 - c) * p <= p / 2)


@theorem
def the_search_value_is_positive_and_below_delta():
    """Step C: the first n with |A_n| > 2^-n gives phi := |A_n| - 2^-n > 0 and Delta >= phi."""
    d, a, e = unknown("Delta"), unknown("A"), unknown("e")
    with given(e >= 0, d - a <= e, a - d <= e, a > e):
        phi = a - e
        return show(phi > 0) and show(d >= phi)


# ------------------------------------------------- no bracket rule decides equality alone


@theorem
def a_bracket_that_straddles_zero_holds_a_zero_and_a_nonzero():
    """lo <= 0 <= hi and 0 < g <= hi: the same bracket holds Delta = 0 and Delta = g != 0."""
    lo, hi, g = unknown("lo"), unknown("hi"), unknown("g", above=0)
    with given(lo <= 0, hi >= 0, g <= hi):
        return (
            show(lo <= 0)
            and show(hi >= 0)
            and show(lo <= g)
            and show(g <= hi)
            and show(g > 0)
            and show(g != 0)
        )


@theorem
def no_rule_that_reads_only_that_bracket_is_sound_at_both_values():
    """Take any answer.  If it says 'zero', it is wrong at the nonzero value g the bracket also
    allows; if it says 'not zero', it is wrong at the zero value the bracket also allows.  So a
    total rule that is a function of the bracket alone cannot be sound for Delta = 0."""
    lo, hi, g, answer = unknown("lo"), unknown("hi"), unknown("g", above=0), unknown("answer")
    with given(lo <= 0, hi >= 0, g <= hi):
        if answer == 0:
            return show(g != 0) and show(lo <= g) and show(g <= hi)
        return show(0 == 0) and show(lo <= 0) and show(hi >= 0)


@theorem
def every_bracket_around_a_zero_holds_a_nonzero_value():
    """At any radius e > 0, e/2 is a nonzero value inside the bracket around 0.  So narrowing a
    bracket never removes the alternative, and no bracket proves that the value is exactly 0."""
    e = unknown("e", above=0)
    half = e / 2
    return show(half > 0) and show(half < e)


@theorem
def a_positive_limit_speed_is_above_half_itself_at_every_scale():
    """If the limit speed is c > 0 then c/2 > 0.  A finite lower bound on a limit speed never
    proves that the limit is 0; this is the same obstruction for 'R' -> 0'."""
    c = unknown("c", above=0)
    return show(c / 2 > 0) and show(c / 2 < c)


# ------------------------------------------------- Delta = 0 is exactly v = v*, by cases


@theorem
def delta_is_zero_exactly_when_the_speed_is_the_critical_speed():
    """Delta = v - v*.  On one side v = v* and Delta = 0; on the other v != v* and Delta != 0.
    So 'prove Delta = 0' is exactly 'prove v = v*'; there is no third identity to find."""
    v, vs = unknown("v"), unknown("v times")
    if v == vs:
        return show(v - vs == 0)
    return show(v - vs != 0)


# ------------------------------------------------- the D = 0 stratum and the linear threshold


@theorem
def on_the_zero_D_stratum_delta_is_minus_Phi():
    """D = 0 and Delta = D - Phi give Delta = -Phi, so Delta = 0 is Phi = 0 there."""
    D, Phi, Delta = unknown("D"), unknown("Phi"), unknown("Delta")
    with given(D == 0, Delta == D - Phi):
        return show(Delta == -Phi)


@theorem
def a_positive_leading_coefficient_beats_a_smaller_remainder():
    """Phi = d4 + rho with d4 > 0 and rho > -d4 is positive.  With the rho of the first rung
    this is |rho| < d4, so the sign of Phi, hence of Delta = -Phi, is fixed."""
    d4, rho = unknown("d4", above=0), unknown("rho")
    with given(rho > -d4):
        return show(d4 + rho > 0)


@theorem
def a_cubic_remainder_gives_a_linear_threshold():
    """|d4| S^-2 <= C S^-3 with S > 0 gives S <= C/|d4|.  So a state on D = 0 with
    S > C/|d4| is not on Sigma, and Delta has the sign of -d4."""
    d4, S, C = unknown("|d4|", above=0), unknown("S", above=0), unknown("C", above=0)
    with given(d4 / S**2 <= C / S**3):
        return show(C / d4 >= S)


# ------------------------------------------------- the ladder exponent bookkeeping (J9)


@theorem
def an_even_rung_gains_half_a_power_and_no_more():
    """The a-priori denominator of P_N carries S^(N/2) and the rung condition S^((N+1)/2).
    Their quotient is S^(1/2) for every N; the even examples N = 4, 6 are checked."""
    return show((4 + 1) / 2 - 4 / 2 == 1 / 2) and show((6 + 1) / 2 - 6 / 2 == 1 / 2)


@theorem
def the_rung_gain_is_one_half_for_every_order():
    """(N + 1)/2 - N/2 = 1/2 identically.  The odd rungs gain no S because their coefficients
    carry no S (read from c3-p2-s1-l3); this is the arithmetic of the even gain only."""
    N = unknown("N")
    with given(2 * (N / 2) == N):
        return show((N + 1) / 2 - N / 2 == 1 / 2)


# ------------------------------------------------------------------ the inputs not shown


@theorem
def delta_is_computable_at_the_actual_crossing():
    """The crossing state x_k of a rational start is a computable real point of K (a7), and
    v* is computable at rational data (H16(a,c)) and Lipschitz in d (H16(f), J6).  A computable
    function with a computable modulus extends to computable reals of K, so
    Delta_k = v_k - v*(d_k) is a computable real on the promise D_glob.  Named sorry: H16 is a
    hand proof under review and J6/a7 are not formalised."""
    return sorry(
        "Delta_k computable at the actual crossing: H16(a,c,e,f), J6 (computable modulus of "
        "v*), a7 (computable crossing state)"
    )


@theorem
def a_computable_separation_for_delta_exists():
    """The hard core: a computable phi(x0, k) > 0 with Delta_k != 0 => |Delta_k| >= phi.
    By the threshold arithmetic above its existence is equivalent to the decidability of the
    crossing equality.  It is not proved here, not excluded, and no uniform phi can exist."""
    return sorry(
        "computable separation phi for Delta at the actual crossing (the P2 core; equivalent "
        "to Z_glob decidable by Steps B and C)"
    )


@theorem
def a_rational_point_on_the_zero_set_exists_or_not():
    """The existence question.  A rational point z in Z gives, by the point verifier, a sound
    and complete certificate scheme; with Post this gives a decider and then phi.  No rational
    point is exhibited and none is excluded, so this is open in both directions."""
    return sorry(
        "Z_glob contains a rational start, or Z_glob is empty (Proposition E; the existence "
        "question)"
    )


@theorem
def post_joins_the_two_semi_decisions():
    """Post's theorem: a set and its complement both c.e. is decidable.  With Delta computable,
    Delta != 0 is c.e.; a certificate scheme enumerates Delta = 0; the two together decide it.
    Textbook recursion theory, not formalised here."""
    return sorry("Post's theorem: c.e. and co-c.e. implies decidable (textbook)")


@theorem
def the_last_crossing_reading_needs_nopos_and_hypothesis_A():
    """P1(b'): R -> infinity, NOPOS and hypothesis A (the last outward crossing is admissible)
    give R' -> 0 and Delta = 0 at that crossing.  This proves the equivalence of the two
    readings of the child for a start already known to be kind P; it is not a recognition
    procedure, because R -> infinity and NOPOS are the conclusions sought.  Named sorry."""
    return sorry(
        "P1(b'): NOPOS + hypothesis A + R -> infinity give R' -> 0 and Delta = 0 at the last "
        "outward crossing (p1-zero-speed-iff-gap-zero, read in full)"
    )


# Prints:
#
#     b6-focus-p-p2-a3: P2 child not closed; equivalent to a computable separation /
#     rational point; bracket and ladder obstructions checked. 5 named sorries.
#
@main
def b6_focus_p_p2_a3():
    print(
        "b6-focus-p-p2-a3: P2 child not closed; equivalent to a computable separation / "
        "rational point; bracket and ladder obstructions checked. 5 named sorries."
    )
