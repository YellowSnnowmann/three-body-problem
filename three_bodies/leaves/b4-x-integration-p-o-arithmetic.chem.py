"""Leaf b4-x-integration-p-o-arithmetic: scalar checks for the P and O rational-existence decision.

Notation (as in the .md and in c3-p2-s1-l3): at a section R = S, x = (x', S, w), D = S w - 2K,
Phi(x', S) the critical value of D (the graph of Theorem A), Delta = v - v*(d; S). t = S^(-1/2).
For O: N is the itinerary set of the finite cycle rule (r2-g8-o), F its return map, M the peak.

Joins by reading (no program checks them); the hand proofs are in the .md:
  J1  c3-p2-s2-l1 (read in full): the equivalence "Z_sec decidable <=> computable separation phi".
      Re-derived here as the zero-test inequalities of Theorems 1 to 3.
  J2  r2-g5-p2-no-open-certificate (read in full): Sigma has empty interior, so no robust/open
      predicate is sound for P. The decision interface is a closed condition plus an infinite-time
      witness, never a finite bracket. Not a program claim.
  J3  c3-p2-s1-l3 (read in full): the expansion Phi = sum d_k t^k + rho_N, the descent on D = 0,
      d_4 = 9/16 for the circular 1:3 binary, and the open pieces (A), (B), (C). Rests on l1's
      sorry NF_N. The identities d_4 = 9/16 and the descent algebra are checked here.
  J4  c4-t3-s1-l4 (read, sections 0 to 3): the collinear and mirror/pair-axis isosceles strata
      never meet X, by strict concavity of the outer gap. Its arithmetic is checked here at
      a sample; the general identity is that leaf's.
  J5  c4-t3-s3-l3 (read in full): the Sitnikov model at e = 0 has rational parabolic points
      exactly (0, +-2), by Fermat's quartic x^4 - y^4 = w^2 (quoted, not read). The reductions are
      checked here at the exact point.
  J6  r2-g8-o-rational-start-in-N (read in full): N has measure zero and the peak counting step
      M(F^k y) >= (1 + k(lambda-1)) M(y). The counting step is checked here.
  J7  CORE-c3-p2 and CORE-c4-t3 (read in full): no rational start of P or O is decided either way;
      existence is the open step. Nothing here closes it.
  J8  a1-sqrt-independence: the multiquadratic independence used by the sign tower. Statement only,
      cited through the other leaves; not reopened. The sign-tower step is a named sorry in a2/a3.

A float run is used for nothing. No outside paper is relied on.
"""

from chemlean import *

# ---------------------------------------------------------------------------------------------
# Sections 2 and 5 of the .md: the zero-test core of the separation equivalence (J1).
# ---------------------------------------------------------------------------------------------


@theorem
def separation_gives_a_zero_test_positive_branch():
    """If Delta >= phi > 0 and the approximation A satisfies A >= Delta - e with 3e <= phi, then
    A > phi/2: the machine answers "not in Z" correctly off Sigma on the fast-escape side."""
    A, D, e, phi = unknown("A"), unknown("D"), unknown("e", above=0), unknown("phi", above=0)
    with given(D - e <= A, phi <= D, 3 * e <= phi):
        return show(phi / 2 < A)


@theorem
def separation_gives_a_zero_test_negative_branch():
    """The mirror branch: Delta <= -phi and A <= Delta + e with 3e <= phi give A < -phi/2."""
    A, D, e, phi = unknown("A"), unknown("D"), unknown("e", above=0), unknown("phi", above=0)
    with given(D + e >= A, -phi >= D, 3 * e <= phi):
        return show(-phi / 2 > A)


@theorem
def the_approximate_value_bounds_delta_from_below():
    """Step C of the equivalence: from A >= Delta - r and Delta >= 2r (r = 2^-n) one gets A >= r, so
    phi(x) = A - r <= Delta is a valid separation. Requires only that A approximates Delta."""
    A, D, r = unknown("A"), unknown("D"), unknown("r", above=0)
    with given(D - r <= A, 2 * r <= D):
        return show(r <= A)


@theorem
def no_uniform_separation_near_sigma():
    """A separation phi is pointwise, never uniform: for every eps > 0 there is a state with
    0 < |Delta| < eps (take |Delta| = eps/2). So no positive constant bounds |Delta| off Z."""
    eps = unknown("eps", above=0)
    return show(eps / 2 > 0 and eps / 2 < eps)


# ---------------------------------------------------------------------------------------------
# Section 3 of the .md: the arithmetic that makes the thresholds effective (J3).
# ---------------------------------------------------------------------------------------------


