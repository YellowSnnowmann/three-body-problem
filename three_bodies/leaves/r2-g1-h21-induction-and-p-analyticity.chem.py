"""r2 G1 H21: the induction (I_s) => (I_{s+1}) with p as a holomorphic parameter, on a toy, exact.

What this program checks. A toy with the same shape as the real system, in which a function is a
polynomial in p (here the "weight" is the power of p, and a polynomial is trivially holomorphic in p
through p = 0). Inner angle lam and action I with H0 = I (omega = 1), outer pair y, eta. The Poisson
bracket is the inner part plus the outer part times p (the real factor is p/rho, rho = 1 here), so a
bracket of weights a and b has inner part at weight a+b and outer part at weight a+b+1. The outer term
is rho B = p^2 (eta^2/2 + y^2). The interaction is Psi = p^6 u6 + p^7 u7 + p^9 u9 with u_k
trigonometric in lam.

Each step takes G_s = primitive of the WHOLE oscillatory part of the current energy (not only its
lowest weight), as in the lemma, and pulls the energy back by exp(ad G_s). It checks, at every step
s = 6 .. N-1, that

  * before the step the oscillatory part has no term of weight below s (Z_s = p^s Z~_s);
  * the generator has weight >= s and zero mean;
  * the mean of {rho B, G_s} is zero;
  * after the step the oscillatory part has no term of weight below s+3 (so Z_{s+1} has weight s+1,
    even s+3);
  * the mean part has terms only at weights 0, 2, 6, 7, 9 (Psibar, rho B, H0) and from 12 up (M_s);
  * the inequalities of the count hold for every s from 6 to 300 and the first one fails at s = 5.

What it does not check, and names by sorry: Cauchy estimates and the shrinking of the disc P, the
real shape of the data (D1 to D3 of the .md), the Schwarz division as a theorem of analysis, the real
structure. The program works in finite weights, so it sees only the formal power series in p, which
is the part of the claim that is algebra.
"""

from fractions import Fraction as Rat

from chemlean import *

ZERO = (Rat(0), Rat(0))


def cadd(u, v):
    return (u[0] + v[0], u[1] + v[1])


def cmul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def cscale(u, s):
    return (u[0] * s, u[1] * s)


def cdiv_ik(u, k):
    """u / (i k) = -i u / k."""
    return (u[1] / k, -u[0] / k)


def padd(*ps):
    out = {}
    for p in ps:
        for m, c in p.items():
            out[m] = cadd(out.get(m, ZERO), c)
    return {m: c for m, c in out.items() if c != ZERO}


def pscale(p, s):
    return {m: cscale(c, Rat(s)) for m, c in p.items() if Rat(s) != 0}


def d_lam(p):
    out = {}
    for (k, i, a, b), c in p.items():
        if k:
            out[(k, i, a, b)] = cmul((Rat(0), Rat(k)), c)
    return out


def d_var(p, pos):
    """Derivative in I (pos 1), y (pos 2) or eta (pos 3)."""
    out = {}
    for m, c in p.items():
        n = m[pos]
        if n:
            mm = list(m)
            mm[pos] -= 1
            out[tuple(mm)] = cadd(out.get(tuple(mm), ZERO), cscale(c, Rat(n)))
    return out


def pmul(p, q):
    out = {}
    for (k1, i1, a1, b1), c1 in p.items():
        for (k2, i2, a2, b2), c2 in q.items():
            m = (k1 + k2, i1 + i2, a1 + a2, b1 + b2)
            out[m] = cadd(out.get(m, ZERO), cmul(c1, c2))
    return {m: c for m, c in out.items() if c != ZERO}



def pbr_parts(f, g):
    """Inner part and outer part of {f, g} separately (the outer part carries one more power of p)."""
    inner = padd(
        pmul(d_lam(f), d_var(g, 1)),
        pscale(pmul(d_var(f, 1), d_lam(g)), -1),
    )
    outer = padd(
        pmul(d_var(f, 2), d_var(g, 3)),
        pscale(pmul(d_var(f, 3), d_var(g, 2)), -1),
    )
    return inner, outer


def mean(p):
    return {m: c for m, c in p.items() if m[0] == 0}


