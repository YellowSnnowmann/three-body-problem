"""Exact checks for the lemma r2-g4-ledger-K6-circular-equal-mass-realises-divergent-member.

What this program checks, in exact rational arithmetic:
  * the launch data of the validated instance, its exact total energy and its exact u at launch;
  * that the five enclosures of the margin u_n at the apocentres (copied from a ball-arithmetic run) fix the
    signs of d_1..d_4, and that those signs are not constant;
  * the finite exact versions of the two hand lemmas (monotone run implies summable radii; a member of the
    free-sign class with constant radii and bounded margin).

Joins by reading, and joins no program here checks:
  J-val. The five enclosures are the output of `drive.py` over `val.py` (python-flint, 192-bit balls, Taylor order 18,
         step 1/16, Lohner QR). That code is stored below as text and is NOT run by chemlean (python-flint is not
         in this environment). Its soundness rests on the Taylor-remainder, mean-value and ball-arithmetic arguments
         in the md, section 3, and on the arb library. Nothing here re-derives the five numbers.
  J-eq.  The Jacobi form of the equations of motion (md section 2). Checked there against the Cartesian
         equations at one state, and by energy conservation of both float runs, not here.
  J-def. The margin u and the turn are those of LEAF_B.md and m2-turn-margin-formula (read).
No float is used in a claim. Floats appear only in the md, labelled as guesses.
"""

from fractions import Fraction as Q

from chemlean import *

# ---------------------------------------------------------------------------------------------------------
# The instance. Equal masses m1 = m2 = m3 = 1/2, G = 1, planar, Jacobi coordinates:
#   q = x2 - x1, Y = x3 - (m1 x1 + m2 x2)/(m1 + m2).  Launch: inner circle, third body outward.
# ---------------------------------------------------------------------------------------------------------
G = Q(1)
M1 = M2 = M3 = Q(1, 2)
MP = M1 + M2
MTOT = MP + M3
NRED = M1 * M2 / MP  # reduced mass of the pair
FRED = M3 * MP / MTOT  # reduced mass of the outer motion
Q0, QD0 = (Q(1), Q(0)), (Q(0), Q(1))
Y0, YD0 = (Q(6), Q(0)), (Q(1, 8), Q(17, 32))


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


D1 = (Y0[0] + Q0[0] / 2, Y0[1] + Q0[1] / 2)  # x3 - x1 (alpha = m2/MP = 1/2)
D2 = (Y0[0] - Q0[0] / 2, Y0[1] - Q0[1] / 2)  # x3 - x2 (beta = m1/MP = 1/2)
EXACT_E0 = (
    NRED * dot(QD0, QD0) / 2
    - G * M1 * M2 / 1
    + FRED * dot(YD0, YD0) / 2
    - G * M3 * (M1 / Q(13, 2) + M2 / Q(11, 2))
)  # |q| = 1, |D1| = 13/2, |D2| = 11/2: all three distances are rational, so E0 is rational.
E_PAIR_0 = NRED * dot(QD0, QD0) / 2 - G * M1 * M2 / 1
U0 = E_PAIR_0 - EXACT_E0

# Enclosures of u_n at the apocentres n = 0..4, printed by drive.py as (mid +/- rad). The radii are rounded up by
# 1 percent here, so the intervals only grow. Times: the bracket [t1, t1 + 2^-10] holds the apocentre.
BALLS = [
    (Q("0.0336884"), Q("4.03e-8") * Q(101, 100)),
    (Q("0.0336879"), Q("6.21e-8") * Q(101, 100)),
    (Q("0.0336907"), Q("4.41e-8") * Q(101, 100)),
    (Q("0.0336899"), Q("6.51e-8") * Q(101, 100)),
    (Q("0.0336933"), Q("5.32e-8") * Q(101, 100)),
]


def d_interval(n):
    """Enclosure of d_n = u_n - u_{n-1}, n = 1..4: difference of the two balls."""
    (m1, r1), (m0, r0) = BALLS[n], BALLS[n - 1]
    return (m1 - m0 - r1 - r0, m1 - m0 + r1 + r0)


def sign_of(interval):
    lo, hi = interval
    if hi < 0:
        return -1
    if lo > 0:
        return 1
    return 0


@theorem
def the_start_is_exact_rational_data_on_a_circular_inner_binary():
    """q = (1,0), q' = (0,1): |q'|^2 = G (m1 + m2) / |q| and q.q' = 0, so the inner orbit is exactly circular.
    The third body is at Y = (6,0), moving outward (Y.Y' = 3/4 > 0)."""
    return dot(QD0, QD0) == G * MP / 1 and dot(Q0, QD0) == 0 and dot(Y0, YD0) == Q(3, 4) > 0


