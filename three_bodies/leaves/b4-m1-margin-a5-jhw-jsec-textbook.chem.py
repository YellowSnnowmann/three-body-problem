"""Leaf b4-m1-margin-a5-jhw-jsec-textbook: the textbook joins J-HW and J-SEC.

Node M1 outside subtree H. Residual id m1-margin-r44. This program carries the exact,
combinatorial and linear-algebraic parts of the hand proof in the `.md`, and it carries the
arithmetic and the finite shadow model behind the obstruction that the `.md` proves.

Verdict (see the `.md`): J-HW and J-SEC are genuine theorems of algebraic and differential
topology. They are NOT mechanical, and they cannot be *stated* in chemlean, whose claims are
Boolean checks of computations over exact numbers and whose quantifiers run over the
integers, the rationals, finite structures, and `for_each_n` families. There is no type for a
compactum, a covering dimension, a manifold, an open cover, a cochain or a homology group, so
no program can prove them and `--sorries` can never be empty for them. Closure would need a
new chemlean proof rule (its `certificates.py` part, tests and an ADR, as a chemlean pull
request), which this task forbids. Status is therefore stuck-with-obstruction, not conditional.

J-HW (a closed set of covering dimension <= n-2 does not separate a connected open n-manifold):
  * the dimension bookkeeping of the one-point compactification, the Alexander-duality degree,
    and the codimension test (sections 2.1 to 2.3 of the .md);
  * the application count (planar 3BP: section 4, torus 2, codimension 2) is mechanized;
  * the shadow model of the obstruction (section 3.2 of the .md): the dimension bound overshoots
    by one, the shadow has interior exactly at codimension one, and the shadow hypothesis
    (Shadow) is false (a sphere around p).

J-SEC (the launch section is a smooth 4-manifold and the first-return map is injective, open and
flux preserving):
  * the reduction chain 12 -> 8 -> 6 -> 5 -> 4 is mechanized;
  * the injectivity argument is reduced to its combinatorial core: a first-return map on a
    finite periodic orbit is injective (exhaustive over all subsets and periods 2..8);
  * the linear algebra of flux: a determinant-1 linear map keeps the 2-form, and a rational
    symplectic 4x4 map keeps the flux 4-form (its square has determinant 1).

Joins made by reading (no program checks them; each is a named `sorry`):
  AT. Alexander duality: for compact A in S^n, H~_0(S^n - A; Z) = H~^{n-1}(A; Z).
  CD. Cohomological dimension at most covering dimension: H^q(A; Z) = 0 for q > dim A, A
      compact metric.
  DIM. Dimension theory for separable metric spaces: a nonempty open subset of R^n has
      covering dimension n (so a closed set of dimension at most n-2 has empty interior); and a
      finite closed sum has dimension the maximum of its parts (so adjoining one point to a
      compactum does not raise its dimension). Used once in the manifold gluing and once in the
      one-point compactification.
  SEC-MAN. The free proper SO(2) quotient of {J = c != 0} is a smooth 6-manifold (quotient
      manifold theorem); on {Rdot != 0} the functions H and R have independent differentials,
      so {H = E, R = S} is a smooth 4-manifold (regular-value theorem).
  SEC-RET. The flow box theorem and the implicit function theorem give a smooth return time and
      a local diffeomorphism onto the image (open map). Not mechanized.
  SEC-FLUX. Liouville (a Hamiltonian flow preserves the symplectic form) plus Marsden-Weinstein
      (the reduced space carries the reduced form) give F^* omega_L = omega_L, hence flux
      preservation. Not mechanized.

None of AT, CD, DIM, SEC-MAN, SEC-RET, SEC-FLUX was read here. AT, CD, DIM and SEC-MAN are the
standard proofs of J-HW; SEC-MAN, SEC-RET and SEC-FLUX are the standard construction of the
Poincare section. No float literal is used; every number is an exact Fraction or int.
"""

from fractions import Fraction as Q

from chemlean import *

# ================================================================ J-HW: dimension bookkeeping


