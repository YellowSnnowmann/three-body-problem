"""H23: the p^4 mean of the torque factor (3) of note 183, from the Hamiltonian of note 95.

Joins made by reading (no program checks these):
  R1. The normal form of note 183 section 1 (leaf H21): I and |L| are fixed, L = s + rho h,
      the outer force is grad <Psi> / rho up to relative p^6, |s| moves O(p^7) per circuit.
  R2. The band sizes of note 183 sections 1-2 (leaf H22): a^2, |s|, p^2 Q, (1 + C/(rho H)) and
      l^2 are 1 + O(p^2); c = sigma p + O(p^2); the noncircular, octupole and out-of-plane
      parts of the force are of relative order p^4 or p^5 and belong to H24, not to (3).
  R3. The calculus rules used to set up the identities below: product and chain rule,
      d/dr_i (r.r)^(-1/2) = -r_i (r.r)^(-3/2), and d/dtheta = (R^2 / H) d/dt up to the
      factor 1/(1 - Omega).
  R4. The order bookkeeping of section 3 of the note (Taylor in H, sizes of remainders).
Since 2026-12-18 R1 and R2 are narrowed to one sorry: `r1_r2_the_normal_form_and_the_band_sizes`
calls the theorems that state them, and checks the rest. Read (R1', R2'):
  (a) the normal form is h22-spin's J1 (H21): I is a first integral of the truncated form (no
      lambda) and moves by the remainder by at most C p^N per circuit (h332's J1 at I); |L| is kept
      by every generator (`the_total_spin_is_kept_exactly`); L = s + rho h is note 95's
      definition; the force is grad <Psi>/rho up to relative p^6, as h22-spin's J1 reads;
  (b) |s|: |s|^2 = I^2 (1 - |b|^2) (Kepler; h311 section 1 (a)) at both ends of a circuit;
      |b| <= u = M p^2 on the band of note 183 (on the traverse, leaf h311); over a circuit b
      changes by 2 pi a0 p^3 times p^2 D0 u, and |D0 u| <= B on the band by the rows (2) of leaf
      h22-inner-averaged-rates (conditional on its remainders), so ||b1| - |b0|| <= |b1 - b0|
      <= v = 2 pi a0 B p^5; |I1 - I0| <= w = C p^N; then (checked) |I1^2 - I0^2| <= 3 w,
      ||b1|^2 - |b0|^2| <= 2 u v, |S1^2 - S0^2| <= 3 w + (9/4) 2 u v, and with S0 + S1 >= 1
      (|s| = 1 + O(p^2)) |S1 - S0| <= 3 w + (9/2) u v = O(p^7) for N >= 7; that is between
      sections, and |s| along a circuit is the narrower sorry;
  (c) a^2 = I^4, (pH/sqrt K)^4 and 1/(p^2 Q) are h22-spin's checked J2; q^2 = p^2 Q is checked
      from |q - 1| <= eta; |s| is h332's checked |s - 1| <= 4 M p^2; l^2 is h23-drift's checked
      tilt step; C/(rho H) = O(p^2) is checked from h332's identity C = c S + (S^2 - 1)/(2 rho H),
      with |c| <= cc p (J5), 0 <= S <= 3/2 and 2 p H >= sqrt K (h22-spin's J2);
  (d) c = sigma p + O(p^2) is h22-spin's J5 (a named sorry);
  (e) the noncircular (inner b), octupole and hexadecapole parts of the force are of relative
      order p^4 (h22-spin's J3, a named sorry) and are the three H24 terms of leaf
      h24-slow-row-correction-terms (its section 1: Phi_2, Phi_3, Phi_4), with its completeness
      sorry; the out-of-plane part (the force along m, relative size |c| <= cc p: h23-drift's
      checked tilt step) has no torque about m, so it enters (3) only through l^2, which (3)
      keeps, and it turns m at O(c p^4) = O(p^5) (h22-spin section 4: L fixed and the checked
      components of k x N), as section 3, step 5 uses.
Sources: notes 95 (section 1, read), 183 (read), leaf h22-spin-rate-and-frame-lock (read).

Everything else is exact arithmetic on Laurent polynomials with rational coefficients.
"""

from fractions import Fraction as Rat
from math import comb

from totum import *

_h22_avg = use("h22-inner-averaged-rates")
_h22_spin = use("h22-spin-rate-and-frame-lock")
_h23_drift = use("h23-outer-eccentricity-drift")
_h24_slow = use("h24-slow-row-correction-terms")
_h332 = use("h332-section-rates")


# ---------------------------------------------------------------- Laurent polynomials
# A polynomial is a dict {monomial: coefficient}; a monomial is a sorted tuple of (name, exponent).


def _clean(d):
    return {m: c for m, c in d.items() if c}


def const(c):
    return _clean({(): Rat(c)})


def var(name, e=1):
    return {((name, e),): Rat(1)}


def _mono_mul(a, b):
    out = dict(a)
    for n, e in b:
        out[n] = out.get(n, 0) + e
    return tuple(sorted((n, e) for n, e in out.items() if e))


def add(*ps):
    out = {}
    for p in ps:
        for m, c in p.items():
            out[m] = out.get(m, Rat(0)) + c
    return _clean(out)


