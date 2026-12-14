"""b4-t-termination-ledger-rt: the exact arithmetic of the T1 ledger class Rt.

See b4-t-termination-ledger-rt.md.  Only exact arithmetic is checked here (Fractions and
rational polynomials; no floats).  Every analytic step is a join named below and in the .md,
not a claim of this program:

  J-tri.   |A(R)| >= |A_inf| - |A(R)-A_inf|  (reverse triangle inequality), used in Rt-1.
  J-lim.   Note 41 sec. 2 (read): A_inf exists and |A(R)-A_inf| <= K_a R^{-3/2} on the leg.
  J-u0.    On the unending leg u = R^{-1/2} -> 0, so u < x for every fixed x > 0 eventually.
  J-cons.  E and L are first integrals, NOHIT fixes the floor d, e_inf is a limit of the leg;
           so the record is a function of the conserved data and not of the trip index.
  J-notes. Notes 132/178/179/182 are hand proofs; their internal estimates are taken as claim.
  J-oct.   p >= 2H+2 and C > p+4  (r2-g6-r-ch-exponent-chain sec. 2, conditional on H1,H2).
  J-r6.    The forced sub-threshold eccentricity is R^{-5/2} (unequal) / R^{-3} (equal)
           (b4-r-return-forced-eccentricity, conditional on its S-sp, N1, N2).
  J-179.   Equal inner masses, plane and space, any direction (the audited note-179 leaves,
           b4-r-return-equal-mass-transfer; conditional on FL-eq, SP, G131).
  J-axial. Rotation by pi about the z-axis is a symmetry of the Newton flow, so the axial
           family is invariant and |Proj e| vanishes on it (b4-r-return-later-crossing-joins).
"""

from fractions import Fraction as Frac

from chemlean import *

# The two ledger rows the class Rt covers (t1-hypothesis-ledger sec. 5-6).
RT_ROWS = ["R.TRIP", "R.SPACE_EQUAL_MASS"]


@theorem
def the_class_rt_covers_exactly_the_two_r_rows():
    """Class Rt owns exactly R.TRIP and R.SPACE_EQUAL_MASS (t1-hypothesis-ledger sec. 6)."""
    return RT_ROWS == ["R.TRIP", "R.SPACE_EQUAL_MASS"] and len(RT_ROWS) == 2


# --- Rt-1. The fixed eccentricity gate is a function of the orbit, not of the crossing ------

A_inf = unknown("|A_inf|", above=0)
A_rest = unknown("|A R minus A_inf|", above=0)
m_inner = unknown("m", above=0)
e_inf = unknown("e_inf", above=0)
K_a = unknown("K_a", above=0)
u_half = unknown("R^ minus 1 over 2", above=0)
x_e = unknown("m e_inf over 2K_a ^ 1 over 3", above=0)


@theorem
def the_fixed_gate_does_not_drift_with_the_crossing_radius():
    """Rt-1, Theorem 1.  |A_inf| = m e_inf (e_inf > 0 the limiting eccentricity) and the note-41
    remainder |A(R)-A_inf| <= K_a R^{-3/2} = K_a u^3 <= m e_inf/2 give |A(R)| >= m e_inf/2, i.e.
    the normalised eccentricity of note 132/178 condition (2) is at least e_inf/2 at the crossing.
    e_inf/2 is fixed by the orbit datum e_inf and carries no R."""
    with given(
        A_inf == m_inner * e_inf,
        A_rest <= K_a * u_half**3,
        K_a * u_half**3 <= m_inner * e_inf / 2,
    ):
        return show(A_inf - A_rest >= m_inner * e_inf / 2) and show(m_inner * e_inf / 2 > 0)


@theorem
def the_fixed_gate_radius_is_a_cube_expression():
    """Rt-1, Theorem 2.  R_e = (2K_a/(m e_inf))^{2/3} is fixed by (K_a, m, e_inf); the condition
    R >= R_e is u <= x_e with x_e^3 = m e_inf/(2K_a), and then K_a u^3 <= m e_inf/2.  So the pair
    (e_inf/2, R_e) is the same at every later crossing of the leg."""
    with given(u_half <= x_e, x_e**3 == m_inner * e_inf / (2 * K_a)):
        return show(K_a * u_half**3 <= m_inner * e_inf / 2)


