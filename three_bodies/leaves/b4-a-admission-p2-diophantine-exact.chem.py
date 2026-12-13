"""Leaf b4-a-admission-p2-diophantine-exact of LEAF_B.md.

The exact rational-arithmetic P2 equality test at the section, corrected on the
non-generic locus.  Covers inventory residual a-admission-r24.

What this version corrects against the earlier attempt of the same stem:
  (C1) the loose identity "Delta = D - Phi" (b4-x section 4 and section 6; its sign form is (J-A)
       of c3-p2-s1-l3) is FALSE as an identity (a speed is not an energy).  The exact
       identity is Delta = (F - Phi)/(S (v + v*)); only the sign was ever used, and the
       corrected identity gives the sign directly and also the exact zero set.  The sign form
       itself, sign(Delta) = sign(D - Phi), is TRUE and is reproduced.
  (C2) the headline "P2 equality is decided exactly off the rational-square locus" is too
       strong.  The exact arithmetic is a SOUND SEMI-DECISION OF NON-EQUALITY (it can prove
       Delta != 0 and its sign, never Delta = 0), and only above the threshold S^2 > C_F b2 d q.
  (C3) the earlier "named sorry W" is replaced by a cited, proved-conditional bound with an
       EXPLICIT constant: |Phi| <= C_F/S^2, C_F = 32 sqrt(2) K a^2, which is Theorem 2(v) of
       r2-g5-p2-equality-as-exact-energy-integral.  So the constant is effective, not a letter.

JOINS BY READING (no program checks them):
  (J-ID)  exact identity Delta = (F - Phi)/(S (v + v*)), F = S w - 2K, w = v^2 + b2/S^2,
          Phi = F at the critical speed.  Proved exactly in the program (section 1).
  (J-W')  |Phi| <= C_F/S^2 with C_F = 32 sqrt(2) K a^2, for S >= S* = max(1, 2a, 2 c2/K),
          c2 = H^2 + 48 K a^2 (the family hypothesis of Theorem 2): Theorem 2(v) of
          r2-g5-p2-equality-as-exact-energy-integral (read), which is proved-conditional there
          on H16, (H) and J1 to J4.  Here it enters as a `given` bound.  The constant
          2 sqrt(2)/3 * 48 = 32 sqrt(2) is checked in the program.
  (J-NF)  NF_1: Phi = d_4/S^2 + d_6/S^3 + rho with |rho| <= C_1 S^(-7/2), uniform on the
          compact family; pins C_5 = sup|d_6| + C_1 S0^(-1/2).  Named sorry.
  (J-D4)  the closed form d_4 = (K mu a^2/(2m))[1 - 6|A|^2 - 3 (s.e)^2/(m a) + 15 (A.e)^2]
          and the orbit mean (b4-x-integration-p2-equality; read).
  (J-SF)  a positive rational is a rational square iff every prime has even valuation.
  (J-L)   later crossings: Theorem N of r2-g5-p2-ivt-criterion-for-later-preimages (read),
          conditional on H16, H_ret, NICE and SIGN; and L2 (no height bound at a later crossing).

Sources: p2-rational-start-diophantine.md and .chem.py (read); CORE-c3-p2.md (read);
r2-g5-p2-equality-as-exact-energy-integral.md (read); b4-x-integration-p2-equality.md (read);
r2-g5-p2-ivt-criterion-for-later-preimages.md (read); CORE-c1-drift.md, note 16 (quoted only,
as H16).  No float is used.
"""

from fractions import Fraction as Q
from math import gcd, isqrt

from chemlean import *


def must(claim):
    """Exact arithmetic claim.  `show` ignores a False bool, so fail loudly."""
    if not claim:
        raise AssertionError("exact claim is false")
    return True


# ============================================================ 1. the exact identity and its sign
#
# D(v) = S (v^2 + b2/S^2) - 2K  is the leading outer energy times S (= F at the section).
# D(v) - D(v*) = S (v^2 - v*^2) = S (v - v*)(v + v*).  So  Delta = v - v* is EXACTLY
# (D(v) - D(v*)) / (S (v + v*)), not D - Phi.  S(v + v*) > 0 for v >= 0, v* > 0.


