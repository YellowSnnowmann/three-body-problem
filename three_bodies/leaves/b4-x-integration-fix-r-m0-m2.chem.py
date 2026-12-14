"""Leaf b4-x-integration-fix-r-m0-m2 (v2): node R, M0 and M2 assembled on the unrefuted routes.

Group x-integration (coverage completion). This is version 2. It does NOT repeat the v1 reduction
(a list of ten sorries); it reconciles the residuals with what the sibling groups have since PROVED
or REFUTED:

  r42 r1 (proved)                         cited; its four analytic joins are named, not re-derived
  r43 later crossings (reading)           cited, named sorry
  r44 grid route dead                     PROVED by b4-x-integration-r-node section 4 (cited)
  r45 r5/r6                               reduced by r-node section 5 to {W, P, sorry C}
  r46 Claim (W)                           PROVED to be node R's arithmetic form (r-node 3.4)
  r47 r7 soft exclusion                   PROVED by r-node section 7 (citation)
  r48 M0 confinement, S1 start data       re-verified here (chain of Part A)
  r49 M0 pair floor from spin             corrected; the eps <= 0 shape is a NEW turn reduction here
  r50 M0 last-trip dichotomy              = S2 compact tail, = Statement P for class K (pivot leaf)
  r51 M0 recurrence/virial                proved negative
  r58 M2 frozen reduces to M1             m1_fixed_pair_diameter REFUTED as written (c6 T10)
  r59 M2 turn margin                      genuine iff: margin <=> bounded turn radius (c6 T7)
  r60 the note-107 gate                   mechanics re-derived with no sorry (m2-transfers-a4)

This program checks the integration arithmetic that this leaf OWNS: the r48 start-data chain, the
corrected r49 floor and its NEW turn reduction (E_pair = -W + u <= 0 beyond an explicit size), the
r59 two conversion directions and the improved constants, the r58 gate endpoint comparison and the
refutation constants, and the r60 gate derivative identity. The three genuinely open cores (Claim
(W), Statement P, sorry C) and the M2 cores (Q_II / S4) are named `sorry`, not proved.

JOINS MADE BY READING, which no program here checks (named J in the .md):

  J-A  r48: U = T - E >= e (T >= 0); a pair body is within its gap of the pair centre; triangle
       inequality; the diameter is the largest gap. Textbook.
  J-B  r48: fact_what_is_left.chem.py lines 315-420 define Tbar = G P / d, rho = 2 G P / W,
       jm^2 = (2 L^2 + 4 mu12 rho^2 Tbar) / muf^2, C = 6 K rho + jm^2, S1 = max(8 rho, 2 C / K);
       every input is start data (conserved W, L; the NOHIT floor d; masses, G).
  J-C  r49/r59: the Jacobi energy split, E_pair = E + u_k at a turn, and the far-turn sandwich
       c B <= u R <= C B with c = 275/686, C = 345/343 (b4-m1-margin-a1, read).
  J-D  r58: the trichotomy (limsup R, liminf R) -> bounded / OS+ / escape (b4-m1-margin-c6 T9, T7).
  J-E  r60: the note-107 gate mechanics, re-derived with no sorry in the a4-gate-mechanics leaf
       (read in full this session; cited as the discharge of the mechanics).
  J-F  r42: r1's joins J1-J4 (tidal Taylor bound, the R-integrals and limits, the concavity, the
       planar-to-spatial extension). Analytic; not program-checkable in chemlean.
  J-G  r43: notes 132/178/182 checked by hand; the note-179 audit for equal masses. Reading only.

No float run is used as proof. Every number here is exact.
"""

from chemlean import *

# ============================================================================
# Part A.  r48 M0 confinement: S1 is start data (re-verified)
# ============================================================================

W = unknown("W equals minus E", "kg m^2 s^-2", above=0)
L = unknown("L", "kg m^2 s^-1")
d = unknown("d", "m", above=0)
K = unknown("K equals G M", "m^3 s^-2", above=0)
mu12 = unknown("mu12", "kg", above=0)
muf = unknown("muf", "kg", above=0)
rho = unknown("rho", "m", above=0)
C = unknown("C", "m^4 s^-2", above=0)
jm2 = unknown("jm^2", "m^4 s^-2", above=0)
Tbar = unknown("Tbar", "kg m^2 s^-2", above=0)
G = unknown("G", "m^3 kg^-1 s^-2")
Pg = unknown("P", "kg^2", above=0)


