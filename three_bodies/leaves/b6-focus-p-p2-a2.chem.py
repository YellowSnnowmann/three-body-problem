"""Leaf b6-focus-p-p2-a2 of LEAF_B.md.

Independent attempt 2/3 on the exact child p2 of parent P: at the actual crossing state
prove Delta = v - v* = 0, or prove zero-speed departure another way.

This program checks the exact algebra this attempt uses.  It does NOT prove the child.
The child is recorded once, as the single named `sorry` at the end.  Everything else below
is an exact statement about the identity, the quantitative gap on the D = 0 locus, the
degenerate-locus exclusion, the irrationality of the s1-l5 point, and the failure of the
product ansatz.  No float is used; every number is an exact Fraction.

JOINS BY READING (no program checks them; see the .md):
  (J-ID)  Delta = (F - Phi) / (S (v + v*)), with F = S (v^2 + b2/S^2) - 2K the state's
          leading outer defect times S and Phi the same quantity at the critical speed.
          Re-derived here; also checked in b4-a-admission-p2-diophantine-exact.
  (J-H16) H16 of note 16 (as stated in p2-equality-is-stable-manifold, read): the graph
          v = v*(d; S), 1/sqrt(S) <= v* < 3/sqrt(S), and the sign/turn/escape reading.
  (J-FR1) |Phi - d_4 S^-2| <= C_5 S^-3 with C_5 explicit and rational; proved on AD-1 in
          b4-x-integration-p2-node (conditional on H16), and on NF_1 in
          b4-x-integration-p2-equality.  Only the stated bound is used.
  (J-K1)  On the critical shot F*(0) = (2/mu_out)(E_in(inf) - E_in(0) - W(0));
          c3-p2-s1-l1 section 2 (2.1) and b4-x-integration-p2-node section 2.
  (J-JAC) The exact Jacobi split E = M_in eps + (M_out/2)|Y'|^2 - m3(m1/rho1 + m2/rho2),
          and the asymptotic reading eps -> E/M_in; b4-a-admission-p3 section 4 (J-B), read.
  (J-PROD) The differential acceleration of the inner pair from body 3, for equal inner
          masses at +-a/2 e and body 3 at R n with n perpendicular e; derived by hand in
          the .md and evaluated at one exact instance here.

Sources read for this leaf are listed in b6-focus-p-p2-a2.md.  No source rests on a float.
"""

from fractions import Fraction as Q

from chemlean import *


def must(claim):
    """Exact arithmetic claim.  `show` ignores a False bool, so fail loudly."""
    if not claim:
        raise AssertionError("exact claim is false")
    return True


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


# ==================================================== 1. the exact identity (independent)
#
# F(v) = S (v^2 + b2/S^2) - 2K is the state's leading outer defect times S.  Phi is the
# same at the critical speed v*.  Then F(v) - Phi = S (v^2 - v*^2) = S (v - v*)(v + v*).


@theorem
def delta_is_the_state_defect_minus_the_critical_defect_over_S_v_plus_vstar():
    """(F - Phi) / (S (v + v*)) = v - v* = Delta exactly.  The only exact link between the
    finite state and the critical shot.  Positivity of the denominator is a hypothesis."""
    S = unknown("S", above=0)
    v = unknown("v", above=0)
    vs = unknown("vstar", above=0)
    b2, K = unknown("b2", above=0), unknown("K", above=0)
    F = S * (v**2 + b2 / S**2) - 2 * K
    Phi = S * (vs**2 + b2 / S**2) - 2 * K
    with given(v > 0, vs > 0):
        return show((F - Phi) / (S * (v + vs)) == v - vs)


@theorem
def the_state_defect_factors_through_the_speed_gap():
    """F(v) - Phi = S (v - v*) (v + v*): the zero set is {v = v*} and the sign of Delta is
    the sign of F - Phi (S (v + v*) > 0)."""
    S = unknown("S", above=0)
    v = unknown("v", above=0)
    vs = unknown("vstar", above=0)
    b2, K = unknown("b2", above=0), unknown("K", above=0)
    F = S * (v**2 + b2 / S**2) - 2 * K
    Phi = S * (vs**2 + b2 / S**2) - 2 * K
    with given(v > 0, vs > 0):
        return show(F - Phi == S * (v - vs) * (v + vs))


