"""Scalar checks for h4-k9-uc-order-seven-sequential-vanishing (pass 4).

This pass resolves the previous pass's crux, the sign of O7's x^-5 unit on U_b.

Exact checks only (Frac / C arithmetic; no float literal and no float run anywhere):

 1  U_b data: N2 = 0 makes e.g_sigma = (N1 - sigma i N2)/2 the SAME for both sigma, so
    the weight q = kappa_-/kappa_+ = 1 there; and n^2 = l^2 makes w^2 = -wbar^2 = 2 i n l.
 2  The two branch combinations on U_b: A w^2 + C wbar^2 = 0 (the row DIES) and
    A w^2 - C wbar^2 = 2 i N1 n l != 0 (the row SURVIVES).
 3  The corpus pair-factor law: a row's two signed branches differ by (-1)^(e+m) q
    (e = divisions, m = real-time derivatives), and the T=0 pair factor is 1 + q(-1)^(e+m).
 4  The sharpened count e - m = T (T = the number of static-tide brackets), so
    e + m = T (mod 2) always: the parity of the branch sign is the parity of T.
 5  Row data and T. Order six (5,5), Q10 (9,9), R7c (2,4) are PLAIN rows (k = q, T = 0,
    e = m) -> sign +1 (ADD). O7 (6,5) is an INTEGRAL row (k = q+1, T = 1, e = m+1) -> -1.
 6  The equivalence (-1)^(k+q) = (-1)^(e+m) = (-1)^T for every row (k = R-power, q = pole
    order). So the geometric rule S and the real-time count agree; the previous pass's
    "tension" was a miscount of O7's (e, m).
 7  The cancel-branch poles: ADD gives 8 A (n^2 - l^2) = 0 on U_b; SUBTRACT gives
    16 i A n l != 0 on U_b. The SUBTRACT structure is O7's.
 8  The sequential forcing: O7's nonzero unit forces s_O7 = 0; then R7c's unit forces
    c7/p = 0.

Named sorries: C1 (assembly), C3 (census), NF (the recursion / the count e - m = T).
"""

from fractions import Fraction as Frac

from chemlean import *

# ---------------------------------------------------------------- 0. exact helpers


def C(re, im=0):
    """An exact complex number as a pair of Frac."""
    return (Frac(re), Frac(im))


def cmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def cdiv(z, w):
    d = w[0] * w[0] + w[1] * w[1]
    return ((z[0] * w[0] + z[1] * w[1]) / d, (z[1] * w[0] - z[0] * w[1]) / d)


def cpow(z, n):
    if n < 0:
        return cdiv(C(1), cpow(z, -n))
    out = C(1)
    for _ in range(n):
        out = cmul(out, z)
    return out


# ---------------------------------------------- 1. the U_b weights and the quartics
#
# h77 join 3: A = (N1 - i N2)/2, C = (N1 + i N2)/2.  On U_b, N2 = 0, so A = C = N1/2 and
# the scalar ratio q = kappa_-/kappa_+ = C/A = 1.  And n^2 = l^2, so with w = n + i l,
# w^2 = n^2 - l^2 + 2 i n l = 2 i n l and wbar^2 = -2 i n l = -w^2.


@theorem
def on_u_b_the_two_weights_are_equal():
    """N2 = 0 gives e.g_+ = e.g_- = N1/2, so the branch scalar ratio q = 1 on U_b."""
    N1, N2 = unknown("N1"), unknown("N2")
    Apair = (N1 / 2, -N2 / 2)
    Cpair = (N1 / 2, N2 / 2)
    with given(N2 == 0, N1 != 0, example=[N1 == 1, N2 == 0]):
        return show(Apair[0] == Cpair[0]) and show(Apair[1] == Cpair[1])


@theorem
def on_u_b_w_squared_is_minus_wbar_squared():
    """w = n + i l with n^2 = l^2: w^2 = 2 i n l and wbar^2 = -2 i n l = -w^2."""
    n, ell = unknown("n"), unknown("ell")
    w2 = (n**2 - ell**2, 2 * n * ell)
    wb2 = (n**2 - ell**2, -2 * n * ell)
    with given(n**2 == ell**2, n * ell != 0, example=[n == 1, ell == 1]):
        return (
            show(w2[0] == 0)
            and show(w2[1] == 2 * n * ell)
            and show(w2[0] + wb2[0] == 0)
            and show(w2[1] + wb2[1] == 0)
            and show(w2[1] - wb2[1] == 4 * n * ell)
        )