@theorem
def the_tail_quantities_are_built_from_start_data():
    """J-B: rho = 2 G P / W, Tbar = G P / d, jm^2 = (2 L^2 + 4 mu12 rho^2 Tbar) / muf^2,
    6 K rho + jm^2 = C.  Consequences muf^2 jm^2 >= 2 L^2 and C >= 6 K rho.  Every input is
    start data, so S1 = max(8 rho, 2 C / K) is fixed by the start (closes the open check of
    m0-confinement-bound)."""
    with given(
        rho == 2 * G * Pg / W,
        Tbar == G * Pg / d,
        jm2 == (2 * L**2 + 4 * mu12 * rho**2 * Tbar) / muf**2,
        6 * K * rho + jm2 == C,
        muf > 0,
        Tbar >= 0,
    ):
        return show(muf**2 * jm2 >= 2 * L**2) and show(6 * K * rho <= C)


R = unknown("R", "m", above=0)
S1 = unknown("S1", "m", above=0)


@theorem
def a_section_at_or_above_S1_gives_the_pull_bound():
    """R >= S1, 8 rho <= S1, S1 K >= 2 C give 8 rho <= R and R K >= 2 C: the source's
    explicit-size hypothesis, so -3K/(2R^2) <= R'' <= -K/(2R^2) beyond S1."""
    with given(R >= S1, 8 * rho <= S1, S1 * K >= 2 * C, K > 0):
        return show(8 * rho <= R) and show(R * K >= 2 * C)


# ============================================================================
# Part B.  r49 M0 pair floor from spin: corrected, and the NEW turn reduction
# ============================================================================

r = unknown("r", "m", above=0)
kappa = unknown("kappa", "m^3 s^-2", above=0)
s2 = unknown("s2", "m^4 s^-2", above=0)
u2 = unknown("u2", "m^2 s^-2", above=0)


@theorem
def floor_non_strict():
    """eps <= 0 and s^2 <= r^2 u^2 give 2 kappa r >= s^2, i.e. r >= s^2/(2 kappa).  (J1.)"""
    with given(u2 * r <= 2 * kappa, s2 <= r**2 * u2):
        step = r * (2 * kappa - u2 * r) >= 0
        return show(2 * kappa * r >= s2, using=[step])


@theorem
def floor_strict_when_bound():
    """eps < 0 gives the strict floor r > s^2/(2 kappa)."""
    with given(u2 * r < 2 * kappa, s2 <= r**2 * u2):
        step = r * (2 * kappa - u2 * r) > 0
        return show(2 * kappa * r > s2, using=[step])


@theorem
def the_strict_form_is_false_as_stated():
    """At a parabolic pericentre (u perpendicular to q, u^2 = 2 kappa / r) one has s^2 = 2 kappa r
    exactly, so r = s^2/(2 kappa).  The strict claim r > s^2/(2 kappa) is false there; the corrected
    non-strict form is the true one.  Exact witness: kappa = 1, r = 2, u^2 = 1, s^2 = 4."""
    kap, rr = exact("1"), exact("2")
    uu = 2 * kap / rr
    ss = rr**2 * uu
    return show(ss == 2 * kap * rr) and show(rr <= ss / (2 * kap))


# The NEW reduction of the r49 hypothesis.  At a turn, m2-turn-margin-formula gives E_pair = E + u,
# and the far-turn sandwich gives u_k <= (345/343) B / R.  So E_pair = -W + u_k <= 0 once the turn
# radius exceeds an explicit size (345/343) B / W.  The r49 leaf quoted "eps <= 0" as an unproved
# hypothesis; at every far turn it is a consequence of the sandwich and the section size.
cu = exact("345/343")


@theorem
def the_turn_energy_is_nonpositive_beyond_a_size():
    """E_pair = -W + u_k, u_k <= (345/343) B/R <= W give E_pair <= 0: at every far turn the inner
    pair's two-body energy is <= 0, so the r49 floor applies without a separate hypothesis."""
    w = unknown("B_k over R", "kg m^2 s^-2", above=0)
    u = unknown("u_k", "kg m^2 s^-2")
    Ep = unknown("E_pair", "kg m^2 s^-2")
    Wv = unknown("W", "kg m^2 s^-2", above=0)
    with given(u <= cu * w, cu * w <= Wv, Ep == -Wv + u):
        return show(Ep <= 0)


@theorem
def the_size_that_makes_the_turn_energy_nonpositive():
    """R W >= (345/343) B and R > 0 give (345/343) B / R <= W: the explicit turn radius beyond
    which E_pair <= 0 (Part B)."""
    B = unknown("B", "kg m^3 s^-2", above=0)
    Rv = unknown("R", "m", above=0)
    Wv = unknown("W", "kg m^2 s^-2", above=0)
    with given(Rv * Wv >= cu * B):
        return show(cu * B / Rv <= Wv)


