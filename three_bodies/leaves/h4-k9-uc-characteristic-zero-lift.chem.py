"""The characteristic-zero lift of the second p-adic digit (leaf h4-k9-uc-characteristic-zero-lift).

Serves k9-uc (U_b).  Exact rational and integer arithmetic only; no float literal, no float run.

What the program checks, and what it does not.

The leaf reduces the r3 leaf's K5 ("lift the second p-adic digit to characteristic zero") to
three finite-dimensional linear-algebra facts plus one census.  This program checks the algebra
of the reduction and displays the p-dependence that makes the literal coefficient phrase of K5
unsafe.  It does not check any analysis, any orbit, any residue or any normal form.

Joins made by reading or by hand (no program here checks them; the markdown names every one):
  R1  Note 129 sec 2 (read): the recursion chi = delta^-1[(1-M)H1 + {Z0,chi}], the budget (2),
      and the bound 2r+b+3a+2(L-p+b+a)+3loss+d <= 6 for the surviving row types.  The inequality
      has no j and no p in it.
  R2  Note 129 sec 4 (read): the leading rows at order N(j+1) are the r=1,L=p+2 and r=3,L=p
      rows; each f B division is by sigma i p at the circle; the r=3 coefficient is integral
      and independent of j; p^j J is integral through N.
  R3  Note 129 sec 5 (read): for a fixed finite list of equations, solvability at infinitely
      many primes gives a common characteristic-zero solution (the first-digit compactness).
  R4  Note 187 sec 2 (read): the chart Y(u) = (1-u^2)N + 2uP, R = 1+u^2, aT = u+u^3/3,
      G = A(1-u^2)+2Ju, F = C(1-u^2)-2Du, A=N.g+, C=N.g-, J=P.g+, D=P.g-.
  R5  K4 of r3 sec 6.3 (read, arc variation only outlined): at a=0 every valuation -j term
      other than the leading p-parts is rational in u with poles only at R=0, so its time
      convolution branches only at u=+-i and not at a zero u0 of G.  Shared, not owned here.
  H1  By hand: a rational function of u is single-valued, so its monodromy is zero at u0.
  H2  By hand: the monodromy of log G about a simple zero u0 of G is 2 pi i, and A H_+(u0) is
      a nonzero germ because A != 0 and ell(H_+) = Dbar n l / 4 != 0.
"""

from chemlean import *

# ---- 0. the second-digit expansion of the leading row -------------------------------------
#
# G^p R^(-2p) = A^p (1 + p*logsym + O(p^2)) at the launch, A = G_sigma(0),
# H_sigma = H0 + p*H1 + O(p^2), A^p = A + p*A*q + O(p^2).
# Then G^p R^(-2p) H_sigma = A H0 + p [ A(logsym H0 + H1) + A q H0 ] + O(p^2).
# The coefficient of logsym is A H0.  We write N0 = H0 R^5, N1 = H1 R^5 and check that the
# logsym coefficient is A N0 / R^5 and that the free second-digit data (H1, q) touch only the
# no-log part.

uu, A, q, logsym = (unknown(name) for name in ("uu", "A", "q", "logsym"))
C, D, C1, D1 = (unknown(name) for name in ("C", "D", "C1", "D1"))
n, l = unknown("n"), unknown("l")


def R2():
    return 1 + 2 * uu**2 + uu**4


def Y3():
    return n * (1 - uu**2) + 2 * l * uu


def N0():
    return C * R2() + D * Y3() ** 2


def N1():
    return C1 * R2() + D1 * Y3() ** 2


@theorem
def the_second_digit_log_coefficient_does_not_see_the_free_scalars():
    """The coefficient of logsym in the second-digit numerator A(logsym*N0 + N1 + q*N0) is
    A*N0.  The free second-digit data N1 and the Frobenius second digit q*N0 are no-log.
    Checked as the identity  A(logsym*N0 + N1 + q*N0) - logsym*A*N0 = A(N1 + q*N0)."""
    return show(A * (logsym * N0() + N1() + q * N0()) - logsym * (A * N0()) == A * (N1() + q * N0()))


@theorem
def the_log_numerator_u_coefficient_is_four_a_d_n_l():
    """A*N0 = A(C R^2 + D Y3^2).  Expanding, its u-coefficient is 4 A D n l, independent of
    the free first-digit scalar C.  The remainder is u^2 times an explicit polynomial."""
    rest = (D * (4 * l**2 - 2 * n**2) + 2 * C) - 4 * D * n * l * uu + (D * n**2 + C) * uu**2
    constant = D * n**2 + C
    return show(A * N0() - A * constant - 4 * A * D * n * l * uu == uu**2 * (A * rest))


