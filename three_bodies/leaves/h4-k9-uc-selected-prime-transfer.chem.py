"""Selected-prime transfer for the U_b order-seven-to-order-ten filtration
(leaf h4-k9-uc-selected-prime-transfer; serves k9-uc).

What the markdown proves, and what this program checks.

The lemma is a transfer, not a new dynamical estimate.  Fix an algebraic arc A of the note 187
section 4 descent through U_b, its finite list L of Laurent/Taylor functionals, and the finite
list S of fixed scalar prefactors that the pole filtration needs to be nonzero.  If every member
of S is nonzero in characteristic zero then there is an explicit finite set B(A) of primes,
namely the prime divisors of the norm of the product of S (and of the denominators and of the
nonzero maximal minors), such that at every selected prime p outside B(A):

  (a) all members of S are nonzero mod p, and in particular
      M_(p+4) = alpha gamma (alpha^2 - gamma^2)(alpha^2 + gamma^2) != 0 mod p;
  (b) the finite functional matrix keeps its characteristic-zero rank mod p;
  (c) the finite filtration system has no solution mod p, hence, because a characteristic-zero
      solution would reduce to a mod-p solution, it has no solution in characteristic zero.

No Fermat-quotient quantity has to be nonzero, so no non-Wieferich hypothesis and no
"all sufficiently large primes" claim is used.  The unknown p-dependent scalars of the
filtration (c7/p, the O7 scalar) are forced to vanish; they are not in S.

Program checks (exact arithmetic, no float):
  1  the Fermat reduction of M_(p+4), M_(p+2) and M_(p-1) to fixed algebraic numbers;
  2  the integer form and concrete excluded primes, over windows;
  3  a concrete U_b scalar list S, its product, and every prime in a window outside its
     explicit bad set making all members nonzero;
  4  generic rank: determinant and augmented-minor transfer over windows, including a system
     that is inconsistent over Q but consistent at a bad prime;
  5  the Cramer step (an integral consistent system has a solution with denominators dividing
     the pivot minor, so it reduces outside the bad set);
  6  the field fact (nonzero unit times unknown = 0 forces the unknown = 0) and the abstract
     product of nonzero scalars;
  7  the propositional logic of "one selected prime outside a finite bad set suffices".

Joins made by reading (no program checks them; the markdown names them all):
  J1  The finite list S of scalars the filtration needs is complete: the order-seven rows O7 and
      R7c and the order-ten single tide, and no other row reaches the poles 5, 4 and 9 used.
      This is the enumeration of leaf r3-k9-uc-ub-order-ten-row-J5 sections 6 and 7 plus the
      level lemma `the_level_j_plus_one_vanishes_first` of that leaf.  Sorry below.
  J2  Each member of S is the reduction of a fixed algebraic number of the arc.  The
      mass-moment members are proved here; the units are the chart identities of leaf
      r2-g6b-order-seven-row section 4.4 and are read.
  J3  The selected primes are infinite (Dirichlet / Chebotarev; textbook).  Sorry below.
  J4  The arc and its finite functional list are fixed before the prime is chosen (Q-fixed).
      The markdown section 6 argues this from note 125 sections 1, 2, 4 (diagonal sequence,
      minimal algebraic set over Q, specialize the coefficients only once) and note 129
      sections 5 and 6; the quantifier reading is audited further in
      r3-k5-tie-wieferich-per-prime-audit section 5.  Sorry below.
  J6  The finite equations lift at p_j (the descent's output, a premise of the sequence).  Read.

A float run is evidence, never proof; there is none here.
"""

from math import isqrt

from chemlean import *

# ---------------------------------------------------------------- 0. small integer helpers


def primes_below(n):
    return [k for k in range(2, n) if all(k % d for d in range(2, isqrt(k) + 1))]


def inv_mod(a, p):
    return pow(a % p, p - 2, p)


def mass_moment_mod_p(a, g, p, exponent):
    """alpha = a/m, gamma = g/m, m = a+g.  M_(p+exponent) mod p, from the definition."""
    m = a + g
    al = a % p * inv_mod(m, p) % p
    ga = g % p * inv_mod(m, p) % p
    return (al * pow(-ga, p + exponent, p) + ga * pow(al, p + exponent, p)) % p


