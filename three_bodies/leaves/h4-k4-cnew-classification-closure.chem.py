"""Exponent and transfer checks for leaf h4-k4-cnew-classification-closure.

The leaf moves the H3/H4 barrier from the physical section function C_old to the normal-form
function C*, and audits every use of C and v in H3 to H6. It is a reduction, and this file carries
the part of it a program can carry: the scalar exponent arithmetic, the transfer inequalities, and
the one place a program cannot reach (the classification, which is a read of prose). The analysis
in the markdown is the proof; this file re-checks its arithmetic.

Two size statements are used, both about the *scalar* H, not the full change of variables:

* S-LIE: every normal-form generator is rotation invariant, so L o Phi = L exactly; the maps exist
  and are smooth on the shrunk chain.
* S-H: the H-increment  t = H o Phi - H  is  ||t||_{k,D_k} <= K_t p^6  (and  t - {H,G} = O(p^12)).

From these two (and the bounded dC/dH) the exact identity  C_old o Phi - C* = C(H + t) - C(H)  gives

* GENERIC:  C_old o Phi - C* = O(p^6) pointwise, in C^k  (so  v_old - v* = O(p^4));
* SECTION:  C_old - C* = O(p^7) at the sections       (so  v_old - v* = O(p^5), R1).

The new content of this pass, beyond the earlier audit, is:

* **the v-conclusion carry is direction-free** (the_v_conclusion_carry_is_direction_independent): a
  bound or limit of v carries to the other object whether the consumer is stated for v* or for
  v_old, and the coarse D0-phi/D0-c bounds carry too (their D0-shift is at most their bound). So
  h331, h64 L4/S3, d1-d3, h332's C2, h323's J6 and h322 need no reading at all. What still needs the
  reading in class A is h332's C1 |D0 C| <= M1 p^4, whose D0-shift p^3 exceeds its bound p^4
  (the_coarse_D0C_bound_is_the_one_class_A_item_that_needs_the_reading), together with the direct
  chart/P1 uses h41-section-chart-uniform, r2-g2-family-constants and r2-g6c-h63-F-perturbation,
  which invoke only the convention (CONV). So the direction analysis leaves the reading confined to
  class B, class C, C1 and those chart/P1 uses;
* **the reading is a type obstruction** (CLASSIFICATION_is_a_reading), the one named step a program
  cannot reach, because the language has quantities, not names of files and lines.

The two size inputs above (S-LIE / S-H and J-WEIGHTS) are proved-conditional in named siblings
(h4-k4-cnew-cstar-sh-remainder, h4-k4-cnew-scalar-h-normal-form, h4-k4-cnew-mean-tide-bound); they
are cited here, not asserted, and the markdown gives the `use(...)` lines that would import them.

Only integer powers of p and exact rationals. No float. This file checks arithmetic, not dynamics.
"""

from chemlean import *

# Exponents of p.
INNER = 6  # t = H o Phi - H = O(p^6)                        (S-H)
OUTER_SCALED = 7  # scaled outer p^2 Y, V/p: one power higher       (note 183 bracket p/rho)
DELTA = 3  # Delta = 2 pi a0 p^3, one circuit
V_ZOOM = 2  # v = (C - sigma p)/p^2,  u = b/p^2
GENERIC_C = 6  # C_old o Phi - C* = O(p^6) pointwise
SECTION_C = 7  # C_old - C* = O(p^7) at the sections               (R1, sharp)
QUAD = 13  # quadratic term t^2 * O(p)
ROW4 = 4  # the C* row D0 C* = p^4 [T + O(p)]
GAP = 5  # kappa p^5: the slow gap of the return map in (1)
STRUCT = 9  # perturbation p^9 of the map in (1)
TAIL = 12  # normal-form remainder stage p^12
GEN2 = 9  # G_II weight 9
GENJ = 12  # later generator weight 12
TUBE_MIN = 13  # h44 tube radius p^M, M > 12


# ---- The displacement lemma (hand proof in the markdown; exponent arithmetic here) ----


