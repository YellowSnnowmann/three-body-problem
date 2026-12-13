"""The complete row universe at Delta <= 10 (leaf h4-k9-uc-complete-row-universe).

Serves k9-uc (U_b).  Exact integer arithmetic only; no float literal and no float run.

Joins made by reading (no program here checks them; the markdown names the exact sections):
  R1  Note 129 sec 2: the Neumann series chi = delta^-1 [(1-M) H1 + {Z0, chi}],
      f J = Z0 + M H1 - {Z0, chi}, the cutoff below 7p/6, and the counts
      r, L, k, b, J0, d, loss of the order bound 2L+2r+6b+3J0+d+5a <= 2p+6+3j.
  R2  Note 129 sec 2 to 4 (read in full in this session): the budget, the vanishing rules of
      sec 3, and the rows (3) and (4) of sec 4.  J5 (the order-ten leaf's reading): a remaining
      tide of multipole l costs 2l+2, i.e. 3 + 2(l-2) in Delta.  Note 129 only needs l = 2, so
      the surcharge 2(l-2) is a reading, not a derivation.
  R3  Note 129 sec 1: H = Hi + f B + tides with the Jacobi split (the algebra is reproved here).
  R4  Note 129 sec 7: the a > 0 row functions A_a = R^(2a-2)/G^a and B_a = B0(R^(2a-1)/G^a).
  R5  Note 187 sec 2 and 4 (read in full): Y(u) = (1-u^2)N + 2uP, R = 1+u^2, a T = u+u^3/3,
      A = N.g+, C = N.g-, and the weight convention.
  R6  Note 130 sec 1 and 2 (read in full): the a > 0 list for the s^(2+lambda) band and the
      form A_a, B_a.  Nothing else in note 130 is used.
  R7  Leaf r3-k9-uc-ub-lucas-drop-J3-proof (read in full): the Legendre drop
      P_l = P_(p-1-l) mod p for every odd prime, with its own all-p step and H3.
  R8  Leaf r3-k9-uc-ub-v4-outer-bracket-rule (read in full): the algebra and counting of V4.
      The hand steps S2 and S3 (closure, tide content) are restated in the markdown.
What the program checks: the exact budget identity, the level filtration, the complete finite
census of the row data that the counting admits with the stated death rules, the a > 0 rows, the
V4 counting, and the V2/R7c arithmetic.  It does not check any residue, pole, orbit or normal
form.  The rows it cannot yet kill are named as sorries at the end.
"""

from chemlean import *

# ---- 1. the budget and the level filtration ------------------------------------------------


@theorem
def delta_is_order_minus_N_plus_six():
    """With J0 = j + loss + x - b (x >= 0 the excess of f B brackets over j + loss),
    ord = 2(p+Lp) + 2r + 6b + 3J0 + d + 5a + e
        = 2p + 3j + Delta,   Delta = 2Lp + 2r + 3b + 5a + 3loss + d + e + 3x,
    so ord - N(j) = Delta - 6 with N(j) = 2p + 6 + 3j.  This fixes the t-degree of every row in
    terms of Delta, and shows that the t-degree window Delta <= 10 is ord <= N(j)+4."""
    Lp, r, b, a, loss, x, d, e, J0, j, p = (
        unknown(s) for s in ("Lp", "r", "b", "a", "loss", "x", "d", "e", "J0", "j", "p")
    )
    with given(
        j + loss + x - b == J0,
        example=[
            Lp == 0,
            r == 1,
            b == 0,
            a == 0,
            loss == 0,
            x == 0,
            d == 0,
            e == 0,
            J0 == 1,
            j == 1,
            p == 11,
        ],
    ):
        Delta = 2 * Lp + 2 * r + 3 * b + 5 * a + 3 * loss + d + e + 3 * x
        order = 2 * (p + Lp) + 2 * r + 6 * b + 3 * J0 + d + 5 * a + e
        return show(order == 2 * p + 3 * j + Delta) and show(
            order - (2 * p + 6 + 3 * j) == Delta - 6
        )