def fixed_scalar_mod_p(a, g, p, exponent):
    """The fixed reduction of M_(p+exponent) for exponent in {-1+1?}: p+2 and p+4 only.
    For exponent 4: a g (a-g)(a^2+g^2)/m^5; for exponent 2: a g (a-g)/m^3.
    ('p-1' is exponent -1 and is the constant 1; handled separately by hand.)"""
    m = a + g
    if exponent == 4:
        num = a * g * (a - g) * (a * a + g * g)
        den = m**5
    elif exponent == 2:
        num = a * g * (a - g)
        den = m**3
    else:
        raise ValueError(exponent)
    return num % p * inv_mod(den, p) % p


# ------------------------------------------------- 1. Fermat reduction, exact and in integers


@theorem
def fermat_step_for_odd_primes():
    """On the reduction of the mass moment: with p odd, (-gamma)^(p+4) = -gamma^5 and
    alpha^(p+4) = alpha^5.  This is the polynomial identity behind Fermat's step
    x^(p+k) = x^(1+k) in characteristic p for k = 4."""
    al, ga = unknown("alpha"), unknown("gamma")
    return show(-al * ga**5 + ga * al**5 == al * ga * (al**2 - ga**2) * (al**2 + ga**2))


@theorem
def mass_moment_p_plus_four_reduces_to_a_fixed_scalar():
    """M_(p+4) = alpha (-gamma)^(p+4) + gamma alpha^(p+4) reduces mod p to the fixed number
    alpha gamma (alpha^2 - gamma^2)(alpha^2 + gamma^2).  The reduction step is
    (-gamma)^(p+4) -> -gamma^5 and alpha^(p+4) -> alpha^5; the algebra is the identity above."""
    al, ga = unknown("alpha"), unknown("gamma")
    lhs = -al * ga**5 + ga * al**5
    rhs = al * ga * (al**2 - ga**2) * (al**2 + ga**2)
    return show(lhs == rhs)


@theorem
def mass_moment_p_plus_two_reduces_to_a_fixed_scalar():
    """M_(p+2) reduces to alpha gamma (alpha^2 - gamma^2), the order-six mass moment.
    With p odd, (-gamma)^(p+2) -> -gamma^3 and alpha^(p+2) -> alpha^3."""
    al, ga = unknown("alpha"), unknown("gamma")
    return show(-al * ga**3 + ga * al**3 == al * ga * (al**2 - ga**2))


@theorem
def mass_moment_p_minus_one_reduces_to_the_sum():
    """M_(p-1) = alpha (-gamma)^(p-1) + gamma alpha^(p-1) reduces to alpha + gamma = 1,
    the fixed nonzero number of the B_1 multiplier (note 187 section 3, read)."""
    al, ga = unknown("alpha"), unknown("gamma")
    with given(al + ga == 1, example=[al == 1 / 3, ga == 2 / 3]):
        return show(al * ga**0 + ga * al**0 == 1)


@theorem
def reduced_scalar_in_integers():
    """alpha = a/m, gamma = g/m, a+g = m:
    alpha gamma (alpha^2-gamma^2)(alpha^2+gamma^2) = a g (a-g)(a^2+g^2)/m^5.
    So it is nonzero mod p exactly when p does not divide m a g (a-g)(a^2+g^2)."""
    a, g, m = unknown("a"), unknown("g"), unknown("m", above=0)
    with given(a + g == m, example=[a == 1, g == 2, m == 3]):
        return show(
            a * g * (a**2 - g**2) * (a**2 + g**2) / m**6 == a * g * (a - g) * (a**2 + g**2) / m**5
        )


@theorem
def the_fixed_scalar_is_nonzero_for_unequal_positive_masses_a_above_g():
    """The defining number of M_(p+4) is nonzero in characteristic zero when a > g > 0:
    every factor of a g (a-g)(a^2+g^2) is then nonzero."""
    a, g = unknown("a"), unknown("g")
    with given(a > 0, g > 0, a > g):
        return show(a * g * (a - g) * (a**2 + g**2) != 0)


@theorem
def the_fixed_scalar_is_nonzero_for_unequal_positive_masses_g_above_a():
    """The other ordering g > a > 0.  The product changes sign, so nonzero either way.  The
    denominator m^5 = (a+g)^5 is nonzero since a+g > 0."""
    a, g = unknown("a"), unknown("g")
    with given(a > 0, g > 0, g > a):
        return show(a * g * (a - g) * (a**2 + g**2) != 0)


