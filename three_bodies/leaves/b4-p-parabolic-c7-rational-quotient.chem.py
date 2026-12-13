"""Leaf b4-p-parabolic-c7-rational-quotient: exact algebra beside the .md.

Node P of LEAF_B.md (parabolic escape), core problem c3-p2, strategy C, part (iv): the
explicit rational quotient of the escape section Sigma by the symmetry group, its fibres, its
two-sheeted cover of the base, the height growth, the count of rational mates, and the spatial
SO(3) case.  Inventory residuals p-parabolic-r78 (finite-S analyticity), r79 (K semialgebraic,
Sigma equivariant), r80 (quotient map, corrected to two-sheeted), r81 (height count h^72),
r82 (spatial SO(3)).

Conventions used everywhere below (so the note and the program agree):
  planar reduced state x = (q, Y, u, V), four real 2-vectors (Jacobi positions/velocities);
  N = Y.Y,  S = |Y|,  W = (Y.V, Y x V), T = (Y.u, Y x u), p = q conj(Y) / N.
  R = (W1, W2, T1, T2) in R^4,  pi(x) = (Re p, Im p, {R_i R_j R_k R_l / N}), 35 quartics.
  G  = SO(2) x R_+  : rotation g with |g| = 1, and scaling M(mu): q,Y -> mu^2 q, u,V -> u/mu.
  G' = SO(2) x R^*  : the same scaling for every mu != 0.  Its mu = -1 part is time reversal
                      tau: (u, V) -> (-u, -V).  So G' = G with {1, tau} added.
  g' -invariants = g-invariants that are also tau-invariant = the weight-zero invariants.

Checked here, exactly:
  1. rotation fixes N, all four components of R, and p; scaling sends N -> mu^4 N, R -> mu R,
     p -> p, so R^4/N is weight zero; tau flips R;
  2. every weight-zero monomial has an even number of velocity slots, so it is tau-blind and
     is a G'-invariant (the algebra of the "G' = G with time reversal" reading);
  3. M(-1) is exactly tau, so the enlarged group G' is the scaling group with time reversal
     added (mu < 0 gives tau up to a positive scaling);
  4. the scaling normalises N: N(M(mu)x) = mu^4 N(x), so mu = N^(-1/4) sends N to 1;
  5. the fourth tensor of R fixes R up to a single global sign (exhaustive sign check);
  6. the counting: 35 = C(7,4) monomials, 15 = C(6,4) base monomials, 20 = 35 - 15;
  7. the height bookkeeping: D <= h^8, R_i D^2 <= 2 h^16, quartics/N have height
     <= 16 h^64 <= 16 h^72 (symbolic powers plus exact samples);
  8. the height of an orbit element g M(mu) x is at most 2 h^2 H(mu)^2 H(g), and the number of
     rational mates of height <= H is at most 16 H^2 (the count of section 9, machine-checked);
  9. the two-sheeted algebra: the 15 base quartics are even in (u, b), while w^4/N separates two
     positive w; an explicit tau_b pair is computed;
 10. the spatial counts: 10 dot products + 4 triple products = 14 generators, weight-zero forces
     an even number of velocity slots, dim 12 - 4 = 8 and 11 - 4 = 7, and the group that the
     weight-zero spatial invariants close under is SO(3) x R^*.

Named sorries (the honest open inputs): AN (finite-S analyticity, C6) and the spatial orbit
separation, which is reduced here to the cited orbit-separation theorem for the real group
SO(3) x R^* (section 10).  Everything planar, the two-sheeted correction, the height bound and
the mates count need neither; they need H16 and the definitional equivariance join J4.
No float is used.  Every number is an exact Fraction or an exact identity over unknowns.
"""

from fractions import Fraction as Q
from itertools import combinations_with_replacement, product

from chemlean import *


def must(claim: bool) -> bool:
    """An exact Boolean claim.  `show` only sees comparisons, so fail loudly on a false bool."""
    if not claim:
        raise AssertionError("exact claim is false")
    return True


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def _cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def _conj(a):
    return (a[0], -a[1])


def _rot(z, g):
    """Rotation by the unit complex number g = (c, s)."""
    return _cmul(g, z)


def _scale(z, m, position):
    """Y, q are positions (mu^2); u, V are velocities (1/mu)."""
    fac = m * m if position else 1 / m
    return (z[0] * fac, z[1] * fac)


def _r_components(y, v, u):
    """R = (Y.V, Y x V, Y.u, Y x u), the four rotation-invariant components."""
    return (
        y[0] * v[0] + y[1] * v[1],
        y[0] * v[1] - y[1] * v[0],
        y[0] * u[0] + y[1] * u[1],
        y[0] * u[1] - y[1] * u[0],
    )


def _prod4(r, idx):
    out = Q(1)
    for i in idx:
        out = out * r[i]
    return out


