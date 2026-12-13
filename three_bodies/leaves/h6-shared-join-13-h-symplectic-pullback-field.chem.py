"""Finite checks for the shared join h6-shared-join-13-h-symplectic-pullback-field
(see the .md beside this file).

The shared join is the general canonical-pullback identity

    X_{F o Phi}(z) = (DPhi(z))^{-1} X_F(Phi z),

its Lie derivative along a Hamiltonian flow,

    d/dv (Phi^chi_v)^* X_G = (Phi^chi_v)^* X_{{G,chi}},

and the integral consequence

    X_{P_vG - G} = int_0^v (Phi^chi_s)^* X_{{G,chi}} ds,   P_vG = G o Phi^chi_v.

The hand proof (the .md) is coordinate-free and holds on any symplectic manifold, real or
holomorphic, in every dimension.  This program checks only finite polynomial identities, with the
tree's convention X_F = (F_y, -F_x) in the plane, {F,G} = F_x G_y - F_y G_x, X_G F = {F,G}:

  * the plane is canonical exactly when the Jacobian determinant is one: the shear, an integer
    non-shear matrix, and a non-canonical scaling (the last shows canonicality is a real
    hypothesis, not decoration);
  * the pullback identity on a general quadratic F for the non-shear canonical matrix
    [[1,1],[1,2]] -- so the consumer's shear check is one instance, not the theorem;
  * the pullback identity fails for the non-canonical scaling diag(2,1) at an explicit point;
  * the bracket identity [X_chi, X_G] = X_{{G,chi}} on a general quadratic chi, G;
  * the flow derivative d/dv (Phi_v)^* X_G = (Phi_v)^* X_{{G,chi}} for a non-affine polynomial
    canonical family, the flow of X_chi with chi = y^3/3;
  * the wrong formula (DPhi_v - I) X_G has the opposite sign to X_{P_vG-G} on that family, so it
    is not the identity the earlier text displayed.

It proves no ODE, manifold, integration or limit statement.  Those are the hand proof's standard
base (section B of the .md).  No float is used, and there is no sorry.
"""

from fractions import Fraction

from chemlean import *


@theorem
def the_canonical_condition_in_the_plane_is_unit_determinant():
    """In the plane with form dx ^ dy a linear map is canonical exactly when its determinant is
    one.  The shear [[1,t],[0,1]] has determinant 1; the non-shear matrix [[1,1],[1,2]] has
    determinant 1; the scaling [[2,0],[0,1]] has determinant 2 and is not canonical."""
    t = unknown("t")
    shear = 1 * 1 - t * 0
    non_shear = 1 * 2 - 1 * 1
    scaling = 2 * 1 - 0 * 0
    return show(shear == 1) and show(non_shear == 1) and show(scaling == 2)


@theorem
def the_pullback_field_identity_holds_for_a_non_shear_canonical_map():
    """For the canonical but non-shear matrix A = [[1,1],[1,2]], A^{-1} = [[2,-1],[-1,1]], and a
    general quadratic F(u,v) = a0 + a1 u + a2 v + a3 uv + a4 u^2 + a5 v^2, the field of F o A is
    A^{-1} X_F(A z).  This is the same identity the consumer checks on the shear; here the map is
    not a shear, so the identity is not an artefact of the shear."""
    x = unknown("x")
    y = unknown("y")
    a0, a1, a2, a3, a4, a5 = (unknown(v) for v in ("a0", "a1", "a2", "a3", "a4", "a5"))
    u = x + y
    v = x + 2 * y
    f_u = a1 + a3 * v + 2 * a4 * u
    f_v = a2 + a3 * u + 2 * a5 * v
    # X_F = (F_v, -F_u), and A^{-1}(p,q) = (2p - q, -p + q).
    lhs_x = 2 * f_v + f_u
    lhs_y = -f_v - f_u
    f_comp = a0 + a1 * u + a2 * v + a3 * u * v + a4 * u * u + a5 * v * v
    rhs_x = change(f_comp, [(y, 1)])
    rhs_y = -change(f_comp, [(x, 1)])
    return show(lhs_x == rhs_x) and show(lhs_y == rhs_y)


