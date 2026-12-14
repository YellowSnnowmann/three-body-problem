"""Leaf b4-f-foundations-allpart-fails-at-central-configs (node F3).

See the .md of the same name.  Residual IDs f-foundations-r20 and f-foundations-r21.

What is checked here, by `uv run chemlean`:

  Part 0.  Geometry, mechanized: the planar triangle inequality for two and three vectors,
           Cauchy-Schwarz (its engine), and the norm of a pull vector.  These replace the
           "read" join J3 (the vector pull bound) by theorems, and give the engine of J5a.
  Part 1.  The Lagrange homothetic E = 0 orbit: for every mass ratio the whole `all_part`
           test ratio is M/(2(M+m_max)) <= 3/8, and every single pair ratio is < 1/2.
  Part 2.  The virial identity sum_i m_i x_i . a_i = -G sum_{i<j} m_i m_j / r_ij, and its
           consequence at a central configuration L0 I = U0 (I = sum m_i |x_i - c|^2).  This
           replaces the "read" join J2 (Euler's homogeneous-function identity) by a polynomial
           identity.  Then rho'^2 rho = 2 L0, the relation w_k^2 r_k = (1/2) r_k^2 |a_i - a_j|,
           and the factor-two failure of the pair test.  Sharpness: the collinear (Euler) outer
           pair has the pull bound as an equality, so w^2 r = G A / 2 exactly.
  Part 3.  Near a central configuration the failure persists: the four exact rational steps of
           the pair-data box, and the arithmetic of the state-radius reduction to it.

Joins and the obstruction (see the .md for the full account):

  J1.  Homothetic motion: a central configuration with radial velocity keeps its shape, and the
       size rho obeys rho'' = -L0/rho^2.  This is a differentiation (ODE) step.  It is the one
       irreducible analytic join; it is stated and used, not mechanized.
  J3'. The concrete instance of the pull bound: substituting the three pull vectors (rational
       functions of coordinates with square-root denominators) into the mechanized triangle
       inequality.  chemlean proves the triangle inequality abstractly (Part 0) and each norm
       identity, but does not close the concrete instance in reasonable time; the instance is
       written out by hand in the .md.  A sample instance is checked at the end.
  J5a. The two Lipschitz bounds (D1), (D2).  Their engine is Cauchy-Schwarz (Part 0); the
       concrete instance has the same obstruction as J3'.
  J5b. Continuity of the state-to-pair-data map x |-> (r_k, s_k) on the open set of positive
       distances.  Standard; it follows from J5a's Lipschitz bounds and adds no separate gap.

Sources: `three_bodies/for_ever_parting.chem.py` (`all_part`, read); `f3-lagrange-test-gap.md`
and `f3-allpart-fails-at-any-central-config.md` (read; this leaf supersedes their status
headers).  No external paper is read: the Lagrange inertia identity, the virial identity and
the triangle inequality are all proved here.
"""

from chemlean import *

# ================= Part 0: geometry mechanized =================
p1 = unknown("p1")
p2 = unknown("p2")
q1 = unknown("q1")
q2 = unknown("q2")


@theorem
def triangle_inequality_two_vectors():
    """|u| + |v| >= |u + v| in the plane."""
    return show(sqrt(p1**2 + p2**2) + sqrt(q1**2 + q2**2) >= sqrt((p1 + q1) ** 2 + (p2 + q2) ** 2))


u1 = unknown("u1")
u2 = unknown("u2")
v1 = unknown("v1")
v2 = unknown("v2")
w1 = unknown("w1")
w2 = unknown("w2")


@theorem
def triangle_inequality_three_vectors():
    """|u| + |v| + |w| >= |u + v + w| in the plane, from the two-vector case twice."""
    return show(
        sqrt(u1**2 + u2**2) + sqrt(v1**2 + v2**2) + sqrt(w1**2 + w2**2)
        >= sqrt((u1 + v1 + w1) ** 2 + (u2 + v2 + w2) ** 2),
        using=[
            triangle_inequality_two_vectors.where([(p1, u1), (p2, u2), (q1, v1), (q2, v2)]),
            triangle_inequality_two_vectors.where(
                [(p1, u1 + v1), (p2, u2 + v2), (q1, w1), (q2, w2)]
            ),
        ],
    )


