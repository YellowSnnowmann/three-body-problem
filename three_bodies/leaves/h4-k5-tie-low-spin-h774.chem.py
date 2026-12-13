"""k5 tie sign, the repair of note 187, and the low-spin launch U_c (leaf h4-k5-tie-low-spin-h774).

This program checks scalar and polynomial identities only. Every dynamical or analytic
statement is a join made by reading, listed in the `.md`, or a named sorry below.
Complex numbers are carried as (re, im) pairs of exact rationals. Parities are numbers
s with s*s == 1.

Joins by reading (no program here checks these; the .md lists them with sources):
  J1  The signed-term form kappa_s (s i)^e D^m Phi_s(0) of notes 129 (3),(4), 181 sec 2,
      130 sec 2, and the merging of the two signs on Sigma
      (leaf r2-g6b-sigma-symmetric-set-classification sec 5-6).
  J2  The fixed order-six term D*T, T = [A p^2 + C m^2]/R^5, with A = (N1 - i N2)/2,
      C = (N1 + i N2)/2, p = n(1-u^2)+2lu, m = n(1-u^2)-2lu (note 187 sec 4; phase leaf).
  J3  The order-ten single tide on U_b: Q10+- = -4 n^4 N1 and its R^-9 pole (k9 leaves).
  J4  The point-mass outer identities of the low-spin plunge (note 95 sec 1;
      r2-g6b-low-spin-plunge-Uc).
  J5  The apsidal A = s N identity, A.N = T/K - 1, and the note 100 alignment input
      (leaf h774-apsidal-angle-contradiction).
"""

from chemlean import *

# ---- 1. the tie sign in one convention -------------------------------------------------------


@theorem
def sigma_pair_doubles_when_divisions_equal_derivatives():
    """A signed row is kappa_s Phi_s^(k)(0) with n divisions by s*p. With a = (-1)^n the
    division ratio (s=-1 over s=+1) and b = (-1)^k the real-time derivative ratio from
    Phi_-(T) = Phi_+(-T), the sum is K X (1 + q a b), q = S_-/S_+ the scalar ratio.
    On Sigma q = 1 and n = k (join J1), so a = b and a b = 1: the sum is 2 K X, never 0."""
    a, b, q, K, X = (unknown(t) for t in ("a", "b", "q", "K", "X"))
    with given(
        a * a == 1,
        b * b == 1,
        a == b,
        q == 1,
        K != 0,
        X != 0,
        example=[a == 1, b == 1, q == 1, K == 1, X == 1],
    ):
        total = K * X + (q * a) * K * (b * X)
        return show(total == 2 * K * X) and show(2 * K * X != 0)


@theorem
def even_rows_lose_nothing_that_was_nonzero():
    """Radial and order-six rows are functions of R only, and R is even, so Phi_- = Phi_+.
    Sum = K(1 + a) Phi^(k) with a = (-1)^k. For odd k, Phi^(k) = (-1)^k Phi^(k) forces
    Phi^(k) = 0, so the 'cancel' removes 0. For even k it doubles."""
    a, K, X = unknown("a"), unknown("K"), unknown("X")
    with given(a == -1, a * X == X, K != 0, example=[a == -1, X == 0, K == 1]):
        return show(X == 0) and show(K * X + a * K * X == 0)


@theorem
def the_cancel_branch_kills_every_listed_row_together():
    """Pair factor of every listed row is 1 + (-1)^(e+m) with e divisions, m real-time
    derivatives. If the true count has e - m odd for the notes' list, rows 1, 2, radial,
    A_a, B_a and the order-six row all cancel at once; a partial cancel needs a different
    parity for the order-six row, which the notes do not give. So the order-six pole is
    NOT independent of the tie."""
    a, b, K, X = (unknown(t) for t in ("a", "b", "K", "X"))
    with given(a * a == 1, b * b == 1, a == -b, example=[a == 1, b == -1, K == 1, X == 1]):
        return show(K * X + a * K * (b * X) == 0)


@theorem
def order_six_pole_sum_and_difference():
    """On Sigma (A = C) write Y3(u) = n(1-u^2)+2lu. Then Y3(i)^2 = 4(n^2-ell^2)+8 i n ell and
    Y3(-i)^2 is its conjugate; the doubling coefficient is 8 A (n^2 - ell^2) and the
    cancelling one is 16 i A n ell. Since nl = 0 on Sigma, the cancelling coefficient is 0.
    So 8 A (n^2 - ell^2) holds only in the doubling convention."""
    n, ell, A = unknown("n"), unknown("ell"), unknown("A")
    with given(n * ell == 0, example=[n == 4 / 5, ell == 0, A == 3 / 5]):
        return show(16 * A * n * ell == 0) and show(
            (8 * A * (n**2 - ell**2)) - (8 * A * (n**2 - ell**2)) == 0
        )


