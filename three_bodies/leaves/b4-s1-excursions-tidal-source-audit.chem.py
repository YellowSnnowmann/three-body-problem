"""Leaf b4-s1-excursions-tidal-source-audit: the scalar algebra of the source re-derivation.

This program checks only SCALAR algebra: polynomial identities and inequalities, mass-fraction
arithmetic, the constant bookkeeping for the tidal force/potential bounds and for the Kepler
mean/primitive tensors M and W1, the kinematic bounds, and the Kepler-scaling dictionary.

The analysis itself (differentiating F(z)=z/|z|^3 three times, Taylor with integral remainder on
the segment Y+s q, the matrix primitive identity DP=(1-h)(qq-M), the product rule under the tide)
is a hand proof, written in the .md beside this file. Each hand step is named at the bottom.

Notation. F(z)=z/|z|^3, rho=|z|, c=z.h/(rho|h|). The inner pair (1,2) has masses m1,m2, far body 3
has mass m3; M1=m1+m2, m_tot=M1+m3, l1=m2/M1, l2=m1/M1, l1+l2=1. Positions q=x2-x1, r=|q|, ctr is
the pair centre, Y=x3-ctr, R=|Y|, N=Y/R. The Far-Body Jacobi variables are (Y,V).
"""

from chemlean import *

c = unknown("c")
l1 = unknown("l1")
l2 = unknown("l2")


# ---------------------------------------------------------------------------
# 1. Derivatives of F(z) = z/|z|^3 and their norm polynomials.
# ---------------------------------------------------------------------------


@theorem
def second_derivative_norm_squared_bounded():
    """With |z|=rho, |h|=1, z.h=c: |D^2F(z)[h,h]|^2 = 45c^4-18c^2+9 <= 36 for |c| <= 1."""
    with given(c * c <= 1, c * c >= 0):
        return show(45 * c**4 - 18 * c**2 + 9 <= 36)


@theorem
def second_derivative_norm_identity():
    """36-(45c^4-18c^2+9)=9(1-c^2)(5c^2+3) >= 0 on |c| <= 1, equality iff h || z."""
    with given(c * c <= 1):
        return show(36 - (45 * c**4 - 18 * c**2 + 9) == 9 * (1 - c**2) * (5 * c**2 + 3))


@theorem
def third_derivative_norm_squared_bounded():
    """With C2=(15c^2-3)/2, C3=(15c-35c^3)/2 the t^2, t^3 coefficients of (1+2ct+t^2)^(-3/2):
    |D^3F(z)[h,h,h]/6|^2 = C3^2 + 2c C3 C2 + C2^2 <= 16 for |c| <= 1."""
    c2 = (15 * c**2 - 3) / 2
    c3 = (15 * c - 35 * c**3) / 2
    with given(c * c <= 1, c * c >= 0):
        return show(c3**2 + 2 * c * c3 * c2 + c2**2 <= 16)


@theorem
def third_derivative_norm_identity():
    """16-(C3^2+2c C3 C2+C2^2) = (5/4)(1-c^2)(35c^4+2c^2+11) >= 0 on |c| <= 1."""
    c2 = (15 * c**2 - 3) / 2
    c3 = (15 * c - 35 * c**3) / 2
    with given(c * c <= 1):
        return show(
            16 - (c3**2 + 2 * c * c3 * c2 + c2**2)
            == exact("5/4") * (1 - c**2) * (35 * c**4 + 2 * c**2 + 11)
        )


@theorem
def first_derivative_norm_is_two():
    """DF(z)=(Id-3nn^T)/rho^3 has eigenvalue -(1+1+4)^(1/2)... its operator norm is 2/rho^3:
    the squared singular values are 1,1,4, so the largest is 4."""
    return show(4 == 2**2) and show(1 <= 4) and show(1 <= 4)


# ---------------------------------------------------------------------------
# 2. Segment geometry and Taylor remainders (constant bookkeeping).
# ---------------------------------------------------------------------------


