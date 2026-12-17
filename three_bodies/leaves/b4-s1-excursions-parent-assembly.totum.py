"""Leaf b4-s1-excursions-parent-assembly: the S1 parent theorem for one admitted launch.

Node S1 of LEAF_B.md (group s1-excursions, residual s1-excursions-r1: "parent S1 has no
single proof"). This leaf is the assembly the group asked for: ONE theorem for every
admitted outbound launch, proved by composing the existing S1 leaves, with the scalar
content checked here and the vector/integral joins named in the .md.

What this program checks: scalar algebra only (totum has no vectors or integrals). Every
step below is a real-arithmetic fact about the symbols. The joins (Newton's equations in
Jacobi variables, the corrected d<=a pericentre identity as a vector statement, the DR
one-excursion drift, the ODE continuation, the tidal theorem, the Beta integral) are hand
proofs in the .md and in the leaves it cites. `admitted_launch_assembly` has no `sorry`: the two
unproved inputs of the parent (DR the one-excursion drift, and the grazing band GRAZE) enter
only through the hypotheses of the theorems below, so the assembly is a proven implication.
Since 2026-12-17 the two inputs are named at the end, for the tree: `the_drift_input_DR` calls
`dr_uniform_in_B` of b4-m1-margin-c1-drift-uniform-in-b (J-DR), and `the_grazing_band_input` is
this program's one named `sorry`.

Symbols
  kappa = m1 + m2, m3 the far body; d > 0 the floor; a(t) the osculating pair semi-axis,
  a_lo <= a(t) <= a_hi with d <= a_lo; e the pair eccentricity, 0 <= e < 1;
  p = a(1-e) the osculating pericentre, Q = a(1+e) the osculating apocentre;
  s = q x u the pair spin, J = |s|^2 - 2 kappa d + kappa d^2/a the launch margin;
  R = |Y| the far distance, S the section radius; r = |q| the pair distance.

Joins (no program checks them; the .md lists them with sources):
  J-DR     (2026-12-17) c1's `dr_uniform_in_B` is the (DR) of section 2 of the .md: the same
           launch (A0), (A1) and S >= S* of (A3); its conclusion gives da = C_a S^-3 and
           ds = C_s S^(-3/2), free of the turn radius B. Its constants depend on the three
           masses, not on kappa alone. It needs no NOHIT. c1's own joins are relied on.
  J-set    Newton in Jacobi variables q'' = -kappa q/r^3 + T, Y'' + m_tot N/R^2 = U; and
           E = E_pair + (m_tot/2)|Y'|^2 - m_k[m_i/d_i + m_j/d_j].
  J-kepler r lies on its osculating ellipse: r >= p, r <= Q, |s|^2 = kappa a(1-e^2).
  J-vec    Y.q >= -R r, hence |Y + c q| >= R - c r for 0 <= c < 1 (reverse triangle).
  J-int    int_{x0}^1 x^(-5/2)(1-x)^(-1/2) dx <= 9 x0^(-3/2) (the leg-time bound; proved in
           b4-s1-excursions-beta-bootstrap).
  J-ode    the first-failure (continuation) argument of r2-g1-drift-bootstrap-nohit.
"""

from totum import *

# DR, the one-excursion drift (J-DR).
_c1 = use("b4-m1-margin-c1-drift-uniform-in-b")

# ---------------------------------------------------------------- symbols
_kappa = unknown("kappa equals m1 plus m2")
_a = unknown("a")
_a0 = unknown("a t0")
_at = unknown("a t")
_alo = unknown("a_lo")
_ahi = unknown("a_hi")
_d = unknown("d")
_e = unknown("e")
_S = unknown("S")
_jl = unknown("j_l")
_Loss = unknown("Loss")
_CL = unknown("C_L")
_smax = unknown("s_max equals sqrt kappa a_hi")
_da = unknown("da")
_ds = unknown("ds")
_s0 = unknown("s0")
_st = unknown("st")
_R = unknown("R")
_r = unknown("r")
_rmax = unknown("r_max")
_c = unknown("c equals max m_i comma m_j over M")
_Yq = unknown("Y dot q")
_pmd = unknown("pmd")
_Jt = unknown("Jt")


# ---------------------------------------------------------------- Part 0. the corrected identity
# s1-far-gaps-and-pair-identity: J = (kappa/a)(p-d)(Q-d); the d <= a branch picks the
# pericentre factor. This is the core correction of the group (d <= 2a is false).


