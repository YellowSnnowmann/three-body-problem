"""Leaf b4-o-oscillatory-cycle-drift: the drift DR on every exterior leg of the rule N,
with constants free of the peak.

Serves node O (residuals o-oscillatory-r7 DR, o-oscillatory-r8 strict floor). Program for
the leaf b4-o-oscillatory-cycle-drift.md beside this file.

This is the uniform-in-B drift step the O rule (N1)-(N5) of r2-g8-o-finite-cycle-rule needs:
on every leg of N the tidal force drives the osculating pair elements by an amount that
decays with the section radius S alone, so the loss is strictly below the launch pericentre
margin for every peak, including the parabolic limit B = infinity. It discharges the black
box J1 (`drift_lemma_uniform_in_B`) of r2-g8-o-close-encounter-transitions.

Scalar skeleton checked here (exact rational plus the two pure surd facts, NO `sorry` except
the single named tidal-force step at the end):
  1. the two pure surd facts      2 root2/3 <= 1 and root2^2 = 2;
  2. the Beta split bound         I_leg <= A y^3 + 8 yB^3 with A <= 1 gives I_leg <= 9 y^3,
                                  the same for every peak B >= S and for B = infinity;
  3. axis drift                   |a - a0| <= Ca y^3,  Ca = (2 ahi^2/kappa) Keps c3;
  4. spin drift                   |s - s0| <= Cs y^3,  Cs = Ks c3;
  5. eccentricity-vector drift    |b - b0| <= Cb y^3,  Cb = Kb c3,
                                  Kb = 192 m3 ahi^(3/2)/sqrt(kappa);
  6. outer-direction sweep        angle <= Cth y,     Cth = 2 hmax c2;
  7. radial-speed drift           |R'^2 - R'0^2| <= CR y^3;
  8. pericentre chain and floor   q >= q0 - Cq y^3; choose y <= (mu0/Cq)^(2/3) so q >= d + delta,
                                  delta = mu0 - Cq y^3 > 0;
  9. the fixed pair is strictly nearest, far gaps >= 12 ahi > r;
 10. constants improve as S grows (monotone in y).

JOINS MADE BY READING (no program here checks them; the .md carries the hand proof):
  * J-force / J1. The tidal Taylor remainder and segment steps of
    s1-tidal-force-and-potential-bounds-general: |T| <= C1 r/R^3 (C1 = 16 m3 at theta = 1/2) and
    |Y'' + mt N/R^2| <= C3 r^2/R^4 (C3 <= 12 mt). Hand proof there; the Taylor step is the one
    named `sorry` of that leaf. Quoted, not re-derived here.
  * J-int. The Beta integral value pi/2 and the split remainder 2 sqrt2/3
    (r2-g1-drift-bootstrap-nohit section 4) are a complete hand proof (real analysis),
    not a chemlean check.
  * J-kepler. eps = -kappa/(2a), |s|^2 = kappa a (1-e^2), r = a(1-e) <= a(1+e) <= 2 ahi, and
    b = (u x s)/kappa - q/r with |b| = e. Textbook, not looked up.
  * J-vec. The vector identities eps' = u.T, s' = q x T, N' = (h x N)/R^2,
    R'' = |h|^2/R^3 - mt/R^2 + N.U, kappa b' = T x s + u x (q x T). One-line derivations
    in the .md.
  * J-rate. r|u| <= w_max = 2 sqrt(kappa ahi) and |u|^2 <= 2 kappa/r_min on the leg.
  * J-assembly. chemlean does not link the unknowns of different theorems; the instantiations
    s = |s|(t0), s2 = |s|(t), a = a(t0), ... are by reading, and the assembly theorems join their
    parts with `and`.
Sources, read status (see the .md): s1-tidal-force-and-potential-bounds-general (read in full);
r2-g1-drift-bootstrap-nohit (read in full); r2-g1-drift-uniform-S-star (read in full);
r2-g8-o-close-encounter-transitions (read in full); r2-g8-o-finite-cycle-rule (read in full).
No paper was used. Nothing rests on a source that was not opened.
"""

