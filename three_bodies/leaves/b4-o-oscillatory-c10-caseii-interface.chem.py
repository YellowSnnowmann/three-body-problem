"""Leaf b4-o-oscillatory-c10-caseii-interface: the S2 / Case II interface of the kind O question.

Serves group o-oscillatory (nodes O1, O2, O3, and the cross-node S2 / M2 interface). Inventory
residual IDs covered: o-oscillatory-r51 (Q_II for rational starts), o-oscillatory-r52 (A1, the GMPS
real oscillatory orbit meeting the Case II gate), o-oscillatory-r53 (kind O empty in Case I).

Setting (frozen pair). Pair {i,j}, far body k, E = -W < 0, no hit (every gap >= d), no final
departure of k. mu = m_i + m_j, M = mu + m_k, nu = mu m_k / M, mr = m_i m_j / mu, c = m_k mu. The
note-107 gate freezes the order of r_ij, r_ik and gives r_ij <= b on every safe prefix. A turn is a
time with R > S, R' = 0, R'' <= 0 (a local maximum of R beyond the section S). u = E_pair - E at a
turn; a_W = m_i m_j / (2 W) is the limiting pair axis.

WHAT THIS PROGRAM CHECKS (exact rational algebra, no sorry):

A. The case split is exactly the pair-virial threshold (Part 1): delta := W - m_i m_j/(2d) > 0
   iff d > a_W iff 2 W d > m_i m_j (Case I), and delta <= 0 iff 2 W d <= m_i m_j (Case II). The
   boundary is d = a_W. So "O is empty in Case I" and "the virial cannot exclude O in Case II" are
   one fact about the sign of delta.

B. Case I closure (Part 2, residual r53): the three pair-virial window errors are each within a
   sixth of delta at a far turn; a half-gap survives a window error of at most delta/2; the margin
   delta/2 bounds every turn radius by R <= b + 2 c/delta; hence kind O is empty in Case I, with the
   explicit margin (2/21) c / R_max via the turn lower bound (2/21) c/R <= u.

C. The Case II static facts and the PINCH (Part 3): the outer radial identity gives u_n R_n -> c;
   the limit pair axis a_W lies in [d, b) for every Case II datum; a compact-passage step is bounded
   only by the range of u; a state coboundary |G| <= C u^3 would give a margin (the exact form of
   the missing Case II input); and (new here) the pair's own Kepler axis a_p = m_i m_j/(2(W - u_n))
   at a far turn satisfies a_W < a_p and a_p - a_W <= 2 a_W (c + K_A)/(W R_n). So a_p -> a_W at
   rate 1/R_n: the pair axis is pinned to the Case II limit axis a_W, which lies in the admissible
   window [d, b), so no static inequality decides Case II.

D. Two exact rational instances (Part 4): masses (1, 1/2, 1/100), W = 1, d = 1/8 is in the frozen
   Case II for every L >= 1 and every gap >= d = a_W/2 by the GMPS hierarchical bounds; masses
   (2, 1, 1/2), W = 1, d = 7/10 is a second nonempty window (c5-s2tail-A1).

JOINS NO PROGRAM CHECKS (named sorries at the bottom; the .md lists them with read/quoted status):
the note-107 gate (J1), the Jacobi equations and the radial second derivative (J2), the
compact-maximum turn criterion (J3), "final departure of k" = R -> infinity (J4), the Jacobi split
of L and the kinetic energy (J5), the pair equation and its two identities (J6), the window
bootstrap after a far turn (J7), the GMPS A1 real orbit (r52, a literature join, read in outline
only), the no-proof-from-data-and-flow logic (J_LOG), and the open rational Case II question
Q_II-rat (r51).

SOURCES (read or quoted): note 107 (read in full by the sibling b4-o-oscillatory-real-case-split);
r2-g3-s2-caseII-restated-trichotomy.md (read); c5-s2tail-A1-...md and c5-s2tail-A2-...md (read);
CORE-c5-s2tail.md (read); m2-frozen-reduces-to-M1.md (read); b4-o-oscillatory-c9-m1-interface.md
(read, for the pinned GMPS object U). GMPS 2022 = M. Guardia, P. Martin, J. Paradela, T. M. Seara,
"Hyperbolic dynamics and oscillatory motions in the 3 Body Problem", arXiv:2207.14351, read in
outline only (abstract, intro, section 2) through the c5-s2tail-A and c9 leaves: Theorem 1.3 is the
A1 join. Zhao (CPAM), Fejoz (2002), Sitnikov, Alekseev, Moser, Llibre-Simo, Moeckel, Gorodetsky-
Kaloshin are quoted only. No float run is used as proof.
"""

