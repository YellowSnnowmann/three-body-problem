"""Exact arithmetic behind b6-focus-p-p2.md.

Node P2 of LEAF_B.md, exact child: at the actual crossing state prove Delta = v - v* = 0,
or prove zero-speed departure another way.  This canonical leaf judges the three attempts
(b6-focus-p-p2-a1, -a2, -a3) and keeps the strongest sound route.  It does NOT prove the
child: the child is exactly the computable-separation core (the rational-point existence
question is separate), which is open.  The open inputs are named `sorry`s at the end.  No
closing step is claimed.

Checked here, all exact (no float):
  (1) the identity Delta = (D - Phi)/(S (v + v*)) with D = S (v^2 + b2/S^2) - 2K, its zero
      set {D = Phi} = {v = v*}, and its sign;
  (2) the threshold test: a computable separation phi decides Delta = 0; the error constant
      must stay below half the separation;
  (3) the search value of the converse step;
  (4) the bracket obstruction: any total rule reading only a bracket around 0 is unsound at
      one of two values the bracket allows, at every radius, so no finite enclosure,
      however narrow, certifies equality;
  (5) the D = 0 power-law gap |Delta| >= (|d4|/(2M)) S^(-5/2), 9/224 for the circular 1:3
      binary, so the natural rational-square candidates are provably off Sigma;
  (6) the first rung: |d4| S^-2 > C S^-3 above S > C/|d4| (an exclusion, never equality),
      and the d4 values 9/16, 0, -9/8 for the circular 1:3 binary;
  (7) the V_8 exclusion above the ninth-power threshold;
  (8) 49/3456 is not a rational square, so the s1-l5 cancelling spin is irrational;
  (9) the product ansatz carries a nonzero tidal term; E < 0 allows both a zero and a
      positive asymptotic speed;
  (10) the ladder exponent gain and the strict family margins.

Named sorries, the exact blockers: H16 (note 16, a hand proof under review); computability
of Delta at the actual crossing (B1); the computable separation (B2); a rational zero-set
start or none (B3); Post's theorem (B4); the last-crossing reading P1(b') (NOPOS plus
hypothesis A).  See b6-focus-p-p2.md sections 3 and 4.

Joins made by reading: see b6-focus-p-p2.md section 6.  Note 16, GMPS, BFM, Pila-Wilkie,
van der Hoeven and McGehee are quoted, not read by this leaf; nothing here rests on them.
"""

from fractions import Fraction as Q

from chemlean import *


def must(claim):
    """Exact arithmetic claim.  `show` ignores a False bool, so fail loudly."""
    if not claim:
        raise AssertionError("exact claim is false")
    return True


def squarefree_part(n):
    """The squarefree part s of a positive whole number n, with n = s m^2."""
    s, p = 1, 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e % 2 == 1:
            s *= p
        p += 1
    return s * n


def is_rational_square(num, den):
    """Whether the positive rational num/den (lowest terms) is the square of a rational."""
    must(num > 0 and den > 0)
    return squarefree_part(num) == 1 and squarefree_part(den) == 1


# =================================================== 1. the exact identity and its zero set
#
# D(v) = S (v^2 + b2/S^2) - 2K is the state's outer defect times S.  Phi is D at the
# critical speed v*.  Then D(v) - Phi = S (v^2 - v*^2) = S (v - v*)(v + v*), so
# Delta = (D - Phi)/(S (v + v*)).  The loose form Delta = D - Phi is false as an identity;
# it is only a sign rule.  S (v + v*) > 0.


@theorem
def delta_is_the_state_defect_over_S_v_plus_vstar():
    """(D(v) - Phi)/(S (v + v*)) = v - v* = Delta exactly.  The only exact link between
    the finite state and the critical shot.  Positivity of the denominator is a hypothesis."""
    S = unknown("S", above=0)
    v, vs = unknown("v", above=0), unknown("vstar", above=0)
    b2, K = unknown("b2", above=0), unknown("K", above=0)
    D = S * (v**2 + b2 / S**2) - 2 * K
    Phi = S * (vs**2 + b2 / S**2) - 2 * K
    with given(v > 0, vs > 0):
        return show((D - Phi) / (S * (v + vs)) == v - vs)


