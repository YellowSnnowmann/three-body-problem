"""Leaf b4-s1-excursions-b4-compact-margin-iff-diameter: the compact-margin equivalence, reduced.

Group s1-excursions, residual s1-excursions-r34 ("K3 margin").  Program:
b4-s1-excursions-b4-compact-margin-iff-diameter.chem.py.  This reproves and corrects
r2-g4-ledger-K3-margin-from-diameter-bound: under E < 0, NOHIT and M1, a uniform far-turn margin
together with launch margins is equivalent to a bounded diameter with a strict gap floor.  The pair
floor is not used, E_pair - E >= j is a conclusion, the switch kink is covered beyond S1 = 8 P/e,
and the compact-phase floor is a separate obligation the launch margins do not supply.

Correction to the previous version of this leaf: the launch-margin direction (BD2) => (Mb) needs
ONLY the one-period tide bound (J-peri) and NO drift; the trip-floor direction (Mb) => (BD2 on a
trip) needs ONLY the one-trip drift (DR) and NO J-peri.  The two named steps are not shared: J-peri
sits in direction A alone, DR in direction B alone.  The previous version used DR in direction A
too, where it is not needed.

Setting (G = 1; otherwise put G in every B and in kappa).  Masses m1, m2, m3 > 0, E = -e < 0,
NOHIT(x, d): every gap is >= d > 0 for all t >= 0, so the motion is smooth and analytic.
P = m1 m2 + m1 m3 + m2 m3.

For a nearest pair {i, j} at a time, far body k:
    M_p = m_i + m_j,  B_k = m_k M_p,  f = m_k M_p / M,  kappa = m_i + m_j,
    q = x_j - x_i,  r = |q|,  Y = x_k - c_ij,  R = |Y|,
    d_i = |Y + alpha q|,  d_j = |Y - beta q|,  u = E_pair - E.
R_max(t) = the largest of the three radii R_ab(t) = |x_c - c_ab|.  B_min, B_max are the least and
greatest of the three B_k.  S1 = 8 P/e.  a_hi = m_i m_j/e is the axis bound on the far set.

Osculating elements of the nearest pair at a launch: axis a, eccentricity e_osc, pericentre
    q_p = a (1 - e_osc),  apocentre Q = a (1 + e_osc),  spin  s^2 = kappa a (1 - e_osc^2),
so  J = s^2 - 2 kappa d + kappa d^2/a = kappa (q_p - d)(Q - d)/a   (exact; checked below).

WHAT THIS PROGRAM CHECKS (for every case, not samples): the scalar content of both directions.
Direction A (BD => Ma): J-sect and (F1), (F2) with the radial bound (K) give u >= 104 B_k/(441 R)
at a far turn; a uniform bound R <= D_max then gives u >= u_* = 104 B_min/(441 D_max).  Direction A
(BD2 => Mb): the floor over one inner period gives the osculating pericentre q_p >= d + delta/2
(J-peri, named sorry), and the exact factorisation gives J >= kappa (delta/2)^2 / a_hi -- NO drift.
The far-set axis bound a <= a_hi (from u <= e/2) is mechanised here too.  Direction B (Ma => BD1):
the upper bound u <= B_k/(R - r) and r <= P/e turn u >= u_* into R <= P/e + B_max/u_*; the diameter
is at most R + P/e.  Direction B (Mb => BD2 on a trip): the one-trip drift (DR, named sorry) keeps
J(t) >= 3 j_*/4, and J = kappa(q_p-d)(Q-d)/a with a >= d, Q - d <= 2 a_hi gives
q_p - d >= 3 j_* d/(8 kappa a_hi); the actual gap is >= q_p (J-osc) -- NO J-peri.  The kink step
(J-kink) is the scalar fact r <= R/8.

The open inputs are the interfaces H (the uniform safe-prefix diameter bound, direction A), RETURN
(every excursion beyond S1 ends in a turn, direction B), J-peri (direction A), DR (direction B), and
the compact-phase floor (Mc) (a separate obligation; not implied by the launch margins).  H, RETURN
and (Mc) are interfaces; J-peri and DR are named sorries below.  None is proved here.

Note on layout: chemlean's proof search is order-sensitive, so the launch-margin and trip-floor
theorems are placed before the K3 turn theorems (the reverse order makes the K3 prover fail on the
launch-margin goal).  Each group of symbols is declared just before the theorem that first uses it.
"""

from chemlean import *

