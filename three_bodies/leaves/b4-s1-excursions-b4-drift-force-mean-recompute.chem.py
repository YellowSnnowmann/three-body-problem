"""Leaf b4-s1-excursions-b4-drift-force-mean-recompute: the scalar algebra of a first-principles
re-derivation of the note-87 section-2 force bounds and the note-18 sections-2/3 Kepler mean tensor.

This program checks only SCALAR/EXACT algebra: the Legendre and Gegenbauer generating-function
coefficients (as truncated polynomial identities), the derivative norm polynomials of
F(z)=z/|z|^3, the Taylor-remainder coefficients, the multipole bookkeeping (quadrupole = T0,
octupole = (m3 delta/2) D^2F(Y)[q,q]), the general-mass force/potential constants, the kinematic
(cid: s', h', b', eps', Lambda) constants, the eccentric-anomaly moments and the mean tensor
Mbar=(a^2/2)[(1-e^2)P+5 b b^T], the Kepler primitive W1 (its scalar projection identity and its
coefficient sum), and the constants as monotone functions of the angular-momentum height H and of
the semimajor-axis ratio R_a = a_hi/a_lo.

The analysis itself (the differentiations, Taylor's theorem with integral remainder on the segment
Y+s q, the Kepler-flow substitution, the elementary eccentric-anomaly integrals, the smoothness of
the Kepler flow) is a hand proof in the .md beside this file, and its standard inputs are listed
there as joins made by reading. This program has NO `sorry` and NO `use`; every line below is false
if it is not exactly true.

Notation. Units G=1. Masses m1,m2>0 (inner pair) and m3>0 (far body). M=m1+m2, m_tot=M+m3,
l1=m2/M, l2=m1/M, l1+l2=1, delta=l2-l1. Positions q=x2-x1, r=|q|; pair centre ctr=(m1 x1+m2 x2)/M,
Y=x3-ctr, R=|Y|, N=Y/R; inner spin s=q x u, eccentricity vector b=u x s/M - q/r, e=|b|, a>0 the
semimajor axis. F(z)=z/|z|^3. T0=m3(3 N N^T - I)q/R^3 = -m3 DF(Y)q.
"""

from chemlean import *

c = unknown("c")
x = unknown("x")
t = unknown("t")
l1 = unknown("l1")
l2 = unknown("l2")

# Components of two vectors a, b and a fixed direction e, for the symmetric-product bridge.
_ax, _ay, _az = (unknown(name) for name in ("ax", "ay", "az"))
_bx, _by, _bz = (unknown(name) for name in ("bx", "by", "bz"))
_ex, _ey, _ez = (unknown(name) for name in ("ex", "ey", "ez"))


# ---------------------------------------------------------------------------
# 1. The Legendre and Gegenbauer generating functions, as truncated identities.
#    S(t)=sum_{k<=3} P_k(x) t^k with P_1=x, P_2=(3x^2-1)/2, P_3=(5x^3-3x)/2, so
#    (1-2 x t + t^2) S(t)^2 = 1 + t^4 Q_L. This pins the Legendre coefficients.
#    R(t)=1-3ct+C_2 t^2+C_3 t^3 with C_2=(15c^2-3)/2, C_3=(15c-35c^3)/2, and the
#    Gegenbauer ODE (1+2ct+t^2) G' + 3(c+t) G = 0 for G=(1+2ct+t^2)^(-3/2) gives
#    (1+2ct+t^2) R' + 3(c+t) R = t^3 S_G. This pins the Gegenbauer coefficients.
# ---------------------------------------------------------------------------


@theorem
def legendre_coefficients_from_generating_function():
    """P_1=x, P_2=(3x^2-1)/2, P_3=(5x^3-3x)/2. With S=1+xt+P_2 t^2+P_3 t^3:
    (1-2xt+t^2) S^2 = 1 + t^4 Q_L (Q_L explicit), so the first four P_k are exact."""
    p2 = (3 * x**2 - 1) / 2
    p3 = (5 * x**3 - 3 * x) / 2
    s = 1 + x * t + p2 * t**2 + p3 * t**3
    ql = (
        exact("25/4") * t**4 * x**6
        - exact("15/2") * t**4 * x**4
        + exact("9/4") * t**4 * x**2
        - exact("25/2") * t**3 * x**7
        + exact("45/2") * t**3 * x**5
        - exact("23/2") * t**3 * x**3
        + exact("3/2") * t**3 * x
        - exact("35/4") * t**2 * x**6
        + exact("55/4") * t**2 * x**4
        - exact("21/4") * t**2 * x**2
        + exact("1/4") * t**2
        - 7 * t * x**5
        + 10 * t * x**3
        - 3 * t * x
        - exact("35/4") * x**4
        + exact("15/2") * x**2
        - exact("3/4")
    )
    return show((1 - 2 * x * t + t**2) * s**2 - 1 == t**4 * ql)


