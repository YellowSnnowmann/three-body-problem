"""H66: an unbounded recurrent safe survivor has -h* < t < 5 h* at every time
(leaf r2-g6c-h66-thin-interval-sign-arguments).

Joins by reading, which no program here checks (listed again in the markdown):
  J1 equation (2), t <= C1 xi_ph, and the sizes of the constants (note 185 sections 2 and 6);
  J2 the H64 crossing exclusion, used as a hypothesis (sorry below);
  J3 equation (3) and its remainder O(p^4 W^3), and psi' = 1 + O(p^4) with e >= 1/2 (note 185 section 3) (sorry);
  J4 drift of t per unit chi is O(p^-5 exp(-b0/p^3)) with a < b0 (note 185 section 3 and 5) (sorry);
  J5 continuity of t, the first passage choice of the segment, and the bound |V| = O(p) on a safe future;
  J6 existence of radial maxima of arbitrarily large radius on a recurrent unbounded future.
Each scalar theorem is exact rational or polynomial arithmetic. No float.
"""

from chemlean import *


@theorem
def first_passage_segment_has_t_between_2d_and_5d():
    """Upper side. Times s1 < s2, t(s1) = 5d, t(s2) = 2d, and t in (2d, 5d) strictly between
    (s2 the first time after s with t <= 2d, s1 the last time before s2 with t >= 5d).
    Scalar form: a value x in (s1, s2) with x not at the ends has 2d < t < 5d given the two
    one-sided facts t < 5d (after s1) and t > 2d (before s2)."""
    t, d = unknown("t"), unknown("d")
    with given(d > 0, t > 2 * d, t < 5 * d):
        return show(t - 2 * d > 0, using=[t - 2 * d])


@theorem
def t_bound_at_unbounded_radius_drops_below_2h():
    """Upper side. t <= C1 xi with C1 > 0 and xi <= 2 h / C1 give t <= 2 h."""
    t, C1, xi, h = (unknown(n) for n in ("t", "C1", "xi", "h"))
    with given(C1 > 0, h > 0, t <= C1 * xi, C1 * xi <= 2 * h):
        return show(t <= 2 * h, using=[2 * h - C1 * xi])


@theorem
def drift_is_half_the_cutoff():
    """Lower side. g = exp(-b0 u), h = exp(-a u), r = exp(-(b0-a) u), g = h r.
    drift <= C P g and C P r <= 1/2 give drift <= h / 2. (P = p^-5; C P r <= 1/2 holds
    for small p since b0 > a.)"""
    drift, C, P, g, h, r = (unknown(n) for n in ("drift", "C", "P", "g", "h", "r"))
    with given(h > 0, r > 0, C > 0, P > 0, g == h * r, drift <= C * P * g, C * P * r <= exact("1/2")):
        return show(drift <= h / 2, using=[C * P * g - drift, h * (exact("1/2") - C * P * r)])


@theorem
def t_stays_below_minus_half_h_after_drift():
    """Lower side. t0 <= -h and |t - t0| <= h/2 give t <= -h/2."""
    t, t0, h = (unknown(n) for n in ("t", "t0", "h"))
    with given(h > 0, t0 <= -h, t - t0 <= h / 2):
        return show(t <= -h / 2, using=[h / 2 - (t - t0), -h - t0])


@theorem
def e_stays_above_one_half():
    """Lower side. D < 0 in (3): e^2 = 1 + 2 q0 |D|/(rho K) - rem, rem <= 1/2. So e^2 >= 1/2.
    With e >= 0 this gives e > 1/2 (e^2 - 1/4 = (e - 1/2)(e + 1/2) >= 1/4 > 0)."""
    e = unknown("e")
    with given(e >= 0, e * e >= exact("1/2"), example=[e == 1]):
        return show(e > exact("1/2"), using=[e * e - exact("1/4"), e + exact("1/2")])


