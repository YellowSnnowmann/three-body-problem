"""Lemma b4-a-admission-invariant-circle: the certified invariant-circle admission.

Node A (admission), residual a-admission-r19, core c1-drift, strategy B (exact invariant objects in the
equal-mass isosceles family). Status: proved-conditional, with a corrected verdict and a precise
obstruction. See the .md for the full proof, the correction, and the joins.

The claim. An invariant Jordan curve Gamma of the first-return map P in the section Sigma+ = {zeta = 0,
p_z > 0}, with two certified escape witnesses on its far side, traps every orbit that starts on its near
side: sup_t |zeta| <= Z_T = max over the swept torus T. At every turn the pair energy margin obeys
u = 2 al/rho >= u_* = 2 al/sqrt(r_+^2 + Z_T^2), which is POSITIVE for every height bound Z_T >= 0. This
program checks the algebra the theorem rests on, the exact arithmetic of the quoted instance, and the new
positivity and monotonicity facts that correct the earlier "both arms" reading (see the .md, section 4).

Joins by reading, not checked by this program (all written out in the .md, sections 2 and 3):
- J1. In regime B the energy level M = {H = E} is homeomorphic to S^2 x R, keeping zeta as the line
  coordinate (the explicit map Theta). The program checks the algebra it rests on: strict convexity in
  q = 1/r, a nonempty slice at every height, and a nonzero slope at the ends.
- J2. The suspension of Gamma is a compact, connected, embedded, invariant surface T with T meet Sigma+ =
  Gamma (first-return property plus transversality). By hand.
- J3. T separates M = S^2 x R into exactly two components V, W, with the two local sides of T near a point
  of Gamma in different ones. This is the named sorry jordan_brouwer_separation_of_the_swept_torus.
- J4. A solution that stays in a compact part of the domain exists for all time. Textbook ODE; by hand.
- J5. The section, the disc D, the bounds r_- <= r <= r_+ at every state, and the concavity return
  argument are from c1-b4; read, not rechecked here.

Named sorries (external theorems, not re-proved):
- jordan_brouwer_separation_of_the_swept_torus (J3; the torus case of the Jordan-Brouwer separation
  theorem, equivalently Alexander duality over the rationals). Statement cited; proof not checked.
- a_posteriori_kam_installs_an_invariant_circle (Figueras-Haro-Luque Thm 2.5, n = 1). Statement cited; the
  constants C1, C2 are not transcribed; the proof is not checked.

No float is used. The float collar runs of c1-b5 section 7 are evidence only and appear nowhere here.
"""

from chemlean import *

q, s, Z, al, w, E, h, Fs, q1, qs, d = [
    unknown(x) for x in ("q", "s", "Z", "al", "w", "E", "h", "Fs", "q1", "qs", "d")
]
r, zeta, rho, R, S1v, ZT, u, Hb, Kz, mu = [
    unknown(x) for x in ("r", "zeta", "rho", "R", "S1v", "ZT", "u", "Hb", "Kz", "mu")
]


# --- Named sorries: the two external theorems the admission rests on ---------------------------------------
@theorem
def jordan_brouwer_separation_of_the_swept_torus():
    """M = {H = E} is homeomorphic to S^3 minus two points (join J1, checked in part 1 below). T is a
    compact, connected, orientable surface (a torus), hence its complement in M has exactly two components
    V and W, T is the frontier of each, and the two local sides of T near a point of Gamma lie in different
    ones. This is the torus case of Jordan-Brouwer separation, equivalently Alexander duality
    H~_0(M minus T; Q) = H~^2(T; Q) = Q. Statement cited; proof not checked."""
    return sorry(
        "Jordan-Brouwer/Alexander duality: a compact connected orientable surface T in S^2 x R splits it into exactly two components V and W, frontier T, local sides apart"
    )


@theorem
def a_posteriori_kam_installs_an_invariant_circle():
    """Figueras-Haro-Luque, Rigorous computer-assisted application of KAM theory, Thm 2.5 with n = 1. If
    an exact symplectic analytic annulus map F, an approximately invariant analytic graph K with defect E
    on a complex strip of width rho, a twist bound |<T>^-1| < sigma_T and a (gamma, tau)-Diophantine omega
    satisfy C1 |E| / (gamma^4 rho^(4 tau)) < 1, then there is an F-invariant analytic circle K_inf with
    |K_inf - K| < C2 |E| / (gamma^2 rho^(2 tau)) on a strip of width rho_inf. C1, C2 are FHL eqs. (72),
    (73). Statement cited; not re-proved; constants not transcribed."""
    return sorry(
        "FHL Thm 2.5, n = 1: small defect + twist + Diophantine omega give a true F-invariant circle within C2 |E| / (gamma^2 rho^(2 tau))"
    )