@theorem
def the_p_adic_valuation_in_p_to_the_j_J_is_minus_x():
    """The p-adic valuation of a row in p^j J is j - v with v = J0 + b - loss, so it equals -x.
    Rows with x = 0 are the leading (integral, unit) layer; rows with x > 0 have a negative
    valuation and must vanish before the x = 0 layer.  The order bound is the integrality
    condition J0 + b >= j + loss, i.e. x >= 0."""
    J0, b, loss, j, x = (unknown(s) for s in ("J0", "b", "loss", "j", "x"))
    with given(J0 + b == j + loss + x, example=[J0 == 3, b == 0, loss == 1, j == 2, x == 0]):
        v = J0 + b - loss
        return show(v == j + x) and show(j - v == -x)


@theorem
def at_a_fixed_t_degree_the_larger_x_layer_is_forced_first():
    """At a fixed t-degree the integer Delta = ord - N(j) + 6 is fixed, and Delta = Delta0 + 3x
    with Delta0 = 2Lp + 2r + 3b + 5a + 3loss + d + e.  So x = (Delta - Delta0)/3: a row with
    smaller Delta0 has larger x, a more negative p^j J valuation, and is forced first.  At
    Delta = 10 the layers are x = 2 (Delta0 = 4), x = 1 (Delta0 = 7), x = 0 (Delta0 = 10)."""
    D0a, D0b, xa, xb, D = (unknown(s) for s in ("D0a", "D0b", "xa", "xb", "D"))
    with given(
        D0a < D0b,
        D0a + 3 * xa == D,
        D0b + 3 * xb == D,
        example=[D0a == 4, D0b == 7, xa == 2, xb == 1, D == 10],
    ):
        return show(xa > xb)


@theorem
def the_three_layers_at_order_N_plus_four():
    """Delta = 10 has x = 2 (Delta0 = 4), x = 1 (Delta0 = 7) and x = 0 (Delta0 = 10).
    The p^0 equation at that t-degree is the last one; the x = 1 layer is the first live one."""
    return (
        show(4 + 3 * 2 == 10)
        and show(7 + 3 * 1 == 10)
        and show(10 + 3 * 0 == 10)
        and show(2 > 1)
        and show(1 > 0)
    )


# ---- 2. the death rules used in the census --------------------------------------------------
# Every rule is stated here so that the enumeration below is auditable.  The rules are hand
# steps of note 129 sec 3 / note 130 sec 1 / the V4 leaf; the program only applies them.


def even_rows(dmax=10):
    """The a = 0, even-tide rows (every remaining tide is Z2): k = 0, Lp even and >= 0, and the
    corrected V2 (r = 2, Lp = 0, loss 0 dies; loss 1 is R7c, kept), V3 (d > 0 needs b > 0 or
    x > 0), and M_p = 0 mod p for r = 1, Lp = 0, loss 0.  k = 0 only: a k >= 1 eccentricity jet
    makes the initial component vanish at e = 0, and a Z2 remaining tide cannot differentiate it
    (partial_e Z2 = 0 at e = 0; the tilt part is the separate family of section 10 item 2), so V1
    applies.  Returns (Delta, r, b, Lp, k, loss, x, d)."""
    out = []
    for r in range(1, 7):
        for b in range(0, 7):
            for Lp in range(0, 9):
                if Lp % 2:
                    continue
                for loss in range(0, 4):
                    for x in range(0, 5):
                        for d in range(0, r + b):
                            D = 2 * Lp + 2 * r + 3 * b + 3 * loss + d + 3 * x
                            if dmax < D:
                                continue
                            if d > 0 and b == 0 and x == 0:
                                continue
                            if r == 1 and Lp == 0 and loss == 0:
                                continue
                            if r == 2 and Lp == 0 and loss == 0:
                                continue
                            if r == 2 and Lp <= 1 and loss == 0:
                                continue
                            out.append((D, r, b, Lp, 0, loss, x, d))
    return sorted(set(out))


