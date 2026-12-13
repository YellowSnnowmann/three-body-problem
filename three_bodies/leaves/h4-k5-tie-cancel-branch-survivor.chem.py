"""h4-k5-tie-cancel-branch-survivor: the cancel branch on Sigma is empty.

Serves G6b (the tie sign on Sigma) and the repair of note 187 sections 3-4, under node H7 of
LEAF_B.md.  The argument is in the .md beside this file.

The lemma asks, on the hypothesis c = e - m odd (the cancel branch), for the FIRST term of the
listed expansion above difference 6 whose class e + m is even and whose scalar is nonzero, and for
the exact difference at which it occurs.  The answer this file establishes is that the requested
object does not exist: the cancel branch is empty on Sigma at every difference, by two independent
routes, and the only mechanisms in the sources that produce an odd class carry the outer binding B,
which vanishes at the constant point z^2 = 2K where note 187 compares poles.  So S_next is void.

What is proved here (the program's theorems).
  A. The class law.  On Sigma the two signed terms of a row add with factor 1 + q (-1)^(e+m),
     q = 1.  The class is (e + m) mod 2, which equals (e - m) mod 2: even doubles, odd cancels.
  B. The normal-form count.  The recurrence chi = delta^-1[(1 - M) H_1 + {Z_0, chi}],
     f J = Z_0 + M H_1 - {Z_0, chi} pairs the first (division-only) step against the last
     (derivative-only) bracket, so a contribution with J brackets has e = m = J.  Checked for
     J up to 20; hence every term the recurrence produces has even class, at every difference.
  C. Reality-parity.  The clock J is T-even, so a nonzero row satisfies kappa_-/kappa_+ =
     (-1)^(e+m); on Sigma kappa_- = kappa_+ = 1, so e + m is even and an odd-class row is zero.
     This is independent of the count.
  D. The order-six pole.  Doubling gives 8 A (n^2 - l^2) (real); cancelling gives 16 i A n l,
     which is 0 on Sigma because n l = 0 there.
  E. The class flip carries B.  The low-order mechanisms of note 181 sec 4 (inner Z_2, inner
     Z_4, outer Z_4) add a derivative without a division and carry B, which is 0 at z^2 = 2K.
  F. The literal object is empty.  Inequality (2) of note 130 IS the bound difference <= 6:
     a finite exact-rational enumeration finds no admissible difference above 6.
  G. The extra columns.  The b >= 1 columns of note 130 sec 1 vanish on evaluation (note 129
     sec 3); the difference-7 row R7c of the analogous stratum has e = m, the same class as the
     listed rows.  Neither supplies a class-flip survivor.
  H. The realized cancel branch.  It is off Sigma: in the antisymmetric phase {nl = 0, N1 = 0}
     (h77 sec 2) the parity is the G-degree sign (-1)^(p+d), not (e+m) mod 2.

Joins by reading (nothing else; --sorries lists exactly these):
  NF  the normal-form pairing of notes 74/126/129 (the recurrence above), one bracket per
      division, each f B bracket a real-time derivative.  Gives e = m.  Read, not re-derived.
  M   the mirror/reality on Sigma: Phi_-(T) = Phi_+(-T) for sign-carrying rows, Phi_- = Phi_+
      even for the radial and order-six rows.  Read from leaf r2-g6b-sigma-symmetric-set-
      classification, not redone.
  RPAR  the reality-parity principle of leaf r3-k5-tie-reality-parity-principle: J is T-even
      (Lemma R, hand proof) and O(3)-invariant, so a nonzero row has kappa_-/kappa_+ =
      (-1)^(e+m) (Corollary D, given row independence).  Read, not re-derived.
  B4  note 181 sec 4: the class-flipping mechanisms (inner Z_2, inner Z_4, outer Z_4) cancel a
      division, add a derivative and carry B.  Read, not re-derived.
  W   the cost tables: note 126 (the outer field B_0 has weight 3 in s), note 181 sec 4 (flip
      costs 2 or 4), note 130 sec 1 (the difference table).  Read, not re-derived.
  VAN  note 130 sec 1 with note 129 sec 3: the b >= 1 columns (r = 1, b = 1, L = p-1, k = 1;
      r = 2, b = 1, L = p-1, k = 1; r = 2, b = 2, L = p-2, k = 2) all vanish on evaluation.
      Read, not re-derived.
  PHASE  the antisymmetric phase of leaf r2-g6b-sigma-symmetric-set-classification sec 7 and
      leaf h77-degenerate-apsidal-cases sec 2: at {nl = 0, N1 = 0} the outer reflection sends
      g_sigma to -g_{-sigma}, and a row of G-degree -d merges with sign (-1)^(p+d).  Read, not
      re-derived.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# A. The class law: the pair factor, and that the class is (e + m) mod 2 = (e - m) mod 2
# ---------------------------------------------------------------------------


@theorem
def the_pair_factor_is_one_plus_q_times_the_class_sign():
    """On Sigma the minus term of a row is q * (-1)^(e+m) times the plus term: the division
    ratio (-1)^e (the ratio of (-1/(sigma i))^e between the two signs) times the derivative
    ratio (-1)^m (from Phi_-(T) = Phi_+(-T)), times the scalar ratio q.  Encode a = (-1)^e,
    b = (-1)^m with a a = 1 and b b = 1: the pair sum is K X (1 + q a b)."""
    a, b, q, K, X = (unknown(t) for t in ("a", "b", "q", "K", "X"))
    with given(a * a == 1, b * b == 1, example=[a == 1, b == 1, q == 1, K == 1, X == 1]):
        total = K * X + (q * a) * K * (b * X)
        return show(total == K * X * (1 + q * a * b))


@theorem
def the_class_is_e_plus_m_and_equals_e_minus_m_mod_two():
    """The class of a row is (e + m) mod 2; the task writes it as c = e - m and asks for c odd.
    Since e - m = (e + m) - 2 m, the two parities agree.  Checked on the range e, m = 0..11."""
    ok = True
    for e in range(0, 12):
        for m in range(0, 12):
            ok = ok and show((e - m) % 2 == (e + m) % 2)
    return ok


@theorem
def even_class_doubles_and_odd_class_cancels():
    """With q = 1 on Sigma (join M) the pair factor is 1 + (-1)^(e+m): it is 2 when the class
    e + m is even (the pair doubles) and 0 when the class is odd (the pair cancels)."""
    ok = True
    for e in range(0, 12):
        for m in range(0, 12):
            s = (-1) ** (e + m)
            factor = 2 if (e + m) % 2 == 0 else 0
            ok = ok and show(1 + s == factor)
    return ok


# ---------------------------------------------------------------------------
# B. The normal-form count: e = m at every order, so no term has odd class
# ---------------------------------------------------------------------------


@theorem
def the_normal_form_bracket_pairs_every_division_with_one_derivative():
    """Model the residue recurrence (join NF).  The first bracket delta^-1 (1 - M) H_1
    contributes 1 division and 0 derivatives; each further step delta^-1 {Z_0, chi} contributes
    1 division and 1 derivative; the last bracket -{Z_0, chi}/f contributes 0 divisions and 1
    derivative.  With J brackets the divisions are 1 + (J - 1) = J and the derivatives are
    (J - 1) + 1 = J, so e = m = J.  Checked for J = 1..20: the count is per bracket and does not
    depend on the truncation, so it holds at every difference."""
    ok = True
    for j in range(1, 21):
        divisions = 1 + (j - 1)
        derivatives = (j - 1) + 1
        ok = ok and show(divisions == j) and show(derivatives == j)
        ok = ok and show(divisions == derivatives)
    return ok


@theorem
def no_normal_form_term_has_odd_class():
    """The consequence for the lemma: every term of the normal-form residue has e = m = J
    (join NF), so its class e + m = 2 J is even for every J up to 20.  There is no term of odd
    class in the expansion, at any difference; in particular there is no class-flipped survivor
    and the cancel branch is empty."""
    ok = True
    for j in range(0, 21):
        e = j
        m = j
        ok = ok and show((e + m) % 2 == 0) and show(1 + (-1) ** (e + m) == 2)
    return ok


@theorem
def a_class_flip_needs_an_unpaired_derivative():
    """There are exactly two ways to flip a row's class, and each changes e - m by one: one
    more real-time derivative with the same divisions, (e, m) -> (e, m + 1); or one more
    division with the same derivatives, (e, m) -> (e + 1, m).  Either sends the pair factor
    1 + (-1)^(e+m) from 2 to 0 or from 0 to 2.  The sources realize the first route (a
    derivative with no balancing division) by note 181 sec 4's inner Z_2, inner Z_4 and outer
    Z_4, which carry B (join B4); they realize the second route (a division with no balancing
    derivative) by the tide brackets of the b >= 1 and d >= 1 columns, which vanish (join
    VAN, section G).  Checked on e, m = 0..11."""
    ok = True
    for e in range(0, 12):
        for m in range(0, 12):
            base = 1 + (-1) ** (e + m)
            more_derivative = 1 + (-1) ** (e + (m + 1))
            more_division = 1 + (-1) ** ((e + 1) + m)
            ok = ok and show(more_derivative == 2 - base)
            ok = ok and show(more_division == 2 - base)
    return ok


# ---------------------------------------------------------------------------
# C. Reality-parity: the T-even clock forces the class of every nonzero row to be even
# ---------------------------------------------------------------------------


@theorem
def reality_parity_forces_even_class_on_sigma():
    """The clock J is T-even (join RPAR, Lemma R).  By Corollary D of that leaf a nonzero row
    satisfies kappa_-/kappa_+ = (-1)^(e+m); on Sigma kappa_- = kappa_+ (join M, real scalars),
    so (-1)^(e+m) = 1 and e + m is even.  Hence a row with e + m odd has zero scalar.  Checked on
    the range: the ratio is 1 exactly when the class is even."""
    ok = True
    for e in range(0, 12):
        for m in range(0, 12):
            r = (-1) ** (e + m)
            ok = ok and show((r == 1) == ((e + m) % 2 == 0))
    return ok


@theorem
def an_odd_class_row_contributes_nothing_on_sigma():
    """Combine A and C: on Sigma an odd-class row cancels (pair factor 0), and a nonzero row
    cannot have odd class (its scalar would have to be zero).  So every term that survives the
    tie has even class and doubles.  Checked on the range."""
    ok = True
    for e in range(0, 12):
        for m in range(0, 12):
            odd = (e + m) % 2 == 1
            pair = 0 if odd else 2
            ok = ok and show(1 + (-1) ** (e + m) == pair)
    return ok


# ---------------------------------------------------------------------------
# D. The order-six pole: doubling 8 A (n^2 - l^2); cancelling 16 i A n l = 0 on Sigma
# ---------------------------------------------------------------------------


@theorem
def the_order_six_pole_doubling_or_cancelling():
    """The order-six function is Y3(u)^2, Y3(u) = n (1 - u^2) + 2 l u.  At u = i,
    Y3(i)^2 = 4 (n^2 - l^2) + 8 i n l, and Y3(-i)^2 is its conjugate.  With equal real weights
    A = C: doubling (sum) = 8 A (n^2 - l^2), real; cancelling (difference) = 16 i A n l, purely
    imaginary.  Complex parts are split into real and imaginary."""
    n, ell, A = unknown("n"), unknown("ell"), unknown("A")
    re_p, im_p = 4 * (n**2 - ell**2), 8 * n * ell
    re_m, im_m = 4 * (n**2 - ell**2), -8 * n * ell
    return (
        show(A * re_p + A * re_m == 8 * A * (n**2 - ell**2))
        and show(A * im_p + A * im_m == 0)
        and show(A * re_p - A * re_m == 0)
        and show(A * im_p - A * im_m == 16 * A * n * ell)
    )


@theorem
def the_order_six_difference_dies_on_sigma():
    """On Sigma either l = 0 (Sigma_l) or n = 0 (Sigma_n), so n l = 0 and the cancelling
    difference 16 i A n l vanishes.  The order-six pole 8 A (n^2 - l^2) holds only in the
    doubling convention; the premise that it is independent of the tie is false."""
    n, ell, A = unknown("n"), unknown("ell"), unknown("A")
    with given(n * ell == 0, example=[n == 0, ell == 1, A == 1]):
        return show(16 * A * n * ell == 0)


# ---------------------------------------------------------------------------
# E. The class-flip carries B and dies at the constant point  (join B4)
# ---------------------------------------------------------------------------


@theorem
def a_class_flipped_term_carries_b_and_dies_at_the_constant_point():
    """A class-flipped term is produced by an inner Z_2, inner Z_4 or outer Z_4 bracket of note
    181 sec 4, each of which carries a factor B = z^2/2 - K (join B4).  At the constant point of
    the arc the leading order of J forces z^2 = 2K (note 129 sec 5), so B = 0 and every
    class-flipped term vanishes there."""
    K, zz, P = unknown("K"), unknown("zz"), unknown("P")
    with given(zz == 2 * K, example=[K == 1, zz == 2, P == 1]):
        B = zz / 2 - K
        return show(B == 0) and show(B * P == 0)


# ---------------------------------------------------------------------------
# F. Inequality (2) of note 130: the bound difference <= 6, so nothing lies above it
# ---------------------------------------------------------------------------


@theorem
def inequality_two_minimum_is_two():
    """The left side of (2) of note 130 is 2 r + b + lam a + 2 delta + 3 loss + d1 with r >= 1,
    b, a, delta, d1 >= 0, loss in {0, 1}, lam > 0.  Every term is nonnegative, so the left side
    is at least 2 r >= 2: the minimum difference is 2."""
    r, b, a, delta, loss, d1, lam = (
        unknown(t) for t in ("r", "b", "a", "delta", "loss", "d1", "lam")
    )
    lhs = 2 * r + b + lam * a + 2 * delta + 3 * loss + d1
    with given(
        r >= 1,
        b >= 0,
        a >= 0,
        delta >= 0,
        loss >= 0,
        loss <= 1,
        d1 >= 0,
        lam > 0,
        example=[r == 1, b == 0, a == 0, delta == 0, loss == 0, d1 == 0, lam == 1],
    ):
        return show(lhs >= 2) and show(lhs >= 2 * r)


def _difference(r, b, a, delta, loss, d1, lam):
    """Left side of inequality (2) of note 130: 2 r + b + lam a + 2 delta + 3 loss + d1, with
    delta = L - p + b + a >= 0."""
    return 2 * r + b + lam * a + 2 * delta + 3 * loss + d1


def _admissible(lam, rmax, bmax, dmax):
    """The values of the left side of (2) that satisfy (2) (value <= 6), over the finite box
    r in 1..rmax, b, a, delta, d1 in 0..dmax, loss in {0, 1}.  Exact chemlean rationals."""
    out = set()
    for r in range(1, rmax + 1):
        for b in range(0, bmax + 1):
            for a in range(0, dmax + 1):
                for delta in range(0, dmax + 1):
                    for loss in (0, 1):
                        for d1 in range(0, dmax + 1):
                            d = _difference(r, b, a, delta, loss, d1, lam)
                            if d <= 6:
                                out.add(d)
    return out


@theorem
def inequality_two_admits_nothing_above_six():
    """A finite EXACT-rational enumeration (chemlean fractions, not floats).  For lam = 1/2 the
    admissible differences of (2) over the box r <= 3, b, a, delta, d1 <= 9, loss in {0, 1} are
    exactly {2, 5/2, 3, 7/2, 4, 9/2, 5, 11/2, 6}; for lam = 1/3 and lam = 1 the minimum is 2 and
    the maximum is 6.  This is what (2) is: the bound difference <= 6.  So the phrase "a term of
    (2) above difference 6" names exactly the configurations (2) excludes; the literal object the
    lemma asks to enumerate is empty."""
    half = exact("1/2")
    got = _admissible(half, 3, 9, 9)
    expected = {2 + k * half for k in range(0, 9)}
    ok = show(got == expected)
    for lam in (exact("1/3"), exact("1")):
        box = _admissible(lam, 3, 9, 9)
        ok = ok and show(min(box) == 2) and show(max(box) == 6)
    return ok


# ---------------------------------------------------------------------------
# G. The extra columns: b >= 1 vanish, and the difference-7 row R7c has even class
# ---------------------------------------------------------------------------


@theorem
def the_b_positive_columns_vanish():
    """The b >= 1 columns of note 130 sec 1 (r = 1, b = 1, L = p-1, k = 1; r = 2, b = 1,
    L = p-1, k = 1; r = 2, b = 2, L = p-2, k = 2) all vanish on evaluation (join VAN, note
    129 sec 3: the mean quadrupole preserves the ideal of functions vanishing at zero
    eccentricity).  A vanishing row has zero scalar, so it supplies no survivor.  The arithmetic
    recorded here is their difference: each satisfies (2)."""
    ok = show(_difference(1, 1, 0, 0, 1, 0, exact("1/2")) <= 6)
    ok = ok and show(_difference(2, 1, 0, 0, 0, 0, exact("1/2")) <= 6)
    ok = ok and show(_difference(2, 2, 0, 0, 0, 0, exact("1/2")) <= 6)
    return ok and sorry("VAN: the b >= 1 columns of note 130 sec 1 vanish on evaluation")


@theorem
def r7c_has_the_same_class_as_the_listed_rows():
    """The analogous stratum's first row above difference 6 is R7c at difference 7, shape
    (r = 2, L = p, k = 0, loss = 1): its function is B0(R^-2) against B0(R/G), an extra factor
    -1/(sigma i) = sigma i.  So R7c has ONE MORE division AND one more derivative than row (4):
    e = m = j + 1, the SAME class as the listed rows.  In the cancel branch it cancels with them;
    it is not a class-flipped survivor.  Checked: the extra division and the extra derivative
    carry it from (j, j) to (j+1, j+1), an even class."""
    ok = True
    for j in range(0, 12):
        e, m = j + 1, j + 1
        ok = ok and show(e == m) and show((e + m) % 2 == 0)
    return ok


# ---------------------------------------------------------------------------
# H. The realized cancel branch is off Sigma: the antisymmetric phase {nl = 0, N1 = 0}
# ---------------------------------------------------------------------------


@theorem
def the_antisymmetric_phase_parity_is_the_g_degree_sign():
    """In the antisymmetric phase {nl = 0, N1 = 0} the outer reflection sends g_sigma to
    -g_{-sigma}, so e.g_- = -e.g_+ and the row of G-degree -d and weight (e.g)^p merges with
    sign (-1)^(p+d) (join PHASE).  For an odd prime p this sign is (-1)^(1+d): the radial row
    (d = 0) CANCELS; row one (d = 3) and row two (d = 1) add; A_a cancels for even a.  This is a
    DIFFERENT parity from the (e + m) mod 2 of Sigma; the cancel branch is realized here, not on
    Sigma, and {nl = 0, N1 = 0} is outside note 187's hypotheses |nl| >= mu."""
    p = 7  # an odd prime; the sign only depends on the parity of p
    ok = show((-1) ** (p + 0) == -1)  # radial d = 0 cancels
    ok = ok and show((-1) ** (p + 3) == 1)  # row one d = 3 adds
    ok = ok and show((-1) ** (p + 1) == 1)  # row two d = 1 adds
    ok = ok and show((-1) ** (p + 2) == -1)  # A_a with a = 2 cancels
    ok = ok and show((-1) ** (p + 1) == (-1) ** (1 + 1))  # for odd p, (-1)^(p+d) = (-1)^(1+d)
    return ok


