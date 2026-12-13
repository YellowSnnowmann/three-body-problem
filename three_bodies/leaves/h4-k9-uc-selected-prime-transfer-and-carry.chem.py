"""The census (corrected), the transfer chain, and the H772 carry to exact U_b
(leaf h4-k9-uc-selected-prime-transfer-and-carry; serves k9-uc, U_b).

The markdown beside this file is the proof. This program checks the exact
combinatorial and algebraic facts the proof uses, and names the read steps.

What it checks:
  * the corrected census of the note-129 recursion (row data
    (r,b,a,Lp,ke,kn,loss,x,d,e) with loss in {0,1}, 0 <= d <= r+b-1, ke+kn <= b+a,
    Lp >= -(ke+kn), Lp = ke mod 2, Delta <= 10): a fixed finite set, the same at
    every index n = j+1, of 659 rows (41 at the first-digit window Delta <= 6),
    with every coordinate bounded by a constant free of j and n -- the finiteness
    half of the census S1, matching h4-k9-uc-row-universe-complete;
  * the previous pass's 538-tuple object (with the total jet degree k as a free
    coordinate, loss up to 10, d up to 10) is a DIFFERENT set, so 538 was not the
    note-129 census (a correction);
  * the transfer algebra: the determinant rank transfer, the augmented
    inconsistency transfer, the Cramer denominator bound, the nested-affine-set
    stabilization, and the quantifier logic;
  * the Bell identity B0^m(G^p R^(-2p)) = p G^p R^(-2p) B0^m log(G/R^2) mod p^2,
    via the induction step and the m = 2 case; and the row-shift identity;
  * the H772 algebra on exact U_b: C G - A F = 2u(CJ+AD), AD+JC = -nl/2,
    G-F = 2uP1, F(u0) = -2P1 u0, the u-coefficient 4 nl Dbar of H_+, the resultant
    Res(G,F) = -4(AD+JC)^2, the boundary n^2 = 1/2, and the vanishing of the
    order-six determinant 8 i nl (n^2 - l^2);
  * the apsidal degeneracy of the note-129 reads: Y.V = R s w, so the exact apsis
    Y.V = 0 gives w = 0, outside note 129 sec 1's standing hypothesis
    sqrt(K) <= w <= sqrt(3K) under which the census and the term classification
    are derived.

Named sorry (the markdown lists the sources): the census n-freeness / assembly S1,
the term classification S2, and the a > 0 band. No float appears anywhere; every
number is an exact integer or rational.

What it does not check: the analytic monodromy, the p-adic expansion, and the
note-129 coverage. The program is exact finite arithmetic and polynomial algebra.
"""

from math import isqrt

from chemlean import *

# ---------------------------------------------------- 0. small integer helpers


def primes_below(n):
    return [k for k in range(2, n) if all(k % d for d in range(2, isqrt(k) + 1))]


def inv_mod(a, p):
    return pow(a % p, p - 2, p)


def rank_mod_p(rows, p):
    """Rank of an integer matrix over F_p."""
    M = [[x % p for x in row] for row in rows]
    nrow, ncol = len(M), len(M[0]) if M else 0
    r0 = 0
    for c in range(ncol):
        pivot = next((r for r in range(r0, nrow) if M[r][c] % p), None)
        if pivot is None:
            continue
        M[r0], M[pivot] = M[pivot], M[r0]
        inv = inv_mod(M[r0][c], p)
        M[r0] = [x * inv % p for x in M[r0]]
        for r in range(nrow):
            if r != r0 and M[r][c] % p:
                factor = M[r][c]
                M[r] = [(M[r][j] - factor * M[r0][j]) % p for j in range(ncol)]
        r0 += 1
        if r0 == nrow:
            break
    return r0


def delta_of(row):
    """Delta = 2 Lp + 2r + 3b + 5a + 3 loss + d + e + 3x for a row tuple
    (r,b,a,Lp,ke,kn,loss,x,d,e)."""
    r, b, a, Lp, _ke, _kn, loss, x, d, e = row
    return 2 * Lp + 2 * r + 3 * b + 5 * a + 3 * loss + d + e + 3 * x


# ------------------------------------- 1. the census, corrected (finiteness half)

