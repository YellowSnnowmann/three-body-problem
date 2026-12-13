"""Lemma c1-b5-certified-invariant-circle-encloses-start: the checkable parts of the circle certificate.

Status: reduced. See the .md (round 3 rewrite). The new step is Theorem V of the .md: an invariant circle of
the section map, suspended to an invariant torus T in the energy level M, bounds the height of every orbit
that starts on the side of the circle away from two escape witnesses, by Z_T = max of |zeta| over T. It needs
no cover of the closed region, no Theorem A, and no area preservation. This program checks the algebra that
the topology rests on (the height slices of M are spheres, and the parts of M above a height are connected),
the margin at a turn, the inside and outside tests, and the Diophantine constant of the golden mean.

Joins by reading, not checked by this program (all in the .md, section "Joins"):
- J1: M is homeomorphic to S^2 x R in regime B (explicit map, section 2 of the .md), by hand.
- J2: the suspension of an invariant circle of the first return map is an embedded invariant torus T with
  T meet Sigma+ = Gamma, by hand.
- J3: the two local sides of T near a point of Gamma are the two global components of M minus T, by hand
  from Jordan-Brouwer (named sorry below).
- J4: the Hill-region lift: if the base region is connected so is M above a height (section 2), by hand.
- The a posteriori KAM theorem (Figueras, Haro, Luque, arXiv:1601.00084, Theorem 2.5, n = 1) is a named
  sorry. Its statement was read in the previous round. Its proof was not checked. Its constants are not
  transcribed.
- No float is used. The float runs in the .md are evidence only and appear nowhere here.
"""

from chemlean import *

q, s, Z, al, w, E, h, Fs, q1, qs, d = [
    unknown(x) for x in ("q", "s", "Z", "al", "w", "E", "h", "Fs", "q1", "qs", "d")
]
r, z0, z1, rho0, rho1, rho, R, S, pz, mu, Hb = [
    unknown(x) for x in ("r", "z0", "z1", "rho0", "rho1", "rho", "R", "S", "pz", "mu", "Hb")
]
k, dd, sq5, eta, rh, up, I0, I1, v, v0, W = [
    unknown(x) for x in ("k", "dd", "sq5", "eta", "rh", "up", "I0", "I1", "v", "v0", "W")
]


# --- Named sorries -----------------------------------------------------------------------------------------
@theorem
def jordan_brouwer_separation_in_s3():
    """A compact connected smooth surface T embedded in S^3 splits S^3 minus T into exactly two connected open
    sets, and T is the frontier of each; near each point of T the two local sides of T lie in different ones.
    Removing finitely many points off T from an open set of dimension 3 does not disconnect it, so the same
    holds in S^2 x R, which is S^3 minus two points. Also the plane case (Jordan curve theorem), used in an
    open disc. Textbook (Alexander duality). Not looked up, not shown."""
    return sorry("Jordan curve theorem in the plane, and Jordan-Brouwer: a compact connected smooth surface in S^3 (or S^3 minus two points) has two complementary components, with the surface as frontier of each and its two local sides in different ones")


@theorem
def a_posteriori_kam_theorem_for_exact_symplectic_annulus_maps_n_equals_1():
    """FHL Theorem 2.5 with n = 1. If an exact symplectic analytic annulus map F, an approximately invariant
    analytic graph K with defect E on a complex strip of width rho, a twist bound |<T>^-1| < sigma_T and a
    (gamma, tau)-Diophantine omega satisfy C1 |E| / (gamma^4 rho^(4 tau)) < 1, then there is an F-invariant
    analytic circle K_inf with |K_inf - K| < C2 |E| / (gamma^2 rho^(2 tau)) on a strip of width rho_inf.
    C1, C2 are FHL eqs. (72), (73). Not transcribed, not re-proved. Statement read; proof not checked."""
    return sorry("FHL Theorem 2.5, n = 1, with explicit C1, C2: small defect + twist + Diophantine omega give a true invariant circle within C2 |E| / (gamma^2 rho^(2 tau))")


# --- Part 1: the height slices of the energy level are spheres (regime B) ---------------------------------
# On the slice zeta = Z, with q = 1/r and s = sqrt(1 + Z^2 q^2), the radial potential is
#     F(q) = w^2 q^2 / 4 - q / 2 - 2 al h(q),   h(q) = q / s,
# where w = varpi. The slice is {p_r^2/4 + p_z^2/(2 mu) = E - F(q)}.