@theorem
def gegenbauer_ode_pins_C2_C3():
    """G=(1+2ct+t^2)^(-3/2) solves (1+2ct+t^2)G'+3(c+t)G=0. With R=1-3ct+C_2 t^2+C_3 t^3,
    C_2=(15c^2-3)/2, C_3=(15c-35c^3)/2: (1+2ct+t^2) R' + 3(c+t) R = t^3 S_G, S_G explicit.
    Hence R agrees with G through order t^3, so C_2, C_3 are the Gegenbauer coefficients."""
    c2 = (15 * c**2 - 3) / 2
    c3 = (15 * c - 35 * c**3) / 2
    r = 1 - 3 * c * t + c2 * t**2 + c3 * t**3
    rp = -3 * c + 2 * c2 * t + 3 * c3 * t**2
    sg = -exact("15/2") * (21 * c**4 + 14 * c**3 * t - 14 * c**2 - 6 * c * t + 1)
    return show((1 + 2 * c * t + t**2) * rp + 3 * (c + t) * r == t**3 * sg)


# ---------------------------------------------------------------------------
# 2. Derivative norms of F(z)=z/|z|^3 from the Gegenbauer expansion.
#    |z|=rho, |h|=1, z.h=c: |D^2F[h,h]|^2 = 45c^4-18c^2+9 <= 36 (so |D^2F| <= 6/rho^4 on |h|<=1);
#    |D^3F[h,h,h]/6|^2 = C_3^2+2c C_3 C_2+C_2^2 <= 16 (so |D^3F| <= 24/rho^5); |DF| = 2/rho^3.
# ---------------------------------------------------------------------------


@theorem
def second_derivative_norm_identity():
    """36-(45c^4-18c^2+9)=9(1-c^2)(5c^2+3) >= 0 on |c| <= 1, equality iff h || z."""
    with given(c * c <= 1):
        return show(36 - (45 * c**4 - 18 * c**2 + 9) == 9 * (1 - c**2) * (5 * c**2 + 3))


@theorem
def second_derivative_norm_squared_bounded():
    """45c^4-18c^2+9 <= 36 on |c| <= 1."""
    with given(c * c <= 1, c * c >= 0):
        return show(45 * c**4 - 18 * c**2 + 9 <= 36)


@theorem
def third_derivative_norm_identity():
    """16-(C_3^2+2c C_3 C_2+C_2^2) = (5/4)(1-c^2)(35c^4+2c^2+11) >= 0 on |c| <= 1."""
    c2 = (15 * c**2 - 3) / 2
    c3 = (15 * c - 35 * c**3) / 2
    with given(c * c <= 1):
        return show(
            16 - (c3**2 + 2 * c * c3 * c2 + c2**2)
            == exact("5/4") * (1 - c**2) * (35 * c**4 + 2 * c**2 + 11)
        )


@theorem
def third_derivative_norm_squared_bounded():
    """C_3^2+2c C_3 C_2+C_2^2 <= 16 on |c| <= 1, so |D^3F[h,h,h]| <= 24|h|^3/rho^5."""
    c2 = (15 * c**2 - 3) / 2
    c3 = (15 * c - 35 * c**3) / 2
    with given(c * c <= 1, c * c >= 0):
        return show(c3**2 + 2 * c * c3 * c2 + c2**2 <= 16)


@theorem
def first_derivative_norm_is_two():
    """DF=(Id-3 n n^T)/rho^3: singular values 1,1,4 over rho^3, so ||DF|| = 2/rho^3."""
    return show(4 == 2**2) and show(1 <= 4)


# ---------------------------------------------------------------------------
# 3. Taylor with integral remainder on the segment Y+s q. |s|<1, |Y+s q| >= R-r =: Rr.
# ---------------------------------------------------------------------------
#    F(Y+h) = F(Y)+DF(Y)h + int_0^1 (1-t) D^2F(Y+th)[h,h] dt,   (1/2)*6 = 3,
#    F(Y+h) = F(Y)+DF(Y)h + (1/2)D^2F(Y)[h,h] + (1/2)int_0^1 (1-t)^2 D^3F...[h,h,h] dt, 1/6*24 = 4.


@theorem
def taylor_remainder_coefficients():
    """int_0^1 (1-t) dt = 1/2 and int_0^1 (1-t)^2 dt = 1/3, with 6 and 24, give 1/2*6=3 and
    1/6*24=4 for the two remainders."""
    return show(exact("1/2") * 6 == 3) and show(exact("1/6") * 24 == 4)