@theorem
def delta_is_the_energy_defect_over_S_v_plus_vstar():
    """D(v) = S (v^2 + b2/S^2) - 2K.  Then (D(v) - D(v*))/(S (v + v*)) = v - v* = Delta:
    the exact identity behind the loose 'Delta = D - Phi' convention.  Hence
    sign(Delta) = sign(D - Phi) and {Delta = 0} = {D = Phi}."""
    S, v, vs = unknown("S", above=0), unknown("v"), unknown("vstar")
    b2, K = unknown("b2", above=0), unknown("K")
    D = S * (v**2 + b2 / S**2) - 2 * K
    Phi = S * (vs**2 + b2 / S**2) - 2 * K
    with given(v >= 0, vs > 0):
        return show((D - Phi) / (S * (v + vs)) == v - vs)


# ============================================================ 2. numerator, floor, threshold
#
# F = S w - 2K with S = n/d, w = p/q, 2K = a2/b2 in lowest terms.  Then F = N/(b2 d q),
# N = b2 n p - a2 d q a whole number.  Off the locus N != 0 gives the exact floor |F| >= 1/(b2 d q).


def numerator_N(a2, b2, n, d, p, q):
    return b2 * n * p - a2 * d * q


@theorem
def F_is_the_whole_number_over_the_denominator():
    """(n/d)(p/q) - a/b = (b n p - a d q)/(b d q): an exact rational identity."""
    n, d, p, q = (unknown(x, above=0) for x in ("n", "d", "p", "q"))
    a, b = unknown("a", above=0), unknown("b", above=0)
    return show((n / d) * (p / q) - a / b == (b * n * p - a * d * q) / (b * d * q))


@theorem
def a_nonzero_numerator_gives_the_exact_floor():
    """N = b2 n p - a2 d q a nonzero whole number, so |N| >= 1 and |F| = |N|/(b2 d q)
    >= 1/(b2 d q).  Exact for every such N (given |N| >= 1)."""
    Nv, b2, dd, q = (unknown(x, above=0) for x in ("N", "b2", "d", "q"))
    with given(abs(Nv) >= 1):
        return show(abs(Nv / (b2 * dd * q)) >= 1 / (b2 * dd * q))


@theorem
def the_floor_beats_the_bound_at_the_stated_threshold():
    """Floor 1/(b2 d q) against the work bound C/S^2: if S^2 > C b2 d q then 1/(b2 d q) > C/S^2."""
    S, b2, dd, q = (unknown(x, above=0) for x in ("S", "b2", "d", "q"))
    C = unknown("C", above=0)
    with given(C * b2 * dd * q < S**2):
        return show(1 / (b2 * dd * q) - C / S**2 > 0)


# ============================================================ 3. off the locus: exact sign (fate)
#
# Given N != 0 and the threshold, |F| > C/S^2 >= |Phi|, so F - Phi has the sign of F = sign(N).
# This is sharper than the earlier "Delta != 0": it decides the FATE (fast escape or turn).


@theorem
def off_the_locus_above_the_threshold_a_fast_escape():
    """N >= 1 (so F > 0), |Phi| <= C/S^2, S^2 > C b2 d q: then F - Phi > 0, so Delta > 0:
    the state escapes with speed to spare.  Exact, and the sign is `+`."""
    Nv, b2, dd, q = (unknown(x, above=0) for x in ("N", "b2", "d", "q"))
    S, C, Phi = unknown("S", above=0), unknown("C", above=0), unknown("Phi")
    F = Nv / (b2 * dd * q)
    g = 1 / (b2 * dd * q)
    with given(Nv >= 1, Phi <= C / S**2, -Phi <= C / S**2, C * b2 * dd * q < S**2):
        return show(F - Phi >= g - C / S**2) and show(g - C / S**2 > 0) and show(F - Phi > 0)


