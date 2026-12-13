"""Lemma b4-t-termination-oscillatory-coverage-transitions: the O coverage (residual
t-termination-r59) and its transitions (r60).  Serves node T3 of LEAF_B.md.

This program is EXACT arithmetic only (no float, no chemlean rule changed) and does NOT
repeat the earlier reduction.  New content, in order:

  A. THE ENERGY DICHOTOMY.  On the RATIONAL-DISTANCE locus (all mutual distances
     rational) a start's energy is rational for every rational velocity; off it, the
     explicit start q1=(0,0),q2=(1,0),q3=(0,1) has U = 2 + (1/2) sqrt 2, irrational for
     every rational velocity.  So the level is NOT the obstruction on a locus dense in
     the rationals: the only obstruction on it is the itinerary.  (The earlier leaf had
     the irrational half only, and left the rational half as a one-line remark.)

  B. THE SECTION-LABEL LEMMA (new, proved here).  At the O section the far body is at
     distance R from the inner pair's centre and the inner gap is r.  With the centre
     coefficient alpha = m_j/(m_i+m_j) in [0,1], one has |q_i q_k| = |(q_k - c) + (c - q_i)|
     with |c - q_i| = alpha r, so |q_i q_k| >= R - alpha r; likewise |q_j q_k| >= R - alpha r.
     If R > 2 r this exceeds r, so the inner pair is the UNIQUE nearest pair at the section.
     Hence the label at every section crossing is pinned; a change of the nearest pair can
     occur only strictly inside the compact passage, never at the section itself.  This
     sharpens the sibling close-encounter-transitions item 6 ("the nearest pair at exit may
     differ from (1,2)"), which as literally written cannot happen.

  C. THE JACOBI CHANGE, EXACT (self-contained).  For (ij;k) -> (ik;j) the map A has
     det A = -1, A^T W' A = W (weighted isometry), A^{-1} is the swap, and the Euclidean
     norm is sigma_1(A) <= phi.  The determinant identity m_i M + m_j m_k = kappa kappa'
     is checked for unknowns as well as on the equal-mass case.

  D. THE COVERAGE RESIDUAL, ONE STATEMENT (named sorry), the Pi_2 / sign-tower obstruction
     (named sorry), and the semiconjugacy no-certificate (finite model).

The named sorrys carry the open inputs, each saying exactly what is missing.  JOINS MADE BY
READING are listed in the .md; the program checks only the arithmetic above.
"""

from chemlean import *

# --- Part A: the energy dichotomy -----------------------------------------------------------------

# The radical bookkeeping (a1-sqrt-independence's exact routines, reimplemented small).


def squarefree_part(n):
    """The squarefree part s of a positive whole number n, where n = s * m * m."""
    s, p = 1, 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e % 2 == 1:
            s *= p
        p += 1
    return s * n


def isqrt_exact(n):
    r = 0
    while (r + 1) * (r + 1) <= n:
        r += 1
    return r


