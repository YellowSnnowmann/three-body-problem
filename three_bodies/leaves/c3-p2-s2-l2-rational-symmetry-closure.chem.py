"""Exact algebra behind c3-p2-s2-l2-rational-symmetry-closure.md.

Checked here (polynomial or rational identities, planar components):
 - a Pythagorean rotation (a, b) has entries with unit norm, and keeps dot products;
 - the Newtonian pair acceleration m*D/|D|^3 transforms with the factor lambda^-4 under
   x -> lambda^2 x, t -> lambda^3 t (lambda > 0), and with the factor mu^2 under m -> mu^2 m,
   t -> t/mu, positions fixed;
 - the outer energy F = v^2 + b^2/S^2 - 2K/S gets the factor lambda^-2 (length scaling)
   or mu^2 (mass scaling), so F = 0 is kept;
 - the radial speed keeps its sign iff lambda > 0 (the sign trap: lambda < 0 is time reversal);
 - a scaling c != 1 moves every nonzero relative position; a rotation of order not 1
   moves it too: the integer step behind "(3+4i)^k is never 5^k";
 - the planar orbit test: p' = rho*w*p with |w| = 1 forces |p'|^2 = rho^2 |p|^2.
Joins by reading (no program checks them): the commutation of the flow with the maps
(chain rule and uniqueness of solutions), the transfer of limits (R -> infinity, R' -> 0),
the induction on k, and H16 (e) for the sign of v*. Named sorries below stand for those.
Nothing here is a float run. No outside source was read.
"""

from fractions import Fraction as Q  # F is fluorine in chemlean

from chemlean import *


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
def length_scaling_maps_the_pair_acceleration_to_the_pair_acceleration():
    """x' = lam^2 x, t' = lam^3 t, lam > 0. Left: (lam^2/lam^6) A. Right: m (lam^2 D)/(lam^2 d)^3
    with A = m D/d^3 and d > 0 the pair distance. They are equal."""
    lam, m, dd, d = (unknown(n) for n in ("lam", "m", "D", "d"))
    with given(lam > 0, d > 0):
        a = m * dd / d**3
        left = lam**2 / lam**6 * a
        right = m * (lam**2 * dd) / (lam**2 * d) ** 3
        return show(left == right)


@theorem
def mass_scaling_maps_the_pair_acceleration_to_the_pair_acceleration():
    """y(s) = x(mu s), masses mu^2 m, positions fixed. Left: mu^2 A. Right: (mu^2 m) D/d^3."""
    mu, m, dd, d = (unknown(n) for n in ("mu", "m", "D", "d"))
    with given(mu > 0, d > 0):
        a = m * dd / d**3
        return show(mu**2 * a == (mu**2 * m) * dd / d**3)


@theorem
def length_scaling_multiplies_the_outer_energy_by_lam_to_the_minus_two():
    """F = |V|^2 - 2K/S. Under the length scaling |V| -> |V|/lam, S -> lam^2 S, K fixed, so
    |V|^2 - 2K/S -> (|V|^2 - 2K/S)/lam^2. W2 stands for |V|^2."""
    lam, s, k, w2 = (unknown(n) for n in ("lam", "S", "K", "W2"))
    with given(lam > 0, s > 0):
        return show(w2 / lam**2 - 2 * k / (lam**2 * s) == (w2 - 2 * k / s) / lam**2)


@theorem
def mass_scaling_multiplies_the_outer_energy_by_mu_squared():
    """|V| -> mu |V|, K -> mu^2 K, S fixed: |V|^2 - 2K/S -> mu^2 (|V|^2 - 2K/S). F = 0 is kept."""
    mu, s, k, w2 = (unknown(n) for n in ("mu", "S", "K", "W2"))
    with given(mu > 0, s > 0):
        return show(mu**2 * w2 - 2 * mu**2 * k / s == mu**2 * (w2 - 2 * k / s))


@theorem
def the_radial_speed_keeps_its_sign_under_length_scaling_with_positive_lam():
    """R' -> R'/lam. If R' > 0 and lam > 0 then R'/lam > 0."""
    r1, lam = unknown("Rp"), unknown("lam")
    with given(r1 > 0, lam > 0):
        return show(r1 / lam > 0)


@theorem
def a_negative_lam_flips_the_radial_speed_which_is_time_reversal():
    """If R' > 0 and lam < 0 then R'/lam < 0. So 'x -> lam^2 x, v -> v/lam' with lam < 0 sends
    an outbound section point (R' = v* > 0) to an inbound one. It is time reversal composed
    with a scaling, and it leaves Z_sec. The group needs lam > 0, mu > 0."""
    r1, lam = unknown("Rp"), unknown("lam")
    with given(r1 > 0, lam < 0):
        return show(r1 / lam < 0)


