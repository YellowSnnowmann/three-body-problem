"""Leaf b4-s1-excursions-repair-true-arc-and-tail: the scalar steps of the true-arc
clock and the final-leg tail, for S1 of LEAF_B.md. Repair of node S1's residuals
s1-excursions-r7 (true-arc perturbation), r9 (final-leg TAIL) and r19 (hyperbolic /
zero-energy arcs).

Only the scalar algebra is checked here. The analysis is in the .md and stands as
the read-only joins there:
  J0 the radial identity R'' = |h|^2/R^3 - mt/R^2 + N.G, the spin identity
     h' = Y x G, and the polar clock theta' = |h|/R^2 (differentiations of Y = R N);
  J1 the swept angle: on one excursion or one final leg, Theta = int dtheta <= 2 pi;
  J2 the ODE extension facts;
  J3 the cited tidal bounds |G| <= C3 r^2/R^4 and |F| <= C1 r/R^3;
  J4 the Kepler element identities and their rates eps' = u.F, s' = q x F, etc.;
  J5 the limit: the tail of the convergent integral int R^-3 dt tends to 0.
The program has NO `sorry`, and it also checks the arithmetic of J1 (2 pi < 7),
so J1 is left with only its geometric content (Theta <= 2 pi).

Every inequality is written without a division where a denominator could vanish:
a bound X <= c/S is written X*S <= c, and S^(-3/2) is written y^3 with y = S^(-1/2).

Joins made by reading (no program checks them): see the .md header. Sources, all read:
s1-tidal-force-and-potential-bounds-general, r2-g1-drift-hyperbolic-and-no-return,
s1-averaging-remainder-many-revolutions, s1-escape-and-return-endpoint-hypotheses,
b4-s1-excursions-true-outer-clock, b4-s1-excursions-b4-drift-true-arc-and-tail,
b4-s1-excursions-final-tail-p-interface, r2-g1-drift-h-and-outer-bound-uniform,
m1o-reentry-same-pair-gap-floor, r1-parabolic-asymptotics. No paper. No float.
No numerical claim.
"""

from chemlean import *

# ---- 1. The arithmetic of J1 (the swept angle), checked rather than read ------------


@theorem
def two_pi_below_seven():
    """The number fact behind J1: 2*pi < 7 (pi < 3.5). With the geometric fact
    Theta <= 2*pi this gives Theta <= 7, so only the geometry stays a join."""
    return 2 * pi < 7


@theorem
def two_pi_below_44_over_7():
    """2*pi < 44/7, the rational form used to chain the swept angle to 7."""
    return 2 * pi < 44 / 7


@theorem
def swept_angle_rational_chain():
    """The transitivity step, on the rational surrogate: 44/7 < 7, so Theta <= 44/7
    gives Theta <= 7. (The join supplies Theta <= 2*pi <= 44/7.)"""
    Th = unknown("Th", above=0)
    with given(Th <= 44 / 7, example=[Th == 1]):
        return show(Th <= 7)


# ---- 2. Case A: the sign of R'', the reduced-energy remainder, the clock drop --------


@theorem
def lambda_floor_case_A():
    """Lambda = 1 - |h|^2/(mt R) - (R^2/mt)(N.G). With |h|^2/(mt R) <= 1/4 and
    R^2 |N.G|/mt <= C_U/(mt S^2) <= 1/4, Lambda >= 1/2, so R'' = -Lambda mt/R^2 < 0."""
    A = unknown("A", above=0)  # |h|^2/(mt R)
    B = unknown("B", above=0)  # R^2 (N.G)/mt
    Lam = unknown("Lam")
    with given(
        A <= 1 / 4,
        B <= 1 / 4,
        Lam == 1 - A - B,
        example=[A == 1 / 8, B == 1 / 8, Lam == 3 / 4],
    ):
        return show(Lam >= 1 / 2)


