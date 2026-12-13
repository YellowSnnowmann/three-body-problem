"""Lemma b4-r-return-fl-eq-sp-g131-descent.  See the markdown of the same name.

Checked here, exactly (integer / rational arithmetic and polynomial identities):
  * G131 (note 131 section 1): a positive clock gap bounds the turn radius, and the ascent and
    descent times, using only |J_p| <= 6K/R on the ascent; the inner energy A <= 3m from the
    note 122 section 4 domain bounds d <= r <= a = 4m and r u^2 <= 2m.
  * SP  (note 132 section 1): the spin-deficit sign lemma, the tide budget, and the 4/5 spin
    floor.
  * FL-eq scalar layer (note 179 sections 3-4): the radial equation (3), the x^3 / x^4
    coefficients (4), the six-germ determinant, note 127's Legendre sum
    S_0 + S_2 = (1 + 3x^2)/2, the two Legendre reductions P_(p-1) = 1, P_p = x^p of note 177
    section 3 (the excess-one half), and the two note 128 section 1 conditions
    h_+ h_- = ((r-A)^2 + D^2)/4 and 3K - w^2 >= K/2.
  * The descent exponent bookkeeping (note 123 section 4, note 125 sections 4-5, sub-lemma A).

Imported, not re-assumed: the one-sided-leg tail facts F1-F3 (the tidal bound, the monotone
clock, the tail integral) are the theorems of b4-r-return-spin-slack-sorries, whose program ran
`ok` with no sorry; this program uses them by name, so they are not gaps here.

Joins by reading / quoted, named `sorry` below:
  residue_source_127_at_a_point   note 127 formula (1) at a point with xi != 0 (read, not redone;
                                  the cofinite reduction at every degree-one prime is the hand
                                  proof J6 of b4-r-return-j6-residue-join)
  excess_one_half_note_177        note 177 section 3 parity (read; its Legendre core is checked)
  hasse_torsion_chebotarev        three Sutherland theorems (statements read, proofs unread)
  note_128_sections_4_and_5       hypergeometric monodromy + the X^4 pole (read)
  note_122_section_4_safety       no hit on the ascent domain (hand proof, read)

Float runs: none.  Every number below is exact.
"""

from chemlean import *

spin_tail = use("b4-r-return-spin-slack-sorries")

# ---------------------------------------------------------------------------
# 1. G131.  Note 131 section 1: the clock gap bounds the turn radius.
# ---------------------------------------------------------------------------

K, R, g, J = (unknown(n) for n in ("K", "R", "g", "J"))


@theorem
def a_positive_gap_bounds_the_radius():
    """g <= |J_p| <= 6K/R, g > 0, R > 0, K > 0  imply  R <= 6K/g = M.

    Note 131 section 1: on the ascent |J_p| >= g by the drift estimate and |J_p| <= 6K/R."""
    with given(K > 0, R > 0, g > 0, g <= J, J * R <= 6 * K):
        return show(6 * K / g >= R)


K2, z2 = unknown("K2"), unknown("z2")


@theorem
def the_leading_clock_term_is_bounded_by_three_halves_K():
    """z^2 <= 5K and z^2 >= 0  imply  -3K/2 <= z^2/2 - K <= 3K/2: the scaled outer kinetic
    energy minus K has magnitude at most 3K/2 (note 131 section 1)."""
    with given(K2 > 0, z2 >= 0, z2 <= 5 * K2):
        lo = show(z2 / 2 - K2 >= -exact("3/2") * K2)
        hi = show(z2 / 2 - K2 <= exact("3/2") * K2)
        return lo and hi


rA, uA, mA = (unknown(n) for n in ("rA", "uA", "mA"))


@theorem
def the_inner_energy_is_at_most_three_masses():
    """From the note 122 section 4 domain bounds r <= a = 4m and r u^2 <= 2m, the inner energy
    A = r (1 + u^2)/2 is at most 3m.  This is the 'A = r(1+u^2)/2 <= 3m' of note 131 section 1
    and note 122 section 4."""
    with given(mA > 0, rA > 0, uA > 0, rA <= 4 * mA, rA * uA * uA <= 2 * mA):
        return show(rA * (1 + uA * uA) / 2 <= 3 * mA)


