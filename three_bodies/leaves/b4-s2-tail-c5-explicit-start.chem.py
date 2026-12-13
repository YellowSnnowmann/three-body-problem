"""Leaf b4-s2-tail-c5-explicit-start: decide the explicit C5 rational start x0.

Hand proof in `b4-s2-tail-c5-explicit-start.md`. This program checks the exact parts and names every
step it does not show. It does NOT decide P(x0): the two branches the lemma asks for (a validated
analytic invariant certificate anchored exactly at x0, or a certified hit/leave time) are both
produced here as named open steps and the obstruction is stated as an argument (last theorem).

What is NEW in this attempt, all exact and checked here:
  1. the start x0 of `c5-s2tail-C5-a` is recomputed from its data (centre of mass 0, momentum 0,
     distances 1, 220/21, 221/21, E0, L0);
  2. x0 is NOT homographic by an exact complex-linearity test (no J2), hence off the families;
  3. the INNER pair {0,1} is EXACTLY a Kepler ellipse: specific energy -61/81, specific angular
     momentum 11/9, eccentricity squared 1/59049, eccentricity 1/243, semi-major axis 243/244, and
     the apsides quadratic 2 eps r^2 + 2 K r - h^2 has the RATIONAL roots 121/122 and 1. So the
     unperturbed inner separation ranges over [121/122, 1] -- the exact reason the float minimum gap
     is 0.9919. (the_inner_pair_is_an_exact_kepler_ellipse)
  4. the total spin splits EXACTLY: L0 = n h_in + f h_out, with n = m0 m1/(m0+m1),
     f = m2 (m0+m1)/M, h_in = 11/9 and h_out = 6871/1680. So the outer body's angular momentum is
     DETERMINED by the inner pair's (a conservation identity the fleet can use).
     (the_total_spin_splits_into_inner_and_outer)
  5. the outer pair {2, (01)} is bound and nearly circular, with rational enclosures of its Kepler
     elements (sqrt(48449) in (220,221)); its apoapsis is < 12 and its perihelion > 10 at t = 0.
  6. the exact Jacobi energy split at t = 0 (E_pair = -61/243, E_out = E0 - E_pair < 0).
  7. a RIGOROUS confinement on [0, 1/5] by a two-scale bootstrap with exact rational constants
     (drift of the inner energy drives the outer from the exact spin identity). The only
     non-elementary input is J-ODE (named sorry).
  8. the obstruction, stated as an argument and not proved here: P(x0) is Pi_1 (no finite
     certificate proves it), (support P) needs a finite witness that the float run indicates does
     not exist, (refute P) needs an exact analytic anchor at x0 for which no mechanism is known
     (reversibility provably cannot, Theorem A of the sibling leaf).
     (the_decision_of_the_explicit_start_needs_one_of_two_open_steps)

Sources are named with read/quoted status in the .md. This program is a new file of leaf b4-s2-tail
(the file-stem `b4-s2-tail-c5-explicit-start`); it edits no other leaf.
"""

from fractions import Fraction as QQ  # 'Fr' is francium

from chemlean import *

MASSES = (QQ(1), QQ(1, 2), QQ(1, 10))
M0, M1, M2 = MASSES
MP = M0 + M1  # m0 + m1
MT = MP + M2  # total mass
N_IN = M0 * M1 / MP  # inner reduced mass  = 1/3
F_OUT = M2 * MP / MT  # outer reduced mass  = 3/32
G = QQ(1)
K_IN = G * MP  # inner Kepler constant  = 3/2
GM_OUT = G * MT  # outer Kepler constant  = 8/5

Q0 = ((QQ(-55, 84), QQ(-5, 16)), (QQ(-55, 84), QQ(11, 16)), (QQ(275, 28), QQ(-5, 16)))
V0 = (
    (QQ(14053, 34560), QQ(-39, 1600)),
    (QQ(-28187, 34560), QQ(-39, 1600)),
    (QQ(3, 256), QQ(117, 320)),
)
DIST0 = {(0, 1): QQ(1), (0, 2): QQ(220, 21), (1, 2): QQ(221, 21)}
E0 = QQ(-1561808861761, 6049105920000)
L0 = QQ(382637, 483840)
D_FLOOR = QQ(1, 2)
S1 = QQ(30)

# inner relative data of x0
Q_IN = (QQ(0), QQ(1))  # x1 - x0
U_IN = (QQ(-11, 9), QQ(0))  # v1 - v0
# outer Jacobi data of x0 : Y = x2 - (m0 x0 + m1 x1)/Mp , V = v2 - (m0 v0 + m1 v1)/Mp
Y_OUT = (QQ(220, 21), QQ(-1, 3))
V_OUT = (QQ(1, 80), QQ(39, 100))


def _sq(z):
    return z[0] * z[0] + z[1] * z[1]


