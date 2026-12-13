"""Leaf b4-s1-excursions-repair-h-bound-constants (node S1, group s1-excursions).

Residual covered: s1-excursions-r20 (the uniform `|h|` bound).  This leaf discharges the named
`sorry` `s1_constants_as_function_of_H`, carried by
`r2-g1-drift-h-and-outer-bound-uniform.chem.py` section 7 and by
`b4-m1-margin-local-05-uniform-dr.chem.py` section 2.  That `sorry` records that s1's literal
`26` is `5^2 + 1` and needs `|h| <= 5`, and that the constants `270, 10^5, 3.3, ...` and the
threshold `S* = 10^12` are not recomputed as functions of the bound on the outer angular
momentum.  This leaf recomputes them.

chemlean has no vectors, flows or integrals, so this program checks only the SCALAR content of the
hand proof in the .md beside it:

  1. the launch bound `|h| <= h_max(pair) = (|L| + mu_in sqrt(kappa a_hi))/mu_out`, with its only
     non-scalar step isolated to ONE named inequality (the one-sided Cauchy-Schwarz bound
     `L.s >= -|L| |s|`); the expansion and the rest are scalar-checked;
  2. the height `rho` and the general-H Lambda slack `25 rho^2/S + 60/S^2 <= 26 rho^2/S`, and its
     positivity `26 rho^2/S <= 1/2` once `S >= 52 rho^2`;
  3. Lemma I's constants (speed drop `3/2`, clock `3.3`, moments) unchanged for every H;
  4. Theorem A's `270`, unchanged for every H once `rho y <= 10^-6`;
  5. Theorem B / H3's FULL budget `7950`, with the H-term of the W1 boundary included in one
     inequality (not merely asserted small in prose), for every H;
  6. the threshold `S*(H) = 10^12 rho^2`, its domination of the DR threshold terms, and the
     monotonicity in H of every H-dependent line;
  7. the two normalisations: the ratio condition `a_hi/a_lo <= 4` for one unit, and the
     Kepler-scaling powers for the modified-constant route;
  8. the DR constants `C_s, C_a, C_L` and the threshold `S_0`, and their monotonicity in H.

The general-H analytic inputs the s1 drift chain uses -- note 87's tidal force/potential bounds
(H1/H2) and the Kepler mean tensor / primitive (N18) of note 18 -- enter every theorem as a
`given` assumption.  They are NOT quoted from the unread notes here: their general-H forms are
**proved** (no `sorry`, textbook joins only) in the sibling leaf
`b4-s1-excursions-repair-source-inputs`, whose `lambda_bound_with_H` is the H-line this program
reuses.  No evidence claim is made; no float run is used.
"""

from chemlean import *

y = unknown("y", above=0)      # y = S^(-1/2)
S = unknown("S", above=0)      # section radius
rho = unknown("rho", above=0)  # height: rho = max(1, (H+1)/5)
H = unknown("H", above=0)      # launch bound |h0| <= H
Hb = unknown("Hb", above=0)    # excursion bound |h| <= Hb, with Hb <= H+1 <= 5 rho


# ===========================================================================
# 1.  The uniform launch bound |h| <= h_max(pair).
# ===========================================================================


@theorem
def spin_square_below_kappa_a_hi():
    """J-osc: |s|^2 = kappa a (1 - e^2) <= kappa a <= kappa a_hi, for e^2 >= 0 and a <= a_hi."""
    k = unknown("k", above=0)
    a = unknown("a", above=0)
    ah = unknown("ah", above=0)
    e2 = unknown("e2", above=0)
    with given(k > 0, a > 0, a <= ah, e2 >= 0, e2 <= 1):
        return show(k * a * (1 - e2) <= k * ah)


