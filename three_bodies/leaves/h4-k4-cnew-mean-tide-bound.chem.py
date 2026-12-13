"""Lemma h4-k4-cnew-mean-tide-bound. Serves core k4-cnew (the H4 mean-tide sorry).

The mean inner tide obeys |<Psi>| <= C_Psi p^6 xi^3, so <Psi>/p^2 carries p^4 xi^3, the largest
error in the energy identity (2.1) of r3-k4-cnew-h4-pullback section 2. C_Psi is free of the band
width d.

WHAT IS CHECKED HERE (exact, symbolic; the only sorry are named hand steps).

  * The geometry, machine-checked from explicit coordinates in R^3: two unit vectors N, u obey
    |N.u| <= 1 (unit_vectors_give_the_cosine_bound, the Lagrange identity); and the squared
    distance |R N - c u|^2 = R^2 - 2 R (c sig) + c^2 for N, u unit with sig = N.u
    (the_squared_distance_expands). These are the algebra of the hand step G-geom.

  * The mass algebra that makes the dipole cancel: with q_1 = (m2/M) r sig, q_2 = -(m1/M) r sig,
    s_i = (m_other/M)^2 r^2, one has m1 q1 + m2 q2 = 0 and m1 s1 + m2 s2 = mu r^2
    (the_dipole_cancels_and_the_weights_add). Also the pair-centre algebra, per coordinate:
    X1 = (m2/M) rho, X2 = -(m1/M) rho (pair_centre_positions).

  * The per-body split of 1/a - 1/R, with an exact square correction
    d^2 (2R + a)/(2 R^3 a) >= 0 (body_correction_is_nonnegative), bounded above by 5 s/(2 R^3)
    (body_high); body_low records the symmetric envelope.

  * The two-body sum: S = m1/a1 + m2/a2 - M/R obeys S <= 2 mu r^2/R^3 (tide_high) and
    S >= -mu r^2/(2 R^3) (tide_low), the sharp two-sided bound.

  * |S| <= 2 mu r^2/R^3 and 3 mu <= M, so |Psi| = G m3 |S| <= 2 G m3 mu r^2/R^3 <= 3 G m3 mu
    r^2/R^3 <= G m3 M r^2/R^3, and with r <= r_+ and xi = 1/(p^2 R) this is G m3 M r_+^2 p^6 xi^3
    (the_tidal_potential_bound); and the power count C p^6 xi^3 / p^2 = C p^4 xi^3
    (the_mean_tide_over_p_squared_carries_p_four_xi_cubed).

  * The multipole reading of the same bound, machine-checked where it is polynomial: the quadrupole
    angular factor P_2(x) = (3x^2-1)/2 is bounded by 1 on |x| <= 1; its magnitude is at most mu r^2;
    the ratio w = r/R lies in [0, 1/2] so each higher multipole adds at most a factor w and the
    geometric factor 1/(1-w) is at most 2; and the partial sums of w stay below 2.

THE FINITE ROUTE. The bound S <= 2 mu r^2/R^3 and S >= -mu r^2/(2 R^3) is proved by an exact
two-term split per body: writing a_i = R + d_i,
    1/a_i - 1/R = (R^2 - a_i^2)/(R a_i (R + a_i)),
    (R^2 - a_i^2)(1/(R a_i (R+a_i)) - 1/(2 R^3)) = d_i^2 (2R + a_i)/(2 R^3 a_i),
the last >= 0 and at most 5 s_i/(2 R^3). No Legendre polynomial and no infinite series appears. The
multipole reading below is the same bound seen as a geometric majorant of the Legendre expansion.

JOINS, no program checks them (each a named sorry or a read).
  G-geom  the coordinate model: the physical positions are vectors in R^3, the third body at P = R N
          and the inner bodies at eta_1 = (m2/M) rho, eta_2 = -(m1/M) rho with rho = r u, N and u
          unit, and the distances a_i = |P - eta_i|. The ALGEBRA of this model is machine-checked
          above (the distance expansion, the cosine bound, the dipole, the weight-sum). What is by
          hand is only the identification: the physical configuration IS this vector data, and a
          Euclidean distance is the norm of the difference of position vectors. The `given`
          hypotheses of tide_high and tide_low are exactly the conclusions of those theorems.
  G-series the Legendre all-order bound |P_n| <= 1 and sum_{n>=2} w^{n-2} = 1/(1 - w). Standard.
          Used only in the multipole reading, not in the finite route.
  H-mean  |mean_lam Psi| <= sup_lam |Psi|. Markdown section 6.
  r-plus  r <= r_+ = O(1) on the safe prefix, with r_+ free of d. Read, note 185 section 2.

No float. No measurement. Rests on assumptions: the `given` geometry of each theorem, which is
G-geom written as hypotheses (positivity of masses, xi p^2 R = 1, |sig| <= 1, r <= R/2).
"""

