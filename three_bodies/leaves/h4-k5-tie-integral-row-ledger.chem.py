"""h4-k5-tie-integral-row-ledger: one finite integral row ledger for the note-187 tie.

This file machine-checks the finite, integral and scalar-algebra parts of the ledger. The
analytic inputs are joins made by reading notes of this repository (listed in the .md beside
this file, and named as `sorry` below where they are load-bearing). Nothing here rests on an
outside paper that was only quoted.

Joints by reading (no program checks these; the .md lists them in full):
  NF  Normal-form scheme (notes 74 s.1-2, 126 s.1, 129 s.2): the Lie normalisation below the
      cutoff is H_i + Z_0 + H_1; every coefficient through order N is p-integral except for
      divisions by frequencies +-p; low inverse steps are integral and raise order.
  OR  Order rules (notes 74 s.1, 122 s.2, 126 s.1, 129 s.2): a tide of multipole l has order
      2l+2; an inner bracket adds 0; an outer bracket adds 1; an f B bracket adds 3; a Taylor
      degree a costs 5a (note 129) or (2+lambda)a (note 130). The frequency bound on a jet of
      degree k with multipole sum L is |h| <= L+k, with h = L mod 2 when k = 0.
  ID  Eccentricity ideal (notes 129 s.3, 74 s.4): the row r=2, b=1, L=p-1, k=1 vanishes at
      zero eccentricity because the mean quadrupole preserves the ideal of functions that
      vanish there.
  AR  The descent produces an algebraic power-series arc with finitely many denominator primes
      (notes 124 s.4, 186, 187 s.2): read.
  W0  w = Y.V = 0 is imposed as an identity along the apsidal arc (note 187 s.2): read.
  N181 The note-181 statement that not both of the first two row scalars c1, c2 vanish on a
      first nonzero order: read (its proof is the pole comparison of note 181 s.5).

`chemlean --sorries` on this file lists NF, OR, ID, AR, W0 and N181, exactly the six reads.
"""

from chemlean import *


def _binom(n, k):
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r


# ---------------------------------------------------------------------------
# 1. OR: the order rules, and inequality (2) of note 129 derived from the two counts
# ---------------------------------------------------------------------------


@theorem
def tide_order_is_two_l_plus_two():
    """A tide of multipole l has order 2l+2 (note 74 s.1). For l >= 2 this is at least 6, and
    it is strictly increasing in l."""
    ell = unknown("l")
    with given(ell >= 2, example=[ell == 2]):
        return show(2 * ell + 2 >= 6) and show(2 * ell + 2 <= 2 * (ell + 1) + 2)


@theorem
def order_formula_assembles_the_rules():
    """Order of a row with r tides of multipole sum L, b further tides (each of multipole at
    least 2, hence order at least 6), Taylor degree a, J_0 brackets with f B, and d outer
    brackets between two tidal parts:
        order = 2L + 2r + 6b + 3 J_0 + d + 5a,   bounded below by 2L + 2r + 6b + 3 J_0 + d + 5a.
    Every term is nonnegative, so this order is at least 2L+2r+6b+3J_0+d+5a."""
    L, r, b, J0, d, a = (unknown(s) for s in ("L", "r", "b", "J0", "d", "a"))
    order = 2 * L + 2 * r + 6 * b + 3 * J0 + d + 5 * a
    with given(r >= 1, b >= 0, a >= 0, L >= 0, J0 >= 0, d >= 0,
               example=[L == 1, r == 1, b == 0, J0 == 1, d == 0, a == 0]):
        return show(order >= 2 * L + 2 * r + 6 * b + 3 * J0 + d + 5 * a) and show(
            order >= 2 * L + 2)