@theorem
def off_the_locus_above_the_threshold_a_turn():
    """N <= -1 (so F < 0), |Phi| <= C/S^2, S^2 > C b2 d q: then Phi - F > 0, so Delta < 0:
    the state turns.  Exact, and the sign is `-`."""
    Np, b2, dd, q = (unknown(x, above=0) for x in ("Np", "b2", "d", "q"))
    S, C, Phi = unknown("S", above=0), unknown("C", above=0), unknown("Phi")
    F = -Np / (b2 * dd * q)
    g = 1 / (b2 * dd * q)
    with given(Np >= 1, Phi >= -C / S**2, C * b2 * dd * q < S**2):
        return show(Phi - F >= g - C / S**2) and show(g - C / S**2 > 0) and show(Phi - F > 0)


@theorem
def off_the_locus_alone_does_not_reach_the_threshold():
    """The correction (C2): off-locus (N != 0) is NOT enough.  Masses 1, 3, 2 (2K = 12), S = 1,
    w = 1: N = 1*1*1 - 12*1*1 = -11 != 0, yet S^2 = 1 <= C b2 d q for every C >= 1.  So the exact
    test is silent on this off-locus state.  The threshold is a genuine extra condition."""
    N = numerator_N(12, 1, 1, 1, 1, 1)
    must(N == -11 and N != 0)
    must(Q(1) ** 2 <= Q(1) * 1 * 1 * 1)  # S^2 <= C b2 d q at C = 1
    return show(N != 0)


# ============================================================ 4. the explicit work bound (J-W')
#
# C_W = 48 K a^2 (r2-g5-p2-equality-as-exact-energy-integral), and C_F = (2 sqrt2/3) C_W.
# (2 sqrt2/3 * 48)^2 = (32 sqrt2)^2 = 2048 exactly, so C_F = 32 sqrt(2) K a^2 is explicit.
# Theorem 2 states this bound for S >= S* = max(1, 2a, 2 c2/K), c2 = H^2 + 48 K a^2; that is the
# family hypothesis, and it is kept as a hypothesis of Theorem D below.


@theorem
def the_explicit_work_bound_constant_is_32_root_two_K_a_squared():
    """C_W = 48 K a^2, C_F = (2 sqrt2/3) C_W = 32 sqrt2 K a^2: in exact rationals,
    (2 sqrt2/3 * 48)^2 = (32 sqrt2)^2 = 2048.  So |Phi| <= C_F/S^2 (J-W') has an explicit C_F."""
    return show(Q(2, 3) ** 2 * 2 * Q(48) ** 2 == Q(32) ** 2 * 2) and show(Q(32) ** 2 * 2 == 2048)


# ============================================================ 5. F = 0 iff 2 K S is a square
#
# With w = u^2 (u = |V| rational), F = S u^2 - 2K = ((S u)^2 - 2 K S)/S.  So F = 0 exactly when
# 2 K S is the square of the rational number S u.  The true locus is {N = 0} = {S w = 2K}, for
# EVERY rational w; the rational-square condition is only its w = u^2 part.


@theorem
def F_vanishes_exactly_when_two_KS_is_a_square():
    """S u^2 - 2K = ((S u)^2 - 2 K S)/S; the right side is 0 iff (S u)^2 = 2 K S."""
    S, K, u = unknown("S", above=0), unknown("K", above=0), unknown("u")
    return show(S * u**2 - 2 * K == ((S * u) ** 2 - 2 * K * S) / S)


def squarefree_part(n):
    """The squarefree part s of a positive whole number n, with n = s m^2."""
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


def is_rational_square(num, den):
    """Whether the positive rational num/den (lowest terms) is the square of a rational."""
    must(num > 0 and den > 0)
    return squarefree_part(num) == 1 and squarefree_part(den) == 1


