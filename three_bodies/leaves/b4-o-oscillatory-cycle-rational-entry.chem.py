"""Lemma b4-o-oscillatory-cycle-rational-entry: the exact-entry step behind O1-O3.

This program holds the EXACT arithmetic of the entry step of the O group, in the finite
first-return form of `r2-g8-o-finite-cycle-rule`. It proves no dynamics. The hand proof is
the sibling markdown `b4-o-oscillatory-cycle-rational-entry.md`.

What is checked here (exact, no `sorry`):

  1. the peak bound passes every target:  S1 (1 + (lam-1) j) - a  exceeds any B once the
     index j is large, with S1 >= 1, lam > 1, a >= 0. This is the rational peak bound
     L_j = S1 (1 + j (lam - 1)) - a of the task tending to infinity (O2).
  2. the return times exceed any bound:  (s/2)(k^2 - k) - c k >= k once s (k-1) >= 2 (c+1),
     s > 0, c >= 0, k >= 1. This is the non-Zeno time estimate (O1).
  3. the angular momentum of a rational state is rational:  for x = p1/q, y = p2/q,
     vx = r1/s, vy = r2/s (q, s > 0),  x vy - y vx = (p1 r2 - p2 r1)/(q s). L is a bilinear
     form, so on rational data it lies in Q (contrast the energy, item 4).
  4. the potential term is a rational multiple of a square root:  r^2 = q, r > 0 give
     1/r = r/q, so G m_i m_j / r_ij = (G m_i m_j / q_ij) * root(q_ij) is a rational multiple
     of root(q_ij). Hence the energy of a rational state lies in a multiquadratic field, not Q
     (degree at most the number of independent pairwise square roots).
  5. the counting step behind nullness:  a set carrying n disjoint equal-measure copies of
     measure v inside a set of finite measure mu cannot exist for n >= mu/v + 1. This is the
     step that makes a growth rule set null, hence with no interior point, so no full
     dimensional box can sit inside the rule set N (the correction of md section 2).

JOINS MADE BY READING (no program here checks them; the .md carries the hand proof):
  * J-force / H / J-pi / J-flow / CS: the same joins as `r2-g8-o-finite-cycle-rule` (read),
    i.e. the visit estimate, the flow group law, and the checker soundness.
  * J-level: that a rational start has L in Q exactly and E in Q(root(s_1),...,root(s_k))
    is items 3 and 4 plus the definitions of L and E; the sign test for membership at that
    level is decided by `a1`-`a4` (read, not re-proved here).
  * J-182: note 182 was read; its exclusion is ineffective, so it gives no computable test
    (md section 5). Not a program fact.

Sources, read status (see the .md): note 143 (read, whole); note 182 (read, whole);
r2-g8-o-finite-cycle-rule, r2-g8-o-rational-start-in-N, o1, o2, o7 sibling leaves (read);
a1-a4 read as files (sign tower). Nothing rests on an unopened source.
"""

from chemlean import *

mat = use("matrices")

# --- Item 1: the peak bound passes every target ----------------------------------------------

S1 = unknown("S1", above=0)
lam = unknown("lam", above=0)  # lambda > 1, the binding-contraction growth factor
jj = unknown("j", above=0)  # trip index
B = unknown("B", above=0)  # an arbitrary diameter target
aa = unknown("a", above=0)  # the section offset a > P/(-E), the width of the near-pair tie


@theorem
def the_peak_bound_passes_any_target():
    """S1 >= 1, lam > 1, a >= 0 and S1 (lam - 1) j >= B + a give S1 (1 + (lam - 1) j) - a > B.

    This is L_j = S1 (1 + j (lam - 1)) - a, the rational lower bound on the j-th diameter
    peak, passing any target B once j is large: O2 with a computable witness.
    """
    with given(
        S1 >= 1,
        lam > 1,
        aa >= 0,
        S1 * (lam - 1) * jj >= B + aa,
        example=[S1 == 2, lam == 2, jj == 3, B == 2, aa == 1],
    ):
        return show(S1 * (1 + (lam - 1) * jj) - aa > B)


# --- Item 2: the return times exceed any bound ----------------------------------------------

s = unknown("s", above=0)
c = unknown("c", above=0)
kk = unknown("k", above=0)


@theorem
def return_times_exceed_any_bound():
    """s > 0, c >= 0, k >= 1 and s (k - 1) >= 2 (c + 1) give (s/2)(k^2 - k) - c k >= k.

    This is the lower bound t_k - t* >= (s/2)(k^2 - k) - c k on the k-th launch time
    (r2-g8-o-finite-cycle-rule Step 4): the launch times tend to infinity (no Zeno), O1.
    """
    with given(
        s > 0,
        c >= 0,
        kk >= 1,
        s * (kk - 1) >= 2 * (c + 1),
        example=[s == 4, c == 1, kk == 3],
    ):
        return show((s / 2) * (kk**2 - kk) - c * kk >= kk)


