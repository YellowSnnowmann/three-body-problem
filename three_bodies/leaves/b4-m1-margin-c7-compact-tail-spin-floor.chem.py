"""Exact checks for the lemma b4-m1-margin-c7-compact-tail-spin-floor.
Group m1-margin; residual m1-margin-r40 (compact-tail spin floor).  Node M1 and the
S2/M0 compact tail of LEAF_B.md, outside subtree H.

The lemma asks for a uniform pair-spin floor |s(t)| >= sigma_0 > 0 for the kept pair on
the infinite compact tail (equivalently NOHIT on the tail), or for a continuous
lower-bound function.  This program proves, by exact arithmetic only, ONE new sufficient
condition for the floor that needs no averaging at all:

  |L|^2 d  >  2 S1^2 mu_out mu_s     ==>     |s_P| >= (|L| - Hc)/mu_in > 0,

where mu_in, mu_out are the Jacobi reduced masses of the pair, mu_s the sum of the three
pairwise mass products, d the hit distance, S1 the tail radius, and

  Hc := S1 sqrt(2 mu_out mu_s / d)

is the cap on the far body's specific angular momentum forced by (E < 0, gaps >= d,
R <= S1).  The proof is a single state-wise chain (Theorem 1) plus the reverse triangle
inequality (Theorem 2); it holds at EVERY state of the compact region, hence along every
compact tail, and is free of the polar band.

Parts:

  A. Jacobi split of the total angular momentum:  L = mu_in s + mu_out h, checked exactly
     at rational planar data (join J1; md section 1).
  B. Theorem 1 (new): the far-body cap mu_out^2 h^2 <= 2 mu_out mu_s S1^2 / d, from
     |h| <= R|V|, R <= S1, K_out = (1/2) mu_out |V|^2 <= T = E + U <= mu_s/d (md s2).
  C. Theorem 2 (new): the cap floors the pair spin momentum, mu_in|s| >= |L| - Hc, and
     |L| > Hc floors the spin, |s| > 0 (md s3).
  D. Exact instance A: masses (1,1,1), d = S1 = 1, |L| = 5/2 give Hc = 2 and |s| >= 1
     (md s3).
  E. Exact instance B (sharpness): the sibling's failure state W1, masses (1,1,2), has
     |L| = 15/16 and lies in the complement |L|^2 d <= 2 S1^2 mu_out mu_s, so the theorem
     is silent there and there is no contradiction (md s4).
  F. Theorem 3 (new): a zero pair-spin state can only have |L| = mu_out|h| <= Hc; so
     |L| > Hc excludes every zero-spin state (md s4).

Named sorry (one only): the residual, the spin floor in the complement regime
|L|^2 d <= 2 S1^2 mu_out mu_s (md s5).  This is the open core T / Statement P.

No float literal appears.  No source outside the repo is used.
"""

from fractions import Fraction as Q

from chemlean import *

# ==================================================================================================
# A. The Jacobi split of the total angular momentum (md section 1, join J1).
# ==================================================================================================


def _cross2(p, q):
    """Signed planar cross product p x q, exact for rational coordinate pairs."""
    return p[0] * q[1] - p[1] * q[0]


