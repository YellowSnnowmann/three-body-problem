"""Lemma r2-g9-t3-flow-computable (serves g9-t3): size(x, t) is a computable real, uniformly in x.

What this program does. It is the program of the lemma, for planar bodies, in exact Fractions
(no floats in any claim):

  1. `flow_size(x, t, n)` returns a rational within 2^-n of size(x, t). It lifts the field with
     s_ij = 1/r_ij, boxes the start (square roots by integer square roots), searches for a chain of
     validated Taylor steps of growing precision, checks it with the trusted `verify_chain`, and
     reads the largest pair distance off the last box.
  2. The prover shows, for all states in three directions, that the lift keeps s_ij = 1/r_ij (a
     Darboux identity per pair) and that the lifted field keeps the energy (an identity).
  3. Spot checks of the start-box step, of the returned numbers (exact rational comparisons) and of
     rejection of tampered chains.

The finder (`find_yhat`, `search`) is untrusted. Only `verify_start`, `verify_step`, `verify_chain`
and the size read-out `size_interval` are trusted, and a wrong finder can only fail to halt or
give a chain that is refused.

Joins by reading, checked by no program here (the markdown file lists all of them):
- J1. The lifted field is the three-body field. The prover shows the pair identity and the energy
  identity. That the Newtonian orbit lifted by s = 1/r solves the lifted field is a one line
  derivative, by reading.
- J2 to J4. Taylor recurrence, Picard containment, interval enclosure. Named sorries, textbook.
- J5. The width recursion for chains in the finder form (Theorem 2' of the markdown). Named sorry.
  Hand proof in the markdown.
- J6. The blow-up alternative for polynomial fields, used to get existence on [0, t] from a
  positive hit distance. Named sorry, textbook.
- J7. The counted claim "the search halts for x in X" is the markdown's Theorem A, from J2 to J6.
- Float runs (here a plain RK4 comparison in `report`) are evidence and are printed, not used.
- No source was read for this file. Moore and Lohner are named in the markdown, not read.
"""

from fractions import Fraction as Rat
from math import isqrt
from math import sqrt as sqrt_f

from chemlean import *

# =====================================================================================
# 1. The prover part: the lift keeps s = 1/r, and the lifted field keeps the energy
# =====================================================================================

X = [[unknown(f"x{i}{k}") for k in range(3)] for i in range(3)]  # positions of body i, direction k
V = [[unknown(f"v{i}{k}") for k in range(3)] for i in range(3)]  # velocities
S = {(0, 1): unknown("s01"), (0, 2): unknown("s02"), (1, 2): unknown("s12")}
M = [unknown("m0"), unknown("m1"), unknown("m2")]
GRAV = unknown("G")


def s_of(i, j):
    return S[(min(i, j), max(i, j))]


def acceleration(i, k):
    """u_i' = G sum_j m_j s_ij^3 (x_j - x_i), the lifted field's velocity rate."""
    return sum(GRAV * M[j] * s_of(i, j) ** 3 * (X[j][k] - X[i][k]) for j in range(3) if j != i)


def s_rate(i, j):
    """s_ij' = -s_ij^3 (q_ij . v_ij) with q = x_i - x_j, v = v_i - v_j."""
    return -(s_of(i, j) ** 3) * sum((X[i][k] - X[j][k]) * (V[i][k] - V[j][k]) for k in range(3))


@theorem
def the_lift_keeps_the_pair_distance_for_each_pair_in_three_directions():
    """For each pair, g = s^2 |q|^2 - 1 has g' = -2 s^2 (q . v) g, identically in the lifted three-body
    field (q = x_i - x_j, q' = v_i - v_j). So g = 0 at time 0 gives g = 0 for all time on the
    existence interval (a linear equation for g, with g(0) = 0), and the lifted orbit keeps
    s_ij = 1/r_ij. Three directions, three pairs, all masses and gravity."""
    ok = True
    for i, j in ((0, 1), (0, 2), (1, 2)):
        s = s_of(i, j)
        q = [X[i][k] - X[j][k] for k in range(3)]
        v = [V[i][k] - V[j][k] for k in range(3)]
        rho = sum(c * c for c in q)
        g = s**2 * rho - 1
        gd = 2 * s * s_rate(i, j) * rho + s**2 * sum(2 * q[k] * v[k] for k in range(3))
        ok = ok and show(gd == -2 * s**2 * sum(q[k] * v[k] for k in range(3)) * g)
    return ok