# The caps are the proved caps of h4-k9-uc-row-universe-complete sec 3: from
# Lp >= -(ke+kn) >= -(b+a) and Delta <= 10 one gets b + 3a + 2r <= 10, hence
# r <= 5, a <= 3, b <= 10, and then e <= 10, 3x <= 10, d <= r+b-1, ke+kn <= b+a.
# The loops below are exactly these bounds, so the enumeration is exhaustive by
# construction and not truncated.
_WINDOW = 10


def universe():
    """The exact solution set of the corrected note-129 row system at Delta <= 10.
    Rows are (r,b,a,Lp,ke,kn,loss,x,d,e)."""
    out = set()
    for r in range(1, _WINDOW // 2 + 1):  # r <= 5
        for b in range(0, _WINDOW + 1):  # b <= 10
            for a in range(0, _WINDOW // 3 + 1):  # a <= 3
                for loss in (0, 1):
                    for x in range(0, _WINDOW // 3 + 1):  # 3x <= 10
                        for d in range(0, r + b):  # 0 <= d <= r+b-1
                            for e in range(0, _WINDOW + 1, 2):  # e even <= 10
                                if e > 0 and b == 0:
                                    continue  # a surcharge needs a remaining tide
                                jmax = b + a
                                for ke in range(0, jmax + 1):
                                    for kn in range(0, jmax - ke + 1):
                                        for Lp in range(-(ke + kn), _WINDOW + 1):
                                            if (Lp - ke) % 2:
                                                continue
                                            row = (r, b, a, Lp, ke, kn, loss, x, d, e)
                                            if delta_of(row) <= _WINDOW:
                                                out.add(row)
    return out


UNIVERSE = universe()
FIRST_DIGIT = {row for row in UNIVERSE if delta_of(row) <= 6}


def previous_object():
    """The previous pass's enumeration: tuples (r,b,a,Lp,k,loss,x,d,e) with the
    TOTAL jet degree k free, loss up to 10, d up to 10, and the parity rule
    k = 0 forces Lp even.  A different set from UNIVERSE."""
    W = _WINDOW
    out = set()
    for rr in range(1, W + 1):
        for bb in range(0, W + 1):
            for aa in range(0, W + 1):
                for Lp in range(-W - 2, W + 2):
                    for loss in range(0, W + 1):
                        for x in range(0, W // 3 + 2):
                            for dd in range(0, W + 1):
                                for e in range(0, W + 1, 2):
                                    if bb == 0 and e > 0:
                                        continue
                                    cost = (
                                        2 * Lp
                                        + 2 * rr
                                        + 3 * bb
                                        + 5 * aa
                                        + 3 * loss
                                        + dd
                                        + e
                                        + 3 * x
                                    )
                                    if cost > W:
                                        continue
                                    for k in range(max(0, -Lp), bb + aa + 1):
                                        if k == 0 and Lp % 2:
                                            continue
                                        out.add((rr, bb, aa, Lp, k, loss, x, dd, e))
    return out


PREVIOUS = previous_object()

# the corrected census counts
assert len(UNIVERSE) == 659
assert len(FIRST_DIGIT) == 41
# the by-Delta distribution matches h4-k9-uc-row-universe-complete sec 4
_BY_DELTA = [sum(1 for row in UNIVERSE if delta_of(row) == k) for k in range(11)]
assert _BY_DELTA == [0, 0, 1, 1, 4, 12, 23, 47, 97, 170, 304]
# the previous 538-tuple object is a different set, so 538 was not the census
assert len(PREVIOUS) == 538
assert len(PREVIOUS) != len(UNIVERSE)
# every coordinate is bounded by a constant free of j and n
assert all(1 <= row[0] <= 5 for row in UNIVERSE)  # r
assert all(0 <= row[1] <= 10 for row in UNIVERSE)  # b
assert all(0 <= row[2] <= 3 for row in UNIVERSE)  # a
assert all(row[6] in (0, 1) for row in UNIVERSE)  # loss
assert all(0 <= row[8] <= row[0] + row[1] - 1 for row in UNIVERSE)  # d <= r+b-1
assert all(row[4] + row[5] <= row[1] + row[2] for row in UNIVERSE)  # ke+kn <= b+a
assert all(row[3] >= -(row[4] + row[5]) for row in UNIVERSE)  # Lp >= -(ke+kn)
assert all((row[3] - row[4]) % 2 == 0 for row in UNIVERSE)  # Lp = ke mod 2
# the leading rows of note 129 sec 4 are present (Delta = 5, 6)
assert (1, 0, 0, 0, 0, 0, 1, 0, 0, 0) in FIRST_DIGIT  # r=1, L=p, loss=1, order N-1
assert (1, 0, 0, 2, 0, 0, 0, 0, 0, 0) in FIRST_DIGIT  # r=1, L=p+2, order N
assert (3, 0, 0, 0, 0, 0, 0, 0, 0, 0) in FIRST_DIGIT  # r=3, L=p, order N
# the budget identity: note 129 sec 2's (2) is the j-free shape inequality


@theorem
def the_budget_is_the_j_free_shape_inequality():
    """Note 129 sec 2's inequality (2), 2r + b + 3a + 2(L-p+b+a) + 3loss + d <= 6,
    equals the shape inequality 2Lp + 2r + 3b + 5a + 3loss + d <= 6 with Lp = L-p.
    So the leading budget carries no j.  The second-digit rows sit one order higher,
    in the fixed window Delta <= 10."""
    r, b, a, Lp, loss, d = (unknown(s) for s in ("r", "b", "a", "Lp", "loss", "d"))
    note129_form = 2 * r + b + 3 * a + 2 * (Lp + b + a) + 3 * loss + d
    delta_form = 2 * Lp + 2 * r + 3 * b + 5 * a + 3 * loss + d
    return show(note129_form == delta_form)


@theorem
def the_shape_vocabulary_is_finite_and_independent_of_n():
    """S1, finiteness half: the corrected row system (loss in {0,1},
    0 <= d <= r+b-1, ke+kn <= b+a, Lp >= -(ke+kn), Lp = ke mod 2, Delta <= 10)
    has a fixed finite solution set -- 659 rows, 41 at Delta <= 6 -- with every
    coordinate bounded by a constant free of j and n.  So the number of
    second-digit slots cannot grow with n.  The scalar attached to a surviving
    shape is separately n-free (named step S1, j-freeness half)."""
    return (
        the_budget_is_the_j_free_shape_inequality()
        and show(len(UNIVERSE) == 659)
        and show(len(FIRST_DIGIT) == 41)
        and show(max(row[1] for row in UNIVERSE) <= 10)
        and show(len(universe()) == 659)  # deterministic rebuild
    )


# -------------------------------- 2. the Bell identity and the row shift over n


@theorem
def bell_step_m_two_is_p_log_derivative_mod_p_squared():
    """B0^2 g = p(p-1) G^(p-2) G1^2 + p G^(p-1) G2 with g = G^p; p G^p (log G)'' =
    p G^(p-2)(G G2 - G1^2).  The difference over G^(p-2) is p^2 G1^2, so the two
    agree mod p^2: the m = 2 case of B0^m(G^p) = p G^p B0^m(log G)."""
    p, G, G1, G2 = (unknown(s) for s in ("p", "G", "G1", "G2"))
    exact_form = p * (p - 1) * G1**2 + p * G * G2
    log_form = p * (G * G2 - G1**2)
    return show(exact_form - log_form == p**2 * G1**2)


@theorem
def bell_induction_step_keeps_the_form():
    """If B0^m g = p g a + p^2 b with a = B0^m log g and B0 g = p g ell1, then
    B0^(m+1) g = p g (B0 a) + p^2 (g ell1 a + B0 b).  So B0^m g = p g B0^m(log g)
    mod p^2 propagates for every m >= 1: the j-free recursion, uniform in n."""
    p, g, a, ell1, B0a, B0b = (unknown(s) for s in ("p", "g", "a", "ell1", "B0a", "B0b"))
    lhs = p * (p * g * ell1) * a + p * g * B0a + p * p * B0b
    rhs = p * g * B0a + p * p * (g * ell1 * a + B0b)
    return show(lhs == rhs)


@theorem
def bell_identity_for_every_m():
    """B0^m(G^p R^(-2p)) = p G^p R^(-2p) B0^m(log(G/R^2)) mod p^2 for every m >= 1.
    It makes the p-part of the n-th leading row the n-th Taylor coefficient of
    (ell - ell(0)) H, one fixed function of T."""
    return (
        bell_step_m_two_is_p_log_derivative_mod_p_squared() and bell_induction_step_keeps_the_form()
    )


@theorem
def the_row_shift_is_shape_determined():
    """A row with J0 f B brackets at index n = j+1 has J0 = n-1+x+loss-b, so
    x+loss-b = J0-n+1 is a fixed integer attached to the shape.  With B0 = d/dT the
    row's generating function over n is B0^(n-1) of the fixed function
    B0^(x+loss-b)(base).  So a shape's column is the n-th Taylor coefficient of a
    fixed function: the structural reason the columns are n-free (given S1)."""
    n, j, J0, x, loss, b = (unknown(s) for s in ("n", "j", "J0", "x", "loss", "b"))
    with given(
        j + 1 == n,
        J0 + b == j + loss,
        x == J0 + b - j - loss,
        example=[n == 6, j == 5, J0 == 5, x == 0, loss == 1, b == 1],
    ):
        return show(x + loss - b == J0 - n + 1)


# ------------------------------------------- 3. the transfer: rank, lift, chain


@theorem
def determinant_rank_transfer_window():
    """A fixed nonzero r x r minor keeps the rank off the prime divisors of that
    minor.  M = [[2,1,0],[1,3,1],[0,1,2]] has determinant 8; rank 3 mod every prime
    p < 200, p != 2, and rank < 3 at p = 2."""
    M = [[2, 1, 0], [1, 3, 1], [0, 1, 2]]
    ps = primes_below(200)
    det = (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    )
    return (
        show(rank_mod_p(M, 2) < 3)
        and show(all(rank_mod_p(M, p) == 3 for p in ps if p != 2))
        and show(det == 8)
    )


@theorem
def augmented_inconsistency_transfers_off_the_bad_prime():
    """M = [[1,0],[0,3],[1,3]], b = (1,3,1): inconsistent over Q (augmented minor
    9 != 0).  It stays inconsistent at every prime p < 200, p != 3; at p = 3 the
    rank drops and it becomes consistent.  One prime outside the finite bad set
    transfers consistency both ways -- run in reverse, the transfer the lift uses
    for an inconsistency."""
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
def cramer_denominators_divide_the_pivot_minor():
    """If M s = b has a K-solution and an r x r minor delta is a unit, the solution
    of the chosen square subsystem is adj(M) b / delta, so its denominators divide
    delta.  Smallest case: [[2,1],[1,3]] s = (1,1) has delta = 5 and solution
    (2/5, 1/5), so it reduces at every prime p != 5."""
    M = [[2, 1], [1, 3]]
    b = (1, 1)
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    s1_num = b[0] * M[1][1] - M[0][1] * b[1]
    s2_num = M[0][0] * b[1] - b[0] * M[1][0]
    return show(det == 5 and s1_num == 2 and s2_num == 1 and 1 * s1_num + 3 * s2_num == det)


@theorem
def nested_affine_solution_sets_stabilize():
    """A nested sequence of nonempty affine subspaces of a finite-dimensional space
    has nonincreasing dimension, so the dimension is eventually constant; nested
    affine subspaces of equal dimension are equal.  Example in K^2: S_1 = {x = 0}
    (dim 1) >= S_2 = {x = 0, y = 0} (dim 0) = S_3."""
    dims = [1, 0, 0]
    return show(dims[0] >= dims[1] >= dims[2] and dims[1] == dims[2])


@theorem
def one_good_prime_suffices():
    """Propositional form of the quantifier.  S(p): p is selected; G(p): p outside
    B(A); X: the conclusion.  From S(p) and G(p) for one p, and from (S and G) -> X
    for every p, conclude X.  No infinitude of primes is used for the first digit;
    infinitude is used only to know a selected p outside the finite B(A) exists."""
    ok = True
    for s in (False, True):
        for g in (False, True):
            for x in (False, True):
                usable = s and g
                rule = (not usable) or x
                ok = ok and (not (usable and rule) or x)
    return show(ok)


@theorem
def the_transfer_gives_one_characteristic_zero_solution():
    """The transfer chain, given the census S1.  With the second-digit system
    A u = b, A an infinite matrix with finitely many (n-free) columns: (i) rank_K A
    = r is attained by a finite nonzero minor, so rank over F_p is r off the finite
    set B(A) (determinant_rank_transfer_window); (ii) if the reduced system is
    consistent mod p outside B(A), every augmented (r+1)-minor vanishes mod p for
    infinitely many p, hence vanishes in K, so rank_K[A|b] = r and A u = b is
    consistent over K (augmented + Cramer models); (iii) the solution sets S_n are
    nested affine subspaces of the fixed finite space K^M (the census gives M finite
    and n-free), so they stabilise and one solution serves every n.  This is
    K5'/D4 given S1 and S2."""
    return (
        determinant_rank_transfer_window()
        and augmented_inconsistency_transfers_off_the_bad_prime()
        and cramer_denominators_divide_the_pivot_minor()
        and nested_affine_solution_sets_stabilize()
        and one_good_prime_suffices()
        and the_shape_vocabulary_is_finite_and_independent_of_n()
        and the_row_shift_is_shape_determined()
    )


# ------------------------------------------------ 4. the H772 carry on exact U_b


@theorem
def h772_identity_cg_minus_af():
    """H772 Step 1, general form: C G - A F = 2u(CJ + AD), with
    G = A(1-u^2) + 2Ju and F = C(1-u^2) - 2Du.  A polynomial identity over any
    commutative ring, so it holds in characteristic 0 and in every residue field."""
    A, C, J, D, u = (unknown(s) for s in ("A", "C", "J", "D", "u"))
    G = A * (1 - u**2) + 2 * J * u
    F = C * (1 - u**2) - 2 * D * u
    return show(2 * u * (C * J + A * D) == C * G - A * F)


@theorem
def h772_resultant_is_minus_four_ad_plus_jc_squared():
    """The resultant of the quadratics G = -A u^2 + 2J u + A and F = -C u^2 - 2D u + C
    is -4 (A D + J C)^2, by the Sylvester formula for two quadratics
    Res = (a2 b0 - a0 b2)^2 - (a2 b1 - a1 b2)(a1 b0 - a0 b1).  Since
    a2 b0 - a0 b2 = (-A)(C) - (A)(-C) = 0, both products equal 2(AD+JC), and
    Res = -4(AD+JC)^2.  Hence G and F have a common zero exactly when AD+JC = 0:
    on exact U_b this is -nl/2 != 0, so the two zero sets are disjoint."""
    A, C, J, D = (unknown(s) for s in ("A", "C", "J", "D"))
    a2, a1, a0 = -A, 2 * J, A
    b2, b1, b0 = -C, -2 * D, C
    res = (a2 * b0 - a0 * b2) ** 2 - (a2 * b1 - a1 * b2) * (a1 * b0 - a0 * b1)
    return show(res == -4 * (A * D + J * C) ** 2)


@theorem
def h772_cross_term_is_minus_nl_over_two():
    """A = (N1-iN2)/2, C = (N1+iN2)/2, J = (P1-iP2)/2, D = (P1+iP2)/2.  Then
    4(AD+JC) has real part 2(N1P1+N2P2) and imaginary part 0, so at the apsis
    N.P = 0, AD + JC = (N1P1+N2P2)/2 = -nl/2.  The exact scalar whose nonvanishing
    separates the zero sets of G and F."""
    N1, N2, P1, P2, nl = (unknown(s) for s in ("N1", "N2", "P1", "P2", "nl"))
    with given(
        N1 * P1 + N2 * P2 + nl == 0,
        example=[N1 == 1, N2 == 0, P1 == 0, P2 == 0, nl == 0],
    ):
        real_part = (N1 * P1 + N2 * P2 + P1 * N1 + P2 * N2) / 4
        imag_part = (N1 * P2 - N2 * P1 + P1 * N2 - P2 * N1) / 4
        return show(real_part == -nl / 2) and show(imag_part == 0)


@theorem
def ub_g_minus_f_is_two_u_p1():
    """On exact U_b (N2 = 0, so A = C = N1/2): G - F = 2u(J+D) = 2uP1.  A common
    zero of G and F would need u = 0, but G(0) = A != 0.  No use of n^2 < 1/2."""
    A, C, J, D, P1, u = (unknown(s) for s in ("A", "C", "J", "D", "P1", "u"))
    G = A * (1 - u**2) + 2 * J * u
    F = C * (1 - u**2) - 2 * D * u
    with given(
        A == C,
        J + D == P1,
        example=[A == 1, C == 1, J == 2, D == 3, P1 == 5, u == 0],
    ):
        return show(2 * u * P1 == G - F)


@theorem
def ub_f_at_a_root_of_g_is_minus_two_p1_u0():
    """At a zero u0 of G, F(u0) = -2P1 u0.  So log F is analytic at u0, and
    P1 != 0 gives F(u0) = -2P1 u0 != 0 (u0 != 0 because G(0) = A != 0).  The
    boundary n^2 = 1/2 is not exceptional, because P2 does not appear."""
    A, C, J, D, P1, u0 = (unknown(s) for s in ("A", "C", "J", "D", "P1", "u0"))
    G0 = A * (1 - u0**2) + 2 * J * u0
    F0 = C * (1 - u0**2) - 2 * D * u0
    with given(
        G0 == 0,
        A == C,
        J + D == P1,
        example=[u0 == 1, A == 1, C == 1, J == 0, D == 0, P1 == 0],
    ):
        return show(-2 * P1 * u0 == F0)


@theorem
def ub_h_plus_u_coefficient_is_four_nl_dbar():
    """N_+ = C_+ R^2 + Dbar Y3^2 has odd part 4 nl Dbar (u - u^3), so its
    u-coefficient is 4 nl Dbar, independent of the unknown first digit C_+."""
    Cp, Dbar, n, lpar, u = (unknown(s) for s in ("Cp", "Dbar", "n", "l", "u"))
    R = 1 + u**2
    Y3 = n * (1 - u**2) + 2 * lpar * u
    Np = Cp * R**2 + Dbar * Y3**2
    Y3m = n * (1 - (-u) ** 2) + 2 * lpar * (-u)
    Nm = Cp * (1 + (-u) ** 2) ** 2 + Dbar * Y3m**2
    return show((Np - Nm) / 2 == 4 * n * lpar * Dbar * (u - u**3))


@theorem
def boundary_units_are_nonzero():
    """At the boundary n^2 = 1/2: N1^2 = 1/2 != 0, nl = +-n^2 = +-1/2 != 0,
    Dbar != 0, and the separating value Dbar nl/4 = +-Dbar/8 != 0.  Every input the
    carry uses is a unit at n^2 = 1/2, so the boundary is covered by the carry; the
    earlier draft's strict range 0 < n^2 < 1/2 came from the withdrawn reading of
    the minus branch as F(-u)."""
    N1sq, nl, Dbar = (unknown(s) for s in ("N1sq", "nl", "Dbar"))
    with given(
        N1sq == 1 / 2,
        nl * nl == 1 / 4,
        Dbar != 0,
        example=[N1sq == 1 / 2, nl == 1 / 2, Dbar == 1],
    ):
        return show(N1sq != 0 and nl != 0 and Dbar * nl / 4 != 0)


@theorem
def ub_order_six_determinant_vanishes():
    """On exact U_b, l^2 = n^2, so the order-six tie determinant 8 i nl (n^2-l^2)
    vanishes (note 187 sec 4).  Hence the rank-5 H772 certificate gives no
    contradiction at order six on U_b; the carry uses only the disjoint-zero part."""
    n, lpar = unknown("n"), unknown("l")
    with given(lpar**2 == n**2, example=[n == 3 / 5, lpar == 3 / 5]):
        return show(n**2 - lpar**2 == 0)


# --------------------------------- 5. the apsidal degeneracy of the note-129 reads


@theorem
def the_exact_apsis_forces_zero_outer_radial_velocity():
    """Y = R e and V = s z with s = R^(-1/2) (note 129 sec 1), so Y.V = R s (e.z).
    The exact apsis Y.V = 0 therefore gives w = e.z = 0, since R > 0 and s > 0.  Note
    129 sec 1's standing hypothesis is sqrt(K) <= w <= sqrt(3K); with w = 0 the
    census and the term classification (read from note 129 secs 2-4, 7) are invoked
    outside the source's hypotheses.  This is the content of J4ap."""
    R, s, w = (unknown(x) for x in ("R", "s", "w"))
    with given(
        R > 0,
        s > 0,
        R * s * w == 0,
        example=[R == 1, s == 1, w == 0],
    ):
        return show(w == 0)


@theorem
def the_note_129_hypothesis_fails_on_the_apsis():
    """The note-129 hypothesis sqrt(K) <= w with K = 1+c > 1 and c > 0 is
    incompatible with the apsidal value w = 0: no w is both >= sqrt(K) > 0 and 0."""
    K, w = unknown("K"), unknown("w")
    with given(K > 1, example=[K == 2, w == 0]):
        return show(not (w == 0 and w * w >= K))


# ----------------------------------------------------------- 6. the named reads


@theorem
def second_digit_census_and_assembly():
    """S1.  The second-digit system is A u = b over K with finitely many n-free
    columns and one n-free unknown per column, the n-th row the n-th Taylor
    coefficient of sum_s u_s phi_s - P.  The finiteness of the column vocabulary is a
    theorem (the corrected census above); the n-freeness of the scalars and the
    assembly are the read (note 129 sec 4 for the r=3 coefficient, J8, J9).  This
    also carries the arc-supplies face (an exact vanishing has its second digit
    solve the mod-p linearization), so arc-supplies is not a separate step.  By
    section 4.2 of the markdown the note-129 source of this read is unlicensed at
    w = 0."""
    return sorry(
        "S1 (census + assembly = K5 = J4ap): the second-digit system is A u = b over "
        "K with finitely many n-free columns and n-free unknowns, the n-equations the "
        "Taylor coefficients of one fixed function; the scalar of each surviving shape "
        "is n-free (note 129 sec 4, J8, J9; read).  Finiteness is proved above; the "
        "n-freeness is the read."
    )


@theorem
def term_classification_monodromy():
    """S2 (K4 module).  Every term of the second-digit generating identity other than
    the plus leading logarithm is rational in u, a single time-convolution with
    constant residue, or an arc variation; so its monodromy at a zero u0 of G is
    zero or a constant.  The plus logarithm's monodromy is the nonzero function
    direction H_+.  Read from note 129 secs 4, 7 and h4-k9-uc-ub-monodromy-nonzero
    Lemma 9, not re-derived; its note-129 source assumes w != 0."""
    return sorry(
        "S2 (K4 module): all terms except the plus logarithm have zero or constant "
        "monodromy at u0 (note 129 secs 4, 7; h4-k9-uc-ub-monodromy-nonzero Lemma 9; "
        "read)."
    )


@theorem
def a_positive_band_is_open():
    """a > 0 rows.  The a > 0 rows of note 129 sec 7 carry R/G_sigma, 1/G_sigma,
    R^2/G_sigma^2; a time convolution of 1/G_sigma against R du has a simple pole at
    u0 and integrates to log(u-u0) with an unknown-coefficient residue, so the fixed
    logarithm L_+ is no longer the unique log and the order-nine isolation does not
    apply.  The census above is at a = 0 (the s^5 band, where note 129 sec 3 forces
    a = 0); whether the H7 arc can lie in the s^3 band of note 129 sec 7 is not
    settled."""
    return sorry(
        "a > 0 (s^3 band): the 1/G_sigma rows branch at u0 with unknown-coefficient "
        "logarithms, so the fixed logarithm is not isolated; whether they cancel it "
        "is open (note 129 sec 7, read)."
    )


# Prints:
#
#     corrected census (window 10): 659 rows, 41 at the first-digit window
#     previous 538-tuple object is a different set
#     transfer chain, H772 carry, and the apsidal degeneracy checked
#
@main
def report():
    print(f"corrected census (window 10): {len(UNIVERSE)} rows, {len(FIRST_DIGIT)} first-digit")
    print(f"previous object: {len(PREVIOUS)} tuples (a different set: {PREVIOUS != UNIVERSE})")
    print("transfer chain, H772 carry, and the apsidal degeneracy checked")
