"""Scalar checks for lemma r3-k3-twist-frame-term (see r3-k3-twist-frame-term.md).

Joins by reading or by hand, not checked here:
  J1  theta' = 1 - Om exactly (h22 (E3), h41 s3, read); phi' = a - Om with a the inertial apsidal rate in chi
      (h22 s6, contract Step 4, read).  So nu' = 1 - a.
  J2  The conic slope dM/dnu = u2^(3/2)/W^2 and n(B) dt = slope dchi (contract Steps 3, 4, read).
  J3  Contract Step 2: 1 - e^2 <= 16 d/(rho K), e >= 1/2, delta >= d/(8 rho K) on the arc.  Read.
  J4  Cancelling the factor (1+e)^3 > 0 in the periapsis slope, and the mean value theorem: by hand.
Named sorries (listed by --sorries): H22-RATES, C-BAND, UNIFORM-E, NF-FRAME.
This file proves no dynamics.  No float is used.  tp stands for 2 pi.
"""

from chemlean import *


@theorem
def the_circuit_increment_of_the_true_anomaly_is_two_pi_plus_frame_minus_apsides():
    """theta' = 1 - Om, nu' = 1 - a.  Over one circuit chi1 - IOm = 2 pi and nu gains chi1 - Ia.
    Hence (nu gain) - 2 pi = IOm - Ia = -(Delta phi)."""
    chi1, IOm, Ia, gain, tp = (unknown(v) for v in ("chi1", "IOm", "Ia", "gain", "tp"))
    with given(chi1 - IOm == tp, gain == chi1 - Ia, example=[chi1 == 1, IOm == 0, Ia == 0, gain == 1, tp == 1]):
        return show(gain - tp == IOm - Ia)


@theorem
def the_return_time_splits_into_a_section_frame_term_and_the_rest():
    """mu = M(nu, e).  Integrating dmu/dchi = n(B) dt/dchi - slope(nu) a + M_e e' over the circuit:
        Mend - M0 + 2 pi = n0 T + In - Isa + Ie,
    with Mend = M(nu0 + IOm - Ia, e1), M0 = M(nu0, e0), In = int (n - n0) dt, Isa = int slope(nu(chi)) a dchi,
    Ie = int M_e e' dchi.  Put Mmid = M(nu0 - Ia, e1).  Then
        n0 T - 2 pi = F + (Mmid - M0) + Isa - Ie - In,   F = Mend - Mmid.
    Split A isolates IOm in F.  Split B keeps the contract's bracket Mend - M0 = M(nu0 - Delta phi, e1) - M(nu0, e0),
    in which IOm enters only through Delta phi = Ia - IOm.  Both are exact."""
    n0T, tp, Mend, Mmid, M0, In, Isa, Ie, F = (
        unknown(v) for v in ("n0T", "tp", "Mend", "Mmid", "M0", "In", "Isa", "Ie", "F")
    )
    with given(
        Mend - M0 + tp == n0T + In - Isa + Ie,
        F == Mend - Mmid,
        example=[n0T == 1, tp == 1, Mend == 0, Mmid == 0, M0 == 0, In == 0, Isa == 0, Ie == 0, F == 0],
    ):
        split_a = show(n0T - tp == F + (Mmid - M0) + Isa - Ie - In)
        split_b = show(n0T - tp == (Mend - M0) + Isa - Ie - In)
    return split_a and split_b


@theorem
def the_section_term_with_the_lock_lies_below_p4_over_d():
    """Split B: the section term is slope(nu0) times Delta phi = O(p^5) (the lock).  With w = sqrt(d) in (0, 1]
    and 0 < p <= 1: at an apocentric section p^5/w <= p^4/w^2; at a periapsis section p^5 w^3 <= p^5 <= p^4."""
    p, w = unknown("p"), unknown("w")
    with given(p > 0, p <= 1, w > 0, w <= 1, example=[p == 1, w == 1]):
        apo = show(p**5 * w <= p**4)
        peri = show(p**5 * w**3 <= p**5) and show(p**5 <= p**4)
    return apo and peri