# --- Part 1: the height slices of the energy level (join J1: M is S^2 x R) ---------------------------------
# On zeta = Z, with q = 1/r and s = sqrt(1 + Z^2 q^2), the radial potential is
#     F_Z(q) = w^2 q^2 / 4 - q / 2 - 2 al (q/s),    (q/s)' = 1/s^3.
@theorem
def third_body_term_has_slope_one_over_s_cubed():
    """h = q/s with s' = Z^2 q/s has h' = 1/s^3."""
    with given(s > 0, s * s == 1 + Z * Z * q * q):
        slope = change(q / s, [(q, 1), (s, Z * Z * q / s)])
        return show(slope == 1 / s**3)


@theorem
def third_body_term_is_concave_in_q():
    """(1/s^3)' = -3 Z^2 q / s^5 <= 0 for q > 0, s > 0, so -2 al (q/s) is convex (its second slope is
    non-negative)."""
    with given(s > 0, q > 0, s * s == 1 + Z * Z * q * q):
        curve = change(1 / s**3, [(q, 1), (s, Z * Z * q / s)])
        return show(curve == -3 * Z * Z * q / s**5) and show(curve <= 0)


@theorem
def radial_potential_is_strictly_convex_in_q():
    """F_Z'' = w^2/2 + 6 al Z^2 q / s^5 > 0 for w > 0, al > 0, q > 0, s > 0."""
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
    """In regime B (kappa = w^2 |E| < 1/4, E < 0) the potential at q = 1/w^2 is -1/(4 w^2) - 2 al h with
    h > 0, which is below E. So every height slice contains a state with E - F > 0, at every height Z."""
    with given(w > 0, E < 0, al > 0, h > 0, w * w * (-E) < exact("1/4")):
        return show(-1 / (4 * w * w) - 2 * al * h < E)


@theorem
def convex_potential_crosses_the_level_with_nonzero_slope():
    """F convex, F(qs) = Fs < E = F(q1), slope d = F'(q1). Convexity gives Fs >= E + d (qs - q1), so
    d (qs - q1) < 0: F' is nonzero at each end, and E - F vanishes only at the two ends q_a, q_b."""
    with given(Fs < E, Fs >= E + d * (qs - q1)):
        return show(d * (qs - q1) < 0)


@theorem
def raised_height_shrinks_the_slice_interval():
    """At fixed r, z1^2 >= z0^2 gives rho1 >= rho0 and -2 al/rho1 >= -2 al/rho0. So F rises with |zeta|,
    the sublevel interval in q shrinks with |zeta|, and every slice above a height meets the core
    {F_0 < E}. This is the step that makes M_{>c} = M meet {|zeta| > c} connected (join J1)."""
    z0, z1, rho0, rho1 = [unknown(x) for x in ("z0", "z1", "rho0", "rho1")]
    with given(
        al > 0,
        rho0 > 0,
        rho1 > 0,
        rho0 * rho0 == r * r + z0 * z0,
        rho1 * rho1 == r * r + z1 * z1,
        z1 * z1 >= z0 * z0,
        example=[al == 1, r == 3, z0 == 0, z1 == 4, rho0 == 3, rho1 == 5],
    ):
        step = show(rho1 >= rho0)
        return step and show(-2 * al / rho1 >= -2 * al / rho0, using=[step])


# --- Part 2: the admission logic ----------------------------------------------------------------------------
# The trap says every point of the near side A has |zeta| <= Z_T. The far section is {R = |zeta| = S1}.
# An M1 orbit launches, so it has |zeta| = S1 at some time, hence sup_t |zeta| >= S1. These two force the
# no-decision (vacuity) verdict when Z_T < S1.


@theorem
def trapped_point_has_bounded_absolute_height():
    """|zeta| <= Z_T, written as zeta <= Z_T and -zeta <= Z_T, gives zeta^2 <= Z_T^2 when Z_T >= 0. So a
    trapped orbit's height square is bounded by Z_T^2, and the bound is symmetric in the two signs."""
    with given(zeta <= ZT, -zeta <= ZT, ZT >= 0):
        return show(zeta * zeta <= ZT * ZT)


@theorem
def no_upward_launch_under_the_bound():
    """If zeta <= Z_T and Z_T < S1 then zeta < S1: an orbit trapped below Z_T never reaches the far
    section going up."""
    with given(zeta <= ZT, ZT < S1v):
        return show(zeta < S1v)


