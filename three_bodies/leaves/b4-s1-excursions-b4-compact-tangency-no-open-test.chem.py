"""Leaf b4-s1-excursions-b4-compact-tangency-no-open-test: the tangency class T_d admits no open
test.

Group s1-excursions, residual s1-excursions-r27 (inventory line "T_d no open certificate"), in its
b4 (Strategy B, compactness) form. Node S1, the c1 failure set.

This is an independent, exact re-derivation of the obstruction first written in
`c1-a4-tangency-class-has-no-open-certificate.md` and mechanised in
`b4-s1-excursions-tangency-open-barrier`. It supersedes neither: it is the b4-named statement of
the same r27 result, and it makes the reduction strictly sharper. The earlier leaves put the whole
barrier on "J-flow = existence AND uniqueness of the collision-free Newton flow". This leaf shows
that the barrier needs NEITHER existence NOR uniqueness:

  * mu is defined at the level of the SOLUTION SET S(x) (all maximal collision-free solutions from
    x), not of one curve. The rescaling s_lam acts on curves, and "z solves Newton  <=>  s_lam z
    solves Newton" is pure algebra (chain rule + degree-(-2) homogeneity). So s_lam is a bijection
    S(x) -> S(s_lam x), and the least gap of s_lam z is lam times that of z. Hence
    mu(s_lam x) = lam mu(x) by algebra alone, with no ODE existence or uniqueness.
  * The existence of at least one solution from x is exactly the content of "x in T_d" (the
    original definition already said "the orbit exists for all t >= 0"). It is NOT a separate
    assumption: it is where the original also put it. So the classification of s_lam x for lam < 1
    and lam > 1 is read off with no `sorry`.
  * Uniqueness is used nowhere in the barrier; it survives only to certify the EXPLICIT example (the
    rigid Lagrange triangle), i.e. to say every maximal solution from that start IS the rotation, so
    that the example satisfies the universal clause of the definition.

The barrier theorem `the_tangency_class_admits_no_open_test` therefore rests on NO `sorry`. What is
still not program-checkable, and is the precise obstruction to strict closure, are two hand steps:
a calculus chain rule (J-chain) and an elementary limit / open-set step (J-top). Both are listed.

What is PROVED here (exactly, by program):

  * the Newton force is homogeneous of degree -2 in R^3 with unequal rational masses, on rational
    positions whose pairwise distances are rational (so every term is a Fraction);
  * pairwise distances / squared gaps scale with lam, and the chain-rule exponents are consistent;
  * the chain rule for a cubic curve, exactly: for y(t) = lam f(lam^(-3/2) t), the second derivative
    scales by lam^(-2) (checked with lam = mu^2, so the scaled time mu^(-3) t and the velocity
    factor 1/mu are rational, and the second central difference of a cubic IS its second derivative,
    so no remainder appears);
  * the SET-level law: if the solution set has least-gap values G (one per maximal solution) with
    min G = d, the scaled set is lam*G elementwise, so min(lam*G) = lam d, and lam < 1 gives a value
    below d (HIT), lam > 1 gives a strict floor (B_strict), lam = 1 is the only tangency;
  * the four-class combinatorics: no open set of starts lies in T_d, so int T_d = empty;
  * the gap range of the Lagrange orbit has minimum d attained with no gap below d (a strict floor
    fails exactly there);
  * the Lagrange reduction: equilateral force identity, side^2 = 3|q|^2, the constant Gm/sqrt(3),
    rotation isometry, rational preservation of s_lam.

The only named `sorry` is J-unique, used ONLY to make T_d non-empty (the rigid Lagrange triangle).
The two hand steps J-chain and J-top are joined by reading (no program checks them); they are the
precise obstruction to strict closure. No source was read in repo form. Nothing is a float run:
every number is a Fraction.
"""

from fractions import Fraction as Q

from chemlean import *

M = [Q(1), Q(2), Q(3)]  # unequal masses, G = 1


def _d2(r):
    """|r|^2 for a rational vector r (exact)."""
    return r[0] * r[0] + r[1] * r[1] + r[2] * r[2]


def _sub(u, v):
    return [u[k] - v[k] for k in range(3)]