_kappa = unknown("kappa", above=0)  # kappa = m_i + m_j
_mimj = unknown("m_i m_j", above=0)  # the product of the two pair masses
_a = unknown("a", above=0)  # osculating semi-axis
_ah = unknown("a_hi", above=0)  # axis bound m_i m_j / e
_Epair = unknown("E_pair")  # the pair energy E_pair = -m_i m_j/(2a)


# ---------------------------------------------------------------------------------------------
# The two imported named obligations (both conditional, neither derived here).
# They are placed first because chemlean's proof search is order-sensitive.
# ---------------------------------------------------------------------------------------------
@theorem
def actual_gap_reaches_the_osculating_periapsis():
    """J-peri (imported, named sorry): within one inner period T_in <= 2 pi sqrt(a_hi^3/kappa) after
    a launch, the far body keeps R >= S/2 and the pair relative motion stays within C_tide S^-3 of
    the
    osculating Kepler arc, which reaches r = q_p once per period; hence min r <= q_p + C_tide S^-3.
    Carried conditionally by b4-s1-excursions-b4-compact-j-peri (three standard analytic steps) and
    b4-s1-excursions-b4-compact-launch-j-from-floor.  NOT derived here."""
    return sorry(
        "The osculating Kepler arc of the pair at a launch reaches its pericentre q_p within one "
        "inner period, and the true pair relative motion is within C_tide S^-3 of it (Volterra "
        "comparison, operator norm 2 kappa/|x|^3 of the force gradient, Kepler arc existence). "
        "Imported from b4-s1-excursions-b4-compact-j-peri; not re-derived here."
    )


@theorem
def DR_uniform_in_one_trip():
    """DR (imported, named sorry): over one trip the osculating elements a and |s| of the pair move
    by at most C S^-3 and C S^-3/2, uniform in the launch radius, the launch speed, the outer
    energy, the duration and the trip index (no sum over trips).  Hence
    J(t) = |s|^2 - 2 kappa d + kappa d^2/a moves by at most C_J S^-3/2 over the trip, carried
    conditionally by
    b4-s1-excursions-b4-drift-dr-uniform-exponent and its four inputs.  NOT derived here."""
    return sorry(
        "Over one trip, |a(t) - a(t0)| <= C_a S^-3 and | |s|(t) - |s(t0)| | <= C_s S^-3/2 with "
        "constants free of the launch speed, the outer apogee, the duration and the trip index; "
        "hence |J(t) - J(t0)| <= C_J S^-3/2.  Imported from b4-s1-excursions-b4-drift-dr-uniform-"
        "exponent; not re-derived here."
    )



# ---------------------------------------------------------------------------------------------
# The axis bound on the far set: u <= e/2 gives E_pair <= -e/2, hence a <= a_hi = m_i m_j/e.
# Scalar and unitless; the binding e_axis is a plain positive number, as in c1-a2.
# ---------------------------------------------------------------------------------------------
@theorem
def the_far_set_bounds_the_pair_axis():
    """On any time with u <= e/2 (true for R - r >= 2 B_max/e by F5 and r <= P/e): E_pair <= -e/2
    < 0, so |E_pair| >= e/2 and the osculating axis a = m_i m_j/(2 |E_pair|) <= m_i m_j/e = a_hi.

    (a_hi = m_i m_j/e is the axis bound of c1-a2; with G = 1 the pair energy is
    E_pair = -m_i m_j/(2a), the relative two-body energy at reduced mass m_i m_j/kappa.)"""
    ez = unknown("e_axis", above=0)
    with given(
        ez > 0,
        _mimj > 0,
        _Epair <= -ez / 2,
        _a * 2 * (-_Epair) == _mimj,
        _ah * ez == _mimj,
    ):
        return show(_a <= _ah) and show(_a > 0)


# ---------------------------------------------------------------------------------------------
# The exact factorisation of the launch margin J (no use of the flow).
# ---------------------------------------------------------------------------------------------
_qp = unknown("q_p", above=0)  # osculating pericentre a(1-e_osc)
_Q = unknown("Q", above=0)  # osculating apocentre a(1+e_osc)
_d = unknown("d", above=0)  # hit distance
_s2 = unknown("s2", above=0)  # |s|^2
_Jm = unknown("J")  # the launch margin


