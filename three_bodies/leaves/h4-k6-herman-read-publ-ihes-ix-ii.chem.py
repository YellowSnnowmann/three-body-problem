"""Scalar checks for h4-k6-herman-read-publ-ihes-ix-ii (see the markdown beside it).

This leaf reads Herman, Publ. IHES 49 (1979): [H,II] §2 and §7, [H,III.4] §4, [H,IX] §5, and the
Annexe; and Herman, Asterisque 144 (1986), §4.  It discharges the two sorries of
r3-k6-herman-p-formulas-valid:

  S1  rotation_number_shift_exists_and_is_continuous     ([H,II] §2,§7, [H,III.4] §4)
  S2  openness_and_continuity_of_the_conjugacy_h_in_10_3 ([H,IX] §5, via the Annexe)

The analysis is proved by hand in the markdown.  What this program checks is the exact arithmetic of
the chain; what it cannot check is named as `sorry` below.

This (escalation) pass established a precise obstruction (markdown Part E): the four blocks the task
named (Ast. 144 10.3, 9.3/9.6, 11.8/11.9, [H,IX]/[H,II-III]) do NOT discharge the two sorries.  Two
floors are outside them:

  O1  S2's existence of h in D^{2,2} is IX.5.1, whose printed proof reaches D^{2,2} only through
      VII.2.8, whose base is the Annexe's local conjugacy theorem (2.2) <- Arnold's theorem (5.2),
      a Ruessmann/Newton small-divisor theorem (Annexe §3-§8, pp. 205-230).  Not read as a proof.
      (Floor of the PRINTED route only: the sibling read-10-3-conjugacy §6 reaches the same
      existence by Schauder-Tychonoff, Asterisque 103-104 IV.4.2, also outside the four blocks.)
  O2  S1's uniqueness 4.1.1 case 2 rests on Lemma 4.1.4, whose printed proof uses [H,II] §7.1 (the
      semi-conjugacy g) and §7.2 (the invariant Cantor set F).  [H,II] §2 was read; §7 was not.

And, structurally: under the strict rule a reading is itself a join, so no amount of reading makes
status = proved / strict_closed = true.

The chain of IX.5.1 (fundamental theorem), each step read in the source with its printed proof:
  VIII.2.4  |f^{q_n} - Id - p_n|_0 = O(q_n^{-1+eps})          (via Deligne VIII.2.2)
  IX.4.18   sup_{0<=i<=q_n} |Df^i|_0 = O(q_n^{eps})
  IX.2.3    |D^2 f^{q_n}|_0 = O(q_n^{1/2+eps})
  VIII.3.2  Hadamard: |Df^{q_n}-1|_0 <= (2|f^{q_n}-Id-p_n|_0 |D^2 f^{q_n}|_0)^{1/2}
  IX.1.8    delta -> eps < delta/(1+delta)
  VII.2.8   regularity upgrade, resting on the Annexe A.2 (Arnold (5.2))  -- the floor, O1

Joins made by reading (no program here checks them):
  J-A  constant type => condition A (VIII.2.3); the golden-ratio product is empty.
  J-B  Markov-Kakutani / Krylov-Bogolyubov: an invariant probability measure exists.  Quoted.
  J-C  a homeomorphism of T^1 commuting with an irrational rotation is a translation.  Read.
  J-D  Baire: a first-class Baire function on a Baire space has a point of continuity.  Quoted.
  J-E  condition A => Roth type (IX.(3.8)).  Read.
  J-F  D^{3,2} subset C^2; 10.3 step 4 lifts IX.5.1 from smooth f to f in D^{3,2}.  Read.
  J-G  Denjoy's theorem (chapter VI) is QUOTED, not opened.
  J-H  O2: [H,II] §7.1/§7.2 (semi-conjugacy and invariant Cantor set), needed for 4.1.4.
  J-I  O1: the Annexe's inner estimates (Annexe §5.B-C, §3-§4) are a summary, not a proof.
"""

from chemlean import *

# ------------------------------------------------------- the exponent arithmetic of IX.5.1


