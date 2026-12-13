"""Leaf B, group m2-transfers: the note-107 gate as an exact predicate, and the third-body
floor read off GMPS Lemma 4.1.

Companion to `b4-m2-transfers-c1-source-gate.md`.  Two independent things are checked here.

I. The gate arithmetic (sections A-F below).  The source reading (GMPS Propositions 6.4 and 6.5,
Fejoz 2002) is prose in the markdown; no theorem here uses a paper.  Setting: a middle body i,
the other two j, k, masses m_i, m_j, m_k > 0.  With

    M = m_i + m_j + m_k,   A = m_j m_k,   B = m_i (m_j + m_k),   K = 2 W M L^2,
    f_h(t) = (A/t + B)^2 (A t^2 + B h^2),

note 107's gate is: there is t in (0,1) with f_h(t) < K, f_h(1+h) < K, and
eta = 1 - (A+B)^2 C / K > 0.  At h = 1 it is equivalent to
K > max((A+B)^3, (A/2+B)^2 (4A+B)), because f_1 is strictly decreasing on (0,1].  The checked
facts are: the h = 1 threshold is a function of the masses alone; K = 2 W M L^2 grows with W;
the gate is monotone in W and in K; eta grows with K; and G_0 falls with W.

II. The third-body floor (section G below), read from GMPS Lemma 4.1.  Along the unperturbed
parabolic separatrix the outer body's distance from the pair's centre of mass is

    r = G0^2 * rhat_h(u),    rhat_h(u) = (tau(u)^2 + 1) / 2,   u = (tau + tau^3/3) / 2,
    G0 = Theta - L0 + eta0 xi0.

The checked facts: rhat_h >= 1/2 for every real tau (equality at tau = 0, i.e. u = 0); hence
r >= G0^2/2; the outer body's angular momentum Gamma = Theta - L is >= Theta/2 when the pair's
angular momentum L is bounded by C and Theta >= 2C; and the Kepler pericentre Gamma^2/(mu(1+e))
is >= Gamma^2/(2 mu) for a bound orbit e <= 1.  Together r >= Theta^2/8.  The one step this
program does NOT check is the perturbed control of the same floor through the fold at u = 0;
that is the named open estimate J-MAP in the markdown, and section G records it.

No float is used.  Nothing here rests on a run.
"""

from chemlean import *

mi, mj, mk = (unknown(n) for n in ("mi", "mj", "mk"))
A, B, h = (unknown(n) for n in ("A", "B", "h"))
t1, t2 = unknown("t1"), unknown("t2")
s = unknown("s")
W1, W2 = unknown("W1"), unknown("W2")
L2 = unknown("L2")
M = unknown("M")
K1, K2 = unknown("K1"), unknown("K2")
D = unknown("D")
C = unknown("C")

# Section G unknowns.
tau = unknown("tau")
G0 = unknown("G0")
rhat = unknown("rhat")
Theta = unknown("Theta")
Lp = unknown("Lp")
Cc = unknown("Cc")
mu = unknown("mu")
ecc = unknown("ecc")
Gamma = unknown("Gamma")


# --- A. The h = 1 threshold is a function of the masses alone ---------------------------------


@theorem
def the_h_one_threshold_at_t_one():
    """f_1(1) = (A/1 + B)^2 (A + B) = (A + B)^3.  No W or L appears."""
    with given(A > 0, B > 0):
        return show((A / 1 + B) ** 2 * (A * 1**2 + B * 1**2) == (A + B) ** 3)


@theorem
def the_h_one_threshold_at_two():
    """f_1(2) = (A/2 + B)^2 (4A + B).  No W or L appears."""
    with given(A > 0, B > 0):
        return show((A / 2 + B) ** 2 * (A * 2**2 + B * 1**2) == (A / 2 + B) ** 2 * (4 * A + B))


@theorem
def the_mass_factors_are_positive():
    """A = m_j m_k > 0 and B = m_i (m_j + m_k) > 0 for positive masses, so the threshold is
    a positive number fixed by the masses."""
    with given(mi > 0, mj > 0, mk > 0):
        return show(mj * mk > 0) and show(mi * (mj + mk) > 0)


# --- B. K is linear in W with fixed coefficient 2 M L^2 ----------------------------------------


@theorem
def K_is_nondecreasing_in_W():
    """K = 2 W M L^2: for W_1 <= W_2 and M, L^2 > 0, K_1 <= K_2."""
    with given(W1 > 0, W1 <= W2, M > 0, L2 > 0):
        return show(2 * W1 * M * L2 <= 2 * W2 * M * L2)


