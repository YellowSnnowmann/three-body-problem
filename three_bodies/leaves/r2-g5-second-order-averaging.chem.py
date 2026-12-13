"""R2-G5: second order averaging of H21 is O(p^12), and its share of D0 C is O(p^6).

What this program checks, in exact arithmetic.

Part A, the order counts on the toy of the H21 leaf (inner angle lam, action I, H0 = I, outer pair
(y, eta) with bracket 1, outer term B of weight 3, interaction u6 of weight 6 only). The interaction is
scaled by s = 1, 2, 3 and the means of the Lie-series scheme are split into their parts of degree 1, 2, 3
in s (the degree in the interaction). Checked:

  * degree 1: the mean is mean(u6) at weight 6 and nothing at any other weight up to 18. So the outer term
    adds no mean at first order in the interaction, to every order in the weight 3 of B;
  * degree 2: no mean below weight 12; the weight 12 mean is (1/2) mean{Z6, G6}, the inner part of which
    is -(1/2) d/dI mean(Z6^2); the weight 15 mean is reported (it is the first place where B enters);
  * degree 3: no mean below weight 18.

Part B, the bound chain. The explicit constants of section 4 of the leaf are assembled in exact rationals
and tested on a grid: under r <= 1/8 and t <= 1/8 the sum of all terms of N is at most twice its leading
part. Also the exponent count 12 - 3 - 3 = 6 < 5 + 1.

What it does not check, and names by sorry: that the real system has the shape of the hypotheses Q1 to Q7
(weights of Psi, the circle action on a complex tube, p-free bracket constants), the rate facts read from
note 183, and the shift of the section time. No outside source is used. A float is never used.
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


def pbr_inner(f, g):
    return padd(pmul(d_lam(f), d_var(g, 1)), pscale(pmul(d_var(f, 1), d_lam(g)), -1))


def pbr(f, g):
    """{f, g} = f_lam g_I - f_I g_lam + f_y g_eta - f_eta g_y."""
    return padd(
        pbr_inner(f, g),
        pmul(d_var(f, 2), d_var(g, 3)),
        pscale(pmul(d_var(f, 3), d_var(g, 2)), -1),
    )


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


ONE = (Rat(1), Rat(0))
cos1 = {(1, 0, 0, 0): (Rat(1, 2), Rat(0)), (-1, 0, 0, 0): (Rat(1, 2), Rat(0))}
sin2 = {(2, 0, 0, 0): (Rat(0), Rat(-1, 2)), (-2, 0, 0, 0): (Rat(0), Rat(1, 2))}
one = {(0, 0, 0, 0): ONE}
y_ = {(0, 0, 1, 0): ONE}
eta_ = {(0, 0, 0, 1): ONE}
I_ = {(0, 1, 0, 0): ONE}
B_ = padd(pscale(pmul(eta_, eta_), Rat(1, 2)), pmul(y_, y_))
U6 = padd(one, pmul(pmul(cos1, cos1), y_), pmul(sin2, pmul(I_, eta_)), pmul(cos1, pmul(y_, eta_)))


def run(top, s):
    """The scheme of the H21 leaf below weight `top`, with the interaction u6 scaled by s."""
    h = {0: I_, 3: B_, 6: pscale(U6, s)}
    gens = {}
    for w in range(6, top):
        z = osc(h.get(w, {}))
        g = {w: primitive_lam(z)}
        gens[w] = (z, g[w])
        h = lie(h, g, top)
    return h, gens


TOP = 19
RUNS = {s: run(TOP, s) for s in (1, 2, 3)}


def degree_part(w, k):
    """The part of degree k in s of the mean at weight w, from runs at s = 1, 2, 3."""
    keys = set()
    f = {}
    for s in (1, 2, 3):
        pm = mean(RUNS[s][0].get(w, {}))
        f[s] = pm
        keys |= set(pm)
    out = {}
    for m in keys:
        f1, f2, f3 = (f[s].get(m, ZERO) for s in (1, 2, 3))
        m3 = tuple(x / 6 for x in (f3[0] - 3 * f2[0] + 3 * f1[0], f3[1] - 3 * f2[1] + 3 * f1[1]))
        m2 = tuple(x / 2 for x in (-f3[0] + 4 * f2[0] - 5 * f1[0], -f3[1] + 4 * f2[1] - 5 * f1[1]))
        m1 = (f1[0] - m2[0] - m3[0], f1[1] - m2[1] - m3[1])
        c = {1: m1, 2: m2, 3: m3}[k]
        if c != ZERO:
            out[m] = c
    return out


@theorem
def first_order_mean_is_the_plain_mean_to_every_weight():
    """Degree 1 in the interaction: the mean is mean(u6) at weight 6 and zero at weights 7 to 18."""
    return degree_part(6, 1) == mean(U6) and all(degree_part(w, 1) == {} for w in range(7, TOP))


@theorem
def second_order_mean_starts_at_weight_twelve_and_is_not_zero():
    """Degree 2: no mean at weights 6 to 11, and a nonzero mean at weight 12."""
    return all(degree_part(w, 2) == {} for w in range(6, 12)) and degree_part(12, 2) != {}


@theorem
def third_order_mean_starts_at_weight_eighteen():
    """Degree 3: no mean at weights below 18."""
    return all(degree_part(w, 3) == {} for w in range(6, 18))


@theorem
def the_weight_twelve_mean_is_half_the_mean_of_z_g_bracket():
    """The mean at weight 12 is (1/2) mean{Z6, G6}, as the term -1/2 {Psi_osc, G} of the leaf says."""
    z6, g6 = RUNS[1][1][6]
    return degree_part(12, 2) == pscale(mean(pbr(z6, g6)), Rat(1, 2))


@theorem
def the_inner_part_of_that_mean_is_a_derivative_of_the_mean_square():
    """mean{Z, G}_inner = -d/dI mean(Z^2), where G is the zero-mean primitive of Z."""
    z6, g6 = RUNS[1][1][6]
    lhs = mean(pbr_inner(z6, g6))
    rhs = pscale(d_var(mean(pmul(z6, z6)), 1), -1)
    return lhs == rhs


@theorem
def first_order_generators_have_no_mean_and_bracket_with_b_has_none():
    """Every generator has zero mean, and {B, G} has zero mean (the reason for the first order count)."""
    return all(mean(RUNS[1][1][w][1]) == {} for w in RUNS[1][1]) and all(
        mean(pbr(B_, RUNS[1][1][w][1])) == {} for w in RUNS[1][1]
    )


@main
def report():
    print("weight 15 mean of degree 2 (first place where B enters the second order):")
    print("  terms:", len(degree_part(15, 2)))
    print("weight 12 mean of degree 2, terms:", len(degree_part(12, 2)))


# Part B. The bound chain of section 4 of the leaf.


def chain(a, b, kappa, M, delta, p):
    """Upper bounds, as in the leaf: returns (r, t, leading, total) for |N| on the tube T0 - 6 delta."""
    A = a * p**6
    beta = b * p**3
    g = 2 * M * A
    r = kappa * g / delta**2
    t = 2 * M * beta / delta
    f9 = A * t
    gp = M * f9
    rp = kappa * gp / delta**2
    s2 = r * A
    sigma = 2 * A + f9 + s2
    K = s2 + Rat(1, 2) * kappa * sigma * g / delta**2
    sp = f9 + (beta / delta) * gp + rp * A + rp * f9 + rp * K
    total = K + (beta / delta) * gp + rp * A + rp * f9 + rp * K + Rat(1, 2) * rp * sp
    leading = A * (2 * r + t * t / 2)
    return r, t, leading, total


def c_n(a, b, kappa, M, delta):
    return (4 * kappa * M * a * a + 2 * M * M * a * b * b) / delta**2


@theorem
def leading_part_is_c_n_times_p_to_the_twelve():
    """A (2 r + t^2/2) equals C_N p^12 exactly."""
    for a in (Rat(1, 2), Rat(3)):
        for b in (Rat(1), Rat(5, 2)):
            for kappa in (Rat(1), Rat(6)):
                for M in (Rat(1), Rat(6)):
                    for delta in (Rat(1, 10), Rat(1, 2)):
                        for p in (Rat(1, 10), Rat(1, 30)):
                            r, t, lead, tot = chain(a, b, kappa, M, delta, p)
                            if lead != c_n(a, b, kappa, M, delta) * p**12:
                                return False
    return True


@theorem
def total_is_at_most_twice_the_leading_part_when_r_and_t_are_small():
    """Whenever r <= 1/8 and t <= 1/8 the total of all terms is at most 2 C_N p^12 (grid, exact)."""
    seen = 0
    for a in (Rat(1, 2), Rat(1), Rat(3), Rat(10)):
        for b in (Rat(1, 2), Rat(1), Rat(5, 2), Rat(10)):
            for kappa in (Rat(1), Rat(6), Rat(30)):
                for M in (Rat(1), Rat(6), Rat(7)):
                    for delta in (Rat(1, 20), Rat(1, 10), Rat(1, 2)):
                        for p in (Rat(1, 2), Rat(1, 5), Rat(1, 10), Rat(1, 30), Rat(1, 100)):
                            r, t, lead, tot = chain(a, b, kappa, M, delta, p)
                            if r <= Rat(1, 8) and t <= Rat(1, 8):
                                seen += 1
                                if tot > 2 * lead:
                                    return False
    return seen > 100


@theorem
def exponent_count_for_the_rate_of_c():
    """p^12 field, over the speed p^3 of chi, over the step p^3 of the section: p^6, one power below p^5."""
    return 12 - 3 - 3 == 6 and 6 > 5 and 12 - 3 - 3 - 4 == 2


@theorem
def second_order_averaging_in_d0_c():
    """The two checked parts together with the named sorries."""
    return (
        first_order_mean_is_the_plain_mean_to_every_weight()
        and second_order_mean_starts_at_weight_twelve_and_is_not_zero()
        and third_order_mean_starts_at_weight_eighteen()
        and the_weight_twelve_mean_is_half_the_mean_of_z_g_bracket()
        and the_inner_part_of_that_mean_is_a_derivative_of_the_mean_square()
        and first_order_generators_have_no_mean_and_bracket_with_b_has_none()
        and leading_part_is_c_n_times_p_to_the_twelve()
        and total_is_at_most_twice_the_leading_part_when_r_and_t_are_small()
        and exponent_count_for_the_rate_of_c()
        and sorry(
            "the real system satisfies hypotheses Q1 to Q7 of the leaf: Psi has sup norm at most a p^6 on an "
            "invariant complex tube, the Kepler circle action preserves each tube with primitive bound M and "
            "no loss of width, the bracket constant kappa and the rotation field constant kappa_theta do not "
            "depend on p, rho B has field at most b p^3, and the reduced field of H0 + rho B - <Psi> has "
            "Lipschitz constant at most l p^3 (this is J2, J3 of the H21 leaf, read and not rederived)"
        )
        and sorry(
            "the rate facts read from note 183: dH/dt = d_theta F / rho for a rotation invariant F, "
            "dchi/dt >= c_chi p^3, one circuit has chi length at most 3 pi, and |rho + C/H| <= 2 rho"
        )
        and sorry(
            "the section time shift: the crossing of theta = 0 moves by O(p^10) in chi because the weight 12 "
            "term changes d theta / d chi by O(p^10); this adds O(p^10) to D0 C. Hand argument in the leaf"
        )
    )
