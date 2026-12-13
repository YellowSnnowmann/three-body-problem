from chemlean import *

# Lemma r2-g6-r-note179-sec1-2-two-residues: audit of note 179, sections 1 and 2.
#
# JOINS BY READING (no program here checks them; the md lists them in full):
#   J1. Euler's criterion and the power sum  sum_u u^k = -1 if (p-1)|k, k>0, else 0
#       turn the character sum into the coefficient of u^(p-1). Shown by hand in
#       the md (section 2). Only finite checks (listed primes) are run here.
#   J2. Hasse, the action of Frobenius on E[l], and Chebotarev are the
#       sorries below. Their statements were read (Sutherland, 18.783 notes 8
#       thm 8.3; 18.786 notes 22 cor 22.2; 18.785 notes 28 thm 28.9); proofs
#       are NOT read.
#   J3. The counting that the exceptional set of primes has density zero, and
#       the choice of Frobenius classes outside it, are by hand in the md.
#   J4. That note 177/127/128 give the equations (1), (2) and the identity (5)
#       is read, not checked. The md says which lines of 127, 128, 177 were read.
#   J5. That span(a_+, a_-) is the inner plane (from 177 section 1) is read.
#   J6. That reductions work at EVERY degree-one prime outside a finite set
#       (note 124 only argues "infinitely many") is a join of note 179 section 2
#       that is not shown in note 124. See the md, section 6.
# Sources: notes 124, 127, 128, 177, 179 (read, in this repo). Sutherland
# statements read by fetching the PDFs: Hasse (thm 8.3), cor 22.2, thm 28.9.
# Their proofs were not read. Sutherland's Dirichlet density d(S) is what thm
# 28.9 uses.

from math import comb, isqrt


# ----------------------------------------------------------------------------
# Finite exact computations: the independent re-verification.
# ----------------------------------------------------------------------------


def hasse_poly(p):
    """Coefficients of F(y) = sum_j binom(d,j)^2 y^j, d = (p-1)/2, as whole numbers mod p."""
    d = (p - 1) // 2
    return [comb(d, j) ** 2 % p for j in range(d + 1)]


def poly_at(c, y, p):
    return sum(a * pow(y, k, p) for k, a in enumerate(c)) % p


def trace_by_counting(p, lam):
    """a = p + 1 - #E(F_p) for v^2 = u(u-1)(u-lam), counted point by point."""
    squares = {(v * v) % p for v in range(p)}
    points = 1  # the point at infinity
    for u in range(p):
        g = u * (u - 1) * (u - lam) % p
        if g == 0:
            points += 1
        elif g in squares:
            points += 2
    return p + 1 - points


PRIMES = (5, 13, 17, 29, 37, 41, 53)


@theorem
def the_trace_is_F_of_lambda_at_listed_primes():
    """For p = 5, 13, 17, 29, 37 (and 41, 53) and every lambda not 0 or 1:
    the counted trace a satisfies a = F(lambda) mod p, and |a| <= 2 sqrt p.

    Here (-1)^d = 1 since p = 1 mod 4. Finite check only. The general p is by hand (J1).
    """
    ok = True
    for p in PRIMES:
        f = hasse_poly(p)
        for lam in range(2, p):
            a = trace_by_counting(p, lam)
            ok = ok and (a - poly_at(f, lam, p)) % p == 0 and a * a <= 4 * p
    return ok


@theorem
def binom_d_j_squared_is_b_j_squared_mod_p():
    """binom(d,j) = (-1)^j binom(2j,j)/4^j mod p for j <= d = (p-1)/2, so F is the F_p of note 127."""
    ok = True
    for p in PRIMES:
        d = (p - 1) // 2
        for j in range(d + 1):
            lhs = comb(d, j) % p
            rhs = ((-1) ** j * comb(2 * j, j) * pow(4, -j, p)) % p
            ok = ok and lhs == rhs
    return ok