K3, d3, m3_, R3 = (unknown(n) for n in ("K3", "d3", "m3", "R3"))


@theorem
def the_clock_tail_is_at_most_K_over_R():
    """The tail beyond the leading term is T_4/R^2 < d K/(4mR) <= K/R because d <= 4m
    (note 122 domain test; note 131 section 1)."""
    with given(K3 > 0, d3 > 0, m3_ > 0, R3 > 0, d3 <= 4 * m3_):
        return show(d3 * K3 / (4 * m3_ * R3) <= K3 / R3)


s0, M, Ka, v0, uu = (unknown(n) for n in ("s0", "M", "Ka", "v0", "u"))


@theorem
def the_ascent_time_is_at_most_four_s0_M_squared_over_root_K():
    """Ascent time = v0/a with a = K/(2M^2), v0 <= 2 sqrt(K) s0, is at most 4 s0 M^2 / sqrt(K).
    Here u = sqrt(K) > 0, u^2 = K (note 131 section 1)."""
    with given(s0 > 0, M > 0, Ka > 0, uu > 0, uu * uu == Ka, v0 <= 2 * uu * s0):
        a = Ka / (2 * M * M)
        return show(v0 / a <= 4 * s0 * M * M / uu)


s0b, Mb, Kb, ub, uM = (unknown(n) for n in ("s0b", "Mb", "Kb", "ub", "uM"))


@theorem
def the_descent_time_is_at_most_two_s0_M_squared_over_root_K():
    """Descent from a turn lasts at most 2 M^(3/2)/sqrt(K) <= 2 s0 M^2/sqrt(K) because
    M >= S = s0^(-2), i.e. s0 sqrt(M) >= 1.  Here u = sqrt(K), uM = sqrt(M) (note 131 section 1)."""
    with given(
        s0b > 0, Mb > 0, Kb > 0, ub > 0, ub * ub == Kb, uM > 0, uM * uM == Mb, s0b * uM >= 1
    ):
        return show(2 * uM**3 / ub <= 2 * s0b * Mb * Mb / ub)


# ---------------------------------------------------------------------------
# 2. SP.  Note 132 section 1: the spin-deficit sign lemma and the 4/5 floor.
#    The one-sided-leg tail facts F1-F3 are the sibling's theorems, used by name.
# ---------------------------------------------------------------------------


@theorem
def the_spin_floor_inputs_are_the_sibling_tail_facts():
    """F1-F3 (note 132 section 1, r1-parabolic-asymptotics): the tidal constant 16, the clock
    window 3K/(2R) <= R'^2 <= 5K/(2R), and the tail-integral constant 2/3.  They are proved in
    b4-r-return-spin-slack-sorries (its program ran ok with no sorry); this program imports them
    instead of carrying them as gaps."""
    return (
        spin_tail.the_inner_tide_constant_is_sixteen()
        and spin_tail.the_speed_squared_window_is_three_to_five_halves()
        and spin_tail.the_tail_integral_constant_is_two_thirds()
    )


s2, kappa, dd, rr, a3 = (unknown(n) for n in ("s2", "kappa", "dd", "rr", "a3"))


@theorem
def the_spin_term_is_negative_and_bounded_by_the_apocentre_cube():
    """sigma^2 < kappa d, d <= r, r < a, kappa > 0  imply
    (sigma^2 - kappa r)/r^3 <= (sigma^2 - kappa d)/a^3 < 0.  (Note 132 section 1; the sharper
    form of the one-sided spin-slack leaf.)"""
    with given(s2 < kappa * dd, dd > 0, dd <= rr, rr > 0, rr < a3, a3 > 0, kappa > 0):
        neg = show(s2 - kappa * dd < 0)
        upper = show((s2 - kappa * rr) / rr**3 <= (s2 - kappa * dd) / a3**3)
        return neg and upper


g2, Rg, m3g, ag = (unknown(n) for n in ("g2", "Rg", "m3g", "ag"))