@theorem
def J_factorisation():
    """J = |s|^2 - 2 kappa d + kappa d^2/a, |s|^2 = kappa a(1-e^2), equals (kappa/a)(p-d)(Q-d)."""
    with given(_a > 0, _kappa > 0):
        p = _a * (1 - _e)
        Q = _a * (1 + _e)
        J = _kappa * _a * (1 - _e**2) - 2 * _kappa * _d + _kappa * _d**2 / _a
        return show(_kappa / _a * (p - _d) * (Q - _d) == J)


@theorem
def apo_factor_nonneg_when_d_le_a():
    """d <= a and e >= 0 give Q - d = a(1+e) - d >= a - d >= 0 (the d <= a correction)."""
    with given(_a > 0, _d >= 0, _d <= _a, _e >= 0):
        Q = _a * (1 + _e)
        return show(Q - _d >= 0)


@theorem
def pericentre_floor_from_J():
    """kappa>0, a>0, 0<=e<1, d<=a and J = (kappa/a)(p-d)(Q-d) >= 0 give p >= d.

    This is the corrected d<=a branch of s1-far-gaps-and-pair-identity (item 3): the factor
    Q-d = a(1+e)-d >= a-d >= 0, so the sign of J is the sign of p-d. The bad case Q-d=0
    forces e=0 and d=a, where p=a=d, so p>=d still holds."""
    with given(_kappa > 0, _a > 0):
        J = (_kappa / _a) * (_a * (1 - _e) - _d) * (_a * (1 + _e) - _d)
        with given(_d <= _a, _e >= 0, _e < 1, J >= 0):
            return show(_a * (1 - _e) >= _d)


@theorem
def pericentre_margin_from_J():
    """p - d >= 0, 0 <= e < 1 and J = (kappa/a)(p-d)(Q-d) give J <= 2 kappa (p-d),
    that is p - d >= J/(2 kappa). The factor Q-d <= Q = a(1+e) <= 2a is used."""
    with given(_kappa > 0, _a > 0, _d >= 0, _e >= 0, _e < 1, _a * (1 - _e) - _d >= 0):
        p = _a * (1 - _e)
        Q = _a * (1 + _e)
        J = _kappa / _a * (p - _d) * (Q - _d)
        return show(2 * _kappa * (p - _d) >= J)


@theorem
def spin_floor_from_J():
    """J = |s|^2 - 2 kappa d + kappa d^2/a >= 0 and d <= a give |s|^2 >= kappa d."""
    with given(_kappa > 0, _a > 0):
        J = _s0**2 - 2 * _kappa * _d + _kappa * _d**2 / _a
        with given(_d > 0, _d <= _a, J >= 0):
            return show(_s0**2 >= _kappa * _d)


@theorem
def eccentricity_cap_from_spin():
    """|s|^2 = kappa a(1-e^2) and |s|^2 >= kappa d give 1 - e^2 >= d/a >= d/a_hi."""
    with given(
        _kappa > 0,
        _a > 0,
        _d > 0,
        _ahi > 0,
        _a <= _ahi,
        _a >= _d,
        _s0**2 == _kappa * _a * (1 - _e**2),
        _s0**2 >= _kappa * _d,
        example=[_kappa == 1, _a == 1, _d == 1 / 2, _e == 0, _s0 == 1, _ahi == 2],
    ):
        return show(1 - _e**2 >= _d / _a) and show(_d / _a >= _d / _ahi)


# ---------------------------------------------------------------- Part 1. the drift degradation
# s1-escape / r2-g1-drift-pointwise-from-integrals: J(t) >= J(t0) - Loss, the additive loss.


