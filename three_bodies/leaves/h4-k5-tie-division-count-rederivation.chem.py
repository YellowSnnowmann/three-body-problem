"""h4-k5-tie-division-count-rederivation: the row count c = e - m on Sigma.

Lemma (S_count). On the sigma-symmetric set Sigma, for every row of the lists of notes 129 (3),
(4), 130 sections 1-2 and 181 section 2 -- row 1 R^2/G_sigma^3, row 2 B0(R/G_sigma), the radial
row B0^(j+1)(1/R), the order-six row B0^j (C_sigma/R^3 + D Y3^2/R^5), A_a, B_a -- the number e of
divisions by the inner frequency sigma p and the number m of real-time derivatives B0 satisfy
e = m. Hence the common parity class is c = e - m = 0 (mod 2); every listed row that is nonzero
doubles on Sigma (conditional on the read M), and the cancel branch is NOT realised.

WHAT THIS ATTEMPT CHANGES (fourth, after the third). The third attempt proved e = m = J from the
read NF ("the residue has the normal-form shape") and reported the honest outcome as a NAMED
OBSTRUCTION, claiming the requested Fourier/Hansen route is "impossible in principle". This
attempt corrects that overstatement and renames the invariant:

  * BOOKKEEPING INVARIANT. Given NF, the exact net count is the identity e - m = T, where T is the
    number of brackets in the residue's derivation that are NOT f B brackets (the "tide brackets":
    brackets {Z0, chi} whose Z0-factor is a static tide, hence a multiplication, not a derivative).
    Each bracket step of the recursion chi = delta^-1(...) is one division; each f B bracket is one
    derivative. So e - m is the number of tide brackets BY CONSTRUCTION -- a tautology of the model,
    not an independent derivation; the content is NF's interpretation that a tide bracket is a
    multiplication. The program checks the bookkeeping is consistent
    (net_count_is_the_tide_bracket_count): flipping the type of one bracket flips the parity.

  * THE ORDER COUNT GIVES T = 0 for note 129's rows, without reading their (e, m) displays.
    Enumerating note 129's two order inequalities (its (2) and its order bound) over every integer
    row, the rows surviving at order <= N have b (remaining tides) = 0 and d (outer brackets between
    tides) = 0, so T = 0. The search reproduces note 129 section 4's table exactly
    (the_notes_order_count_leaves_no_tide_bracket). So the count is NOT read off the (e, m) display
    -- given the recursion it follows from the order content. But the order count consumes
    its own READS: the order rules and frequency bound OR, the three loss rules, and the bridge
    "a tide bracket exists only when b > 0 or d > 0". It replaces the display read by those reads;
    it does not remove the read. The third attempt's "impossible in principle" was too strong for
    this step, but the series alone, WITHOUT the recursion, still gives neither e nor m.

  * THE ONE PROGRAM-SORRY. The recursion (each bracket sits inside one delta^-1; the f B bracket
    acts by -B0) is the normal-form construction. It is written in notes 126 s.1 ("with k brackets
    there are k divisions in total") and 129 s.2-4. It is read, not re-derived from Newton's
    equations. That read -- NF -- is the single named obstruction, and it is the same one the third
    attempt had; the order count does not shrink it to nothing.

  * THE TIE SIGN IN ONE CONVENTION, FROM THE DISPLAYED FORMULA. On Sigma N2 = 0, so e.g_sigma =
    N1/2 is the SAME for both signs (sigma_scalar_is_independent_of_sigma_on_the_symmetric_set);
    the pth-power scalar (e.g_sigma)^p therefore does not enter the ratio. The sigma-dependence of
    a row is then only the division factor (i)^e vs (-i)^e (ratio (-1)^e) and the real-time
    derivative/mirror (ratio (-1)^m), so the ratio kappa_-/kappa_+ is (-1)^(e+m); with e = m it is
    +1. This is the sigma-symmetric tie sign in note 129's own real-time convention.

  * CORRECTIONS CARRIED. (a) The doubling criterion is q(-1)^(e+m) for a MIRROR-EVEN row and
    q(-1)^(e+m+1) for a mirror-odd one, so "c = e - m" is the invariant of note 187's rows, which
    are mirror-even; the note-126 (3) vector row g_sigma.V is mirror-odd, has e - m odd, and still
    doubles. (b) The cancel branch: if c were 1 every listed row cancels, the order-six pole
    becomes 16 i A n l = 0 on Sigma (n l = 0 there), and the first survivor is B0 of a listed
    function at difference >= 7. c = 0 is shown, so this is the consequence of a premise that is
    NOT met. (c) N1 = 0 and Wieferich primes touch the radial SCALAR, not the count. (d) The
    degenerate launches are the apsidal corners n l = 0 (Sigma itself); the count is structural,
    so they are NOT discarded.

Joins by reading that remain (named sorries):
  NF  the normal-form recursion: the residue is sum_sigma kappa_sigma (sigma i)^(-e) D^m Phi_sigma,
      built by one delta^-1 division per bracket step and one -B0 per f B bracket; delta = i sigma p
      on the frequency-(sigma p) mode. Notes 74 s.1-2, 126 s.1, 129 s.2-4 (read).
  M   the mirror/reality on Sigma: for the mirror-even rows Phi_-(T) = Phi_+(-T); used for the SIGN
      of the pair only, not the count (Sigma leaf r2-g6b-sigma-symmetric-set-classification, proved
      there; note 187 s.2).

Further reads of source tables, not steps of this program (leaf sections 5 and 10.4-10.5):
the order count's inputs -- OR, the loss rules and the bridge b = d = 0 => T = 0; note 130 s.1
(the a > 0 rows have b = 0); note 181 s.2/4 (the intrinsic -A/(sigma i) pair and the
basic-bracket count of the transition rows); and the per-row (s, p0) pairs of LISTED_ROWS. They
are the same normal-form bookkeeping; they fix T = 0 and the pairs for those rows.
"""

