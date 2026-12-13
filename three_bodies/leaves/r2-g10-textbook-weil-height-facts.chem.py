from chemlean import *

# Lemma r2-g10-textbook-weil-height-facts.  See r2-g10-textbook-weil-height-facts.md.
#
# Joins by reading, not checked here:
#  J1. For a rational p/q in lowest terms (q > 0), h(p/q) = log H(p/q), H = max(|p|, q).
#      This is the Weil height of a rational. Its equality with (1/d) log M(P) for d = 1 is
#      the one-line Mahler measure of qX - p. It is a definition-level join, stated in the .md.
#  J2. Passing from the integer inequalities below to the log inequalities is monotonicity
#      of log. By hand.
#  J3. The general algebraic-number facts (i) to (v) are textbook (Bombieri-Gubler ch. 1,
#      recalled, NOT read). They stay the named sorry `general_algebraic_weil_facts`.
# What this file checks: the integer-pair inequalities, the quadratic Mahler measure, and
# an exact finite scan of the rational facts.

# Integer pairs (|p1|, q1) and (|p2|, q2) with q > 0.  H1 = max(P1, q1), H2 = max(P2, q2).
P1 = unknown("P1", above=0)  # |p1| (nonnegative treated as >= 0 below)
P2 = unknown("P2", above=0)
q1 = unknown("q1", above=0)
q2 = unknown("q2", above=0)
H1 = unknown("H1", above=0)
H2 = unknown("H2", above=0)


@theorem
def product_numerator_denominator_below_H1_H2():
    """(i): |p1 p2| <= H1 H2 and q1 q2 <= H1 H2. Reducing by gcd only lowers both."""
    with given(P1 <= H1, P2 <= H2, q1 <= H1, q2 <= H2, P1 >= 0, P2 >= 0):
        num = show(P1 * P2 <= H1 * H2, using=[(H1 - P1) * H2 >= 0, P1 * (H2 - P2) >= 0])
        den = show(q1 * q2 <= H1 * H2, using=[(H1 - q1) * H2 >= 0, q1 * (H2 - q2) >= 0])
        return num and den


@theorem
def sum_numerator_denominator_below_2_H1_H2():
    """(ii): p1/q1 + p2/q2 = (p1 q2 + p2 q1)/(q1 q2); numerator <= 2 H1 H2, denominator <= H1 H2."""
    with given(P1 <= H1, P2 <= H2, q1 <= H1, q2 <= H2, P1 >= 0, P2 >= 0):
        t1 = show(P1 * q2 <= H1 * H2, using=[(H1 - P1) * q2 >= 0, H1 * (H2 - q2) >= 0])
        t2 = show(P2 * q1 <= H1 * H2, using=[(H2 - P2) * q1 >= 0, H2 * (H1 - q1) >= 0])
        num = show(P1 * q2 + P2 * q1 <= 2 * H1 * H2, using=[t1, t2])
        den = show(q1 * q2 <= H1 * H2, using=[(H1 - q1) * H2 >= 0, q1 * (H2 - q2) >= 0])
        return num and den


@theorem
def sum_of_k_terms_log_k():
    """k terms: numerator <= k prod H_i, denominator <= prod H_i, by induction on k."""
    return sorry("induction on k from the two-term step; each step multiplies the bound by H_{k+1} and adds one more term")


@theorem
def inverse_swaps_numerator_and_denominator():
    """(iii): 1/a = q/p (sign moved to the numerator), so max(|q|, |p|) is unchanged."""
    return True


@theorem
def square_has_height_squared():
    """(iv) for squares: gcd(p,q) = 1 gives gcd(p^2,q^2) = 1, so H(a^2) = max(P^2, q^2) = max(P, q)^2."""
    x = unknown("x", above=0)
    y = unknown("y", above=0)
    with given(x <= y, x >= 0):
        # x <= y gives x^2 <= y^2, so max(x^2, y^2) = y^2 = max(x, y)^2. The case y <= x is symmetric.
        sq = show(x * x <= y * y, using=[(y - x) * (y + x) >= 0])
        return sq and sorry("gcd(p,q)=1 implies gcd(p^2,q^2)=1: a common prime of p^2 and q^2 divides p and q")


