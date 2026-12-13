"""h4-k9-uc-row-universe-complete.chem.py -- the row census, its proved caps, and the filtration.

Serves k9-uc (U_b). Exact integer arithmetic only; no float literal and no float run.

The lemma asks for a finite, exhaustive census of every contribution to the note-129 Neumann
recursion for the apsidal identity, with its counting offset Delta and t-degree, that provably
includes the odd mean-octupole family Z3 and the tilt rows at L = p+2, proves no surviving class
is missing, fixes V1 and settles the V2/R7c loss dispute, and states the level filtration that
separates the t-degree from the p-adic digit.

What this pass adds over the earlier one on the same node:

  * **The enumeration caps are proved, not observed.** Note 129 sec 2 gives Lp >= -(b+a). With
    every other term of Delta nonnegative this forces b + 3a + 2r <= Delta, and hence e <= Delta,
    3x <= Delta, r <= Delta/2, a <= Delta/3. The loop bounds below are exactly these proved
    bounds at Delta <= 10 (r <= 5, a <= 3, b <= 10, e <= 10, x <= 3), so `universe` is exhaustive
    by construction. The second repair pass below adds an independent wider-box enumeration as a
    check. (The earlier leaf only *observed* that its caps were not reached.)

  * **loss is 0 or 1.** Note 129 sec 2: "If an extra factor p divides the initial component, write
    loss = 1, otherwise use zero." So loss in {0,1}. The earlier leaf enumerated loss <= 3, which
    put six spurious rows in Delta 8, 9, 10 and inflated the census to 665. The census is 659.

  * **The census is the exact solution set of the declared system**, sound (every row satisfies
    the constraints) and exhaustive for the system (the caps are the derived bounds, and the
    wider-box check below confirms no constrained tuple is cut).

  * **The two named families are located as candidate rows.** The odd mean-octupole family Z3 is
    the rows with e = 2 and k_e >= 1 (the mean octupole is odd in e and acts through d/de): 87
    rows, jet degrees 1..6. The tilt rows at L = p+2 are exactly TILT9 and TILT10. Genuineness of
    these rows as terms of the series is open (see the second repair pass below).

  * **The obstruction is made precise** (markdown sec 7): coverage is the read S1-S3 of the notes
    (the tree-model counting of leaf r3-k9-uc-ub-v4-outer-bracket-rule); survivor identification is
    a p-dependent scalar question, open in three round-3 leaves. Neither is finite arithmetic, so
    the lemma is not closeable here. No program assertion below rests on either.

  * **Second repair pass.** Four corrections, none of them a weakening of the finite claim:
    (i) The box is now checked against the declared system from a deliberately wider box
    (`declared_system_rows`): every tuple satisfying the declared constraints with Delta <= 10 is
    in `universe`, machine-checked, so exhaustiveness for the system does not rest on the
    attained maxima. Exhaustiveness over *contributions* is still the read S1-S3, unchanged.
    (ii) The named families (Z3, the tilt rows, R7c, Q10) are candidate DATA rows of the census.
    Whether each is a genuine term of the note-129 series is not decided here; it rests on the
    open round-3 leaves listed in markdown sec 7 and is not claimed.
    (iii) The level arithmetic (t-degree against the truncation N(j)+3m) is proved. Calling the
    row the m-th p-adic digit also needs p^j J to be p-integral through order N(j)+s; note 129
    sec 4 gives integrality only through N(j), so that label is a conditional reading, stated in
    markdown sec 5, not a theorem.
    (iv) The extension of note 74 sec 3's parity (stated there only for k = 0) to k_e > 0 is a
    hand join. The census without it is 1203 rows at Delta <= 10 (69 at Delta <= 6); the 544
    excluded rows are reported, so what the parity join costs is explicit.

Joins made by reading (no program here checks them; the markdown names the exact sections):
  R1 Note 129 sec 1-5, 7 (read in full): the series chi = delta^-1[(1-M) H1 + {Z0, chi}],
     f J = Z0 + M H1 - {Z0, chi}; the counts r, L, k = k_e + k_n, b, J0, d, loss in {0,1}; the
     budget J0 + b >= j + loss and 2L+2r+6b+3J0+d+5a <= 2p+6+3j = N(j); the sec-4 rows (3),(4);
     sec 3 "All must be quadrupoles" and the ideal; sec 5 the lifting; sec 7 the s^3 rows.
  R2 Note 74 sec 3-4 (read): the frequency bound |h| <= L+k with the k=0 parity h = L mod 2, and
     the reversal (q,u) -> (-q,-u); the exact t-degree d = 2L1 + 2n1 + 3j + delta; k <= b1. The
     note states the parity only for k = 0; the extension to k_e > 0 used below is a hand join
     (the sign calculation of markdown sec 2), not read from the note.
  R3 Note 130 sec 1-2 (read): the s^(2+lambda) budget and the a > 0 rows at 5+lambda a, 4+lambda a.
  R4 Note 187 sec 1-4 (read): the apsidal chart, the determinant 8i nl(n^2-l^2), the window
     "a first order strictly below six above 2p+3j".
  R5 Leaf r3-k9-uc-ub-lucas-drop-J3-proof (read): P_l = P_(p-1-l) mod p for every odd prime.
  R6 Leaf r3-k9-uc-ub-v4-outer-bracket-rule (read): V4 (b = 0, x = 0, d > 0 vanishes), and its
     tree-model counting S1 to S3, which is what makes the budget a necessary condition.
  R7 Leaf r3-k9-uc-ub-order-ten-row-J5 (read): Q10 at t-degree N(j)+4; Z3 odd in e; the live tilt
     row at L = p+2, k = 1; the level-shift N(j)+4 = N(j+1)+1.
  R8 Leaves r2-g6b-order-seven-row, r2-g6b-ub-seventh-pole-nonvanishing,
     r3-k9-uc-ub-order-eight-nine-rows (read): R7a, R7b, R7c, O7 and the order-eight/nine rows.
     Their genuineness results are open (their sorries), so the rows they name enter the census
     only as candidate data tuples here.
  R9 (join, unproven here) Note 129 sec 4 states p^j J is integral through order N(j) and vanishes
     mod p below N-1. The digit reading of a Delta = 6+s row (markdown sec 5) also needs p^j J
     p-integral through N(j)+s. That is not in the note and is not proved here, so the digit
     label is conditional, not a theorem.
  R10 (hand extension) Note 129 sec 2 writes the remaining-tide cost as 6b, i.e. counts each
     remaining tide as a quadrupole (its sec 3 later argues this is forced in the cases it treats).
     The census uses the general cost 6b+e, e = 2 sum(l_i-2): note 74 sec 4's exact order
     2L1+2n1+3j+delta makes a tide of degree l cost 2l+2. This is a hand derivation from the
     note's counting, not a formula written in the note; it is what admits the octupole rows.

The parity P (join R2 extended to k > 0): L - p = k_e mod 2, with the tilt degree k_n excluded.
The reversal (q,u) -> (-q,-u) sends theta -> theta + pi, the eccentricity vector e to -e (odd)
and the normal n = q x u to itself (even). Matching the two signs of sigma(f(e,n) e^{i h theta})
at h = p gives p = L + k_e mod 2, i.e. Lp = k_e mod 2. This is the hand step behind the census's
parity; the program only records its row-level consequences. (Independently: eccentricity powers
shift the inner frequency by +-1 each, so k_e powers shift it by k_e mod 2; the inclination does
not shift it. This agrees.)
"""