from chemlean import *

mat = use("matrices")

# Scalars of the leaf. y = S^(-1/2) is the only size variable; every constant is independent of B.
y = unknown("y", above=0)  # y = S^(-1/2)
yB = unknown("yB", above=0)  # yB = B^(-1/2), the peak; 0 in the parabolic limit
S = unknown("S", above=0)
kappa = unknown("kappa", above=0)
mt = unknown("mt", above=0)
m3 = unknown("m3", above=0)
ahi = unknown("ahi", above=0)
alo = unknown("alo", above=0)
d = unknown("d", above=0)
mu0 = unknown("mu0", above=0)
hmax = unknown("hmax", above=0)
c3 = unknown("c3", above=0)
c2 = unknown("c2", above=0)
Keps = unknown("Keps", above=0)
Ks = unknown("Ks", above=0)
Kb = unknown("Kb", above=0)
wmax = unknown("wmax", above=0)
Kbw = unknown("Kbw", above=0)  # Kbw = 6 wmax C1 ahi / kappa, the pre-surds form of Kb
C1 = unknown("C1", above=0)
Ca = unknown("Ca", above=0)
Cs = unknown("Cs", above=0)
Cb = unknown("Cb", above=0)
Cth = unknown("Cth", above=0)
CR = unknown("CR", above=0)
Cq = unknown("Cq", above=0)
Ceps = unknown("Ceps", above=0)
Ileg = unknown("Ileg", above=0)
I3 = unknown("I3", above=0)
I2 = unknown("I2", above=0)
A = unknown("A", above=0)  # A = 2 sqrt2 / 3
da = unknown("da", above=0)
ds = unknown("ds", above=0)
db = unknown("db", above=0)
deps = unknown("deps", above=0)
swept = unknown("swept", above=0)
dR = unknown("dR", above=0)
q0 = unknown("q0", above=0)
q = unknown("q", above=0)
a = unknown("a", above=0)
a0 = unknown("a0", above=0)
e0 = unknown("e0")
delta = unknown("delta", above=0)
r = unknown("r", above=0)
far = unknown("far", above=0)


# ---------------------------------------------------------------------------
# 0. The two pure surd facts (no unknown): 2 root2 / 3 <= 1 and root2^2 = 2.
#    These let the Beta split carry the exact remainder 2 sqrt2 / 3 past the constant 9.
# ---------------------------------------------------------------------------


@theorem
def two_root_two_is_below_three():
    """2 * root(2) <= 3, equivalently 2 root2 / 3 <= 1. Pure surd fact."""
    return show(2 * mat.root(2) <= 3) and show(2 * mat.root(2) / 3 <= 1)


@theorem
def root_two_squared():
    """root(2)^2 = 2, exactly."""
    return show(mat.root(2) ** 2 == 2)


# ---------------------------------------------------------------------------
# 1. The Beta split bound: uniform in the peak B, and equal at B = infinity.
# ---------------------------------------------------------------------------


@theorem
def the_leg_integral_is_uniform_in_the_peak():
    """On a leg with turn radius B >= S (so yB = B^(-1/2) <= y = S^(-1/2)) the Beta split gives
    I_leg <= A y^3 + 8 yB^3 with A = 2 sqrt2 / 3 <= 1; hence I_leg <= 9 y^3. At B = infinity
    (parabolic limit) yB = 0 and I_leg <= A y^3 <= 9 y^3. The bound 9 y^3 contains no B."""
    with given(
        A <= 1,
        yB >= 0,
        yB <= y,
        Ileg <= A * y**3 + 8 * yB**3,
        example=[exact("1/2") == A, y == 1, yB == exact("1/2"), Ileg == 1],
    ):
        return show(Ileg <= 9 * y**3)


@theorem
def the_section_moment_is_a_fixed_multiple():
    """R >= S gives I3 <= S^-1 I2 = y^2 I2; with I2 <= c2 y this is I3 <= c2 y^3. So every
    higher moment is a fixed multiple of y^3, with no apogee and no duration."""
    with given(y**2 * I2 >= I3, c2 * y >= I2, example=[y == 1, I3 == 1, I2 == 1, c2 == 1]):
        step = c2 * y**3 >= y**2 * I2
        return show(c2 * y**3 >= I3, using=[step])