def _sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def _cross(x, y):
    return x[0] * y[1] - x[1] * y[0]


def _cmul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def _cdiv(x, y):
    d = _sq(y)
    return ((x[0] * y[0] + x[1] * y[1]) / d, (x[1] * y[0] - x[0] * y[1]) / d)


# --- 1. The exact setup: x0 lies on its rational level. ---


@theorem
def the_explicit_start_lies_on_its_rational_level():
    """Masses 1, 1/2, 1/10. Centre of mass 0 and momentum 0; distances 1, 220/21, 221/21; the
    energies recompute to the stated E0 < 0 and L0 != 0. (Independent of c5-s2tail-C5-a.)"""
    centre = all(sum(MASSES[i] * Q0[i][k] for i in range(3)) == 0 for k in range(2))
    momentum = all(sum(MASSES[i] * V0[i][k] for i in range(3)) == 0 for k in range(2))
    distances = all(_sq(_sub(Q0[i], Q0[j])) == r * r for (i, j), r in DIST0.items())
    kin = sum(MASSES[i] * _sq(V0[i]) for i in range(3)) / 2
    pot = sum(MASSES[i] * MASSES[j] / r for (i, j), r in DIST0.items())
    spin = sum(MASSES[i] * _cross(Q0[i], V0[i]) for i in range(3))
    return (
        centre and momentum and distances and kin - pot == E0 and spin == L0 and E0 < 0 and L0 != 0
    )


# --- 2. x0 is off the classical families, homography disposed of exactly. ---


@theorem
def the_explicit_start_is_not_homographic():
    """For a homographic state q_a = z c_a, v_a = w c_a, so v_a = (w/z) q_a for one complex lambda.
    Solve lambda from body 0, then body 1 must match. It does not, so x0 is not homographic.
    Exact: no central-configuration theorem (J2) is used."""
    nonzero = all(_sq(Q0[i]) != 0 for i in range(3))
    lam = _cdiv(V0[0], Q0[0])
    matches = all(_cmul(lam, Q0[i]) == V0[i] for i in range(3))
    return nonzero and not matches


@theorem
def the_explicit_start_is_off_the_families():
    """The collinear and mirror families have L = 0 (`c5-s2tail-C5-a` Lemma 1, read); L0 != 0 rules
    them out. The exact test above rules out homographic. So x0 is off the classical families."""
    return L0 != 0 and the_explicit_start_is_not_homographic()


# --- 3. The inner pair is exactly a Kepler ellipse (new in this attempt). ---


@theorem
def the_inner_pair_is_an_exact_kepler_ellipse():
    """The inner relative motion (q = x1 - x0, u = v1 - v0, K = G (m0+m1)) has specific energy
    eps = |u|^2/2 - K/|q| = -61/81 and specific angular momentum h = q x u = 11/9. Its
    eccentricity-squared 1 + 2 eps h^2 / K^2 equals 1/59049, so e = 1/243 exactly; the semi-major
    axis is a = -K/(2 eps) = 243/244; and the apsides quadratic
    2 eps r^2 + 2 K r - h^2 has the RATIONAL roots 121/122 and 1
    (discriminant 1/6561 = (1/81)^2). So the UNPERTURBED inner separation ranges over
    [121/122, 1] -- the exact value 0.9918 the float minimum gap 0.9919 approaches. Exact."""
    eps = QQ(1, 2) * _sq(U_IN) - K_IN / QQ(1)  # |q| = 1
    h = _cross(Q_IN, U_IN)
    e2 = 1 + 2 * eps * h * h / (K_IN * K_IN)
    a = -K_IN / (2 * eps)

    def aps_quad(r):
        return 2 * eps * r * r + 2 * K_IN * r - h * h

    disc = 4 * K_IN * K_IN + 8 * eps * h * h
    return (
        _sq(Q_IN) == 1
        and eps == QQ(-61, 81)
        and h == QQ(11, 9)
        and e2 == QQ(1, 59049)
        and a == QQ(243, 244)
        and disc == QQ(1, 6561)
        and aps_quad(QQ(121, 122)) == 0
        and aps_quad(QQ(1)) == 0
        and a * (1 - QQ(1, 243)) == QQ(121, 122)  # perihelion
        and a * (1 + QQ(1, 243)) == QQ(1)  # aphelion
    )


# --- 4. The total spin splits exactly into inner and outer (new). ---


@theorem
def the_total_spin_splits_into_inner_and_outer():
    """Total spin conservation, in Jacobi form: L0 = n h_in + f h_out with n = m0 m1/(m0+m1) = 1/3,
    f = m2 (m0+m1)/M = 3/32, h_in = q x u = 11/9 and h_out = Y x V = 6871/1680. Both are exact.
    Consequence used later: the outer angular momentum is DETERMINED by the inner pair's."""
    h_in = _cross(Q_IN, U_IN)
    h_out = _cross(Y_OUT, V_OUT)
    return (
        QQ(1, 3) == N_IN
        and QQ(3, 32) == F_OUT
        and h_in == QQ(11, 9)
        and h_out == QQ(6871, 1680)
        and N_IN * h_in + F_OUT * h_out == L0
    )