def neg(p):
    return {m: -c for m, c in p.items()}


def sub(p, q):
    return add(p, neg(q))


def sc(p, s):
    return _clean({m: Rat(s) * c for m, c in p.items()})


def mul(*ps):
    out = const(1)
    for q in ps:
        res = {}
        for a, c in out.items():
            for b, d in q.items():
                m = _mono_mul(a, b)
                res[m] = res.get(m, Rat(0)) + c * d
        out = _clean(res)
    return out


def pw(p, n):
    if n >= 0:
        return mul(*([p] * n)) if n else const(1)
    if len(p) != 1:
        raise ValueError("negative power of a non-monomial")
    ((m, c),) = p.items()
    return {tuple((v, e * n) for v, e in m): Rat(c) ** n}


def subs(p, name, q):
    """Replace the variable `name` by the polynomial q (negative powers only if q is a monomial)."""
    out = {}
    for m, c in p.items():
        rest = tuple((v, e) for v, e in m if v != name)
        e = dict(m).get(name, 0)
        term = mul({rest: c}, pw(q, e))
        out = add(out, term)
    return out


def reduce_sq(p, last, others):
    """Normal form modulo last^2 = 1 - sum(others^2)."""
    out = {}
    stack = list(p.items())
    while stack:
        m, c = stack.pop()
        d = dict(m)
        e = d.get(last, 0)
        if e >= 2:
            d[last] = e - 2
            base = tuple(sorted((v, k) for v, k in d.items() if k))
            stack.append((base, c))
            for o in others:
                stack.append((_mono_mul(base, ((o, 2),)), -c))
        else:
            out[m] = out.get(m, Rat(0)) + c
    return _clean(out)


def on_circle(p):
    return reduce_sq(p, "y", ["x"])


def on_sphere(p):
    return reduce_sq(p, "n3", ["n1", "n2"])


def same(p, q, red=lambda t: t):
    return red(sub(p, q)) == {}


def mean(p, a="x", b="y"):
    """Exact circle mean in the angle of (a, b) = (cos, sin); all other variables are parameters."""
    out = {}
    for m, c in p.items():
        d = dict(m)
        i, j = d.pop(a, 0), d.pop(b, 0)
        if i < 0 or j < 0:
            raise ValueError("negative power of a circle variable")
        if i % 2 or j % 2:
            continue
        s, r = i // 2, j // 2
        mom = Rat(comb(2 * s, s) * comb(2 * r, r), 4 ** (s + r) * comb(s + r, s))
        key = tuple(sorted(d.items()))
        out[key] = out.get(key, Rat(0)) + c * mom
    return _clean(out)


def dth(p):
    """d/dtheta with x = cos, y = sin."""
    out = {}
    for m, c in p.items():
        d = dict(m)
        for v, w, s in (("x", "y", -1), ("y", "x", 1)):
            e = d.get(v, 0)
            if e:
                term = {_mono_mul(m, ((v, -1), (w, 1))): s * e * c}
                out = add(out, term)
    return out


def ddr(p, i):
    """d/dr_i, where the variable S stands for (r.r)^(-1/2): dS/dr_i = -r_i S^3 (join R3)."""
    ri = f"r{i}"
    out = {}
    for m, c in p.items():
        d = dict(m)
        e = d.get(ri, 0)
        if e:
            out = add(out, {_mono_mul(m, ((ri, -1),)): e * c})
        f = d.get("S", 0)
        if f:
            out = add(out, {_mono_mul(m, ((ri, 1), ("S", 2))): -f * c})
    return out


def dot(u, v):
    return add(*[mul(a, b) for a, b in zip(u, v, strict=True)])


def cross(u, v):
    return [
        sub(mul(u[1], v[2]), mul(u[2], v[1])),
        sub(mul(u[2], v[0]), mul(u[0], v[2])),
        sub(mul(u[0], v[1]), mul(u[1], v[0])),
    ]


def vsc(u, s):
    return [mul(a, s) for a in u]


def sub_vec(u, v):
    return [sub(s, t) for s, t in zip(u, v, strict=True)]


def vadd(*us):
    return [add(*cs) for cs in zip(*us, strict=True)]


ZERO = {}
x, y, X, Y = var("x"), var("y"), var("X"), var("Y")
W = add(const(1), mul(X, x), mul(Y, y))
w = var("w")  # stands for W while dividing by it; replaced by W at the end
nu, gam, K, sK, p, q, a, l, c = (var(n) for n in ("nu", "gam", "K", "sK", "p", "q", "a", "l", "c"))
inv = lambda t: pw(t, -1)  # noqa: E731  (monomials only)


def units(t):
    """note 95 units: K = sK^2, rho = gam/(K nu), Q = q^2/p^2, H = sK q / p (q^2 = p^2 Q), R = Q/w."""
    t = subs(t, "Rr", mul(pw(q, 2), pw(p, -2), inv(w)))
    t = subs(t, "Q", mul(pw(q, 2), pw(p, -2)))
    t = subs(t, "H", mul(sK, q, inv(p)))
    t = subs(t, "rho", mul(gam, inv(nu), pw(sK, -2)))
    return subs(t, "K", pw(sK, 2))