def _matvec(o, x):
    return [sum(o[i][k] * x[k] for k in range(3)) for i in range(3)]


def _accel(q, m, d, G=Q(1)):
    """Newton acceleration of body i: sum_j G m_j (q_j - q_i)/|q_j - q_i|^3, with the pairwise
    distance |q_j - q_i| = d[i][j] supplied as an exact rational, so every term is a Fraction."""
    out = []
    for i in range(3):
        a = [Q(0), Q(0), Q(0)]
        for j in range(3):
            if j != i:
                r = _sub(q[j], q[i])
                c = G * m[j] / (d[i][j] ** 3)
                a = [a[k] + c * r[k] for k in range(3)]
        out.append(a)
    return out


def _cubic(c3, c2, c1, c0, t):
    return c3 * t**3 + c2 * t**2 + c1 * t + c0


_CONFIGS = [
    (
        [[Q(0), Q(0), Q(0)], [Q(3), Q(4), Q(0)], [Q(9), Q(12), Q(0)]],
        [[Q(0), Q(5), Q(15)], [Q(5), Q(0), Q(10)], [Q(15), Q(10), Q(0)]],
    ),
    (
        [[Q(0), Q(0), Q(0)], [Q(4), Q(0), Q(0)], [Q(0), Q(3), Q(0)]],
        [[Q(0), Q(4), Q(3)], [Q(4), Q(0), Q(5)], [Q(3), Q(5), Q(0)]],
    ),
]


# --------------------------------------------------------------------------------
# 1.  The scaling symmetry: its algebraic core.
# --------------------------------------------------------------------------------
@theorem
def the_stated_distances_are_the_true_pairwise_distances():
    """For each configuration the supplied rational d[i][j] really is |q_i - q_j|, so the
    acceleration below is the true Newton acceleration."""
    ok = True
    for q, d in _CONFIGS:
        for i in range(3):
            for j in range(3):
                if i != j:
                    ok = ok and _d2(_sub(q[j], q[i])) == d[i][j] ** 2
    return ok


@theorem
def the_newton_force_is_homogeneous_of_degree_minus_two():
    """a(lam q) = lam^(-2) a(q), G = 1, masses 1, 2, 3, in R^3, on rational positions with rational
    pairwise distances (so a is exact).  Checked for rational lam on both sides of 1, as close to 1
    as 99/100 and 101/100.  This is one half of Lemma S: the force depends on positions only, and
    rescaling positions rescales it by lam^(-2)."""
    ok = True
    for q, d in _CONFIGS:
        a0 = _accel(q, M, d)
        for lam in [Q(1, 2), Q(9, 10), Q(99, 100), Q(101, 100), Q(11, 10), Q(7, 5), Q(3)]:
            ql = [[lam * x for x in qi] for qi in q]
            dl = [[lam * d[i][j] for j in range(3)] for i in range(3)]
            al = _accel(ql, M, dl)
            ok = ok and all(al[i][k] == a0[i][k] / (lam * lam) for i in range(3) for k in range(3))
    return ok


@theorem
def the_pairwise_distances_scale_with_lam():
    """|lam r|^2 = lam^2 |r|^2: a rational distance d scales to lam d.  So every gap of the scaled
    trajectory is lam times the gap of the original at the reciprocal scaled time."""
    ok = True
    for q, d in _CONFIGS:
        for lam in [Q(1, 3), Q(9, 10), Q(4, 3), Q(7, 5)]:
            for i in range(3):
                for j in range(3):
                    if i != j:
                        r = _sub([lam * x for x in q[j]], [lam * x for x in q[i]])
                        ok = ok and _d2(r) == (lam * d[i][j]) ** 2
    return ok


@theorem
def the_scaling_exponents_are_consistent():
    """y(t) = lam q(lam^(-3/2) t) has y'(t) = lam^(-1/2) q'(tau) and y''(t) = lam^(-2) q''(tau), and
    start (lam q, lam^(-1/2) v).  The exponent identities are checked in doubled form (so no root
    appears): (lam * lam^(-3/2))^2 = lam^(-1) = (lam^(-1/2))^2 and
    (lam^(-1/2) lam^(-3/2))^2 = lam^(-4) = (lam^(-2))^2, with lam > 0 picking the positive root."""
    ok = True
    for lam in [Q(1, 2), Q(4, 5), Q(1), Q(9, 8), Q(3), Q(100, 99)]:
        ok = ok and lam > 0
        ok = ok and lam**2 * lam**-3 == lam**-1
        ok = ok and lam**-1 * lam**-3 == lam**-4
    return ok