@theorem
def launch_bound_algebra_modulo_cauchy_schwarz():
    """Theorem U's only non-scalar step, isolated.  With `LLs = L.s`, `LL = |L|`, `sB = |s|`,
    `Si = mu_in`, `mo = mu_out`, `hn = |h|`: given (a) the exact expansion
    `mo^2 hn^2 = LL^2 - 2 Si LLs + Si^2 sB^2` and (b) the one-sided Cauchy-Schwarz bound
    `LLs >= -LL sB`, the launch bound `mo hn <= LL + Si sB` follows by scalar algebra alone.
    So the vector content of Theorem U is exactly one named inequality."""
    LL = unknown("LL", above=0)
    sB = unknown("sB", above=0)
    Si = unknown("Si", above=0)
    mo = unknown("mo", above=0)
    hn = unknown("hn", above=0)
    LLs = unknown("LLs")
    with given(
        mo**2 * hn**2 == LL**2 - 2 * Si * LLs + Si**2 * sB**2,
        LLs >= -LL * sB,
        LL >= 0, sB >= 0, Si >= 0, mo >= 0, hn >= 0,
        example=[LL == 1, sB == 1, Si == 1, LLs == -1, mo == 1, hn == 2],
    ):
        return show(mo * hn <= LL + Si * sB)


@theorem
def h_bound_from_conservation_scalar():
    """The last scalar step of Theorem U: `mo hn <= LL + Si sB` with `mo > 0` gives
    `hn <= (LL + Si sB)/mo = (|L| + mu_in |s|)/mu_out`."""
    LL = unknown("LL", above=0)
    Si = unknown("Si", above=0)
    sB = unknown("sB", above=0)
    mo = unknown("mo", above=0)
    hn = unknown("hn", above=0)
    with given(mo > 0, hn >= 0, mo * hn <= LL + Si * sB, LL >= 0, Si >= 0, sB >= 0):
        return show(hn <= (LL + Si * sB) / mo)


@theorem
def h_max_is_nonnegative():
    """The bound (|L| + mu_in sqrt(kappa a_hi))/mu_out is nonnegative."""
    LL = unknown("LL", above=0)
    Si = unknown("Si", above=0)
    sB = unknown("sB", above=0)
    mo = unknown("mo", above=0)
    with given(mo > 0, LL >= 0, Si >= 0, sB >= 0):
        return show((LL + Si * sB) / mo >= 0)


@theorem
def normalised_h_bound():
    """Lengths scaled by 1/a0 send h to h/sqrt(a0): |h~| = |h|/sqrt(a0) <= h_max/sqrt(a_lo)
    since a0 >= a_lo.  Scalar form on squares: hg^2 = a0 hn^2, a0 >= a_lo, hg <= hmax give
    hn^2 a_lo <= hmax^2."""
    a0 = unknown("a0", above=0)
    alo = unknown("alo", above=0)
    hmax = unknown("hmax", above=0)
    hn = unknown("hn", above=0)
    hg = unknown("hg", above=0)
    with given(hn**2 * a0 == hg**2, a0 >= alo, hg <= hmax, hg >= 0, hn >= 0, alo > 0):
        return show(hn**2 * alo <= hmax**2)


# ===========================================================================
# 2.  The height rho and the general-H Lambda slack.
# ===========================================================================


@theorem
def height_from_H():
    """rho >= (H+1)/5 gives H + 1 <= 5 rho, the excursion bound |h| <= 5 rho."""
    with given(rho >= (H + 1) / 5, H >= 0):
        return show(H + 1 <= 5 * rho)


@theorem
def lambda_constant_identity():
    """H^2 + 1 <= 26 rho^2 for rho >= (H+1)/5, H >= 0: the literal 26 = 5^2 + 1 is recovered at
    H = 5 (rho = 1.2) and for every larger H the same form 26 rho^2 holds."""
    with given(rho >= (H + 1) / 5, H >= 0):
        return show(H**2 + 1 <= 26 * rho**2)


@theorem
def lambda_slack_general_h():
    """|Lambda - 1| <= |h|^2/R + 60/R^2 <= 25 rho^2/S + 60/S^2, and 60/S^2 <= rho^2/S once
    S >= 60/rho^2: so |Lambda - 1| <= 26 rho^2/S, the H-general 26."""
    with given(S >= 60 / rho**2, rho > 0, S > 0):
        return show(25 * rho**2 / S + 60 / S**2 <= 26 * rho**2 / S)


@theorem
def lambda_positive_general_h():
    """Lambda = 1 - |h|^2/R - R^2 N.U >= 1 - 26 rho^2/S >= 1/2 once S >= 52 rho^2; then
    R'' = -Lambda/R^2 < 0 and every leg is monotone."""
    with given(S >= 52 * rho**2, rho > 0, S > 0):
        return show(26 * rho**2 / S <= exact("1/2"))