@theorem
def third_body_term_has_slope_one_over_s_cubed():
    """h = q/s with s' = Z^2 q / s (from s^2 = 1 + Z^2 q^2) has h' = 1/s^3."""
    with given(s > 0, s * s == 1 + Z * Z * q * q):
        slope = change(q / s, [(q, 1), (s, Z * Z * q / s)])
        return show(slope == 1 / s**3)


@theorem
def third_body_term_has_curvature_minus_three_z_squared_q_over_s_to_the_fifth():
    """(1/s^3)' = -3 Z^2 q / s^5, so h'' <= 0 for q > 0 and -2 al h is convex."""
    with given(s > 0, s * s == 1 + Z * Z * q * q):
        curve = change(1 / s**3, [(q, 1), (s, Z * Z * q / s)])
        return show(curve == -3 * Z * Z * q / s**5)


@theorem
def radial_potential_is_strictly_convex_in_q():
    """F'' = w^2/2 + 6 al Z^2 q / s^5 > 0 for w > 0, al > 0, q > 0, s > 0."""
    with given(w > 0, al > 0, q > 0, s > 0):
        return show(w * w / 2 + 6 * al * Z * Z * q / s**5 > 0)


@theorem
def pair_part_has_floor_minus_one_over_four_w_squared():
    """w^2 q^2/4 - q/2 >= -1/(4 w^2), with equality at q = 1/w^2 (the circular pair)."""
    with given(w > 0):
        floor = show(w * w * q * q / 4 - q / 2 >= -1 / (4 * w * w))
        at_circle = w * w * (1 / (w * w)) ** 2 / 4 - (1 / (w * w)) / 2 == -1 / (4 * w * w)
        return floor and show(at_circle)


@theorem
def every_height_slice_is_nonempty_in_regime_b():
    """In regime B (kappa = w^2 |E| < 1/4, E < 0) the radial potential at q = 1/w^2 is
    -1/(4 w^2) - 2 al h with h > 0, which is below E. So every height slice contains a point with
    E - F > 0, at every height Z."""
    with given(w > 0, E < 0, al > 0, h > 0, w * w * (-E) < exact("1/4")):
        return show(-1 / (4 * w * w) - 2 * al * h < E)


@theorem
def convex_potential_crosses_the_level_with_nonzero_slope():
    """F convex, F(qs) = Fs < E = F(q1), slope d = F'(q1). Convexity gives Fs >= E + d (qs - q1). Then
    d (qs - q1) < 0, so d != 0: zeta is a submersion on M, and E - F vanishes only at the two ends."""
    with given(Fs < E, Fs >= E + d * (qs - q1)):
        return show(d * (qs - q1) < 0)


@theorem
def rising_height_raises_the_third_body_potential():
    """At fixed r, z1^2 >= z0^2 gives rho1 >= rho0 and -2 al/rho1 >= -2 al/rho0. So F rises with |zeta|,
    the sublevel interval in q shrinks with |zeta|, and every slice above a height meets the core interval
    {g < E}. This is the step that makes M above a height connected (J4)."""
    with given(
        al > 0, rho0 > 0, rho1 > 0, rho0 * rho0 == r * r + z0 * z0, rho1 * rho1 == r * r + z1 * z1,
        z1 * z1 >= z0 * z0,
        example=[al == 1, r == 3, z0 == 0, z1 == 4, rho0 == 3, rho1 == 5],
    ):
        step = show(rho1 >= rho0)
        return step and show(-2 * al / rho1 >= -2 * al / rho0, using=[step])


# --- Part 2: the margin at a turn from the height bound ---------------------------------------------------
@theorem
def margin_is_the_third_body_potential_at_a_turn():
    """E = Hb + Kz - 2 al/rho, with Kz = pz^2/(2 mu) >= 0 the height kinetic energy, gives
    u = Hb - E = 2 al/rho - Kz. At a turn pz = 0, so Kz = 0 and u = 2 al/rho > 0."""
    Kz = unknown("Kz")
    with given(rho > 0, al > 0, Kz >= 0):
        with given(E == Hb + Kz - 2 * al / rho):
            general = show(Hb - E == 2 * al / rho - Kz)
        with given(E == Hb - 2 * al / rho):
            at_turn = show(Hb - E > 0)
        return general and at_turn