from chemlean import *

# ---- 0. vocabulary ---------------------------------------------------------------------------


def delta_of(row):
    """Delta of a row from its data (the budget identity)."""
    _D, r, b, a, Lp, _ke, _kn, loss, x, d, e = row
    return 2 * Lp + 2 * r + 3 * b + 5 * a + 3 * loss + d + e + 3 * x


# ---- 1. the budget identity and the first-digit window --------------------------------------


@theorem
def delta_is_the_offset_of_the_t_degree_from_N():
    """With J0 = j + loss + x - b (x >= 0 the excess of f B brackets over j + loss),
    ord = 2L + 2r + 6b + 3 J0 + d + 5a + e = 2p + 3j + Delta,
    Delta = 2(L-p) + 2r + 3b + 5a + 3loss + d + e + 3x, so ord - N(j) = Delta - 6 with
    N(j) = 2p + 6 + 3j."""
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
def a_first_digit_term_has_delta_at_most_six():
    """Note 129 sec 2: a contribution surviving multiplication by p^j and reduction (its coeff
    in p^j J nonzero mod p) needs 2L+2r+6b+3J0+d+5a+e <= 2p+6+3j. With ord = 2p+3j+Delta this
    is Delta <= 6, the same at every level j: the first-digit window."""
    L, r, b, J0, d, a, e, j, p = (
        unknown(s) for s in ("L", "r", "b", "J0", "d", "a", "e", "j", "p")
    )
    with given(
        2 * L + 2 * r + 6 * b + 3 * J0 + d + 5 * a + e <= 2 * p + 6 + 3 * j,
        example=[L == 13, r == 1, b == 0, J0 == 1, d == 0, a == 0, e == 0, j == 1, p == 11],
    ):
        Delta = 2 * (L - p) + 2 * r + 3 * b + 5 * a + 3 * (J0 + b - j) + d + e
        return show(Delta <= 6) and show(
            Delta == 2 * L + 2 * r + 6 * b + 3 * J0 + d + 5 * a + e - 2 * p - 3 * j
        )


# ---- 2. the proved caps: Delta bounds every coordinate ---------------------------------------