@theorem
def segment_scales_below_one():
    """|s| <= max(l1,l2) < 1 on the segment, since l1,l2>0 and l1+l2=1."""
    with given(l1 > 0, l2 > 0, l1 + l2 == 1):
        return show(l1 < 1) and show(l2 < 1)


@theorem
def mass_fraction_facts():
    """l1,l2>0, l1+l2=1: l1 l2 <= 1/4, l1^2+l2^2 <= 1, l1^3+l2^3 <= 1,
    l2^2-l1^2 = l2-l1 = delta and |delta| < 1."""
    with given(l1 > 0, l2 > 0, l1 + l2 == 1):
        return (
            show(l1 * l2 <= exact("1/4"))
            and show(l1**2 + l2**2 <= 1)
            and show(l1**3 + l2**3 <= 1)
            and show(l2**2 - l1**2 == l2 - l1)
            and show(l2 - l1 < 1)
            and show(l1 - l2 < 1)
        )


# ---------------------------------------------------------------------------
# 4. Multipole bookkeeping. F(Y+sigma q) = sum_{n>=0} sigma^n Phi_n with Phi_0=N/R^2 and
#    Phi_1=(Id-3NN^T)q/R^3; T=m3[F(Y-l2 q)-F(Y+l1 q)]=m3 sum_{n>=1}[(-l2)^n-l1^n] Phi_n.
#    n=1: (-l2)^1-l1^1 = -(l1+l2) = -1, so the leading term is -m3 Phi_1 = m3(3NN^T-I)q/R^3 = T0.
#    n=2: l2^2-l1^2 = delta, and Phi_2 = (1/2) D^2F(Y)[q,q], so the octupole is
#    (m3 delta/2)D^2F(Y)[q,q].
# ---------------------------------------------------------------------------


@theorem
def multipole_leading_term_is_T0():
    """(-l2)^1 - l1^1 = -(l1+l2) = -1, so the n=1 term is -m3 Phi_1 = m3(3NN^T-I)q/R^3 = T0,
    with Phi_1 = (Id-3NN^T)q/R^3 = -DF(Y)q."""
    with given(l1 + l2 == 1):
        return show(-l2 - l1 == -1)


@theorem
def multipole_octupole_coefficient():
    """(-l2)^2 - l1^2 = l2^2-l1^2 = delta = l2-l1 (the asymmetry factor of the octupole)."""
    with given(l1 + l2 == 1):
        return show(l2**2 - l1**2 == l2 - l1)


# ---------------------------------------------------------------------------
# 5. Tidal force, potential and outer-remainder bounds, general masses.
#    |T| <= 2 m3 r/Rr^3, |T-T0| <= 3 m3 r^2/Rr^4,
#    |T-T0-(m3 delta/2)D^2F(Y)[q,q]| <= 4 m3 (l1^3+l2^3) r^3/Rr^5,
#    |U| <= 3 m_tot l1 l2 r^2/Rr^4 <= (3/4) m_tot r^2/Rr^4, |Psi*| <= m3 r^2/Rr^3,
#    |grad_Y Psi*| <= 3 m3 r^2/Rr^4. With r <= 2 a_hi: factors <= 4 m3 a_hi and 12 m3 a_hi^2.
# ---------------------------------------------------------------------------


@theorem
def tidal_constants_general_masses():
    """r <= 2 a_hi gives 2 m3 r <= 4 m3 a_hi and 3 m3 r^2 <= 12 m3 a_hi^2; l1^2+l2^2 <= 1,
    l1^3+l2^3 <= 1; l1 l2 <= 1/4."""
    m3 = unknown("m3", above=0)
    r = unknown("r", above=0)
    a_hi = unknown("a_hi", above=0)
    with given(l1 > 0, l2 > 0, l1 + l2 == 1, r <= 2 * a_hi, a_hi > 0):
        return (
            show(2 * m3 * r <= 4 * m3 * a_hi)
            and show(3 * m3 * r**2 <= 12 * m3 * a_hi**2)
            and show(l1**2 + l2**2 <= 1)
            and show(l1**3 + l2**3 <= 1)
            and show(l1 * l2 <= exact("1/4"))
        )


@theorem
def outer_remainder_constant():
    """|U| <= 3 m_tot l1 l2 r^2/Rr^4 <= (3/4) m_tot r^2/Rr^4."""
    m_tot = unknown("m_tot", above=0)
    r = unknown("r", above=0)
    with given(l1 > 0, l2 > 0, l1 + l2 == 1):
        return show(3 * m_tot * l1 * l2 * r**2 <= exact("3/4") * m_tot * r**2)


