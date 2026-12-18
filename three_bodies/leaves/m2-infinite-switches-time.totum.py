"""Leaf B, node M2: every switch between the two sides of the gate band costs time with jk bound.

Joins made by reading, which no program checks:

- J1. The gate itself (note 107 sections 1 and 2): under (1) with eta > 0, at every time with
  max(r_ij, r_ik) <= h min(r_ij, r_ik), y = r_jk/p < t and E_jk <= -eta W/(1-y) < -eta W, in
  note 107's own form (before 2026-12-18 this text had E_jk < -eta W/(1-y)). Shown for every
  state in space by `m2-note-107-gate`, which `note_107_gate` calls; its band has h >= 1, which
  holds for the h > 1 here. Read are its joins J1 (its unknowns are note 107's state, in Jacobi
  arrows of the centre frame), J2 (p, z and the other named unknowns are fixed by their
  equations) and J3 (modus ponens from its checked theorems).
- J2. The chain rule |d r_ab/dt| <= |v_ab| a.e., and the continuity argument that picks the
  disjoint band intervals (markdown sections 2 and 3). Analysis, by hand.
- J3. That the T of `jacobi_split` is the kinetic energy in the centre frame, and v_ab, w the
  velocities named there. The split itself, T = mu_ab |v_ab|^2 / 2 + m_c (m_a+m_b) |w|^2 / (2M),
  and mu_ab |v_ab|^2 <= 2 T, are proved below for every masses and velocities with zero total
  momentum.
- J4. That the markdown's counting statement matches the arithmetic below (hand).

Sources: note 107 section 3 last paragraph (read), note 41 (read, only for the speed bound idea;
the V used here is derived in the markdown), `m2-note-107-gate.totum.py` (called). No outside
paper is used.
"""

from totum import *

_gate = use("m2-note-107-gate")


@theorem
def a_pair_speed_squared_is_bounded_by_the_total_pair_over_d():
    """T < U <= S/d where S = A + B is the sum of the three mass products, all gaps >= d, W > 0,
    and |v|^2 mu / 2 <= T. Then |v|^2 mu <= 2 S / d. Algebra on the three given inequalities."""
    v2, mu, T, U, S, d, W = (unknown(n) for n in ("v2", "mu", "T", "U", "S", "d", "W"))
    with given(mu > 0, d > 0, W > 0, mu * v2 <= 2 * T, T == U - W, U * d <= S):
        return show(mu * v2 * d <= 2 * S)


@theorem
def a_transit_between_the_band_edges_takes_at_least_h_minus_one_d_over_V():
    """The signed gap D = r_ij - r_ik moves from +(h-1) pa to -(h-1) pb, with pa, pb >= d, at a
    rate at most 2V. So 2 V tau >= (h-1)(pa+pb) >= 2 (h-1) d, hence V tau >= (h-1) d.
    Write u = h-1 and w = V tau (both products are one unknown each)."""
    u, w, pa, pb, d = (unknown(n) for n in ("u", "w", "pa", "pb", "d"))
    with given(u > 0, d > 0, pa >= d, pb >= d, 2 * w >= u * pa + u * pb):
        a = show(u * pa >= u * d)
        b = show(u * pb >= u * d)
        return show(w >= u * d)


@theorem
def a_half_transit_from_equality_to_an_edge_takes_the_notes_time():
    """From D = 0 to |D| = (h-1) p with p >= d at rate at most 2V: 2 V tau >= (h-1) d."""
    V, tau, h, p, d = (unknown(n) for n in ("V", "tau", "h", "p", "d"))
    with given(V > 0, d > 0, h > 1, p >= d, tau >= 0, 2 * V * tau >= (h - 1) * p):
        return show(2 * V * tau >= (h - 1) * d)


@theorem
def bound_time_grows_at_least_linearly_in_the_switch_count():
    """N disjoint intervals in [0,T], each of length at least c, give N c <= measure <= T, so
    N <= T / c. With c = (h-1) d / V this is N <= V T / ((h-1) d)."""
    N, c, m, T = (unknown(n) for n in ("N", "c", "m", "T"))
    with given(c > 0, N >= 0, m >= N * c, T >= m):
        return show(N * c <= T)