from fractions import Fraction as Q

from chemlean import *

# ================================================================================================
# Part 1. The case split is the pair-virial threshold.
# ================================================================================================


@theorem
def a_positive_virial_gap_is_case_one():
    """With W, d, m_i, m_j > 0 and a_W = m_i m_j / (2W): if d > a_W then
    delta = W - m_i m_j / (2d) > 0 and 2 W d > m_i m_j. This is Case I."""
    W, d, mi, mj = (unknown(n, above=0) for n in ("W", "d", "mi", "mj"))
    with given(
        W > 0,
        d > 0,
        mi > 0,
        mj > 0,
        d > mi * mj / (2 * W),
        example=[W == 1, d == 1, mi == 1, mj == 1],
    ):
        return show(W - mi * mj / (2 * d) > 0) and show(2 * W * d > mi * mj)


@theorem
def a_nonpositive_virial_gap_is_case_two():
    """If 2 W d <= m_i m_j then d <= a_W and delta = W - m_i m_j / (2d) <= 0. This is Case II."""
    W, d, mi, mj = (unknown(n, above=0) for n in ("W", "d", "mi", "mj"))
    with given(
        W > 0,
        d > 0,
        mi > 0,
        mj > 0,
        2 * W * d <= mi * mj,
        example=[W == 1, d == Q(1, 8), mi == 1, mj == Q(1, 2)],
    ):
        return show(d <= mi * mj / (2 * W)) and show(W - mi * mj / (2 * d) <= 0)


@theorem
def the_virial_gap_is_monotone_in_d():
    """delta(d) = W - m_i m_j / (2d) is strictly increasing in d, and delta = 0 exactly at d = a_W.
    So the sign of delta is the case split: delta > 0 iff Case I. The boundary is d = a_W."""
    W, d1, d2, mi, mj = (unknown(n, above=0) for n in ("W", "d1", "d2", "mi", "mj"))
    with given(
        W > 0,
        mi > 0,
        mj > 0,
        d1 > 0,
        d1 < d2,
        example=[W == 1, d1 == Q(1, 4), d2 == Q(3, 4), mi == 1, mj == 1],
    ):
        e1 = W - mi * mj / (2 * d1)
        e2 = W - mi * mj / (2 * d2)
        return show(e1 < e2) and show(W - mi * mj / (2 * (mi * mj / (2 * W))) == 0)


# ================================================================================================
# Part 2. Case I: the pair-virial margin, kind O empty (residual r53).
# ================================================================================================


@theorem
def the_first_virial_error_is_within_a_sixth():
    """mr b V / R <= delta / 6 once R >= 6 mr b V / delta (delta > 0)."""
    mr, b, V, R, delta = (unknown(n, above=0) for n in ("mr", "b", "V", "R", "delta"))
    with given(
        delta > 0,
        mr > 0,
        b > 0,
        V > 0,
        6 * mr * b * V / delta <= R,
        example=[delta == 1, mr == 1, b == 1, V == 1, R == 20],
    ):
        return show(mr * b * V / R <= delta / 6)


@theorem
def the_second_virial_error_is_within_a_sixth():
    """8 mr m_k b^2 / R^3 <= delta / 6 once R >= 1 and R >= 48 mr m_k b^2 / delta (delta > 0)."""
    mr, mk, b, R, delta = (unknown(n, above=0) for n in ("mr", "mk", "b", "R", "delta"))
    with given(
        delta > 0,
        mr > 0,
        mk > 0,
        b > 0,
        R >= 1,
        48 * mr * mk * b**2 / delta <= R,
        example=[delta == 1, mr == 1, mk == 1, b == 1, R == 100],
    ):
        return show(8 * mr * mk * b**2 / R**3 <= delta / 6)