Rr, H, Q, rho = var("Rr"), var("H"), var("Q"), var("rho")
a0 = mul(sc(gam, Rat(3, 4)), inv(sK))  # a0 = 3 gam / (4 sqrt K)
sigma = mul(nu, sK, inv(sc(gam, 2)))  # sigma = nu sqrt K / (2 gam)


# ---------------------------------------------------------------- 1. the quadrupole of Psi


@theorem
def the_quadrupole_of_psi_has_coefficient_gamma():
    """Psi = lam [alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R] (note 95), lam = gam/nu.

    With t = r/R, u = qhat.N, 1/|Y + s q| = (1/R)(1 + z)^(-1/2), z = 2 s t u + s^2 t^2.
    The binomial series of (1+z)^(-1/2) begins 1 - z/2 + 3 z^2/8; its t^1 term cancels by the
    centre of mass, and its t^2 term is lam nu t^2 (3u^2 - 1)/2 = gam t^2 (3u^2-1)/2 per 1/R.
    """
    t, u, al = var("t"), var("u"), var("al")
    be = sub(const(1), al)
    coeffs = [Rat(1), Rat(-1, 2), Rat(3, 8)]
    binom_ok = all(coeffs[k] == Rat(comb(2 * k, k), (-4) ** k) for k in range(3))

    def series(s, m):
        z = add(mul(sc(s, 2), t, u), mul(s, s, t, t))
        full = add(*[sc(pw(z, k), coeffs[k]) for k in range(3)])
        return mul(m, {mo: cc for mo, cc in full.items() if dict(mo).get("t", 0) <= 2})

    total = add(series(be, al), series(neg(al), be))
    order1 = {mo: cc for mo, cc in total.items() if dict(mo).get("t", 0) == 1}
    order2 = {mo: cc for mo, cc in total.items() if dict(mo).get("t", 0) == 2}
    nu_al = mul(al, be)
    return binom_ok and order1 == {} and same(order2, mul(nu_al, t, t, sc(sub(mul(const(3), u, u), const(1)), Rat(1, 2))))


@theorem
def the_ring_mean_of_the_quadrupole():
    """Average over a circle of radius a normal to k = e3: mean (3 (qhat.N)^2 - 1)/2 = (1 - 3 n3^2)/4."""
    n1, n2, n3 = var("n1"), var("n2"), var("n3")
    u = add(mul(n1, var("cs")), mul(n2, var("sn")))  # qhat = cs e1 + sn e2
    m = mean(sc(sub(mul(const(3), u, u), const(1)), Rat(1, 2)), "cs", "sn")
    return same(m, sc(sub(const(1), mul(const(3), n3, n3)), Rat(1, 4)), on_sphere)


# So <Psi>_quad = gam a^2 (1 - 3 (k.N)^2)/(4 R^3), and the outer force is grad(<Psi>/rho) (join R1).


def U1():
    """The outer potential correction -<Psi>_quad / rho = -K nu a^2 (r.r - 3 (k.r)^2) S^5 / 4."""
    r = [var("r1"), var("r2"), var("r3")]
    k = [var("k1"), var("k2"), var("k3")]
    kr = dot(k, r)
    return sc(mul(K, nu, a, a, sub(dot(r, r), mul(const(3), kr, kr)), pw(var("S"), 5)), Rat(-1, 4))


@theorem
def ring_mean_over_rho_is_the_k_nu_potential():
    """gam a^2 / (4 R^3) divided by rho = gam/(K nu) is K nu a^2 / (4 R^3)."""
    lhs = mul(gam, a, a, inv(rho))
    return same(subs(subs(lhs, "rho", mul(gam, inv(nu), inv(K))), "K", K), mul(K, nu, a, a))


@theorem
def the_quadrupole_acceleration():
    """-grad U1 at r = R N is K nu a^2/(4 R^4) [(15 (k.N)^2 - 3) N - 6 (k.N) k], with |N| = 1."""
    n = [var("n1"), var("n2"), var("n3")]
    k = [var("k1"), var("k2"), var("k3")]
    kn = dot(k, n)
    u = U1()
    ok = True
    for i in range(3):
        g = neg(ddr(u, i + 1))
        for j in range(3):
            g = subs(g, f"r{j + 1}", mul(var("R"), n[j]))
        g = subs(g, "S", inv(var("R")))
        want = mul(sc(mul(K, nu, a, a), Rat(1, 4)), pw(var("R"), -4),
                   sub(mul(sub(mul(const(15), kn, kn), const(3)), n[i]), mul(const(6), kn, k[i])))
        ok = ok and same(g, want, on_sphere)
    return ok


def accel3(k, n, R):
    """The acceleration of theorem the_quadrupole_acceleration, for given k, N, R."""
    kn = dot(k, n)
    pre = mul(sc(mul(K, nu, a, a), Rat(1, 4)), pw(R, -4))
    return vadd(vsc(n, mul(pre, sub(mul(const(15), kn, kn), const(3)))), vsc(k, mul(pre, sc(kn, -6))))


# ---------------------------------------------------------------- 2. the outer ellipse