from chemlean import *

# Generic unknowns of the geometry theorems, so that tide_high/tide_low can name them (where).
gn1_, gn2_, gn3_ = unknown("gn1_"), unknown("gn2_"), unknown("gn3_")
gu1_, gu2_, gu3_ = unknown("gu1_"), unknown("gu2_"), unknown("gu3_")
gsig_, gc_, gq_, gS_, gR_, ga_ = (
    unknown("gsig_"),
    unknown("gc_"),
    unknown("gq_"),
    unknown("gS_"),
    unknown("gR_"),
    unknown("ga_"),
)
dm1_, dm2_, dM_, dr_, dsig_, dq1_, dq2_, ds1_, ds2_, dmu_ = (
    unknown("dm1_"),
    unknown("dm2_"),
    unknown("dM_", above=0),
    unknown("dr_"),
    unknown("dsig_"),
    unknown("dq1_"),
    unknown("dq2_"),
    unknown("ds1_"),
    unknown("ds2_"),
    unknown("dmu_"),
)

# Generic per-body unknowns, shared so that `theorem.where` can instantiate the two bodies.

a_, R_, m_, s_ = unknown("a_"), unknown("R_"), unknown("m_"), unknown("s_")

# Generic mass unknowns, shared so that the mass theorem can be chained where it is needed.

tm1_, tm2_, tM_ = unknown("tm1_"), unknown("tm2_"), unknown("tM_", above=0)


@theorem
def pair_centre_positions():
    """Per coordinate: with m1 X1 + m2 X2 = 0, M = m1 + m2, rho = X1 - X2, X1 = (m2/M) rho.

    Applied to each coordinate this is eta_1 = (m2/M) rho, eta_2 = -(m1/M) rho. The rest of the
    geometry (q_i = N.eta_i, |sig| <= 1) is the hand step G-geom, section 2.
    """
    m1, m2, M, X1, X2, rho = (
        unknown("m1"),
        unknown("m2"),
        unknown("M", above=0),
        unknown("X1"),
        unknown("X2"),
        unknown("rho"),
    )
    with given(
        m1 > 0,
        m2 > 0,
        m1 + m2 == M,
        m1 * X1 + m2 * X2 == 0,
        rho == X1 - X2,
        example=[m1 == 1, m2 == 1, M == 2, X1 == 0, X2 == 0, rho == 0],
    ):
        return show(m2 / M * rho == X1) and show(-(m1 / M) * rho == X2)


@theorem
def unit_vectors_give_the_cosine_bound():
    """Two unit vectors N, u in R^3 with sig = N.u obey |sig| <= 1 (the Lagrange identity).

    (n.n)(u.u) - (n.u)^2 = sum_{j<k} (n_j u_k - n_k u_j)^2 >= 0, with n.n = u.u = 1. This is the
    Cauchy-Schwarz step of G-geom, machine-checked.
    """
    with given(
        gn1_ * gn1_ + gn2_ * gn2_ + gn3_ * gn3_ == 1,
        gu1_ * gu1_ + gu2_ * gu2_ + gu3_ * gu3_ == 1,
        gsig_ == gn1_ * gu1_ + gn2_ * gu2_ + gn3_ * gu3_,
        example=[gn1_ == 1, gn2_ == 0, gn3_ == 0, gu1_ == 1, gu2_ == 0, gu3_ == 0, gsig_ == 1],
    ):
        return show(gsig_ * gsig_ <= 1)