@theorem
def the_frame_angle_is_p_fourth_and_the_lock_cancels_it_against_the_apsides():
    """IOm = -2 pi a0 p^3 c + E1 (circle mean of W x^2 is 1/2), Ia = -2 pi a0 sigma p^4 + E2
    (h22 s7: inertial mean rate -(3 nu/8) p^4 = -a0 sigma p^4), c = sigma p + p^2 v + E3.  Then
        IOm = -2 pi a0 sigma p^4 - 2 pi a0 p^5 v + (E1 - 2 pi a0 p^3 E3),
        IOm - Ia = -2 pi a0 p^5 v + (E1 - E2 - 2 pi a0 p^3 E3).
    With E1, E2 = O(p^6) and E3 = O(p^3) every error is O(p^6)."""
    IOm, Ia, a0, p, c, sg, v, E1, E2, E3, tp = (
        unknown(n) for n in ("IOm", "Ia", "a0", "p", "c", "sg", "v", "E1", "E2", "E3", "tp")
    )
    with given(
        IOm == -tp * a0 * p**3 * c + E1,
        Ia == -tp * a0 * sg * p**4 + E2,
        c == sg * p + p**2 * v + E3,
        example=[IOm == 0, Ia == 0, a0 == 0, p == 0, c == 0, sg == 0, v == 0, E1 == 0, E2 == 0, E3 == 0, tp == 1],
    ):
        size = show(IOm == -tp * a0 * sg * p**4 - tp * a0 * p**5 * v + (E1 - tp * a0 * p**3 * E3))
        lock = show(IOm - Ia == -tp * a0 * p**5 * v + (E1 - E2 - tp * a0 * p**3 * E3))
    return size and lock


@theorem
def the_leading_frame_angle_is_minus_three_pi_nu_over_four_p_fourth():
    """2 a0 sigma = 3 nu/4 (h22, checked there).  So 2 pi a0 sigma = (3/8) nu (2 pi) = 3 pi nu/4."""
    a0, sg, nu, tp = (unknown(n) for n in ("a0", "sg", "nu", "tp"))
    with given(2 * a0 * sg == exact("3/4") * nu, example=[a0 == 0, sg == 0, nu == 0, tp == 1]):
        return show(tp * a0 * sg == exact("3/8") * nu * tp)


@theorem
def the_circle_means_in_the_frame_rate_are_exact():
    """Mean over theta of W x^2 = 1/2 for every X, Y1 (degree 3; 8-point rule exact)."""
    pts = [turn(exact(k) / 8) for k in range(8)]
    m2 = sum((q.re * q.re for q in pts), exact(0)) / 8
    m3 = sum((q.re * q.re * q.re for q in pts), exact(0)) / 8
    mxy = sum((q.re * q.re * q.im for q in pts), exact(0)) / 8
    return m2 == exact("1/2") and m3 == 0 and mxy == 0


@theorem
def at_exact_periapsis_the_squared_slope_is_delta_cubed_over_one_plus_e():
    """W = 1 + e at periapsis, u2 = delta (1+e).  S0 = delta^3/(1+e) solves S (1+e)^4 = u2^3
    (shown as S0 (1+e) = delta^3 implies S0 (1+e)^4 = u2^3).  For 1/2 <= e <= 1:
    delta^3/2 <= S0 <= 2 delta^3/3.  So the slope is two-sided of size delta^(3/2)."""
    e, de, u2, S = (unknown(v) for v in ("e", "de", "u2", "S"))
    with given(
        de == 1 - e, u2 == de * (1 + e), S * (1 + e) == de**3,
        example=[e == 0, de == 1, u2 == 1, S == 1],
    ):
        solves = show(S * (1 + e) ** 4 == u2**3)
    with given(
        e >= exact("1/2"), e <= 1, de >= 0, S >= 0, S * (1 + e) == de**3,
        example=[e == 1, de == 0, S == 0],
    ):
        low = show(2 * S >= de**3)
        high = show(3 * S <= 2 * de**3)
    return solves and low and high


@theorem
def at_an_apocentric_section_the_squared_slope_is_one_plus_e_cubed_over_delta():
    """W = delta at apocentre: S delta^4 = u2^3 = delta^3 (1+e)^3.  So S = (1+e)^3/delta in [1/delta, 8/delta]."""
    e, de, u2, S = (unknown(v) for v in ("e", "de", "u2", "S"))
    with given(de == 1 - e, u2 == de * (1 + e), S * de**4 == u2**3, example=[e == 0, de == 1, u2 == 1, S == 1]):
        return show(S * de**4 == de**3 * (1 + e) ** 3)


@theorem
def near_periapsis_the_slope_and_its_derivative_are_order_delta_to_three_halves():
    """With W >= 1/2 and u2 <= 2 delta: S = u2^3/W^4 <= 128 delta^3, and the squared nu-derivative of the slope,
    D = 4 e^2 sin^2 u2^3 / W^6, is at most 256 u2^3 <= 2048 delta^3 (e <= 1, sin^2 <= 1).
    The mean value remainder of F is then O(|IOm| (|IOm| + |Ia|) delta^(3/2))."""
    W, u2, de, S, D, e, s2 = (unknown(v) for v in ("W", "u2", "de", "S", "D", "e", "s2"))
    with given(
        W >= exact("1/2"), u2 > 0, de > 0, u2 <= 2 * de, S * W**4 == u2**3,
        example=[W == 1, u2 == 1, de == 1, S == 1],
    ):
        slope = show(W**4 >= exact("1/16")) and show(S <= 16 * u2**3) and show(16 * u2**3 <= 128 * de**3)
    with given(
        W >= exact("1/2"), u2 > 0, de > 0, u2 <= 2 * de, e >= 0, e <= 1, s2 >= 0, s2 <= 1,
        D * W**6 == 4 * e**2 * s2 * u2**3,
        example=[W == 1, u2 == 1, de == 1, e == 0, s2 == 0, D == 0],
    ):
        deriv = show(W**6 >= exact("1/64")) and show(4 * e**2 * s2 * u2**3 <= 4 * u2**3)
    return slope and deriv