def octupole_rows(dmax=10):
    """The a = 0 rows with one or two mean octupoles Z3.  A Z3 is odd in the eccentricity, so it
    acts only through d/de at e = 0; n3 octupoles consume n3 eccentricity factors and saturate
    L + k_e = p, i.e. Lp = -n3.  The case n3 = 1, Lp = 1 (Lucas P_(p+1) = X^p P_1) is also
    admitted.  A d > 0 outer bracket needs an f B inside the initial term (the V4 counting), so
    d <= x; at Delta <= 10 this admits no extra octupole row (checked below).  r = 1 with
    Lp < 0 needs loss 1 (the Legendre drop lowers the degree below p).
    Returns (Delta, r, b, Lp, n3, n2, loss, x, d)."""
    out = []
    for n3 in range(1, 3):
        for n2 in range(0, 4):
            b = n3 + n2
            for r in range(1, 7):
                for mode in ("sat", "plus"):
                    if mode == "plus":
                        if n3 != 1:
                            continue
                        Lp = 1
                    else:
                        Lp = -n3
                    for loss in range(0, 3):
                        for x in range(0, 4):
                            for d in range(0, r + b):
                                if d > 0 and d > x:
                                    continue  # an outer bracket needs an f B inside T_init
                                e = 2 * n3
                                D = 2 * Lp + 2 * r + 3 * b + 3 * loss + d + 3 * x + e
                                if dmax < D:
                                    continue
                                if r == 1 and Lp < 0 and loss == 0:
                                    continue
                                out.append((D, r, b, Lp, n3, n2, loss, x, d))
    return sorted(set(out))


def positive_a_rows(dmax=10):
    """The a > 0 rows of note 130 sec 1 in the s^5 band (Taylor cost 5a): b = 0, L = p - a,
    k = a, and the two rows r = 2 (loss 0) and r = 1 (loss 1).  b = 1 dies by the mean-quadrupole
    ideal; r >= 3 is impossible.  Returns (Delta, r, b, a, Lp, k, loss, x, d)."""
    out = []
    for a in range(1, 4):
        for r in (1, 2):
            losses = (1,) if r == 1 else (0,)
            for loss in losses:
                for x in range(0, 4):
                    for d in range(0, r):
                        Lp = -a
                        D = 2 * Lp + 2 * r + 5 * a + 3 * loss + d + 3 * x
                        if dmax < D:
                            continue
                        if d > 0 and x == 0:
                            continue
                        out.append((D, r, 0, a, Lp, a, loss, x, d))
    return sorted(set(out))


# The complete even (Z2-only) census at Delta <= 10.  It reproduces the leaf tables of
# r3-k9-uc-ub-order-ten-row-J5 (Delta 5, 6, 7, 8, 9, 10) and adds the loss = 2 row that the
# order-eight-nine leaf found.
EVEN = even_rows(10)
assert [t for t in EVEN if t[0] == 5] == [(5, 1, 0, 0, 0, 1, 0, 0)]
assert [t for t in EVEN if t[0] == 6] == [
    (6, 1, 0, 2, 0, 0, 0, 0),
    (6, 3, 0, 0, 0, 0, 0, 0),
]
assert [t for t in EVEN if t[0] == 7] == [(7, 2, 0, 0, 0, 1, 0, 0)]
assert [t for t in EVEN if t[0] == 8] == [
    (8, 1, 0, 0, 0, 1, 1, 0),
    (8, 1, 0, 0, 0, 2, 0, 0),
    (8, 1, 1, 0, 0, 1, 0, 0),
    (8, 2, 0, 2, 0, 0, 0, 0),
    (8, 4, 0, 0, 0, 0, 0, 0),
]
assert [t for t in EVEN if t[0] == 9] == [
    (9, 1, 0, 2, 0, 0, 1, 0),
    (9, 1, 0, 2, 0, 1, 0, 0),
    (9, 1, 1, 0, 0, 1, 0, 1),
    (9, 1, 1, 2, 0, 0, 0, 0),
    (9, 3, 0, 0, 0, 0, 1, 0),
    (9, 3, 0, 0, 0, 1, 0, 0),
    (9, 3, 1, 0, 0, 0, 0, 0),
]
assert not any(t[1] == 2 and t[3] == 0 and t[4] == 0 and t[5] == 0 for t in EVEN)
assert [t for t in EVEN if t[0] == 10] == [
    (10, 1, 0, 4, 0, 0, 0, 0),
    (10, 1, 1, 2, 0, 0, 0, 1),
    (10, 2, 0, 0, 0, 1, 1, 0),
    (10, 2, 0, 0, 0, 2, 0, 0),
    (10, 2, 1, 0, 0, 1, 0, 0),
    (10, 3, 0, 0, 0, 0, 1, 1),
    (10, 3, 0, 2, 0, 0, 0, 0),
    (10, 3, 1, 0, 0, 0, 0, 1),
    (10, 5, 0, 0, 0, 0, 0, 0),
]