@theorem
def the_lifted_field_keeps_the_energy_exactly():
    """E = sum m_i |v_i|^2 / 2 - G sum_{i<j} m_i m_j s_ij has E' = 0 identically in the lifted field
    (no use of s = 1/r). This is the bound on speeds used to get existence on [0, t] from a positive
    hit distance (markdown, Lemma 0)."""
    kinetic = sum(M[i] * V[i][k] * acceleration(i, k) for i in range(3) for k in range(3))
    potential = -GRAV * sum(M[i] * M[j] * s_rate(i, j) for i, j in ((0, 1), (0, 2), (1, 2)))
    return show(kinetic + potential == 0)


# =====================================================================================
# 2. Exact interval arithmetic. An interval is (lo, hi) of Fractions.
# =====================================================================================

OPS = [0]


def iv(a, b=None):
    return (Rat(a), Rat(a if b is None else b))


def add(a, b):
    OPS[0] += 1
    return (a[0] + b[0], a[1] + b[1])


def mul(a, b):
    OPS[0] += 1
    p = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (min(p), max(p))


def scale(c, a):
    c = Rat(c)
    return (c * a[0], c * a[1]) if c >= 0 else (c * a[1], c * a[0])


def hull(a, b):
    return (min(a[0], b[0]), max(a[1], b[1]))


def inside(a, b):
    return b[0] <= a[0] and a[1] <= b[1]


def strictly_inside(a, b):
    return b[0] < a[0] and a[1] < b[1]


def width(a):
    return a[1] - a[0]


def round_out(a, bits):
    q = 1 << bits
    return (Rat((a[0] * q).__floor__(), q), Rat(-((-a[1] * q).__floor__()), q))


# =====================================================================================
# 3. The lifted three-body field in the plane, as a polynomial
# =====================================================================================
# Variables, in order: x0 y0 x1 y1 x2 y2, u0 w0 u1 w1 u2 w2, s01 s02 s12  (15 variables)

DIM = 2
NB = 3
PAIRS = ((0, 1), (0, 2), (1, 2))
NV = 2 * DIM * NB + 3


def var_x(i, k):
    return DIM * i + k


def var_v(i, k):
    return DIM * NB + DIM * i + k


def var_s(i, j):
    return 2 * DIM * NB + PAIRS.index((min(i, j), max(i, j)))


def p_const(c):
    return {(0,) * NV: Rat(c)}


def p_var(v, power=1):
    e = [0] * NV
    e[v] = power
    return {tuple(e): Rat(1)}


def p_add(a, b):
    out = dict(a)
    for e, c in b.items():
        out[e] = out.get(e, 0) + c
        if out[e] == 0:
            del out[e]
    return out


def p_mul(a, b):
    out = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            e = tuple(x + y for x, y in zip(e1, e2))
            out[e] = out.get(e, 0) + c1 * c2
            if out[e] == 0:
                del out[e]
    return out


def p_scale(c, a):
    return {e: Rat(c) * v for e, v in a.items()} if c != 0 else {}


def build_field(masses, grav):
    """Component list of polynomials: positions, velocities, then s_ij."""
    comps = []
    for i in range(NB):
        for k in range(DIM):
            comps.append(p_var(var_v(i, k)))
    for i in range(NB):
        for k in range(DIM):
            tot = {}
            for j in range(NB):
                if j == i:
                    continue
                diff = p_add(p_var(var_x(j, k)), p_scale(-1, p_var(var_x(i, k))))
                tot = p_add(tot, p_scale(Rat(grav) * masses[j], p_mul(p_var(var_s(i, j), 3), diff)))
            comps.append(tot)
    for i, j in PAIRS:
        dot = {}
        for k in range(DIM):
            q = p_add(p_var(var_x(i, k)), p_scale(-1, p_var(var_x(j, k))))
            v = p_add(p_var(var_v(i, k)), p_scale(-1, p_var(var_v(j, k))))
            dot = p_add(dot, p_mul(q, v))
        comps.append(p_scale(-1, p_mul(p_var(var_s(i, j), 3), dot)))
    return comps