@theorem
def the_state_defect_factors_through_the_speed_gap():
    """D(v) - Phi = S (v - v*) (v + v*): the zero set is {v = v*} and the sign of Delta is
    the sign of D - Phi, because S (v + v*) > 0."""
    S = unknown("S", above=0)
    v, vs = unknown("v", above=0), unknown("vstar", above=0)
    b2, K = unknown("b2", above=0), unknown("K", above=0)
    D = S * (v**2 + b2 / S**2) - 2 * K
    Phi = S * (vs**2 + b2 / S**2) - 2 * K
    with given(v > 0, vs > 0):
        return show(D - Phi == S * (v - vs) * (v + vs))


@theorem
def delta_is_zero_exactly_when_the_speed_is_the_critical_speed():
    """Delta = v - v*.  On one side v = v* and Delta = 0; on the other v != v* and
    Delta != 0.  So 'prove Delta = 0' is exactly 'prove v = v*'; there is no third
    algebraic identity, and the child is a per-start decision, not a universal identity."""
    v, vs = unknown("v"), unknown("v times")
    if v == vs:
        return show(v - vs == 0)
    return show(v - vs != 0)


@theorem
def on_the_zero_defect_locus_equality_is_exactly_phi_zero():
    """On D = 0, Delta (S (v + v*)) = -Phi.  With S (v + v*) > 0, Delta = 0 iff Phi = 0.
    Stated without division: Delta = 0 and Delta * (S (v + v*)) = -Phi give Phi = 0."""
    S = unknown("S", above=0)
    v, vs = unknown("v", above=0), unknown("vstar", above=0)
    Phi, Delta = unknown("Phi"), unknown("Delta")
    with given(v > 0, vs > 0, Delta * (S * (v + vs)) == -Phi, Delta == 0):
        return show(Phi == 0)


# ============================================== 2. separation decides equality (Steps B and C)
#
# A computable phi > 0 with |Delta - A| <= phi/3 decides Delta = 0 by the test |A| < phi/2.
# The direction 'decidable => separation' searches for |A_n| > 2^-n and sets phi = |A_n| - 2^-n.


@theorem
def the_threshold_test_decides_a_positive_gap():
    """phi > 0, |Delta - A| <= phi/3.  If Delta >= phi then A >= 2phi/3 > phi/2, so the test
    |A| < phi/2 answers 'not zero', correctly."""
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
    """Every error bound c*phi with 0 <= c < 1/2 works; the safe constant phi/3 is not special.
    At c >= 1/2 the two sides meet and the test can fail (strictness is required)."""
    c, p = unknown("c"), unknown("p", above=0)
    with given(c >= 0, c < 1 / 2):
        return show(c * p < p / 2) and show((1 - c) * p > p / 2)


@theorem
def the_search_value_is_positive_and_below_delta():
    """Step C: the first n with |A_n| > 2^-n gives phi := |A_n| - 2^-n > 0 and Delta >= phi."""
    d, a, e = unknown("Delta"), unknown("A"), unknown("e")
    with given(e >= 0, d - a <= e, a - d <= e, a > e):
        phi = a - e
        return show(phi > 0) and show(d >= phi)


# =========================================== 3. no bracket rule anywhere certifies equality
#
# A total rule that reads only a rational bracket [lo, hi] with lo <= 0 <= hi is unsound at
# one of two values the bracket allows.  Narrowing never removes the alternative (e/2).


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
    """Take any answer.  If it says 'zero', it is wrong at the nonzero value g the bracket
    also allows; if it says 'not zero', it is wrong at the zero value the bracket also
    allows.  So a total rule that is a function of the bracket alone cannot be sound."""
    lo, hi, g, answer = unknown("lo"), unknown("hi"), unknown("g", above=0), unknown("answer")
    with given(lo <= 0, hi >= 0, g <= hi):
        if answer == 0:
            return show(g != 0) and show(lo <= g) and show(g <= hi)
        return show(0 == 0) and show(lo <= 0) and show(hi >= 0)


@theorem
def every_bracket_around_a_zero_holds_a_nonzero_value():
    """At any radius e > 0, e/2 is a nonzero value inside the bracket around 0.  So narrowing
    a bracket never removes the alternative, and no bracket proves that the value is exactly 0."""
    e = unknown("e", above=0)
    half = e / 2
    return show(half > 0) and show(half < e)


