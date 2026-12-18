"""Scalar checks for lemma h5-hyperbolic-max-step (see h5-hyperbolic-max-step.md).

Setting (all in weighted max norm, M = max_i |y_i|): row i has rate a in [g, G] with
0 < g <= G <= 1/8, theta in (0, 1/8], eps <= theta g mu, mu < M, and the one-step
perturbation d of row i obeys |d| <= theta a M_source + eps.

Joins by reading, not checked here (named sorries at the end):
  J1  the exact return map has this row form with these constants (notes 183, 184 section 3);
      since 2026-12-18 also h44-tube's J2, the same reading of note 184 section 3 (the return
      map in the weighted eigenbasis: diagonal gaps, coupling and remainder sizes), which calls
      it; the sorry text names both forms;
  J2  every node of the traverse lies in the neighbourhood M <= r0 (H3);
  J3  ln(1+x) >= x/2 on (0,1]: shown below from the rate.
  Step 4, the induction that turns the one-step claims into the structure of {j : M_j > mu}, is
  shown with `repeats` since 2026-12-17, with these joins by reading: (a) the state after k steps
  of the forward induction is node j + k, of the backward one node j - k, with U, S its largest
  unstable and stable rows; (b) (F) at each step gives the `each` facts, for the rows that hold
  U, the next S, the next U and the maximum Mn of the node before (with M = U, resp. M = S, as
  the induction keeps U >= S, resp. S >= U); (c) the last two backward `each` facts are the two
  one-step theorems at that step, whose givens are those facts and what the induction keeps;
  (d) G after k nodes is M_j (1 + gamma/2)^k (start and step checked with a power of k).
Only inequalities are checked here. No float is used.
"""

from totum import *


@theorem
def a_priori_forward_lower_bound_for_a_stable_row():
    """Stable row holding the maximum: next value is at least (1-2G) M - eps."""
    a, G, th, M, eps = (unknown(n) for n in ("a", "G", "th", "M", "eps"))
    with given(a > 0, a <= G, G <= 1 / 8, th > 0, th <= 1 / 8, M > 0, eps >= 0,
               example=[a == 1 / 8, G == 1 / 8, th == 1 / 8, M == 1, eps == 0]):
        low = (1 - a) * M - th * a * M - eps
        return show(low >= (1 - 2 * G) * M - eps)


@theorem
def a_priori_forward_lower_bound_for_an_unstable_row():
    """Unstable row holding the maximum: next value is at least (1-2G) M - eps."""
    a, G, th, M, eps = (unknown(n) for n in ("a", "G", "th", "M", "eps"))
    with given(a > 0, a <= G, G <= 1 / 8, th > 0, th <= 1 / 8, M > 0, eps >= 0,
               example=[a == 1 / 8, G == 1 / 8, th == 1 / 8, M == 1, eps == 0]):
        low = (1 + a) * M - th * a * M - eps
        return show(low >= (1 - 2 * G) * M - eps)


@theorem
def forward_growth_of_an_unstable_row():
    """|y_i| = M > mu, eps <= th g mu: next value >= (1 + g/2) M (in fact 1 + (1-2 th) g)."""
    a, g, th, M, mu, eps = (unknown(n) for n in ("a", "g", "th", "M", "mu", "eps"))
    with given(g > 0, g <= a, a <= 1 / 8, th > 0, th <= 1 / 8, mu > 0, M > mu, eps >= 0, eps <= th * g * mu,
               example=[g == 1 / 8, a == 1 / 8, th == 1 / 8, mu == 1, M == 2, eps == 0]):
        low = (1 + a) * M - th * a * M - eps
        return show(low >= (1 + (1 - 2 * th) * g) * M) and show((1 - 2 * th) * g >= g / 2)