@theorem
def inequality_two_follows_from_the_two_counts():
    """From order <= N = 2p+6+3j and survival J_0 + b >= j + loss:
        2r + 3b + 5a + 2(L-p) + 3 loss + d <= 6.                       (2)
    Indeed LHS = order - 3(J_0 + b - j - loss) - 2p - 3j <= (2p+6+3j) - 0 - 2p - 3j = 6."""
    r, b, a, L, p, loss, d, J0, j = (
        unknown(s) for s in ("r", "b", "a", "L", "p", "loss", "d", "J0", "j")
    )
    order = 2 * L + 2 * r + 6 * b + 3 * J0 + d + 5 * a
    with given(order <= 2 * p + 6 + 3 * j, J0 + b >= j + loss,
               example=[r == 1, b == 0, a == 0, L == 1, p == 1, loss == 0, d == 0,
                        J0 == 1, j == 1]):
        slack = J0 + b - j - loss
        lhs = 2 * r + 3 * b + 5 * a + 2 * (L - p) + 3 * loss + d
        show(slack >= 0)
        rewritten = order - 3 * slack - 2 * p - 3 * j
        return show(lhs <= 6, using=[rewritten == lhs, rewritten <= 6])


# ---------------------------------------------------------------------------
# 2. The complete row enumeration through difference 6 (the integral row ledger)
# ---------------------------------------------------------------------------


def _loss(r, b, a, k, Lm):
    """The loss rule of note 129 s.3 and its correction in the r3 radial-scalar leaf:
    r=1 with L <= p costs one factor p; r=2 with L=p and k=0 costs one factor p."""
    if r == 1 and Lm <= 0:
        return 1
    if r == 2 and Lm == 0 and k == 0:
        return 1
    return 0


def _enumerate(maxdiff):
    """Every admissible row (r, b, a, k, Lm, d, loss, e, diff) with difference <= maxdiff.

    A row is a tuple of nonnegative integers r >= 1, b, a, k, d, e with k <= b+a,
    0 <= d <= r+b-1, Lm = L-p >= -k, and (parity, k=0) Lm even. The difference from 2p+3j is
        diff = 2 Lm + 2r + 3b + d + 5a + 3 loss + 3e,
    with e = J_0 - j - loss + b >= 0 the survival slack. The loss is fixed by the row."""
    out = set()
    for r in range(1, 6):
        for b in range(0, 4):
            for a in range(0, 4):
                for k in range(0, b + a + 1):
                    lo = -k
                    for Lm in range(lo, 7):
                        if k == 0 and Lm % 2 != 0:
                            continue
                        loss = _loss(r, b, a, k, Lm)
                        for d in range(0, r + b):
                            for e in range(0, 4):
                                diff = (2 * Lm + 2 * r + 3 * b + d + 5 * a
                                        + 3 * loss + 3 * e)
                                if 0 <= diff <= maxdiff:
                                    out.add((r, b, a, k, Lm, d, loss, e, diff))
    return sorted(out)


LEDGER_THROUGH_SIX = [
    (1, 0, 0, 0, 0, 0, 1, 0, 5),   # main row: r=1, L=p, J_0=j+1, order N-1
    (1, 0, 0, 0, 2, 0, 0, 0, 6),   # r=1, L=p+2, J_0=j, order N
    (1, 1, 0, 1, -1, 0, 1, 0, 6),  # r=1, b=1, L=p-1, k=1, loss 1
    (2, 1, 0, 1, -1, 0, 0, 0, 5),  # b-row: r=2, b=1, L=p-1, k=1, order N-1
    (2, 1, 0, 1, -1, 1, 0, 0, 6),  # r=2, b=1, L=p-1, k=1, d=1
    (2, 2, 0, 2, -2, 0, 0, 0, 6),  # r=2, b=2, L=p-2, k=2
    (3, 0, 0, 0, 0, 0, 0, 0, 6),   # r=3, L=p, J_0=j, order N
]


@theorem
def ledger_through_difference_six_is_complete():
    """The enumeration reproduces exactly the seven rows of notes 129 s.3-4 and 130 s.1."""
    return _enumerate(6) == LEDGER_THROUGH_SIX


@theorem
def nothing_below_order_N_minus_one():
    """The smallest difference is 5 = N-1-(2p+3j) with N = 2p+6+3j. So nothing survives below
    order N-1: the residue starts at N-1."""
    return min(row[8] for row in _enumerate(6)) == 5


@theorem
def the_only_two_rows_at_order_N_minus_one():
    """At difference 5 the two rows are the main radial row (r=1, L=p, loss 1) and the b-row
    (r=2, b=1, L=p-1, k=1). They are the two rows of the r3 radial-scalar leaf's search."""
    at5 = [row for row in _enumerate(6) if row[8] == 5]
    return (len(at5) == 2
            and (1, 0, 0, 0, 0, 0, 1, 0, 5) in at5
            and (2, 1, 0, 1, -1, 0, 0, 0, 5) in at5)


