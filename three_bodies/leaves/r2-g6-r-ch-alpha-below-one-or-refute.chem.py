from chemlean import *

# Lemma r2-g6-r-ch-alpha-below-one-or-refute.  See the .md of the same name.
#
# Joins by reading, not checked here (the .md lists them in full):
#  J1. (H132) and its constants are read from note 132 and r3-grid-approximation.md section 3.
#  J2. The lower bound C(H) > 2H + 5 (planar), > 2H + 6 (space) for the constant that the chain of
#      notes 125, 131, 132 gives is the sibling leaf r2-g6-r-ch-exponent-chain.  It is used here
#      through `use`, so its sorries are carried, not hidden.
#  J3. The grid bound (every X in [-B,B]^4 lies within (B+1)/N of a rational four-tuple of height
#      <= N, for N >= 2(B+1)) is r3 sections 1 and 2, proved there.  Here only its arithmetic.
#  J4. The Cauchy root bound over the complex numbers is proved by hand in section 4 of the .md.
#
# Notation: Rc = R^C, Rh = R^H, Eg = R^(H-C), so Rh = Rc * Eg.  exp and log of unknowns are not in
# the language, so powers of R appear as positive unknowns tied by these products.

chain = use("r2-g6-r-ch-exponent-chain")

H = unknown("H", above=0)
a = unknown("a")  # alpha
b = unknown("b")  # beta
C = unknown("C")
Bb = unknown("Bb", above=0)
Rc = unknown("Rc", above=0)
Eg = unknown("Eg", above=0)
d = unknown("d")  # a distance


# ---------------------------------------------------------------- section 1: the circularity
# If a visit exists at R, the grid point gives dist <= (B+1)/R^H.  (H132) asks dist > R^-C.
# Both together force R^(H-C) <= B+1.  So for C < H only finitely many R can carry a visit.
@theorem
def grid_and_h132_together_bound_the_gap():
    """d R^H <= B+1 (grid) and d R^C > 1 (H132) give R^(H-C) < B+1."""
    with given(d * Rc * Eg <= Bb + 1, d * Rc > 1):
        return show(Eg < Bb + 1)


@theorem
def a_visit_beyond_the_gap_breaks_h132():
    """The contrapositive form used in the .md: R^(H-C) >= B+1 and the grid give d R^C <= 1."""
    with given(Eg >= Bb + 1, d >= 0, d * Rc * Eg <= Bb + 1):
        return show(d * Rc <= 1)


# R^H >= 2 (B+1) R^C once R^(H-C) >= 2 (B+1): the height room of r3 section 3.
@theorem
def height_room_for_the_grid_point():
    with given(Eg >= 2 * (Bb + 1)):
        return show(Rc * Eg >= 2 * (Bb + 1) * Rc)


# ---------------------------------------------------------------- section 2: case (a), affine
@theorem
def affine_gap_formula():
    with given(C == a * H + b):
        return show(H - C == (1 - a) * H - b)


@theorem
def alpha_below_one_threshold():
    """alpha < 1 and (1 - alpha) H > beta give C < H."""
    with given(C == a * H + b, a < 1, (1 - a) * H > b):
        return show(C < H)


@theorem
def affine_gap_exact_example():
    # alpha = 3/4, beta = 20: threshold H > beta/(1-alpha) = 80.  H = 81 gives C = 80.75 < 81.
    al, be, h = exact("3/4"), 20, 81
    return h > be / (1 - al) and al * h + be < h and al * 80 + be == 80


# ---------------------------------------------------------------- section 3: the chain decides
# The sibling gives C > 2H + 5 for every H > 0.  Then C > H, and no affine C = aH + b with a < 1
# is compatible with it.
@theorem
def the_chain_constant_exceeds_h():
    # The summary carries the sibling's sorries (the zero of J_p, the Lipschitz step, note 125).
    chain.exponent_chain_summary()
    with given(C > 2 * H + 5):
        return show(C > H)


@theorem
def no_affine_form_below_slope_one_fits_the_chain():
    """If C = aH + b and C > 2H + 5 at some H > max(0, (b-5)/(2-a)) with a < 1: impossible.
    Stated as: a < 1, (2 - a) H > b - 5 contradict C = aH + b > 2H + 5."""
    chain.exponent_chain_summary()
    chain.an_affine_bound_must_have_slope_at_least_two()
    with given(C == a * H + b, a < 1, (2 - a) * H > b - 5):
        return show(C < 2 * H + 5)


# ---------------------------------------------------------------- section 4: Cauchy root bound
# t = |root| < 1, a0 >= 1 lowest coefficient, M >= 0 the largest: a0 (1 - t) <= M t.
a0 = unknown("a0")
M = unknown("M", above=-1)
t = unknown("t", above=0)


@theorem
def cauchy_step_one():
    with given(a0 >= 1, M >= 0, t > 0, a0 * (1 - t) <= M * t):
        return show(t * (a0 + M) >= a0)


@theorem
def cauchy_step_two():
    with given(a0 >= 1, M >= 0):
        return show(a0 * (1 + M) >= a0 + M)


@theorem
def cauchy_root_bound_from_the_geometric_sum():
    """a0 (1 - t) <= M t with a0 >= 1, M >= 0, t > 0 gives t (1 + M) >= 1."""
    with given(a0 >= 1, M >= 0, t > 0, a0 * (1 - t) <= M * t):
        return show(t * (1 + M) >= 1)


@theorem
def geometric_sum_bound_over_the_complex_numbers():
    """Hand proof in section 4 of the .md: |a_k| = |sum_{j>k} a_j alpha^(j-k)| <= N t/(1-t)."""
    return sorry("for |alpha| = t < 1, |sum_{j>k} a_j alpha^(j-k)| <= N t / (1 - t) (triangle inequality)")


# ---------------------------------------------------------------- section 5: part (b), the far point
N = unknown("N", above=0)


@theorem
def far_point_distance():
    with given(N >= 1):
        return show(2 * (1 / (N + 1) - 1 / (2 * (N + 1))) == 1 / (N + 1))


@theorem
def far_point_exact_search():
    # Exact check, all rationals p/q with max(|p|, q) <= 12 other than 0: distance to x0 = 1/26
    # is at least x0 = 1/26.  A sanity check only; the proof is the root bound.
    n = 12
    x0 = exact("1/26")
    ok = True
    for q in range(1, n + 1):
        for p in range(-n, n + 1):
            if p != 0:
                ok = ok and abs(exact(p) / q - x0) >= x0
    return ok and abs(0 - x0) >= x0


@theorem
def sandwich_is_consistent():
    with given(N >= 1, Bb >= 0):
        return show((Bb + 1) * 2 * (N + 1) >= N)


Rh = unknown("Rh", above=0)


@theorem
def far_point_survives_when_C_exceeds_H():
    """R^H >= 1 and R^C >= 4 R^H give R^C >= 2 (R^H + 1), so R^-C <= 1/(2(R^H+1))."""
    with given(Rh >= 1, Rc >= 4 * Rh):
        return show(Rc >= 2 * (Rh + 1))


# ---------------------------------------------------------------- what is not shown
@theorem
def chain_constant_is_all_that_is_known_of_c():
    """C*(H), the least admissible constant, is not known; only the chain's C is bounded below."""
    return sorry("C*(H) < H iff visits stop (section 1); nothing in the notes decides that")