@theorem
def F_solves_the_hypergeometric_equation_mod_p():
    """The recurrence (k+1)^2 f_(k+1) = (k+1/2)^2 f_k holds mod p for every k, with f_(d+1) = 0.

    This is the equation y(1-y)F'' + (1-2y)F' - F/4 = 0 coefficient by coefficient.
    """
    ok = True
    for p in PRIMES:
        d = (p - 1) // 2
        f = hasse_poly(p)
        inv4 = pow(4, -1, p)
        for k in range(d + 1):
            nxt = f[k + 1] if k < d else 0
            ok = ok and ((k + 1) ** 2 * nxt - (2 * k + 1) ** 2 * inv4 * f[k]) % p == 0
    return ok


@theorem
def the_pair_S_and_S_prime_gives_back_F_at_every_xi():
    """For every xi in F_p with xi^2 not 0 or 1, F(xi^2) = 2(1+xi^2)(1-S) + 2 xi (1-xi^2) S'.

    S(xi) = 1 - A0(xi^2)/2 and S' is the formal derivative in xi of that polynomial.
    """
    ok = True
    for p in PRIMES:
        d = (p - 1) // 2
        f = hasse_poly(p)
        a0 = [(2 * k + 1) * f[k] % p for k in range(d + 1)]
        inv2 = pow(2, -1, p)
        for xi in range(1, p):
            y = xi * xi % p
            if y in (0, 1):
                continue
            s = (1 - poly_at(a0, y, p) * inv2) % p
            ds = (-inv2 * sum(a0[k] * 2 * k * pow(xi, 2 * k - 1, p) for k in range(1, d + 1))) % p
            rec = (2 * (1 + y) * (1 - s) + 2 * xi * (1 - y) * ds) % p
            ok = ok and rec == poly_at(f, y, p)
    return ok


@theorem
def the_trace_at_xi_1_plus_i_in_both_degree_one_primes():
    """k = Q(i), xi = 1 + i, xi^2 = 2i. At each degree-one prime (i -> a square root of -1 mod p)
    either 2i is 0 or 1 (an excluded prime, p = 5 with i = 3 only here) or a = F(2i) mod p."""
    ok = True
    excluded = []
    for p in (5, 13, 17, 29, 37):
        f = hasse_poly(p)
        for i in range(p):
            if (i * i + 1) % p:
                continue
            y = (1 + i) ** 2 % p
            if y in (0, 1):
                excluded.append((p, i))
                continue
            ok = ok and (trace_by_counting(p, y) - poly_at(f, y, p)) % p == 0
    return ok and excluded == [(5, 3)]


# ----------------------------------------------------------------------------
# Scalar identities (checked for every value of the unknowns).
# ----------------------------------------------------------------------------


@theorem
def F_is_recovered_from_value_and_derivative_without_dividing_by_xi():
    """F = 2(1+xi^2)(1-S) + 2 xi (1-xi^2) S'.

    Given the equation for F, A0 = F + 2 y F1, A1 = 3 F1 + 2 y F2 (derivative of A0),
    S = 1 - A0/2, S' = -xi A1 and y = xi^2.  Division by xi is not needed; xi != 0 is
    used only so that the curve v^2 = u(u-1)(u-xi^2) is non-singular.
    """
    xi, F, F1, F2 = [unknown(n) for n in ("xi", "F", "F1", "F2")]
    y = xi**2
    A0 = F + 2 * y * F1
    A1 = 3 * F1 + 2 * y * F2
    S = 1 - A0 / 2
    S1 = -xi * A1
    with given(y * (1 - y) * F2 == (2 * y - 1) * F1 + F / 4):
        return show(2 * (1 + y) * (1 - S) + 2 * xi * (1 - y) * S1 == F)


@theorem
def tr_M_squared_equal_two_and_tr_M_equal_two_force_det_one():
    """tr M = 2 and tr M^2 = 2 give det M = 1 (so 2 det M = 2 and 2 is a unit mod odd l)."""
    a, b, c, d = [unknown(n) for n in ("a", "b", "c", "d")]
    tr = a + d
    tr2 = a**2 + 2 * b * c + d**2
    det = a * d - b * c
    with given(tr == 2, tr2 == 2):
        return show(2 * det == 2)