# The octupole family.  O7 is at Delta 7; the Delta 8 to 10 rows are as in the order-ten leaf,
# plus the two rows with b = 2 (one Z3 + one Z2, and two Z3) that no earlier enumerator listed.
OCT = octupole_rows(10)
assert [t for t in OCT if t[0] == 7] == [(7, 2, 1, -1, 1, 0, 0, 0, 0)]
assert [t for t in OCT if t[0] == 8] == [(8, 1, 1, -1, 1, 0, 1, 0, 0)]
assert [t for t in OCT if t[0] == 9] == [
    (9, 1, 1, 1, 1, 0, 0, 0, 0),
    (9, 3, 1, -1, 1, 0, 0, 0, 0),
]
assert [t for t in OCT if t[0] == 10] == [
    (10, 2, 1, -1, 1, 0, 0, 1, 0),
    (10, 2, 1, -1, 1, 0, 1, 0, 0),
    (10, 2, 2, -2, 2, 0, 0, 0, 0),
    (10, 2, 2, -1, 1, 1, 0, 0, 0),
]

# The a > 0 rows in the s^5 band at Delta <= 10.
APOS = positive_a_rows(10)
assert [t for t in APOS if t[0] == 7] == [(7, 2, 0, 1, -1, 1, 0, 0, 0)]
assert [t for t in APOS if t[0] == 8] == [(8, 1, 0, 1, -1, 1, 1, 0, 0)]
assert [t for t in APOS if t[0] == 10] == [
    (10, 2, 0, 1, -1, 1, 0, 1, 0),
    (10, 2, 0, 2, -2, 2, 0, 0, 0),
]

# The k = 1 tilt row at L = p + 2 that the order-ten leaf itself says is NOT killed (its sec 5.1)
# and its d = 1 companion.  This row is missed by the leaf's own alive_a0, which removes every
# k != 0.  Cost (no charge for k): the same r, b, Lp, loss, x, d as the k = 0 row.
TILT = [(9, 1, 1, 2, 0, 0, 0), (10, 1, 1, 2, 0, 0, 1)]
assert all((D, r, b, Lp, 1, loss, x, d) not in EVEN for (D, r, b, Lp, loss, x, d) in TILT)


@theorem
def the_census_reproduces_the_order_ten_leaf_and_adds_the_missed_classes():
    """Delta 5 and 6 are the two orders of note 129 sec 4.  Delta 7 is R7c alone among even rows,
    with O7 in the octupole family.  Delta 8 gets the loss = 2 row M_p/p^2.  Delta 10 has the
    nine even rows of the order-ten leaf, two octupole rows, the a > 0 rows, and the two b = 2
    octupole rows."""
    return (
        show(len([t for t in EVEN if t[0] == 5]) == 1)
        and show(len([t for t in EVEN if t[0] == 6]) == 2)
        and show(len([t for t in EVEN if t[0] == 7]) == 1)
        and show(len([t for t in OCT if t[0] == 7]) == 1)
        and show((8, 1, 0, 0, 0, 2, 0, 0) in EVEN)
        and show(len([t for t in EVEN if t[0] == 10]) == 9)
        and show(len([t for t in OCT if t[0] == 10]) == 4)
        and show(len([t for t in APOS if t[0] == 7]) == 1)
        and show(len([t for t in APOS if t[0] == 8]) == 1)
        and show(len([t for t in APOS if t[0] == 10]) == 2)
    )