@theorem
def potential_bounds_constants():
    """|Psi*| <= (C1/2) r^2/Rr^3 = m3 r^2/Rr^3 and |grad_Y Psi*| <= (3/2) C1 r^2/Rr^4
    = 3 m3 r^2/Rr^4: the continue constants are 1/2*2=1 and 3/2*2=3."""
    return show(exact("1/2") * 2 == 1) and show(exact("3/2") * 2 == 3)


@theorem
def tidal_constants_theta_half():
    """At theta=1/2: 1/(1-theta)^k = 2^k, giving C1=16 m3, C2=48 m3, C2oct=128 m3,
    C3=12 m_tot, C4=8 m3, C5=48 m3."""
    th = exact("1/2")
    return (
        2 / (1 - th) ** 3 == 16
        and 3 / (1 - th) ** 4 == 48
        and 4 / (1 - th) ** 5 == 128
        and exact("3/4") / (1 - th) ** 4 == 12
        and 1 / (1 - th) ** 3 == 8
        and 3 / (1 - th) ** 4 == 48
    )


@theorem
def note_87_force_constants_recovered():
    """Normalised (m_tot=1, m3=mu<=1, r<=4, Rr >= (9/10)R): |T| <= 8(10/9)^3/R^3 <= 12/R^3,
    |T-T0| <= 48(10/9)^4/R^4 <= 300/R^4, |U| <= 12(10/9)^4/R^4 <= 60/R^4, |Psi*| <= 16(10/9)^3/R^3,
    |grad_Y Psi*| <= 48(10/9)^4/R^4 <= 300/R^4."""
    return (
        show(2 * 1 * 4 * (exact("10/9")) ** 3 <= 12)
        and show(3 * 1 * 1 * 16 * (exact("10/9")) ** 4 <= 300)
        and show(exact("3/4") * 1 * 16 * (exact("10/9")) ** 4 <= 60)
        and show(1 * 16 * (exact("10/9")) ** 3 <= 32)
        and show(3 * 16 * (exact("10/9")) ** 4 <= 300)
    )


# ---------------------------------------------------------------------------
# 6. Kinematic bounds. s=q x u, s'=q x T, |s'| <= r|T|. h=Y x V, h'=Y x U, |h'| <= R|U|.
#    b=u x s/M - q/r: the Kepler part cancels, b'=(T x s + u x (q x T))/M, |b'| <= |T|(|s|+r|u|)/M.
#    eps=|u|^2/2 - M/r, eps'=u.T. Lambda = 1-|h|^2/R - R^2 N.U, |Lambda-1| <= H^2/R + R^2|U|.
# ---------------------------------------------------------------------------


@theorem
def spin_rate_from_force():
    """|s'| = |q x T| <= r|T| <= 2 m3 r^2/Rr^3; with Rr >= (9/10)R this is
    <= 2(10/9)^3 m3 r^2/R^3."""
    m3 = unknown("m3", above=0)
    r = unknown("r", above=0)
    R = unknown("R", above=0)
    Rr = unknown("Rr", above=0)
    with given(Rr >= exact("9/10") * R, R > 0):
        return show(r * (2 * m3 * r / Rr**3) <= 2 * (exact("10/9")) ** 3 * m3 * r**2 / R**3)


@theorem
def angular_momentum_rate_from_force():
    """|h'| = |Y x U| <= R|U| <= (3/4) m_tot r^2 R/Rr^4; with Rr >= (9/10)R this is
    <= (3/2) m_tot r^2/R^3."""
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
def eccentricity_vector_rate_bound():
    """b=u x s/M - q/r has the Kepler part exactly cancelled, so b'=(T x s+u x (q x T))/M and
    |b'| <= |T|(|s|+r|u|)/M. With |s|<=r|u| and r|u| <= sqrt(M a): |b'| <= 2 sqrt(M a) r|T|/M."""
    T = unknown("T", above=0)
    s = unknown("s", above=0)
    u = unknown("u", above=0)
    r = unknown("r", above=0)
    M = unknown("M", above=0)
    with given(s <= r * u, M > 0, r >= 0, u >= 0):
        return show(T * (s + r * u) / M <= T * 2 * r * u / M)


@theorem
def perpendicular_speed_has_no_eccentricity():
    """u^2 = M(2/r - 1/a) gives r^2 u^2 = M(2r - r^2/a) <= M a for 0 < r <= 2a, since
    M a - M(2r - r^2/a) = M(a-r)^2/a >= 0. So r|u| <= sqrt(M a) for every eccentricity."""
    a = unknown("a", above=0)
    r = unknown("r", above=0)
    M = unknown("M", above=0)
    u2 = unknown("u2", above=0)
    with given(M > 0, r <= 2 * a, r >= 0, r**2 * u2 == M * (2 * r - r**2 / a)):
        return show(r**2 * u2 <= M * a) and show(
            M * a - (M * 2 * r - M * r**2 / a) == M * (a - r) ** 2 / a
        )