@theorem
def the_log_has_a_nonzero_order_five_pole_at_u_equals_i():
    """Concrete U_b point n = l = 3/5, Dbar = -1/18 (alpha != gamma).  With i = turn(1/4),
    Y3(i) = 2(n+li), N0(i) = D Y3(i)^2 = 8 D n l i (the C R^2 term vanishes at u=i), and
    ell = N0(i)/(2i)^5 = D n l / 4 = -1/200 != 0.  The log coefficient A N0 has, for A != 0,
    a nonzero order-five pole at u = i, so the monodromy functional ell does not vanish."""
    i = turn(1 / 4)
    nn, ll, DD = 3 / 5, 3 / 5, -(1 / 18)
    Y3i = nn * (1 - i**2) + 2 * ll * i
    N0i = DD * Y3i**2
    ell = N0i / (2 * i) ** 5
    return (
        show(ell == DD * nn * ll / 4)
        and show(ell == -(1 / 200))
        and show(DD * nn * ll / 4 != 0)
    )


# ---- 1. the literal K5 phrase is false: A^p is not a reduction of A -----------------------


@theorem
def the_fermat_second_digit_is_not_a_fixed_function_of_the_base():
    """r3's K5 says 'all coefficients are reductions of fixed elements of K'.  That is unsafe
    for the A^p factor: the second digit (A^p - A)/p mod p is 1 at A=2,p=5; 3 at A=3,p=5;
    4 at A=2,p=7; and 0 at the Wieferich primes 1093 and 3511 (base 2).  So it is a genuinely
    p-dependent scalar, not a fixed rational constant; whether some element of K reproduces it
    at every good prime is not shown either way.  The leaf does not rely on the phrase: it
    relaxes the scalar to a free unknown and shows the monodromy is unaffected."""
    def second_digit(base, prime):
        return (pow(base, prime) - base) // prime % prime

    return (
        show(second_digit(2, 5) == 1)
        and show(second_digit(3, 5) == 3)
        and show(second_digit(2, 7) == 4)
        and show(second_digit(2, 1093) == 0)
        and show(second_digit(2, 3511) == 0)
        and show(not (second_digit(2, 5) == second_digit(2, 7)))
    )


# ---- 2. rank stabilization off a finite set of primes -------------------------------------


def rank_mod(matrix, prime):
    """Exact rank of an integer matrix reduced mod prime, by Gaussian elimination."""
    rows = [[x % prime for x in row] for row in matrix]
    m, ncols = len(rows), len(rows[0])
    rank, pivot_row = 0, 0
    for col in range(ncols):
        pivot = None
        for i in range(pivot_row, m):
            if rows[i][col] % prime:
                pivot = i
                break
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        inv = pow(rows[pivot_row][col], prime - 2, prime)
        rows[pivot_row] = [(x * inv) % prime for x in rows[pivot_row]]
        for i in range(m):
            if i != pivot_row and rows[i][col] % prime:
                factor = rows[i][col]
                rows[i] = [(rows[i][j] - factor * rows[pivot_row][j]) % prime for j in range(ncols)]
        pivot_row += 1
        rank += 1
    return rank


@theorem
def a_finite_minor_fixes_the_rank_off_its_prime_divisors():
    """[[2,1],[4,3]] has determinant 2.  Over Q its rank is 2; mod 2 it is 1; mod 3 and mod 5
    it is 2.  So the rank drops only at the primes dividing the nonzero 2x2 minor, a finite
    set.  This is the model for Lemma B of the markdown."""
    matrix = [[2, 1], [4, 3]]
    determinant = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    return (
        show(determinant == 2)
        and show(rank_mod(matrix, 2) == 1)
        and show(rank_mod(matrix, 3) == 2)
        and show(rank_mod(matrix, 5) == 2)
    )


@theorem
def an_infinite_matrix_rank_is_attained_finitely_and_transfers():
    """Rows (1,0), (0,2), (0,4), (0,6), ... : the two-column matrix has rank 2 over Q,
    attained by the first two rows (minor determinant 2).  Adding any number of further rows
    (0, 2 m) does not raise the rank over Q, and mod p for p not dividing 2 the rank stays 2.
    So an infinite system whose rank is finite is decided by one finite submatrix."""
    base = [[1, 0], [0, 2]]
    augmented = base + [[0, 2 * m] for m in range(1, 40)]
    return (
        show(rank_mod(base, 3) == 2)
        and show(rank_mod(augmented, 3) == 2)
        and show(rank_mod(augmented, 5) == 2)
        and show(rank_mod(augmented, 2) == 1)
    )


# ---- 3. nested affine solution sets stabilize in finite dimension -------------------------


def affine_solutions(eqs):
    """Exact solution set of one-unknown equations a*x = b, as a Python set of fractions."""
    solutions = None
    for a, b in eqs:
        if a == 0:
            continue
        this = {b / a}
        solutions = this if solutions is None else solutions & this
    return solutions


