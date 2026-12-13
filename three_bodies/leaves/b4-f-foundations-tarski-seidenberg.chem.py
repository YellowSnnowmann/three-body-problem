"""b4-f-foundations-tarski-seidenberg: the membership lemma, its tightness, and the
elementary one-variable base case.

The deep theorem (Tarski-Seidenberg / existential real decision) is cited, not implemented:
this program does NOT do quantifier elimination. It checks, in exact arithmetic, the encoding
reductions (Lemma M and its converse, Theorem E), the two worked projection families, the
one-variable sample-point rule (Lemma U), and the Lagrange balance arithmetic.

JOINS BY READING (no program checks them):
  J1. The cited statements [W1]-[W8] are as the read pages state them; the primary papers
      were not opened.
  J2. The exact algebraic presentation (E1-E3) is an input promise; the checks are examples.
  J3. The link from a three-body certificate family to a polynomial formula over Q is a6's J4.
  J4. The Lagrange equilateral solution and its omega^2 balance are a hand check.

The strict-atom step is not a join: [W8] is the weak Positivstellensatz, stated for >=, = and
!= atoms, so a strict atom p > 0 is the pair p >= 0, p != 0. The dovetail is described, not run.
"""

from itertools import product

from chemlean import *

# Exact algebraic constants, built from turns (no bound on their error).
r2 = turn(1 / 8) + turn(-1 / 8)  # sqrt(2)
r3 = (turn(1 / 6) - turn(-1 / 6)) * turn(-1 / 4)  # sqrt(3)

# ================================================================================================
# Part 1. Two worked projections: what quantifier elimination does, by hand.
# ================================================================================================


def phi_linear2(x, c1, c2):
    return c1 >= 0 and c2 >= 0 and c1 + c2 == x


def psi_linear2(x):
    return x >= 0


def phi_cubic(x, c):
    return c >= 1 and c * c * c <= x


def psi_cubic(x):
    return x >= 1


grid = [exact(s) for s in ["-2", "-1", "-1/2", "0", "1/2", "1", "3", "10"]]


@theorem
def linear_two_quantifier_witness_on_grid():
    """Evidence: x >= 0 has the exact witness (c1, c2) = (x, 0)."""
    zero = exact("0")
    return all(not psi_linear2(x) or phi_linear2(x, x, zero) for x in grid)


@theorem
def linear_two_quantifier_rejection_on_grid():
    """Evidence: x < 0 has no witness in a rational scan of the two parameters."""
    scan = [exact(str(k)) / 20 for k in range(0, 201)]
    for x in grid:
        if not psi_linear2(x):
            for a in scan:
                for b in scan:
                    if phi_linear2(x, a, b):
                        return False
    return True


@theorem
def nonnegative_sum_is_nonnegative_on_grid():
    """The necessary direction on samples: c1, c2 >= 0 gives c1 + c2 >= 0."""
    samples = [exact(s) for s in ["-2", "0", "1/3", "2"]]
    return all(a < 0 or b < 0 or a + b >= 0 for a in samples for b in samples)


@theorem
def cubic_factorisation():
    """Exact identity c^3 - 1 = (c - 1)(c^2 + c + 1) on samples."""
    for c in [exact(s) for s in ["-3", "-1", "0", "1/2", "1", "2", "7"]]:
        if c * c * c - 1 != (c - 1) * (c * c + c + 1):
            return False
    return True


@theorem
def quadratic_factor_has_negative_discriminant():
    """c^2 + c + 1 is positive for all real c: discriminant 1 - 4 = -3 < 0."""
    disc = exact("1") * exact("1") - exact("4") * exact("1") * exact("1")
    if disc != exact("-3") or not disc < 0:
        return False
    return all(c * c + c + 1 > 0 for c in [exact(s) for s in ["-3", "-1", "-1/3", "0", "1", "5"]])


@theorem
def cubic_witness_on_grid():
    """Evidence: x >= 1 has the exact witness c = 1."""
    one = exact("1")
    return all(not psi_cubic(x) or phi_cubic(x, one) for x in grid)