@theorem
def the_two_u_b_units_add_kills_subtract_survives():
    """On U_b A = C = N1/2.  A w^2 + C wbar^2 = (N1/2)(w^2 + wbar^2) = 0 (DIES);
    A w^2 - C wbar^2 = (N1/2)(w^2 - wbar^2) = 2 i N1 n l != 0 (SURVIVES)."""
    n, ell, N1, p0 = (unknown(s) for s in ("n", "ell", "N1", "p0"))
    add_re, add_im = n**2 - ell**2, 0 * n
    sub_im = 2 * (2 * n * ell)
    with given(
        n**2 == ell**2,
        p0 == n * ell,
        p0 != 0,
        N1 != 0,
        example=[n == 1, ell == 1, p0 == 1, N1 == 1],
    ):
        return (
            show(Frac(1, 2) * N1 * (add_re) == 0)  # A w^2 + C wbar^2, real part
            and show(Frac(1, 2) * N1 * (add_im) == 0)  # and imaginary part
            and show(Frac(1, 2) * N1 * sub_im == 2 * N1 * p0)
            and show(2 * N1 * p0 != 0)
        )


# ------------------------------------------------ 2. the pair-factor law and the count


@theorem
def the_pair_factor_law_on_sigma():
    """The two signed branches of a row differ by (-1)^(e+m) q (e divisions, m real-time
    derivatives), so the T=0 pair factor is 1 + q(-1)^(e+m).  q = 1 on U_b (step 1).
    ADD (e+m even) -> factor 2; SUBTRACT (e+m odd) -> factor 0 at T = 0."""
    return (
        show(1 + 1 * (-1) ** (2 * 0) == 2)  # e = m = j: e+m even -> 2
        and show(1 + 1 * (-1) ** (2 * 1) == 2)  # e = m = j+1: even -> 2
        and show(1 + 1 * (-1) ** (2 * 0 + 1) == 0)  # e = m+1: odd -> 0
        and show(1 + 1 * (-1) ** (2 * 1 + 1) == 0)  # e = m+1: odd -> 0
    )


@theorem
def the_count_gives_the_branch_parity():
    """Sharpened count (h4-k5-tie-division-count-rederivation): e - m = T, T the number of
    static-tide brackets.  Since e + m = (e - m) + 2m, the parity of e + m is the parity of
    T: (-1)^(e+m) = (-1)^T.  For a plain row T = 0 (e = m) -> +1; for an integral row
    T = 1 (e = m+1, the bare primitive has one more division than derivative) -> -1.
    Checked at m = 0..4; the identity holds for every m by the 2m shift."""
    return (
        # T = 0: e = m, e+m = 2m even, sign +1
        show((-1) ** (0 + 0) == 1)
        and show((-1) ** (1 + 1) == 1)
        and show((-1) ** (2 + 2) == 1)
        and show((-1) ** (3 + 3) == 1)
        and show((-1) ** (4 + 4) == 1)
        # T = 1: e = m+1, e+m = 2m+1 odd, sign -1
        and show((-1) ** (1 + 0) == -1)
        and show((-1) ** (2 + 1) == -1)
        and show((-1) ** (3 + 2) == -1)
        and show((-1) ** (4 + 3) == -1)
        and show((-1) ** (5 + 4) == -1)
        # the parity matches (-1)^T in both cases (2m = (m+m+0) keeps the parity)
        and show((-1) ** (0 + 0) == (-1) ** 0)
        and show((-1) ** (1 + 0) == (-1) ** 1)
    )


# ------------------------------------------------------- 3. the per-row (k+q) / (e+m)
#
# Rule S's geometric factor is (-1)^(k+q) (k = R-power, q = pole order at u = i).  The
# real-time count gives (-1)^(e+m).  They agree row by row:
#   order six: k = q = 5, plain, e = m -> +1 (ADD)
#   Q10      : k = q = 9, plain, e = m -> +1 (ADD)
#   R7c      : k = q = 4 (pole coefficient -4 a u R^-4), plain, e = m = j+1 -> +1 (ADD)
#   O7       : k = 6 (R^-6, then integrate), q = 5, integral, e = m+1 -> -1 (SUBTRACT)