@theorem
def the_third_virial_error_is_within_a_sixth():
    """16 mr m_k b V / R^2 <= delta / 6 once R >= 1 and R >= 96 mr m_k b V / delta (delta > 0)."""
    mr, mk, b, V, R, delta = (unknown(n, above=0) for n in ("mr", "mk", "b", "V", "R", "delta"))
    with given(
        delta > 0,
        mr > 0,
        mk > 0,
        b > 0,
        V > 0,
        R >= 1,
        96 * mr * mk * b * V / delta <= R,
        example=[delta == 1, mr == 1, mk == 1, b == 1, V == 1, R == 200],
    ):
        return show(16 * mr * mk * b * V / R**2 <= delta / 6)


@theorem
def a_half_gap_survives_the_window_error():
    """If delta > 0, 0 <= e <= delta/2 and u >= delta - e then u >= delta/2: a window error of at
    most a half leaves a positive margin."""
    u, delta, e = (unknown(n) for n in ("u", "delta", "e"))
    with given(
        delta > 0,
        e >= 0,
        e <= delta / 2,
        u >= delta - e,
        example=[delta == 2, e == Q(1, 2), u == 3],
    ):
        return show(u >= delta / 2)


@theorem
def the_case_one_margin_bounds_the_far_radius():
    """u >= e > 0 and the turn upper bound u (R - b) <= c give R <= b + c / e."""
    u, e, c, R, b = (unknown(n) for n in ("u", "e", "c", "R", "b"))
    with given(
        e > 0,
        c > 0,
        b < R,
        u >= e,
        u * (R - b) <= c,
        example=[e == 1, c == 1, R == 2, b == 1, u == 1],
    ):
        return show(R - b <= c / e) and show(b + c / e >= R)


@theorem
def case_one_turns_far_out_keep_a_margin():
    """In Case I (delta = W - m_i m_j/(2d) > 0): at a far turn the virial lower bound reads
    u_n >= delta - mr err_n, and mr err_n <= delta/2 for R_n >= R_I, so u_n >= delta/2.
    Combined with the turn upper bound u_n (R_n - b) <= c, every such turn has R_n <= b + 2 c/delta.
    So the orbit is of kind B and kind O is empty in Case I. The algebra here is the combination;
    J1 to J7 are the joins."""
    e_mid, delta, u, c, R, b = (unknown(n) for n in ("e_mid", "delta", "u", "c", "R", "b"))
    with given(
        delta > 0,
        c > 0,
        b < R,
        e_mid == delta / 2,
        u >= e_mid,
        u * (R - b) <= c,
        example=[e_mid == 1, delta == 2, u == 1, c == 6, R == 6, b == 1],
    ):
        return (
            show(u >= delta / 2) and show(R - b <= c / (delta / 2)) and show(b + 2 * c / delta >= R)
        )


@theorem
def the_turn_lower_bound_is_positive():
    """At every turn beyond S >= 6b the turn margin u obeys (2/21) c / R <= u. The physical inputs
    are the J1 interaction bound Phi >= c/(R+b) and the J2/J3 kinetic bound K <= c R/(2 (R-b)^2),
    with u = Phi - K; the algebra u >= c/(R+b) - c R/(2 (R-b)^2) >= (2/21) c/R is checked here.
    So the turn margin is strictly positive and of order 1/R, and a bound on R_max is a bound on
    the margin below. (The inputs are joins J1, J2, J3.)"""
    u, R, b, c, Phi, K = (unknown(n, above=0) for n in ("u", "R", "b", "c", "Phi", "K"))
    with given(
        b > 0,
        c > 0,
        6 * b <= R,
        u == Phi - K,
        Phi * (R + b) >= c,
        2 * K * (R - b) ** 2 <= c * R,
        example=[b == 1, c == 21, R == 6, Phi == 3, Q(1, 10) == K, u == Q(29, 10)],
    ):
        return show(u >= (2 / 21) * c / R) and show((2 / 21) * c / R > 0)