@theorem
def the_total_energy_is_exactly_negative_and_matches_the_ball_value():
    """E0 is rational. It agrees with the 57-digit ball -0.15927415683275058275... printed by the run to 1e-55."""
    printed = Q("-0.159274156832750582750582750582750582750582750582750582751")
    return EXACT_E0 < 0 and abs(EXACT_E0 - printed) < Q(1, 10**55)


@theorem
def the_margin_at_launch_is_positive_and_the_tide_bound_T1_holds_exactly_there():
    """u = E_pair - E0 = G m3 (m1/d1 + m2/d2) - (f/2)|Y'|^2 for every state (energy split of m2-turn-margin-formula,
    section 1), checked here exactly at the launch. The tide tau = G m3 (m1/d1 + m2/d2) - B/R, B = G m3 MP, obeys
    |tau| <= G m3 n r^2 / (R - rho r)^3 (bound T1 of that leaf), checked exactly at R = 6, r = 1, rho = 1/2."""
    pot = G * M3 * (M1 / Q(13, 2) + M2 / Q(11, 2))
    split = pot - FRED * dot(YD0, YD0) / 2
    tau = pot - G * M3 * MP / 6
    t1 = G * M3 * NRED * 1 / (Q(6) - Q(1, 2)) ** 3
    return U0 > 0 and split == U0 and abs(tau) <= t1


@theorem
def the_five_enclosures_fix_the_signs_of_d_1_to_d_4():
    """Interval difference of balls. d_1 < 0, d_2 > 0, d_3 < 0, d_4 > 0."""
    return [sign_of(d_interval(n)) for n in (1, 2, 3, 4)] == [-1, 1, -1, 1]


@theorem
def one_validated_launch_refutes_a_fixed_sign_in_the_family():
    """Form (i) of the task says d_n has a fixed sign. Here d_1 and d_2 already differ, so no N >= 2 works,
    for this launch. The family is not one fixed sign. (A single launch refutes the universal claim.)"""
    s = [sign_of(d_interval(n)) for n in (1, 2, 3, 4)]
    return s[0] != 0 and s[0] != s[1] and s[1] != s[2] and s[2] != s[3]


@theorem
def the_oscillation_is_larger_than_the_net_change_on_the_window():
    """On the validated window the sum of |d_n| bounds from below exceed the net change |u_4 - u_0|: lower bounds."""
    lows = [min(abs(d_interval(n)[0]), abs(d_interval(n)[1])) for n in (1, 2, 3, 4)]
    net_hi = max(abs(BALLS[4][0] - BALLS[0][0]) + BALLS[4][1] + BALLS[0][1], 0)
    return sum(lows) > net_hi


# ---------------------------------------------------------------------------------------------------------
# Hand lemma M (md section 5): a run of one sign with a floor c R^-3 has summable R^-3, with the sum below u_0 / c.
# The universal statement is a telescoping sum (hand). Here: exact finite instances.
# ---------------------------------------------------------------------------------------------------------
def monotone_closure(u0, c, steps):
    """Closure R = 1/u (formula F with the tide and the h^2 term dropped). d_n = -c u_n^3 = -c R_n^-3."""
    us = [Q(u0)]
    for _ in range(steps):
        us.append(us[-1] - Q(c) * us[-1] ** 3)
    return us


@theorem
def a_monotone_run_with_the_floor_c_R_minus_3_has_exactly_telescoping_radii_sum():
    """sum_{n<N} R_n^-3 = sum u_n^3 = (u_0 - u_N)/c exactly, for the closure above. It is below u_0/c."""
    for u0, c in ((Q(1, 20), Q(1)), (Q(1, 30), Q(1, 2)), (Q(1, 4), Q(3))):
        us = monotone_closure(u0, c, 6)
        total = sum(u**3 for u in us[:-1])
        if total != (us[0] - us[-1]) / c or total >= us[0] / c:
            return False
    return True


@theorem
def a_monotone_run_that_never_slows_runs_the_margin_out_after_u0_over_floor_steps():
    """Constant radii R, d_n = -c R^-3 for all n: the margin is below 0 after N > u_0 R^3 / c steps (exact).
    So a divergent pattern is a finite run that ends at an escape, as in m1o-no-summable-shortcut section 2."""
    R, c, u0 = Q(19, 2), Q(1, 100), Q(1, 30)
    step = c / R**3
    n_exit = int(u0 / step) + 1
    return u0 - n_exit * step < 0 <= u0 - (n_exit - 1) * step