@theorem
def the_squared_distance_expands():
    """|R N - c u|^2 = R^2 - 2 R q + S, with q = c sig and S = c^2, for unit N, u, sig = N.u.

    This is the coordinate algebra of G-geom: per body, a_i^2 = R^2 - 2 R q_i + s_i.
    """
    with given(
        gn1_ * gn1_ + gn2_ * gn2_ + gn3_ * gn3_ == 1,
        gu1_ * gu1_ + gu2_ * gu2_ + gu3_ * gu3_ == 1,
        gsig_ == gn1_ * gu1_ + gn2_ * gu2_ + gn3_ * gu3_,
        gq_ == gc_ * gsig_,
        gS_ == gc_ * gc_,
        ga_ * ga_
        == (gR_ * gn1_ - gc_ * gu1_) ** 2
        + (gR_ * gn2_ - gc_ * gu2_) ** 2
        + (gR_ * gn3_ - gc_ * gu3_) ** 2,
        example=[
            gn1_ == 1,
            gn2_ == 0,
            gn3_ == 0,
            gu1_ == 1,
            gu2_ == 0,
            gu3_ == 0,
            gsig_ == 1,
            gR_ == 5,
            gc_ == 3,
            gq_ == 3,
            gS_ == 9,
            ga_ == 2,
        ],
    ):
        return show(ga_ * ga_ == gR_ * gR_ - 2 * gR_ * gq_ + gS_)


@theorem
def the_dipole_cancels_and_the_weights_add():
    """With q_1 = (m2/M) r sig, q_2 = -(m1/M) r sig, s_i = (m_other/M)^2 r^2: m1 q1 + m2 q2 = 0
    and m1 s1 + m2 s2 = mu r^2, mu = m1 m2 / M.

    The vanishing dipole and the weighted inner separation, the mass algebra of G-geom.
    """
    with given(
        dm1_ > 0,
        dm2_ > 0,
        dm1_ + dm2_ == dM_,
        dmu_ * dM_ == dm1_ * dm2_,
        dq1_ == (dm2_ / dM_) * dr_ * dsig_,
        dq2_ == -(dm1_ / dM_) * dr_ * dsig_,
        ds1_ == (dm2_ / dM_ * dr_) ** 2,
        ds2_ == (dm1_ / dM_ * dr_) ** 2,
        example=[
            dm1_ == 1,
            dm2_ == 1,
            dM_ == 2,
            dr_ == 1,
            dsig_ == 1,
            dq1_ == exact("1/2"),
            dq2_ == exact("-1/2"),
            ds1_ == exact("1/4"),
            ds2_ == exact("1/4"),
            dmu_ == exact("1/2"),
        ],
    ):
        return show(dm1_ * dq1_ + dm2_ * dq2_ == 0) and show(
            dm1_ * ds1_ + dm2_ * ds2_ == dmu_ * dr_ * dr_,
            using=[dm1_ * (dm2_ / dM_) ** 2 + dm2_ * (dm1_ / dM_) ** 2 == dmu_],
        )


@theorem
def the_quadrupole_angular_factor_is_bounded():
    """P_2(x) = (3 x^2 - 1)/2 obeys |P_2(x)| <= 1 for |x| <= 1.

    This is the bounded angular factor of the quadrupole. It is the n = 2 case of the Legendre
    bound |P_n| <= 1, which is joined for all n (G-series).
    """
    x = unknown("x")
    with given(x * x <= 1, example=[x == 0]):
        return show((3 * x * x - 1) / 2 <= 1) and show((3 * x * x - 1) / 2 >= -1)


@theorem
def the_quadrupole_term_is_bounded():
    """The quadrupole magnitude |Q_2| = |(1/2) mu r^2 (3 sig^2 - 1)| is at most mu r^2.

    So the leading multipole of the tide, Q_2/R^3, has magnitude at most mu r^2/R^3, a fixed
    multiple of r^2/R^3. This is the `n = 2` term of the Legendre expansion of S.
    """
    mu, r, sig = unknown("mu"), unknown("r"), unknown("sig")
    with given(mu >= 0, r >= 0, sig * sig <= 1, example=[mu == 1, r == 1, sig == 0]):
        Q = mu * r * r * (3 * sig * sig - 1) / 2
        return show(mu * r * r >= Q) and show(mu * r * r >= -Q)