@theorem
def the_rational_square_test_is_exact_on_a_grid():
    """num/den, in lowest terms, is a rational square iff num and den are each perfect squares.
    Checked on a grid against integer square roots, no hypothesis."""
    for num in range(1, 90):
        for den in range(1, 90):
            if gcd(num, den) != 1:
                continue
            rn, rd = isqrt(num), isqrt(den)
            exact_square = rn * rn == num and rd * rd == den
            if is_rational_square(num, den) != exact_square:
                return False
    return True


@theorem
def twelve_is_not_a_rational_square_but_sixteen_is():
    """2K S = 12 is not a rational square (J-SF, 3-adic parity); 16 and 36 are."""
    return (
        show(not is_rational_square(12, 1))
        and show(is_rational_square(16, 1))
        and show(is_rational_square(36, 1))
    )


@theorem
def on_the_locus_a_rational_start_has_F_zero():
    """Masses (1/2, 1/2, 1): K = 2, 2K = 4 = 2^2.  At S = 4, w = 1: 2KS = 16 is a square and
    F = 4*1 - 4 = 0 exactly with rational speed 1.  The floor is silent here."""
    K = Q(1, 2) + Q(1, 2) + 1
    F = Q(4) * Q(1) - 2 * K
    must(K == 2)
    must(is_rational_square(16, 1))
    return show(F == 0)


@theorem
def a_general_rational_speed_can_give_F_zero_off_the_square_locus():
    """The true locus is {N = 0} = {S w = 2K}, for ANY rational w.  Masses 1, 3, 2 (2K = 12),
    S = 7, w = 12/7 (not a perfect square): F = 0 and N = 0, yet 2 K S = 84 is not a square.
    So {2 K S a square} is only the w = u^2 part of the locus; the N-test handles the rest."""
    a2, b2 = 12, 1
    n, d, p, q = 7, 1, 12, 7
    N = numerator_N(a2, b2, n, d, p, q)
    F = Q(n, d) * Q(p, q) - Q(a2, b2)
    must(N == 0 and F == 0)
    must(not is_rational_square(84, 1))
    return show(F == 0)


@theorem
def off_the_locus_the_start_is_excluded_above_the_threshold():
    """Masses 1, 3, 2 with a = 1: 2K = 12, C_F = 32 sqrt2 K a^2 = 192 sqrt2 < 272.  S = 25,
    w = 1: 2 K S = 300 is not a rational square, N = 13, |F| = 13; with C = 272 >= C_F,
    C/S^2 = 272/625 < 1 <= |F| and S^2 = 625 > C b2 d q = 272.  Genuinely excluded above the
    true threshold.  (The earlier S = 7, C = 12 was below the true C_F = 192 sqrt2 and so did
    not meet the threshold at all.)"""
    a2, b2 = 12, 1
    n, d, p, q = 25, 1, 1, 1
    N = numerator_N(a2, b2, n, d, p, q)
    F = Q(n, d) * Q(p, q) - Q(a2, b2)
    C = Q(272)
    must(not is_rational_square(300, 1))
    must(N == 13 and abs(F) == 13)
    must(C * C > 2 * 192**2)  # 272 > 192 sqrt2 = C_F at K = 6, a = 1
    must(Q(1, b2 * d * q) == 1 and C / Q(n, d) ** 2 == Q(272, 625))
    return show(abs(F) > C / Q(n, d) ** 2 and Q(n, d) ** 2 > C * b2 * d * q)


# ============================================================ 6. the on-locus second-order term
#
# On the locus F = D = 0, Delta = -Phi/(S (v + v*)), so x in Sigma iff Phi = 0.
# Phi = d_4/S^2 + d_6/S^3 + ... (J-NF).  For a circular inner orbit
#   d_4 = (K mu a^2/(2m)) (1 - 3 cos^2 i),  cos^2 i = (s.e)^2/(m a),
# c_2 = d_4/(2K) the S^-2 coefficient.  The correction is NOT identically zero; it vanishes
# exactly at the magic angle cos^2 i = 1/3.  For RATIONAL inner data d_4 is an explicit element
# of Q(sqrt(D)), D = |q|^2, so 'd_4 = 0' and 'sign(d_4)' are exactly decidable (the a1-a4 tower).