@theorem
def delta_bounds_every_coordinate():
    """The census caps are derived, not observed. Note 129 sec 2 has Lp >= -(k_e+k_n) and
    k_e+k_n <= b+a, so Lp >= -(b+a). Every other term of Delta is nonnegative. Hence

        Delta = 2Lp+2r+3b+5a+3loss+d+e+3x >= (b+3a+2r) + (3loss+d+e+3x) >= b+3a+2r,

    so b+3a+2r <= Delta, and with b, a, loss, d, e, x >= 0 also e <= Delta, 3x <= Delta,
    2r <= Delta, 3a <= Delta, b <= Delta. At Delta <= 10 this is r <= 5, a <= 3, b <= 10,
    e <= 10, x <= 3 -- exactly the loop bounds of `universe`. So the enumeration is
    exhaustive by construction."""
    Lp, r, b, a, loss, d, e, x, D = (
        unknown(s) for s in ("Lp", "r", "b", "a", "loss", "d", "e", "x", "D")
    )
    with given(
        2 * Lp + 2 * r + 3 * b + 5 * a + 3 * loss + d + e + 3 * x <= D,
        Lp >= -(b + a),
        a >= 0,
        b >= 0,
        r >= 0,
        loss >= 0,
        d >= 0,
        e >= 0,
        x >= 0,
        example=[Lp == 0, r == 1, b == 0, a == 0, loss == 0, d == 0, e == 0, x == 0, D == 6],
    ):
        return (
            show(b + 3 * a + 2 * r <= D)
            and show(2 * r <= D)
            and show(3 * a <= D)
            and show(b <= D)
            and show(e <= D)
            and show(3 * x <= D)
            and show(3 * loss <= D)
        )


assert 2 * 5 <= 10 and 3 * 3 <= 10  # the caps at Delta <= 10 are r <= 5, a <= 3


# ---- 3. the level filtration: t-degree against p-adic digit ---------------------------------


@theorem
def a_term_of_offset_delta_sits_s_digits_above_N():
    """A term of its own level j has t-degree ord = 2p + 3j + Delta = N(j) + (Delta - 6). Write
    s = Delta - 6 >= 0. The truncation at level j + m is N(j+m) = N(j) + 3m. So the term lies
    inside that truncation exactly when s <= 3m, and the least such m is ceil(s/3). This is the
    PROVED content: the t-degree/truncation arithmetic. NOT proved here is the reading that the
    row is then the m-th higher p-adic digit of the level-(j+m) equation. That needs p^j J to be
    p-integral through order N(j)+s, whereas note 129 sec 4 gives integrality only through N(j);
    at ord = N(j)+s > N(j) the coefficient of p^j J may carry a p in the denominator, so the
    digit label is conditional on that unproved integrality (join R9, markdown sec 5). Delta
    7, 8, 9 have m = 1 and Delta 10 has m = 2 in this t-degree arithmetic."""
    j, m, D, p = (unknown(s) for s in ("j", "m", "D", "p"))
    with given(D >= 6, 3 * m >= D - 6, example=[j == 1, m == 1, D == 7, p == 11]):
        order = 2 * p + 3 * j + D
        Njm = 2 * p + 3 * (j + m) + 6
        return (
            show(order == (2 * p + 6 + 3 * j) + (D - 6))
            and show(order <= Njm)
            and show(2 * p + 3 * (j + m) + 6 == (2 * p + 6 + 3 * j) + 3 * m)
        )


@theorem
def the_least_level_is_ceiling_s_over_three():
    """The first level j + m at which a term of offset Delta = 6 + s lies inside the truncation
    is m = ceil(s/3). Delta 7,8,9 -> m = 1; Delta 10 -> m = 2. This is the level arithmetic."""
    return (
        show((7 - 6) <= 3 * 1)
        and show((8 - 6) <= 3 * 1)
        and show((9 - 6) <= 3 * 1)
        and show((10 - 6) <= 3 * 2)
        and show((10 - 6) > 3 * 1)
        and show((7 - 6) > 3 * 0)
        and show((12 - 6) <= 3 * 2)
        and show((13 - 6) > 3 * 2)
    )


# ---- 4. the exhaustive finite enumeration at Delta <= 10 -------------------------------------