# ================================================================================================
# Part 3. Case II: the static facts, the coboundary criterion, and the pinch.
# ================================================================================================


@theorem
def u_times_R_tends_to_c():
    """At a turn: c/(R+b) <= Phi <= c/(R-b), K <= Lam^2/(2 nu R^2), u = Phi - K. For R >= 2b:
    c - (c b + Lam^2/(2 nu))/R <= u R <= c + 2 c b / R. So u_n R_n -> c along turns with
    R_n -> infinity (Theorem A of the trichotomy leaf), at rate 1/R."""
    u, R, b, c, Phi, K, Lam, nu = (
        unknown(n) for n in ("u", "R", "b", "c", "Phi", "K", "Lam", "nu")
    )
    with given(
        b > 0,
        c > 0,
        nu > 0,
        2 * b <= R,
        K >= 0,
        u == Phi - K,
        Phi * (R + b) >= c,
        Phi * (R - b) <= c,
        K * (2 * nu * R**2) <= Lam**2,
        example=[R == 10, b == 1, c == 11, Phi == 1, K == 0, u == 1, nu == 1, Lam == 0],
    ):
        low = show(u * R >= c - (c * b + Lam**2 / (2 * nu)) / R)
        high = show(u * R <= c + 2 * c * b / R)
        return low and high


@theorem
def case_two_puts_the_limit_axis_in_the_window():
    """Case II (d > G0, 2 W d <= m_i m_j): the limit pair axis a_W = m_i m_j / (2W) lies in [d, b).
    The right half is b (W - A/d) = B > 0 with 2 W b > m_i m_j; the left half is 2 W d <= m_i m_j.
    So the virial bounds cannot exclude O in Case II."""
    W, d, b, A, B, mi, mj, mk = (
        unknown(n, above=0) for n in ("W", "d", "b", "A", "B", "mi", "mj", "mk")
    )
    with given(
        W > 0,
        d > 0,
        b > 0,
        mj * mk == A,
        mi * (mj + mk) == B,
        2 * W * d <= mi * mj,
        b * (W - A / d) == B,
        mi * mj < 2 * B,
        mi > 0,
        mj > 0,
        mk > 0,
        example=[
            W == 1,
            d == Q(1, 8),
            b == Q(17, 32),
            Q(1, 200) == A,
            Q(51, 100) == B,
            mi == 1,
            mj == Q(1, 2),
            mk == Q(1, 100),
        ],
    ):
        aW = mi * mj / (2 * W)
        return show(aW >= d) and show(aW < b)


@theorem
def the_step_is_bounded_only_by_the_range_of_u():
    """|u_{n+1} - u_n| < c / (S - b) when both u_n, u_{n+1} lie in (0, c / (S - b)]: the
    compact-passage step is only bounded by the size of u itself, so no static inequality on
    u decides Case II."""
    un, un1, c, g = (unknown(n, above=0) for n in ("un", "un1", "c", "g"))
    with given(
        c > 0,
        g > 0,
        un <= c / g,
        un1 <= c / g,
        un > 0,
        un1 > 0,
        example=[c == 1, g == 3, un == Q(1, 3), un1 == Q(1, 3)],
    ):
        return show(un1 - un < c / g) and show(un - un1 < c / g)


@theorem
def the_dressed_margin_starts_above_half():
    """If |G0| <= C u0^3, C u0^2 <= 1/2 and w0 = u0 - G0, then w0 >= u0/2. This is the first step
    of the coboundary bound: the dressed margin w = u - G starts at half u0."""
    u0, C, G0, w0 = (unknown(n, above=0) for n in ("u0", "C", "G0", "w0"))
    with given(
        u0 > 0,
        C > 0,
        -C * u0**3 <= G0,
        C * u0**3 >= G0,
        C * u0**2 <= Q(1, 2),
        w0 == u0 - G0,
        example=[u0 == 3, Q(1, 18) == C, Q(3, 2) == G0, w0 == Q(3, 2)],
    ):
        return show(2 * w0 >= u0)