@theorem
def angle_gain_exceeds_two_pi():
    """Lower side. psi' >= 1 - kappa, kappa <= 1/4, dchi >= 4 pi, pi > 0: dpsi >= 3 pi >= 2 pi."""
    dpsi, kappa, dchi, pi_ = (unknown(n) for n in ("dpsi", "kappa", "dchi", "pi"))
    with given(pi_ > 0, kappa >= 0, kappa <= exact("1/4"), dchi >= 4 * pi_, dpsi >= (1 - kappa) * dchi):
        return show(dpsi >= 2 * pi_, using=[(1 - kappa) * dchi - 3 * dchi / 4, dchi * (exact("1/4") - kappa), 3 * (dchi - 4 * pi_) / 4])


@theorem
def d_is_positive_at_the_apocentre_direction():
    """Lower side. At psi = pi: D = c W (1+e) + err, c > 0, W > 0, e >= 0, |err| <= c W / 2.
    Then D >= c W / 2 > 0 (c = rho K / (2 q0); |err| <= c' p^4 W^3 <= c W / 2 for small p, W <= 2)."""
    D, c, W, e, err = (unknown(n) for n in ("D", "c", "W", "e", "err"))
    with given(c > 0, W > 0, e >= 0, D == c * W * (1 + e) + err, err >= -c * W / 2):
        return show(D >= c * W / 2, using=[c * W * e, c * W / 2 + err])


@theorem
def d_negative_and_d_positive_are_exclusive():
    """Lower side. D >= c W / 2 > 0 while t <= -h/2 gives D <= -m2 < 0 (D and t have the same sign);
    stated as: D >= m > 0 implies D is not <= 0, i.e. D > 0."""
    D, m = unknown("D"), unknown("m")
    with given(m > 0, D >= m):
        return show(D > 0, using=[D - m])


@theorem
def apocentre_branch_error_term_is_small():
    """Lower side. err <= c0 p4 W^3 and c0 p4 W^2 <= c / 2 (small p, W <= 2) give err <= c W / 2."""
    err, c0, p4, W, c = (unknown(n) for n in ("err", "c0", "p4", "W", "c"))
    with given(W > 0, c0 >= 0, p4 >= 0, err <= c0 * p4 * W**3, c0 * p4 * W**2 <= c / 2):
        return show(err <= c * W / 2, using=[W * (c / 2 - c0 * p4 * W**2)])


@theorem
def recurrence_makes_chi_diverge():
    """Lower side. n disjoint windows each add at least w > 0 to chi, so the extent X >= n w. Choosing n with
    n w > 4 pi gives X > 4 pi; so the future chi-extent is not below 4 pi (it is infinite by letting n grow)."""
    n, w, X, pi_ = (unknown(k) for k in ("n", "w", "X", "pi"))
    with given(pi_ > 0, w > 0, n > 0, X >= n * w, n * w > 4 * pi_):
        return show(X > 4 * pi_, using=[X - n * w])


@theorem
def radial_maximum_lower_bound():
    """Corollary. c1 xi <= t < 5 h, xi = 1/(p^2 M) = y: y < 5 h / c1, so 1/y > c1 /(5 h), i.e.
    p^2 M > c1 /(5 h). Scalar form with u = 1/y, h > 0: c1 y < 5 h and y u = 1 give c1 < 5 h u."""
    c1, y, h, u = (unknown(n) for n in ("c1", "y", "h", "u"))
    with given(c1 > 0, h > 0, y > 0, u > 0, y * u == 1, c1 * y < 5 * h):
        return show(c1 < 5 * h * u, using=[(5 * h - c1 * y) * u])


@theorem
def inputs_from_notes_185_and_the_h64_exclusion():
    """Named inputs, not shown here."""
    sorry("H64: for p < p0, |E+1/2| <= eta p^2, h* = exp(-a/p^3) <= d <= d0, no safe segment goes 5d -> 2d or 2d -> 5d")
    sorry("H61 (2): D(t) = -rho B_ph/p^2 + O(p^4 xi^3) on a safe prefix of length >= 40, and t <= C1 xi_ph")
    sorry("H62 angular equations (note 185 section 3): (3) with remainder O(p^4 W^3), psi' = 1 + O(p^4) in chi when e >= 1/2")
    sorry("H62 drift: |dt/dchi| = O(p^-5 exp(-b0/p^3)) along the slow equations, F alone, with a < b0")
    return True