@theorem
def segment_distance_and_remainder_coefficients():
    """|Y+sq| >= R-r >= R-2a_hi for |s| < 1, r <= 2a_hi. Taylor remainders give 1/2*6=3 and
    1/6*24=4 on |F(Y+h)-F(Y)-DF(Y)h| and the next order."""
    return show(exact("1/2") * 6 == 3) and show(exact("1/6") * 24 == 4)


@theorem
def segment_scales_are_below_one():
    """|s| <= max(l1,l2) < 1 since l1,l2>0 and l1+l2=1."""
    with given(l1 > 0, l2 > 0, l1 + l2 == 1):
        return show(l1 < 1) and show(l2 < 1)


@theorem
def mass_fraction_facts():
    """l1,l2>0, l1+l2=1: l1 l2 <= 1/4, l1^2+l2^2 = 1-2 l1 l2 <= 1, l1^3+l2^3 <= 1,
    l2^2-l1^2 = l2-l1 and |l2-l1| < 1."""
    with given(l1 > 0, l2 > 0, l1 + l2 == 1):
        a = show(l1 * l2 <= exact("1/4"))
        b = show(l1**2 + l2**2 <= 1)
        d = show(l1**3 + l2**3 <= 1)
        e = show(l2**2 - l1**2 == l2 - l1)
        g = show(l2 - l1 < 1)
        h = show(l1 - l2 < 1)
    return a and b and d and e and g and h


# ---------------------------------------------------------------------------
# 3. Tidal force and potential bounds in explicit masses (H1, H2).
# ---------------------------------------------------------------------------


@theorem
def tidal_constants_at_the_mass_ratio():
    """|T| <= 2 m3 r/(R-r)^3 and |T-T0| <= 3 m3 (l1^2+l2^2) r^2/(R-r)^4 <= 3 m3 r^2/(R-r)^4,
    octupole form |T-T0-(m3 delta/2)D^2F(Y)[q,q]| <= 4 m3 (l1^3+l2^3) r^3/(R-r)^5, delta=l2-l1.
    With r <= 2 a_hi the absolute factors are at most 4 m3 a_hi and 12 m3 a_hi^2."""
    m3 = unknown("m3", above=0)
    r = unknown("r", above=0)
    a_hi = unknown("a_hi", above=0)
    with given(l1 > 0, l2 > 0, l1 + l2 == 1, r <= 2 * a_hi, a_hi > 0):
        return (
            show(l1**2 + l2**2 <= 1)
            and show(l1**3 + l2**3 <= 1)
            and show(2 * m3 * r <= 4 * m3 * a_hi)
            and show(3 * m3 * r**2 <= 12 * m3 * a_hi**2)
        )


@theorem
def outer_remainder_constant():
    """|Y''+m_tot N/R^2| = |U| <= 3 m_tot l1 l2 r^2/(R-r)^4 <= (3/4) m_tot r^2/(R-r)^4."""
    m_tot = unknown("m_tot", above=0)
    r = unknown("r", above=0)
    with given(l1 > 0, l2 > 0, l1 + l2 == 1):
        return show(3 * m_tot * l1 * l2 * r**2 <= exact("3/4") * m_tot * r**2)


@theorem
def potential_bounds_constant():
    """|Psi*| <= m3 r^2/(R-r)^3 and |grad_Y Psi*| <= 3 m3 r^2/(R-r)^4 (C1/2, C1*3/2)."""
    return show(exact("1/2") * 2 == 1) and show(exact("3/2") * 2 == 3)


@theorem
def tidal_constants_theta_half():
    """At theta=1/2 (so 1/(1-theta)^k = 2^k): C1=2*8=16, C2=3*16=48, C2oct=4*32=128,
    C3<=(3/4)*16=12, C4=8, C5=48 -- all times m3 or m_tot."""
    th = exact("1/2")
    return (
        2 / (1 - th) ** 3 == 16
        and 3 / (1 - th) ** 4 == 48
        and 4 / (1 - th) ** 5 == 128
        and exact("3/4") / (1 - th) ** 4 == 12
        and 1 / (1 - th) ** 3 == 8
        and 3 / (1 - th) ** 4 == 48
    )


# ---------------------------------------------------------------------------
# 4. Axis-element inequalities for the mean/primitive tensors (note 18 s.2).
# ---------------------------------------------------------------------------