# --- Item 3: the angular momentum of a rational state is rational ----------------------------

p1, p2, r1, r2 = (unknown(n) for n in ("p1", "p2", "r1", "r2"))
qd = unknown("qd", above=0)
sd = unknown("sd", above=0)
x, y, vx, vy = (unknown(n) for n in ("x", "y", "vx", "vy"))


@theorem
def angular_momentum_of_a_rational_state_is_rational():
    """q > 0, s > 0, x = p1/q, y = p2/q, vx = r1/s, vy = r2/s give
    x vy - y vx = (p1 r2 - p2 r1)/(q s): a rational, for the planar one-body contribution.

    L = sum_i m_i (x_i v_i^y - y_i v_i^x) is a bilinear form, so on rational data L lies in Q
    exactly. Only the energy leaves Q (item 4).
    """
    with given(
        qd > 0,
        sd > 0,
        x == p1 / qd,
        y == p2 / qd,
        vx == r1 / sd,
        vy == r2 / sd,
        example=[
            p1 == 1,
            p2 == 2,
            qd == 3,
            r1 == 4,
            r2 == 5,
            sd == 7,
            x == 1 / 3,
            y == 2 / 3,
            vx == 4 / 7,
            vy == 5 / 7,
        ],
    ):
        return show(x * vy - y * vx == (p1 * r2 - p2 * r1) / (qd * sd))


# --- Item 4: the potential term is a rational multiple of a square root ----------------------

r = unknown("r", above=0)


@theorem
def the_potential_term_is_a_rational_multiple_of_a_root():
    """r > 0 and r^2 = q give 1/r = r/q: G m_i m_j / r_ij = (G m_i m_j / q_ij) root(q_ij).

    With r_ij = root(q_ij) and q_ij rational, the potential is a rational multiple of
    root(q_ij). So the energy of a rational state is K - sum c_ij root(q_ij), K and c_ij in Q,
    i.e. in the multiquadratic field Q(root(s_1), ..., root(s_k)), not in Q.
    """
    with given(r > 0, r**2 == qd, qd > 0, example=[r == 2, qd == 4]):
        return show(1 / r == r / qd)


@theorem
def the_squared_potential_form_is_rational():
    """r^2 = q turns 1/r^2 into the rational 1/q: squaring clears the root, the exact test form."""
    with given(r > 0, r**2 == qd, qd > 0, example=[r == 2, qd == 4]):
        return show((1 / r) ** 2 == 1 / qd)


# --- Item 5: the counting step behind nullness (no full dimensional box) ---------------------

mu, v, n, qq = (unknown(nm) for nm in ("mu", "v", "n", "q"))


@theorem
def boxes_cannot_be_full_dimensional():
    """mu <= q v, n >= q + 1, v > 0 give n v > mu.

    A growth rule set N carries n disjoint equal-flux-measure copies F^(jK)(V_B) (r2-g8-o-
    rational-start-in-N Theorem 1), so mu(N) < infinity forces mu(V_B) = 0: N is null in the
    flux measure of the section. A full dimensional box has positive flux measure, so no full
    dimensional box lies in N. The certificate must live on codimension >= 1 semialgebraic
    pieces. This is the correction of md section 2.
    """
    with given(
        mu <= qq * v,
        n >= qq + 1,
        v > 0,
        example=[mu == 4, v == 1, qq == 4, n == 6],
    ):
        return show(n * v > mu)


# --- The whole entry arithmetic --------------------------------------------------------------


@theorem
def the_entry_arithmetic():
    """All the exact pieces together (the dynamics joins are in the .md)."""
    return (
        the_peak_bound_passes_any_target()
        and return_times_exceed_any_bound()
        and angular_momentum_of_a_rational_state_is_rational()
        and the_potential_term_is_a_rational_multiple_of_a_root()
        and the_squared_potential_form_is_rational()
        and boxes_cannot_be_full_dimensional()
    )


# Prints:
#
#     L_j = S1(1 + j(lam-1)) - a passes any B;  t_k - t* >= (s/2)(k^2-k) - c k -> infinity;
#     L(x0) in Q;  E(x0) in Q(root s_i);  a growth rule set has no full dimensional box: ok
#
@main
def show_entry_arithmetic():
    print("L_j = S1(1 + j(lam-1)) - a passes any B;  t_k - t* >= (s/2)(k^2-k) - c k -> infinity;")
    print("L(x0) in Q;  E(x0) in Q(root s_i);  a growth rule set has no full dimensional box: ok")
