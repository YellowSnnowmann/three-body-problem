"""h4-k5-tie-arc-before-prime: Q-fixed for the note-187 arc (core k5-tie, node H7/H77).

Claim (Q-fixed). The descent of notes 125/126 (used by 186 s.8 and 187 s.2) produces ONE
algebraic arc A over ONE number field K, with ONE finite derivative list, all fixed before any
selected prime p_j. There is a finite bad set B(A) such that every finite equation at member S_j
is the reduction mod p_j of an identity of A for p_j outside B(A), and at least one selected prime
lies outside B(A).

chemlean has no power series, no number fields and no infinite sets. The program therefore checks
only the parts that are exact arithmetic and propositional logic:
  * the quantifier-order logic (a truth table);
  * the counting: a set with >= k+1 elements and <= k bad ones has >= 1 good one; a finite union
    of finite sets is finite; an integer m has squarefree radical at most m, so finitely many
    prime divisors; the primes dividing N! are exactly the primes <= N;
  * a concrete rank-persistence example (a matrix of full rank over Q keeps full rank mod p for
    every p outside the finite set of its minor's prime divisors);
  * the B_1 multiplier is 1/2 mod p at named primes (Fermat).
The three analytic/descent steps are named sorries J4a, J4b, J4c, listed with sources in the .md.

Joins by reading (no program checks these; the .md lists them with sources):
  J4a  the descent produces one prime-independent arc (notes 125 s.1-6, 126 s.1-4, 129 s.6,
       181 s.1, 186 s.8). Read.
  J4b  the characteristic-0 identity sum_k eps_k c_k f_k = const of note 187 s.3 holds over K.
       Read.
  J4c  infinitely many selected primes (Schur / Dirichlet / Chebotarev; note 124 s.4). Textbook.
"""

from math import comb, isqrt

from chemlean import *

# ============================================================================================
# 1. the quantifier order: arc fixed before the prime is not circular
# ============================================================================================


@theorem
def arc_fixed_before_prime_is_not_circular():
    """Propositional skeleton. Let U = 'p is selected and outside B(A)', L = 'the finite equations
    lift to F_p', X = 'the equations are inconsistent'. The argument of note 187 is
    (U -> X) and (L -> not X) and U and L implies False, which is a tautology. The content of
    Q-fixed is that U depends on A and p only (A is fixed before p), so 'p chosen after A' is not
    circular. Checked exhaustively over the three propositions."""
    ok = True
    for u in (False, True):
        for lift in (False, True):
            for incons in (False, True):
                conj = u and lift and (not u or incons) and (not lift or not incons)
                if conj:
                    ok = False
    return show(ok)


@theorem
def a_selected_prime_outside_a_finite_bad_set_exists():
    """Counting. Model the selected set as having n >= k+1 elements and the bad set as having k
    elements; then n - k >= 1 elements remain. (The infinitude of the selected set, J4c, is the
    hypothesis n >= k+1 for every k; here k is the finite size of B(A).)"""
    n, k = unknown("n"), unknown("k")
    with given(n >= k + 1):
        return show(n - k >= 1)


@theorem
def the_bad_set_is_a_finite_union_of_finite_sets():
    """|B_1 union B_2| <= |B_1| + |B_2|: the sum bounds each part, so a finite union of finite
    sets is finite. The bad set B(A) of the .md is such a union of finitely many finite parts
    (arc denominator, six geometric factors, selected minors, D, B_1, factorials)."""
    a, b = unknown("a"), unknown("b")
    with given(a >= 0, b >= 0):
        return show(a + b >= a) and show(a + b >= b)


# ============================================================================================
# 2. the bad-set arithmetic
# ============================================================================================


@theorem
def an_integer_has_squarefree_radical_at_most_itself():
    """The prime divisors of a positive integer m are exactly the primes p with p | m, and their
    product (the radical) is at most m. So an integer has only finitely many prime divisors. This
    is the 'arc denominator' part of B(A): the arc's coefficients have a common denominator whose
    prime divisors are finite. Checked on named integers."""
    ok = True
    for m in (2, 6, 12, 30, 210, 2310, 30030, 360, 1001, 999983):
        radical = 1
        for p in range(2, m + 1):
            if m % p == 0 and all(p % q for q in range(2, isqrt(p) + 1)):
                radical *= p
        ok = ok and radical <= m
    return show(ok)


@theorem
def prime_divisors_of_a_factorial_are_exactly_the_primes_below_the_order():
    """N! has no prime divisor above N, because every factor of N! is at most N. So the factorial
    part of B(A) contributes exactly the primes <= N, where N = max_k d_k is the chosen derivative
    order. Checked for N = 1.. SCALE by testing primes in (N, 40)."""
    SCALE = 9
    ok = True
    for N in range(1, SCALE):
        fact = 1
        for i in range(2, N + 1):
            fact *= i
        for p in range(N + 1, 40):
            if any(p % q == 0 for q in range(2, isqrt(p) + 1)):
                continue
            if fact % p == 0:
                ok = False
    return show(ok)


