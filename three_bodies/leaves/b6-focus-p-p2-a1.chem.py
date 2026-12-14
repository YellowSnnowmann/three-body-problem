"""Leaf b6-focus-p-p2-a1: the P2 equality child, direct attempt and its exact blocker.

Parent P: recognise a final zero-speed escape.  Child p2: at the actual crossing state
prove Delta = v - v* = 0, or prove zero-speed departure another way.

This program checks the exact arithmetic of the direct attempt and of the blocker.  It
proves no dynamical statement.  The analytic implication "Delta = 0 at an admissible
crossing gives a zero-speed escape" is p2-equality Theorem A/B and P1(a), conditional on
H16 (note 16, a hand proof under review); it is not reproved here and no program checks it.

Joins made by reading (no program checks them):
  (J-H16)  the critical speed v* exists, is unique and continuous, the turn set is
           (0, v*), the fast-escape set is (v*, vmax], and an unresolved shot has
           R -> infinity, R' -> 0.  Note 16; read only through the leaves.
  (J-P1)   P1(a): a crossing with g = v* - R' = 0 has the critical shot as its tail.
           p1-zero-speed-iff-gap-zero, read.
  (J-ID)   Delta = (F - Phi)/(S (v + v*)) with F = S w - 2K, Phi = F at v*.  This is an
           exact algebraic identity, checked below (section 1).
  (J-W)    |Phi| <= C_F/S^2, C_F = 32 sqrt(2) K a^2: Theorem 2(v) of
           r2-g5-p2-equality-as-exact-energy-integral, proved-conditional on H16 and the
           r1 tidal bounds.  It enters only as the bound of the threshold theorem below.
  (J-NF)   Phi = d_4/S^2 + d_6/S^3 + rho, |rho| <= C_1 S^(-7/2): NF_1, a named sorry in
           b4-x-integration-p2-equality and p-node.  Used only to state the finite-rung
           exclusion, never to certify equality.
  (J-H16-K) the note-16 family K requires inner energy <= -e0 < 0 and spin >= s_min > 0;
           the P definition of LEAF_B imposes neither at the crossing.  A hand reading.

Sources read for this file: p2-equality-is-stable-manifold.md; p1-zero-speed-iff-gap-
zero.md; p1-certified-prefix.md; p1-effective-section.md; CORE-c3-p2.md;
c3-p2-s2-l1-decidable-iff-computable-separation.md; r2-g5-p2-equality-as-exact-energy-
integral.md; b4-x-integration-p2-equality.md; b4-a-admission-p2-diophantine-exact.md;
b4-x-integration-p-node.md; b4-x-integration-fix-poq-assembly.md;
b4-a-admission-p2-separation-certificate.md; b4-a-admission-p3-limit-clearance-total.md.
Notes 15, 16, 132 and 182 were not read here; their content enters only as H16 and the
height statement, exactly as those leaves state them.  No float is used.
"""

from fractions import Fraction as Q

from chemlean import *

# ============================================================================ 1. the exact identity
#
# F(v) = S (v^2 + b2/S^2) - 2K is S times the outer Kepler energy at the section.
# F(v) - F(v*) = S (v^2 - v*^2) = S (v - v*)(v + v*).  Since S > 0 and v + v* > 0,
# Delta = v - v* is exactly the energy defect divided by S (v + v*).  This is the
# correct identity; the loose "Delta = D - Phi" is false as an identity but true as a
# sign rule.


@theorem
def delta_is_the_energy_defect_over_S_v_plus_vstar():
    """(F(v) - Phi)/(S (v + v*)) = v - v*.  Exact; hence sign(Delta) = sign(F - Phi)
    and {Delta = 0} = {F = Phi}."""
    S = unknown("S", above=0)
    v, vs = unknown("v"), unknown("vstar")
    b2, K = unknown("b2", above=0), unknown("K")
    F = S * (v**2 + b2 / S**2) - 2 * K
    Phi = S * (vs**2 + b2 / S**2) - 2 * K
    with given(v >= 0, vs > 0):
        return show((F - Phi) / (S * (v + vs)) == v - vs)