@theorem
def a_scaling_other_than_one_moves_every_nonzero_position():
    """c = lam^2 != 1 and x != 0 give c x != x (one coordinate). So the G_Q orbit of a start with
    a nonzero relative position is infinite: take c = 4^j, j = 1, 2, ..."""
    c, x = unknown("c"), unknown("x")
    with given(c > 1, x > 0):
        return show(c * x > x)


@theorem
def the_class_mod_5_of_a_plus_2b_is_kept_by_multiplying_with_3_plus_4i():
    """(a + b i)(3 + 4 i) = (3a - 4b) + (4a + 3b) i. Then (3a-4b) + 2(4a+3b) = (a + 2b) + 10 a.
    So a + 2b mod 5 is kept. It is 1 at k = 0, hence 1 for every k, while 5^k + 2*0 is 0 mod 5
    for k >= 1. So (3+4i)^k = 5^k is impossible for k >= 1: the rotation (3+4i)/5 has infinite
    order (the induction on k is by hand)."""
    a, b = unknown("a"), unknown("b")
    return show((3 * a - 4 * b) + 2 * (4 * a + 3 * b) == (a + 2 * b) + 10 * a)


@theorem
def the_planar_orbit_test_forces_the_modulus_ratio_to_be_a_rational_square():
    """p' = rho w p with w a unit complex number (w1^2 + w2^2 = 1) and rho > 0 gives
    |p'|^2 = rho^2 |p|^2. With rho = lam^2 the ratio |p'|^2/|p|^2 is lam^4: a rational 4th power."""
    p1, p2, w1, w2, rho = (unknown(n) for n in ("p1", "p2", "w1", "w2", "rho"))
    with given(w1 * w1 + w2 * w2 == 1):
        q1 = rho * (w1 * p1 - w2 * p2)
        q2 = rho * (w1 * p2 + w2 * p1)
        return show(q1 * q1 + q2 * q2 == rho * rho * (p1 * p1 + p2 * p2))


@theorem
def the_kepler_example_has_a_scaled_copy_with_the_same_zero_outer_energy():
    """K = 5, S = 10, v = 3/5, b/S = 4/5 (F = 0, r2-g5-p2-rational-points-on-sigma 3.2). Scale with
    lam = 2: S = 40, speed^2 = 1/4 * 1 = 1/4, K = 5: 1/4 - 10/40 = 0. Mass scaling mu = 3: K = 45,
    speed^2 = 9, S = 10: 9 - 90/10 = 0. Zero outer energy is kept; whether the point is on Sigma
    is not decided by this."""
    lam_side = Q(1, 4) - 2 * 5 / Q(40) == 0
    mu_side = 9 - 2 * 45 / Q(10) == 0
    return show(lam_side and mu_side)


@theorem
def the_flow_commutes_with_G_Q_up_to_a_time_reparametrisation():
    """g o phi_t = phi_{c t} o g for each generator, c = lam^3, 1/mu, or 1. The algebra of the
    vector field is checked above. The step from the field to the flow is the chain rule plus
    uniqueness of solutions of the noncollision ODE. Hand, standard, shown in section 2."""
    return sorry("chain rule and uniqueness of solutions: conjugacy of the flows (hand, section 2)")


@theorem
def parabolic_final_escape_is_kept_by_each_generator():
    """Relative distances scale by a positive constant, relative speeds by a positive constant,
    rotations keep both: so 'a relative distance -> infinity and its relative speed -> 0 as
    t -> infinity' is kept (hand, section 3, uses the definition of Z)."""
    return sorry("transfer of the limit R -> infinity, R' -> 0 along the conjugacy (hand, section 3)")


@theorem
def sigma_has_positive_radial_speed_so_time_reversal_leaves_z_sec():
    """H16 (e): v* in [1/sqrt S, 3/sqrt S), so every point of Sigma_S has R' = v* > 0. Time
    reversal sends R' to -R' < 0. So T(Z_sec) misses Z_sec (join: H16 (e), read as quoted)."""
    return sorry("H16 (e) bracket of v*, read via the P2 leaves; note 16 not read")


@theorem
def z_or_z_sec_is_in_finitely_many_orbits_or_not():
    """Whether Z / G_Q is finite. Not decided here; the question itself."""
    return sorry("is Z / G_Q finite? Same open question as the existence of Z (c3-p2).")