@theorem
def a_state_coboundary_gives_a_margin():
    """If 2 w0 >= u0, u (1 + C u^2) >= w0 and C u^2 <= 1/2, then u >= u0/3: a state coboundary of
    the right size would give the common margin. This is the exact form of the missing Case II
    input (Q_exch of the trip-energy-exchange leaf)."""
    u0, C, u, w0 = (unknown(n, above=0) for n in ("u0", "C", "u", "w0"))
    with given(
        u0 > 0,
        C > 0,
        u > 0,
        2 * w0 >= u0,
        u * (1 + C * u**2) >= w0,
        C * u**2 <= Q(1, 2),
        example=[u0 == 3, Q(1, 2) == C, u == 1, w0 == Q(3, 2)],
    ):
        return show(u >= u0 / 3)


@theorem
def the_pair_axis_exceeds_the_limit_axis():
    """NEW (the pinch, lower half). At a far turn the margin is positive, 0 < u_n < W, so the pair's
    own Kepler axis a_p = m_i m_j / (2 (W - u_n)) satisfies a_p > a_W = m_i m_j / (2W). In Case II
    d <= a_W, so at a far turn the pair's Kepler axis is strictly above a_W >= d: a near-Kepler
    orbit of axis at least the hit floor d. Exact algebra."""
    mi, mj, W, u = (unknown(n, above=0) for n in ("mi", "mj", "W", "u"))
    with given(
        mi > 0,
        mj > 0,
        W > 0,
        u < W,
        example=[mi == 1, mj == Q(1, 2), W == 1, u == Q(1, 4)],
    ):
        aW = mi * mj / (2 * W)
        ap = mi * mj / (2 * (W - u))
        return show(ap > aW)


@theorem
def the_pair_axis_is_pinned_to_the_limit_axis():
    """NEW (the pinch, upper half). Theorem A gives u_n R_n = c + r_n with |r_n| <= K_A / R_n
    (K_A = max(c b + Lam^2/(2 nu), 2 c b)). Write u_n = c/R_n + s_n with s_n = r_n / R_n, so
    |s_n| <= K_A / R_n^2. With R_n >= max(1, K_A) and u_n <= W/2:
        a_p - a_W <= 2 a_W (c + K_A) / (W R_n),
    i.e. a_p -> a_W at rate 1/R_n. So the pair axis at far turns is pinned to the Case II limit axis
    a_W, which lies in the admissible window [d, b): the state is consistent with a near-circular
    pair of axis a_W >= d, so no static inequality can decide Case II. Exact algebra."""
    mi, mj, W, c, K, R = (unknown(n, above=0) for n in ("mi", "mj", "W", "c", "K", "R"))
    s = unknown("s")
    with given(
        R >= 1,
        R >= K,
        s >= -K / R**2,
        s <= K / R**2,
        c / R + s > 0,
        c / R + s <= W / 2,
        example=[mi == 1, mj == Q(1, 2), W == 1, c == Q(1, 2), K == 1, R == 2, s == 0],
    ):
        aW = mi * mj / (2 * W)
        ap = mi * mj / (2 * (W - (c / R + s)))
        return show(ap - aW <= 2 * aW * (c + K) / (W * R))


# ================================================================================================
# Part 4. The exact rational instances (A1 datum, and a second window).
# ================================================================================================


@theorem
def the_hierarchical_gap_floor():
    """The GMPS A1 hierarchical bounds (r_ij in [a/2, 3a/2] and R >= 2a, a = a_W) give every gap
    >= a/2 = d. So the real A1 orbit has no hit at the floor d = a_W/2."""
    a, R, rij, rik = (unknown(n) for n in ("a", "R", "rij", "rik"))
    with given(
        a > 0,
        rij >= a / 2,
        rij <= 3 * a / 2,
        2 * a <= R,
        rik >= R - rij,
        example=[a == 1, R == 3, rij == 1, rik == 2],
    ):
        return show(rij >= a / 2) and show(rik >= a / 2)


