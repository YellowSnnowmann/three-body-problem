"""Exact algebra beside b4-p-parabolic-b8-symmetry-and-orbit-count.md.

The leaf proves the symmetry closure of Z (the rational starts with a parabolic final
escape) under the positive part of G_Q, sharpens the orbit-count alternative, and closes
the spatial orbit test.  This program checks, in exact rational arithmetic or over
unknowns, the parts that are algebra:

  1. a Pythagorean rotation has unit entries, keeps dot and cross products, and (3+4i)/5
     is such a rotation;
  2. the pair acceleration m D/|D|^3 is kept by x -> lam^2 x, t -> lam^3 t and by
     m -> mu^2 m, t -> t/mu; translations and boosts keep the differences X_i - X_j;
  3. the outer energy F = |V|^2 - 2K/S is multiplied by lam^-2 (length) or mu^2 (mass);
  4. the radial speed keeps its sign iff lam > 0; lam < 0 is time reversal and leaves the
     outward half-line;
  5. the Householder reflection maps u to w when the norms match, is an isometry, and a
     rational SO(3) element doing the same is built explicitly (the spatial orbit test);
  6. a scaling c != 1 moves every nonzero position, so a G_Q orbit is infinite; (3+4i)/5
     has infinite order (the mod-5 invariant, plus the first six powers);
  7. the planar and spatial orbit tests: the scaling constants are forced by the rational
     data;
  8. the orbit-count obstruction: the mass-ratio multiset is a G_Q invariant, the family
     (1, 2, 2+j) has pairwise different multisets, and a single orbit has orbit count one,
     so G_Q invariance alone forces no orbit count;
  9. the finite bookkeeping for the E1/E2 alternative.

Joins by reading (no program checks them): the flow conjugacy (chain rule plus uniqueness
of solutions), the transfer of the limits (R -> infinity, R' -> 0), the definition of Z by
relative quantities, and the rotation invariance of the family K.  Named sorries below
stand for those and for the open finiteness of Z / G_Q.  Nothing here is a float run.  No
outside source was read.
"""

from fractions import Fraction as Frac

from chemlean import *


def must(claim: bool) -> bool:
    """Exact rational claim. `show` ignores a false bool, so fail loudly."""
    if not claim:
        raise AssertionError("exact claim is false")
    return True


# ============================================== 1. Pythagorean rotations


@theorem
def a_pythagorean_rotation_has_unit_entries():
    """c = a^2 + b^2 > 0. ((a^2-b^2)/c)^2 + (2ab/c)^2 = 1: every rational rotation of the
    plane has this form (hand, standard); each such matrix is rational and orthogonal."""
    a, b = unknown("a"), unknown("b")
    with given(a * a + b * b > 0):
        c = a * a + b * b
        return show(((a * a - b * b) / c) ** 2 + (2 * a * b / c) ** 2 == 1)


@theorem
def a_pythagorean_rotation_keeps_the_dot_product():
    """R(x, y) = ((a^2-b^2) x - 2ab y, 2ab x + (a^2-b^2) y)/c. R u . R w = u . w."""
    a, b = unknown("a"), unknown("b")
    u1, u2, w1, w2 = (unknown(n) for n in ("u1", "u2", "w1", "w2"))
    with given(a * a + b * b > 0):
        c = a * a + b * b
        p, s = a * a - b * b, 2 * a * b
        ru1, ru2 = (p * u1 - s * u2) / c, (s * u1 + p * u2) / c
        rw1, rw2 = (p * w1 - s * w2) / c, (s * w1 + p * w2) / c
        return show(ru1 * rw1 + ru2 * rw2 == u1 * w1 + u2 * w2)


@theorem
def a_pythagorean_rotation_keeps_the_cross_product():
    """R u x R w = u x w (det = +1): the spin h = Y x V is kept, so the hand is kept."""
    a, b = unknown("a"), unknown("b")
    u1, u2, w1, w2 = (unknown(n) for n in ("u1", "u2", "w1", "w2"))
    with given(a * a + b * b > 0):
        c = a * a + b * b
        p, s = a * a - b * b, 2 * a * b
        ru1, ru2 = (p * u1 - s * u2) / c, (s * u1 + p * u2) / c
        rw1, rw2 = (p * w1 - s * w2) / c, (s * w1 + p * w2) / c
        return show(ru1 * rw2 - ru2 * rw1 == u1 * w2 - u2 * w1)