@theorem
def energy_rate_from_force():
    """eps=|u|^2/2-M/r, eps'=u.T (the Kepler part cancels), so |eps'| <= |u||T|; with
    r|u| <= sqrt(M a) and |T| <= 2 m3 r/Rr^3 this is <= 2 m3 sqrt(M a)/Rr^3."""
    m3 = unknown("m3", above=0)
    Rr = unknown("Rr", above=0)
    u = unknown("u", above=0)
    r = unknown("r", above=0)
    with given(r > 0, Rr > 0):
        return show(u * (2 * m3 * r / Rr**3) == 2 * m3 * r * u / Rr**3) and show(
            (u / r) * (2 * m3 * r / Rr**3) == 2 * m3 * u / Rr**3
        )


@theorem
def lambda_identity_and_bound():
    """R''=-Lambda/R^2 with Lambda=1-|h|^2/R-R^2 N.U. |h|<=H, |U|<=(3/4)m_tot r^2/Rr^4,
    Rr>=R/2 (R>=4 a_hi), r<=2 a_hi: R^2|U| <= 48 m_tot a_hi^2/R^2, so
    |Lambda-1| <= H^2/R + 48 m_tot a_hi^2/R^2 <= H^2/S + 48 m_tot a_hi^2/S^2."""
    m_tot = unknown("m_tot", above=0)
    r = unknown("r", above=0)
    R = unknown("R", above=0)
    Rr = unknown("Rr", above=0)
    a_hi = unknown("a_hi", above=0)
    H = unknown("H", above=0)
    h2 = unknown("h2", above=0)
    S = unknown("S", above=0)
    with given(
        R >= S,
        Rr >= R / 2,
        r <= 2 * a_hi,
        h2 <= H**2,
        R > 0,
    ):
        # R^2 (3/4) m_tot r^2/Rr^4 <= R^2 (3/4) m_tot (2 a_hi)^2 / (R/2)^4 = 48 m_tot a_hi^2/R^2
        return show(
            R**2 * (exact("3/4") * m_tot * r**2 / Rr**4) <= 48 * m_tot * a_hi**2 / R**2,
            using=[r <= 2 * a_hi, Rr >= R / 2, R > 0],
        ) and show(
            h2 / R + 48 * m_tot * a_hi**2 / R**2 <= H**2 / S + 48 * m_tot * a_hi**2 / S**2,
            using=[h2 <= H**2, R >= S],
        )


# ---------------------------------------------------------------------------
# 7. The eccentric-anomaly moments and the mean tensor Mbar.
#    q(E)=a(cosE-e)i + a sqrt(1-e^2) sinE j, r=a(1-e cosE), weight (1-e cosE)/(2 pi).
#    <cos^2 E> = <sin^2 E> = 1/2, <cos E> = -e/2, <sin E> = <cos E sin E> = 0.
#    Then <q_x^2> = a^2(1/2+2e^2), <q_y^2> = a^2(1-e^2)/2, <q_x q_y> = 0,
#    and Mbar=(a^2/2)[(1-e^2)P+5 b b^T], P=Id - s s^T/|s|^2.
# ---------------------------------------------------------------------------


@theorem
def mean_tensor_diagonal_identity():
    """(a^2/2)[(1-e^2)+5 e^2] = a^2(1/2+2e^2) on the periapse axis and (a^2/2)(1-e^2) on the
    transverse axis, so Mbar = (a^2/2)[(1-e^2)P+5 b b^T] = a^2 diag(1/2+2e^2, (1-e^2)/2, 0)."""
    e = unknown("e", above=0)
    return show(exact("1/2") * ((1 - e**2) + 5 * e**2) == exact("1/2") + 2 * e**2) and show(
        exact("1/2") * (1 - e**2) == (1 - e**2) / 2
    )


@theorem
def mean_tensor_trace_identity():
    """tr Mbar = a^2(1/2+2e^2) + a^2(1-e^2)/2 = a^2(1+3e^2/2) = <r^2>, and the largest eigenvalue
    (a^2/2)(1+4e^2) <= (5/2)a^2 for e <= 1."""
    e = unknown("e", above=0)
    with given(e >= 0, e <= 1):
        return show((exact("1/2") + 2 * e**2) + (1 - e**2) / 2 == 1 + exact("3/2") * e**2) and show(
            (1 + 4 * e**2) / 2 <= exact("5/2")
        )