MI, MJ, MK = Q(1), Q(1, 2), Q(1, 100)  # m_i > 2 m_k, m_i != m_j (GMPS needs the latter)
MTOT, W0 = MI + MJ + MK, Q(1)
A_W, D0, T_GATE = MI * MJ / (2 * W0), MI * MJ / (2 * W0) / 2, Q(1, 2)
A, B = MJ * MK, MI * (MJ + MK)
DD = B + A * T_GATE**2


def _gate_poly(y):
    return (A / y + B) ** 2 * (A * y**2 + B)


def _kk(L):
    return 2 * W0 * MTOT * L**2


def _g0(L):
    return A / (W0 * (1 - B**2 * DD / _kk(L)))


@theorem
def the_exact_case_two_datum():
    """Masses (1, 1/2, 1/100), W = 1, d = 1/8, t = 1/2. For L = 1, 2, 10, 1000: the gate holds at
    y = t and y = 2, B^2 D < K, d > G0, and 2 W d <= m_i m_j (Case II). G0 falls as L grows and the
    gate polynomials do not depend on L (c5-s2tail-A2, `the_gate_is_monotone_in_L`), so the four
    values cover every L >= 1. Exact rational check of the four values."""
    checks = []
    for L in (Q(1), Q(2), Q(10), Q(1000)):
        checks.append(
            _kk(L) > _gate_poly(T_GATE)
            and _kk(L) > _gate_poly(Q(2))
            and _kk(L) > B**2 * DD
            and _g0(L) < D0
            and 2 * W0 * D0 <= MI * MJ
        )
    return all(checks) and MI > 2 * MK and MI != MJ


@theorem
def the_limit_axis_sits_in_the_window():
    """a_W = 1/4, d = 1/8, b = 17/32 for the exact datum: d <= a_W < b, and 3 a_W/2 = 3/8 <= b,
    so the A1 hierarchical bound r_ij <= 3 a_W/2 does not contradict the note-107 bound r_ij <= b.
    Exact rational check."""
    return D0 <= A_W and A_W < B / (W0 - A / D0) and 3 * A_W / 2 <= B / (W0 - A / D0)


@theorem
def a_second_exact_datum_is_nonempty():
    """Masses (2, 1, 1/2), W = 1, e_max = eta = 1/100, d = 7/10, t = 1/2 (c5-s2tail-A1). Then
    a_W = 1, 2 a_W m_k/m_i = 1/2 < 7/10 < 98/100 = a_W (1 - e_max) - eta, so the d-window is
    nonempty and 2 W d <= m_i m_j. Exact rational check."""
    mi, mj, mk = Q(2), Q(1), Q(1, 2)
    W = Q(1)
    aW = mi * mj / (2 * W)
    d = Q(7, 10)
    emax, eta = Q(1, 100), Q(1, 100)
    return (
        2 * aW * mk / mi < d
        and d < aW * (1 - emax) - eta
        and 2 * W * d <= mi * mj
        and mi != mj
        and 2 * mk < mi
    )


# ================================================================================================
# Part 5. The joins no program here checks (named sorries).
# ================================================================================================


@theorem
def the_gate_freezes_the_order():
    """Note 107 sections 1, 2, 4: the gate K > (A/y+B)^2 (A y^2 + B h^2) at y = t and y = 1+h,
    with B^2 D < K, forces y = r_jk / min(r_ij, r_ik) < t < 1 throughout the band; and d > G0
    gives r_ij <= b = B/(W - A/d) on every safe prefix. So the order of r_ij, r_ik is frozen and
    r_ij <= b. J1. Read: note 107 (read in full by the sibling leaf). NOT reproved here."""
    return sorry("J1: note 107 secs 1-4, the gate freezes the pair order and gives r_ij <= b")


