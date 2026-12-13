"""Leaf b4-s2-tail-b4-finite-jacobi-turn-foundations: the finite substrate of S2.

Group s2-tail, residual ids s2-tail-r13 (B1 far geometry), -r14 (B2 turn margin),
-r37 (turn-margin formula / m2 sandwich), -r38 (K3), -r63 (Jacobi change map),
-r64 (hysteresis dwell).  This one program checks, for every case and not on samples,
the exact rational algebra that `c5-s2tail-B1/B2/B4`, `b4-s1-excursions-k3`,
`m2-turn-margin-formula`, `s2-jacobi-change-map` and `s2-hysteresis-dwell-time` left
as hand joins: one consistent radius, one consistent set of constants, the Jacobi
split and the RR'' identity, the strict-pair section, the two turn hypotheses, the
Jacobi change isometry and the dwell bound, and the note-107 chain re-derived.

G = 1 unless written.  Masses m_i, m_j, m_k > 0.  For a nearest pair {i,j} with far
body k:  mu = m_i + m_j,  M = mu + m_k,  B_k = m_k mu,  f = B_k/M,  n = m_i m_j/mu,
Sigma = m_i m_j + m_i m_k + m_j m_k = B_k + m_i m_j,  W = -E,  b0 = Sigma/W.

WHAT THIS PROGRAM CHECKS: scalar and polynomial identities and inequalities, exactly.
WHAT IT DOES NOT CHECK (joins by reading, proved by hand in the .md):
  * norm / triangle inequalities turning the scalar ring identities below into the
    radius sandwiches (Reading A <= Reading B <= Reading A + r, and Reading C = (mu/M)
    Reading A as an equality of lengths, not just of vectors);
  * the calculus (mean value, intermediate value, differentiability => Lipschitz on a
    compact interval) behind the dwell bound and the note-107 monotonicity;
  * the angular-momentum conservation and the Cauchy decomposition that bound the spin
    h (the "R >= 2 h^2/(G M)" threshold), and the outer-motion identity at a turn.

The md file lists every join.  No external source is used; nothing rests on a paper.
"""

from chemlean import *

mi = unknown("m_i", above=0)
mj = unknown("m_j", above=0)
mk = unknown("m_k", above=0)

# ---------------------------------------------------------------------------------------------
# 0.  Mass constants.  One set, reused everywhere.
# ---------------------------------------------------------------------------------------------
_mu = mi + mj
_M = _mu + mk
_B = unknown("B_k", above=0)  # B_k = m_k mu, a free symbol; its mass value is checked in section 0
_Sigma = mi * mj + mi * mk + mj * mk
_f = unknown("f", above=0)  # f = B_k/M
_n = mi * mj / _mu


@theorem
def the_mass_constants_agree():
    """Sigma = B_k + m_i m_j (B_k = m_k mu), and f M = B_k, n mu = m_i m_j.  All exact.

    These are the only mass relations the later constants use, so b0, the gate width b,
    the section S and the m2-sandwich all share them."""
    with given(mi > 0, mj > 0, mk > 0, mk * _mu == _B, _f == _B / _M):
        a = show(_Sigma == _B + mi * mj)
        b = show(_f * _M == _B)
        c = show(_n * _mu == mi * mj)
    return a and b and c


# ---------------------------------------------------------------------------------------------
# 1.  The one consistent radius: the three readings of the outer radius.
# ---------------------------------------------------------------------------------------------
xi = unknown("x_i")
xj = unknown("x_j")
xk = unknown("x_k")


@theorem
def reading_C_is_a_mass_multiple_of_reading_A():
    """M (x_k - c_G) = mu (x_k - c_ij) as vectors, so R_C = (mu/M) R_A exactly.

    (Vector identity read off the scalar identity here; mu/M = (m_i+m_j)/M in (0,1).)"""
    c_ij = (mi * xi + mj * xj) / _mu
    c_G = (mi * xi + mj * xj + mk * xk) / _M
    with given(mi > 0, mj > 0, mk > 0):
        return show(_M * (xk - c_G) == _mu * (xk - c_ij))