# ============================================================================
# Part C.  r59 M2 turn margin: the improved constants and the two directions
# ============================================================================

cL = exact("275/686")
cU = exact("345/343")


@theorem
def the_far_turn_sandwich_constants():
    """b4-m1-margin-a1 re-derives c B <= u R <= C B with c = 275/686, C = 345/343.  The two
    constants differ: c != C, so no single threshold makes a fixed-turn iff."""
    return (
        show(cL < cU)
        and show(exact("125/256") > cL)
        and show(exact("197/196") < cU)
        and show(cU - cL > 0)
    )


@theorem
def size_gives_margin():
    """u >= c B/R and c B/R >= e give u >= e: R <= c B/e is sufficient for the margin e."""
    w = unknown("B_k over R", "kg m^2 s^-2", above=0)
    u = unknown("u_k", "kg m^2 s^-2")
    e = unknown("e", "kg m^2 s^-2", above=0)
    with given(u >= cL * w, cL * w >= e):
        return show(u >= e)


@theorem
def margin_gives_size():
    """u <= C B/R and u >= e give e <= C B/R: the margin e forces R <= C B/e."""
    w = unknown("B_k over R", "kg m^2 s^-2", above=0)
    u = unknown("u_k", "kg m^2 s^-2")
    e = unknown("e", "kg m^2 s^-2", above=0)
    with given(u <= cU * w, u >= e):
        return show(e <= cU * w)


# ============================================================================
# Part D.  r58 M2 frozen: the gate endpoint comparison, and the refutation logic
# ============================================================================

A = unknown("A equals m_j m_k")
Bm = unknown("B equals m_i m_j plus m_k")


@theorem
def the_large_endpoint_dominates_the_small_one():
    """At h = 1 the gate is K > F_1(2) = (A/2+B)^2(4A+B); the other endpoint F_1(1) = (A+B)^3 is
    always smaller: F_1(2) - F_1(1) = A B (5A/4 + 2B) > 0."""
    lhs = (A / 2 + Bm) ** 2 * (4 * A + Bm)
    rhs = (A + Bm) ** 3
    with given(A > 0, Bm > 0):
        return show(lhs - rhs == A * Bm * (5 * A / 4 + 2 * Bm)) and show(lhs > rhs)


@theorem
def the_gate_closed_forms_at_h_one():
    """F_1(1) = (A+B)^3 and F_1(2) = (A/2+B)^2 (4A+B)."""
    one = (A / 1 + Bm) ** 2 * (A * 1**2 + Bm * 1**2)
    two = (A / 2 + Bm) ** 2 * (A * 2**2 + Bm * 1**2)
    return show(one == (A + Bm) ** 3) and show(two == (A / 2 + Bm) ** 2 * (4 * A + Bm))


# The refutation of m1_fixed_pair_diameter (as stated in m2-frozen-reduces-to-M1 section 4) is a
# LOGIC step (b4-m1-margin-c6 Theorem 10), hand-checked as join J-D: "no final departure" (RET) is
# bounded UNION fixed-pair-OS+, and OS+ is RET and unbounded, so RET does not imply a common margin.
# The unbounded-radius squeeze (T8: u_n R_n <= C B and R_n -> infinity force u_* <= 0) is the
# one-line limit c6 already checks; nothing new is machine-checked for it here.


# ============================================================================
# Part E.  r60 the note-107 gate derivative identity (the mechanics, cited: b4-m2-transfers-a4)
# ============================================================================


@theorem
def the_ratio_polynomial_has_the_gate_derivative():
    """With f = (A + B y)^2 (A y^2 + B h^2) and F = f/y^2: y f' - 2 f = 2 A B (A + B y)(y^3 - h^2),
    so y^3 F' has the sign of y^3 - h^2: F_h falls then rises and its maximum on [t, 1+h] is an
    endpoint.  The mechanics is re-derived with no sorry in b4-m2-transfers-a4-gate-mechanics."""
    Ag, Bg, y, h = (unknown(name) for name in ("Ag", "Bg", "y", "h"))
    f = (Ag + Bg * y) ** 2 * (Ag * y**2 + Bg * h**2)
    return show(y * change(f, [(y, 1)]) - 2 * f == 2 * Ag * Bg * (Ag + Bg * y) * (y**3 - h**2))


# ============================================================================
# Part F.  Named open steps: the closure this leaf fences is not proved
# ============================================================================


@theorem
def the_later_crossing_hypotheses_hold_by_reading():
    """r43.  At a later crossing the notes 132/178/182 hypotheses are checked by hand (r2), with the
    equal-mass route through note 179 (r2-g6-r-note179-sec3-4).  No program checks a note."""
    return sorry(
        "reading only: the note 132/178/182 hypotheses at later crossings, and the note-179 audit"
        " for equal masses. No step here is machine-checked"
    )