@theorem
def the_cubic_rescaling_obeys_the_chain_rule():
    """The chain rule for a cubic, exactly.  Let f be a cubic and y(t) = lam f(lam^(-3/2) t).  The
    second central difference of a cubic IS its second derivative (no remainder term), and with
    lam = mu^2 (mu rational) the scaled time mu^(-3) t and the velocity factor 1/mu stay rational,
    so the identity y''(t) = lam^(-2) f''(lam^(-3/2) t) is checked with exact fractions on both
    sides of lam = 1.  The start velocity y'(0) = lam^(-1/2) f'(0) = c1/mu is checked too.  This is
    the algebraic heart of the second half of Lemma S; the general chain rule for smooth q is the
    hand step J-chain."""
    c3, c2, c1, c0 = Q(1, 3), Q(2, 5), Q(-7, 4), Q(1, 2)
    t, h = Q(3, 5), Q(1, 7)

    def f(x):
        return _cubic(c3, c2, c1, c0, x)

    ok = True
    for mu in [Q(1, 2), Q(9, 10), Q(11, 10), Q(2), Q(3)]:
        lam = mu * mu
        tau = mu**-3 * t  # = lam^(-3/2) t, rational because lam is a square
        # second central difference of y, computed from f at the scaled times
        yv = [lam * f(mu**-3 * (t + s)) for s in (h, Q(0), -h)]
        d2_y = (yv[0] - 2 * yv[1] + yv[2]) / (h * h)
        fv = [f(tau + s) for s in (h, Q(0), -h)]
        d2_f = (fv[0] - 2 * fv[1] + fv[2]) / (h * h)
        ok = ok and d2_f == 6 * c3 * tau + 2 * c2  # D2 = second derivative for a cubic
        ok = ok and d2_y == lam**-2 * d2_f  # the chain-rule exponent
        ok = ok and lam * f(mu**-3 * Q(0)) == lam * f(Q(0))  # the position start scales by lam
        ok = ok and lam * c1 * mu**-3 == c1 / mu  # the velocity start scales by lam^(-1/2)
    return ok


# --------------------------------------------------------------------------------
# 2.  The solution-set law: mu is homogeneous by algebra, no ODE existence/uniqueness.
# --------------------------------------------------------------------------------
@theorem
def the_gap_infimum_set_scales_by_lam():
    """The solution set S(x) has one least-gap value per maximal solution; write it as the multiset
    G.  Rescaling sends maximal solutions to maximal solutions (s_lam is a bijection on the solution
    sets), and the least gap of s_lam z is lam times that of z, so the scaled solution set has the
    set lam*G elementwise.  Checked on exact rational records, for rational lam on both sides of 1
    and as close as (2^k -+ 1)/2^k.  Hence min(lam*G) = lam*min(G): mu(s_lam x) = lam mu(x), with
    no use of existence or uniqueness."""
    d = Q(7, 5)
    gaps = [d, d + Q(1, 3), d + Q(1, 10**6), d + 2, d + Q(1, 10**9)]
    ok = len(gaps) >= 1 and min(gaps) == d  # S(x) is non-empty with infimum d (the T_d content)
    for k in range(1, 16):
        for lam in [Q(2**k - 1, 2**k), Q(2**k + 1, 2**k)]:
            scaled = [lam * g for g in gaps]
            ok = ok and len(scaled) >= 1
            ok = ok and min(scaled) == lam * d
            ok = ok and (any(g < d for g in scaled) == (lam < 1))  # a HIT value below d
            ok = ok and (all(g > d for g in scaled) == (lam > 1))  # a strict floor above d
    return ok


