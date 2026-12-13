"""Leaf b4-s1-excursions-b4-drift-true-arc-and-tail: the true-arc drift clock and the
final-leg tail, for S1 of LEAF_B.md.

New in this revision: the vector identities (the old join J0) and the Kepler-element
algebra and rates (the old join J4) are now **checked by program**, not left to reading.
Sections 1 and 5 prove, with `change` over the rates of the true equations of motion:

  * the radial identity  R'' = |h|^2/R^3 - mt/R^2 + N.U,
  * the spin identity    (Y x Y')' = Y x U,
  * the polar-clock split |h|^2 = R^2 (|Y'|^2 - (R')^2),
  * the reduced energy   Phi' = v (|h|^2/R^3 + N.U),
  * the inner element rates  eps' = u.F,  (q x u)' = q x F,
    b' = (F x s + u x (q x F))/kappa,  a' = kappa eps'/(2 eps^2),
  * the conic algebra |b|^2 = 1 + 2 eps |s|^2/kappa^2 and |s|^2 = kappa a (1 - e^2),
  * the conic radius bound r <= a(1+e) (the old join J3), from |q x u|^2 <= |q|^2 |u|^2.

The remaining read-only joins are named J1, J2, J5 in the .md and are the precise
obstruction to a program-level strict closure (section 6 of the .md): the swept-angle
bound needs the polar angle of a conic arc, which the language has no rule for. There is
NO `sorry` in this program; `--sorries` is empty.

Sources, all named and marked in the .md: s1-tidal-force-and-potential-bounds-general
(read; supplies the *hypotheses* C3, C1, taken here as given constants),
r2-g1-drift-hyperbolic-and-no-return (read), b4-s1-excursions-true-outer-clock (read;
the two arithmetic slips it carries are corrected here), s1-escape (read),
b4-s1-excursions-final-tail-p-interface (read). No paper read. No float. No numerical
claim that is not exact rational arithmetic.
"""

from chemlean import *

# The two body-force hypotheses of the lemma, as named constants (given, not proved):
#   |G| <= C3 r^2/R^4  and  |F| <= C1 r/R^3.
# s1-tidal-force-and-potential-bounds-general (read) derives C3 = 3 mt l1 l2/s^4 <= 12 mt
# and C1 = 16 m3 at theta = 1/2; the clock and tail only need that they are finite.

# ==============================================================================
# 1. The vector identities of the true outer arc (old join J0, now checked)
# ==============================================================================


@theorem
def radial_identity():
    """With Y = (x,y,z), Y' = (vx,vy,vz), Y'' = -mt Y/R^3 + U, R = |Y|, h = Y x Y',
    h^2 = |h|^2, one has R'' = h^2/R^3 - mt/R^2 + (Y.U)/R = h^2/R^3 - mt/R^2 + N.U.

    This is the identity the whole clock rests on. It is a one-line differentiation of
    Y = R N; the program now checks it, so it is no longer a join made by reading."""
    x, y, z = unknown("x"), unknown("y"), unknown("z")
    vx, vy, vz = unknown("vx"), unknown("vy"), unknown("vz")
    mt = unknown("mt", above=0)
    Ux, Uy, Uz = unknown("Ux"), unknown("Uy"), unknown("Uz")
    with given(x**2 + y**2 + z**2 > 0):
        R2 = x**2 + y**2 + z**2
        R = sqrt(R2)
        Rspeed = x * vx + y * vy + z * vz
        h2 = R2 * (vx**2 + vy**2 + vz**2) - Rspeed**2
        ax = -mt * x / R**3 + Ux
        ay = -mt * y / R**3 + Uy
        az = -mt * z / R**3 + Uz
        Rddot = change(Rspeed / R, [(x, vx), (y, vy), (z, vz), (vx, ax), (vy, ay), (vz, az)])
        return show(Rddot == h2 / R**3 - mt / R**2 + (x * Ux + y * Uy + z * Uz) / R)


@theorem
def angular_momentum_rate():
    """(Y x Y')' = Y x U, componentwise, under Y'' = -mt Y/R^3 + U. The first component
    is checked; the other two are the same by symmetry. This gives |h'| <= R |U|."""
    x, y, z = unknown("x"), unknown("y"), unknown("z")
    vx, vy, vz = unknown("vx"), unknown("vy"), unknown("vz")
    mt = unknown("mt", above=0)
    Ux, Uy, Uz = unknown("Ux"), unknown("Uy"), unknown("Uz")
    with given(x**2 + y**2 + z**2 > 0):
        R = sqrt(x**2 + y**2 + z**2)
        ax = -mt * x / R**3 + Ux
        ay = -mt * y / R**3 + Uy
        az = -mt * z / R**3 + Uz
        hx_rate = change(y * vz - z * vy, [(x, vx), (y, vy), (z, vz), (vx, ax), (vy, ay), (vz, az)])
        return show(hx_rate == y * Uz - z * Uy)


