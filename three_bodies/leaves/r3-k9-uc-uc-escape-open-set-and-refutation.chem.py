"""Escape trapping and the refutation of the all-time bound on U_c-mid (round 3, k9-uc).

Companion to r3-k9-uc-uc-escape-open-set-and-refutation.md. The md has the proof. This
program checks only the scalar algebra that the hand proof of the trapping lemma uses, and it
names every step it does not show as a sorry.

Joins by reading (no program here checks them):
 1. Units and symbols of note 95 sec 1 (read via r2-g6b-low-spin-plunge-Uc.md, not the note):
    G(m1+m2) = 1, K = 1 + gamma = total mass, E = eps + rho B - Psi conserved.
 2. The calculus facts: the integral of (R1 + c t)^(-n) over t >= 0, the Taylor bound on the
    quadrupole remainder (F homogeneous of degree -2, so D^2 F is homogeneous of degree -4),
    and continuous dependence of a collision-free ODE orbit on finite-horizon data. Textbook,
    not read, and done by hand in the md.
 3. The r(t) lies between the periapsis and apoapsis of the osculating ellipse. The algebra is
    below (part 2). The use of |r'|^2 >= s^2/r^2 is the Lagrange identity of the r2 leaf, which
    is checked there, not here.
Run with --sorries to list every step that is not shown.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Part 1. Closure of the bootstrap on the radial speed of the third body.
# R'' >= -(M/R^2 + Co rbar^2/R^4) while R >= R1 + (v/2) t. Integrating over t >= 0 costs at most
# 2 M'/(v R1) with M' = M + Co rbar^2/(3 R1^2) <= 2 M. The step needs 8 M' <= v^2 R1.
# ---------------------------------------------------------------------------


@theorem
def radial_speed_loss_is_at_most_a_quarter_of_v():
    """If 8 M <= v^2 R1 (v, R1, M > 0) then 2 M/(v R1) <= v/4."""
    M, v, R1 = (unknown(s) for s in ("M", "v", "R1"))
    with given(M > 0, v > 0, R1 > 0, 8 * M <= v**2 * R1):
        return show(2 * M / (v * R1) <= v / 4)


@theorem
def radial_speed_stays_above_three_quarters_of_v():
    """R'(T1) >= v and the loss l <= v/4 give R' >= 3v/4 > v/2: the assumed growth rate v/2 is beaten."""
    v, l, u = (unknown(s) for s in ("v", "l", "u"))
    with given(v > 0, u >= v, l >= 0, l <= v / 4):
        return all([show(u - l >= 3 * v / 4), show(3 * v / 4 > v / 2)])


# ---------------------------------------------------------------------------
# Part 2. Drift of the inner elements, and r between periapsis and apoapsis.
# |eps'| <= 16 m3 vbar rbar/R^3, |s'| <= 16 m3 rbar^2/R^3; over t >= 0 with R >= R1 + (v/2) t the
# integral of R^-3 is at most 1/(v R1^2).
# ---------------------------------------------------------------------------


@theorem
def inner_drift_is_below_the_margin():
    """If 16 m w <= d v R1^2 (all positive) then 16 m w/(v R1^2) <= d."""
    m, w, d, v, R1 = (unknown(s) for s in ("m", "w", "d", "v", "R1"))
    with given(m > 0, w > 0, d > 0, v > 0, R1 > 0, 16 * m * w <= d * v * R1**2):
        return show(16 * m * w / (v * R1**2) <= d)


@theorem
def quadratic_for_the_inner_distance_factors():
    """With e = -eps > 0, K1 = e (q + Q) and s^2 = 2 e q Q:
    2 e (r - q)(Q - r) = 2 K1 r - 2 e r^2 - s^2.  (The right side is >= 0 since |r'|^2 >= s^2/r^2.)"""
    r, e, K1, q, Q, s2 = (unknown(x) for x in ("r", "e", "K1", "q", "Q", "s2"))
    with given(e > 0, K1 == e * (q + Q), s2 == 2 * e * q * Q):
        return show(2 * e * (r - q) * (Q - r) == 2 * K1 * r - 2 * e * r**2 - s2)


@theorem
def distance_lies_between_periapsis_and_apoapsis():
    """If 0 < q <= Q and (r - q)(Q - r) >= 0 then q <= r <= Q.  So the osculating periapsis q is a
    lower bound for the pair distance at every time: no bootstrap on r >= 1 is needed."""
    r, q, Q = (unknown(x) for x in ("r", "q", "Q"))
    with given(q > 0, q <= Q, (r - q) * (Q - r) >= 0):
        return all([show(q <= r), show(r <= Q)])


@theorem
def periapsis_margin_gives_all_pair_distances_above_one():
    """If the inner distance r >= q0 > 1 and the far pair distances are >= R/2 >= R1/2 > 1 then all
    three pair distances exceed one."""
    r, q0, R, R1 = (unknown(x) for x in ("r", "q0", "R", "R1"))
    with given(q0 > 1, r >= q0, R1 > 2, R >= R1, example=[q0 == 2, r == 2, R1 == 3, R == 3]):
        return all([show(r > 1), show(R / 2 > 1)])


# ---------------------------------------------------------------------------
# Part 3. Energy bookkeeping for E <= -1/4 with an escaping third body.
# E = eps_inf + rho B_inf (Psi -> 0). With B_inf > 0 the inner pair must be bound tighter than -1/4.
# ---------------------------------------------------------------------------


@theorem
def total_energy_forces_inner_binding_below_minus_quarter():
    """E = eps + rho B, E <= -1/4, rho > 0, B > 0 imply eps < -1/4. And eps >= -K1/q0 (r >= q0) is
    compatible: the strip -K1/q0 <= eps < -1/4 is non-empty when K1/q0 > 1/4."""
    E, eps, rho, B = (unknown(x) for x in ("E", "eps", "rho", "B"))
    with given(rho > 0, B > 0, E <= exact("-1/4"), E == eps + rho * B,
               example=[rho == 1, B == 1, eps == -2, E == -1]):
        return show(eps < exact("-1/4"))


@theorem
def witness_inner_pair_has_room_for_a_kick():
    """The r2 witness has eps = -37/96, s = 9/8. After a shift of eps by 1/100 the energy is still
    <= -1/4 and 0 < e^2 = 1 + 2 eps s^2 < 1, so the inner orbit is still a bound ellipse. The
    periapsis value itself is not recomputed here."""
    s2 = exact("81/64")
    eps = exact("-37/96") + exact("1/100")
    e2 = 1 + 2 * eps * s2
    return all([show(eps <= exact("-1/4")), show(e2 > 0), show(e2 < 1)])


# ---------------------------------------------------------------------------
# Part 4. Named steps that are not shown.
# ---------------------------------------------------------------------------


@theorem
def kick_gives_a_quantitative_escape_state():
    """NOT shown. For some admissible inner phase phi* of a launch in U_c-mid there is a finite T1
    with: all pair distances > 1 on [0, T1]; at T1 the inner elements are in the margin set of the md
    (sec 3); R(T1) = R1 >= R_*(v) and R'(T1) >= v > 0. This is the quantitative form of the kick
    lemma: the sign and size of f(phi*) A(P) beat |B|, and the exit radius R_e satisfies
    C rbar^2 R_e^-3 < B_out/4. It needs the two kick sorries of the r2 leaf plus the fall tracking."""
    return sorry(
        "kick lemma, quantitative: positive B_out, exit radius with tidal tail below B_out/4, inner margin kept"
    )


@theorem
def quadrupole_remainder_bound():
    """NOT shown here (done by hand in the md, sec 2): |Y'' + K Y/|Y|^3| <= Co |r|^2/R^4 for
    R >= 2|r|, with Co from the sup of |D^2 F| on the unit sphere. Calculus, not checked."""
    return sorry("Taylor remainder for the exact three-body outer acceleration, by hand in the md")


@theorem
def continuous_dependence_on_finite_horizon():
    """NOT shown here (textbook ODE theory, not read): the flow of the collision-free three-body
    equations is continuous in the initial data on [0, T1]."""
    return sorry("continuous dependence of a collision-free orbit on initial data over a finite time")