@theorem
def kepler_part_keeps_the_eccentricity_vector():
    """With a_K = -K N/R^2, h = R N x V and Ndot = (V - N (N.V))/R: a_K x h / K - Ndot = 0."""
    n = [var("n1"), var("n2"), var("n3")]
    v = [var("v1"), var("v2"), var("v3")]
    R = var("R")
    h = cross(vsc(n, R), v)
    aK = vsc(n, neg(mul(K, pw(R, -2))))
    ndot = vsc(sub_vec(v, vsc(n, dot(n, v))), inv(R))
    lhs = sub_vec(vsc(cross(aK, h), inv(K)), ndot)
    return all(same(t, ZERO, on_sphere) for t in lhs)


@theorem
def osculating_velocity_and_radius():
    """From A = V x h/K - N with V in the plane (h = H e3): V = (K/H)(-(Y+y), X+x) and R = Q/W.

    Shown as: (K/H) m x (A + N) = V, and K (1 + A.N) = H^2 / R, for in-plane V and R = R N.
    """
    v1, v2, R = var("v1"), var("v2"), var("R")
    n = [x, y, ZERO]
    v = [v1, v2, ZERO]
    h = cross(vsc(n, R), v)  # = (0, 0, H) with H = R (x v2 - y v1)
    Hh = h[2]
    A = sub_vec(vsc(cross(v, h), inv(K)), n)
    m_x = [neg(add(A[1], n[1])), add(A[0], n[0]), ZERO]  # e3 x (A + N)
    vel = all(same(mul(K, t), mul(Hh, s), on_circle) for t, s in zip(m_x, v, strict=True))
    rad = same(mul(K, add(const(1), dot(A, n)), R), mul(Hh, Hh), on_circle)
    return vel and rad


@theorem
def in_plane_eccentricity_rate_ignores_the_normal_force():
    """For R, V in the plane, the in-plane part of a x h + V x (R x a) does not involve a3."""
    v1, v2, R = var("v1"), var("v2"), var("R")
    n, v = [x, y, ZERO], [v1, v2, ZERO]
    acc = [var("b1"), var("b2"), var("b3")]
    h = cross(vsc(n, R), v)
    rate = vadd(cross(acc, h), cross(v, cross(vsc(n, R), acc)))
    return all("b3" not in dict(mo) for t in rate[:2] for mo in t)


def inertial_rate():
    """(R^2/H) [a x h + V x (R x a)]/K in the plane, l general, a = in-plane quadrupole force."""
    n = [x, y, ZERO]
    k = [l, ZERO, c]  # k = c m + l f, frame (f, g, m)
    acc = accel3(k, n, Rr)
    acc = [acc[0], acc[1], ZERO]  # the normal part does not enter (previous theorem)
    v = vsc([neg(add(Y, y)), add(X, x), ZERO], mul(K, inv(H)))
    h = [ZERO, ZERO, H]
    rate = vadd(cross(acc, h), cross(v, cross(vsc(n, Rr), acc)))
    return [units(mul(t, pw(Rr, 2), inv(H), inv(K))) for t in rate[:2]]


def T1l():
    return mul(sub(mul(const(15), l, l, x, x), add(const(3), mul(const(6), l, l))), x)


def T2l():
    return mul(sub(mul(const(15), l, l, x, x), const(3)), y)


@theorem
def the_inertial_eccentricity_rate_is_f_and_g():
    """d(X, Y)/dtheta from the quadrupole force, before the frame turns:

    nu a^2 p^4 q^-4 /4 [W^2 T2 + 6 l^2 W x y (X + x), -W^2 T1 + 6 l^2 W x y (Y + y)],
    with T1 = (15 l^2 x^2 - 3 - 6 l^2) x, T2 = (15 l^2 x^2 - 3) y; at l = 1 these are the
    T1, T2 of note 183. (Kept: l^2 = 1 - c^2 = 1 - O(p^2), a relative p^2 change.)
    """
    fi, gi = inertial_rate()
    pre = mul(sc(nu, Rat(1, 4)), a, a, pw(p, 4), pw(q, -4))
    six = mul(const(6), l, l, w, x, y)
    want_f = mul(pre, add(mul(w, w, T2l()), mul(six, add(X, x))))
    want_g = mul(pre, add(neg(mul(w, w, T1l())), mul(six, add(Y, y))))
    return same(fi, want_f, on_circle) and same(gi, want_g, on_circle)


# ---------------------------------------------------------------- 3. the spin and the frame


def spin_rate():
    """ds/dchi = -rho (R^2/H) (R N x a), in the frame (f, g, m), with k = (l, 0, c), N = (x, y, 0)."""
    n, k = [x, y, ZERO], [l, ZERO, c]
    acc = accel3(k, n, Rr)
    torque = cross(vsc(n, Rr), acc)
    return [units(mul(t, neg(rho), pw(Rr, 2), inv(H))) for t in torque]


@theorem
def the_spin_rate_of_note_183():
    """ds/dchi = -2 a0 p^3 a^2 q^-3 W (k.N) k x N exactly, given the quadrupole force and L fixed."""
    n, k = [x, y, ZERO], [l, ZERO, c]
    kn = dot(k, n)
    want = vsc(cross(k, n), mul(sc(a0, -2), pw(p, 3), a, a, pw(q, -3), w, kn))
    return all(same(s, t, on_circle) for s, t in zip(spin_rate(), want, strict=True))


