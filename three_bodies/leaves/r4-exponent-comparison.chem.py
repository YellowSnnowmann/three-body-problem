from chemlean import *

# Lemma r4-exponent-comparison.  See r4-exponent-comparison.md.
#
# Joins by reading, not checked here (same list at the top of the .md):
#  J1. Notes 122, 125, 131, 132, 180, 182 and leaves r3, r2-g6-r-ch-exponent-chain were read (see .md).
#  J2. "C > p + 3" and "error_p >= c0 R^-((p-2)/2)": note 132 section 3.  Leading term of J_p
#      is s^2 (A/m)(z^2/2 - K): note 122 (2).
#  J3. Dirichlet / Khinchin-Groshev: quoted from memory, not read.
# Checked here: the exponent bookkeeping only.

# 1. Grid: exclusion with C < H is false at every point of a box.
T = unknown("T", above=1)  # T = R^C, and Q = T
W = unknown("W", above=0)  # W = R^H
B = unknown("B", above=-1)


@theorem
def grid_point_is_closer_than_the_excluded_radius():
    """Rounding to multiples of 1/T gives error 1/(2T), which is below 1/T."""
    return show(1 / (2 * T) < 1 / T)


@theorem
def grid_point_height_fits_under_r_to_h():
    """Height (B + 1/2)(T + 1) <= (2B + 1) T <= 2 (B + 1) T <= W once W >= 2 (B+1) T and T >= 1, B >= 0."""
    with given(B >= 0, T >= 1, W >= 2 * (B + 1) * T):
        a = show((B + 1 / 2) * (T + 1) <= (2 * B + 1) * T)
        b = show((2 * B + 1) * T <= 2 * (B + 1) * T)
        c = show((B + 1 / 2) * (T + 1) <= W)
        return a and b and c


@theorem
def room_for_the_grid_height_when_c_below_h():
    """R^H = R^C * R^(H-C).  With E = R^(H-C) >= 2 (B+1) the room W >= 2 (B+1) T holds."""
    E = unknown("E", above=0)
    with given(W == T * E, E >= 2 * (B + 1), T > 0):
        return show(W >= 2 * (B + 1) * T)


# 2. Any Lipschitz test with a zero has margin at most L c R^-H at height R^H.
f1 = unknown("f1")
L = unknown("L", above=0)
d = unknown("d", above=0)
cc = unknown("cc", above=0)


@theorem
def margin_at_the_grid_point_is_order_r_to_minus_h():
    """f(X0) = 0, |f(X') - f(X0)| <= L d, d <= cc / W gives |f(X')| <= L cc / W."""
    with given(f1 <= L * d, -L * d <= f1, d <= cc / W, W > 0):
        a = show(f1 <= L * cc / W)
        b = show(-(L * cc / W) <= f1)
        return a and b


# 3. Exponent bookkeeping.  a = (p-2)/2, margin ~ R^-(H + e0), error ~ R^-a, e0 the extra decay of the
#    leading coefficient (e0 = 0 for fixed eccentricity, e0 = 1/2 + delta for A ~ R^(-1/2-delta)).
x = unknown("x", above=0)
N = unknown("N")
g = unknown("g", above=0)


@theorem
def a_positive_gap_fails_at_a_large_radius():
    """g x < N fails once x >= N/g."""
    with given(x >= N / g):
        return show(g * x >= N)


@theorem
def clock_order_with_fixed_eccentricity():
    p, H = unknown("p"), unknown("H", above=0)
    with given(H - (p - 2) / 2 <= 0):
        return show(p >= 2 * H + 2)


@theorem
def clock_order_with_small_eccentricity():
    """margin ~ R^-(H + 1/2 + delta) against error R^-((p-2)/2) forces p >= 2H + 3 + 2 delta."""
    p, H, dl = unknown("p"), unknown("H", above=0), unknown("dl", above=0)
    with given(H + 1 / 2 + dl - (p - 2) / 2 <= 0):
        return show(p >= 2 * H + 3 + 2 * dl)


@theorem
def exponent_c_exceeds_h_by_more_than_h_small_eccentricity():
    p, H, dl, C = unknown("p"), unknown("H", above=0), unknown("dl", above=0), unknown("C")
    with given(p >= 2 * H + 3 + 2 * dl, C > p + 3, dl < 1 / 2):
        a = show(C > 2 * H + 6 + 2 * dl)
        b = show(C - H > H + 6)
        return a and b


@theorem
def the_grid_ratio_is_below_the_needed_ratio():
    """Need approximants at error exponent C > 2H + 5, ratio C/H > 2.  Dirichlet gives ratio 5/4 for
    four numbers (error N^-(1 + 1/4) at height N), below 2."""
    return show(1 + 1 / 4 < 2) and show(2 * 1 + 5 > 1)


# 4. Named unshown steps.
@theorem
def j_p_has_a_zero_in_the_family():
    return sorry(
        "IVT in the family: moving the inner energy by +-eps/R changes z^2/2 - K by -+eps/f and J_p has the "
        "sign of that quantity (r2-g6-r-ch-exponent-chain section 2 (a)); a parabolic departure is exactly "
        "at the zero set, so this is also the physical situation"
    )


@theorem
def j_p_is_lipschitz_in_the_four_numbers():
    return sorry("|J_p(X') - J_p(X0)| = O(|X' - X0|) with constants fixed by the family (same leaf, section 2 (c))")


@theorem
def leading_coefficient_scales_with_the_eccentricity():
    return sorry(
        "if A/m ~ R^(-1/2-delta) then the Lipschitz constant of J_p in X scales by the same factor, so the "
        "margin at the grid point is O(R^(-H-1/2-delta)).  Hand scaling of note 122 (2); the route of note 182 "
        "does not state its test as J_p, so this is a join by reading"
    )


@theorem
def dirichlet_and_khinchin_groshev_quoted():
    return sorry(
        "simultaneous approximation of four reals: for each N a rational point of height <= N within "
        "N^-(1+1/4) exists, and for Lebesgue-almost every point none within N^-(1+1/4+eps) (quoted, not read)"
    )