# ---------------------------------------------------------------------------
# I. The cost arithmetic of the flip (join W)
# ---------------------------------------------------------------------------


@theorem
def the_note_181_class_flip_costs_two_or_four():
    """By note 181 sec 4 the class-flipping mechanisms cost 2 extra (inner Z_2, outer Z_4) or 4
    extra (inner Z_4) above the basic row; by note 126 the outer field B_0 has weight 3 in s.
    Measured from the listed rows at difference 5 or 6, a class-flipped term would sit at
    difference 7, 8, 9 or 10 (join W)."""
    return (
        show(5 + 2 == 7)
        and show(5 + 4 == 9)
        and show(6 + 2 == 8)
        and show(6 + 4 == 10)
        and show(5 + 3 == 8)
        and show(6 + 3 == 9)
    )


# ---------------------------------------------------------------------------
# J. The named reads
# ---------------------------------------------------------------------------


@theorem
def the_normal_form_pairing_read():
    """NF: the normal-form pairing of notes 74, 126, 129 -- the residue f J = Z_0 + M H_1 -
    {Z_0, chi}, chi = delta^-1[(1 - M) H_1 + {Z_0, chi}], one bracket per division, each f B
    bracket a real-time derivative.  From it e = m for every term.  Read, not re-derived."""
    return sorry("NF: the normal-form pairing of notes 74, 126, 129 (read, not re-derived)")