@theorem
def case_A_h_squared():
    """With L^2 = mt S, |h0| <= L/4 and drift D <= L/4 give |h| <= h0 + D <= L/2,
    so |h|^2 <= mt S/4."""
    h0 = unknown("h0", above=0)
    D = unknown("D", above=0)
    h = unknown("h", above=0)
    L = unknown("L", above=0)
    mt = unknown("mt", above=0)
    S = unknown("S", above=0)
    with given(
        4 * h0 <= L,
        4 * D <= L,
        mt * S == L * L,
        h == h0 + D,
        example=[h0 == 1, D == 1, h == 2, L == 4, mt == 1, S == 16],
    ):
        a = show(2 * h <= L)
        return a and show(4 * h * h <= mt * S)


@theorem
def case_A_eps_Phi():
    """The reduced-energy remainder epsPhi = mt/(2S) + (2/3) C_U/S^3 satisfies
    epsPhi <= mt/S, because (2/3) C_U/S^3 <= mt/(2S) once 4 C_U <= 3 mt S^2.
    (This keeps the positive term; the honest case-A constant is 4 mt, not 3 mt.)"""
    mt = unknown("mt", above=0)
    S = unknown("S", above=0)
    CU = unknown("CU", above=0)
    eps = unknown("eps", above=0)
    with given(
        3 * mt * S**2 >= 4 * CU,
        eps == mt / (2 * S) + 2 / 3 * CU / S**3,
        example=[mt == 1, S == 1, CU == 3 / 4, eps == 1],
    ):
        a = show(mt / (2 * S) >= 2 / 3 * CU / S**3)
        return a and show(eps <= mt / S)


@theorem
def case_A_v0_square():
    """v0^2/2 <= mt/S + epsPhi and epsPhi <= mt/S give v0^2 S <= 4 mt. The same line at
    the return gives v_r^2 S <= 4 mt."""
    v02 = unknown("v02", above=0)
    mt = unknown("mt", above=0)
    S = unknown("S", above=0)
    eps = unknown("eps", above=0)
    with given(
        v02 <= 2 * mt / S + 2 * eps,
        eps <= mt / S,
        example=[v02 == 4, mt == 1, S == 1, eps == 1],
    ):
        return show(v02 * S <= 4 * mt)


@theorem
def case_A_clock_drop():
    """I_2 = int dt/R^2 = int (-dv)/(Lambda mt), Lambda >= 1/2, so I_2 mt <= 2 (v0 - v_end)
    = 2 W with W the total speed drop."""
    I2 = unknown("I2", above=0)
    W = unknown("W", above=0)
    mt = unknown("mt", above=0)
    with given(
        I2 * 1 / 2 * mt <= W,
        example=[I2 == 1, W == 2, mt == 2],
    ):
        return show(I2 * mt <= 2 * W)


@theorem
def case_A_W_square():
    """v0^2 S <= 4 mt and v_r^2 S <= 4 mt give W = v0 + v_r with W^2 <= 2(v0^2 + v_r^2)
    <= 16 mt/S, i.e. W^2 S <= 16 mt."""
    v0 = unknown("v0", above=0)
    vr = unknown("vr", above=0)
    W = unknown("W", above=0)
    mt = unknown("mt", above=0)
    S = unknown("S", above=0)
    with given(
        v0**2 * S <= 4 * mt,
        vr**2 * S <= 4 * mt,
        v0 + vr == W,
        example=[v0 == 1, vr == 1, W == 2, mt == 1, S == 1],
    ):
        a = show(2 * (v0**2 + vr**2) >= W**2)
        return a and show(16 * mt >= W**2 * S)


@theorem
def case_A_I2_square():
    """I_2 mt <= 2 W and W^2 S <= 16 mt give I_2^2 mt S <= 4 * 16 = 64."""
    I2 = unknown("I2", above=0)
    W = unknown("W", above=0)
    mt = unknown("mt", above=0)
    S = unknown("S", above=0)
    with given(
        I2 * mt <= 2 * W,
        16 * mt >= W**2 * S,
        example=[I2 == 1, W == 1, mt == 1, S == 1],
    ):
        return show(I2**2 * mt * S <= 64)