@theorem
def cubic_rejection_on_grid():
    """Evidence: x < 1 has no witness in a rational scan."""
    scan = [exact(str(k)) / 20 for k in range(1, 201)]
    for x in grid:
        if not psi_cubic(x):
            for c in scan:
                if phi_cubic(x, c):
                    return False
    return True


@theorem
def sqrt_three_lies_in_the_cubic_family():
    """The exact algebraic point x = sqrt(3) (E2) is in the family 'exists c >= 1, c^3 <= x',
    with the exact witness c = 1: 1 >= 1 and 1 <= sqrt(3)."""
    return phi_cubic(r3, exact("1")) and psi_cubic(r3)


# ================================================================================================
# Part 2. The E2 and E3 encodings of an exact point (Lemma M's building blocks).
# ================================================================================================


@theorem
def e2_encoding_of_sqrt_two_pins_the_positive_root():
    """For s = 2 > 0, u^2 = 2 and u > 0 pins u = sqrt(2) exactly (the exact algebraic r2).
    The rational brackets 1^2 < 2 < 2^2 locate it; -r2 is the other root."""
    return (
        r2 * r2 == 2
        and r2 > 0
        and (-r2) < 0
        and exact("1") * exact("1") < exact("2")
        and exact("2") < exact("2") * exact("2")
    )


@theorem
def e3_remainder_gives_the_sign_at_sqrt_two():
    """For q = t^2 - 2 and g = t^2 - 3, g = q + (-1), so g(sqrt(2)) = -1 < 0. Exact."""
    return r2 * r2 - 3 == exact("-1") and exact("-1") < 0


@theorem
def e3_gcd_is_one():
    """(t^2 - 2) - (t^2 - 3) = 1, so t^2 - 2 and t^2 - 3 have no common root: sqrt(2) is not
    a root of t^2 - 3, and the remainder -1 gives the sign."""
    return all(
        (t * t - 2) - (t * t - 3) == exact("1") for t in [exact(s) for s in ["-2", "0", "1", "3"]]
    )


# ================================================================================================
# Part 3. Theorem E (tightness) on instances: the encoding F |-> phi_S(x,c) = F(c) and x = 0.
# ================================================================================================


@theorem
def s1_true_with_exact_witness():
    """S1 = exists c (c^2 = 2 and c > 0) is TRUE, with the exact algebraic witness c = sqrt(2)."""
    return r2 * r2 - 2 == 0 and r2 > 0


@theorem
def s1_encoding_membership_at_zero():
    """The encoded family phi_S(x,c) = (c^2 = 2 and c > 0 and x = 0) has 0 in Omega_S, by the
    same witness (x, c) = (0, sqrt(2)). So 0 in Omega_S  <=>  S1."""
    x, c = exact("0"), r2
    return c * c - 2 == 0 and c > 0 and x == 0


@theorem
def s2_false_no_common_root():
    """S2 = exists c (c^2 = 2 and c^2 = 3) is FALSE: the difference of the two left sides is the
    nonzero constant 1, so no real c can make both zero."""
    return all(
        (c * c - 2) - (c * c - 3) == exact("1") for c in [exact(s) for s in ["-3", "0", "2"]]
    ) and not any(
        c * c - 2 == 0 and c * c - 3 == 0
        for c in [exact(s) for s in ["-3", "-2", "-1", "0", "1", "2", "3"]]
    )


@theorem
def s3_false_discriminant_negative():
    """S3 = exists c (c^2 + 1 = 0) is FALSE: the discriminant 0 - 4 = -4 < 0, so c^2 + 1 > 0."""
    disc = exact("0") * exact("0") - exact("4") * exact("1") * exact("1")
    return (
        disc == exact("-4")
        and disc < 0
        and all(c * c + 1 > 0 for c in [exact(s) for s in ["-2", "0", "3"]])
    )