C_TOT = Q(6)
MU_IN = Q(1) * Q(3) / Q(4)
M_IN = Q(4)
D4_PREFACTOR = C_TOT * MU_IN / M_IN * Q(1, 2)


@theorem
def on_the_locus_a_negative_phi_escapes():
    """On the locus F = D = 0, Delta = -Phi/(S(v+v*)).  With S(v+v*) > 0, Phi < 0 gives
    Delta > 0."""
    S, v, vs, Phi = unknown("S", above=0), unknown("v"), unknown("vstar"), unknown("Phi")
    with given(v >= 0, vs > 0, Phi < 0):
        return show(-Phi / (S * (v + vs)) > 0)


@theorem
def on_the_locus_a_positive_phi_turns():
    """On the locus F = D = 0, Phi > 0 gives Delta < 0: the state turns."""
    S, v, vs, Phi = unknown("S", above=0), unknown("v"), unknown("vstar"), unknown("Phi")
    with given(v >= 0, vs > 0, Phi > 0):
        return show(-Phi / (S * (v + vs)) < 0)


@theorem
def on_the_locus_equality_holds_iff_Phi_is_zero():
    """On the locus F = D = 0 the exact identity (J-ID) gives Delta = -Phi/(S(v+v*)).  Since
    S(v+v*) > 0, this is zero exactly when Phi is zero.  So the exact rational test can never
    decide the on-locus state; it reduces to Phi = 0, i.e. v* = v_par (see section 8)."""
    S, v, vs, Phi = unknown("S", above=0), unknown("v"), unknown("vstar"), unknown("Phi")
    with given(v >= 0, vs > 0):
        if Phi == 0:
            return show(-Phi / (S * (v + vs)) == 0)
        return show(-Phi / (S * (v + vs)) != 0)


@theorem
def the_circular_bracket_is_one_minus_three_cos_squared():
    """With |A| = 0 and (s.e)^2 = (m a) cos^2 i, the bracket 1 - 3 (s.e)^2/(m a) = 1 - 3 cos^2 i."""
    se2, ma, cos2 = unknown("se2"), unknown("ma", above=0), unknown("cos2")
    with given(se2 == ma * cos2):
        return show(1 - 3 * se2 / ma == 1 - 3 * cos2)


@theorem
def the_one_three_circular_values():
    """Masses 1, 3, 2, a = 1: prefactor C0 = 9/16.  In the orbit plane d_4 = 9/16 and
    c_2 = d_4/(2K) = 3/64; from the pole d_4 = -9/8; at the magic angle d_4 = 0."""
    C0 = D4_PREFACTOR
    in_plane = C0 * (1 - 3 * Q(0))
    pole = C0 * (1 - 3 * Q(1))
    magic = C0 * (1 - 3 * Q(1, 3))
    must(Q(9, 16) == C0)
    must(in_plane == Q(9, 16) and in_plane > 0)
    must(pole == Q(-9, 8) and pole < 0)
    must(magic == 0)
    must(in_plane / (2 * C_TOT) == Q(3, 64))
    return True


@theorem
def the_correction_vanishes_exactly_at_the_magic_angle():
    """1 - 3 cos^2 i = 0 iff cos^2 i = 1/3.  This codimension-one set is nonempty, so
    'the second-order correction is nonzero on the critical ascent' is FALSE; it is nonzero
    iff cos^2 i != 1/3, and the zero set is the magic angle."""
    cos2 = unknown("cos2")
    with given(1 - 3 * cos2 == 0):
        return show(cos2 == Q(1, 3)) and show(1 - 3 * Q(1, 3) == 0)


# ---- the field Q(sqrt D): exact zero test and sign, so d_4 is decidable for rational data