@theorem
def the_frame_rate_is_nu_p4_o0():
    """Omega = g.ds/(l |s|) (frame kinematics, join R3) with c = sigma p is nu p^4 a^2 q^-3 O0 / |s|.

    O0 = -3 W x^2 / 4, as in note 183. The term c g.dm / l is smaller by c/(rho H) = O(p^2).
    """
    g_comp = spin_rate()[1]
    omega = subs(mul(g_comp, inv(l)), "c", mul(sigma, p))
    O0 = sc(mul(w, x, x), Rat(-3, 4))
    return same(omega, mul(nu, pw(p, 4), a, a, pw(q, -3), O0), on_circle)


@theorem
def c_is_a_function_of_h_on_a_circuit():
    """C(H) = (|L|^2 - 1 - rho^2 H^2)/(2 rho H) has dC/dH = -(rho + C/H): 2 rho H^2 times both agree."""
    L2 = var("L2")
    C_num = sub(sub(L2, const(1)), mul(rho, rho, H, H))  # = 2 rho H C
    # dC/dH * 2 rho H^2 = d(C_num/(2 rho H))/dH * 2 rho H^2 = H dC_num/dH - C_num
    dnum = mul(const(-2), rho, rho, H)
    lhs = sub(mul(H, dnum), C_num)
    rhs = neg(add(mul(const(2), rho, rho, H, H), C_num))  # -(rho + C/H) * 2 rho H^2
    return same(lhs, rhs)


@theorem
def c_and_the_cosine():
    """|L|^2 = |s|^2 + 2 rho H |s| c + rho^2 H^2 gives 2 rho H C = 2 rho H |s| c + |s|^2 - 1."""
    s_ = var("s")
    L2 = add(mul(s_, s_), mul(const(2), rho, H, s_, c), mul(rho, rho, H, H))
    return same(sub(sub(L2, const(1)), mul(rho, rho, H, H)), add(mul(const(2), rho, H, s_, c), mul(s_, s_), const(-1)))


@theorem
def the_torque_factor_three():
    """dC/dtheta = (1 + C/(rho H)) m.ds/dchi / (1 - Omega), since dH = -m.ds/rho and dC/dH = -(rho + C/H).

    m.ds/dchi = a0 p^3 [-2 x y W a^2 l^2 q^-3], which is a0 p^3 times (3) without the factors
    (1 + C/(rho H)) and 1/(1 - Omega). So D0 C, the circuit increment over 2 pi a0 p^3, is the
    circle mean of (3).
    """
    m_comp = spin_rate()[2]
    return c_is_a_function_of_h_on_a_circuit() and same(m_comp, mul(a0, pw(p, 3), const(-2), x, y, w, a, a, l, l, pw(q, -3)), on_circle)


# ---------------------------------------------------------------- 4. the circle means


Wp = W
O0p = sc(mul(Wp, x, x), Rat(-3, 4))
T1 = mul(sub(mul(const(15), x, x), const(9)), x)
T2 = mul(sub(mul(const(15), x, x), const(3)), y)
F = add(sc(add(mul(Wp, Wp, T2), mul(const(6), Wp, x, y, add(X, x))), Rat(1, 4)), mul(O0p, Y))
G = add(sc(add(neg(mul(Wp, Wp, T1)), mul(const(6), Wp, x, y, add(Y, y))), Rat(1, 4)), neg(mul(O0p, X)))
XY = mul(X, Y)


@theorem
def f_and_g_of_note_183_are_the_derived_rates():
    """At l = a = q = 1 and w = W, inertial rate plus frame turn: dX = f.dA + Y g.df, dY = g.dA - X g.df.

    With g.df/dtheta = Omega/(1 - Omega) = nu p^4 O0 + O(p^8), this is nu p^4 (F, G) exactly.
    """
    fi, gi = inertial_rate()
    ones = lambda t: subs(subs(subs(subs(t, "l", const(1)), "a", const(1)), "q", const(1)), "w", W)  # noqa: E731
    turn = mul(nu, pw(p, 4), O0p)
    fx = add(ones(fi), mul(turn, Y))
    gy = sub(ones(gi), mul(turn, X))
    return same(fx, mul(nu, pw(p, 4), F), on_circle) and same(gy, mul(nu, pw(p, 4), G), on_circle)


@theorem
def the_frozen_torque_has_zero_circle_mean():
    """mean(W x y) = 0."""
    return mean(mul(W, x, y)) == {}


@theorem
def the_means_of_f_and_g_vanish():
    """mean F = mean G = 0, so the primitives of F and G are periodic."""
    return mean(F) == {} and mean(G) == {}