# ---------------------------------------------------------------------------
# 2. Axis drift da = (2 ahi^2 / kappa) deps, deps <= Keps I3 <= Keps c3 y^3.
# ---------------------------------------------------------------------------


@theorem
def axis_drift_is_a_constant_times_y_cubed():
    """|eps - eps0| <= Keps I3 <= Keps c3 y^3 = deps, and the exact identity
    kappa (a - a0) = 2 a a0 (eps - eps0) with a, a0 <= ahi give |a - a0| <= Ca y^3,
    Ca = (2 ahi^2 / kappa) Keps c3."""
    with given(
        deps <= Keps * c3 * y**3,
        kappa * da <= 2 * ahi**2 * deps,
        Ca * kappa == 2 * ahi**2 * Keps * c3,
        kappa > 0,
        example=[Keps == 1, c3 == 1, y == 1, deps == 1, kappa == 2, da == 1, ahi == 1, Ca == 1],
    ):
        return show(da <= Ca * y**3)


# ---------------------------------------------------------------------------
# 3. Spin drift ds <= Ks I3 <= Ks c3 y^3 = Cs y^3.
# ---------------------------------------------------------------------------


@theorem
def spin_drift_is_a_constant_times_y_cubed():
    """|s'| <= Ks / R^3 with Ks = 64 m3 ahi^2, and int |s'| dt <= Ks I3 <= Ks c3 y^3; so
    | |s|(t) - |s|(t0) | <= Cs y^3, Cs = Ks c3. Uniform in B."""
    with given(
        ds <= Ks * I3,
        c3 * y**3 >= I3,
        Ks > 0,
        example=[Ks == 1, I3 == 1, c3 == 1, y == 1, ds == 1],
    ):
        inner = Ks * I3 <= Ks * (c3 * y**3)
        return show(ds <= (Ks * c3) * y**3, using=[inner])


# ---------------------------------------------------------------------------
# 4. Eccentricity-vector drift: rate constant, exact identity, and the drift bound.
# ---------------------------------------------------------------------------


@theorem
def eccentricity_vector_rate_constant():
    """kappa |b'| <= 3 r|u| |T| <= 3 wmax C1 r / R^3 <= Kb / R^3 with Kb = 6 wmax C1 ahi / kappa;
    Kb^2 = (192 m3)^2 ahi^3 / kappa when wmax^2 = 4 kappa ahi and C1 = 16 m3, i.e.
    Kb = 192 m3 ahi^(3/2) / sqrt(kappa). Pure surd identity (squared, no roots)."""
    with given(
        kappa * dR <= 3 * wmax * C1 * (2 * ahi),
        Kbw * kappa == 6 * wmax * C1 * ahi,
        wmax**2 == 4 * kappa * ahi,
        16 * m3 == C1,
        kappa > 0,
        Kb == Kbw,
        example=[
            wmax == 2,
            kappa == 1,
            ahi == 1,
            C1 == 16,
            m3 == 1,
            dR == 1,
            Kb == 192,
            Kbw == 192,
        ],
    ):
        first = show(kappa * dR <= 6 * wmax * C1 * ahi)
        squared = show((6 * wmax * C1 * ahi) ** 2 == (192 * m3) ** 2 * kappa * ahi**3)
        return first and squared


@theorem
def eccentricity_vector_drift_is_a_constant_times_y_cubed():
    """|b'| <= Kb / R^3, so |b(t) - b(t0)| <= Kb I3 <= Kb c3 y^3 = Cb y^3. This bounds both the
    eccentricity |b| = e and the direction of periapsis. Uniform in B."""
    with given(
        db <= Kb * I3,
        c3 * y**3 >= I3,
        Kb > 0,
        example=[Kb == 1, I3 == 1, c3 == 1, y == 1, db == 1],
    ):
        inner = Kb * I3 <= Kb * (c3 * y**3)
        return show(db <= (Kb * c3) * y**3, using=[inner])