c1 = unknown("c1")
c2 = unknown("c2")
d1 = unknown("d1")
d2 = unknown("d2")


@theorem
def cauchy_schwarz_squared():
    """(c . d)^2 <= |c|^2 |d|^2, the engine behind the two-vector triangle inequality."""
    return show((c1 * d1 + c2 * d2) ** 2 <= (c1**2 + c2**2) * (d1**2 + d2**2))


GG = unknown("GG", above=0)
mm = unknown("mm", above=0)
sx = unknown("sx")
sy = unknown("sy")
tx = unknown("tx")
ty = unknown("ty")
rr = sqrt((sx - tx) ** 2 + (sy - ty) ** 2)


@theorem
def pull_vector_norm():
    """The pull vector G m (t - s)/r^3 has norm G m / r^2, r = |t - s|."""
    with given(rr > 0):
        ux = GG * mm * (tx - sx) / rr**3
        uy = GG * mm * (ty - sy) / rr**3
        return show(sqrt(ux**2 + uy**2) == GG * mm / rr**2)


@theorem
def pull_bound_abstract():
    """Three vectors of norms nu, nv, nw: |u+v+w| <= nu+nv+nw.  The pull bound is this with
    the three pull vectors in place of u, v, w."""
    nu = unknown("nu", above=0)
    nv = unknown("nv", above=0)
    nw = unknown("nw", above=0)
    with given(
        sqrt(u1**2 + u2**2) == nu,
        sqrt(v1**2 + v2**2) == nv,
        sqrt(w1**2 + w2**2) == nw,
        example=[u1 == 3, u2 == 0, nu == 3, v1 == 0, v2 == 4, nv == 4, w1 == 3, w2 == 4, nw == 5],
    ):
        return show(
            sqrt((u1 + v1 + w1) ** 2 + (u2 + v2 + w2) ** 2) <= nu + nv + nw,
            using=[
                triangle_inequality_three_vectors.where(
                    [(u1, u1), (u2, u2), (v1, v1), (v2, v2), (w1, w1), (w2, w2)]
                )
            ],
        )


# ================= Part 2: virial identity and the CP relation =================
G = unknown("G", above=0)
m1 = unknown("m1", above=0)
m2 = unknown("m2", above=0)
m3 = unknown("m3", above=0)
x1 = unknown("x1")
y1 = unknown("y1")
x2 = unknown("x2")
y2 = unknown("y2")
x3 = unknown("x3")
y3 = unknown("y3")
R12 = unknown("R12", above=0)
R13 = unknown("R13", above=0)
R23 = unknown("R23", above=0)


@theorem
def virial_identity():
    """sum_i m_i x_i . a_i = -G sum_{i<j} m_i m_j / r_ij, a_i the Newton pull on body i.
    A polynomial identity: no calculus."""
    with given(
        (x1 - x2) ** 2 + (y1 - y2) ** 2 == R12**2,
        (x1 - x3) ** 2 + (y1 - y3) ** 2 == R13**2,
        (x2 - x3) ** 2 + (y2 - y3) ** 2 == R23**2,
        example=[
            x1 == 0,
            y1 == 0,
            x2 == 3,
            y2 == 0,
            x3 == 0,
            y3 == 4,
            R12 == 3,
            R13 == 4,
            R23 == 5,
            G == 1,
            m1 == 1,
            m2 == 1,
            m3 == 1,
        ],
    ):
        A1x = G * m2 * (x2 - x1) / R12**3 + G * m3 * (x3 - x1) / R13**3
        A1y = G * m2 * (y2 - y1) / R12**3 + G * m3 * (y3 - y1) / R13**3
        A2x = G * m1 * (x1 - x2) / R12**3 + G * m3 * (x3 - x2) / R23**3
        A2y = G * m1 * (y1 - y2) / R12**3 + G * m3 * (y3 - y2) / R23**3
        A3x = G * m1 * (x1 - x3) / R13**3 + G * m2 * (x2 - x3) / R23**3
        A3y = G * m1 * (y1 - y3) / R13**3 + G * m2 * (y2 - y3) / R23**3
        lhs = m1 * (x1 * A1x + y1 * A1y) + m2 * (x2 * A2x + y2 * A2y) + m3 * (x3 * A3x + y3 * A3y)
        return show(lhs == -G * (m1 * m2 / R12 + m1 * m3 / R13 + m2 * m3 / R23))


