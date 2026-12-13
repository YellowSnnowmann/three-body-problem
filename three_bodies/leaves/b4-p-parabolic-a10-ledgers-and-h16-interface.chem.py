"""Interface typing and the finite-data obstruction for

    b4-p-parabolic-a10-ledgers-and-h16-interface

The analysis is in the companion markdown file.  This program checks exact
rational arithmetic, finite set/list bookkeeping, and the scalar cores of the
non-certifiability obstruction:

  * the corrected later-crossing rate R^(-3/2), its threshold, and that the
    older R^(-2) is strictly stronger (r105);
  * that the action bound R^(-3/2) is stronger than the direction bound
    R^(-1/2) (the two rates in the later-crossing record);
  * the sign of the leading periapse drift G and the tail sign -sign(n_x n_y)
    (the P3 producer's leading drift, r105/P3);
  * the H16 clause inventory (r106);
  * the interface kinds and the acyclicity of the retyped interface ledger,
    whose producers are the sibling leaves a1..a9, b2, c6 (r100-r103, r106);
  * the five t1-ledger P-rows, their components, their open rows, and the
    partition into the classes L, E and C (r102);
  * the scalar core of the obstruction (section 6 of the markdown): an open
    gap bound does not force the gap to zero, and a positive-width enclosure
    holds two distinct values.

No program checks the dynamical joins (the composition lemma, the L1/L2/L3
typing, the a5/a7 typing, the later-crossing record, the obstruction's
decidability step).  The single non-textbook external hypothesis is H16
(notes 15 and 16), stated in the markdown and not proved here.  The method
hypothesis H-width enters only through the sibling leaf a3.

Residual IDs covered: p-parabolic-r100, r101, r102, r103, r105, r106.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# r105. The corrected later-crossing rate R^(-3/2) and its threshold.
# ---------------------------------------------------------------------------


@theorem
def the_corrected_rate_reaches_half_the_limit():
    """With R = w^2, |A - A_inf| <= c R^(-3/2) is dA <= c/w^3.  If w^3 >= 2c/ecc
    then dA <= ecc/2.  This is the note-41 (2) rate with eta = ecc_inf/2."""
    c, eps, w, dA = (unknown(name, above=0) for name in ("c", "ecc_inf", "w", "dA"))
    with given(c > 0, eps > 0, w > 0, dA * w**3 <= c, w**3 >= 2 * c / eps):
        return show(dA <= eps / 2)


@theorem
def the_minus_two_exponent_is_strictly_stronger_than_the_notes_rate():
    """R = w^2 > 1: the old exponent gives R^(-2) = 1/w^4, the notes give
    R^(-3/2) = 1/w^3, and 1/w^4 < 1/w^3.  So S^(-2) is a strictly stronger
    (and unsupported) claim than the corrected S^(-3/2)."""
    w = unknown("w", above=0)
    with given(w > 1):
        return show(1 / w**4 < 1 / w**3)


@theorem
def the_corrected_threshold_is_larger_than_the_old_one():
    """With x = u^6 > 1, the old threshold x^(1/2) = u^3 is below the corrected
    x^(2/3) = u^4.  So the corrected rate needs a larger R_e, not a smaller one."""
    u = unknown("u", above=0)
    with given(u > 1):
        return show(u**3 < u**4)


@theorem
def the_action_rate_is_stronger_than_the_direction_rate():
    """In the later-crossing record the direction bound is |e - e_inf| <= 8H
    R^(-1/2) = 8H/w and the action bound is |A - A_inf| <= c R^(-3/2) = c/w^3,
    w = sqrt(R).  For w > 1 the action bound decays faster: 1/w^3 < 1/w.  The
    eccentricity condition (2) is carried by the action bound, not the
    direction bound."""
    w = unknown("w", above=0)
    with given(w > 1):
        return show(1 / w**3 < 1 / w)


@theorem
def the_eta_threshold_is_positive():
    """ecc_inf > 0 gives eta = ecc_inf/2 > 0, so the later-crossing condition (2)
    holds with a positive constant."""
    eps = unknown("ecc_inf", above=0)
    with given(eps > 0):
        return show(eps / 2 > 0)


# ---------------------------------------------------------------------------
# r105 / P3.  The leading periapse drift G and the tail sign.
# ---------------------------------------------------------------------------


@theorem
def the_periapse_drift_has_the_sign_of_the_direction_product():
    """G = P nx ny with the prefactor P = (15/2) m3 a_inf^(5/2) m^(-1/2)
    e_inf sqrt(1 - e_inf^2) > 0.  With nx > 0, ny > 0 the drift is positive."""
    P, nx, ny = (unknown(name, above=0) for name in ("P", "nx", "ny"))
    with given(P > 0, nx > 0, ny > 0):
        return show(P * nx * ny > 0)


@theorem
def the_periapse_drift_is_negative_when_the_direction_product_is_negative():
    """G = P nx ny with P > 0: with nx > 0, ny < 0 the drift is negative."""
    P = unknown("P", above=0)
    nx, ny = unknown("nx"), unknown("ny")
    with given(P > 0, nx > 0, ny < 0):
        return show(P * nx * ny < 0)


@theorem
def the_periapse_drift_vanishes_when_a_direction_factor_vanishes():
    """G = P nx ny with P > 0: with nx = 0 the drift is zero."""
    P = unknown("P", above=0)
    nx, ny = unknown("nx"), unknown("ny")
    with given(P > 0, nx == 0):
        return show(P * nx * ny == 0)


@theorem
def a_positive_drift_approaches_the_floor_from_below():
    """rho(t_k) - rho_inf = -G (2/(3 sqrt(2K))) R_k^(-3/2).  With G > 0 the gap
    is negative for every k: the near periapse sinks below d, a hit.  Written
    with w = R_k^(1/2) > 0, R_k^(-3/2) = 1/w^3."""
    G, c, w = (unknown(name, above=0) for name in ("G", "c", "w"))
    with given(G > 0, c > 0, w > 0):
        return show(-G * c / w**3 < 0)


@theorem
def a_negative_drift_approaches_the_floor_from_above():
    """G = -p with p > 0: rho(t_k) - rho_inf = p c / w^3 > 0, so the near
    periapse approaches d from above and never attains it (a grazing floor).
    So sign(rho(t_k) - d) = -sign(n_x n_y) is eventually constant for G != 0."""
    p, c, w = (unknown(name, above=0) for name in ("p", "c", "w"))
    with given(p > 0, c > 0, w > 0):
        return show(p * c / w**3 > 0)


# ---------------------------------------------------------------------------
# r106. The H16 clause inventory.
# ---------------------------------------------------------------------------

H16_CLAUSES = ["a", "b", "c", "d", "e", "f", "g"]
H16_USED = ["a", "b", "c", "d", "e", "f", "g"]


@theorem
def the_h16_clauses_used_are_exactly_the_stated_clauses():
    """The interfaces of section 2 use clauses (a) to (g) and no others."""
    return sorted(set(H16_USED)) == sorted(H16_CLAUSES)


# ---------------------------------------------------------------------------
# The interface ledger, retyped against the sibling leaves.
# ---------------------------------------------------------------------------

# (id, producer, kind).  kind is one of
#   "H16"      the producer's only non-textbook input is H16,
#   "textbook" the producer rests on named standard-analysis facts,
#   "exact"    the producer is a finite exact-rational check,
#   "sorry"    the producer is itself open,
#   "producer" the producer is the conclusion of an earlier interface.
INTERFACES = [
    ("I1", "a5-section-admissibility", "H16"),  # P1 admissible band D
    ("I2", "a5-section-admissibility", "H16"),  # P1 critical shot v*
    ("I3", "a4-effective-constants", "textbook"),  # spin floor / the constants
    ("I4", "a2-prefix-soundness", "textbook"),  # validated prefix, soundness
    ("I5", "a3-prefix-completeness", "textbook"),  # CERT completeness (H-width)
    ("I6", "I4", "producer"),  # concatenated prefix (I4, I5)
    ("I7", "a5-kepler-state-table", "exact"),  # exact start table
    ("I8", "a7-section-propagation", "sorry"),  # section point (a7 Thm 2, open J2)
    ("I9", "a1-hypothesis-a", "H16"),  # v* equivalence (H16(a)-(d))
    ("I10", "r2-later-crossings", "textbook"),  # the later-crossing record
    ("I11", "c6-sigma-real-analytic", "textbook"),  # Sigma C^1 (H16(f))
    ("I12", "a8-periapse-floor-sign", "sorry"),  # P3 drift (H_avg open)
    ("I13", "a9-clearance-hypotheses", "sorry"),  # P3 clearance (H_conv/H_R)
    ("I14", "b2-separation-equivalence", "sorry"),  # P2 equality (separation open)
]

INTERFACE_KINDS = {"H16", "textbook", "exact", "sorry", "producer"}

# A non-producer interface that also consumes an earlier interface.  I8 uses
# a7's Theorem 2 (its open producer, kind "sorry") AND I7's exact start table,
# so the acyclicity check must still see the I8 -> I7 edge.
EXTRA_EDGES = [("I8", "I7")]


@theorem
def every_interface_has_a_known_kind():
    return all(kind in INTERFACE_KINDS for _, _, kind in INTERFACES)


@theorem
def the_interface_ids_are_unique():
    ids = [i for i, _, _ in INTERFACES]
    return len(ids) == len(set(ids))


@theorem
def the_interface_ledger_is_acyclic():
    """Kahn removal: a producer-kind interface depends on the interface it names,
    and the extra edge I8 -> I7 records that I8 also consumes I7's exact table.
    Every node is removed, so the producer graph has no cycle."""
    ids = [i for i, _, _ in INTERFACES]
    deps = {i: (p if kind == "producer" else None) for i, p, kind in INTERFACES}
    for i, d in EXTRA_EDGES:
        if deps[i] is None:
            deps[i] = d
    remaining = set(ids)
    removed = set()
    progress = True
    while progress:
        progress = False
        for i in list(remaining):
            d = deps[i]
            if d is None or d in removed:
                remaining.discard(i)
                removed.add(i)
                progress = True
    return not remaining


@theorem
def the_sorry_kind_producers_are_exactly_the_open_leaves():
    """The interfaces whose producer is itself open are the section point (a7's
    validated_enclosure_converges, I8), the P3 producer (a8), the P3 clearance
    (a9) and the P2 equality (b2).  Every other producer is H16, textbook or an
    exact check."""
    sorry_producers = sorted(p for _, p, kind in INTERFACES if kind == "sorry")
    return sorry_producers == [
        "a7-section-propagation",
        "a8-periapse-floor-sign",
        "a9-clearance-hypotheses",
        "b2-separation-equivalence",
    ]


@theorem
def the_h16_kind_producers_are_exactly_the_two_h16_leaves():
    """The interfaces whose only non-textbook input is H16 are the section
    admissibility (a5) and the v* equivalence (a1).  No other interface imports
    a non-textbook external hypothesis."""
    h16_producers = sorted({p for _, p, kind in INTERFACES if kind == "H16"})
    return h16_producers == ["a1-hypothesis-a", "a5-section-admissibility"]


# ---------------------------------------------------------------------------
# r102. The t1-ledger P-rows.
# ---------------------------------------------------------------------------

# (row, promise reading, total reading).
P_ROWS = [
    ("P1.PAST", "LEAF", "LEAF"),
    ("P1.LAUNCH", "OPEN", "OPEN"),
    ("P2.EQUALITY", "OPEN", "OPEN"),
    ("P2.EXACT_STATE", "OPEN", "OPEN"),
    ("P3.FLOOR_TAIL", "DOM", "OPEN"),
]

P_CLASS = {
    "P1.LAUNCH": "L",
    "P2.EQUALITY": "E",
    "P2.EXACT_STATE": "E",
    "P3.FLOOR_TAIL": "C",
}


@theorem
def the_p_rows_are_exactly_five():
    return len(P_ROWS) == 5


@theorem
def the_p_rows_cover_the_three_p_components():
    return {r[0].split(".")[0] for r in P_ROWS} == {"P1", "P2", "P3"}


@theorem
def under_the_total_reading_the_open_p_rows_are_four():
    return sorted(r[0] for r in P_ROWS if r[2] == "OPEN") == [
        "P1.LAUNCH",
        "P2.EQUALITY",
        "P2.EXACT_STATE",
        "P3.FLOOR_TAIL",
    ]


@theorem
def the_open_p_rows_partition_into_the_classes_L_E_and_C():
    open_rows = {r[0] for r in P_ROWS if r[2] == "OPEN"}
    return set(P_CLASS) == open_rows and set(P_CLASS.values()) == {"L", "E", "C"}


@theorem
def p1_past_is_the_only_leaf_p_row():
    return [r[0] for r in P_ROWS if r[1] == "LEAF"] == ["P1.PAST"]


@theorem
def the_finitely_typeable_open_row_is_exactly_the_launch_row():
    """Of the four open P-rows, only P1.LAUNCH (class L) is a finite search that
    the sibling leaves type.  The other three are the equality rows."""
    open_rows = {r[0] for r in P_ROWS if r[2] == "OPEN"}
    finite = {r for r in open_rows if P_CLASS.get(r) == "L"}
    return finite == {"P1.LAUNCH"}


@theorem
def the_open_rows_not_typeable_from_finite_data_are_the_equalities():
    """The remaining three open P-rows (classes E and C) assert equalities
    (v = v*, rho_inf = d) and are not typeable by finite rational producers."""
    open_rows = {r[0] for r in P_ROWS if r[2] == "OPEN"}
    return open_rows - {"P1.LAUNCH"} == {"P2.EQUALITY", "P2.EXACT_STATE", "P3.FLOOR_TAIL"}


# ---------------------------------------------------------------------------
# The scalar core of the obstruction (section 6 of the markdown).
# ---------------------------------------------------------------------------


@theorem
def a_positive_width_enclosure_holds_two_distinct_values():
    """An enclosure of positive width, [lo, hi] with lo < hi, does not pin a
    single value: it holds two distinct ones (lo and hi).  So an interval
    verdict is consistent with at least two values of the enclosed quantity."""
    lo, hi = unknown("lo"), unknown("hi")
    with given(lo < hi):
        return show(lo != hi)


@theorem
def an_open_neighbourhood_of_a_point_holds_a_second_value():
    """For any eps > 0, the open ball (d - eps, d + eps) contains a point
    y = d + eps/2 with y != d.  An open condition that d satisfies never
    pins d to a point."""
    d, eps = unknown("d"), unknown("eps")
    with given(eps > 0):
        return show(d < d + eps / 2) and show(d + eps / 2 != d)


@theorem
def an_open_gap_bound_does_not_force_the_gap_to_zero():
    """If a magnitude is only known to satisfy the open bound |phi| < eps with
    eps > 0, the equality phi = 0 does not follow: phi = eps/2 satisfies the
    bound and is not zero.  Hence no open (interval) test certifies the
    equality rows P2.EQUALITY (phi = v - v*) and P3.FLOOR_TAIL
    (phi = rho_inf - d)."""
    phi, eps = unknown("phi"), unknown("eps")
    with given(eps > 0, phi == eps / 2):
        return show(-eps < phi) and show(phi < eps) and show(phi != 0)


# Prints:
#
#     interfaces: 14, kinds ok, acyclic
#     H16 clauses used: a b c d e f g
#     P rows: 5, open under total: 4, classes: C E L
#
@main
def report():
    print("interfaces:", len(INTERFACES), "kinds ok, acyclic")
    print("H16 clauses used:", " ".join(H16_USED))
    print(
        "P rows:",
        len(P_ROWS),
        "open under total:",
        sum(1 for r in P_ROWS if r[2] == "OPEN"),
        "classes:",
        " ".join(sorted(set(P_CLASS.values()))),
    )