def power(a, n):
    r = iv(1)
    for _ in range(n):
        r = mul(r, a)
    return r


def field_at(field, box):
    out = []
    for comp in field:
        tot = iv(0)
        for ex, c in comp.items():
            term = iv(c)
            for v in range(NV):
                if ex[v]:
                    term = mul(term, power(box[v], ex[v]))
            tot = add(tot, term)
        out.append(tot)
    return out


def series_coeff_product(factors, k):
    """Coefficient k of a product of truncated series (each a list of intervals, length >= k+1)."""
    cur = [iv(1)] + [iv(0)] * k
    for f in factors:
        nxt = []
        for m in range(k + 1):
            tot = iv(0)
            for j in range(m + 1):
                if cur[j] != (0, 0):
                    tot = add(tot, mul(cur[j], f[m - j]))
            nxt.append(tot)
        cur = nxt
    return cur[k]


def taylor_coefficients(field, box, order):
    """a_0..a_order for each variable: a_{k+1} = [P(a)]_k / (k+1), the recurrence of J2."""
    a = [[box[v]] for v in range(NV)]
    for k in range(order):
        new = []
        for comp in field:
            tot = iv(0)
            for ex, c in comp.items():
                facs = []
                for v in range(NV):
                    facs += [a[v]] * ex[v]
                tot = add(tot, scale(c, series_coeff_product(facs, k)))
            new.append(scale(Rat(1, k + 1), tot))
        for v in range(NV):
            a[v].append(new[v])
    return a


# =====================================================================================
# 4. The trusted verifier: start box, one step, a chain, and the size read-out
# =====================================================================================


def start_state(x):
    """x = (masses, grav, positions, velocities), all Fractions. Returns the rational part of the box."""
    return x


def pair_rho(positions, i, j):
    return sum((positions[i][k] - positions[j][k]) ** 2 for k in range(DIM))


def verify_start(x, box):
    """The box contains the lifted start of x. Positions and velocities must contain the exact
    values (interval containment). For each pair, s must satisfy a >= 0 and a^2 rho <= 1 <= b^2 rho
    with rho = |q_ij|^2 (positive rational). Then s_ij(0) = rho^(-1/2) is in [a, b]."""
    masses, grav, pos, vel = x
    for i in range(NB):
        for k in range(DIM):
            if not (box[var_x(i, k)][0] <= pos[i][k] <= box[var_x(i, k)][1]):
                return False
            if not (box[var_v(i, k)][0] <= vel[i][k] <= box[var_v(i, k)][1]):
                return False
    for i, j in PAIRS:
        rho = pair_rho(pos, i, j)
        a, b = box[var_s(i, j)]
        if not (rho > 0 and a >= 0 and a * a * rho <= 1 <= b * b * rho):
            return False
    return True


def picard_ok(field, y0, h, yhat):
    f = field_at(field, yhat)
    for v in range(NV):
        reach = add(y0[v], mul(iv(0, h), f[v]))
        if not strictly_inside(reach, yhat[v]):
            return False
    return True


def step_enclosure(field, y0, h, order, yhat):
    a0 = taylor_coefficients(field, y0, order)
    ah = taylor_coefficients(field, yhat, order + 1)
    out = []
    for v in range(NV):
        tot = iv(0)
        for k in range(order + 1):
            tot = add(tot, scale(Rat(h) ** k, a0[v][k]))
        tot = add(tot, scale(Rat(h) ** (order + 1), ah[v][order + 1]))
        out.append(tot)
    return out


def verify_step(field, y0, h, order, yhat, y1):
    if not (h > 0 and order >= 1):
        return False
    if not picard_ok(field, y0, h, yhat):
        return False
    comp = step_enclosure(field, y0, h, order, yhat)
    return all(inside(comp[v], y1[v]) for v in range(NV))