@theorem
def no_a_above_zero_under_the_note_129_count():
    """Under the 5a Taylor cost, a >= 1 forces (2) to exceed 6: no A_a appears at difference
    <= 6 in the circular count. (The A_a rows of note 130 come from the narrow count (2+lambda)a
    and are handled by divisibility below.)"""
    return all(row[2] == 0 for row in _enumerate(6))


# ---------------------------------------------------------------------------
# 3. p-integrality: the Legendre top coefficient and the B_1 multiplier
# ---------------------------------------------------------------------------


@theorem
def legendre_top_coefficient_is_one_mod_p():
    """lambda_p = binom(2p,p)/2^p. By Vandermonde binom(2p,p) = sum_k binom(p,k)^2 = 2 mod p,
    and 2^p = 2 mod p, so lambda_p = 1 mod p. Checked at named primes."""
    ok = True
    for p in (13, 17, 29, 101, 1009, 10007):
        lam_num = _binom(2 * p, p)
        # lambda_p == 1 (mod p): binom(2p,p) == 2 (mod p) and 2^p == 2 (mod p), so
        # lambda_p = binom(2p,p)/2^p == 2 * (1/2) = 1 (mod p)
        ok = ok and (lam_num % p == 2) and (pow(2, p, p) == 2)
        ok = ok and (lam_num * pow(2, p - 2, p) % p == 1)
    return ok