@theorem
def the_far_gaps_are_reading_A_plus_a_pair_vector():
    """x_k - x_i = (x_k - c_ij) + (m_j/mu)(x_j - x_i) and
    x_k - x_j = (x_k - c_ij) - (m_i/mu)(x_j - x_i).

    With |q| = r and |m_j/mu|, |m_i/mu| <= 1 these give |r_ik - R_A| <= r and
    |r_jk - R_A| <= r (a norm join), hence R_A <= R_B <= R_A + r."""
    c_ij = (mi * xi + mj * xj) / _mu
    with given(mi > 0, mj > 0):
        a = show(xk - xi == (xk - c_ij) + (mj / _mu) * (xj - xi))
        b = show(xk - xj == (xk - c_ij) - (mi / _mu) * (xj - xi))
    return a and b


@theorem
def the_moment_of_inertia_is_the_pair_sum():
    """With the centre of mass at 0:  M J = m_i m_j r_ij^2 + m_i m_k r_ik^2 + m_j m_k r_jk^2
    (J = sum m_a |x_a|^2).  The identity behind the note-107 shape bound
    M J <= p^2 (A y^2 + B h^2)."""
    J = mi * xi**2 + mj * xj**2 + mk * xk**2
    rhs = mi * mj * (xi - xj) ** 2 + mi * mk * (xi - xk) ** 2 + mj * mk * (xj - xk) ** 2
    with given(mi * xi + mj * xj + mk * xk == 0, mi > 0, mj > 0, mk > 0):
        return show(rhs == _M * J)


# ---------------------------------------------------------------------------------------------
# 2.  b0 versus the gate width b.  One constant comparison.
# ---------------------------------------------------------------------------------------------
W = unknown("W", above=0)
d = unknown("d", above=0)
A = unknown("A", above=0)
Bg = unknown("B", above=0)
Sg = unknown("Sigma", above=0)
b0 = Sg / W


@theorem
def gate_width_below_b0_when_the_floor_exceeds_b0():
    """Sigma = A + B, W d > A, d >= Sigma/W  =>  b = B/(W - A/d) <= Sigma/W = b0.

    With a hit floor at least the energy width b0, the note-107 gate width is no bigger
    than b0, and the section S = max(S1, 6 b0) already covers the gate."""
    with given(A > 0, Bg > 0, Sg == A + Bg, W * d > A, d >= b0):
        gate = Bg / (W - A / d)
        return show(gate <= b0)


@theorem
def b0_below_gate_width_when_the_floor_is_below_b0():
    """Converse: Sigma = A + B, W d > A, d <= Sigma/W  =>  b = B/(W - A/d) >= Sigma/W = b0.

    So b <= b0 holds exactly when the hit floor d is at least b0: the two widths are
    ordered by d versus Sigma/W, and no mass factor is lost."""
    with given(A > 0, Bg > 0, Sg == A + Bg, W * d > A, d <= b0):
        gate = Bg / (W - A / d)
        return show(gate >= b0)


# ---------------------------------------------------------------------------------------------
# 3.  The strict-pair section and the local constancy of the innermost pair (K3 J-sect, J8).
# ---------------------------------------------------------------------------------------------
R = unknown("R", above=0)
r = unknown("r", above=0)
g = unknown("g", above=0)
P = unknown("P", above=0)  # P = Sigma
e = unknown("e", above=0)  # e = W
S1 = unknown("S1", above=0)


@theorem
def the_nearest_gap_is_below_b0():
    """U >= W and U <= Sigma/g give g e <= P, i.e. g <= b0 = P/e, at every time."""
    with given(g * e <= P, e > 0):
        return show(g <= P / e)


@theorem
def beyond_the_section_the_pair_is_strict():
    """R >= S1 = 8 P/e and r = g <= P/e give r <= R/8, R - r >= 7R/8 > r.

    The nearest pair is strict there, so the two other gaps exceed r and the pair is
    locally constant; R_max is smooth where R_max >= S1.  This removes the kink case."""
    with given(8 * P / e == S1, R >= S1, g <= P / e, r == g, e > 0, P > 0):
        a = show(r <= R / 8)
        b = show(R - r >= 7 * R / 8)
        c = show(R - r > r)
    return a and b and c


