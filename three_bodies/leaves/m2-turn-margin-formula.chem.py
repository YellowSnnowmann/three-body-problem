"""Lemma m2-turn-margin-formula: the margin at a turn is B_k / R up to named small terms.

Joined by reading (no program checks these):
- the energy of three bodies splits as
  E = E_pair + (1/2) f |Y'|^2 - G m_k m_i / d_i - G m_k m_j / d_j
  in the centre frame (Jacobi variables, note 41 section 1). The vector identities below check the
  kinetic split, the position split and the exact norm identities; the naming of the pieces of the
  physical energy is the join (`jacobi_split`).
- at R' = 0 the far body's speed is h / R, so its motion is f h^2 / (2 R^2). The polynomial
  Lagrange identity is checked; reading `h = |Y x Y'|` off the cross product is the join.
- the tide remainder bound (second-order Taylor of 1 / |x|, Hessian norm 2 / |x|^3). A sorry.
- the numbers below are the exact claims written in `m2-turn-margin-formula.md`, section 3.

What is shown here: the Jacobi vector energy split and the exact norm identities. The
inverse-distance Taylor remainder is still a sorry.
"""

from chemlean import *

_joule = "kg m^2 s^-2"

w = unknown("w", _joule, above=0)  # the Kepler term of the far body at the turn, B_k / R
motion = unknown("motion", _joule)  # f h^2 / (2 R^2) at a turn
tide = unknown("tide", _joule)  # the exact remainder of the potential
u = unknown("u", _joule)  # u_k = E_pair - E

# -------------------------------------------------------------------------------------------------
# A. The Jacobi vector energy split and the exact norm identities.
#    Units are the physical ones; vector entries are coordinates in metres and metres per second.
# -------------------------------------------------------------------------------------------------
mi = unknown("mi", "kg", above=0)
mj = unknown("mj", "kg", above=0)
mk = unknown("mk", "kg", above=0)
mp = mi + mj
alpha = mj / mp
beta = mi / mp

xi = vector(*[unknown(f"xi{k}", "m") for k in range(3)])
xj = vector(*[unknown(f"xj{k}", "m") for k in range(3)])
xk = vector(*[unknown(f"xk{k}", "m") for k in range(3)])
vi = vector(*[unknown(f"vi{k}", "m s^-1") for k in range(3)])
vj = vector(*[unknown(f"vj{k}", "m s^-1") for k in range(3)])
vk = vector(*[unknown(f"vk{k}", "m s^-1") for k in range(3)])

# q is the pair separation, Y the outer position of k from the pair centre of mass.
q = xj - xi
Y = xk - (xi * mi + xj * mj) / mp
# Y' is the outer velocity, and V its name in the Lagrange identity below.
V = vk - (vi * mi + vj * mj) / mp

# The turn identity is the same exact polynomial identity for any Y and Y' with Y.Y' = 0, so it is
# stated for separate names. Reading them as the outer position and velocity is a join.
Yt = vector(*[unknown(f"Yt{k}", "m") for k in range(3)])
Vt = vector(*[unknown(f"Vt{k}", "m s^-1") for k in range(3)])


@theorem
def the_kinetic_energy_splits_in_jacobi_variables():
    """The vector polynomial identity, for all masses and velocities:
    M Mp (m1 |v1|^2 + m2 |v2|^2 + m3 |v3|^2)
      = Mp |m1 v1 + m2 v2 + m3 v3|^2 + m1 m2 M |v2 - v1|^2
        + m3 |Mp v3 - m1 v1 - m2 v2|^2, with M = m1 + m2 + m3, Mp = m1 + m2."""
    mt = mp + mk
    lhs = mt * mp * (mi * norm_squared(vi) + mj * norm_squared(vj) + mk * norm_squared(vk))
    rhs = (
        mp * norm_squared(vi * mi + vj * mj + vk * mk)
        + mi * mj * mt * norm_squared(vj - vi)
        + mk * norm_squared(vk * mp - vi * mi - vj * mj)
    )
    return lhs == rhs


@theorem
def the_far_position_is_the_outer_position_plus_the_pair_offset():
    """x_k - x_i = Y + alpha q and x_k - x_j = Y - beta q, with q = x_j - x_i, alpha = m_j/Mp,
    beta = m_i/Mp, alpha + beta = 1 and Y = x_k - (m_i x_i + m_j x_j)/Mp."""
    return show(xk - xi == Y + q * alpha) and show(xk - xj == Y - q * beta)


@theorem
def the_squared_distance_to_i_expands_exactly():
    """|x_k - x_i|^2 = |Y|^2 + 2 alpha (Y.q) + alpha^2 |q|^2. Exact, from the position split and
    the expansion of a norm of a sum."""
    positions = the_far_position_is_the_outer_position_plus_the_pair_offset()
    with given(xk - xi == Y + q * alpha):
        return positions and show(
            norm_squared(xk - xi)
            == norm_squared(Y) + 2 * alpha * dot(Y, q) + alpha**2 * norm_squared(q)
        )