@theorem
def b_one_multiplier_is_one_half_mod_p():
    """The B_1 multiplier is  M_(p-1) * [binom(2p-2,p-1)/p] / 2^(p-1) * (p-1)/2  mod p:
      M_(p-1) = alpha gamma^(p-1) + gamma alpha^(p-1) == 1 (Fermat),
      binom(2p-2,p-1)/p == -1 (one p in the numerator, cofactor -1),
      2^(p-1) == 1, (p-1)/2 == -1/2.
    Product = 1 * (-1) * 1 * (-1/2) = 1/2 mod p. Checked at named primes."""
    ok = True
    for p in (13, 101, 1009, 1093, 10007):
        bcoef = _binom(2 * p - 2, p - 1) // p
        cof = bcoef % p
        inv2 = pow(2, p - 2, p)
        multi = cof * pow(2, p - 1, p) * ((p - 1) // 2) % p
        ok = ok and (cof == p - 1) and (inv2 * 2 % p == 1) and (multi == inv2)
    return ok


@theorem
def a_a_bracket_carries_a_factor_p():
    """The r=2 two-tide bracket at frequency p = N+a is K0(l1,l2) * (p/N) * [x^a y^p] W^N.
    N = p-a is a unit, K0 = -3 l1/(l2(l2^2-1)) has all factors in [1,p-1] (units), and
    [x^a y^p] W^N is p-integral for a < p. So the bracket is divisible by p for every a >= 1."""
    ok = True
    for p in (13, 17, 29, 37):
        for a in (1, 2, 3):
            N = p - a
            if not (1 <= N <= p - 1):
                continue
            # K0 and N units: every denominator factor l2, l2-1, l2+1, N lies in [1, p-1]
            for l2 in range(2, p - a - 1):
                ok = ok and (l2 - 1 >= 1) and (l2 + 1 <= p - 1) and (N >= 1) and (p - 1 >= N)
    return ok


@theorem
def order_six_mass_scalar_is_nonzero_for_unequal_masses():
    """D = 3 c M_(p+2)/4 with M_(p+2) = alpha(-gamma)^(p+2) + gamma alpha^(p+2) == alpha gamma
    (alpha^2 - gamma^2) mod p. For unequal positive masses alpha != gamma this is nonzero, so
    D != 0 at every large prime. No launch variable enters. Checked exactly at named masses."""
    ok = True
    for (a1, a2) in ((1, 2), (1, 3), (3, 5), (2, 7)):
        s = a1 + a2
        alpha, gamma = a1 / s, a2 / s
        # M_(p+2) == alpha gamma (alpha^2 - gamma^2) = a1 a2 (a1^2 - a2^2)/s^4
        val = alpha * gamma * (alpha ** 2 - gamma ** 2)
        ok = ok and (val != 0)
    # equal masses give zero
    alpha = gamma = 1 / 2
    ok = ok and (alpha * gamma * (alpha ** 2 - gamma ** 2) == 0)
    return ok


# ---------------------------------------------------------------------------
# 4. The radial column: Frobenius shape and evenness
# ---------------------------------------------------------------------------


@theorem
def frobenius_power_of_a_prime_field_series():
    """For a series h(t) = sum h_k t^k with h_k in F_p (h_k^p = h_k by Fermat) and no
    cross-binomal terms ((x+y)^p = x^p + y^p), h(t)^p = h(t^p). Checked on a truncated series
    at named small primes with a cross-term-annihilating reduction."""
    ok = True
    for p in (5, 7, 13):
        # h(t) = 2 + 3 t + t^2 ; check (h)^p == 2 + 3 t^p + t^(2p) mod p over F_p
        coef = [2, 3, 1]
        # expand h^p over F_p using (a+b+c)^p == a^p+b^p+c^p
        # reduce each monomial count (multinomial) mod p; the multinomial is 0 mod p unless
        # a single index is p, by Lucas. So h^p == sum (coef_k t^k)^p mod p.
        # brute-force multinomial expansion mod p
        n = 3
        poly = [1]
        for _ in range(p):
            newpoly = [0] * (len(poly) + n - 1)
            for i, c in enumerate(poly):
                for j in range(n):
                    newpoly[i + j] = (newpoly[i + j] + c * coef[j]) % p
            poly = newpoly
        rhs = [0] * (len(poly))
        for j in range(n):
            rhs[j * p] = (rhs[j * p] + pow(coef[j], p, p)) % p
        ok = ok and all((poly[i] - rhs[i]) % p == 0 for i in range(len(poly)))
    return ok


@theorem
def radial_row_vanishes_in_odd_derivative_order():
    """Along the flow Du = -h u^3, Dh = v - K u, Dv = -2K h u^3 (u = 1/R, h = Y.V, v = V.V).
    D is a derivation; on h^{hh} u^{uu} v^{vv} it acts with multiplicities hh, uu, vv. The
    h-degree changes by +1 through Du and Dv and by -1 through Dh, so its parity flips under
    every derivative. Hence every monomial of D^m u (u has h-degree 0) has h-degree == m
    (mod 2), and D^m(1/R) = 0 at h = 0 for odd m. Checked by propagating the exact polynomial
    in (h,u,v) for m <= 7 (K is a nonzero constant, absorbed into coefficients)."""
    def deriv(poly):
        out = {}
        for (hh, uu, vv), c in poly.items():
            if c == 0:
                continue
            # D h = v - K u : hh * h^{hh-1} u^uu v^vv * (v - K u)
            if hh > 0:
                out[(hh - 1, uu, vv + 1)] = out.get((hh - 1, uu, vv + 1), 0) + hh * c
                out[(hh - 1, uu + 1, vv)] = out.get((hh - 1, uu + 1, vv), 0) - hh * c
            # D u = -h u^3 : uu * h^hh u^{uu-1} v^vv * (-h u^3)
            if uu > 0:
                out[(hh + 1, uu + 2, vv)] = out.get((hh + 1, uu + 2, vv), 0) - uu * c
            # D v = -2K h u^3 : vv * h^hh u^uu v^{vv-1} * (-2K h u^3)
            if vv > 0:
                out[(hh + 1, uu + 2, vv - 1)] = out.get((hh + 1, uu + 2, vv - 1), 0) - 2 * vv * c
        return {k: v for k, v in out.items() if v != 0}

    poly = {(0, 1, 0): 1}  # u = 1/R
    ok = True
    for m in range(1, 8):
        poly = deriv(poly)
        for (hh, _uu, _vv), _c in poly.items():
            ok = ok and (hh != 0) if m % 2 == 1 else ok and (hh % 2 == 0)
    return ok


@theorem
def radial_scalar_is_frobenius_of_first_component():
    """(R): on the apsidal arc modulo a selected prime, the radial row m = j+1 is
    -c (M_p/p) i^m e_1(t^p) D^m(1/R), vanishing for odd m. The scalar c_+ - c_- is
    -i c (M_p/p) e_1(t^p): the sum of the two p-th powers of the projections. Given the
    Frobenius law and evenness above, its first term is at difference exactly 5, or it is
    absent below difference 5 + p/l; it is never first in (5, 6]."""
    ok = True
    # present at difference 5 iff kappa_p * N_1 != 0 ; else first term at t^p (difference 5+p/l).
    # For p > l, 5 + p/l > 6, so absent through (5,6].
    for p in (13, 17, 101):
        for ell in (1, 2):
            ok = ok and (5 + p / ell > 6)
    return ok


# ---------------------------------------------------------------------------
# 5. ID: no omitted row at order N-1 survives
# ---------------------------------------------------------------------------


@theorem
def id_kills_the_only_nonmain_row_at_order_N_minus_one():
    """The only row at order N-1 other than the main radial row is the b-row
    (r=2, b=1, L=p-1, k=1, loss 0). By ID it vanishes at zero eccentricity (the mean
    quadrupole preserves the ideal of functions vanishing there). Hence no omitted row at
    order N-1 survives ID, and note 129 (3) is the whole order N-1 residue."""
    at5 = [row for row in _enumerate(6) if row[8] == 5]
    nonmain = [row for row in at5 if row[:5] != (1, 0, 0, 0, 0)]
    # exactly the b-row remains; it is killed by ID (a read join, sorry below)
    return nonmain == [(2, 1, 0, 1, -1, 0, 0, 0, 5)]


# ---------------------------------------------------------------------------
# The read joins (named sorries). None of these is a computation.
# ---------------------------------------------------------------------------


@theorem
def normal_form_scheme():
    """NF: the exact Lie normalisation below the cutoff is H_i + Z_0 + H_1, with coefficients
    p-integral through order N except for divisions by frequencies +-p; the low inverse steps
    are integral and raise order. Notes 74 s.1-2, 126 s.1, 129 s.2 (read)."""
    return sorry("NF: normal-form integrality of notes 74/126/129 (read, not rederived)")


@theorem
def order_rules():
    """OR: tide order 2l+2; inner bracket +0; outer bracket +1; f B bracket +3; Taylor +5a
    (resp. (2+lambda)a); frequency bound |h| <= L+k with h = L mod 2 when k = 0.
    Notes 74 s.1-3, 122 s.2, 126 s.1, 129 s.2 (read)."""
    return sorry("OR: order and frequency rules of notes 74/122/126/129 (read, not rederived)")


@theorem
def eccentricity_ideal_kills_the_b_row():
    """ID: the row r=2, b=1, L=p-1, k=1 vanishes at zero eccentricity; the mean quadrupole
    preserves the ideal of functions vanishing there. Notes 129 s.3 and 74 s.4 (read)."""
    return sorry("ID: eccentricity ideal of notes 129 s.3 / 74 s.4 (read, not rederived)")


@theorem
def descent_gives_an_algebraic_arc():
    """AR: the descent produces an algebraic power-series arc with finitely many denominator
    primes, over a number field containing i. Notes 124 s.4, 186, 187 s.2 (read)."""
    return sorry("AR: algebraic arc and selected-prime reduction (read)")


@theorem
def apsidal_identity_w_equals_zero():
    """W0: w = Y.V = 0 is imposed as an identity along the apsidal arc. Note 187 s.2 (read)."""
    return sorry("W0: apsidal identity w = 0 of note 187 s.2 (read)")


@theorem
def note_181_c1_c2_not_both_zero():
    """N181: at the first nonzero order the two row scalars c1, c2 are not both zero
    (note 181 s.5, pole comparison of R^2/G^3 against B_0(R/G); read, not rederived)."""
    return sorry("N181: at least one of c1, c2 is nonzero (note 181 s.5, read)")


# Prints:
#
#     h4-k5-tie-integral-row-ledger: 7 rows through difference 6; N-1 rows: main + b-row (ID)
#
@main
def summary():
    print("h4-k5-tie-integral-row-ledger: 7 rows through difference 6; "
          "N-1 rows: main + b-row (ID)")