L0 = unknown("L0", above=0)
cx = unknown("cx")
cy = unknown("cy")


@theorem
def cp_virial_gives_L0_I():
    """At a CP, a_i = -L0 (x_i - c).  With sum_i m_i (x_i - c) = 0, the virial sum
    sum_i m_i x_i . a_i is -L0 I, I = sum_i m_i |x_i - c|^2.  So -L0 I = -U0, i.e. L0 I = U0."""
    with given(
        m1 * (x1 - cx) + m2 * (x2 - cx) + m3 * (x3 - cx) == 0,
        m1 * (y1 - cy) + m2 * (y2 - cy) + m3 * (y3 - cy) == 0,
        example=[
            x1 == 1,
            y1 == 0,
            x2 == -1,
            y2 == 0,
            x3 == 0,
            y3 == 0,
            cx == 0,
            cy == 0,
            m1 == 1,
            m2 == 1,
            m3 == 1,
            L0 == 1,
        ],
    ):
        A1x = -L0 * (x1 - cx)
        A1y = -L0 * (y1 - cy)
        A2x = -L0 * (x2 - cx)
        A2y = -L0 * (y2 - cy)
        A3x = -L0 * (x3 - cx)
        A3y = -L0 * (y3 - cy)
        lhs = m1 * (x1 * A1x + y1 * A1y) + m2 * (x2 * A2x + y2 * A2y) + m3 * (x3 * A3x + y3 * A3y)
        inertia = (
            m1 * ((x1 - cx) ** 2 + (y1 - cy) ** 2)
            + m2 * ((x2 - cx) ** 2 + (y2 - cy) ** 2)
            + m3 * ((x3 - cx) ** 2 + (y3 - cy) ** 2)
        )
        return show(lhs == -L0 * inertia)


# ================= Part 2 continued: homothetic energy and the factor two =================
inertia0 = unknown("I comma the CP inertia", above=0)
RHO = unknown("rho comma the CP scale", above=0)
RP = unknown("rho' comma the homothetic speed", above=0)


@theorem
def homothetic_energy_zero():
    """E = I rho'^2/2 - L0 I/rho = 0 gives rho'^2 rho = 2 L0, using U0 = L0 I."""
    with given(inertia0 * RP**2 / 2 - L0 * inertia0 / RHO == 0):
        return show(RP**2 * RHO == 2 * L0)


@theorem
def w2r_equals_half_L0_a_cubed():
    """rho'^2 rho = 2 L0 and r_k = rho a_k: (rho' a_k/2)^2 (rho a_k) = L0 a_k^3 / 2."""
    a = unknown("a_k comma the pair distance on the shape", above=0)
    with given(RP**2 * RHO == 2 * L0):
        return show((RP * a / 2) ** 2 * (RHO * a) == L0 * a**3 / 2)


S = unknown("S equals |a_i minus a_j|", above=0)
RK = unknown("r_k", above=0)
AK = unknown("A_k", above=0)


@theorem
def pull_bound_gives_the_factor_two():
    """w_k^2 r_k = (1/2) r_k^2 |a_i - a_j| and |a_i - a_j| <= G A_k / r_k^2 give
    w_k^2 r_k <= G A_k / 2 < G A_k.  This is the factor-two failure of the pair test (T)."""
    W2R = unknown("w_k^2 r_k")
    with given(W2R == RK**2 * S / 2, S <= G * AK / RK**2, RK > 0, G > 0, AK > 0):
        return show(W2R <= G * AK / 2) and show(W2R < G * AK)