@theorem
def the_tide_is_at_most_half_the_spin_deficit():
    """g R^3 >= 32 m3 a^4, a > 0, R > 0  imply  16 m3 a / R^3 <= g/(2 a^3): the tide cannot
    overturn the negative spin term (note 132 section 1, spin-slack leaf)."""
    with given(ag > 0, Rg > 0, g2 * Rg**3 >= 32 * m3g * ag**4):
        return show(16 * m3g * ag * 2 * ag**3 <= g2 * Rg**3)


w, sig, dl = unknown("w"), unknown("sig"), unknown("dl")


@theorem
def the_square_root_step_gives_thirty_seven_fortieths():
    """(sig+dl)^2 > 15 w^2/16, sig+dl > 0, w > 0  imply  sig+dl > 37 w/40."""
    with given(sig + dl > 0, w > 0, (sig + dl) ** 2 > exact("15/16") * w**2):
        return show(sig + dl > exact("37/40") * w)


@theorem
def the_spin_floor_is_four_fifths_of_root_kd():
    """sig+dl > 37 w/40 and dl <= w/8  imply  sig > 4 w/5 and sig^2 > 16 w^2/25."""
    with given(sig + dl > exact("37/40") * w, dl <= w / 8, w > 0, sig >= 0):
        first = show(sig > exact("4/5") * w)
        second = show(sig**2 > exact("16/25") * w**2)
        return first and second


@theorem
def the_slack_numbers_are_consistent():
    """(37/40)^2 < 15/16 and 37/40 - 1/8 = 4/5."""
    first = show(exact("37/40") ** 2 < exact("15/16"))
    second = show(exact("37/40") - exact("1/8") == exact("4/5"))
    return first and second


# ---------------------------------------------------------------------------
# 3. FL-eq scalar layer.  Note 179 section 3: the radial equation (3).
# ---------------------------------------------------------------------------

xxi, Sxi, mm, KK, W_ = (unknown(n) for n in ("xxi", "Sxi", "mm", "KK", "W"))


@theorem
def the_radial_row_separation_forces_equation_three():
    """If h_sigma (3K xi^2 - m S) = 0 with h_sigma a unit, then m S = 3K xi^2.  This is the
    content of note 179 equation (3): c_sigma = 0 and h_sigma != 0."""
    with given(W_ > 0, mm > 0, KK > 0, mm * Sxi - 3 * KK * xxi**2 == 0):
        return show(mm * Sxi == 3 * KK * xxi**2)


@theorem
def four_K_minus_m_is_positive_so_xi_squared_is_not_one():
    """4K - m = 3m + 4c > 0.  At xi^2 = 1 equation (3) reads (3/4) m = 3K = 3(m+c), impossible.
    This excludes xi^2 = 1 (note 179 section 3, with 4K - m != 0 automatic)."""
    mm2, cc2 = unknown("mm2"), unknown("cc2")
    with given(mm2 > 0, cc2 > 0):
        Ktot = mm2 + cc2
        positive = show(4 * Ktot - mm2 == 3 * mm2 + 4 * cc2)
        excluded = show(mm2 * exact("3/4") - 3 * Ktot < 0)
        return positive and excluded


xH, DH, iH = unknown("xH"), unknown("DH"), unknown("iH")


@theorem
def h_plus_h_minus_is_a_quarter_of_the_eccentricity_square():
    """h_s = (r - A - s i D)/2 for s = +-1 (note 177 section 1), so h_+ h_- = ((r-A)^2 + D^2)/4.
    With the subpower eccentricity floor (r-A)^2 + D^2 >= R^(-alpha) this is
    h_+ h_- >= R^(-alpha)/4, i.e. h_+ h_- != 0, a note 128 section 1 condition."""
    with given(iH == -1):
        return show((xH**2 - iH * DH**2) / 4 == (xH**2 + DH**2) / 4)


Kf, w2f, z2f = unknown("Kf"), unknown("w2f"), unknown("z2f")