@theorem
def polar_clock_split():
    """|h|^2 = R^2 (|Y'|^2 - (R')^2). Since the transverse speed is |h|/R, this is the
    polar clock theta' = |h|/R^2 written algebraically; it is what makes dt = R^2 dtheta/|h|."""
    x, y, z = unknown("x"), unknown("y"), unknown("z")
    vx, vy, vz = unknown("vx"), unknown("vy"), unknown("vz")
    with given(x**2 + y**2 + z**2 > 0):
        R2 = x**2 + y**2 + z**2
        R = sqrt(R2)
        Rspeed = x * vx + y * vy + z * vz
        h2 = R2 * (vx**2 + vy**2 + vz**2) - Rspeed**2
        return show(h2 == R2 * ((vx**2 + vy**2 + vz**2) - (Rspeed / R) ** 2))


@theorem
def reduced_energy_rate():
    """Phi := v^2/2 - mt/R with v = R' has Phi' = v (|h|^2/R^3 + N.U) = v (R'' + mt/R^2).
    This is the exact reduced-energy derivative used in case A."""
    x, y, z = unknown("x"), unknown("y"), unknown("z")
    vx, vy, vz = unknown("vx"), unknown("vy"), unknown("vz")
    mt = unknown("mt", above=0)
    Ux, Uy, Uz = unknown("Ux"), unknown("Uy"), unknown("Uz")
    with given(x**2 + y**2 + z**2 > 0):
        R2 = x**2 + y**2 + z**2
        R = sqrt(R2)
        Rspeed = x * vx + y * vy + z * vz
        h2 = R2 * (vx**2 + vy**2 + vz**2) - Rspeed**2
        ax = -mt * x / R**3 + Ux
        ay = -mt * y / R**3 + Uy
        az = -mt * z / R**3 + Uz
        v = Rspeed / R
        Phi = v**2 / 2 - mt / R
        rate = change(Phi, [(x, vx), (y, vy), (z, vz), (vx, ax), (vy, ay), (vz, az)])
        return show(rate == v * (h2 / R**3 + (x * Ux + y * Uy + z * Uz) / R))


# ==============================================================================
# 2. Case A: Lambda >= 1/2, the reduced-energy remainder, the clock drop
# ==============================================================================


@theorem
def lambda_floor_case_A():
    """Lambda := 1 - |h|^2/(mt R) - (R^2/mt)(N.U). With |h|^2/(mt R) <= 1/4 and
    R^2 |N.U|/mt <= C_U/(mt S^2) <= 1/4, one has Lambda >= 1/2, so
    R'' = -Lambda mt/R^2 <= -mt/(2R^2) < 0: v = R' strictly decreases and turns at most once."""
    A = unknown("A", above=0)  # |h|^2/(mt R)
    B = unknown("B", above=0)  # R^2 (N.U)/mt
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
    """L^2 = mt S. With |h0| <= L/4 (h0^2 <= mt S/16) and drift D <= L/4, |h| <= h0 + D
    <= L/2, so |h|^2 <= mt S/4. (The drift bound is what the bootstrap supplies.)"""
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
        return a and show(4 * h * h <= mt * S) and show(h * h <= mt * S / 4)


@theorem
def case_A_eps_Phi():
    """The reduced-energy remainder eps = mt/(2 S) + (2/3) C_U S^-3 satisfies eps <= mt/S
    once 4 C_U <= 3 mt S^2. This is the corrected exponent: eps is O(S^-1), dominated by
    the angular term |h|^2/R^3 <= mt/(4 R^2), not the O(S^-3) of b4-s1-excursions-true-outer-clock
    section 4.2 (which integrated the wrong weight)."""
    mt = unknown("mt", above=0)
    S = unknown("S", above=0)
    CU = unknown("CU", above=0)
    eps = unknown("eps", above=0)
    with given(
        3 * mt * S**2 >= 4 * CU,
        eps == mt / (2 * S) + 2 / 3 * CU / S**3,
        example=[mt == 1, S == 2, CU == 1, eps == 1 / 3],
    ):
        return show(eps * S <= mt)