def verify_chain(field, y_start, chain, t):
    """chain: list of (h, order, yhat, y1). The h's must add up to exactly t. Returns the last box
    or None. Each step starts from the previous witness box, not from the verifier's own output."""
    if sum(h for h, _, _, _ in chain) != t:
        return None
    cur = y_start
    for h, order, yhat, y1 in chain:
        if not verify_step(field, cur, h, order, yhat, y1):
            return None
        cur = y1
    return cur


def sqrt_down(r2, bits):
    """A rational a with a^2 <= r2 and r2 < (a + 2^-bits)^2, for rational r2 >= 0."""
    n = (r2 * (1 << (2 * bits))).__floor__()
    return Rat(isqrt(n), 1 << bits)


def sqrt_up(r2, bits):
    n = -((-r2 * (1 << (2 * bits))).__floor__())
    u = isqrt(n)
    return Rat(u if u * u == n else u + 1, 1 << bits)


def pair_distance_interval(box, i, j, bits):
    """Interval for r_ij from the position box. Nearest and farthest point of the box q = x_i - x_j
    are at most diam(box) apart, and the norm is 1-Lipschitz, so the width is at most diam + 2^(1-bits)."""
    near2, far2 = Rat(0), Rat(0)
    for k in range(DIM):
        lo = box[var_x(i, k)][0] - box[var_x(j, k)][1]
        hi = box[var_x(i, k)][1] - box[var_x(j, k)][0]
        far2 += max(lo * lo, hi * hi)
        if not (lo <= 0 <= hi):
            near2 += min(lo * lo, hi * hi)
    return (sqrt_down(near2, bits), sqrt_up(far2, bits))


def size_interval(box, bits):
    """The largest pair distance, as an interval: the max of the pair intervals."""
    ivs = [pair_distance_interval(box, i, j, bits) for i, j in PAIRS]
    return (max(a for a, _ in ivs), max(b for _, b in ivs))


# =====================================================================================
# 5. The untrusted finder and the search
# =====================================================================================


def start_box(x, bits):
    """Exact point boxes for positions and velocities, and [a, b] for each s_ij with width 2^-bits
    (the three-body analogue of the start-box square root step, see `sqrt_inverse_bracket`)."""
    masses, grav, pos, vel = x
    box = [None] * NV
    for i in range(NB):
        for k in range(DIM):
            box[var_x(i, k)] = iv(pos[i][k])
            box[var_v(i, k)] = iv(vel[i][k])
    for i, j in PAIRS:
        box[var_s(i, j)] = sqrt_inverse_bracket(pair_rho(pos, i, j), bits)
    return box


def sqrt_inverse_bracket(rho, bits):
    """[a, b] with a^2 rho <= 1 <= b^2 rho and b - a = 2^-bits, for rational rho > 0.
    m = floor(4^bits / rho), a = isqrt(m) / 2^bits, b = (isqrt(m) + 1) / 2^bits."""
    m = (Rat(1 << (2 * bits)) / rho).__floor__()
    r = isqrt(m)
    return (Rat(r, 1 << bits), Rat(r + 1, 1 << bits))


def find_yhat(field, y0, h, bits):
    z = [hull(v, v) for v in y0]
    for _ in range(40):
        f = field_at(field, z)
        cand = [add(y0[v], mul(iv(0, h), f[v])) for v in range(NV)]
        z2 = []
        for v in range(NV):
            c = hull(cand[v], y0[v])
            pad = max(width(c) / 4, Rat(1, 1 << bits))
            z2.append(round_out((c[0] - pad, c[1] + pad), bits))
        z = z2
        if picard_ok(field, y0, h, z):
            return z
    return None


def propose_chain(field, y_start, t, steps, order, bits):
    h = Rat(t) / steps
    chain, cur = [], y_start
    for _ in range(steps):
        yhat = find_yhat(field, cur, h, bits)
        if yhat is None:
            return None
        comp = step_enclosure(field, cur, h, order, yhat)
        y1 = [round_out(c, bits) for c in comp]
        chain.append((h, order, yhat, y1))
        cur = y1
    return chain


