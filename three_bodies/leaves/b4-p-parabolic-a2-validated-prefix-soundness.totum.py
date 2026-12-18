"""Lemma b4-p-parabolic-a2-validated-prefix-soundness.

Soundness of the validated prefix. The three named sorries of p1-certified-prefix.totum.py that
this leaf owns are

  r3  validated_step_existence_and_inclusion     (Picard-Lindelof box inclusion)
  r5  spatial_kustaanheimo_stiefel_identities    (KS algebra, spatial)
  r6  interval_newton_isolates_the_crossing_time (interval Newton)

r5 is fully machine-checked: the KS identities are polynomial and every one is run. r3 and r6
reduce, over a checked scalar core, to standard real analysis.

This pass names the one non-algebraic input they share. It is the completeness of the real
numbers (the least-upper-bound property). That single fact is this program's own named sorry, and
the companion .md derives from it, in full, Banach's fixed point theorem (r3) and the mean value
and intermediate value theorems. The derivation is a hand step: totum has no rule for a
supremum, and none for a limit of paths. The earlier pass named three gaps (Banach, MVT, IVT);
its written-out proofs of all three already used the supremum, so that pass changed the labels,
not the strength, and made the single assumed fact visible.

Since 2026-12-17, r6 is the shared copy of the interval Newton step: it calls
`interval_newton_isolates_the_crossing_time` of p1-certified-prefix-crossing-time, which is
section 3 of b4-f-foundations-validated-tracking (containment, halving, width to 0) with that
program's named textbook steps J2 (interval inclusion), J4 (mean value theorem) and J5
(intermediate value theorem), and p1-certified-prefix's checked uniqueness. So `--sorries` lists
completeness (for r3) and J2, J4, J5 of validated-tracking (for r6). This program is not in the
proof tree; J2, J4, J5 are tree steps of node F1 already. The scalar Newton steps below are the
same algebra as validated-tracking's, and r6 still calls them.

Why the three cannot be proved in totum (the precise obstruction; .md section 8). A @theorem's
claim is a quantifier-free comparison of polynomial/rational terms in named unknowns, shown by a
certificate -- a sum of products of nonnegative facts and squares (prover.py _shown and
_adds_up). IVT and MVT are existential ("there is a point xi"); totum has no rule that
produces a witness, so it cannot even state them. Banach needs the completeness of C([0,h],B);
ADR 25 records that the language has no words for a row of paths or a limit path, and the
language spec's Limits says it "cannot show ... that a row of paths has a path as its limit". And
each of the three FAILS over the ordered field Q (IVT: t^2 - 2; MVT: t^3 on [0,1], xi = 1/sqrt 3;
Banach: T(x) = (x + 2/x)/2 on [1,2] cap Q, fixed point sqrt 2), so none follows from the
algebraic fragment totum does have. The completeness of R is therefore exactly the irreducible
input: no tidying of r3 or r6 removes it, only a new totum proof rule.

Joins by reading, not checked by this program (see the .md, section 9):
- The derivation completeness -> {IVT, MVT, Banach} (.md section 7). Hand steps.
- The vector Picard map on C([0,h],B), the completeness of that space, and Banach's fixed point
  theorem. Only the scalar contraction arithmetic is checked here.
- The mean value theorem and the intermediate value theorem. Only the scalar interval
  containment arithmetic is checked here. For r6 they are validated-tracking's J4 and J5 (the
  same statements: g(v) - g(u) = g'(xi) (v - u) with xi between; a sign change of a continuous g
  gives a zero), and the enclosure g'(X) in [lo, hi] is its J2.
- That r6's g, g', lo, hi, c and t* are the letters of p1-certified-prefix-crossing-time's
  theorem (the same claim: a transversal crossing with g' >= lo > 0 on the step has one root,
  every Newton box contains it, and the boxes N(X) cap X halve and shrink to it).
- L(u) is the standard Stiefel-Scheifele KS matrix; that this is the transformation the
  regularised chart of p1-certified-prefix uses is a reading join. Its algebra is checked.
Sources: Picard-Lindelof, Banach, Gronwall, Moore interval analysis, Lohner AWA, Neumaier, the
mean value theorem, the intermediate value theorem, Levi-Civita and Kustaanheimo-Stiefel
regularisation: all textbook, NOT read. Nothing here rests on a paper. No float run is used.
"""

from totum import *

_crossing = use("p1-certified-prefix-crossing-time")

# --- r5. The spatial Kustaanheimo-Stiefel identities -------------------------------------------
u1, u2, u3, u4 = [unknown(s) for s in ("u1", "u2", "u3", "u4")]
w1, w2, w3, w4 = [unknown(s) for s in ("w1", "w2", "w3", "w4")]


def L(u):
    """The KS matrix of u = (u1,u2,u3,u4), Stiefel-Scheifele form."""
    a, b, c, d = u
    return ((a, -b, -c, d), (b, a, -d, -c), (c, d, a, b), (d, -c, b, -a))


def matvec(M, v):
    return tuple(sum(M[i][j] * v[j] for j in range(4)) for i in range(4))


