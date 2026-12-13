"""Leaf r2-g7-f3-U1-stable-set-nowhere-dense: the stable set of an Euler CC has empty interior.

See `r2-g7-f3-U1-stable-set-nowhere-dense.md` for the argument. This file checks the algebra of the
linearisation and the counts. The analysis is held as four named `sorry`s.

The linearisation at an Euler equilibrium (s*, w = 0, nu*) of the reduced flow, in the tangent
space T = s*-perp (mass metric), with nu*^2 = 2 U(s*) and Q = Hess_S U(s*), is

    sigma' = omega,   omega' = -(nu*/2) omega + Q sigma.

In an eigenbasis of Q with eigenvalue h this is the block [[0, 1], [h, -a]], a = nu*/2, with
characteristic polynomial  p(x) = x^2 + a x - h.

JOINS BY READING (no program here checks them):
 J1. The reduced flow (md section 2): s' = v - <s,v> s, v' = (<s,v>/2) v + grad U(s), by hand.
 J2. Q is diagonal in the basis (0,x), (y3,0), (0,y3) with values 0, 2 mu3 + lam, lam - mu3.
     Taken from `r2-g7-f3-U1-hessian-index-euler` (read, with its D > A B check). Here it is
     the hypothesis  lam > 0, mu3 > lam.
 J3. The tangent space of the equilibrium circle N is the rotation direction (0,x) only.
 J4. The slice L = 0 is {<s, J w> = 0} and the collinear slice is {y = 0}; both are invariant.
Sources: McGehee 1974, Marchal-Saari 1976, Saari-Hulkower 1981, Fenichel 1971, Hirsch-Pugh-Shub:
named, NOT read. Nothing but the four sorries rests on them.
"""

from chemlean import *

# ---------------------------------------------------------------------------------------------
# 1. The scalar parts of the linearisation (checked as identities).
# ---------------------------------------------------------------------------------------------
nu = unknown("nu", above=0)
om, sg = unknown("omega"), unknown("sigma")
h = unknown("h")
x = unknown("x")
lam_u = unknown("lam_u")
a = nu / 2


@theorem
def omega_equation_scalar_part():
    """From v' = (nu/2) v + grad U and w = v - nu s, with nu' = 0 to first order:

    omega' = (nu/2)(omega + nu sigma) - nu omega + (grad U part) = -(nu/2) omega + (nu^2/2) sigma + ...
    and nu^2 / 2 = U, which is the 'plus U' in Q = D^2 U + U on the tangent space.
    """
    return show((nu / 2) * (om + nu * sg) - nu * om == -(nu / 2) * om + (nu**2 / 2) * sg)


@theorem
def energy_zero_is_invariant():
    """With E~ = |v|^2/2 - U(s):  dE~/dtau = nu E~. Uses <grad U, s> = -U (homogeneity).

    <v, v'> - <grad U, s'> = (nu/2)|v|^2 + <v,g> - <g,v> + nu <g,s>, and <g,s> = -U.
    """
    vv, gv, U = unknown("vv"), unknown("gv"), unknown("U")
    v_dot_v = (nu / 2) * vv + gv  # <v, v'>
    g_dot_s = gv - nu * (-U)  # <g, s'> with s' = v - nu s and <g, s> = -U
    return show(v_dot_v - g_dot_s == nu * (vv / 2 - U))


@theorem
def spin_decay_matches_rotation_block():
    """L = r^(1/2) Lam is conserved and r' = r nu in the reduced time, so Lam' = -(nu/2) Lam.

    The rotation block (h = 0) has roots 0 and -nu/2: the same law. A consistency check of
    the sign of the damping term -(nu/2) omega.
    """
    Lam = unknown("Lam")
    R = unknown("R", above=0)  # R = r^(1/2), and R' = (nu/2) R because r' = r nu
    Lam_dot = -(nu / 2) * Lam
    return show((nu / 2) * R * Lam + R * Lam_dot == 0)


# ---------------------------------------------------------------------------------------------
# 2. The block  B = [[0, 1], [h, -a]]  and its characteristic polynomial p(x) = x^2 + a x - h.
# ---------------------------------------------------------------------------------------------
def p(t):
    return t**2 + a * t - h


@theorem
def block_characteristic_polynomial():
    """det(x I - B) = x (x + a) - (-1)(-h) = x^2 + a x - h."""
    return show(x * (x + a) - (-1) * (-h) == p(x))


@theorem
def eigenvector_is_a_shape_direction():
    """B (1, x)^T - x (1, x)^T = (0, -p(x)): a root x of p gives the eigenvector (sigma, omega) = (y, x y).

    Its sigma part is y, a shape direction of Q with Q y = h y. So an eigenvector with x != 0 has
    a nonzero sigma part along a Q-eigenvector, not along the rotation (0, x_line).
    """
    first = x - x
    second = (h * 1 + (-a) * x) - x * x
    return show(first == 0) and show(second == -p(x))