@theorem
def hadamard_exponent_is_minus_a_quarter():
    """IX.5.1: |f^{q_n} - Id - p_n|_0 = O(q_n^{-1+eps}) (VIII.2.4) and |D^2 f^{q_n}|_0 =
    O(q_n^{1/2+eps}) (IX.2.3).  Hadamard VIII.3.2 gives |Df^{q_n} - 1|_0 <=
    (2 |f^{q_n} - Id - p_n|_0 |D^2 f^{q_n}|_0)^{1/2}, so the exponent is (-1 + 1/2)/2 = -1/4,
    and the eps terms (eps + eps)/2 = eps."""
    e = unknown("e")
    with given(e >= 0):
        return (
            show((-1 + 1 / 2) == -1 / 2) and show((-1 / 2) / 2 == -1 / 4) and show((e + e) / 2 == e)
        )


@theorem
def conjugacy_exponent_is_one_fifth():
    """IX.(1.8): if |Df^{q_n} - 1|_0 = O(q_n^{-delta}) then f is C^{1+eps}-conjugate for
    eps < delta/(1+delta).  With delta = 1/4 this is (1/4)/(1 + 1/4) = 1/5, below 1/4."""
    return show((1 / 4) / (1 + 1 / 4) == 1 / 5) and show(1 / 5 < 1 / 4) and show(1 / 5 < 1 / 2)


@theorem
def hadamard_inequality_gives_the_bound():
    """The order step of Hadamard VIII.3.2: with A = |f^{q_n} - Id - p_n|_0, B = |D^2 f^{q_n}|_0,
    C = |Df^{q_n} - 1|_0, if C^2 <= 2 A B and 2 A B <= D^2 with A, B, C, D >= 0, then C <= D."""
    A, B, C, D = unknown("A"), unknown("B"), unknown("C"), unknown("D")
    with given(A >= 0, B >= 0, C >= 0, D >= 0, C * C <= 2 * A * B, 2 * A * B <= D * D):
        return show(C <= D)


@theorem
def derivative_exponents_combine_to_one_quarter():
    """B.1.3/B.1.4: the exponent of |D^2 f^{q_n}|_0 is 1/2 + eps (IX.2.3) and of
    |f^{q_n} - Id - p_n|_0 is -1 + eps (VIII.2.4); adding and halving gives -1/4 + eps."""
    e = unknown("e")
    with given(e >= 0):
        return show(((-1) + 1 / 2) / 2 == -1 / 4) and show((1 / 2) + 1 / 2 == 1)


@theorem
def annexe_neighbourhood_is_available():
    """B.1.6 / VII.2.8: with eps_1 > 0 small the condition 2(1 + eps_1) < r for r >= 3 holds, so the
    Annexe's C^{2+eps_1}-neighbourhood of R_alpha meets F_alpha^r.  Model: with 0 < x <= 1/100,
    2(1 + x) < 3 <= r.  (The Annexe's own proof is the floor O1.)"""
    x = unknown("x")
    with given(x > 0, x <= 1 / 100):
        return show(2 * (1 + x) < 3)


# ------------------------------------------------------- the shift bound of Ast. 144 4.3


@theorem
def shift_bound_from_a_zero_of_the_displacement():
    """A.6.1: lambda_alpha(f) is the unique lambda with rho(R_lambda o f) = alpha.  For
    f = Id + psi, (2.4) with n = 1 applied to R_lambda o f says
    (R_lambda o f) - R_alpha = (lambda - alpha) + psi
    vanishes somewhere, so lambda - alpha = -psi(x_0) and |lambda - alpha| <= ||psi||_C0.
    Printed in Ast. 144 4.3 (from 4.2 (v)).  Model: with p = alpha - lambda and -m <= p <= m, both
    lambda - alpha <= m and alpha - lambda <= m."""
    m, p, lam, alpha = unknown("m"), unknown("p"), unknown("lam"), unknown("alpha")
    with given(m >= 0, -m <= p, p <= m, p == alpha - lam):
        return show(lam - alpha <= m) and show(alpha - lam <= m)