@theorem
def case_A_escape_drop():
    """Small-h escape: v0^2 - v_inf^2 <= 2 epsPhi + 2 mt/S <= 4 mt/S and v0 >= v_inf >= 0
    give v0 - v_inf <= 2 sqrt(mt/S), i.e. (v0 - v_inf)^2 S <= 4 mt; with I_2 mt <=
    2(v0 - v_inf) this gives I_2^2 mt S <= 4 * 4 = 16."""
    v0 = unknown("v0", above=0)
    vinf = unknown("vinf", above=0)
    mt = unknown("mt", above=0)
    S = unknown("S", above=0)
    eps = unknown("eps", above=0)
    I2 = unknown("I2", above=0)
    with given(
        v0 >= vinf,
        vinf >= 0,
        v0**2 - vinf**2 <= 2 * eps + 2 * mt / S,
        eps <= mt / S,
        I2 * mt <= 2 * (v0 - vinf),
        example=[v0 == 2, vinf == 1, mt == 1, S == 1, eps == 1, I2 == 1],
    ):
        a = show(v0**2 - vinf**2 <= 4 * mt / S)
        b = show((v0 - vinf) ** 2 <= v0**2 - vinf**2)
        c = show((v0 - vinf) ** 2 * S <= 4 * mt)
        return a and b and c and show(I2**2 * mt * S <= 16)


# ---- 3. Case B: the post-drift spin floor and the angular clock ----------------------


@theorem
def case_B_h_floor():
    """With L^2 = mt S, 4 h0 >= L (h0^2 >= mt S/16) and drift D <= L/8 give
    h >= h0 - D >= L/8, so 64 h^2 >= mt S (h_lo = sqrt(mt S)/8)."""
    h0 = unknown("h0", above=0)
    D = unknown("D", above=0)
    h = unknown("h", above=0)
    L = unknown("L", above=0)
    mt = unknown("mt", above=0)
    S = unknown("S", above=0)
    with given(
        4 * h0 >= L,
        8 * D <= L,
        mt * S == L * L,
        h >= h0 - D,
        example=[h0 == 2, D == 1, h == 3, L == 8, mt == 1, S == 64],
    ):
        a = show(8 * h >= L)
        return a and show(64 * h * h >= mt * S)


@theorem
def case_B_I2_square():
    """I_2 = int dtheta/|h| <= Theta/h_lo with Theta <= 7 and h_lo^2 >= mt S/64 give
    I_2^2 mt S <= 49 * 64 = 3136 = 56^2. (The floor is the post-drift h_lo =
    sqrt(mt S)/8, one power of two below the launch floor.)"""
    Th = unknown("Th", above=0)
    hlo = unknown("hlo", above=0)
    I2 = unknown("I2", above=0)
    mt = unknown("mt", above=0)
    S = unknown("S", above=0)
    with given(
        Th <= 7,
        64 * hlo**2 >= mt * S,
        I2 * hlo <= Th,
        example=[Th == 7, hlo == 1, I2 == 7, mt == 1, S == 64],
    ):
        return show(I2**2 * mt * S <= 3136)


@theorem
def case_B_I2_square_sharper():
    """With the sharper swept angle Theta <= 2 pi < 44/7 the same step gives
    I_2^2 mt S <= (44/7)^2 * 64 = 2528.6... < 3136, i.e. 49 I_2^2 mt S <= 64 * 44^2.
    (Kept only to record that 56 is not tight; the theorem uses 56, the safe rational.)"""
    Th = unknown("Th", above=0)
    hlo = unknown("hlo", above=0)
    I2 = unknown("I2", above=0)
    mt = unknown("mt", above=0)
    S = unknown("S", above=0)
    with given(
        Th <= 44 / 7,
        64 * hlo**2 >= mt * S,
        I2 * hlo <= Th,
        example=[Th == 44 / 7, hlo == 1, I2 == 44 / 7, mt == 1, S == 64],
    ):
        a = show(I2 * hlo <= 44 / 7)
        b = show(hlo * hlo >= mt * S / 64)
        c = show(I2 * I2 * hlo * hlo <= 1936 / 49)
        return a and b and c and show(49 * I2**2 * mt * S <= 64 * 44**2)


# ---- 4. From I_2 to I_3, I_4, and the common constant -------------------------------