@theorem
def jacobi_angular_momentum_splits_into_pair_and_outer():
    """L = mu_in s + mu_out h exactly, with mu_in = m_i m_j/(m_i+m_j),
    mu_out = m_k(m_i+m_j)/M, s = q x u the inner pair's specific spin, h = Y x V the far
    body's specific angular momentum about the pair centre.  Checked at one exact rational
    planar datum; the identity for all data is join J1 (md section 1)."""
    m1, m2, m3 = Q(2), Q(3), Q(5)
    M = m1 + m2 + m3
    mu_in = m1 * m2 / (m1 + m2)
    mu_out = m3 * (m1 + m2) / M
    x1, x2, x3 = [Q(1, 2), Q(-1, 3)], [Q(4, 5), Q(2, 7)], [Q(-3, 2), Q(5, 3)]
    v1, v2, v3 = [Q(2), Q(-1, 2)], [Q(-1, 4), Q(3)], [Q(1, 3), Q(-2, 5)]
    Rcm = [(m1 * x1[i] + m2 * x2[i] + m3 * x3[i]) / M for i in range(2)]
    Vcm = [(m1 * v1[i] + m2 * v2[i] + m3 * v3[i]) / M for i in range(2)]

    def rel(x, v):
        return [x[i] - Rcm[i] for i in range(2)], [v[i] - Vcm[i] for i in range(2)]

    r1, u1 = rel(x1, v1)
    r2, u2 = rel(x2, v2)
    r3, u3 = rel(x3, v3)
    L = m1 * _cross2(r1, u1) + m2 * _cross2(r2, u2) + m3 * _cross2(r3, u3)
    q = [x2[i] - x1[i] for i in range(2)]
    u = [v2[i] - v1[i] for i in range(2)]
    s = _cross2(q, u)
    Y = [x3[i] - (m1 * x1[i] + m2 * x2[i]) / (m1 + m2) for i in range(2)]
    V = [v3[i] - (m1 * v1[i] + m2 * v2[i]) / (m1 + m2) for i in range(2)]
    h = _cross2(Y, V)
    return mu_in * s + mu_out * h == L


# ==================================================================================================
# B. Theorem 1: the far-body angular-momentum cap (md section 2).
# ==================================================================================================

muout = unknown("muout", above=0)
mus = unknown("mus", above=0)
dd = unknown("dd", above=0)
S1sq = unknown("S1sq", above=0)
hsq = unknown("hsq", above=0)
R2 = unknown("R2", above=0)
V2 = unknown("V2", above=0)
KO = unknown("KO", above=0)


@theorem
def the_outer_angular_momentum_is_capped_by_the_tail_data():
    """|h|^2 <= R^2 |V|^2, R^2 <= S1^2, K_out = (1/2) mu_out |V|^2, K_out <= mu_s/d give
    (mu_out |h|)^2 <= 2 mu_out mu_s S1^2 / d.  This uses only E < 0 (so T = E + U < U) and
    gaps >= d (so U <= mu_s/d), beside the confinement R <= S1 (md section 2)."""
    with given(
        hsq <= R2 * V2,
        S1sq >= R2,
        muout * V2 / 2 == KO,
        mus / dd >= KO,
        muout > 0,
        mus > 0,
        dd > 0,
        S1sq > 0,
        V2 >= 0,
        KO >= 0,
        R2 >= 0,
    ):
        step1 = muout**2 * (R2 * V2) - muout**2 * hsq >= 0
        step2 = 2 * muout * R2 * KO - muout**2 * (R2 * V2) >= 0
        step3 = 2 * muout * S1sq * KO - 2 * muout * R2 * KO >= 0
        step4 = 2 * muout * S1sq * (mus / dd) - 2 * muout * S1sq * KO >= 0
        return show(
            muout**2 * hsq <= 2 * muout * mus * S1sq / dd,
            using=[step1, step2, step3, step4],
        )


# ==================================================================================================
# C. Theorem 2: the cap floors the pair spin (md section 3).
# ==================================================================================================

la = unknown("la", above=0)  # |L| >= 0
mh = unknown("mh", above=0)  # mu_out |h| >= 0
ms = unknown("ms", above=0)  # mu_in |s| = |mu_in s| >= 0
capv = unknown("Hc", above=0)  # the cap on mu_out |h|
muin = unknown("muin", above=0)


@theorem
def the_cap_floors_the_pair_spin_momentum():
    """Reverse triangle |mu_in s| >= |L| - mu_out|h| (join J-tri) together with
    mu_out|h| <= Hc gives mu_in|s| >= |L| - Hc (md section 3)."""
    with given(ms >= la - mh, mh <= capv):
        step1 = (la - mh) - (la - capv) >= 0
        return show(ms >= la - capv, using=[step1])


@theorem
def the_cap_floors_the_pair_spin():
    """... and |L| > Hc gives mu_in|s| >= |L| - Hc > 0, so the pair spin has the floor
    |s| >= (|L| - Hc)/mu_in > 0 (md section 3)."""
    with given(ms >= la - mh, mh <= capv, la > capv):
        step1 = (la - mh) - (la - capv) >= 0
        step2 = la - capv > 0
        return show(ms > 0, using=[step1, step2])