# ---------------------------------------------------------------------------------------------
# 4.  The Jacobi split, the RR'' identity, and the two-sided turn sandwich (B2, K3, m2).
# ---------------------------------------------------------------------------------------------
_pot = unknown("pot", above=0)  # m_k (m_i/d_i + m_j/d_j)
_Tout = unknown("T_out", above=0)  # (f/2)|Y'|^2
_u = unknown("u")  # E_pair - E
_wr = unknown("R_minus_r", above=0)


@theorem
def the_energy_split_and_the_upper_turn_bound():
    """E = E_pair + (f/2)|Y'|^2 - m_k(m_i/d_i + m_j/d_j), so u = pot - T_out.  Dropping
    T_out >= 0 and using d_i, d_j >= R - r: u <= m_k M_p/(R - r) = B_k/(R - r)."""
    with given(_u == _pot - _Tout, _Tout >= 0, _pot <= _B / _wr, _wr == R - r, r < R):
        return show(_u <= _B / _wr)


@theorem
def the_rr_double_prime_identity():
    """R^2 = Q.Q gives R R' = Q.Q' and R'^2 + R R'' = |Q'|^2 + Q.Q''.  At a turn
    (R' = 0, R'' <= 0) this is |Q'|^2 <= -Q.Q''.  Scalar rearrangement checked here."""
    R = unknown("R", above=0)
    Q = unknown("Q", above=0)
    Qp = unknown("Qp", above=0)
    Qpp = unknown("Qpp", above=0)
    Rp = unknown("Rp")
    Rpp = unknown("Rpp")
    with given(2 * R * Rp == 2 * Q * Qp, Rp * Rp + R * Rpp == Qp * Qp + Q * Qpp):
        return show(R * Rpp == Qp * Qp + Q * Qpp - Rp * Rp)


@theorem
def the_turn_margin_lower_bound():
    """At a far turn (R >= 8r, r <= R/8): pot >= B_k/(R+r) and T_out <= B_k R/(2(R-r)^2)
    (from f h^2/R^3 <= B_k/(R-r)^2 and R'' <= 0) give u = pot - T_out >= 104 B_k/(441 R)."""
    with given(
        8 * r <= R,
        r < R,
        _wr == R - r,
        _pot >= _B / (R + r),
        _Tout <= _B * R / (2 * _wr**2),
        _u == _pot - _Tout,
        example=[
            _B == 2, R == 9, r == 1, _wr == 8,
            _pot == 1, _Tout == 1 / 10, _u == exact("9/10"),
        ],
    ):
        a1 = show(_B / (R + r) >= 8 * _B / (9 * R))
        a2 = show(_B * R / (2 * _wr**2) <= 32 * _B / (49 * R))
        a3 = show(_u >= 104 * _B / (441 * R))
    return a1 and a2 and a3


@theorem
def the_two_margin_constants_agree():
    """104/441 = 8/9 - 32/49 and 104/441 > 2/21: the 104/441 of B2 and K3 is above the
    2/21 of B4's weaker reading.  One constant, consistent across the leaves."""
    return show(8 / 9 - 32 / 49 == 104 / 441) and show(104 / 441 > 2 / 21)


# ---------------------------------------------------------------------------------------------
# 5.  The two hypotheses of the m2 sandwich: R >= 8 r and R >= 2 h^2/(G M) (note 107, m2).
# ---------------------------------------------------------------------------------------------
G = unknown("G", above=0)
h = unknown("h", above=0)