def universe(Dmax=10, parity=True):
    """All row data (Delta, r, b, a, Lp, k_e, k_n, loss, x, d, e) with
      r >= 1 initial tides, b >= 0 remaining tides;
      a >= 0 Taylor degree, Lp = L - p, k_e, k_n >= 0 jet degrees, x >= 0, d >= 0;
      e = 2 sum(l_i - 2) >= 0 even is the surcharge of the remaining tides above quadrupoles,
        and e > 0 requires b >= 1;
      k_e + k_n <= b + a, Lp >= -(k_e + k_n) (note 129 sec 2);
      Lp = k_e mod 2 (parity P, from the reversal symmetry; a hand join, see R2);
      0 <= loss <= 1 (note 129 sec 2: "write loss = 1, otherwise use zero");
      0 <= d <= r + b - 1 (note 129 sec 2);
      Delta = 2Lp + 2r + 3b + 5a + 3loss + d + e + 3x <= Dmax.
    By `delta_bounds_every_coordinate` every coordinate stays inside the loop bounds
    (r <= 5, a <= 3, b <= 10, e <= 10, x <= 3, loss <= 1), so the enumeration is exhaustive
    in the window. With parity=False the parity condition is dropped; that variant is used only
    to report what the parity join (R2) removes, and is not the census."""
    out = set()
    for Delta in range(0, Dmax + 1):
        for r in range(1, 6):  # 2r <= Delta <= 10
            for b in range(0, 11):  # b <= Delta <= 10
                for a in range(0, 4):  # 3a <= Delta <= 10
                    for loss in range(0, 2):  # loss in {0,1}
                        for x in range(0, 4):  # 3x <= Delta <= 10
                            for e in range(0, 11, 2):  # e <= Delta <= 10, e even
                                if b == 0 and e > 0:
                                    continue
                                for d in range(0, r + b):  # 0 <= d <= r+b-1
                                    num = Delta - 2 * r - 3 * b - 5 * a - 3 * loss - d - 3 * x - e
                                    if num % 2:
                                        continue
                                    Lp = num // 2
                                    if Lp < -(b + a):
                                        continue
                                    for ke in range(0, b + a + 1):
                                        if parity and (Lp - ke) % 2:
                                            continue
                                        for kn in range(0, b + a + 1 - ke):
                                            if ke + kn < max(0, -Lp):
                                                continue
                                            out.add((Delta, r, b, a, Lp, ke, kn, loss, x, d, e))
    return out


def declared_system_rows(Dmax=10):
    """The declared constraint system enumerated over a box deliberately WIDER than the derived
    caps: r 1..7 (> 5), b 0..12 (> 10), a 0..5 (> 3), x 0..4 (> 3), e 0..12 (> 10), loss 0..1,
    d 0..r+b-1. No cap from `delta_bounds_every_coordinate` is used as a loop bound; the only
    early filter is Lp >= -(b+a), which follows from the declared Lp >= -(k_e+k_n), k_e+k_n <= b+a.
    If this set equals `universe(Dmax)` then the census box cuts no solution of the declared
    system: exhaustiveness for the system is checked, not argued from attained maxima. What is
    still a read is that the declared system is the system of the note-129 series (S1-S3)."""
    out = set()
    for Delta in range(0, Dmax + 1):
        for r in range(1, 8):
            for b in range(0, 13):
                for a in range(0, 6):
                    for loss in range(0, 2):
                        for x in range(0, 5):
                            for e in range(0, 13, 2):
                                if b == 0 and e > 0:
                                    continue
                                for d in range(0, r + b):
                                    num = Delta - 2 * r - 3 * b - 5 * a - 3 * loss - d - 3 * x - e
                                    if num % 2:
                                        continue
                                    if num < -2 * (b + a):  # Lp >= -(b+a), a declared consequence
                                        continue
                                    Lp = num // 2
                                    for ke in range(0, b + a + 1):
                                        if (Lp - ke) % 2:  # parity P
                                            continue
                                        for kn in range(0, b + a + 1 - ke):
                                            if ke + kn < max(0, -Lp):
                                                continue
                                            out.add((Delta, r, b, a, Lp, ke, kn, loss, x, d, e))
    return out


U6 = universe(6)
U10 = universe(10)
U6_NO_PARITY = universe(6, parity=False)
U10_NO_PARITY = universe(10, parity=False)
D6 = declared_system_rows(6)
D10 = declared_system_rows(10)

DOMAIN_COUNTS_6 = [len([t for t in U6 if t[0] == D]) for D in range(0, 7)]
DOMAIN_COUNTS_10 = [len([t for t in U10 if t[0] == D]) for D in range(0, 11)]
assert DOMAIN_COUNTS_6 == [0, 0, 1, 1, 4, 12, 23]
assert len(U6) == 41
assert DOMAIN_COUNTS_10 == [0, 0, 1, 1, 4, 12, 23, 47, 97, 170, 304]
assert len(U10) == 659
assert max(t[7] for t in U10) == 1  # loss is 0 or 1 in the census
assert all(delta_of(t) == t[0] for t in U10)

# The box check against the declared system: wider loops, no derived cap used as a bound.
assert D6 == U6
assert D10 == U10

# What the parity join (R2) removes. U*_NO_PARITY is a diagnostic, not the census.
PARITY_EXCLUDED_10 = sorted(U10_NO_PARITY - U10)
PARITY_EXCLUDED_6 = sorted(U6_NO_PARITY - U6)
assert len(U10_NO_PARITY) == 1203
assert len(U6_NO_PARITY) == 69
assert len(PARITY_EXCLUDED_10) == 544
assert len(PARITY_EXCLUDED_6) == 28
assert [len([t for t in PARITY_EXCLUDED_10 if t[0] == D]) for D in range(0, 11)] == [
    0,
    0,
    0,
    1,
    3,
    7,
    17,
    39,
    76,
    141,
    260,
]