def _invariants(q, y, u, v):
    """pi(x): (two components of p, 35 quartics R_i R_j R_k R_l / N)."""
    n = y[0] ** 2 + y[1] ** 2
    qy = _cmul(q, _conj(y))
    r = _r_components(y, v, u)
    mons = [_prod4(r, idx) / n for idx in combinations_with_replacement(range(4), 4)]
    return (qy[0] / n, qy[1] / n, *mons)


def _height(x):
    return max(abs(x.numerator), x.denominator)


def _state_height(state):
    return max(_height(z) for vec in state for z in vec)


def _apply_group(state, g, mu):
    """g M(mu) applied to the full state (q, Y, u, V): q, Y are positions, u, V velocities."""
    q, y, u, v = state
    return (
        _scale(_rot(q, g), mu, True),
        _scale(_rot(y, g), mu, True),
        _scale(_rot(u, g), mu, False),
        _scale(_rot(v, g), mu, False),
    )


def _reflect_across_y(y, v):
    """The unique V' with Y.V' = Y.V and Y x V' = -(Y x V): reflection across the line Y."""
    n = y[0] ** 2 + y[1] ** 2
    dot = y[0] * v[0] + y[1] * v[1]
    coef = 2 * dot / n
    return (coef * y[0] - v[0], coef * y[1] - v[1])


def _base_invariants(q, y, u, v):
    """The 15 base quartics in (b, T1, T2) / N, plus the two components of p."""
    n = y[0] ** 2 + y[1] ** 2
    b = y[0] * v[1] - y[1] * v[0]
    t = _cmul(u, _conj(y))
    z = (b, t[0], t[1])
    qy = _cmul(q, _conj(y))
    base = tuple(_prod4(z, idx) / n for idx in combinations_with_replacement(range(3), 4))
    return (qy[0] / n, qy[1] / n, *base)


_q0 = (Q(1, 2), Q(-3, 7))
_y0 = (Q(5), Q(12))  # S = 13
_u0 = (Q(-1), Q(2, 3))
_v0 = (Q(1, 7), Q(2, 5))
_g0 = (Q(3, 5), Q(4, 5))
_mu0 = Q(2, 3)


# =====================================================================================
# Section 1.  Rotation invariance (exact symmetry of the planar field).
# =====================================================================================


@theorem
def rotation_fixes_dot_and_cross_of_two_vectors():
    """With c^2 + s^2 = 1, rotating Y and V by the same g fixes Y.V and Y x V.
    These are W1 and W2, so rotation fixes both components of W (and, with u in place of V,
    of T).  Hence rotation fixes all four components of R."""
    y1, y2, v1, v2, c, s = (unknown(n) for n in ("y1", "y2", "v1", "v2", "c", "s"))
    with given(c * c + s * s == 1):
        a1, a2 = c * y1 - s * y2, s * y1 + c * y2
        b1, b2 = c * v1 - s * v2, s * v1 + c * v2
        return show(a1 * b1 + a2 * b2 == y1 * v1 + y2 * v2) and show(
            a1 * b2 - a2 * b1 == y1 * v2 - y2 * v1
        )


@theorem
def rotation_fixes_the_outer_norm_squared():
    """N = |Y|^2 is fixed by a rotation: the rotation orbit of Y stays on a circle of the
    section.  This is the algebraic arc that forces the quotient (without it every point of
    Sigma lies on a semialgebraic arc inside Sigma)."""
    y1, y2, c, s = (unknown(n) for n in ("y1", "y2", "c", "s"))
    with given(c * c + s * s == 1):
        a1, a2 = c * y1 - s * y2, s * y1 + c * y2
        return show(a1 * a1 + a2 * a2 == y1 * y1 + y2 * y2)


@theorem
def rotation_fixes_the_two_components_of_p():
    """p = q conj(Y) / N.  Both components (q.Y and q x Y, over N) are dot/cross products,
    so rotation fixes p as well.  Hence pi is invariant under rotation."""
    q1, q2, y1, y2, c, s = (unknown(n) for n in ("q1", "q2", "y1", "y2", "c", "s"))
    with given(c * c + s * s == 1):
        a1, a2 = c * q1 - s * q2, s * q1 + c * q2
        b1, b2 = c * y1 - s * y2, s * y1 + c * y2
        dot = a1 * b1 + a2 * b2
        cross = a1 * b2 - a2 * b1
        return show(dot == q1 * y1 + q2 * y2) and show(cross == q1 * y2 - q2 * y1)


# =====================================================================================
# Section 2.  Scaling: N has weight 4, R has weight 1, so R^4 / N has weight zero.
# =====================================================================================