@theorem
def euler_collinear_outer_pair_is_exactly_one_half():
    """Collinear bodies at x1 < x2 < x3.  The pull bound on the outer pair |a_1 - a_3| is an
    equality: |a_1 - a_3| = G A / (x3-x1)^2, so w^2 r = G A/2 exactly."""
    with given(x2 - x1 > 0, x3 - x2 > 0):
        a1 = G * m2 / (x2 - x1) ** 2 + G * m3 / (x3 - x1) ** 2
        a3 = -G * m1 / (x3 - x1) ** 2 - G * m2 / (x3 - x2) ** 2
        AKc = (
            (m1 + m3) + m2 * (x3 - x1) ** 2 / (x3 - x2) ** 2 + m2 * (x3 - x1) ** 2 / (x2 - x1) ** 2
        )
        return show(abs(a1 - a3) == G * AKc / (x3 - x1) ** 2)


@theorem
def concrete_pull_bound_sample():
    """At the 3-4-5 triangle (masses 1,1,1, G=1) the pull bound holds with room.  A sample,
    not a proof: the general instance is the obstruction documented in the .md."""
    A1x = exact("1/9")
    A1y = exact("1/16")
    A2x = -exact("1/9") - exact("3/125")
    A2y = exact("4/125")
    AKc = 2 + exact("9/16") + exact("9/25")
    return show(sqrt((A1x - A2x) ** 2 + (A1y - A2y) ** 2) <= AKc / 9)


# ================= Part 1: the Lagrange homothetic orbit, every mass ratio =================
rside = unknown("r comma the common side", above=0)
spd = unknown("s equals r' comma the common speed", above=0)
mk = unknown("m_k comma the third body of a pair", above=0)
MT = m1 + m2 + m3
SIGMA = m1 * m2 + m1 * m3 + m2 * m3


@theorem
def lagrange_inertia_identity():
    """M sum m_i |x_i - c|^2 = sum_{i<j} m_i m_j |x_i - x_j|^2, in the frame with centre 0."""
    a1 = unknown("a1")
    a2 = unknown("a2")
    b1 = unknown("b1")
    b2 = unknown("b2")
    cc1 = unknown("cc1")
    cc2 = unknown("cc2")
    lhs = (
        MT * (m1 * (a1**2 + a2**2) + m2 * (b1**2 + b2**2) + m3 * (cc1**2 + cc2**2))
        - (m1 * a1 + m2 * b1 + m3 * cc1) ** 2
        - (m1 * a2 + m2 * b2 + m3 * cc2) ** 2
    )
    rhs = (
        m1 * m2 * ((a1 - b1) ** 2 + (a2 - b2) ** 2)
        + m1 * m3 * ((a1 - cc1) ** 2 + (a2 - cc2) ** 2)
        + m2 * m3 * ((b1 - cc1) ** 2 + (b2 - cc2) ** 2)
    )
    return show(lhs == rhs)


@theorem
def lagrange_zero_energy_gives_s_squared_r_equals_2GM():
    """Kinetic = (sigma/2M) s^2, potential = -G sigma/r, E = 0: s^2 r = 2 G M."""
    with given((SIGMA / (2 * MT)) * spd**2 - G * SIGMA / rside == 0):
        return show(spd**2 * rside == 2 * G * MT)


@theorem
def lagrange_w2r_is_GM_over_2():
    """s^2 r = 2 G M, w = s/2: w^2 r = G M / 2."""
    with given(spd**2 * rside == 2 * G * MT):
        return show((spd / 2) ** 2 * rside == G * MT / 2)


@theorem
def every_pair_ratio_is_below_one_half():
    """ratio_k = (G M/2)/(G (M + m_k)) = M/(2(M+m_k)) < 1/2, since m_k > 0."""
    with given(mk > 0):
        return show(MT + mk > MT) and show(MT / (2 * (MT + mk)) < 1 / 2)