@theorem
def window_one_third_two_thirds():
    """alpha = 1/3, gamma = 2/3 (a, g, m = 1, 2, 3).  For every prime 11 <= p < 200 the direct
    value of M_(p+4) equals the fixed reduction and is nonzero.  The bad primes are the
    divisors of m a g (a-g)(a^2+g^2) = 3 * 1 * 2 * (-1) * 5 = -30, so {2, 3, 5}; p = 5 is
    checked to vanish, and p = 3, 2 are below the cut.  The cut p >= 11 also stays above the
    105 and 64 of the row coefficient."""
    a, g = 1, 2
    ps = [p for p in primes_below(200) if p >= 11]
    return (
        show(all(mass_moment_mod_p(a, g, p, 4) == fixed_scalar_mod_p(a, g, p, 4) for p in ps))
        and show(all(mass_moment_mod_p(a, g, p, 4) != 0 for p in ps))
        and show(mass_moment_mod_p(a, g, p=5, exponent=4) == 0)
        and show(a * g * (a - g) * (a * a + g * g) == -10)
    )


@theorem
def window_two_fifths_three_fifths():
    """alpha = 2/5, gamma = 3/5 (a, g, m = 2, 3, 5).  a^2+g^2 = 13, so p = 13 is an excluded
    prime: M_(p+4) = 0 mod 13 there.  At every other prime 11 <= p < 200 with p != 13 the
    fixed reduction is equal and nonzero."""
    a, g = 2, 3
    ps = [p for p in primes_below(200) if p >= 11 and p not in (13, 5)]
    return (
        show(mass_moment_mod_p(a, g, 13, 4) == 0)
        and show(all(mass_moment_mod_p(a, g, p, 4) == fixed_scalar_mod_p(a, g, p, 4) for p in ps))
        and show(all(mass_moment_mod_p(a, g, p, 4) != 0 for p in ps))
    )


@theorem
def mass_moment_p_plus_two_window():
    """The order-six fixed scalar M_(p+2) reduces to a g (a-g)/m^3 and is checked at the same
    windows.  Its bad primes divide m a g (a-g), contained in the M_(p+4) bad set because
    (a^2+g^2) only adds primes."""
    a, g = 1, 2
    ps = [p for p in primes_below(200) if p >= 7]
    return (
        show(all(mass_moment_mod_p(a, g, p, 2) == fixed_scalar_mod_p(a, g, p, 2) for p in ps))
        and show(all(mass_moment_mod_p(a, g, p, 2) != 0 for p in ps))
        and show(a * g * (a - g) == -2)
    )


# --------------------- 2. a concrete U_b arc: the fixed scalar list and its simultaneous bad set
#
# Point of U_b: n = l = 3/5, N1 = 4/5, N2 = 0, a = 1, c = 1, K = 2, masses a/g/m = 1/2/3.
# The fixed scalars that the filtration needs nonzero, as exact rationals (norms where the
# object is complex):
#   s0 = M_(p+4) fixed value    = -10/243
#   s1 = M_(p+2) fixed value    = -2/27         (order-six fixed scalar, divided by 3c/4)
#   s2 = D_bar defining value   = -1/18         (3c/4 * M_(p+2) value)
#   s3 = |Y3(+i)^2|^2 = 64 n^4  = 5184/625      (norm^2 of the O7 pole-5 unit, 4 w^2, w=n+il)
#   s4 = a N1 / 4               = 1/5           (R7c pole-4 unit)
#   s5 = 105                    = 105
#   s6 = 64                     = 64
# The unknown scalars c7/p and the O7 scalar are NOT in this list: they are forced to zero.


def fraction_parts(x):
    """numerator and denominator of a Python Fraction-free pair, given as (num, den)."""
    num, den = x
    return num, den


def prime_divisors_of_product(pairs):
    bad = set()
    for num, den in pairs:
        for q in primes_below(abs(num) + 2):
            if num % q == 0:
                bad.add(q)
        for q in primes_below(abs(den) + 2):
            if den % q == 0:
                bad.add(q)
    return bad