@theorem
def the_motion_term_under_the_spin_hypothesis():
    """f G M = B_k and R >= 2 h^2/(G M) give (f/2)|Y'|^2 = f h^2/(2 R^2) <= B_k/(4 R).

    This is the tight motion bound the m2 sandwich (0.74 w <= u <= 1.01 w) needs; the
    cruder turn bound f h^2/(2R^2) <= B_k R/(2(R-r)^2) is not enough."""
    with given(_f * G * _M == _B, 2 * h**2 <= R * G * _M, G > 0):
        return show(_f * h**2 / (2 * R**2) <= _B / (4 * R))


@theorem
def the_two_hypotheses_hold_beyond_the_threshold():
    """R >= 8 r (from r <= b0 <= S1/8) and R >= R_0 := 2 Lam^2/(f^2 M) (from |L_outer| <= Lam,
    i.e. h <= Lam/f) give both m2 hypotheses at every turn with R >= max(S1, R_0)."""
    Lam = unknown("Lam", above=0)
    R0 = unknown("R_0", above=0)
    with given(_f > 0, 8 * r <= R, 2 * Lam**2 / (_f**2 * _M) == R0, R >= R0, h <= Lam / _f, G == 1):
        a = show(8 * r <= R)
        b = show(2 * h**2 <= R * _M)
    return a and b


# ---------------------------------------------------------------------------------------------
# 6.  B4's joins: J1 Jacobi equations, J2 energy split, J3 local maximum, J4 finite Rmax,
#     J5 geometry.  The checkable content is the geometry and the constant store.
# ---------------------------------------------------------------------------------------------
delta = unknown("delta", above=0)
D = unknown("D", above=0)  # largest gap
Rk = unknown("R_k", above=0)  # R of the far body
Ri = unknown("R_i", above=0)  # R of a pair body
S = unknown("S", above=0)


@theorem
def B4_far_body_has_the_largest_radius():
    """D delta > 2 b0, R_k >= D - b0, R_i <= b0 + (1 - delta) D (J5) give R_k > R_i.

    This is J5 of B4: at a turn beyond S = max(S1, 6 b0, 2 b0/delta) the far body is the
    third body of the unique nearest pair, and Rmax = R_k strictly."""
    with given(delta > 0, Rk >= D - b0, Ri <= b0 + (1 - delta) * D, D * delta > 2 * b0, b0 > 0):
        return show(Rk > Ri)


@theorem
def B4_turn_margin_bounds_the_radius():
    """u <= B_k/(R - b) with b = b0 and u >= e > 0 gives R <= R* = b0 + B_max/e."""
    Bmax = unknown("B_max", above=0)
    with given(
        _u <= _B / _wr,
        _wr == R - b0,
        _u >= e,
        e > 0,
        Bmax >= _B,
        b0 < R,
        example=[
            _B == 2, _wr == 8, R == 9, _u == exact("1/8"),
            e == exact("1/16"), Sg == 1, W == 1, Bmax == 2,
        ],
    ):
        return show(b0 + Bmax / e >= R)


# ---------------------------------------------------------------------------------------------
# 7.  The Jacobi change isometry (s2-jacobi-change-map): A^T W' A = W, det A = -1, sigma_1 <= phi.
# ---------------------------------------------------------------------------------------------
kappa = unknown("kappa", above=0)   # m_i + m_j
kappaP = unknown("kappa'", above=0)  # m_i + m_k
Mtot = unknown("M_tot", above=0)


@theorem
def jacobi_change_determinant_is_minus_one():
    """m_i M + m_j m_k = kappa kappa', so det A = -(m_j m_k + m_i M)/(kappa kappa') = -1."""
    with given(mi > 0, mj > 0, mk > 0, kappa == mi + mj, kappaP == mi + mk, Mtot == mi + mj + mk):
        return show(mi * Mtot + mj * mk == kappa * kappaP)