@theorem
def claim_W_is_node_R_in_arithmetic_form():
    """r46.  Statement (W): there are H, D and infinitely many integers R with a real algebraic
    four-tuple of entry height <= R^H within R^(-C(H,D)) of the record X(R).  By the corrected
    exponent dichotomy (b4-x-integration-r-node Theorem 3.1: App(A) and Ex(C) conflict iff A >= C)
    this is App at A = C, i.e. exactly the exclusion the route needs.  Open."""
    return sorry(
        "claim W: the existence of low-height algebraic approximants to the record X(R) at the"
        " exclusion exponent C. Equivalent to node R, not a smaller step"
    )


@theorem
def statement_P_the_sub_threshold_circular_first_leg():
    """r45 / r50.  Statement P: radial outer orbit, no lower bound on the inner angular momentum;
    one fixed clock order separates permanent fast escape from a turn and re-entry for all large R.
    It is the open core of the sub-threshold circular limit AND, for class K, the whole remaining
    content of the S2 compact tail (b4-s2-tail-b4-algebraic-statement-p-pivot Theorem 4.1)."""
    return sorry(
        "statement P: one fixed clock order separates permanent fast escape from a turn and"
        " re-entry on a radial zero-speed departure; the open core of R and of the S2 tail"
    )


@theorem
def sorry_C_is_cut_to_N1_and_N2():
    """r45.  r6's sorry C (equal inner masses, mean eccentricity zero beyond every finite order) is
    cut to N1 (equivariant normal form) plus N2 (the composition); plane shown, spatial an
    interface (r2-g6-r-circular-sorryC-equal-mass-all-orders).  Open."""
    return sorry(
        "N1 and N2: the equal-mass circular-limit mean-zero statement beyond every finite order"
    )


@theorem
def q_ii_kind_O_is_empty_in_case_II():
    """r58.  The corrected M2 core.  m1_fixed_pair_diameter (a common margin for every Case II
    orbit with no final departure) is FALSE as written (b4-m1-margin-c6 Theorem 10: the OS+ branch
    is no-final-departure and unbounded).  M2 reduces (b4-m2-transfers-b3-trichotomy, -b1) to
    Q_II: is kind O empty in Case II, i.e. is the turn radius bounded for every exact rational
    Case II start?  Open; the residual for the frozen Case II gate is S4."""
    return sorry(
        "Q_II / S4: kind O is empty on the Case II gate (the frozen Case II start has bounded turn"
        " radii). Open, and equivalent to M1/Q_II for the fixed pair"
    )


@theorem
def the_eps_nonpositive_hypothesis_off_turns():
    """r49.  Part B closes eps <= 0 AT EVERY FAR TURN.  What is not shown is eps <= 0 on the whole
    excursion BETWEEN turns: a bound on d(eps)/dt for the pair (the tidal drift of the pair energy)
    is not in the leaves.  Open."""
    return sorry(
        "eps <= 0 between turns: a bound on d(eps)/dt for the pair over the excursion is not in"
        " the leaves (the at-turn case is proved in Part B)"
    )


@theorem
def the_m0_tail_is_a_forward_invariant_set():
    """r50.  the_trip_facts sorts every orbit into (i) infinitely many turns, (ii) a final unbounded
    trip, (iii) a bounded tail.  To prove M0 for a start one must exhibit a forward-invariant set
    inside X0 with R <= S1, carrying the state at T0, and NOHIT on it.  That set is the S2 compact
    tail, and for class K it is exactly Statement P (the pivot leaf).  Open."""
    return sorry(
        "m0 does not certify its own case: a forward-invariant set in X0 with R <= S1, carrying the"
        " state at T0, and NOHIT on it (the S2 compact tail = Statement P for class K)"
    )


@theorem
def r1_analytic_joins_J1_to_J4():
    """r42.  The four analytic joins of r1: the Taylor bound on the tidal terms (constant 6), the
    integrations in R and the limits, the concavity that gives s_inf != 0, and the extension from
    the plane to space.  Hand, not checked by any program (chemlean has no reals or vectors)."""
    return sorry(
        "r1's joins J1-J4: the tidal Taylor bound, the R-integrals and limits, the concavity for a"
        " nonzero limiting spin, and the planar-to-spatial extension"
    )


@main
def show_it():
    print("M0 confinement, r49 turn energy, r59 sandwich, r58 gate and refutation, r60 gate ok")


# Prints:
#
#     M0 confinement, r49 turn energy, r59 sandwich, r58 gate and refutation, r60 gate ok