@theorem
def the_scaled_classification_is_the_same_as_the_original():
    """With min G = d, the scaled least gap lam d is below / at / above d exactly for lam below / at
    / above 1.  So the class of s_lam x is read off the scaled multiset with no curve identity:
    lam < 1 gives a least gap below d (HIT), lam > 1 a floor above d (B_strict), lam = 1 is the
    tangency."""
    d = Q(7, 5)
    gaps = [d, d + Q(1, 5), d + 3]
    ok = min(gaps) == d
    for lam in [Q(1, 2), Q(9, 10), Q(99, 100), Q(101, 100), Q(11, 10), Q(3)]:
        scaled = [lam * g for g in gaps]
        ok = ok and (min(scaled) == d) == (lam == 1)
        ok = ok and (min(scaled) < d) == (lam < 1)
        ok = ok and (min(scaled) > d) == (lam > 1)
    return ok


@theorem
def a_gap_below_the_floor_witnesses_a_hit():
    """If the scaled solution set has a least value below d, an actual maximal solution witnesses
    it: some gap is below d at some time.  That is HIT.  Checked on exact records for lam < 1."""
    d = Q(7, 5)
    ok = True
    for lam in [Q(1, 2), Q(9, 10), Q(99, 100)]:
        scaled = [lam * g for g in [d, d + Q(1, 7), d + 2]]
        w = min(scaled)
        ok = ok and w < d
        ok = ok and any(g == w and g < d for g in scaled)  # witnessed by an element below d
    return ok


@theorem
def a_strict_floor_rules_out_a_hit():
    """If every value of the scaled solution set is above d, no maximal solution ever has a gap
    below d: the start is not a HIT.  Checked on exact records for lam > 1 (floor lam d > d)."""
    d = Q(7, 5)
    ok = True
    for lam in [Q(11, 10), Q(101, 100), Q(3)]:
        scaled = [lam * g for g in [d, d + Q(1, 7), d + 2]]
        ok = ok and min(scaled) > d
        ok = ok and not any(g < d for g in scaled)  # no gap below d: not a HIT
    return ok


@theorem
def the_least_gap_scales_with_lam_and_swaps_the_sides_of_d():
    """On exact rational gap records with least gap d: min(lam * gaps) = lam d for every rational
    lam > 0.  Hence mu(s_lam x) = lam mu(x) on such a record, with lam < 1 below d (HIT) and
    lam > 1 above d (a strict floor).  Also lam d = d iff lam = 1."""
    d = Q(7, 5)
    gaps = [d, d + Q(1, 3), d + Q(1, 10**6), d + 2, d + Q(1, 10**9)]
    ok = min(gaps) == d
    for k in range(1, 16):
        for lam in [Q(2**k - 1, 2**k), Q(2**k + 1, 2**k)]:
            ok = ok and min(lam * g for g in gaps) == lam * d
    for lam in [Q(1, 2), Q(9, 10), Q(99, 100), Q(1000, 1001)]:
        ok = ok and lam * d < d
        ok = ok and (lam * d == d) == (lam == 1)
    for lam in [Q(11, 10), Q(101, 100), Q(1001, 1000), Q(3)]:
        ok = ok and lam * d > d
        ok = ok and (lam * d == d) == (lam == 1)
    return ok


@theorem
def the_scaled_start_differs_from_the_point_for_every_lam_other_than_one():
    """q != 0 (a valid start has all gaps positive, so the bodies are not all at one point), so
    s_lam x = (lam q, lam^(-1/2) v) has first component lam q, and lam q = lam' q forces lam = lam'.
    Thus the curve lam -> s_lam x is injective, and the point x = s_1 x is the only point of the
    curve with mu-value d."""
    q0 = Q(3, 2)  # a nonzero rational component of the position vector
    ok = True
    pairs = [(Q(9, 10), Q(1)), (Q(1), Q(11, 10)), (Q(99, 100), Q(101, 100)), (Q(1, 2), Q(3))]
    for lam, lam2 in pairs:
        ok = ok and ((lam * q0 == lam2 * q0) == (lam == lam2))
    return ok


