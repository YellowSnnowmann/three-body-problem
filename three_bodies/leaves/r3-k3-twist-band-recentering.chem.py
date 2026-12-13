"""Scalar steps of r3-k3-twist-band-recentering (see the markdown beside it). Round 3, second pass.

Joins by reading, which no program here checks (each is also a named sorry at the end):
  S-SPLIT: on the periapsis section, t_B - t = p^4 Theta(t, z) + p^7 Theta1(lambda, t, z), with Theta, Theta1
           C^8 on a fixed domain in (t, z) (lambda on the circle), norms at most M, free of d. Along the whole
           circuit the shift is at most M p^4 xi^3 (note 185 (2)).
  POS:     Theta >= theta_m > 0 on that domain (periapsis section, polar alignment).
  Z-LIP:   the invariant graph z_*(t) is Lipschitz in t with a constant L free of d (note 185 section 3).
  C8-INV:  Faa di Bruno bound for the inverse of a near-identity map (standard, not written).
Each theorem checks one real-number step. Nothing here is about dynamics. No float run is used.
Notation: q = p^4, r = p^7 (so 0 < r <= q when 0 < p <= 1), s = t/d.
"""

from chemlean import *


# ---------- (A) the chart is monotone in t for every d: no floor ----------


@theorem
def the_slope_perturbation_has_no_one_over_d():
    """d s_B/d s = 1 + q a + r b with |a|, |b| <= M (a = Theta_t, b = Theta1_t). If 0 <= r <= q and
    4 M q <= 1 then the slope lies in [1/2, 3/2]. The value of d does not enter."""
    q, r, a, b, M = (unknown(x) for x in ("q", "r", "a", "b", "M"))
    with given(q > 0, r >= 0, r <= q, M > 0, a <= M, -M <= a, b <= M, -M <= b, 4 * M * q <= 1,
               example=[q == exact("1/8"), r == exact("1/16"), a == 1, b == 1, M == 1]):
        return show(q * a + r * b <= 2 * M * q) and show(q * a + r * b >= -2 * M * q) \
            and show(2 * M * q <= exact("1/2"))


@theorem
def the_inverse_slope_is_within_four_m_q_of_one():
    """If the slope is 1 + x with |x| <= 2 M q <= 1/2, then |1/(1+x) - 1| <= 2 |x| <= 4 M q.
    So the twist at fixed (lambda, z) changes by a relative O(p^4), with no 1/d."""
    x, e = unknown("x"), unknown("e")
    with given(e >= 0, e <= exact("1/2"), x <= e, -e <= x, example=[x == exact("1/4"), e == exact("1/4")]):
        return show(1 / (1 + x) - 1 <= 2 * e) and show(1 - 1 / (1 + x) <= 2 * e)


@theorem
def the_part_left_after_the_translation_is_order_p4_in_s_units():
    """R = q (Theta(ds) - Theta(0))/d with |Theta(ds) - Theta(0)| <= M d s (mean value) gives |R| <= 7 M q
    for s <= 7. The s-independent part q Theta(0, z)/d is the translation tau(z)."""
    q, d, s, D, M = (unknown(x) for x in ("q", "d", "s", "D", "M"))
    with given(q > 0, d > 0, s >= 0, s <= 7, M > 0, D <= M * d * s, -M * d * s <= D,
               example=[q == 1, d == 1, s == 1, D == 1, M == 1]):
        return show(q * D / d <= 7 * M * q) and show(q * D / d >= -7 * M * q)


# ---------- (B) bands: comparable above C0 p^4, disjoint below ----------


@theorem
def the_shift_is_at_most_a_quarter_of_d_above_the_floor():
    """|t_B - t| <= q M + r M <= 2 M q, and 2 M q <= d/4 when d >= 8 M q (C0 = 8 M)."""
    q, r, M, d = (unknown(x) for x in ("q", "r", "M", "d"))
    with given(q > 0, r >= 0, r <= q, M > 0, d >= 8 * M * q, example=[q == 1, r == 1, M == 1, d == 8]):
        return show(q * M + r * M <= d / 4)