def primitive(p_):
    """A polynomial Phi in x, y with dth(Phi) = p_ on the circle, or None (linear solve, per (X, Y) monomial)."""
    p_ = on_circle(p_)
    groups = {}
    for m, cc in p_.items():
        d = dict(m)
        i, j = d.pop("x", 0), d.pop("y", 0)
        groups.setdefault(tuple(sorted(d.items())), {})[(i, j)] = cc
    top = 1 + max((dict(m).get("x", 0) for m in p_), default=0)
    basis = [(i, j) for i in range(top + 1) for j in (0, 1)]
    images = []
    for i, j in basis:
        img = on_circle(dth(mul(pw(x, i), pw(y, j))))
        images.append({(dict(m).get("x", 0), dict(m).get("y", 0)): cc for m, cc in img.items()})
    result = {}
    for rest, target in groups.items():
        keys = sorted(set().union(*images, target))
        mat = [[images[col].get(kk, Rat(0)) for col in range(len(basis))] + [target.get(kk, Rat(0))] for kk in keys]
        piv, r = [], 0
        for col in range(len(basis)):
            qq = next((s for s in range(r, len(mat)) if mat[s][col]), None)
            if qq is None:
                continue
            mat[r], mat[qq] = mat[qq], mat[r]
            mat[r] = [e / mat[r][col] for e in mat[r]]
            for s in range(len(mat)):
                if s != r and mat[s][col]:
                    f = mat[s][col]
                    mat[s] = [e - f * g for e, g in zip(mat[s], mat[r], strict=True)]
            piv.append(col)
            r += 1
        if any(not any(row[:-1]) and row[-1] for row in mat):
            return None
        for kk, col in enumerate(piv):
            if mat[kk][-1]:
                i, j = basis[col]
                result = add(result, mul({rest: mat[kk][-1]}, pw(x, i), pw(y, j)))
    return result


@theorem
def equation_four_by_parts():
    """-2 mean(x y W O0 + x^3 F/3 - y^3 G/3) = 5 X Y / 16."""
    inside = add(mul(x, y, W, O0p), sc(mul(pw(x, 3), F), Rat(1, 3)), sc(mul(pw(y, 3), G), Rat(-1, 3)))
    return mean(sc(inside, -2)) == sc(XY, Rat(5, 16))


@theorem
def equation_four_without_parts():
    """The mean of -2 x y [W O0 + x dX + y dY] with dX, dY primitives of F, G (any constants) is 5 X Y/16."""
    pf, pg = primitive(F), primitive(G)
    if pf is None or pg is None:
        return False
    if not (same(dth(pf), F, on_circle) and same(dth(pg), G, on_circle)):
        return False
    for c1, c2 in [(0, 0), (1, 0), (0, 1), (Rat(2, 3), Rat(-5, 7))]:
        moved = add(mul(W, O0p), mul(x, add(pf, const(c1))), mul(y, add(pg, const(c2))))
        if mean(sc(mul(x, y, moved), -2)) != sc(XY, Rat(5, 16)):
            return False
    return True


@theorem
def a_function_times_its_running_integral_has_mean_half_its_mean_squared():
    """d/dtheta (Pi^2/2) = Pi Pi'. With Pi the running integral of J0 = -2 x y W, mean(J0 Pi) = 0.

    Pi = -2 (P - P(0)), P = y^2/2 - X x^3/3 + Y y^3/3, checked: P' = W x y, mean(P' P) = 0,
    mean(P') = 0. This is the drop-out of every scale factor that moves with H (section 3).
    """
    P = add(sc(mul(y, y), Rat(1, 2)), sc(mul(X, pw(x, 3)), Rat(-1, 3)), sc(mul(Y, pw(y, 3)), Rat(1, 3)))
    P0 = subs(subs(P, "x", const(1)), "y", const(0))
    Pi = sc(sub(P, P0), -2)
    J0 = sc(mul(W, x, y), -2)
    return (
        same(dth(P), mul(W, x, y), on_circle)
        and same(dth(sc(mul(Pi, Pi), Rat(1, 2))), mul(Pi, dth(Pi)), on_circle)
        and mean(mul(J0, Pi)) == {}
    )


@theorem
def the_value_is_independent_of_how_fast_the_scale_factors_move():
    """Adding kappa J0 Pi to the integrand, for several kappa, leaves 5 X Y / 16."""
    P = add(sc(mul(y, y), Rat(1, 2)), sc(mul(X, pw(x, 3)), Rat(-1, 3)), sc(mul(Y, pw(y, 3)), Rat(1, 3)))
    base = add(mul(x, y, W, O0p), sc(mul(pw(x, 3), F), Rat(1, 3)), sc(mul(pw(y, 3), G), Rat(-1, 3)))
    return all(
        mean(sc(add(base, sc(mul(W, x, y, P), kk)), -2)) == sc(XY, Rat(5, 16)) for kk in (1, Rat(-9, 2), Rat(7, 5), 100)
    )


@theorem
def h24_sum_matches_lambda():
    """0 + w^2/32 + 15(1 - 3 nu)/32 + 10 nu/32 = (15 - 35 nu + w^2)/32 (consistency with note 183 (5))."""
    ww = var("ww")
    lhs = add(sc(ww, Rat(1, 32)), sc(sub(const(1), mul(const(3), nu)), Rat(15, 32)), sc(nu, Rat(10, 32)))
    return same(lhs, sc(add(const(15), sc(nu, -35), ww), Rat(1, 32)))