@theorem
def shifted_graph_sup_is_twice_psi1_sup():
    """The parent leaf 1.1/1.2 step, from the bound: psi = psi1 + (lambda_alpha(psi1) - alpha),
    with ||psi1||_C0 <= s and |lambda_alpha - alpha| <= s, so ||psi||_C0 <= 2 s."""
    s, p, q = unknown("s"), unknown("p"), unknown("q")
    with given(s >= 0, -s <= p, p <= s, -s <= q, q <= s):
        return show(p + q <= 2 * s) and show(p + q >= -2 * s)


@theorem
def shift_lies_in_the_interval_minus_two_two():
    """III.4.2.1, the bound used for the closed graph: normalize rho(f) in [-1,1] and alpha in
    [-1,1].  By (2.9) rho(R_{-2} o f) = -2 + rho(f) <= -1 <= alpha and rho(R_2 o f) =
    2 + rho(f) >= 1 >= alpha, so by monotonicity lambda_alpha(f) lies in [-2,2]."""
    rho, alpha = unknown("rho"), unknown("alpha")
    with given(rho >= -1, rho <= 1, alpha >= -1, alpha <= 1):
        return show(-2 + rho <= alpha) and show(alpha <= 2 + rho)


@theorem
def golden_ratio_satisfies_condition_A():
    """Join J-A: for alpha of constant type the partial quotients a_i are bounded by K, so with
    B = (1+K)^2 every factor (1+a_i)(1+a_{i+1}) <= B and the product of condition A (*) is empty.
    For the golden ratio a_i = 1 and B = 4: (1+1)(1+1) = 4 <= 4."""
    return show((1 + 1) * (1 + 1) == 4) and show((1 + 1) * (1 + 1) <= 4)


# ------------------------------------------------------- the steps read but not machine-checked


@theorem
def rotation_number_properties_4_2_i_vi():
    """(S1, part) Ast. 144 4.2 (i)-(vi) = [H,II] §2 and [H,III.4] §4: (i) rho is C^0-continuous
    (II.2.7); (ii) rho(R_1 o f) = rho(f) + 1 (II.2.9); (iii) rho(R_alpha) = alpha (II.2.8);
    (iv) rho(f) = rho(g^-1 o f o g) (II.2.10); (v) f^n - R_{n alpha} vanishes somewhere (II.2.4);
    (vi) if alpha in R-Q and rho(R_lambda o f) = rho(f) then lambda = 0 ([H,III.4.1.1]).  Read."""
    return sorry("Herman [H,II] §2, [H,III.4] §4 (Ast. 144 4.2 (i)-(vi)): read")


@theorem
def poincare_rotation_number_exists_and_is_continuous():
    """(S1, part) [H,II] 2.3, 2.5, 2.7: for f = Id + phi in D^0(T^1) and mu an f-invariant
    probability measure (Markov-Kakutani, quoted), rho(f) := mu(phi) = lim_k (f^k(x) - x)/k exists,
    with |f^k - Id - k rho(f)|_0 < 1 (2.5); and rho is C^0-continuous (2.7).  Read."""
    return sorry("Herman [H,II] 2.3, 2.5, 2.7: rotation number exists and is C^0-continuous (read)")


@theorem
def arnold_shift_uniqueness_4_1_1_case1():
    """(S1, part) [H,III.4.1.1] case 1: if rho(f) = alpha in R-Q and f is C^0-conjugate to R_alpha,
    then rho(R_lambda o f) = rho(f) implies lambda = 0.  Proof (read) via Lemma 4.1.3 and II.2.4.
    Only [H,II] §2 and [H,III.4] §4 are used."""
    return sorry("Herman [H,III.4] 4.1.1 case 1 (f conjugate to R_alpha): read")


@theorem
def semi_conjugacy_exists_ii_7_1():
    """(S1, part; NEW floor O2) [H,II] 7.1: for f in D^0(T^1) with rho(f) = alpha in R-Q there is
    g: R -> R, continuous monotone non-decreasing, g - Id in C^0(T^1) of degree 1, with
    g o f = R_alpha o g; built from an f-invariant probability measure mu by g(x) = int_0^x dmu.
    READ this pass from Publ. IHES 49 ch. II §7 (pp. 24-25); needed for Lemma 4.1.4 (case 2)."""
    return sorry("Herman [H,II] 7.1: the semi-conjugacy g of f to R_alpha (read; NEW)")