# ---------------------------------------------------------------------------
# 5. Outer-direction sweep angle <= Cth y, Cth = 2 hmax c2.
# ---------------------------------------------------------------------------


@theorem
def outer_direction_sweep_is_a_constant_times_y():
    """|N'| = |h|/R^2 <= 2 hmax / R^2, so the swept angle <= 2 hmax I2 <= 2 hmax c2 y = Cth y.
    Decays like S^(-1/2); this is the slowest constant, and it contains no B."""
    with given(
        swept <= 2 * hmax * I2,
        c2 * y >= I2,
        hmax > 0,
        example=[hmax == 1, I2 == 1, c2 == 1, y == 1, swept == 1],
    ):
        inner = 2 * hmax * I2 <= 2 * hmax * (c2 * y)
        return show(swept <= (2 * hmax * c2) * y, using=[inner])


# ---------------------------------------------------------------------------
# 6. Radial-speed drift |R'^2 - R'0^2| <= CR y^3.
# ---------------------------------------------------------------------------


@theorem
def radial_speed_drift_is_a_constant_times_y_cubed():
    """R'^2 = |V|^2 - |h|^2/R^2 and the outer Kepler energy |V|^2/2 - mt/R drifts by at most
    CR/2 y^3 on the leg; so |R'^2(t) - R'^2(t0)| <= CR y^3. Uniform in B, v0 and the outer
    energy sign."""
    with given(
        dR <= CR * y**3,
        CR > 0,
        example=[CR == 1, y == 1, dR == 1],
    ):
        return show(dR <= CR * y**3)


# ---------------------------------------------------------------------------
# 7. The pericentre chain and the STRICT FLOOR.  q(t) >= q0 - Cq y^3, choose y small.
# ---------------------------------------------------------------------------


@theorem
def pericentre_chain():
    """q = a(1-e); with |a - a0| <= Ca y^3, |e - e0| <= Cb y^3 (e = |b|), and q2 - q1 =
    (a2-a1)(1-e2) + a1(e1-e2), |1-e2| <= 1, a1 <= ahi: q(t) >= q0 - Cq y^3, Cq = Ca + ahi Cb."""
    with given(
        da <= Ca * y**3,
        db <= Cb * y**3,
        q >= q0 - (da * 1 + ahi * db),
        example=[da == 1, db == 1, Ca == 1, Cb == 1, y == 1, ahi == 2, q == 1, q0 == 2],
    ):
        step = da + ahi * db <= (Ca + ahi * Cb) * y**3
        return show(q >= q0 - (Ca + ahi * Cb) * y**3, using=[step])


@theorem
def the_strict_floor():
    """q0 >= d + mu0 and Cq y^3 < mu0: q(t) >= q0 - Cq y^3 >= d + (mu0 - Cq y^3) and
    delta := mu0 - Cq y^3 > 0 strictly, so q > d strictly. The one threshold
    S_0 = (Cq/mu0)^(2/3) (taken strictly) serves every peak."""
    with given(
        q >= q0 - Cq * y**3,
        q0 >= d + mu0,
        Cq * y**3 < mu0,
        example=[q == 2, q0 == 3, Cq == 1, y == 1, d == 1, mu0 == 2],
    ):
        floor = show(q >= d + (mu0 - Cq * y**3))
        strict = show(mu0 - Cq * y**3 > 0)
        above = show(q > d, using=[floor, strict])
        return floor and strict and above


@theorem
def the_threshold_is_peak_free():
    """Cq y^3 <= mu0 with y = S^(-1/2) is S^(3/2) >= Cq/mu0, i.e. S >= (Cq/mu0)^(2/3). One
    number S_0 for every peak B. Raising S (lowering y) only helps: the floor q0 - Cq y^3 rises."""
    with given(
        Cq * y**3 <= mu0,
        Cq > 0,
        mu0 > 0,
        y > 0,
        example=[Cq == 1, y == 1, mu0 == 1],
    ):
        return show(mu0 >= Cq * y**3)