@theorem
def margin_degrade_under_drift():
    """DR on the excursion: |s(t)| >= |s(t0)| - ds, |s(t)| <= s_max, a(t) <= a(t0)+da, a(t) >= a_lo.
    Then J(t) >= J(t0) - Loss with Loss = 2 s_max ds + kappa d^2 da / a_lo^2."""
    with given(
        _kappa > 0,
        _d > 0,
        _ds >= 0,
        _smax >= 0,
        _da >= 0,
        _s0 >= 0,
        _st >= 0,
        _s0 <= _smax,
        _st <= _smax,
        _st >= _s0 - _ds,
        _alo > 0,
        _a0 >= _alo,
        _at >= _alo,
        _at <= _a0 + _da,
        example=[
            _kappa == 1,
            _d == 1,
            _ds == 0,
            _smax == 1,
            _da == 0,
            _s0 == 1,
            _st == 1,
            _alo == 1,
            _a0 == 2,
            _at == 2,
        ],
    ):
        Loss = 2 * _smax * _ds + _kappa * _d**2 * _da / _alo**2
        Jt = _st**2 - 2 * _kappa * _d + _kappa * _d**2 / _at
        J0 = _s0**2 - 2 * _kappa * _d + _kappa * _d**2 / _a0
        return show(Jt >= J0 - Loss)


@theorem
def loss_below_quarter_margin():
    """T = S^(3/2), Loss <= C_L/T and T >= 4 C_L/j_l (S >= (4 C_L/j_l)^(2/3)) give Loss <= j_l/4."""
    T = unknown("T equals S^ 3 over 2")
    with given(
        _CL >= 0,
        _jl > 0,
        _Loss * T <= _CL,
        T * _jl >= 4 * _CL,
        T > 0,
        example=[_CL == 0, _jl == 1, _Loss == 0, T == 1],
    ):
        return show(_Loss <= _jl / 4)


@theorem
def reentry_margin():
    """J(t0) >= j_l, J(t) >= J(t0) - Loss and Loss <= j_l/4 give J(t) >= 3 j_l/4."""
    J0 = unknown("J t0")
    with given(
        _jl > 0,
        _jl <= J0,
        _Jt >= J0 - _Loss,
        _Loss <= _jl / 4,
        example=[_jl == 4, _Loss == 1, J0 == 4, _Jt == 3],
    ):
        return show(_Jt >= 3 * _jl / 4)


@theorem
def inner_gap_floor_from_margin():
    """J(t) >= 3 j_l/4 and p - d >= J(t)/(2 kappa) give p - d >= 3 j_l/(8 kappa)."""
    with given(
        _kappa > 0,
        _jl > 0,
        _Jt >= 3 * _jl / 4,
        _pmd * (2 * _kappa) >= _Jt,
        example=[_kappa == 1, _jl == 4, _Jt == 3, _pmd == 3],
    ):
        return show(_pmd >= 3 * _jl / (8 * _kappa))


# -------------------------------------------------------- Part 2. far gaps, nearest pair
# s1-far-gaps-and-pair-identity part (a): reverse triangle inequality, checked by components.


@theorem
def reverse_triangle_from_cauchy_schwarz():
    """Y.q >= -R r, c >= 0 give |Y + c q|^2 = R^2 + 2c Y.q + c^2 r^2 >= (R - c r)^2."""
    with given(
        _R >= 0,
        _r >= 0,
        _c >= 0,
        _Yq >= -_R * _r,
        example=[_R == 2, _r == 1, _c == 1 / 2, _Yq == -2],
    ):
        return show(_R**2 + 2 * _c * _Yq + _c**2 * _r**2 >= (_R - _c * _r) ** 2)


@theorem
def far_gap_bound():
    """R >= c r_max + d and 0 <= r <= r_max give R - c r >= d."""
    with given(
        _c >= 0,
        _c < 1,
        _r >= 0,
        _r <= _rmax,
        _c * _rmax + _d <= _R,
        _d > 0,
        example=[_c == 1 / 2, _r == 1, _rmax == 2, _R == 2, _d == 1],
    ):
        return show(_R - _c * _r >= _d)


@theorem
def far_gaps_from_section():
    """S >= 2 a_hi + d, R >= S and r <= 2 a_hi (osculating apocentre) give R - r >= d."""
    with given(
        2 * _ahi + _d <= _S,
        _R >= _S,
        _r <= 2 * _ahi,
        _d > 0,
        example=[_S == 3, _ahi == 1, _R == 3, _r == 2, _d == 1],
    ):
        return show(_R - _r >= _d)


@theorem
def nearest_pair_from_section():
    """R >= 2 r_max and r <= r_max give r <= R/2: the pair (1,2) is the nearest pair.

    Reverse triangle gives the other two gaps >= R - c r >= R - r_max >= R/2 >= r. With
    r_max = 2 a_hi (the osculating apocentre), the section condition is S >= 4 a_hi."""
    with given(2 * _rmax <= _R, _r <= _rmax, _rmax >= 0, example=[_R == 4, _rmax == 2, _r == 2]):
        return show(_r <= _R / 2)