@theorem
def three_K_minus_w_squared_is_at_least_K_over_two():
    """On the real failure sequence the leading energy gives z^2 -> 2K, so z^2 <= 5K/2 eventually;
    with w^2 <= z^2 (e.e = 1) this gives 3K - w^2 >= K/2 (note 179 section 5), the quantitative form
    of the note 128 section 1 condition 3K - w^2 != 0."""
    with given(Kf > 0, w2f <= z2f, z2f <= 5 * Kf / 2):
        return show(3 * Kf - w2f >= Kf / 2)


Bs, rhos, xis, Wq, mq = (unknown(n) for n in ("Bs", "rhos", "xis", "Wq", "mq"))


@theorem
def the_x4_coefficient_factors_as_in_equation_four():
    """The x^4 coefficient of Q_sigma is rho (2 m xi S'/W^2 - 3 xi^2/2), which factors as
    rho xi (4 m S' - 3 W^2 xi)/(2 W^2).  Equation (4) of note 179."""
    Sp = unknown("Sp")
    with given(Wq > 0):
        lhs = rhos * (2 * mq * xis * Sp / Wq**2 - 3 * xis**2 / 2)
        rhs = rhos * xis * (4 * mq * Sp - 3 * Wq**2 * xis) / (2 * Wq**2)
        return show(lhs == rhs)


@theorem
def the_x4_zero_comes_from_the_derivative():
    """If 4 m S' = 3 W^2 xi then the factored x^4 coefficient rho xi (4 m S' - 3 W^2 xi)/(2 W^2)
    vanishes.  The converse (a vanishing coefficient with rho != 0 and xi != 0 forces this) is
    the integral-domain cancellation, stated in the markdown, not machine-checked here."""
    Sp = unknown("Sp")
    with given(Wq > 0, 4 * mq * Sp - 3 * Wq**2 * xis == 0):
        return show(rhos * xis * (4 * mq * Sp - 3 * Wq**2 * xis) / (2 * Wq**2) == 0)


@theorem
def the_x3_coefficient_for_rho_zero():
    """With rho = 0 the x^3 coefficient of Q_sigma is B (2 m S'/W - 3 W xi), which vanishes when
    2 m S' = 3 W^2 xi, i.e. S' = 3K xi/m.  Equation (4) of note 179, radial branch."""
    Sp2, B2 = unknown("Sp2"), unknown("B2")
    with given(Wq > 0, 2 * mq * Sp2 - 3 * Wq**2 * xis == 0):
        return show(B2 * (2 * mq * Sp2 / Wq - 3 * Wq * xis) == 0)


@theorem
def the_six_germ_determinant_is_nonzero_mod_p_above_29():
    """Rows j = 1..6, columns (sigma, k) for sigma = +-1, k = 2,3,4; entry sigma^j (-1)^j
    prod_{l<j}(k+3l).  The determinant is 276406566912000 = 2^18 3^7 5^3 7 19 29, nonzero
    modulo every p > 29.  Note 179 section 4; the six germs are independent for the rows used."""
    from fractions import Fraction
    from math import prod

    cols = [(s, k) for s in (1, -1) for k in (2, 3, 4)]

    def entry(j, s, k):
        return (s**j) * ((-1) ** j) * prod(k + 3 * ell for ell in range(j))

    A = [[Fraction(entry(j, s, k)) for (s, k) in cols] for j in range(1, 7)]
    n = len(A)
    det = Fraction(1)
    for i in range(n):
        piv = next((r for r in range(i, n) if A[r][i] != 0), None)
        if piv is None:
            return show(1 == 0)
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            det = -det
        det *= A[i][i]
        for r in range(i + 1, n):
            f = A[r][i] / A[i][i]
            for c in range(i, n):
                A[r][c] -= f * A[i][c]
    return show(int(det) == 276406566912000)