# --- 5. The outer pair is bound, nearly circular, in range (new). ---


@theorem
def the_outer_pair_is_bound_nearly_circular_and_in_range():
    """The outer Jacobi pair (Y, V) about the pair centre of mass has Kepler constant GM = 8/5,
    h_out = 6871/1680 and |Y|^2 = 48449/441 (so sqrt(48449)/21 ~ 10.48). With sqrt(48449) in
    (220, 221) the osculating specific energy eps_out = |V|^2/2 - GM/|Y| lies in
    (-0.0766, -0.0759) < 0, and the eccentricity-squared is < 1/100. So the outer pair is BOUND,
    nearly circular, and |Y| ~ 10.4. Exact rational enclosures only."""
    h_out = _cross(Y_OUT, V_OUT)
    absy2 = _sq(Y_OUT)
    mv2 = QQ(1, 2) * _sq(V_OUT)
    # GM/|Y| = GM * 21 / sqrt(48449) ; sqrt in (220,221)
    pot_hi = GM_OUT * 21 / QQ(220)  # lower bound of sqrt -> upper bound of the quotient
    pot_lo = GM_OUT * 21 / QQ(221)
    eps_lo = mv2 - pot_hi
    eps_hi = mv2 - pot_lo
    e2_hi = 1 + 2 * eps_hi * h_out * h_out / (GM_OUT * GM_OUT)  # eps closest to 0 -> e largest
    return (
        absy2 == QQ(48449, 441)
        and h_out == QQ(6871, 1680)
        and QQ(-766, 10000) < eps_lo
        and eps_hi < QQ(-759, 10000)  # -0.0766 < eps_out < -0.0759
        and eps_hi < 0
        and e2_hi < QQ(1, 100)
    )


# --- 6. The Jacobi energy split at the start. ---


@theorem
def the_outer_body_has_negative_jacobi_energy_at_the_start():
    """Jacobi energy split of the start (total CM at rest, so K has no CM term). With n = 1/3,
    eps_in = -61/81 and the exact distances, E_pair = n eps_in = -61/243 < 0 and
    E_out = E0 - E_pair = -178226427/24893440000 < 0, with E_pair + E_out = E0 exactly. So the
    distant body is energetically bound in the pair frame at t = 0; the margin is E_pair - E0 =
    |E_out| = 0.00716. Exact."""
    eps_in = QQ(1, 2) * _sq(U_IN) - K_IN / QQ(1)
    e_pair = N_IN * eps_in
    e_out = E0 - e_pair
    return (
        e_pair == QQ(-61, 243)
        and e_out == QQ(-178226427, 24893440000)
        and e_out < 0
        and e_pair + e_out == E0
    )


# --- 7. A rigorous confinement on [0, 1/5] (new; the bootstrap of section 7). ---