@theorem
def two_numbers_near_each_other_have_squares_near_each_other():
    """R1' (b): |a1 - a0| <= h and 0 <= a0, a1 <= top give |a1^2 - a0^2| <= 2 top h."""
    a0, a1, h, top = unknown("a0"), unknown("a1"), unknown("h"), unknown("top")
    with given(
        a0 >= 0,
        a1 >= 0,
        a0 <= top,
        a1 <= top,
        h >= 0,
        a1 - a0 <= h,
        a0 - a1 <= h,
        example=[a0 == 1, a1 == 1, h == 0, top == 1],
    ):
        return show(
            a1**2 - a0**2 <= 2 * top * h, using=[(a1 - a0) * (a1 + a0) <= h * (a1 + a0)]
        ) and show(a0**2 - a1**2 <= 2 * top * h, using=[(a0 - a1) * (a1 + a0) <= h * (a1 + a0)])


@theorem
def the_change_of_s_squared_splits_into_i_and_e():
    """R1' (b): S^2 = I^2 (1 - e^2) at both ends gives S1^2 - S0^2 = (I1^2 - I0^2)(1 - e1^2)
    - I0^2 (e1^2 - e0^2); with |I1^2 - I0^2| <= ai, |e1^2 - e0^2| <= ae, 0 <= 1 - e1^2 <= 1 and
    I0^2 <= 9/4 it is at most ai + (9/4) ae in size."""
    names = ("S0", "S1", "I0", "I1", "e0", "e1", "ai", "ae")
    s0, s1, i0, i1, e0, e1, ai, ae = (unknown(n) for n in names)
    one = [s0 == 1, s1 == 1, i0 == 1, i1 == 1, e0 == 0, e1 == 0, ai == 0, ae == 0]
    with given(s0**2 == i0**2 * (1 - e0**2), s1**2 == i1**2 * (1 - e1**2), example=one):
        split = show(s1**2 - s0**2 == (i1**2 - i0**2) * (1 - e1**2) - i0**2 * (e1**2 - e0**2))
    da, de, f, g, dd = unknown("dA"), unknown("dE"), unknown("f"), unknown("g"), unknown("dS2")
    zero = [da == 0, de == 0, ai == 0, ae == 0, f == 1, g == 1, dd == 0]
    with given(
        da <= ai,
        -da <= ai,
        de <= ae,
        -de <= ae,
        f >= 0,
        f <= 1,
        g >= 0,
        g <= exact("9/4"),
        dd == da * f - g * de,
        example=zero,
    ):
        bound = ai + exact("9/4") * ae
        up = show(dd <= bound, using=[da * f <= ai, -g * de <= exact("9/4") * ae])
        down = show(-dd <= bound, using=[-da * f <= ai, g * de <= exact("9/4") * ae])
    return split and up and down


@theorem
def a_root_moves_less_than_its_square_when_the_sum_is_at_least_one():
    """R1' (b): S0, S1 >= 0, S0 + S1 >= 1 and |S1^2 - S0^2| <= b give |S1 - S0| <= b."""
    s0, s1, b = unknown("S0"), unknown("S1"), unknown("b")
    with given(
        s0 >= 0,
        s1 >= 0,
        s0 + s1 >= 1,
        s1**2 - s0**2 <= b,
        s0**2 - s1**2 <= b,
        example=[s0 == 1, s1 == 1, b == 0],
    ):
        return show(s1 - s0 <= b, using=[(s1 - s0) * (s1 + s0) <= b]) and show(
            s0 - s1 <= b, using=[(s0 - s1) * (s1 + s0) <= b]
        )


@theorem
def c_over_rho_h_is_order_p_squared():
    """R2' (c): C = c S + (S^2 - 1)/(2 rho H) with |c| <= cc p, 0 <= S <= 3/2, |S^2 - 1| <= s2
    and 2 p H >= k > 0 (k = sqrt K) give |C/(rho H)| <= (3 cc/(rho k) + 2 s2/(rho^2 k^2)) p^2."""
    names = ("C", "c", "S", "rho", "H", "p", "k", "cc", "s2")
    cbig, c, s, rho, h, p, k, cc, s2 = (unknown(n) for n in names)
    one = [cbig == 0, c == 0, s == 1, rho == 1, h == 1, p == 1, k == 1, cc == 0, s2 == 0]
    with given(rho > 0, h > 0, p > 0, k > 0, cc >= 0, s2 >= 0, example=one):
        a = 3 * cc * p**2 / (rho * k)
        b = 2 * s2 * p**2 / (rho**2 * k**2)
        hinv = [1 / h <= 2 * p / k]
        hinv2 = [1 / h**2 <= 4 * p**2 / k**2]
        with given(
            c <= cc * p,
            -c <= cc * p,
            s >= 0,
            s <= exact("3/2"),
            s**2 - 1 <= s2,
            1 - s**2 <= s2,
            2 * p * h >= k,
            cbig == c * s + (s**2 - 1) / (2 * rho * h),
            example=one,
        ):
            inv = show(1 / h <= 2 * p / k)
            first = show(c * s / (rho * h) <= a, using=[c * s <= 3 * cc * p / 2, *hinv]) and show(
                -c * s / (rho * h) <= a, using=[-c * s <= 3 * cc * p / 2, *hinv]
            )
            second = show((s**2 - 1) / (2 * rho**2 * h**2) <= b, using=hinv2) and show(
                (1 - s**2) / (2 * rho**2 * h**2) <= b, using=hinv2
            )
            split = cbig / (rho * h) == c * s / (rho * h) + (s**2 - 1) / (2 * rho**2 * h**2)
            whole = (
                show(split)
                and show(
                    cbig / (rho * h) <= a + b,
                    using=[split, c * s / (rho * h) <= a, (s**2 - 1) / (2 * rho**2 * h**2) <= b],
                )
                and show(
                    -cbig / (rho * h) <= a + b,
                    using=[split, -c * s / (rho * h) <= a, (1 - s**2) / (2 * rho**2 * h**2) <= b],
                )
            )
            return inv and first and second and whole