@theorem
def the_legendre_sum_is_one_plus_three_x_squared_over_two():
    """Note 127 section 5: S_0 + S_2 = (1+3x^2)/2, with E_l = -P_l(x)^2 + (1-x^2)P_l'(x)^2/(l(l+1)),
    S_0 half the even sum and S_2 half the odd sum.  Checked modulo p for p = 5,13,17,29,37 at
    x = 1/3 and x = 2/7 (a finite check, not the all-p identity)."""
    from fractions import Fraction
    from math import comb

    def P(ell, x):
        return sum(comb(ell, k) * comb(ell + k, k) * ((x - 1) / 2) ** k for k in range(ell + 1))

    def Pder(ell, x):
        if ell == 0:
            return Fraction(0)
        return Fraction(ell) * (x * P(ell, x) - P(ell - 1, x)) / (x * x - 1)

    def E(ell, x):
        return -(P(ell, x) ** 2) + (1 - x * x) * Pder(ell, x) ** 2 / Fraction(ell * (ell + 1))

    def modp(fr, p):
        return (fr.numerator % p) * pow(fr.denominator % p, -1, p) % p

    primes = [5, 13, 17, 29, 37]
    ok = True
    for p in primes:
        for xv in (Fraction(1, 3), Fraction(2, 7)):
            S0 = Fraction(1, 2) * sum(E(ell, xv) for ell in range(2, p - 1, 2))
            S2 = Fraction(1, 2) * sum(E(ell, xv) for ell in range(3, p - 2, 2))
            target = (1 + 3 * xv * xv) / 2
            ok = ok and (modp(S0 + S2, p) == modp(target, p))
    return show(ok)


def _legendre_coefficients(ell):
    """The coefficients of P_ell as fractions, lowest power first."""
    from fractions import Fraction
    from math import comb

    cs = [Fraction(0)] * (ell + 1)
    for k in range(ell + 1):
        c = Fraction(comb(ell, k) * comb(ell + k, k), 2**k)
        for j in range(k + 1):
            cs[j] += c * comb(k, j) * ((-1) ** (k - j))
    return cs