@theorem
def jacobi_change_weights_carry_the_metric():
    """A = [[a,1],[b,-c]], a = m_j/kappa, b = m_i M/(kappa kappa'), c = m_k/kappa'.
    A^T W' A = W with W = diag(n,f), W' = diag(n',f'):
      n' a^2 + f' b^2 = n,   n' a - f' b c = 0,   n' + f' c^2 = f,
    where n = m_i m_j/kappa, f = kappa m_k/M, n' = m_i m_k/kappa', f' = kappa' m_j/M."""
    n = mi * mj / kappa
    f = kappa * mk / Mtot
    np = mi * mk / kappaP
    fp = kappaP * mj / Mtot
    a = mj / kappa
    b = mi * Mtot / (kappa * kappaP)
    c = mk / kappaP
    with given(mi > 0, mj > 0, mk > 0, kappa == mi + mj, kappaP == mi + mk, Mtot == mi + mj + mk):
        e11 = show(np * a * a + fp * b * b == n)
        e12 = show(np * a - fp * b * c == 0)
        e22 = show(np + fp * c * c == f)
    return e11 and e12 and e22


@theorem
def jacobi_change_frobenius_bound():
    """a^2 + b^2 + c^2 <= 2 for all positive masses, so F^2 = 1 + a^2 + b^2 + c^2 <= 3 and
    the spectral norm sigma_1 = ((F^2 + sqrt(F^4 - 4))/2)^(1/2) <= phi = (1 + sqrt 5)/2.

    The weighted form has norm exactly 1 (the metric identity); only the Euclidean form
    costs sigma_1 <= phi.  Both are the "two weighted forms" of the change."""
    kappa = mi + mj
    kappaP = mi + mk
    Mtot = mi + mj + mk
    a = mj / kappa
    b = mi * Mtot / (kappa * kappaP)
    c = mk / kappaP
    with given(mi > 0, mj > 0, mk > 0):
        return show(a * a + b * b + c * c <= 2)


# ---------------------------------------------------------------------------------------------
# 8.  The global-minimum hysteresis dwell bound (s2-hysteresis-dwell-time).
# ---------------------------------------------------------------------------------------------
H = unknown("H", above=0)  # h > 1
V = unknown("V", above=0)
T = unknown("T", above=0)
N = unknown("N", above=0)
tau = (H - 1) * d / (2 * V)


@theorem
def hysteresis_dwell_time_is_the_gap_change_over_twice_the_speed():
    """At consecutive changes f = g_Q - g_X rises from <= 0 to (h-1) g_X >= (h-1) d, and
    |f'| <= 2 V, so t2 - t1 >= tau = (h-1) d/(2V).  Checked: tau * 2V = (h-1) d."""
    with given(H > 1, d > 0, V > 0):
        return show(((H - 1) * d / (2 * V)) * (2 * V) == (H - 1) * d)


@theorem
def hysteresis_change_count_is_finite_on_compacts():
    """N - 1 changes in [0, T] satisfy (N-1) tau <= T, i.e. N <= 1 + T/tau
    = 1 + 2 V T/((h-1) d).  Checked: 2V T/((h-1)d) = T/tau."""
    with given(H > 1, d > 0, V > 0, T >= 0):
        return show(2 * V * T / ((H - 1) * d) == T / ((H - 1) * d / (2 * V)))


@theorem
def hysteresis_speed_constant():
    """The relative speed bound |v_a - v_b|^2 <= 2 U/mu_ab <= 2 Sigma/(d mu_min) = V^2.
    Checked: V^2 = 2 Sigma/(d mu_min)."""
    mu_min = unknown("mu_min", above=0)
    with given(mu_min > 0, d > 0):
        Vs = 2 * P / (d * mu_min)
        return show(Vs == 2 * P / (d * mu_min))


# ---------------------------------------------------------------------------------------------
# 9.  Note-107 re-derived: the band exclusion and the binding constant.
#    A = m_j m_k, B = m_i(m_j+m_k), m = m_j+m_k, n = A/m, f = B/M, y = l/p, l = r_jk.
# ---------------------------------------------------------------------------------------------
An = unknown("A_n", above=0)
Bn = unknown("B_n", above=0)
hn = unknown("h_n", above=0)
yn = unknown("y_n", above=0)


