from chemlean import *

# Lemma r2-g6-r-ch-use-of-degree-and-height-tradeoff.  See the .md of the same name.
#
# Joins by reading, not checked here (the same list is at the top of the .md):
#  J1. Notes 41 (section 2: "There is no binary phase in Z"), 132, and the leaves r1, r2, r3 and
#      r2-g6-r-ch-exponent-chain were read.  C(H) > 2H + 5 is that leaf's hand result (its sorries stand).
#  J2. Weil height rules, the count of algebraic numbers, Fejer equidistribution and Borel-Cantelli are
#      quoted textbook facts, not read.  They are named sorries below.
# What this file checks: the exponent bookkeeping of the three claims in the .md.

# 1. A truncated expansion S_N = sum_{k<N} a_k R^(-k/2), a_k fixed algebraic, if one existed.
#    Weil exponent eta = (N-1)/2.  Error exponent N/2.  Naive-height exponent H = d_S * eta, where d_S
#    is the degree of S_N (1 or 2 here: S_N lies in K(sqrt R)).
N = unknown("N", above=0)
dS = unknown("dS", above=0)


@theorem
def error_exponent_of_a_truncated_expansion_is_eta_plus_one_half():
    eta = (N - 1) / 2
    return N / 2 == eta + exact("1/2")


@theorem
def error_exponent_against_naive_height_exponent():
    """C' = N/2 and H = dS (N-1)/2, so C' = H/dS + 1/2."""
    H = dS * (N - 1) / 2
    with given(dS > 0):
        return show(N / 2 == H / dS + exact("1/2"))


@theorem
def expansion_route_stays_below_two_h_plus_five():
    """With dS >= 1: C' = H/dS + 1/2 <= H + 1/2 < 2H + 5 for every H >= 0."""
    H, C, d = unknown("H", above=0), unknown("C"), unknown("d", above=0)
    with given(d >= 1, C == H / d + exact("1/2")):
        return show(C <= H + exact("1/2")) and show(C < 2 * H + 5)


@theorem
def a_degree_two_expansion_is_worse_than_the_grid():
    """dS = 2 (R not a square, odd terms present): C' = H/2 + 1/2 < H exactly when H > 1."""
    H, C = unknown("H", above=1), unknown("C")
    with given(C == H / 2 + exact("1/2")):
        return show(C < H)


# The exact sample (R = 101, 1009, 10007, N = 2..7, a_k rational, run outside the repository): the
# measured naive-height exponent was about N - 1 + small, as dS (N-1)/2 predicts with dS = 2.  Evidence.

# 2. What a slope must be to beat C(H) > 2H + 5.
@theorem
def a_tradeoff_with_slope_below_two_cannot_beat_the_chain():
    """C' = s H + c with s < 2 and C(H) > 2H + 5: at H >= (c - 5)/(2 - s) the tradeoff is below C(H)."""
    s, c, H = unknown("s"), unknown("c"), unknown("H", above=0)
    with given(s < 2, (2 - s) * H >= c - 5):
        return show(not (s * H + c > 2 * H + 5))


# 3. The model count (a null set of offsets).  With T = R^H, at most K T^(D+1) algebraic numbers of
#    degree <= D and height <= T; each covers a phase set of length <= c R^(-C').  The sum over R of
#    R^((D+1) H - C') is finite exactly when C' > (D+1) H + 1.
@theorem
def borel_cantelli_exponent_for_rational_tuples():
    """D = 1: exponent 2H - C' < -1 iff C' > 2H + 1.  The chain gives C' > 2H + 5, margin 4."""
    H, C = unknown("H", above=0), unknown("C")
    with given(C > 2 * H + 5):
        return show(2 * H - C < -5) and show(2 * H - C < -1)


@theorem
def the_threshold_for_degree_d_is_not_below_the_chain_for_large_d():
    """(D+1)H + 1 >= 2H + 5 iff (D-1) H >= 4.  So the null-set count does not settle D >= 2 + 4/H."""
    D, H = unknown("D", above=0), unknown("H", above=0)
    with given((D - 1) * H >= 4):
        return show((D + 1) * H + 1 >= 2 * H + 5)


# 4. Named unshown steps.
@theorem
def weil_height_of_a_truncated_sum():
    return sorry(
        "h(sum_{k<N} a_k rho^-k) <= log N + h(1, a_0, ..., a_{N-1}) + (N-1) h(rho^-1), rho = sqrt R, by "
        "the place-by-place bound; and H(alpha) <= 2^d e^(d h(alpha)) (Bombieri-Gubler ch.1, not read)"
    )


@theorem
def the_phase_is_an_extra_real_constant():
    return sorry(
        "X(R) is Kep(M(R); e, a, omega) up to O(R^-3/2) with M(R) = n t(R) mod 2 pi and t(R) = c R^(3/2) + "
        "c1 R^(1/2) + ... + tau.  Note 41 section 2 says the limit Z has no binary phase, so tau is not in "
        "the limit data.  Hand join (r1 gives s, A, E_in converge; the phase rate M' = n_inf + O(1/t) is by hand)"
    )


@theorem
def x_of_r_has_no_limit_along_integers():
    return sorry(
        "Fejer / van der Corput: n t(R) mod 2 pi is equidistributed for t(R) = c R^(3/2) + lower smooth "
        "terms (second difference of t tends to 0 and t' tends to infinity).  Quoted, not read.  The "
        "oscillatory tidal terms in t(R) are not shown to preserve this.  Hence X(R) would be dense on Gamma"
    )


@theorem
def count_of_low_height_algebraic_numbers():
    return sorry("at most D (2T+1)^(D+1) algebraic numbers of degree <= D and height <= T: roots of integer polynomials")


@theorem
def borel_cantelli_for_a_translated_curve():
    return sorry(
        "Gamma injective C^1 with Gamma' != 0; on each arc where |x_i'| >= g0/2 the preimage of an "
        "eps-ball under x_i has length <= 4 eps / g0; sum over R of N_T * 4 eps / g0 < infinity"
    )