@theorem
def the_periapsis_frame_term_is_two_sided_p_fourth_delta_to_three_halves():
    """F^2 = S IOm^2 at leading order.  k1^2 p^8 <= IOm^2 <= k2^2 p^8, delta^3/2 <= S <= 2 delta^3/3 give
    (k1^2/2) p^8 delta^3 <= F^2 <= (2 k2^2/3) p^8 delta^3."""
    F2, S, I2, k1, k2, p8, d3 = (unknown(v) for v in ("F2", "S", "I2", "k1", "k2", "p8", "d3"))
    with given(
        p8 >= 0, d3 >= 0, S >= 0, I2 >= 0,
        I2 >= k1**2 * p8, I2 <= k2**2 * p8, 2 * S >= d3, 3 * S <= 2 * d3, F2 == S * I2,
        example=[p8 == 0, d3 == 0, S == 0, I2 == 0, k1 == 0, k2 == 0, F2 == 0],
    ):
        return show(2 * F2 >= k1**2 * p8 * d3) and show(3 * F2 <= 2 * k2**2 * p8 * d3)


@theorem
def the_true_frame_terms_lie_below_p4_over_d():
    """w = sqrt(d) in (0, 1]: p^4 w^3 <= p^4 <= p^4/w^2 (periapsis), and p^4/w <= p^4/w^2 (apocentre)."""
    p, w = unknown("p"), unknown("w")
    with given(p > 0, w > 0, w <= 1, example=[p == 1, w == 1]):
        peri = show(p**4 * w**3 <= p**4) and show(p**4 * w**2 <= p**4)
        apo = show(p**4 * w <= p**4)
    return peri and apo


@theorem
def p3_over_root_d_against_p4_over_d():
    """u = sqrt(d): p^3/u <= p^4/u^2 iff u <= p (d <= p^2)."""
    p, u = unknown("p"), unknown("u")
    with given(p > 0, u > 0, u <= p, example=[p == 1, u == 1]):
        small = show(p**3 * u**2 <= p**4 * u)
    with given(p > 0, u > 0, u > p, example=[p == 1, u == 2]):
        big = show(p**3 * u**2 > p**4 * u)
    return small and big


@theorem
def the_crude_periapsis_frame_term_p3_d_to_three_halves_against_p4_over_d():
    """Without the band (only |Om| <= C p^3): p^3 w^3 <= p^4/w^2 iff w^5 <= p (d <= p^(2/5))."""
    p, w = unknown("p"), unknown("w")
    with given(p > 0, w > 0, w**5 <= p, example=[p == 1, w == 1]):
        a = show(p**3 * w**3 * w**2 <= p**4)
    with given(p > 0, w > 0, w**5 > p, example=[p == 1, w == 2]):
        b = show(p**3 * w**3 * w**2 > p**4)
    return a and b


@theorem
def joins_of_the_remaining_steps():
    """Steps not shown here, named so --sorries lists them."""
    return (
        sorry(
            "H22-RATES: in normal-form coordinates Om = -2 a0 p^3 c W x^2 + O(p^6) and the inertial apsidal rate "
            "in chi has theta-mean -a0 sigma p^4 + O(p^6); freezing X, Y1, c, Q over one circuit costs O(p^6) "
            "(h22-spin-rate-and-frame-lock sections 4, 6, 7, read; proved-conditional there on its J1 to J4)"
        )
        and sorry(
            "C-BAND: c = sigma p + p^2 v + O(p^3) with v bounded on the whole arc (h22 J5; band hypothesis of "
            "note 183 section 2, read; kept by note 184 section 2, not reread)"
        )
        and sorry(
            "UNIFORM-E: the O(p^6) constants of H22-RATES hold uniformly for e in [1/2, 1) when rates are taken "
            "per unit chi (h22 J6 gives them only on compact |A| ranges; note 185 section 3 claims the chi rates "
            "are uniform through xi = 0, read, not rederived)"
        )
        and sorry(
            "NF-FRAME: IOm, Ia and the chi-length of one circuit of the exact reduced section differ from those of "
            "the normal form by O(p^5), so Delta phi = O(p^5) holds in physical coordinates"
        )
    )