@theorem
def the_delta_ten_enumeration_is_complete():
    """The census at Delta <= 10 is a finite set U10 of 659 rows, by Delta 0..10
    [0, 0, 1, 1, 4, 12, 23, 47, 97, 170, 304]. Each row carries the budget identity; the largest
    coordinates (r = 5, b = 8, a = 2, loss = 1, x = 2, d = 4, e = 6, k_e + k_n = 8) lie within
    the proved bounds of `delta_bounds_every_coordinate`: r = 5 attains r <= 5, d = 4 attains
    d = r+b-1 (at r = 1, b = 4) and k_e + k_n = 8 attains b+a = 8, while b, a, x, e are strictly
    inside. This is the finite domain the lemma asks for. Exhaustiveness for the DECLARED system
    is checked in `the_box_contains_every_solution_of_the_declared_system`; exhaustiveness over
    the note-129 contributions is the read S1-S3 (markdown sec 7), not a finite statement. (The
    earlier 665 differs by six rows with loss = 2, which note 129 sec 2 forbids; they sat at
    Delta 8, 9, 10.)"""
    return (
        show(len(U10) == 659)
        and show(
            [len([t for t in U10 if t[0] == D]) for D in range(0, 11)]
            == [0, 0, 1, 1, 4, 12, 23, 47, 97, 170, 304]
        )
        and show(max(t[1] for t in U10) == 5)
        and show(max(t[2] for t in U10) == 8)
        and show(max(t[3] for t in U10) == 2)
        and show(max(t[7] for t in U10) == 1)
        and show(max(t[8] for t in U10) == 2)
        and show(max(t[9] for t in U10) == 4)
        and show(max(t[10] for t in U10) == 6)
        and show(max(t[5] + t[6] for t in U10) == 8)
        and show(
            all(
                (2 * t[4] + 2 * t[1] + 3 * t[2] + 5 * t[3] + 3 * t[7] + t[9] + t[10] + 3 * t[8])
                == t[0]
                for t in U10
            )
        )
        and show(len([t for t in U10 if t[0] == 7]) == 47)
    )


@theorem
def the_box_contains_every_solution_of_the_declared_system():
    """The caps are not a generous margin: `declared_system_rows` enumerates the same constraints
    over a deliberately wider box (r <= 7, b <= 12, a <= 5, x <= 4, e <= 12, without using any
    derived cap as a loop bound) and returns exactly U10 (and exactly U6 at Delta <= 6). So the
    census box cuts no tuple of the declared system: U10 is the exact solution set of the
    constraints, checked. What remains a read is that the declared constraints are the complete
    necessary conditions of the note-129 series (S1-S3, joins R1, R2); no finite check can supply
    that."""
    return (
        show(D10 == U10)
        and show(D6 == U6)
        and show(len(D10) == 659)
        and show([len([t for t in D10 if t[0] == D]) for D in range(0, 11)] == DOMAIN_COUNTS_10)
    )


@theorem
def every_row_satisfies_the_counting_constraints_and_each_bound_holds():
    """Soundness and the proved caps. Each enumerated row has the necessary conditions of note 129
    sec 2 read with P: k_e + k_n <= b + a, Lp >= -(k_e + k_n), Lp = k_e mod 2, 0 <= loss <= 1,
    0 <= d <= r+b-1, e even with e > 0 only for b >= 1, and the budget identity. Conversely,
    every tuple satisfying those constraints and Delta <= 10 lies in U10 by the proved caps and
    by the wider-box check above, so U10 is the exact solution set of the declared system."""
    return (
        show(all(t[5] + t[6] <= t[2] + t[3] for t in U10))
        and show(all(t[4] >= -(t[5] + t[6]) for t in U10))
        and show(all((t[4] - t[5]) % 2 == 0 for t in U10))
        and show(all(0 <= t[7] <= 1 for t in U10))
        and show(all(0 <= t[9] <= t[1] + t[2] - 1 for t in U10))
        and show(all(t[10] % 2 == 0 for t in U10))
        and show(all(not (t[2] == 0 and t[10] > 0) for t in U10))
        and show(all(t[1] <= 5 and t[3] <= 3 and t[2] <= 10 and t[10] <= 10 for t in U10))
    )