class Qf:
    """a + b sqrt(D), D > 0 rational.  Exact zero test and sign, so membership is decidable."""

    def __init__(self, a, b, D):
        self.a, self.b, self.D = Q(a), Q(b), Q(D)

    def __add__(self, o):
        return Qf(self.a + o.a, self.b + o.b, self.D)

    def __sub__(self, o):
        return Qf(self.a - o.a, self.b - o.b, self.D)

    def __mul__(self, o):
        return Qf(self.a * o.a + self.b * o.b * self.D, self.a * o.b + self.b * o.a, self.D)

    def inv(self):
        dd = self.a * self.a - self.b * self.b * self.D
        return Qf(self.a / dd, -self.b / dd, self.D)

    def is_zero(self):
        if self.b == 0:
            return self.a == 0
        rn, rd = isqrt(self.D.numerator), isqrt(self.D.denominator)
        if rn * rn == self.D.numerator and rd * rd == self.D.denominator:
            return self.a + self.b * Q(rn, rd) == 0
        return self.a == 0 and self.b == 0

    def sign(self):
        if self.b == 0:
            return (self.a > 0) - (self.a < 0)
        if self.b > 0 and self.a >= 0:
            return 1
        if self.b < 0 and self.a <= 0:
            return -1
        # a and b have opposite signs.  With b < 0, sign(a + b sqrt D) = sign(a^2 - b^2 D);
        # with b > 0 it is the opposite (the conjugate a - b sqrt D then has the other sign).
        lhs, rhs = self.a * self.a, self.b * self.b * self.D
        d = (lhs > rhs) - (lhs < rhs)
        return d if self.b < 0 else -d


@theorem
def the_quadratic_field_arithmetic_is_exact_on_a_grid():
    """The Q(sqrt D) zero test and sign obey the field laws on a grid (D = 5 non-square and D = 9
    square), so `d_4 = 0` and `sign(d_4)` are decided exactly for rational inner data.  The
    inverse law is tested only for non-square D, where Q(sqrt D) is a field."""
    for Dv in (Q(5), Q(9)):
        square_D = is_rational_square(Dv.numerator, Dv.denominator)
        for a1 in range(-2, 3):
            for b1 in range(-2, 3):
                x = Qf(a1, b1, Dv)
                must(x.is_zero() == (x.sign() == 0))
                if not square_D and not x.is_zero():
                    must((x * x.inv() - Qf(1, 0, Dv)).is_zero())
                for a2 in range(-2, 3):
                    for b2 in range(-2, 3):
                        y = Qf(a2, b2, Dv)
                        must((x + y - y - x).is_zero())
                        must(x.sign() * y.sign() == (x * y).sign())
    return True