@theorem
def height_bound_gives_an_explicit_margin_at_every_turn():
    """rho^2 = r^2 + zeta^2 with 0 < r <= R and zeta^2 <= Z^2, S > 0, S^2 = R^2 + Z^2. Then rho <= S and
    u = 2 al / rho >= 2 al / S. This is u_* for every turn, whatever its index n."""
    zeta = unknown("zeta")
    with given(
        al > 0, r > 0, r <= R, zeta * zeta <= Z * Z, rho > 0, rho * rho == r * r + zeta * zeta, S > 0,
        S * S == R * R + Z * Z,
        example=[al == 1, r == 3, R == 3, zeta == 4, Z == 4, rho == 5, S == 5],
    ):
        step = show(rho <= S)
        return step and show(2 * al / rho >= 2 * al / S, using=[step])


# --- Part 3: the inside and outside tests (Lemma B of the .md) ---------------------------------------------
@theorem
def cauchy_slope_keeps_the_angle_map_increasing():
    """|u| <= eta on the strip of half width rh gives |u'| <= eta / rh. If eta < rh then 1 + u' > 0."""
    with given(rh > 0, eta >= 0, eta < rh, up * rh >= -eta):
        return show(1 + up > 0)


@theorem
def inside_test_is_sound():
    """v0 >= W on the window, |v - v0| <= eta, and I0 < W - eta. Then the true circle is above I0 there."""
    with given(eta >= 0, v0 >= W, v >= v0 - eta, I0 < W - eta):
        return show(v > I0)


@theorem
def outside_test_is_sound():
    """v0 <= W on the window, |v - v0| <= eta, and I1 > W + eta. Then the true circle is below I1 there.
    This places an escape witness on the other side of Gamma."""
    with given(eta >= 0, v0 <= W, v <= v0 + eta, I1 > W + eta):
        return show(v < I1)


# --- Part 4: the golden mean is (4/11, 1)-Diophantine -------------------------------------------------------
@theorem
def sqrt5_is_below_nine_fourths():
    """sq5 > 0 and sq5^2 <= 5 give sq5 <= 9/4."""
    with given(sq5 > 0, sq5 * sq5 <= 5):
        return show(sq5 <= exact("9/4"))


@theorem
def golden_diophantine_step():
    """k >= 1, 0 < dd <= 1/2, dd (dd + sq5 k) >= 1 (the norm form), sq5 <= 9/4 give k dd >= 4/11."""
    with given(k >= 1, dd > 0, dd <= exact("1/2"), sq5 > 0, sq5 <= exact("9/4"), dd * (dd + sq5 * k) >= 1):
        step1 = show(dd * (exact("1/2") + exact("9/4") * k) >= 1)
        step2 = show(k * dd * (2 + 9 * k) >= 4 * k, using=[step1])
        return step1 and step2 and show(11 * k * dd >= 4, using=[step2])


# --- Part 5: the conditional main theorem ------------------------------------------------------------------
@theorem
def theorem_v_height_and_margin_uniform_in_the_trip_index():
    """Theorem V of the .md, as a plan. If the KAM step gives an invariant circle (named sorry), the torus
    separates M (named sorry), and the finite checks Approx, Small, Start, Witness+, Witness- and Tube pass,
    then |zeta| <= Z_T for all time and u >= 2 al / sqrt(r_+^2 + Z_T^2) at every turn. The algebra steps are
    the theorems above; the topology is by hand (J1 to J4)."""
    return (
        a_posteriori_kam_theorem_for_exact_symplectic_annulus_maps_n_equals_1()
        and jordan_brouwer_separation_in_s3()
        and radial_potential_is_strictly_convex_in_q()
        and every_height_slice_is_nonempty_in_regime_b()
        and convex_potential_crosses_the_level_with_nonzero_slope()
        and rising_height_raises_the_third_body_potential()
        and inside_test_is_sound()
        and outside_test_is_sound()
        and height_bound_gives_an_explicit_margin_at_every_turn()
    )