@theorem
def no_downward_launch_under_the_bound():
    """If -zeta <= Z_T and Z_T < S1 then -zeta < S1: the same going down."""
    with given(-zeta <= ZT, ZT < S1v):
        return show(-zeta < S1v)


@theorem
def a_launch_reaches_the_far_section():
    """An outward crossing of the far section has R = S1 with R = |zeta|, so it has |zeta| = S1 at that
    time; hence an orbit with a launch has sup_t |zeta| >= S1."""
    za = unknown("za")
    with given(za == S1v):
        return show(za >= S1v)


@theorem
def a_launch_inside_the_trap_requires_the_height_bound_to_reach_the_far_section():
    """The trap gives zeta <= Z_T. If a trapped point also has zeta = S1 (a launch height), then
    S1 <= Z_T. So a launch inside the trapped side forces the height bound Z_T >= S1: the Z_T < S1 arm is
    the only arm the format alone decides, and the Z_T >= S1 arm is not excluded (correction of the
    earlier 'both arms' reading)."""
    with given(zeta <= ZT, zeta == S1v):
        return show(S1v <= ZT)


@theorem
def the_circle_format_decides_no_m1_start_below_the_threshold():
    """Combine: a trapped start has zeta <= Z_T and -zeta <= Z_T; if Z_T < S1 then zeta < S1 and -zeta < S1
    always, so the far section {|zeta| = S1} is never met. An M1 start needs a launch, i.e. |zeta| = S1 at
    some time. So no M1 start lies in the trapped near side A. This is the no-decision verdict for M1.
    It is the ONLY arm the format alone decides; see the theorem just above."""
    with given(zeta <= ZT, -zeta <= ZT, ZT < S1v):
        up = show(zeta < S1v)
        down = show(-zeta < S1v)
        return up and down and show(zeta < S1v, using=[up])


# --- Part 3: the margin at a turn from the height bound -----------------------------------------------------
@theorem
def margin_is_the_third_body_potential_at_a_turn():
    """E = Hb + Kz - 2 al/rho with Kz = pz^2/(2 mu) >= 0 gives u = Hb - E = 2 al/rho - Kz. At a turn
    pz = 0, so Kz = 0 and u = 2 al/rho > 0."""
    with given(rho > 0, al > 0, Kz >= 0):
        with given(E == Hb + Kz - 2 * al / rho):
            general = show(Hb - E == 2 * al / rho - Kz)
        with given(E == Hb - 2 * al / rho):
            at_turn = show(Hb - E > 0)
        return general and at_turn


@theorem
def height_bound_gives_the_uniform_margin_at_every_turn():
    """rho^2 = r^2 + zeta^2 with 0 < r <= R and zeta^2 <= Z_T^2, S > 0, S^2 = R^2 + Z_T^2. Then rho <= S
    and u = 2 al/rho >= 2 al/S = 2 al/sqrt(R^2 + Z_T^2). This is u_* for every turn, whatever its index n."""
    with given(
        al > 0,
        r > 0,
        r <= R,
        zeta * zeta <= ZT * ZT,
        rho > 0,
        rho * rho == r * r + zeta * zeta,
        S1v > 0,
        S1v * S1v == R * R + ZT * ZT,
        example=[al == 1, r == 3, R == 3, zeta == 4, ZT == 4, rho == 5, S1v == 5],
    ):
        step = show(rho <= S1v)
        return step and show(2 * al / rho >= 2 * al / S1v, using=[step])


@theorem
def the_uniform_margin_is_positive_for_every_height_bound():
    """The trap's margin u_* = 2 al/sqrt(r_+^2 + Z_T^2) is positive for EVERY height bound Z_T >= 0, with
    no condition Z_T < S1. With al > 0, R = r_+ > 0, Z_T >= 0, S > 0, S^2 = R^2 + Z_T^2, we have
    2 al/S > 0. So the format delivers a positive uniform turn margin to the whole trapped side
    whether or not Z_T < S1: it is not inapplicable when Z_T >= S1."""
    S = unknown("S")
    with given(al > 0, R > 0, ZT >= 0, S > 0, S * S == R * R + ZT * ZT):
        return show(2 * al / S > 0)