@theorem
def invariant_cantor_set_ii_7_2():
    """(S1, part; NEW floor O2) [H,II] 7.2.1, 7.2.3: with F = supp(mu), g is a homeomorphism iff
    F = T^1; if F != T^1 then f is not C^0-conjugate to R_alpha and F is the unique minimal
    invariant Cantor set (a closed set with no isolated point and empty interior).  READ this pass
    from Publ. IHES 49 ch. II §7 (pp. 25-26); needed for Lemma 4.1.4 (case 2)."""
    return sorry("Herman [H,II] 7.2: the invariant Cantor set F is the minimal set (read; NEW)")


@theorem
def arnold_shift_uniqueness_4_1_1():
    """(S1, part) [H,III.4] 4.1.1 (Arnol'd): if rho(f) = alpha in R-Q and rho(R_lambda o f) =
    rho(f), then lambda = 0.  Case 1 (f conjugate) uses II.2.4/4.1.3; case 2 (f not conjugate) uses
    the semi-conjugacy g ([H,II] 7.1) and the invariant Cantor set ([H,II] 7.2) via Lemma 4.1.4.
    Assembled here from the three read steps; case 2 is the NEW dependence O2."""
    return (
        arnold_shift_uniqueness_4_1_1_case1()
        and semi_conjugacy_exists_ii_7_1()
        and invariant_cantor_set_ii_7_2()
    )


@theorem
def closed_graph_lemma_4_2_2():
    """(S1, part) [H,III.4] 4.2.2: a map from a metrizable space into a compact metrizable space
    with closed graph is continuous.  Read as an exercise; proved in two lines in the markdown."""
    return sorry("Herman [H,III.4] 4.2.2: closed graph into a compact space is continuous (read)")


@theorem
def denjoy_topological_conjugacy():
    """(chain base) Denjoy's theorem, chapter VI of Publ. IHES 49: a C^1 circle diffeomorphism with
    Df of bounded variation and irrational rotation number is topologically conjugate to the
    rotation, by an order-preserving homeomorphism.  QUOTED, chapter VI not opened; used in
    VIII.2.2's order argument and in the alternatives to 4.1.1 case 1."""
    return sorry("Herman [H,VI]: Denjoy's topological conjugacy (quoted, chapter VI not opened)")


@theorem
def deligne_geometric_inequality_viii_2_2():
    """(chain) VIII.2.2 (Deligne): for every eps > 0 and B >= 2 there is W_0 > 0 such that if
    W = sup_n |Log Df^{q_n}|_C0 < W_0 and (a_{n+1})(a_{n+1}+1) >= B, the ratio
    (f^{q_n}(x) - x - p_n)/(f^{q_{n-2}}(x) - x - p_{n-2}) is between (q_n/q_{n-2})^{1-eps} and
    (q_n/q_{n-2})^{1+eps} up to constants.  Read with its printed proof (steps 1-6)."""
    return sorry("Herman [H,VIII] 2.2: Deligne's geometric inequality (read; uses Denjoy)")


@theorem
def increase_of_iterates_derivative_ix_4_18():
    """(chain) IX.4.18: for f in D^3(T^1) with rho(f) = alpha in A, for every eps > 0,
    sup_{0<=i<=q_n} |Df^i|_0 = O(q_n^eps).  Read with its printed proof (4.1)-(4.18), from (3.9),
    (3.11), (4.15)."""
    return sorry("Herman [H,IX] 4.18: sup_{i<=q_n}|Df^i|_0 = O(q_n^eps) (read)")


@theorem
def second_derivative_of_iterates_ix_2_3():
    """(chain) IX.2.3: for f in D^2(T^1) with rho(f) = alpha irrational,
    |D^2 f^{q_n}|_0 <= C q_n^{1/2} sup_{0<=i<q_n}|Df^i|_0.  Read with its printed proof
    (2.1), (2.2); uses Denjoy's inequality."""
    return sorry("Herman [H,IX] 2.3: |D^2 f^{q_n}|_0 <= C q_n^{1/2} sup|Df^i|_0 (read)")