@theorem
def case_A_clock_drop():
    """On a monotone leg R'' = -Lambda mt/R^2 gives dv = -Lambda mt dt/R^2, so
    dt/R^2 = -dv/(Lambda mt); with Lambda >= 1/2, I_2 <= 2 W/mt = 2(v0 - v_end)/mt."""
    I2 = unknown("I2", above=0)
    W = unknown("W", above=0)
    mt = unknown("mt", above=0)
    with given(
        I2 * mt / 2 <= W,
        example=[I2 == 1, W == 2, mt == 2],
    ):
        return show(I2 * mt <= 2 * W)


@theorem
def case_A_v0_square():
    """v0^2/2 <= mt/S + eps and eps S <= mt give v0^2 S <= 4 mt; the same at the return
    point for v_r. So the launch and return speeds are at most 2 sqrt(mt/S)."""
    v02 = unknown("v02", above=0)
    mt = unknown("mt", above=0)
    S = unknown("S", above=0)
    eps = unknown("eps", above=0)
    with given(
        v02 <= 2 * mt / S + 2 * eps,
        eps * S <= mt,
        example=[v02 == 1, mt == 1, S == 1, eps == 1],
    ):
        return show(v02 * S <= 4 * mt)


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
    """I_2 mt <= 2 W and W^2 S <= 16 mt give I_2^2 mt S <= 64."""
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


# ==============================================================================
# 3. Case B: the drift floor h_lo = sqrt(mt S)/8, the polar clock
# ==============================================================================


@theorem
def case_B_h_floor():
    """L^2 = mt S. With |h0| >= L/4 (h0^2 >= mt S/16) and drift D <= L/8, |h| >= h0 - D
    >= L/8, so |h|^2 >= mt S/64."""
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
    """I_2 = int dt/R^2 = int dtheta/|h| <= Theta/h_lo. With Theta <= 7 and
    h_lo^2 >= mt S/64, I_2^2 mt S <= 49 * 64 = 3136, i.e. I_2 <= 56/sqrt(mt) S^-1/2."""
    Th = unknown("Th", above=0)
    hlo = unknown("hlo", above=0)
    I2 = unknown("I2", above=0)
    mt = unknown("mt", above=0)
    S = unknown("S", above=0)
    with given(
        Th <= 7,
        64 * hlo**2 >= mt * S,
        I2 * hlo <= Th,
        example=[Th == 1, hlo == 1, I2 == 1, mt == 1, S == 1],
    ):
        return show(I2**2 * mt * S <= 3136)


# ==============================================================================
# 4. From I_2 to I_3, I_4, and the two case constants
# ==============================================================================


@theorem
def powers_from_I2():
    """R >= S gives I_3 S <= I_2 and I_4 S^2 <= I_2; with I_2^2 mt S <= K2 this gives
    I_3^2 mt S^3 <= K2 and I_4^2 mt S^5 <= K2."""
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
    covers both, and the two cases overlap at |h(t0)|^2 = mt S/16, covering every launch."""
    a = show(64 <= 3136)
    b = show(3136 == 56**2)
    return a and b


@theorem
def exact_kepler_specialization():
    """With U = 0 (so C3 = 0, C_U = 0) the estimates are unchanged: Lambda >= 1 - 1/4
    = 3/4 >= 1/2, and case B does not involve C3. The exact-Kepler arcs of
    r2-g1-drift-hyperbolic-and-no-return are the special case C3 = 0 of these constants."""
    return show(1 - 1 / 4 >= 1 / 2)


# ==============================================================================
# 5. The Kepler-element algebra and rates (old join J4, now checked)
# ==============================================================================


@theorem
def element_eps_rate():
    """eps = |u|^2/2 - kappa/r has eps' = u.F when u' = -kappa q/r^3 + F. Checked for the
    first component of u.F; the rest is the same by symmetry. This is the rate behind
    |eps'| <= |u| |F| and hence |a'| = O(R^-3)."""
    qx, qy, qz = unknown("qx"), unknown("qy"), unknown("qz")
    ux, uy, uz = unknown("ux"), unknown("uy"), unknown("uz")
    Fx, Fy, Fz = unknown("Fx"), unknown("Fy"), unknown("Fz")
    kap = unknown("kappa", above=0)
    with given(qx**2 + qy**2 + qz**2 > 0):
        r = sqrt(qx**2 + qy**2 + qz**2)
        aqx = -kap * qx / r**3 + Fx
        aqy = -kap * qy / r**3 + Fy
        aqz = -kap * qz / r**3 + Fz
        eps = (ux**2 + uy**2 + uz**2) / 2 - kap / r
        rate = change(eps, [(qx, ux), (qy, uy), (qz, uz), (ux, aqx), (uy, aqy), (uz, aqz)])
        return show(rate == ux * Fx + uy * Fy + uz * Fz)


@theorem
def element_s_rate():
    """s = q x u has s' = q x F (first component checked; the rest by symmetry), so
    |s'| <= |q| |F| <= C1 r^2/R^3 = O(R^-3). This is the d|s|/dt rate of the tail."""
    qx, qy, qz = unknown("qx"), unknown("qy"), unknown("qz")
    ux, uy, uz = unknown("ux"), unknown("uy"), unknown("uz")
    Fx, Fy, Fz = unknown("Fx"), unknown("Fy"), unknown("Fz")
    kap = unknown("kappa", above=0)
    with given(qx**2 + qy**2 + qz**2 > 0):
        r = sqrt(qx**2 + qy**2 + qz**2)
        aqx = -kap * qx / r**3 + Fx
        aqy = -kap * qy / r**3 + Fy
        aqz = -kap * qz / r**3 + Fz
        rate = change(
            qy * uz - qz * uy, [(qx, ux), (qy, uy), (qz, uz), (ux, aqx), (uy, aqy), (uz, aqz)]
        )
        return show(rate == qy * Fz - qz * Fy)