@theorem
def on_the_zero_defect_locus_equality_is_exactly_phi_zero():
    """At F = 0: Delta = -Phi/(S (v + v*)).  Since S (v + v*) > 0, Delta = 0 iff Phi = 0.
    This is the on-locus equality question in its exact form."""
    S = unknown("S", above=0)
    v = unknown("v", above=0)
    vs = unknown("vstar", above=0)
    Phi = unknown("Phi")
    with given(v > 0, vs > 0):
        return show((0 - Phi) / (S * (v + vs)) == -Phi / (S * (v + vs)))


# ==================================================== 2. the D = 0 locus: quantitative gap
#
# Write u = S^(-1/2) > 0, so S = 1/u^2, S^-2 = u^4, S^-5/2 = u^5.  On F = 0:
#   |Phi| >= (|d4|/2) u^4        once S > 2 C5/|d4|  (from FR1, J-FR1)
#   v + v* <= (sqrt(2K) + 3) u    (H16: v* < 3 u; F = 0 gives v <= sqrt(2K) u)
# so |Delta| = |Phi|/(S(v+v*)) >= (|d4|/(2(sqrt(2K)+3))) u^5 = (|d4|/(2 M)) S^(-5/2).


@theorem
def a_positive_leading_coefficient_keeps_phi_positive_above_the_linear_threshold():
    """A = d4 u^4 > 0, B = C5 u^6 > 0, A > 2B.  With |Phi - A| <= B (the FR1 bound):
    Phi >= A - B > A/2 > 0.  The threshold A > 2B is d4 > 2 C5 u^2, i.e. S > 2 C5/d4
    in the variable u = S^(-1/2).  Exact and linear in (A, B, Phi); no square root."""
    A, B = unknown("A", above=0), unknown("B", above=0)
    Phi = unknown("Phi")
    with given(A > 2 * B, Phi <= A + B, Phi >= A - B):
        return show(Phi >= A / 2) and show(A / 2 > 0)


@theorem
def a_negative_leading_coefficient_keeps_phi_negative_above_the_linear_threshold():
    """A = (-d4) u^4 > 0, B = C5 u^6 > 0, A > 2B, and |Phi + A| <= B:
    Phi <= -A + B < -A/2 < 0.  The mirror of the previous theorem; included so the sign
    case is not dropped."""
    A, B = unknown("A", above=0), unknown("B", above=0)
    Phi = unknown("Phi")
    with given(A > 2 * B, Phi <= -A + B, Phi >= -A - B):
        return show(Phi <= -A / 2) and show(-A / 2 < 0)


@theorem
def the_zero_defect_locus_is_a_power_law_gap_away_from_sigma():
    """On F = 0, d4 > 0: A = d4 u^4, B = C5 u^6, A > 2B, Phi >= A - B, W = v + v* <= M u,
    W > 0, M > 0, u > 0.  Then |Delta| = Phi u^2 / W >= A u/(2M) = (d4/(2M)) u^5, i.e.
    (d4/(2M)) S^(-5/2) > 0.  Checked in the cross-multiplied form Phi u^2 >= (A u/(2M)) W,
    which is equivalent because W > 0.  The d4 < 0 case is the mirror with |d4|."""
    A, B = unknown("A", above=0), unknown("B", above=0)
    M, u = unknown("M", above=0), unknown("u", above=0)
    Phi, W = unknown("Phi"), unknown("W", above=0)
    with given(
        A > 2 * B,
        Phi >= A - B,
        Phi * u**2 >= (A / 2) * u**2,
        M * u >= W,
        W > 0,
    ):
        return show(Phi * u**2 >= (A * u / (2 * M)) * W) and show((A * u / (2 * M)) * W >= 0)