@theorem
def equality_is_the_outer_energy_at_the_critical_value():
    """The zero set: with v + v* > 0 and S > 0, F(v) - Phi = 0 iff v = v*."""
    S = unknown("S", above=0)
    v, vs = unknown("v"), unknown("vstar")
    b2, K = unknown("b2", above=0), unknown("K")
    F = S * (v**2 + b2 / S**2) - 2 * K
    Phi = S * (vs**2 + b2 / S**2) - 2 * K
    with given(v >= 0, vs > 0, F - Phi == 0):
        return show(v == vs)


# ==================================================================== 2. no open or bracket test
#
# Delta(d, v) = v - v*(d) is strictly increasing in v at fixed data d.  So every open
# speed interval around a point of Sigma contains a state with Delta > 0 and a state
# with Delta < 0.  No positive-width enclosure can certify equality.


@theorem
def an_open_speed_box_around_the_threshold_holds_both_signs():
    """For every v0 and every c > 0 the two states v0 +/- c/2 have opposite signs of
    Delta = v - v*.  Continuity of v* is not needed; only dDelta/dv = 1."""
    v0, c = unknown("v0"), unknown("c")
    with given(c > 0):
        return show((v0 + c / 2) - v0 > 0) and show((v0 - c / 2) - v0 < 0)


@theorem
def a_positive_width_bracket_holds_both_nonzero_sides():
    """A bracket vlo < v* < vhi of positive width holds a state below the graph, the graph
    point, and a state above it.  So a bracket never proves Delta = 0."""
    vlo, vs, vhi = unknown("vlo"), unknown("vstar"), unknown("vhi")
    with given(vlo < vs, vs < vhi):
        lo_mid = (vlo + vs) / 2
        hi_mid = (vs + vhi) / 2
        return show(vlo < lo_mid) and show(lo_mid < vs) and show(vs < hi_mid) and show(hi_mid < vhi)


@theorem
def no_uniform_positive_separation_near_the_threshold():
    """For every eps > 0 there is a state with 0 < |Delta| < eps.  A valid separation is
    pointwise; it can never be a positive constant near Sigma."""
    eps = unknown("eps", above=0)
    return show(eps / 2 > 0) and show(eps / 2 < eps)


@theorem
def a_value_below_the_bracket_radius_is_indistinguishable_from_zero():
    """Equality is a minimum of the nonnegative defect I = vinf^2 (r2-g5-p2 Theorem 1).
    A bracket of radius eps cannot separate I = 0 from I = eps/2 > 0."""
    eps = unknown("eps", above=0)
    return show(eps / 2 > 0) and show(eps / 2 < eps)


# ============================================================== 3. the exact rational semi-decision
#
# For a RATIONAL section state, F = S w - 2K = N/(b2 d q) with N a whole number.  N != 0
# gives the exact floor |F| >= 1/(b2 d q); above the threshold this beats the work bound
# |Phi| <= C_F/S^2 and proves Delta != 0 with its sign.  It never proves Delta = 0.


def numerator_N(a2, b2, n, d, p, q):
    return b2 * n * p - a2 * d * q


@theorem
def a_nonzero_whole_numerator_gives_the_exact_floor():
    """|N| >= 1 a whole number, so |F| = |N|/(b2 d q) >= 1/(b2 d q)."""
    N = unknown("N")
    b2, d, q = (unknown(x, above=0) for x in ("b2", "d", "q"))
    with given(abs(N) >= 1):
        return show(abs(N / (b2 * d * q)) >= 1 / (b2 * d * q))


@theorem
def the_floor_beats_the_work_bound_above_the_threshold():
    """1/(b2 d q) > C/S^2 exactly when S^2 > C b2 d q."""
    S = unknown("S", above=0)
    b2, d, q = (unknown(x, above=0) for x in ("b2", "d", "q"))
    C = unknown("C", above=0)
    with given(C * b2 * d * q < S**2):
        return show(1 / (b2 * d * q) > C / S**2)


