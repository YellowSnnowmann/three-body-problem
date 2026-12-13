"""The tie on an arc: the rank criterion, the kernel criterion, and the null cone.

Leaf h4-k5-tie-complex-arc-no-witt.  The reality-parity leaf proves the tie
J_{N,-p}(x(t)) = J_{N,p}(x(t)) on an arc in the symmetric set by quoting join W
(Witt's theorem: equal Gram matrices with a nondegenerate span give an element of
O(3,C); and Zariski density).  This program locates exactly how much of that is
needed and where it stops.

Two independent algebraic facts are checked here.

  (I) THE RANK CRITERION.  For a tuple of vectors in K^3, the Gram kernel equals
      the linear-relation kernel if and only if the form is nondegenerate on the
      span of the tuple.  "The four vectors span K^3" is one way to make the span
      nondegenerate; it is not the only way, and over an ordered field it is not
      needed at all (the form is anisotropic, so every subspace is nondegenerate).

  (II) THE KERNEL CRITERION (the exact replacement for the naive Gram argument).
      Write a = (r,u,Y,V), b = (r,-u,Y,-V) = T a, so (S) says G_a = G_b.  A
      failed relation c (one with sum_i c_i a_i = 0 but sum_i c_i b_i != 0) is
      carried by the vector w = c_1 r + c_3 Y = -(c_2 u + c_4 V), which lies in
      span{r,Y} and in span{u,V}, so span{r,Y} n span{u,V} != 0; and that w is
      NULL (<w,w> = 0).  Hence ker phi_a = ker phi_b exactly when the two spans
      meet only at 0, and a failure forces a null vector.  This is where the
      naive argument fails, and the failure is confined to the null cone.

Theorems below:

  1. (S) is exactly the statement that (r,u,Y,V) and (r,-u,Y,-V) have equal Gram
     matrices (both directions).
  2. The b-image of a relation: if sum_i c_i a_i = 0 then sum_i c_i b_i =
     2(c_1 r + c_3 Y).  So c is in ker phi_a but not ker phi_b exactly when
     w = c_1 r + c_3 Y is nonzero.
  3. A failed relation is null: with the same hypotheses <w,u> = <w,V> = <w,w> = 0.
     So w is a nonzero null vector in span{r,Y} n span{u,V}.
  4. The corner-type arc r = Y = e1, u = V = (0,s,0): the span is nondegenerate and
     the isometry g = diag(1,-1,1) carries a to b, so "spans R^3" is strictly
     stronger than necessary.
  5. The spanning Sigma arc (rank exactly 3).
  6. A complex-orthogonal matrix preserves the complex bilinear form.
  7. A null-cone example: r = (1,i,1), Y = e3, u = V = (1,i,0).  r, Y are non-null,
     u, V are null, the spans meet in the null line C(1,i,0), and the relation
     r - u - Y = 0 has b-image 2(1,i,0) != 0, so no isometry exists.  This is the
     boundary, and it is where the four-vector data has two null generators.
  8. A boundary arc r(t) = (t, i t, 0), Y = e3, u = V = 0: real at t = 0, degenerate
     span over C(t); but here T x = x, so the tie holds trivially and the isometry
     is g = id.  The example shows the isometry fails, NOT that the tie is at risk.
  9. The second null-cone type, over a non-real field: r = Y = (1,i,0) NONZERO and
     isotropic, u = (1,i,1), V = (1,i,-1).  Both span types occur, the relation
     2r - u - V = 0 has b-image 4r != 0, and r, Y are null but NOT zero.  This is why
     Theorem 4 concludes "r, Y null" and the stronger "r = Y = 0 as vectors" only holds
     over a formally real field.  Throughout, r and Y are the vectors; the clock's scalars
     are their moduli |r| and |Y|, and J is defined only where both are nonzero.

Joins by reading, not checked here: the object J and G1 are taken as defined by
notes 122 sec 1-2, 124 sec 1, 126 sec 1 (an imported definition, not a claim); the
frequency-swap lemma and the T-evenness / O(3)-invariance of J are PROVED in the
sibling leaves h4-k5-tie-frequency-swap and h4-k5-tie-clock-t-even-intrinsic and
are cited, not re-proved.  The one order-theoretic step (a sum of squares in a
formally real field vanishes only if each term does) and the dimension count that
turns "no relation-kernel failure" into the exact criterion are hand steps.

Complex numbers are pairs (re, im); the complex bilinear form on C^3 is sum_i a_i b_i
with no conjugation.
"""