@theorem
def the_census_contains_every_row_note_129_lists():
    """Note 129 sec 4 lists the b = 0 rows, as (r, Lp, loss) with their order:
    (1, 0, 1) at N-1, (1, 2, 0) and (3, 0, 0) at N.  Note 129 sec 3 lists the b > 0 rows
    (r, b, Lp, k, loss) = (1, 1, -1, 1, 1), (2, 1, -1, 1, 0), (2, 2, -2, 2, 0), at orders
    read off (2).  Mapping the order to Delta = ord - 2p - 3j + 6 (with J0 + b = j + loss on
    these rows), the census EVEN/OCT contains each of them: (5,1,0,0,0,1,0,0), (6,1,0,2,0,0,0,0),
    (6,3,0,0,0,0,0,0) in EVEN and (8,1,1,-1,1,0,1,0,0), (7,2,1,-1,1,0,0,0,0),
    (10,2,2,-2,2,0,0,0,0) in OCT.  So the enumeration is bounded below by note 129's own
    surviving-row list; what is open is only which of the listed rows are genuinely live (the
    even-quadrupole ideal of note 129 sec 3 is the load-bearing assertion, and it fails for an
    odd octupole remaining tide)."""
    return (
        show((5, 1, 0, 0, 0, 1, 0, 0) in EVEN)
        and show((6, 1, 0, 2, 0, 0, 0, 0) in EVEN)
        and show((6, 3, 0, 0, 0, 0, 0, 0) in EVEN)
        and show((7, 2, 1, -1, 1, 0, 0, 0, 0) in OCT)
        and show((8, 1, 1, -1, 1, 0, 1, 0, 0) in OCT)
        and show((10, 2, 2, -2, 2, 0, 0, 0, 0) in OCT)
    )


# ---- 3. V2 and R7c --------------------------------------------------------------------------


@theorem
def v2_corrected_the_loss_zero_row_dies_and_the_loss_one_row_is_r7c():
    """r = 2, L = p, k = 0.  With loss = 0 the two tides split L = p, one lies strictly between
    (p-1)/2 and p, and the Legendre drop lowers the total angular degree below p; the initial
    component is zero mod p.  With loss = 1 the row costs exactly 7 and is R7c.  So the first
    pass's V2 (remove both loss values) was wrong; the row with loss = 1 is live."""
    return (
        show(2 * 0 + 2 * 2 + 3 * 0 + 3 * 0 + 0 == 4)
        and show(2 * 0 + 2 * 2 + 3 * 1 + 3 * 0 + 0 == 7)
        and show((7, 2, 0, 0, 0, 1, 0, 0) in EVEN)
        and show(len([t for t in EVEN if t[1] == 2 and t[3] == 0 and t[4] == 0 and t[5] == 0]) == 0)
    )


@theorem
def r7c_enters_at_order_N_plus_one_and_is_killed_at_index_j_plus_one():
    """R7c has Delta = 7 relative to j (x = 0, ord = N(j)+1).  The same row relative to j+1 has
    x' = x - 1 = -1, so it is killed by the factor p^(j+1) and does not appear in the index-(j+1)
    leading equation.  This reconciles note 129's budget (Delta <= 6 at index j) with the
    existence of R7c: it is one order above the note-129 truncation at index j."""
    D, kappa = unknown("D"), unknown("kappa")
    with given(D == 7, kappa == D - 6, example=[D == 7, kappa == 1]):
        return show(kappa == 1) and show(1 - 1 == 0) and show(0 - 1 == -1)


# ---- 4. V4 from the same recursion ----------------------------------------------------------
# The two counting theorems are the ones of leaf r3-k9-uc-ub-v4-outer-bracket-rule, restated so
# that V4 is proved from the recursion in this file rather than quoted.


@theorem
def extra_bracket_count_is_at_least_the_fB_leaves_inside_the_initial_term():
    """Leaves: Ji (f B inside T_init), Jz (f B inside the Z0 factors used after divisions),
    Jr (other f B), bz/br (tides in those Z0 factors / elsewhere).  The recursion gives one Z0
    factor per division, and each holds an f B or a tide, so Jz + bz >= n_div >= j + loss.
    With J0 = Ji + Jz + Jr, b = bz + br and x = J0 + b - (j+loss), x >= Ji."""
    Ji, Jz, Jr, bz, br, nd, jl = (unknown(s) for s in ("Ji", "Jz", "Jr", "bz", "br", "nd", "jl"))
    with given(
        Ji >= 0,
        Jz >= 0,
        Jr >= 0,
        bz >= 0,
        br >= 0,
        Jz + bz >= nd,
        nd >= jl,
        example=[Ji == 0, Jz == 1, Jr == 0, bz == 0, br == 0, nd == 1, jl == 1],
    ):
        x = (Ji + Jz + Jr) + (bz + br) - jl
        return show(x >= Ji)