@theorem
def mean_tensor_is_smooth_at_zero_eccentricity():
    """At e=0 the axes i=b/e are undefined, but b is smooth and Mbar = (a^2/2)[P+5 b b^T]
    is a polynomial in b; at e=0 it is (a^2/2)P, no division by e anywhere."""
    return show(exact("1/2") * ((1 - 0) + 5 * 0**2) == exact("1/2"))


# ---------------------------------------------------------------------------
# 8. The Kepler primitive W1. On the unforced orbit, with D = r sqrt(a/M) d/dt,
#    DX=Z, DZ=-X, Dh=g, Dg=-h, h X+g Z=c, DM=0, DP=(1-h)(qq-Mbar). Then
#    W1 = a^{3/2} P/sqrt(M) satisfies W1' = qq - Mbar. The projected scalar identity is checked
#    by `change`; the coefficient sum 1/2+2+4+1+5/3 = 55/6 < 10 gives |W1| <= 10 a^{7/2}/sqrt(M).
# ---------------------------------------------------------------------------


_X, _Y, _h, _g = (unknown(name) for name in ("_X", "_Y", "_h", "_g"))
_rates = [(_X, _Y), (_Y, -_X), (_h, _g), (_g, -_h)]
_cc = _X * _h + _Y * _g
_MM = (_X**2 + _Y**2) / 2 + 2 * _cc**2
_PP = (
    -_X * _Y / 2
    + 2 * _cc * _Y
    + (_cc**2 - _MM) * _g
    - _cc * (_X * _g + _Y * _h) / 2
    + (_g * _X**2 + 2 * _h * _X * _Y + 2 * _g * _Y**2) / 3
)


@theorem
def projected_eccentricity_is_constant():
    """c = Xh+Yg is constant under X'=Y, Y'=-X, h'=g, g'=-h (the Kepler rotating frame)."""
    return change(_cc, _rates) == 0


@theorem
def projected_mean_is_constant():
    """Mbar = (X^2+Y^2)/2 + 2c^2 is constant under the same rates (DM = 0)."""
    return change(_MM, _rates) == 0


@theorem
def projected_primitive_identity():
    """P differentiates to (1-h)((X-c)^2 - Mbar); the matrix identity DP=(1-h)(qq-Mbar) is its
    contraction with every fixed direction, so W1 = a^{3/2}P/sqrt(M) has W1' = qq-Mbar."""
    return change(_PP, _rates) == (1 - _h) * ((_X - _cc) ** 2 - _MM)


@theorem
def primitive_coefficient_bound():
    """The sum of absolute coefficient bounds of P is 1/2+2+4+1+5/3 = 55/6 < 10, so |P| <= 10 a^2
    and |W1| = a^{3/2}|P|/sqrt(M) <= 10 a^{7/2}/sqrt(M)."""
    return show(exact("1/2") + 2 + 4 + 1 + exact("5/3") <= 10)


@theorem
def mean_primitive_perturbation_constants():
    """Under the tide (|T| <= 5 mu r/R^3, r <= 2a, r|u| <= sqrt(M a)): |X'_p|,|c'_p| <= 12a delta,
    |Z'_p| <= 6a delta, so |M'| <= (12+6+48) a^2 delta = 66 a^2 delta <= 72 a^2 delta, and
    |W1'-(qq-Mbar)| <= (36+6)*10 a^{7/2} delta/sqrt(M) = 420 a^{7/2} delta/sqrt(M)."""
    return show(12 + 6 + 48 == 66) and show(66 <= 72) and show((36 + 6) * 10 == 420)


@theorem
def tidal_delta_scales_with_a():
    """delta = 5 mu a^{3/2}/(sqrt(M) R^3) from |T| <= 2 mu r/Rr^3 with Rr >= 3R/4: the factor is
    at most 2/(3/4)^3 = 128/27 < 5, so |T| <= 5 mu r/R^3."""
    return show(2 / (exact("3/4")) ** 3 <= 5)


# ---------------------------------------------------------------------------
# 9. The constants 26, 270, 10^5, 3.3 as monotone functions of H and of R_a = a_hi/a_lo.
#    H enters through rho = max(1,(H+1)/5); the ratio enters through r <= 2 a_hi and a <= a_hi.
# ---------------------------------------------------------------------------


rho = unknown("rho", above=0)
H = unknown("H", above=0)
y = unknown("y", above=0)
s0 = unknown("s0", above=0)


@theorem
def lambda_height_constant_26():
    """rho >= (H+1)/5 gives H^2+1 <= 26 rho^2: the note-87 constant 26 is the value at rho=1
    and is nondecreasing in H."""
    with given(rho >= (H + 1) / 5, H >= 0, rho >= 0):
        return show(26 * rho**2 >= H**2 + 1)