@theorem
def K_is_strictly_increasing_when_the_angular_momentum_is_not_zero():
    """If L^2 > 0 and W_1 < W_2 then 2 W_1 M L^2 < 2 W_2 M L^2: a genuine change of K, not
    only non-strict monotonicity."""
    with given(W1 > 0, W1 < W2, M > 0, L2 > 0):
        return show(2 * W1 * M * L2 < 2 * W2 * M * L2)


# --- C. The gate predicate is monotone in W ----------------------------------------------------


@theorem
def the_gate_is_monotone_in_W():
    """If K_1 = 2 W_1 M L^2 already exceeds both h = 1 endpoint values, then K_2 does too.
    So the gate, read at W_low of a rational enclosure, holds for the true W >= W_low."""
    with given(
        A > 0,
        B > 0,
        W1 > 0,
        W1 <= W2,
        M > 0,
        L2 > 0,
        2 * W1 * M * L2 > (A + B) ** 3,
        2 * W1 * M * L2 > (A / 2 + B) ** 2 * (4 * A + B),
    ):
        return show(2 * W2 * M * L2 > (A + B) ** 3) and show(
            2 * W2 * M * L2 > (A / 2 + B) ** 2 * (4 * A + B)
        )


@theorem
def a_gate_failure_at_the_upper_end_is_a_failure_for_the_true_W():
    """If K_2 = 2 W_2 M L^2 fails one endpoint test and the true W is <= W_2, then the true
    K = 2 W M L^2 fails it too.  So a `neither` verdict at W_high is exact."""
    with given(
        A > 0,
        B > 0,
        W1 > 0,
        W2 > 0,
        W1 <= W2,
        M > 0,
        L2 > 0,
        (A + B) ** 3 >= 2 * W2 * M * L2,
    ):
        return show((A + B) ** 3 >= 2 * W1 * M * L2)


# --- D. The gate, written existentially, is monotone in K --------------------------------------
#
# The census uses the equivalent endpoint form (f_h(1+h) < K and f_h(1) < K and eta(t*) > 0),
# which needs f_h decreasing on (0,1] to pass from "some t" to "t = 1" and from eta(t) to
# eta(t*).  That equivalence is the hand join J-dec (proved in
# `b4-m2-transfers-gate-from-first-principles` and `m2-gate-exact-decision`).  Here the gate is
# written in its existential form, which is monotone in K with no monotonicity of f at all:
#
#     gate(K)  iff  K > f_h(1+h)  and  exists t in (0,1) with
#                   f_h(t) < K  and  (A+B)^2 C(t) < K.
#
# The same witness t serves at every larger K, so the predicate only grows with K.


@theorem
def the_gate_is_monotone_in_K():
    """If a witness t_1 meets the gate at K_1, it meets it at every K_2 >= K_1.  So the gate,
    read at the lower end of a rational enclosure of W, holds at the true W."""
    with given(
        A > 0,
        B > 0,
        h > 0,
        h >= 1,
        K1 > 0,
        K1 <= K2,
        t1 > 0,
        t1 < 1,
        s > 0,
        s == 1 + h,
        K1 * s**2 > (A + B * s) ** 2 * (A * s**2 + B * h**2),
        K1 * t1**2 > (A + B * t1) ** 2 * (A * t1**2 + B * h**2),
        (A + B) ** 2 * C < K1,
        example=[
            A == 1,
            B == 1,
            h == 1,
            s == 2,
            t1 == 1 / 2,
            K1 == 100,
            K2 == 200,
            C == 1,
        ],
    ):
        return (
            show(K2 * s**2 > (A + B * s) ** 2 * (A * s**2 + B * h**2))
            and show(K2 * t1**2 > (A + B * t1) ** 2 * (A * t1**2 + B * h**2))
            and show((A + B) ** 2 * C < K2)
        )


# --- E. eta is increasing in K ----------------------------------------------------------------


@theorem
def the_eta_factor_is_nondecreasing_in_t():
    """C(t) = B h^2 + n (M z - m_i z^2), z = min(t, M/(2 m_i)).  On t <= M/(2 m_i) the
    parabola n (M t - m_i t^2) is nondecreasing; beyond M/(2 m_i) it is constant.  So C is
    nondecreasing in t."""
    with given(mi > 0, M > 0, t1 >= 0, t1 <= t2, 2 * mi * t2 <= M):
        return show(M * t2 - mi * t2**2 >= M * t1 - mi * t1**2)


@theorem
def eta_is_increasing_in_K():
    """eta = 1 - c / K with c = (A+B)^2 C >= 0.  For 0 < K_1 <= K_2, eta(K_1) <= eta(K_2).
    Since C(t*) is nondecreasing in t, and t* is nonincreasing in K (theorem D), eta(t*) is
    increasing in K, hence in W."""
    with given(K1 > 0, K1 <= K2, C >= 0, A > 0, B > 0):
        c = (A + B) ** 2 * C
        return show(1 - c / K1 <= 1 - c / K2)