from chemlean import *


def dot(a, b):
    """The bilinear form on 3-vectors; real vectors are triples of reals."""
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def det3(a, b, c):
    """Determinant of the 3x3 matrix with rows a, b, c."""
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def cmul(x, y):
    """Product of complex numbers written as pairs (re, im)."""
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def cadd(x, y):
    """Sum of complex numbers written as pairs (re, im)."""
    return (x[0] + y[0], x[1] + y[1])


def cneg(x):
    """Negation of a complex number written as a pair (re, im)."""
    return (0 - x[0], 0 - x[1])


def csub(x, y):
    """Difference of complex numbers written as pairs (re, im)."""
    return (x[0] - y[0], x[1] - y[1])


def cbil(a, b):
    """The complex bilinear form on C^3, entries as complex pairs."""
    s = (0, 0)
    for i in range(3):
        s = cadd(s, cmul(a[i], b[i]))
    return s


def mirror_g(v):
    """The reflection diag(1,-1,1) on a 3-vector."""
    return (v[0], 0 - v[1], v[2])


def tuples_of(v):
    """The four state vectors from the twelve scalars of the dictionaries."""
    r = (v["rx"], v["ry"], v["rz"])
    u = (v["ux"], v["uy"], v["uz"])
    Y = (v["Xx"], v["Xy"], v["Xz"])
    V = (v["Vx"], v["Vy"], v["Vz"])
    return r, u, Y, V


@theorem
def sigma_conditions_are_equal_gram_matrices():
    """The tuple b = (r, -u, Y, -V) has the same Gram matrix as a = (r, u, Y, V)
    exactly when the four cross terms of (S) vanish.

    Forward: given (S), every entry <a_i,a_j> = <b_i,b_j>.
    Converse: the equal entries <a_i,a_j> = <b_i,b_j> for the four cross pairs
    are 2*(the cross term) = 0, so each cross term of (S) is zero."""
    names = ["rx", "ry", "rz", "ux", "uy", "uz", "Xx", "Xy", "Xz", "Vx", "Vy", "Vz"]
    v = {n: unknown(n) for n in names}
    r, u, Y, V = tuples_of(v)
    a = [r, u, Y, V]
    b = [r, (0 - u[0], 0 - u[1], 0 - u[2]), Y, (0 - V[0], 0 - V[1], 0 - V[2])]

    ok = True
    with given(dot(r, u) == 0, dot(Y, u) == 0, dot(V, r) == 0, dot(Y, V) == 0):
        for i in range(4):
            for j in range(4):
                ok = ok and show(dot(a[i], a[j]) == dot(b[i], b[j]))

    with given(
        dot(a[0], a[1]) == dot(b[0], b[1]),
        dot(a[2], a[1]) == dot(b[2], b[1]),
        dot(a[3], a[0]) == dot(b[3], b[0]),
        dot(a[2], a[3]) == dot(b[2], b[3]),
    ):
        ok = ok and show(dot(r, u) == 0)
        ok = ok and show(dot(Y, u) == 0)
        ok = ok and show(dot(V, r) == 0)
        ok = ok and show(dot(Y, V) == 0)
    return ok