@theorem
def a_smaller_height_bound_gives_a_larger_margin():
    """S1, S2 > 0 with S1^2 = R^2 + Z1^2, S2^2 = R^2 + Z2^2, 0 <= Z1 < Z2 give S1 < S2, hence
    2 al/S1 > 2 al/S2: the margin falls as the height bound rises. So the collar's small Z_T gives the
    LARGER margin over the trapped side; the margin is not lost in the Z_T >= S1 arm, it is only weaker."""
    S1b, S2b, Z1, Z2 = [unknown(x) for x in ("S1b", "S2b", "Z1", "Z2")]
    with given(
        al > 0,
        R > 0,
        S1b > 0,
        S2b > 0,
        Z1 >= 0,
        Z2 >= 0,
        Z1 < Z2,
        S1b * S1b == R * R + Z1 * Z1,
        S2b * S2b == R * R + Z2 * Z2,
        example=[al == 1, R == 5, Z1 == 0, Z2 == 12, S1b == 5, S2b == 13],
    ):
        step = show(S1b < S2b)
        return step and show(2 * al / S1b > 2 * al / S2b, using=[step])


@theorem
def a_high_turn_margin_keeps_turns_below_the_far_section():
    """At a turn pz = 0: u rho = 2 al with rho > 0, al > 0 (margin_is_the_third_body_potential_at_a_turn).
    If u > 2 al/S1 with S1 > 0, then rho < S1. With 0 <= r < rho and zeta^2 = rho^2 - r^2, then
    zeta^2 < S1^2: the turn is below the far section. This is the exact criterion behind Theorem N: the
    trapped side reaches |zeta| = S1 only if its turns have margin u <= 2 al/S1, i.e. only if Z_T >= S1."""
    Sl = unknown("Sl", above=0)
    rho_p = unknown("rho_p", above=0)
    with given(
        al > 0,
        r >= 0,
        r < rho_p,
        u * rho_p == 2 * al,
        u > 2 * al / Sl,
        zeta * zeta == rho_p * rho_p - r * r,
        example=[al == 1, rho_p == 5, u == 2 * 1 / 5, r == 3, zeta == 4, Sl == 6],
    ):
        step = show(rho_p < Sl)
        return step and show(zeta * zeta < Sl * Sl)


# --- Part 4: the exact arithmetic of the quoted instance -----------------------------------------------------
# alpha = 1, varpi = 1/2, E = -4/5. Regime B: kappa = varpi^2 |E| = 1/5 < 1/4. Far section
# S1 = 8 (1 + 2 alpha)/|E| = 30. The collar bound from c1-b5 section 7 is Z_T = 4/5.
@theorem
def the_quoted_instance_is_regime_b():
    """varpi = 1/2, E = -4/5 give kappa = varpi^2 |E| = 1/5, and 1/5 < 1/4: regime B."""
    return show(exact("1/4") * exact("4/5") == exact("1/5")) and show(
        exact("1/4") * exact("4/5") < exact("1/4")
    )


@theorem
def the_quoted_instance_far_section_radius():
    """alpha = 1, |E| = 4/5 give S1 = 8 (1 + 2 alpha)/|E| = 8 * 3 * 5/4 = 30."""
    return show(8 * (1 + 2 * exact("1")) / exact("4/5") == exact("30"))


@theorem
def the_quoted_collar_bound_is_below_the_far_section():
    """Z_T = 4/5 < 30 = S1 at the quoted instance, so the circle format decides no M1 start there (part 2).
    This is a comparison of exact rationals, not a proof that the collar's circles exist."""
    return show(exact("4/5") < exact("30"))


# --- Part 5: the conditional main theorem -------------------------------------------------------------------
@theorem
def the_certified_invariant_circle_admission():
    """The admission, as a plan. If the a posteriori KAM step installs an invariant circle Gamma (named
    sorry), the swept torus separates M (named sorry), and the finite checks (Approx, Small, Start,
    Witness+, Witness- and the tube) pass, then every orbit through the near side A has |zeta| <= Z_T for
    all time and u >= 2 al/sqrt(r_+^2 + Z_T^2) at every turn, a POSITIVE margin for every Z_T >= 0. The
    algebra steps are the theorems above; the topology (J1 to J4) is by hand. The M1-relevant arm is
    Z_T >= S1, which needs a circle of that height; no such circle is certified (see the .md, section 6)."""
    return (
        a_posteriori_kam_installs_an_invariant_circle()
        and jordan_brouwer_separation_of_the_swept_torus()
        and radial_potential_is_strictly_convex_in_q()
        and every_height_slice_is_nonempty_in_regime_b()
        and convex_potential_crosses_the_level_with_nonzero_slope()
        and raised_height_shrinks_the_slice_interval()
        and trapped_point_has_bounded_absolute_height()
        and no_upward_launch_under_the_bound()
        and height_bound_gives_the_uniform_margin_at_every_turn()
        and the_uniform_margin_is_positive_for_every_height_bound()
    )