@theorem
def the_parity_join_removes_rows():
    """Note 74 sec 3 states the parity h = L mod 2 only for k = 0. The census uses the extension
    Lp = k_e mod 2 for k_e > 0 derived by hand in markdown sec 2 (join R2); no program here
    proves it. Dropping the extension gives 1203 rows at Delta <= 10 (69 at Delta <= 6), 544
    more, by Delta [0, 0, 0, 1, 3, 7, 17, 39, 76, 141, 260]. Those 544 are excluded from the
    census by the join alone: if the extension is wrong they are genuine candidates and must be
    put back; if it is right they are not terms of the series. This records the exact exposure of
    the parity join rather than hiding it inside the box."""
    return (
        show(len(U10_NO_PARITY) == 1203)
        and show(len(U6_NO_PARITY) == 69)
        and show(len(PARITY_EXCLUDED_10) == 544)
        and show(len(PARITY_EXCLUDED_6) == 28)
        and show(
            [len([t for t in PARITY_EXCLUDED_10 if t[0] == D]) for D in range(0, 11)]
            == [0, 0, 0, 1, 3, 7, 17, 39, 76, 141, 260]
        )
        and show(all((t[4] - t[5]) % 2 == 1 for t in PARITY_EXCLUDED_10))
    )


# ---- 5. the two named inclusions, sharpened --------------------------------------------------

# The odd mean-octupole family Z3: one octupole, acting through d/de, so e = 2 AND k_e >= 1.
THE_Z3_FAMILY = sorted(t for t in U10 if t[10] == 2 and t[5] >= 1)
THE_OCTUPOLE_ROWS = sorted(t for t in U10 if t[10] == 2)
THE_TILT_ROWS = sorted(t for t in U10 if t[6] >= 1)

Z3_MIN = (5, 1, 1, 0, -1, 1, 0, 0, 0, 0, 2)  # cheapest Z3 row: Delta 5, r 1, b 1, L p-1, k_e 1
O7 = (7, 2, 1, 0, -1, 1, 0, 0, 0, 0, 2)  # Z3 row at Delta 7: r 2, b 1, L p-1, k_e 1
TILT9 = (9, 1, 1, 0, 2, 0, 1, 0, 0, 0, 0)  # L = p+2, pure tilt k_n 1, after one B0
TILT10 = (10, 1, 1, 0, 2, 0, 1, 0, 0, 1, 0)  # its d = 1 companion
TWO_Z3 = (10, 2, 2, 0, -2, 2, 0, 0, 0, 0, 4)  # two Z3, the e = 4 row
R7C = (7, 2, 0, 0, 0, 0, 0, 1, 0, 0, 0)  # r 2, L p, k 0, loss 1
R7X = (7, 3, 0, 0, 0, 0, 0, 0, 0, 1, 0)  # r 3, L p, b 0, x 0, d 1 (needs V4)
Q10 = (10, 1, 0, 0, 4, 0, 0, 0, 0, 0, 0)  # the order-ten single tide, L p+4

assert all(t in U10 for t in (Z3_MIN, O7, TILT9, TILT10, TWO_Z3, R7C, R7X, Q10))
assert [t for t in THE_TILT_ROWS if t[4] == 2] == [TILT9, TILT10]
assert len(THE_Z3_FAMILY) == 87
assert len(THE_OCTUPOLE_ROWS) == 126
assert len(THE_TILT_ROWS) == 334
assert sorted(set(t[5] + t[6] for t in THE_Z3_FAMILY)) == [1, 2, 3, 4, 5, 6]
assert O7 in THE_Z3_FAMILY
assert min(t[0] for t in THE_Z3_FAMILY) == 5  # Z3_MIN is the cheapest member


@theorem
def the_lemma_s_inclusions_are_in_the_census():
    """The odd mean-octupole family Z3 (one octupole, all jet degrees: the rows with e = 2 and
    k_e >= 1, 87 of them, from Delta 5 up to Delta 10) and the tilt rows (334 rows with k_n >= 1,
    including the L = p+2 rows TILT9, TILT10) are all present in the census as CANDIDATE DATA
    rows at Delta <= 10. So the earlier leaf's claim that they are "not contributions" is false.
    Whether each row is a genuine term of the Neumann series is NOT shown here: it rests on the
    open round-3 leaves (R7, R8; markdown sec 7). Z3 spans every jet degree 1..6. The four
    octupole rows inside Delta <= 6 die by the Legendre drop; the rest are higher-digit
    candidates."""
    return (
        show(O7 in U10)
        and show(TILT9 in U10)
        and show(TILT10 in U10)
        and show(TWO_Z3 in U10)
        and show(R7C in U10)
        and show(len(THE_Z3_FAMILY) == 87)
        and show(len(THE_TILT_ROWS) == 334)
        and show(len([t for t in U10 if t[10] > 0]) == 159)
        and show(len([t for t in THE_OCTUPOLE_ROWS if t[0] <= 6]) == 4)
        and show(min(t[0] for t in THE_Z3_FAMILY) == 5)
        and show(max(t[0] for t in THE_Z3_FAMILY) == 10)
        and show(len([t for t in THE_TILT_ROWS if t[4] == 2]) == 2)
    )