@theorem
def energy_constant_270_general_h():
    """|eps-eps0| <= 64 y^6 + 300(2/3 y^6 + H y^6 I2) with I2 <= 3.3 y is <= (264 + 990 H y) y^6,
    which is <= 270 y^6 once 990 H y <= 6. Nondecreasing in H."""
    I2 = unknown("I2", above=0)
    with given(
        exact("33/10") * y >= I2,
        H * y <= exact("1/165"),
        y > 0,
        example=[y == exact("1e-7"), H == 1, exact("1e-8") == I2],
    ):
        return show(64 * y**6 + 300 * (exact("2/3") * y**6 + H * y**6 * I2) <= 270 * y**6)


@theorem
def rho_y_small_implies_H_y_small():
    """rho y <= 10^-6 with rho >= (H+1)/5 gives H y <= 5 rho y <= 5*10^-6 <= 1/165, so the
    270 constant holds whenever the threshold S >= 10^12 rho^2 holds."""
    with given(
        rho * y <= exact("1e-6"),
        rho >= (H + 1) / 5,
        H >= 0,
        y > 0,
        example=[rho == 1, y == exact("1e-7"), H == 1],
    ):
        return show(H * y <= exact("1/165"))


@theorem
def clock_constant_33_general_h():
    """dt/R^2 = dw/Lambda and |Lambda-1| <= 26 rho^2 y^2 give I2 (1-26 rho^2 y^2) <= W <= (3/2) y,
    so I2 <= (3/2) y / (1-26 rho^2 y^2) <= 3.3 y. The constant 3.3 is H-free given rho y <= 1e-6."""
    W = unknown("W", above=0)
    I2 = unknown("I2", above=0)
    with given(
        I2 * (1 - 26 * rho**2 * y**2) <= W,
        exact("3/2") * y >= W,
        rho * y <= exact("1e-6"),
        example=[y == exact("1e-7"), rho == 1, exact("1e-8") == I2, exact("1e-7") == W],
    ):
        return show(
            exact("33/10") * y >= I2, using=[I2 * (1 - 26 * rho**2 * y**2) >= I2 * exact("99/100")]
        )


@theorem
def h3_constant_monotone_in_a_and_H():
    """The H3 (note 87 s.3/s.4) constant replaces 10^5 by |s0| 7921 + 25091 y <= 7950 for
    |s0| <= 1, y <= 10^-6. Its general-H dependence enters only through the |h| I2 term and its
    general-a dependence through |W1| <= 10 a^{7/2}/sqrt(M) and |M| <= 3 a^2 (monotone in a_hi)."""
    with given(s0 >= 0, s0 <= 1, y <= exact("1e-6"), y > 0):
        return show(
            s0 * 7921 * y**5 + 25091 * y**6 <= 7950 * y**5, using=[25091 * y**6 <= 29 * y**5]
        )


@theorem
def ratio_condition_keeps_note87_constants():
    """a_hi/a_lo <= 4 is the note-87 box ratio (a in [1/2,2]). In normalised units a_lo = 1,
    a_hi = R_a <= 4, so r <= 2 a_hi <= 8 and the force factors 4 m3 a_hi <= 16 m3,
    12 m3 a_hi^2 <= 192 m3; within the note-87 constants 12, 300 (times the (10/9)^k slack)."""
    R_a = unknown("R_a", above=0)
    m3 = unknown("m3", above=0)
    with given(R_a <= 4, R_a >= 1, m3 > 0):
        return show(4 * m3 * R_a <= 16 * m3) and show(12 * m3 * R_a**2 <= 192 * m3)


@theorem
def primitive_height_constant_monotone():
    """|W1| <= 10 a^{7/2}/sqrt(M) is nondecreasing in a_hi. Squared at the normalised box
    (a_hi=2, M >= 1/4): |W1|^2 <= 100 a^7/M <= 100*2^7*4 = 51200 <= 227^2, so |W1| <= 227."""
    return show(100 * 2**7 * 4 <= 227**2)


# ---------------------------------------------------------------------------
# 10. Second pass: the scalar-to-matrix step, and the origin of the 270 constant.
#     The program checks the projected (1-D) primitive identity of section 8. The matrix
#     identity DP = (1-h)(qq^T - Mbar) follows because every product in P is the SYMMETRIC
#     product (A B^T + B A^T)/2, whose contraction with a fixed direction e is the product of
#     the projections: e.((A B^T+B A^T)/2).e = (A.e)(B.e). So the projected identity is the
#     contraction of the matrix identity with e, for every e; both sides are symmetric, and a
#     symmetric form that vanishes for every e is the zero matrix. The products MUST be read
#     this way: with the plain outer product A B^T the matrix identity is false (checked
#     numerically in the leaf), while with the symmetric product it holds. The energy constant
#     270 is smaller than note-87's 7300 because int |V| dt/R^4 is an exact total variation.
# ---------------------------------------------------------------------------


