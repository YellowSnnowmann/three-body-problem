from chemlean import *

# Lemma b4-r-return-r3-textbook-layer.  See b4-r-return-r3-textbook-layer.md.
#
# Discharges the five named `sorry` steps of `r3-grid-approximation.chem.py` as far as
# chemlean can go: nearest_integer_exists, product_difference, weil_sum_product_inverse_root,
# naive_height_from_weil, r3_reconstruction_height.
#
# THIS IS ARITHMETIC ONLY.  It is NOT evidence for node R.  The grid route to R is dead:
# r3 needs hypothesis (CH) `C(H) < H`, refused by r4-exponent-comparison and by the clock chain
# C(H) > 2H + 5 (r2-g6-r-ch-exponent-chain).  Nothing here decides any orbit or closes R or M0.
#
# Joins by reading, not checked here (same list as the .md):
#  J1. Fact 1, the floor.  For a rational y the proof takes division with remainder as the
#      definition of floor (no source quoted).  For a real y it takes the Archimedean axiom
#      (a greatest integer <= t exists), which is the existence of the floor function and is
#      not expressible here.  This is the whole of the unshown part of fact 1.
#  J2. Fact 3, the absolute logarithmic Weil height.  The height is DEFINED by its places,
#      h(a) = (1/d) sum_v n_v log^+|a|_v.  From that definition the sum, product and square-root
#      rules follow by hand (md section 3), with NO primitive.  The inverse rule h(1/a) = h(a)
#      needs, on a first reading, the PRODUCT FORMULA.  It is not needed: it follows from the
#      ONE primitive below (the Mahler form) together with the reciprocal-invariance of the
#      Mahler measure, which is elementary and is checked here (reciprocal_modulus_invariance).
#      So there is a SINGLE primitive, named sorry `mahler_form_of_the_height`:
#        h(a) = (1/deg a) log M(P_a), P_a the primitive minimal polynomial, M the Mahler measure.
#      Equivalently the product formula over the places of C.  Source: Bombieri-Gubler,
#      Heights in Diophantine Geometry ch. 1; Waldschmidt sec. 3; Jensen's formula.  QUOTED, NOT
#      read in this pass.  It is an ANALYTIC identification (a complex integral), so chemlean
#      cannot state it: its atoms are unknown/root/inverse (certificates.md) and "exp and log of
#      an unknown are not in the language" (every-case.md).  That is the precise obstruction.
#  J2b. The two elementary inputs to the hand proofs of fact 3 (stated in the md body, not
#      machine-checked): the local-degree sum sum_{v | p} n_v = d (archimedean weights total 1,
#      which fixes the sum-rule constant at log 2), and the Vieta relation
#      |lc(P^*)| = |lc(P)| prod_j |r_j| used when the Mahler measure telescopes under a -> 1/a.
#      Elementary, no source quoted; neither is a second height primitive.
#  J3. Fact 5, the term table.  The formulas for V2 and V1^2 are note 132 section 2, which was
#      read.  Whether they are the right physics is note 132's claim and is not checked here.
#  J4. Section 6, the denominators a_i.  The program checks only the conditional form
#      |b_i q1| <= R - 1/2.  That bound is not derived from R >= 1 alone: it comes from the
#      reconstruction's geometry.  Under note 132's reconstruction and r3-grid-approximation
#      section 5 hypothesis (iii) R >= 2 sqrt 2 (B+1) with the grid bound |q| <= sqrt 2 (B+1),
#      |b_i q1| < |q| <= sqrt 2 (B+1) and a_i >= R - sqrt 2 (B+1) >= R/2 > 0.  Read, not
#      checked here.  Where it fails the term m_i/a_i is undefined and the table does not apply.
# What this file checks: fact 1 (both one-sided bounds, rational case), fact 2 (the product
# difference, both sides), fact 4 (the coefficient bound and the symmetric-product step),
# fact 5 (each row's linear combination and the two final constants), the reciprocal-invariance
# of the Mahler factor (reciprocal_modulus_invariance, which retires the product formula), and
# the positivity of every denominator in the reconstruction.  No float literal appears: all
# constants are exact.  Exactly ONE named sorry remains, mahler_form_of_the_height.