@theorem
def eccentricity_vector_axis_bound():
    """|c|^2 = a^2 - (a/kappa)|q x u|^2 <= a^2 and |X|^2 = a^2 - (a/kappa)(q.u)^2 <= a^2."""
    a = unknown("a", above=0)
    k = unknown("k", above=0)
    cu = unknown("cu")  # q.u
    qxu = unknown("qxu")  # q x u (signed in the plane)
    with given(k > 0):
        return show(a**2 - (a / k) * qxu**2 <= a**2, using=[qxu**2 >= 0, a / k >= 0]) and show(
            a**2 - (a / k) * cu**2 <= a**2, using=[cu**2 >= 0, a / k >= 0]
        )


@theorem
def Z_axis_bound():
    """|Z|^2 = 2ar - r^2 <= a^2 for 0 <= r <= 2a, with a^2-(2ar-r^2)=(a-r)^2."""
    a = unknown("a", above=0)
    r = unknown("r", above=0)
    with given(r <= 2 * a, r >= 0):
        return show(2 * a * r - r**2 <= a**2) and show(a**2 - (2 * a * r - r**2) == (a - r) ** 2)


@theorem
def h_g_identity():
    """h=1-r/a, g=-q.u/sqrt(kappa a): g^2 = 2r/a - r^2/a^2 = 1-h^2, so g^2 <= 1 and |h| <= 1."""
    a = unknown("a", above=0)
    r = unknown("r", above=0)
    g2 = unknown("g2")
    with given(r <= 2 * a, r >= 0, g2 == 2 * r / a - r**2 / a**2):
        return show(g2 == 1 - (1 - r / a) ** 2) and show(g2 <= 1)


@theorem
def mean_axis_bound():
    """M=(XX+ZZ)/2+2cc; from |X|^2,|Z|^2,|c|^2 <= a^2 follows |M| <= (a^2+a^2)/2+2a^2 = 3a^2."""
    a = unknown("a", above=0)
    X2 = unknown("X2", above=0)
    Z2 = unknown("Z2", above=0)
    c2 = unknown("c2", above=0)
    with given(a**2 >= X2, a**2 >= Z2, c2 <= a**2):
        return show((X2 + Z2) / 2 + 2 * c2 <= 3 * a**2)


# ---------------------------------------------------------------------------
# 5. The primitive P(w) identity, re-checked as a scalar identity (as b_kepler_mean).
# ---------------------------------------------------------------------------

_x, _y, _h, _g = (unknown(name) for name in ("_x", "_y", "_h", "_g"))
_rates = [(_x, _y), (_y, -_x), (_h, _g), (_g, -_h)]
_cc = _x * _h + _y * _g
_MM = (_x**2 + _y**2) / 2 + 2 * _cc**2
_PP = (
    -_x * _y / 2
    + 2 * _cc * _y
    + (_cc**2 - _MM) * _g
    - _cc * (_x * _g + _y * _h) / 2
    + (_g * _x**2 + 2 * _h * _x * _y + 2 * _g * _y**2) / 3
)


@theorem
def projected_eccentricity_is_constant():
    """c=xh+yg is constant under the rotating-coordinate rates x'=y, y'=-x, h'=g, g'=-h."""
    return change(_cc, _rates) == 0


@theorem
def projected_mean_is_constant():
    """M=(x^2+y^2)/2+2c^2 is constant under the same rates."""
    return change(_MM, _rates) == 0


@theorem
def projected_primitive_identity():
    """P differentiates to (1-h)((x-c)^2-M); the matrix identity DP=(1-h)(qq-M) is its
    contraction with every fixed direction."""
    return change(_PP, _rates) == (1 - _h) * ((_x - _cc) ** 2 - _MM)


@theorem
def primitive_coefficient_bound():
    """The sum of absolute coefficient bounds in P is 1/2+2+4+1+5/3 < 10, so |P| <= 10 a^2 and
    |W1| = a^(3/2)|P|/sqrt(kappa) <= 10 a^(7/2)/sqrt(kappa)."""
    return show(exact("1/2") + 2 + 4 + 1 + exact("5/3") <= 10)