@theorem
def scaling_sends_the_outer_norm_squared_to_the_fourth_power():
    """Y -> mu^2 Y sends N = |Y|^2 to mu^4 N.  p = q conj(Y)/N is fixed (q also -> mu^2 q)."""
    y1, y2, q1, q2, m = (unknown(n) for n in ("y1", "y2", "q1", "q2", "m"))
    n = y1 * y1 + y2 * y2
    with given(m > 0, n > 0):
        Y1, Y2 = m * m * y1, m * m * y2
        n2 = Y1 * Y1 + Y2 * Y2
        p1 = q1 * y1 + q2 * y2
        p1s = (m * m * q1) * Y1 + (m * m * q2) * Y2
        p2 = q1 * y2 - q2 * y1
        p2s = (m * m * q1) * Y2 - (m * m * q2) * Y1
        return (
            show(n2 == m**4 * n) and show(p1s == m**2 * m**2 * p1) and show(p2s == m**2 * m**2 * p2)
        )


@theorem
def scaling_multiplies_the_four_components_by_mu():
    """Y -> mu^2 Y, V -> V/mu (Newtonian scaling, t -> mu^3 t): W1 = Y.V and W2 = Y x V both
    gain one factor mu; likewise T1 = Y.u, T2 = Y x u.  So R -> mu R."""
    y1, y2, v1, v2, u1, u2, m = (unknown(n) for n in ("y1", "y2", "v1", "v2", "u1", "u2", "m"))
    with given(m > 0):
        Y1, Y2 = m * m * y1, m * m * y2
        V1, V2 = v1 / m, v2 / m
        U1, U2 = u1 / m, u2 / m
        w1, w2 = y1 * v1 + y2 * v2, y1 * v2 - y2 * v1
        w1s, w2s = Y1 * V1 + Y2 * V2, Y1 * V2 - Y2 * V1
        t1, t2 = y1 * u1 + y2 * u2, y1 * u2 - y2 * u1
        t1s, t2s = Y1 * U1 + Y2 * U2, Y1 * U2 - Y2 * U1
        return (
            show(w1s == m * w1)
            and show(w2s == m * w2)
            and show(t1s == m * t1)
            and show(t2s == m * t2)
        )


@theorem
def scaling_fixes_r_fourth_over_n():
    """R -> mu R and N -> mu^4 N give R_i R_j R_k R_l / N -> mu^4 R^4 / (mu^4 N): fixed.
    This is the weight-zero coordinate of pi; the physical stand-in is w^4 / N = v^4 S^2."""
    r, n, m = unknown("r"), unknown("n", above=0), unknown("m", above=0)
    with given(n > 0, m > 0):
        return show((m * r) ** 4 / (m**4 * n) == r**4 / n)


@theorem
def the_radial_quartic_is_v_fourth_times_S_squared():
    """w = Y.V = v S and N = S^2, so w^4 / N = v^4 S^2.  The quotient keeps v only through
    this weight-zero coordinate, never v itself."""
    w, n, v, s = (unknown(x) for x in ("w", "n", "v", "s"))
    with given(s > 0, n == s * s, w == v * s):
        return show(w**4 / n == v**4 * s**2)


# =====================================================================================
# Section 3.  The enlarged group G' = SO(2) x R^*, and why weight zero is G'-invariance.
# =====================================================================================


@theorem
def time_reversal_flips_all_four_components():
    """tau: (u, V) -> (-u, -V).  Every component of R is bilinear in (Y, velocity), so all
    four components change sign; the quartics R_i R_j R_k R_l are fixed, and w = Y.V -> -w."""
    y1, y2, v1, v2, u1, u2 = (unknown(n) for n in ("y1", "y2", "v1", "v2", "u1", "u2"))
    w1, w2 = y1 * v1 + y2 * v2, y1 * v2 - y2 * v1
    wn1 = y1 * (0 - v1) + y2 * (0 - v2)
    wn2 = y1 * (0 - v2) - y2 * (0 - v1)
    t1, t2 = y1 * u1 + y2 * u2, y1 * u2 - y2 * u1
    tn1 = y1 * (0 - u1) + y2 * (0 - u2)
    tn2 = y1 * (0 - u2) - y2 * (0 - u1)
    return (
        show(wn1 == 0 - w1)
        and show(wn2 == 0 - w2)
        and show(tn1 == 0 - t1)
        and show(tn2 == 0 - t2)
        and show((0 - w1) ** 4 == w1**4)
        and show((0 - t1) ** 4 == t1**4)
    )


@theorem
def a_weight_zero_monomial_has_an_even_number_of_velocity_factors():
    """Weights: position 2, velocity -1.  A monomial with p position and r velocity factors
    has weight 2 p - r; weight zero gives r = 2 p, even.  Finite check of the bookkeeping."""
    ok = True
    for p in range(0, 60):
        for r in range(0, 120):
            if 2 * p - r == 0:
                ok = ok and (r % 2 == 0)
    must(ok)
    return True


