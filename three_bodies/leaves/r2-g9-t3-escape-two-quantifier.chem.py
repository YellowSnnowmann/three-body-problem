"""Lemma r2-g9-t3-escape-two-quantifier (serves g9-t3): for E < 0, "size -> infinity" is a Sigma_2 statement.

The claim, in words (full proof in the markdown file of the same name). Take a start x with E < 0 and no
hit, in the centre-of-mass frame, G = 1. Let P = m1 m2 + m1 m3 + m2 m3, M = m1 + m2 + m3, e a rational with
0 < e <= |E|, a = P / e, and for a pair {i,j} with third body k, m = m_i + m_j, mu = m_i m_j / m,
nu = m m_k / M, let h = (|L| + sqrt(2 mu a P)) / nu. Put b = 4 a + 10 h^2 / M. Then
    size(x,t) -> infinity   iff   for some pair and some T, for all t >= T:  r_ij(t) <= a  and  R(t) >= b.

What this program checks: the algebra that fixes the constants, as identities and inequalities for all
values of the unknowns (the prover, no floats):
  1. Some pair is within a, always (U >= |E|), and only one if size > 2a.
  2. R is within a of the far distances, so R -> infinity iff size -> infinity (given r <= a).
  3. The tidal pull: for R >= 4a, (R - a)/(R + a)^3 >= (48/125)/R^2.
  4. The pair's share of the angular momentum: r^2 K_pair <= a P for r <= a, R >= 4a.
  5. The centrifugal term is absorbed: R >= 10 h^2 / M gives R'' <= -M/(4 R^2).
  6. The last step: R'' <= -kappa < 0 on a ray makes R' < 0 later, so R' >= 0 forces R -> infinity.
  7. Rational constants: a rational bound for h^2 from (x + y)^2 <= 2 x^2 + 2 y^2.

Joins made by reading, checked by no program here (all listed in the markdown file):
- J1. Equations of motion in Jacobi form: R''vec = -(M/m) (m_i u_i + m_j u_j), and
  R'' = (R''vec . Rhat) + l^2 / R^3 with l = |Rvec x Rvec'|. Sorry `jacobi_outer_equation`.
- J2. Energy and angular momentum are conserved, and split as K = K_pair + K_R, L = mu rho x rho' + nu Rvec x Rvec'
  in the centre-of-mass frame. Sorry `conservation_and_splitting`.
- J3. Topology (sorries `closed_cover_is_connected`, `concave_positive_nondecreasing`): the sets {t : r_ij(t) <= a} are closed, so a finite disjoint closed cover of [T0, inf) has one
  member (connectedness). Calculus: a concave positive function on a ray is nondecreasing.
- J4. Computability: r_ij(t) and R(t) are computable reals uniformly in x (flow leaf r2-g9-t3-flow-computable,
  read; it is stated there for size, and its box gives all pair distances), and "real <= rational" is Pi_1.
  Sorry `matrix_is_pi_one`.
- No paper was read. Marchal and Saari (1976) is named, not read; nothing rests on it.
"""

from chemlean import *

_a = unknown("a", above=0)
_R = unknown("R", above=0)
_r = unknown("r", above=0)
_M = unknown("M", above=0)
_h2 = unknown("h2", above=0)


@theorem
def tidal_pull_for_R_at_least_4a():
    """(R - a)/(R + a)^3 >= (48/125)/R^2, as 125 R^2 (R - a) >= 48 (R + a)^3 when R >= 4a."""
    with given(_R >= 4 * _a):
        return show(125 * _R**2 * (_R - _a) >= 48 * (_R + _a) ** 3)


@theorem
def tidal_pull_decreases_with_the_offset():
    """For 0 < s <= a < R: (R - s)/(R + s)^3 >= (R - a)/(R + a)^3, so the worst offset is a.
    Cross-multiplied: (R - s)(R + a)^3 >= (R - a)(R + s)^3."""
    s = unknown("s", above=0)
    with given(s <= _a, _a < _R):
        return show((_R - s) * (_R + _a) ** 3 >= (_R - _a) * (_R + s) ** 3)


@theorem
def centrifugal_is_absorbed():
    """With l^2 <= h2 and R >= 10 h2 / M: -(48/125) M/R^2 + h2/R^3 <= -M/(4 R^2).
    Multiply by R^3: -(48/125) M R + h2 <= -M R / 4, i.e. h2 <= (67/500) M R."""
    with given(_R * _M >= 10 * _h2):
        return show(_h2 <= exact("67/500") * _M * _R)


@theorem
def the_constants_fit():
    """48/125 - 1/4 = 67/500 and 10 >= 500/67, so b >= 10 h^2/M is enough."""
    return exact("48/125") - exact("1/4") == exact("67/500") and 10 * 67 >= 500