@theorem
def the_squared_distance_to_j_expands_exactly():
    """|x_k - x_j|^2 = |Y|^2 - 2 beta (Y.q) + beta^2 |q|^2. Exact."""
    positions = the_far_position_is_the_outer_position_plus_the_pair_offset()
    with given(xk - xj == Y - q * beta):
        return positions and show(
            norm_squared(xk - xj)
            == norm_squared(Y) - 2 * beta * dot(Y, q) + beta**2 * norm_squared(q)
        )


@theorem
def the_weighted_squared_distances_are_R_squared_plus_alpha_beta_r_squared():
    """beta |x_k - x_i|^2 + alpha |x_k - x_j|^2 = |Y|^2 + alpha beta |q|^2, since alpha + beta = 1.
    Exact. This is the norm identity behind the first-order cancellation of the tide."""
    positions = the_far_position_is_the_outer_position_plus_the_pair_offset()
    weighted = beta * norm_squared(xk - xi) + alpha * norm_squared(xk - xj)
    target = norm_squared(Y) + alpha * beta * norm_squared(q)
    with given(
        xk - xi == Y + q * alpha,
        xk - xj == Y - q * beta,
        alpha + beta == 1,
    ):
        return positions and show(weighted == target)


@theorem
def at_a_turn_the_squared_spin_is_R_squared_times_the_squared_speed():
    """Lagrange's identity and Y.Y' = 0 (a turn, R' = 0) give |Y x Y'|^2 = |Y|^2 |Y'|^2. Exact."""
    lagrange = show(
        norm_squared(cross(Yt, Vt)) == norm_squared(Yt) * norm_squared(Vt) - dot(Yt, Vt) ** 2
    )
    with given(dot(Yt, Vt) == 0):
        return lagrange and show(norm_squared(cross(Yt, Vt)) == norm_squared(Yt) * norm_squared(Vt))


# -------------------------------------------------------------------------------------------------
# B. The scalar side: the names of the energy pieces, the turn motion and the margin identity.
# -------------------------------------------------------------------------------------------------
gconst = unknown("G", "m^3 kg^-1 s^-2", above=0)
bk = unknown("B_k", "kg m^3 s^-2", above=0)
f = unknown("f", "kg", above=0)
h = unknown("h", "m^2 s^-1", above=0)
R = unknown("R", "m", above=0)

total = unknown("E", _joule)
kinetic = unknown("T", _joule)
kinetic_pair = unknown("T_pair", _joule)
potential = unknown("V", _joule)
potential_pair = unknown("V_pair", _joule)
energy_pair = unknown("E_pair", _joule)
inv_di = unknown("inv_di", "m^-1", above=0)
inv_dj = unknown("inv_dj", "m^-1", above=0)
inv_r = unknown("inv_r", "m^-1", above=0)
inv_R = unknown("inv_R", "m^-1", above=0)


@theorem
def at_a_turn_the_motion_is_f_h_squared_over_two_R_squared():
    """h^2 = |Y x Y'|^2, R^2 = |Y|^2, Y.Y' = 0 and motion = f |Y'|^2 / 2 give
    motion = f h^2 / (2 R^2). The Lagrange identity is checked above; the naming of h is a join."""
    lagrange_turn = at_a_turn_the_squared_spin_is_R_squared_times_the_squared_speed()
    with given(
        h**2 == norm_squared(cross(Yt, Vt)),
        norm_squared(Yt) == R**2,
        dot(Yt, Vt) == 0,
        motion == f * norm_squared(Vt) / 2,
        example=[
            Yt[0] == quantity("1 m"),
            Yt[1] == quantity("0 m"),
            Yt[2] == quantity("0 m"),
            Vt[0] == quantity("0 m s^-1"),
            Vt[1] == quantity("1 m s^-1"),
            Vt[2] == quantity("0 m s^-1"),
            h == quantity("1 m^2 s^-1"),
            R == quantity("1 m"),  # noqa: SIM300
            f == quantity("1 kg"),
            motion == quantity("1 kg m^2 s^-2") / 2,
        ],
    ):
        return lagrange_turn and show(motion == f * h**2 / (2 * R**2))