@theorem
def the_multipole_ratio_is_at_most_a_half():
    """w = r/R with 0 <= r <= R/2 obeys 0 <= w <= 1/2, and 1/(1 - w) <= 2.

    Each higher multipole adds one factor r/R = w (the Legendre bound), so the whole multipole
    tail is at most (1 + w + w^2 + ...) = 1/(1 - w) <= 2 times the quadrupole. With mass weights
    alpha, beta <= 1 the weighted tail beta/(1 - beta w) + alpha/(1 - alpha w) is at most 2; that
    step is a named hand step (G-series), the program checks the unweighted factor.
    """
    r, R, w = unknown("r"), unknown("R", above=0), unknown("w")
    with given(r >= 0, R > 0, r <= R / 2, w * R == r, example=[r == 0, R == 1, w == 0]):
        return show(w >= 0) and show(w <= 1 / 2) and show(1 / (1 - w) <= 2)


@theorem
def the_multipole_tail_stays_below_two():
    """The partial sums sum_{k=0}^{j} w^k stay below 2 for 0 <= w <= 1/2, for every j.

    The invariant (1 - w) S + p = 1 (S the sum, p = w^j the last power) is kept by the step
    (S, p) -> (S + p, w p); from it S <= 2. This bounds the finite multipole sums uniformly;
    the closed form 1/(1 - w) is the hand step G-series.
    """
    S, p, w = unknown("S"), unknown("p"), unknown("w")
    with given(w >= 0, w <= 1 / 2, example=[w == 0]):
        return repeats(
            [(S, S + p), (p, w * p)],
            start=[(S, 0), (p, 1)],
            keeps=[S >= 0, S <= 2, p >= 0, (1 - w) * S + p == 1],
        )


@theorem
def body_high():
    """For one body, the split of 1/a - 1/R leaves a correction in [0, 5 s/(2 R^3)].

    a_i = R + d_i with |d_i| <= |eta_i| and |eta_i| <= R/2. The split
    1/a_i - 1/R = (R^2 - a_i^2)/(2 R^3) + (R^2 - a_i^2)(1/(R a_i (R+a_i)) - 1/(2 R^3))
    has second term = d_i^2 (2R + a_i)/(2 R^3 a_i), in [0, 5 s_i/(2 R^3)] with s_i = d_i^2 bound.
    """
    with given(
        a_ > 0,
        R_ > 0,
        m_ > 0,
        s_ >= 0,
        (a_ - R_) * (a_ - R_) <= s_,
        s_ <= R_ * R_ / 4,
        a_ + R_ >= 3 * R_ / 2,
        example=[a_ == 2, R_ == 2, m_ == 1, s_ == 0],
    ):
        return show(
            m_ * (1 / a_ - 1 / R_)
            <= m_ * (R_ * R_ - a_ * a_) / (2 * R_**3) + 5 * s_ * m_ / (2 * R_**3)
        )


@theorem
def body_correction_is_nonnegative():
    """For one body the exact square correction is >= 0:
    m (1/a - 1/R) >= m (R^2 - a^2)/(2 R^3), for a, R > 0, m > 0.

    The difference equals m d^2 (2R + a)/(2 R^3 a) with d = a - R, a square over a
    positive denominator, so it is >= 0. This is the sharp lower side; body_low carries the
    looser symmetric envelope -5 s m/(2 R^3) used when only a two-sided bound is convenient.
    """
    with given(
        a_ > 0,
        R_ > 0,
        m_ > 0,
        example=[a_ == 2, R_ == 2, m_ == 1],
    ):
        return show(m_ * (1 / a_ - 1 / R_) >= m_ * (R_ * R_ - a_ * a_) / (2 * R_**3))


@theorem
def body_low():
    """The other side of the per-body split: the correction is never below -5 s_i/(2 R^3).

    It is in fact >= 0, since d_i^2 (2R + a_i) >= 0 and a_i > 0.
    """
    with given(
        a_ > 0,
        R_ > 0,
        m_ > 0,
        s_ >= 0,
        (a_ - R_) * (a_ - R_) <= s_,
        s_ <= R_ * R_ / 4,
        a_ + R_ >= 3 * R_ / 2,
        example=[a_ == 2, R_ == 2, m_ == 1, s_ == 0],
    ):
        return show(
            m_ * (1 / a_ - 1 / R_)
            >= m_ * (R_ * R_ - a_ * a_) / (2 * R_**3) - 5 * s_ * m_ / (2 * R_**3)
        )