@theorem
def the_free_sign_class_has_a_bounded_member_with_constant_radii():
    """Constant R_n = R, d_n = (-1)^n C R^-3 (so |d_n| = C R^-3 and the radii sum diverges). The partial sums
    of d_n stay in {0, C R^-3} for all n, checked to n = 2000, so the margin is bounded. A divergent
    sum R^-3 is therefore not sufficient for a divergent margin, even in the class A of the shortcut leaf."""
    R, C, u0 = Q(19, 2), Q(1, 100), Q(1, 30)
    eps = C / R**3
    u, lo, hi = u0, u0, u0
    for n in range(2000):
        u += (-1) ** n * eps
        lo, hi = min(lo, u), max(hi, u)
    return hi - lo <= eps and sum(1 / R**3 for _ in range(2000)) > Q(2)


@theorem
def the_oscillating_part_telescopes_in_the_exact_turn_formula():
    """Formula F: u_n = L_n + tau_n. Then sum_{n<N} d_n = L_N - L_0 + tau_N - tau_0, an identity (checked on
    random exact data). With |tau_n| <= T1 this makes the oscillating part of d_n cancel in every sum."""
    import random

    rnd = random.Random(7)
    Ls = [Q(rnd.randint(1, 10**6), 10**8) for _ in range(40)]
    ts = [Q(rnd.randint(-10**4, 10**4), 10**9) for _ in range(40)]
    us = [a + b for a, b in zip(Ls, ts)]
    return all(sum(us[n + 1] - us[n] for n in range(N)) == Ls[N] - Ls[0] + ts[N] - ts[0] for N in range(1, 40))


# ---------------------------------------------------------------------------------------------------------
# What is not shown. Each stands for a precise statement.
# ---------------------------------------------------------------------------------------------------------
@theorem
def the_ball_arithmetic_run_is_sound():
    """J-val. The five enclosures come from val.py and drive.py (stored below), run in python-flint. Not run here."""
    return sorry("J-val: soundness of the stored validated Taylor/Lohner program and of the arb library; not re-run by chemlean")


@theorem
def the_sign_pattern_holds_for_every_launch_of_the_family_and_every_n():
    """NOT claimed. One launch and four differences are validated. A claim for all n is not available."""
    return sorry("all launches and all n: unavailable from finite validated runs; needs a structural proof")


@theorem
def the_outer_turn_data_stay_in_a_compact_set_for_all_trips():
    """The corrected K6 target: sup_n |u_n - u_0| < infinity, equivalently (R_n, h_n) stay in a compact set."""
    return sorry("confinement of u_n (not its monotonicity) for all n on the equal-mass circular launch family; open (K2, H, T3)")


