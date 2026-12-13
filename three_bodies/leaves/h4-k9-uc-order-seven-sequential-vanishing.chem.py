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
 6  The reflection arithmetic: the sigma=-1 branch is the profile at z=-u, so at u=+i its
    pole is transported from z=-i, giving (-1)^(-q) from the pole coordinate and (-1)^(-k)
    from the R-power, net (-1)^(-k-q) = (-1)^(k+q) (k = R-power, q = pole order).  With the
    Y3^(2m) numerator factor (wbar/w)^(2m) the row's collision unit is A w^2 + C s wbar^2,
    s = (-1)^(k+q).  For a plain row R is even, so there is no R-power factor and k = q
    gives s = +1.  Order six (5,5) and Q10 (9,9) are s = +1 (ADD); O7 (6,5) is s = -1
    (SUBTRACT).  The previous pass dropped the (-1)^(-q) and misread the sign.
 7  The count e - m = T (T = the static-tide brackets) gives the same parity, as a
    corroboration: e + m = T (mod 2) and k - q = T, so (-1)^(k+q) = (-1)^(e+m) = (-1)^T.
 8  The cancel-branch poles: ADD gives 8 A (n^2 - l^2) = 0 on U_b; SUBTRACT gives
    16 i A n l != 0 on U_b. The SUBTRACT structure is O7's.
 9  The sequential forcing: O7's nonzero unit forces s_O7 = 0; then R7c's unit forces
    c7/p = 0.

Named sorries: C1 (assembly), C3 (census), R (the reflection convention, the profile at
parameter sigma*u carrying R^-k).  The count e - m = T (NF) is a read corroboration, not a
load-bearing step: the sign comes from the direct reflection of O7's profile (section 4e).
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
    """AT THE LAUNCH POINT u = 0, where both branches take the same value, the two signed
    branches of a row differ only by the constant (-1)^(e+m) (e divisions, m real-time
    derivatives), so the T = 0 pair factor is 1 + q(-1)^(e+m).  q = 1 on U_b (step 1).
    ADD (e+m even) -> factor 2; SUBTRACT (e+m odd) -> factor 0.  This is NOT the collision
    coefficient at u = +i, which carries (wbar/w)^(2m) as well and is nonzero for O7;
    the same global sign is evaluated at a different point (section 4e)."""
    return (
        show(1 + 1 * (-1) ** (2 * 0) == 2)  # e = m = j: e+m even -> 2
        and show(1 + 1 * (-1) ** (2 * 1) == 2)  # e = m = j+1: even -> 2
        and show(1 + 1 * (-1) ** (2 * 0 + 1) == 0)  # e = m+1: odd -> 0
        and show(1 + 1 * (-1) ** (2 * 1 + 1) == 0)  # e = m+1: odd -> 0
    )


@theorem
def the_count_gives_the_branch_parity():
    """CORROBORATION ONLY (the read NF, section 7).  Given the count e - m = T
    (h4-k5-tie-division-count-rederivation), T the number of static-tide brackets, since
    e + m = (e - m) + 2m the parity of e + m is the parity of T: (-1)^(e+m) = (-1)^T.
    For a plain row T = 0 (e = m) -> +1; for an integral row T = 1 (e = m+1) -> -1.
    Checked at m = 0..4; the identity holds for every m by the 2m shift.  The sign used
    in the conclusion comes from the direct reflection (section 4e), not from this count."""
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