# --- F. G_0 is nonincreasing in W --------------------------------------------------------------


@theorem
def the_gap_bound_denominator_is_W_minus_a_W_free_term():
    """G_0 = A / (W (1 - B^2 D / K)) with K = 2 W M L^2 equals A / (W - B^2 D/(2 M L^2)).
    The second term does not contain W."""
    with given(A > 0, B > 0, D > 0, W1 > 0, M > 0, L2 > 0, 2 * W1 * L2 * M > B**2 * D):
        K = 2 * W1 * M * L2
        return show(A / (W1 * (1 - B**2 * D / K)) == A / (W1 - B**2 * D / (2 * M * L2)))


@theorem
def G0_is_nonincreasing_in_W():
    """At fixed t (so fixed D), A / (W - c) with c = B^2 D/(2 M L^2) >= 0 and W - c > 0 is
    nonincreasing in W: larger W makes the denominator larger.  With t* nonincreasing in W
    (theorem D) and D increasing in t, G_0(t*) is nonincreasing in W.  Hence `d > G_0(t*)`
    is monotone in W: true at W_low, true above."""
    c = unknown("c")
    with given(A > 0, c >= 0, W1 > 0, W1 <= W2, W1 - c > 0):
        return show(A / (W1 - c) >= A / (W2 - c))


# --- G. The third-body floor from GMPS Lemma 4.1 -----------------------------------------------
#
# Read in full from Guardia-Martin-Paradela-Seara, arXiv:2207.14351: Lemma 4.1 and the change of
# variables (71).  On the unperturbed separatrix of the periodic orbit P_{eta0,xi0} the outer
# Jacobi coordinate is r = G0^2 rhat_h(u) with rhat_h(u) = (tau^2+1)/2, where tau = tau(u) solves
# u = (tau + tau^3/3)/2, and G0 = Theta - L0 + eta0 xi0.  The next four theorems are the closed
# form of the floor; they are the model value that the perturbed orbit must be shown to inherit
# (J-MAP, markdown section 3).


@theorem
def the_unperturbed_separatrix_radius_has_a_floor():
    """rhat_h = (tau^2 + 1)/2 >= 1/2 for every real tau, with equality only at tau = 0.  This is
    GMPS (24): r_0(tau) = (tau^2 + 1)/2, and the turning point yhat_h = 0 is at tau = 0."""
    return show((tau**2 + 1) / 2 >= 1 / 2)


@theorem
def the_third_body_radius_floor_on_the_separatrix():
    """r = G0^2 rhat with rhat >= 1/2 and G0^2 >= 0 gives r >= G0^2/2.  This is the outer-body
    floor in closed form on the unperturbed separatrix."""
    with given(rhat >= 1 / 2):
        return show(G0**2 * rhat >= G0**2 / 2)


@theorem
def the_outer_angular_momentum_is_at_least_half_the_total():
    """Gamma = Theta - L, the outer body's angular momentum.  The inner pair is near circular
    with bounded pair angular momentum |L| <= Cc, and Theta >= 2 Cc: then Gamma >= Theta/2.
    Conservation of the total angular momentum Theta = L + Gamma plus the near-circularity of
    the pair (its axis and speed are O(1)) gives this with no paper."""
    with given(Theta >= 2 * Cc, Cc > 0, Lp <= Cc, Lp >= -Cc):
        return show(Theta - Lp >= Theta / 2)


@theorem
def the_kepler_pericentre_floor():
    """A bound outer ellipse (ecc <= 1) with angular momentum Gamma has pericentre
    r_p = Gamma^2/(mu(1+ecc)) >= Gamma^2/(2 mu).  Kepler's first law; a telescoping fact."""
    with given(mu > 0, ecc >= 0, ecc <= 1):
        return show(Gamma**2 / (mu * (1 + ecc)) >= Gamma**2 / (2 * mu))


@theorem
def the_third_body_floor_from_the_angular_momentum():
    """Gamma >= Theta/2 with Theta > 0 gives Gamma^2/2 >= Theta^2/8: the numeric lower bound on
    the outer body's distance is c Theta^2 with c = 1/8."""
    with given(Theta > 0, Gamma >= Theta / 2):
        return show(Gamma**2 / 2 >= Theta**2 / 8)


# --- What the two-endpoint decision is ---------------------------------------------------------


@main
def the_predicate():
    print("the note-107 gate is a monotone exact predicate on (W, L^2) and the masses")