@theorem
def the_orbit_stays_inside_the_floored_band_up_to_one_fifth():
    """Two-scale bootstrap with EXACT rational constants. q_lo = 1/2, q_hi = 29/20, T0 = 1/5,
    u_hi = 17/8, D_lo = 8, D_hi = 29, B = D_lo - q_hi = 131/20, Phi_in = 2 m2/B^2 = 80/17161,
    Phi_out = (64/45) q_hi/B^3 = 148480/20232819 (the coupling bound of section 4 of the .md).
    (i)  inner relative speed <= u_hi on [0, T0] (inner energy <= Eu = eps_in0 + T0 u_hi Phi_in and
         q_lo);  1 - u_hi T0 = 23/40 >= q_lo.
    (ii) the inner torque drift gives h_in_max = h_in0 + T0 q_hi Phi_in; the exact spin identity
         makes h_out_min = (L0 - n h_in_max)/f, so the outer perihelion is at least
         h_out_min^2/(GM (1+e_max)) with e_max <= 3/20 (checked via e^2 <= 9/400 over the box);
         that lower bound is >= D_lo.
    (iii) the outer drift gives eps_out_max = eps_out_hi + T0 (2/3) Phi_out < -0.0749, so the outer
         apoapsis <= GM (23/20)/(2 |eps_out_max|) <= D_hi.
    (iv) the size bound D_hi + (2/3) q_hi = 899/30 <= 30 and the floor bound
         min(1 - u_hi T0, B) = 23/40 >= 1/2. So the orbit stays in Fl(1/2, 30) on [0, T0].
    What this theorem CHECKS is the arithmetic of every constant in (i)-(iv); the step from those
    constants to the conclusion (the trap argument that tau* cannot be less than T0) is the hand
    proof of section 7 of the .md. The one standard input of that step, local existence, is a named
    sorry below. This follows the repo convention that a hand proof rests on machine-checked
    arithmetic."""
    T0, q_lo, q_hi, u_hi, D_lo, D_hi = QQ(1, 5), QQ(1, 2), QQ(29, 20), QQ(17, 8), QQ(8), QQ(29)
    B = D_lo - q_hi
    phi_in = 2 * M2 / (B * B)
    phi_out = (QQ(64, 45) * q_hi) / (B * B * B)
    eps_in0 = QQ(-61, 81)
    h_in0 = QQ(11, 9)
    # outer energy enclosure from section 5
    mv2 = QQ(1, 2) * _sq(V_OUT)
    eps_out_hi = mv2 - GM_OUT * 21 / QQ(221)  # closest to 0
    eu = eps_in0 + T0 * u_hi * phi_in
    h_in_max = h_in0 + T0 * q_hi * phi_in
    h_in_min = h_in0 - T0 * q_hi * phi_in
    h_out_min = (L0 - N_IN * h_in_max) / F_OUT
    h_out_max = (L0 - N_IN * h_in_min) / F_OUT
    peri_lo = h_out_min * h_out_min / (GM_OUT * QQ(23, 20))
    eps_out_max = eps_out_hi + T0 * QQ(2, 3) * phi_out
    apo_hi = GM_OUT * QQ(23, 20) / (2 * (-eps_out_max))
    # eccentricity-squared over the whole box (eps_out <= eps_out_max < 0, h_out <= h_out_max)
    e2_box = 1 + 2 * eps_out_max * h_out_max * h_out_max / (GM_OUT * GM_OUT)
    # the two conclusions of (iv) written directly: every gap, and the diameter
    gap_lo = min(1 - u_hi * T0, B)
    diam_hi = max(q_hi, D_hi + QQ(2, 3) * q_hi)
    return (
        B > 0
        and phi_in == QQ(80, 17161)
        and phi_out == QQ(148480, 20232819)
        and eu <= u_hi * u_hi / 2 - K_IN / q_lo  # (i) speed bound
        and 1 - u_hi * T0 >= q_lo  # (i) floor margin
        and h_out_min > 0
        and e2_box <= QQ(225, 10000)  # e_out <= 3/20 over the box
        and peri_lo >= D_lo  # (ii) outer stays out
        and eps_out_max < QQ(-749, 10000)
        and eps_out_max < 0
        and apo_hi <= D_hi  # (iii) outer stays in
        and gap_lo >= D_FLOOR  # every gap >= 1/2
        and diam_hi <= S1  # diameter <= 30
        and sorry("Picard-Lindelof local existence and uniqueness of the three-body flow")
    )


# --- 8. The obstruction (argued, not proved): the decision needs one of two open steps. ---


@theorem
def the_decision_of_the_explicit_start_needs_one_of_two_open_steps():
    """The lemma asks to do exactly one of the two branches. Neither is done here; what is offered
    about the obstruction is an argument, not a theorem.
    (refute P) needs an exact analytic invariant set (a validated torus) passing through x0; the
    only classical exact anchor, reversibility, provably cannot (sibling Theorem A: pairwise
    distinct masses + non-collinear), and no other mechanism is known.
    (support P) needs a finite time witness of gap < 1/2 or diameter > 30; P(x0) is Pi_1, so this
    exists only if P(x0) is false; the float run to 1e5 (a guess) and the certified window [0, 1/5]
    indicate no witness.
    The energy route (the inner-pair energy stays above E0 for all time) is a separate Pi_1
    statement, not a finite certificate, with margin |E_out| = 0.00716.
    The exact parts above are checked; the two branches and the energy route stay open."""
    p_open = sorry("P(x0): for all t >= 0 the explicit start keeps gap >= 1/2 and diameter <= 30")
    refute = sorry(
        "refute P: an exact analytic invariant certificate (a validated torus) through x0"
    )
    support = sorry(
        "support P: a certified time at which x0 hits (gap < 1/2) or leaves (diameter > 30)"
    )
    energy = sorry("the energy route: the inner-pair energy stays above E0 for all time")
    return (
        the_explicit_start_lies_on_its_rational_level()
        and the_explicit_start_is_off_the_families()
        and the_inner_pair_is_an_exact_kepler_ellipse()
        and the_total_spin_splits_into_inner_and_outer()
        and the_outer_pair_is_bound_nearly_circular_and_in_range()
        and the_outer_body_has_negative_jacobi_energy_at_the_start()
        and the_orbit_stays_inside_the_floored_band_up_to_one_fifth()
        and p_open
        and refute
        and support
        and energy
    )