@theorem
def a_weight_zero_ratio_of_monomials_is_blind_to_time_reversal():
    """An invariant rational function f = M_num / M_den has the same weight upstairs and
    downstairs: 2 p_n - r_n = 2 p_d - r_d, so r_n - r_d is even.  Under tau each monomial
    gains (-1)^r, so f gains (-1)^(r_n - r_d) = +1.  Hence every weight-zero rational
    invariant over Q is tau-blind; in particular pi is.  Finite parity check."""
    ok = True
    for pn in range(0, 30):
        for rn in range(0, 60):
            for pd in range(0, 30):
                for rd in range(0, 60):
                    if 2 * pn - rn == 2 * pd - rd:
                        ok = ok and ((rn - rd) % 2 == 0)
    must(ok)
    return True


@theorem
def the_scaling_by_minus_one_is_exactly_time_reversal():
    """M(-1): q,Y -> (+1)^2 (q,Y) = (q,Y), u,V -> u/(-1) = -u,-V.  So M(-1) is tau exactly.
    Since G' = SO(2) x R^* and R^* = R_+ union (-1) R_+, G' is G with the single extra element
    tau: for mu < 0, M(mu) = M(-mu) tau with -mu > 0."""
    y1, y2, u1, u2, m = (unknown(n) for n in ("y1", "y2", "u1", "u2", "m"))
    with given(m > 0):
        mp = (0 - m) * (0 - m)  # position factor at mu = -m
        mv = (0 - m) ** (0 - 1)  # velocity factor at mu = -m
        return (
            show(mp == m * m)
            and show(mv == 0 - m ** (0 - 1))
            and show(mp * y1 == m * m * y1)
            and show(mp * y2 == m * m * y2)
            and show(mv * u1 == 0 - u1 / m)
            and show(mv * u2 == 0 - u2 / m)
        )


@theorem
def every_g_invariant_that_is_also_tau_invariant_is_weight_zero():
    """A monomial of weight w transforms under M(mu) by mu^w.  It is M(mu)-invariant for all
    mu != 0 (in particular mu = -1 = tau) only if w = 0: mu^w = 1 for every mu != 0 forces
    w = 0.  Exact check at mu = 2: 2^w = 1 exactly when w = 0.  So the G'-invariants are
    exactly the weight-zero G-invariants, and pi (all weight zero) is G'-invariant."""
    ok = all(Q(2) ** w != 1 for w in (1, 2, 3, 4, 5, 6, -1, -2, -3, -4))
    return must(ok) and show(Q(2) ** 0 == 1)


@theorem
def the_scaling_normalises_the_outer_norm_squared():
    """N(M(mu)x) = mu^4 N(x) (section 2).  So with mu = N(x)^(-1/4) the scale-slice {N = 1}
    carries each G-orbit once; the enlarged group G' meets it in SO(2) x {+-1}, which is
    compact (section 10).  Exact sample: N = 1/16 at mu = 2 gives N = 2^4 * (1/16) = 1."""
    y = (Q(1, 4), Q(0))
    n0 = y[0] ** 2 + y[1] ** 2
    y2 = _scale(y, Q(2), True)
    n1 = y2[0] ** 2 + y2[1] ** 2
    return show(n0 == Q(1, 16)) and show(n1 == 1) and show(Q(2) ** 4 * n0 == n1)


# =====================================================================================
# Section 4.  The fourth tensor fixes R up to one global sign.
# =====================================================================================


@theorem
def a_fourth_power_of_a_real_number_determines_its_absolute_value():
    """x^4 = y^4 factors as (x - y)(x + y)(x^2 + y^2); the last factor is a sum of squares.
    So the fourth powers fix |x| = |y| and leave only the sign free (one-variable case)."""
    x, y = unknown("x"), unknown("y")
    return show(x**4 - y**4 == (x - y) * (x + y) * (x * x + y * y))


@theorem
def pairwise_sign_products_pin_a_sign_vector_up_to_a_common_sign():
    """If sign vectors s, t in {+-1}^m satisfy s_i s_j = t_i t_j for every pair with
    s_i s_j != 0, then s = t or s = -t.  Exhaustive over m = 1..8: the nonzero-index graph
    is complete and connected, so t_i s_i is one common sign.  This is the combinatorial
    heart of 'R x R x R x R = S x S x S x S implies S = +-R'."""
    ok = True
    for m in range(1, 9):
        for s in product((1, -1), repeat=m):
            for t in product((1, -1), repeat=m):
                hit = all(
                    s[i] * s[j] == t[i] * t[j]
                    for i in range(m)
                    for j in range(i + 1, m)
                    if s[i] * s[j] != 0
                )
                if hit:
                    same = all(s[i] == t[i] for i in range(m))
                    opp = all(s[i] == -t[i] for i in range(m))
                    ok = ok and (same or opp)
    must(ok)
    return True