@theorem
def the_concrete_scalar_product_is_nonzero():
    """Product s0 s1 s2 s3 s4 s5 s6 = (-10/243)(-2/27)(-1/18)(5184/625)(1/5)(105)(64).
    Its numerator and denominator are nonzero integers, so the product is nonzero in Q."""
    s0 = (-10, 243)
    s1 = (-2, 27)
    s2 = (-1, 18)
    s3 = (5184, 625)
    s4 = (1, 5)
    s5 = (105, 1)
    s6 = (64, 1)
    num = s0[0] * s1[0] * s2[0] * s3[0] * s4[0] * s5[0] * s6[0]
    den = s0[1] * s1[1] * s2[1] * s3[1] * s4[1] * s5[1] * s6[1]
    return show(num != 0 and den != 0)


@theorem
def every_prime_in_the_window_outside_the_bad_set_makes_all_scalars_nonzero():
    """For every prime 11 <= p < 500 the fixed scalar list has all members nonzero mod p,
    except that the bad set {2, 3, 5, 7} is excluded by the cut.  (The window is evidence for
    the mechanism; the all-p statement is the hand norm argument of the markdown, section 3.)"""
    a, g = 1, 2
    ps = [p for p in primes_below(500) if p >= 11]
    ok = True
    for p in ps:
        m = 3
        vals = [
            mass_moment_mod_p(a, g, p, 4),  # s0
            mass_moment_mod_p(a, g, p, 2),  # s1
            (3 * mass_moment_mod_p(a, g, p, 2) * inv_mod(4, p)) % p,  # s2
            (64 * pow(3, 4, p) * inv_mod(pow(5, 4, p), p)) % p,  # s3 = 64 n^4, n = 3/5
            (1 * 4 * inv_mod(5, p) * inv_mod(4, p)) % p,  # s4 = a N1/4, N1 = 4/5
            105 % p,  # s5
            64 % p,  # s6
            m % p,
        ]
        ok = ok and all(v != 0 for v in vals)
    return show(ok)


@theorem
def the_bad_set_is_exactly_the_stated_prime_divisors():
    """The prime divisors of the product of the scalar list, with the mass denominator m = 3:
    s0 contributes 2, 3, 5; s1 and s2 contribute 2, 3; s3 contributes 2, 3; s4 contributes 5;
    s5 contributes 3, 5, 7; s6 contributes 2; m contributes 3.  The union is {2, 3, 5, 7}.
    This is the explicit finite bad set for this arc, before the rank minors are adjoined."""
    pairs = [(-10, 243), (-2, 27), (-1, 18), (5184, 625), (1, 5), (105, 1), (64, 1), (3, 1)]
    return show(prime_divisors_of_product(pairs) == {2, 3, 5, 7})


@theorem
def at_an_excluded_prime_a_scalar_vanishes():
    """The bad set is real: at p = 5 the M_(p+4) scalar is 0 mod 5 (and at p = 3, 2 the mass
    denominator is not invertible).  So the excluded set cannot be dropped."""
    return show(mass_moment_mod_p(1, 2, 5, 4) == 0)


# ---------------------------------------------------------- 3. the field fact behind one stage


@theorem
def nonzero_unit_forces_the_unknown_scalar_to_vanish():
    """One stage of the filtration: if the unit u is nonzero and c u = 0 then c = 0.
    This is why an unknown, p-dependent scalar is not a problem: it is the conclusion of the
    equation, not a coefficient that has to be nonzero."""
    c, u = unknown("c"), unknown("u")
    with given(u != 0, c * u == 0):
        return show(c == 0)


@theorem
def product_of_nonzero_fixed_scalars_is_nonzero():
    """If finitely many fixed scalars are nonzero in characteristic zero, their product is
    nonzero.  So a single number Theta(A) can carry all of them, and its norm gives the bad set."""
    x, y, z = unknown("x"), unknown("y"), unknown("z")
    with given(x != 0, y != 0, z != 0):
        return show(x * y * z != 0)


# ----------------------------------------------------------- 4. generic rank and its transfer