@theorem
def x_zero_forces_no_fB_leaf_inside_the_initial_term():
    """The same with x = 0: Ji = 0 and Jr + br = 0."""
    Ji, Jz, Jr, bz, br, nd, jl = (unknown(s) for s in ("Ji", "Jz", "Jr", "bz", "br", "nd", "jl"))
    with given(
        Ji >= 0,
        Jz >= 0,
        Jr >= 0,
        bz >= 0,
        br >= 0,
        Jz + bz >= nd,
        nd >= jl,
        (Ji + Jz + Jr) + (bz + br) - jl == 0,
        example=[Ji == 0, Jz == 1, Jr == 0, bz == 0, br == 0, nd == 1, jl == 1],
    ):
        return show(Ji == 0) and show(Jr + br == 0)


@theorem
def outer_bracket_of_two_velocity_free_functions_is_zero():
    """{F,G}_o = sum_i (dF/dY_i dG/dV_i - dF/dV_i dG/dY_i).  If neither depends on V, every
    summand has a zero factor (the algebra of the Jacobi split is in the V4 leaf, sec 3.1)."""
    fy1, fy2, fy3, gy1, gy2, gy3 = (unknown(s) for s in ("fy1", "fy2", "fy3", "gy1", "gy2", "gy3"))
    fv1, fv2, fv3, gv1, gv2, gv3 = (unknown(s) for s in ("fv1", "fv2", "fv3", "gv1", "gv2", "gv3"))
    with given(
        fv1 == 0,
        fv2 == 0,
        fv3 == 0,
        gv1 == 0,
        gv2 == 0,
        gv3 == 0,
        example=[
            fy1 == 1,
            fy2 == 2,
            fy3 == 3,
            gy1 == 4,
            gy2 == 5,
            gy3 == 6,
            fv1 == 0,
            fv2 == 0,
            fv3 == 0,
            gv1 == 0,
            gv2 == 0,
            gv3 == 0,
        ],
    ):
        bracket = fy1 * gv1 - fv1 * gy1 + fy2 * gv2 - fv2 * gy2 + fy3 * gv3 - fv3 * gy3
        return show(bracket == 0)


# ---- 5. the scalar kind of each row ---------------------------------------------------------
# Fixed scalars: D = 3c M_(p+2)/4 (note 129 sec 4) and the order-ten unit -c M_(p+4), with
# M_(p+4) = alpha gamma (alpha^2-gamma^2)(alpha^2+gamma^2) mod p (nonzero for alpha != gamma).
# The mean octupole carries M_3 = alpha gamma (alpha^2-gamma^2), also fixed and nonzero.
# Unknown: the r = 3 and r = 5 tide coefficients, the octupole coefficients, c7/p, M_p/p^2.


@theorem
def mass_moment_identities_are_algebra():
    """M_(p+4) = alpha(-gamma)^(p+4) + gamma alpha^(p+4) = alpha gamma (alpha^2-gamma^2)
    (alpha^2+gamma^2) by Fermat (exponents reduce mod p-1); M_3 = alpha(-gamma)^3 + gamma
    alpha^3 = alpha gamma (alpha^2-gamma^2).  Checked as the integer polynomial identities in
    alpha, gamma that remain after the reduction."""
    al, ga = unknown("alpha"), unknown("gamma")
    return show(al * (-ga) ** 3 + ga * al**3 == al * ga * (al**2 - ga**2)) and show(
        al * (-ga) ** 5 + ga * al**5 == al * ga * (al**2 - ga**2) * (al**2 + ga**2)
    )


# ---- 6. what is not shown -------------------------------------------------------------------