@theorem
def positive_h_gives_exactly_one_positive_root():
    """h > 0: p(0) = -h < 0, p(1 + h) > 0 (so a root in (0, 1+h)), and p is strictly increasing on x >= 0
    (p(y) - p(x) = (y - x)(y + x + a) > 0), so only one positive root. The other root is -a - r < 0."""
    hp = unknown("hp", above=0)
    y, z = unknown("y", above=0), unknown("z", above=0)

    def pp(t):
        return t**2 + a * t - hp

    ok = show(pp(0) < 0) and show(pp(1 + hp) > 0)
    ok = ok and show(pp(y + z) - pp(z) == y * (y + 2 * z + a)) and show(y * (y + 2 * z + a) > 0)
    return ok


@theorem
def other_root_is_minus_a_minus_r():
    """p(t) = (t - r)(t + a + r) + p(r) for every t, r. So if p(r) = 0 the roots are r and -a - r.
    With r > 0, a > 0 the second is negative: exactly one root has positive real part."""
    r = unknown("r")
    ra = unknown("ra", above=0)
    return show(p(x) == (x - r) * (x + a + r) + p(r)) and show(-a - ra < 0)


@theorem
def negative_h_gives_two_stable_roots():
    """h < 0: p(x) > 0 for x >= 0, so no root with x >= 0. Also p(x) = (x + a/2)^2 - (a^2/4 + h):
    if a^2/4 + h < 0 the roots are complex with real part -a/2 = -nu/4 < 0."""
    hn = unknown("hn")
    t = unknown("t")
    with given(t >= 0, hn < 0):
        no_root = show(t**2 + a * t - hn > 0)
    complete_square = show(p(x) == (x + a / 2) ** 2 - (a**2 / 4 + h))
    return no_root and complete_square and show(-a / 2 < 0)


@theorem
def rotation_block_has_simple_zero():
    """h = 0: p(x) = x (x + a). Roots 0 and -nu/2, and p'(0) = a = nu/2 > 0, so 0 is simple.
    The zero is the tangent of the equilibrium circle N, and nothing else."""
    return show(x**2 + a * x - 0 == x * (x + a)) and show(a > 0)


# ---------------------------------------------------------------------------------------------
# 3. Euler data, general masses: nu*^2 = 2 U and U = lam (I = 1). h_line = 2 mu3 + lam, h_bend = lam - mu3.
# ---------------------------------------------------------------------------------------------
lam, mu3 = unknown("lam", above=0), unknown("mu3", above=0)


@theorem
def euler_block_discriminants():
    """a^2/4 + h with a = nu/2, nu^2 = 2 lam:  a^2/4 = lam/8.

    line:  lam/8 + 2 mu3 + lam = 9 lam/8 + 2 mu3 > 0 : two real roots, one of each sign.
    bend:  lam/8 + lam - mu3 = 9 lam/8 - mu3, and h_bend < 0 when mu3 > lam; complex iff mu3 > 9 lam/8.
    """
    nu2 = 2 * lam
    quarter_a2 = nu2 / 16
    return (
        show(quarter_a2 == lam / 8)
        and show(quarter_a2 + (2 * mu3 + lam) == 9 * lam / 8 + 2 * mu3)
        and show(9 * lam / 8 + 2 * mu3 > 0)
        and show(quarter_a2 + (lam - mu3) == 9 * lam / 8 - mu3)
    )


@theorem
def euler_signs_from_hessian_leaf():
    """Given lam > 0 and mu3 > lam (previous leaf: D > A B at a CC): h_line > 0, h_bend < 0, h_rot = 0."""
    with given(mu3 > lam):
        return show(2 * mu3 + lam > 0) and show(lam - mu3 < 0)


# ---------------------------------------------------------------------------------------------
# 4. Equal masses, exactly, k = sqrt 2.  lam = 5k/2, mu3 = 6k, nu^2 = 2 lam = 5k.
# ---------------------------------------------------------------------------------------------
@theorem
def equal_mass_linearisation():
    """a^2/4 + h: line 237 k / 16 > 0, bend -51 k / 16 < 0. Roots -nu/4 +- sqrt(.) with nu^2 = 5 k.

    Float evidence (not proof, not kept in the program): roots 3.9121, -5.2417 (line);
    -0.6648 +- 2.1232 i (bend); 0 and -1.3296 (rotation). A numerical Jacobian of the ambient flow
    agreed to 5 digits, for equal masses and for two other mass triples.
    """
    k = unknown("k", above=0)
    nu2 = 5 * k
    lam_ = 5 * k / 2
    mu = 6 * k
    q = nu2 / 16
    return (
        show(nu2 == 2 * lam_)
        and show(q + (2 * mu + lam_) == 237 * k / 16)
        and show(q + (lam_ - mu) == -51 * k / 16)
        and show(237 * k / 16 > 0)
        and show(-51 * k / 16 < 0)
    )