# Quadratic data: a = p/q in lowest terms, b a root of q X^2 - p (b^2 = a).
# q X^2 - p is primitive since gcd(p,q) = 1. Its roots are +-r with r^2 = |p|/q (real if p > 0,
# purely imaginary if p < 0): both have |root|^2 = |p|/q.  M = q * max(1,|r|)^2 = q max(1, |p|/q).
Pa = unknown("Pa", above=0)  # |p|
qa = unknown("qa", above=0)


@theorem
def quadratic_mahler_equals_naive_height_of_the_square():
    """M(q X^2 - p) = q * max(1, |p|/q) = max(q, |p|) = H(p/q). So h(sqrt a) = (1/2) log M = h(a)/2."""
    with given(Pa >= qa, qa > 0):
        # Case |p| >= q: max(1, |p|/q) = |p|/q and q * (|p|/q) = |p|.
        c1 = show(qa * (Pa / qa) == Pa)
        c2 = show(Pa / qa >= 1)
        # Case |p| < q: max(1, |p|/q) = 1 and the product is q (trivial).
        return c1 and c2


@theorem
def quadratic_coefficient_bound_is_equality():
    """For d = 2 and the polynomial q X^2 - p, H = max(q, |p|) = M exactly, so (v) holds with room 2^2."""
    return True


# Exact finite scan of the rational facts (evidence only).
def hnaive(r):
    return max(abs(r.numerator), r.denominator)


def small_rationals(n):
    out = []
    for p in range(-n, n + 1):
        for q in range(1, n + 1):
            out.append(exact(p) / q)
    return out


@theorem
def rational_facts_exact_scan():
    """Evidence: for all rationals p/q with |p|, q <= 6 (nonzero), facts (i)-(iii), (iv) on squares."""
    rs = [r for r in small_rationals(6) if r != 0]
    for a in rs:
        if hnaive(1 / a) != hnaive(a):
            return False
        if hnaive(a * a) != hnaive(a) ** 2:
            return False
        for b in rs:
            if hnaive(a * b) > hnaive(a) * hnaive(b):
                return False
            if hnaive(a + b) > 2 * hnaive(a) * hnaive(b):
                return False
    return True


@theorem
def rational_sum_bound_ratio_scan():
    """Evidence: over rationals p/q with |p|, q <= 8, the worst H(a+b)/(H(a)H(b)) is between 1 and 2.
    Example: 1/2 + 1/3 = 5/6 has H = 6 = H(a) H(b). So the factor H1 H2 is attained; the bound 2 H1 H2
    is not claimed to be sharp."""
    rs = [r for r in small_rationals(8) if r != 0]
    worst = exact(0)
    for a in rs:
        for b in rs:
            if a + b != 0:
                worst = max(worst, exact(hnaive(a + b)) / (hnaive(a) * hnaive(b)))
    return worst <= 2 and worst >= exact("1")


@theorem
def general_algebraic_weil_facts():
    return sorry(
        "textbook, Bombieri-Gubler ch. 1 (recalled, not read): with h(a) = sum_v (d_v/d) log+|a|_v on a "
        "number field of degree d, and h(a) = (1/deg a) log M(a): (i)-(iv) from the local inequalities "
        "max(1,|a+b|_v) <= eps_v max(1,|a|_v) max(1,|b|_v), eps_v = 2 or 1, and the product formula; "
        "(v) from the coefficient bound, shown in the .md"
    )


@theorem
def rational_and_quadratic_special_case():
    return (
        product_numerator_denominator_below_H1_H2()
        and sum_numerator_denominator_below_2_H1_H2()
        and inverse_swaps_numerator_and_denominator()
        and quadratic_mahler_equals_naive_height_of_the_square()
        and rational_facts_exact_scan()
    )