@theorem
def hadamard_convexity_inequalities_viii_3():
    """(chain) VIII.3.1.1 interpolation and VIII.3.2 Hadamard: for phi in C^2(T^1),
    |D phi|_0 <= (2 |phi|_0 |D^2 phi|_0)^{1/2}.  Read with their printed proofs (Taylor)."""
    return sorry("Herman [H,VIII] 3.1.1, 3.2: Hadamard convexity inequalities (read)")


@theorem
def conjugacy_criterion_ix_1_8():
    """(chain) IX.1.6, 1.7, 1.8: for alpha of Roth type, if |Df^{q_n} - 1|_0 = O(q_n^{-delta}) then
    f is C^{1+eps}-conjugate to R_alpha for eps < delta/(1+delta).  Read with printed proofs;
    condition A => Roth type by IX.(3.8)."""
    return sorry("Herman [H,IX] 1.6-1.8: the C^{1+eps}-conjugacy criterion (read)")


# ------------------------------------------------------- the Annexe A.2: summary read, proof not


@theorem
def annexe_approximation_6_1():
    """(Annexe) (6.1) (Bernstein-Jackson-Moser): a C^r function is approximated by trigonometric
    polynomials of degree <= 2^i with |phi - psi_i|_{C^r} <= C(r) 2^{-ri}.  Read (book pp. 221-224);
    used by the Moser reduction (ch 7 A)."""
    return sorry("Herman [H,Annexe] (6.1): the approximation theorem (read)")


@theorem
def annexe_arnold_theorem_5_2():
    """(Annexe; floor O1) (5.2) (Arnold / Moser / Ruessmann): for alpha diophantine and f_0 in U_1
    with F(f_0, phi_0) small there are eps_0 > 0 and C (depending only on alpha and delta) such
    that for f close to f_0 with |f - f_0| and the residual <= eps <= eps_0, there is
    Delta_psi = (Delta_lambda, Delta_g) in R x C^{2+delta}(T^1) with F(f, phi_0 + Delta_psi) = 0,
    the printed bounds, and continuous dependence on f.  The STATEMENT was read (book p. 213); the
    proof (parts A-D, pp. 213-220) and the Ruessmann-Newton estimates are NOT read."""
    return sorry("Herman [H,Annexe] (5.2): Arnold's theorem (statement read; proof NOT read)")


@theorem
def annexe_newton_inversion():
    """(Annexe; floor O1) ch 5 A-B (Ruessmann Newton scheme): L(f, phi) is a right inverse of
    dF(f, phi) to a quadratic error term, built from the exact inverse L_alpha^{-1} of the
    linearised equation (Annexe (4.1)) via (B.3), (B.9), (B.11), with the fundamental estimates
    (B.19), (B.20), (B.22); the iteration converges quadratically.  The OUTLINE was read
    (book pp. 213-217); the estimates themselves are NOT transcribed or checked."""
    return sorry("Herman [H,Annexe] 5 A-B: Newton inversion (outline read; estimates NOT read)")


@theorem
def annexe_moser_reduction_ch7():
    """(Annexe; floor O1) ch 7 (Moser): (5.2) implies the local conjugacy theorem (2.2): the
    neighbourhood V, the recursion f_i -> f_{i+1} applying (5.2) at each step, the limit s, the
    C^r/C^infty/C^omega regularity and the continuity of s.  STRUCTURE read (book pp. 224-228);
    the proof is NOT read."""
    return sorry("Herman [H,Annexe] ch 7: the Moser reduction (structure read; proof NOT read)")


@theorem
def local_conjugacy_annexe_A_2():
    """(chain base) Annexe A.2 of Publ. IHES 49 (= (2.2)): the local Arnold-Moser conjugacy theorem.
    Invoked by VII.2.8.  This is the FLOOR of the existence tower.  THIS PASS CORRECTS THE PREVIOUS
    PASS: it was read only at the level of statements (2.2), (5.2), (6.1) and the iteration outline;
    the inner estimates were NOT read.  So it remains a floor, O1, not a read theorem."""
    return (
        annexe_arnold_theorem_5_2()
        and annexe_newton_inversion()
        and annexe_approximation_6_1()
        and annexe_moser_reduction_ch7()
    )


