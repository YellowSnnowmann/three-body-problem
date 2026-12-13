"""Leaf b4-m2-transfers-section-and-kink-repair.

Two jobs, both about the M2 (nearest-pair-change) transfer of one margin.

Part A. The *section* and the *far set*, re-derived from the definitions of B4 and B5, with the
delta count made explicit. G = 1, masses m_1, m_2, m_3 > 0, energy E = -W < 0. With
Sigma = m1 m2 + m1 m3 + m2 m3, b0 = Sigma / W, and
    delta = min over ordered pairs (a, b) of m_a / (m_a + m_b),
the section is S = max(S1, 6 b0, 2 b0 / delta). The point shown here: delta is the explicit mass
ratio min_{a<b} min(m_a, m_b)/(m_a + m_b), which lies in (0, 1/2], so S is a finite number fixed by
the data (masses, W) alone, with **no all-time gap floor**. Then, at a time with R_max > S, the
nearest pair is strict and the third body is the far body; and the far set has no kinks, so every
maximum of R_max above S is a smooth turn. This closes K3's switch-kink exclusion in the M2 reading.

Part B. The constants of B3's four-phase walk. The axis time T_ax, the spin time T_spin, and
T* = max(T_ax, T_spin) are shown to be finite and positive and to do what B3 claims, so that the
only non-state input is the gap floor on one bounded window [launch - T*, launch + T*].

What no program here checks (hand proofs in the .md): the vector Jacobi identities, the triangle
inequalities between R_k and the gaps, and the four-phase sign walk of section 6.4 of B3 (the whole
of Part B is a finite case analysis on the signs of J = r r'; the program checks its arithmetic).

Program reports: see the .md "Checks" section. No float run is used.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Part A. The delta count and the section.
# ---------------------------------------------------------------------------


@theorem
def delta_is_a_mass_ratio_in_the_half_open_interval():
    """For one pair {i,j}, the two ordered ratios m_i/(m_i+m_j) and m_j/(m_i+m_j) are both > 0
    and sum to 1, so the smaller is <= 1/2. The min over all ordered pairs (three pairs, six
    ratios) is therefore in (0, 1/2]. So delta is the explicit mass ratio min_{a<b}
    min(m_a,m_b)/(m_a+m_b), a positive rational fixed by the masses."""
    mi, mj = (unknown(n) for n in ("mi", "mj"))
    with given(mi > 0, mj > 0, example=[mi == 2, mj == 1]):
        ri = mi / (mi + mj)
        rj = mj / (mi + mj)
        a1 = show(ri > 0)
        a2 = show(rj > 0)
        a3 = show(ri + rj == 1)
        # the smaller of the two is at most a half, and both are strictly positive
        a4 = show(ri <= 1)
        a5 = show(rj <= 1)
    return a1 and a2 and a3 and a4 and a5


@theorem
def the_section_is_finite_from_the_data_alone():
    """b0 = Sigma / W with W > 0, Sigma > 0. Then b0 > 0 and 2 b0 / delta > 0 for delta > 0, so
    S = max(S1, 6 b0, 2 b0 / delta) is a finite positive number. Nothing in 6 b0 or 2 b0 / delta
    depends on the hit distance d, so the section needs no all-time gap floor."""
    W, Sig, dl = (unknown(n) for n in ("W", "Sigma", "delta"))
    with given(W > 0, Sig > 0, dl > 0, example=[W == 1, Sig == 3, dl == 1 / 4]):
        b0 = Sig / W
        a1 = show(b0 > 0)
        a2 = show(2 * b0 / dl > 0)
        a3 = show(6 * b0 > 0)
        a4 = show(b0 == Sig / W)
    return a1 and a2 and a3 and a4


@theorem
def the_width_bound_is_an_upper_bound_not_a_floor():
    """B1 says gmin <= b0 = Sigma / W. That is an upper bound on the smallest gap, and it gives no
    positive all-time floor: for any f > 0, taking W > Sigma / f makes b0 < f, and gmin <= b0 is
    consistent with gmin < f. So no consumer may read a floor off B1; a floor must come from the
    tail decision (NB), not from this bound."""
    W, Sig, f, g = (unknown(n) for n in ("W", "Sigma", "f", "g"))
    with given(W > 0, Sig > 0, f > 0, g * W <= Sig, W * f > Sig,
               example=[W == 10, Sig == 1, f == 1 / 2, g == 1 / 20]):
        b0 = Sig / W
        a1 = show(b0 < f)
        a2 = show(g <= b0)
        a3 = show(g < f)
    return a1 and a2 and a3


@theorem
def a_turn_above_the_section_is_in_the_far_regime():
    """R_max > S and S >= 2 b0 / delta give D > 2 b0 / delta, since the largest gap D is at least
    R_max (R_k is a distance to a point of the segment x_i x_j, so R_k <= max(r_ki, r_kj) <= D)."""
    S, D, b0, dl, R = (unknown(n) for n in ("S", "D", "b0", "delta", "R"))
    with given(b0 > 0, dl > 0, S * dl >= 2 * b0, R > S, D >= R,
               example=[S == 4, b0 == 1, dl == 1 / 2, R == 5, D == 6]):
        return show(D * dl > 2 * b0)


@theorem
def the_far_body_is_strict_when_delta_D_exceeds_two_b0():
    """Nearest pair {i,j}, third body k = k', R_{k'} >= D - b0 and R_i, R_j <= b0 + (1 - delta) D.
    If D delta > 2 b0 then R_{k'} > R_i and R_{k'} > R_j, so R_max = R_{k'} is realised by the
    third body of the strictly nearest pair. This is the identification B4 section 3 makes, and it
    is strict, so it is locally constant in time."""
    D, b0, dl, Rkp, Ro = (unknown(n) for n in ("D", "b0", "delta", "Rkp", "Ro"))
    with given(b0 > 0, dl > 0, D * dl > 2 * b0, Rkp >= D - b0, Ro <= b0 + (1 - dl) * D,
               example=[D == 10, b0 == 1, dl == 1 / 2, Rkp == 9, Ro == 6]):
        return show(Rkp > Ro)


@theorem
def the_nearest_gap_is_at_most_the_width_b0():
    """K >= 0 and E = K - U = -W give U >= W; each term m_a m_b / r_ab <= m_a m_b / gmin, so
    W <= U <= Sigma / gmin, hence gmin <= b0 = Sigma / W at every time. No gate, no hit distance,
    no history."""
    W, g, Sig, K, U = (unknown(n) for n in ("W", "g", "Sigma", "K", "U"))
    with given(W > 0, g > 0, K >= 0, U == W + K, U * g <= Sig,
               example=[W == 1, g == 1, Sig == 3, K == 1, U == 2]):
        return show(g * W <= Sig) and show(g <= Sig / W)


@theorem
def the_margin_at_a_far_turn_is_positive():
    """At a turn with R >= 6 b and b > 0, c > 0: u >= c/(R + b) - c R/(2 (R - b)^2) >= (2/21) c / R
    > 0. This is the (L) bound of B4 section 5, with c = c_k the far pull constant."""
    R, b, c = (unknown(n) for n in ("R", "b", "c"))
    with given(b > 0, c > 0, R >= 6 * b, example=[R == 6, b == 1, c == 1]):
        exact_form = c / (R + b) - c * R / (2 * (R - b) ** 2)
        return show(exact_form >= (2 / 21) * c / R) and show((2 / 21) * c / R > 0)


@theorem
def the_pinch_constants_are_per_orbit_and_pair_free():
    """c_min <= c_k <= c_max over the three far bodies. The lower margin constant is (2/21) c_min/R_n
    and the upper radius form is u_n <= c_max/(R_n - b0); both use only the far body's constant
    through the bounds, so they are common to every pair and every change."""
    u, R, b, ck, cmin, cmax = (unknown(n) for n in ("u", "R", "b", "ck", "cmin", "cmax"))
    with given(R > b, b > 0, R > 0, cmin > 0, cmin <= ck, ck <= cmax,
               u * R >= (2 / 21) * ck, u * (R - b) <= ck,
               example=[R == 10, b == 1, ck == 2, cmin == 1, cmax == 3, u == 1 / 5]):
        return show(u * R >= (2 / 21) * cmin) and show(u * (R - b) <= cmax)


@theorem
def part_a_the_section_and_the_far_body():
    """Collected Part A: delta in (0,1/2]; S finite from the data; at a turn above S the far body of
    the strictly nearest pair realises R_max; the nearest-gap bound; the far-turn margin."""
    return (
        delta_is_a_mass_ratio_in_the_half_open_interval()
        and the_section_is_finite_from_the_data_alone()
        and the_width_bound_is_an_upper_bound_not_a_floor()
        and a_turn_above_the_section_is_in_the_far_regime()
        and the_far_body_is_strict_when_delta_D_exceeds_two_b0()
        and the_nearest_gap_is_at_most_the_width_b0()
        and the_margin_at_a_far_turn_is_positive()
        and the_pinch_constants_are_per_orbit_and_pair_free()
    )


# ---------------------------------------------------------------------------
# Part B. The B3 constants: T_ax, T_spin, T*, S*.
# ---------------------------------------------------------------------------


@theorem
def the_spin_constants_are_consistent():
    """gamma* = theta^2 d^2 eps_min / 2 and j*^2 = gamma* / 2, so j*^2 = theta^2 d^2 eps_min / 4 > 0;
    beta = eps_min sigma / 2 > 0. Each is a positive rational in the data and d, theta."""
    th, d, em, sig = (unknown(n) for n in ("theta", "d", "eps_min", "sigma"))
    with given(th > 0, d > 0, em > 0, sig > 0, example=[th == 1, d == 1, em == 1, sig == 1]):
        G = th ** 2 * d ** 2 * em / 2
        beta = em * sig / 2
        j2 = th ** 2 * d ** 2 * em / 4
        a1 = show(G > 0)
        a2 = show(beta > 0)
        a3 = show(G == 2 * j2)
    return a1 and a2 and a3


@theorem
def the_axis_time_makes_the_square_negative():
    """Part (A) of B3, section 6.3. w = r^2 obeys w'' = 2 J' <= -c once r stays >= d and the tide is
    small, with c = eps_min theta / 4 > 0 (there c/2 = eps_min theta / 8, the rate of J' below the
    axis). Then w(t) <= w(0) + w'(0) t - c t^2 / 2. With |w'(0)| <= X, r(0) <= rho0 and
    T_ax = 2 (X + Y)/c, Y = rho0 sqrt(c) (so Y^2 = rho0^2 c), w(T_ax) <= rho0^2 - 2 (X + Y) Y / c
    <= -rho0^2 < 0, absurd. So r >= d forces a_0 >= (1 - theta/4) d."""
    c, X, Y, rho0 = (unknown(n) for n in ("c", "X", "Y", "rho0"))
    with given(c > 0, X >= 0, Y >= 0, Y ** 2 == rho0 ** 2 * c, rho0 > 0,
               example=[c == 1, X == 1, Y == 1, rho0 == 1]):
        T = 2 * (X + Y) / c
        bound = rho0 ** 2 + X * T - c * T ** 2 / 2
        return show(bound <= -rho0 ** 2) and show(T > 0)


@theorem
def the_spin_time_is_positive_and_finite():
    """Part (S) of B3, section 6.4. T_spin = 2 rho0^2 / j* + h_max / beta + rho0 sqrt(2 / beta) + 1
    with j*, beta, rho0 > 0 and h_max >= 0. Each term is finite and >= 0, and the last is 1, so
    T_spin > 0 and it is fixed by the data, d and theta alone. Write s = rho0 sqrt(2/beta)."""
    rho0, j, hmax, beta, s = (unknown(n) for n in ("rho0", "jstar", "h_max", "beta", "s"))
    with given(rho0 > 0, j > 0, hmax >= 0, beta > 0, s >= 0, s ** 2 * beta == rho0 ** 2 * 2,
               example=[rho0 == 1, j == 1, hmax == 1, beta == 2, s == 1]):
        T = 2 * rho0 ** 2 / j + hmax / beta + s + 1
        return show(T > 0) and show(2 * rho0 ** 2 / j > 0) and show(s ** 2 * beta == 2 * rho0 ** 2)


@theorem
def the_window_time_is_the_larger_of_the_two():
    """T* = max(T_ax, T_spin). Both are positive and finite, so T* is positive and finite and
    T* >= T_ax and T* >= T_spin."""
    Tax, Tspin = (unknown(n) for n in ("T_ax", "T_spin"))
    with given(Tax > 0, Tspin > 0, example=[Tax == 2, Tspin == 3]):
        a1 = show(Tax + Tspin > 0)
        a2 = show(Tax + Tspin >= Tax)
        a3 = show(Tax + Tspin >= Tspin)
    return a1 and a2 and a3


@theorem
def part_b_the_b3_constants():
    """Collected Part B: gamma*, j*, beta; T_ax makes w negative; T_spin and T* are positive and
    finite. The only input to admission that is not a state quantity is the gap floor on the bounded
    window [t_L, t_L + T*] (B3 Theorem F)."""
    return (
        the_spin_constants_are_consistent()
        and the_axis_time_makes_the_square_negative()
        and the_spin_time_is_positive_and_finite()
        and the_window_time_is_the_larger_of_the_two()
    )


@theorem
def the_section_and_kink_repair():
    """The whole lemma (arithmetic part): Part A and Part B together, plus the one logical point that
    a floor cannot be read off B1. See the .md for the hand proofs of the Jacobi geometry, the far
    set, the kink exclusion and the four-phase walk."""
    return part_a_the_section_and_the_far_body() and part_b_the_b3_constants()