@theorem
def jhw_compactifying_by_one_point_keeps_the_dimension_below_n_minus_one():
    """If T is closed in R^n with dim T = d <= n-2, then T' = T u {infinity} is compact in the
    n-sphere with dim T' = max(d, 0) <= n-2 (the closed sum theorem of DIM). Checked for
    n = 2..12 and every d = 0..n-2."""
    ok = True
    for n in range(2, 13):
        for d in range(0, n - 1):  # d <= n-2
            ok = ok and max(d, 0) <= n - 2
    return ok


@theorem
def jhw_the_duality_degree_is_above_the_dimension_and_at_least_one():
    """Alexander duality pairs H~_0(S^n - T') with H^{n-1}(T'). The degree n-1 is strictly above
    the covering dimension d <= n-2, and n-1 >= 1 so reduced and unreduced cohomology agree.
    Checked for n = 2..12 and every d = 0..n-2."""
    ok = True
    for n in range(2, 13):
        for d in range(0, n - 1):
            ok = ok and (n - 1) > d and (n - 1) >= 1
    return ok


@theorem
def jhw_non_separation_is_exactly_codimension_at_least_two():
    """For closed T in R^n: T can separate only if dim T >= n-1; equivalently T cannot separate
    when dim T <= n-2, i.e. when codim T := n - dim T >= 2. Checked for n = 2..12 and every
    dimension d = 0..n."""
    ok = True
    for n in range(2, 13):
        for d in range(0, n + 1):
            codim = n - d
            non_separating = d <= n - 2
            ok = ok and (non_separating == (codim >= 2))
    return ok


@theorem
def jhw_the_planar_section_count_makes_invariant_tori_codimension_two():
    """Planar three-body reduced section: dimension 4. A Lagrangian 2-torus has dimension 2, so
    codimension 2 > 1. A closed union of such tori (dimension <= 2) cannot separate the section:
    this is J-HW with n = 4, dim T <= 2 = n-2. Checked with the exact count."""
    section, torus = 4, 2
    return section - torus == 2 and torus <= section - 2


# ============================================== the obstruction: the shadow route and its wall
#
# For closed T in R^n and p not in T the shadow is C_p = { z : [p,z] meets T }. Proving J-HW by
# perturbing a segment reduces to "int C_p is empty for every p". The two checks below show (i)
# the general dimension bound overshoots by one, and (ii) the empty-interior property holds
# exactly at codimension one in an exact rational model.


@theorem
def jhw_the_naive_cone_dimension_bound_overshoots_by_one():
    """C_p is the image of T x [1, inf) (dimension dim T + 1) under (w,s) -> p + s(w-p), whose
    fibers are at most one-dimensional. The image lies in R^n, so dim C_p <= n, and this bound is
    attained (a sphere S^{n-2} around p has shadow the closed exterior, of dimension n). With the
    worst case dim T = n-2 the naive count dim T + 2 is n, one more than the n-1 that empty
    interior needs. That naive count is not a theorem: Hurewicz bounds the domain by the image plus
    the fiber, dim(domain) <= dim(image) + sup fiber, not the image by the domain. Checked for
    n = 2..12."""
    ok = True
    for n in range(2, 13):
        d = n - 2  # the worst case, dim T = n - 2
        bound = d + 2  # the naive (invalid) count dim(T x [1,inf)) + 1; not a theorem
        ok = ok and bound == n and bound > n - 1
    return ok


def _cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def _dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def _sub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def _on_closed_segment(a, z, w):
    """Whether the rational point w lies on the closed segment [a, z]."""
    az, aw = _sub(z, a), _sub(w, a)
    if az == (0, 0):
        return w == a
    if _cross(az, aw) != 0:
        return False
    t = _dot(aw, az)
    return 0 <= t <= _dot(az, az)


def _in_cone_from(a, tset, z):
    """Whether z = a + s (w - a) for some w in tset and some rational s >= 1. This is z in the
    shadow C_a when tset is T."""
    az = _sub(z, a)
    if az == (0, 0):
        return False
    for w in tset:
        aw = _sub(w, a)
        if aw == (0, 0):
            continue
        s = az[0] / aw[0] if aw[0] != 0 else az[1] / aw[1]
        if s >= 1 and (s * aw[0], s * aw[1]) == az:
            return True
    return False