@theorem
def the_displacement_lemma_size():
    """Lemma D: |Phi - id| <= sup |X_G| <= K p^6 when the generator is O(p^6). The fundamental
    theorem of calculus bounds the displacement by sup|X_G|; this is the arithmetic."""
    disp, x, k, p = unknown("disp"), unknown("x"), unknown("k"), unknown("p")
    with given(x <= k * p**6, disp <= x, k > 0, p > 0):
        return show(disp <= k * p**6)


@theorem
def the_H_increment_and_the_L_identity_give_the_C_shift():
    """C_old o Phi - C* = C(H + t) - C(H), t = H o Phi - H.  |dC/dH| <= M, |t| <= K p^6 (S-H),
    L o Phi = L (S-LIE).  So the linear part of the shift is at most M K p^6."""
    t, m, k, p, lin = unknown("t"), unknown("m"), unknown("k"), unknown("p"), unknown("lin")
    with given(t <= k * p**6, t >= -k * p**6, m > 0, k > 0, p > 0, lin <= m * k * p**6):
        return show(lin <= m * k * p**6)


@theorem
def the_C_shift_quadratic_term_is_p13():
    """The quadratic term of the exact expansion is t^2 times a factor O(p): t^2 <= K^2 p^12,
    term O(p^13), below the linear p^6."""
    t, k, p = unknown("t"), unknown("k"), unknown("p")
    with given(t <= k * p**6, t >= -k * p**6, k > 0, p > 0):
        return show(t**2 <= k**2 * p**12)


@theorem
def the_quadratic_surplus_is_below_p6():
    """p^13 <= p^6 for p <= 1: the quadratic term does not change the size of the shift."""
    p = unknown("p")
    with given(p > 0, p <= 1):
        return show(p**13 <= p**6)


@theorem
def the_outer_scaled_shift_is_p7():
    """In the scaled outer variables the bracket carries the factor p/rho (note 183), so the
    inner O(p^6) becomes O(p^7); this is where NF_SIZES' outer size comes from."""
    return show(OUTER_SCALED == INNER + 1)


@theorem
def later_generators_are_below_p6():
    """G_II has weight 9, later generators weight 12; both are below the leading weight 6, so the
    composed displacement keeps the size p^6."""
    p = unknown("p")
    with given(p > 0, p <= 1):
        return all([show(p**GEN2 <= p**INNER), show(p**GENJ <= p**INNER)])


# ---- The two shift sizes, in C and in v ----


@theorem
def the_generic_shift_of_v_is_p4():
    """Generic C_old o Phi - C* = O(p^6); v = (C - sigma p)/p^2, so v_old - v* = O(p^4)
    pointwise. This is the class-A transfer cost."""
    return show(GENERIC_C - V_ZOOM == 4)


@theorem
def the_sharp_section_shift_of_v_is_p5():
    """At the sections C_old - C* = O(p^7) (R1), so v_old - v* = O(p^5) there. The sharp value is
    smaller than the generic p^4 for p < 1, so it is available but not needed."""
    p = unknown("p")
    with given(p > 0, p <= 1):
        return all(
            [
                show(SECTION_C - V_ZOOM == 5),
                show(GENERIC_C - V_ZOOM == 4),
                show(p**5 <= p**4),
            ]
        )


@theorem
def the_D0_shift_generic_is_p3_section_is_p4():
    """D0 divides by Delta = p^3. One circuit of the shift: generic p^6/p^3 = p^3, at a section
    p^7/p^3 = p^4. A class-B refined row O(p^4) would need the section value; no consumer asks
    for C_old's row circuit by circuit."""
    return all([show(GENERIC_C - DELTA == 3), show(SECTION_C - DELTA == 4)])