@theorem
def a_positive_limit_speed_is_above_half_itself_at_every_scale():
    """If the limit speed is c > 0 then c/2 > 0.  A finite lower bound on a limit speed never
    proves that the limit is 0; this is the same obstruction for 'R' -> 0'."""
    c = unknown("c", above=0)
    return show(c / 2 > 0) and show(c / 2 < c)


# ============================== 4. the D = 0 power-law gap (the quantitative partial result)
#
# On D = 0 with d4 != 0 and S > 2 C5/|d4|, FR1 gives |Phi| >= (|d4|/2) S^-2.  With
# v + v* <= M S^-1/2 on D = 0, |Delta| = |Phi|/(S (v + v*)) >= (|d4|/(2M)) S^(-5/2) > 0.
# So the natural rational-square candidates are provably off Sigma by a power law.


@theorem
def a_positive_leading_coefficient_keeps_phi_positive():
    """A = d4 u^4 > 0, B = C5 u^6 > 0, A > 2B.  With |Phi - A| <= B (FR1): Phi >= A - B >
    A/2 > 0.  Exact and linear in (A, B, Phi); no square root."""
    A, B = unknown("A", above=0), unknown("B", above=0)
    Phi = unknown("Phi")
    with given(A > 2 * B, Phi <= A + B, Phi >= A - B):
        return show(Phi >= A / 2) and show(A / 2 > 0)


@theorem
def a_negative_leading_coefficient_keeps_phi_negative():
    """A = (-d4) u^4 > 0, B = C5 u^6 > 0, A > 2B, |Phi + A| <= B: Phi <= -A + B < -A/2 < 0.
    Included so the sign case is not dropped."""
    A, B = unknown("A", above=0), unknown("B", above=0)
    Phi = unknown("Phi")
    with given(A > 2 * B, Phi <= -A + B, Phi >= -A - B):
        return show(Phi <= -A / 2) and show(-A / 2 < 0)


@theorem
def the_zero_defect_locus_is_a_power_law_gap_away_from_sigma():
    """On D = 0, d4 > 0: A = d4 u^4, B = C5 u^6, A > 2B, Phi >= A - B, W = v + v* <= M u,
    W > 0, M > 0, u > 0.  Then |Delta| = Phi u^2 / W >= (d4/(2M)) u^5 = (d4/(2M)) S^(-5/2).
    Checked in the cross-multiplied form, equivalent because W > 0."""
    A, B = unknown("A", above=0), unknown("B", above=0)
    M, u = unknown("M", above=0), unknown("u", above=0)
    Phi, W = unknown("Phi"), unknown("W", above=0)
    with given(
        A > 2 * B,
        Phi >= A - B,
        Phi * u**2 >= (A / 2) * u**2,
        M * u >= W,
        W > 0,
    ):
        return show(Phi * u**2 >= (A * u / (2 * M)) * W) and show((A * u / (2 * M)) * W >= 0)


@theorem
def the_circular_one_three_gap_has_the_rational_lower_bound_nine_over_224():
    """Circular 1:3 binary in its plane: d4 = 9/16, 2K = 12 < 16, so sqrt(2K) < 4 and
    M = sqrt(2K) + 3 < 7.  Hence |Delta| >= (9/16)/(2*7) S^(-5/2) = (9/224) S^(-5/2).
    Exact rational; the only irrational input (sqrt 12) is replaced by the rational bound 4."""
    must(9 * 9 == 81 and 16 * 2 * 7 == 224)
    must(Q(9, 16) / (2 * 7) == Q(9, 224))
    must(12 < 4**2 and 4 > 0)
    return show(Q(9, 224) > 0)


# ====================================== 5. the first rung, its threshold and its zero set
#
# FR1: |Phi - d4 S^-2| <= C5 S^-3.  With d4 != 0 the remainder is beaten only for
# S > C5/|d4|, and then Phi has the sign of d4: an exclusion, never an equality.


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


@theorem
def the_first_rung_coefficient_has_a_nonempty_zero_set():
    """d4 = (9/16)(1 - 3 cos^2 i).  In the orbit plane d4 = 9/16; at the magic angle
    cos^2 i = 1/3 it is 0; from the pole it is -9/8.  So {d4 = 0} is nonempty and no
    first-rung exclusion covers it."""
    prefactor = Q(6) * Q(3, 4) / (2 * Q(4))
    in_plane = prefactor * (1 - 3 * Q(0))
    magic = prefactor * (1 - 3 * Q(1, 3))
    pole = prefactor * (1 - 3 * Q(1))
    return (
        show(prefactor == Q(9, 16))
        and show(in_plane == Q(9, 16))
        and show(magic == 0)
        and show(pole == Q(-9, 8))
    )


