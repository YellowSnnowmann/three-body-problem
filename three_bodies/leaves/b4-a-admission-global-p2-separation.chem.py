"""Exact arithmetic behind b4-a-admission-global-p2-separation.md.

Serves node A (admission) joined to node P2 (exact equality at the escape
threshold), for the GLOBAL stable set on the section R = S, across every crossing.

The program checks the scalar algebra only. Every dynamical and computability
join is a named sorry or a hand join listed in the .md. Nothing here decides
whether a rational start lies on the global stable set (that is the hard core
c3); the program records the exact arithmetic of the two outcomes.

Checked here, as exact identities and inequalities:
  - F = S w - 2 K and eps = S E / K are scale-invariant / scale-homogeneous
    under the 3-body scaling r -> lam r; the threshold test is scale-free;
  - at the threshold speed the approximation threshold phi/2 separates Delta = 0
    from |Delta| >= phi when the error is phi/3 (the deciding test);
  - a search that stops at A > e gives phi = A - e > 0 with Delta >= phi;
  - F = S w - 2 K = N / (b d q); a nonzero integer N floors |F| at 1 / (b d q);
  - in the F = 0 case the leading outer energy vanishes, so the next term is
    order S^-2 (the second-order obligation N2);
  - F = 0 at a rational radial start needs 2 K S a rational square, and then a
    rational radial speed exists (the square case of the task);
  - a Lipschitz modulus L for v* in d turns a rational d-resolution e / L into an
    e resolution of Delta (join J6 used by the global equivalence).
Not checked (named sorries): H16, J5 to J9, the return-map reading GL, a7
enclosures, the analyticity AN, and the three mandatory open pieces N2, LATER and
the rational points of the pull-backs P^-k({Delta = 0}). No float run. No outside
source was read; the parabolic-manifold and Pila-Wilkie material is quoted only.
"""

from chemlean import *

# ---------------------------------------------------------------- scaling of the threshold


@theorem
def the_work_quantity_is_scale_invariant():
    """F = S w - 2 K, w = |V|^2.  Under r -> lam r the velocity scales by lam^(-1/2), so
    w -> w / lam and S -> lam S, giving F -> (lam S)(w/lam) - 2 K = S w - 2 K = F.
    The threshold condition Delta = 0 is scale-free: Z is closed under positive scaling."""
    S, w, K, lam = (unknown(x, above=0) for x in ("S", "w", "K", "lam"))
    return show((lam * S) * (w / lam) - 2 * K == S * w - 2 * K)


@theorem
def the_scaled_energy_is_scale_homogeneous():
    """E = w/2 - K/S.  Under r -> lam r: w -> w/lam, S -> lam S, so E -> E / lam.
    Hence eps = S E / K is invariant: (lam S)(E/lam)/K = S E / K."""
    S, w, K, lam = (unknown(x, above=0) for x in ("S", "w", "K", "lam"))
    E = w / 2 - K / S
    Ep = (w / lam) / 2 - K / (lam * S)
    return show(Ep == E / lam) and show((lam * S) * Ep / K == S * E / K)


# -------------------------------------------------- the deciding test (L1-glob steps B, C)


@theorem
def the_threshold_half_phi_separates_zero_from_phi_when_error_is_a_third():
    """|Delta - A| <= phi/3.  Delta = 0 gives |A| <= phi/3 < phi/2 (answer yes);
    Delta >= phi gives A >= 2 phi/3 > phi/2 (answer no).  So the test |A| < phi/2 decides."""
    d, a, p = unknown("Delta"), unknown("A"), unknown("phi")
    with given(p > 0, d - a <= p / 3, a - d <= p / 3, d >= p):
        return show(a >= 2 * p / 3) and show(2 * p / 3 > p / 2)


@theorem
def a_zero_delta_gives_a_small_approximation():
    d, a, p = unknown("Delta"), unknown("A"), unknown("phi")
    with given(p > 0, d == 0, d - a <= p / 3, a - d <= p / 3):
        return show(a <= p / 3) and show(0 - p / 3 <= a) and show(p / 3 < p / 2)


@theorem
def the_separation_value_taken_from_a_search_is_positive_and_below_delta():
    """The first n with |A_n| > 2^-n gives phi := |A_n| - 2^-n > 0 and Delta >= phi."""
    d, a, e = unknown("Delta"), unknown("A"), unknown("e")
    with given(e >= 0, d - a <= e, a - d <= e, a > e):
        phi = a - e
        return show(phi > 0) and show(d >= phi)


# -------------------------------------------------- the first-section Diophantine floor


@theorem
def a_nonzero_numerator_gives_a_floor():
    """F = S w - 2 K with S = n/d, w = p/q, 2 K = a/b is N/(b d q), N = b n p - a d q.
    A nonzero integer N floors |F| at 1/(b d q).  Holds for every data, symmetric or not."""
    n, d, p, q = (unknown(x, above=0) for x in ("n", "d", "p", "q"))
    a, b = unknown("a", above=0), unknown("b", above=0)
    return show((n / d) * (p / q) - a / b == (b * n * p - a * d * q) / (b * d * q))


@theorem
def the_floor_beats_the_work_bound_when_S_is_large_against_q():
    """Floor 1/(a q^2) versus the work bound C / S^2: with S >= k q and a C < k^2,
    C / S^2 < 1 / (a q^2).  So Delta != 0 for every such first-section state."""
    S, q, a, C, k = (unknown(x, above=0) for x in ("S", "q", "a", "C", "k"))
    with given(k * q <= S, a * C < k**2):
        return show(a * C * q**2 < S**2)