@theorem
def comparability_of_consecutive_maxima():
    """From M_next >= (1-2G) M_prev - eps and eps < th a M_next: M_prev <= (7/5) M_next."""
    G, th, a, Mn, Mp, eps = (unknown(n) for n in ("G", "th", "a", "Mn", "Mp", "eps"))
    with given(a > 0, G >= a, G <= 1 / 8, th > 0, th <= 1 / 8, Mn > 0, eps >= 0, eps <= th * a * Mn,
               Mn >= (1 - 2 * G) * Mp - eps,
               example=[a == 1 / 8, G == 1 / 8, th == 1 / 8, Mn == 1, Mp == 1, eps == 0]):
        # (1 - 2G) >= 3/4 and eps <= Mn/64: Mp <= (Mn + eps) * 4/3 <= (65/64)(4/3) Mn < 7/5 Mn
        return show(Mp <= 7 * Mn / 5)


@theorem
def backward_growth_of_a_stable_row():
    """Stable row holds M_k = |y_{k,i}| > mu.  y_k = (1-a) y_{k-1} + d, |d| <= th a Mp + eps,
    Mp <= (7/5) M_k, eps < th a M_k.  Then |y_{k-1,i}| >= (1 + a/2) M_k."""
    a, th, M, Mp, eps, v, d = (unknown(n) for n in ("a", "th", "M", "Mp", "eps", "v", "d"))
    # v = |y_{k-1,i}| >= 0, (1-a) v >= M - |d| from the row identity, abs d bounded by dd
    dd = unknown("dd")
    with given(a > 0, a <= 1 / 8, th > 0, th <= 1 / 8, M > 0, Mp > 0, Mp <= 7 * M / 5, eps >= 0, eps <= th * a * M,
               dd >= 0, dd <= th * a * Mp + eps, v >= 0, (1 - a) * v >= M - dd,
               example=[a == 1 / 8, th == 1 / 8, M == 1, Mp == 1, eps == 0, dd == 0, v == 8 / 7]):
        # (1-a) v >= M - dd >= (1 - 12/5 th a) M ; and (1-a)(1+a/2) <= 1 - a/2 <= 1 - 12/5 th a
        return show(v >= (1 + a / 2) * M)


@theorem
def two_one_step_claims_cannot_reverse():
    """No reversal: x >= c y and y >= c x with c > 1, x > 0, y > 0 is impossible."""
    x, y, c = unknown("x"), unknown("y"), unknown("c")
    with given(c > 1, x > 0, y > 0, x >= c * y, example=[x == 2, y == 1, c == 2]):
        return show(c * x > y) and show(x > y)


@theorem
def node_count_from_geometric_growth():
    """(1+k)^m >= 1 + m k for k > 0 and whole m >= 0 is Bernoulli; here only the algebra
    that a growth factor q > 1 per step with q^m * mu < r0 forces q^m < r0/mu."""
    q, qm, mu, r0 = (unknown(n) for n in ("q", "qm", "mu", "r0"))
    with given(q > 1, qm > 0, mu > 0, qm * mu < r0, example=[q == 2, qm == 1, mu == 1, r0 == 2]):
        return show(qm < r0 / mu)


# --- Step 4, the chains, by induction (2026-12-17) ------------------------------------------------
# U and S are the largest unstable and the largest stable row at a node, so M = max(U, S); the
# maximum sits in an unstable row when U >= S, in a stable one when S >= U. A step of the forward
# induction goes from node j to j + 1, of the backward one from j to j - 1. G is M at the first node
# times (1 + g/2)^k after k steps.
# The constants are those of (F): g = gamma, Gam = Gamma, th = theta.

_cU, _cS, _cG = unknown("U"), unknown("S"), unknown("G")
_cU0, _cS0 = unknown("U0"), unknown("S0")
_nU, _nS, _nM, _aU, _aS = unknown("Un"), unknown("Sn"), unknown("Mn"), unknown("aU"), unknown("aS")
_cg, _cth, _cmu = unknown("g", above=0), unknown("th", above=0), unknown("mu", above=0)
_cGam, _ceps = unknown("Gam"), unknown("eps")


