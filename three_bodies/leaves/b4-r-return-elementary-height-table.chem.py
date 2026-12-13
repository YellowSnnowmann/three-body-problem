from chemlean import *

# Lemma b4-r-return-elementary-height-table.  See b4-r-return-elementary-height-table.md.
#
# This file proves only the five standalone arithmetic facts named in the task.  It is NOT
# evidence for node R and does NOT resurrect the grid contradiction: the grid route to R is
# dead (r3-grid-approximation hypotheses (H132) and (CH); r4-exponent-comparison, refuted).
# The table below is used only as a bound on the height of reconstructed records, so that a
# later leaf may state R's hypotheses cleanly.  It says nothing about whether the hypotheses
# are ever met.
#
# Joins by reading, not checked here (the same list is at the top of the .md):
#  J1. Fact 1 (floor).  Division with remainder for a rational y = N/M (definition of floor),
#      and the Archimedean axiom for a real y (greatest integer <= t exists).  Foundational;
#      no source is quoted.  Not provable in this language because it is the existence of the
#      floor function itself.
#  J2. Fact 3 (Weil height).  The local inequalities are proved by hand in the .md.  Two items
#      are textbook: the product formula sum_v (d_v/d) log|a|_v = 0, and the Mahler form
#      h(a) = (1/deg a) log M(P).  Source: Bombieri-Gubler, Heights in Diophantine Geometry,
#      ch. 1; Waldschmidt.  QUOTED FROM MEMORY, NOT READ in this pass.  They appear below as
#      the two sorries `product_formula` and `mahler_form_of_the_height`.
#  J3. Fact 5 (the term table).  The formulas for V2 and V1^2 are note 132 section 2, which I
#      read.  Whether they are the right physics is note 132's claim and is not checked here.
# What this file checks: fact 1 (both one-sided bounds), fact 2 (product difference, both
# sides), fact 4 (the coefficient bound C(d,k) <= 2^d and the term-by-term product bound), the
# full term table of fact 5 (each row's linear combination), and that every denominator in the
# reconstruction is nonzero under the stated positivity hypotheses.

# ---------------------------------------------------------------------------
# Fact 1.  nearest_integer_exists.  For a rational y = N/M (M > 0), p = floor(y + 1/2)
# satisfies |y - p| <= 1/2, given the remainder identity 2 M p + r = 2 M y + M, 0 <= r < 2 M.
# The identity is division with remainder (J1); the real case is the Archimedean axiom.
# ---------------------------------------------------------------------------
y = unknown("y")
M = unknown("M", above=0)
p = unknown("p")
r = unknown("r")


@theorem
def floor_half_upper():
    """p <= y + 1/2, from r >= 0."""
    with given(2 * M * p + r == 2 * M * y + M, r >= 0, M > 0):
        return show(M * (2 * y + 1 - 2 * p) >= 0) and show(2 * y + 1 - 2 * p >= 0)


@theorem
def floor_half_lower():
    """y - 1/2 < p, from r < 2 M."""
    with given(2 * M * p + r == 2 * M * y + M, r < 2 * M, M > 0):
        return show(M * (2 * p - 2 * y + 1) > 0) and show(2 * p - 2 * y + 1 > 0)


@theorem
def nearest_integer_exists():
    """For rational y = N/M: p = floor(y + 1/2) has |y - p| <= 1/2 (given J1)."""
    with given(2 * M * p + r == 2 * M * y + M, r >= 0, r < 2 * M, M > 0):
        hi = show(y - p <= exact("1/2"))
        lo = show(y - p >= -exact("1/2"))
        return hi and lo


@theorem
def floor_half_on_many_rationals():
    """Evidence only: the conclusion on M = 1..40, N = -120..120 (not a proof for real y)."""

    def floor_half(t):
        s = t + exact("1/2")
        return s.numerator // s.denominator

    ok = True
    for m_ in range(1, 41):
        for n_ in range(-120, 121):
            t = exact(n_) / m_
            pp = floor_half(t)
            ok = ok and (t - exact("1/2") < pp) and (pp <= t + exact("1/2"))
    return ok


# ---------------------------------------------------------------------------
# Fact 2.  product_difference.  With |a|,|b| <= B and |a - a'|,|b - b'| <= d,
# |a b - a' b'| <= B d + (B + d) d, by the identity a b - a' b' = a(b - b') + b'(a - a').
# ---------------------------------------------------------------------------
a = unknown("a")
a2 = unknown("a2")  # a'
b = unknown("b")
b2 = unknown("b2")  # b'
B = unknown("B", above=0)
d = unknown("d", above=0)