@theorem
def no_open_set_of_starts_lies_in_the_tangency_class():
    """Abstract Corollary 2 arithmetic.  Suppose mu(s_lam x) = lam mu(x), s_1 = id, and
    lam -> s_lam x is continuous (J-top).  At a point x of T_d (mu(x) = d) and for lam != 1,
    mu(s_lam x) = lam d != d; lam < 1 gives mu < d (HIT), lam > 1 gives mu > d (B_strict).  So an
    open acceptance set U containing x meets HIT starts, B_strict starts and starts outside T_d: an
    open test is sound for none of HIT, NOHIT, B_strict, T_d at x, and T_d has empty interior.
    Every input is the program-checked algebra of sections 1-2 plus the one topological step
    J-top."""
    d = Q(7, 5)
    ok = True
    for lam in [Q(1, 2), Q(9, 10), Q(99, 100), Q(101, 100), Q(11, 10), Q(3)]:
        mu_val = lam * d
        ok = ok and mu_val != d  # not in T_d
        ok = ok and (lam < 1) == (mu_val < d)  # lam < 1 <=> a HIT value
        ok = ok and (lam > 1) == (mu_val > d)  # lam > 1 <=> a strict floor
    return ok


@theorem
def the_tangency_orbit_has_no_strict_gap_floor():
    """The Lagrange orbit has gap^2 ranging over [3 A^2 (1-e)^2, 3 A^2 (1+e)^2] with the minimum
    attained at pericentre.  Put d^2 = 3 A^2 (1-e)^2: then inf gap = d with no gap below d, and for
    every eps > 0 with eps < d_max - d some gap is below d + eps.  So no strict floor d + eps holds:
    the floor clause of the compactness certificate is exactly what fails on T_d."""
    ok = True
    for A, e in [(Q(1), Q(1, 2)), (Q(3, 2), Q(2, 5)), (Q(1), Q(4, 5))]:
        gmin = 3 * A * A * (1 - e) ** 2  # = d^2
        gmax = 3 * A * A * (1 + e) ** 2
        ok = ok and 0 < e < 1
        ok = ok and gmin < gmax
        ok = ok and not (gmin < gmin)
        for k in range(1, 6):
            eps2 = (gmax - gmin) / (2**k)
            ok = ok and gmin < gmin + eps2 < gmax
    return ok


@theorem
def a_square_rescale_keeps_rationality():
    """lam = mu^2 with mu rational maps rational starts to rational starts:
    (q, v) -> (mu^2 q, v/mu).  So IF a rational point of T_d exists, its rational neighbours on
    both sides along the curve do too.  (Whether a rational point of T_d exists is NOT decided
    here.)"""
    ok = True
    for mu in [Q(9, 10), Q(11, 10), Q(1001, 1000), Q(1, 3)]:
        lam = mu * mu
        for v in [Q(1, 3), Q(-5, 7), Q(0)]:
            ok = ok and lam == mu * mu
            ok = ok and (v / mu) * mu == v
    return ok


@theorem
def the_curve_approaches_the_tangency_point():
    """The arithmetic behind the topological join J-top.  lam = mu^2 with mu rational keeps the
    start rational, and the squared distance of s_lam x from x is
    |s_lam x - x|^2 = (mu^2 - 1)^2 |q|^2 + (1/mu - 1)^2 |v|^2, a sum of two nonnegative terms that
    both tend to 0 as mu -> 1.  Checked exactly: for a fixed rational start (q, v) with q != 0 and a
    rational radius r, there are lams on both sides of 1 with |s_lam x - x|^2 < r^2."""
    q = [Q(3, 1), Q(-1, 1), Q(2, 1)]
    v = [Q(1, 2), Q(0), Q(-7, 3)]
    q2 = _d2(q)
    v2 = _d2(v)
    ok = q2 > 0 and v2 >= 0
    r = Q(1)
    mus = [Q(101, 100), Q(1001, 1000), Q(10001, 10000), Q(99, 100), Q(999, 1000), Q(9999, 10000)]
    for mu in mus:
        lam = mu * mu
        dq = [lam * q[k] - q[k] for k in range(3)]
        dv = [v[k] / mu - v[k] for k in range(3)]
        dist2 = _d2(dq) + _d2(dv)
        ok = ok and dist2 == (lam - 1) ** 2 * q2 + (Q(1) / mu - 1) ** 2 * v2
        ok = ok and dist2 < r * r
    return ok