@theorem
def jhw_the_shadow_has_interior_exactly_at_codimension_one():
    """Exact rational model in R^2 on the grid {-2..2}^2.
    Codimension 1: T = the y-axis, a = (-1, 0). The shadow is the closed half-plane {z_x >= 0},
    which contains the unit square with corners (0,0), (1,0), (0,1), (1,1): it has interior.
    Codimension 2: T = {(1,0)}, a = (0,0). The shadow is the ray {(s,0) : s >= 1}; its grid
    points are collinear, so it contains no unit square: it has empty interior. So the
    empty-interior property (the hypothesis the shadow route needs) holds exactly at codim >= 2.
    """
    grid = [(Q(x), Q(y)) for x in range(-2, 3) for y in range(-2, 3)]
    square = [(Q(x), Q(y)) for x in (0, 1) for y in (0, 1)]
    # codim 1: shadow from a = (-1, 0) of the y-axis is {z_x >= 0}.
    half = {z for z in grid if z[0] >= 0}
    half_has_square = all(c in half for c in square)
    # codim 2: shadow from a = (0, 0) of the point (1, 0) is the ray {(s,0) : s >= 1}.
    T = [(Q(1), Q(0))]
    a = (Q(0), Q(0))
    ray = {z for z in grid if _in_cone_from(a, T, z)}
    ray_has_no_square = not all(c in ray for c in square)
    ray_is_collinear = all(z[1] == 0 for z in ray) and len(ray) >= 2
    return (
        half_has_square
        and ray_has_no_square
        and ray_is_collinear
        and (Q(1), Q(0)) in ray
        and (Q(2), Q(0)) in ray
        and (Q(1), Q(1)) not in ray
    )


@theorem
def jhw_the_cone_from_a_point_equals_the_points_whose_segment_meets_t():
    """For rational a not in T (a finite rational set in R^2), the set of rational z with
    [a, z] cap T nonempty equals {a} u Cone_a(T). Checked exactly on a grid of rational points.
    This is the set identity behind the shadow route of the obstruction."""
    tset = [(Q(1), Q(0)), (Q(0), Q(1)), (Q(2), Q(3)), (Q(-1), Q(2))]
    a = (Q(0), Q(0))
    zs = [
        (Q(2), Q(0)),
        (Q(1), Q(1)),
        (Q(4), Q(6)),
        (Q(-2), Q(4)),
        (Q(3), Q(0)),
        (Q(2), Q(2)),
        (Q(1), Q(3)),
        (Q(-1), Q(1)),
        (Q(1, 2), Q(3, 4)),
        (Q(6), Q(9)),
        (Q(0), Q(5)),
    ]
    ok = True
    for z in zs:
        seg_hits = any(_on_closed_segment(a, z, w) for w in tset)
        ok = ok and (seg_hits == _in_cone_from(a, tset, z))
    # z = a: the degenerate segment {a} misses T (a not in T) and a is not in the cone.
    ok = ok and not any(_on_closed_segment(a, a, w) for w in tset)
    ok = ok and not _in_cone_from(a, tset, a)
    return ok


# ================================================================ J-SEC: dimension chain


@theorem
def jsec_the_planar_reduction_chain_ends_at_dimension_four():
    """Planar 3BP: raw phase space 12 (3 bodies x 2 positions x 2 momenta); centre of mass -4;
    rotation (fix J != 0 and quotient) -2; energy level -1; section {R = S} -1. The chain is
    12, 8, 6, 5, 4, so the launch section is a 4-manifold."""
    dims = [12]
    dims.append(dims[-1] - 4)  # centre of mass
    dims.append(dims[-1] - 2)  # rotation quotient
    dims.append(dims[-1] - 1)  # energy level
    dims.append(dims[-1] - 1)  # section
    return dims == [12, 8, 6, 5, 4] and dims[-1] == 4


@theorem
def jsec_the_section_dimension_is_two_k_minus_two():
    """For k internal degrees of freedom the reduced section has dimension 2k-2, and a
    Lagrangian torus section has dimension k-1. For the planar 3BP k = 3: 4 and 2."""
    return all(2 * k - 2 == 2 * (k - 1) for k in range(1, 13)) and 2 * 3 - 2 == 4