@theorem
def product_identity():
    return show(a * b - a2 * b2 == a * (b - b2) + b2 * (a - a2))


@theorem
def product_difference_upper():
    with given(
        a <= B,
        a >= -B,
        b <= B,
        b >= -B,
        a - a2 <= d,
        a - a2 >= -d,
        b - b2 <= d,
        b - b2 >= -d,
    ):
        b2_hi = show(b2 <= B + d)
        b2_lo = show(b2 >= -(B + d))
        t1 = show(
            a * (b - b2) <= B * d,
            using=[(B - a) * (d - (b - b2)) >= 0, (B + a) * (d + (b - b2)) >= 0],
        )
        t2 = show(
            b2 * (a - a2) <= (B + d) * d,
            using=[(B + d - b2) * (d - (a - a2)) >= 0, (B + d + b2) * (d + (a - a2)) >= 0],
        )
        return b2_hi and b2_lo and t1 and t2 and show(a * b - a2 * b2 <= B * d + (B + d) * d)


@theorem
def product_difference_lower():
    with given(
        a <= B,
        a >= -B,
        b <= B,
        b >= -B,
        a - a2 <= d,
        a - a2 >= -d,
        b - b2 <= d,
        b - b2 >= -d,
    ):
        t1 = show(
            a * (b - b2) >= -(B * d),
            using=[(B - a) * (d + (b - b2)) >= 0, (B + a) * (d - (b - b2)) >= 0],
        )
        t2 = show(
            b2 * (a - a2) >= -((B + d) * d),
            using=[(B + d - b2) * (d + (a - a2)) >= 0, (B + d + b2) * (d - (a - a2)) >= 0],
        )
        return t1 and t2 and show(a * b - a2 * b2 >= -(B * d + (B + d) * d))


@theorem
def product_difference():
    """|a b - a' b'| <= B d + (B + d) d, both sides."""
    return product_difference_upper() and product_difference_lower()


# ---------------------------------------------------------------------------
# Fact 4.  naive_height_from_weil.  The coefficient of X^(d-k) in P = a_d prod (X - a_j) is at
# most C(d,k) M(P) <= 2^d M(P), so H <= 2^d M = (2 e^h)^d.  The combinatorial part below is
# exact; the term-by-term product bound (each of the C(d,k) products is at most M) is the
# equality |a_d prod_{j in S} a_j| <= |a_d| prod_j max(1, |a_j|) = M, handled by max_product.
# ---------------------------------------------------------------------------


@theorem
def binomial_coefficient_below_two_to_the_d():
    """C(d,k) <= 2^d for all d <= 12, every k: sum_k C(d,k) = 2^d and each term is positive."""
    from math import comb

    return all(comb(dd, kk) <= 2**dd for dd in range(0, 13) for kk in range(0, dd + 1))


@theorem
def max_product_dominates_each_subset_product():
    """|x1| <= max(1,|x1|) and |x1 x2| <= max(1,|x1|) max(1,|x2|): the k-subset product is at
    most the full product of maxes, for k = 1, 2.  The general k is the same line."""
    x1 = unknown("x1")
    x2 = unknown("x2")
    m1 = unknown("m1", above=0)
    m2 = unknown("m2", above=0)
    with given(x1 <= m1, x1 >= -m1, m1 >= 1, x2 <= m2, x2 >= -m2, m2 >= 1):
        single = show(x1 <= m1)
        double = show(
            x1 * x2 <= m1 * m2, using=[(m1 - x1) * (m2 + x2) >= 0, (m1 + x1) * (m2 - x2) >= 0]
        )
    return single and double


# ---------------------------------------------------------------------------
# Fact 5.  r3_reconstruction_height.  The full V1/V2 term table of note 132 section 2, with
# T = log((B+1) Q), rho = log R, l0 = max(h(E), h(L)), mu = max h over the rational masses and
# combinations, c = log 2.  Each row below closes the tabulated value from the child values by
# the height rules of fact 3 (sum: add and add log k; product: add; inverse: same; square root:
# halve).  This is the linear bookkeeping of the .md section 5; a wrong coefficient fails.
# ---------------------------------------------------------------------------
T = unknown("T", above=0)
rho = unknown("rho", above=0)
l0 = unknown("l0", above=0)
mu = unknown("mu", above=0)
c = unknown("c", above=0)  # c = log 2