# ===========================================================================
# 3.  Lemma I: the radial clock, unchanged for every H.
# ===========================================================================

v0 = unknown("v0", above=0)
W = unknown("W", above=0)
I2 = unknown("I2", above=0)
I3 = unknown("I3", above=0)


@theorem
def speed_drop_general_h():
    """(J2) W v0 <= 2 y^2 + 104 rho^2 y^4 and W <= v0 give W <= (3/2) y, for every v0 >= 0 and
    any H: the 104 = 4*26 becomes 4 * 26 rho^2 but rho y <= 10^-6 keeps the constant."""
    with given(
        W >= 0,
        W <= v0,
        W * v0 <= 2 * y**2 + 104 * rho**2 * y**4,
        rho * y <= exact("1e-6"),
        y > 0,
        example=[y == exact("1e-7"), rho == 1, W == exact("1e-7"), v0 == exact("1e-7")],
    ):
        sq = W**2 <= W * v0
        small = 104 * rho**2 * y**4 <= exact("1/100") * y**2
        return show(W**2 <= (exact("3/2") * y) ** 2, using=[sq, small])


@theorem
def angular_clock_general_h():
    """dt/R^2 = dw/Lambda with Lambda >= 1 - 26 rho^2 y^2, so I2 (1 - 26 rho^2 y^2) <= W;
    with W <= (3/2) y this gives I2 <= 3.3 y, unchanged in H."""
    with given(
        I2 * (1 - 26 * rho**2 * y**2) <= W,
        W <= exact("3/2") * y,
        rho * y <= exact("1e-6"),
        y > 0,
        example=[y == exact("1e-7"), rho == 1, I2 == exact("1e-8"), W == exact("1e-7")],
    ):
        slack = I2 * (1 - 26 * rho**2 * y**2) >= I2 * exact("99/100")
        return show(I2 <= exact("33/10") * y, using=[slack])


@theorem
def moments_general_h():
    """R >= S gives I3 <= y^2 I2 <= 3.3 y^3, uniformly in H and in the apogee."""
    with given(
        I3 <= y**2 * I2,
        I2 <= exact("33/10") * y,
        y > 0,
        example=[y == exact("1e-7"), I2 == exact("1e-8"), I3 == exact("1e-23")],
    ):
        return show(I3 <= exact("33/10") * y**3)


# ===========================================================================
# 4.  Theorem A: the energy drift constant 270, unchanged for every H.
# ===========================================================================


@theorem
def theorem_A_constant_general_h():
    """|eps - eps0| <= 64 y^6 + 300 (2/3 y^6 + Hb y^6 I2) <= 270 y^6, using Hb y <= 1/165
    (true for Hb <= 5 rho and rho y <= 10^-6): the constant 270 is unchanged.  The H enters only
    through the |h| dt term, and the required smallness is Hb y <= 6/990 = 1/165."""
    with given(
        I2 <= exact("33/10") * y,
        Hb * y <= exact("1/165"),
        y > 0,
        example=[y == exact("1e-7"), Hb == 1, I2 == exact("1e-8")],
    ):
        return show(64 * y**6 + 300 * (exact("2/3") * y**6 + Hb * y**6 * I2) <= 270 * y**6)


@theorem
def theorem_A_bracket_monotone_in_H():
    """Before the smallness Hb y <= 6/990 is imposed, the bracket is 264 + 990 Hb y (times y^6),
    a nondecreasing function of the height Hb."""
    Hb2 = unknown("Hb2", above=0)
    with given(Hb2 >= Hb, Hb >= 0, y > 0):
        return show(264 + 990 * Hb * y <= 264 + 990 * Hb2 * y)


# ===========================================================================
# 5.  Theorem B / H3: the |s|^2 remainder constant 7950, unchanged for every H.
# ===========================================================================

s0 = unknown("s0", above=0)