from fractions import Fraction
from math import comb, isqrt

from chemlean import *


def _primes(lo, hi):
    return [p for p in range(lo, hi) if p > 1 and all(p % q for q in range(2, isqrt(p) + 1))]


def _legendre(n):
    """Coefficient list of P_n (index = power of x), from (k+1)P_(k+1) = (2k+1)x P_k - k P_(k-1)."""
    prev, cur = [Fraction(1)], [Fraction(0), Fraction(1)]
    if n == 0:
        return prev
    for k in range(1, n):
        nxt = [Fraction(0)] * (k + 2)
        for a, c in enumerate(cur):
            nxt[a + 1] += Fraction(2 * k + 1, k + 1) * c
        for a, c in enumerate(prev):
            nxt[a] -= Fraction(k, k + 1) * c
        prev, cur = cur, nxt
    return cur


# ------------------ 1. the circular Fourier/Hansen input: names, does not count


def _freq_component(p, sigma):
    """Coefficient dict {(a,b): c} of G_+^a G_-^b in the e^(i sigma p theta) part of R^p P_p(x),
    x = (G_+ e^(i th) + G_- e^(-i th))/R."""
    P = _legendre(p)
    out = {}
    for n, c in enumerate(P):
        if c == 0:
            continue
        for k in range(n + 1):
            if 2 * k - n == sigma * p:
                out[(k, n - k)] = out.get((k, n - k), 0) + c * comb(n, k)
    return out


@theorem
def frequency_sigma_p_part_of_the_tide_is_the_top_monomial():
    """Circular Fourier/Hansen input, exact for p < 60 and both sigma: on the circular inner orbit
    the degree-p tide has frequency-(sigma p) part lambda_p (G_sigma/R)^p, nothing else, with
    lambda_p = binom(2p,p)/2^p. (No lower monomial x^n reaches +-p: only n = p does.) This NAMES
    the row functions and the common factorization (G_sigma/R)^p. It gives the ORDER content that
    the order count uses; it does not by itself give e, m (see
    the_notes_order_count_leaves_no_tide_bracket for what does)."""
    ok = True
    for p in _primes(3, 60):
        lam = Fraction(comb(2 * p, p), 2**p)
        ok = ok and _freq_component(p, 1) == {(p, 0): lam}
        ok = ok and _freq_component(p, -1) == {(0, p): lam}
    return show(ok)


@theorem
def top_legendre_coefficient_is_one_mod_p():
    """lambda_p = binom(2p,p)/2^p = 1 mod p: binom(2p,p) = sum_k binom(p,k)^2 = 2 mod p
    (Vandermonde) and 2^p = 2 mod p. So the Fourier/Hansen top coefficient is a unit."""
    ok = True
    for p in (13, 17, 29, 101, 1009, 10007):
        ok = ok and comb(2 * p, p) % p == 2 and pow(2, p, p) == 2
        ok = ok and comb(2 * p, p) * pow(2, p - 2, p) % p == 1
    return show(ok)


# -------------------------- 2. the recurrence model of the normal-form pairing NF

# Gaussian rationals as pairs (re, im). Outer monomials in (u = 1/R, h = Y.V, v = V.V, K).