def osc(p):
    return {m: c for m, c in p.items() if m[0] != 0}


def primitive_lam(p):
    return {m: cdiv_ik(c, m[0]) for m, c in p.items() if m[0] != 0}


def fadd(*fs):
    out = {}
    for f in fs:
        for w, p in f.items():
            out[w] = padd(out.get(w, {}), p)
    return {w: p for w, p in out.items() if p}


def fbr(f, g, top):
    """Bracket of p-graded functions: inner part at a+b, outer part at a+b+1, truncated below `top`."""
    out = {}
    for w1, p in f.items():
        for w2, q in g.items():
            inner, outer = pbr_parts(p, q)
            if w1 + w2 < top:
                out[w1 + w2] = padd(out.get(w1 + w2, {}), inner)
            if w1 + w2 + 1 < top:
                out[w1 + w2 + 1] = padd(out.get(w1 + w2 + 1, {}), outer)
    return {w: p for w, p in out.items() if p}


def fscale(f, s):
    return {w: pscale(p, s) for w, p in f.items() if pscale(p, s)}


def lie(h, g, top):
    """exp(ad_g) h with ad_g F = {F, g}, below weight top."""
    out = dict(h)
    term = h
    j = 0
    while term:
        j += 1
        term = fscale(fbr(term, g, top), Rat(1, j))
        out = fadd(out, term)
        if j > top:
            break
    return out


def fosc(h):
    return {w: osc(p) for w, p in h.items() if osc(p)}


def fmean(h):
    return {w: mean(p) for w, p in h.items() if mean(p)}


def fchi(z):
    return {w: primitive_lam(p) for w, p in z.items() if primitive_lam(p)}


def fbr_total(f, g, top):
    return fbr(f, g, top)


def build():
    one = {(0, 0, 0, 0): (Rat(1), Rat(0))}
    I = {(0, 1, 0, 0): (Rat(1), Rat(0))}
    cos1 = {(1, 0, 0, 0): (Rat(1, 2), Rat(0)), (-1, 0, 0, 0): (Rat(1, 2), Rat(0))}
    sin2 = {(2, 0, 0, 0): (Rat(0), Rat(-1, 2)), (-2, 0, 0, 0): (Rat(0), Rat(1, 2))}
    y = {(0, 0, 1, 0): (Rat(1), Rat(0))}
    eta = {(0, 0, 0, 1): (Rat(1), Rat(0))}
    B = padd(pscale(pmul(eta, eta), Rat(1, 2)), pmul(y, y))
    u6 = padd(one, pmul(pmul(cos1, cos1), y), pmul(sin2, pmul(I, eta)), pmul(cos1, pmul(y, eta)))
    u7 = padd(pmul(sin2, y), pmul(cos1, pmul(I, I)), pmul(one, eta))
    u9 = padd(pmul(cos1, pmul(eta, eta)), pmul(sin2, pmul(I, y)), one)
    return I, B, u6, u7, u9


def run(top):
    """Steps s = 6 .. top-1 on the total oscillatory part. Returns the final energy and a log."""
    I, B, u6, u7, u9 = build()
    # E = H0 + rho B - Psi, with rho B = p^2 B (weight 2) and Psi = p^6 u6 + p^7 u7 + p^9 u9
    h = {0: I, 2: B, 6: pscale(u6, -1), 7: pscale(u7, -1), 9: pscale(u9, -1)}
    log = []
    for s in range(6, top):
        z = fosc({w: p for w, p in h.items() if w > 0})
        before_min = min(z) if z else None
        gen = fchi(z)
        gen_min = min(gen) if gen else None
        gen_mean = fmean(gen)
        # {rho B, G}: rho B is the weight 2 term only
        bg = fbr({2: B}, gen, top)
        bg_mean = fmean(bg)
        h = lie(h, gen, top)
        z2 = fosc({w: p for w, p in h.items() if w > 0})
        after_min = min(z2) if z2 else None
        mean_weights = sorted(w for w in fmean(h))
        log.append((s, before_min, gen_min, gen_mean, bg_mean, after_min, mean_weights))
    return h, log


N = 18
HN, LOG = run(N)