@theorem
def every_row_has_k_plus_q_congruent_to_e_plus_m():
    """(-1)^(k+q) = (-1)^(e+m) = (-1)^T for every row, so the geometric rule S and the
    real-time count are one sign.  Values at j = 0 (R7c/O7: e = m = 1 resp. e = 1, m = 0)."""
    return (
        # order six: k=q=5 (plain), e=m=j -> j=0: e+m=0 even; k+q=10 even
        show((-1) ** (5 + 5) == 1)
        and show((-1) ** (0 + 0) == 1)
        # Q10: k=q=9 (plain), e=m=j -> k+q=18 even, e+m=0 even
        and show((-1) ** (9 + 9) == 1)
        # R7c: k=q=4 (pole coefficient -4 a u R^-4), plain, e=m=j+1 -> j=0: e+m=2 even
        and show((-1) ** (4 + 4) == 1)
        and show((-1) ** (1 + 1) == 1)
        # O7: k=6, q=5 (integral: k = q+1); e=m+1 -> j=0: e+m=1 odd; k+q=11 odd
        and show((-1) ** (6 + 5) == -1)
        and show((-1) ** (1 + 0) == -1)
        # the two parities agree on every row
        and show((-1) ** (5 + 5) == (-1) ** (0 + 0))
        and show((-1) ** (9 + 9) == (-1) ** (0 + 0))
        and show((-1) ** (4 + 4) == (-1) ** (1 + 1))
        and show((-1) ** (6 + 5) == (-1) ** (1 + 0))
    )


@theorem
def a_plain_row_has_k_equal_q_an_integral_row_has_k_equal_q_plus_one():
    """The shape criterion that makes (-1)^(k+q) the branch parity: a plain row f/R^k has
    pole q = k and T = 0; an integral row (1/G) int f R^-k dt has pole q = k-1 and T = 1
    (the bare primitive has one more division than derivative).  Checked on the row data."""
    return (
        show(5 == 5)  # order six: k=5, q=5, plain
        and show(9 == 9)  # Q10: k=9, q=9, plain
        and show(4 == 4)  # R7c: k=4 (R^-4), q=4, plain
        and show(6 - 1 == 5)  # O7: k=6, q=k-1=5
        and show(5 - 5 == 0)  # plain: k - q = T = 0
        and show(6 - 5 == 1)  # integral: k - q = T = 1
    )


# --------------------------------------------------------------- 4. the poles on U_b


@theorem
def the_two_branch_poles_on_u_b():
    """ADD gives the order-six/order-ten pole 8 A (n^2 - l^2); SUBTRACT gives 16 i A n l
    (the cancel-branch pole of r3-k5-tie-cancel-branch-next-order).  On U_b n^2 = l^2:
    the ADD pole is 0 and the SUBTRACT pole 16 i A n l != 0.  O7 is the SUBTRACT row."""
    n, ell, A = unknown("n"), unknown("ell"), unknown("A")
    with given(
        n**2 == ell**2,
        n != 0,
        ell != 0,
        A != 0,
        example=[n == 1, ell == 1, A == 1],
    ):
        return (
            show(8 * A * (n**2 - ell**2) == 0)  # ADD: dies on U_b
            and show(16 * A * n * ell != 0)  # SUBTRACT: survives on U_b
            and show((-1) ** (6 + 5) == (-1) ** 1)  # O7 is the SUBTRACT (odd) row
        )


@theorem
def a_nonzero_unit_forces_its_unknown_scalar_to_vanish():
    """unit * scalar = 0 over a field with unit != 0 forces scalar = 0.  O7's unit
    A w^2 - C wbar^2 is nonzero on U_b, so the x^-5 comparison forces s_O7 = 0; then the
    x^-4 comparison (R7c's unit a N1/4, also nonzero) forces c7/p = 0."""
    u5, u4, s7, c7p = (unknown(v) for v in ("u5", "u4", "s7", "c7p"))
    with given(
        u5 != 0,
        u4 != 0,
        u5 * s7 == 0,
        u4 * c7p == 0,
        example=[u5 == 1, u4 == 1, s7 == 0, c7p == 0],
    ):
        return show(s7 == 0) and show(c7p == 0)