@theorem
def tide_high():
    """S = m1/a1 + m2/a2 - M/R <= 2 mu r^2/R^3.

    Geometry (G-geom as hypotheses): a_i^2 = R^2 - 2R q_i + s_i, q_1 = (m2/M) r sig,
    q_2 = -(m1/M) r sig, s_i = (m_other/M)^2 r^2, sig^2 <= 1, r <= R/2, M = m1 + m2,
    mu M = m1 m2. The proof: the dipole cancels (sum_i m_i (R^2 - a_i^2) = -mu r^2), each body
    contributes at most 5 s_i m_i/(2 R^3) (body_high), and sum_i m_i s_i = mu r^2.
    """
    m1, m2, M, r, sig, R, a1, a2, q1, q2, s1, s2, mu = (
        unknown("m1"),
        unknown("m2"),
        unknown("M", above=0),
        unknown("r"),
        unknown("sig"),
        unknown("R"),
        unknown("a1"),
        unknown("a2"),
        unknown("q1"),
        unknown("q2"),
        unknown("s1"),
        unknown("s2"),
        unknown("mu"),
    )
    with given(
        m1 > 0,
        m2 > 0,
        m1 + m2 == M,
        r >= 0,
        sig * sig <= 1,
        R > 0,
        r <= R / 2,
        a1 > 0,
        a2 > 0,
        q1 == m2 / M * r * sig,
        q2 == -(m1 / M) * r * sig,
        s1 == (m2 / M * r) ** 2,
        s2 == (m1 / M * r) ** 2,
        a1 * a1 == R * R - 2 * R * q1 + s1,
        a2 * a2 == R * R - 2 * R * q2 + s2,
        mu * M == m1 * m2,
        example=[
            m1 == 1,
            m2 == 1,
            M == 2,
            r == 0,
            sig == 0,
            R == 2,
            a1 == 2,
            a2 == 2,
            q1 == 0,
            q2 == 0,
            s1 == 0,
            s2 == 0,
            mu == exact("1/2"),
        ],
    ):
        S = m1 / a1 + m2 / a2 - M / R
        return show(
            2 * mu * r * r / R**3 >= S,
            using=[
                q1 * q1 <= s1,
                q2 * q2 <= s2,
                m2 / M <= 1,
                m1 / M <= 1,
                s1 <= r * r,
                s2 <= r * r,
                r * r <= R**2 / 4,
                s1 <= R**2 / 4,
                s2 <= R**2 / 4,
                a1 * a1 >= (R - q1) ** 2,
                a2 * a2 >= (R - q2) ** 2,
                R - q1 >= 0,
                R - q2 >= 0,
                a1 >= R - q1,
                a2 >= R - q2,
                (a1 - R) ** 2 <= s1,
                (a2 - R) ** 2 <= s2,
                a1 * a1 >= R**2 / 4,
                a2 * a2 >= R**2 / 4,
                a1 + R >= 3 * R / 2,
                a2 + R >= 3 * R / 2,
                body_high.where([(a_, a1), (R_, R), (m_, m1), (s_, s1)]),
                body_high.where([(a_, a2), (R_, R), (m_, m2), (s_, s2)]),
                R * R - a1 * a1 == 2 * R * q1 - s1,
                R * R - a2 * a2 == 2 * R * q2 - s2,
                m1 * (2 * R * q1) + m2 * (2 * R * q2) == 0,
                m1 * s1 == m1 * (m2 / M * r) ** 2,
                m2 * s2 == m2 * (m1 / M * r) ** 2,
                m1 * (m2 / M * r) ** 2 + m2 * (m1 / M * r) ** 2 == mu * r * r,
                m1 * s1 + m2 * s2 == mu * r * r,
                m1 * (R * R - a1 * a1) + m2 * (R * R - a2 * a2) == -mu * r * r,
            ],
        )