@theorem
def the_eccentric_rational_start_has_d4_decidable_in_Q_sqrt5():
    """Masses 1, 3, 2 (m = 4, K = 6, mu = 3/4), q = (1,2,0), u = (1,0,0), e = (0,0,1): D = 5.
    The inner energy, a, |A|^2, the bracket and d_4 all lie in Q(sqrt 5); d_4 is nonzero, and its
    sign and zero are decided exactly.  So for rational inner data {d_4 = 0} is decidable."""
    D = Q(5)
    q = (Q(1), Q(2), Q(0))
    u = (Q(1), Q(0), Q(0))
    must(q[0] ** 2 + q[1] ** 2 + q[2] ** 2 == D)
    one = Qf(1, 0, D)
    recip = Qf(0, Q(1, D), D)  # 1/sqrt(D)
    u2 = u[0] ** 2 + u[1] ** 2 + u[2] ** 2  # |u|^2 = 1
    kappa = Q(4)
    E_in = Qf(u2 / 2, 0, D) - Qf(kappa, 0, D) * recip  # |u|^2/2 - kappa/|q|
    must(E_in.sign() == -1)  # elliptic
    a = Qf(-2, 0, D) * E_in.inv()  # a = -kappa/(2 E_in)
    must((a - Qf(Q(20, 59), Q(32, 59), D)).is_zero())
    s = (q[1] * u[2] - q[2] * u[1], q[2] * u[0] - q[0] * u[2], q[0] * u[1] - q[1] * u[0])
    must(s == (Q(0), Q(0), Q(-2)))
    s2 = s[0] ** 2 + s[1] ** 2 + s[2] ** 2  # |s|^2 = 4
    A2 = one + Qf(2, 0, D) * E_in * Qf(s2, 0, D) * Qf(Q(1, kappa * kappa), 0, D)
    must((A2 - Qf(Q(5, 4), Q(-2, 5), D)).is_zero())  # |A|^2 = 5/4 - 2 sqrt5/5
    e = (Q(0), Q(0), Q(1))
    se = Qf(s[0] * e[0] + s[1] * e[1] + s[2] * e[2], 0, D)  # s.e = -2
    qxu = s
    uxqxu = (
        u[1] * qxu[2] - u[2] * qxu[1],
        u[2] * qxu[0] - u[0] * qxu[2],
        u[0] * qxu[1] - u[1] * qxu[0],
    )
    Acomp = [Qf(uxqxu[i], 0, D) * Qf(1, kappa, D) - Qf(q[i], 0, D) * recip for i in range(3)]
    Ae = (
        Acomp[0] * Qf(1, 0, D) * Qf(e[0], 0, D)
        + Acomp[1] * Qf(e[1], 0, D)
        + Acomp[2] * Qf(e[2], 0, D)
    )
    must(Ae.is_zero())  # A.e = 0
    m = Qf(4, 0, D)
    bracket = (
        one - Qf(6, 0, D) * A2 - Qf(3, 0, D) * (se * se) * (m * a).inv() + Qf(15, 0, D) * (Ae * Ae)
    )
    pref = Qf(Q(9, 16), 0, D) * (a * a)  # K mu a^2/(2m) = 9/16 a^2
    d4 = pref * bracket
    must(not d4.is_zero())
    must(d4.sign() != 0)
    return show(not d4.is_zero())


@theorem
def on_the_locus_a_nonzero_d4_coefficient_excludes_equality():
    """On D = 0, Phi = d_4/S^2 + rho with |rho| <= C_5/S^3 (J-NF).  If d_4 > 0 and S > C_5/d_4
    then d_4/S^2 > C_5/S^3 >= |rho|, so Phi > 0 and Delta = -Phi/(S(v+v*)) < 0: NOT in Sigma.
    The d_4 < 0 case is the same with |d_4|.  So the exact exclusion extends to the locus
    wherever d_4 != 0 (decidable), with the threshold S > C_5/|d_4|."""
    d4, C5, S = unknown("d4", above=0), unknown("C5", above=0), unknown("S", above=0)
    with given(C5 / d4 < S):
        return show(d4 * S > C5)


# ============================================================ 7. later crossings
#
# A later crossing state is P^{k-1} of a rational start; its return time is an elliptic-type
# integral, so it is not rational and has no known height.  The exact test of section 2 cannot run
# there.  A REAL later crossing can satisfy Delta = 0 (Theorem N of r2-g5-p2-ivt-criterion, the
# correction to the blanket "not decided"); the rational-start case needs a height bound (L2).


@theorem
def a_later_crossing_can_satisfy_delta_zero():
    """Scalar model of a transversal crossing: a linear defect t -> a t + b with a > 0, b < 0 has
    a zero t = -b/a > 0.  This is the arithmetic of the IVT criterion (Theorem N), which is
    conditional on H16, H_ret, NICE and SIGN."""
    a, b = unknown("a"), unknown("b")
    with given(a > 0, b < 0):
        return show(-b / a > 0) and show(a * (-b / a) + b == 0)


@theorem
def the_first_order_normal_form():
    """(J-NF) NF_1: one averaging step over the inner Kepler circle action leaves
    rho = Phi - (d_4 S^-2 + d_6 S^-3) with |rho| <= C_1 S^(-7/2) on the critical shot, uniform on
    the compact family.  This is b4-x-integration-p2-equality's sorry.  It pins C_5, so the
    on-locus descent is conditional on it."""
    return sorry(
        "NF_1: first-order normal form / adiabatic bound on the inner action along the critical "
        "shot, remainder C_1 S^-7/2, uniform on the compact family; pins C_5 = sup|d_6| + "
        "C_1 S0^-1/2"
    )