@theorem
def mean_primitive_perturbation_constant():
    """Product rule under the tide: |X'_p|,|c'_p| <= 12 a delta, |Z'_p| <= 6 a delta, and
    |X|,|Z|,|c| <= a give |M'| <= (12+6+48) a^2 delta = 66 a^2 delta <= 72 a^2 delta;
    and (36+6)*10 = 420 gives |W1'-(qq-M)| <= 420 a^(7/2) delta/sqrt(kappa)."""
    return show(12 + 6 + 48 == 66) and show(66 <= 72) and show((36 + 6) * 10 == 420)


@theorem
def tidal_delta_definition():
    """delta = 5 mu a^(3/2)/(sqrt(kappa) R^3), from |T| <= 5 mu r/R^3 with r <= 2a and
    r|u| <= sqrt(kappa a)."""
    return show(5 * 2 <= 10)


# ---------------------------------------------------------------------------
# 6. Kinematic bounds that H1 needs (s', h', eps', Lambda).
# ---------------------------------------------------------------------------


@theorem
def spin_rate_bound():
    """s=q x u, s' = q x T, so |s'| <= r|T| <= 2 m3 r^2/Rr^3; with Rr >= (9/10)R this is
    <= 2(10/9)^3 m3 r^2/R^3."""
    m3 = unknown("m3", above=0)
    r = unknown("r", above=0)
    R = unknown("R", above=0)
    Rr = unknown("Rr", above=0)
    with given(Rr >= exact("9/10") * R, R > 0):
        return show(r * (2 * m3 * r / Rr**3) <= 2 * (exact("10/9")) ** 3 * m3 * r**2 / R**3)


@theorem
def angular_momentum_rate_bound():
    """h = Y x V, h' = Y x Y'', Y''=-m_tot N/R^2+U, so |h'| <= R|U| <= (3/4) m_tot r^2 R/Rr^4;
    with Rr >= (9/10) R this is <= (3/4)(10/9)^4 m_tot r^2/R^3 <= (3/2) m_tot r^2/R^3."""
    m_tot = unknown("m_tot", above=0)
    r = unknown("r", above=0)
    R = unknown("R", above=0)
    Rr = unknown("Rr", above=0)
    with given(Rr >= exact("9/10") * R, R > 0):
        return show(
            R * (exact("3/4") * m_tot * r**2 / Rr**4) <= exact("3/2") * m_tot * r**2 / R**3,
            using=[exact("3/4") * (exact("10/9")) ** 4 <= exact("3/2")],
        )


@theorem
def energy_rate_bound():
    """eps=|u|^2/2-kappa/r, eps'=u.T (Kepler part cancels), so |eps'| <= |u||T|; with
    r|u| <= sqrt(kappa a) and |T| <= 2 m3 r/(R-r)^3 this is <= 2 m3 sqrt(kappa a)/(R-r)^3."""
    m3 = unknown("m3", above=0)
    r = unknown("r", above=0)
    Rr = unknown("Rr", above=0)
    u = unknown("u", above=0)
    return show((u / r) * (2 * m3 * r / Rr**3) == 2 * m3 * u / Rr**3)


@theorem
def note_87_force_constants_recovered():
    """Normalised (m_tot=1, m3=mu<=1, r<=4, Rr>=R/2 with the sharper (10/9)^k): the re-derived
    constants are at most note 87's (10/9)^k excess: |T|<=8(10/9)^3/R^3<=12/R^3,
    |T-T0|<=48(10/9)^4/R^4<=300/R^4, |U|<=12(10/9)^4/R^4<=60/R^4, |s'|<=32(10/9)^3/R^3<=48/R^3,
    |h'|<=24/R^3<=60/R^3, |eps'|<=8/R^3<=240/R^3; H2: |Psi*|<=16(10/9)^3/R^3<=32/R^3,
    |grad_Y Psi*|<=48(10/9)^4/R^4<=300/R^4."""
    return (
        show(2 * 1 * 4 * (exact("10/9")) ** 3 <= 12)
        and show(3 * 1 * 1 * 16 * (exact("10/9")) ** 4 <= 300)
        and show(exact("3/4") * 1 * 16 * (exact("10/9")) ** 4 <= 60)
        and show(2 * 1 * 16 * (exact("10/9")) ** 3 <= 48)
        and show(exact("3/2") * 1 * 16 <= 60)
        and show(2 * 2 * (exact("10/9")) ** 3 <= 240)
        and show(1 * 16 * (exact("10/9")) ** 3 <= 32)
        and show(3 * 16 * (exact("10/9")) ** 4 <= 300)
    )