@theorem
def tide_low():
    """S = m1/a1 + m2/a2 - M/R >= -mu r^2/(2 R^3). The mirror of tide_high, using the exact
    nonnegative square correction (body_correction_is_nonnegative) for the lower side."""
    m1, m2, M, r, sig, R, a1, a2, q1, q2, s1, s2, mu = (
        unknown("m1"),
        unknown("m2"),
        unknown("M", above=0),
        unknown("r"),
        unknown("sig"),
        unknown("R"),
        unknown("a1"),
        unknown("a2"),
        unknown("q1"),
        unknown("q2"),
        unknown("s1"),
        unknown("s2"),
        unknown("mu"),
    )
    with given(
        m1 > 0,
        m2 > 0,
        m1 + m2 == M,
        r >= 0,
        sig * sig <= 1,
        R > 0,
        r <= R / 2,
        a1 > 0,
        a2 > 0,
        q1 == m2 / M * r * sig,
        q2 == -(m1 / M) * r * sig,
        s1 == (m2 / M * r) ** 2,
        s2 == (m1 / M * r) ** 2,
        a1 * a1 == R * R - 2 * R * q1 + s1,
        a2 * a2 == R * R - 2 * R * q2 + s2,
        mu * M == m1 * m2,
        example=[
            m1 == 1,
            m2 == 1,
            M == 2,
            r == 0,
            sig == 0,
            R == 2,
            a1 == 2,
            a2 == 2,
            q1 == 0,
            q2 == 0,
            s1 == 0,
            s2 == 0,
            mu == exact("1/2"),
        ],
    ):
        S = m1 / a1 + m2 / a2 - M / R
        return show(
            -(mu * r * r) / (2 * R**3) <= S,
            using=[
                q1 * q1 <= s1,
                q2 * q2 <= s2,
                m2 / M <= 1,
                m1 / M <= 1,
                s1 <= r * r,
                s2 <= r * r,
                r * r <= R**2 / 4,
                s1 <= R**2 / 4,
                s2 <= R**2 / 4,
                a1 * a1 >= (R - q1) ** 2,
                a2 * a2 >= (R - q2) ** 2,
                R - q1 >= 0,
                R - q2 >= 0,
                a1 >= R - q1,
                a2 >= R - q2,
                (a1 - R) ** 2 <= s1,
                (a2 - R) ** 2 <= s2,
                a1 * a1 >= R**2 / 4,
                a2 * a2 >= R**2 / 4,
                a1 + R >= 3 * R / 2,
                a2 + R >= 3 * R / 2,
                body_correction_is_nonnegative.where([(a_, a1), (R_, R), (m_, m1)]),
                body_correction_is_nonnegative.where([(a_, a2), (R_, R), (m_, m2)]),
                R * R - a1 * a1 == 2 * R * q1 - s1,
                R * R - a2 * a2 == 2 * R * q2 - s2,
                m1 * (2 * R * q1) + m2 * (2 * R * q2) == 0,
                m1 * s1 == m1 * (m2 / M * r) ** 2,
                m2 * s2 == m2 * (m1 / M * r) ** 2,
                m1 * (m2 / M * r) ** 2 + m2 * (m1 / M * r) ** 2 == mu * r * r,
                m1 * s1 + m2 * s2 == mu * r * r,
                m1 * (R * R - a1 * a1) + m2 * (R * R - a2 * a2) == -mu * r * r,
            ],
        )


@theorem
def three_mu_is_at_most_the_total_mass():
    """mu = m1 m2/M <= M/4, so 3 mu <= M. The constant C_Psi needs no separate mass factor."""
    with given(
        tm1_ > 0,
        tm2_ > 0,
        tm1_ + tm2_ == tM_,
        example=[tm1_ == 1, tm2_ == 1, tM_ == 2],
    ):
        return show(3 * tm1_ * tm2_ / tM_ <= tM_)