@theorem
def the_margin_is_the_kepler_term_minus_motion_plus_the_tide():
    """From E = T + V, T = T_pair + motion, V = V_pair - G m_k(m_i/d_i + m_j/d_j),
    E_pair = T_pair + V_pair, V_pair = -G m_i m_j/r, u = E_pair - E, B_k = G m_k Mp,
    w = B_k/R and tide = G m_k(m_i/d_i + m_j/d_j - Mp/R): u = w - motion + tide."""
    with given(
        total == kinetic + potential,
        kinetic == kinetic_pair + motion,
        potential == potential_pair - gconst * mk * (mi * inv_di + mj * inv_dj),
        energy_pair == kinetic_pair + potential_pair,
        potential_pair == -gconst * mi * mj * inv_r,
        u == energy_pair - total,
        bk == gconst * mk * mp,
        mp == mi + mj,
        w == bk * inv_R,
        tide == gconst * mk * (mi * inv_di + mj * inv_dj - mp * inv_R),
        example=[
            w == quantity("2 kg m^2 s^-2"),
            motion == quantity("1 kg m^2 s^-2"),
            tide == quantity("0 kg m^2 s^-2"),
            u == quantity("1 kg m^2 s^-2"),
            mi == quantity("1 kg"),
            mj == quantity("1 kg"),
            mk == quantity("1 kg"),
            gconst == quantity("1 m^3 kg^-1 s^-2"),
            bk == quantity("2 kg m^3 s^-2"),
            f == quantity("1 kg"),
            h == quantity("1 m^2 s^-1"),
            R == quantity("1 m"),  # noqa: SIM300
            total == quantity("-2 kg m^2 s^-2"),
            kinetic == quantity("1 kg m^2 s^-2"),
            kinetic_pair == quantity("0 kg m^2 s^-2"),
            potential == quantity("-3 kg m^2 s^-2"),
            potential_pair == quantity("-1 kg m^2 s^-2"),
            energy_pair == quantity("-1 kg m^2 s^-2"),
            inv_di == quantity("1 m^-1"),
            inv_dj == quantity("1 m^-1"),
            inv_r == quantity("1 m^-1"),
            inv_R == quantity("1 m^-1"),
        ],
    ):
        return show(u == w - motion + tide)


@theorem
def jacobi_split():
    """At a turn, u_k = B_k / R - f h^2 / (2 R^2) + tide, with tide the exact remainder.

    Exact algebra of the three-body energy in the centre frame, from the checked vector kinetic
    split, the exact norm identities and the Lagrange identity at R' = 0. The naming of the
    energy pieces is the join by reading.
    """
    turn = at_a_turn_the_motion_is_f_h_squared_over_two_R_squared()
    margin = the_margin_is_the_kepler_term_minus_motion_plus_the_tide()
    with given(motion == f * h**2 / (2 * R**2), u == w - motion + tide):
        return turn and margin and show(u == w - f * h**2 / (2 * R**2) + tide)


@theorem
def tide_is_small():
    """|tide| <= G m_k n r^2 / (R - max(alpha, beta) r)^3, n = m_i m_j / (m_i + m_j).

    The first-order terms cancel because beta alpha - alpha beta = 0. The remainder uses that the
    Hessian of 1 / |x| has norm 2 / |x|^3. Not shown here.
    """
    return sorry("Taylor remainder of 1 / |x| along the pair segment, Hessian norm 2 / |x|^3")


@theorem
def with_the_stated_hypotheses_u_is_between_two_multiples_of_the_kepler_term():
    """Given R >= 8 r and R >= 2 h^2 / (G M): 0.74 w <= u <= 1.01 w, with w = B_k / R.

    The numbers: motion <= w / 4 (that is `a_far_body_has_little_motion_at_a_turn` of
    `leaves_a_and_c`), motion >= 0, and |tide| <= (2 / 343) w <= w / 100 (hand, md section 3).
    """
    with given(
        u == w - motion + tide,
        motion <= w / 4,
        motion >= 0 * motion,
        tide <= w / 100,
        tide >= -w / 100,
    ):
        return show(u >= 74 * w / 100) and show(u <= 101 * w / 100)


@theorem
def the_sandwich_fixes_the_size_to_a_factor():
    """u <= 101 w / 100 and u >= e give e <= 101 w / 100, so R <= 101 B_k / (100 e)."""
    e = unknown("e", _joule, above=0)
    with given(u <= 101 * w / 100, u >= e):
        return show(e <= 101 * w / 100)


@theorem
def a_size_bound_gives_the_margin():
    """u >= 74 w / 100 and 74 w / 100 >= e give u >= e; R <= 74 B_k / (100 e) gives u >= e."""
    e = unknown("e", _joule, above=0)
    with given(u >= 74 * w / 100, 74 * w / 100 >= e):
        return show(u >= e)


@theorem
def size_form_of_the_margin():
    """With w R = B_k: e R <= 74 B_k / 100 gives 74 w / 100 >= e (divide by R > 0)."""
    e = unknown("e", _joule, above=0)
    far = unknown("R", "m", above=0)
    big = unknown("B_k", "kg m^3 s^-2", above=0)
    with given(w * far == big, e * far <= 74 * big / 100):
        return show(74 * w / 100 >= e, using=[74 * w * far / 100 >= e * far])