@theorem
def the_octupole_and_tilt_distributions_by_delta():
    """Distributions over Delta 0..10 of the octupole family (e = 2, 126 rows), the Z3 subfamily
    (e = 2, k_e >= 1, 87 rows) and the tilt rows (k_n >= 1, 334 rows)."""
    return (
        show(
            [len([t for t in THE_OCTUPOLE_ROWS if t[0] == D]) for D in range(0, 11)]
            == [0, 0, 0, 0, 0, 1, 3, 7, 18, 33, 64]
        )
        and show(
            [len([t for t in THE_Z3_FAMILY if t[0] == D]) for D in range(0, 11)]
            == [0, 0, 0, 0, 0, 1, 2, 4, 12, 24, 44]
        )
        and show(
            [len([t for t in THE_TILT_ROWS if t[0] == D]) for D in range(0, 11)]
            == [0, 0, 0, 0, 1, 3, 9, 20, 45, 88, 168]
        )
    )


# ---- 6. the first-digit survivors, V1, and V2/R7c --------------------------------------------


def forced_even(b, e):
    """True when the remaining-tide composition is forced to all even multipoles: e = 0 is b
    quadrupoles; b = 1 with e divisible by 4 is one even multipole 2 + e/2. For b >= 2 and e >= 4
    the composition is not forced. This is what V1's correction turns on."""
    return e == 0 or (b == 1 and e % 4 == 0)


def dead(row):
    """The first-digit death rules (Delta <= 6 only). A dead row is zero mod p in p^j J, so
    removing it cannot lose a first-digit row. Each rule is a hand step of R1 to R8. Not applied
    at Delta >= 7: those rows are higher p-adic digits, judged by the round-3 leaves."""
    D, r, b, a, Lp, ke, kn, loss, x, d, e = row
    if D > 6:
        return "unjudged"
    if r == 1 and Lp <= 0 and loss == 0:
        return "D1-drop"  # note 129 sec 3 + the Legendre drop (R5)
    if r == 2 and Lp == 0 and ke + kn == 0 and loss == 0:
        return "D2-drop"  # note 129 sec 3 + the drop
    if d > 0 and b == 0 and x == 0:
        return "D3-V4"  # V4 (R6)
    if e >= 2 and ke == 0:
        return "D8-odd-tide-no-e-jet"  # Z3 vanishes at e = 0 (R7)
    if a > 0:
        ok = (
            b == 0
            and Lp == -a
            and ke + kn == a
            and ((r == 1 and loss == 1) or (r == 2 and loss == 0))
        )
        if not ok:
            return "D9-a-positive-list"  # the complete a > 0 list (R3)
    if forced_even(b, e):
        if a == 0 and Lp < 0:
            return "D4-ideal"  # the mean-quadrupole ideal (note 129 sec 3)
        if a == 0 and Lp == 0 and ke >= 1:
            return "D5-e-jet-in-I"
        if a == 0 and Lp == 0 and kn >= 1 and e == 0:
            return "D5-tilt-vanishes"
        if a > 0 and b >= 1:
            return "D6-a-positive-ideal"
    return None


S6 = sorted(t for t in U6 if dead(t) is None)
ROW3 = (5, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0)  # (3): r 1, L p, loss 1, order N-1
R4A = (6, 1, 0, 0, 2, 0, 0, 0, 0, 0, 0)  # (4): r 1, L p+2, order N
R4B = (6, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0)  # (4): r 3, L p, order N
assert S6 == [ROW3, R4A, R4B]
assert all(t[10] == 0 for t in S6)
assert all(t[6] == 0 for t in S6)


@theorem
def v1_the_even_tide_rule_fails_outside_delta_six():
    """V1's correction is right outside Delta <= 6: there the odd-tide (octupole) rows exist
    (122 of them with e = 2 at Delta >= 7). Inside Delta <= 6 four octupole rows appear, and
    every one has r = 1, Lp <= 0, loss = 0: they die by the Legendre drop D1, not by an even-tide
    assumption. So the earlier leaf's reason ("at Delta <= 6 every remaining tide is a quadrupole")
    is false; its conclusion (no octupole among the first-digit survivors) is true for the other
    reason."""
    return (
        show(len([t for t in U6 if t[10] > 0]) == 4)
        and show(all(dead(t) == "D1-drop" for t in U6 if t[10] > 0))
        and show(all(t[1] == 1 and t[4] <= 0 and t[7] == 0 for t in U6 if t[10] > 0))
        and show(len(THE_OCTUPOLE_ROWS) == 126)
        and show(len([t for t in THE_OCTUPOLE_ROWS if t[0] >= 7]) == 122)
    )