@theorem
def element_b_rate():
    """b = u x s/kappa - q/r (s = q x u) has b' = (F x s + u x (q x F))/kappa, the
    eccentricity-vector rate. First component checked; the rest by symmetry. With |b| = e
    this gives |e(t) - e(t0)| <= |b(t) - b(t0)| <= C_b int R^-3 dt: the (K) persistence."""
    qx, qy, qz = unknown("qx"), unknown("qy"), unknown("qz")
    ux, uy, uz = unknown("ux"), unknown("uy"), unknown("uz")
    Fx, Fy, Fz = unknown("Fx"), unknown("Fy"), unknown("Fz")
    kap = unknown("kappa", above=0)
    with given(qx**2 + qy**2 + qz**2 > 0):
        r = sqrt(qx**2 + qy**2 + qz**2)
        aqx = -kap * qx / r**3 + Fx
        aqy = -kap * qy / r**3 + Fy
        aqz = -kap * qz / r**3 + Fz
        sy = qz * ux - qx * uz
        sz = qx * uy - qy * ux
        gy = qz * Fx - qx * Fz
        gz = qx * Fy - qy * Fx
        bx = (uy * sz - uz * sy) / kap - qx / r
        rate = change(bx, [(qx, ux), (qy, uy), (qz, uz), (ux, aqx), (uy, aqy), (uz, aqz)])
        want = (Fy * sz - Fz * sy + uy * gz - uz * gy) / kap
        return show(rate == want)


@theorem
def eccentricity_identity():
    """The conic identity from the element definitions: with b = u x s/kappa - q/r and
    eps = |u|^2/2 - kappa/r, one has |b|^2 = 1 + 2 eps |s|^2/kappa^2. This is a polynomial
    identity; it is checked here rather than read."""
    qx, qy, qz = unknown("qx"), unknown("qy"), unknown("qz")
    ux, uy, uz = unknown("ux"), unknown("uy"), unknown("uz")
    kap = unknown("kappa", above=0)
    with given(qx**2 + qy**2 + qz**2 > 0):
        r = sqrt(qx**2 + qy**2 + qz**2)
        u2 = ux**2 + uy**2 + uz**2
        eps = u2 / 2 - kap / r
        sx = qy * uz - qz * uy
        sy = qz * ux - qx * uz
        sz = qx * uy - qy * ux
        s2 = sx**2 + sy**2 + sz**2
        bx = (uy * sz - uz * sy) / kap - qx / r
        by = (uz * sx - ux * sz) / kap - qy / r
        bz = (ux * sy - uy * sx) / kap - qz / r
        b2 = bx**2 + by**2 + bz**2
        return show(b2 == 1 + 2 * eps * s2 / kap**2)