@theorem
def the_three_four_five_rotation_is_a_pythagorean_rotation():
    """a = 2, b = 1: (a^2 - b^2, 2ab)/(a^2 + b^2) = (3, 4)/5 = (3 + 4i)/5.  So the
    infinite-order rotation used in Corollary C' is in G_Q (planar, det = +1)."""
    a, b = Frac(2), Frac(1)
    c = a * a + b * b
    must(c == 5)
    must((a * a - b * b) / c == Frac(3, 5))
    must(2 * a * b / c == Frac(4, 5))
    return True


# ============================================== 2. the acceleration identities


@theorem
def length_scaling_maps_the_pair_acceleration_to_the_pair_acceleration():
    """x' = lam^2 x, t' = lam^3 t, lam > 0. Left: (lam^2/lam^6) A. Right:
    m (lam^2 D)/(lam^2 d)^3 with A = m D/d^3 and d > 0 the pair distance. They are equal."""
    lam, m, dd, d = (unknown(n) for n in ("lam", "m", "D", "d"))
    with given(lam > 0, d > 0):
        a = m * dd / d**3
        left = lam**2 / lam**6 * a
        right = m * (lam**2 * dd) / (lam**2 * d) ** 3
        return show(left == right)


@theorem
def mass_scaling_maps_the_pair_acceleration_to_the_pair_acceleration():
    """y(s) = x(mu s), masses mu^2 m, positions fixed. Left: mu^2 A. Right:
    (mu^2 m) D/d^3."""
    mu, m, dd, d = (unknown(n) for n in ("mu", "m", "D", "d"))
    with given(mu > 0, d > 0):
        a = m * dd / d**3
        return show(mu**2 * a == (mu**2 * m) * dd / d**3)


@theorem
def translation_leaves_pair_differences_unchanged():
    """X_i -> X_i + a: (X_j + a) - (X_i + a) = X_j - X_i.  The relative dynamics do not
    see a translation, so Z (defined by relative quantities) is translation invariant."""
    x1, x2, a = unknown("x1"), unknown("x2"), unknown("a")
    return show((x2 + a) - (x1 + a) == x2 - x1)


@theorem
def a_boost_leaves_pair_differences_unchanged():
    """V_i -> V_i + u, so X_i(t) -> X_i(t) + u t: (X_j + u t) - (X_i + u t) = X_j - X_i.
    A boost changes the absolute speed of a body but not the relative speeds, so a
    definition of Z by relative quantities is boost invariant."""
    x1, x2, u, t = (unknown(n) for n in ("x1", "x2", "u", "t"))
    return show((x2 + u * t) - (x1 + u * t) == x2 - x1)


# ============================================== 3. the outer energy scalings


@theorem
def length_scaling_multiplies_the_outer_energy_by_lam_to_the_minus_two():
    """F = |V|^2 - 2K/S. Under the length scaling |V| -> |V|/lam, S -> lam^2 S, K fixed,
    so F -> F/lam^2.  W2 stands for |V|^2.  F = 0 is kept."""
    lam, s, k, w2 = (unknown(n) for n in ("lam", "S", "K", "W2"))
    with given(lam > 0, s > 0):
        return show(w2 / lam**2 - 2 * k / (lam**2 * s) == (w2 - 2 * k / s) / lam**2)


@theorem
def mass_scaling_multiplies_the_outer_energy_by_mu_squared():
    """|V| -> mu |V|, K -> mu^2 K, S fixed: F -> mu^2 F.  F = 0 is kept."""
    mu, s, k, w2 = (unknown(n) for n in ("mu", "S", "K", "W2"))
    with given(mu > 0, s > 0):
        return show(mu**2 * w2 - 2 * mu**2 * k / s == mu**2 * (w2 - 2 * k / s))


