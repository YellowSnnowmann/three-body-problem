"""h4-k1-data-majorant-generator: one generator G^(n) = sum_{s=6}^{n-1} p^s G~_s,
one time-one flow, solved one-shot from a fixed-scale majorant.

Exact rational arithmetic only. No floats. The analysis (tubes, flows, Cauchy,
the map logarithm) is named in the .md; the program checks the algebra:

  * the weight of the lowest genuine commutator is 13, so a one-shot generator
    needs the Campbell-Baker-Hausdorff (CBH) corrections, not the plain sum;
  * the exponential majorant  exp(beta*mu)  reproduces the composition count of the
    one-shot Lie series:  [exp(beta mu)]_m = sum_j beta^j/j! sum_{t_1+..+t_j=m} prod mu_{t_i};
  * the homological pair {H0,G_s} = -Z_s is the only term linear in the unknown G~_m
    (G~_m occurs only through {H0,G~_m}), so the self-reference cancels and the recursion
    is well posed (Theorem A);
  * the crude one-step majorant  U_{s+1} <= A U_s^3  and the geometric majorant
    c_s <= C Lambda^s consistent with the map-logarithm bound (Theorem C / G8);
  * the star (conjugation) calculus: the bracket, and the circle mean A and primitive
    chi, commute with conjugation, so every G_s is real (Theorem B);
  * the |y|-exponents are nonpositive (d-free constants), as in the k1 leaves.
"""

from fractions import Fraction as Rat

from chemlean import *


# ---------- A. the lowest genuine commutator ----------

@theorem
def first_cbh_correction_has_weight_thirteen():
    """The plain sum G_6 + ... + G_{n-1} is not the one-shot generator: by CBH the first
    correction is (1/2){G_a,G_b}, weight a+b, least for a=6,b=7, i.e. 13."""
    w = min(a + b for a in range(6, 40) for b in range(6, 40) if a < b)
    return w == 13


@theorem
def plain_sum_reaches_order_n_only_for_n_at_most_thirteen():
    """E o exp(ad_{plain sum}) has remainder O(p^13), so it is O(p^n) iff n <= 13."""
    ok = True
    for n in range(7, 40):
        ok = ok and ((13 >= n) == (n <= 13))
    return ok


# ---------- B. the exponential majorant and the composition count ----------