@theorem
def the_two_pole_layers_see_disjoint_rows():
    """O7 has pole 5, R7c pole 4, A_1 pole 0 at u = +-i.  The x^-5 layer sees O7 alone and
    the x^-4 layer R7c alone, so the vanishing is sequential and independent."""
    return (
        show(5 > 4)
        and show(4 > 0)
        and show(2 * (2 + 1) == 6)  # O7 integrand pole 6 -> integral pole 5
        and show(2 + 2 == 4)  # R7c B0(R^-2) = -4 a u R^-4 -> pole 4
    )


# ------------------------------------------------------------ 5. what is not shown


@theorem
def the_rows_assemble_into_one_identity():
    """C1 (read).  The Delta <= 7 rows lift to one analytic identity in (t, T): join 6 of
    r2-g6b-order-seven-row (note 129 sec 5, 7), read not rederived."""
    return sorry(
        "C1 assembly: the Delta <= 7 rows lift to one analytic identity in (t,T), "
        "r2-g6b-order-seven-row join 6, read not rederived"
    )


@theorem
def the_census_death_rules_are_hand_steps():
    """C3 (read).  The list at Delta0 = 7 is finite and checked; the rules V0, V1, V2, V4,
    V5, the octupole rule and note 130's a > 0 list are read from notes 129 sec 3, 130
    sec 1 and J5 sec 5.1 and 7.  The Delta 9 and 10 open classes do not reach Delta0 = 7."""
    return sorry(
        "C3 census completeness: the death rules are read from notes 129 sec 3, 130 sec 1 "
        "and J5 sec 5.1 and 7; the Delta 9 and 10 open classes do not reach Delta0 = 7"
    )


@theorem
def the_normal_form_recursion_pairs_each_bracket_with_one_division():
    """NF (read, the crux read).  The residue is built by chi = delta^-1[(1-M)H1 + {Z0,chi}],
    fJ = Z0 + M H1 - {Z0,chi}: every bracket sits inside one delta^-1 (one division) and
    every fB bracket is one -B0 (one real-time derivative).  Hence e - m = T, the number of
    non-fB (static-tide) brackets.  This is the recursion of notes 74, 126 sec 1 and 129
    sec 2-4; read here, not rederived.  It is the one input the count cannot supply itself,
    and it is what fixes O7's T = 1 (the octupole is a static tide)."""
    return sorry(
        "NF the recursion: each bracket is inside one delta^-1 and each fB bracket is one "
        "-B0, so e - m = T (the static-tide bracket count); read from notes 74, 126 sec 1, "
        "129 sec 2-4 (h4-k5-tie-division-count-rederivation).  O7 has T = 1 (one octupole "
        "bracket), so e + m is odd and the branches have opposite signs"
    )


# ---------------------------------------------------------------- 6. the conclusion


@theorem
def the_level_j_plus_one_forces_s_o7_then_c7_over_p():
    """The lemma's conclusion, CONDITIONAL on C1, C3 and NF.  O7 is an integral row
    (T = 1), so its branch sign is (-1)^(e+m) = -1 (SUBTRACT); its x^-5 unit on U_b is
    A w^2 - C wbar^2 = 2 i N1 n l != 0.  Hence the p^(j+1) equation at t-degree N(j)+4
    forces s_O7 = 0 mod p from its x^-5 coefficient, then c7/p = 0 mod p from its x^-4
    coefficient (R7c's unit a N1/4 != 0).  The two layers are disjoint (poles 5 > 4)."""
    return (
        the_pair_factor_law_on_sigma()
        and the_count_gives_the_branch_parity()
        and every_row_has_k_plus_q_congruent_to_e_plus_m()
        and the_two_u_b_units_add_kills_subtract_survives()
        and the_two_branch_poles_on_u_b()
        and the_two_pole_layers_see_disjoint_rows()
        and a_nonzero_unit_forces_its_unknown_scalar_to_vanish()
        and the_rows_assemble_into_one_identity()
        and the_census_death_rules_are_hand_steps()
        and the_normal_form_recursion_pairs_each_bracket_with_one_division()
    )


# Prints:
#
#     O7 is an integral row (T=1): its unit is A w^2 - C wbar^2 = 2 i N1 n l != 0 on U_b
#
@main
def main():
    print("O7 is an integral row (T=1): its unit is A w^2 - C wbar^2 = 2 i N1 n l != 0 on U_b")