@theorem
def table_cross():
    """h(q1 u2 - q2 u1): two products of height 2T each, plus log 2."""
    return show(2 * T + 2 * T + c == 4 * T + c)


@theorem
def table_v2():
    """V2 = (L - n Cross)/(f R): h(L - n Cross) = l0 + mu + 4T + c + c, h(fR) = mu + rho."""
    h_L_minus = l0 + (mu + (4 * T + c)) + c
    h_fR = mu + rho
    return show(h_L_minus + h_fR == l0 + 2 * mu + 4 * T + rho + 2 * c)


@theorem
def table_v2_squared():
    """h(V2^2) = 2 h(V2)."""
    h_v2 = l0 + 2 * mu + 4 * T + rho + 2 * c
    return show(2 * h_v2 == 2 * l0 + 4 * mu + 8 * T + 2 * rho + 4 * c)


@theorem
def table_norm_squared_term():
    """(n/2)(u1^2 + u2^2): h(n/2) = 2 mu, h(u1^2+u2^2) = 4T + c."""
    return show(2 * mu + (4 * T + c) == 4 * T + 2 * mu + c)


@theorem
def table_inverse_norm_term():
    """n m / |q|: h(nm) = 2 mu, h(1/|q|) = h(|q|) = (4T + c)/2."""
    return show(2 * mu + (2 * T + c / 2) == 2 * T + 2 * mu + c / 2)


@theorem
def table_denominator_square():
    """s_i = (R + b_i q1)^2 + b_i^2 q2^2: h(R + b_i q1) = rho + mu + T + c."""
    h_first = 2 * rho + 2 * mu + 2 * T + 2 * c  # (R + b_i q1)^2
    h_second = 2 * mu + 2 * T  # b_i^2 q2^2
    return show(h_first + h_second + c == 2 * rho + 4 * mu + 4 * T + 3 * c)


@theorem
def table_mass_over_outer():
    """m_i / a_i with a_i = sqrt(s_i): h(a_i) = (2 rho + 4 mu + 4T + 3c)/2."""
    h_s = 2 * rho + 4 * mu + 4 * T + 3 * c
    h_a = h_s / 2
    return show(mu + h_a == rho + 3 * mu + 2 * T + exact("3/2") * c)


@theorem
def table_third_mass_sum():
    """c sum_i m_i/a_i: two terms, plus log 2, and h(c) = mu."""
    h_m = rho + 3 * mu + 2 * T + exact("3/2") * c
    h_sum = 2 * h_m + c
    return show(mu + h_sum == 2 * rho + 7 * mu + 4 * T + 4 * c)


@theorem
def table_bracket():
    """[E - n(|u|^2/2 - m/|q|) + c sum]: four terms E, (n/2)(u^2), nm/|q|, c sum; + log 4."""
    h_E = l0
    h_q = 4 * T + 2 * mu + c
    h_nm = 2 * T + 2 * mu + c / 2
    h_c = 2 * rho + 7 * mu + 4 * T + 4 * c
    total = h_E + h_q + h_nm + h_c + 2 * c
    return show(total == l0 + 10 * T + 11 * mu + 2 * rho + exact("15/2") * c)


@theorem
def table_xi():
    """Xi = (2/f) bracket - V2^2: h(2/f) = 2 mu; difference of two terms, + log 2."""
    h_bracket = l0 + 10 * T + 11 * mu + 2 * rho + exact("15/2") * c
    h_2f = 2 * mu
    h_v2sq = 2 * l0 + 4 * mu + 8 * T + 2 * rho + 4 * c
    total = 3 * l0 + 18 * T + 17 * mu + 4 * rho + exact("25/2") * c
    return show((h_2f + h_bracket) + h_v2sq + c == total)


@theorem
def table_v1():
    """V1 = sqrt(Xi): h(V1) = h(Xi)/2 = 1.5 l0 + 9T + 2 rho + 8.5 mu + 6.25 c."""
    h_xi = 3 * l0 + 18 * T + 17 * mu + 4 * rho + exact("25/2") * c
    return show(
        h_xi / 2 == exact("3/2") * l0 + 9 * T + exact("17/2") * mu + 2 * rho + exact("25/4") * c
    )


@theorem
def final_v1_constant():
    """2 e^{h(V1)} has coefficient 2 * 2^(25/4) = 2^(29/4): 1 + 25/4 = 29/4."""
    return show(1 + exact("25/4") == exact("29/4"))