@theorem
def continuity_of_f_to_h_corollary_5_2():
    """(S2, part) [H,IX] Corollaire 5.2: f -> (lambda, g) is continuous in the C^infty topology, via
    IV.Prop (5.1.2) (S_k(f) -> g in C^r, read) and Baire (quoted).  Read."""
    return sorry("Herman [H,IX] 5.2: continuity of f -> h (read; uses IV.5.1.2 and Baire)")


# ------------------------------------------------------- the chain and the two sorries, discharged


@theorem
def existence_of_the_conjugacy_fundamental_theorem_ix_5_1():
    """(S2, existence) [H,IX] 5.1: for 3 <= r <= omega, f in D^r(T^1), rho(f) = alpha in A, and
    every beta > 0, f is C^{r-1+beta}-conjugate to R_alpha.  The printed proof (book p. 127) is
    transcribed in Part B: the estimates (chain), Hadamard, the criterion IX.1.8, and the
    regularity upgrade VII.2.8, whose base is the Annexe A.2 (floor O1)."""
    return (
        denjoy_topological_conjugacy()
        and deligne_geometric_inequality_viii_2_2()
        and increase_of_iterates_derivative_ix_4_18()
        and second_derivative_of_iterates_ix_2_3()
        and hadamard_convexity_inequalities_viii_3()
        and conjugacy_criterion_ix_1_8()
        and local_conjugacy_annexe_A_2()
        and hadamard_exponent_is_minus_a_quarter()
        and derivative_exponents_combine_to_one_quarter()
    )


@theorem
def rotation_number_shift_exists_and_is_continuous():
    """(S1, discharged) [H,II] §2, §7 and [H,III.4] §4; Ast. 144 4.2-4.3: for alpha in R-Q and
    f in D^0(T^1) there is a unique lambda_alpha(f) with rho(R_{lambda_alpha(f)} o f) = alpha,
    continuous in the C^0 (indeed C^r) topology, with |lambda_alpha(f) - alpha| <= ||psi||_C0 for
    f = Id + psi.  The analytic inputs are the named read sorries (case 2 = O2); the hand proof is
    in the markdown, Part A."""
    return (
        rotation_number_properties_4_2_i_vi()
        and poincare_rotation_number_exists_and_is_continuous()
        and arnold_shift_uniqueness_4_1_1()
        and closed_graph_lemma_4_2_2()
        and shift_bound_from_a_zero_of_the_displacement()
        and shifted_graph_sup_is_twice_psi1_sup()
        and shift_lies_in_the_interval_minus_two_two()
        and golden_ratio_satisfies_condition_A()
    )


@theorem
def openness_and_continuity_of_the_conjugacy_h_in_10_3():
    """(S2, discharged) [H,IX] 5.1 and 5.2: f = h o R_alpha o h^-1 with h in D^{2,2}(T^1,0) unique,
    and f -> h continuous for the C^infty topology, so the sets U, V of 10.3 are open and closed.
    Existence is read down to the Annexe A.2 (floor O1); the hand proof is in Part B."""
    return (
        existence_of_the_conjugacy_fundamental_theorem_ix_5_1()
        and continuity_of_f_to_h_corollary_5_2()
        and conjugacy_exponent_is_one_fifth()
        and hadamard_inequality_gives_the_bound()
        and annexe_neighbourhood_is_available()
    )


# Prints the exact numbers of the reading; the analytic steps are the named sorries above.
#
#     Hadamard exponent (IX.5.1): (-1 + 1/2)/2 = -1/4
#     conjugacy exponent (IX.1.8): (1/4)/(1 + 1/4) = 1/5
#     golden-ratio condition A: (1+1)(1+1) = 4 <= 4
#
@main
def report():
    print("Hadamard exponent (IX.5.1):", (-1 + 1 / 2) / 2)
    print("conjugacy exponent (IX.1.8):", (1 / 4) / (1 + 1 / 4))
    print("golden-ratio condition A factor:", (1 + 1) * (1 + 1))