@theorem
def a_relation_maps_to_twice_the_intersection_vector():
    """If a = (r,u,Y,V) and b = (r,-u,Y,-V) have equal Gram matrices (so (S)
    holds) and c is a relation of a (sum_i c_i a_i = 0), then the b-image of c is

        sum_i c_i b_i  =  2 w,      w = c_1 r + c_3 Y = -(c_2 u + c_4 V),

    componentwise.  Hence c lies in ker phi_a but not in ker phi_b exactly when
    w != 0, and the assignment phi_a(c) |-> phi_b(c) is well defined exactly when
    every relation of a has w = 0."""
    names = ["rx", "ry", "rz", "ux", "uy", "uz", "Xx", "Xy", "Xz", "Vx", "Vy", "Vz"]
    v = {n: unknown(n) for n in names}
    r, u, Y, V = tuples_of(v)
    a = [r, u, Y, V]
    b = [r, (0 - u[0], 0 - u[1], 0 - u[2]), Y, (0 - V[0], 0 - V[1], 0 - V[2])]
    c0, c1, c2, c3 = (unknown(n) for n in ("c0", "c1", "c2", "c3"))
    c = [c0, c1, c2, c3]
    comb = tuple(sum(c[i] * a[i][k] for i in range(4)) for k in range(3))
    bcomb = tuple(sum(c[i] * b[i][k] for i in range(4)) for k in range(3))
    w = (c0 * r[0] + c2 * Y[0], c0 * r[1] + c2 * Y[1], c0 * r[2] + c2 * Y[2])
    with given(
        dot(r, u) == 0,
        dot(Y, u) == 0,
        dot(V, r) == 0,
        dot(Y, V) == 0,
        comb[0] == 0,
        comb[1] == 0,
        comb[2] == 0,
    ):
        ok = True
        for k in range(3):
            ok = ok and show(bcomb[k] == 2 * w[k])
        return ok


@theorem
def a_failed_relation_is_a_null_vector_in_the_span_intersection():
    """With the same hypotheses as the previous theorem, the vector
    w = c_1 r + c_3 Y satisfies <w,u> = <w,V> = <w,w> = 0.  So a nonzero w is a
    NULL vector that lies both in span{r,Y} and in span{u,V}: the failure of the
    naive Gram argument lives on the null cone, and the two spans meet."""
    names = ["rx", "ry", "rz", "ux", "uy", "uz", "Xx", "Xy", "Xz", "Vx", "Vy", "Vz"]
    v = {n: unknown(n) for n in names}
    r, u, Y, V = tuples_of(v)
    a = [r, u, Y, V]
    c0, c1, c2, c3 = (unknown(n) for n in ("c0", "c1", "c2", "c3"))
    c = [c0, c1, c2, c3]
    comb = tuple(sum(c[i] * a[i][k] for i in range(4)) for k in range(3))
    w = (c0 * r[0] + c2 * Y[0], c0 * r[1] + c2 * Y[1], c0 * r[2] + c2 * Y[2])
    with given(
        dot(r, u) == 0,
        dot(Y, u) == 0,
        dot(V, r) == 0,
        dot(Y, V) == 0,
        comb[0] == 0,
        comb[1] == 0,
        comb[2] == 0,
    ):
        ok = show(dot(w, u) == 0)
        ok = ok and show(dot(w, V) == 0)
        ok = ok and show(dot(w, w) == 0)
        return ok