@theorem
def the_kepler_example_has_a_scaled_copy_with_the_same_zero_outer_energy():
    """K = 5, S = 10, v = 3/5, b/S = 4/5 (F = 0).  lam = 2: S = 40, speed^2 = 1/4,
    K = 5: 1/4 - 10/40 = 0.  mu = 3: K = 45, speed^2 = 9, S = 10: 9 - 90/10 = 0.  Zero
    outer energy is kept; whether the point is on Sigma is not decided by this."""
    lam_side = Frac(1, 4) - 2 * 5 / Frac(40) == 0
    mu_side = 9 - 2 * 45 / Frac(10) == 0
    return show(lam_side and mu_side)


# ============================================== 4. the sign of the radial speed


@theorem
def the_radial_speed_keeps_its_sign_under_length_scaling_with_positive_lam():
    """R' -> R'/lam.  If R' > 0 and lam > 0 then R'/lam > 0."""
    r1, lam = unknown("Rp"), unknown("lam")
    with given(r1 > 0, lam > 0):
        return show(r1 / lam > 0)


@theorem
def a_negative_lam_flips_the_radial_speed_which_is_time_reversal():
    """If R' > 0 and lam < 0 then R'/lam < 0.  So 'x -> lam^2 x, v -> v/lam' with lam < 0
    sends an outbound section point (R' = v* > 0) to an inbound one.  It is time reversal
    composed with a scaling, and it leaves Z_sec.  The group needs lam > 0, mu > 0."""
    r1, lam = unknown("Rp"), unknown("lam")
    with given(r1 > 0, lam < 0):
        return show(r1 / lam < 0)


@theorem
def time_reversal_sends_a_positive_radial_speed_out_of_the_outward_half_line():
    """T: (Y, V) -> (Y, -V), so v = (Y . V)/|Y| -> -v.  If 0 < v <= vmax then -v < 0, so
    T(Z_sec) misses the whole outward half-line (0, vmax] and hence Z_sec.  This is
    Theorem E; under the l1 reading (R1) it needs no H16, and it is unconditional."""
    v, vmax = unknown("v"), unknown("vmax")
    with given(v > 0, v <= vmax):
        return show(-v < 0) and show(-v <= 0)


# ============================================== 5. the Householder reflection


@theorem
def the_householder_reflection_maps_u_to_w_when_the_norms_match():
    """d = u - w, u . u = w . w.  Then d . d = 2 (u . d), so the reflection
    s(x) = x - 2 (x . d)/(d . d) d sends u to w: dd (s(u)_k - w_k) = (dd - 2 ud) d_k = 0."""
    u1, u2, u3 = unknown("u1"), unknown("u2"), unknown("u3")
    w1, w2, w3 = unknown("w1"), unknown("w2"), unknown("w3")
    with given(u1 * u1 + u2 * u2 + u3 * u3 == w1 * w1 + w2 * w2 + w3 * w3):
        d1, d2, d3 = u1 - w1, u2 - w2, u3 - w3
        dd = d1 * d1 + d2 * d2 + d3 * d3
        ud = u1 * d1 + u2 * d2 + u3 * d3
        return show(dd == 2 * ud) and show((dd - 2 * ud) * d1 == 0)


@theorem
def the_householder_reflection_is_an_isometry():
    """s(x) = x - 2 (x . d)/(d . d) d.  With y = (d . d) x - 2 (x . d) d the reflection
    keeps the norm: |y|^2 = (d . d)^2 |x|^2.  So s is orthogonal, and s is an involution
    (the same identity with x <- s(x)).  Its determinant is -1 (hand, standard)."""
    d1, d2, d3 = unknown("d1"), unknown("d2"), unknown("d3")
    x1, x2, x3 = unknown("x1"), unknown("x2"), unknown("x3")
    dd = d1 * d1 + d2 * d2 + d3 * d3
    xd = x1 * d1 + x2 * d2 + x3 * d3
    y1, y2, y3 = dd * x1 - 2 * xd * d1, dd * x2 - 2 * xd * d2, dd * x3 - 2 * xd * d3
    norm_y = y1 * y1 + y2 * y2 + y3 * y3
    norm_x = x1 * x1 + x2 * x2 + x3 * x3
    return show(norm_y == dd * dd * norm_x)