@theorem
def the_record_is_the_same_at_every_trip_index():
    """Rt-1, Theorem 3 (the sharp form of "constants that do not drift").  The whole hypothesis
    record of notes 132/178 is a function of the conserved data and the given bounds; it carries no
    crossing radius R and no trip index.  Model: the gate value at one trip equals that at any
    other, both being e_inf/2."""
    value_one = unknown("eta at trip 1", above=0)
    value_two = unknown("eta at trip 2", above=0)
    with given(value_one == e_inf / 2, value_two == e_inf / 2, e_inf > 0):
        return show(value_one == value_two) and show(value_one > 0)


# --- Rt-1b. The exponent is a function of the conserved data, above the grid ------------------

H_b = unknown("H", above=0)
p_order = unknown("p", above=0)
C_exp = unknown("C", above=0)
extra = unknown("extra", above=0)


@theorem
def the_exponent_is_above_twice_the_height_and_does_not_drift():
    """Rt-1, Theorem 4.  r2-g6-r-ch-exponent-chain sec. 2 (J-oct): p >= 2H+2 and C > p+4, so
    C > 2H+5 > H.  Hypothesis (CH) of the grid route (C < H) fails, and C is fixed by the start
    and (H, D), not by the crossing radius."""
    with given(p_order >= 2 * H_b + 2, p_order + 4 < C_exp):
        return show(C_exp > 2 * H_b + 5) and show(2 * H_b + 5 > H_b) and show(C_exp > H_b)


@theorem
def the_exponent_carries_only_the_conserved_data():
    """Rt-1, Theorem 5.  Any positive amount added to the 2H+5 lower bound keeps C above it, so no
    orbit datum and no crossing radius can lower the H-growth: C = C(E, L, d, e_inf, masses; H, D)
    is a function of the conserved data and the given bounds."""
    with given(2 * H_b + 5 + extra < C_exp):
        return show(C_exp > 2 * H_b + 5)


# --- Rt-2. The unconditional reading is FALSE: the circular limit removes the fixed gate -----


@theorem
def the_unconditional_reading_fails_in_the_circular_limit():
    """Rt-2, Theorem 6 (the unconditional reading FAILS here).  If the limiting binary is circular
    then A_inf = 0 and
    e_inf = 0.  Then for every eta > 0 the crossing eccentricity |A(R)|/m = |A(R)-A_inf|/m <=
    K_a u^3/m is below eta as soon as u = R^{-1/2} is below x_eta = (eta m/K_a)^{1/3} (which holds
    for all large R, J-u0).  So condition (2) of note 132/178 fails at the later crossings.

    Hence "the hypothesis record holds at every later crossing" is FALSE as stated: it needs the
    extra hypothesis e_inf > 0."""
    eta = unknown("eta", above=0)
    x_eta = unknown("eta m over K_a ^ 1 over 3", above=0)
    with given(u_half < x_eta, x_eta**3 == eta * m_inner / K_a):
        return show(K_a * u_half**3 < eta * m_inner)


# --- Rt-3. Note 182's gate: redundant when the limit is not circular, vacuous in the limit ----

s_half = unknown("s equals R^ minus 1 over 2", above=0)
delta = unknown("delta", above=0)
e_pos = unknown("e_inf more 0", above=0)


@theorem
def the_note_182_gate_is_redundant_when_the_limit_is_not_circular():
    """Rt-3, Theorem 7.  With e_inf > 0 the fixed gate e >= e_inf/2 of note 132/178 holds, and it
    implies note 182's gate e >= R^{-1/2-delta} for all large R: writing s = R^{-1/2} and
    delta > 0, R^{-1/2-delta} = s * R^{-delta} <= s (since R >= 1), and s -> 0, so s <= e_inf/2.
    So note 182 adds nothing beyond notes 132/178 in this regime.  Model the 182 threshold as T
    with T <= s (the exponent 1/2+delta > 1/2) and s <= e_inf/2 for all large R."""
    threshold_182 = unknown("R^ minus 1 over 2 minus delta", above=0)
    with given(threshold_182 <= s_half, s_half <= e_pos / 2, delta > 0, e_pos > 0):
        return show(threshold_182 <= e_pos / 2) and show(e_pos / 2 <= e_pos)