@theorem
def a_big_unstable_node_starts_a_chain_up_to_n():
    """Step 4, forward (Steps 1 and 3 by induction). If node j is big, U0 > mu, with its maximum in
    an unstable row, S0 <= U0, then every later node keeps U >= S, U > mu and U >= G, G growing by
    1 + g/2 per node. Each step uses (F) for the row that holds U, which gives
    Un >= (1 + aU) U - th aU M - eps with M = U, and for the stable row that holds the next S,
    which gives Sn <= (1 - aS) S + th aS M + eps, with aU, aS in [g, Gam]."""
    with given(
        _cg <= _cGam,
        _cGam <= 1 / 8,
        _cth <= 1 / 8,
        _ceps >= 0,
        _ceps <= _cth * _cg * _cmu,
        _cU0 > _cmu,
        _cS0 >= 0,
        _cS0 <= _cU0,
        example=[
            _cg == 1 / 8,
            _cGam == 1 / 8,
            _cth == 1 / 8,
            _cmu == 1,
            _ceps == 0,
            _cU0 == 2,
            _cS0 == 1,
        ],
    ):
        return repeats(
            [(_cU, _nU), (_cS, _nS), (_cG, (1 + _cg / 2) * _cG)],
            start=[(_cU, _cU0), (_cS, _cS0), (_cG, _cU0)],
            keeps=[_cU >= _cS, _cU > _cmu, _cU >= _cG, _cS >= 0, _cG > 0],
            new=[_nU, _nS, _aU, _aS],
            each=[
                _aU >= _cg,
                _aU <= _cGam,
                _aS >= _cg,
                _aS <= _cGam,
                _nU >= (1 + _aU) * _cU - _cth * _aU * _cU - _ceps,
                _nS >= 0,
                _nS <= (1 - _aS) * _cS + _cth * _aS * _cU + _ceps,
            ],
            example=[
                _cg == 1 / 8,
                _cGam == 1 / 8,
                _cth == 1 / 8,
                _cmu == 1,
                _ceps == 0,
                _cU0 == 2,
                _cS0 == 1,
                _cU == 2,
                _cS == 1,
                _cG == 2,
                _nU == 3,
                _nS == 1 / 2,
                _aU == 1 / 8,
                _aS == 1 / 8,
            ],
        )


@theorem
def going_down_the_unstable_maximum_stays_at_most_s():
    """Step 4, backward, one step (Steps 0 and 3). At a big node with S > mu and U <= S, (F) from
    the node before (its maximum Mn, rows holding Un and Sn) gives 3 Mn <= 4 (S + eps) (Step 0,
    1 - 2 Gam >= 3/4) and (1 + aU) Un <= U + th aU Mn + eps. Then Un <= S."""
    u_max, s_max = unknown("U"), unknown("S")
    un, mn, au = unknown("Un"), unknown("Mn"), unknown("aU")
    g, th, mu = unknown("g", above=0), unknown("th", above=0), unknown("mu", above=0)
    gam, eps = unknown("Gam"), unknown("eps")
    with given(
        g <= gam,
        gam <= 1 / 8,
        th <= 1 / 8,
        eps >= 0,
        eps <= th * g * mu,
        s_max > mu,
        u_max >= 0,
        u_max <= s_max,
        au >= g,
        au <= gam,
        un >= 0,
        mn >= un,
        3 * mn <= 4 * (s_max + eps),
        (1 + au) * un <= u_max + th * au * mn + eps,
        example=[
            g == 1 / 8,
            gam == 1 / 8,
            th == 1 / 8,
            mu == 1,
            eps == 0,
            u_max == 1,
            s_max == 2,
            au == 1 / 8,
            un == 1 / 2,
            mn == 2,
        ],
    ):
        return show(
            un <= s_max,
            using=[
                eps <= th * au * s_max,
                mn <= 2 * s_max,
                th * au * mn <= au * s_max / 4,
                u_max + th * au * mn + eps <= (1 + au) * s_max,
            ],
        )