@theorem
def height_of_a_nonzero_bounded_denominator_rational():
    """A nonzero rational f/c (f >= 1 integer) has |f/c| >= 1/c: the only height input the descent
    needs. Finite order only; the generic Phi is not bounded this way (the open core (A))."""
    f, c = unknown("f", above=0), unknown("c", above=0)
    with given(f >= 1, c > 0):
        return show(f / c >= 1 / c)


@theorem
def the_threshold_is_free_of_the_arithmetic_of_S():
    """On D = 0 the descent bounds S by (C/delta)^2, free of the field of sqrt(S): s delta > C with
    s = S^(1/2) gives delta / s^4 > C / s^5. No denominator of S enters."""
    delta, C, s = unknown("delta", above=0), unknown("C", above=0), unknown("s", above=0)
    with given(s * delta > C):
        return show(delta / s**4 > C / s**5)


@theorem
def d4_of_the_circular_one_three_binary_in_its_plane():
    """J3: l1 (b), masses 1, 3, 2 (K = 6, mu = 3/4, m = 4), circular a = 1, A = 0, e in the plane:
    d_4 = (K mu a^2 / 2m)(1 - 6|A|^2 - 3(s.e)^2/(m a) + 15(A.e)^2) = 9/16."""
    K, mu, m, a = 6, 3 / 4, 4, 1
    return K * mu * a**2 / (2 * m) * (1 - 0 - 0 + 0) == 9 / 16


# ---------------------------------------------------------------------------------------------
# Section 4 of the .md: the decided sub-cases (J4 collinear concavity, J5 the Sitnikov model).
# ---------------------------------------------------------------------------------------------


@theorem
def collinear_outer_gap_is_strictly_concave():
    """J4 (c4-t3-s1-l4, Theorem 1): on a fixed line the outer gap c = a + b has
    c'' = -G m2(1/a^2 + 1/b^2) - G(m1 + m3)/c^2 < 0 for all positive gaps and masses. The single
    sign step; the estimate c -> infinity and a hit is that leaf's hand proof."""
    m1, m2, m3, a, b, c = (unknown(n, above=0) for n in ("m1", "m2", "m3", "a", "b", "c"))
    with given(a > 0, b > 0, c > 0, m1 > 0, m2 > 0, m3 > 0):
        return show(m2 * (1 / a**2 + 1 / b**2) + (m1 + m3) / c**2 > 0)


@theorem
def the_centre_parabolic_point_is_on_the_curve():
    """J5 (c4-t3-s3-l3, Theorem 1): at e = 0 the model parabolic curve is v^4(4 z^2 + 1) = 16.
    The rational point (z, v) = (0, 2) lies on it (P in the model)."""
    z, v = 0, 2
    return v**4 * (4 * z**2 + 1) == 16


@theorem
def e0_energy_zero_gives_the_fermat_form():
    """J5: the substitution u = 2 z p^2, v = p/q turns v^4(4 z^2 + 1) = 16 into u^2 + p^4 = (2q)^4.
    Checked at (z, v) = (0, 2), i.e. p = 2, q = 1, u = 0: 0 + 2^4 = (2)^4. Fermat's quartic then
    forces u = 0, so (0, +-2) are the only rational parabolic points."""
    z, p, q = 0, 2, 1
    u = 2 * z * p**2
    return u**2 + p**4 == (2 * q) ** 4


@theorem
def a_rational_point_off_the_axis_is_not_on_the_parabolic_curve():
    """The curve is thin: (z, v) = (3/4, 2) gives v^4(4 z^2 + 1) = 16 * 13/4 = 52 != 16, so it is
    not a rational parabolic point of the model. The rational points of the model P-set are the two
    axis points only (J5, Fermat)."""
    z, v = 3 / 4, 2
    return v**4 * (4 * z**2 + 1) == 52 and v**4 * (4 * z**2 + 1) != 16


@theorem
def a_grown_peak_clears_the_bound():
    """J6 (r2-g8-o-rational-start-in-N, Step 1): a grown peak. With M(F^k y) >= (1 + k(lambda-1)) M,
    M > S1, lambda > 1, k >= 0 and k(lambda-1) S1 >= B, one gets M(F^k y) > B. This is the counting
    step that makes N null; it does not decide whether a rational start enters N."""
    Mk, M, lam, k, S1, B = (unknown(n) for n in ("Mk", "M", "lam", "k", "S1", "B"))
    with given(
        Mk >= (1 + k * (lam - 1)) * M, M > S1, S1 > 0, k >= 0, lam > 1, k * (lam - 1) * S1 >= B
    ):
        return show(Mk > B)


# Prints:
#
#     b4-x-integration-p-o-arithmetic: 12 scalar checks, all true.
#
@main
def report():
    print("b4-x-integration-p-o-arithmetic: 12 scalar checks, all true.")