@theorem
def the_encoding_preserves_satisfiability_finite_shadow():
    """Finite shadow of Theorem E over a rational model C and two sign atoms. For every Boolean
    function F of the two atoms, the encoded family phi_S(x,c) = F(c) and x = 0 satisfies
    0 in Omega_F  <=>  exists c in C, F(c);  and 1 is never in Omega_F. This is definitional:
    0 in Omega_F is literally the satisfiability predicate on the model, so the check records
    the construction only and is no evidence beyond the hand proof of section 4."""
    model = [exact(s) for s in ["-3", "-2", "-1", "0", "1", "2", "3"]]

    def signs(c):
        return (c > 0, c * c > 2)

    def sat(f):
        return any(f(signs(c)) for c in model)

    def in_family(f, x):
        return any(f(signs(c)) and x == 0 for c in model)

    for bits in product((False, True), repeat=4):

        def f(s, bits=bits):
            return bits[(1 if s[0] else 0) * 2 + (1 if s[1] else 0)]

        if in_family(f, exact("0")) != sat(f):
            return False
        if in_family(f, exact("1")):
            return False
    return True


# ================================================================================================
# Part 4. Lemma U: the one-variable sample-point rule, on instances.
# ================================================================================================


def phi_roots_pos(c):
    return c * c - 3 * c + 2 == 0 and c > 0


def phi_roots_neg(c):
    return c * c - 3 * c + 2 == 0 and c < 0


def phi_interval(c):
    return -(c * c - 2) > 0  # c^2 < 2


@theorem
def u_roots_pos_true_at_the_roots():
    """exists c (c^2 - 3c + 2 = 0 and c > 0): the roots are 1 and 2, both > 0, so TRUE. The
    sample-point rule needs only evaluate the roots (and the three intervals)."""
    return phi_roots_pos(exact("1")) and phi_roots_pos(exact("2"))


@theorem
def u_roots_neg_false_at_roots_and_samples():
    """exists c (c^2 - 3c + 2 = 0 and c < 0): the roots 1, 2 are not < 0 and the sample points
    0, 3/2, 3 in the three intervals fail, so FALSE."""
    samples = [exact("0"), exact("3") / 2, exact("3")]
    return (
        not any(phi_roots_neg(c) for c in samples)
        and not phi_roots_neg(exact("1"))
        and not phi_roots_neg(exact("2"))
    )


@theorem
def u_interval_witness_at_a_sample_point():
    """exists c (c^2 < 2): no rational root, but the sample point c = 0 lies in (-sqrt2, sqrt2),
    where c^2 - 2 < 0. So the interval sample point decides it TRUE."""
    return phi_interval(exact("0")) and (exact("0") * exact("0") - 2) < 0


# ================================================================================================
# Part 5. Outside the method: the Lagrange balance and bounded integer quantifiers.
# ================================================================================================


@theorem
def lagrange_balance_gives_omega_squared_three():
    """G = m = a = 1: omega^2 = 3 G m / a^3 = 3. The force identity 3/sqrt(3) = sqrt(3) is the
    exact algebraic check r3 * r3 = 3 (the resultant force sqrt(3) G m^2 / a^2 equals the
    centripetal force m omega^2 a / sqrt(3)). The trig derivation is J4."""
    g_const, m, a = exact("1"), exact("1"), exact("1")
    omega2 = 3 * g_const * m / (a * a * a)
    return omega2 == exact("3") and r3 * r3 == 3 and 3 / r3 == r3


@theorem
def a_bounded_integer_quantifier_is_a_finite_disjunction():
    """exists n <= N with p(n) = 0 is the finite OR over n = 0..N, so it is a polynomial formula.
    Unbounded integer quantifiers are Hilbert's tenth problem and are outside (Lemma I, [W6])."""
    big_n = 5
    return any(n * n == 4 for n in range(big_n + 1)) and (2 * 2 == 4)


# ================================================================================================
# Part 6. The cited theorems, each a named sorry, and the assembly.
# ================================================================================================


@theorem
def existential_theory_of_reals_is_decidable():
    """Theorem EX. Every existential sentence over R with rational coefficients is decidable.
    NP-hard and in PSPACE; Canny, Renegar, Grigoriev-Vorobjov bounds. Read in [W1], [W4];
    primary papers not opened. Theorem E shows this is exactly the content of the residual."""
    return sorry(
        "Theorem EX: existential theory of the reals over Q is decidable (Tarski-Seidenberg); "
        "read in Wikipedia Existential theory of the reals / Tarski-Seidenberg"
    )