@theorem
def pair_share_of_angular_momentum():
    """r^2 (m_i m_j / r + c/(3a)) <= a (m_i m_j + c/3) for 0 < r <= a. Here c = m_k m. With
    m_i m_j + m_k m = P this is the bound r^2 K_pair-type term <= a P / 1 (c/3 <= c)."""
    q = unknown("q", above=0)  # m_i m_j
    c = unknown("c", above=0)  # m_k m
    with given(_r <= _a):
        return show(_r**2 * (q / _r + c / (3 * _a)) <= _a * (q + c / 3)) and show(_a * (q + c / 3) <= _a * (q + c))


@theorem
def cover_some_pair_is_within_a():
    """If all three distances exceed a = P/e then U < e. Here q1 q2 q3 are the three mass products."""
    q1 = unknown("q1", above=0)
    q2 = unknown("q2", above=0)
    q3 = unknown("q3", above=0)
    r1 = unknown("r1", above=0)
    r2 = unknown("r2", above=0)
    r3 = unknown("r3", above=0)
    with given(r1 > _a, r2 > _a, r3 > _a):
        return show(q1 / r1 + q2 / r2 + q3 / r3 < (q1 + q2 + q3) / _a)


@theorem
def two_pairs_within_a_bound_the_size():
    """If r_12 <= a and r_13 <= a then r_23 <= r_12 + r_13 <= 2a (triangle inequality)."""
    r12 = unknown("r12", above=0)
    r13 = unknown("r13", above=0)
    r23 = unknown("r23", above=0)
    with given(r12 <= _a, r13 <= _a, r23 <= r12 + r13):
        return show(r23 <= 2 * _a)


@theorem
def R_tracks_the_far_distance():
    """With r_ik within a of R (|R - r_ik| <= a) and size = r_ik >= size0, R >= size0 - a; and conversely
    R >= b gives r_ik >= b - a. Here only the linear step, for the far distance d."""
    d = unknown("d", above=0)
    with given(d - _R <= _a, _R - d <= _a):
        return show(_R >= d - _a) and show(d >= _R - _a)


@theorem
def radial_speed_cannot_stay_nonnegative():
    """R'' <= -k < 0 gives R'(t) <= R'(T) - k (t - T). At t - T > R'(T)/k this is negative."""
    k = unknown("kappa", above=0)
    v0 = unknown("v0", above=0)
    dt = unknown("dt", above=0)
    with given(dt * k > v0):
        return show(v0 - k * dt < 0)


@theorem
def rational_bound_for_h_squared():
    """(x + y)^2 <= 2 x^2 + 2 y^2, with x = |L| and y = sqrt(2 mu a P): h^2 nu^2 <= 2|L|^2 + 4 mu a P,
    a rational (no square root) number when L^2 and the masses are rational."""
    x = unknown("x", above=0)
    y = unknown("y", above=0)
    return show((x + y) ** 2 <= 2 * x**2 + 2 * y**2)


@theorem
def the_algebra_of_the_constants():
    return (
        tidal_pull_for_R_at_least_4a()
        and tidal_pull_decreases_with_the_offset()
        and centrifugal_is_absorbed()
        and the_constants_fit()
        and pair_share_of_angular_momentum()
        and cover_some_pair_is_within_a()
        and two_pairs_within_a_bound_the_size()
        and R_tracks_the_far_distance()
        and radial_speed_cannot_stay_nonnegative()
        and rational_bound_for_h_squared()
    )


# The steps not shown, each named.
@theorem
def jacobi_outer_equation():
    """J1: R'' = -(M/m)(m_i u_i + m_j u_j) . Rhat + l^2/R^3, with u_i = (x_k - x_i)/r_ik^3."""
    return sorry("Jacobi form of the outer equation and R'' = Rhat . R''vec + l^2/R^3 (J1)")


@theorem
def conservation_and_splitting():
    """J2: E and L conserved; K = K_pair + K_R and L = mu rho x rho' + nu R x R' in the centre-of-mass frame."""
    return sorry("conservation laws and the Jacobi splitting of K and L (J2)")


@theorem
def closed_cover_is_connected():
    """J3: a finite disjoint cover of a ray by closed sets has only one member that is not empty."""
    return sorry("connectedness of [T0, inf) (J3)")


@theorem
def concave_positive_nondecreasing():
    """J3: R'' < 0 and R > 0 on a ray give R' >= 0."""
    return sorry("if R' < 0 at one time, concavity gives R' <= -c < 0 after it, so R < 0 later (J3)")


@theorem
def matrix_is_pi_one():
    """J4: r_ij(t) and R(t) are computable reals uniformly in x, and 'real <= rational' is Pi_1."""
    return sorry("flow leaf gives boxes for all positions; q_n <= a + 2^-n for all n iff real <= a (J4)")


@theorem
def escape_two_quantifiers():
    """The equivalence, assembled from the checked algebra and the named steps above."""
    return (
        the_algebra_of_the_constants()
        and jacobi_outer_equation()
        and conservation_and_splitting()
        and closed_cover_is_connected()
        and concave_positive_nondecreasing()
        and matrix_is_pi_one()
    )