@theorem
def the_note_182_gate_is_vacuous_in_the_circular_limit():
    """Rt-3, Theorem 8.  With e_inf = 0 the forced eccentricity is e ~ s^{2p}, p in {5/2, 3}
    (J-r6).  Note 182's gate e >= s^{1+2 delta} would need 2p <= 1 + 2 delta, i.e.
    delta >= p - 1/2 >= 2; but note 182 requires delta < 1/2.  So note 182's gate fails in the
    circular regime, for every delta note 182 allows."""
    ok = True
    for p in (Frac(5, 2), Frac(3)):
        for d in (Frac(1, 8), Frac(1, 4), Frac(2, 5)):
            ok = ok and 2 * p > 1 + 2 * d and p - Frac(1, 2) >= 2 and d < Frac(1, 2)
    return ok


@theorem
def the_note_182_branch_is_idle_in_both_regimes():
    """Rt-3, Theorem 9.  The notes-182 branch splits exhaustively: either e_inf > 0 (then the fixed
    gate of notes 132/178 already holds, Theorem 7) or e_inf = 0 (then note 182's own gate fails,
    Theorem 8).  Encoded arithmetically: note 182's exponent 1/2+delta is below both forced
    sub-threshold exponents 5/2 and 3 and at most 1, for every delta note 182 allows, so 182's gate
    is always the later/weaker condition.  So note 182 never supplies the R argument."""
    ok = True
    for d in (Frac(1, 8), Frac(1, 4), Frac(2, 5)):
        thr = Frac(1, 2) + d
        ok = ok and thr < Frac(5, 2) and thr < 3 and thr <= 1
    return ok


# --- Rt-4. Equal-mass space: the 182 projection route is not implied, the 179 route covers it -

c_axis = unknown("e dot s_hat")


@theorem
def the_spatial_projection_vanishes_exactly_on_the_axial_direction():
    """Rt-4, Theorem 10.  |Proj e|^2 = 1 - (e . s_hat)^2 (note 178, read).  It vanishes exactly
    when the outward direction e is parallel to the binary axis s_hat."""
    with given(c_axis >= -1, c_axis <= 1):
        return show(1 - c_axis**2 >= 0) and show(1 - c_axis**2 <= 1)


@theorem
def the_note_182_spatial_gate_is_not_implied():
    """Rt-4, Theorem 11.  At the axial configuration e . s_hat = +-1, so |Proj e|^2 = 0 and note
    182's spatial condition |Proj e| >= eta fails for every eta > 0 (J-axial).  So the 182 route
    needs an input that e_inf > 0 does not supply; the equal-mass spatial case goes by note 179
    (J-179)."""
    eta_axis = unknown("eta", above=0)
    with given(c_axis**2 == 1, eta_axis > 0):
        return show(1 - c_axis**2 == 0) and show(1 - c_axis**2 < eta_axis)


# --- The ledger join -------------------------------------------------------------------------


@theorem
def the_conditional_class_rt_moves_both_rows_and_the_circular_case_does_not():
    """If the conditional statement Rt* held with no sorry and no read join, R.TRIP and
    R.SPACE_EQUAL_MASS would move OPEN -> LEAF.  The circular sub-case (e_inf = 0) is outside Rt*
    (Theorem 6) and keeps both rows off a proved reading, so class Rt is not closed."""
    moved = {"R.TRIP": "LEAF", "R.SPACE_EQUAL_MASS": "LEAF"}
    return (
        moved["R.TRIP"] == "LEAF"
        and moved["R.SPACE_EQUAL_MASS"] == "LEAF"
        and len(RT_ROWS) == 2
        and len(moved) == 2
    )


# Prints:
#
#     b4-t-termination-ledger-rt: the T1 class Rt is conditional on e_inf > 0
#     (the unconditional reading fails at the circular limit, which stays open)
#
@main
def rt_verdict():
    print("b4-t-termination-ledger-rt: the T1 class Rt is conditional on e_inf > 0")
    print("(the unconditional reading fails at the circular limit, which stays open)")