@theorem
def theorem_B_total_budget_general_h():
    """The FULL H3 budget, with the H-term of the W1 boundary inside the same inequality:
      |s0| 7921 y^5 + 25091 y^6 + 6.6 |s0| w1 Hb y^7 <= 7950 y^5
    for |s0| <= 1, w1 <= 227, Hb y <= 5e-6, y <= 1e-6.  Here 7921 = 7920+1 is the octupole-plus-
    averaging budget, 25091 = (48*3.3)^2 is |Delta s|^2, and 6.6 = 2*3.3 comes from the |N'| I2
    factor of the W1 integration by parts.  H enters only in that last term and costs y^7."""
    w1 = unknown("w1", above=0)
    with given(
        s0 >= 0, s0 <= 1,
        y > 0, y <= exact("1e-6"),
        w1 <= exact("227"),
        Hb * y <= exact("5e-6"),
        example=[y == exact("1e-7"), s0 == 1, w1 == 1, Hb == 1],
    ):
        return show(
            s0 * (7920 + 1) * y**5
            + 25091 * y**6
            + exact("66/10") * w1 * s0 * Hb * y**7
            <= 7950 * y**5
        )


@theorem
def theorem_B_h3_boundary_costs_y_seven():
    """The Hb I2 term of the W1 boundary is 6.6 |s0| w1 Hb y^7 <= 6.6*227*5e-6 y^6, i.e. it
    costs y^6 after the smallness, below the y^5 budget."""
    Hb2 = unknown("Hb2", above=0)
    with given(Hb2 * y <= exact("5e-6"), y > 0, y <= exact("1e-6")):
        return show(exact("66/10") * exact("227") * Hb2 * y**7 <= exact("66/10") * exact("227") * exact("5e-6") * y**6)


# ===========================================================================
# 6.  The threshold S*(H) and its monotonicity in H.
# ===========================================================================


@theorem
def Sstar_implies_rho_y_small():
    """S >= 10^12 rho^2 and y^2 S = 1 give rho y <= 10^-6: S*(H) = 10^12 rho^2 pays for the H."""
    with given(
        S >= exact("1e12") * rho**2,
        rho > 0, S > 0, y > 0, y**2 * S == 1,
        example=[rho == 1, S == exact("1e12"), y == exact("1e-6")],
    ):
        squares = rho**2 * y**2 <= exact("1e-12")
        return show(rho * y <= exact("1e-6"), using=[squares])


@theorem
def Sstar_monotone_in_H():
    """H <= H' gives (H+1)^2 <= (H'+1)^2: S*(H) = 10^12 (H+1)^2/25 is nondecreasing in H."""
    H2 = unknown("H2", above=0)
    with given(H2 >= H, H >= 0):
        return show((H + 1) ** 2 <= (H2 + 1) ** 2)


@theorem
def lambda_constant_monotone_in_H():
    """H <= H' gives (H+1)^2 + 1 <= (H'+1)^2 + 1: the Lambda line is nondecreasing in H."""
    H2 = unknown("H2", above=0)
    with given(H2 >= H, H >= 0):
        return show((H + 1) ** 2 + 1 <= (H2 + 1) ** 2 + 1)


@theorem
def bootstrap_keeps_h_bounded():
    """|h - h0| <= 60 I3 <= 198 y^3 <= 1 once y^3 <= 1/200 (S >= 200^(2/3)), so the excursion
    bound Hb = H + 1 holds, and Hb <= 5 rho when rho >= (H+1)/5."""
    with given(y**3 <= exact("1/200")):
        return show(60 * exact("33/10") * y**3 <= 1)


@theorem
def Sstar_dominates_dr_terms():
    """S*(H) = 10^12 rho^2 dominates the DR threshold's own H-terms: 2(H^2+1) <= 52 rho^2 <=
    10^12 rho^2 = S*(H) (using H^2+1 <= 26 rho^2, i.e. rho >= (H+1)/5).  So the DR one-trip
    threshold S_0 = max(S*(H), 200^(2/3), 2(H^2+1), (4 C_L/j_*)^(2/3), 2 a_hi + d) is
    nondecreasing in H."""
    with given(rho >= (H + 1) / 5, H >= 0, rho > 0):
        return show(2 * (H**2 + 1) <= exact("1e12") * rho**2)


# ===========================================================================
# 7.  The two normalisations.
# ===========================================================================