@theorem
def the_jacobi_equations_and_the_radial_second_derivative():
    """Q'' = -(M/mu) [ m_i F(Q + a_j q) + m_j F(Q - a_i q) ], F(x) = x/|x|^3, and
    R R'' = |Q'|^2 - R'^2 + Q.Q''. J2, hand calculus written out in the markdown."""
    return sorry("J2: the Jacobi equations and the second derivative of R = |Q|")


@theorem
def a_maximum_of_R_over_an_interval_is_a_turn():
    """R above level C at an interior time t1 and below C at earlier and later times: the maximum
    of R over the interval is interior, where R' = 0 and R'' <= 0. J3, standard real analysis."""
    return sorry("J3: the compact maximum and the first/second derivative tests")


@theorem
def a_final_departure_is_R_going_to_infinity():
    """By reading of the_end_state and fact_what_is_left: a far body that leaves for good has
    R -> infinity (positive or zero limit speed), and liminf R < infinity is the negation. J4 is
    needed ONLY to translate the parent's words "no final departure" into "liminf R < infinity";
    the mathematical content of Theorem OI and of the Case II facts is stated with liminf R
    directly and does not use J4."""
    return sorry("J4: 'final departure of k' is R -> infinity (by reading)")


@theorem
def the_jacobi_split_of_L_and_kinetic_energy():
    """With the centre of mass at rest, L = mr q x q' + nu Q x Q' and the kinetic energy is
    mr |q'|^2/2 + nu |Q'|^2/2; L and E are conserved. J5, standard, written out in the markdown."""
    return sorry("J5: the Jacobi split of L and the kinetic energy, and conservation")


@theorem
def the_pair_equation_and_its_identities():
    """q'' = -mu q/|q|^3 + tau with |tau| <= 2 m_k |q|/(R - |q|)^3 and |Q''| <= M/(R - b)^2, and
    e' = q'.tau, (q.q')' = 2e + mu/|q| + q.tau, where e = |q'|^2/2 - mu/|q|. J6, hand calculus."""
    return sorry("J6: the pair equation, the tide bound and the two identities")


@theorem
def the_window_after_a_far_turn():
    """Global existence under no hit, and the window bootstrap: after a far turn the window
    [t_n, t_n + R_n] stays at R >= 3 R_n / 4 (Taylor with integral remainder, then continuity).
    J7, hand analysis."""
    return sorry("J7: global existence and the window bootstrap after a far turn")


@theorem
def a_1_gmps_real_orbit_exists():
    """A1 (residual r52). For masses with m_0 != m_1, at energy -W and angular momentum L above a
    threshold, GMPS 2022 Theorem 1.3 gives a real planar orbit of kind OS^+ (largest gap: limsup
    infinite, liminf finite); GMPS section 2 / the isolating block gives a uniform-in-time floor:
    there is d0 > 0 with every gap >= d0 for all t >= 0, and the pair is a near-circle of axis
    a_W with r_01 <= 3 a_W / 2 and R >= 2 a_W. Read in outline only. The uniform floor is not a
    displayed bound in the text read: it is the weakest join, pinned to the GMPS object U of the
    c9 leaf (pair-size sandwich, far gap). S-G and S-G2 of c5-s2tail-A1 name the missing pieces
    (GMPS Props 6.4, 6.5, return map)."""
    return sorry(
        "A1 (r52): GMPS 2022 Thm 1.3 plus a uniform-in-time floor (read in outline, pinned to U)"
    )


@theorem
def the_real_orbit_is_in_case_two():
    """Combine A1 with the exact datum: the real A1 orbit has no hit (floor d = a_W/2), no final
    departure (liminf of the largest gap finite), kind O (sup R infinite), and the datum is in the
    frozen Case II. So Q_II is FALSE over the reals, once A1 is granted."""
    return (
        the_hierarchical_gap_floor() and the_exact_case_two_datum() and a_1_gmps_real_orbit_exists()
    )