# ---------------------------------------------------------------- the F = 0 case (obligation N2)


@theorem
def at_F_zero_the_leading_outer_energy_vanishes():
    """F = S w - 2 K = 0 with w = 2 K / S gives E = w/2 - K/S = 0.  So the whole
    leading order is gone and the first surviving term is order S^-2: obligation N2."""
    S, K = unknown("S", above=0), unknown("K", above=0)
    w = 2 * K / S
    return show(w / 2 - K / S == 0) and show(S * w - 2 * K == 0)


@theorem
def the_square_case_gives_a_rational_radial_speed():
    """A rational radial start with F = 0 has w = v^2 = 2 K / S.  This is a rational
    square exactly when 2 K S is a rational square: if x^2 = 2 K S then v = x / S has
    v^2 = 2 K / S.  So the square case of the task is the F = 0 case, where the floor
    says nothing and the second-order term N2 is needed."""
    S, K, x = unknown("S", above=0), unknown("K", above=0), unknown("x", above=0)
    with given(x * x == 2 * K * S):
        v = x / S
        return show(v * v == 2 * K / S)


@theorem
def the_non_square_case_is_the_first_case_of_the_floor():
    """2 K S not a rational square means N != 0 for every rational section state, so the
    floor 1/(b d q) excludes Delta = 0 above the threshold.  Check: if 2 K S were a
    rational square x^2 then (x/S)^2 = 2 K / S would be a rational square speed."""
    S, K, x = unknown("S", above=0), unknown("K", above=0), unknown("x", above=0)
    with given(x * x == 2 * K * S):
        return show((x / S) * (x / S) == 2 * K / S)


# ---------------------------------------------------------------- the computable modulus (join J6)


@theorem
def a_lipschitz_modulus_turns_a_d_resolution_into_a_delta_resolution():
    """|v*(d) - v*(d')| <= L |d - d'| (H16(f), join J6).  If |d - d'| <= e / L then
    |Delta(v*)| <= e.  A rational d-resolution of the section data resolves Delta to any
    precision, uniformly, with no arithmetic of the crossing index.  This is J6's content."""
    L, dd, e = unknown("L", above=0), unknown("dd"), unknown("e", above=0)
    with given(dd >= 0, dd <= e / L):
        return show(L * dd <= e)


# ---------------------------------------------------------------- steps that are not shown


@theorem
def h16_and_the_return_map_reading():
    """H16 (note 16, hand proof under review): the compact inner family and the R'' bounds on
    the critical ascent, the single critical speed v*, its continuity (e) and its Lipschitz
    bound (f).  GL: every outward crossing of R = S that stays in the family is a C^1 section
    point, and the return map P is a local C^1 diffeomorphism where defined (Prop. E)."""
    return sorry("H16 (note 16, hand proof, needing review) and the return-map reading GL")


@theorem
def the_third_global_delta_is_computable_on_the_promise():
    """Delta_k(x0) = v_k - v*(d_k) is a computable real on the promise D_glob: x_k is a
    computable section point (a7 validated enclosures), v* is computable at rational d and
    Lipschitz in d (J6), so Delta_k is computable uniformly in (x0, k)."""
    return sorry("global k-indexed Delta computable on D_glob: J6 modulus plus a7 enclosures")


@theorem
def n2_the_second_order_coefficient_and_its_zero_set():
    """When 2 K S is a rational square (F = 0), Delta = 0 forces eps = c_2(d) S^-2 + O(S^-5/2)
    to vanish, c_2 the orbit-averaged quadrupole of the inner binary.  No uniform exclusion
    holds: the zero set of c_2 is codimension one on the inner family.  The formula for c_2
    and whether its rational points meet Delta = 0 is not derived here.  The non-square floor
    is only the first case; this is the second."""
    return sorry(
        "N2: the averaged quadrupole c_2(d), that Delta = 0 forces eps = c_2 S^-2 + O(S^-5/2), "
        "and the rational zero set of c_2 on the inner family"
    )


@theorem
def later_crossings_have_no_controlled_height():
    """At a crossing after the first the state is not rational and has no known height, so the
    floor of Theorem D cannot be run.  Note 132 (read in part) says only that small-height
    algebraic tuples are far from such states; it does not say Delta = 0 is impossible.  The
    pull-back P^-k({Delta = 0}) has rational points iff this equation has a rational solution;
    no effective height bound for F at the k-th crossing is known.  Mandatory, open."""
    return sorry(
        "LATER / pull-backs: rational points of P^-k({Delta = 0}) for k >= 1, i.e. an effective "
        "height bound for the k-th-crossing value of F in terms of k and the start"
    )


@theorem
def the_global_separation_equivalence_uses_j6_and_the_promise():
    """The global equivalence (Z_Q decidable iff a pointwise computable phi exists) is the
    k-indexed form of c3-p2-s2-l1 step B and step C, with Delta_k in place of Delta and the
    promise D_glob in place of D_sec.  Steps B and C use only that Delta_k is computable on the
    domain; the scalar arithmetic is checked above.  Rests on J6, a7 and the promise."""
    return sorry(
        "global equivalence of equality and separation: the k-indexed steps B and C over the "
        "promise D_glob, on J6 and a7"
    )