VALIDATED_INTEGRATOR_SOURCE = r'''
"""Validated Taylor/Lohner integrator for the planar Jacobi three-body system, masses 1/2,1/2,1/2.
Everything is arb ball arithmetic (python-flint). Used to certify trip-margin changes."""
import sys, time
import numpy as np
from flint import arb, arb_series, arb_mat, ctx, fmpq
ctx.prec = 192
NV = 8
HALF = arb(1) / 2
# masses: m1=m2=m3=1/2, Mp=1, alpha=m2/Mp=1/2, beta=m1/Mp=1/2, G=1
M1 = M2 = M3 = HALF
MP = arb(1)
FAC = 1 + M3 / MP   # 3/2

class DS:
    __slots__ = ("v", "t")
    def __init__(self, v, t=None):
        self.v = v; self.t = t
    def __add__(a, b):
        t = None
        if a.t is not None or b.t is not None:
            n = NV
            t = [ (a.t[j] if a.t is not None else 0) + (b.t[j] if b.t is not None else 0) for j in range(n)]
        return DS(a.v + b.v, t)
    def __sub__(a, b):
        t = None
        if a.t is not None or b.t is not None:
            t = [ (a.t[j] if a.t is not None else 0) - (b.t[j] if b.t is not None else 0) for j in range(NV)]
        return DS(a.v - b.v, t)
    def sc(a, c):
        return DS(a.v * c, None if a.t is None else [x * c for x in a.t])
    def __mul__(a, b):
        v = a.v * b.v
        if a.t is None and b.t is None:
            return DS(v, None)
        t = []
        for j in range(NV):
            s = None
            if a.t is not None:
                s = a.t[j] * b.v
            if b.t is not None:
                u = a.v * b.t[j]
                s = u if s is None else s + u
            t.append(s)
        return DS(v, t)

def pow_m32(s):
    r = s.v.rsqrt()
    w = r * r * r          # s^{-3/2}
    if s.t is None:
        return DS(w, None)
    f = w * s.v.inv()      # s^{-5/2}
    c = arb(-3) / 2
    return DS(w, [ (f * x) * c for x in s.t ])

def rhs_series(x):
    q0, q1, Y0, Y1, p0, p1, P0, P1 = x   # p = q', P = Y'
    r2 = q0 * q0 + q1 * q1
    w = pow_m32(r2)
    D10 = Y0 + q0.sc(HALF); D11 = Y1 + q1.sc(HALF)
    D20 = Y0 - q0.sc(HALF); D21 = Y1 - q1.sc(HALF)
    w1 = pow_m32(D10 * D10 + D11 * D11)
    w2 = pow_m32(D20 * D20 + D21 * D21)
    # aq = -Mp q w + m3 (D2 w2 - D1 w1)
    aq0 = (q0 * w).sc(-MP) + (D20 * w2 - D10 * w1).sc(M3)
    aq1 = (q1 * w).sc(-MP) + (D21 * w2 - D11 * w1).sc(M3)
    # aY = -(1+m3/Mp)(m1 D1 w1 + m2 D2 w2)
    aY0 = (D10 * w1).sc(M1) + (D20 * w2).sc(M2)
    aY1 = (D11 * w1).sc(M1) + (D21 * w2).sc(M2)
    aY0 = aY0.sc(-FAC); aY1 = aY1.sc(-FAC)
    return [p0, p1, P0, P1, aq0, aq1, aY0, aY1]

def taylor_pass(x0, order, duals):
    cur = []
    for i in range(NV):
        ctx.cap = 2
        v = arb_series([x0[i]])
        t = None
        if duals:
            t = [arb_series([1 if k == i else 0]) for k in range(NV)]
        cur.append(DS(v, t))
    for it in range(1, order + 1):
        ctx.cap = it + 1
        f = rhs_series(cur)
        new = []
        for i in range(NV):
            v = arb_series([x0[i]]) + f[i].v.integral()
            t = None
            if duals:
                t = [arb_series([1 if k == i else 0]) + f[i].t[k].integral() for k in range(NV)]
            new.append(DS(v, t))
        cur = new
    def co(s):
        c = s.coeffs()
        return list(c) + [arb(0)] * (order + 1 - len(c))
    X = [[None] * NV for _ in range(order + 1)]
    T = [ [[None] * NV for _ in range(NV)] for _ in range(order + 1)] if duals else None
    for i in range(NV):
        c = co(cur[i].v)
        for j in range(order + 1): X[j][i] = c[j]
        if duals:
            for k in range(NV):
                c = co(cur[i].t[k])
                for j in range(order + 1): T[j][i][k] = c[j]
    return X, T

def rhs_num(x):
    ctx.cap = 1
    out = rhs_series([DS(arb_series([xi]), None) for xi in x])
    return [o.v.coeffs()[0] if o.v.length() > 0 else arb(0) for o in out]

def energy_total(x):
    q0, q1, Y0, Y1, p0, p1, P0, P1 = x
    n = M1 * M2 / MP; f = M3 * MP / (MP + M3)
    r = (q0 * q0 + q1 * q1).sqrt()
    d1 = ((Y0 + q0 * HALF) ** 2 + (Y1 + q1 * HALF) ** 2).sqrt()
    d2 = ((Y0 - q0 * HALF) ** 2 + (Y1 - q1 * HALF) ** 2).sqrt()
    return n * (p0 * p0 + p1 * p1) / 2 - M1 * M2 / r + f * (P0 * P0 + P1 * P1) / 2 - M3 * (M1 / d1 + M2 / d2)

def energy_pair(x):
    q0, q1, Y0, Y1, p0, p1, P0, P1 = x
    n = M1 * M2 / MP
    r = (q0 * q0 + q1 * q1).sqrt()
    return n * (p0 * p0 + p1 * p1) / 2 - M1 * M2 / r

def pair_rate(x):
    # d E_pair / dt = n p . tide,  tide = m3 (D2 w2 - D1 w1)
    q0, q1, Y0, Y1, p0, p1, P0, P1 = x
    n = M1 * M2 / MP
    D10 = Y0 + q0 * HALF; D11 = Y1 + q1 * HALF; D20 = Y0 - q0 * HALF; D21 = Y1 - q1 * HALF
    s1 = D10 * D10 + D11 * D11; s2 = D20 * D20 + D21 * D21
    w1 = 1 / (s1 * s1.sqrt()); w2 = 1 / (s2 * s2.sqrt())
    return n * M3 * (p0 * (D20 * w2 - D10 * w1) + p1 * (D21 * w2 - D11 * w1))

def gR(x):   # Y . Y'
    return x[2] * x[6] + x[3] * x[7]

def dgR(x):  # d/dt (Y.Y') = |Y'|^2 + Y.Y''
    a = rhs_num(x)
    return x[6] * x[6] + x[7] * x[7] + x[2] * a[6] + x[3] * a[7]

def poly_eval(coefs, s, hi):
    """sum_{j<=hi} coefs[j][i] s^j for s an arb ball; returns list"""
    out = []
    for i in range(NV):
        acc = arb(0)
        for j in range(hi, -1, -1):
            acc = acc * s + coefs[j][i]
        out.append(acc)
    return out

def matvec(Mt, v):
    return [sum((Mt[i][k] * v[k] for k in range(NV)), arb(0)) for i in range(NV)]

class Lohner:
    def __init__(self, x0, K=24, hmax=fmpq(3, 4)):
        self.K = K; self.hmax = hmax
        self.xc = [arb(c) for c in x0]
        self.A = arb_mat(NV, NV, [1 if i == j else 0 for i in range(NV) for j in range(NV)])
        self.r = [arb(0)] * NV
        self.t = fmpq(0)
        self.eta = arb(2) ** -80
        self.nsteps = 0
    def hullbox(self):
        Ar = self.A * arb_mat(NV, 1, self.r)
        return [self.xc[i] + Ar[i, 0] for i in range(NV)]
    def enclose_interval(self, h):
        """validated enclosure B of x(s), s in [0,h], from the current set (hull). Also returns pieces."""
        K = self.K
        H0 = self.hullbox()
        Xh, Th = taylor_pass(H0, K, True)
        harb = arb(h.p) / arb(h.q)
        sball = arb(0).union(harb)
        P = poly_eval(Xh, sball, K)
        etas = [arb(2) ** -150] * NV
        for attempt in range(12):
            B = [P[i] + arb(0).union(etas[i]) + arb(0).union(-etas[i]) for i in range(NV)]
            XB, _ = taylor_pass(B, K + 1, False)
            pw = sball ** (K + 1)
            Bn = [P[i] + pw * XB[K + 1][i] for i in range(NV)]
            if all(B[i].contains(Bn[i]) for i in range(NV)):
                return H0, Xh, Th, B, Bn
            etas = [ (2 * (pw * XB[K + 1][i]).abs_upper()) + arb(2) ** -150 for i in range(NV)]
        raise RuntimeError("no a priori enclosure")
    def step(self, h):
        K = self.K
        H0, Xh, Th, B, Bn = self.enclose_interval(h)
        harb = arb(h.p) / arb(h.q)
        XB, TB = taylor_pass(B, K + 1, True)
        hp = harb ** (K + 1)
        Z = [hp * XB[K + 1][i] for i in range(NV)]
        # a priori enclosure W of V over [0,h]
        sball = arb(0).union(harb)
        PV = [[None] * NV for _ in range(NV)]
        for i in range(NV):
            for k in range(NV):
                acc = arb(0)
                for j in range(K, -1, -1):
                    acc = acc * sball + Th[j][i][k]
                PV[i][k] = acc
        JB = arb_mat(NV, NV, [TB[K + 1][i][k] for i in range(NV) for k in range(NV)])
        pw = sball ** (K + 1)
        eps = arb(2) ** -100
        for attempt in range(40):
            W = arb_mat(NV, NV, [PV[i][k] + arb(0).union(eps) + arb(0).union(-eps) for i in range(NV) for k in range(NV)])
            Wn = arb_mat(NV, NV, [PV[i][k] for i in range(NV) for k in range(NV)]) + (JB * W) * pw
            ok = True
            for i in range(NV):
                for k in range(NV):
                    if not W[i, k].contains(Wn[i, k]): ok = False; break
                if not ok: break
            if ok: break
            eps = eps * 8
        else:
            raise RuntimeError("no V enclosure")
        # center step
        Xc, _ = taylor_pass(self.xc, K, False)
        xs = [arb(0)] * NV
        for i in range(NV):
            acc = arb(0)
            for j in range(K, -1, -1):
                acc = acc * harb + Xc[j][i]
            xs[i] = acc
        # flow jacobian over hull
        Jl = [[None] * NV for _ in range(NV)]
        for i in range(NV):
            for k in range(NV):
                acc = arb(0)
                for j in range(K, -1, -1):
                    acc = acc * harb + Th[j][i][k]
                Jl[i][k] = acc
        Jflow = arb_mat(NV, NV, [Jl[i][k] for i in range(NV) for k in range(NV)]) + (JB * W) * hp
        # new centre and error
        xcn = [arb(xs[i].mid()) for i in range(NV)]
        e0 = [xs[i] - xcn[i] + Z[i] for i in range(NV)]
        Jm = arb_mat(NV, NV, [arb(Jflow[i, k].mid()) for i in range(NV) for k in range(NV)])
        Jerr = Jflow - Jm
        Ar = self.A * arb_mat(NV, 1, self.r)
        # Lohner QR on midpoint of Jm*A
        Mball = Jm * self.A
        Mf = np.array([[float(Mball[i, k].mid()) for k in range(NV)] for i in range(NV)])
        # no column pivoting: pivoting made the boxes grow like e^(0.9 t)
        perm = np.arange(NV)
        Q, Rr = np.linalg.qr(Mf[:, perm])
        Qa = arb_mat(NV, NV, [arb(float(Q[i, k])) for i in range(NV) for k in range(NV)])
        Qinv = Qa.inv()
        # new r: Qinv * (Mball * r + Jerr*(A r) + e0)
        S = Qinv * Mball
        rn = S * arb_mat(NV, 1, self.r) + Qinv * (Jerr * Ar + arb_mat(NV, 1, e0))
        self.xc = xcn; self.A = Qa; self.r = [rn[i, 0] for i in range(NV)]
        self.t = self.t + h
        self.nsteps += 1
    def advance_to(self, T):
        T = fmpq(T)
        while self.t < T:
            h = min(self.hmax, T - self.t)
            self.step(h)
'''

