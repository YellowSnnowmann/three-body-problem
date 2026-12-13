"""Leaf c3-p2-s1-l3-liouville-gap-ladder: scalar checks and named sorries.

Notation (as in the .md): D = S w - 2K, the F of Theorem D (= S F(0) for the F(0) of the lemma).
Phi(x', S) is the critical value of D, the graph of Theorem A. t = S^(-1/2) > 0. d_k(x') are the
coefficients of l1, Phi_N = sum_{k=4}^N d_k t^k, |Phi - Phi_N| <= C_N t^(N+1).

Joins by reading (no program checks them); the hand proofs are in the .md file:
  1. L1 of c3-p2-s1-l1 (read): the expansion of Phi with d_k independent of S, d_5 = 0, and the
     remainder bound, which rests on the sorry NF_N there. Restated here as the sorry EXPANSION.
  2. Theorem A of p2-equality-is-stable-manifold (read): Delta = v - v*(d; S), negative = turn,
     positive = fast escape, on H16. With dD/dv = 2 S v > 0 this gives sign(Delta) = sign(D - Phi).
  3. Theorem D and Proposition W of p2-rational-start-diophantine (read): D != 0 gives
     |D| >= 1/g, and on Sigma |D| <= C_F S^-2.
  4. L2a and L2b of c3-p2-s1-l2 (read): d_4 in Q(r0), degree <= 2; d_k for k <= 18 algebraic in a
     tower of degree <= 16 (hand, J-SCHEME there). Used only to make thresholds effective.
  5. The Liouville inequality: textbook, not looked up; hand proof in the .md (norm form).
No float run is used. No outside paper is used.
"""

from chemlean import *

# ---------------------------------------------------------------------------------------------
# Section 3 of the .md: the descent on the exceptional set D = 0 of Theorem D.
# ---------------------------------------------------------------------------------------------


@theorem
def one_rung_suffices_once_the_lower_coefficients_vanish():
    """D = 0 on Sigma means Phi = 0. If d_4 = ... = d_(N-1) = 0 then Phi_N = d_N t^N, so
    |d_N| t^N = |Phi_N - Phi| <= C t^(N+1). For t > 0 this gives |d_N| <= C t. N = 4 shown;
    every N is the same division by t^N."""
    d, C, t = unknown("d", above=0), unknown("C", above=0), unknown("t", above=0)
    with given(d * t**4 <= C * t**5):
        return show(d <= C * t)


@theorem
def one_rung_suffices_at_order_eight():
    """The same at N = 8, the order where l4 says the circular magic angle dies."""
    d, C, t = unknown("d", above=0), unknown("C", above=0), unknown("t", above=0)
    with given(d * t**8 <= C * t**9):
        return show(d <= C * t)


@theorem
def the_threshold_is_free_of_the_arithmetic_of_S():
    """Contrapositive with s = S^(1/2) = 1/t: if s > C / delta, where delta <= |d_N| is any lower
    bound, then |d_N| t^N > C t^(N+1): x is not in Sigma. No denominator of S enters."""
    delta, C, s = unknown("delta", above=0), unknown("C", above=0), unknown("s", above=0)
    with given(s * delta > C):
        return show(delta / s**4 > C / s**5)


@theorem
def circular_one_three_binary_in_its_plane_has_d4_nine_sixteenths():
    """l1 (b): d_4 = (K mu a^2 / (2 m)) [1 - 6|A|^2 - 3 (s.e)^2/(m a) + 15 (A.e)^2]. Masses 1, 3, 2:
    K = 6, mu = 3/4, m = 4; circular a = 1, A = 0, e in the plane (s.e = 0)."""
    K, mu, m, a = 6, 3 / 4, 4, 1
    return K * mu * a**2 / (2 * m) * (1 - 0 - 0 + 0) == 9 / 16


@theorem
def circular_one_three_binary_seen_from_the_pole_has_d4_minus_nine_eighths():
    """Same binary, e along the spin: (s.e)^2 = m a, bracket 1 - 3 = -2."""
    K, mu, m, a = 6, 3 / 4, 4, 1
    return K * mu * a**2 / (2 * m) * (1 - 3 * (m * a) / (m * a)) == -9 / 8


@theorem
def worked_irrational_d4_has_the_norm_of_its_minimal_polynomial():
    """l2 worked start: d_4 = al + be sqrt 2, al = 210573/76880, be = 4113/19220. Its norm
    al^2 - 2 be^2 is the constant term over the leading one of 6150400 t^2 - 33691680 t + 45577161,
    and its trace 2 al is 33691680 / 6150400. Exact, no root used."""
    al, be = 210573 / 76880, 4113 / 19220
    return al**2 - 2 * be**2 == 45577161 / 6150400 and 2 * al == 33691680 / 6150400


@theorem
def liouville_for_a_quadratic_number_through_its_norm():
    """d d' = n with |n| >= nmin > 0 (a nonzero rational of bounded denominator) and |d'| <= h:
    then |d| >= nmin / h. Positive representatives."""
    d, dc, n, nmin, h = (unknown(x, above=0) for x in ("d", "dc", "n", "nmin", "h"))
    with given(d * dc == n, n >= nmin, dc <= h):
        return show(d >= nmin / h)