@theorem
def ratio_condition_embeds_band():
    """If a_hi <= 4 a_lo there is one unit a_star = a_hi/2 with [a_lo, a_hi] inside
    [a_star/2, 2 a_star]: the s1 box .5 <= a <= 2 contains the whole admissible band, so the
    literal s1 proofs and constants carry with 26 -> 26 rho^2."""
    alo = unknown("alo", above=0)
    ahi = unknown("ahi", above=0)
    with given(alo > 0, ahi > 0, ahi <= 4 * alo):
        a_star = ahi / 2
        return show(ahi <= 2 * a_star) and show(a_star <= 2 * alo)


@theorem
def scaling_energy_power():
    """Kepler scaling to physical units: (GM/a0)(a0/S)^3 = GM a0^2 S^-3, the power of the energy
    constant 270 when the trip has semimajor axis a0 rather than 1."""
    a0 = unknown("a0", above=0)
    GM = unknown("GM", above=0)
    with given(a0 > 0, GM > 0, S > 0):
        return show((GM / a0) * (a0 / S) ** 3 == GM * a0**2 / S**3)


@theorem
def scaling_spin_power():
    """The spin constant scales as GM a0^(7/2) S^(-5/2): the exponent bookkeeping 3 - 1/2 = 5/2,
    and 5/2 + 1/2 = 3."""
    return show(3 - exact("1/2") == exact("5/2")) and show(exact("5/2") + exact("1/2") == 3)


@theorem
def scaling_spin_ratio():
    """The a0 dependence of the spin constant is a0^(7/2) = a0^3 * a0^(1/2): checked on squares,
    (a0^3 * z)^2 = a0^7 with z^2 = a0."""
    a0 = unknown("a0", above=0)
    z = unknown("z", above=0)
    with given(a0 > 0, z > 0, z**2 == a0, example=[a0 == 1, z == 1]):
        return show((a0**3 * z) ** 2 == a0**7)


# ===========================================================================
# 8.  DR constants and their monotonicity in H.
# ===========================================================================

Cs = unknown("Cs", above=0)
Ca = unknown("Ca", above=0)
smax = unknown("smax", above=0)
kap = unknown("kap", above=0)
d = unknown("d", above=0)
alo = unknown("alo", above=0)
jstar = unknown("jstar", above=0)


@theorem
def dr_loss_coefficient():
    """C_L = 2 s_max C_s + kappa d^2 C_a/a_lo^2 >= 0: the DR loss term (s1-escape J_loss) with
    the H-general C_s = 158.4 (= 48*3.3) and C_a."""
    with given(Cs >= 0, Ca >= 0, smax >= 0, kap >= 0, d >= 0, alo > 0):
        return show(2 * smax * Cs + kap * d**2 * Ca / alo**2 >= 0)


@theorem
def dr_loss_monotone_in_Cs():
    """C_L is nondecreasing in C_s; with C_s = 160 >= 158.4 = 48*3.3 the pointwise DR spin input
    gives C_L free of the trip and of H beyond S*(H)."""
    Cs2 = unknown("Cs2", above=0)
    with given(Cs2 >= Cs, Cs >= 0, smax >= 0, kap >= 0, d >= 0, alo > 0):
        return show(2 * smax * Cs <= 2 * smax * Cs2)


@theorem
def dr_threshold_monotone():
    """S_0 = max(S*, (4 C_L/j_*)^(2/3), 2 a_hi + d) is nondecreasing in C_L: the DR threshold
    inherits the monotone S*(H)."""
    CL1 = unknown("CL1", above=0)
    CL2 = unknown("CL2", above=0)
    with given(CL2 >= CL1, CL1 >= 0, jstar > 0):
        return show(4 * CL1 / jstar <= 4 * CL2 / jstar)


@theorem
def dr_spin_input_constant():
    """The pointwise DR spin input | |s|(t) - |s|(t0) | <= 48 I3 <= 48 * 3.3 y^3 = 158.4 y^3
    <= 160 y^3, unchanged in H."""
    with given(I3 <= exact("33/10") * y**3, y > 0):
        return show(48 * I3 <= 160 * y**3)


# Prints:
#
#     s1 constants as monotone functions of H checked: b4-s1-excursions-repair-h-bound-constants
@main
def show_it():
    print(
        "s1 constants as monotone functions of H checked: "
        "b4-s1-excursions-repair-h-bound-constants"
    )