@theorem
def J_factorisation():
    """q_p = a(1-e_osc), Q = a(1+e_osc), q_p + Q = 2a, |s|^2 = kappa q_p Q / a, give
    J = |s|^2 - 2 kappa d + kappa d^2/a = kappa (q_p - d)(Q - d)/a.  Exact; no flow."""
    with given(
        _qp + _Q == 2 * _a,
        _kappa * _qp * _Q == _a * _s2,
        _Jm == _s2 - 2 * _kappa * _d + _kappa * _d**2 / _a,
        _a > 0,
        _kappa > 0,
    ):
        return show(_Jm == _kappa * (_qp - _d) * (_Q - _d) / _a)


# ---------------------------------------------------------------------------------------------
# Direction A, launch margin (BD2 => Mb): the one-period tide bound alone, no drift.
# ---------------------------------------------------------------------------------------------
_delta = unknown("delta", above=0)  # the strict floor excess: inf gap >= d + delta
_jstar = unknown("j_star", above=0)  # the launch margin
_Ctide = unknown("C_tide", above=0)  # the J-peri comparison constant


@theorem
def the_strict_floor_gives_the_launch_margin():
    """(BD2) => (Mb), with NO drift.  The floor r >= d + delta on the next inner period and J-peri
    give q_p >= d + delta - C_tide S^-3 >= d + delta/2 once C_tide S^-3 <= delta/2.  With
    Q - d >= q_p - d and a <= a_hi, the exact factorisation gives J >= kappa (delta/2)^2 / a_hi =
    j_* > 0.

    Uses J-peri alone (direction A); no DR, no pair floor, no sum over trips."""
    _Sl = unknown("S_launch", above=0)
    with given(
        _delta > 0,
        _Ctide > 0,
        _Sl > 0,
        _a > 0,
        _ah > 0,
        _kappa > 0,
        _qp >= _d + _delta - _Ctide / _Sl**3,
        _Ctide / _Sl**3 <= _delta / 2,
        _qp - _d >= _delta / 2,
        _Q - _d >= _qp - _d,
        _a <= _ah,
        _jstar * _ah == _kappa * (_delta / 2) ** 2,
        example=[
            _kappa == 1,
            _a == 2,
            _ah == 4,
            _d == 1,
            _delta == 1,
            _qp == 2,
            _Q == 3,
            _jstar == exact("1/16"),
            _Ctide == 1,
            _Sl == 2,
        ],
    ):
        a1 = show(_qp - _d >= _delta / 2)
        a2 = show(_Q - _d >= _delta / 2)
        b1 = show((_qp - _d) * (_Q - _d) >= (_delta / 2) ** 2, using=[a1, a2])
        b2 = show(1 / _a >= 1 / _ah)
        c1 = show((_qp - _d) * (_Q - _d) / _a >= (_delta / 2) ** 2 / _ah, using=[b1, b2])
        J = _kappa * (_qp - _d) * (_Q - _d) / _a
        a3 = show(_kappa * (_delta / 2) ** 2 / _ah <= J, using=[c1])
        a4 = show(_kappa * (_delta / 2) ** 2 / _ah == _jstar)
        return actual_gap_reaches_the_osculating_periapsis() and a1 and a2 and a3 and a4


# ---------------------------------------------------------------------------------------------
# Direction B, trip floor (Mb => BD2 on a trip): the one-trip drift alone, no J-peri.
# ---------------------------------------------------------------------------------------------
@theorem
def a_launch_margin_floors_the_trip():
    """(Mb) + DR => the pair gap floor on a trip, with NO J-peri.  J(t0) >= j_* and the one-trip
    drift keep J(t) >= 3 j_*/4 on the trip.  With the exact factorisation, a >= d (as q_p > d)
    and Q - d <= 2 a_hi, this gives
    q_p - d = J a/(kappa (Q - d)) >= 3 j_* d/(8 kappa a_hi) = delta_trip.
    The actual gap is >= q_p (the instantaneous radius lies on its osculating ellipse, J-osc).

    Uses DR alone (direction B); no J-peri.  (The forward direction of the same bound, from a floor
    to the margin, is the_strict_floor_gives_the_launch_margin above.)"""
    _delta_trip = unknown("delta_trip", above=0)
    with given(
        _kappa > 0,
        _d > 0,
        _a > 0,
        _ah > 0,
        _jstar > 0,
        _delta_trip == 3 * _jstar * _d / (8 * _kappa * _ah),
        _a >= _d,
        _d < _Q,
        _Q - _d <= 2 * _ah,
        _Jm >= 3 * _jstar / 4,
        _Jm == _kappa * (_qp - _d) * (_Q - _d) / _a,
        example=[
            _kappa == 1,
            _d == 1,
            _a == 2,
            _ah == 4,
            _jstar == 1,
            _Q == 3,
            _qp == exact("7/4"),
            _Jm == exact("3/4"),
            _delta_trip == exact("3/32"),
        ],
    ):
        a1 = show(_qp - _d >= _delta_trip)
        a2 = show(_delta_trip > 0)
        return DR_uniform_in_one_trip() and a1 and a2