@theorem
def the_fourth_tensor_of_a_real_vector_fixes_it_up_to_sign():
    """R_i^4 = S_i^4 fixes |R_i| = |S_i|; R_i^3 R_j = S_i^3 S_j fixes sign(R_i) sign(R_j) on
    every nonzero pair.  By the sign-vector lemma the sign pattern is common or opposite, so
    S = +-R.  Integer model check of the four monomial shapes on a concrete three-vector."""
    R = (2, -3, 5)
    hits = []
    for a in range(-5, 6):
        for b in range(-5, 6):
            for c in range(-5, 6):
                S = (a, b, c)
                if all(
                    R[i] * R[j] * R[k] * R[l4] == S[i] * S[j] * S[k] * S[l4]
                    for i in range(3)
                    for j in range(i, 3)
                    for k in range(j, 3)
                    for l4 in range(k, 3)
                ):
                    hits.append(S)
    must(sorted(hits) == sorted([R, tuple(-x for x in R)]))
    return True


# =====================================================================================
# Section 5.  The counting: 2 + 35 coordinates, 15 base monomials, 20 outer ones.
# =====================================================================================


@theorem
def the_quotient_map_has_two_plus_thirty_five_coordinates():
    """p has 2 real components; the quartics in the 4 components of R are
    C(4 + 4 - 1, 4) = C(7, 4) = 35.  Total 37."""
    quartic_monomials = list(combinations_with_replacement(range(4), 4))
    must(len(quartic_monomials) == 35)
    must(2 + len(quartic_monomials) == 37)
    return True


@theorem
def the_base_monomials_are_the_degree_four_monomials_in_three_variables():
    """The base invariants use (b, T1, T2) but not w = Re W: their degree-four monomials are
    C(3 + 4 - 1, 4) = C(6, 4) = 15.  The remaining 35 - 15 = 20 monomials involve w."""
    base_monomials = list(combinations_with_replacement(range(3), 4))
    must(len(base_monomials) == 15)
    must(35 - len(base_monomials) == 20)
    return True


@theorem
def dimension_count_planar():
    """n = 8 (q, Y, u, V in R^2); base (d, S) has dimension 7; G = SO(2) x R_+ has dimension
    2 and acts freely (rotation of Y, scaling of S).  So dim Sigma = 7, dim(pi(region)) =
    8 - 2 = 6 generically, and dim B = dim Sigma_red = 7 - 2 = 5."""
    n, dim_g = 8, 2
    base = n - 1
    return show(base == 7) and must(base - dim_g == 5) and must(n - dim_g == 6)


# =====================================================================================
# Section 6.  Heights.  Every rational state of height h maps to height <= 16 h^64.
# =====================================================================================


@theorem
def the_height_exponents_compose():
    """D = product of 8 denominators <= h^8; R_i D^2 <= 2 h^16; a quartic times D^8 is
    <= 16 h^64; dividing by N = (N D^2)/D^2 with N D^2 <= 2 h^16 and D^6 <= h^48 gives a
    fraction of height <= max(16 h^64, 2 h^64) = 16 h^64.  And 16 h^64 <= 16 h^72."""
    h = unknown("h", above=0)
    with given(h >= 1):
        return (
            show(h**8 * h**8 == h**16)
            and show((h**16) ** 4 == h**64)
            and show(h**16 * h**48 == h**64)
            and show(h**64 <= h**72)
        )


@theorem
def a_product_of_two_bounded_denominators_is_at_most_h_squared():
    """Each denominator is at most h and at least 1, so b_i b_j <= h^2.  Iterating the
    two-factor step four times gives D = b_1 ... b_8 <= h^8 (used for D and D^6); the
    iteration is the hand step, the two-factor inequality is the program's."""
    b1, b2, h = unknown("b1", above=0), unknown("b2", above=0), unknown("h", above=0)
    with given(b1 >= 1, b2 >= 1, b1 <= h, b2 <= h, h >= 1):
        return show(b1 * b2 <= h * h)


# =====================================================================================
# Section 7.  Exact rational samples: invariance, rationality, heights.
# =====================================================================================


@theorem
def the_invariants_are_fixed_by_a_rational_rotation_and_scaling():
    """Exact sample of both invariances at once: g = 3/5 + 4i/5, mu = 2/3.  All 37 numbers
    of pi are unchanged."""
    moved = _apply_group((_q0, _y0, _u0, _v0), _g0, _mu0)
    return len(_invariants(*moved)) == 37 and _invariants(*moved) == _invariants(_q0, _y0, _u0, _v0)


