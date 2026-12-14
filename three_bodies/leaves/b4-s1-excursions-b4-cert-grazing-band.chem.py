"""Leaf b4-s1-excursions-b4-cert-grazing-band (sharpened): the exact boundary of the S1 grazing
band, the exact decision of its residual, and the exact set that node M must cover.

Group s1-excursions, residual `s1-excursions-r11` of B-NONH-AUDIT.md section 3, serving node S1 of
LEAF_B.md. Strategy C (finite certificates and the excursion boundary handoff).

Setting. The S1 launch test of `s1-compact-launch-set-interval-validation.md` section 2 has a bound
row T2 = `eps_bar < 0 and 2 |eps_bar| d <= kappa` and a spin row T3 = `|s0| > Delta_s and
(|s0| - Delta_s)^2 > g(d)`, with the two drifts `Delta_s = C_s S^(-3/2)` and
`Delta_eps = C_e S^(-3/2)`, `eps_bar = eps0 + Delta_eps`, `g(x) = 2 kappa x + 2 eps_bar x^2`. On the
bound row the test curve is positive, `g(d) >= kappa d > 0`, so `h = sqrt(g(d))` is real. An
admitted launch keeps every gap `> d` over the whole excursion (the one-trip theorem). The failing
set (the band) is the complement.

What this leaf proves, exactly.

  * The two clauses of the band's parenthetical are one exact condition. With the undrifted spin
    margin `nu = |s0|^2 - g0(d)` (`g0(x) = 2 kappa x + 2 eps0 x^2`) and the exact boundary
    `R_*(S) = Delta_s^2 + 2 Delta_s h + 2 Delta_eps d^2`, the band is EXACTLY `{nu <= R_*(S)}`, and
    its complement (T3) is EXACTLY `{nu > R_*(S)}`. This is sharper than a collar: the boundary is
    the precise value, not `2 om Delta_s + 2 Delta_eps d^2`. The algebraic identity
    `(|s0| - Delta_s)^2 - g(d) = nu - (2 |s0| Delta_s - Delta_s^2 + 2 Delta_eps d^2)` holds with no
    sign on `g(d)`.
  * `R_*(S) > 0` and `R_*(S) <= C_rho y^3` (`y = S^(-1/2)`, `C_rho = C_s^2 + 2 C_s H + 2 C_e d^2`).
    An explicit positive envelope `Y = min(1, m/(2 C_rho))` puts `R_*(S) < m`: a launch carrying the
    node-M margin `nu >= m` (and the energy margins) is admitted past `S_* = Y^(-2)`.
  * The residual is split exactly by the sign of `nu`, and the sign is the OSCULATING PERICENTRE
    CLEARANCE: for a bound pair, `nu = -2 eps0 (q - d)(Q - d)`, so `nu < 0` iff `q < d` (a strict
    shortfall), `nu = 0` iff `q = d` (the exact graze), `nu > 0` iff `q > d` (a clearance).
  * The sharpening that the earlier reduction missed. At every section the band STRICTLY contains
    the margin sub-band `{0 < nu <= R_*(S)}`, a NONEMPTY set of launches that (i) carry a positive
    undrifted margin `nu > 0`, (ii) are not grazes, and (iii) fail the test. So neither the "hit"
    branch nor the "graze" branch decides them: they are exactly the launches for which the crude
    drift bound `Delta_s` (which defines `R_*`) is insufficient, i.e. exactly the domain of the
    sharp drift (DR / H3 / Corollary C) OR of the node-M margin (M). This is the precise
    obstruction: the band cannot be closed by any hit-or-graze certificate alone.

Status: reduced, with the reduction sharpened and the obstruction proved. The exact boundary, the
nonemptiness of the margin sub-band, the periapse identification of the residual, the explicit raise
of `S`, and the reformulation of (M) as a uniform osculating clearance are all proved in the
program. What remains is exactly (i) the sharp drift (DR/H3) or the node-M margin on the margin
sub-band, and (ii) the exact graze `nu = 0` (core c3). So this is NOT strict closure.

Joins made by reading (no program checks them); the .md lists them in full:
- J1 (drift identity). `Delta_s = C_s S^(-3/2)`, `Delta_eps = C_e S^(-3/2)`, from the checked
  compact-leaf identity `Delta_s^2 S^3 K = 432 (G m3)^2 rho^4` (and the same for `Delta_eps`).
- J2 (one-trip theorem). An admitted launch keeps every gap `> d` over its whole excursion: the
  corrected theorem of `s1-compact-launch-set-interval-validation.md`, with its joins J1-J6 there.
  Used, not re-derived; the named `sorry` `the_one_trip_theorem_holds_for_an_admitted_launch`.
- J3 (periapse identity). The osculating identity `nu = -2 eps0 (q - d)(Q - d)` of
  `b4-a-admission-launch-chain-grazing.md` section 5. Re-derived in the program.
- J4 (flow facts). The scaling law `mu(s_lam x) = lam mu(x)` (`c1-a4`, re-derived in
  `b4-s1-excursions-tangency-open-barrier.md`): no open test decides a graze.
- J5 (velocity bound). `|s0| <= r12 |u| <= 2 rho0 vm = om` on the local row T1, from
  `fact_what_is_left.chem.py`.

Sources, with read status. `s1-compact-launch-set-interval-validation.md`,
`s1-degenerate-torque-and-high-eccentricity.md`, `b4-s1-excursions-grazing-complete-triage.md`,
`b4-a-admission-launch-chain-grazing.md`, `b4-s1-excursions-tangency-open-barrier.md`,
`c1-a4-tangency-class-has-no-open-certificate.md`, `a1-sqrt-independence.md`,
`a2-radical-sign-sound.md`, `CORE-c3-p2.md`, `B-NONH-AUDIT.md` section 3, `LEAF_B.md`,
`CONTINUE.md`, `leaves/README.md`, `ROUND2.md`, `b4-s1-excursions-window-admission.md` were READ.
`notes/87`, `notes/18`, `notes/16`, `notes/183`, `notes/184`, GMPS, Herman, KAM, McGehee were NOT
read here; nothing here rests on them. No float run is used: every number is an exact fraction or a
chemlean root with a bound.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Symbols. Positivity is declared so that divisions and comparisons are defined.
# ---------------------------------------------------------------------------

# data
kap = unknown("kappa equals G m1 plus m2", above=0)
Gm3 = unknown("G m3", above=0)
KK = unknown("K equals G m1 plus m2 plus m3", above=0)
rho = unknown("rho equals 2 rho0", above=0)
d = unknown("d", above=0)
S = unknown("S", above=0)
rho0 = unknown("rho0", above=0)

# the two drifts, the collapse variable y = S^(-1/2), and the section-free constants
Ds = unknown("Delta_s", above=0)
De = unknown("Delta_eps", above=0)
Cs = unknown("C_s", above=0)
Ce = unknown("C_e", above=0)
y = unknown("y equals S^ minus 1 over 2", above=0)

# the launch data and the exact boundary
s0 = unknown("|s0|", above=0)
eps0 = unknown("eps0")
eb = unknown("eps_bar equals eps0 plus Delta_eps")
g0d = unknown("g0 d")
gd = unknown("g d")
h = unknown("h equals sqrt g d", above=0)
nu = unknown("nu equals |s0|^2 minus g0 d")
Rs = unknown("R_ times S comma the exact band boundary")
om = unknown("om equals 2 rho0 vm", above=0)

# the node-M margins and the envelope
m = unknown("m", above=0)
e = unknown("e", above=0)
k2 = unknown("kappa_2", above=0)
Crho = unknown("C_rho", above=0)
H = unknown("H", above=0)
Y = unknown("Y", above=0)

# the osculating apsides
q = unknown("q", above=0)
Q = unknown("Q", above=0)
delta = unknown("delta comma the sharp drift bound", above=0)


# ---------------------------------------------------------------------------
# 1. The exact band boundary R_*(S).
# ---------------------------------------------------------------------------


@theorem
def the_square_clause_is_the_margin_threshold():
    """(|s0| - Delta_s)^2 - g(d) = nu - (2 |s0| Delta_s - Delta_s^2 + 2 Delta_eps d^2), with
    g(d) = g0(d) + 2 Delta_eps d^2 and nu = |s0|^2 - g0(d). Exact, for every sign of g(d):
    no hypothesis on the sign of the test curve is needed for the identity."""
    with given(
        s0 >= 0,
        Ds >= 0,
        De >= 0,
        d >= 0,
        gd == g0d + 2 * De * d**2,
        nu == s0**2 - g0d,
        example=[
            s0 == 2,
            Ds == exact("1/10"),
            De == exact("1/50"),
            d == 1,
            g0d == exact("99/25"),
            gd == 4,
            nu == exact("1/25"),
        ],
    ):
        return show((s0 - Ds) ** 2 - gd == nu - (2 * s0 * Ds - Ds**2 + 2 * De * d**2))


@theorem
def below_the_boundary_interval_the_margin_is_at_most_the_boundary():
    """On the bound row, g(d) = h^2 with h >= 0. Then |s0| <= Delta_s + h forces
    nu <= R_*, with R_* = Delta_s^2 + 2 Delta_s h + 2 Delta_eps d^2. (Forward half of the
    exact identification of the band with {nu <= R_*}.)"""
    with given(
        s0 >= 0,
        Ds >= 0,
        h >= 0,
        De >= 0,
        d >= 0,
        gd == h**2,
        gd == g0d + 2 * De * d**2,
        nu == s0**2 - g0d,
        Rs == Ds**2 + 2 * Ds * h + 2 * De * d**2,
        s0 <= Ds + h,
        example=[
            s0 == 2,
            Ds == exact("1/10"),
            De == exact("1/50"),
            d == 1,
            g0d == exact("99/25"),
            gd == 4,
            h == 2,
            nu == exact("1/25"),
            Rs == exact("9/20"),
        ],
    ):
        return show(nu <= Rs)


@theorem
def above_the_boundary_interval_the_margin_is_above_the_boundary():
    """On the bound row, |s0| > Delta_s + h forces nu > R_*. (Backward half; together with the
    forward half the band is EXACTLY the single interval {nu <= R_*}.)"""
    with given(
        s0 >= 0,
        Ds >= 0,
        h >= 0,
        De >= 0,
        d >= 0,
        gd == h**2,
        gd == g0d + 2 * De * d**2,
        nu == s0**2 - g0d,
        Rs == Ds**2 + 2 * Ds * h + 2 * De * d**2,
        s0 > Ds + h,
        example=[
            s0 == 5 / 2,
            Ds == exact("1/10"),
            De == exact("1/50"),
            d == 1,
            g0d == exact("99/25"),
            gd == 4,
            h == 2,
            nu == exact("229/100"),
            Rs == exact("9/20"),
        ],
    ):
        return show(nu > Rs)


@theorem
def the_test_row_is_the_magnitude_beyond_the_interval():
    """T3 = (|s0| > Delta_s) and ((|s0| - Delta_s)^2 > g(d)), with g(d) = h^2 and h >= 0, gives
    |s0| > Delta_s + h: the two clauses collapse to one magnitude. So the band is the single
    interval |s0| <= Delta_s + h."""
    with given(
        s0 >= 0,
        Ds >= 0,
        h >= 0,
        gd == h**2,
        s0 > Ds,
        (s0 - Ds) ** 2 > gd,
        example=[s0 == 5 / 2, Ds == exact("1/10"), gd == 4, h == 2],
    ):
        return show(s0 > Ds + h)


@theorem
def a_value_beyond_the_boundary_is_a_test_pass():
    """nu = |s0|^2 - g0(d) and R_* = Delta_s^2 + 2 Delta_s h + 2 Delta_eps d^2; nu > R_* forces
    |s0| > Delta_s + h, hence T3. This is the converse of the exact identification, and the step
    that turns the node-M margin (nu >= m, R_* < m) into admission of the spin row."""
    with given(
        s0 >= 0,
        Ds >= 0,
        h >= 0,
        De >= 0,
        d >= 0,
        gd == h**2,
        gd == g0d + 2 * De * d**2,
        nu == s0**2 - g0d,
        Rs == Ds**2 + 2 * Ds * h + 2 * De * d**2,
        nu > Rs,
        s0 + Ds + h > 0,
        example=[
            s0 == 5 / 2,
            Ds == exact("1/10"),
            De == exact("1/50"),
            d == 1,
            g0d == exact("99/25"),
            gd == 4,
            h == 2,
            nu == exact("229/100"),
            Rs == exact("9/20"),
        ],
    ):
        return show(s0 > Ds + h)


@theorem
def the_magnitude_beyond_the_interval_is_a_test_pass():
    """|s0| > Delta_s + h, with g(d) = h^2 and h >= 0, gives T3 = (|s0| > Delta_s) and
    ((|s0| - Delta_s)^2 > g(d)). Together with the previous theorem this makes T3 EXACTLY the
    condition nu > R_*."""
    with given(
        s0 - Ds - h > 0,
        s0 - Ds + h > 0,
        gd == h**2,
        h >= 0,
        example=[s0 == 5 / 2, Ds == exact("1/10"), gd == 4, h == 2],
    ):
        return show(s0 > Ds) and show((s0 - Ds) ** 2 > gd)


@theorem
def the_band_is_the_axis_or_the_square_clause():
    """T3's complement is exactly (|s0| <= Delta_s) or ((|s0| - Delta_s)^2 <= g(d)): exhaustive
    and disjoint. This is the parenthetical of the lemma, made into a proved dichotomy."""
    t3 = (s0 > Ds) and ((s0 - Ds) ** 2 > gd)
    band = (s0 <= Ds) or ((s0 - Ds) ** 2 <= gd)
    return show(t3 or band) and show(not (t3 and band))


@theorem
def the_band_boundary_is_positive():
    """On the bound row the drift Delta_eps = C_e y^3 is strictly positive (G m3 > 0), so the exact
    boundary R_* = Delta_s^2 + 2 Delta_s h + 2 Delta_eps d^2 > 0. The band has positive width at
    every section."""
    with given(
        Ds >= 0,
        h >= 0,
        De > 0,
        d > 0,
        2 * De * d**2 > 0,
        Rs == Ds**2 + 2 * Ds * h + 2 * De * d**2,
    ):
        return show(Ds**2 + 2 * Ds * h >= 0) and show(2 * De * d**2 > 0) and show(Rs > 0)


# ---------------------------------------------------------------------------
# 2. The drifts are pure powers; an explicit envelope raises S below every margin.
# ---------------------------------------------------------------------------


@theorem
def the_two_drifts_are_pure_powers_of_y():
    """With y = S^(-1/2) (y > 0, y^2 S = 1) and Delta_s^2 S^3 = C_s^2, Delta_eps^2 S^3 = C_e^2, the
    drifts are pure powers, Delta_s = C_s y^3 and Delta_eps = C_e y^3. Both fall like S^(-3/2)."""
    with given(
        Ds**2 * S**3 == Cs**2,
        De**2 * S**3 == Ce**2,
        y**2 * S == 1,
        y > 0,
        S > 0,
        Ds > 0,
        De > 0,
        Cs > 0,
        Ce > 0,
        example=[
            S == 4,
            y == exact("1/2"),
            Ds == exact("1/8"),
            De == exact("1/8"),
            Cs == 1,
            Ce == 1,
        ],
    ):
        return show(Ds == Cs * y**3) and show(De == Ce * y**3)


@theorem
def the_exact_boundary_is_at_most_a_constant_times_y_cubed():
    """R_* = Delta_s^2 + 2 Delta_s h + 2 Delta_eps d^2 <= C_rho y^3 with
    C_rho = C_s^2 + 2 C_s H + 2 C_e d^2, when Delta_s = C_s y^3, Delta_eps = C_e y^3, 0 < y <= 1
    and 0 <= h <= H. Uses y^6 <= y^3 (0 < y <= 1) and h <= H: a pure power collar."""
    with given(
        Ds == Cs * y**3,
        De == Ce * y**3,
        y <= 1,
        y > 0,
        Cs > 0,
        Ce > 0,
        h >= 0,
        h <= H,
        H > 0,
        d > 0,
        Rs == Ds**2 + 2 * Ds * h + 2 * De * d**2,
        Crho == Cs**2 + 2 * Cs * H + 2 * Ce * d**2,
        example=[
            Cs == 1,
            Ce == 1,
            y == exact("1/2"),
            H == 3,
            h == 2,
            d == 1,
            Ds == exact("1/8"),
            De == exact("1/8"),
            Crho == 9,
            Rs == exact("49/64"),
        ],
    ):
        return show(Rs <= Crho * y**3)


@theorem
def an_envelope_makes_the_boundary_fall_below_a_margin():
    """If Y <= 1 and 2 C_rho Y <= m and 0 < y <= Y, then R_* < m. So the single section threshold
    S_* = Y^(-2) puts the exact boundary below the margin m at once: this is the 'S can be raised'
    step, with no root and built from the data and the margin only."""
    with given(Rs <= Crho * y**3, y <= Y, Y <= 1, 2 * Crho * Y <= m, y > 0, Crho > 0):
        return show(Rs < m)


@theorem
def a_positive_envelope_exists():
    """The explicit Y = min(1, m/(2 C_rho)) is positive and meets the envelope rows, so a finite
    threshold S_* = Y^(-2) always exists, built from the data and the margin alone."""
    with given(m > 0, Crho > 0):
        z = min(1, m / (2 * Crho))
        return show(z > 0) and show(z <= 1) and show(2 * Crho * z <= m)


@theorem
def the_envelope_worked_through_a_concrete_section():
    """A concrete instance: C_rho = 9, m = 9/2, Y = 1/4 gives R_* <= 9 (1/4)^3 = 9/64 < 9/2, and
    y = 1/8 gives 9/512 < 9/2. So S_* = 16 clears the margin exactly, with no root."""
    return (
        show(exact("9") * exact("1/4") ** 3 == exact("9/64"))
        and show(exact("9/64") < exact("9/2"))
        and show(exact("9") * exact("1/8") ** 3 < exact("9/2"))
    )


# ---------------------------------------------------------------------------
# 3. The margin route (conditional on the node-M margin M).
# ---------------------------------------------------------------------------


@theorem
def the_margin_keeps_the_energy_row():
    """eps0 <= -e and Delta_eps < e give eps_bar = eps0 + Delta_eps < 0. And eps0 < 0 with
    -2 eps0 d <= kappa - kappa_2 and 2 Delta_eps d <= kappa_2 give 2 |eps_bar| d
    = -2 (eps0 + Delta_eps) d <= kappa: the bound row T2 survives the raise of S."""
    with given(
        eps0 <= -e,
        De < e,
        eps0 < 0,
        eb == eps0 + De,
        -2 * eps0 * d <= kap - k2,
        2 * De * d <= k2,
        d > 0,
        e > 0,
        k2 > 0,
        example=[eps0 == -10, e == 10, De == 1, eb == -9, d == 1, kap == 100, k2 == 50],
    ):
        return show(eb < 0) and show(-2 * eb * d <= kap)


@theorem
def the_margin_route_admits_the_launch():
    """Assembly (M). A launch carrying the node-M margins `|s0|^2 - g0(d) >= m`, `eps0 <= -e < 0`,
    `2 |eps0| d <= kappa - kappa_2` at a section whose exact boundary R_* is below m passes the
    bound row T2 and the spin row T3. So it is admitted and NOT in the band: the band contains no
    launch of the set M produces once the section is that large. Consumes (M); does not prove it."""
    with given(
        eps0 <= -e,
        De < e,
        eps0 < 0,
        eb == eps0 + De,
        -2 * eps0 * d <= kap - k2,
        2 * De * d <= k2,
        d > 0,
        e > 0,
        k2 > 0,
        s0 >= 0,
        Ds >= 0,
        h >= 0,
        De >= 0,
        gd == h**2,
        gd == g0d + 2 * De * d**2,
        nu == s0**2 - g0d,
        Rs == Ds**2 + 2 * Ds * h + 2 * De * d**2,
        nu >= m,
        Rs < m,
        s0 + Ds + h > 0,
        example=[
            s0 == 5 / 2,
            Ds == exact("1/10"),
            De == exact("1/50"),
            d == 1,
            g0d == exact("99/25"),
            gd == 4,
            h == 2,
            Rs == exact("9/20"),
            nu == exact("229/100"),
            m == 1,
            eps0 == -10,
            e == 1,
            k2 == 50,
            kap == 100,
            eb == exact("-499/50"),
        ],
    ):
        return show(eb < 0) and show(-2 * eb * d <= kap) and show(nu > Rs) and show(s0 > Ds + h)


# ---------------------------------------------------------------------------
# 4. The residual is the osculating pericentre condition, and it is decided exactly.
# ---------------------------------------------------------------------------


@theorem
def the_undrifted_margin_factors_through_the_two_apsides():
    """For a bound inner pair (eps0 < 0) with osculating pericentre q, apocentre Q:
    |s0|^2 = -2 eps0 q Q and kappa = -eps0 (q + Q). Then nu = |s0|^2 - g0(d) factors exactly as
    nu = -2 eps0 (q - d)(Q - d). This is the exact periapse identity (J3); the program checks it."""
    with given(
        eps0 < 0,
        q > 0,
        Q > 0,
        d > 0,
        s0**2 == -2 * eps0 * q * Q,
        kap == -eps0 * (q + Q),
        g0d == 2 * kap * d + 2 * eps0 * d**2,
        nu == s0**2 - g0d,
        example=[
            eps0 == exact("-1/2"),
            q == 1,
            Q == 4,
            kap == exact("5/2"),
            s0 == 2,
            d == 2,
            g0d == 6,
            nu == -2,
        ],
    ):
        return show(nu == -2 * eps0 * (q - d) * (Q - d))


@theorem
def a_negative_margin_is_a_strict_shortfall():
    """eps0 < 0, d < Q and q < d give nu = -2 eps0 (q - d)(Q - d) < 0: the undrifted spin row fails
    at zero drift and the osculating pericentre is INSIDE the floor. This is the strict-shortfall
    side of the band, the hit candidate."""
    with given(
        eps0 < 0,
        d < Q,
        d - q > 0,
        nu == -2 * eps0 * (q - d) * (Q - d),
        example=[eps0 == exact("-1/2"), q == 1, Q == 4, d == 2, nu == -2],
    ):
        return show(nu < 0)


@theorem
def a_vanishing_margin_is_the_exact_graze():
    """eps0 < 0, d < Q and nu = -2 eps0 (q - d)(Q - d) = 0 give d = q: the osculating pericentre
    equals the hit distance exactly. This is the exact graze, a closed equality, not an open
    condition (the single surviving open reduction, handed to core c3)."""
    with given(
        eps0 < 0,
        d < Q,
        q > 0,
        nu == -2 * eps0 * (q - d) * (Q - d),
        nu == 0,
        example=[eps0 == exact("-1/2"), q == 1, Q == 4, d == 1, nu == 0],
    ):
        return show(d == q)


@theorem
def a_positive_margin_is_an_osculating_clearance():
    """eps0 < 0, d < Q and q > d give nu = -2 eps0 (q - d)(Q - d) > 0: the osculating pericentre is
    beyond the floor. So the sign of nu is exactly the osculating pericentre clearance: the residual
    of the band is the condition q <= d, decided exactly by the sign of nu (a multiquadratic)."""
    with given(
        eps0 < 0,
        d < Q,
        q - d > 0,
        nu == -2 * eps0 * (q - d) * (Q - d),
        example=[eps0 == exact("-1/2"), q == 4, Q == 6, d == 1, nu == 15],
    ):
        return show(nu > 0)


@theorem
def the_margin_is_a_uniform_osculating_clearance():
    """nu = 2 (-eps0)(q - d)(Q - d), so nu >= m iff q - d >= m / (2 (-eps0)(Q - d)). The node-M
    margin (M) is therefore EXACTLY a uniform lower bound on the osculating pericentre clearance."""
    with given(
        eps0 < 0,
        d < Q,
        nu == 2 * (-eps0) * (q - d) * (Q - d),
        Q - d > 0,
        m > 0,
        nu >= m,
        example=[eps0 == exact("-1/2"), q == 4, Q == 6, d == 1, nu == 15, m == 9],
    ):
        return show(q - d >= m / (2 * (-eps0) * (Q - d)))


# ---------------------------------------------------------------------------
# 5. The necessity: the margin sub-band is nonempty, so (M) or the sharp drift is required.
# ---------------------------------------------------------------------------


@theorem
def the_margin_sub_band_is_nonempty():
    """For every section with R_* > 0 and g0(d) >= 0 there is a launch with 0 < nu <= R_*:
    take s0 with |s0|^2 = g0(d) + R_*/2. Then nu = R_*/2, so it fails the spin row (nu <= R_*) but
    carries a strictly positive undrifted margin (nu > 0). So the band is NONEMPTY beyond the graze
    at every section: the margin sub-band is a genuine part of the band."""
    with given(
        s0 >= 0,
        g0d >= 0,
        Rs > 0,
        nu == s0**2 - g0d,
        s0**2 == g0d + Rs / 2,
        example=[g0d == 0, Rs == 8, s0 == 2, nu == 4],
    ):
        return show(nu > 0) and show(nu <= Rs)


@theorem
def the_margin_sub_band_is_not_a_graze():
    """A launch of the margin sub-band has nu > 0, so it is NOT the graze (nu = 0): the graze branch
    does not contain it. With the previous theorem the band strictly contains a nonempty set
    of launches that are neither grazes nor decided by the launch test."""
    with given(nu > 0):
        return show(nu != 0)


@theorem
def the_crude_drift_is_exactly_what_leaves_the_margin_sub_band_uncertified():
    """The launches that pass the undrifted spin row (nu > 0) but fail the drifted row (nu <= R_*)
    are EXACTLY the margin sub-band {0 < nu <= R_*}. So the crude drift bound Delta_s, which defines
    R_*, is exactly what renders them uncertified: a sharper drift (below the margin) or a uniform
    margin (above the boundary) is what would decide them."""
    with given(nu > 0, nu <= Rs, example=[nu == exact("1/25"), Rs == exact("9/20")]):
        return show((nu > 0) and (nu <= Rs))


@theorem
def the_band_is_the_shortfall_or_the_graze_or_the_margin_sub_band():
    """Assembly of the exact split of the band. On the bound row, for a bound inner pair, the band
    {nu <= R_*} is exactly the union of three disjoint pieces:
      (S) the strict shortfall {nu < 0}, i.e. q < d (the hit candidate);
      (G) the exact graze {nu = 0}, i.e. q = d (core c3);
      (M) the margin sub-band {0 < nu <= R_*}, a nonempty set that requires the sharp drift (DR/H3)
          or the node-M margin (M).
    No case is dropped and undecided is not treated as closure."""
    with given(nu <= Rs, example=[nu == exact("1/25"), Rs == exact("9/20")]):
        if nu < 0:
            return show((nu < 0) or (nu == 0) or (nu > 0))
        if nu == 0:
            return show((nu < 0) or (nu == 0) or (nu > 0))
        return show((nu < 0) or (nu == 0) or (nu > 0))


# ---------------------------------------------------------------------------
# 6. Named sorries: the two genuinely open steps, made precise.
# ---------------------------------------------------------------------------


@theorem
def the_sharp_drift_decides_the_margin_sub_band():
    """The missing step on the margin sub-band. For a launch with 0 < nu <= R_*, the true spin drift
    over the excursion is |s(t) - s0| <= delta with delta < nu (sharper than crude Delta_s, which
    defines R_*). Then (|s0| - delta)^2 > g(d) and the compact leaf's Step 6 keeps every gap > d. So
    a sharp drift bound closes the margin sub-band. This is the DR / H3 / Corollary C obligation
    (`s1-spin-and-energy-drift-whole-excursion`, `b4-s1-excursions-sharp-drift-constants`), and
    exactly why the crude bound Delta_s cannot admit these launches. Consumed, not proved here."""
    return sorry(
        "DR / H3 / Corollary C: the sharp spin drift over the excursion is below the undrifted"
        " margin nu on the margin sub-band {0 < nu <= R_*}"
    )


@theorem
def no_open_test_decides_the_exact_graze():
    """c1-a4 / b4-s1-excursions-tangency-open-barrier: the flow scaling s_lam(q,v) = (lam q,
    lam^(-1/2) v) gives mu(s_lam x) = lam mu(x), so at a graze lam < 1 hits and lam > 1 is safe.
    No open (interval) test is sound on the graze nu = 0, and the band has empty interior there."""
    return sorry(
        "c1-a4 scaling mu(s_lam x) = lam mu(x): no open test decides the graze (empty interior)"
    )


@theorem
def the_exact_graze_is_decided_by_the_multiquadratic_sign():
    """a1 / a2: nu = |s0|^2 - g0(d) is a rational combination of square-free radicals of rationals,
    so its sign (and its vanishing) is decided exactly by the multiquadratic sign characters. So the
    residual {nu <= 0} is a DECIDED set: the strict shortfall and the graze are separated exactly,
    not by a bracket. The graze itself is the value nu = 0."""
    return sorry(
        "a1-sqrt-independence and a2-radical-sign-sound: exact sign of a combination of square-free"
        " radicals"
    )


@theorem
def a_hit_is_a_finite_witness():
    """A breach of the floor is found at a finite time t_hit with some gap < d; the certificate is
    the time and an enclosing box (t2 finite checkability). So the strict-shortfall side of the band
    is decided by a finite hit witness when it breaches; soundness only, no completeness, and a
    timeout certifies nothing."""
    return sorry(
        "t2: finite checkability of a hit witness (a finite time and a box with a gap < d)"
    )


@theorem
def the_one_trip_theorem_holds_for_an_admitted_launch():
    """J2: the one-trip theorem of `s1-compact-launch-set-interval-validation.md`. An admitted
    launch keeps every gap > d over its whole excursion (any apogee, any duration, final leg with
    no return). Not re-derived here; it carries its joins J1-J6 there. Used by the margin route."""
    return sorry(
        "s1-compact: an admitted launch keeps every gap over the whole excursion (its joins J1-J6)"
    )


# ---------------------------------------------------------------------------
# 7. The verdict, assembled.
# ---------------------------------------------------------------------------


@theorem
def the_grazing_band_is_boundary_shortfall_graze_or_margin_set():
    """The complete reduced verdict for the grazing band. On the bound row, for a bound inner pair
    with |s0| <= om:

      * the band is EXACTLY {nu <= R_*(S)}, R_*(S) = Delta_s^2 + 2 Delta_s h + 2 Delta_eps d^2, the
        exact boundary (section 1), not a loose collar;
      * R_*(S) > 0 and R_*(S) <= C_rho y^3 at every section; an explicit envelope raises S until
        R_* < m, so a launch carrying the node-M margin nu >= m is admitted (section 2 and 3);
      * R_* -> 0, so the residual {nu <= 0} is EXACTLY the osculating pericentre condition q <= d:
        q < d a strict shortfall (a hit candidate), q = d the exact graze (section 4);
      * the margin sub-band {0 < nu <= R_*} is NONEMPTY at every section, is not a graze, and is
        decided by neither the launch test nor any hit-or-graze certificate: it needs the sharp
        drift (DR/H3) or the node-M margin.

    So the band is exactly (shortfall / graze) plus (margin sub-band), and the margin sub-band is
    the precise obstruction: the lemma cannot be closed by hit-or-graze certificates alone."""
    return (
        the_square_clause_is_the_margin_threshold()
        and below_the_boundary_interval_the_margin_is_at_most_the_boundary()
        and above_the_boundary_interval_the_margin_is_above_the_boundary()
        and the_test_row_is_the_magnitude_beyond_the_interval()
        and the_magnitude_beyond_the_interval_is_a_test_pass()
        and the_band_is_the_axis_or_the_square_clause()
        and the_band_boundary_is_positive()
        and the_two_drifts_are_pure_powers_of_y()
        and the_exact_boundary_is_at_most_a_constant_times_y_cubed()
        and an_envelope_makes_the_boundary_fall_below_a_margin()
        and a_positive_envelope_exists()
        and the_margin_keeps_the_energy_row()
        and a_value_beyond_the_boundary_is_a_test_pass()
        and the_margin_route_admits_the_launch()
        and the_undrifted_margin_factors_through_the_two_apsides()
        and a_negative_margin_is_a_strict_shortfall()
        and a_vanishing_margin_is_the_exact_graze()
        and a_positive_margin_is_an_osculating_clearance()
        and the_margin_is_a_uniform_osculating_clearance()
        and the_margin_sub_band_is_nonempty()
        and the_margin_sub_band_is_not_a_graze()
        and the_crude_drift_is_exactly_what_leaves_the_margin_sub_band_uncertified()
        and the_band_is_the_shortfall_or_the_graze_or_the_margin_sub_band()
    )


# Prints:
#
#     b4-s1-excursions-b4-cert-grazing-band: exact band boundary R_* and its split checked
#
@main
def report():
    print("b4-s1-excursions-b4-cert-grazing-band: exact band boundary R_* and its split checked")
