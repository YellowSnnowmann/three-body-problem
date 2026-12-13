"""H21: the order counts of the normal form (1) of note 183, checked on a toy model in exact arithmetic.

What this program checks. A model with the same shape as note 183 section 1: an inner angle lam with
action I and H0 = I (so the circle action has period 2 pi and omega = 1), outer variables y, eta with
bracket {y, eta} = 1, a slow outer term of weight 3 (B = eta^2/2 + y^2, standing for rho B) and an
interaction of weights 6 and 7 (u6, u7: trigonometric polynomials in lam of mode at most 2, polynomial in
I, y, eta). The generators of the Lie-series scheme are built from the primitive in lam, one weight at a
time. The program checks, in exact Gaussian rationals:

  * the homological equation is solved at every step (the oscillatory part of the weight vanishes);
  * a bracket of a zero-mean generator with the outer term B has zero mean;
  * after all steps below weight 12 the only mean terms are B, mean(u6) and mean(u7);
  * at weight 12 the mean is generally not zero, so the order 12 is sharp;
  * the generators have no mean.

What it does not check, and names by sorry: the analytic estimates (Cauchy, domain loss, C^m remainder),
that the Kepler circle action of note 52 has the properties of the toy, the regular longitude at the
circular orbit, and the weights of the real Psi. No outside source is used.

A function is a dict {weight: poly}; a poly is a dict {(k, i, a, b): (re, im)} meaning
c exp(i k lam) I^i y^a eta^b. Coefficients are exact Gaussian rationals.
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


def pbr(f, g):
    """{f, g} = f_lam g_I - f_I g_lam + f_y g_eta - f_eta g_y."""
    return padd(
        pmul(d_lam(f), d_var(g, 1)),
        pscale(pmul(d_var(f, 1), d_lam(g)), -1),
        pmul(d_var(f, 2), d_var(g, 3)),
        pscale(pmul(d_var(f, 3), d_var(g, 2)), -1),
    )


def mean(p):
    return {m: c for m, c in p.items() if m[0] == 0}


def osc(p):
    return {m: c for m, c in p.items() if m[0] != 0}


def primitive_lam(p):
    """The zero-mean primitive of an oscillatory poly in lam."""
    return {m: cdiv_ik(c, m[0]) for m, c in p.items() if m[0] != 0}


def fadd(*fs):
    out = {}
    for f in fs:
        for w, p in f.items():
            out[w] = padd(out.get(w, {}), p)
    return {w: p for w, p in out.items() if p}


def fbr(f, g, top):
    """Bracket of weighted functions, weights add, truncated below weight `top`."""
    out = {}
    for w1, p in f.items():
        for w2, q in g.items():
            if w1 + w2 < top:
                out[w1 + w2] = padd(out.get(w1 + w2, {}), pbr(p, q))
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


def run(top):
    """Run the scheme up to (not including) weight `top`; return the final H and a log."""
    I = {(0, 1, 0, 0): (Rat(1), Rat(0))}
    cos1 = {(1, 0, 0, 0): (Rat(1, 2), Rat(0)), (-1, 0, 0, 0): (Rat(1, 2), Rat(0))}
    sin2 = {(2, 0, 0, 0): (Rat(0), Rat(-1, 2)), (-2, 0, 0, 0): (Rat(0), Rat(1, 2))}
    one = {(0, 0, 0, 0): (Rat(1), Rat(0))}
    y = {(0, 0, 1, 0): (Rat(1), Rat(0))}
    eta = {(0, 0, 0, 1): (Rat(1), Rat(0))}
    I_ = {(0, 1, 0, 0): (Rat(1), Rat(0))}
    B = padd(pscale(pmul(eta, eta), Rat(1, 2)), pmul(y, y))
    u6 = padd(one, pmul(pmul(cos1, cos1), y), pmul(sin2, pmul(I_, eta)), pmul(cos1, pmul(y, eta)))
    u7 = padd(pmul(sin2, y), pmul(cos1, pmul(I_, I_)), pmul(one, eta))
    h = {0: I, 3: B, 6: u6, 7: u7}
    log = {"gens": {}, "bracket_means": []}
    for w in range(6, top):
        z = osc(h.get(w, {}))
        g = {w: primitive_lam(z)}
        log["gens"][w] = g[w]
        # the weight-3 outer term against the generator, before the step
        b3 = pbr(B, g[w]) if g[w] else {}
        log["bracket_means"].append(mean(b3))
        h = lie(h, g, top)
    return h, log, (mean(u6), mean(u7), B)


H14, LOG14, (M6, M7, BB) = run(14)
H12, LOG12, _ = run(12)


@theorem
def every_weight_below_twelve_is_free_of_the_angle_except_b_and_the_two_means():
    """After the steps below weight 12 the angle appears only through nothing: weights 1 to 11 are B, mean u6, mean u7."""
    for w, p in H12.items():
        if w == 0:
            if p != {(0, 1, 0, 0): (Rat(1), Rat(0))}:
                return False
        elif osc(p):
            return False
    return (
        H12.get(3) == BB
        and H12.get(6) == M6
        and H12.get(7) == M7
        and all(w in (0, 3, 6, 7) for w in H12)
    )


@theorem
def the_bracket_of_a_zero_mean_generator_with_the_outer_term_has_zero_mean():
    """mean {B, G} = 0 when G has zero mean in the angle, because B does not see the angle."""
    return all(m == {} for m in LOG14["bracket_means"]) and all(
        mean(g) == {} for g in LOG14["gens"].values()
    )


@theorem
def the_first_mean_correction_is_at_weight_twelve_and_is_not_zero():
    """Run to weight 14: weights 8 to 11 stay empty, weight 12 carries a nonzero mean, and it is the first."""
    first = [w for w in sorted(H14) if w not in (0, 3, 6, 7)]
    return first != [] and first[0] == 12 and mean(H14[12]) != {}


@theorem
def h21_order_counts():
    """The order counts of note 183 section 1 hold on the toy: first mean correction at 12, none before."""
    return (
        every_weight_below_twelve_is_free_of_the_angle_except_b_and_the_two_means()
        and the_bracket_of_a_zero_mean_generator_with_the_outer_term_has_zero_mean()
        and the_first_mean_correction_is_at_weight_twelve_and_is_not_zero()
        and sorry(
            "Cauchy estimate for the finitely many Lie steps on nested complex tubes (about n steps, each "
            "losing a fixed fraction of the width): the sup norm of each generator is at most M_a times the "
            "norm of the oscillatory part with no loss, a time-one map exists on the next tube once "
            "K ||G|| <= loss, and the truncated Lie series differs from the time-one pullback by weight n"
        )
        and sorry(
            "the real system has the toy shape: omega = I^-3 analytic, the regular Kepler circle action of "
            "note 52 on the whole near-circular domain including e = 0, Psi analytic with weight >= 6 in the "
            "scaled outer variables, outer Poisson factor p/rho = O(1), and rho B of field size p^3"
        )
    )


@theorem
def the_total_spin_is_kept_exactly():
    """L is conserved by every step because every generator commutes with L."""
    return sorry(
        "every generator is rotation invariant (the circle action of note 52 commutes with simultaneous "
        "rotation, so the primitive of an invariant function is invariant), hence {G, L} = 0 and L o Phi = L; "
        "also p, a function of |L|, is a constant for every bracket of invariant functions"
    )