# ---------------------------------------------------------------------------
# Fact 1.  nearest_integer_exists.
# For a rational y = N/M (M > 0), p = floor(y + 1/2) obeys |y - p| <= 1/2, given the remainder
# identity 2 M p + r = 2 M y + M with 0 <= r < 2 M (J1).  The real case is the Archimedean axiom.
# ---------------------------------------------------------------------------
y = unknown("y")
M = unknown("M", above=0)
p = unknown("p")
r = unknown("r")


@theorem
def floor_half_upper():
    """p <= y + 1/2, from the remainder identity and r >= 0."""
    with given(2 * M * p + r == 2 * M * y + M, r >= 0, M > 0):
        return show(M * (2 * y + 1 - 2 * p) >= 0) and show(2 * y + 1 - 2 * p >= 0)


@theorem
def floor_half_lower():
    """y - 1/2 < p, from the remainder identity and r < 2 M."""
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
    """Evidence only: the conclusion on M = 1..24, N = -60..60.  Not a proof for real y."""

    def floor_half(t):
        s = t + exact("1/2")
        return s.numerator // s.denominator

    ok = True
    for m_ in range(1, 25):
        for n_ in range(-60, 61):
            t = exact(n_) / m_
            pp = floor_half(t)
            ok = ok and (t - exact("1/2") < pp) and (pp <= t + exact("1/2"))
    return ok


# ---------------------------------------------------------------------------
# Fact 2.  product_difference.
# |a|, |b| <= B and |a - a'|, |b - b'| <= d give |a b - a' b'| <= B d + (B + d) d, by the
# identity a b - a' b' = a (b - b') + b' (a - a') and the triangle inequality.
# ---------------------------------------------------------------------------
a = unknown("a")
a2 = unknown("a2")
b = unknown("b")
b2 = unknown("b2")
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
# Fact 4.  naive_height_from_weil.
# The coefficient of X^(d-k) in P = a_d prod_j (X - a_j) is (-1)^k a_d e_k(a_1,...,a_d), a sum
# of C(d,k) products of at most M(P); so |coeff| <= C(d,k) M <= 2^d M = (2 e^h)^d.
# The combinatorial step is exact below; the term-by-term product bound is the next theorem.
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
# Fact 5.  r3_reconstruction_height.  The term table of note 132 section 2, with
# T = log((B+1) Q), rho = log R, l0 = max(h(E), h(L)), mu = max h over the rational masses and
# combinations, c = log 2.  Each row closes the tabulated value from the child values by the
# height rules of fact 3: sum adds and adds log k (k terms), product adds (upper bound),
# inverse is equal, square root halves.  This is the linear bookkeeping of .md section 6; a
# wrong coefficient fails the check.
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
    """V2 = (L - n Cross)/(f R): h(L - n Cross) = l0 + mu + 4T + 2c, h(fR) = mu + rho."""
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
    """(n/2)(u1^2 + u2^2): h(n/2) = 2 mu, h(u1^2 + u2^2) = 4T + c."""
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
    """2 e^{h(V1)} has coefficient 2 * 2^(25/4) = 2^(29/4) = 2^7.25: 1 + 25/4 = 29/4."""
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
    """s_i = (R + b_i q1)^2 + b_i^2 q2^2 > 0, CONDITIONAL on |b_i q1| <= R - 1/2.  That bound
    holds in note 132's reconstruction under r3-grid-approximation section 5 hypothesis (iii)
    R >= 2 sqrt 2 (B+1) and the grid bound |q| <= sqrt 2 (B+1) (join J4, read, not checked here)."""
    R = unknown("R", above=0)
    bq1 = unknown("bq1")
    bq2 = unknown("bq2")
    with given(R >= 1, bq1 <= R - exact("1/2"), bq1 >= -(R - exact("1/2"))):
        return show((R + bq1) * (R + bq1) + bq2 * bq2 > 0)


# ---------------------------------------------------------------------------
# Fact 3.  weil_sum_product_inverse_root.  The Weil height is DEFINED by its places,
# h(a) = (1/d) sum_v n_v log^+|a|_v.  The sum, product and square-root rules are read off that
# definition place by place, by hand (md section 3, NO primitive).  The inverse rule h(1/a)=h(a)
# is the only rule that once needed the product formula.  It does not: it follows from the ONE
# primitive below together with the reciprocal-invariance of the Mahler measure, which is
# elementary and is checked here.  NOTE the product rule is an INEQUALITY h(ab) <= h(a)+h(b),
# not an equality (md section 3; the sibling leaf states it as an equality, which is false).
# The table only needs upper bounds, so it is unaffected.  (h(2)=h(1/2)=log 2 in Q, h(1)=0.)
# ---------------------------------------------------------------------------