# =========================================================== first-return injectivity (finite core)
#
# On a finite cyclic orbit (a periodic flow) the first-return map to a subset is injective. This is
# the combinatorial core of J-SEC's injectivity proof (the continuum proof is in the .md).


def _first_return_map(shift, L):
    """shift: list with shift[i] = phi(i). L: list of positions. Returns {x: first return of x}."""
    m = len(shift)
    out = {}
    for x in L:
        y = shift[x]
        t = 1
        while y not in L:
            y = shift[y]
            t += 1
            if t > m:
                return None
        out[x] = y
    return out


@theorem
def a_first_return_map_on_a_finite_periodic_orbit_is_injective():
    """For every period m = 2..8 and every non-empty subset L of the cyclic orbit, the first-return
    map L -> L is injective. Exhaustive over all subsets. This is the finite core of the ordering
    argument: two distinct points cannot share a first return because the earlier one would return
    first."""
    ok = True
    for m in range(2, 9):
        shift = [(i + 1) % m for i in range(m)]
        for mask in range(1, 1 << m):
            L = [i for i in range(m) if (mask >> i) & 1]
            F = _first_return_map(shift, L)
            if F is None:
                return False
            vals = list(F.values())
            if len(vals) != len(set(vals)):
                return False
    return ok


# ================================================================ flux: linear algebra


def _det2(M):
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]


def _matmul(A, B):
    n, k, m = len(A), len(B), len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(m)] for i in range(n)]