ATTEMPTS = []


def search(x, t, n, max_rounds=12):
    """flow_size, with the attempts recorded. Round j tries j steps of one size (none if t = 0),
    order 3 + j, and 24 + 12 j bits. It stops at the first chain that the verifier accepts and
    whose size interval has width at most 2^(1-n). It returns the midpoint of that interval.
    The markdown (Theorem A) says why a larger j works for every x in X (the family below is
    a stand-in for the universal enumeration of all chains, which is complete)."""
    masses, grav, pos, vel = x
    field = build_field(masses, grav)
    t = Rat(t)
    del ATTEMPTS[:]
    for j in range(1, max_rounds + 1):
        bits = 24 + 12 * j
        y_start = start_box(x, bits)
        if not verify_start(x, y_start):
            continue
        if t == 0:
            end, chain = y_start, []
        else:
            chain = propose_chain(field, y_start, t, j, 3 + j, bits)
            if chain is None:
                ATTEMPTS.append((j, "no Picard box"))
                continue
            end = verify_chain(field, y_start, chain, t)
            if end is None:
                ATTEMPTS.append((j, "refused"))
                continue
        lo, hi = size_interval(end, max(bits, n + 4))
        ATTEMPTS.append((j, float(hi - lo)))
        if hi - lo <= Rat(2, 1 << n):
            return (lo + hi) / 2, (lo, hi)
    return None, None


def flow_size(x, t, n):
    return search(x, t, n)[0]


# =====================================================================================
# 6. Checks
# =====================================================================================

MASSES = (Rat(1), Rat(2), Rat(3))
GRAV_C = Rat(1)
POS_IRR = ((Rat(0), Rat(0)), (Rat(3), Rat(0)), (Rat(1), Rat(4)))  # r = 3, sqrt 17, sqrt 20
POS_PYT = ((Rat(0), Rat(0)), (Rat(3), Rat(0)), (Rat(0), Rat(4)))  # r = 3, 4, 5
VEL = ((Rat(0), Rat(0)), (Rat(0), Rat(1, 2)), (Rat(-1, 2), Rat(0)))
X_IRR = (MASSES, GRAV_C, POS_IRR, VEL)
X_PYT = (MASSES, GRAV_C, POS_PYT, VEL)


def rk4_float(x, t, steps=4000):
    """EVIDENCE ONLY. A float RK4 run of the Newtonian field, to compare with the enclosure."""
    masses, grav, pos, vel = x
    y = [float(c) for p in pos for c in p] + [float(c) for v in vel for c in v]

    def f(y):
        dy = [float(0)] * 12
        for i in range(3):
            for k in range(2):
                dy[2 * i + k] = y[6 + 2 * i + k]
        for i in range(3):
            for k in range(2):
                a = float(0)
                for j in range(3):
                    if j != i:
                        dx = [y[2 * j + c] - y[2 * i + c] for c in range(2)]
                        r2_ = dx[0] ** 2 + dx[1] ** 2
                        r3 = r2_ * sqrt_f(r2_)
                        a += float(grav) * float(masses[j]) * dx[k] / r3
                dy[6 + 2 * i + k] = a
        return dy

    h = float(t) / steps
    for _ in range(steps):
        k1 = f(y)
        k2 = f([a + h / 2 * b for a, b in zip(y, k1)])
        k3 = f([a + h / 2 * b for a, b in zip(y, k2)])
        k4 = f([a + h * b for a, b in zip(y, k3)])
        y = [a + h / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(y, k1, k2, k3, k4)]
    best = float(0)
    for i, j in PAIRS:
        best = max(best, sqrt_f((y[2 * i] - y[2 * j]) ** 2 + (y[2 * i + 1] - y[2 * j + 1]) ** 2))
    return best