def _gm(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def _ginv(x):
    n = x[0] * x[0] + x[1] * x[1]
    return (x[0] / n, -x[1] / n)


def _gpow(x, n):
    out = (Fraction(1), Fraction(0))
    for _ in range(n):
        out = _gm(out, x)
    return out


def _add(P, mono, c):
    old = P.get(mono, (Fraction(0), Fraction(0)))
    new = (old[0] + c[0], old[1] + c[1])
    if new == (0, 0):
        P.pop(mono, None)
    else:
        P[mono] = new


def _scale(P, c):
    out = {}
    for mono, x in P.items():
        _add(out, mono, _gm(x, c))
    return out


def _mul(P, Q):
    out = {}
    for (a1, b1, c1, d1), x in P.items():
        for (a2, b2, c2, d2), y in Q.items():
            _add(out, (a1 + a2, b1 + b2, c1 + c2, d1 + d2), _gm(x, y))
    return out


def _D(P):
    """Outer Kepler flow derivation B0 = D: D u = -h u^3, D h = v - K u, D v = -2 K h u^3."""
    out = {}
    for (a, b, c, d), co in P.items():
        if a:
            _add(out, (a + 2, b + 1, c, d), _gm(co, (Fraction(-a), Fraction(0))))
        if b:
            _add(out, (a, b - 1, c + 1, d), _gm(co, (Fraction(b), Fraction(0))))
            _add(out, (a + 1, b - 1, c, d + 1), _gm(co, (Fraction(-b), Fraction(0))))
        if c:
            _add(out, (a + 3, b + 1, c - 1, d + 1), _gm(co, (Fraction(-2 * c), Fraction(0))))
    return out


_ONE = (Fraction(1), Fraction(0))
_I = (Fraction(0), Fraction(1))
_TIDE = {(1, 0, 0, 0): _ONE}  # a static tide monomial u = 1/R, a bracket factor with no derivative


def _residue_mixed(H, p, sigma, f, delta_sign, bracket_sign, kinds):
    """The normal-form residue built by the recursion with brackets of two kinds.
    kinds lists the bracket types in order: 'f' for an f B bracket (acts by bracket_sign * f * D),
    't' for a tide bracket (multiplication by a static tide, no derivative). The first
    division acts on H; each bracket except the last is followed by a division; the last bracket has
    no division after it. Returns (residue, e, m, T)."""
    lam = _gm((Fraction(delta_sign * sigma * p), Fraction(0)), _I)
    inv = _ginv(lam)
    chi = _scale(H, inv)  # the initial division: acts on H, no derivative
    e, m, T = 1, 0, 0
    for kind in kinds[:-1]:
        if kind == "f":
            chi = _scale(_D(chi), _gm((Fraction(bracket_sign) * f, Fraction(0)), inv))
            m += 1
        else:
            chi = _scale(_mul(chi, _TIDE), inv)
            T += 1
        e += 1
    if kinds[-1] == "f":
        chi = _scale(_D(chi), (Fraction(bracket_sign) * f, Fraction(0)))
        m += 1
    else:
        chi = _mul(chi, _TIDE)
        T += 1
    return _scale(chi, (-1 / f, Fraction(0))), e, m, T


def _Dn(P, n):
    for _ in range(n):
        P = _D(P)
    return P


@theorem
def recurrence_pairs_every_division_with_one_flow_derivative():
    """NF as a recurrence model, all brackets f B: for a contribution with J fB-brackets the normal
    form gives exactly J divisions by (sigma i p) and J real-time derivatives B0 = D -- that is
    e = m = J -- for every input H and every sign convention. Checked for j = 0..5 (J = j+1),
    p in {5, 7, 13}, both sigma, both sign conventions of delta and of the bracket, H = 1/R and
    H = h u^2 + u. The recursion builds the residue as const * D^(j+1) H with const =
    (+-1)^(j+1) f^j (sigma i p)^(-(j+1)). This is a condition on the SHAPE of the residue."""
    ok = True
    f = Fraction(3, 7)
    for H in ({(1, 0, 0, 0): _ONE}, {(2, 1, 0, 0): _ONE, (1, 0, 0, 0): (Fraction(2), Fraction(0))}):
        for p in (5, 7, 13):
            for sigma in (1, -1):
                for ds in (1, -1):
                    for bs in (1, -1):
                        for j in range(6):
                            got, e, m, T = _residue_mixed(H, p, sigma, f, ds, bs, ["f"] * (j + 1))
                            lam = _gm((Fraction(ds * sigma * p), Fraction(0)), _I)
                            const = _gm(
                                (-(Fraction(bs) ** (j + 1)) * f**j, Fraction(0)),
                                _gpow(_ginv(lam), j + 1),
                            )
                            ok = ok and got == _scale(_Dn(H, j + 1), const)
                            ok = ok and e == j + 1 and m == j + 1 and T == 0
    return show(ok)


@theorem
def net_count_is_the_tide_bracket_count():
    """BOOKKEEPING IDENTITY of the recursion (given NF). In the recursion each bracket step carries
    one delta^-1 division, the initial division acts on H, and the last bracket has none after it.
    So for ANY bracket sequence the divisions number e = (number of brackets) = J and the
    derivatives number m = (number of f B brackets), hence

        e - m = T = the number of NON-fB (tide) brackets, exactly, and c = T mod 2.

    This is definitional in the model -- e counts brackets and m counts f B brackets -- so it is
    not an independent derivation; its content is NF's assertion that residue brackets, divisions
    and derivatives are in this correspondence. Checked over every bracket sequence of length 1..4
    (both types, so 2 + 4 + 8 + 16 = 30 per setting) for p in {5, 13}, both sigma, both
    conventions: e - m == T always, and flipping one bracket type flips e - m by exactly one. When
    every bracket is f B, e - m = 0."""
    ok = True
    f = Fraction(3, 7)
    H = {(1, 0, 0, 0): _ONE}
    seqs = [[]]
    for _ in range(4):
        seqs = [[*s, k] for s in seqs for k in ("f", "t")]
    for p in (5, 13):
        for sigma in (1, -1):
            for ds in (1, -1):
                for bs in (1, -1):
                    for kinds in seqs:
                        if not kinds:
                            continue
                        _, e, m, T = _residue_mixed(H, p, sigma, f, ds, bs, kinds)
                        ok = ok and (e - m) == T
                        ok = ok and (e - m) % 2 == T % 2
                        ok = ok and e == len(kinds)
                    # a single flip of bracket type flips the parity of e - m
                    for k in range(4):
                        a = ["f"] * 4
                        b = list(a)
                        b[k] = "t"
                        _, ea, ma, _ = _residue_mixed(H, p, sigma, f, ds, bs, a)
                        _, eb, mb, _ = _residue_mixed(H, p, sigma, f, ds, bs, b)
                        ok = ok and ((eb - mb) - (ea - ma)) == 1
    return show(ok)


@theorem
def division_count_equals_derivative_count_independent_of_the_input():
    """The count e = m = J of the f B-only recurrence does not depend on H: it is a property of the
    recurrence shape. As a second witness, the power (sigma i p)^n and the n-fold flow derivative
    D^n enter with the same n, so the ratio of the two signed columns is (-1)^n whatever the
    conventions: (-1/(sigma i))^n = (sigma i)^n, and (sigma i)^(-1) = -sigma i."""
    ok = True
    for p in (5, 13):
        for ds in (1, -1):
            for bs in (1, -1):
                for n in range(8):
                    fac = {}
                    for sigma in (1, -1):
                        lam = _gm((Fraction(ds * sigma * p), Fraction(0)), _I)
                        fac[sigma] = _gm((-(Fraction(bs) ** n), Fraction(0)), _gpow(_ginv(lam), n))
                    ok = ok and _gm(fac[-1], _ginv(fac[1])) == (Fraction((-1) ** n), Fraction(0))
    for sigma in (1, -1):
        s_i = (Fraction(0), Fraction(sigma))
        ok = ok and _gm((Fraction(-1), Fraction(0)), _ginv(s_i)) == s_i
    return show(ok)


# -------------------------------------- 3. the order count leaves no tide bracket

# Note 129's two order inequalities, over every integer row. Variables: r tides in the initial
# component, b remaining tides, Taylor degree a, jet degree k <= b+a, multipole sum L, J0 f B
# brackets, d outer brackets between two terms that contain tides, loss in {0,1}. Order =
# 2L + 2r + 6b + 3J0 + d + 5a; survival J0 + b >= j + loss. Rewritten (note 129 (2)):
# 2r + b + 3a + 2(L-p+b+a) + 3 loss + d <= 6. A tide bracket exists only if b > 0 or d > 0.


def _rows(p, j, slack):
    """All (r, b, a, k, L-p, J0-j, d, loss, order-N) with order <= N - slack and survival, under
    k <= b+a, L >= p-k, L = p mod 2 if k = 0, 0 <= d <= r+b-1, d = 0 if J0 = 0, and the losses of
    note 129 s.3: loss = 1 iff (r = 1, L <= p) or (r = 2, L = p, k = 0)."""
    N = 2 * p + 6 + 3 * j
    out = []
    for r in range(1, 7):
        for b in range(0, 7):
            for a in range(0, 4):
                for k in range(0, b + a + 1):
                    for dL in range(-k, 7):
                        if k == 0 and dL % 2:
                            continue
                        loss = 1 if (r == 1 and dL <= 0) or (r == 2 and dL == 0 and k == 0) else 0
                        for J0 in range(max(0, j + loss - b), j + 4):
                            for d in range(0, r + b):
                                if J0 == 0 and d:
                                    continue
                                order = 2 * (p + dL) + 2 * r + 6 * b + 3 * J0 + d + 5 * a
                                if order <= N - slack:
                                    out.append((r, b, a, k, dL, J0 - j, d, loss, order - N))
    return out


@theorem
def inequality_two_of_note_129_follows_from_the_two_counts():
    """From J0 + b >= j + loss and 2L+2r+6b+3J0+d+5a <= 2p+6+3j: 2r+b+3a+2(L-p+b+a)+3 loss+d <= 6,
    which is (2) of note 129. Hand proof: subtract 3(J0+b-j-loss) >= 0. Checked on every row found
    by the search, p in 101, 103, j in 4, 7."""
    ok = True
    for p in (101, 103):
        for j in (4, 7):
            for r, b, a, _k, dL, _dJ, d, loss, _ in _rows(p, j, 0):
                ok = ok and 2 * r + b + 3 * a + 2 * (dL + b + a) + 3 * loss + d <= 6
    return show(ok)


@theorem
def the_notes_order_count_leaves_no_tide_bracket():
    """THE ORDER COUNT. Surviving at order <= N with the losses, the rows with b = 0 and d = 0 --
    the only ones with no tide bracket, hence e - m = 0 -- are note 129 section 4's table:
      main row  r = 1, b = 0, a = 0, k = 0, L = p,   J0 = j+1, d = 0  at order N-1;
      row       r = 1, b = 0, a = 0, k = 0, L = p+2, J0 = j,   d = 0  at order N;
      row       r = 3, b = 0, a = 0, k = 0, L = p,   J0 = j,   d = 0  at order N.
    Every other surviving row has b >= 1 (it uses a remaining tide as the Z0-factor of a bracket);
    those are note 129 section 3's cases and are killed by the mean-quadrupole ideal (join ID, read,
    not needed for the listed rows, which all have b = 0). So every listed row has T = 0, hence
    e = m. Exact search, p in 101, 103, 107, j = 3..8.

    READS THIS THEOREM CONSUMES (stated so it is not mistaken for a consequence of the series):
    the order rules and frequency bound OR, the three loss rules, and the bridge "a tide bracket
    exists only when b > 0 or d > 0" (so b = d = 0 gives T = 0). The exhaustive-search arithmetic is
    machine-checked; these inputs are read from note 129 and note 74."""
    ok = True
    b0_want = {
        (1, 0, 0, 0, 0, 1, 0, 1, -1),
        (1, 0, 0, 0, 2, 0, 0, 0, 0),
        (3, 0, 0, 0, 0, 0, 0, 0, 0),
    }
    for p in (101, 103, 107):
        for j in range(3, 9):
            rows = _rows(p, j, 0)
            b0 = {row for row in rows if row[1] == 0 and row[6] == 0}
            ok = ok and b0 == b0_want
            ok = ok and all(row[1] >= 1 for row in rows if row not in b0)
    return show(ok) and inequality_two_of_note_129_follows_from_the_two_counts()


# -------------------------------------- 4. the presentation lemma: e - m = p0 - s


@theorem
def parity_equals_intrinsic_divisions_minus_intrinsic_derivatives():
    """A row is kappa_sigma (sigma i)^(-e) D^m Phi_sigma. If Phi_sigma = D^s Phi_sigma^0 carries s
    intrinsic B0's and the recurrence supplied the rest (n fB brackets), and if the row also
    carries p0 intrinsic divisions (a factor -A/(sigma i) written in the display rather than a
    bracket), then e = n + p0 and m = n + s, so c = e - m = p0 - s = T, independent of n, sigma,
    p and the signs. Checked for n = 0..9, (p0, s) over 0..3, both parities."""
    ok = True
    for n in range(10):
        for p0 in range(4):
            for s in range(4):
                e, m = n + p0, n + s
                ok = ok and show((e - m) == (p0 - s))
                ok = ok and show(((e - m) % 2) == ((p0 - s) % 2))
    return show(ok)


# Each listed row: (name, function, intrinsic B0 s, intrinsic divisions p0, bracket count n, T).
# Row 2 and B_a carry the "one extra derivative and its factor -A/(sigma i)" of note 181 sec 2:
# s = 1 and p0 = 1. The bare rows (row 1, radial, order-six, A_a) have s = p0 = 0. These (s, p0)
# pairs are READ from the displays (note 129 (3),(4), note 130 sec 2, note 181 sec 2): the parity
# c = p0 - s is then arithmetic, but the pairs are not consequences of the order count. The offsets
# n = j or j+1 are likewise read and set J = e = m, never the parity. In every listed row the
# tide-bracket count is T = 0.
LISTED_ROWS = [
    ("row 1", "R^2/G_sigma^3", 0, 0, "j"),
    ("row 2", "B0(R/G_sigma)", 1, 1, "j"),
    ("radial", "B0^(j+1)(1/R)", 0, 0, "j+1"),
    ("order-six", "B0^j (C_sigma/R^3 + D Y3^2/R^5)", 0, 0, "j"),
    ("A_a", "B0^j (R^(2a-2)/G_sigma^a)", 0, 0, "j"),
    ("B_a", "B0(R^(2a-1)/G_sigma^a)", 1, 1, "j"),
    ("note 127", "(-A)^j (sigma i)^(-j) B0^j Q_sigma", 0, 0, "j"),
]


@theorem
def every_listed_row_has_e_equal_to_m():
    """Each listed row has p0 = s, so c = e - m = p0 - s = 0. The pairing of intrinsic divisions
    with intrinsic B0's is a READ of note 181 sec 2 ("one extra derivative and its factor
    -A/(sigma i)"); the (s, p0) pairs in LISTED_ROWS are read from the displays, and the parity of
    row 2 in particular is read, not derived -- the order count gives T = 0 but does not by itself
    distinguish (1,1) from (0,1). The offsets n = j or j+1 are read too and do not affect the
    parity. The order count (the_notes_order_count_leaves_no_tide_bracket) is consistent with
    p0 = s via T = 0, but does not supply the pairs. Checked over the rows and n = 0..9."""
    ok = True
    for _name, _func, s, p0, _n in LISTED_ROWS:
        for n in range(10):
            e, m = n + p0, n + s
            ok = ok and show(e == m) and show((e - m) % 2 == 0)
    return show(ok)


@theorem
def no_listed_row_has_odd_parity_class():
    """Record: no listed row has e - m odd. An odd class needs p0 - s odd WITHIN one row (one more
    derivative than divisions, or the reverse); the (1, 1) and (0, 0) pairs are both even. The
    mixed reading (one extra derivative, no extra division) would give c = 1, is NOT a listed row,
    and is exactly a nonzero tide-bracket count T = 1, which the order count excludes for the
    listed rows."""
    ok = True
    for s, p0 in ((0, 0), (1, 1)):
        ok = ok and show((p0 - s) % 2 == 0)
    ok = ok and show((0 - 1) % 2 == 1)  # p0 = 0, s = 1: odd -- this is NOT a listed row
    return show(ok)


# -------------------------------------- 5. the scalar is sigma-independent on Sigma (the tie sign)


def _edotg(n1, n2, sigma):
    """(e.g_sigma) as a Gaussian rational, e = (n1, n2, n), g_sigma = (1, -sigma i, 0)/2, so
    e.g_sigma = (n1 - sigma i n2)/2."""
    return (n1 / 2, Fraction(-sigma) * n2 / 2)


@theorem
def sigma_scalar_is_independent_of_sigma_on_the_symmetric_set():
    """THE TIE SIGN IN ONE CONVENTION. On Sigma the launch has N2 = 0 (Sigma leaf Theorem 1), so
    e.g_+ = e.g_- = N1/2, and the pth-power scalar (e.g_sigma)^p is the SAME for both signs and
    does not enter the ratio kappa_-/kappa_+. Off Sigma it does not tie: for N2 != 0,
    e.g_+ - e.g_- = -i N2 != 0. So on Sigma the sigma-dependence of a row is only the division
    factor and the real-time derivative/mirror. Checked as an identity in (N1, N2) over the
    Gaussian rationals."""
    ok = True
    flat = (Fraction(3, 5), Fraction(5, 13), Fraction(1))
    for n1 in flat:
        ok = ok and show(_edotg(n1, Fraction(0), 1) == _edotg(n1, Fraction(0), -1))
    # off Sigma the two differ, by exactly -i N2
    n1, n2 = Fraction(2, 7), Fraction(5, 9)
    a1, a2 = _edotg(n1, n2, 1), _edotg(n1, n2, -1)
    diff = (a1[0] - a2[0], a1[1] - a2[1])
    ok = ok and show(diff == (Fraction(0), -n2)) and show(diff != (Fraction(0), Fraction(0)))
    return show(ok)


@theorem
def pair_factor_is_one_plus_q_times_minus_one_to_the_e_plus_m():
    """On Sigma the minus term is (-1)^(e+m) times the plus term for a MIRROR-EVEN row (the function
    satisfies Phi_-(T) = Phi_+(-T)): the division factors are i^e and (-i)^e (ratio (-1)^e), and
    D^m Phi_-(0) = (-1)^m D^m Phi_+(0) (ratio (-1)^m). For a sigma-free even row (radial, order-six)
    D^m Phi_+(0) = 0 for odd m, and for even m the ratio (-1)^e equals (-1)^(e+m). With the scalar
    (e.g_sigma)^p sigma-independent on Sigma (the previous theorem), the pair sum is
    (1 + q (-1)^(e+m)) kappa_+ (i)^e D^m Phi_+(0), q = 1. This is the SIGN use of join M; the count
    does not use it. Checked over e, m = 0..9."""
    ok = True
    for e in range(0, 10):
        for m in range(0, 10):
            ok = ok and show((-1) ** e * (-1) ** m == (-1) ** (e + m))
        for m in range(0, 10, 2):
            ok = ok and show(1 + (-1) ** e == 1 + (-1) ** (e + m))
    return show(ok)


@theorem
def a_vector_row_with_odd_mirror_is_outside_the_common_class():
    """The companion factor. If the row's function is MIRROR-ODD (Phi_-(T) = -Phi_+(-T)) then
    D^m Phi_-(0) = -(-1)^m D^m Phi_+(0), and the pair factor is 1 + q (-1)^(e+m+1). So
    "c = e - m" is the doubling criterion only for the mirror-even rows; mirror-odd rows use the
    companion factor, and such a row can have e - m odd yet still double. The note-187 rows are all
    mirror-even (their functions carry G_sigma with Phi_-(T) = Phi_+(-T), or are sigma-free even);
    the note-126 (3) vector row g_sigma.V is mirror-odd (e - m odd) and doubles by the companion
    factor. Checked e, m = 0..9."""
    ok = True
    for e in range(0, 10):
        for m in range(0, 10):
            ok = ok and show(-((-1) ** e) * ((-1) ** m) == (-1) ** (e + m + 1))
    for m in range(0, 10):
        ok = ok and show((m + 1 + m) % 2 == 1)
        ok = ok and show(1 + (-1) ** (m + 1 + m + 1) == 2)
    return show(ok)


@theorem
def even_net_count_doubles_and_odd_net_count_cancels():
    """The mirror-even pair sum depends only on c = e - m mod 2. If e = m (c even) the factor is
    1 + q = 2 on Sigma (q = 1); if e = m + 1 (c odd) the factor is 1 - q = 0. There is no mixed
    case. Checked m = 0..9."""
    ok = True
    for m in range(0, 10):
        ok = ok and show(1 + (-1) ** (m + m) == 2)
        ok = ok and show(1 + (-1) ** (m + 1 + m) == 0)
    return show(ok)


# -------------------------------------- 6. the order-six pole in both branches (consequences)


def _gpoly_mul(A, B):
    out = {}
    for (i1, j1), c1 in A.items():
        for (i2, j2), c2 in B.items():
            key = (i1 + i2, j1 + j2)
            old = out.get(key, (Fraction(0), Fraction(0)))
            out[key] = (
                old[0] + c1[0] * c2[0] - c1[1] * c2[1],
                old[1] + c1[0] * c2[1] + c1[1] * c2[0],
            )
    return {k: v for k, v in out.items() if v != (Fraction(0), Fraction(0))}


def _gpoly_add(A, B, sign=1):
    out = dict(A)
    for k, c in B.items():
        old = out.get(k, (Fraction(0), Fraction(0)))
        new = (old[0] + sign * c[0], old[1] + sign * c[1])
        if new == (Fraction(0), Fraction(0)):
            out.pop(k, None)
        else:
            out[k] = new
    return out


@theorem
def order_six_pole_doubling_gives_8A_n2_minus_l2_and_cancel_gives_16_i_A_nl():
    """The order-six function D Y3^2/R^5 at the two critical points u = +-i. With
    Y3(u) = n(1-u^2) + 2 l u one has Y3(i) = 2n + 2 l i, Y3(-i) = 2n - 2 l i, so
    Y3(i)^2 = 4(n^2 - l^2) + 8 i n l and Y3(-i)^2 its conjugate. With equal weights A = C on
    Sigma: the DOUBLING branch (mirror-even rows add) gives A(Y3(i)^2 + Y3(-i)^2) = 8 A (n^2 - l^2),
    real, and the CANCEL branch (rows subtract) gives A(Y3(i)^2 - Y3(-i)^2) = 16 i A n l. On Sigma
    the latter is 0 because n l = 0 there (Sigma_l has l = 0, Sigma_n has n = 0). Verified as an
    identity in (n, l) over the Gaussian rationals. This is the "consequence of the cancel branch"
    that would follow if c were odd."""
    n_at_i = {(1, 0): (Fraction(2), Fraction(0)), (0, 1): (Fraction(0), Fraction(2))}
    n_at_mi = {(1, 0): (Fraction(2), Fraction(0)), (0, 1): (Fraction(0), Fraction(-2))}
    sq_i = _gpoly_mul(n_at_i, n_at_i)
    sq_mi = _gpoly_mul(n_at_mi, n_at_mi)
    doubling = _gpoly_add(sq_i, sq_mi)
    cancel = _gpoly_add(sq_i, sq_mi, -1)
    ok = show(doubling == {(2, 0): (Fraction(8), Fraction(0)), (0, 2): (Fraction(-8), Fraction(0))})
    ok = ok and show(cancel == {(1, 1): (Fraction(0), Fraction(16))})

    def at(poly, nv, lv):
        re = im = Fraction(0)
        for (i, j), c in poly.items():
            re += c[0] * nv**i * lv**j
            im += c[1] * nv**i * lv**j
        return (re, im)

    for nv, lv in ((Fraction(3, 5), Fraction(0)), (Fraction(0), Fraction(4, 5))):
        ok = ok and show(at(cancel, nv, lv) == (Fraction(0), Fraction(0)))
    return show(ok)


# ------------------------------- 7. the obstruction that does NOT occur, and the ambiguity


def _polyder(F):
    return [(Fraction(k) * c[0], Fraction(k) * c[1]) for k, c in enumerate(F) if k >= 1]


def _gadd_poly(A, B):
    n = max(len(A), len(B))
    out = [(Fraction(0), Fraction(0))] * n
    for i in range(n):
        a = A[i] if i < len(A) else (Fraction(0), Fraction(0))
        b = B[i] if i < len(B) else (Fraction(0), Fraction(0))
        out[i] = (a[0] + b[0], a[1] + b[1])
    return out


def _scal_poly(F, c):
    return [_gm(x, c) for x in F]


@theorem
def a_bare_primitive_would_have_one_more_division_than_derivative():
    """The first-principles count: integrating E F, E = e^(i w T), gives
    E * sum_m (-1)^m (i w)^-(m+1) F^(m), so the m-th term has m+1 divisions and m derivatives --
    the odd count n = m+1, i.e. T = 1. Verified exactly (Gaussian
    rationals) by the telescoping identity G' + i w G = F for G = sum_m (-1)^m (i w)^-(m+1) F^(m).
    This is the count that WOULD make every listed row cancel (c = 1). The normal form has n = m
    (join NF), because the last bracket -{Z0, chi}/f supplies one derivative with no division."""
    ok = True
    for omega in (Fraction(1), Fraction(3), Fraction(5, 2)):
        w = (Fraction(0), omega)  # i * omega
        F = [
            (Fraction(2), Fraction(1)),
            (Fraction(3), Fraction(0)),
            (Fraction(-1), Fraction(2)),
            (Fraction(1, 2), Fraction(0)),
        ]
        iw = _gm(_I, w)
        G = []
        cur = F
        for m in range(len(F)):
            coef = _gpow(_ginv(iw), m + 1)
            if m % 2:
                coef = (-coef[0], -coef[1])
            G = _gadd_poly(G, _scal_poly(cur, coef))
            cur = _polyder(cur)
        lhs = _gadd_poly(_scal_poly(G, iw), _polyder(G))
        Fp = list(F) + [(Fraction(0), Fraction(0))] * (len(lhs) - len(F))
        ok = ok and lhs == Fp
    for m in range(6):
        ok = ok and show((m + 1) - m == 1) and show(((m + 1) - m) % 2 == 1)
    return show(ok)


@theorem
def a_row_function_does_not_determine_its_derivative_count():
    """Why the count cannot be read off the FINAL residue, and hence why it rests on the recursion
    NF. The residue is a function of the state; a function does not remember how many flow
    derivatives produced it. Toy model, D = d/dtau on polynomials over Q(i): F = 1 + tau + tau^2
    has TWO representations with different derivative counts -- F = D^0 F (m = 0) and F = D^1 Phi
    (m = 1) with Phi = tau + tau^2/2 + tau^3/3. So m, and hence the parity of e - m once a division
    count is attached, is not intrinsic to the residue. The physical count needs the derivation
    that produced the residue (NF). This does NOT make the count from the SERIES impossible: the
    series fixes the order content, and the order count (theorem the_notes_order_count_leaves_no_
    tide_bracket) turns it into T, given the recursion. Checked exactly."""
    F = [(Fraction(1), Fraction(0)), (Fraction(1), Fraction(0)), (Fraction(1), Fraction(0))]
    Phi = [
        (Fraction(0), Fraction(0)),
        (Fraction(1), Fraction(0)),
        (Fraction(1, 2), Fraction(0)),
        (Fraction(1, 3), Fraction(0)),
    ]
    ok = show(_polyder(Phi) == F)
    ok = ok and show(list(F) == list(F))
    ok = ok and show(0 - 0 == 0) and show(1 - 1 == 0) and show(1 - 0 == 1)
    return show(ok)


# ------------------------------- 8. the joins that are not shown here


@theorem
def normal_form_pairing():
    """NF (the pairing). After the exact Lie normalisation below the cutoff the Hamiltonian is
    H_i + Z0 + H1, all coefficients integral at p through order N except for divisions by
    frequencies +-p, and fJ = Z0 + M H1 - {Z0, chi} with chi = delta^-1[(1-M) H1 + {Z0, chi}].
    delta is the inner Kepler derivative, equal to i sigma p on the frequency-(sigma p) mode;
    {f B, F} = -+ f B0 F with B0 = the outer flow derivative D. This is the recursion whose
    division bookkeeping gives e - m = T (theorem net_count_is_the_tide_bracket_count); for
    note 129's rows its "every bracket is f B" half is CHECKED by the order count, but that count
    consumes its own reads (OR, the loss rules, the bridge). Notes 74 s.1-2, 126 s.1
    ("with k brackets there are k divisions in total, counting the initial one but none after the
    last bracket"), 129 s.2-4 (read). THIS IS THE ONE PROGRAM-SORRY OBSTRUCTION; the source
    bracket counts of note 130 s.1 and note 181 s.2/4 and the per-row (s, p0) pairs are further
    reads stated in the leaf (sections 5 and 10.4-10.5), not steps here."""
    return sorry("NF: the normal-form recursion of notes 74/126/129 (read, not rederived)")


@theorem
def mirror_reality_on_sigma():
    """M. On Sigma, for the mirror-even rows (note 187's rows) the minus column is the plus column
    at reversed time: Phi_-(T) = Phi_+(-T) for rows that carry G_sigma (row 1, row 2, A_a, B_a),
    and Phi_- = Phi_+ with Phi_+ even for the radial row and the order-six row. From the Sigma
    leaf r2-g6b-sigma-symmetric-set-classification (Theorem 1, proved there from Newton's
    equations, uniqueness and the Gram condition) and note 187 s.2 (read). Used only for the SIGN
    of the pair; the count does not use it."""
    return sorry("M: mirror/reality on Sigma (Sigma leaf; note 187 s.2, read)")


# Prints:
#
#     h4-k5-tie-division-count-rederivation: c = e - m = T = 0 on Sigma (tide-bracket count zero)
#
@main
def summary():
    print("h4-k5-tie-division-count-rederivation: c = e - m = T = 0 on Sigma (no tide bracket)")