@theorem
def the_circular_one_three_gap_has_the_rational_lower_bound_nine_over_224():
    """Circular 1:3 binary in its plane: d4 = 9/16, 2K = 12 < 16, so sqrt(2K) < 4 and
    M = sqrt(2K) + 3 < 7.  Hence |Delta| >= (9/16)/(2*7) S^(-5/2) = (9/224) S^(-5/2).
    Exact rational; the only irrational input (sqrt 12) is replaced by the rational bound 4."""
    must(9 * 9 == 81 and 16 * 2 * 7 == 224)
    must(Q(9, 16) / (2 * 7) == Q(9, 224))
    # 2K = 12 and 4^2 = 16 > 12, so sqrt(12) < 4; M = sqrt(12) + 3 < 7.
    must(12 < 4**2 and 4 > 0)
    return show(Q(9, 224) > 0)


# ==================================================== 3. the degenerate (V_N) locus
#
# V_8 = {d4 = ... = d8 = 0}.  Then Phi = O(S^-9/2) = O(u^9).  The state defect F is a
# nonzero rational with the floor |F| >= 1/(b2 d q).  If the floor beats the remainder, the
# state is off Sigma and the sign of Delta is the sign of F.  So a point of the magic-angle
# (l5) family is not a Sigma candidate unless F = 0 AND Phi = 0 exactly (beyond all orders).


@theorem
def a_nonzero_defect_on_v8_is_excluded_above_the_ninth_power_threshold():
    """F >= 1/(b2 d q), |Phi| <= C u^9, 1/(b2 d q) > C u^9  =>  F - Phi > 0, so Delta > 0.
    Exact; the negative branch is the mirror.  u = S^(-1/2), so the threshold is
    S^(9/2) > C b2 d q."""
    u = unknown("u", above=0)
    C, F, Phi = unknown("C", above=0), unknown("F", above=0), unknown("Phi")
    b2, dd, q = unknown("b2", above=0), unknown("d", above=0), unknown("q", above=0)
    with given(
        1 / (b2 * dd * q) <= F,
        Phi <= C * u**9,
        -Phi <= C * u**9,
        1 / (b2 * dd * q) > C * u**9,
    ):
        return show(F - Phi > 0)


# ==================================================== 4. the s1-l5 point is not rational
#
# s1-l5's exact point with a4 = ... = a8 = 0 has h^2 = 49/3456.  3456 = 2^7 3^3, squarefree
# part 6, so 49/3456 is not the square of a rational and h is irrational.  A rational section
# state with that inner data (spin h) does not exist; and being on V_8 is not being on Sigma.


@theorem
def the_l5_cancelling_spin_is_irrational():
    """3456 = 2^7 * 3^3 is not a perfect square (58^2 < 3456 < 59^2) and its squarefree part
    is 6 != 1, so 49/3456 is not a rational square: h = 7/sqrt(3456) is irrational.  The
    exact V_8 point of c3-p2-s1-l5 is therefore not a rational section state."""
    must(2**7 * 3**3 == 3456)
    must(58**2 < 3456 < 59**2)
    must(squarefree_part(3456) == 6)
    must(is_rational_square(49, 3456) is False)
    return show(Q(49, 3456) == Q(7) ** 2 / Q(3456))


# ==================================================== 5. the product ansatz is not a solution
#
# Equal inner masses m/2 at x1 = -a e/2, x2 = +a e/2 and body 3 (mass m3) at Y = R n with
# n . e = 0.  |Y - x1| = |Y - x2| = rho with rho^2 = R^2 + a^2/4.  The pair acceleration
# from body 3 is m3 [ (Y - x2) - (Y - x1) ] / rho^3 = -m3 a e / rho^3, of size
# m3 a / (R^2 + a^2/4)^(3/2) > 0.  So an exactly circular/unperturbed inner pair plus an
# exact Kepler outer body is not a solution for positive m3 and a.


@theorem
def the_circular_product_ansatz_has_a_nonzero_tidal_perturbation():
    """The squared tidal size is m3^2 a^2 / (R^2 + a^2/4)^3 > 0.  Checked exactly at
    m3 = 2, a = 1, R = 10: 4 / (100 + 1/4)^3 > 0."""
    m3, a, R = Q(2), Q(1), Q(10)
    rho2 = R**2 + a**2 / 4
    val2 = m3**2 * a**2 / rho2**3
    must(rho2 == Q(401, 4))
    must(val2 > 0)
    return show(val2 > 0)