@theorem
def a_number_near_one_has_its_square_near_one():
    """R2' (c): |q - 1| <= eta <= 1 gives |q^2 - 1| <= 3 eta (q = p H/sqrt K, q^2 = p^2 Q)."""
    q, eta = unknown("q"), unknown("eta")
    with given(eta >= 0, eta <= 1, q - 1 <= eta, 1 - q <= eta, example=[q == 1, eta == 0]):
        return show(q**2 - 1 <= 3 * eta, using=[(q - 1) * (q + 1) <= eta * (q + 1)]) and show(
            1 - q**2 <= 3 * eta, using=[(1 - q) * (q + 1) <= eta * (q + 1)]
        )


@theorem
def r1_r2_the_normal_form_and_the_band_sizes():
    """R1, R2 (leaves H21, H22), narrowed since 2026-12-18 to |s| along a circuit: the normal
    form with I, |L| fixed and the force grad <Psi>/rho to relative p^6 (h22-spin's J1, H21), |s|
    moving O(p^7) per circuit, the band sizes 1 + O(p^2), c = sigma p + O(p^2) (h22-spin's J5),
    and the parts at relative p^4 that belong to H24 (h22-spin's J3, h24-slow's completeness).
    The calls rest on named sorries the tree lists already; the readings are R1', R2' (a) to (e)
    of the module docstring."""
    return (
        _h22_spin.j1_the_normal_form_of_note_183_is_h21()
        and _h332.j1_the_remainder_moves_c_phi_and_i_by_p_to_the_n_per_circuit()
        and _h22_avg.the_lemma_h22_rows_one_and_two()
        and two_numbers_near_each_other_have_squares_near_each_other()
        and the_change_of_s_squared_splits_into_i_and_e()
        and a_root_moves_less_than_its_square_when_the_sum_is_at_least_one()
        and _h22_spin.j2_the_scale_errors_are_relative_order_p_squared()
        and a_number_near_one_has_its_square_near_one()
        and _h332.the_inner_spin_is_one_up_to_order_p_squared()
        and _h332.C_equals_c_times_s_plus_a_small_term()
        and c_over_rho_h_is_order_p_squared()
        and _h23_drift.the_tilt_costs_relative_c_and_c_squared()
        and _h22_spin.j5_c_is_sigma_p_up_to_order_p_squared()
        and _h22_spin.j3_the_inner_mean_and_the_relative_p4_terms()
        and _h24_slow.the_three_means_are_zero_and_the_two_stated_multiples()
        and _h24_slow.no_other_secular_term_of_relative_order_p4_enters()
        and sorry(
            "R1 (|s| along a circuit): |s| = I sqrt(1 - |b|^2) moves by O(p^7) between any two"
            " points of one circuit, as section 3, step 1 uses (note 183 section 3, read); between"
            " consecutive sections it is checked (R1' (b))"
        )
    )


@theorem
def h23_torque_value():
    """The circle mean of (3) is nu p^4 5 X Y / 16 + O(p^5).

    Shown: (3) and its rates follow from the Hamiltonian of note 95 (sections 1-3 above), the
    scale factors drop out by the running-integral identity, and the circle mean is 5/16.
    Not shown here: the order bookkeeping R4, which is a hand proof in the note. The inputs R1,
    R2 from the normal form and the band (leaves H21, H22) are called since 2026-12-18, all but
    |s| along a circuit, a narrower sorry in `r1_r2_the_normal_form_and_the_band_sizes`.
    """
    return (
        the_quadrupole_of_psi_has_coefficient_gamma()
        and the_ring_mean_of_the_quadrupole()
        and ring_mean_over_rho_is_the_k_nu_potential()
        and the_quadrupole_acceleration()
        and kepler_part_keeps_the_eccentricity_vector()
        and osculating_velocity_and_radius()
        and in_plane_eccentricity_rate_ignores_the_normal_force()
        and the_inertial_eccentricity_rate_is_f_and_g()
        and the_spin_rate_of_note_183()
        and the_frame_rate_is_nu_p4_o0()
        and c_and_the_cosine()
        and the_torque_factor_three()
        and f_and_g_of_note_183_are_the_derived_rates()
        and the_frozen_torque_has_zero_circle_mean()
        and the_means_of_f_and_g_vanish()
        and equation_four_by_parts()
        and equation_four_without_parts()
        and a_function_times_its_running_integral_has_mean_half_its_mean_squared()
        and r1_r2_the_normal_form_and_the_band_sizes()
        and sorry(
            "R4: the order bookkeeping of the note, section 3 (Taylor in H to second order, remainders "
            "O(p^5) in the mean) - a hand proof, not checked by a program"
        )
    )