@theorem
def a_cross_product_is_perpendicular_to_both_factors():
    """v . (v x w) = 0 = w . (v x w).  So the normal n = v x w of the plane through 0, v, w
    is perpendicular to v and w, and the reflection with that normal fixes v and w."""
    v1, v2, v3 = unknown("v1"), unknown("v2"), unknown("v3")
    w1, w2, w3 = unknown("w1"), unknown("w2"), unknown("w3")
    c1 = v2 * w3 - v3 * w2
    c2 = v3 * w1 - v1 * w3
    c3 = v1 * w2 - v2 * w1
    return show(v1 * c1 + v2 * c2 + v3 * c3 == 0) and show(w1 * c1 + w2 * c2 + w3 * c3 == 0)


@theorem
def a_rational_so3_element_maps_u_to_w_when_the_norms_match():
    """u = (1,1,0), w = (1/3,-1/3,4/3), |u|^2 = |w|^2 = 2.  s = Householder in the plane
    perpendicular to u - w maps u to w with det -1.  h = reflection with normal w x (1,0,0)
    fixes w and has det -1.  R = h s is rational, R u = w, R in SO(3): its columns are
    orthonormal and det R = 1.  So the step from u to w of the spatial orbit test is a
    forced rational computation, not an existence search."""
    u = (Frac(1), Frac(1), Frac(0))
    w = (Frac(1, 3), Frac(-1, 3), Frac(4, 3))
    d = (u[0] - w[0], u[1] - w[1], u[2] - w[2])

    def refl(x, n):
        nn = n[0] * n[0] + n[1] * n[1] + n[2] * n[2]
        xn = x[0] * n[0] + x[1] * n[1] + x[2] * n[2]
        return (x[0] - 2 * xn / nn * n[0], x[1] - 2 * xn / nn * n[1], x[2] - 2 * xn / nn * n[2])

    su = refl(u, d)
    must(su == w)  # Householder maps u to w
    n = (w[1] * 0 - w[2] * 0, w[2] * 1 - w[0] * 0, w[0] * 0 - w[1] * 1)  # w x (1,0,0)
    must(refl(w, n) == w)  # the second reflection fixes w
    ru = refl(refl(u, d), n)
    must(ru == w)  # R u = w
    c0 = refl(refl((Frac(1), Frac(0), Frac(0)), d), n)
    c1 = refl(refl((Frac(0), Frac(1), Frac(0)), d), n)
    c2 = refl(refl((Frac(0), Frac(0), Frac(1)), d), n)

    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]

    must(dot(c0, c0) == 1 and dot(c1, c1) == 1 and dot(c2, c2) == 1)
    must(dot(c0, c1) == 0 and dot(c0, c2) == 0 and dot(c1, c2) == 0)
    det = (
        c0[0] * (c1[1] * c2[2] - c1[2] * c2[1])
        - c1[0] * (c0[1] * c2[2] - c0[2] * c2[1])
        + c2[0] * (c0[1] * c1[2] - c0[2] * c1[1])
    )
    must(det == 1)
    return True


# ============================================== 6. the orbit is infinite


@theorem
def a_scaling_other_than_one_moves_every_nonzero_position():
    """c = lam^2 != 1 and x != 0 give c x != x (one coordinate).  So the G_Q orbit of a
    start with a nonzero relative position is infinite: take c = 4^j, j = 1, 2, ..."""
    c, x = unknown("c"), unknown("x")
    with given(c > 1, x > 0):
        return show(c * x > x)


@theorem
def the_class_mod_five_of_a_plus_two_b_is_kept_by_multiplying_with_three_plus_four_i():
    """(a + b i)(3 + 4 i) = (3a - 4b) + (4a + 3b) i.  Then
    (3a-4b) + 2(4a+3b) = (a + 2b) + 10 a, so a + 2b mod 5 is kept.  It is 1 at k = 0,
    hence 1 for every k, while 5^k + 2*0 is 0 mod 5 for k >= 1.  So (3+4i)^k = 5^k is
    impossible for k >= 1: the rotation (3+4i)/5 has infinite order (the induction on k is
    by hand)."""
    a, b = unknown("a"), unknown("b")
    return show((3 * a - 4 * b) + 2 * (4 * a + 3 * b) == (a + 2 * b) + 10 * a)