@theorem
def semimajor_from_eccentricity():
    """With a = -kappa/(2 eps) and e = |b|, the eccentricity identity gives
    |s|^2 = kappa a (1 - e^2). Pure algebra from |b|^2 = 1 + 2 eps |s|^2/kappa^2."""
    kap = unknown("kappa", above=0)
    eps = unknown("eps")
    s2 = unknown("s2", above=0)
    b2 = unknown("b2", above=0)
    a = unknown("a")
    with given(
        eps < 0,
        2 * eps * a == -kap,
        b2 == 1 + 2 * eps * s2 / kap**2,
        example=[eps == -1, a == 1, kap == 2, s2 == 1, b2 == 1 / 2],
    ):
        return show(s2 == kap * a * (1 - b2))


@theorem
def cauchy_schwarz_spin():
    """|q x u|^2 <= |q|^2 |u|^2, the only inequality needed for the conic radius bound.
    It is the polynomial identity |q|^2 |u|^2 - |q x u|^2 = (q.u)^2 >= 0."""
    qx, qy, qz = unknown("qx"), unknown("qy"), unknown("qz")
    ux, uy, uz = unknown("ux"), unknown("uy"), unknown("uz")
    with given(qx**2 + qy**2 + qz**2 > 0):
        sx = qy * uz - qz * uy
        sy = qz * ux - qx * uz
        sz = qx * uy - qy * ux
        s2 = sx**2 + sy**2 + sz**2
        q2 = qx**2 + qy**2 + qz**2
        u2 = ux**2 + uy**2 + uz**2
        return show(s2 <= q2 * u2)


@theorem
def radial_bound():
    """The conic radius bound (old join J3): from eps = |u|^2/2 - kappa/r, |s|^2 =
    kappa a(1-e^2) and |s|^2 <= r^2 |u|^2 (the previous theorem) one gets r <= a(1+e),
    with e = sqrt(e^2). Indeed (r-a)^2 <= a^2 e^2, and then r <= a + a e. So on (K)
    (e < 1) the pair stays within r_max = 2 a_hi. Checked, not read."""
    r = unknown("r", above=0)
    u2 = unknown("u2", above=0)
    s2 = unknown("s2", above=0)
    kap = unknown("kappa", above=0)
    a = unknown("a", above=0)
    e2 = unknown("e2", above=0)
    eps = unknown("eps")
    with given(
        r > 0,
        eps == u2 / 2 - kap / r,
        eps < 0,
        2 * eps * a == -kap,
        s2 == kap * a * (1 - e2),
        s2 <= r**2 * u2,
        example=[r == 1, u2 == 1, s2 == 1 / 2, kap == 1, a == 1, e2 == 1 / 2, eps == -1 / 2],
    ):
        return show(r <= a * (1 + sqrt(e2)))


@theorem
def element_a_rate():
    """a = -kappa/(2 eps) gives a' = kappa eps'/(2 eps^2); with |eps'| = |u.F| <=
    u_max C1 r_max R^-3 and eps^2 >= kappa^2/(4 a_hi^2) this gives |a'| <= C_a R^-3."""
    kap = unknown("kappa", above=0)
    eps = unknown("eps")
    epsd = unknown("epsdot")
    with given(eps < 0):
        return show(change(-kap / (2 * eps), [(eps, epsd)]) == kap * epsd / (2 * eps**2))


@theorem
def element_rate_constants():
    """C_a = kappa u_max C1 r_max/(2 eps_min^2) with eps_min = kappa/(2 a_hi) equals
    2 u_max C1 r_max a_hi^2 / kappa, a finite function of the admission set (K); C_s = C1 r_max^2.
    So |a'|, |d|s|/dt|, |b'| <= C R^-3 with C a function of the masses and (K) alone."""
    kappa = unknown("kappa", above=0)
    umax = unknown("umax", above=0)
    C1 = unknown("C1", above=0)
    rmax = unknown("rmax", above=0)
    ahi = unknown("ahi", above=0)
    with given(
        example=[kappa == 1, umax == 1, C1 == 1, rmax == 1, ahi == 1],
    ):
        epsmin = kappa / (2 * ahi)
        Ca = kappa * umax * C1 * rmax / (2 * epsmin**2)
        return show(Ca == 2 * umax * C1 * rmax * ahi**2 / kappa)


# ==============================================================================
# 6. The tail constants and the (K)-persistence step
# ==============================================================================