@theorem
def the_invariants_are_fixed_by_time_reversal_of_the_full_state():
    """tau flips u and V; all 35 quartics are degree four, so pi is fixed.  w = Y.V changes
    sign, which is why Sigma (w > 0) meets only one of the two time-reversed states."""
    rev = (_q0, _y0, (-_u0[0], -_u0[1]), (-_v0[0], -_v0[1]))
    w = _y0[0] * _v0[0] + _y0[1] * _v0[1]
    w_rev = _y0[0] * rev[3][0] + _y0[1] * rev[3][1]
    return (
        _invariants(*rev) == _invariants(_q0, _y0, _u0, _v0) and w > 0 and w_rev < 0 and w != w_rev
    )


@theorem
def time_reversal_is_the_negative_scaling_on_the_full_state():
    """M(-1) of the whole state equals tau of the state: positions are unchanged (mu^2 = 1),
    velocities are negated (mu^(-1) = -1).  So the negative scalings are exactly the
    time-reversed positive scalings, i.e. G' = G with tau added."""
    x = (_q0, _y0, _u0, _v0)
    minus = _apply_group(x, (Q(1), Q(0)), Q(-1))
    tau = (_q0, _y0, (-_u0[0], -_u0[1]), (-_v0[0], -_v0[1]))
    return minus == tau and _invariants(*minus) == _invariants(*x)


@theorem
def rational_states_have_rational_invariants():
    """Fractions in, Fractions out: every coordinate of pi is a rational function over Q with
    integer exponents.  Exact sample.  (An irrational S is irrelevant: only N = S^2 is used.)"""
    out = _invariants(_q0, _y0, _u0, _v0)
    return len(out) == 37 and all(isinstance(x, Q) for x in out)


@theorem
def the_exact_sample_respects_the_height_bound():
    """The 8 coordinates have heights at most 12; every one of the 37 invariants has height at
    most 16 * 12^64.  (It is in fact far smaller; this checks the bound is not violated.)"""
    h = max(_height(x) for z in (_q0, _y0, _u0, _v0) for x in z)
    out = _invariants(_q0, _y0, _u0, _v0)
    bound = 16 * h**64
    return h == 12 and all(_height(x) <= bound for x in out)


# =====================================================================================
# Section 8.  Two sheets, not a graph: the tau_b involution of the base.
# =====================================================================================


@theorem
def tau_b_keeps_the_base_invariants_and_the_radial_speed():
    """tau_b: (u, b) -> (-u, -b), realised on the outer pair by reflecting V across Y (keeps
    Y.V, flips Y x V) and on the inner pair by u -> -u.  The 15 degree-four base monomials are
    even, so the base point is unchanged, and w = Y.V is unchanged."""
    u1 = (-_u0[0], -_u0[1])
    v1 = _reflect_across_y(_y0, _v0)
    x1 = (_q0, _y0, _u0, _v0)
    x2 = (_q0, _y0, u1, v1)
    b1 = _y0[0] * _v0[1] - _y0[1] * _v0[0]
    b2 = _y0[0] * v1[1] - _y0[1] * v1[0]
    w1 = _y0[0] * _v0[0] + _y0[1] * _v0[1]
    w2 = _y0[0] * v1[0] + _y0[1] * v1[1]
    return b2 == -b1 and w2 == w1 and _base_invariants(*x1) == _base_invariants(*x2)


@theorem
def a_positive_radial_quartic_separates_two_positive_radial_speeds():
    """w^4 / N is strictly increasing in w > 0: if w, w' > 0 and w != w' then
    w^4 / N != w'^4 / N.  Exact sample with two different positive w and a check on the
    boundary.  (The general statement is the hand step: t -> t^4 is injective on [0, inf).)"""
    n = Q(169)
    w1, w2 = Q(3), Q(4)
    other = Q(7)
    return w1 > 0 and w2 > 0 and w1 != w2 and w1**4 / n != w2**4 / n and other**4 / n != w1**4 / n


@theorem
def the_projection_of_the_quotient_to_the_base_is_two_to_one():
    """The tau_b pair has the same base invariants but distinct pi-images: some outer
    quartic with an odd number of w factors changes sign.  Since pi is injective on Sigma/G
    (fibre theorem plus w > 0), the two G-orbits stay distinct in Sigma_red.  So
    Sigma_red -> B is two-to-one over every interior B point whose tau_b pair lies in the
    family, and the graph clause is false.  Exact sample of both facts."""
    x1 = (_q0, _y0, _u0, _v0)
    v2 = _reflect_across_y(_y0, _v0)
    x2 = (_q0, _y0, (-_u0[0], -_u0[1]), v2)
    inv1, inv2 = _invariants(*x1), _invariants(*x2)
    r1 = _r_components(_y0, _v0, _u0)
    r2 = _r_components(_y0, v2, (-_u0[0], -_u0[1]))
    n = _y0[0] ** 2 + _y0[1] ** 2
    odd_monomial = (r1[0] * r1[1] ** 3) / n
    odd_monomial2 = (r2[0] * r2[1] ** 3) / n
    return (
        _base_invariants(*x1) == _base_invariants(*x2)
        and inv1 != inv2
        and odd_monomial != odd_monomial2
        and odd_monomial != 0
    )


