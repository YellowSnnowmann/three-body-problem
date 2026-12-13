from chemlean import *

# Lemma r2-g6-r-ch-alpha-below-one-or-refute.  See the .md of the same name.
#
# Joins by reading, not checked here:
#  J1. (H132) and the form of its constants are read from note 132 and r3-grid-approximation.md.
#  J2. The affine form C*(H) = alpha H + beta is NOT available: the sibling lemma
#      r2-g6-r-ch-exponent-chain is not in the tree, and note 125 says the order p is not effective.
#      It is taken as a parameter here, and the sorry `affine_form_of_C_is_supplied` says so.
#  J3. The root bound |alpha| >= 1/(1+N) is proved by hand in the .md (Cauchy); only its
#      arithmetic is checked here.

H = unknown("H", above=0)
a = unknown("a")  # alpha
b = unknown("b")  # beta
C = unknown("C")


# (a) Affine criterion.  C = a H + b < H  iff  (1 - a) H > b.
@theorem
def affine_gap_formula():
    with given(C == a * H + b):
        return show(H - C == (1 - a) * H - b)


@theorem
def alpha_below_one_threshold():
    """alpha < 1 and H (1 - alpha) > beta give C < H."""
    with given(C == a * H + b, a < 1, (1 - a) * H > b):
        return show(C < H)


@theorem
def affine_gap_exact_example():
    # alpha = 3/4, beta = 20: threshold H > beta/(1-alpha) = 80.  H = 81 gives C = 80.75 < 81.
    al, be, h = exact("3/4"), 20, 81
    return h > be / (1 - al) and al * h + be < h and al * 80 + be == 80


@theorem
def affine_alpha_one_cases():
    # alpha = 1: C < H iff beta < 0.  Here C - H = beta for every H.
    h = exact("37/2")
    return (1 * h + (-3)) < h and not (1 * h + 3 < h) and (1 * h + 0) == h


# R^H >= 2 (B+1) R^C once R^(H-C) >= 2 (B+1).
Bb = unknown("Bb", above=0)
Rc = unknown("Rc", above=0)  # R^C
Eg = unknown("Eg", above=0)  # R^(H-C)


@theorem
def height_room_for_the_grid_point():
    with given(Eg >= 2 * (Bb + 1)):
        return show(Rc * Eg >= 2 * (Bb + 1) * Rc)


# (b) Root bound.  t = |root| < 1, a0 >= 1 lowest coefficient, M >= 0 largest: a0 (1 - t) <= M t.
a0 = unknown("a0")
M = unknown("M", above=-1)
t = unknown("t", above=0)


@theorem
def cauchy_lower_root_bound_step_one():
    with given(a0 >= 1, M >= 0, t > 0, a0 * (1 - t) <= M * t):
        return show(t * (a0 + M) >= a0)


@theorem
def cauchy_lower_root_bound_step_two():
    with given(a0 >= 1, M >= 0):
        return show(a0 * (1 + M) >= a0 + M)


@theorem
def cauchy_lower_root_bound_step_three():
    """t (a0 + M) >= a0 and a0 (1+M) >= a0 + M give t (1+M) >= 1 (t > 0, a0 + M > 0)."""
    with given(a0 >= 1, M >= 0, t > 0, t * (a0 + M) >= a0, a0 * (1 + M) >= a0 + M):
        # t (1+M)(a0+M) = (1+M) * t (a0+M) >= (1+M) a0 >= a0 + M, then divide by a0+M.
        s1 = show(t * (1 + M) * (a0 + M) >= (1 + M) * a0)
        s2 = show(t * (1 + M) * (a0 + M) >= a0 + M)
        return s1 and s2


@theorem
def root_bound_cannot_be_cleared_by_division():
    """The last division is the named sorry: from t (1+M)(a0+M) >= a0 + M with a0 + M > 0."""
    return sorry("divide by the positive number a0 + M to get t (1 + M) >= 1")


# The far point.  x0 = 1/(2(N+1)); a nonzero algebraic alpha of height <= N has |alpha| >= 1/(N+1).
N = unknown("N", above=0)


@theorem
def far_point_distance():
    with given(N >= 1):
        # 1/(N+1) - x0 = x0 with x0 = 1/(2(N+1)), checked as 2 (1/(N+1) - x0) = 1/(N+1).
        return show(2 * (1 / (N + 1) - 1 / (2 * (N + 1))) == 1 / (N + 1))


@theorem
def far_point_exact_search():
    # Exact check, all rationals p/q with max(|p|, q) <= 12 other than 0: distance to x0 = 1/26
    # is at least x0 = 1/26.  (A sanity check of the sandwich; the proof is the root bound.)
    n = 12
    x0 = exact("1/26")
    ok = True
    for q in range(1, n + 1):
        for p in range(-n, n + 1):
            if p != 0:
                ok = ok and abs(exact(p) / q - x0) >= x0
    return ok and abs(0 - x0) >= x0


# Sandwich: 1/(2(N+1)) <= (B+1)/N for N >= 1, B >= 0.
@theorem
def sandwich_is_consistent():
    with given(N >= 1, Bb >= 0):
        return show((Bb + 1) * 2 * (N + 1) >= N)


# Room: if R^C >= 4 R^H and R^H >= 1 then R^-C < 1/(2(R^H+1)).
Rh = unknown("Rh", above=0)


@theorem
def far_point_survives_when_C_exceeds_H():
    with given(Rh >= 1, Rc >= 4 * Rh):
        return show(Rc > 2 * (Rh + 1) - 1)  # so R^C >= 2(R^H+1), i.e. R^-C <= 1/(2(R^H+1))


@theorem
def affine_form_of_C_is_supplied():
    """C*(H) = alpha H + beta is a parameter. Note 125 gives no effective order p(H)."""
    return sorry("explicit alpha, beta for the constant C(H) of note 132")


@theorem
def cauchy_root_bound_over_the_complex_numbers():
    """Hand proof in section 3 of the .md; the bound holds for all complex roots."""
    return sorry("a nonzero root alpha of P of height <= N satisfies |alpha| >= 1/(N+1)")