# ================================================== 6. the degenerate V_8 locus and s1-l5
#
# V_8 = {d4 = ... = d8 = 0}.  Then Phi = O(S^-9/2) = O(u^9).  A nonzero rational state
# defect has the floor 1/(b2 d q).  If the floor beats the remainder the state is off Sigma.
# The s1-l5 exact point has h^2 = 49/3456, not a rational square, so it is not rational.


@theorem
def a_nonzero_defect_on_v8_is_excluded_above_the_ninth_power_threshold():
    """F >= 1/(b2 d q), |Phi| <= C u^9, 1/(b2 d q) > C u^9  =>  F - Phi > 0, so Delta > 0.
    Exact; the negative branch is the mirror.  u = S^(-1/2), so S^(9/2) > C b2 d q."""
    u = unknown("u", above=0)
    C, F, Phi = unknown("C", above=0), unknown("F", above=0), unknown("Phi")
    b2, dd, q = unknown("b2", above=0), unknown("d", above=0), unknown("q", above=0)
    with given(
        1 / (b2 * dd * q) <= F,
        Phi <= C * u**9,
        -Phi <= C * u**9,
        1 / (b2 * dd * q) > C * u**9,
    ):
        return show(F - Phi > 0)


@theorem
def the_l5_cancelling_spin_is_irrational():
    """3456 = 2^7 * 3^3 is not a perfect square (58^2 < 3456 < 59^2) and its squarefree part
    is 6 != 1, so 49/3456 is not a rational square: h = 7/sqrt(3456) is irrational.  The
    exact V_8 point of c3-p2-s1-l5 is therefore not a rational section state."""
    must(2**7 * 3**3 == 3456)
    must(58**2 < 3456 < 59**2)
    must(squarefree_part(3456) == 6)
    must(is_rational_square(49, 3456) is False)
    return show(Q(49, 3456) == Q(7) ** 2 / Q(3456))


# ==================================== 7. the product ansatz, energy, ladder and margins


@theorem
def the_circular_product_ansatz_has_a_nonzero_tidal_perturbation():
    """The squared tidal size is m3^2 a^2 / (R^2 + a^2/4)^3 > 0.  Checked exactly at
    m3 = 2, a = 1, R = 10: 4 / (100 + 1/4)^3 > 0.  The product ansatz is not a solution."""
    m3, a, R = Q(2), Q(1), Q(10)
    rho2 = R**2 + a**2 / 4
    val2 = m3**2 * a**2 / rho2**3
    must(rho2 == Q(401, 4))
    must(val2 > 0)
    return show(val2 > 0)


@theorem
def a_negative_energy_allows_both_a_zero_and_a_positive_asymptotic_speed():
    """M_in = 1, eps_inf = -2, M_out = 2: v_inf = 1 gives E = -1 < 0; v_inf = 0 gives
    E = -2 < 0.  Both have a bound pair.  So E < 0 does not force v_inf = 0; the boundary
    Delta = 0 is a genuine extra condition."""
    M_in, eps_inf, M_out = Q(1), Q(-2), Q(2)
    E_slow = M_in * eps_inf + (M_out / 2) * Q(0) ** 2
    E_fast = M_in * eps_inf + (M_out / 2) * Q(1) ** 2
    must(E_slow == Q(-2) and E_slow < 0)
    must(E_fast == Q(-1) and E_fast < 0)
    return show(E_slow < 0 and E_fast < 0)


@theorem
def an_even_rung_gains_half_a_power_and_no_more():
    """The a-priori denominator of P_N carries S^(N/2) and the rung condition S^((N+1)/2).
    Their quotient is S^(1/2) for every N; the even examples N = 4, 6 are checked.  No rung
    certifies equality; each only excludes."""
    return show((4 + 1) / 2 - 4 / 2 == 1 / 2) and show((6 + 1) / 2 - 6 / 2 == 1 / 2)