@theorem
def nondegenerate_span_is_the_exact_hypothesis():
    """A corner-type arc: r = Y = e1, u = V = (0,s,0) with s != 0.

    The four vectors do NOT span 3 dimensions (det(r,u,Y) = 0), so the first
    attempt's hypothesis "the constant point spans R^3" fails.  Yet the span
    span{e1,e2} is nondegenerate (the 2x2 Gram minor on r,u is s^2 != 0), the
    4x4 Gram matrix has rank 2 with rows r = Y and u = V, the isometry
    g = diag(1,-1,1) in O(3) carries a = (r,u,Y,V) to b = (r,-u,Y,-V), and the
    only relations (r - Y = 0 and u - V = 0) have w = 0.  So the correct hypothesis
    is nondegeneracy of the span, not spanning R^3."""
    s = unknown("s")
    r = (1, 0, 0)
    u = (0, s, 0)
    Y = (1, 0, 0)
    V = (0, s, 0)
    a = [r, u, Y, V]
    b = [r, (0, -s, 0), Y, (0, -s, 0)]
    with given(s != 0):
        # Not spanning: the only 3x3 minor available (rows r,u,Y) vanishes.
        ok = show(det3(r, u, Y) == 0)
        # Span nondegenerate: the 2x2 Gram minor on r, u is s^2 != 0.
        ok = ok and show(dot(r, r) * dot(u, u) - dot(r, u) * dot(r, u) == s * s)
        ok = ok and show(s * s != 0)
        # Equal Gram matrices (the (S) cross terms vanish).
        for i in range(4):
            for j in range(4):
                ok = ok and show(dot(a[i], a[j]) == dot(b[i], b[j]))
        # Rank 2: the rows/columns for r and Y coincide, and for u and V coincide.
        for j in range(4):
            ok = ok and show(dot(r, a[j]) == dot(Y, a[j]))
            ok = ok and show(dot(u, a[j]) == dot(V, a[j]))
        # The isometry g = diag(1,-1,1) carries a to b.
        for i in range(4):
            ok = ok and show(mirror_g(a[i]) == b[i])
        # g is in O(3): it preserves the form on all pairs.
        for i in range(4):
            for j in range(4):
                ok = ok and show(dot(mirror_g(a[i]), mirror_g(a[j])) == dot(a[i], a[j]))
        # The relations r - Y = 0 and u - V = 0 have w = 0, so the kernel is clean.
        ok = ok and show(dot(r, r) - dot(Y, r) == 0)
        ok = ok and show(dot(u, u) - dot(V, u) == 0)
        return ok


@theorem
def parametric_sigma_arc_rank_computation():
    """A parametric Sigma arc r = e1, u = (0,s,0), Y = e3, V = (0,s,0), s != 0.

    Here the four vectors DO span (det(r,u,Y) = s != 0); the 4x4 Gram matrix has
    rank exactly 3, its kernel is the single relation u - V = 0, and that relation
    is carried to the T-tuple (its w = 0).  This is the spanning case of the rank
    criterion."""
    s = unknown("s")
    r = (1, 0, 0)
    u = (0, s, 0)
    Y = (0, 0, 1)
    V = (0, s, 0)
    a = [r, u, Y, V]
    b = [r, (0, -s, 0), Y, (0, -s, 0)]
    with given(s != 0):
        ok = show(det3(r, u, Y) == s)
        ok = ok and show(det3(r, u, Y) != 0)
        for i in range(4):
            for j in range(4):
                ok = ok and show(dot(a[i], a[j]) == dot(b[i], b[j]))
        gram_ruy = det3(
            (dot(r, r), dot(r, u), dot(r, Y)),
            (dot(u, r), dot(u, u), dot(u, Y)),
            (dot(Y, r), dot(Y, u), dot(Y, Y)),
        )
        ok = ok and show(gram_ruy == s * s)
        for j in range(4):
            ok = ok and show(dot(u, a[j]) == dot(V, a[j]))
        rel_a = (u[0] - V[0], u[1] - V[1], u[2] - V[2])
        rel_b = (b[1][0] - b[3][0], b[1][1] - b[3][1], b[1][2] - b[3][2])
        ok = ok and show(rel_a == (0, 0, 0))
        ok = ok and show(rel_b == (0, 0, 0))
        # The relation u - V = 0 has w = c_1 r + c_3 Y = 0.
        ok = ok and show(0 * r[0] + 0 * Y[0] == 0)
        return ok


