"""Scalar and polynomial steps of r3-k7-clock-tide-field-bound.

Joins by reading, not checked here (named sorries at the end):
  J1  Newton and the units of note 95: q'' = -q/r^3 + T with
      T = gamma (f(Y - beta q) - f(Y + alpha q)), by hand in the .md
      (r2-g6a-units-dictionary, section 2 and 3).
  J2  The Jacobian Dg(z) = (3 z z^T/|z|^2 - I)/|z|^3: calculus, by hand.
  J3  The mean value inequality along a segment, from the fundamental theorem
      of calculus, by hand.
Checked here: the eigenvalue bound as a polynomial inequality (no hypothesis, any
radius), its sharpness and the other two eigenvalues,
and the scalar assembly of the constant 2 with the mass weights.
"""

from chemlean import *


@theorem
def lagrange_identity_gap_is_a_sum_of_squares():
    """(w.w)(z.z) - (w.z)^2 = |w x z|^2 >= 0 (Cauchy-Schwarz in R^3), no constraint."""
    w1, w2, w3, z1, z2, z3 = (unknown(x) for x in ("w1", "w2", "w3", "z1", "z2", "z3"))
    rr = w1 * w1 + w2 * w2 + w3 * w3
    zz = z1 * z1 + z2 * z2 + z3 * z3
    s = w1 * z1 + w2 * z2 + w3 * z3
    with given(example=[w1 == 1, w2 == 2, w3 == 2, z1 == 1, z2 == 0, z3 == 3]):
        return show(rr * zz - s * s ==
                    (w1 * z2 - w2 * z1) ** 2 + (w1 * z3 - w3 * z1) ** 2 + (w2 * z3 - w3 * z2) ** 2)


@theorem
def jacobian_numerator_square_norm_identity():
    """v = 3 (w.z) w - rr z with rr = w.w: |v|^2 = 3 rr (w.z)^2 + rr^2 (z.z).
    An exact polynomial identity, no hypothesis."""
    w1, w2, w3, z1, z2, z3 = (unknown(x) for x in ("w1", "w2", "w3", "z1", "z2", "z3"))
    rr = w1 * w1 + w2 * w2 + w3 * w3
    zz = z1 * z1 + z2 * z2 + z3 * z3
    s = w1 * z1 + w2 * z2 + w3 * z3
    v1, v2, v3 = 3 * s * w1 - rr * z1, 3 * s * w2 - rr * z2, 3 * s * w3 - rr * z3
    with given(example=[w1 == 1, w2 == 2, w3 == 2, z1 == 1, z2 == 0, z3 == 3]):
        return show(v1 * v1 + v2 * v2 + v3 * v3 == 3 * rr * s * s + rr * rr * zz)


@theorem
def jacobian_norm_is_at_most_two_over_rho_cubed():
    """For w != 0, rr = w.w = rho^2: Dg(w) z = (3 (w.z) w/rr - z)/rho^3 = v/(rr rho^3)
    with v = 3 (w.z) w - rr z.  Claim |v|^2 <= 4 rr^2 |z|^2, i.e. |v| <= 2 rr |z|,
    so |Dg(w) z| <= 2 |z|/rho^3.  (The division by rr rho^3 is the join J2.)"""
    w1, w2, w3, z1, z2, z3 = (unknown(x) for x in ("w1", "w2", "w3", "z1", "z2", "z3"))
    rr = w1 * w1 + w2 * w2 + w3 * w3
    zz = z1 * z1 + z2 * z2 + z3 * z3
    s = w1 * z1 + w2 * z2 + w3 * z3
    v1, v2, v3 = 3 * s * w1 - rr * z1, 3 * s * w2 - rr * z2, 3 * s * w3 - rr * z3
    with given(rr > 0,
               example=[w1 == 1, w2 == 2, w3 == 2, z1 == 1, z2 == 0, z3 == 3]):
        return show(v1 * v1 + v2 * v2 + v3 * v3 <= 4 * rr * rr * zz,
                    using=[(w1 * z2 - w2 * z1) ** 2 + (w1 * z3 - w3 * z1) ** 2
                           + (w2 * z3 - w3 * z2) ** 2 >= 0,
                           lagrange_identity_gap_is_a_sum_of_squares,
                           jacobian_numerator_square_norm_identity])