@theorem
def v2_r7c_both_readings_are_consistent():
    """V2: r = 2, L = p, k = 0. loss = 0 gives an a = 0 row at Delta 4, inside the first-digit
    window, killed by the Legendre drop (D2). loss = 1 gives R7c at Delta 7, at t-degree
    2p+3j+7 = N(j)+1, so it is not a first-digit term (Delta <= 6). The order-seven leaf derives
    its time function B0(R^-2) = -4 a u R^-4, a pole of order 4; that leaf's own results are open
    (its sorries), so here R7c is recorded as a candidate second-digit row consistent with the
    order-seven reading, not as a proved live term. The rule that removed both loss values is
    right only for the first digit; whether R7c is nonzero mod p is the order-seven leaf's
    p-dependent question."""
    loss0 = (4, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0)
    return (
        show(loss0 in U6)
        and show(dead(loss0) == "D2-drop")
        and show(delta_of(R7C) == 7)
        and show(R7C in U10)
        and show(R7C not in U6)
        and show(2 * 0 + 2 * 2 + 3 * 1 == 7)
        and show((delta_of(R7C) - 6) == 1)
        and show(delta_of(R7C) <= 6 + 3 * 1)
    )


# ---- 7. the obstruction: what is not finite arithmetic ---------------------------------------

# Every Delta in 7..10 carries candidate rows (the census is nonempty there), but which of them
# survive is a p-dependent scalar question, not a function of the data tuple.
assert [len([t for t in U10 if t[0] == D]) for D in range(7, 11)] == [47, 97, 170, 304]


@theorem
def the_higher_digit_candidates_are_present_but_unjudged():
    """At each Delta 7..10 the census carries candidate rows, including the named second-digit
    rows R7a (vanishes by parity/drop), the tilt row R7b read with k_n = 1, R7c, R7x and O7 at
    Delta 7, and Q10 at Delta 10. The data tuple does NOT determine which are nonzero: the
    coefficient of a row is a p-dependent scalar (M_p/p, c7/p) that can vanish at selected primes,
    so survivor identification is not a function of the tuple. This is the precise obstruction
    (markdown sec 7); the census records the candidates and stops."""
    R7A = (7, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0)
    R7B_tilt = (7, 2, 1, 0, 0, 0, 1, 0, 0, 0, 0)
    R7B_ecc = (7, 2, 1, 0, 0, 1, 0, 0, 0, 0, 0)
    return (
        show(R7A in U10)
        and show(R7B_tilt in U10)
        and show(R7B_ecc not in U10)  # parity excludes the eccentricity reading of R7b
        and show(R7C in U10)
        and show(R7X in U10)
        and show(O7 in U10)
        and show(Q10 in U10)
        and show(len([t for t in U10 if t[0] == 7]) == 47)
        and show(delta_of(O7) == 7)
        and show(delta_of(Q10) == 10)
    )


# Prints:
#
#     census window Delta <= 6 (first digit): domain by Delta 0..6 [0, 0, 1, 1, 4, 12, 23]
#     first-digit survivors (Delta <= 6):
#         [(5, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0), (6, 1, 0, 0, 2, 0, 0, 0, 0, 0, 0),
#          (6, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0)]
#     census at Delta <= 10 (loss <= 1): domain by Delta 0..10
#         [0, 0, 1, 1, 4, 12, 23, 47, 97, 170, 304]  total 659
#     octupole rows (e = 2): 126; Z3 (e = 2, k_e >= 1): 87; tilt rows (k_n >= 1): 334
#     Z3 by Delta 0..10 [0, 0, 0, 0, 0, 1, 2, 4, 12, 24, 44]
#     tilt rows with L = p+2: 2
#     census without the parity join: Delta <= 10 1203  rows; excluded by parity 544
#     named rows Delta: [5, 7, 9, 10, 10, 7, 10, 7]
#
@main
def report():
    z3_by_delta = [len([t for t in THE_Z3_FAMILY if t[0] == D]) for D in range(0, 11)]
    tilt_lp2 = [t for t in THE_TILT_ROWS if t[4] == 2]
    print("census window Delta <= 6 (first digit): domain by Delta 0..6", DOMAIN_COUNTS_6)
    print("first-digit survivors (Delta <= 6):", S6)
    print(
        "census at Delta <= 10 (loss <= 1): domain by Delta 0..10",
        DOMAIN_COUNTS_10,
        " total",
        len(U10),
    )
    print(
        "octupole rows (e = 2):",
        len(THE_OCTUPOLE_ROWS),
        "; Z3 (e = 2, k_e >= 1):",
        len(THE_Z3_FAMILY),
        "; tilt rows (k_n >= 1):",
        len(THE_TILT_ROWS),
    )
    print("Z3 by Delta 0..10", z3_by_delta)
    print("tilt rows with L = p+2:", len(tilt_lp2))
    print(
        "census without the parity join: Delta <= 10",
        len(U10_NO_PARITY),
        " rows; excluded by parity",
        len(PARITY_EXCLUDED_10),
    )
    print("named rows Delta:", [t[0] for t in (Z3_MIN, O7, TILT9, TILT10, TWO_Z3, R7C, Q10, R7X)])