@theorem
def the_centred_band_maps_into_the_wide_physical_band():
    """t in [d, 6d] and |t_B - t| <= d/4 give t_B in [d/2, 7d]; the reverse is the same computation."""
    t, tB, d = unknown("t"), unknown("tB"), unknown("d")
    with given(d > 0, d <= t, t <= 6 * d, tB - t <= d / 4, t - tB <= d / 4,
               example=[d == 1, t == 1, tB == 1]):
        return show(d / 2 <= tB) and show(tB <= 7 * d)


@theorem
def below_the_floor_the_physical_band_has_negative_centred_t():
    """At the periapsis section t = t_B - q Theta - r Theta1 with Theta >= th > 0 (POS) and |Theta1| <= M.
    If t_B <= 6 d and 6 d + r M < q th, then t < 0. So the physical band {d <= t_B <= 6d} lies at centred
    t < 0, disjoint from the centred band {d <= t <= 6d} and from the whole H6 range t > 0."""
    t, tB, d, q, r, th, Th, Th1, M = (unknown(x) for x in ("t", "tB", "d", "q", "r", "th", "Th", "Th1", "M"))
    with given(d > 0, q > 0, r >= 0, th > 0, M > 0, Th >= th, Th1 <= M, -M <= Th1, tB <= 6 * d,
               t == tB - q * Th - r * Th1, 6 * d + r * M < q * th,
               example=[d == 1, q == 10, r == 0, th == 1, M == 1, Th == 1, Th1 == 0, tB == 6, t == -4]):
        return show(t < 0)


@theorem
def the_floor_condition_is_met_for_d_below_a_fixed_multiple_of_p4():
    """With 0 <= r <= q and M r <= q th / 2 (true for small p, since r/q = p^3), d < q th/12 gives
    6 d + r M < q th."""
    d, q, r, th, M = (unknown(x) for x in ("d", "q", "r", "th", "M"))
    with given(d > 0, q > 0, r >= 0, th > 0, M > 0, M * r <= q * th / 2, 12 * d < q * th,
               example=[d == 1, q == 24, r == 0, th == 1, M == 1]):
        return show(6 * d + r * M < q * th)


# ---------- (C) the oscillation around the circuit is real (reading B) ----------


@theorem
def the_physical_value_moves_by_the_offset_between_periapsis_and_apocentre():
    """Along one unperturbed circuit t is fixed. At the periapsis section t_B0 >= t + q th - r M. At apocentre
    xi <= c d, so |t_Bapo - t| <= M q (c d)^3 =: q E. Then t_B0 - t_Bapo >= q (th - E) - r M."""
    t, tB0, tBa, q, r, th, M, E = (unknown(x) for x in ("t", "tB0", "tBa", "q", "r", "th", "M", "E"))
    with given(q > 0, r >= 0, th > 0, M > 0, E >= 0, tB0 >= t + q * th - r * M, tBa - t <= q * E,
               example=[t == 1, tB0 == 2, tBa == 1, q == 1, r == 0, th == 1, M == 1, E == 0]):
        return show(tB0 - tBa >= q * (th - E) - r * M)


@theorem
def two_sections_see_disjoint_centred_windows():
    """A section where the shift is a and one where it is b: centred windows [d - a, 6d - a], [d - b, 6d - b]
    are disjoint once a - b > 5 d. With a - b >= q th / 2 (previous theorem, small p and d) this holds
    for d < q th / 10."""
    d, a, b, q, th = (unknown(x) for x in ("d", "a", "b", "q", "th"))
    with given(d > 0, q > 0, th > 0, a - b >= q * th / 2, 10 * d < q * th,
               example=[d == 1, a == 6, b == 0, q == 12, th == 1]):
        return show(6 * d - a < d - b)


@theorem
def the_relative_drift_of_the_osculating_binding_reaches_one_half():
    """C0 needs |B - B0|/|B0| <= 1/4 along the arc. In D units -rho B0/p^2 = t + x at the periapsis start
    (x = shift there) and -rho B/p^2 = t + y at apocentre (y = shift there, 0 <= y <= q E). The relative
    drift is (x - y)/(t + x). It is at least 1/2 as soon as x >= t + 2 y, i.e. once the periapsis offset
    beats the band. (For y of either sign the same computation runs with |y|.)"""
    t, x, y = unknown("t"), unknown("x"), unknown("y")
    with given(t > 0, y >= 0, x - y >= t + y, example=[t == 1, x == 2, y == 0]):
        return show((x - y) / (t + x) >= exact("1/2"))