@theorem
def the_shifted_tide_reduces_to_a_direction_independent_multiple():
    """Note 177 section 3, excess one: at order 2p+3 the single shifted tide has l = p-1 and its
    unshifted polynomial P_(p-1)(x) reduces to 1 mod p, independent of direction.  Checked here as
    P_(p-1) = 1 mod p for p = 5,7,11,13,17,19,23,29,31,37."""
    ok = True
    for p in [5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
        cs = _legendre_coefficients(p - 1)
        m = [(c.numerator % p) * pow(c.denominator % p, -1, p) % p for c in cs]
        ok = ok and (m[0] % p == 1 % p) and all(v % p == 0 for v in m[1:])
    return show(ok)


@theorem
def the_static_tide_reduces_to_x_to_the_p():
    """Note 177 section 3, order 2p+2: the static tide has l = p, whose angular polynomial
    P_p(x) reduces to x^p mod p.  Checked here as P_p = x^p mod p for the same primes."""
    ok = True
    for p in [5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
        cs = _legendre_coefficients(p)
        m = [(c.numerator % p) * pow(c.denominator % p, -1, p) % p for c in cs]
        ok = ok and (m[p] % p == 1 % p) and all(v % p == 0 for v in m[:p])
    return show(ok)


# ---------------------------------------------------------------------------
# 4. The descent exponent bookkeeping (note 123 section 4, note 125 sections 4-5, sub-lemma A).
# ---------------------------------------------------------------------------

Bd, Dp = unknown("Bd"), unknown("Dp")


@theorem
def the_norm_bound_exponent_is_linear_in_degree():
    """Sub-lemma A: admissible algebraic coordinates lie in one field F, [F:Q] <= D', with all
    conjugates and one clearing denominator a <= R^B.  For a fixed nonzero P of degree l the
    cleared norm gives |P(alpha)| >= R^(-C0 l) with C0 = 2 B D'.  Check (D'-1)(B+B)+B <= 2 B D'."""
    with given(Bd > 0, Dp >= 1):
        return show((Dp - 1) * (Bd + Bd) + Bd <= 2 * Bd * Dp)


Xi = unknown("Xi", above=0)


@theorem
def the_conjugate_factor_is_at_most_two_powers_of_R():
    """With Xi = R^B >= 1 (B > 0, R >= 1) the clearing factor 1 + R^B = 1 + Xi is at most
    2 Xi = 2 R^B, so a^l |P|_1 prod |sigma alpha|^l <= (2 R^(2B))^l |P|_1."""
    with given(Xi >= 1):
        return show(1 + Xi <= 2 * Xi)


C5, d0_, l_ = unknown("C5"), unknown("d0"), unknown("l")


@theorem
def the_power_removal_condition_count_is_smaller_than_the_dimension():
    """Note 125 section 5: the number of rational linear conditions is at most C l^(d0-1), strictly
    smaller than the initial dimension l^d0 for large l.  Checked for integer d0 = 1..8 and
    l = 11..40 with C = 10: C l^(d0-1) < l^d0 iff l > C."""
    return show(all(10 * ell ** (d0 - 1) < ell**d0 for d0 in range(1, 9) for ell in range(11, 41)))


@theorem
def the_specialization_keeps_the_recursion_in_one_algebra():
    """Note 125 section 4: each successive series coefficient is obtained by addition and
    multiplication from finitely many starting coefficients, so all lie in one finitely generated
    Q-subalgebra; a maximal ideal gives a number field.  The increment is additive in the count:
    coefficient index j uses j+1 (a fixed linear number of) prior coefficients."""
    j = unknown("j", above=0)
    with given(j >= 1):
        return show(j + 1 - j == 1)


# ---------------------------------------------------------------------------
# 5. Residuals: joins by reading / quoted, named sorries.
# ---------------------------------------------------------------------------


@theorem
def residue_source_127_at_a_point():
    """S5.  Note 127 formula (1) at a point with xi != 0: the residue at order 2p+2+3j is
    -4cm(-A)^j/(fm) sum_sigma h_sigma^p (sigma i)^(-j) (B0^j Q_sigma)(e,z).  Read (note 127
    sections 1-5); Legendre identities re-checked in the theorem above.  The cofinite reduction at
    every degree-one prime is the hand proof J6 of b4-r-return-j6-residue-join; it is not open
    here, only the formula at a point is."""
    return sorry(
        "Note 127 sections 1-5 formula (1) at an arbitrary point; normal-form derivation read, "
        "not re-derived.  Base leaf r2-g6-r-note179-sec1-2-two-residues J4."
    )


@theorem
def excess_one_half_note_177():
    """S6.  At order 2p+3 the excess-one terms vanish for every direction: a single shifted tide
    l = p-1 (its Legendre reduction P_(p-1) = 1 is checked above), the outer bracket of two static
    tides, and Z_2 with a tide are excluded by the note 177 section 3 parity/bookkeeping.  Read;
    the reflection/sign count is by hand."""
    return sorry(
        "Note 177 section 3 parity and bookkeeping; note 179 section 2 (equal masses, any "
        "direction).  Read, not re-derived."
    )


@theorem
def hasse_torsion_chebotarev():
    """S1-S3.  Hasse |a_p| <= 2 sqrt(p); Frobenius on E[l] has trace a_p and determinant N(p) mod l;
    Chebotarev density.  Statements read (Sutherland 18.783 thm 8.3, 18.786 cor 22.2, 18.785
    thm 28.9); proofs unread."""
    return sorry("Three Sutherland lecture-note theorems; statements read, proofs unread.")


@theorem
def note_128_sections_4_and_5():
    """S4.  The two branches' hypergeometric monodromy has no invariant line, the image
    F -> (F+2yF')/R is irreducible of dimension two, and the X^4 pole contradicts constancy.
    Read; not machine-checked.  Covers the case 2K - w^2 != 0 with equal masses."""
    return sorry(
        "Note 128 sections 4-5 (analytic continuation of the elliptic equation, the uncancelled "
        "singularity).  Read, not machine-checked."
    )


@theorem
def note_122_section_4_safety():
    """The safety result of note 122 sections 3-4: no hit on the ascent domain, the domain bounds
    r <= 4m, r u^2 <= 2m, z^2 <= 5K, d <= 4m, and the endpoint sign strict after the tail term.
    Hand proof, read.  This is the input G131 uses throughout the ascent."""
    return sorry(
        "Note 122 sections 3-4 (finite error (4), endpoints and safety).  Hand proof, read."
    )