@theorem
def powers_from_I2():
    """R >= S gives I_3 S <= I_2 and I_4 S^2 <= I_2; with I_2^2 mt S <= K2 this gives
    I_3^2 mt S^3 <= K2 and I_4^2 mt S^5 <= K2, the S^(-3/2) and S^(-5/2) forms."""
    I2 = unknown("I2", above=0)
    I3 = unknown("I3", above=0)
    I4 = unknown("I4", above=0)
    mt = unknown("mt", above=0)
    S = unknown("S", above=0)
    K2 = unknown("K2", above=0)
    with given(
        I3 * S <= I2,
        I4 * S**2 <= I2,
        I2**2 * mt * S <= K2,
        example=[I2 == 1, I3 == 1, I4 == 1, mt == 1, S == 1, K2 == 1],
    ):
        a = show(I3**2 * mt * S**3 <= K2)
        b = show(I4**2 * mt * S**5 <= K2)
        return a and b


@theorem
def two_case_constants():
    """Case A gives I_2^2 mt S <= 64; case B gives <= 3136 = 56^2. So K = 56/sqrt(mt)
    covers both, and the cases overlap at |h(t0)|^2 = mt S/16, covering every launch."""
    a = show(64 <= 3136)
    b = show(3136 == 56**2)
    return a and b


@theorem
def exact_kepler_specialization():
    """With G = 0 (so C3 = 0, C_U = 0) the estimates are unchanged: Lambda >= 1 - 1/4 = 3/4
    >= 1/2, and case B does not involve C3. The exact-Kepler arcs are the case C3 = 0."""
    return show(1 - 1 / 4 >= 1 / 2)


# ---- 5. The element-derivative rates and the tail constants --------------------------


@theorem
def element_rate_constants():
    """C_a = kappa u_max C1 r_max/(2 eps_min^2) with eps_min = kappa/(2 a_hi) equals
    2 u_max C1 r_max a_hi^2/kappa, a finite function of the admission set (K); C_s = C1 r_max^2.
    So |a'|, |d|s|/dt| <= C R^-3."""
    kappa = unknown("kappa", above=0)
    umax = unknown("umax", above=0)
    C1 = unknown("C1", above=0)
    rmax = unknown("rmax", above=0)
    ahi = unknown("ahi", above=0)
    with given(example=[kappa == 1, umax == 1, C1 == 1, rmax == 1, ahi == 1]):
        epsmin = kappa / (2 * ahi)
        Ca = kappa * umax * C1 * rmax / (2 * epsmin**2)
        return show(Ca == 2 * umax * C1 * rmax * ahi**2 / kappa)


@theorem
def tail_constant():
    """T_tail(t0) <= C_T I_3 <= C_T K y^3, so the tail is bounded at the launch."""
    T = unknown("T", above=0)
    CT = unknown("CT", above=0)
    I3 = unknown("I3", above=0)
    K = unknown("K", above=0)
    y = unknown("y", above=0)
    with given(
        T <= CT * I3,
        K * y**3 >= I3,
        example=[T == 1, CT == 1, I3 == 1, K == 1, y == 1],
    ):
        return show(CT * K * y**3 >= T)


@theorem
def loss_constant():
    """Loss = 2 s_max T_s + kappa d^2 T_a/a_lo^2 with T_a, T_s <= C_T I_3 and I_3 <= K y^3
    give Loss <= C_L y^3, C_L = (2 s_max + kappa d^2/a_lo^2) C_T K."""
    Loss = unknown("Loss", above=0)
    smax = unknown("smax", above=0)
    kappa = unknown("kappa", above=0)
    d = unknown("d", above=0)
    alo = unknown("alo", above=0)
    CT = unknown("CT", above=0)
    I3 = unknown("I3", above=0)
    K = unknown("K", above=0)
    y = unknown("y", above=0)
    Ta = unknown("Ta", above=0)
    Ts = unknown("Ts", above=0)
    with given(
        Loss == 2 * smax * Ts + kappa * d**2 * Ta / alo**2,
        Ts <= CT * I3,
        Ta <= CT * I3,
        K * y**3 >= I3,
        I3 >= 0,
        CT >= 0,
        y >= 0,
        smax >= 0,
        example=[
            Loss == 3,
            smax == 1,
            kappa == 1,
            d == 1,
            alo == 1,
            CT == 1,
            I3 == 1,
            K == 1,
            y == 1,
            Ta == 1,
            Ts == 1,
        ],
    ):
        step = show(Ts <= CT * K * y**3) and show(Ta <= CT * K * y**3)
        return step and show(Loss <= (2 * smax + kappa * d**2 / alo**2) * CT * K * y**3)


