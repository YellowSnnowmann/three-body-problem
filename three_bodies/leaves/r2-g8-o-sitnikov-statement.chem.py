from chemlean import *

# Lemma r2-g8-o-sitnikov-statement: the exact statement of Theorem T, read from the primary
# sources, and the arithmetic that turns Alekseev's form into the forms g8-o wants.
#
# JOINS BY READING (no program here checks them; page-level detail is in the .md):
#   R1. Alekseev, Quasirandom dynamical systems III, Math. USSR Sb. 7 (1969) 1-43, English
#       translation, READ (mathnet.ru scan): Theorem 8 (p 29), Proposition 15 (p 3-4),
#       Definition 4 (p 10), Theorem 4 (p 13), Theorem 9 and its proof (p 38-41).
#       Sorries `alekseev_theorem_8` and `alekseev_theorem_9` stand for these two theorems.
#   R2. The change of units x = 2 z, r_A = 2 r between Alekseev's equation and o3's is mine.
#       The arithmetic is checked below; the reading of his units (total mass 1, largest
#       semi-axis 1, period 2 pi, gravitational constant 8) is from p 38.
#   R3. Alekseev II, Math. USSR Sb. 6 (1968) p 511, READ: the case m3 > 0 "will be done
#       separately". So I-III do not prove the shift for a positive third mass.
#   R4. Sitnikov, Dokl. Akad. Nauk SSSR 133 (1960) 303-306, Russian original READ.
#   R5. McGehee, J. Diff. Eq. 14 (1973) 70-88, READ in an OCR text with garbled formulas.
#   R6. Moser 1973: body NOT read. Nothing here rests on it.

# Units. Gaps and phases are measured in units of pi, so the primary period 2 pi is 2.
# d1, d2: the phases tau_1, tau_2 of Alekseev's two regular points, over pi (near 0 and 1).
# h: how far each may be from 0 and 1. err: the error of (171), over pi; |err| < dd.
d1, d2, err = unknown("d1"), unknown("d2"), unknown("err")
h, dd = unknown("h", above=0), unknown("dd", above=0)
m, k, big_n, g = unknown("m"), unknown("k"), unknown("N"), unknown("g")


@theorem
def alekseev_theorem_8():
    return sorry(
        "Alekseev III Thm 8 (p 29), with Prop 15 (p 3) and Def 4 (p 10), case J finite: if "
        "Q satisfies 1-8 with regular points (v_i, tau_i), i = 1..p, then for every delta > 0 "
        "there are an open V and N such that solutions whose zeros all lie in V correspond "
        "one to one to complete paths in the graph G(N, p, .), whose transitions are all pairs "
        "(m, i) -> (m', j) with m, m' >= N, and the zeros t_n satisfy |t_n - tau_{i_n}| < "
        "delta/2 mod 2 pi and |t_{n+1} - t_n - tau_{i_{n+1}} + tau_{i_n} - 2 pi m_{n+1}| < delta"
    )


@theorem
def alekseev_theorem_9():
    return sorry(
        "Alekseev III Thm 9 (p 38-41): x'' = -8x/(x^2 + r(t)^2)^(3/2), r = (1 - e^2)/(1 + e cos "
        "phi) = 1 - e cos E, period 2 pi, satisfies 1-8 with J finite and p = 2 for every "
        "sufficiently small e > 0; the regular points lie near (v, tau) = (4, 0) and (4, pi), "
        "the simple zeros of A(tau) = -16 sin(tau) I with I > 0 (192)"
    )


@theorem
def units_match_o3():
    """Alekseev: total mass 1, each primary on an ellipse of semi-axis 1, so the relative
    semi-axis is 2 and period 2 pi needs G * 1 = 2^3 = 8 (p 38). His force is twice
    G * (1/2) x / (x^2 + R^2)^(3/2) = 8 x / (...). Put x = 2 z and R = 2 r: the left side is
    2 z'' and the right is 8 * 2 z / (2^3 (z^2 + r^2)^(3/2)), so z'' = -z/(z^2 + r^2)^(3/2) and
    R = 1 - e cos E becomes r = (1 - e cos E)/2, as in o3. His escape speed v = 4 at e = 0
    (v^2/2 = integral of 8x/(x^2+1)^(3/2) = 8) becomes z' = 2, as in o3 (z'^2/2 = 1/sqrt(1/4))."""
    gravity = 2**3
    force_factor = 2 * gravity * (1 / 2)
    return (
        gravity == 8
        and force_factor == 8
        and force_factor * 2 / 2**3 / 2 == 1
        and 4**2 / 2 == 8
        and 4 / 2 == 2
        and 2**2 / 2 == 2
    )


@theorem
def same_phase_gap_is_whole_periods():
    """Both zeros at the same regular point: the gap over pi is 2 m + err, within dd of 2 m."""
    with given(g == 2 * m + err, err < dd, err > -dd):
        return show(g - 2 * m < dd) and show(g - 2 * m > -dd)