# ==================================================================================================
# D/E. Exact instances (md sections 3 and 4).
# ==================================================================================================


@theorem
def the_floor_at_exact_data_masses_one_one_one():
    """Instance A.  Masses (1,1,1), pair {1,2}, far body 3: mu_in = 1/2, mu_out = 2/3,
    mu_s = 3.  With d = S1 = 1 the cap is (mu_out|h|)^2 <= 4, so Hc = 2 exactly, and
    |L| = 5/2 > 2 gives the floor mu_in|s| >= 5/2 - 2 = 1/2, that is |s| >= 1 (md s3)."""
    mu_in = Q(1, 2)
    mu_out = Q(2, 3)
    mu_s = Q(3)
    d, S1 = Q(1), Q(1)
    cap2 = 2 * mu_out * mu_s * S1**2 / d
    ell = Q(5, 2)
    return (
        cap2 == Q(4)
        and ell**2 == Q(25, 4)
        and ell**2 > cap2
        and ell > Q(2)
        and ell - Q(2) == Q(1, 2)
        and (ell - Q(2)) / mu_in == Q(1)
    )


@theorem
def the_known_failure_state_lies_in_the_complement():
    """Instance B (sharpness).  The sibling b4-m2-transfers-b5-spin-floor exhibits the exact
    state W1, masses (1,1,2), pair {1,2}, with |L| = 15/16, zero pair spin and the pair
    parabolic.  Here mu_in = 1/2, mu_out = 1, mu_s = 5, so the cap is (mu_out|h|)^2 <= 10
    and |L|^2 = 225/256 < 10: W1 lies in the complement |L|^2 d <= 2 S1^2 mu_out mu_s, where
    the theorem is silent.  The split L = mu_in*0 + mu_out*(15/16) = 15/16 is exact, and
    (mu_out|h|)^2 = 225/256 <= 10, so the cap itself still holds at W1 (md section 4)."""
    mu_in, mu_out, mu_s = Q(1, 2), Q(1), Q(5)
    d, S1 = Q(1), Q(1)
    cap2 = 2 * mu_out * mu_s * S1**2 / d
    L = Q(15, 16)
    h = Q(15, 16)
    return (
        cap2 == Q(10)
        and Q(225, 256) == L**2
        and cap2 > L**2
        and mu_in * Q(0) + mu_out * h == L
        and (mu_out * h) ** 2 <= cap2
    )


# ==================================================================================================
# F. Theorem 3: the zero-spin states obey the cap (md section 4).
# ==================================================================================================


@theorem
def a_zero_spin_state_obeys_the_cap():
    """At a zero pair-spin state s = 0, so L = mu_out h and |L| = mu_out|h| = mh.  With the
    cap mh <= Hc this is |L| <= Hc.  Contrapositive: |L| > Hc excludes every zero-spin
    state (md section 4).  This is the exact sense in which the threshold Hc is the natural
    boundary of the failure set {ell_P = 0} of the sibling leaves."""
    with given(mh == la, mh <= capv):
        step1 = capv - la >= 0
        return show(la <= capv, using=[step1])


# ==================================================================================================
# The residual: the complement regime, and the open core (named sorry; md section 5).
# ==================================================================================================


@theorem
def the_spin_floor_in_the_complement_regime():
    """The complement |L|^2 d <= 2 S1^2 mu_out mu_s.  Here the cap L: mu_out|h| <= Hc does
    not force a floor, and whether the kept pair has an all-time spin floor on the compact
    tail is the open core T of CORE-c5-s2tail / Statement P (is every rational start with an
    all-time floor homographic?).  Not proved and not refuted; over the reals likely false
    (Zhao, Fejoz, quoted).  This is the single residual of the leaf (md section 5)."""
    return sorry(
        "the compact-tail spin floor in the complement regime |L|^2 d <= 2 S1^2 mu_out mu_s; "
        "the open core T / Statement P; md section 5"
    )


# Prints:
#
#     compact-tail spin floor: the large-L regime is proved, the complement is the open core
#
@main
def show_it():
    print("compact-tail spin floor: the large-L regime is proved, the complement is the open core")