# ---------- (D) where TWIST-ERR's p^4/d really comes from ----------


@theorem
def the_model_slope_at_the_wrong_point_is_off_by_at_least_five_halves_x():
    """Omega0'(t)/Omega0'(t_B) = (t_B/t)^(5/2) = y^5 with y = sqrt(1 + x), x = (t_B - t)/t >= 0.
    y^5 - 1 - (5/2)(y^2 - 1) = (y - 1)^2 (y^3 + 2 y^2 + 3 y + 3/2) >= 0, so the ratio is at least 1 + (5/2) x.
    With POS, x >= q th/(6 d) - small: the p^4/d mismatch is attained, and it is only a model mismatch."""
    y = unknown("y")
    with given(y >= 1, example=[y == 2]):
        identity = show((y - 1) ** 2 * (y**3 + 2 * y**2 + 3 * y + exact("3/2"))
                        == y**5 - exact("5/2") * y**2 + exact("3/2"))
        return identity and show(y**5 >= 1 + exact("5/2") * (y**2 - 1))


# ---------- (E) on the tube the fixed-section oscillation is small (reading A) ----------


@theorem
def on_the_tube_the_translation_varies_by_order_p4_in_s_units():
    """tau(z) = q Theta(0, z)/d with |grad_z Theta| <= M. Points of the tube have |z - z_*(0)| <= 7 L d + w
    (Z-LIP; w the tube radius). So |tau(z1) - tau(z2)| <= q M (14 L d + 2 w)/d = 14 M L q + 2 M q w/d."""
    q, d, M, L, w, dz, dtau = (unknown(x) for x in ("q", "d", "M", "L", "w", "dz", "dtau"))
    with given(q > 0, d > 0, M > 0, L > 0, w >= 0, dz >= 0, dz <= 14 * L * d + 2 * w,
               dtau * d <= q * M * dz,
               example=[q == 1, d == 1, M == 1, L == 1, w == 0, dz == 1, dtau == 1]):
        return show(dtau <= 14 * M * L * q + 2 * M * q * w / d)


# Prints:
#
#     (A) chart slope 1 + O(p^4) for every d; twist at fixed z loses O(p^4).
#     (B) bands comparable for d >= 8 M p^4; disjoint (centred t < 0) for d < p^4 th/12.
#     (C) t_B moves by >= p^4 th/2 between periapsis and apocentre: section-dependent below p^4.
#     (D) p^4/d is Omega0' read at t_B instead of t.
#
@main
def what_the_steps_say():
    print("(A) chart slope 1 + O(p^4) for every d; twist at fixed z loses O(p^4).")
    print("(B) bands comparable for d >= 8 M p^4; disjoint (centred t < 0) for d < p^4 th/12.")
    print("(C) t_B moves by >= p^4 th/2 between periapsis and apocentre: section-dependent below p^4.")
    print("(D) p^4/d is Omega0' read at t_B instead of t.")


# ---------- named sorries: the joins by reading ----------


@theorem
def sorry_s_split_form_of_the_shift():
    return sorry("S-SPLIT: t_B - t = p^4 Theta(t,z) + p^7 Theta1(lambda,t,z), C^8 with d-free norms on a fixed "
                 "(t,z) domain; along the circuit |t_B - t| <= M p^4 xi^3 (note 185 (1),(2), note 183 (1); read)")


@theorem
def sorry_pos_the_offset_is_positive_at_periapsis():
    return sorry("POS: Theta >= theta_m > 0 at the periapsis section (r3-k3-twist-chart-split (Theta) = "
                 "gamma W0^3/(2 q0), itself on S-osc and J2; sign cross-checked by the quadrupole mean)")


@theorem
def sorry_z_lip_the_graph_is_lipschitz_in_t():
    return sorry("Z-LIP: |z_*(t1) - z_*(t2)| <= L |t1 - t2| with L free of d (note 185 section 3, read)")


@theorem
def sorry_c8_inverse():
    return sorry("C8-INV: a C^8 map id + R with ||R||_{C^8} <= eps <= eps0 has inverse id + R' with "
                 "||R'||_{C^8} <= C eps (Faa di Bruno induction, standard)")