@theorem
def one_to_two_gap_has_floor_m():
    """Zero near phase 0, next zero near phase pi: gap/pi = 2 m + d2 - d1 + err lies strictly
    between 2 m and 2 m + 2, so floor(gap / 2 pi) = m, if 2 h + dd < 1."""
    with given(
        g == 2 * m + d2 - d1 + err,
        d1 < h,
        d1 > -h,
        d2 < 1 + h,
        d2 > 1 - h,
        err < dd,
        err > -dd,
        2 * h + dd < 1,
        example=[d1 == 0, d2 == 1, err == 0, h == 1 / 10, dd == 1 / 10, m == 3, g == 7],
    ):
        return show(g > 2 * m) and show(g < 2 * m + 2)


@theorem
def two_to_one_gap_has_floor_m_minus_one():
    """Zero near phase pi, next zero near phase 0: gap/pi = 2 m - (d2 - d1) + err lies strictly
    between 2 m - 2 and 2 m, so floor(gap / 2 pi) = m - 1, if 2 h + dd < 1."""
    with given(
        g == 2 * m - d2 + d1 + err,
        d1 < h,
        d1 > -h,
        d2 < 1 + h,
        d2 > 1 - h,
        err < dd,
        err > -dd,
        2 * h + dd < 1,
        example=[d1 == 0, d2 == 1, err == 0, h == 1 / 10, dd == 1 / 10, m == 3, g == 5],
    ):
        return show(g > 2 * m - 2) and show(g < 2 * m)


@theorem
def half_period_symbol_needs_m_at_least_n():
    """A wanted gap of k half periods (k >= 2 N + 1) is made by one of three moves. Same phase:
    k = 2 m. Phase 0 to pi: k = 2 m + 1. Phase pi to 0: k = 2 m - 1. In each, m >= N."""
    with given(k >= 2 * big_n + 1, k == 2 * m):
        same = show(m >= big_n)
    with given(k >= 2 * big_n + 1, k == 2 * m + 1):
        up = show(m >= big_n)
    with given(k >= 2 * big_n + 1, k == 2 * m - 1):
        down = show(m >= big_n)
    return same and up and down


@theorem
def regular_points_exactly_at_zero_and_pi():
    return sorry(
        "tau_1 = 0 and tau_2 = pi exactly (mod 2 pi), not only nearby: hand argument by the "
        "time reversal x(t) -> -x(-t), which maps h+ (v, tau) to h- (v, -tau), and the "
        "uniqueness of the regular point near (4, 0) and (4, pi) in the implicit function step "
        "of Cor 12 (p 37-38); written in the .md, not checked by a program"
    )


@theorem
def t_prime_whole_periods():
    """T' (o3's form, made uniform): for small e > 0 and every delta > 0 there is N(e, delta)
    such that every double sequence n_i >= N is realised with |gap_i - 2 pi n_i| < delta.
    From Thm 8 with all i_n = 1 and Thm 9; the arithmetic is the same-phase case."""
    return alekseev_theorem_8() and alekseev_theorem_9() and same_phase_gap_is_whole_periods()


@theorem
def moser_floor_form_from_alekseev():
    """Moser's form as quoted: every double sequence s_k >= m(e) is realised with
    floor(gap_k / 2 pi) = s_k. From Thm 8 with p = 2 and alternating phases 0, pi, 0, ...,
    taking delta and the tau-error h with 2 h + delta/pi < 1. m(e) = N is enough:
    s via m = s on a step 0 -> pi, and m = s + 1 on a step pi -> 0."""
    return (
        alekseev_theorem_8()
        and alekseev_theorem_9()
        and one_to_two_gap_has_floor_m()
        and two_to_one_gap_has_floor_m_minus_one()
    )


@theorem
def t_half_periods():
    """Half periods: for small e > 0 and every delta > 0 there is N such that every double
    sequence of integers k_i >= 2 N + 1 is realised with |gap_i - pi k_i| < delta."""
    return (
        alekseev_theorem_8()
        and alekseev_theorem_9()
        and regular_points_exactly_at_zero_and_pi()
        and half_period_symbol_needs_m_at_least_n()
        and same_phase_gap_is_whole_periods()
    )


@theorem
def error_decays_along_one_orbit():
    return sorry(
        "T'': one solution for each sequence n_i >= N with |gap_i - 2 pi n_i| -> 0 as n_i -> "
        "infinity along that orbit; not stated in Alekseev III (Thm 8 fixes one delta for all "
        "gaps); g8-o needs only T'"
    )


@theorem
def shift_for_positive_third_mass():
    return sorry(
        "the shift of Thm 8 for the isosceles problem with small m3 > 0; Alekseev II p 511 "
        "defers it to later work, Sitnikov 1960 p 306 gives only oscillation for small m3 "
        "with Lemma 3 unproved, McGehee 1973 gives only the parabolic manifolds"
    )


@theorem
def shift_for_large_e():
    return sorry(
        "the shift for e not small (Scholarpedia: all 0 < e < 1; Knill: all but a discrete "
        "set); not in Alekseev III, whose Thm 9 is for sufficiently small e only"
    )


# Prints:
#
#     T (Alekseev III Thm 8, 9): gap = 2 pi m + tau_j - tau_i + O(delta), m >= N(e, delta)
#
@main
def show_statement():
    print(
        "T (Alekseev III Thm 8, 9): gap = 2 pi m + tau_j - tau_i + O(delta), m >= N(e, delta)"
    )