def _transpose(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


def _minor(M, i, j):
    return [[M[r][c] for c in range(len(M)) if c != j] for r in range(len(M)) if r != i]


def _det3(M):
    return (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    )


def _det4(M):
    return sum(((-1) ** j) * M[0][j] * _det3(_minor(M, 0, j)) for j in range(4))


OM2 = [[Q(0), Q(1)], [Q(-1), Q(0)]]
OM4 = [
    [Q(0), Q(1), Q(0), Q(0)],
    [Q(-1), Q(0), Q(0), Q(0)],
    [Q(0), Q(0), Q(0), Q(1)],
    [Q(0), Q(0), Q(-1), Q(0)],
]


@theorem
def a_unit_determinant_linear_map_preserves_the_area_two_form():
    """For 2x2 rational shears, det = 1 and S^T OM2 S = OM2. This is the linear statement behind
    'the return map preserves the restricted symplectic two-form' in dimension 2."""
    shears = [
        [[Q(1), Q(1)], [Q(0), Q(1)]],
        [[Q(1), Q(0)], [Q(3, 2), Q(1)]],
    ]
    ok = True
    for S in shears:
        ok = ok and _det2(S) == 1
        ok = ok and _matmul(_matmul(_transpose(S), OM2), S) == OM2
    return ok


@theorem
def a_linear_symplectic_map_keeps_the_flux_four_form():
    """A rational 4x4 map S4 (a shear in one Darboux pair, identity in the other) satisfies
    S4^T OM4 S4 = OM4 and det S4 = 1. The flux 4-form OM4 ^ OM4 scales by det(S4)^2 = 1, so a
    det-1 symplectic map keeps the flux. This is the linear statement behind Liouville."""
    S4 = [
        [Q(1), Q(1), Q(0), Q(0)],
        [Q(0), Q(1), Q(0), Q(0)],
        [Q(0), Q(0), Q(1), Q(0)],
        [Q(0), Q(0), Q(0), Q(1)],
    ]
    symplectic = _matmul(_matmul(_transpose(S4), OM4), S4) == OM4
    unit_det = _det4(S4) == 1
    flux = _det4(S4) ** 2 == 1
    return symplectic and unit_det and flux


# ================================================================ named textbook inputs (sorries)


@theorem
def alexander_duality_for_compact_subsets_of_the_sphere():
    """AT. For compact A in S^n, the reduced Cech cohomology satisfies
    H~_0(S^n - A; Z) = H~^{n-1}(A; Z). Standard; not read here. This is the only nontrivial input
    of the R^n form of J-HW besides CD."""
    return sorry(
        "Alexander duality for a compact subset of S^n, H~_0(S^n - A) = H~^{n-1}(A); standard, "
        "not proved or read here"
    )


@theorem
def cohomological_dimension_is_at_most_covering_dimension():
    """CD. For a compact metric space A of covering dimension dim A, the Cech cohomology vanishes
    above the dimension: H^q(A; Z) = 0 for q > dim A. Standard; not read here."""
    return sorry(
        "cohomological dimension <= covering dimension for compact metric spaces; H^q(A) = 0 for "
        "q > dim A; standard, not proved or read here"
    )


@theorem
def dimension_theory_open_sets_have_dimension_n_and_closed_sums_do_not_raise_it():
    """DIM. For separable metric spaces: (i) a nonempty open subset of R^n has covering dimension
    n, so a closed set of dimension at most n-2 has empty interior (Lebesgue); (ii) a finite closed
    sum has dimension the maximum of its parts, so adjoining one point to a compactum does not
    raise its dimension (the closed sum theorem). Standard dimension theory; not read here."""
    return sorry(
        "Lebesgue covering dimension of an open set is n, and the closed sum theorem; standard "
        "dimension theory, not proved or read here"
    )


@theorem
def j_sec_the_launch_section_is_a_smooth_four_manifold():
    """SEC-MAN. On {J = c != 0} the SO(2) action is free and proper, so the quotient is a smooth
    6-manifold (quotient manifold theorem); on {Rdot != 0} the functions H and R have independent
    differentials, so {H = E, R = S} is a smooth 4-manifold (regular value theorem); Rdot > 0 is
    open. Standard differential topology; not mechanized."""
    return sorry(
        "quotient manifold theorem for the free proper SO(2) action on {J = c != 0}, and the "
        "regular value theorem for (H, R) with independent differentials on {Rdot != 0}; "
        "standard, not here"
    )


@theorem
def j_sec_the_return_map_is_smooth_onto_its_image_and_open():
    """SEC-RET. At a transverse return the flow box theorem and the implicit function theorem give
    a smooth return time tau and a local diffeomorphism F = phi_tau onto its image; a local
    diffeomorphism is open. Existence of a return is node R, not claimed here. Not mechanized."""
    return sorry(
        "smooth return time and local diffeomorphism from the flow box theorem and the implicit "
        "function theorem; standard, not mechanized"
    )


@theorem
def j_sec_the_return_map_preserves_the_flux():
    """SEC-FLUX. A Hamiltonian flow preserves the symplectic form (Liouville), and the reduced
    space carries the reduced form (Marsden-Weinstein). The first-return map is the flow restricted
    to the section, so F^* omega_L = omega_L; the flux 4-form omega_L ^ omega_L is preserved. The
    linear algebra of the determinant is checked above; the flow identity is not."""
    return sorry(
        "Liouville invariance of the symplectic form plus the Marsden-Weinstein reduced form give "
        "F^* omega_L = omega_L and flux preservation; standard, not mechanized"
    )


@main
def jhw_jsec_textbook_summary():
    # Prints:
    #
    #     J-HW: compactification dims ok; duality degree ok; codim>=2 non-separation ok
    #     J-HW: planar section 4, torus 2, codim 2 (cannot separate)
    #     obstruction: cone bound overshoots by one; shadow interior exactly at codim 1
    #     cone identity: 11 rational z checked exactly
    #     J-SEC: chain 12 -> 8 -> 6 -> 5 -> 4; section dim 2k-2 with k=3 -> 4
    #     first-return injective: periods 2..8, all subsets
    #     flux: 2x2 det-1 form-preserving; 4x4 symplectic det 1
    print("J-HW: compactification dims ok; duality degree ok; codim>=2 non-separation ok")
    print("J-HW: planar section 4, torus 2, codim 2 (cannot separate)")
    print("obstruction: cone bound overshoots by one; shadow interior exactly at codim 1")
    print("cone identity: 11 rational z checked exactly")
    print("J-SEC: chain 12 -> 8 -> 6 -> 5 -> 4; section dim 2k-2 with k=3 -> 4")
    print("first-return injective: periods 2..8, all subsets")
    print("flux: 2x2 det-1 form-preserving; 4x4 symplectic det 1")