def dot(a, b):
    return sum(a[i] * b[i] for i in range(4))


U = (u1, u2, u3, u4)
W = (w1, w2, w3, w4)


@theorem
def ks_position_components():
    """q = L(u) u has q1 = u1^2-u2^2-u3^2+u4^2, q2 = 2(u1u2-u3u4), q3 = 2(u1u3+u2u4)."""
    q = matvec(L(U), U)
    return (
        show(q[0] == u1**2 - u2**2 - u3**2 + u4**2)
        and show(q[1] == 2 * (u1 * u2 - u3 * u4))
        and show(q[2] == 2 * (u1 * u3 + u2 * u4))
    )


@theorem
def ks_constraint_vanishes():
    """The fourth component of L(u) u is identically zero: the KS constraint."""
    q = matvec(L(U), U)
    return show(q[3] == 0)


@theorem
def ks_radius_identity():
    """|q|^2 = (u.u)^2, so the physical radius is r = |q| = u.u."""
    q = matvec(L(U), U)
    return show(dot(q, q) == dot(U, U) ** 2)


@theorem
def ks_matrix_is_conformal():
    """L(u)^T L(u) = |u|^2 I: all sixteen entries."""
    M = L(U)
    n = dot(U, U)
    return all(show(dot(M[i], M[j]) == (n if i == j else 0)) for i in range(4) for j in range(4))


@theorem
def ks_isometry():
    """|L(u) w|^2 = |u|^2 |w|^2 for every w."""
    M = L(U)
    return show(dot(matvec(M, W), matvec(M, W)) == dot(U, U) * dot(W, W))


@theorem
def ks_symmetry():
    """For i = 1,2,3, (L(u) w)_i = (L(w) u)_i; on component 4 the two are opposite. So the
    cross terms of d/dtau (L(u)u) agree on components 1,2,3 and cancel on component 4."""
    return all(show(matvec(L(U), W)[i] == matvec(L(W), U)[i]) for i in range(3)) and show(
        matvec(L(U), W)[3] + matvec(L(W), U)[3] == 0
    )


@theorem
def ks_position_derivative():
    """With u' = w, d/dtau (L(u)u)_i = 2 (L(u) w)_i for i = 1,2,3, and the fourth component has
    zero derivative. So the physical velocity is v_i = (1/r) dq_i/dtau = (2/r)(L(u)u')_i,
    i = 1,2,3, with r = |u|^2."""
    Lw = matvec(L(U), W)
    d1 = 2 * u1 * w1 - 2 * u2 * w2 - 2 * u3 * w3 + 2 * u4 * w4
    d2 = 2 * (w1 * u2 + u1 * w2 - w3 * u4 - u3 * w4)
    d3 = 2 * (w1 * u3 + u1 * w3 + w2 * u4 + u2 * w4)
    d4 = (w4 * u1 + u4 * w1) - (w3 * u2 + u3 * w2) + (w2 * u3 + u2 * w3) - (w1 * u4 + u1 * w4)
    return (
        show(d1 == 2 * Lw[0]) and show(d2 == 2 * Lw[1]) and show(d3 == 2 * Lw[2]) and show(d4 == 0)
    )


@theorem
def spatial_kustaanheimo_stiefel_identities():
    """r5. The spatial KS identities: q = L(u) u (components 1,2,3), the constraint
    (L(u)u)_4 = 0, r = |u|^2, L^T L = |u|^2 I, |L(u) w|^2 = |u|^2 |w|^2, the symmetry of the
    bilinear form, and dq/dtau = 2 L(u) u' on components 1,2,3. All checked. That dt = r dtau
    is the definition of the fictitious time; r = |u|^2 is checked."""
    return (
        ks_position_components()
        and ks_constraint_vanishes()
        and ks_radius_identity()
        and ks_matrix_is_conformal()
        and ks_isometry()
        and ks_symmetry()
        and ks_position_derivative()
    )


# --- r3. Picard-Lindelof box inclusion ---------------------------------------------------------
Lp, Kp, tp, emKt = [unknown(s) for s in ("Lp", "Kp", "tp", "emKt")]
eps, rho, F, h = [unknown(s) for s in ("eps", "rho", "F", "h")]


@theorem
def picard_contraction_factor_is_below_one():
    """The weighted-sup-norm contraction factor (L/K)(1 - e^{-K t}) is below 1 when 0 <= L < K
    and 0 < e^{-K t} <= 1."""
    with given(Lp >= 0, Kp > Lp, tp >= 0, emKt > 0, emKt <= 1):
        return show((Lp / Kp) * (1 - emKt) < 1)


@theorem
def picard_contraction_factor_is_at_most_L_over_K():
    """The same factor is at most L/K."""
    with given(Lp >= 0, Kp > 0, tp >= 0, emKt > 0, emKt <= 1):
        return show((Lp / Kp) * (1 - emKt) <= Lp / Kp)


@theorem
def picard_box_inclusion_scalar():
    """eps + h F <= rho when h <= (rho - eps)/F, F > 0: the box test X + [0,h] f(B) in B."""
    with given(F > 0, rho > 0, h > 0, eps >= 0):  # noqa: SIM117
        with given(h <= (rho - eps) / F):
            return show(eps + h * F <= rho)