@theorem
def projected_symmetric_product():
    """For any vectors a, b and fixed direction e: e.((a b^T + b a^T)/2).e = (a.e)(b.e).
    Checked componentwise, so the projected primitive identity of section 8 is exactly the
    contraction of the symmetric matrix primitive P with e."""
    a, b, e = [_ax, _ay, _az], [_bx, _by, _bz], [_ex, _ey, _ez]
    lhs = sum(
        e[i] * exact("1/2") * (a[i] * b[j] + b[i] * a[j]) * e[j] for i in range(3) for j in range(3)
    )
    rhs = sum(a[i] * e[i] for i in range(3)) * sum(b[i] * e[i] for i in range(3))
    return show(lhs == rhs)


@theorem
def outer_energy_drift_total_variation():
    """int |V| dt/R^4 = total variation of (1/3) R^-3 along the leg, so on a return it is at
    most 2/3 S^-3 (two passes, 2*(1/3)*(1/S^3)); this replaces note-87's crude 24 S^-3 and
    lowers the outer energy constant from 64+300*24=7264 to 64+300*(2/3)=264, plus the
    H-term 990 H y <= 6, i.e. 270 (section 9)."""
    return show(2 * exact("1/3") == exact("2/3")) and show(64 + 300 * exact("2/3") <= 270)


# ---------------------------------------------------------------------------
# 11. Second pass: the calculus (differentiation) of F is machine-checked. The derivative
#     formulas DF(z)[h] = h/rho^3 - 3 z (z.h)/rho^5 and
#     D2F(z)[h,h] = -6(z.h)h/rho^5 - 3 z |h|^2/rho^5 + 15(z.h)^2 z/rho^7
#     are verified by `change` along z'=h, with rho = sqrt(z.z) chaining through its square.
#     This takes differentiation out of the join list. What stays analytic is only Taylor's
#     theorem with integral remainder (from the derivative bounds to the remainder bounds).
# ---------------------------------------------------------------------------

_z1, _z2, _z3 = (unknown(name) for name in ("z1", "z2", "z3"))
_h1, _h2, _h3 = (unknown(name) for name in ("h1", "h2", "h3"))
_ztz = _z1**2 + _z2**2 + _z3**2
_rho = sqrt(_ztz)
_zh = _z1 * _h1 + _z2 * _h2 + _z3 * _h3
_hh = _h1**2 + _h2**2 + _h3**2
_flow = [(_z1, _h1), (_z2, _h2), (_z3, _h3)]


@theorem
def first_derivative_formula_of_F():
    """DF(z)[h] = h/rho^3 - 3 z (z.h)/rho^5 for F(z)=z/rho^3, rho=|z| (component 1),
    checked by `change` along z'=h."""
    with given(_ztz > 0):
        return show(change(_z1 / _rho**3, _flow) == _h1 / _rho**3 - 3 * _z1 * _zh / _rho**5)


@theorem
def first_derivative_formula_of_F_third_component():
    with given(_ztz > 0):
        return show(change(_z3 / _rho**3, _flow) == _h3 / _rho**3 - 3 * _z3 * _zh / _rho**5)


@theorem
def second_derivative_formula_of_F():
    """D2F(z)[h,h] = -6(z.h)h/rho^5 - 3 z |h|^2/rho^5 + 15(z.h)^2 z/rho^7 (component 1),
    by a second `change` of DF(z)[h] along z'=h with h fixed."""
    with given(_ztz > 0):
        g1 = _h1 / _rho**3 - 3 * _z1 * _zh / _rho**5
        rhs = -6 * _zh * _h1 / _rho**5 - 3 * _z1 * _hh / _rho**5 + 15 * _zh**2 * _z1 / _rho**7
        return show(change(g1, _flow) == rhs)


@theorem
def second_derivative_formula_of_F_third_component():
    with given(_ztz > 0):
        g3 = _h3 / _rho**3 - 3 * _z3 * _zh / _rho**5
        rhs = -6 * _zh * _h3 / _rho**5 - 3 * _z3 * _hh / _rho**5 + 15 * _zh**2 * _z3 / _rho**7
        return show(change(g3, _flow) == rhs)


@main
def show_it():
    print("scalar algebra of b4-s1-excursions-b4-drift-force-mean-recompute checked")