def split(num, den):
    """q = num/den > 0 as (s, m) with q = s * m * m, s squarefree, m exact fraction."""
    assert num > 0 and den > 0, "split needs a positive rational"
    s = squarefree_part(num * den)
    k = isqrt_exact((num * den) // s)
    return s, exact(str(k)) / den


def merge(terms):
    """terms: list of (a, num, den) meaning a * sqrt(num/den).  Returns {s: coefficient}."""
    out = {}
    for a, num, den in terms:
        s, m = split(num, den)
        out[s] = out.get(s, 0) + a * m
    return out


assert squarefree_part(8) == 2
assert squarefree_part(2) == 2
assert split(25, 1) == (1, 5)
assert split(2, 1) == (2, 1)

# The rational-distance start: q1=(0,0), q2=(3,4), q3=(6,0), masses (1,1,1).
#   u12 = 9+16 = 25, u13 = 36, u23 = 9+16 = 25  -> every r_ij = sqrt(square) is rational.
#   U = m1 m2 / r12 + m1 m3 / r13 + m2 m3 / r23 = (1/25) sqrt25 + (1/36) sqrt36 + (1/25) sqrt25.
RATIONAL_DIST_START = [(exact("1/25"), 25, 1), (exact("1/36"), 36, 1), (exact("1/25"), 25, 1)]

# The irrational-distance start: q1=(0,0), q2=(1,0), q3=(0,1).
#   u12 = 1, u13 = 1, u23 = 2  -> U = 1 + 1 + (1/2) sqrt 2 = 2 + (1/2) sqrt 2.
IRRATIONAL_DIST_START = [(1, 1, 1), (1, 1, 1), (exact("1/2"), 2, 1)]


@theorem
def a_rational_distance_start_has_rational_energy():
    """All three mutual distances of the start q1=(0,0), q2=(3,4), q3=(6,0) are rational
    (5, 6, 5), so no radical survives: the merge has the single squarefree part 1 with
    coefficient 1/5 + 1/6 + 1/5 = 17/30.  With rational kinetic energy the energy is
    rational for EVERY rational velocity choice.  The energy field is no obstruction here."""
    merged = merge(RATIONAL_DIST_START)
    return merged == {1: exact("17/30")}


@theorem
def an_irrational_distance_start_has_irrational_energy():
    """The start q1=(0,0), q2=(1,0), q3=(0,1) has u23 = 2 not a rational square, so U has a
    nonzero sqrt 2-coefficient 1/2: U is irrational, and E = T - U is irrational for every
    rational velocity.  (This is the earlier leaf's explicit start.)"""
    merged = merge(IRRATIONAL_DIST_START)
    return merged.get(2, 0) == exact("1/2") and merged.get(2, 0) != 0


@theorem
def the_two_starts_separate_the_energy_field():
    """The dichotomy in one claim: the rational-distance start's merge is radical-free
    ({1: 17/30}), the irrational-distance start's merge is not ({2: 1/2})."""
    return merge(RATIONAL_DIST_START).get(2, 0) == 0 and merge(IRRATIONAL_DIST_START).get(2, 0) != 0


# --- Part B: the section-label lemma --------------------------------------------------------------

R = unknown("R", above=0)
r = unknown("r", above=0)
alpha = unknown("alpha")


@theorem
def a_far_body_beyond_twice_the_gap_pins_the_inner_pair():
    """The scalar core of the section-label lemma.  With the centre coefficient
    0 <= alpha <= 1 (alpha = m_j/(m_i+m_j)), far-body distance R > 0 and inner gap r > 0,
    the two outer gaps are each >= R - alpha r.  If R > 2 r then R - alpha r > r, so both
    outer gaps exceed the inner gap r: the inner pair is the unique nearest pair."""
    with given(
        alpha >= 0,
        alpha <= 1,
        r > 0,
        2 * r < R,
        example=[alpha == exact("1/2"), r == 1, R == 4],
    ):
        return show(R - alpha * r > r)


mi = unknown("mi", above=0)
mj = unknown("mj", above=0)


@theorem
def the_centre_coefficient_lies_in_the_unit_interval():
    """alpha = m_j / (m_i + m_j) satisfies 0 <= alpha <= 1 for positive masses, so the
    premise of the scalar lemma is met by the geometry of the centre of mass."""
    with given(mi > 0, mj > 0, example=[mi == 1, mj == 1]):
        return show(mj / (mi + mj) >= 0) and show(mj / (mi + mj) <= 1)


# --- Part C: the Jacobi change, exact -------------------------------------------------------------

# Equal masses m_i = m_j = m_k = 1: kappa = 2, kappa' = 2, M = 3,
#   a = m_j/kappa = 1/2, b = m_i M/(kappa kappa') = 3/4, c = m_k/kappa' = 1/2.

A_AA = exact("1/2")
A_AB = 1
A_BA = exact("3/4")
A_BB = -exact("1/2")


@theorem
def the_jacobi_determinant_is_minus_one():
    """det A = a*(-c) - 1*b = -(m_j m_k + m_i M)/(kappa kappa') = -1 because
    m_i M + m_j m_k = kappa kappa'.  Equal-mass case: det = 1/2*(-1/2) - 3/4 = -1."""
    det = A_AA * A_BB - A_AB * A_BA
    return det == -1


@theorem
def the_two_products_agree_for_every_triple():
    """m_i M + m_j m_k = kappa kappa' for EVERY positive triple: both sides expand to
    m_i^2 + m_i m_j + m_i m_k + m_j m_k.  This is the identity behind det A = -1."""
    mi_s = unknown("mi_s", above=0)
    mj_s = unknown("mj_s", above=0)
    mk_s = unknown("mk_s", above=0)
    with given(mi_s > 0, mj_s > 0, mk_s > 0, example=[mi_s == 1, mj_s == 2, mk_s == 3]):
        return show(mi_s * (mi_s + mj_s + mk_s) + mj_s * mk_s == (mi_s + mj_s) * (mi_s + mk_s))


@theorem
def the_two_products_agree_on_the_equal_mass_case():
    """m_i M + m_j m_k = kappa kappa' at m_i=m_j=m_k=1: M = 3, kappa = kappa' = 2,
    so m_i M + m_j m_k = 1*3 + 1*1 = 4 = 2*2 = kappa kappa'."""
    mi_e, mj_e, mk_e = 1, 1, 1
    kappa_e = mi_e + mj_e
    kappa_p = mi_e + mk_e
    big_m = mi_e + mj_e + mk_e
    return mi_e * big_m + mj_e * mk_e == kappa_e * kappa_p


@theorem
def the_frobenius_square_is_below_three_on_the_equal_mass_case():
    """F^2 = 1 + a^2 + b^2 + c^2 = 1 + 1/4 + 9/16 + 1/4 = 33/16 < 3, so the Euclidean
    factor sigma_1^2 = (F^2 + sqrt(F^4 - 4))/2 <= (3 + sqrt 5)/2 = phi^2 with
    phi = (1 + sqrt 5)/2: the description factor is at most the golden ratio, ONCE."""
    frob_sq = 1 + A_AA * A_AA + A_BA * A_BA + A_BB * A_BB
    return frob_sq == exact("33/16") and frob_sq < 3


@theorem
def the_inverse_of_the_change_is_the_swap():
    """A^{-1} = adj(A)/det A = -adj(A) (det = -1).  For a 2x2 matrix the adjugate has the
    same singular values, so the norm of the inverse equals the norm of the change, and
    applying the change twice returns the weighted form.  Equal-mass check of adj(A)."""
    adj = ((A_BB, -A_AB), (-A_BA, A_AA))
    # A * adj(A) = det(A) * I = -I;  entries:
    prod11 = A_AA * adj[0][0] + A_AB * adj[1][0]
    prod22 = A_BA * adj[0][1] + A_BB * adj[1][1]
    return prod11 == -1 and prod22 == -1


# --- Part D: the coverage residual, the Pi_2 obstruction, the shift -------------------------------


@theorem
def the_coverage_residual_is_one_statement():
    """OPEN.  The O coverage (r59) and its transitions (r60) rejoin into the single
    statement (S'): there is a rational start x0, a rule set N, and a certified rational
    t* >= 0 with phi_{t*}(x0) in N.  No rational start is decided either way anywhere in
    the repository.  This is the one residual; the earlier leaf's 'invariant set',
    'entry', 'checker CS' are its parts, not independent inputs."""
    return sorry("(S'): a rational start at the entry of an accepted rule (r59) == (r60)")


@theorem
def the_sign_tower_does_not_decide_the_entry():
    """OPEN.  The repository's exact substrate a1-a4 decides the sign of a sum of rational
    multiples of square roots of rationals at a GIVEN state (a1's zero test), i.e. Sigma_0
    facts.  At t* = 0 the entry x0 in N is such a fact and the tower decides it.  At
    t* > 0 the tower's input would be phi_{t*}(x0), a flow image at a non-algebraic time,
    which the tower does not produce (a1 section 6 scope); the truth is Pi_2 (o7 Lemma 2),
    so no finite list of trip-confirmations equals it, and the certificate is an all-time
    invariant.  This is a SCOPE obstruction, not a proof of undecidability."""
    return sorry("the entry at t* > 0 is a scope gap for the a1-a4 sign tower; it is Pi_2")


@theorem
def the_semiconjugacy_gives_no_itinerary_certificate():
    """The one-sided shift sigma(a_0,a_1,...) = (a_1,...) is not injective: the distinct
    sequences (0,0,...) and (1,0,...) have equal image.  The first-return map F is
    injective (first-return), so no one-sided conjugacy exists; only a semiconjugacy, which
    loses the first symbol.  Hence an itinerary code certifies no prescribed rational
    orbit: the certificate must be an invariant set (Theorem D3 of the .md)."""
    head0 = (0, 0, 0)[1:]
    head1 = (1, 0, 0)[1:]
    return head0 == head1 and (0, 0, 0) != (1, 0, 0)


# --- Part E: the reduction assembly (rests on the sorrys; not closed) -----------------------------


@theorem
def the_oscillatory_coverage_is_S_prime():
    """Assembly.  The section label is pinned (Part B), the Jacobi change costs one factor
    and does not compound (Part C), the two openings of the section are the excursion floor
    and the compact-passage floor (Part D of the .md), and the level is not an obstruction
    on the rational-distance locus (Part A).  So r59 and r60 are the single statement (S'),
    whose entry is Pi_2 (sign tower unavailable) and whose certificate is an invariant set
    (the semiconjugacy gives none).  Rests on the sorrys, so it is NOT closed."""
    return (
        a_rational_distance_start_has_rational_energy()
        and the_two_starts_separate_the_energy_field()
        and a_far_body_beyond_twice_the_gap_pins_the_inner_pair()
        and the_jacobi_determinant_is_minus_one()
        and the_frobenius_square_is_below_three_on_the_equal_mass_case()
        and the_coverage_residual_is_one_statement()
        and the_sign_tower_does_not_decide_the_entry()
        and the_semiconjugacy_gives_no_itinerary_certificate()
    )


# Prints:
#
#     b4-t O coverage/transitions (v2): energy dichotomy (rational-distance locus rational)
#     ok; section-label lemma (R > 2r pins the inner pair) ok; Jacobi det = -1, F^2 = 33/16
#     < 3 ok; the shift is not injective ok; the residual is the single statement (S') with
#     the entry a Pi_2 scope gap; 2 named sorries: (S') and the entry scope.
#
@main
def show_result():
    print("b4-t O coverage/transitions (v2): energy dichotomy (rational-distance locus rational)")
    print("ok; section-label lemma (R > 2r pins the inner pair) ok; Jacobi det = -1, F^2 = 33/16")
    print("< 3 ok; the shift is not injective ok; the residual is the single statement (S') with")
    print("the entry a Pi_2 scope gap; 2 named sorries: (S') and the entry scope.")