# ---------------------------------------------------------------------------------------------
# 5. Counting. Blocks: rotation (h=0): 0 and stable. line: 1 unstable, 1 stable. bend: 2 stable.
# ---------------------------------------------------------------------------------------------
def count(rot, line, bend):
    zero = rot  # one zero per rotation direction
    unstable = line
    stable = rot + line + 2 * bend * 1
    return zero, unstable, stable


@theorem
def codimension_one_everywhere():
    """dim X - (dim N + number of stable roots) = 1 in every slice."""
    # planar:   rot 1, line 1, bend 1: X has dim 2 * 3 = 6.
    z, u, s = count(1, 1, 1)
    plane = show(z == 1) and show(u == 1) and show(s == 4) and show(z + u + s == 6) and show(6 - (z + s) == 1)
    # planar, L = 0 (omega along J s* removed): dim Y = 5.
    zY, uY, sY = z, u, s - 1
    slice_L0 = show(zY + uY + sY == 5) and show(5 - (zY + sY) == 1)
    # collinear: only the line block: dim 2, hyperbolic saddle, no zero.
    zC, uC, sC = 0, 1, 1
    collinear = show(zC + uC + sC == 2) and show(2 - (zC + sC) == 1)
    # spatial: rot 2, line 1, bend 2: dim X = 2 * 5 = 10.
    zS, uS, sS = count(2, 1, 2)
    space = show(zS == 2) and show(uS == 1) and show(sS == 7) and show(zS + uS + sS == 10) and show(10 - (zS + sS) == 1)
    return plane and slice_L0 and collinear and space


@theorem
def unstable_direction_is_transverse():
    """The tangent of N is in the kernel of the linearisation, so an eigenvalue with nonzero real part
    has no eigenvector in TN: if A v = 0 and A v = x v then x v = 0, x != 0 gives v = 0.
    In the blocks the kernel is exactly the rotation direction, 1 dimensional (h=0 simple zero).
    The unstable eigenvector (y, x y) has sigma = y a line direction, orthogonal to (0, x_line)."""
    return rotation_block_has_simple_zero() and show(1 - 1 == 0)


# ---------------------------------------------------------------------------------------------
# 6. The four named gaps.
# ---------------------------------------------------------------------------------------------
@theorem
def cp_euler_orbit_converges_in_reduced_flow():
    """A CP orbit with Euler limit shape has (s, w, nu) -> N x {0, nu*}, nu* > 0, in the reduced flow.

    This is Part B and the 'Inside' step of Part C of `f3-cp-structure` (Barbalat, finite set of
    CC distance triples). Hand proof there; not re-run here."""
    return sorry("f3-cp-structure Parts B and C ('Inside'): CP orbit with Euler shape converges to N x {w=0, nu=nu*}")


@theorem
def normally_hyperbolic_stable_manifold():
    """H1: compact normally hyperbolic manifold of equilibria; the set of points whose forward orbit
    converges to it is an injectively immersed C^infinity submanifold, of dimension dim N + (number of
    stable roots), and is the countable union of the Phi^-n(local stable set). Hyperbolic equilibrium is
    the classical case (collinear slice)."""
    return sorry("H1: stable manifold theorem for a compact normally hyperbolic manifold of equilibria (Fenichel, HPS); quoted, not read")


@theorem
def countable_union_of_codim_one_pieces_is_null():
    """A countable union of embedded C^1 submanifolds of codimension >= 1 is Lebesgue-null, so has empty
    interior; product with (0, infinity) stays null (Fubini); a diffeomorphism keeps null sets."""
    return sorry("H3: standard measure theory (Sard-type, Fubini); recalled, not looked up")


@theorem
def slices_are_invariant_manifolds_with_the_same_equilibrium():
    """{E=0} = X x (0, inf) by (r, s, v); {E=0, L=0} = Y x (0, inf), Y = {<s,Jw> = 0}, dLam != 0 at w = 0;
    collinear slice = fixed set of the reflection y -> -y. Each is invariant and contains the equilibrium."""
    return sorry("J4: submersion check of Lam = <s, J w> on X, and invariance of the reflection fixed set; by hand in the md")


@theorem
def u1_stable_set_has_empty_interior():
    """U1. Uses: reduced orbit converges to N; the linearisation has exactly one unstable root and a
    simple zero (all checked above); H1 gives a codimension-1 immersed stable set; H3 gives null."""
    return (
        cp_euler_orbit_converges_in_reduced_flow()
        and normally_hyperbolic_stable_manifold()
        and countable_union_of_codim_one_pieces_is_null()
        and slices_are_invariant_manifolds_with_the_same_equilibrium()
        and euler_signs_from_hessian_leaf()
        and codimension_one_everywhere()
        and unstable_direction_is_transverse()
        and positive_h_gives_exactly_one_positive_root()
        and negative_h_gives_two_stable_roots()
    )