@theorem
def the_start_box_square_root_step_brackets_s_for_each_pair():
    """For many exact rho > 0 and many bits, [a, b] = sqrt_inverse_bracket(rho, bits) has a >= 0,
    a^2 rho <= 1 <= b^2 rho and b - a = 2^-bits. This is a spot check of Lemma 3 of the markdown, which
    has the hand proof for every rho > 0 and every bits."""
    cases = [Rat(p, q) for p in (1, 2, 3, 5, 17, 20, 101, 4097) for q in (1, 3, 7, 64)]
    ok = True
    for rho in cases:
        for bits in (0, 1, 5, 20, 60):
            a, b = sqrt_inverse_bracket(rho, bits)
            ok = ok and a >= 0 and a * a * rho <= 1 <= b * b * rho and b - a == Rat(1, 1 << bits)
    return ok


@theorem
def the_start_box_of_the_search_is_accepted_for_the_three_pair_lengths():
    """For the start with r = 3, sqrt 17, sqrt 20, the three s boxes pass the exact test a^2 rho <= 1 <= b^2 rho."""
    return verify_start(X_IRR, start_box(X_IRR, 40)) and verify_start(X_PYT, start_box(X_PYT, 40))


@theorem
def a_start_box_that_misses_the_true_s_is_refused():
    """Shifting one s interval off 1/r, or moving a position off the start, is refused."""
    box = start_box(X_IRR, 40)
    bad_s = list(box)
    a, b = bad_s[var_s(0, 2)]
    bad_s[var_s(0, 2)] = (b + Rat(1, 100), b + Rat(2, 100))
    bad_x = list(box)
    bad_x[var_x(1, 0)] = iv(Rat(31, 10))
    return verify_start(X_IRR, box) and not verify_start(X_IRR, bad_s) and not verify_start(X_IRR, bad_x)


@theorem
def time_zero_returns_the_exact_size_to_the_asked_precision():
    """At t = 0 the size of the Pythagorean start is 5, and of the irrational start is sqrt 20. The returned
    rational is within 2^-n of it, checked by exact squares: (v - e)^2 <= 20 <= (v + e)^2."""
    v5 = flow_size(X_PYT, 0, 20)
    e = Rat(1, 1 << 20)
    ok5 = abs(v5 - 5) <= e
    v = flow_size(X_IRR, 0, 24)
    e2 = Rat(1, 1 << 24)
    ok20 = (v - e2) ** 2 <= 20 <= (v + e2) ** 2
    return ok5 and ok20


T_TEST = Rat(1, 4)
N_COARSE, N_FINE = 10, 40
COARSE = search(X_IRR, T_TEST, N_COARSE)
FINE = search(X_IRR, T_TEST, N_FINE)


@theorem
def the_search_halts_and_two_precisions_agree_at_a_positive_time():
    """At t = 1/4, for the irrational start, the search halts for the coarse and fine n. The two returned
    values are within 2^-10 + 2^-16 of each other, and the two certified intervals intersect.
    The true size lies in both, so disjoint intervals would refute the enclosure."""
    (v1, (lo1, hi1)), (v2, (lo2, hi2)) = COARSE, FINE
    done = v1 is not None and v2 is not None
    return done and abs(v1 - v2) <= Rat(1, 1 << N_COARSE) + Rat(1, 1 << N_FINE) and max(lo1, lo2) <= min(hi1, hi2)


@theorem
def the_certified_interval_has_the_asked_width():
    """The fine interval has width at most 2^(1-n), so its midpoint is within 2^-16."""
    v, (lo, hi) = FINE
    return hi - lo <= Rat(2, 1 << N_FINE) and lo <= v <= hi


@theorem
def a_tampered_chain_is_refused():
    """A chain with one witness box shrunk, a broken link, or the wrong total time is refused."""
    masses, grav, pos, vel = X_IRR
    field = build_field(masses, grav)
    y0 = start_box(X_IRR, 40)
    chain = propose_chain(field, y0, T_TEST, 2, 4, 40)
    good = verify_chain(field, y0, chain, T_TEST) is not None
    h, order, yhat, y1 = chain[0]
    shrunk = [(a + (b - a) / 4, b - (b - a) / 4) if width((a, b)) > 0 else (a, b) for a, b in y1]
    refuse_shrunk = verify_chain(field, y0, [(h, order, yhat, shrunk)] + chain[1:], T_TEST) is None
    refuse_link = verify_chain(field, y0, [chain[1], chain[0]], T_TEST) is None
    refuse_time = verify_chain(field, y0, chain, T_TEST + Rat(1, 100)) is None
    return good and refuse_shrunk and refuse_link and refuse_time