@theorem
def going_down_the_stable_maximum_grows_by_one_plus_g_over_2():
    """Step 4, backward, one step (Step 2). At a big node with S > mu, (F) from the node before
    gives 3 Mn <= 4 (S + eps) and (1 - aS) Sn >= S - th aS Mn - eps. Then Sn >= (1 + g/2) S."""
    s_max, sn, mn, a_s = unknown("S"), unknown("Sn"), unknown("Mn"), unknown("aS")
    g, th, mu = unknown("g", above=0), unknown("th", above=0), unknown("mu", above=0)
    gam, eps = unknown("Gam"), unknown("eps")
    with given(
        g <= gam,
        gam <= 1 / 8,
        th <= 1 / 8,
        eps >= 0,
        eps <= th * g * mu,
        s_max > mu,
        a_s >= g,
        a_s <= gam,
        sn >= 0,
        mn >= sn,
        3 * mn <= 4 * (s_max + eps),
        (1 - a_s) * sn >= s_max - th * a_s * mn - eps,
        example=[
            g == 1 / 8,
            gam == 1 / 8,
            th == 1 / 8,
            mu == 1,
            eps == 0,
            s_max == 2,
            a_s == 1 / 8,
            sn == 5 / 2,
            mn == 5 / 2,
        ],
    ):
        return show(
            sn >= (1 + g / 2) * s_max,
            using=[
                eps <= th * a_s * s_max,
                mn <= 2 * s_max,
                th * a_s * mn <= a_s * s_max / 4,
                (1 - a_s) * sn >= (1 - a_s / 2) * s_max,
            ],
        )


@theorem
def a_big_stable_node_starts_a_chain_down_to_0():
    """Step 4, backward (Steps 0, 2 and 3 by induction). If node j is big, S0 > mu, with its
    maximum in a stable row, U0 <= S0, then every earlier node keeps S >= U, S > mu and S >= G, G
    growing by 1 + g/2 per node. Each step takes (F) from the node before, and the two facts of the
    theorems above (Un <= S, Sn >= (1 + g/2) S), which those show from (F) at that step."""
    _cg, _cth, _cmu = unknown("g", above=0), unknown("th", above=0), unknown("mu", above=0)
    _cGam, _ceps = unknown("Gam"), unknown("eps")
    _cS0, _cU0 = unknown("S0"), unknown("U0")
    _cS, _cU, _cG = unknown("S"), unknown("U"), unknown("G")
    _nS, _nU, _nM = unknown("Sp"), unknown("Up"), unknown("Mp")
    _aS, _aU = unknown("aS"), unknown("aU")
    with given(
        _cg <= _cGam,
        _cGam <= 1 / 8,
        _cth <= 1 / 8,
        _ceps >= 0,
        _ceps <= _cth * _cg * _cmu,
        _cS0 > _cmu,
        _cU0 >= 0,
        _cU0 <= _cS0,
        example=[
            _cg == 1 / 8,
            _cGam == 1 / 8,
            _cth == 1 / 8,
            _cmu == 1,
            _ceps == 0,
            _cU0 == 1,
            _cS0 == 2,
        ],
    ):
        return repeats(
            [(_cU, _nU), (_cS, _nS), (_cG, (1 + _cg / 2) * _cG)],
            start=[(_cU, _cU0), (_cS, _cS0), (_cG, _cS0)],
            keeps=[_cS >= _cU, _cS > _cmu, _cS >= _cG, _cU >= 0, _cG > 0],
            new=[_nU, _nS, _nM, _aU, _aS],
            each=[
                _aU >= _cg,
                _aU <= _cGam,
                _aS >= _cg,
                _aS <= _cGam,
                _nU >= 0,
                _nS >= 0,
                _nM >= _nU,
                _nM >= _nS,
                3 * _nM <= 4 * (_cS + _ceps),
                (1 - _aS) * _nS >= _cS - _cth * _aS * _nM - _ceps,
                (1 + _aU) * _nU <= _cU + _cth * _aU * _nM + _ceps,
                _nU <= _cS,
                _nS >= (1 + _cg / 2) * _cS,
            ],
            example=[
                _cg == 1 / 8,
                _cGam == 1 / 8,
                _cth == 1 / 8,
                _cmu == 1,
                _ceps == 0,
                _cU0 == 1,
                _cS0 == 2,
                _cU == 1,
                _cS == 2,
                _cG == 2,
                _nU == 1 / 2,
                _nS == 5 / 2,
                _nM == 5 / 2,
                _aU == 1 / 8,
                _aS == 1 / 8,
            ],
        )