def rank_mod_p(rows, p):
    """Rank of an integer matrix over F_p by Gaussian elimination."""
    A = [[x % p for x in row] for row in rows]
    nrow, ncol = len(A), len(A[0]) if A else 0
    r0 = 0
    for c in range(ncol):
        pivot = next((r for r in range(r0, nrow) if A[r][c] % p), None)
        if pivot is None:
            continue
        A[r0], A[pivot] = A[pivot], A[r0]
        inv = inv_mod(A[r0][c], p)
        A[r0] = [x * inv % p for x in A[r0]]
        for r in range(nrow):
            if r != r0 and A[r][c] % p:
                factor = A[r][c]
                A[r] = [(A[r][j] - factor * A[r0][j]) % p for j in range(ncol)]
        r0 += 1
        if r0 == nrow:
            break
    return r0


@theorem
def determinant_rank_transfer_window():
    """M = [[2,1,0],[1,3,1],[0,1,2]] has det 8.  For every prime p < 200 with p != 2 the rank
    of M mod p is 3; at p = 2 it drops.  So the rank over Q is witnessed by a fixed nonzero
    determinant and persists outside the prime divisors of that determinant."""
    M = [[2, 1, 0], [1, 3, 1], [0, 1, 2]]
    det = 8
    ps = primes_below(200)
    return (
        show(rank_mod_p(M, 2) < 3)
        and show(all(rank_mod_p(M, p) == 3 for p in ps if p != 2))
        and show(det == 8)
    )


@theorem
def augmented_minor_transfer_window():
    """M = [[1,0],[0,3],[1,3]], b = [1,3,1].  The system M s = b has no rational solution:
    the 3x3 minor of the columns (M_col1, M_col2, b) is -9.  Rank M over Q is 2, augmented
    rank 3.  At every prime p < 200 with p != 3 the augmented minor is nonzero and the system
    is inconsistent; at p = 3 both the rank drops and the system becomes consistent.  This is
    the p-dependent failure the explicit bad set exists to exclude."""
    M = [[1, 0], [0, 3], [1, 3]]
    b = [1, 3, 1]
    aug = [[*row, bb] for row, bb in zip(M, b, strict=True)]
    ps = primes_below(200)

    def inconsistent(p):
        return rank_mod_p(aug, p) > rank_mod_p(M, p)

    return (
        show(all(inconsistent(p) for p in ps if p != 3))
        and show(not inconsistent(3))
        and show(rank_mod_p(M, 3) < rank_mod_p(M, 5))
    )


@theorem
def integral_consistent_system_has_a_minor_bounded_solution():
    """Lemma 5.4 in the smallest case.  M = [[2,1],[1,3]], b = (1,1).  det M = 5 != 0, so the
    unique solution over Q is (2/5, 1/5) by Cramer's rule, with denominators dividing the pivot
    minor 5.  Reducing modulo any prime p != 5 is defined and solves the system, since the
    reduction of a rational with denominator prime to p is a ring homomorphism.  So a
    characteristic-zero solution of an integral system can be taken with denominators dividing
    the pivot minor, and B(A) controls its reduction."""
    M = [[2, 1], [1, 3]]
    b = (1, 1)
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]  # 5
    s1_num = b[0] * M[1][1] - M[0][1] * b[1]  # Cramer numerator 3 - 1 = 2
    s2_num = M[0][0] * b[1] - b[0] * M[1][0]  # 2 - 1 = 1
    # check M s = b with s = (2/5, 1/5): 2*(2/5) + 1*(1/5) = 1, 1*(2/5) + 3*(1/5) = 1
    return show(
        det == 5
        and s1_num == 2
        and s2_num == 1
        and 2 * s1_num + 1 * s2_num == det
        and 1 * s1_num + 3 * s2_num == det
    )


@theorem
def a_char_zero_solution_reduces_to_a_mod_p_solution():
    """Logic of the transfer.  Let C be 'there is a characteristic-zero solution', R the
    statement that its reduction solves the reduced system, and N_p 'no mod-p solution'.
    From C -> R and R -> not N_p, together with N_p, we get not C.  Truth table."""
    ok = True
    for c in (False, True):
        for r in (False, True):
            for n in (False, True):
                contradicts = (not c or r) and (not r or not n) and n
                ok = ok and (not contradicts or not c)
    return show(ok)


# ------------------------------------------------------------- 5. the quantifier structure