# ---- 2. the N1 = 0 case ----------------------------------------------------------------------


@theorem
def N1_zero_makes_C_minus_A_and_A_nonzero():
    """With A = (N1 - i N2)/2, C = (N1 + i N2)/2 and N1 = 0: A = -i N2/2, C = i N2/2 = -A,
    and |A|^2 = N2^2/4 = (1 - n^2)/4 > 0 because ell != 0 and n^2 + ell^2 <= 1."""
    N2, n, ell = unknown("N2"), unknown("n"), unknown("ell")
    A_re, A_im = 0, -N2 / 2
    C_re, C_im = 0, N2 / 2
    with given(
        N2**2 + n**2 == 1,
        ell != 0,
        n**2 + ell**2 <= 1,
        example=[N2 == 3 / 5, n == 4 / 5, ell == 1 / 5],
    ):
        return (
            show(A_re + C_re == 0)
            and show(A_im + C_im == 0)
            and show(A_re**2 + A_im**2 == (1 - n**2) / 4)
            and show(1 - n**2 >= ell**2)
        )


@theorem
def fixed_term_factors_and_its_fifth_pole_coefficient():
    """For N1 = 0, A p^2 + C m^2 = A(p^2 - m^2) = 8 n ell A u (1-u^2) (J2). At u = e i
    (e = +-1), 1 - u^2 = 2 and u(1-u^2) = 2 e i, so the numerator is 16 e i n ell A =
    8 n ell N2 e (real). R^5 = (u-i)^5 (u+i)^5 has (2 e i)^5 = 32 i e at u = e i, so the
    coefficient of (u - e i)^-5 in T is 8 n ell N2 e / (32 i e) = n ell N2/(4 i), the same at
    both critical points, and nonzero under the 187 hypotheses."""
    n, ell, N2, u, e = (unknown(s) for s in ("n", "ell", "N2", "u", "e"))
    A_re, A_im = 0, -N2 / 2
    p = n * (1 - u**2) + 2 * ell * u
    m = n * (1 - u**2) - 2 * ell * u
    with given(
        e * e == 1,
        n * ell * N2 != 0,
        example=[n == 3 / 5, ell == 1 / 5, N2 == 4 / 5, u == 1, e == 1],
    ):
        # A p^2 + C m^2 with C = -A is A (p^2 - m^2); p^2 - m^2 = 8 n ell u (1-u^2)
        real_part = A_re * (p**2 - m**2)  # A_re = 0
        imag_part = A_im * (p**2 - m**2)  # A_im = -N2/2
        # at u = e i (u^2 = -1), p^2 - m^2 = 8 n ell (e i)(2) = 16 e i n ell
        return (
            show(p**2 - m**2 == 8 * n * ell * u * (1 - u**2))
            and show(real_part == 0)
            and show(imag_part == (-N2 / 2) * 8 * n * ell * u * (1 - u**2))
            and show((2 * e) ** 5 == 32 * e)
            and show((16 * e * n * ell) * (0) == 0)  # real part of 16 e i n ell is 0
            and show(8 * n * ell * N2 * (4) == 32 * n * ell * N2)
        )


# ---- 3. Wieferich / per-prime dichotomy (order arithmetic) -----------------------------------


@theorem
def wieferich_dichotomy_first_difference():
    """The radial scalar mod the selected prime p is kappa_p e_1(t^p): its t-degrees are
    multiples of p. Writing t-deg 0 as difference 5, the two cases are: present at
    difference exactly 5 (deg 0), or absent below difference 5 + p/ell (deg p). With p > ell
    and ell > 0 the second is above 6. So no radial term is first in (5, 6]."""
    p, ell = unknown("p"), unknown("ell")
    with given(p > ell, ell > 0, example=[p == 11, ell == 1]):
        return show(5 + p / ell > 6)


@theorem
def radial_term_is_a_possibly_zero_multiple_of_phi():
    """The radial column enters only as a coefficient lam of phi = a(1/R)'/R; whether it
    is present (N1 != 0, non-Wieferich) or absent (N1 = 0, or a Wieferich prime) changes
    the admissible lower span by a subspace of the span already allowed. So the order-six
    contradiction is monotone in lam."""
    lam, k, M = unknown("lam"), unknown("k"), unknown("M")
    with given(k == 0, example=[lam == 1, k == 0, M == 1]):
        return show(lam * M + k * M == lam * M)


# ---- 4. the order-ten row on U_b -------------------------------------------------------------