@theorem
def a_norm_cannot_be_one_mod_every_odd_prime():
    """For every norm N from 2 to 3000 there is an odd prime l not dividing N with N != 1 mod l:
    take l the least odd prime above N. In general l > N > N - 1 > 0 gives l not dividing N - 1.
    """
    ok = True
    for n in range(2, 3001):
        ell = n + 1
        while ell % 2 == 0 or any(ell % q == 0 for q in range(2, isqrt(ell) + 1)):
            ell += 1
        ok = ok and ell > n and (n - 1) % ell != 0 and n % ell != 0
    return ok


@theorem
def the_isotropic_central_solution_obeys_the_scalar_equations():
    """With R = 1/X^2, X' = -(W/2) X^4, W^2 = 2K, the exact solution of note 179 section 2
    has: radial speed R' = W X (energy zero), V_e' = -K Y_e/R^3, and the d0 component:
    W (2 - 2X) X' = -2K X^4 (1 - X).  Y^2 = R^2 holds since e.d0 = d0.d0 = 0 (by hand)."""
    X, W, K = [unknown(n) for n in ("X", "W", "K")]
    Xp = -(W / 2) * X**4
    with given(2 * K == W**2):
        # e component of V': W X' = -K X^4, using Y_e/R^3 = X^6 / X^2 = X^4
        e_part = show(W * Xp == -K * X**4)
        # d0 component, multiplied by W to clear the division: W (2-2X) X' = -(2K) X^4 (1-X)
        d_part = show(W * (2 - 2 * X) * Xp == -2 * K * X**4 * (1 - X))
        # energy zero: (W X)^2 / 2 - K X^2 = 0
        energy = show((W * X) ** 2 / 2 - K * X**2 == 0)
        return e_part and d_part and energy


@theorem
def the_isotropic_arguments_have_the_stated_form():
    """With R = 1/X^2 and phi = (2/W)(R - 1/X): a.Y/R = xi + 2 B (1-X)/W and
    a.V = W xi X + B (2X - X^2). Written with u = 1/X, u X = 1."""
    X, u, W, xi, B = [unknown(n) for n in ("X", "u", "W", "xi", "B")]
    R = u**2
    with given(u * X == 1, W > 0):
        phi = (2 / W) * (R - u)
        # (xi R + phi B)/R = xi + (2/W)(1 - 1/u... ) B, with 1/u = X
        arg = show((xi * R + phi * B) == R * (xi + 2 * B * (1 - X) / W))
        # velocity: phi' = (2/W)(R' - R'/(2 sqrt R)) with R' = W X, 1/sqrt R = X
        speed = show((2 / W) * (W * X - (W * X) * X / 2) == 2 * X - X**2)
        return arg and speed


@theorem
def the_fourth_power_coefficient_of_Q_is_three_halves_h_B_squared():
    """3/2 (a.V)^2 with a.V = W xi X + B(2X - X^2) has X^4 coefficient 3 B^2 / 2."""
    X, W, xi, B = [unknown(n) for n in ("X", "W", "xi", "B")]
    aV = W * xi * X + B * (2 * X - X**2)
    # (3/2) aV^2 - [terms of degree <= 3 in X] == (3/2) B^2 X^4
    lower = (
        (3 / 2) * (W * xi) ** 2 * X**2
        + 3 * W * xi * B * (2 * X**2 - X**3)
        + (3 / 2) * B**2 * (4 * X**2 - 4 * X**3)
    )
    return show((3 / 2) * aV**2 - lower == (3 / 2) * B**2 * X**4)


@theorem
def the_log_term_of_the_radial_point_is_W_X_cubed():
    """(d/dT) log R = R'/R = W X^3 when R = X^-2, R' = W X.  Then the (j+1)st derivative of
    log R is W times the jth derivative of X^3, as used in (2).  Written with u = 1/X."""
    X, u, W = [unknown(n) for n in ("X", "u", "W")]
    with given(u * X == 1, u > 0):
        return show((W * X) / (u**2) == W * X**3)


# ----------------------------------------------------------------------------
# The number theory of section 1 that is NOT shown here (named sorries).
# ----------------------------------------------------------------------------