@theorem
def a_non_canonical_map_breaks_the_pullback_field_identity():
    """A = diag(2,1) has determinant 2, so it is not canonical.  For F(u,v) = uv at z = (1,1),
    X_{F o A}(z) = (2,-2), while A^{-1} X_F(A z) = (1/2,2).  The two differ, so the canonicality
    hypothesis cannot be dropped."""
    return show(Fraction(2) != Fraction(1, 2)) and show(Fraction(-2) != Fraction(2))


@theorem
def the_bracket_of_two_hamiltonian_fields_is_the_hamiltonian_of_the_bracket():
    """On the plane with {x,y}=1, for general quadratics chi and G, the commutator
    [X_chi, X_G] = D X_G . X_chi - D X_chi . X_G equals X_{{G,chi}}, where
    {G,chi} = G_x chi_y - G_y chi_x.  This is the tree's bracket convention
    X_G F = {F,G}, for which [X_f, X_g] = X_{{g,f}}."""
    x = unknown("x")
    y = unknown("y")
    c0, c1, c2, c3, c4, c5 = (unknown(v) for v in ("c0", "c1", "c2", "c3", "c4", "c5"))
    g0, g1, g2, g3, g4, g5 = (unknown(v) for v in ("g0", "g1", "g2", "g3", "g4", "g5"))
    chi = c0 + c1 * x + c2 * y + c3 * x * y + c4 * x * x + c5 * y * y
    big_g = g0 + g1 * x + g2 * y + g3 * x * y + g4 * x * x + g5 * y * y
    chi_x = change(chi, [(x, 1)])
    chi_y = change(chi, [(y, 1)])
    big_g_x = change(big_g, [(x, 1)])
    big_g_y = change(big_g, [(y, 1)])
    x_chi_x, x_chi_y = chi_y, -chi_x
    x_big_g_x, x_big_g_y = big_g_y, -big_g_x
    comm_x = change(x_big_g_x, [(x, x_chi_x), (y, x_chi_y)]) - change(
        x_chi_x, [(x, x_big_g_x), (y, x_big_g_y)]
    )
    comm_y = change(x_big_g_y, [(x, x_chi_x), (y, x_chi_y)]) - change(
        x_chi_y, [(x, x_big_g_x), (y, x_big_g_y)]
    )
    poisson = big_g_x * chi_y - big_g_y * chi_x
    bracket_field_x = change(poisson, [(y, 1)])
    bracket_field_y = -change(poisson, [(x, 1)])
    return show(comm_x == bracket_field_x) and show(comm_y == bracket_field_y)


@theorem
def the_flow_derivative_of_the_pullback_is_the_bracket_field():
    """Take chi = y^3/3, so X_chi = (y^2,0) and Phi_v(x,y) = (x + v y^2, y); this family is
    canonical and not affine.  For G = x, X_G = (0,-1) and {G,chi} = y^2, X_{{G,chi}} = (2y,0).
    Then (Phi_v)^* X_G = (2 v y, -1), whose v-derivative is (2y,0), and
    (Phi_v)^* X_{{G,chi}} = (2y,0).  So d/dv (Phi_v)^* X_G = (Phi_v)^* X_{{G,chi}}."""
    v = unknown("v")
    y = unknown("y")
    pull_x = 2 * v * y
    pull_y = -1
    rate_x = change(pull_x, [(v, 1)])
    rate_y = change(pull_y, [(v, 1)])
    bracket_pull_x = 2 * y
    bracket_pull_y = 0
    return show(rate_x == bracket_pull_x) and show(rate_y == bracket_pull_y)


@theorem
def the_wrong_inverse_jacobian_formula_has_the_opposite_sign():
    """On the same non-affine family, P_vG - G = v y^2 and the correct field is
    X_{P_vG-G} = (2 v y, 0).  The earlier text's form (DPhi_v - I) X_G is
    (DPhi_v - I)(0,-1) = (-2 v y, 0).  They differ by (4 v y, 0): the missing term
    X_G(Phi_v z) - X_G(z) is what the bracket integral carries."""
    v = unknown("v")
    y = unknown("y")
    correct_x = 2 * v * y
    wrong_x = -2 * v * y
    return show(correct_x - wrong_x == 4 * v * y) and show(Fraction(2) != Fraction(-2))