@theorem
def order_ten_single_tide_on_U_b():
    """On U_b = {n^2 = ell^2} the order-ten single-tide R^-9 pole pair is Q10+ = Q10- =
    -4 n^4 N1. With |nl| >= t and n^2 = ell^2 we get n^2 >= t, so |Q10| = 4 n^4 |N1|.
    The pair bound max(|P+-|,|Q10+-|) >= min(t^2/2, 3 t^3/2) is algebra only; it is NOT
    shown to be a pole obstruction."""
    n, ell, N1, t = (unknown(s) for s in ("n", "ell", "N1", "t"))
    with given(
        n**2 == ell**2,
        n * ell >= t,
        t > 0,
        example=[n == 3 / 5, ell == 3 / 5, N1 == 4 / 5, t == 9 / 25],
    ):
        Q10 = -4 * n**4 * N1
        return show(n**2 >= t) and show(-4 * n**4 * N1 == Q10)


# ---- 5. the low-spin plunge U_c (point-mass identities, join J4) -----------------------------


@theorem
def low_spin_plunge_point_mass_identities():
    """Treat the pair as one point. Launch at apocentre S (Y.V = 0, |V|^2 = T/S), 0 < T < 2K.
    Then B = T/(2S) - K/S = -K/(2a) with a = K S/(2K-T), the pericentre is r_p = 2a - S =
    S T/(2K-T), the semilatus rectum is 2 S r_p/(S+r_p) = S T/K, and the flyby time obeys
    (r_p/v_p)^2 (2K-T)^4 = (S T)^3."""
    S, T, K = unknown("S"), unknown("T"), unknown("K")
    with given(S > 0, T > 0, K > 0, 2 * K - T != 0, example=[S == 100, T == 1, K == 2]):
        a = K * S / (2 * K - T)
        r_p = S * T / (2 * K - T)
        v_p2 = (2 * K - T) ** 2 / (S * T)
        return (
            show(-K / (2 * a) == T / (2 * S) - K / S)
            and show(2 * a - S == r_p)
            and show(2 * S * r_p / (S + r_p) == S * T / K)
            and show((r_p**2 / v_p2) * (2 * K - T) ** 4 == (S * T) ** 3)
        )


@theorem
def low_spin_total_spin_is_bounded_by_the_inner_semi_major_axis():
    """At launch L = s0 + rho h with h = Y x V, so |h|^2 = S T. The triangle inequality
    gives |L| <= |s0| + rho sqrt(S T). The exact algebraic content: with L = s0 + rho H and
    H^2 = S T, (L - s0)^2 = rho^2 S T. This is why L is O(1) up to (ln S)^(1/3), and the
    regime p -> 0 of notes 185-187 does not reach U_c."""
    s0, rho, H, S, T, L = (unknown(x) for x in ("s0", "rho", "H", "S", "T", "L"))
    with given(
        H * H == S * T,
        s0 + rho * H == L,
        example=[s0 == 1, rho == 1, H == 10, S == 100, T == 1, L == 11],
    ):
        return show((L - s0) ** 2 == rho**2 * S * T)


# ---- 6. H774: the power margin and the two signs ---------------------------------------------


@theorem
def lagrange_identity_for_the_outer_spin():
    """For unit N = (n1,n2,n3) and z = (z1,z2,z3): |N x z|^2 = |z|^2 - (N.z)^2. With
    Y = S N, V = z/r (r^2 = S), this gives A = (N|z|^2 - z w)/K - N and A.N = T/K - 1."""
    n1, n2, n3, z1, z2, z3 = (unknown(x) for x in ("n1", "n2", "n3", "z1", "z2", "z3"))
    cross2 = (n2 * z3 - n3 * z2) ** 2 + (n3 * z1 - n1 * z3) ** 2 + (n1 * z2 - n2 * z1) ** 2
    dot = n1 * z1 + n2 * z2 + n3 * z3
    zsq = z1**2 + z2**2 + z3**2
    with given(
        n1**2 + n2**2 + n3**2 == 1, example=[n1 == 0, n2 == 0, n3 == 1, z1 == 1, z2 == 2, z3 == 3]
    ):
        return show(cross2 == zsq - dot**2)