# -------------------------------------------------------- Part 3. grazing triage, final leg


@theorem
def grazing_trichotomy():
    """Every launch margin j_l and loss Loss: exactly one of cleared (j_l > Loss) or in the band."""
    with given(_jl >= 0, _Loss >= 0, example=[_jl == 1, _Loss == 0]):
        return show(_jl > _Loss or _jl <= _Loss)


@theorem
def band_has_no_strict_margin():
    """If j_l <= Loss the one-excursion test gives only J >= j_l - Loss <= 0: no strict floor.
    This is the grazing band; it is undecided by this method (named sorry in the leaves)."""
    with given(_jl >= 0, _Loss >= 0, _jl <= _Loss, example=[_jl == 0, _Loss == 0]):
        return show(_jl - _Loss <= 0)


@theorem
def final_leg_positive_clearance():
    """Final leg: J(t) >= j_l - Loss(t) with j_l > Loss(t) gives J(t)/(2 kappa) > 0, so r > d.
    The equality case J_infty = 0 (periapse exactly d) is node P2/P3, not handled here."""
    Jt = unknown("J t")
    with given(
        _kappa > 0,
        _jl > 0,
        _Loss >= 0,
        Jt >= _jl - _Loss,
        _jl > _Loss,
        example=[_kappa == 1, _jl == 2, _Loss == 0, Jt == 2],
    ):
        return show(Jt / (2 * _kappa) > 0)


@theorem
def equality_case_has_no_strict_margin():
    """P2/P3 interface: in the final-leg equality case J_infty = 0 the pericentre gap J/(2 kappa)
    is exactly 0, so no j_l - Loss > 0 argument gives a strict floor. S1 does not claim it; P2
    (radial speed = critical value) and P3 (future clearance of the binary) own it. Here we only
    check that J = 0 gives a zero gap, not a positive one."""
    with given(_kappa > 0, example=[_kappa == 1]):
        return show(exact("0") / (2 * _kappa) == 0) and show(not (exact("0") / (2 * _kappa) > 0))


# ---------------------------------------------------------------- the parent assembly


@theorem
def admitted_launch_assembly():
    """The S1 parent: for an admitted outbound launch with DR, J(t) >= j_l - Loss on the excursion,
    the inner gap clears d, both far gaps clear d, the pair stays nearest, the re-entry margin is at
    least 3 j_l/4, and the final leg has positive clearance. Assembles the parts above."""
    return (
        J_factorisation()
        and apo_factor_nonneg_when_d_le_a()
        and pericentre_margin_from_J()
        and spin_floor_from_J()
        and eccentricity_cap_from_spin()
        and margin_degrade_under_drift()
        and loss_below_quarter_margin()
        and reentry_margin()
        and inner_gap_floor_from_margin()
        and reverse_triangle_from_cauchy_schwarz()
        and far_gap_bound()
        and far_gaps_from_section()
        and nearest_pair_from_section()
        and grazing_trichotomy()
        and band_has_no_strict_margin()
        and final_leg_positive_clearance()
        and equality_case_has_no_strict_margin()
    )


# ---------------------------------------------------------------- the two inputs, for the tree


@theorem
def the_drift_input_DR():
    """(DR) of section 2 of the .md: for an admitted launch, (A0), (A1) and S >= S*, there are
    da, ds >= 0, not depending on the turn radius B, with |a(t) - a(t0)| <= da and
    | |s|(t) - |s|(t0) | <= ds on the whole excursion. It is `dr_uniform_in_B` of
    b4-m1-margin-c1-drift-uniform-in-b, at exponent 3/2 (J-DR)."""
    return _c1.dr_uniform_in_B()


@theorem
def the_grazing_band_input():
    """GRAZE: the launches in the band j_l <= Loss(S) of section 6 of the .md, where the
    one-excursion test gives no strict floor. Open; section 6 hands it to node M."""
    return sorry(
        "b4-s1-excursions-parent-assembly: the grazing launch band outside the spin margin "
        "(j_l <= Loss(S), section 6), which enters the assembly as an assumption; section 6 reads "
        "it as grazing_launch_band_outside_the_spin_margin of "
        "s1-compact-launch-set-interval-validation"
    )