@theorem
def the_chain_factor_after_k_nodes_is_a_power():
    """Step 4, the closed form: G_k = M (1 + g/2)^k has G_0 = M and G_(k+1) = (1 + g/2) G_k, for
    every k >= 0, the start and the step of both inductions. So after k nodes G is M c^k, with
    c = 1 + g/2."""
    g, m, k = unknown("g", above=0), unknown("M"), unknown("k")
    c = 1 + g / 2
    return show(m * c**0 == m) and show(c * (m * c**k) == m * c ** (k + 1))


@theorem
def induction_closed_forward_for_unstable_type():
    """Step 4, shown on 2026-12-17 (it was a named sorry): the set A_U of nodes whose maximum sits
    in an unstable row is closed under j -> j+1, and A_S under j -> j-1; M grows geometrically
    along both, by c = 1 + gamma/2 per node. Joins by reading: Step 4 (a) to (d) of the module
    docstring.
    """
    return (
        a_big_unstable_node_starts_a_chain_up_to_n()
        and going_down_the_unstable_maximum_stays_at_most_s()
        and going_down_the_stable_maximum_grows_by_one_plus_g_over_2()
        and a_big_stable_node_starts_a_chain_down_to_0()
        and the_chain_factor_after_k_nodes_is_a_power()
    )


@theorem
def ln_one_plus_x_at_least_half_x():
    """ln(1+x) >= x/2 on (0,1].

    Shown from the rate: f(u) = ln(1+u) - u/2 is 0 at u = 0, and its rate 1/(1+u) - 1/2 is not
    below zero for 0 <= u <= x <= 1, so f(x) >= f(0) = 0 (`increases`, ADR 58). Used only to turn
    the node count into 4 ln(r0/mu)/g.
    """
    x, u = unknown("x"), unknown("u")
    with given(x > 0, x <= 1):
        # u is between the ends only to write ln(1 + u), as a log needs its argument above zero.
        with given(u >= 0, u <= x):
            f = log(1 + u) - u / 2
        grows = increases(f, by=u, start=0, end=x)
        return show(grows) and show(log(1 + x) >= x / 2, using=[grows])


@theorem
def exact_return_map_has_the_row_form():
    """J1: the exact return map in the weighted tube coordinates has the row form with small theta.
    Also h44-tube's J2 (the same reading of note 184 section 3), which calls it since 2026-12-18."""
    return sorry(
        "dynamical input of note 184 section 3 and 5: derivative bounds of the return map,"
        " persistence of z_*(t); no machine check; as h44-tube reads it (its J2): y+ = D(T) y +"
        " r(x,y) with gaps kappa p^5, r with C^1 norm O(p^12), r(x,0) = O(p^N), t increments"
        " O(p^N_t), weights polynomial in 1/p, with |d| <= 2 on unstable rows and the fast-slow"
        " coupling product 576 b_fs b_sf <= a^2 in the weighted basis (h44 section 5, A3 and A4)"
    )


@theorem
def traverse_stays_in_the_neighbourhood():
    """J2: all nodes of a traverse lie in the weighted neighbourhood M <= r0. Also h44-tube's
    J1, which calls it."""
    return sorry(
        "H3 (notes 184 section 2): a long safe crossing is forced into the local neighbourhood;"
        " as h44-tube reads it (its A1): radius rho <= 1 with p^M < rho, in the weighted norm"
        " of h44 section 5"
    )