@theorem
def the_oscillatory_part_before_step_s_has_weight_at_least_s():
    """(I_s), the Z_s half: the oscillatory part of the energy has no term below weight s."""
    return all(b is None or b >= s for (s, b, *_r) in LOG)


@theorem
def the_generator_has_weight_s_and_no_mean():
    """G_s = chi(Z_s) has weight >= s and zero mean at every step."""
    return all((g is None or g >= s) and gm == {} for (s, _b, g, gm, *_r) in LOG)


@theorem
def the_bracket_with_the_outer_term_has_no_mean():
    """A {rho B, G_s} = 0: the mean of the bracket of rho B with the generator is zero."""
    return all(bm == {} for (_s, _b, _g, _gm, bm, *_r) in LOG)


@theorem
def the_oscillatory_part_after_step_s_has_weight_at_least_s_plus_3():
    """Z_{s+1} has weight s+3 (from {rho B, G_s}), more than the s+1 that (I_{s+1}) asks."""
    return all(a is None or a >= s + 3 for (s, _b, _g, _gm, _bm, a, _mw) in LOG)


@theorem
def the_mean_part_is_h0_rhoB_psibar_and_then_weight_twelve_and_up():
    """(I_s), the M_s half: mean terms only at weights 0, 2 (H0, rho B), 6, 7, 9 (Psibar) and >= 12."""
    allowed = {0, 2, 6, 7, 9}
    return all(all(w in allowed or w >= 12 for w in mw) for (*_x, mw) in LOG) and any(
        w >= 12 for w in fmean(HN)
    )


def counts(s):
    """The five exponent inequalities of the Lie step, each against the target weight s+6."""
    return (
        s + s >= s + 6,  # Z_s with one G_s, and H0 with two
        6 + s >= s + 6,  # Psibar with one G_s
        12 + s >= s + 6,  # M_s with one G_s
        (s + 3) + s >= s + 6,  # rho B with two G_s
        s + 6 >= 12,  # rest has weight 12 or more, so A(rest) joins M
    )


@theorem
def the_exponent_counts_hold_from_six_and_the_first_fails_at_five():
    """All five counts hold for s = 6 .. 300; the one that needs s >= 6 fails at s = 5."""
    return (
        all(all(counts(s)) for s in range(6, 301))
        and counts(5)[0] is False
        and counts(5)[4] is False
        and all((s + 3) >= s + 1 for s in range(6, 301))
    )


@theorem
def h21_induction_algebra():
    """The algebra of the induction holds on the toy; the analysis is named below."""
    return (
        the_oscillatory_part_before_step_s_has_weight_at_least_s()
        and the_generator_has_weight_s_and_no_mean()
        and the_bracket_with_the_outer_term_has_no_mean()
        and the_oscillatory_part_after_step_s_has_weight_at_least_s_plus_3()
        and the_mean_part_is_h0_rhoB_psibar_and_then_weight_twelve_and_up()
        and the_exponent_counts_hold_from_six_and_the_first_fails_at_five()
        and sorry(
            "Cauchy estimates with the disc shrinking: at step s the time-one map of G_s = p^s G~ exists "
            "from T_{sigma-(s-5)delta} to the next tube when C_s |p|^s / delta <= delta/2, with C_s fixed "
            "by the bounds of step s-1, so the radius p*_{s+1} <= p*_s is chosen after C_s is known; and "
            "each Lie remainder is bounded by C |p|^(s+6) for every complex p in P"
        )
        and sorry(
            "Schwarz division: a bounded holomorphic F on T x P with |F| <= C |p|^w equals p^w F~ with "
            "F~ bounded by C and holomorphic jointly in (z, p) (Riemann extension across p = 0); "
            "equivalently a bounded F whose Taylor jet in p vanishes to order w satisfies |F| <= C (|p|/p*)^w"
        )
        and sorry(
            "the data D1 to D3 of the .md: Psi = p^6 psibar-type holomorphic in (z, p) on T_sigma x P0, "
            "rho B = p^2 rho J'(Y', V'), the circle action g_s of H0 is p-free, symplectic for every "
            "bracket {,}_p, commutes with rotation, with omega = I^-3 bounded away from 0 on the tube"
        )
    )