# ---------------------------------------------------------------------------------------------
# The floor: least of the compact-phase floor and the trip floor.
# ---------------------------------------------------------------------------------------------
# The drift of J over one trip is at most C_J S^-3/2, so a launch margin j_* leaves >= 3 j_*/4
# provided C_J S^-3/2 <= j_*/4, i.e. S >= (4 C_J / j_*)^(2/3).  That S_0 threshold is a scalar
# condition on the constants; it enters the assembly through the named sorry DR.
_dc = unknown("delta_c", above=0)  # the compact-phase floor excess


@theorem
def the_floor_is_the_least_of_three_positive_numbers():
    """Every compact-phase gap >= d + delta_c; every trip pair gap >= d + delta_trip; every far
    gap >= d + delta_c.  Then every gap at every time is >= d + m,
    m = min(delta_c, delta_trip) > 0.
    (delta_trip = 3 j_* d/(8 kappa a_hi); the far gaps on a trip are >= R - r >= S - P/e >=
    d + delta_c once S >= P/e + d + delta_c, a scalar condition in the assembly.)"""
    m = unknown("m_floor", above=0)
    gap = unknown("gap")
    trip = 3 * _jstar * _d / (8 * _kappa * _ah)
    with given(_kappa > 0, _d > 0, _ah > 0, _jstar > 0, _dc > 0, m <= _dc, m <= trip):
        with given(gap >= _d + _dc):
            c1 = show(gap >= _d + m)
        with given(gap >= _d + trip):
            c2 = show(gap >= _d + m)
        return c1 and c2 and show(m > 0)


# ---------------------------------------------------------------------------------------------
# Direction A: a diameter bound gives a common margin at every far turn (K3 A).
# ---------------------------------------------------------------------------------------------
_B = unknown("B_k", "kg^2", above=0)  # B_k = m_k M_p
_R = unknown("R", "m", above=0)
_r = unknown("r", "m", above=0)
_pot = unknown("pot", "kg^2 m^-1", above=0)  # m_k(m_i/d_i + m_j/d_j)
_T = unknown("T_out", "kg^2 m^-1", above=0)  # (f/2)|Y'|^2
_u = unknown("u", "kg^2 m^-1")  # E_pair - E
_w = unknown("w", "m", above=0)  # R - r


@theorem
def a_far_turn_keeps_a_fixed_part_of_B_over_R():
    """At a far turn (R >= 8 r, r <= P/e <= R/8): pot >= B_k/(R + r) and
    T_out <= B_k R/(2 (R - r)^2) (F1, F2, K) give u = pot - T_out >= 104 B_k/(441 R)."""
    with given(
        8 * _r <= _R,
        _r < _R,
        _w == _R - _r,
        _pot >= _B / (_R + _r),
        _B * _R / (2 * _w**2) >= _T,
        _u == _pot - _T,
    ):
        a1 = show(_B / (_R + _r) >= 8 * _B / (9 * _R))
        a2 = show(_B * _R / (2 * _w**2) <= 32 * _B / (49 * _R))
        a3 = show(_u >= 104 * _B / (441 * _R))
    return a1 and a2 and a3


_D = unknown("D_max", "m", above=0)
_Bmin = unknown("B_min", "kg^2", above=0)
_ustar = unknown("u_star", "kg^2 m^-1", above=0)


@theorem
def a_diameter_bound_gives_the_common_margin():
    """B_k >= B_min, R <= D_max and u >= 104 B_k/(441 R) give u >= u_* = 104 B_min/(441 D_max) > 0.

    H enters here, and only here: H is "there is D_max < infinity with diam <= D_max on every safe
    prefix", so by R_max <= diam (F4) every far turn has R <= D_max.  No pair floor is used."""
    with given(
        _Bmin <= _B, _R <= _D, _u >= 104 * _B / (441 * _R), _ustar == 104 * _Bmin / (441 * _D)
    ):
        return show(_u >= _ustar)