@theorem
def off_the_locus_alone_does_not_reach_the_threshold():
    """Masses 1, 3, 2 (2K = 12), S = 1, w = 1: N = -11 != 0 yet S^2 = 1 <= 12,
    so the exact test is silent.  The threshold is a genuine extra hypothesis."""
    a2, b2, n, d, p, q = 12, 1, 1, 1, 1, 1
    N = numerator_N(a2, b2, n, d, p, q)
    return show(N == -11) and show(N != 0) and show(Q(n, d) ** 2 <= Q(a2, b2))


@theorem
def the_threshold_zero_test_needs_the_error_below_half_phi():
    """If phi > 0 is a separation value and |Delta - A| <= phi/3, then |A| < phi/2 iff
    Delta = 0; and if |Delta| >= phi then |A| >= 2 phi/3 > phi/2.  This is the exact
    arithmetic of c3-p2-s2-l1's zero test."""
    phi = unknown("phi", above=0)
    return show(phi / 3 < phi / 2) and show(phi - phi / 3 > phi / 2)


# ============================================================== 4. the first rung and its zero set
#
# d_4 has a nonempty zero set, and the first rung only excludes; it never certifies
# equality.  Values for the circular 1:3 binary (masses 1, 3, 2, a = 1, K = 6,
# mu = 3/4, m = 4): prefactor K mu/(2m) = 9/16, bracket 1 - 3 cos^2 i.


@theorem
def the_first_rung_coefficient_has_a_nonempty_zero_set():
    """d_4 = (9/16)(1 - 3 cos^2 i).  In the orbit plane cos^2 i = 0: d_4 = 9/16.
    At the magic angle cos^2 i = 1/3: d_4 = 0.  From the pole cos^2 i = 1:
    d_4 = -9/8.  So {d_4 = 0} is nonempty and no first-rung exclusion covers it."""
    prefactor = Q(6) * Q(3, 4) / (2 * Q(4))
    in_plane = prefactor * (1 - 3 * Q(0))
    magic = prefactor * (1 - 3 * Q(1, 3))
    pole = prefactor * (1 - 3 * Q(1))
    return (
        show(prefactor == Q(9, 16))
        and show(in_plane == Q(9, 16))
        and show(magic == 0)
        and show(pole == Q(-9, 8))
    )


@theorem
def the_first_rung_gives_a_linear_threshold_and_no_equality():
    """FR1: |Phi - d_4/S^2| <= C_5/S^3.  With d_4 != 0 the remainder is beaten only for
    S > C_5/|d_4|, and then Phi has the sign of d_4: Delta != 0.  This is an exclusion,
    never an equality.  The arithmetic is checked at S = 4, C_5 = 1, d_4 = 1."""
    S, C5, d4 = Q(4), Q(1), Q(1)
    return show(d4 / S**2 > C5 / S**3) and show(C5 / sqrt(S**5) < d4 / S**2) and show(C5 / d4 < S)


# ==================================================================== 5. the family margins
#
# H16's compact family contains only inner energy <= -e0 and spin >= s_min, both strict
# margins.  The P definition asks only that the other pair be bound and never hit.  A
# crossing state with inner spin 0 or inner energy 0 is outside K; H16 says nothing there.
# The arithmetic fact below is one line, and is stated to make the scoping explicit.


@theorem
def the_family_margins_are_strict():
    """s_min > 0 and e0 > 0 put the boundary values spin = 0 and energy = 0 outside K."""
    smin, e0 = unknown("s_min", above=0), unknown("e0", above=0)
    return show(smin > 0) and show(e0 > 0)


# Prints:
#
#     b6-focus-p-p2-a1: exact arithmetic of the P2 blocker checked; no equality certificate.
#
@main
def report():
    print("b6-focus-p-p2-a1: exact arithmetic of the P2 blocker checked; no equality certificate.")