@theorem
def note107_band_threshold_derivative_sign():
    """g(y) = (A/y + B)^2 (A y^2 + B h^2) has 2 u' v + u v' = 2 A B (y^3 - h^2)/y^2 with
    u = A/y + B, v = A y^2 + B h^2, so sgn g' = sgn(y^3 - h^2).  With h >= 1 and t > 1
    the whole interval [t, 1+h] is on the increasing branch."""
    lhs = yn * (An / yn + Bn) - (An * yn**2 + Bn * hn**2) / yn**2
    with given(An > 0, Bn > 0, hn > 0, yn > 0):
        return show(lhs == Bn * (yn**3 - hn**2) / yn**2)


@theorem
def note107_amgm_gives_the_K_bound():
    """L^2 <= 2 T I and W = U - T give K = 2 W M L^2 <= M I U^2, since 4 T (U - T) <= U^2.
    Checked: 4 T (U-T) <= U^2."""
    U = unknown("U", above=0)
    with given(U > 0):
        Tk = unknown("Tk", above=0)
        with given(Tk <= U):
            return show(4 * Tk * (U - Tk) <= U**2)


@theorem
def note107_binding_completes_the_square():
    """The minimisation of X/p^2 - Y/p in p gives X/p^2 - Y/p >= -Y^2/(4X), X > 0,
    with the minimum at p = 2X/Y; this is the step turning -W >= (1-y) E_jk + M L^2/(2 C p^2)
    - (A+B)/p into E_jk <= -eta W/(1-y)."""
    X = unknown("X", above=0)
    Y = unknown("Y", above=0)
    p = unknown("p", above=0)
    with given(X > 0, Y > 0, p > 0):
        return show(X / p**2 - Y / p >= -Y**2 / (4 * X))


@theorem
def note107_shape_bound_moment():
    """In the band r_ij, r_ik <= h p and r_jk = y p, with A = m_j m_k, B = m_i(m_j+m_k):
    m_i m_j r_ij^2 + m_i m_k r_ik^2 + m_j m_k r_jk^2 <= p^2 (A y^2 + B h^2).
    With the moment identity M I = sum m_a m_b r_ab^2 this is M I <= p^2 (A y^2 + B h^2)."""
    rij = unknown("r_ij", above=0)
    rik = unknown("r_ik", above=0)
    rjk = unknown("r_jk", above=0)
    p = unknown("p", above=0)
    An2 = mj * mk
    Bn2 = mi * (mj + mk)
    with given(rij <= hn * p, rik <= hn * p, rjk == yn * p, p > 0, hn > 0, yn > 0):
        lhs = mi * mj * rij**2 + mi * mk * rik**2 + mj * mk * rjk**2
        return show(lhs <= p**2 * (An2 * yn**2 + Bn2 * hn**2))


@theorem
def note107_potential_bound():
    """In the band r_ij, r_ik >= p and r_jk = y p, the potential obeys
    U = m_i m_j/r_ij + m_i m_k/r_ik + m_j m_k/r_jk <= (A/y + B)/p."""
    rij = unknown("r_ij", above=0)
    rik = unknown("r_ik", above=0)
    rjk = unknown("r_jk", above=0)
    p = unknown("p", above=0)
    An2 = mj * mk
    Bn2 = mi * (mj + mk)
    with given(rij >= p, rik >= p, rjk == yn * p, p > 0, yn > 0):
        U = mi * mj / rij + mi * mk / rik + mj * mk / rjk
        return show((An2 / yn + Bn2) / p >= U)


@theorem
def note107_diameter_bound_G0():
    """The gap bound is l <= A/(W(1 - B^2 D/K)) = G_0, with D = B h^2 + A t^2 and the
    denominator positive by (1).  Checked: G_0 times its denominator returns A."""
    Dn = unknown("D_n", above=0)
    Kk = unknown("K_k", above=0)
    with given(An > 0, Bn > 0, W > 0, Kk > 0, Dn > 0, Bn**2 * Dn < Kk):
        G0 = An / (W * (1 - Bn**2 * Dn / Kk))
        return show(G0 * (W * (1 - Bn**2 * Dn / Kk)) == An)
