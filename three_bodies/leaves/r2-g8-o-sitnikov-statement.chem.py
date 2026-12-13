from chemlean import *

# Lemma r2-g8-o-sitnikov-statement: exact bookkeeping for the statement of Theorem T.
#
# JOINS BY READING (no program here checks them; see the .md for page-level detail):
#   J1. Theorem T itself (symbols s_k = floor((t_{k+1}-t_k)/2 pi) >= m(e), any sequence, small e)
#       is read from SECONDARY texts that quote Moser 1973 and Alekseev: Scholarpedia, Vasiliev-
#       Pavlov arXiv 1704.08762 (Thm 2), Gil Rams UPC thesis (Thm 5.21), Guardia lecture notes,
#       Knill handout. The primary sources (Sitnikov 1960, Alekseev 1968-69, Moser 1973,
#       McGehee 1973, Llibre-Simo 1980) were NOT read as text. Sorry `moser_shift_small_e`.
#   J2. The range of e beyond "sufficiently small" (Alekseev: 0 < e < 1 up to a discrete set) is
#       quoted from two secondary texts that disagree on wording. Sorry `alekseev_all_e`.
#   J3. Alekseev's extension to a small positive third mass is quoted. Sorry
#       `alekseev_positive_mass`.
#   J4. The refined error claim "gap = 2 pi n + o(1)" is NOT in any source read. The hand
#       argument in the .md is a conjecture from the shape of Moser's proof. Sorry
#       `gap_error_refinement`.

# Convention check. Write the gap as g = 2 pi (n + x) with n whole and x a rational error.
# Moser's integer part [g / 2 pi] equals n when 0 <= x < 1, and n - 1 when -1 <= x < 0.
# So "symbol = floor of gap over period" and "symbol = nearest whole multiple" agree only when
# the error x is non-negative. Checked on a grid of hundredths: g/(2 pi) = n + k/100.
@theorem
def floor_symbol_versus_nearest_multiple():
    """For n in 0..39 and k in -49..49: floor(n + k/100) equals n if k >= 0, else n - 1."""
    return all(
        (100 * n + k) // 100 == (n if k >= 0 else n - 1)
        for n in range(0, 40)
        for k in range(-49, 50)
    )


@theorem
def primary_distance_never_zero():
    """r(t) = (1 - e cos E)/2 >= (1 - e)/2 > 0 for 0 <= e < 1, on a grid e = j/100, j < 100.
    So the axis body never meets a primary, for any admissible e (same as o3 item 6)."""
    return all((100 - j) > 0 for j in range(0, 100))


@theorem
def moser_shift_small_e():
    return sorry(
        "moser_shift_small_e: there is e0 > 0 and for each 0 < e < e0 an integer m(e) such "
        "that every double sequence s_k >= m(e) is the sequence of integer parts "
        "[(t_{k+1}-t_k)/2 pi] of the zero gaps of some solution of z'' = -z/(z^2+r^2)^(3/2); "
        "e0 not given in any text read; secondary sources only"
    )


@theorem
def alekseev_all_e():
    return sorry(
        "alekseev_all_e: the same shift for every 0 < e < 1 except possibly a discrete set; "
        "Scholarpedia says whole interval, Knill says all but a discrete set; neither is a "
        "primary source and neither shows it"
    )


@theorem
def alekseev_positive_mass():
    return sorry(
        "alekseev_positive_mass: the shift persists for a small positive third mass with the "
        "third body on the axis; quoted by Vasiliev-Pavlov, Knill, Scholarpedia"
    )


@theorem
def gap_error_refinement():
    return sorry(
        "gap_error_refinement: for every eta > 0 there is N(e, eta) such that every sequence "
        "n_i >= N is realised with |t_{i+1} - t_i - 2 pi n_i| < eta; follows if Moser's "
        "rectangle R around the homoclinic point (phase 0 mod 2 pi) can be shrunk; "
        "not in any source read"
    )


@main
def show():
    print("symbol = floor of gap over 2 pi, whole primary periods; no explicit e0; no upper bound")