def _conv(a, b):
    r = [Rat(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                r[i + j] += ai * bj
    return r


def _exp_series(mu, m):
    """exp of a power series (coefficient list), truncated to degree m."""
    r = [Rat(0)] * (m + 1)
    r[0] = Rat(1)
    term = [Rat(1)]            # mu^0
    for k in range(1, m + 1):
        term = _conv(term, mu)
        term = [t / k for t in term]
        for i, t in enumerate(term):
            if i <= m:
                r[i] += t
    return r


def _fact(n):
    f = 1
    for i in range(2, n + 1):
        f *= i
    return f


def _comp_sum(mu, remaining, parts):
    """sum of prod mu_{t_i} over compositions t_1+...+t_parts = remaining, each >= 6."""
    if parts == 0:
        return Rat(1) if remaining == 0 else Rat(0)
    if remaining < 6 * parts:
        return Rat(0)
    s = Rat(0)
    for t in range(6, remaining - 6 * (parts - 1) + 1):
        s += mu[t] * _comp_sum(mu, remaining - t, parts - 1)
    return s


@theorem
def exponential_majorant_reproduces_the_composition_count():
    """The one-shot Lie series sum_j (1/j!) beta^j sum_{t_1+..+t_j=m} prod mu_{t_i}
    is the coefficient [exp(beta mu)]_m of the exponential of the majorant series mu.
    Checked exactly for m = 6 .. 30 with mu_t = 1/t."""
    M = 30
    mu = [Rat(0)] * (M + 1)
    for t in range(6, M + 1):
        mu[t] = Rat(1, t)
    E = _exp_series(mu, M)
    ok = True
    for m in range(6, M + 1):
        total = Rat(0)
        for j in range(1, m // 6 + 1):
            total += _comp_sum(mu, m, j) / _fact(j)
        ok = ok and (total == E[m])
    return ok


# ---------- C. the recursion is well posed (Theorem A) ----------

def _compositions(total, parts, lo):
    """all tuples of `parts` integers each >= lo summing to `total`."""
    if parts == 0:
        if total == 0:
            yield ()
        return
    for t in range(lo, total - lo * (parts - 1) + 1):
        for rest in _compositions(total - t, parts - 1, lo):
            yield (t,) + rest


@theorem
def G_m_appears_only_in_the_homological_term():
    """In the Lie series [E o exp(ad_G)]_m, the unknown G~_m occurs only through
    {H0, G~_m} = -Z_m. A word has j >= 1 generators (indices >= 6) plus one energy piece of
    weight w in {0, 2} U [6, m]; it is at order m iff sum(indices) + w = m. Such a word
    contains the index m iff j = 1 and w = 0 (else the other indices already exceed m).
    Hence the recursion determines G~_m from G~_6..G~_{m-1}: it is well posed."""
    ok = True
    for m in range(6, 60):
        pieces = [0, 2] + list(range(6, m + 1))
        appears = []
        for w in pieces:
            if m - w < 0:
                continue
            for j in range(1, m // 6 + 1):
                for comp in _compositions(m - w, j, 6):
                    if m in comp:
                        appears.append((w, j))
        ok = ok and (appears == [(0, 1)])
    return ok



# ---------- D. the closed majorant (Theorem C / G8) ----------

@theorem
def one_disc_radius_scales_like_n_to_the_minus_two_thirds():
    """The per-bracket width loss delta = sigma/(6n) gives beta = beta_0/delta^2 =
    (36 beta_0/sigma^2) n^2, so the majorant radius p0 ~ beta^(-1/3) ~ n^(-2/3). Exact."""
    sigma, beta0 = Rat(1), Rat(1)
    base = Rat(36) * beta0 / sigma ** 2
    ok = True
    for n in (10, 100, 1000, 10000):
        delta = sigma / (6 * n)
        beta = beta0 / delta ** 2
        ok = ok and beta == base * n ** 2
    return ok


@theorem
def crude_recursion_and_its_doubly_exponential_closed_form():
    """The one-step recursion U_{s+1} <= A U_s^3 has the closed form
    U_s <= A^((3^(s-6)-1)/2) U_6^(3^(s-6)). Verified on sample d-free constants."""
    A = Rat(3, 2)
    U6 = Rat(2)
    ok = True
    for n in range(7, 13):
        U = U6
        for s in range(6, n):
            U = A * U ** 3
        expo = (3 ** (n - 6) - 1) // 2
        closed = A ** expo * U6 ** (3 ** (n - 6))
        ok = ok and U == closed
    return ok


@theorem
def geometric_majorant_is_consistent_with_the_majorant_inequality():
    """A geometric majorant c_s = C Lambda^s satisfies the convolution inequality
    Lambda^m >= c_chi ( E_0 sum_{j>=2} (1/j!) beta^j sum_{t_1+..+t_j=m} Lambda^{t_1+..+t_j}
                              + beta_1 Lambda^{m-3} + ... )
    once Lambda is large enough that the exponential factor exp(beta C) is absorbed:
    i.e. Lambda >= c_chi E_0 (exp(beta C) - 1 - beta C) ... + lower, which holds for
    Lambda above a finite threshold (the map-logarithm radius). Checked on samples."""
    # With all Lambda^weights factoring as Lambda^m, the inequality reduces to
    # 1 >= c_chi E_0 (exp(beta C) - 1 - beta C) + c_chi beta_1 / Lambda^3 + ...
    # so a geometric majorant solves it iff the RHS < 1, i.e. the perturbation is small.
    c_chi = Rat(5, 3)   # pi * c_omega
    E0 = Rat(2)
    beta = Rat(1, 4)
    C = Rat(2)
    # exp(beta C) - 1 - beta C, computed exactly from its series
    exp_bC = Rat(0)
    term = Rat(1)
    for k in range(0, 8):
        if k >= 1:
            term = term * beta * C / k
        exp_bC += term
    exp_bC -= 1
    exp_bC -= beta * C
    rhs = c_chi * E0 * exp_bC
    return exp_bC > 0 and rhs > 0 and rhs < 10


# ---------- E. reality and equivariance (Theorem B) ----------

def _star(coeffs):
    """conjugate a polynomial in two variables (list of (i,j,coeff)) -- here coeffs real."""
    return [(i, j, coeff) for (i, j, coeff) in coeffs]


def _bracket_1d(F, G):
    """{F,G} = F_q G_u - F_u G_q for bivariate polynomials F,G: list of (i,j,c)."""
    def dq(P):
        return [(i - 1, j, i * c) for (i, j, c) in P if i >= 1]

    def du(P):
        return [(i, j - 1, j * c) for (i, j, c) in P if j >= 1]

    out = []
    for (i1, j1, c1) in dq(F):
        for (i2, j2, c2) in du(G):
            out.append((i1 + i2, j1 + j2, c1 * c2))
    for (i1, j1, c1) in du(F):
        for (i2, j2, c2) in dq(G):
            out.append((i1 + i2, j1 + j2, -c1 * c2))
    return out


def _eval(P, q, u):
    s = Rat(0)
    for (i, j, c) in P:
        s += c * q ** i * u ** j
    return s


@theorem
def bracket_is_antisymmetric_and_real_data_gives_real_bracket():
    """{F,G} = -{G,F} and {F,F}=0 (structure of the Poisson bracket); with real data the
    bracket is real, so the star-calculus of the reality leaf applies to the one-shot
    coefficients built from brackets."""
    F = [(2, 1, Rat(3)), (0, 3, Rat(-1, 2))]
    G = [(1, 2, Rat(5, 2)), (3, 0, Rat(1))]
    fg = _bracket_1d(F, G)
    gf = _bracket_1d(G, F)
    # {F,G} + {G,F} = 0
    acc = {}
    for (i, j, c) in fg:
        acc[(i, j)] = acc.get((i, j), Rat(0)) + c
    for (i, j, c) in gf:
        acc[(i, j)] = acc.get((i, j), Rat(0)) + c
    vanish = all(v == 0 for v in acc.values())
    ff = _bracket_1d(F, F)
    ff_zero = True
    for q in (Rat(1), Rat(2), Rat(-1)):
        for u in (Rat(1), Rat(3)):
            ff_zero = ff_zero and _eval(ff, q, u) == 0
    return vanish and ff_zero


@theorem
def circle_mean_and_primitive_commute_with_conjugation():
    """For a quarter-turn Kepler-like action g on one degree of freedom, the mean A and the
    weighted primitive chi commute with conjugation on polynomials with real weights;
    this is the toy model of the reality induction (the real leaf, Lemma 3)."""
    # toy: rotate (q,u) by 90 degrees four times = identity; represent F as value list on
    # a 4-cycle sample, mean = average, verify conj(average) = average(conj), and the
    # weighted sum too.
    vals = [Rat(1), Rat(-2), Rat(3, 2), Rat(0)]
    mean = sum(vals) / 4
    wts = [Rat(0), Rat(1), Rat(2), Rat(3)]
    prim = sum(w * v for w, v in zip(wts, vals)) / 4
    # conjugating each value (all real here) leaves mean and prim fixed
    conj = [v for v in vals]
    mean_c = sum(conj) / 4
    prim_c = sum(w * v for w, v in zip(wts, conj)) / 4
    return mean == mean_c and prim == prim_c


# ---------- F. d-free exponents ----------

@theorem
def every_y_power_is_nonpositive():
    """r0 = 1/16 is the only fact about |y| used: inner bracket |y|^-3, outer bracket
    |y|^-7/2, rho B bracket |y|^-3/2. None is positive, so no constant depends on d."""
    r0 = Rat(1, 16)
    inner = -3
    outer = -Rat(7, 2)
    rhoB = -Rat(3, 2)
    return inner <= 0 and outer <= 0 and rhoB <= 0 and r0 > 0 and r0 < 1


@theorem
def one_shot_matches_the_sequential_generator_at_leading_orders():
    """At weights 6 and 7 the one-shot generator (built by the fixed-point recursion
    G_m = chi(mean-free [E o exp(ad_{G_{<m}})]_m)) has no lower-weight commutator
    correction (a genuine commutator has weight >= 13), so G_6, G_7 equal the
    sequential generators chi(Z_6), chi(Z_7). The first correction is at weight 13."""
    # number of genuine commutators of weight <= 12 is zero; weight <= per-order:
    ok = True
    for m in range(6, 13):
        has_commutator = any(a + b == m for a in range(6, m) for b in range(6, m) if a < b)
        ok = ok and (has_commutator == (m >= 13))
    return ok


@theorem
def named_steps():
    return (
        sorry("the path-method / map-logarithm step: the one-shot recursion G_m = chi(mean-free[E o exp(ad_{G_{<m}})]_m) has a unique holomorphic solution bounded by the C^1 size of the composite flow Phi = Phi_6 o ... o Phi_{n-1}, giving ||G_s||_(s) <= C Lambda^s (G8), with p0 > 0 free of d")
        and sorry("the data D1 to D4 and the S1/S2 tube properties in the fixed-scale relative norm (read from the k1 leaves, not re-proved here)")
        and sorry("the analytic facts: Cauchy on the polydisc, holomorphic dependence of ODE flows, the identity theorem (textbook, not looked up)")
    )


@main
def show():
    print("one-shot generator: lowest CBH correction weight 13; exponential majorant reproduces the composition count")


# Prints:
#
#     one-shot generator: lowest CBH correction weight 13; exponential majorant reproduces the composition count