@theorem
def concrete_complex_orthogonal_preserves_inner_product():
    """A concrete complex-orthogonal 3x3 matrix preserves <x,y> for complex x, y.

    The columns are v = (5/3, 4i/3, 0), w = (-4i/3, 5/3, 0), e3; v.v = w.w = 1 and
    v.w = 0 because 25/9 - 16/9 = 1.  O(3,C) fixes the inner products, which is what
    makes the O(3)-invariance base-change from a real field to a field with i with
    no Zariski-density theorem."""
    P = [
        [(5 / 3, 0), (0, -4 / 3), (0, 0)],
        [(0, 4 / 3), (5 / 3, 0), (0, 0)],
        [(0, 0), (0, 0), (1, 0)],
    ]
    ok = True
    for i in range(3):
        for j in range(3):
            target = (1, 0) if i == j else (0, 0)
            ok = ok and show(cbil(P[i], P[j]) == target)
    x = tuple((unknown(f"xx{i}"), unknown(f"xi{i}")) for i in range(3))
    y = tuple((unknown(f"yx{i}"), unknown(f"yi{i}")) for i in range(3))
    px = tuple(cbil(P[i], x) for i in range(3))
    py = tuple(cbil(P[i], y) for i in range(3))
    lhs = cbil(px, py)
    rhs = cbil(x, y)
    return ok and show(lhs[0] == rhs[0]) and show(lhs[1] == rhs[1])


@theorem
def null_cone_example_has_a_null_generator():
    """The boundary: r = (1,i,1), Y = e3, u = V = (1,i,0).

    (S) holds; r and Y are non-null (r.r = 1, Y.Y = 1); u and V are NULL
    (u.u = 1 + i^2 = 0, V.V = 0); the span span{r,Y} = span{r,Y} meets
    span{u,V} = span{(1,i,0)} in the null line C(1,i,0), since (1,i,0) = r - Y.
    The relation r - u - Y = 0 is in ker phi_a but its b-image is
    r + u - Y = 2(1,i,0) != 0, so no g in O(3,C) can have g r = r, g u = -u, g Y = Y.
    This is the honest boundary of the isometry route, and it carries a null
    generator (in fact two, u and V)."""
    Z = (0, 0)
    one = (1, 0)
    ii = (0, 1)
    r = (one, ii, one)  # (1, i, 1)
    u = (one, ii, Z)  # (1, i, 0)
    Y = (Z, Z, one)  # e3
    V = (one, ii, Z)  # (1, i, 0)
    # (S): the four cross terms vanish.
    ok = show(cbil(r, u) == Z)
    ok = ok and show(cbil(Y, u) == Z)
    ok = ok and show(cbil(V, r) == Z)
    ok = ok and show(cbil(Y, V) == Z)
    # r and Y are non-null; u and V are null.
    ok = ok and show(cbil(r, r) == one)
    ok = ok and show(cbil(Y, Y) == one)
    ok = ok and show(cbil(u, u) == Z)
    ok = ok and show(cbil(V, V) == Z)
    # The intersection: (1,i,0) = r - Y lies in both spans.
    ok = ok and show(csub(r[0], Y[0]) == u[0])
    ok = ok and show(csub(r[1], Y[1]) == u[1])
    ok = ok and show(csub(r[2], Y[2]) == u[2])
    ok = ok and show(u[0] != Z)
    # The relation c = (1,-1,-1,0): a-combination zero, b-image 2(1,i,0) != 0.
    a_comb0 = csub(csub(r[0], u[0]), Y[0])
    b_comb0 = csub(cadd(r[0], u[0]), Y[0])
    ok = ok and show(a_comb0 == Z)
    ok = ok and show(b_comb0 == cadd(u[0], u[0]))
    ok = ok and show(b_comb0 != Z)
    return ok