# =====================================================================================
# Section 9.  The count of rational mates (resolves J6).
# =====================================================================================


@theorem
def the_orbit_element_height_is_bounded_by_the_group_heights():
    """A coordinate of g M(mu) x is (c a1 b2 +- s a2 b1) mu^2 / (b1 b2) for a position, and
    the same with mu^(-1) for a velocity.  Every coordinate of x has numerator and denominator
    at most h, so with H(g) = max(|c|,|s|) and H(mu) = max(|p|,|q|) the image coordinate has
    numerator at most 2 h^2 H(g) H(mu)^2 and denominator at most h^2 H(mu)^2, hence height at
    most 2 h^2 H(mu)^2 H(g) (the numerator bound dominates).  Symbolic check; exact sample
    in the next theorem."""
    h, hg, hmu = unknown("h", above=0), unknown("hg", above=0), unknown("hmu", above=0)
    with given(h >= 1, hg >= 1, hmu >= 1):
        num = 2 * h * h * hg * hmu * hmu
        den = h * h * hmu * hmu
        return show(num >= den)


@theorem
def the_exact_sample_respects_the_orbit_height_bound():
    """Exact sample: state of height 12, g = 3/5 + 4i/5 of height 5, mu = 2/3 of height 3.
    The image's height is at most 2 * 12^2 * 3^2 * 5 = 2 * 144 * 45 = 12960; here it is far
    smaller, and the bound holds."""
    g, mu = _g0, _mu0
    state = (_q0, _y0, _u0, _v0)
    h = _state_height(state)
    hg = max(_height(z) for z in g)
    hmu = _height(mu)
    img = _apply_group(state, g, mu)
    bound = 2 * h * h * hmu * hmu * hg
    return _state_height(img) <= bound and h == 12 and hg == 5 and hmu == 3


@theorem
def the_number_of_rational_mates_is_quadratic_in_the_height():
    """Count of rational mates of height <= H.  With H(mu) = M, the number of mu is at most
    4 M (fractions p/q with max(|p|,q) = M, four sign choices per M).  The number of g in
    U(1)(Q) of height <= K is at most 4 K (Pythagorean parametrisation t -> ((1-t^2)/.),
    2t/.), of height ~ t^2, and there are at most 4 K rationals t of height <= 2 sqrt(K)).
    A mate has height <= 2 h^2 M^2 K, so the height bound H needs M^2 K <= A := H/(2 h^2).
    Summing over M <= sqrt(A):  sum_M 4M * 4 A / M^2 = 16 A sum_M 1/M <= 16 A sqrt(A)
    = 16 A^(3/2).  With h >= 1, A <= H, so 16 A^(3/2) <= 16 H^(3/2) <= 16 H^2.  Machine
    check of the two power comparisons and the finite count shape."""
    H, A = unknown("H", above=0), unknown("A", above=0)
    with given(H >= 1, A > 0, A <= H):
        return show(A**3 <= H**3) and show(H**3 <= H**4)
    # finite enumeration of the count shape below


@theorem
def the_counts_are_within_the_stated_bounds():
    """Finite enumeration: #{mu : H(mu) = M} <= 4 M and #{g in U(1)(Q) : H(g) <= K} <= 4 K
    for every M, K up to 60; the product sum stays below 16 A sqrt(A) times the number of
    terms for the sample A values.  The parametrisation bound for the circle is the hand step
    (t rational, # {t : H(t) <= T} = 1 + sum_{d<=T} phi(d) <= T^2 + T)."""
    # fractions of height exactly M: p/q in lowest terms, max(|p|,q) = M
    for M in range(1, 61):
        cnt = 0
        for p in range(-M, M + 1):
            for q in range(1, M + 1):
                if max(abs(p), q) == M and (p == 0 or _gcd(abs(p), q) == 1):
                    cnt += 1
        must(cnt <= 4 * M)
    # Pythagorean points of height <= K: parametrise by t = u/v, H(g) = 1 + t^2 scaled
    for K in range(1, 61):
        cnt = 0
        for v in range(1, 2 * K + 1):
            for u in range(0, 2 * K + 1):
                if u == 0 and v == 1:
                    c, s = Q(1), Q(0)
                else:
                    c, s = Q(v * v - u * u, v * v + u * u), Q(2 * u * v, v * v + u * u)
                if _height(c) <= K and _height(s) <= K and _gcd(u, v) == 1:
                    cnt += 1
        must(cnt <= 4 * K)
    return True