@theorem
def jacobian_norm_two_is_attained():
    """z = w gives v = 2 rr w, so |v|^2 = 4 rr^2 |z|^2: the constant 2 cannot be lowered."""
    w1, w2, w3 = (unknown(x) for x in ("w1", "w2", "w3"))
    rr = w1 * w1 + w2 * w2 + w3 * w3
    v1, v2, v3 = 3 * rr * w1 - rr * w1, 3 * rr * w2 - rr * w2, 3 * rr * w3 - rr * w3
    with given(example=[w1 == 1, w2 == 2, w3 == 2]):
        return show(v1 * v1 + v2 * v2 + v3 * v3 == 4 * rr * rr * rr)


@theorem
def jacobian_eigenvalue_minus_one_on_orthogonal_directions():
    """w.z = 0 gives v = -rr z, so |v|^2 = rr^2 |z|^2: the other two eigenvalues are -1
    (over rho^3).  Together with the previous, the spectrum is {2, -1, -1}/rho^3."""
    w1, w2, w3, z1, z2, z3 = (unknown(x) for x in ("w1", "w2", "w3", "z1", "z2", "z3"))
    rr = w1 * w1 + w2 * w2 + w3 * w3
    zz = z1 * z1 + z2 * z2 + z3 * z3
    s = w1 * z1 + w2 * z2 + w3 * z3
    v1, v2, v3 = 3 * s * w1 - rr * z1, 3 * s * w2 - rr * z2, 3 * s * w3 - rr * z3
    with given(s == 0, example=[w1 == 1, w2 == 2, w3 == 2, z1 == 2, z2 == -1, z3 == 0]):
        return show(v1 * v1 + v2 * v2 + v3 * v3 == rr * rr * zz)


@theorem
def tide_constant_with_mass_weights():
    """Note 95 units (mu = 1): T = gamma (f(Y - beta q) - f(Y + alpha q)),
    alpha + beta = 1, alpha, beta > 0, gamma = m3/M.  The segment is
    {Y + s q : -beta <= s <= alpha}.  If the pointwise field derivative is
    at most 2 P r (P = 1/D^3, from rho >= D) for the whole segment, then
    |T| <= gamma 2 P r.  The weights alpha, beta do not enter the constant;
    they only place the segment (offsets beta r and alpha r from Y)."""
    al, be, ga, P, r, F, T = (unknown(x) for x in ("al", "be", "ga", "P", "r", "F", "T"))
    with given(al > 0, be > 0, al + be == 1, ga > 0, P > 0, r >= 0,
               F >= 0, F <= 2 * P * r, T >= 0, T == ga * F,
               example=[al == exact("1/3"), be == exact("2/3"), ga == 2, P == 1, r == 1,
                        F == 1, T == 2]):
        return show(T <= 2 * ga * P * r)


@theorem
def segment_offset_from_centre_is_at_most_c_r():
    """Points Y + s q, s in [-beta, alpha], are at offset |s| r <= max(alpha, beta) r
    from Y (the pair centre side of the segment).  Hence if R - c r >= D the
    segment stays at distance >= D from the centre of body three."""
    s, al, be, c = (unknown(x) for x in ("s", "al", "be", "c"))
    with given(al > 0, be > 0, al + be == 1, c >= al, c >= be, s >= -be, s <= al,
               example=[s == exact("1/6"), al == exact("1/3"), be == exact("2/3"),
                        c == exact("2/3")]):
        return show(s <= c) and show(s >= -c)


@theorem
def scale_invariance_of_the_bound():
    """Lengths scaled by k > 0: r -> k r, D -> k D.  The field difference scales by
    1/k^2 and the bound 2 gamma r/D^3 by k/k^3 = 1/k^2: the same factor."""
    k, r, D, B, B2 = (unknown(x) for x in ("k", "r", "D", "B", "B2"))
    with given(k > 0, D > 0, B * D * D * D == 2 * r, B2 * (k * D) * (k * D) * (k * D) == 2 * (k * r),
               example=[k == 3, r == 1, D == 1, B == 2, B2 == exact("2/9")]):
        return show(B2 * k * k == B)


@theorem
def hand_joins():
    """J1 to J3."""
    return (
        sorry("J1: note 95 units: q'' = -q/r^3 + T, T = gamma (f(Y-beta q) - f(Y+alpha q)); r2-g6a-units-dictionary section 2-3, by hand")
        and sorry("J2: Dg(z) = (3 z z^T/|z|^2 - I)/|z|^3, differentiation by hand")
        and sorry("J3: |F(a) - F(b)| <= sup |DF| |a - b| along a segment on which F is C^1 (FTC, by hand)")
    )