# ==================================================== 6. the energy identity does not force 0
#
# E = M_in eps_inf + (M_out/2) v_inf^2 at infinity.  Both a zero-speed and a positive-speed
# asymptotic state can have E < 0 with a bound pair (eps_inf < 0).  So the energy alone does
# not select the P branch; the boundary Delta = 0 is a genuine extra condition.


@theorem
def a_negative_energy_allows_both_a_zero_and_a_positive_asymptotic_speed():
    """M_in = 1, eps_inf = -2, M_out = 2: v_inf = 1 gives E = -1 < 0; v_inf = 0 gives
    E = -2 < 0.  Both have a bound pair (eps_inf < 0).  So E < 0 does not force v_inf = 0."""
    M_in, eps_inf, M_out = Q(1), Q(-2), Q(2)
    E_slow = M_in * eps_inf + (M_out / 2) * Q(0) ** 2
    E_fast = M_in * eps_inf + (M_out / 2) * Q(1) ** 2
    must(E_slow == Q(-2) and E_slow < 0)
    must(E_fast == Q(-1) and E_fast < 0)
    return show(E_slow < 0 and E_fast < 0)


# ==================================================== 7. the critical defect as an action defect
#
# (J-K1): F*(0) = (2/mu_out)(E_in(inf) - E_in(0) - W(0)) = Phi/S.  So at a state
# Delta = 0 iff F = S F*(0) = (2S/mu_out)(E_in(inf) - E_in(0) - W(0)).


@theorem
def equality_is_the_state_defect_matching_the_normalised_inner_action_defect():
    """Given Phi = S * (2/mu_out) X with X = E_in(inf) - E_in(0) - W(0), and Delta = 0 iff
    F = Phi: equality at a state is F = (2S/mu_out) X.  Exact rearrangement; the flow limit
    X is the blocked quantity."""
    S = unknown("S", above=0)
    mu_out = unknown("mu_out", above=0)
    X, F = unknown("X"), unknown("F")
    Phi = S * (2 / mu_out) * X
    with given(mu_out > 0, Phi == F):
        return show((2 * S / mu_out) * X == F) and show(Phi / S == (2 / mu_out) * X)


# ==================================================== 8. the child, named and open
#
# The child is not a scalar identity; it is the existence of a finite sound procedure that
# certifies Delta = 0 at the actual (computable, generically irrational) crossing state.
# It is recorded as a sorry so the ledger names it.  It is not proved here.


@theorem
def the_child_delta_zero_at_the_actual_crossing_state():
    """THE CHILD, NOT SHOWN.  A finite sound procedure certifying Delta = 0 at the actual
    crossing state of a rational start (or a proof of zero-speed departure another way).
    Equivalent to the c3-p2 separation: Z_sec decidable iff a computable phi exists.  No
    enclosure and no finite ladder certifies equality; no rational point of Sigma is known
    or excluded."""
    return sorry(
        "child p2 of parent P: certify Delta = v - v* = 0 at the actual crossing state, or "
        "prove zero-speed departure another way. Open. Equivalent to the c3-p2 computable "
        "separation (c3-p2-s2-l1 Theorem S); no enclosure, narrow bracket, finite ladder, "
        "symmetry or energy invariant decides it; no rational point of Sigma is known or "
        "excluded. See b6-focus-p-p2-a2.md for the precise blocker."
    )


@main
def run():
    print(
        "b6-focus-p-p2-a2: the exact child p2 is NOT proved. Checked exactly: the identity "
        "Delta = (F - Phi)/(S(v + v*)) and its zero/sign forms; the D = 0 gap "
        "|Delta| >= (d4/(2M)) S^(-5/2) (9/224 for the circular 1:3 binary); the V_8 "
        "exclusion above its ninth-power threshold; 49/3456 is not a rational square; the "
        "product ansatz carries a nonzero tidal term; E < 0 allows a positive asymptotic "
        "speed. The child remains one sorry."
    )