@theorem
def keep_in_K_room():
    """|a(t) - a(t0)| <= C_a I_3 <= C_a K y^3 and C_a K y^3 <= delta/2 keep a inside the
    shrunk interval for all t >= t0. The same for e = |b| with C_b."""
    da = unknown("da", above=0)
    Ca = unknown("Ca", above=0)
    I3 = unknown("I3", above=0)
    K = unknown("K", above=0)
    y = unknown("y", above=0)
    delta = unknown("delta", above=0)
    with given(
        K * y**3 >= I3,
        da <= Ca * I3,
        Ca * K * y**3 <= delta / 2,
        example=[da == 1, Ca == 1, I3 == 1, K == 1, y == 1, delta == 4],
    ):
        return show(da <= delta / 2)


# ---- 6. The hand-over margin and the small-surplus case ------------------------------


@theorem
def margin_from_strict_surplus():
    """j_l > Loss(t0) and kappa > 0 give (j_l - Loss(t0))/(2 kappa) > 0, so the floor
    clearance r - d >= (j_l - Loss(t0))/(2 kappa) is strictly positive."""
    kappa = unknown("kappa", above=0)
    jl = unknown("jl")
    loss = unknown("loss")
    with given(jl > loss):
        return show((jl - loss) / (2 * kappa) > 0)


@theorem
def no_margin_when_surplus_nonpositive():
    """j_l <= Loss(t0) and kappa > 0 give (j_l - Loss(t0))/(2 kappa) <= 0: no strictly
    positive margin. This is the J_infinity = 0 corner, which S1 does not claim."""
    kappa = unknown("kappa", above=0)
    jl = unknown("jl")
    loss = unknown("loss")
    with given(jl <= loss):
        return show((jl - loss) / (2 * kappa) <= 0)


# ---- 7. The corrected "no return" and the outer-energy hypothesis --------------------


@theorem
def near_circular_excluded():
    """If R = S on [t0, t1] then I_3 = (t1 - t0) S^-3 = T y^6, and the clock bound
    I_3 <= K y^3 forces T y^3 <= K, i.e. T <= K S^(3/2): the R = S no-return leg has a
    finite clock, so an infinite R = S leg (h^2 ~ mt S) violates the bound. A final leg
    must have R -> infinity."""
    T = unknown("T", above=0)
    I3 = unknown("I3", above=0)
    K = unknown("K", above=0)
    y = unknown("y", above=0)
    with given(
        T * y**6 == I3,
        K * y**3 >= I3,
        example=[T == 1, I3 == 1, K == 1, y == 1],
    ):
        return show(T * y**3 <= K)


@theorem
def energy_escape():
    """E >= c S^(-2) with c > 0 gives E >= 0, so a case (B) arc is a genuine escape
    (R -> infinity). The clock bounds do not use this sign."""
    E = unknown("E")
    c = unknown("c", above=0)
    S = unknown("S", above=0)
    with given(c <= E * S**2, example=[E == 1, c == 1, S == 1]):
        return show(E >= 0)


@main
def summary():
    print("repair true arc + tail: J1's arithmetic 2*pi<7 is CHECKED; Lambda >= 1/2")
    print("(case A); I2^2 mt S <= 64 (case A) or 3136 (case B): K = 56/sqrt(mt),")
    print("with I3, I4 by R >= S. Tail: T_tail <= C_T K y^3, Loss <= C_L y^3; (K)")
    print("persists; the R = S no-return leg excluded; E >= c S^-2 -> E >= 0.")