@theorem
def the_tidal_potential_bound():
    """|Psi| = G m3 |S| <= 3 G m3 mu r^2/R^3 <= G m3 M r_+^2 p^6 xi^3.

    From r <= r_+, xi p^2 R = 1 (so 1/R^3 = p^6 xi^3), and 3 mu <= M, which is not assumed but
    derived from the mass algebra: mu is the reduced mass, mu M = m1 m2 with M = m1 + m2, and
    three_mu_is_at_most_the_total_mass gives 3 m1 m2/M <= M. This is the claim with
    C_Psi = G m3 M r_+^2, built from the masses and r_+ only, hence free of d.
    """
    G, m3, mu, M, r, rplus, R, p, xi, m1, m2 = (
        unknown("G"),
        unknown("m3"),
        unknown("mu"),
        unknown("M", above=0),
        unknown("r"),
        unknown("rplus"),
        unknown("R"),
        unknown("p"),
        unknown("xi"),
        unknown("m1"),
        unknown("m2"),
    )
    with given(
        G > 0,
        m3 > 0,
        mu > 0,
        M > 0,
        r >= 0,
        rplus >= 0,
        r <= rplus,
        R > 0,
        p > 0,
        xi > 0,
        xi * p * p * R == 1,
        m1 > 0,
        m2 > 0,
        m1 + m2 == M,
        mu * M == m1 * m2,
        example=[
            G == 1,
            m3 == 1,
            mu == exact("1/4"),
            M == 1,
            r == 1,
            rplus == 1,
            R == 1,
            p == 1,
            xi == 1,
            m1 == exact("1/2"),
            m2 == exact("1/2"),
        ],
    ):
        return show(
            3 * mu <= M,
            using=[three_mu_is_at_most_the_total_mass.where([(tm1_, m1), (tm2_, m2), (tM_, M)])],
        ) and show(
            3 * G * m3 * mu * r * r / R**3 <= G * m3 * M * rplus**2 * p**6 * xi**3,
            using=[3 * mu <= M],
        )


@theorem
def the_mean_tide_over_p_squared_carries_p_four_xi_cubed():
    """From |<Psi>| <= C_Psi p^6 xi^3, |<Psi>|/p^2 <= C_Psi p^4 xi^3: the power count is exact."""
    C, p, xi = unknown("C"), unknown("p"), unknown("xi")
    with given(C > 0, p > 0, xi > 0, example=[C == 1, p == exact("1/2"), xi == 1]):
        return show(C * p**6 * xi**3 / p**2 == C * p**4 * xi**3)


# ---- The joins, no program checks them. Named sorries. ----


@theorem
def the_geometric_setup_is_by_hand():
    return sorry(
        "G-geom (coordinate model): the physical positions are vectors in R^3, the third body at "
        "P = R N and the inner bodies at eta_1 = (m2/M) rho, eta_2 = -(m1/M) rho with rho = r u, "
        "N and u unit, and a_i = |P - eta_i|. Its ALGEBRA is machine-checked: sig^2 <= 1 "
        "(unit_vectors_give_the_cosine_bound), a_i^2 = R^2 - 2 R q_i + s_i, q_i = +-(m/M) r sig "
        "(the_squared_distance_expands), and m1 q1 + m2 q2 = 0, m1 s1 + m2 s2 = mu r^2 "
        "(the_dipole_cancels_and_the_weights_add). What is by hand is only the identification: the "
        "physical configuration IS this vector data, and a Euclidean distance is the norm of the "
        "difference of position vectors. The `given` hypotheses of tide_high and tide_low are "
        "exactly the conclusions of those three theorems."
    )


@theorem
def the_multipole_series_is_by_hand():
    return sorry(
        "G-series: the Legendre all-order bound |P_n(x)| <= 1 on |x| <= 1 (n = 2 is checked as "
        "the_quadrupole_angular_factor_is_bounded); the geometric identity sum_{n>=2} w^{n-2} = "
        "1/(1 - w) with 0 <= w <= 1/2, giving a tail <= 2; and the mass factor m1 beta^n + m2 "
        "alpha^n = mu (beta^{n-1} + alpha^{n-1}) <= mu for alpha, beta >= 0, alpha + beta = 1. "
        "Standard. Used only in the multipole reading of the bound, not in the finite route of "
        "body_high, body_low, tide_high, tide_low."
    )


@theorem
def the_mean_is_bounded_by_the_supremum_is_by_hand():
    return sorry(
        "H-mean: |mean_lam Psi| <= sup_lam |Psi|. The inner-longitude mean of a function bounded "
        "by B in modulus is bounded by B: |(1/2pi) int Psi dlam| <= (1/2pi) int |Psi| dlam "
        "<= sup |Psi|. So the mean tide inherits the pointwise bound (markdown section 6)."
    )