@theorem
def whole_test_ratio_is_at_most_three_eighths():
    """The whole test needs all pairs; the binding has m_k >= M/3, so the ratio is <= 3/8."""
    with given(3 * mk >= MT):
        return show(6 * (MT + mk) >= 8 * MT) and show(exact("3/8") >= MT / (2 * (MT + mk)))


@theorem
def equal_masses_attain_three_eighths():
    """Equal masses m: ratio = 3m/(2*4m) = 3/8, so the bound 3/8 is sharp."""
    m = unknown("m", above=0)
    M = 3 * m
    return show(M / (2 * (M + m)) == exact("3/8"))


# ================= Part 3: near a CP the failure persists (rational core) =================
D_K = unknown("a equals r_k at the CP", above=0)
D_A = unknown("b equals r_a at the CP", above=0)
D_B = unknown("c equals r_b at the CP", above=0)
MI = unknown("m_i", above=0)
MJ = unknown("m_j", above=0)
ML = unknown("m_l", above=0)
A0 = (MI + MJ) + ML * D_K**2 / D_A**2 + ML * D_K**2 / D_B**2
T0 = L0 * D_K**3 / 2
R0 = G * A0
SPD = unknown("s equals r_k'", above=0)
PRD = unknown("P equals s r_k", above=0)
QRD = unknown("Q equals s_a r_a", above=0)
RRD = unknown("Re equals s_b r_b", above=0)
H = exact("4913/4096")
GGr = exact("225/289")
LO = exact("225/256")
HI = exact("289/256")


@theorem
def the_cp_margin_is_half_the_loss():
    """Pull bound at the CP: L0 a^3 <= G A0, so T0 = L0 a^3/2 <= R0/2."""
    with given(L0 * D_K**3 <= R0):
        return show(T0 <= R0 / 2)


@theorem
def the_relative_constants_leave_room():
    """(17/16)^3 / 2 < (15/16)^2/(17/16)^2: 4913/8192 < 225/289."""
    return show(GGr > H / 2)


@theorem
def perturbed_left_is_at_most_T0_times_H():
    """s <= rho' a (17/16) and P <= rho rho' a^2 (17/16)^2 give (1/4) s P <= T0 (17/16)^3."""
    with given(
        RP**2 * RHO == 2 * L0,
        RP * D_K * exact("17/16") >= SPD,
        PRD <= RP * RHO * D_K**2 * HI,
    ):
        return show(SPD * PRD / 4 <= T0 * H)


@theorem
def each_ratio_is_at_least_its_cp_value_times_GG():
    """P/Q >= (a^2/b^2) g and P/Re >= (a^2/c^2) g, g = (15/16)^2/(17/16)^2."""
    with given(
        PRD >= RP * RHO * D_K**2 * LO,
        QRD <= RP * RHO * D_A**2 * HI,
        RRD <= RP * RHO * D_B**2 * HI,
        QRD > 0,
        RRD > 0,
    ):
        return show((D_K**2 / D_A**2) * GGr <= PRD / QRD) and show(
            (D_K**2 / D_B**2) * GGr <= PRD / RRD
        )


@theorem
def perturbed_right_is_at_least_R0_times_GG():
    """With P/Q >= (a^2/b^2) g and P/Re >= (a^2/c^2) g, and g < 1, the right is at least R0 g."""
    with given(
        GGr < 1,
        (D_K**2 / D_A**2) * GGr <= PRD / QRD,
        (D_K**2 / D_B**2) * GGr <= PRD / RRD,
        A0 > 0,
    ):
        return show(R0 * GGr <= G * ((MI + MJ) + ML * PRD / QRD + ML * PRD / RRD))