@theorem
def a_negative_pair_energy_confines_the_pair_to_a_small_gap():
    """E_jk = T1 - q with q = A/l (so q l = A), T1 >= 0 and E_jk < -g, g = eta W > 0, l > 0, gives
    q > g, and then g l < q l = A."""
    T1, q, l, g, A = (unknown(n) for n in ("T1", "q", "l", "g", "A"))
    with given(T1 >= 0, l > 0, g > 0, q * l == A, T1 - q < -g):
        a = show(q > g)
        return show(g * l < A)


@theorem
def the_far_body_is_farther_than_the_pair_gap_over_t():
    """In the band y = l/p < t. With y p = l, p > 0, y > 0 and 0 < t < 1: l < t p < p."""
    l, p, t, y = (unknown(n) for n in ("l", "p", "t", "y"))
    with given(p > 0, y > 0, t > 0, t < 1, y * p == l, y < t):
        a = show(t * p > y * p)
        return show(t * p > l) and show(p > l)


_ma = unknown("m_a", "kg", above=0)
_mb = unknown("m_b", "kg", above=0)
_mc = unknown("m_c", "kg", above=0)
_va = vector(*[unknown(f"va{k}", "m s^-1") for k in range(3)])
_vb = vector(*[unknown(f"vb{k}", "m s^-1") for k in range(3)])
_vc = vector(*[unknown(f"vc{k}", "m s^-1") for k in range(3)])


@theorem
def jacobi_split():
    """In the centre frame, T = mu_ab |v_ab|^2 / 2 + m_c (m_a+m_b) |w|^2 / (2M), where w is the
    velocity of c relative to the centre of a and b. So mu_ab |v_ab|^2 <= 2 T.

    For all masses above 0 and all velocities in space with m_a v_a + m_b v_b + m_c v_c = 0:
    T = (m_a |v_a|^2 + m_b |v_b|^2 + m_c |v_c|^2) / 2, mu_ab = m_a m_b / (m_a + m_b),
    v_ab = v_a - v_b, w = v_c - (m_a v_a + m_b v_b) / (m_a + m_b), M = m_a + m_b + m_c.
    Exact algebra. That T is the kinetic energy is the join J3.
    """
    pair = _ma + _mb
    kinetic = (_ma * norm_squared(_va) + _mb * norm_squared(_vb) + _mc * norm_squared(_vc)) / 2
    reduced = _ma * _mb / pair
    relative = _va - _vb
    outer = _vc - (_va * _ma + _vb * _mb) / pair
    momentum = _va * _ma + _vb * _mb + _vc * _mc
    with given(*[momentum[k] == 0 * momentum[k] for k in range(3)]):
        split = show(
            kinetic
            == reduced * norm_squared(relative) / 2
            + _mc * pair * norm_squared(outer) / (2 * (pair + _mc))
        )
        bound = show(reduced * norm_squared(relative) <= 2 * kinetic, using=[split])
        return split and bound


@theorem
def note_107_gate():
    """Note 107 sections 1, 2: under (1) and eta > 0, every time in the band has y < t and
    E_jk <= -eta W/(1-y) < -eta W. Shown for every state in space by `m2-note-107-gate` (join J1):
    y < t (`the_gate_excludes_the_band`), (1 - y) E_jk <= -eta W (`the_gate_binds_the_third_pair`)
    and, with eta > 0, E_jk < -eta W (`with_eta_above_zero_the_third_pair_is_bound`)."""
    return (
        _gate.the_gate_excludes_the_band()
        and _gate.the_gate_binds_the_third_pair()
        and _gate.with_eta_above_zero_the_third_pair_is_bound()
    )


@theorem
def switches_versus_turns_beyond_S1():
    """The task asks to show the switch intervals cannot all coincide with turns beyond S1. A turn
    is an instant; a switch interval has length at least c > 0. The statement is ill-posed as
    written. What can be shown is only that each interval has far body i at distance p > l/t
    from both j and k. Whether such an interval contains a turn beyond S1 is open data for the
    leaf m2-band-transfer."""
    return sorry("switch intervals versus turns beyond S1: ill-posed; no statement proved")