@theorem
def no_proof_uses_only_the_data_and_the_flow():
    """c5-s2tail-A2 section 4. Let x0 be any start with masses m_i > 2 m_k, m_i != m_j and datum
    (W, L, d) in the A1 region. There is no proof that x0 is not of kind O whose premises are only
    the equations of motion, the hypotheses of Q_II, and the datum tau(x0). For A1 (with the
    scaling x -> lambda x) gives a real O orbit x* with the same masses, W and L; both x0 and x*
    meet all the premises, and x* is O. So any proof of Q_II for rational starts must use the
    arithmetic of the start. Hand logic (J_LOG)."""
    return sorry("r52: no proof of Q_II uses only the data and the flow (hand logic, c5-A2 sec 4)")


@theorem
def q2_rat():
    """Q_II-rat (residual r51). For an exact rational Case II start (m_i > 2 m_k, d > G0,
    2 W d <= m_i m_j, E < 0, no hit, no final departure): exhibit an exact rational orbit with the
    complete O certificate (O1 returns, O2 diverging peaks, O3 valid compact transitions including
    pair changes), or prove that every such start has bounded turn radii (sup_n R_n < infinity).
    Neither is shown. Node O and node T3. Open."""
    return sorry(
        "Q_II-rat (r51): rational Case II starts - exhibit an O certificate, or prove"
        " sup R_n < infinity for all (open)"
    )


# ================================================================================================
# Part 6. Assembly.
# ================================================================================================


@theorem
def the_case_ii_interface_assembled():
    """b4-o-oscillatory-c10-caseii-interface, assembled. Case I (r53): kind O is empty, with the
    explicit margin (2/21) c / R_max, conditional on J1 to J7. Case II: real nonemptiness follows
    from A1 (r52, a literature join, read in outline only); the rational question Q_II-rat (r51)
    is open. The Case II static facts (u_n R_n -> c, a_W in [d, b), the step bound, the coboundary
    criterion) and the new pinch (a_p > a_W, a_p -> a_W at rate 1/R_n) are checked, and are
    consistent with O. Nothing here decides a rational start; no node O1, O2 or O3 is closed."""
    return (
        a_positive_virial_gap_is_case_one()
        and a_nonpositive_virial_gap_is_case_two()
        and the_virial_gap_is_monotone_in_d()
        and the_first_virial_error_is_within_a_sixth()
        and the_second_virial_error_is_within_a_sixth()
        and the_third_virial_error_is_within_a_sixth()
        and a_half_gap_survives_the_window_error()
        and the_case_one_margin_bounds_the_far_radius()
        and case_one_turns_far_out_keep_a_margin()
        and the_turn_lower_bound_is_positive()
        and u_times_R_tends_to_c()
        and case_two_puts_the_limit_axis_in_the_window()
        and the_step_is_bounded_only_by_the_range_of_u()
        and the_dressed_margin_starts_above_half()
        and a_state_coboundary_gives_a_margin()
        and the_pair_axis_exceeds_the_limit_axis()
        and the_pair_axis_is_pinned_to_the_limit_axis()
        and the_hierarchical_gap_floor()
        and the_exact_case_two_datum()
        and the_limit_axis_sits_in_the_window()
        and a_second_exact_datum_is_nonempty()
        and the_gate_freezes_the_order()
        and the_jacobi_equations_and_the_radial_second_derivative()
        and a_maximum_of_R_over_an_interval_is_a_turn()
        and a_final_departure_is_R_going_to_infinity()
        and the_jacobi_split_of_L_and_kinetic_energy()
        and the_pair_equation_and_its_identities()
        and the_window_after_a_far_turn()
        and a_1_gmps_real_orbit_exists()
        and the_real_orbit_is_in_case_two()
        and no_proof_uses_only_the_data_and_the_flow()
        and q2_rat()
    )


# Prints:
#
#     a_W = 1/4  d = 1/8  b = 17/32
#     Case I: O empty, margin delta/2; Case II: real orbit (A1); rational open (Q_II-rat)
#
@main
def show_the_case_ii_interface():
    print("a_W =", A_W, " d =", D0, " b =", B / (W0 - A / D0))
    print("Case I: O empty, margin delta/2; Case II: real orbit (A1); rational open (Q_II-rat)")