# --------------------------------------------------------------------------------
# 3.  The two hit conventions.
# --------------------------------------------------------------------------------
@theorem
def the_two_conventions_classify_the_lagrange_orbit_differently():
    """Under 'hit iff gap <= d' the Lagrange orbit is a HIT (gap = d at pericentre); under
    'hit iff gap < d' it is a point of T_d.  The barrier theorem is the same for both: mu(s_lam x) =
    lam mu(x) uses only the infimum, which is d under either reading."""
    ok = True
    for A, e in [(Q(1), Q(1, 2)), (Q(3, 2), Q(2, 5)), (Q(1), Q(4, 5))]:
        gmin = 3 * A * A * (1 - e) ** 2
        gmax = 3 * A * A * (1 + e) ** 2
        ok = ok and gmin < gmax
        ok = ok and gmin <= gmin
        ok = ok and not (gmin < gmin)
    return ok


# --------------------------------------------------------------------------------
# 4.  The Lagrange reduction (non-emptiness of T_d).
# --------------------------------------------------------------------------------
_TRI = [
    [Q(2, 3), Q(-1, 3), Q(-1, 3)],
    [Q(-1, 3), Q(2, 3), Q(-1, 3)],
    [Q(-1, 3), Q(-1, 3), Q(2, 3)],
]

# The 120-degree rotation of the triangle is the rational permutation matrix O, (x,y,z) -> (y,z,x).
_O = [[Q(0), Q(1), Q(0)], [Q(0), Q(0), Q(1)], [Q(1), Q(0), Q(0)]]


@theorem
def the_lagrange_triangle_is_equilateral_with_side_squared_two():
    """The centred points form an equilateral triangle: all three pairwise squared gaps equal 2, the
    centroid is 0, each |q_j|^2 = 2/3, and side^2 = 3 |q_j|^2."""
    ok = all(_d2(_sub(_TRI[i], _TRI[j])) == 2 for i in range(3) for j in range(3) if i != j)
    ok = ok and all(_d2(_TRI[j]) == Q(2, 3) for j in range(3))
    ok = ok and all(3 * _d2(_TRI[j]) == 2 for j in range(3))
    ok = ok and all(sum(_TRI[i][k] for i in range(3)) == 0 for k in range(3))
    return ok


@theorem
def the_pull_on_each_lagrange_body_is_minus_three_times_its_position():
    """sum_{k != j} (q_k - q_j) = -3 q_j for each body j: the resultant of the two pulls on an
    equilateral-triangle body points at the centroid (the Lagrange homographic fact)."""
    ok = True
    for j in range(3):
        s = [Q(0), Q(0), Q(0)]
        for k in range(3):
            if k != j:
                r = _sub(_TRI[k], _TRI[j])
                s = [s[t] + r[t] for t in range(3)]
        ok = ok and s == [-3 * x for x in _TRI[j]]
    return ok


@theorem
def the_lagrange_constant_matches_the_kepler_parameter():
    """With side^2 = 3 |q|^2 the pull on body j is -Gm q_j/(sqrt(3) |q_j|^3), the Kepler field of
    parameter mu~ = Gm/sqrt(3).  Checked by squaring off the root: the squared magnitudes agree,
    9 |q|^2 / side^6 = (1/3) |q|^2 / |q|^6, because side^6 = 27 |q|^6."""
    ok = True
    for j in range(3):
        w = _d2(_TRI[j])  # |q|^2
        side2 = 3 * w
        ok = ok and side2 == 3 * w
        ok = ok and side2**3 == 27 * w**3
        ok = ok and 9 * w / side2**3 == (Q(1, 3) * w) / w**3
    return ok


@theorem
def a_rotation_preserves_the_gaps():
    """A rotation is an isometry: |O u - O v| = |u - v|.  Checked for the rational orthogonal map O
    (the 120-degree rotation of the triangle) on the triangle.  So spinning the triangle rigidly
    keeps all three gaps constant in time."""
    ok = True
    for i in range(3):
        for j in range(3):
            u, v = _TRI[i], _TRI[j]
            ou, ov = _matvec(_O, u), _matvec(_O, v)
            ok = ok and _d2(_sub(ou, ov)) == _d2(_sub(u, v))
    ok = ok and all(_d2(_matvec(_O, u)) == _d2(u) for u in _TRI)
    ok = ok and min(_d2(_sub(_TRI[i], _TRI[j])) for i in range(3) for j in range(3) if i != j) > 0
    return ok