@theorem
def the_mirror_on_sigma_read():
    """M: the mirror/reality on Sigma of leaf r2-g6b-sigma-symmetric-set-classification --
    Phi_-(T) = Phi_+(-T) for sign-carrying rows, Phi_- = Phi_+ even for the radial and order-six
    rows.  Read, not redone here."""
    return sorry("M: the mirror/reality on Sigma of the Sigma leaf (read, not redone)")


@theorem
def the_reality_parity_principle_read():
    """RPAR: leaf r3-k5-tie-reality-parity-principle -- the clock J is T-even (Lemma R, hand
    proof) and O(3)-invariant, so a nonzero row has kappa_-/kappa_+ = (-1)^(e+m) (Corollary D,
    given row independence).  Read, not re-derived."""
    return sorry("RPAR: the reality-parity principle of the reality-parity leaf (read)")


@theorem
def the_class_flip_mechanisms_carry_b_read():
    """B4: note 181 sec 4 -- the class-flipping mechanisms (inner Z_2, inner Z_4, outer Z_4)
    cancel a division, add a derivative and carry a factor B.  Read, not re-derived."""
    return sorry("B4: note 181 sec 4, the class-flipping mechanisms carry B (read)")


@theorem
def the_bracket_cost_table_read():
    """W: the cost tables -- note 126 (the outer field B_0 has weight 3 in s), note 181 sec 4
    (flip costs 2 or 4) and note 130 sec 1 (the difference table).  Read, not re-derived."""
    return sorry("W: the cost tables of notes 126, 130 sec 1 and 181 sec 4 (read)")


@theorem
def the_antisymmetric_phase_read():
    """PHASE: leaf r2-g6b-sigma-symmetric-set-classification sec 7 and leaf
    h77-degenerate-apsidal-cases sec 2 -- at {nl = 0, N1 = 0} the outer reflection sends
    g_sigma to -g_{-sigma} and a row of G-degree -d merges with sign (-1)^(p+d).  Read, not
    re-derived."""
    return sorry("PHASE: the antisymmetric phase of the Sigma leaf sec 7 and h77 sec 2 (read)")


# Prints:
#
#     h4-k5-tie-cancel-branch-survivor: the cancel branch is empty on Sigma at every
#     difference; the requested first survivor does not exist and S_next is void
#
@main
def summary():
    print(
        "h4-k5-tie-cancel-branch-survivor: the cancel branch is empty on Sigma at every "
        "difference; the requested first survivor does not exist and S_next is void"
    )