@theorem
def the_family_margins_are_strict():
    """H16's compact family K requires inner energy <= -e0 < 0 and spin >= s_min > 0.
    The LEAF_B kind-P definition imposes neither at the crossing, so admissibility is a
    scoping hypothesis, not a consequence."""
    smin, e0 = unknown("s_min", above=0), unknown("e0", above=0)
    return show(smin > 0) and show(e0 > 0)


# ============================================================== the inputs not shown


@theorem
def h16_critical_speed_graph_and_trichotomy():
    """H16 (note 16; a hand proof whose header says it needs review, not read here).  For
    S >= S0 and inner data in K: v* exists, is unique and continuous; the turn set is
    (0, v*), the fast-escape set is (v*, vmax]; an unresolved shot has R -> infinity,
    R' -> 0, and the inner state stays in K.  Every dynamical statement rests on this."""
    return sorry(
        "H16: critical speed graph, sign trichotomy, unique unresolved speed and the "
        "R -> infinity, R' -> 0 tail (note 16; hand proof under review)"
    )


@theorem
def delta_is_computable_at_the_actual_crossing():
    """B1.  The crossing state x_k of a rational start is a computable real point of K (a7),
    and v* is computable at rational data (H16(a,c)) and Lipschitz in d (H16(f), J6).  A
    computable function with a computable modulus extends to computable reals of K, so
    Delta_k = v_k - v*(d_k) is a computable real on the promise D_glob."""
    return sorry(
        "B1: Delta_k computable at the actual crossing: H16(a,c,e,f), J6 (computable "
        "modulus of v*), a7 (computable crossing state)"
    )


@theorem
def a_computable_separation_for_delta_exists():
    """B2, the hard core.  A computable phi(x0, k) > 0 with Delta_k != 0 => |Delta_k| >= phi.
    By the threshold arithmetic above its existence is equivalent to the decidability of the
    crossing equality on the whole family.  Not proved here, not excluded.  No uniform phi can
    exist once Sigma meets the closure of the admissible region, so a phi must be pointwise."""
    return sorry(
        "B2: computable separation phi for Delta at the actual crossing (the P2 core; "
        "equivalent to Z_glob decidable by Steps B and C)"
    )


@theorem
def a_rational_point_on_the_zero_set_exists_or_not():
    """B3.  A rational point z in Z gives only the sound point verifier 'accept x iff x = z'
    (Proposition E): it is not a complete verifier for the whole family, and with Post it does
    not by itself give a decider.  Emptiness makes the child vacuous on rational starts but
    yields no constant phi = 1.  No rational point is exhibited and none is excluded, so this
    is open in both directions.  B3 is separate from B2 and neither implies the other."""
    return sorry(
        "B3: Z_glob contains a rational start, or Z_glob is empty (Proposition E; the "
        "existence question)"
    )


@theorem
def post_joins_the_two_semi_decisions():
    """B4.  Post's theorem: a set and its complement both c.e. is decidable.  With Delta
    computable, Delta != 0 is c.e.; a certificate scheme enumerates Delta = 0; the two
    together decide it.  Textbook recursion theory, not formalised here."""
    return sorry("B4: Post's theorem: c.e. and co-c.e. implies decidable (textbook)")


@theorem
def the_last_crossing_reading_needs_nopos_and_hypothesis_a():
    """P1(b').  R -> infinity, NOPOS and hypothesis A (the last outward crossing is
    admissible) give R' -> 0 and Delta = 0 at that crossing.  This makes the two readings of
    the child one statement for a start already known to be kind P; it is not a recognition
    procedure, because R -> infinity and NOPOS are the conclusions sought."""
    return sorry(
        "P1(b'): NOPOS + hypothesis A + R -> infinity give R' -> 0 and Delta = 0 at the "
        "last outward crossing (p1-zero-speed-iff-gap-zero, read in full)"
    )


# Prints:
#
#     b6-focus-p-p2: the P2 child is NOT closed.  Reduced exactly to a computable
#     separation / rational point; the exact bracket obstruction is checked.  6 named
#     sorries: H16, B1, B2, B3, B4, P1(b').
#
@main
def b6_focus_p_p2():
    print(
        "b6-focus-p-p2: the P2 child is NOT closed. Reduced exactly to a computable "
        "separation / rational point; the exact bracket obstruction is checked. 6 named "
        "sorries: H16, B1, B2, B3, B4, P1(b')."
    )