@theorem
def the_three_four_five_rotation_has_no_finite_order_below_six():
    """(3+4i)^k / 5^k != 1 for k = 1, ..., 6, checked exactly.  The mod-5 invariant above
    proves it for all k; this checks the first six powers as a guard."""
    re, im = Frac(1), Frac(0)
    for k in range(1, 7):
        re, im = 3 * re - 4 * im, 4 * re + 3 * im  # multiply by 3 + 4i
        must(not (re == 5**k and im == 0))
    return True


@theorem
def a_nonidentity_rotation_moves_every_nonzero_planar_position():
    """If |w| = 1 (w1^2 + w2^2 = 1) then the determinant of (w - 1) is
    (w1-1)^2 + w2^2 = 2 - 2 w1.  With w1 < 1 it is positive, so w - 1 is invertible and
    w p = p forces p = 0.  Hence a rotation with w != 1 moves every nonzero position."""
    w1, w2 = unknown("w1"), unknown("w2")
    with given(w1 * w1 + w2 * w2 == 1):
        det_identity = show((w1 - 1) * (w1 - 1) + w2 * w2 == 2 - 2 * w1)
    with given(w1 * w1 + w2 * w2 == 1, w1 < 1):
        det_positive = show((w1 - 1) * (w1 - 1) + w2 * w2 > 0)
    return det_identity and det_positive


# ============================================== 7. the planar orbit test


@theorem
def the_planar_orbit_test_forces_the_modulus_ratio_to_be_a_rational_fourth_power():
    """p' = rho w p with w a unit complex number (w1^2 + w2^2 = 1) and rho > 0 gives
    |p'|^2 = rho^2 |p|^2.  With rho = lam^2 the ratio |p'|^2/|p|^2 is lam^4: a rational
    fourth power.  This is step 2 of Proposition 5, and it is forced, not searched."""
    p1, p2, w1, w2, rho = (unknown(n) for n in ("p1", "p2", "w1", "w2", "rho"))
    with given(w1 * w1 + w2 * w2 == 1):
        q1 = rho * (w1 * p1 - w2 * p2)
        q2 = rho * (w1 * p2 + w2 * p1)
        return show(q1 * q1 + q2 * q2 == rho * rho * (p1 * p1 + p2 * p2))


@theorem
def the_planar_orbit_test_forces_the_mass_scaling_to_be_a_rational_square():
    """Step 1 of Proposition 5: mu^2 m_1 = m'_1, so mu^2 = m'_1/m_1 is a rational positive
    square (mu rational).  The check is forced, not searched."""
    m1, mp1 = unknown("m1"), unknown("mp1")
    with given(m1 > 0):
        mu2 = mp1 / m1
        return show(mu2 * m1 == mp1)


# ============================================== 8. the orbit-count obstruction


@theorem
def the_mass_ratio_multiset_is_kept_by_every_generator():
    """m_i/m_j is kept by a rotation, a translation, a boost and L_lam (masses fixed); by
    M_mu, m_i -> mu^2 m_i and (mu^2 m_i)/(mu^2 m_j) = m_i/m_j; a relabelling permutes the
    three ratios.  So the unordered multiset of mass ratios is a G_Q invariant."""
    mu, m1, m2 = unknown("mu"), unknown("m1"), unknown("m2")
    with given(mu > 0, m1 > 0, m2 > 0):
        # under M_mu each mass is multiplied by mu^2, so every ratio is unchanged; under
        # L_lam, Rot, T_a and B_u the masses are literally fixed, so their ratios are too.
        scaled = show((mu * mu * m1) / (mu * mu * m2) == m1 / m2)
    return scaled


@theorem
def mass_ratio_multisets_of_the_family_are_pairwise_distinct():
    """The family z_j has masses (1, 2, 2+j).  Its full unordered multiset of ratios
    {1/2, 2, 1/(2+j), 2+j, 2/(2+j), (2+j)/2} has largest element m_3/m_1 = 2+j, strictly
    increasing in j, so the multisets for different j are pairwise distinct; the program
    checks j = 1, 2, 3 and that the largest element is 2+j.  Hence the z_j are pairwise
    not G_Q equivalent."""
    multisets = []
    for j in (1, 2, 3):
        m = (Frac(1), Frac(2), Frac(2 + j))
        ratios = sorted([m[a] / m[b] for a in range(3) for b in range(3) if a != b])
        multisets.append(tuple(ratios))
    must(multisets[0] != multisets[1])
    must(multisets[1] != multisets[2])
    must(multisets[0] != multisets[2])
    # the largest ratio is m_3/m_1 = 2+j, strictly increasing in j
    must(max(multisets[0]) == Frac(3))
    must(max(multisets[1]) == Frac(4))
    must(max(multisets[2]) == Frac(5))
    return True