@theorem
def nested_affine_solution_sets_stabilize_or_empty_at_a_finite_stage():
    """For one unknown the solution sets of x=1; 2x=2; 2x=2 repeat x=1, and adding x=2 makes
    the set empty at the third equation.  In finite dimension the chain S_1 >= S_2 >= ... either
    is nonempty for every stage (and then the intersection is nonempty) or becomes empty at a
    finite stage.  This is Lemma A of the markdown.  Checked here on the concrete chain."""
    s1 = affine_solutions([(1, 1)])
    s2 = affine_solutions([(1, 1), (2, 2)])
    s3 = affine_solutions([(1, 1), (2, 2), (2, 4)])
    return (
        show(s1 == {1})
        and show(s2 == {1})
        and show(s3 == set())
        and show(len(s1) == 1)
    )


# ---- 4. the surviving row-type census is j-free and finite --------------------------------


def a_zero_census():
    """All integer (r,b,Lp,loss,d) with the surviving-row inequality (2) at a=0:
    2r + b + 2(Lp+b) + 3*loss + d <= 6, Lp = L-p, Lp+b >= 0, r >= 1, loss in {0,1}, d >= 0.
    The inequality has no j and no p, so the census does not depend on the index j."""
    types = set()
    for r in range(1, 12):
        for b in range(0, 16):
            for loss in (0, 1):
                for d in range(0, 16):
                    for lp in range(-12, 13):
                        if lp + b < 0:
                            continue
                        if 2 * r + b + 2 * (lp + b) + 3 * loss + d <= 6:
                            types.add((r, b, lp, loss, d))
    return types


@theorem
def the_surviving_row_types_form_a_fixed_finite_set():
    """The census of the inequality (2) has 33 tuples and |L-p| <= 4.  The ranges used in the
    enumeration are wider than the inequality allows (it forces r <= 3, b <= 6, |L-p| <= 4), so
    the count is exact.  No tuple carries an index j.  So the shape vocabulary of the second
    digit is a fixed finite set, independent of j and of p, on the reading R1."""
    types = a_zero_census()
    return (
        show(len(types) == 33)
        and show(max(abs(t[2]) for t in types) == 4)
        and show(max(t[0] for t in types) == 3)
        and show(max(t[1] for t in types) == 4)
    )


# ---- 5. the Bell recursion behind the fixed part ------------------------------------------


@theorem
def the_bell_recursion_step_keeps_the_one_digit_form():
    """If B0^m g = p g a + p^2 b and B0 g = p g ell1, then B0^(m+1) g = p g (B0 a) + p^2
    (g ell1 a + B0 b).  So the p-part (the second digit of G^p R^(-2p)) stays p times an
    explicit correction, and the correction's recursion is j-free: the same recursion serves
    every n.  Checked as the identity below."""
    p, g, a, b, ell1, B0a, B0b = (
        unknown(name) for name in ("p", "g", "a", "b", "ell1", "B0a", "B0b")
    )
    lhs = p * (p * g * ell1) * a + p * g * B0a + p * p * B0b
    rhs = p * g * B0a + p * p * (g * ell1 * a + B0b)
    return show(lhs == rhs)


@theorem
def the_bell_step_at_m_two_is_p_times_the_log_derivative():
    """B0^2 G^p = p(p-1)G^(p-2)G1^2 + p G^(p-1)G2 differs from p G^p (log G)'' by
    p^2 G^(p-2) G1^2.  So the p-part is exactly p times the log derivative at m=2."""
    p, G, G1, G2 = (unknown(name) for name in ("p", "G", "G1", "G2"))
    exact_form = p * (p - 1) * G1**2 + p * G * G2
    log_form = p * (G * G2 - G1**2)
    return show(exact_form - log_form == p**2 * G1**2)


# Prints:
#
#     second digit: 33 surviving a=0 row types, |L-p| <= 4
#     Fermat second digits: base 2 at p=5 -> 1, at p=1093 -> 0
#     rank of the 2x2 model: mod 2 -> 1, mod 3 -> 2, mod 5 -> 2
#     log pole at u=i: ell = -1/200, nonzero
#
@main
def report():
    types = a_zero_census()
    fermat = (lambda base, prime: (pow(base, prime) - base) // prime % prime)
    print(f"second digit: {len(types)} surviving a=0 row types, |L-p| <= {max(abs(t[2]) for t in types)}")
    print(f"Fermat second digits: base 2 at p=5 -> {fermat(2, 5)}, at p=1093 -> {fermat(2, 1093)}")
    print(f"rank of the 2x2 model: mod 2 -> {rank_mod([[2, 1], [4, 3]], 2)}, "
          f"mod 3 -> {rank_mod([[2, 1], [4, 3]], 3)}, mod 5 -> {rank_mod([[2, 1], [4, 3]], 5)}")
    i = turn(1 / 4)
    nn, ll, DD = 3 / 5, 3 / 5, -(1 / 18)
    ell = DD * (nn * (1 - i**2) + 2 * ll * i) ** 2 / (2 * i) ** 5
    print(f"log pole at u=i: ell = {ell}, nonzero")