@theorem
def keep_in_K_room():
    """|a(t) - a(t0)| <= C_a I_3 <= C_a K y^3 (y = S^-1/2) and C_a K y^3 <= delta keep a
    inside [a_lo + delta, a_hi - delta] for every t >= t0; the same for e = |b| with C_b."""
    da = unknown("da", above=0)
    Ca = unknown("Ca", above=0)
    I3 = unknown("I3", above=0)
    K = unknown("K", above=0)
    y = unknown("y", above=0)
    delta = unknown("delta", above=0)
    with given(
        K * y**3 >= I3,
        da <= Ca * I3,
        Ca * K * y**3 <= delta,
        example=[da == 1, Ca == 1, I3 == 1, K == 1, y == 1, delta == 1],
    ):
        return show(da <= delta)


@theorem
def tail_constant():
    """T_tail(t0) <= C_T I_3 <= C_T K y^3, so the hand-over tail is bounded at the launch:
    T_tail(t0) <= C_T K S^-3/2, with C_T free of S, v0, h, E."""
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
    """Loss = 2 s_max T_s + kappa d^2 T_a/a_lo^2 with T_a <= C_a I_3, T_s <= C_s I_3 and
    I_3 <= K y^3 give Loss <= C_L y^3 with C_L = (2 s_max C_s + kappa d^2 C_a/a_lo^2) K,
    free of S, v0, h, E."""
    Loss = unknown("Loss", above=0)
    smax = unknown("smax", above=0)
    Ts = unknown("Ts", above=0)
    kappa = unknown("kappa", above=0)
    d = unknown("d", above=0)
    Ta = unknown("Ta", above=0)
    alo = unknown("alo", above=0)
    Cs = unknown("Cs", above=0)
    Ca = unknown("Ca", above=0)
    I3 = unknown("I3", above=0)
    K = unknown("K", above=0)
    y = unknown("y", above=0)
    with given(
        Loss == 2 * smax * Ts + kappa * d**2 * Ta / alo**2,
        Ts <= Cs * I3,
        Ta <= Ca * I3,
        K * y**3 >= I3,
        example=[
            Loss == 3,
            smax == 1,
            Ts == 1,
            kappa == 1,
            d == 1,
            Ta == 1,
            alo == 1,
            Cs == 1,
            Ca == 1,
            I3 == 1,
            K == 1,
            y == 1,
        ],
    ):
        return show(Loss <= (2 * smax * Cs + kappa * d**2 * Ca / alo**2) * K * y**3)


# ==============================================================================
# 7. The corrected "no return" and the energy hypothesis
# ==============================================================================


@theorem
def near_circular_excluded():
    """If R = S on [t0, t1] then I_3 = (t1 - t0) S^-3 = T y^6, and I_3 <= K y^3 forces
    T y^3 <= K, i.e. T <= K S^3/2: the no-return leg has a finite clock. So an infinite
    R = S leg (near-circular, h^2 ~ mt S) violates the clock bound and is NOT a final leg;
    a final leg must have R -> infinity."""
    T = unknown("T", above=0)
    I3 = unknown("I3", above=0)
    K = unknown("K", above=0)
    y = unknown("y", above=0)
    with given(
        T * y**6 == I3,
        K * y**3 >= I3,
        example=[T == 1, I3 == 1, K == 1, y == 1],
    ):
        return show(T * y**3 <= K) and show(K / y**3 >= T)


@theorem
def energy_escape():
    """E >= c S^-2 with c > 0 gives E >= 0, so a case (B) arc is a genuine escape
    (R -> infinity). The clock bounds do not use this: only the escape conclusion does."""
    E = unknown("E")
    c = unknown("c", above=0)
    S = unknown("S", above=0)
    with given(c <= E * S**2, example=[E == 1, c == 1, S == 1]):
        return show(E >= 0)


@main
def summary():
    print("true-arc clock and tail. Checked by program: the radial identity R'' = h^2/R^3 -")
    print("mt/R^2 + N.U, the spin rate (Y x Y')' = Y x U, the reduced-energy rate")
    print("Phi' = v(h^2/R^3 + N.U), and the Kepler-element algebra and rates (eps' = u.F,")
    print("s' = q x F, b' = (F x s + u x (q x F))/kappa, a' = kappa eps'/(2 eps^2),")
    print("|b|^2 = 1 + 2 eps |s|^2/kappa^2, |s|^2 = kappa a(1-e^2), the conic radius bound")
    print("r <= a(1+e)). Constants:")
    print("Lambda >= 1/2 (case A); I2^2 mt S <= 64 (case A) or 3136 (case B): K = 56/sqrt(mt),")
    print("with I3, I4 by R >= S. Tail: T_tail <= C_T K y^3, Loss <= C_L y^3; (K) persists;")
    print("the R = S no-return leg is excluded.")