@theorem
def completeness_of_the_real_numbers():
    """The one non-algebraic input shared by r3 and r6: R is order-complete. Every nonempty
    subset of R that is bounded above has a least upper bound. totum has no rule for a
    supremum (the prover's claims are quantifier-free comparisons shown by certificates), so
    this is named, not proved; the .md derives IVT (7.1), MVT (7.2) and Banach (7.3) from it."""
    return sorry(
        "completeness of the real numbers: every nonempty set bounded above has a least upper bound"
    )


@theorem
def banach_fixed_point_theorem():
    """A contraction of a complete metric space into itself has exactly one fixed point.
    Derived from completeness_of_the_real_numbers (.md section 7.3) through the completeness of
    C([0,h],B); the derivation is a hand step, not checked here."""
    return completeness_of_the_real_numbers()


@theorem
def validated_step_existence_and_inclusion():
    """r3. With X + [0,h] f(B) in B, f Lipschitz on B, there is a unique solution on [0,h] from
    every start in X, and it stays in B. Reduces to the scalar contraction arithmetic and
    Banach's fixed point theorem."""
    return (
        picard_contraction_factor_is_below_one()
        and picard_contraction_factor_is_at_most_L_over_K()
        and picard_box_inclusion_scalar()
        and banach_fixed_point_theorem()
    )


# --- r6. The interval Newton operator ----------------------------------------------------------
lo, hi, s, c, d, gc, w = [unknown(s) for s in ("lo", "hi", "s", "c", "d", "gc", "w")]


@theorem
def newton_contains_the_root_right():
    """g(c) = s d with d = c - t* > 0 and lo <= s <= hi: t* lies in [c - g(c)/lo, c - g(c)/hi]."""
    with given(lo > 0, lo <= s, s <= hi, d > 0):
        return show(c - s * d / lo <= c - d) and show(c - d <= c - s * d / hi)


@theorem
def newton_contains_the_root_left():
    """The mirror case d < 0: t* lies in [c - g(c)/hi, c - g(c)/lo]."""
    with given(lo > 0, lo <= s, s <= hi, d < 0):
        return show(c - s * d / hi <= c - d) and show(c - d <= c - s * d / lo)


@theorem
def newton_intersection_halves():
    """g(c) > 0 puts every point of N(X) below c, so N(X) cap X lies in one half of X."""
    with given(lo > 0, hi > 0, gc > 0):
        return show(c - gc / lo < c) and show(c - gc / hi < c)


@theorem
def newton_width_contraction():
    """width(N(X)) = |g(c)| (hi - lo)/(lo hi) <= w (hi - lo)/(2 lo) when |g(c)| <= hi w/2."""
    with given(lo > 0, hi >= lo, w > 0, gc >= 0, gc <= hi * w / 2):
        return show(gc * (hi - lo) / (lo * hi) <= w * (hi - lo) / (2 * lo))


@theorem
def a_strictly_increasing_function_has_at_most_one_root():
    """g' >= m > 0 on [a,b]: two roots t1 < t2 give 0 = g(t2) - g(t1) >= m (t2 - t1) > 0."""
    m, t1, t2, g1, g2 = [unknown(s) for s in ("m", "t1", "t2", "g1", "g2")]
    with given(m > 0, t2 > t1, g1 == 0, g2 == 0):
        return show(not (g2 - g1 >= m * (t2 - t1)))


@theorem
def mean_value_theorem():
    """g(c) - g(t*) = g'(xi) (c - t*) for some xi between c and t*. Derived from
    completeness_of_the_real_numbers (.md section 7.2) through the extreme value theorem and
    Rolle's theorem; the derivation is a hand step."""
    return completeness_of_the_real_numbers()


@theorem
def intermediate_value_theorem():
    """g(a) < 0 < g(b) with g continuous gives a root in (a,b). Derived from
    completeness_of_the_real_numbers (.md section 7.1) as the supremum of {t : g < 0 on [a,t]};
    the derivation is a hand step."""
    return completeness_of_the_real_numbers()


@theorem
def interval_newton_isolates_the_crossing_time():
    """r6. Transversal crossing with g' >= m > 0: t* lies in N(X) = m(X) - g(m(X))/G'(X); if
    N(X) is inside int X the crossing is unique and interior; N(X) cap X halves each step.
    Reduces to the scalar containment arithmetic, the mean value theorem and the intermediate
    value theorem. Since 2026-12-17 the reduction is the shared one: the same-named theorem of
    p1-certified-prefix-crossing-time (validated-tracking section 3 with its J2, J4, J5, and
    p1-certified-prefix's checked uniqueness); the scalar steps of this program are kept."""
    return (
        newton_contains_the_root_right()
        and newton_contains_the_root_left()
        and newton_intersection_halves()
        and newton_width_contraction()
        and a_strictly_increasing_function_has_at_most_one_root()
        and _crossing.interval_newton_isolates_the_crossing_time()
    )