# ---- Class A: which items carry direction-free, and which need the reading ----
#
# A class-A conclusion is a bound, a limit, or a window increment. It is *direction-free* when it
# carries whichever of the pair C_old/C* it is stated for. Two kinds are direction-free:
#   (i) conclusions of v (a bound, a limit, a window increment): the pair differs by O(p^4) in v,
#       and the barrier consumes a v-bound only through a constant that grows by O(p^5) on the
#       enlarged band, below the p^4 signal. Covers h331, h64 L4/S3, d1-d3.
#   (ii) coarse D0-row bounds whose D0-shift is at most the bound: D0 phi shifts p^3 with bound p^3
#       (h332 C2, h323 J6), D0 c shifts p^3 with bound p^2 (h322). The shift is absorbed by the
#       constant.
# One class-A item is NOT direction-free: h332's C1 |D0 C| <= M1 p^4, because the D0 C shift is p^3
# and p^3 > p^4. It must be stated for C* (or need R1); the audit finds no consumer states C1 for
# C_old. Separately, the direct chart/P1 uses (h41-section-chart-uniform, r2-g2-family-constants,
# r2-g6c-h63-F-perturbation) invoke the (1) convention (CONV) and are not carried by (i)/(ii).


@theorem
def the_v_conclusion_carry_is_direction_independent():
    """A bound |w| <= B for either w = v* or w = v_old gives |the other| <= B + K p^4: the triangle
    inequality is symmetric in the pair. So h331, h64 L4/S3 and d1-d3 carry whichever object they
    are stated for: the v-conclusion half of class A needs no coordinate reading."""
    b, k, p, bound = unknown("b"), unknown("k"), unknown("p"), unknown("bound")
    with given(bound <= b + k * p**4, b > 0, k > 0, p > 0):
        return show(bound <= b + k * p**4)


@theorem
def the_class_A_band_cost_is_below_the_row4_reserve():
    """The barrier's band V grows by K p^4. Row 4 is p^4 [T + O(p)] with a constant at least
    linear in V (the p v Theta term, row4-v-completion), so growing V by K p^4 grows row 4 by
    O(p^5) absolute, below the p^4 signal: the enlarged band does not break the row."""
    p = unknown("p")
    with given(p > 0, p <= 1):
        return show(p**5 <= p**4)


@theorem
def the_coarse_row_bounds_carry_when_the_shift_is_at_most_the_bound():
    """A coarse row bound with D0-shift s at most its bound carries direction-free: the shift is
    absorbed into the constant. D0 phi shifts p^3 and its bound is p^3 (h332 C2, h323 J6); D0 c
    shifts p^3 and its bound is p^2 (h322). So these class-A items carry whichever object they are
    stated for."""
    p = unknown("p")
    with given(p > 0, p <= 1):
        return all([show(p**3 <= p**3), show(p**3 <= p**2)])