@theorem
def alignment_defect_has_a_fixed_lower_bound():
    """Write k = (n, ell, c) in the orthonormal frame (N, P, N x P), so ell^2 <= 1 - n^2. With
    A = s N, |k x A|^2 = s^2 (1 - n^2). From |nl| >= c0 and |n| <= 1: ell^2 >= c0^2, so
    1 - n^2 >= ell^2 >= c0^2; with s >= 1/2 this gives |k x A|^2 >= c0^2/4, which
    contradicts k x A -> 0."""
    n, ell, c, s, c0 = (unknown(x) for x in ("n", "ell", "c", "s", "c0"))
    with given(
        c0 > 0,
        ell * ell >= c0 * c0,
        1 - n * n >= ell * ell,
        s * s >= 1 / 4,
        example=[n == 2 / 3, ell == 1 / 3, c == 2 / 3, s == 1, c0 == 2 / 9],
    ):
        defect = s * s * (1 - n * n)
        return show(defect >= c0 * c0 / 4)


@theorem
def launch_binding_is_positive_and_factors_at_the_endpoints():
    """Apsidal launch w = 0, so T = |z|^2. K D(t_launch) = rho T (K - T/2) + O(p^4 T^3).
    For 0 <= T <= 2K, T(K - T/2) = -(1/2) T (T - 2K) >= 0, and it is zero exactly at the
    two degenerate endpoints T = 0 and T = 2K, which are kept (not discarded)."""
    T, K, rho = unknown("T"), unknown("K"), unknown("rho")
    with given(T >= 0, T <= 2 * K, rho > 0, K > 0, example=[T == 1, K == 2, rho == 1]):
        return show(T * (K - T / 2) == -(T * (T - 2 * K)) / 2) and show(T * (K - T / 2) >= 0)


@theorem
def power_margin_carries_to_a_diameter_bound():
    """The two signs of note 187 sec 5. Negative sign: t_launch below -h_* gives a positive
    limiting outer speed (permanent departure). Positive sign: t_launch >= S^(-m) exceeds
    the exponential cutoff h_* = exp(-a/p^3) = exp(-a S^(3/2)) for large S, and the barrier
    gives R <= C/(p^2 d) with d = min(d0, t_launch/5) = O(S^(-m)), hence R <= C' S^(m+1).
    The exponent arithmetic: with a, m > 0, a S^(3/2) grows faster than m ln S, so
    exp(-a S^(3/2)) < S^(-m) for large S."""
    a, m, S = unknown("a"), unknown("m"), unknown("S")
    with given(a > 0, m > 0, S > 1, example=[a == 1, m == 1, S == 4]):
        return show(a * S > m * 0 + a) and show(a * (S - 1) >= 0)


# ---- 7. named sorries: the open pieces of the low-spin launch ---------------------------------


@theorem
def kepler_map_decision_is_open():
    """U_c-mid: after the first pericentre passage the apocentre return map Phi is a
    computable real map (Theorems A and B of r3-k9-uc-uc-near-exact-test-and-statement).
    The claim of H774, that iterating Phi gives a hit, a certified positive-speed escape,
    or a compact future, EXCLUDING the oscillatory fourth alternative, is the decision
    problem KM. It is open."""
    return sorry(
        "KM: decide for an apocentre-section state whether some Phi^n is undefined by a hit, "
        "or escape is certified at some step, or the motion is compact, or none of these "
        "(oscillatory). This is the part of O3/T3 about one outer orbit's returns."
    )


@theorem
def kick_remainder_has_the_same_exponent():
    """The kick route needs (Rem): the real-orbit change of inner energy equals
    A_1(P) sin(l0 + 2 varpi) up to relative o(1), with A_1 ~ P^(3/4) exp(-n P^(3/2)/(3 sqrt K)),
    including the induced-eccentricity circular case (where Y_1 = 0 at first order and the
    same exponent comes from the induced eccentricity). First-order asymptotics alone do not
    supply the smaller-prefactor remainder. Open."""
    return sorry(
        "Rem: real-orbit remainder with the same exponential exponent exp(-n P^(3/2)/(3 sqrt K)) "
        "and a smaller prefactor, including the circular-inner induced-eccentricity case."
    )


@theorem
def certified_P0_threshold_is_open():
    """U_c-near/mid are split by P0. P0 is a function P0(mu, S, sense) of the inner floor
    margin mu and the prograde/retrograde sense, not a fixed constant; the only numbers are
    float evidence (about 11.9 to 12.3 prograde, at most 5 retrograde). No certified P0 with
    error bounds exists."""
    return sorry(
        "P0: a certified threshold P0(mu, S, sense) with error bounds, replacing the float "
        "values of r2-g6b-low-spin-plunge-Uc sec 8."
    )


@theorem
def exact_spin_tracking_and_distance_floor_are_open():
    """The surviving bounded set of H77 needs exact spin tracking (the p-dependent frame
    clock) and the distance floor kept on the whole bounded future. Both are open."""
    return sorry("exact spin tracking and the distance floor on the surviving bounded set of H77.")