@theorem
def reciprocal_modulus_invariance():
    """The Mahler factor of a root is invariant under a -> 1/a: with t = |a| > 0,
    max(1,t) = t max(1,1/t); telescoped over the two roots of a quadratic, this is
    max(1,t) max(1,u) = t u max(1,1/t) max(1,1/u).  Hence M(P_a) is unchanged when a is
    replaced by 1/a (the reciprocal polynomial), so h(1/a) = h(a) given the Mahler form.
    Checked by cases here; the general degree d is the same product, one root at a time."""
    tv = unknown("tv", above=0)
    uv = unknown("uv", above=0)
    with given(tv > 0, uv > 0):
        one = show(max(1, tv) == tv * max(1, 1 / tv))
        two = show(max(1, tv) * max(1, uv) == tv * uv * max(1, 1 / tv) * max(1, 1 / uv))
        return one and two


@theorem
def reciprocal_polynomial_root():
    """A root of P is the reciprocal of a root of the reciprocal polynomial P*(X)=X^2 P(1/X):
    if a2 r^2 + a1 r + a0 = 0 and r != 0 then a0 (1/r)^2 + a1 (1/r) + a2 = 0.  The general
    degree is the same line.  This is why the conjugates of 1/a are the reciprocals of those
    of a, so M(P_{1/a}) = M(P_a) and h(1/a) = h(a) given the Mahler form."""
    a0 = unknown("a0")
    a1 = unknown("a1")
    a2 = unknown("a2")
    rr = unknown("rr")
    with given(a2 * rr * rr + a1 * rr + a0 == 0, rr != 0):
        return show(a0 * (1 / rr) * (1 / rr) + a1 * (1 / rr) + a2 == 0)


@theorem
def mahler_form_of_the_height():
    """h(a) = (1/deg a) log M(P_a), P_a the primitive integer minimal polynomial, M the Mahler
    measure.  Equivalently the product formula over the places of C.  This is the ONE primitive
    of this leaf.  Analytic (Jensen's formula), quoted (Bombieri-Gubler ch. 1; Waldschmidt
    sec. 3), NOT read.  chemlean cannot state it: its atoms are unknown/root/inverse and
    "exp and log of an unknown are not in the language".  An explicit, named `sorry`."""
    return sorry(
        "h(a) = (1/deg a) log M(P_a): the identification of the absolute logarithmic Weil height "
        "with the logarithmic Mahler measure (equivalently the product formula over the places of "
        "C).  Textbook (Bombieri-Gubler ch. 1; Waldschmidt sec. 3; Jensen), QUOTED, NOT read.  The "
        "single primitive of this leaf; not expressible in chemlean (no places, no log of unknowns)"
    )


@theorem
def weil_sum_product_inverse_root():
    """h(a+b) <= h(a)+h(b)+log 2 (and + log k for k terms, by hand from the place definition);
    h(ab) <= h(a)+h(b) (place definition, by hand); h(a^(1/2)) = h(a)/2 (place definition);
    h(1/a) = h(a) (the primitive plus the reciprocal-invariance checked above).  Only ONE
    primitive is used, mahler_form_of_the_height."""
    return (
        mahler_form_of_the_height()
        and reciprocal_modulus_invariance()
        and reciprocal_polynomial_root()
    )


@theorem
def naive_height_from_weil():
    """H(a) <= 2^deg(a) M(a) = (2 e^h)^deg for deg(a) <= d*, since |coeff_k| <= C(d,k) M and
    M = e^(deg * h) by the Mahler form."""
    return (
        binomial_coefficient_below_two_to_the_d()
        and max_product_dominates_each_subset_product()
        and mahler_form_of_the_height()
    )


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
def texture_textbook_layer():
    """All five r3 sorries, discharged as far as chemlean allows.  Facts 1, 2, 4 are
    unconditional modulo the floor axiom J1; fact 5 holds given fact 3, which rests on the ONE
    primitive mahler_form_of_the_height (the product formula is retired).  Arithmetic only; not
    evidence for node R."""
    return (
        nearest_integer_exists()
        and product_difference()
        and naive_height_from_weil()
        and r3_reconstruction_height()
    )