@theorem
def near_cp_pair_data_fails_the_test():
    """The four exact steps: left <= T0 H, right >= R0 g, T0 <= R0/2, H/2 < g, so left < right."""
    with given(
        L0 * D_K**3 <= R0,
        RP**2 * RHO == 2 * L0,
        RP * D_K * exact("17/16") >= SPD,
        PRD <= RP * RHO * D_K**2 * HI,
        PRD >= RP * RHO * D_K**2 * LO,
        QRD <= RP * RHO * D_A**2 * HI,
        RRD <= RP * RHO * D_B**2 * HI,
        QRD > 0,
        RRD > 0,
        example=[
            D_K == 1,
            D_A == 1,
            D_B == 1,
            RHO == 2,
            RP == 1,
            L0 == 1,
            G == 1,
            MI == 1,
            MJ == 1,
            ML == 1,
            SPD == 1,
            PRD == 2,
            QRD == 2,
            RRD == 2,
        ],
    ):
        return (
            show(SPD * PRD / 4 <= T0 * H)
            and show(T0 <= R0 / 2)
            and show(SPD * PRD / 4 <= R0 * H / 2)
            and show(R0 * GGr > R0 * H / 2)
            and show(R0 * GGr <= G * ((MI + MJ) + ML * PRD / QRD + ML * PRD / RRD))
            and show(
                SPD * PRD / 4 < G * ((MI + MJ) + ML * PRD / QRD + ML * PRD / RRD),
                using=[
                    SPD * PRD / 4 <= R0 * H / 2,
                    R0 * GGr > R0 * H / 2,
                    R0 * GGr <= G * ((MI + MJ) + ML * PRD / QRD + ML * PRD / RRD),
                ],
            )
        )


# ================= Part 3 continued: from a state neighbourhood to the pair-data box =============
EPSD = unknown("eps comma the state perturbation radius", above=0)
DMIN = unknown("d_min equals min a comma b comma c", above=0)


@theorem
def state_radius_gives_the_relative_distance_bound():
    """eps <= d_min rho/128 and d_min <= a: 2 eps <= rho a/16 (relative distance below 1/16)."""
    with given(EPSD <= DMIN * RHO / 128, DMIN <= D_K):
        return show(2 * EPSD <= RHO * D_K / 16)


@theorem
def state_radius_gives_the_relative_speed_bound_when_rho_is_the_smaller():
    """Case rho <= rho'.  With eps <= d_min rho/128 the Lipschitz bound is <= rho' a/16."""
    LIP = unknown("the Lipschitz bound D2", above=0)
    with given(
        LIP * (RHO * D_K - 2 * EPSD) == 2 * D_K * EPSD * (RHO + 2 * RP) + 4 * EPSD**2,
        EPSD <= DMIN * RHO / 128,
        RHO <= RP,
        DMIN <= D_K,
        RHO * D_K - 2 * EPSD > 0,
        example=[
            D_K == 1,
            RHO == 1,
            RP == 1,
            DMIN == 1,
            exact("1/128") == EPSD,
            exact("193/4032") == LIP,
        ],
    ):
        return show(LIP <= RP * D_K / 16)


@theorem
def state_radius_gives_the_relative_speed_bound_when_rhop_is_the_smaller():
    """Case rho' <= rho.  Same with eps <= d_min rho'/128."""
    LIP = unknown("the Lipschitz bound D2", above=0)
    with given(
        LIP * (RHO * D_K - 2 * EPSD) == 2 * D_K * EPSD * (RHO + 2 * RP) + 4 * EPSD**2,
        EPSD <= DMIN * RP / 128,
        RP <= RHO,
        DMIN <= D_K,
        RHO * D_K - 2 * EPSD > 0,
        example=[
            D_K == 1,
            RHO == 1,
            RP == 1,
            DMIN == 1,
            exact("1/128") == EPSD,
            exact("193/4032") == LIP,
        ],
    ):
        return show(LIP <= RP * D_K / 16)


@main
def report():
    print("Part 0: planar triangle inequality (2 and 3 vectors), Cauchy-Schwarz, pull-vector norm.")
    print("Part 1: Lagrange homothetic E=0: pair ratio < 1/2, whole-test ratio <= 3/8 (sharp).")
    print("Part 2: virial identity, L0 I = U0, rho'^2 rho = 2 L0, factor-two failure;")
    print("        Euler collinear outer pair attains 1/2 exactly.")
    print("Part 3: near a CP the failure persists: rational core plus the state-radius reduction.")