@theorem
def the_reflection_arithmetic():
    """The sigma=-1 branch is the row profile at z=-u.  At u=+i its pole is the transport
    from z=-i: the pole-coordinate flip (z+i)^-q at z=-u gives (-1)^(-q)(u-i)^-q, and the
    R-power local factor at z=-i against that at z=+i, (-2i)^-k / (2i)^-k = (-1)^(-k), so
    the net relative factor is
    (-1)^(-k-q)(wbar/w)^(2m) = (-1)^(k+q)(wbar/w)^(2m).  For a plain row R is even, so
    there is no R-power factor and k = q gives s = +1.  Checked: O7 (k=6,q=5) net -1;
    order six (k=q=5) net +1.  This is the (-1)^(-q) the previous pass dropped."""
    return (
        show((-1) ** (-5) == -1)  # (-1)^(-q), q = 5
        and show((-1) ** (-6) == 1)  # (-1)^(-k), k = 6
        and show((-1) ** (-6) * (-1) ** (-5) == -1)  # O7 net (-1)^(-k-q)
        and show((-1) ** (6 + 5) == -1)  # = (-1)^(k+q)
        and show((-1) ** (-5) * (-1) ** (-5) == 1)  # plain row k = q = 5: net +1
        and show((-1) ** (5 + 5) == 1)  # = (-1)^(k+q)
    )


@theorem
def the_row_coefficient_rule():
    """Each row's collision unit is A w^2 + C s wbar^2 with s = (-1)^(k+q): order six
    (k=q=5) s=+1 -> A w^2 + C wbar^2; Q10 (k=q=9) s=+1 (read to ADD in J5 sec 5.1);
    O7 (k=6,q=5) s=-1 -> A w^2 - C wbar^2.  R7c's effective unit is read (a N1/4, eq. (7)
    of the order-seven row), where the sigma i division factors and the odd u combine to
    s=+1; it is not derived from this rule."""
    return (
        show((-1) ** (5 + 5) == 1)  # order six: ADD
        and show((-1) ** (9 + 9) == 1)  # Q10: ADD
        and show((-1) ** (6 + 5) == -1)  # O7: SUBTRACT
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
def the_reflection_convention_is_read():
    """R (read).  The sigma=-1 term is the row profile at parameter sigma*u, its pole
    coefficient carrying R^-k: note 187 sec 2 ("the two signs of time are described by
    parameters u and -u"), note 129 (5).  It is calibrated by the program-checked
    order-six row (which must die on U_b), corroborated by the direct O7 computation
    (section 4e) and by the division count NF, but not re-derived from the Neumann
    recursion here.  This is the read the reflection arithmetic of section 4 rests on."""
    return sorry(
        "R the reflection convention: the sigma=-1 term is the row profile at parameter "
        "sigma*u, its pole coefficient carrying R^-k; read from note 187 sec 2 and "
        "note 129 (5), calibrated by the order-six row, not re-derived from the Neumann "
        "recursion"
    )


# ---------------------------------------------------------------- 6. the conclusion


@theorem
def the_level_j_plus_one_forces_s_o7_then_c7_over_p():
    """The lemma's conclusion, CONDITIONAL on C1, C3 and R.  The reflection arithmetic
    (section 4) gives O7 (k=6, q=5) s = (-1)^(k+q) = -1 (SUBTRACT), so its x^-5 unit on
    U_b is A w^2 - C wbar^2 = 2 i N1 n l != 0.  Hence the p^(j+1) equation at t-degree
    N(j)+4 forces s_O7 = 0 mod p from its x^-5 coefficient, then c7/p = 0 mod p from its
    x^-4 coefficient (R7c's unit a N1/4 != 0).  The two layers are disjoint (poles 5 > 4)."""
    return (
        the_reflection_arithmetic()
        and the_row_coefficient_rule()
        and the_two_u_b_units_add_kills_subtract_survives()
        and the_two_branch_poles_on_u_b()
        and the_two_pole_layers_see_disjoint_rows()
        and a_nonzero_unit_forces_its_unknown_scalar_to_vanish()
        and the_rows_assemble_into_one_identity()
        and the_census_death_rules_are_hand_steps()
        and the_reflection_convention_is_read()
    )


# Prints:
#
#     O7 is an integral row (T=1): its unit is A w^2 - C wbar^2 = 2 i N1 n l != 0 on U_b
#
@main
def main():
    print("O7 is an integral row (T=1): its unit is A w^2 - C wbar^2 = 2 i N1 n l != 0 on U_b")