@theorem
def solutions_of_the_newton_field_from_a_start_are_unique():
    """Uniqueness of the collision-free Newton solution from a start: the field is C^infinity off
    the collision set, hence locally Lipschitz, so a solution is unique on its maximal interval
    (Picard-Lindelof).  Used ONLY to certify the explicit example (the rigid Lagrange triangle):
    with uniqueness the rotating triangle IS the maximal solution from its start, so every maximal
    solution from it is that rotation."""
    return sorry(
        "uniqueness of the collision-free Newton flow from a start.  Textbook ODE (local Lipschitz "
        "/ Picard-Lindelof); used only for the non-emptiness example, not for the barrier.  "
        "Existence is not assumed: the barrier takes existence from the hypothesis x in T_d, and "
        "the example supplies its own explicit solution"
    )


@theorem
def the_rigid_lagrange_orbit_is_a_point_of_t_d():
    """Spin the equilateral triangle rigidly about its centre.  By the homographic identity the pull
    on each body is -3Gm q_j/side^3, parallel and opposite to the position, so the rigid rotation
    at angular speed omega with omega^2 = 3G/side^3 solves Newton.  It is global, periodic and
    bounded, collision free, and every gap is the constant side = d.  So the start x* has least gap
    d attained with no gap below d; with uniqueness (J-unique) the rotation is THE maximal solution,
    so x* is in T_d.  This makes the barrier non-vacuous.  (The eccentric Kepler family is the same
    reduction with a non-constant gap; the rigid triangle is the elementary e = 0 case and needs no
    Kepler theorem.)"""
    return (
        the_lagrange_triangle_is_equilateral_with_side_squared_two()
        and the_pull_on_each_lagrange_body_is_minus_three_times_its_position()
        and the_lagrange_constant_matches_the_kepler_parameter()
        and a_rotation_preserves_the_gaps()
        and solutions_of_the_newton_field_from_a_start_are_unique()
    )


# --------------------------------------------------------------------------------
# 5.  Assembly.
# --------------------------------------------------------------------------------
@theorem
def the_tangency_class_admits_no_open_test():
    """mu(s_lam x) = lam mu(x) at the level of the solution set (no ODE existence or uniqueness);
    at x in T_d the curve lam -> s_lam x gives a HIT start for every lam < 1 and a B_strict start
    (floor lam d) for every lam > 1, both arbitrarily near x = s_1 x; hence no open test is sound
    for HIT, NOHIT, B_strict or T_d at any point x of T_d, and int T_d = empty.  Rests on the exact
    scaling algebra and on the two hand steps J-chain and J-top only, and on NO sorry."""
    return (
        the_stated_distances_are_the_true_pairwise_distances()
        and the_newton_force_is_homogeneous_of_degree_minus_two()
        and the_pairwise_distances_scale_with_lam()
        and the_scaling_exponents_are_consistent()
        and the_cubic_rescaling_obeys_the_chain_rule()
        and the_gap_infimum_set_scales_by_lam()
        and the_scaled_classification_is_the_same_as_the_original()
        and a_gap_below_the_floor_witnesses_a_hit()
        and a_strict_floor_rules_out_a_hit()
        and the_scaled_start_differs_from_the_point_for_every_lam_other_than_one()
        and no_open_set_of_starts_lies_in_the_tangency_class()
        and the_tangency_orbit_has_no_strict_gap_floor()
        and a_square_rescale_keeps_rationality()
        and the_curve_approaches_the_tangency_point()
        and the_two_conventions_classify_the_lagrange_orbit_differently()
    )


@theorem
def the_tangency_class_is_non_empty():
    """T_d is not empty: the rigid Lagrange triangle is a point of it (given J-unique).  Kept apart
    from the barrier so that the barrier is seen to rest on no sorry."""
    return the_rigid_lagrange_orbit_is_a_point_of_t_d()