@theorem
def hasse_bound_for_the_legendre_curve():
    """|a| <= 2 sqrt(p). Checked for the listed primes; the general statement is Hasse."""
    ok = all(
        trace_by_counting(p, lam) ** 2 <= 4 * p for p in PRIMES for lam in range(2, p)
    )
    return ok and sorry("Hasse's bound |a_p| <= 2 sqrt p (Sutherland 18.783 notes 8, thm 8.3; proof unread)")


@theorem
def frobenius_acts_on_torsion_with_trace_a_and_determinant_norm():
    """At a prime of good reduction not above l, Frob acts on E[l] with trace a and det N p mod l."""
    return sorry(
        "Sutherland 18.786 notes 22, cor 22.2 and the lines above it: Frob_p in GL2(Z/l) has trace "
        "a_p and determinant N(p) mod l; proofs unread"
    )


@theorem
def every_conjugacy_class_of_the_l_torsion_field_occurs_among_degree_one_primes_outside_a_null_set():
    """Chebotarev for K_l = k(E[l]) over k, with a density-zero set removed."""
    return sorry(
        "Sutherland 18.785 notes 28, thm 28.9 (Dirichlet density #C/#G); the exceptional set has "
        "convergent sum of 1/N(p), hence Dirichlet density zero (by hand, md section 3); proof of 28.9 unread"
    )


@theorem
def all_traces_equal_one_integer_outside_a_density_zero_set():
    """If a_p = F(xi^2) = alpha mod p at all degree-one primes outside a finite set, with alpha in k,
    then outside a density-zero set a_p is one fixed integer a0 (and alpha = a0).

    Uses Hasse (|a| <= 2 sqrt p) and a dyadic count; by hand in the md section 3.
    """
    return hasse_bound_for_the_legendre_curve() and sorry(
        "dyadic count: O(sqrt X) integers a, each nonzero P(a) has O(log X) prime divisors, "
        "[k:Q] ideals per p, so the sum of 1/N(p) over exceptions converges (md section 3, by hand)"
    )


@theorem
def no_two_residues_can_both_be_prescribed():
    """Note 179 section 1: S(xi), S'(xi) cannot be the reductions of two fixed elements of k at all
    degree-one primes outside a finite set, for xi in k with xi^2 not 0 or 1.

    Shown here: the reduction from (S, S') to the trace is exact. Rests on four named gaps:
    Hasse, Frobenius on torsion, Chebotarev, the dyadic count.
    """
    return (
        the_trace_is_F_of_lambda_at_listed_primes()
        and the_pair_S_and_S_prime_gives_back_F_at_every_xi()
        and F_is_recovered_from_value_and_derivative_without_dividing_by_xi()
        and all_traces_equal_one_integer_outside_a_density_zero_set()
        and frobenius_acts_on_torsion_with_trace_a_and_determinant_norm()
        and every_conjugacy_class_of_the_l_torsion_field_occurs_among_degree_one_primes_outside_a_null_set()
        and tr_M_squared_equal_two_and_tr_M_equal_two_force_det_one()
        and a_norm_cannot_be_one_mod_every_odd_prime()
    )


# ----------------------------------------------------------------------------
# Section 2: joins that are not machine-checked.
# ----------------------------------------------------------------------------


@theorem
def the_reduction_holds_at_every_degree_one_prime_not_only_infinitely_many():
    """Section 2 says the residues hold at every degree-one prime outside a finite set.
    Note 124 only argues for infinitely many primes (elementary root-existence argument)."""
    return sorry(
        "The residue computation of notes 124, 126, 127, 177 is a ring homomorphism statement over "
        "O_k[1/finite set]; it applies at any degree-one prime with p large for the fixed j. "
        "Not written out in note 124, and load-bearing for section 1 (md section 6)."
    )


@theorem
def the_isotropic_case_at_zero_needs_note_128_sections_4_and_5():
    """d0 != 0 with d0^2 = 0 gives a contradiction: some B_sigma != 0 (by hand, md section 5),
    then 128 sec 4 removes the elliptic parts and the X^4 term blows up on one branch."""
    return the_fourth_power_coefficient_of_Q_is_three_halves_h_B_squared() and sorry(
        "note 128 sections 4-5 for the arguments xi + 2B(1-X)/W (monodromy of the hypergeometric "
        "equation has no invariant line; read, argued in md section 5, not machine-checked)"
    )