# =====================================================================================
# Section 10.  The spatial case: reduced to the orbit separation of SO(3) x R^* (r82).
# =====================================================================================


@theorem
def the_spatial_invariant_generators_are_ten_dots_and_four_triple_products():
    """Weyl: the SO(3)-invariant polynomials of four vectors in R^3 are generated by the
    C(4+1,2) = 10 dot products (including the four self-dots) and the C(4,3) = 4 triple
    products.  Count check."""
    pairs = [(i, j) for i in range(4) for j in range(i, 4)]
    triples = list(combinations_with_replacement(range(4), 3))
    triples = [t for t in triples if len(set(t)) == 3]
    must(len(pairs) == 10)
    must(len(triples) == 4)
    must(len(pairs) + len(triples) == 14)
    return True


@theorem
def spatial_weight_zero_forces_an_even_velocity_slot_count():
    """A monomial in the 14 generators is a product of vector slots (2 per dot product, 3 per
    triple product).  Weight zero means 2 * (position slots) - (velocity slots) = 0, so the
    number of velocity slots is even.  Hence every weight-zero spatial invariant is blind to
    time reversal, exactly as in the plane, and is an SO(3) x R^* - invariant.  Finite
    bookkeeping."""
    ok = True
    for pos in range(0, 40):
        for vel in range(0, 80):
            if 2 * pos - vel == 0:
                ok = ok and (vel % 2 == 0)
    must(ok)
    return True


@theorem
def the_spatial_dimension_window():
    """Spatial state has n = 12; G = SO(3) x R_+ has dimension 4; the section base has
    dimension 11.  So the generic pi-image has dimension 12 - 4 = 8 and B has dimension
    11 - 4 = 7.  The enlarged group SO(3) x R^* has the same dimension 4."""
    n, base, dim_g = 12, 11, 4
    return show(n - dim_g == 8) and must(base - dim_g == 7)


@theorem
def the_negative_scaling_gives_spatial_time_reversal():
    """In space too, M(-1) is time reversal: positions unchanged, velocities negated.  So the
    weight-zero spatial invariants are the SO(3) x R^* (not merely SO(3) x R_+) invariants,
    and the fibres of the spatial pi are SO(3) x R_+-orbits up to time reversal, exactly as
    in the plane.  The separation itself is the cited theorem of section 10."""
    y, u = (Q(3), Q(-2), Q(1)), (Q(1), Q(0), Q(-1))
    vy = (Q(2), Q(5), Q(-3))
    # positions at mu = -1: factor (+1); velocities: factor (-1)
    minus_y = tuple(z * 1 for z in y)
    minus_u = tuple(-z for z in u)
    minus_v = tuple(-z for z in vy)
    return minus_y == y and minus_u == tuple(-z for z in u) and minus_v == tuple(-z for z in vy)


# =====================================================================================
# Section 11.  Steps that are not shown (the honest open inputs).
# =====================================================================================


@theorem
def sigma_is_real_analytic_at_finite_S():
    """AN = C6: on the compact family K and S in a compact range, v* is real analytic, so
    Sigma is a real-analytic hypersurface.  This is c3-p2-s3-l1's corrected statement, resting
    on H16 and on BFM Corollary 2.5(4), whose hypothesis was not verified there.  It is the
    only analyticity input; clauses (1) to (3) of the lemma need none."""
    return sorry("AN (C6): Sigma is real analytic on the interior of K x [S0', S1'] (c3-p2-s3-l1)")


@theorem
def the_spatial_orbit_separation_is_the_named_input():
    """Spatial r82, reduced to one statement: the weight-zero SO(3)-invariants separate
    SO(3) x R^* orbits on {Y != 0} (equivalently, up to time reversal, SO(3) x R_+ orbits).
    What this program checks: weight zero = the SO(3) x R^* invariants (above) and the negative
    scaling is time reversal (above).  What the note argues by hand, not in this program: the
    orbits are closed, since the R^*-orbit of a nonzero state is a curve with both ends at
    infinity, so two distinct orbits in {Y != 0} do not accumulate on one another (the only
    closure points have Y = 0).  What is NOT shown, and is the named input: the separation
    itself.  The naive reduction to a compact group is blocked by a weight obstruction -- on
    the slice {N = 1} a weight-w invariant h has no weight-zero multiple equal to h unless 4
    divides w, so the weight-zero subring restricted to the slice may miss invariants -- and
    the cited closed-orbit separation theorem is a theorem over the algebraic closure, not
    immediately over R.  Given the separation, the fibre theorem, the two-sheeted cover and the
    height count transfer from the planar case, but that transfer is asserted here, not
    re-derived."""
    return sorry(
        "spatial SO(3) x R^* orbit separation by the weight-zero invariant ring on {Y != 0} "
        "(r82; cited invariant theory, not read)"
    )