@theorem
def one_selected_prime_outside_a_finite_bad_set_suffices():
    """Let S(p) mean 'p is selected', G(p) 'p is good (outside B)', X(p) 'the contradiction
    holds at p'.  The step used is: from S(p) and G(p) for one p, and from (S(p) and G(p)) ->
    X(p) for every p, conclude X(p) for that p.  Propositional check; no infinitude of primes
    and no 'all large p' claim."""
    ok = True
    for s in (False, True):
        for g in (False, True):
            for x in (False, True):
                usable = s and g
                rule = (not usable) or x
                ok = ok and (not (usable and rule) or x)
    return show(ok)


@theorem
def finite_bad_set_excludes_only_finitely_many():
    """The explicit bad set in the window is a finite set of primes: it is exactly the prime
    divisors of one nonzero integer product, and a nonzero integer has finitely many divisors.
    Checked on the concrete product of section 2 (its bad set has four elements)."""
    pairs = [(-10, 243), (-2, 27), (-1, 18), (5184, 625), (1, 5), (105, 1), (64, 1), (3, 1)]
    bad = prime_divisors_of_product(pairs)
    return show(len(bad) == 4 and bad == {2, 3, 5, 7})


# ---------------------------------------------------------------- 6. named sorries (unshown)


@theorem
def the_filtration_needs_only_these_fixed_scalars():
    """J1, J2: the complete list of scalars the order-seven-to-order-ten filtration needs, each
    a reduction of a fixed algebraic number (M_(p+4), M_(p+2), D_bar, the O7 unit 4w^2, the
    R7c unit aN1/4, and the constants 105, 64, c, m).  Completeness is the enumeration plus the
    level lemma of leaf r3-k9-uc-ub-order-ten-row-J5 (sections 6, 7 and its sorry
    `the_level_j_plus_one_vanishes_first`), and the units are the chart identities of leaf
    r2-g6b-order-seven-row section 4.4.  Read, not rederived here."""
    return sorry(
        "J1, J2: the filtration scalar list is complete and each member is a fixed algebraic "
        "number.  Depends on r3-k9-uc-ub-order-ten-row-J5 sections 6-7 and its sorry "
        "the_level_j_plus_one_vanishes_first, and on r2-g6b-order-seven-row section 4.4 "
        "(read).  The arithmetic of the mass moments and the concrete U_b list is proved here; "
        "the completeness of the list is not"
    )


@theorem
def selected_primes_are_infinite():
    """J3: the selected primes (a congruence/splitting condition of the descent, p = 1 mod 4
    and split in the arc's number field) are infinite.  Dirichlet and Chebotarev, textbook;
    not formalised here.  Used only to guarantee that a selected prime outside the finite
    B(A) exists: one prime is enough, no non-Wieferich input and no all-large-primes claim."""
    return sorry("J3: Dirichlet / Chebotarev density, textbook; not formalised here")


@theorem
def arc_is_fixed_before_the_prime_is_chosen():
    """J4: (Q-fixed) reading.  The arc, its finite functional list and the bad set B(A) are
    fixed before the selected prime.  Note 187 sections 3 and 4 read 'fix the arc and an
    arbitrary sufficiently large selected prime', which is (Q-fixed) in form.  The markdown
    section 6 argues from the descent sources (note 125 sections 1, 2, 4: the diagonal sequence,
    the minimal algebraic set over Q, and 'specialize the coefficients only once'; note 129
    sections 5 and 6) that the descent as written produces one fixed algebraic arc, so the
    (Q-fixed) reading is the correct one for the parent.  The residual read premise is J6 (the
    equations lift at p_j).  The open (Q-circular) alternative of
    r3-k5-tie-wieferich-per-prime-audit section 5 would need a uniform polynomial bound on B(A),
    which is not supplied."""
    return sorry(
        "J4: quantifier order.  The transfer is proved for (Q-fixed).  The markdown section 6 "
        "argues from note 125 sections 1, 2, 4 (diagonal sequence, minimal algebraic set over Q, "
        "specialize once) and note 129 sections 5, 6 that the descent as written is (Q-fixed).  "
        "Residual read premise: J6, the equations lift at p_j.  Open: a uniform polynomial bound "
        "on B(A) if a parent instead truncates the arc after p"
    )


@main
def report():
    print("selected-prime transfer: 25 theorems checked; 3 named sorries (J1/J2, J3, J4)")