@theorem
def null_cone_second_type_r_and_Y_isotropic_nonzero():
    """The second null-cone type, over a non-real field: r and Y are NONZERO
    isotropic vectors, so the correct conclusion of Theorem 4 is "r and Y are
    null", NOT "r = Y = 0" (that stronger form holds only over a formally real
    field).

    Take r = Y = w = (1,i,0), u = (1,i,1), V = (1,i,-1).  Then (S) holds;
    r and Y are null and nonzero; u and V are non-null; the span{u,V} is
    2-dimensional and span{r,Y} = span{w} is 1-dimensional, with
    w = (u + V)/2 in both.  The relation 2r - u - V = 0 has b-image
    2r + u + V = 4r != 0, so this is a genuine kernel failure whose two null
    generators are r and Y, both nonzero.  Over R this cannot happen (a real
    null vector is 0), which is why the dimensional analysis of Theorem 4
    yields "r = Y = 0 as vectors" only there."""
    Z = (0, 0)
    one = (1, 0)
    ii = (0, 1)
    r = (one, ii, Z)  # (1, i, 0)
    u = (one, ii, one)  # (1, i, 1)
    Y = (one, ii, Z)  # (1, i, 0), equal to r
    V = (one, ii, (0 - 1, 0))  # (1, i, -1)
    # (S): the four cross terms vanish.
    ok = show(cbil(r, u) == Z)
    ok = ok and show(cbil(Y, u) == Z)
    ok = ok and show(cbil(V, r) == Z)
    ok = ok and show(cbil(Y, V) == Z)
    # r, Y are null and nonzero; u, V are non-null.
    ok = ok and show(cbil(r, r) == Z)
    ok = ok and show(cbil(Y, Y) == Z)
    ok = ok and show(r[0] != Z)
    ok = ok and show(cbil(u, u) == one)
    ok = ok and show(cbil(V, V) == one)
    # span{u,V} is 2-dimensional: u - V = 2 e3 != 0.
    ok = ok and show(csub(u[2], V[2]) == (2, 0))
    ok = ok and show(Z != (2, 0))
    # w = 2r = u + V lies in both spans; the relation 2r - u - V = 0.
    two_r = tuple((2 * x[0], 2 * x[1]) for x in r)
    four_r = tuple((4 * x[0], 4 * x[1]) for x in r)
    for k in range(3):
        ok = ok and show(cadd(u[k], V[k]) == two_r[k])
        ok = ok and show(csub(csub(two_r[k], u[k]), V[k]) == Z)
        # The b-image of the relation is 2r + u + V = 4r.
        ok = ok and show(cadd(cadd(two_r[k], u[k]), V[k]) == four_r[k])
    ok = ok and show(two_r[0] != Z)
    ok = ok and show(four_r[0] != Z)
    return ok


@theorem
def boundary_arc_is_a_t_fixed_point():
    """A complex (S)-arc that is REAL at t = 0 and has a degenerate span, yet is
    fixed by T, so the tie holds there for the trivial reason g = id.

    r(t) = (t, i t, 0), Y = e3, u = V = 0.  Then <r,r> = t^2 + (i t)^2 = 0 with
    r != 0 (the span is degenerate over C(t)), and x(0) = (0,0,e3,0) is real.  But
    u = V = 0 gives T x(t) = x(t), so T x = g x with g = id; the isometry route
    fails (the degenerate span), but the tie does not.  This corrects the reading
    that the degenerate span is where the tie is at risk."""
    t = unknown("t")
    Z = (0, 0)
    r = ((t, 0), (0, t), Z)  # (t, i t, 0)
    u = (Z, Z, Z)
    Y = (Z, Z, (1, 0))  # e3
    V = (Z, Z, Z)
    a = [r, u, Y, V]
    b = [r, (Z, Z, Z), Y, (Z, Z, Z)]  # the T-tuple, with u = V = 0
    with given(t != 0):
        # (S): the four cross terms vanish.
        ok = show(cbil(r, u) == Z)
        ok = ok and show(cbil(Y, u) == Z)
        ok = ok and show(cbil(V, r) == Z)
        ok = ok and show(cbil(Y, V) == Z)
        # r is isotropic (<r,r> = 0) but nonzero.
        ok = ok and show(cbil(r, r) == Z)
        ok = ok and show(r[0] != Z)
        # T x = x: the T-tuple equals a, so the isometry is the identity.
        for i in range(4):
            for k in range(3):
                ok = ok and show(a[i][k] == b[i][k])
        # The naive argument's failure: r is in ker G_a but not ker phi_a.
        for j in range(4):
            ok = ok and show(cbil(r, a[j]) == Z)
        ok = ok and show(cbil(r, r) == Z)
        ok = ok and show(r[0] != Z)
        return ok