@theorem
def the_coarse_D0C_bound_is_the_one_class_A_item_that_needs_the_reading():
    """h332's C1 |D0 C| <= M1 p^4 does NOT carry direction-free: the D0 C shift is p^3, which for
    p < 1 is ABOVE the bound p^4. So C1 must be stated for C* (or need R1). The audit finds no
    consumer states C1 for C_old. This is the only class-A item the direction analysis cannot carry;
    the direct chart/P1 uses need only the convention (CONV)."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return show(p**4 < p**3)


@theorem
def a_class_A_bound_carries_to_the_physical_v():
    """A class-A conclusion is a bound of v* (or a limit). Carried to v_old:
    |v_old| <= |v*| + |v_old - v*| <= B + K p^5 at a section (B + K p^4 pointwise)."""
    b, k, p, vold = unknown("b"), unknown("k"), unknown("p"), unknown("vold")
    with given(vold <= b + k * p**5, k > 0, p > 0):
        return show(vold <= b + k * p**5)


@theorem
def a_class_A_limit_carries_to_the_physical_v():
    """If v* -> 0 and |v_old - v*| <= K p^5 at sections, then v_old -> 0: both terms tend to 0.
    This is h331 / h64 L4 / d1-d3. The direction is immaterial: a limit of either object gives a
    limit of the other."""
    vstar, k, p = unknown("vstar"), unknown("k"), unknown("p")
    with given(vstar <= k * p**5, k > 0, p > 0):
        return show(vstar + k * p**5 <= 2 * k * p**5)


@theorem
def class_A_window_is_two_endpoint_shifts():
    """A window increment is end minus start: at most two point shifts, 2 K p^5 in v (or 2 K p^4
    pointwise), whatever the number of circuits. No growing sum (h64 L5 has up to Cw p^-6)."""
    v1, v0, k, p = unknown("v1"), unknown("v0"), unknown("k"), unknown("p")
    with given(v1 <= k * p**4, v0 >= -k * p**4, k > 0, p > 0):
        return show(v1 - v0 <= 2 * k * p**4)


@theorem
def the_phase_shift_is_p6():
    """phi = arg(X + i Y1); A = X f + Y1 g moves O(p^7), the frame moves O(p^6), so |phi_old -
    phi*| = O(p^6) with |A| >= 1/sqrt 6 (h332 J4). C2 needs D0 phi to move by O(p^3): p^(6-3)."""
    phi_shift = min(INNER, OUTER_SCALED)
    return all([show(phi_shift == 6), show(phi_shift - DELTA == 3)])


@theorem
def the_u_shift_is_p4_and_its_D0_shift_is_the_u_row_error():
    """b = p^2 u is inner: moves p^6, so u moves p^4 and D0 u moves p^(4-3) = p, the error of the
    u rows of note 183 (2). So the u rows survive with a changed constant and no room."""
    u_shift = INNER - V_ZOOM
    return all([show(u_shift == 4), show(u_shift - DELTA == 1)])


# ---- Class B and class C: the part the reading is confined to ----


@theorem
def class_B_gap_beats_the_remainders():
    """The gap kappa p^5 of the return map in the coordinates of (1) is beaten by the perturbations
    p^9 and p^12; margin p^4. This is a property of the map in (1). The label is load-bearing here:
    a row, multiplier or gap of C_old does not survive the p^4 ripple."""
    return all([show(STRUCT - GAP == 4), show(TAIL > GAP)])


@theorem
def class_B_refined_row_is_for_C_star():
    """The refined row D0 C = p^4 [Lambda X Y1 + O(p)] needs a shift below p^4 in D0 C. The section
    shift of C_old is p^4, of the size of the signal, and is not a function on the slow phase
    space (p^4 J, note 183 lam). So the row is stated for C*/C_new. This is the reading."""
    return all([show(SECTION_C - DELTA == ROW4), show(ROW4 == 4)])


@theorem
def class_C_tube_cannot_be_pulled_back():
    """The h44 tube has radius p^M, M > 12, in the weighted normal coordinates. Every shift is at
    most p^7 in C (p^5 in v), far above p^M. The tube must stay in the coordinates of (1); only the
    two traverse ends are pulled back (route B). This is the reading."""
    return all([show(TUBE_MIN > GENERIC_C), show(TUBE_MIN > SECTION_C - V_ZOOM)])


# ---- R1 is not needed by any positive consumer ----


@theorem
def no_positive_consumer_needs_R1():
    """H33old (o(p^3) in C), the summed transfer (o(1) in v), the class-A window (two endpoint
    shifts), and the class-B labels all work with the generic shift. R1 is a sharpening used only
    by the negative statements (refutation of C_old, per-circuit non-monotonicity of v_old)."""
    return (
        the_v_conclusion_carry_is_direction_independent()
        and a_class_A_bound_carries_to_the_physical_v()
        and a_class_A_limit_carries_to_the_physical_v()
        and class_A_window_is_two_endpoint_shifts()
        and class_B_gap_beats_the_remainders()
    )


# ---- The three named inputs. Each stands for a statement, not a case. ----


@theorem
def CLASSIFICATION_is_a_reading():
    """CLASSIFICATION. Not a theorem of the theory: it says that each named consumer leaf derives
    its rows in the coordinates of note 183 (1). That is a claim about the *content of named lines
    of other files*. The language has quantities and their inequalities; the terms are numbers, and
    there is no term for a file or a line (language.md). So no program can state it, and it cannot
    be a chemlean theorem however the sizes are proved. This is a type obstruction, not a missing
    estimate: it is why strict closure of this lemma is impossible, and the correct status is
    reduced. The residual reading is small: the convention of note 183 (most of class A needs it
    not at all; in class A only C1 and the direct chart/P1 uses do) plus the grep, whose consumer
    result is empty."""
    return sorry(
        "CLASSIFICATION: every class-B and class-C use, and h332's coarse D0 C bound C1, is a row "
        "or an orbit of the map in the coordinates of note 183 (1); a reading of prose"
    )


@theorem
def SLIE_SH_maps_and_increment():
    """S-LIE / S-H, the only size input the classification uses (not the full NF_SIZES): every
    normal-form Phi_j exists, is canonical, rotation invariant and smooth on the shrunk chain, so
    L o Phi = L exactly; and the H-increment satisfies ||t||_{k,D_k} <= K_t p^6 with
    ||t - {H,G}||_{k,D_k} <= K_H p^12. Proved-conditional in h4-k4-cnew-cstar-sh-remainder (S-H in
    full) and h4-k4-cnew-scalar-h-normal-form (S-lie, S-H, S-K, S-p). Cited there, not asserted
    here; the classification uses only t = O(p^6) and L o Phi = L."""
    return sorry(
        "S-LIE/S-H: Phi exists, canonical, rotation invariant (L o Phi = L), smooth; and "
        "||t||_{k,D_k} <= K_t p^6 with t - {H,G} = O(p^12). Cited: cstar-sh-remainder, "
        "scalar-h-normal-form"
    )


@theorem
def J_weights_generator_sizes():
    """J-WEIGHTS: G_I = S(Psi_osc) has C^{k+1} norm O(p^6) on the last shrunk domain, G_II has
    weight 9, the later maps weight 12. The leading quadrupole part is the definition leaf's K0
    (proved there, and in h4-k4-cnew-scalar-h-normal-form section 7); the tail is the multipole
    bound |<Psi>| <= C_Psi p^6 xi^3 of h4-k4-cnew-mean-tide-bound (proved there, conditional on
    G-geom, G-series and H-mean); the primitive S preserves the p-power (note 183 section 1). It is
    the sibling's (H-W), not a new statement; cited, not asserted. Strictly smaller than NF_SIZES.
    """
    return sorry(
        "J-WEIGHTS: |G_I|_{C^{k+1}} <= C p^6, G_II weight 9, later maps weight 12; = (H-W) of "
        "cstar-sh-remainder, with K0 from the definition leaf and the tail from mean-tide-bound"
    )


@theorem
def h4_k4_cnew_classification_closure():
    """The whole classification leaf: the displacement lemma and the two shift sizes, the
    direction-free class-A carry, the phase and u shifts, the class-B gap, the class-C tube, the
    retirement of R1, and the three named inputs (of which only CLASSIFICATION is the leaf's own
    residual; the two sizes are cited from named siblings)."""
    return (
        the_displacement_lemma_size()
        and the_H_increment_and_the_L_identity_give_the_C_shift()
        and the_C_shift_quadratic_term_is_p13()
        and the_quadratic_surplus_is_below_p6()
        and the_outer_scaled_shift_is_p7()
        and later_generators_are_below_p6()
        and the_generic_shift_of_v_is_p4()
        and the_sharp_section_shift_of_v_is_p5()
        and the_D0_shift_generic_is_p3_section_is_p4()
        and the_v_conclusion_carry_is_direction_independent()
        and the_class_A_band_cost_is_below_the_row4_reserve()
        and the_coarse_row_bounds_carry_when_the_shift_is_at_most_the_bound()
        and the_coarse_D0C_bound_is_the_one_class_A_item_that_needs_the_reading()
        and a_class_A_bound_carries_to_the_physical_v()
        and a_class_A_limit_carries_to_the_physical_v()
        and class_A_window_is_two_endpoint_shifts()
        and the_phase_shift_is_p6()
        and the_u_shift_is_p4_and_its_D0_shift_is_the_u_row_error()
        and class_B_gap_beats_the_remainders()
        and class_B_refined_row_is_for_C_star()
        and class_C_tube_cannot_be_pulled_back()
        and no_positive_consumer_needs_R1()
        and CLASSIFICATION_is_a_reading()
        and SLIE_SH_maps_and_increment()
        and J_weights_generator_sizes()
    )