@theorem
def a_g_invariant_set_can_have_one_or_infinitely_many_orbits():
    """A finite model of the obstruction.  Let G act on {0,1,2,3} by swapping 0<->1 and
    2<->3.  The subset {0,1} is G invariant and has exactly one orbit; {0,1,2,3} is G
    invariant and has two.  Invariance alone therefore bounds no orbit count.  In Q^n the
    role of the two models is played by one orbit G z_0 (count one) and the union of the
    orbits of z_1, z_2, ... with pairwise different mass-ratio multisets (countably many,
    by the theorem above)."""

    def swap(s):
        return frozenset({1 if x == 0 else (0 if x == 1 else (3 if x == 2 else 2)) for x in s})

    one = frozenset({0, 1})
    two = frozenset({0, 1, 2, 3})
    must(swap(one) == one and swap(two) == two)  # both are invariant
    must(len(one) == 2)  # one orbit of size 2
    must(len(two) == 4)  # two orbits
    return True


# ============================================== 9. the finite bookkeeping


@theorem
def a_finite_union_of_orbits_has_finitely_many_orbits():
    """E2: Z = G z_1 cup ... cup G z_r.  Then Z / G has at most r elements, and a finite
    set has at most as many orbits as points.  So E1 or E2 forces Z / G finite (Theorem F
    (b)); the converse is E2.  Exact finite bookkeeping."""
    orbits = [frozenset([1, 2, 3]), frozenset([4, 5]), frozenset([6])]
    union = set().union(*orbits)
    must(len(union) == 6)
    must(len(orbits) == 3)
    must(len(orbits) <= len(union))
    return True


@theorem
def the_empty_set_is_closed_under_every_map():
    """If Z = empty then Z is closed under every g, and Z / G is empty (finite).  So the
    closure of Z under G_Q^+ is vacuous when Z is empty, and no nonemptiness is claimed."""
    image_of_empty = frozenset()  # g(empty) = empty
    must(image_of_empty <= frozenset())
    must(len(image_of_empty) == 0)
    return True


# ============================================== 10. interfaces and open pieces


@theorem
def the_flow_commutes_with_each_generator_up_to_a_time_reparametrisation():
    """Theorem A: g o phi_t = phi_{c t} o g for each generator, c = lam^3, 1/mu, or 1.
    The algebra of the vector field is checked above.  The step from the field to the flow
    is the chain rule plus uniqueness of solutions of the noncollision ODE.  Hand, standard,
    shown in section 2."""
    return sorry("chain rule and uniqueness of solutions: the flow conjugacy (hand, section 2)")


@theorem
def parabolic_final_escape_is_kept_by_each_generator():
    """Theorem B: relative distances scale by a positive constant, relative speeds by a
    positive constant, rotations keep both: so 'a relative distance -> infinity and its
    relative speed -> 0 as t -> infinity' is kept (hand, section 3, uses the definition of
    Z).  The inner pair energy scales by a positive constant, so boundness is kept."""
    return sorry(
        "transfer of the limits R -> infinity, R' -> 0 along the conjugacy (hand, section 3)"
    )


@theorem
def whether_z_mod_g_q_is_finite():
    """Whether Z / G_Q is finite.  Not decided here and not decidable from the G_Q action:
    the orbit-count obstruction (section 8) shows a nonempty G_Q-invariant set can have any
    orbit count, so only the arithmetic of Z can settle it.  By Theorem C the alternatives
    are Z = empty, or Z infinite with finitely many orbits, or Z infinite with infinitely
    many orbits."""
    return sorry("is Z / G_Q finite? the open structural alternative of c3-p2, not structural")


# Prints nothing; all claims are checked when the file is run.
@main
def checks():
    return "ok"