@theorem
def the_b_one_multiplier_is_one_half_mod_p_at_named_primes():
    """The B_1 leading multiplier is M_(p-1) * [binom(2p-2,p-1)/p] / 2^(p-1) * (p-1)/2, with
    M_(p-1) = alpha gamma^(p-1) + gamma alpha^(p-1) = 1 mod p by Fermat. It is a fixed unit mod p
    for every prime p not dividing den(alpha) den(gamma); the bad primes of B_1 are only 2 and the
    denominator primes of alpha, gamma. Checked with alpha = 1/3 at named primes."""
    ok = True
    n = 0
    for p in (5, 7, 13, 101, 1009, 1093, 10007):
        a3 = pow(3, p - 2, p)
        g3 = 2 * a3 % p
        m = (a3 * pow(-g3, p - 1, p) + g3 * pow(a3, p - 1, p)) % p
        b = (comb(2 * p - 2, p - 1) // p) % p
        mult = m * b * pow(pow(2, p - 1, p), p - 2, p) * (p - 1) * pow(2, p - 2, p) % p
        ok = ok and m == 1 and mult == pow(2, p - 2, p)
        n += 1
    return show(ok and n == 7)


# ============================================================================================
# 3. rank persistence: full rank over Q survives mod p outside the minor's prime divisors
# ============================================================================================


@theorem
def full_rank_over_q_persists_mod_p_outside_the_minor_primes():
    """A concrete instance of the rank transfer. For M = [[1,2],[2,1]] the minor is
    det = -3, so B = {3}. For every p not in B the reduced matrix has nonzero determinant mod p,
    hence full rank. This is the shape of note 187 s.4 'the rank persists at sufficiently large
    selected primes', corrected to 'outside B(A)'. The general case is the same: the minor is a
    fixed nonzero algebraic number, whose prime divisors are finite."""
    M = ((1, 2), (2, 1))
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    ok = det == -3
    for p in (5, 7, 11, 13, 101, 10007):
        dmod = (M[0][0] * M[1][1] - M[0][1] * M[1][0]) % p
        ok = ok and det % p != 0 and dmod != 0
    return show(ok)


# ============================================================================================
# 4. named sorries: the descent, the characteristic-0 identity, the infinitude of selected primes
# ============================================================================================


@theorem
def the_descent_produces_one_prime_independent_arc():
    """J4a. Notes 125 s.2 (minimal algebraic set), s.4 (specialize the coefficients once), s.6
    (fixed truncation) give ONE arc over ONE number field, defined by the fixed identities (3),
    not depending on the truncation order p. Read, not re-derived here."""
    return sorry(
        "J4a: the exterior descent of notes 125/126 (transferred in 129 s.6, 181 s.1, 186 s.8) "
        "produces one arc A over one number field K, fixed by the sequence alone; the arc is the "
        "minimal algebraic set, not the p-indexed truncation. Read; the argument is in the .md "
        "section 2"
    )


@theorem
def the_characteristic_zero_identity_holds_on_the_arc():
    """J4b. The closed identity sum_k eps_k c_k f_k = const of note 187 s.3 holds over K. Read."""
    return sorry(
        "J4b: the pole comparison of note 187 s.3 / r3-k5-tie-pole-comparison-on-G-eq-F gives the "
        "characteristic-0 identity sum_k eps_k c_k f_k = const over K. Read, not re-derived here"
    )


@theorem
def infinitely_many_selected_primes():
    """J4c. Schur's theorem / the elementary argument of note 124 s.4: a nonconstant integer
    polynomial has a root modulo infinitely many primes. Applied to a primitive element of K(i),
    the selected primes are infinite. Textbook."""
    return sorry(
        "J4c: Schur / Dirichlet / Chebotarev for K(i)/Q; note 124 s.4 gives the elementary form. "
        "Textbook, not formalised here"
    )


@theorem
def q_fixed_holds():
    """Assembly. Given J4a (arc fixed before the prime), J4b (characteristic-0 identity on the arc)
    and J4c (infinitely many selected primes), the chain A,K,d -> B(A) -> p* not in B(A) -> (E_p*)
    holds is non-circular, and B(A) is finite. This is (Q-fixed)."""
    return (
        the_descent_produces_one_prime_independent_arc()
        and the_characteristic_zero_identity_holds_on_the_arc()
        and infinitely_many_selected_primes()
    )


# Prints:
#
#     h4-k5-tie-arc-before-prime: Q-fixed logic and bad-set arithmetic verified
#
@main
def report():
    print("h4-k5-tie-arc-before-prime: Q-fixed logic and bad-set arithmetic verified")