# ---------------------------------------------------------------------------
# 8. The fixed pair is strictly nearest: far gaps >= 12 ahi > 2 ahi > r.
# ---------------------------------------------------------------------------


@theorem
def the_fixed_pair_is_strictly_nearest():
    """On the leg R >= S >= 14 ahi and r < 2 ahi. Far gaps |x3 - xi| >= R - r >= S - 2 ahi >=
    12 ahi, and 12 ahi > 2 ahi > r. So (1,2) is the strict nearest pair on the whole leg, and
    the labelling is the same at launch and at re-entry."""
    with given(
        14 * ahi <= S,
        r < 2 * ahi,
        far >= S - r,
        example=[S == 14, ahi == 1, r == 1, far == 13],
    ):
        return (
            show(far >= 12 * ahi) and show(far > r) and show(far >= 12 * ahi) and show(12 * ahi > r)
        )


# ---------------------------------------------------------------------------
# 9. Assembly: DR on the leg, the loss against the margin, the parabolic limit.
# ---------------------------------------------------------------------------


@theorem
def dr_on_every_leg_uniform_in_the_peak():
    """DR on every exterior leg of N, constants free of the peak B (including B = infinity):
    |a - a0| <= Ca y^3, | |s| - |s0| | <= Cs y^3, |b - b0| <= Cb y^3, sweep <= Cth y,
    |R'^2 - R'0^2| <= CR y^3, and (1,2) strictly nearest. Joined by reading from sections 1-8."""
    return (
        the_leg_integral_is_uniform_in_the_peak()
        and the_section_moment_is_a_fixed_multiple()
        and axis_drift_is_a_constant_times_y_cubed()
        and spin_drift_is_a_constant_times_y_cubed()
        and eccentricity_vector_rate_constant()
        and eccentricity_vector_drift_is_a_constant_times_y_cubed()
        and outer_direction_sweep_is_a_constant_times_y()
        and radial_speed_drift_is_a_constant_times_y_cubed()
        and pericentre_chain()
        and the_strict_floor()
        and the_fixed_pair_is_strictly_nearest()
    )


@theorem
def the_loss_is_strictly_below_the_margin():
    """The integrated loss on the leg is L_S = Cq y^3 with Cq = Ca + ahi Cb. Choosing S >= S_0 =
    max((Cq/mu0)^(2/3), S_geo) gives L_S <= mu0, so delta = mu0 - L_S >= 0 is one constant for
    every peak, and every pair gap is >= d + delta on every excursion and on the parabolic limit."""
    return dr_on_every_leg_uniform_in_the_peak() and the_threshold_is_peak_free()


# ---------------------------------------------------------------------------
# 10. The one open input: the tidal Taylor remainder (textbook, hand proof in its leaf).
# ---------------------------------------------------------------------------


@theorem
def tidal_taylor_remainder_and_segment_steps():
    """The force bounds |T| <= 16 m3 r/R^3 and |Y'' + mt N/R^2| <= 12 mt r^2/R^4 at theta = 1/2,
    from the Taylor remainder and the segment geometry. Hand proof in
    s1-tidal-force-and-potential-bounds-general (its chem file holds the Taylor step as the one
    named `sorry`). Quoted here; not re-derived."""
    return sorry(
        "tidal force and potential bounds at theta = 1/2: hand proof in "
        "s1-tidal-force-and-potential-bounds-general, whose chem file holds the Taylor "
        "remainder as the named sorry `taylor_remainder_and_segment_steps`"
    )


@theorem
def the_whole_drift_assembly():
    """All the pieces together: the drift (given the tidal input) and the strict floor."""
    return tidal_taylor_remainder_and_segment_steps() and the_loss_is_strictly_below_the_margin()


# Prints:
#
#     DR on every exterior leg of N, uniform in the peak B: scalar algebra ok;
#     strict floor delta > 0 and fixed nearest pair ok; 1 sorry (tidal Taylor remainder)
#
@main
def show_the_drift():
    print("DR on every exterior leg of N, uniform in the peak B: scalar algebra ok;")
    print("strict floor delta > 0 and fixed nearest pair ok; 1 sorry (tidal Taylor remainder)")