# ---------------------------------------------------------------------------------------------
# Direction B: a common margin bounds every turn radius, and hence the diameter (K3 B).
# ---------------------------------------------------------------------------------------------
_Bmax = unknown("B_max", "kg^2", above=0)
_g = unknown("g", "m", above=0)  # the least gap
_P = unknown("P", "kg^2", above=0)  # m1 m2 + m1 m3 + m2 m3
_e = unknown("e", "kg^2 m^-1", above=0)  # -E


@theorem
def a_common_margin_bounds_every_turn_radius():
    """u <= B_k/(R - r) (drop -(f/2)|Y'|^2 <= 0 and use d_i, d_j >= R - r, F5) with B_k <= B_max,
    u >= u_* and r = g <= P/e give R <= r + B_max/u_* <= P/e + B_max/u_*."""
    with given(
        _w == _R - _r,
        _Bmax >= _B,
        _u <= _B / _w,
        _u >= _ustar,
        _g * _e <= _P,
        _r == _g,
    ):
        a1 = show(_w <= _B / _u)
        a2 = show(_r + _Bmax / _ustar >= _R)
        a3 = show(_r <= _P / _e)
    return a1 and a2 and a3


_S = unknown("S", "m", above=0)
_dij = unknown("d_ij", "m", above=0)
_dik = unknown("d_ik", "m", above=0)
_djk = unknown("d_jk", "m", above=0)
_diam = unknown("diameter", "m", above=0)


@theorem
def a_radius_bound_gives_a_diameter_bound():
    """g <= P/e (confinement, sharp form), R <= S, and d_ik, d_jk <= R + g (triangle) give
    diam = max(d_ij, d_ik, d_jk) <= S + P/e, since d_ij = g <= P/e."""
    with given(
        _g <= _P / _e, _R <= _S, _dij == _g, _dik <= _R + _g, _djk <= _R + _g, _diam == _S + _P / _e
    ):
        return show(_dij <= _diam) and show(_dik <= _diam) and show(_djk <= _diam)


# ---------------------------------------------------------------------------------------------
# The kink step: beyond S1 the nearest pair is strict (so R_max is smooth and the corrections hold).
# ---------------------------------------------------------------------------------------------
_S1 = unknown("S1", "m", above=0)


@theorem
def beyond_the_section_the_nearest_pair_is_strict():
    """R >= S1 = 8 P/e and r = g <= P/e give r <= R/8, so R - r >= 7R/8 > R/8 >= r.

    The nearest pair is strict at that time.  By continuity of the gaps and of R, this holds on a
    neighbourhood, so the nearest pair is locally constant and R_max is smooth where R_max >= S1.
    This is the step that removes the kink case from K3: a local maximum of R_max beyond S1 is a
    smooth local maximum of the fixed nearest pair (J-kink)."""
    with given(8 * _P / _e == _S1, _R >= _S1, _g <= _P / _e, _r == _g, _e > 0, _P > 0):
        a1 = show(_r <= _R / 8)
        a2 = show(_R - _r >= 7 * _R / 8)
        a3 = show(_R - _r > _r)
    return a1 and a2 and a3


# ---------------------------------------------------------------------------------------------
# The assembly: the equivalence, up to the interfaces H, RETURN, (Mc) and the two named sorries.
# ---------------------------------------------------------------------------------------------
@theorem
def the_compact_margin_iff_diameter():
    """Assemble.  (BD) => (M): H gives (Ma) u >= u_* at every far turn; the strict floor gives (Mc)
    directly and (Mb) J >= j_* through J-peri only (NO drift).  (M) => (BD): RETURN with (Ma) bounds
    R_max, hence the diameter; DR with (Mb) floors the pair gap on each trip, and (Mc) floors the
    compact phases.  Resting on the interfaces H, RETURN, (Mc) and on the two named sorries J-peri
    (direction A) and DR (direction B), none proved here."""
    return (
        a_far_turn_keeps_a_fixed_part_of_B_over_R()
        and a_diameter_bound_gives_the_common_margin()
        and a_common_margin_bounds_every_turn_radius()
        and a_radius_bound_gives_a_diameter_bound()
        and beyond_the_section_the_nearest_pair_is_strict()
        and the_far_set_bounds_the_pair_axis()
        and J_factorisation()
        and the_strict_floor_gives_the_launch_margin()
        and a_launch_margin_floors_the_trip()
        and the_floor_is_the_least_of_three_positive_numbers()
    )