@theorem
def the_later_crossing_ivt_criterion():
    """(J-L, real) Theorem N of r2-g5-p2-ivt-criterion-for-later-preimages: conditional on H16,
    H_ret, NICE and SIGN on the compact arrival set Lambda, a real later crossing on Sigma exists.
    Named sorry: it is a hand proof in that leaf, not re-proved here."""
    return sorry(
        "LATER (real): the IVT criterion / Theorem N of "
        "r2-g5-p2-ivt-criterion-for-later-preimages, conditional on H16, H_ret, NICE and SIGN; "
        "gives a real later preimage of Sigma"
    )


@theorem
def the_rational_later_crossing_needs_a_height_bound():
    """(J-L, rational) L2: an effective height bound for the F-value at the k-th crossing.  Without
    it the floor of section 2 does not run at a later crossing.  Note 132 (quoted) only separates
    small-height algebraic tuples; it gives no exact vanishing statement.  Open."""
    return sorry(
        "LATER (rational) L2: an effective height bound for F at the k-th crossing; note 132 gives "
        "only a separation of small-height algebraic tuples, not an exact nonzero"
    )


@theorem
def the_first_section_decision_does_not_reach_later_crossings():
    """The exact test computes N from rational data; a later crossing state is not rational, so N is
    undefined there.  The first-section decision is complete off the locus above the threshold; the
    later crossing is a different, open problem."""
    N1 = numerator_N(12, 1, 7, 1, 1, 1)
    return show(N1 == -5) and show(N1 != 0)


# ============================================================ 8. the precise obstruction
#
# The exact rational test proves Delta != 0 and its SIGN, never Delta = 0.  On the locus it reduces
# to Phi = 0, i.e. v* = v_par, an exact equality of a computable real with an algebraic number.
# That equality is exactly the P2 separation (CORE-c3-p2, c3-p2-s2-l1: decidable iff a computable
# separation exists), and it is not decided by rational arithmetic.  So equality is never certified.


@theorem
def the_on_locus_question_is_the_separation():
    """On the locus Delta = 0 iff Phi = 0 iff v* = v_par = sqrt(2K/S - |b|^2/S^2).  v_par is the
    square root of a rational (degree <= 2); the test compares the critical speed v* with it.  A
    positive lower bound on |Delta| off the locus, and a decision of v* = v_par on it, are what the
    exact arithmetic cannot supply: the on-locus case is the same separation as P2 itself."""
    K, S, b2 = unknown("K", above=0), unknown("S", above=0), unknown("b2", above=0)
    with given(b2 <= 2 * K * S):
        return show(S * (2 * K / S - b2 / S**2) == 2 * K - b2 / S)


@main
def show_it():
    print(
        "P2 exact test: Delta = (F - Phi)/(S(v+v*)) (exact; corrects 'Delta = D - Phi').  "
        "F = N/(b2 d q); off the locus (N != 0) with S^2 > C_F b2 d q, sign(Delta) = sign(N) "
        "(fast escape if N>0, turn if N<0), C_F = 32 sqrt2 K a^2 explicit.  On the locus "
        "F = D = 0: Delta = -Phi/(S(v+v*)), so x in Sigma iff Phi = 0; Phi = d_4/S^2 + ..., "
        "d_4 = (K mu a^2/(2m))(1 - 3 cos^2 i) for a circular inner orbit (9/16 in plane, -9/8 "
        "from the pole, 0 at the magic angle cos^2 i = 1/3, and decidable in Q(sqrt D) for "
        "rational data).  Equality is never certified: the on-locus case and later rational "
        "crossings are open.  Sorries: NF_1, LATER-real, LATER-rational."
    )