@theorem
def worked_irrational_d4_is_at_least_two_and_a_half():
    """Effective lower bound for the worked d_4 by the norm: n = 45577161/6150400, conjugate
    al - be sqrt 2 <= al (be > 0), so d_4 >= n / al. Check n / al > 5/2 exactly."""
    al = 210573 / 76880
    n = 45577161 / 6150400
    return n / al > 5 / 2


# ---------------------------------------------------------------------------------------------
# Section 2 of the .md: the rung test off D = 0 and how it relates to Theorem D.
# ---------------------------------------------------------------------------------------------


@theorem
def a_nonzero_rational_with_denominator_c_has_size_at_least_one_over_c():
    """P = f / c with f a nonzero integer: |P| >= 1 / c (take f >= 1)."""
    f, c = unknown("f", above=0), unknown("c", above=0)
    with given(f >= 1):
        return show(f / c >= 1 / c)


@theorem
def the_sign_of_P_N_is_the_sign_of_D_minus_Phi_beyond_the_remainder():
    """D - Phi = P_N - rho_N with |rho_N| <= r. If P_N > r then D - Phi > 0 (fast escape by
    Theorem A); the case P_N < -r is the mirror image (turn)."""
    P, rho, r = unknown("P"), unknown("rho"), unknown("r", above=0)
    with given(P > r, rho <= r):
        return show(P - rho > 0)


@theorem
def an_even_rung_with_a_priori_denominators_certifies_only_inside_theorem_D():
    """Rational d_k, S = s^2 with s whole. Rung 4 with the a priori denominator g B4 s^4 succeeds
    iff C4 g B4 s^4 < s^5, i.e. s > C4 g B4. Theorem D succeeds iff CF g < s^4. Once
    s^3 >= CF / (C4 B4), the first implies the second."""
    s, g, B4, C4, CF = (unknown(x, above=0) for x in ("s", "g", "B4", "C4", "CF"))
    with given(s > C4 * g * B4, s**3 * C4 * B4 >= CF):
        return show(CF * g < s**4)


@theorem
def an_odd_rung_with_a_priori_denominators_gains_no_power_of_S():
    """Rational d_k, S = u whole, N odd: the a priori denominator of P_N carries u^((N+1)/2) and
    the remainder is C u^(-(N+1)/2). With w = u^((N+1)/2), 1/(G w) > C / w is G C < 1: no
    condition on S at all, so the rung certifies nothing as S grows."""
    G, C, w = unknown("G", above=0), unknown("C", above=0), unknown("w", above=0)
    with given(1 / (G * w) > C / w):
        return show(G * C < 1)


@theorem
def the_height_of_the_state_is_at_least_S_so_a_cone_in_H_alone_is_empty():
    """S = n / d in lowest terms has height max(n, d) >= S. If 1 <= S <= H then S^5 <= H^5: the
    lemma's cone S^((N+1)/2) > C H^beta with beta >= (N+1)/2 (here N = 4) selects no state."""
    S, H = unknown("S", above=0), unknown("H", above=0)
    with given(S >= 1, H >= S):
        return show(S**5 <= H**5)


# ---------------------------------------------------------------------------------------------
# Named sorries.
# ---------------------------------------------------------------------------------------------


@theorem
def the_critical_value_has_the_expansion_of_l1_with_a_uniform_remainder():
    """EXPANSION: for (x', S) in the compact family with S >= S0, Phi(x', S) =
    sum_{k=4}^N d_k(x') S^(-k/2) + rho_N with |rho_N| <= C_N S^(-(N+1)/2), d_k independent of S
    and d_5 = 0. Read from l1 (its corrected L1), which rests on its sorries NF_N and CHART."""
    return sorry(
        "EXPANSION: l1's L1, the remainder bound for the critical value as a graph; "
        "rests on NF_N (finite-order normal form on the infinite horizon) and CHART in l1"
    )


@theorem
def liouville_for_algebraic_numbers_of_any_degree():
    """LIOUVILLE: alpha != 0 algebraic of degree e, c alpha integral, |sigma alpha| <= h for the
    other conjugates (h >= 1): |alpha| >= c^(-e) h^(-(e-1)). Hand proof in the .md; the program
    has the degree-2 core only."""
    return sorry("LIOUVILLE: textbook, not looked up; hand proof in the .md, degree 2 in the program")


@theorem
def a_rational_first_crossing_on_sigma_with_large_S_is_decided():
    """What is NOT shown, and what deciding c3-p2 on first crossings still needs: (A) no rational
    state with D != 0 and den(D) >= S^2/C_F lies on Sigma; (B) Phi(x', .) has no zero at a
    rational S with 2KS a square in the bounded window S0 <= S <= T(x'); (C) the all-order
    exceptional set V_inf = {d_k = 0 for every k} has no rational point."""
    return sorry(
        "OPEN: (A) large-denominator states with D != 0, (B) the bounded window on D = 0, "
        "(C) rational points of V_inf; none is decided by the ladder"
    )


# Prints:
#
#     rung 4 threshold factor for the circular 1:3 binary in its plane: 16/9
#
@main
def report():
    print("rung 4 threshold factor for the circular 1:3 binary in its plane:", 1 / (9 / 16))