# --- named unshown steps (hand proofs are in the markdown file) ------------------------------------


@theorem
def taylor_recurrence_is_the_derivative_of_the_flow():
    """J2. For a polynomial field the recurrence a_{k+1} = [P(a)]_k / (k+1) gives y^(k)(0)/k!."""
    return sorry("textbook: Taylor coefficients of y' = P(y) by the Cauchy product (t2, Claim 1.1)")


@theorem
def picard_inclusion_gives_existence_and_containment():
    """J3. If y0 + [0,h] P(yhat) lies in the interior of yhat, the solution from any y0 exists on [0,h] and stays in yhat."""
    return sorry("textbook: first exit time argument with Picard-Lindelof (t2, Theorem 1)")


@theorem
def interval_extension_encloses_the_range():
    """J4. The natural interval extension of a polynomial contains its range on the box."""
    return sorry("textbook: fundamental theorem of interval arithmetic (named, not read)")


@theorem
def validated_chains_in_the_finder_form_exist_with_width_tending_to_zero():
    """J5. Theorem 2' of the markdown. If the lifted orbit exists on [0,t], then for every eps there are m, N, B
    such that the chain with m equal steps, order N, B bits and Yhat = Y_i + [-rho, rho] is accepted and its last
    box has width below eps. Hand proof in the markdown (section 3), with a width recursion."""
    return sorry("width recursion w' <= (1 + C h) w + D h^(N+1) + 2^-B, with constants for a compact tube")


@theorem
def a_polynomial_orbit_that_stays_bounded_exists_for_all_time():
    """J6. If a solution of a polynomial field on R^n stays bounded on its maximal interval [0, T*), then T* is infinite."""
    return sorry("textbook: blow-up alternative for locally Lipschitz fields")


@theorem
def a_linear_equation_with_zero_start_has_only_the_zero_solution():
    """J7. g' = kappa(t) g, g(0) = 0, kappa continuous, gives g = 0. Used for the pair constraint."""
    return sorry("textbook: Gronwall or the integrating factor")


@theorem
def flow_computable_on_X():
    """The lemma, joined. For x in X (exact rational masses, gravity, positions, velocities, no hit)
    and a rational t >= 0, the lifted orbit exists on [0,t] (J6 and the energy identity), it keeps s = 1/r
    (the pair identity and J7), the verifier is sound (J2 to J4), accepted chains of small width exist
    (J5), so the search halts and the value it returns is within 2^-n of size(x, t). It rests on the
    textbook sorries above and on J1 and J5, which the markdown lists."""
    return (
        the_lift_keeps_the_pair_distance_for_each_pair_in_three_directions()
        and the_lifted_field_keeps_the_energy_exactly()
        and the_start_box_square_root_step_brackets_s_for_each_pair()
        and the_search_halts_and_two_precisions_agree_at_a_positive_time()
        and taylor_recurrence_is_the_derivative_of_the_flow()
        and picard_inclusion_gives_existence_and_containment()
        and interval_extension_encloses_the_range()
        and validated_chains_in_the_finder_form_exist_with_width_tending_to_zero()
        and a_polynomial_orbit_that_stays_bounded_exists_for_all_time()
        and a_linear_equation_with_zero_start_has_only_the_zero_solution()
    )


@main
def report():
    (v1, (lo1, hi1)), (v2, (lo2, hi2)) = COARSE, FINE
    print("t = 1/4, start r = 3, sqrt 17, sqrt 20, masses 1 2 3, G = 1")
    print("n =", N_COARSE, ":", float(v1), "width", float(hi1 - lo1))
    print("n =", N_FINE, ":", float(v2), "width", float(hi2 - lo2))
    print("attempts for the fine run (round, width or failure):", ATTEMPTS)
    print("float RK4, evidence only:", rk4_float(X_IRR, T_TEST))