@theorem
def tarski_seidenberg_effective():
    """Theorem TS. Every L_rcf formula over Q has a computable quantifier-free equivalent with the
    same free variables. Read in [W1],[W2],[W3],[W7]; primary papers not opened."""
    return sorry(
        "Theorem TS: effective Tarski-Seidenberg QE over Q (Collins CAD); read in Wikipedia "
        "Tarski-Seidenberg / Real closed field / CAD and nLab"
    )


@theorem
def collins_cad_upper_bound():
    """Collins CAD: d^(2^O(n)) time, n total variables, d product of degrees. Read in [W2],[W3]."""
    return sorry("Collins 1975 CAD upper bound; read in Wikipedia Real closed field / CAD pages")


@theorem
def davenport_heintz_lower_bound():
    """Quantifier-elimination time and space are intrinsically double exponential; some formulas
    need degree and length 2^(2^Omega(n)). Read in [W2]."""
    return sorry("Davenport-Heintz 1988 lower bound; read in Wikipedia Real closed field page")


@theorem
def sturm_root_counting():
    """Sturm's theorem [W5]: for square-free P and a < b, the number of distinct real roots of P
    in (a,b] is V(a) - V(b). Used by Lemma U. Read; the proof is not re-run here."""
    return sorry(
        "Sturm's theorem [W5]: distinct real roots of P in (a,b] equal V(a)-V(b); read in "
        "Wikipedia Sturm's theorem"
    )


@theorem
def stengle_positivstellensatz():
    """Stengle's weak Positivstellensatz [W8]: a system with >=, = and != atoms is empty iff
    f + g + (prod H)^(2n) = 0 for some f in the cone of the >= atoms, g in the ideal of the
    = atoms and n >= 0 (H the != atoms); with no disequalities, -1 lies in cone + ideal.
    The alternative route of section 6. Read; strict atoms p > 0 are the pair (p >= 0, p != 0)."""
    return sorry(
        "Stengle's weak Positivstellensatz [W8]: f+g+(prod H)^(2n)=0 iff the system with >=, "
        "= and != atoms is empty; read in Wikipedia Krivine-Stengle Positivstellensatz"
    )


@theorem
def algebraic_point_density():
    """A nonempty real semialgebraic set contains a computable algebraic point (a CAD cell sample
    point). Read in [W3]; the alternative route of section 6."""
    return sorry(
        "a nonempty semialgebraic set contains a computable algebraic point (cell sample points); "
        "read in Wikipedia Cylindrical algebraic decomposition"
    )


@theorem
def the_leaf_assembles():
    """The proved parts together, plus the named hypotheses. Proved: the two projections (Part 1),
    the E2/E3 encodings (Part 2), Theorem E on instances and its finite shadow (Part 3), Lemma U
    on instances (Part 4), the outside-the-method facts (Part 5). Cited: the seven sorries."""
    return (
        linear_two_quantifier_witness_on_grid()
        and linear_two_quantifier_rejection_on_grid()
        and nonnegative_sum_is_nonnegative_on_grid()
        and cubic_factorisation()
        and quadratic_factor_has_negative_discriminant()
        and cubic_witness_on_grid()
        and cubic_rejection_on_grid()
        and sqrt_three_lies_in_the_cubic_family()
        and e2_encoding_of_sqrt_two_pins_the_positive_root()
        and e3_remainder_gives_the_sign_at_sqrt_two()
        and e3_gcd_is_one()
        and s1_true_with_exact_witness()
        and s1_encoding_membership_at_zero()
        and s2_false_no_common_root()
        and s3_false_discriminant_negative()
        and the_encoding_preserves_satisfiability_finite_shadow()
        and u_roots_pos_true_at_the_roots()
        and u_roots_neg_false_at_roots_and_samples()
        and u_interval_witness_at_a_sample_point()
        and lagrange_balance_gives_omega_squared_three()
        and a_bounded_integer_quantifier_is_a_finite_disjunction()
        and existential_theory_of_reals_is_decidable()
        and tarski_seidenberg_effective()
        and collins_cad_upper_bound()
        and davenport_heintz_lower_bound()
        and sturm_root_counting()
        and stengle_positivstellensatz()
        and algebraic_point_density()
    )


# Prints:
#
#     b4-f-foundations-tarski-seidenberg: finite exact checks pass
#
@main
def report():
    print("b4-f-foundations-tarski-seidenberg: finite exact checks pass")