DRIVER_SOURCE = r'''
import sys, time, json
from val_clean import *
vt_n, vt_d = int(sys.argv[1]), int(sys.argv[2])     # tangential speed vt = vt_n/vt_d
vr_n, vr_d = int(sys.argv[3]), int(sys.argv[4])
turns = [float(x) for x in sys.argv[5].split(',')]
K = 18; H = fmpq(1, 16)
x0 = [arb(1), arb(0), arb(6), arb(0), arb(0), arb(1), arb(vr_n) / vr_d, arb(vt_n) / vt_d]
E0 = energy_total(x0)
print('E0', E0, flush=True)
L = Lohner(x0, K=K, hmax=H)
res = []
t0 = time.time()
ev = fmpq(1, 2048)   # half-width of bracket: 2^-11
for n, tf in enumerate(turns):
    t1 = fmpq(int(tf * 4096) - 2, 4096)      # about tf - 2^-11
    h_ev = fmpq(4, 4096)                     # bracket length 2^-10
    L.advance_to(t1)
    H1 = L.hullbox()
    g1 = gR(H1)
    Bev = L.enclose_interval(h_ev)[3]
    dg = dgR(Bev)
    u = energy_pair(H1) + arb(0).union(arb(h_ev.p) / arb(h_ev.q)) * pair_rate(Bev) - E0
    Rb = (Bev[2] * Bev[2] + Bev[3] * Bev[3]).sqrt()
    L.advance_to(t1 + h_ev)
    H2 = L.hullbox()
    g2 = gR(H2)
    dE = energy_total(H2) - E0
    ok = (g1 > 0) and (g2 < 0) and (dg < 0)
    print(json.dumps(dict(turn=n, t1=float(t1), width=float(h_ev), g1=str(g1), g2=str(g2), dg=str(dg),
        bracket_ok=bool(ok), u=u.str(30), R=Rb.str(15), dE=dE.str(5), maxrad='%.2e' % max(float(h.rad()) for h in H2),
        steps=L.nsteps, cpu=round(time.time() - t0))), flush=True)
    res.append(u)
for n in range(1, len(res)):
    d = res[n] - res[n - 1]
    print('d_%d =' % n, d.str(10), 'sign', ('NEG' if d.upper() < 0 else 'POS' if d.lower() > 0 else 'UNDECIDED'), flush=True)
'''