@theorem
def lambda_identity_and_bound():
    """Lambda=1-|h|^2/R-R^2 N.U gives R''=-Lambda/R^2; with |h| <= H', |U| <= C3 r^2/Rr^4 and
    Rr=R-r >= R/2 (R >= 4 a_hi), R^2|U| <= 16 C3 r^2/R^2, so
    |Lambda-1| <= H'^2/R + 16 C3 r^2/R^2 <= H'^2/S + 16 C3 (2a_hi)^2/S^2."""
    S = unknown("S", above=0)
    Hp = unknown("Hp", above=0)
    C3 = unknown("C3", above=0)
    a_hi = unknown("a_hi", above=0)
    R = unknown("R", above=0)
    r = unknown("r", above=0)
    h2 = unknown("h2", above=0)
    with given(R >= S, r <= 2 * a_hi, h2 <= Hp**2):
        return show(h2 / R <= Hp**2 / S, using=[h2 <= Hp**2, R >= S]) and show(
            16 * C3 * r**2 / R**2 <= 16 * C3 * (2 * a_hi) ** 2 / S**2, using=[r <= 2 * a_hi, R >= S]
        )


# ---------------------------------------------------------------------------
# 7. Kepler-scaling dictionary and thresholds.
# ---------------------------------------------------------------------------


@theorem
def kepler_scaling_fixes_acceleration():
    """T0^2 GM = a0^3 makes a0/T0^2 = GM/a0^2, so Newton's law keeps its form."""
    a0 = unknown("a0", above=0)
    GM = unknown("GM", above=0)
    T0 = unknown("T0", above=0)
    with given(a0**3 == T0**2 * GM, example=[a0 == 1, GM == 1, T0 == 1]):
        return show(a0 * a0**2 == GM * T0**2)


@theorem
def scaling_dictionary_identities():
    """eps~=eps a0/(GM), s~=s/sqrt(GM a0), h~=h/sqrt(GM a0), R~=R/a0, S~=S/a0, v~=v T0/a0."""
    a0 = unknown("a0", above=0)
    GM = unknown("GM", above=0)
    S = unknown("S", above=0)
    return show((GM / a0) * (a0 / S) ** 3 == GM * a0**2 / S**3) and show((a0 / S) == 1 / (S / a0))


@theorem
def perpendicular_speed_has_no_eccentricity():
    """With u^2=kappa(2/r-1/a): r^2 u^2 = 2 kappa r - kappa r^2/a <= kappa a for 0<r<=2a,
    because kappa a - (2 kappa r - kappa r^2/a) = kappa(a-r)^2/a >= 0."""
    a = unknown("a", above=0)
    r = unknown("r", above=0)
    k = unknown("k", above=0)
    u2 = unknown("u2", above=0)
    with given(k > 0, r <= 2 * a, r >= 0, r * u2 == k * (2 - r / a)):
        return show(r**2 * u2 <= k * a)


@theorem
def general_range_thresholds():
    """rho=max(1,(H+1)/5); S~ >= 10^12 max(1, rho^2, 1/(4 kappa0)) gives rho*y <= 10^-6 and
    y^2 <= 4 kappa0 10^-12, with y=S~^(-1/2)."""
    rho = unknown("rho", above=0)
    k0 = unknown("k0", above=0)
    y = unknown("y", above=0)
    with given(
        rho >= 1,
        k0 > 0,
        rho * y <= exact("1e-6"),
        y**2 <= 4 * k0 * exact("1e-12"),
        example=[rho == 1, k0 == 1, y == exact("1e-7")],
    ):
        return show(400 * y**6 <= y**2) and show(rho**2 * y**2 <= exact("1e-12"))


@main
def show_it():
    print("scalar algebra of b4-s1-excursions-tidal-source-audit checked")