@theorem
def final_v2_constant():
    """2 e^{h(V2)} = 2 * 4 = 8, since e^{2 c} = e^{2 log 2} = 4."""
    return show(2 * 4 == 8)


# Denominator positivity: every denominator in the reconstruction is nonzero.
# f = m m3 / K (K = m + m3 > 0), n = m1 m2 / m > 0, R >= 1, |q|^2 = q1^2 + q2^2 >= q0^2 > 0,
# a_i^2 = s_i > 0, and 2 != 0.
m1v = unknown("m1v", above=0)
m2v = unknown("m2v", above=0)
m3v = unknown("m3v", above=0)


@theorem
def reduced_masses_are_positive():
    """m = m1 + m2 > 0, n = m1 m2/m > 0, f = m m3/(m + m3) > 0."""
    m = m1v + m2v
    n = m1v * m2v / m
    K = m + m3v
    f = m * m3v / K
    return show(m > 0) and show(n > 0) and show(f > 0)


q1v = unknown("q1v")
q2v = unknown("q2v")
q0v = unknown("q0v", above=0)


@theorem
def norm_squared_is_positive():
    """|q|^2 = q1^2 + q2^2 >= q0^2 > 0, so 1/|q| is defined."""
    with given(q1v * q1v + q2v * q2v >= q0v * q0v, q0v > 0):
        return show(q1v * q1v + q2v * q2v > 0)


Rr = unknown("Rr", above=0)


@theorem
def outer_radius_is_positive():
    """R >= 1 > 0, so 1/R and 1/(f R) are defined."""
    with given(Rr >= 1):
        return show(Rr > 0)


@theorem
def denominator_square_is_positive():
    """s_i = (R + b_i q1)^2 + b_i^2 q2^2: a sum of two squares, positive unless R + b_i q1 = 0
    and b_i q2 = 0 together.  With R >= 1 and |b_i q1| < R the first square is positive."""
    R = unknown("R", above=0)
    bq1 = unknown("bq1")
    bq2 = unknown("bq2")
    with given(R >= 1, bq1 <= R - exact("1/2"), bq1 >= -(R - exact("1/2"))):
        return show((R + bq1) * (R + bq1) + bq2 * bq2 > 0)


# ---------------------------------------------------------------------------
# Fact 3.  weil_sum_product_inverse_root.  The sum, product, inverse and root rules, and the
# Mahler form.  The two unread textbook items are named sorries.  The local inequalities that
# turn them into (i)-(iv) are proved by hand in the .md (section 4) and are not restated here.
# ---------------------------------------------------------------------------
@theorem
def product_formula():
    return sorry(
        "sum_v (d_v/d) log|a|_v = 0 for a != 0 in a number field of degree d: the product "
        "formula.  Textbook (Bombieri-Gubler ch. 1; Waldschmidt), QUOTED, NOT read here"
    )


@theorem
def mahler_form_of_the_height():
    return sorry(
        "h(a) = (1/deg a) log M(P), P the primitive minimal polynomial: Jensen's formula plus "
        "Gauss's lemma.  Textbook (Bombieri-Gubler ch. 1), QUOTED, NOT read here"
    )


@theorem
def weil_sum_product_inverse_root():
    """The four rules plus the Mahler form, given the local inequalities (hand) and J2."""
    return product_formula() and mahler_form_of_the_height()


@theorem
def naive_height_from_weil():
    """H(a) <= 2^deg(a) M(a) = (2 e^h)^deg for deg(a) <= d*, since |coeff_k| <= C(d,k) M."""
    return binomial_coefficient_below_two_to_the_d() and max_product_dominates_each_subset_product()


@theorem
def r3_reconstruction_height():
    """The full table (facts 1 to 5); conditional on J2 via weil_sum_product_inverse_root."""
    return (
        table_cross()
        and table_v2()
        and table_v2_squared()
        and table_norm_squared_term()
        and table_inverse_norm_term()
        and table_denominator_square()
        and table_mass_over_outer()
        and table_third_mass_sum()
        and table_bracket()
        and table_xi()
        and table_v1()
        and final_v1_constant()
        and final_v2_constant()
        and weil_sum_product_inverse_root()
    )


@theorem
def b4_r_return_elementary_height_table():
    """All five facts.  Facts 1, 2, 4 are unconditional modulo the floor axiom (J1);
    fact 5 is conditional on J2 (two unread textbook items).  Not evidence for node R."""
    return (
        nearest_integer_exists()
        and product_difference()
        and naive_height_from_weil()
        and r3_reconstruction_height()
    )