@theorem
def the_two_remaining_tide_rows_are_not_killed():
    """At Delta 10 the census admits two b = 2 rows that no earlier enumerator listed:
    (r=2, b=2, L=p-1, Z3+Z2, k_e=1, loss 0) and (r=2, b=2, L=p-2, two Z3, k_e=2, loss 0).
    The first is plausibly dead by the vanishing of the Z2 bracket at e = 0 (evenness, the
    tilt bracket of two functions of k.Y, and the lambda derivative costing p), but that is not
    written out.  The second has a FIXED nonzero scalar (M_3)^2 and its pole at u = +-i is not
    computed; if the pole is at least 9 it sits in the same x = 0 layer as Q10 and changes the
    order-ten obstruction."""
    return sorry(
        "kill or compute the two b = 2 octupole rows at Delta 10: (2,2,L=p-1,Z3+Z2,k_e=1) and "
        "(2,2,L=p-2,2Z3,k_e=2); for the second compute its pole at u=+-i and its fixed scalar"
    )


@theorem
def the_tilt_rows_at_L_equal_p_plus_two_are_not_pole_counted():
    """The k = 1 tilt row (r=1, b=1, L=p+2, k=1, loss 0) at Delta 9, and its d = 1 companion at
    Delta 10, are live (order-ten leaf sec 5.1) but their poles at u = +-i are not computed.
    The leaf's own alive_a0 removes every k != 0, so these rows are absent from its census."""
    return sorry(
        "pole order at u=+-i of (1,1,L=p+2,k=1,loss 0) at Delta 9 and its d=1 companion at Delta 10"
    )


@theorem
def the_a_positive_pole_shapes_are_not_computed():
    """The four a > 0 rows are enumerated and costed, but their poles at u = +-i and their
    behaviour at the zeros of G and F are not computed.  Note 130 sec 2 gives A_a = R^(2a-2)/G^a
    (regular at u = +-i for a = 1) and B_a = B0(R^(2a-1)/G^a) (a simple pole there for a = 1);
    the a = 2 row R^2/G^2 is a double pole at the zeros of G, not at u = +-i."""
    return sorry(
        "poles at u=+-i and branch behaviour of the a > 0 rows (Delta 7, 8, 10) at the zeros of "
        "G and F; the s^3 band shifts their differences by 2a"
    )


@theorem
def arc_variations_are_not_meromorphic_yet():
    """Arc variations of the lower rows are not new row data: a datum-differentiation along the
    algebraic arc keeps the row's (r, b, Lp, loss, x, d) and its t-degree, and multiplies the
    time function by a derivative.  Their meromorphy at the zeros of G and F, and the assembly
    of all rows into one analytic identity in (t, T), are not written out (gap G2 of the
    order-seven leaf, join 6 there)."""
    return sorry(
        "arc variations of the rows of Delta <= 9 are meromorphic at the zeros of G and F, and "
        "all rows assemble into one analytic identity in (t, T)"
    )


@theorem
def v4_reads_are_joins():
    """V4 is proved from the recursion here, but the recursion itself (R1, R2) and the chart and
    row functions (R4, R5) are read from notes 129 and 187.  These are joins made by reading."""
    return sorry(
        "R1 and R2 (note 129 sec 2 to 4), R4 (note 129 sec 7 row two), R5 (note 187 sec 2), and "
        "J5 (the remaining-tide surcharge): the series, the counts, the a > 0 row functions, the "
        "chart and the surcharge are read, not re-derived"
    )


# Prints:
#
#     even rows at Delta <= 10: 1, 2, 1, 5, 7, 9 by Delta = 5, 6, 7, 8, 9, 10
#     octupole rows at Delta <= 10: 0, 0, 0, 1, 1, 2, 4
#     a > 0 rows at Delta <= 10: (7, 2, 1), (8, 1, 1), (10, 2, 1, x=1), (10, 2, 2)
#     residual b = 2 rows at Delta 10: (2,2,-1,Z3+Z2) and (2,2,-2,2Z3)
#
@main
def report():
    print("even rows at Delta <= 10:", [len([t for t in EVEN if t[0] == d]) for d in range(5, 11)])
    print(
        "octupole rows at Delta <= 10:", [len([t for t in OCT if t[0] == d]) for d in range(4, 11)]
    )
    print("a > 0 rows at Delta <= 10:", len(APOS))
    print("residual b = 2 rows at Delta 10:", [t for t in OCT if t[0] == 10 and t[2] == 2])
