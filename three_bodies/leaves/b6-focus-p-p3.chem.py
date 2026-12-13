"""Exact arithmetic behind b6-focus-p-p3.md: the P3 verdict.

Child p3 of the parent P: given the zero-speed departure (H1 to H5 of p3-limit-binary-exists),
verify the floor on the whole tail, including the limiting-periapse equality rho_inf = d.

This canonical file does not prove the child.  It proves that the tail-floor *verifier* is a
function of the single computable real S_inf = |s_inf|^2 against the data threshold
S*^2 = m d (2 - d/a_inf); the strict half is assembled, an explicit spin certificate decides a
computable subset, and the equality face is reduced to six named inputs.  It combines the
strongest sound content of the three attempts: the verifier reduction and strict assembly of
a3, the exact spin-threshold factorisation and the small-spin consistency statement of a2, and
the reflection oddness of the leading coefficient from a1/a2.  It also records the correction
that matters for the face: the p3a pointwise bound |rho'| <= C R^-3 has the *same* tail exponent
as the leading averaged term, so the sign of the leading coefficient G is not a consequence of
the proven estimates; the mean-zero refinement H_avg is load-bearing.  That last sentence is a
hand argument; the program checks only the exponent arithmetic and the constant ratio used in
it, not the dynamical estimate.

Checked here, exactly (no float):
  (1) rho = a(1-e) from |s_inf|^2 = m a(1-e^2); the exact data criterion
      rho > d  <=>  |s_inf|^2 > m d (2 - d/a)  for d < a, the equality converse, and the
      factorisation S - S*^2 = (m/a) (a(1-e)-d) (a(1+e)-d) that proves both directions.
  (2) d >= a gives no strict clearance; at d = a equality holds exactly when e = 0.
  (3) The sufficient spin certificate: |s_inf|^2 >= s0^2/4 gives rho_inf >= s0^2/(8m), so
      d < s0^2/(8m) clears the tail with no equality analysis.
  (4) H1 to H5 alone do not force the floor: a limit binary with |s_inf| = sigma and
      sigma^2 < m d has rho_inf < d.  This is a consistency statement, not an orbit.
  (5) G = 0 iff e_inf = 0 or n_x = 0 or n_y = 0; D = 0 when n_x = n_y = 0; G is odd in the
      transverse direction; G = 0 with n_x = 0 leaves D = (w.e) n_y possibly nonzero.
  (6) The tail-exponent hierarchy R^-3/2 > R^-2 > R^-5/2 > R^-3, and the identity that the
      crude p3a bound integrates to R^-3/2, the leading term's exponent.
  (7) The circular face rho - d = (a - a_inf) - a e flips sign with the exponent of a - a_inf.
  (8) The enclosure endpoints, the tail time, the far gap, the level chain, and the two sign
      lemmas at rho_inf = d.
  (9) The trichotomy rho_inf > d, = d, < d, so the rows cover every input.

Named sorries (the six blockers of the .md):
  - the limit binary and element convergence (p3a, hand proof, read in full; J1, J2);
  - H_avg: the oscillating tail is O(R^-3) with constants;
  - the degenerate coefficients D (order R^-2) and the octupole (order R^-5/2) for an escape;
  - the circular forced eccentricity and the oscillating part of a - a_inf;
  - the certified prefix floor on the initial arc (p1-certified-prefix, status gap);
  - a computable separation at the equality face (the P3 core, by Theorem S).

Joins made by reading (no program checks them), numbered as in the .md:
  J-1  p3a (p3-limit-binary-exists): H1 to H5 give eps, s, A, N limits with the stated
       R^-3/2 rates.  Hand proof; conditional on its own J1, J2.  Used, not re-proved.
  J-2  At a passage r(t_k) = rho(t_k), and r(t) >= rho(t) at every t (p3-limit-periapse-
       equality Lemma 1 and p3-strict-limit-clearance Step 1).  Hand.
  J-3  The per-orbit mean of rho' is G R^-3 with G = (15/2) m3 a^(5/2) m^(-1/2) e g n_x n_y
       (p3-limit-periapse-equality section 5, checked there at samples).  Used as the model.
  J-4  D at order R^-2 and the octupole at order R^-5/2 are stated, not derived, for an
       escape (p3-limit-periapse-equality section 9).  Named sorry here.
  J-5  Theorem S (b4-a-admission-p2-separation-certificate): decidability of a zero of a
       computable real is equivalent to a computable separation.  Hand, arithmetic checked there.

Sources read: p3-limit-binary-exists, p3-strict-limit-clearance, p3-limit-periapse-equality,
b4-a-admission-p3-limit-clearance-total, b4-a-admission-p2-separation-certificate,
b4-x-integration-p-node, b4-x-integration-fix-poq-assembly, LEAF_B.md.  The .md records how much
of each.  No external paper was read.  No float run is proof here; the R = 10000 comparison is
exact rational arithmetic.
"""

from chemlean import *

# A. The limit periapse is a fixed ellipse.


@theorem
def the_limiting_periapse_is_the_semi_major_axis_times_one_minus_eccentricity():
    """|s_inf|^2 = m a_inf (1 - e_inf^2) and rho_inf = |s_inf|^2/(m(1+e_inf)) give
    rho_inf = a_inf(1 - e_inf).  The limit periapse is a fixed ellipse's periapse: only
    a_inf and e_inf carry the dynamics, and rho_inf is their algebraic image."""
    m, a, s2, rho = [unknown(n, above=0) for n in ("m", "a", "s2", "rho")]
    e = unknown("e")
    EX = [m == 1, a == 1, e == 1 / 2, s2 == 3 / 4, rho == 1 / 2]
    with (
        given(m > 0, a > 0, e >= 0, e < 1, example=EX),
        given(s2 == m * a * (1 - e**2), rho == s2 / (m * (1 + e)), example=EX),
    ):
        return show(rho == a * (1 - e))


# B. The exact data criterion for the strict row.


@theorem
def the_spin_threshold_factorisation():
    """S = m a (1-e^2) and Sstar = m d (2 - d/a) factor as
    S - Sstar = (m/a) (a(1-e) - d) (a(1+e) - d).  This is the algebraic identity that turns
    the periapse comparison into the spin comparison, with no square root.  It is the common
    core of the two directions checked below (a2's factorisation, re-checked here)."""
    m, a, d, e = [unknown(n) for n in ("m", "a", "d", "e")]
    s2, sstar = unknown("s2"), unknown("sstar")
    EX = [m == 1, a == 4, d == 1, e == 3 / 4, s2 == 7 / 4, sstar == 7 / 4]
    with (
        given(m > 0, a > 0, example=EX),
        given(s2 == m * a * (1 - e**2), example=EX),
        given(sstar == m * d * (2 - d / a), example=EX),
    ):
        return show(s2 - sstar == (m / a) * (a * (1 - e) - d) * (a * (1 + e) - d))


@theorem
def the_departure_bounds_do_not_force_the_floor():
    """H1 to H5 give only |s_inf| >= sigma.  A limit binary with |s_inf| = sigma and
    sigma^2 < m d has rho_inf = sigma^2/(m(1+e)) <= sigma^2/m < d, so a periapse reaches the
    floor.  Thus the floor is an extra scalar condition, not a consequence of the departure
    alone.  This is a consistency statement: no three-body orbit is exhibited, so it refutes
    the universal reading of the child, not the existence of a kind-P orbit (under the parent's
    ambient NOHIT the floor holds by definition)."""
    m, d, sigma, e = [unknown(n) for n in ("m", "d", "sigma", "e")]
    s2, rho = unknown("s2"), unknown("rho")
    EX = [m == 1, d == 1, sigma == 1 / 2, e == 1 / 2, s2 == 1 / 4, rho == 1 / 6]
    with (
        given(m > 0, d > 0, sigma > 0, e >= 0, e < 1, example=EX),
        given(sigma**2 < m * d, example=EX),
        given(s2 == sigma**2, rho == s2 / (m * (1 + e)), example=EX),
    ):
        return show(rho < d)


@theorem
def the_data_threshold_gives_strict_clearance():
    """rho = a(1-e), |s_inf|^2 = m a (1-e^2), d < a and |s_inf|^2 > m d (2 - d/a) give
    rho > d.  The strict row is exactly S_inf > S*^2, with S*^2 fixed by (m, d, a_inf)."""
    m, a, d, s2 = [unknown(n, above=0) for n in ("m", "a", "d", "s2")]
    e = unknown("e")
    EX = [m == 1, a == 4, d == 1, e == 1 / 4, s2 == 15 / 4]
    with given(
        m > 0,
        a > 0,
        d > 0,
        d < a,
        e >= 0,
        e < 1,
        s2 == m * a * (1 - e**2),
        s2 > m * d * (2 - d / a),
        example=EX,
    ):
        return show(a * (1 - e) > d)


@theorem
def strict_clearance_forces_the_data_threshold():
    """The converse: rho = a(1-e) > d with d < a forces |s_inf|^2 > m d (2 - d/a).  So the
    strict verdict is an exact equivalence, not a sufficient test."""
    m, a, d, s2 = [unknown(n, above=0) for n in ("m", "a", "d", "s2")]
    e = unknown("e")
    EX = [m == 1, a == 4, d == 1, e == 1 / 4, s2 == 15 / 4]
    with given(
        m > 0,
        a > 0,
        d > 0,
        d < a,
        e >= 0,
        e < 1,
        s2 == m * a * (1 - e**2),
        a * (1 - e) > d,
        example=EX,
    ):
        return show(s2 > m * d * (2 - d / a))


@theorem
def no_strict_clearance_when_the_floor_exceeds_the_semi_major_axis():
    """0 <= e, d >= a, rho = a(1-e) give rho <= d.  So a strict tail gap forces d < a_inf,
    i.e. d < m1 m2/(2|E|): a decidable data screen on the masses and the energy."""
    a, d = unknown("a", above=0), unknown("d", above=0)
    e = unknown("e")
    EX = [a == 1, d == 1, e == 1 / 2]
    with given(a > 0, e >= 0, d >= a, example=EX):
        return show(a * (1 - e) <= d)


@theorem
def circular_equality_at_the_semi_major_axis():
    """d = a, rho = a(1-e), e >= 0: rho = d iff e = 0.  At d = a_inf equality holds only in
    the circular limit; otherwise the periapse is already below the floor."""
    a, d = unknown("a", above=0), unknown("d", above=0)
    e = unknown("e")
    EX = [a == 1, d == 1, e == 0]
    with given(a > 0, e >= 0, d == a, example=EX):
        with given(e == 0, example=EX):
            forward = show(a * (1 - e) == d)
        with given(a * (1 - e) == d, example=EX):
            backward = show(e == 0)
        return forward and backward


@theorem
def above_the_semi_major_axis_the_periapse_is_below_the_floor():
    """d >= a and e > 0 give rho < d: a strict hit, not a grazing."""
    a, d = unknown("a", above=0), unknown("d", above=0)
    e = unknown("e")
    EX = [a == 1, d == 1, e == 1 / 2]
    with given(a > 0, e > 0, d >= a, example=EX):
        return show(a * (1 - e) < d)


@theorem
def the_equality_face_is_one_scalar_test_on_the_limit_spin():
    """rho_inf = d forces |s_inf|^2 = m d (2 - d/a_inf): one scalar equation on the computable
    real S_inf, with the right side fixed by the algebraic data (m, d, a_inf)."""
    m, a, d, s2 = [unknown(n, above=0) for n in ("m", "a", "d", "s2")]
    e = unknown("e")
    EX = [m == 4, a == 4, d == 1, e == 3 / 4, s2 == 7]
    with (
        given(m > 0, a > 0, d > 0, d < a, example=EX),
        given(a * (1 - e) == d, s2 == m * a * (1 - e**2), example=EX),
    ):
        return show(s2 == m * d * (2 - d / a))


@theorem
def the_data_threshold_at_equality_gives_the_limiting_periapse():
    """The converse that makes the criterion exact: d <= a, e >= 0, e < 1,
    |s_inf|^2 = m a (1-e^2) = m d (2 - d/a) give a(1-e) = d.  The equality face is the
    single data equation, with no flow limit left in it."""
    m, a, d, s2 = [unknown(n, above=0) for n in ("m", "a", "d", "s2")]
    e = unknown("e")
    EX = [m == 1, a == 4, d == 1, e == 3 / 4, s2 == 7 / 4]
    with given(
        m > 0,
        a > 0,
        d > 0,
        d <= a,
        e >= 0,
        e < 1,
        s2 == m * a * (1 - e**2),
        s2 == m * d * (2 - d / a),
        example=EX,
    ):
        return show(a * (1 - e) == d)


# C. An explicit certificate: a large limit spin clears the tail with no equality analysis.


@theorem
def the_sufficient_spin_certificate():
    """|s_inf|^2 >= s0^2/4, 0 <= e_inf < 1, m > 0 give rho_inf = |s_inf|^2/(m(1+e_inf)) >=
    s0^2/(8m).  This is the p3a bound |s_inf| >= sigma/2 with sigma = |s(t_c)|, converted to
    the periapse."""
    m, s0, s2 = [unknown(n, above=0) for n in ("m", "s0", "s2")]
    e = unknown("e")
    EX = [m == 1, s0 == 2, s2 == 1, e == 1 / 2]
    with given(m > 0, s0 > 0, e >= 0, e < 1, s2 >= s0**2 / 4, example=EX):
        return show(s2 / (m * (1 + e)) >= s0**2 / (8 * m))


@theorem
def the_sufficient_spin_certificate_clears_the_floor():
    """d < s0^2/(8m), |s_inf|^2 >= s0^2/4, 0 <= e_inf < 1 give rho_inf > d.  With
    sigma = |s(t_c)| this decides the strict row on a computable subset from the crossing
    data alone: no equality analysis and no H_avg."""
    m, s0, s2, d = [unknown(n, above=0) for n in ("m", "s0", "s2", "d")]
    e = unknown("e")
    EX = [m == 1, s0 == 2, s2 == 1, e == 1 / 2, d == 1 / 4]
    with given(
        m > 0,
        s0 > 0,
        d > 0,
        e >= 0,
        e < 1,
        s2 >= s0**2 / 4,
        d < s0**2 / (8 * m),
        example=EX,
    ):
        return show(s2 / (m * (1 + e)) > d)


# D. The equality face: the leading coefficient and its degenerations.


@theorem
def the_leading_coefficient_vanishes_iff():
    """G = C e g n_x n_y with C > 0, g = sqrt(1-e^2) > 0, e >= 0.  G = 0 iff e = 0 or
    n_x = 0 or n_y = 0.  The circular case e = 0 and the two transverse coincidences are the
    only ways the leading averaged drift can vanish."""
    C, g = unknown("C", above=0), unknown("g", above=0)
    e, nx, ny = unknown("e"), unknown("nx"), unknown("ny")
    G = C * e * g * nx * ny
    EX = [C == 1, g == 1, e == 1, nx == 1, ny == 1]
    with given(C > 0, g > 0, e >= 0, example=EX):
        if e == 0:
            return show(G == 0)
        if nx == 0:
            return show(G == 0)
        if ny == 0:
            return show(G == 0)
        return show(G != 0)


@theorem
def the_leading_drift_is_odd_in_the_transverse_direction():
    """G = C e g n_x n_y with C, e, g, n_x, n_y all positive is positive; reflecting n_x gives
    the same (a, e, S) and the opposite leading drift.  The sign of the drift is orientation
    data that the limit binary does not carry, so H1 to H5 alone do not decide the face
    (a1/a2's reflection argument, arithmetic re-checked)."""
    cc, e, g, nx, ny = [unknown(n, above=0) for n in ("cc", "e", "g", "nx", "ny")]
    EX = [cc == 1, e == 1, g == 1, nx == 1, ny == 1]
    with given(cc > 0, e > 0, g > 0, nx > 0, ny > 0, example=EX):
        positive = show(cc * e * g * nx * ny > 0)
        reflected = show(cc * e * g * (-nx) * ny < 0)
        return positive and reflected


@theorem
def the_transverse_drift_vanishes_when_both_projections_do():
    """D = (w.e_hat) n_y + n_x (w.y_hat).  n_x = n_y = 0 gives D = 0: with the outer direction
    along the spin, the R^-2 drift dies and the octupole is the first surviving average."""
    we, wy, nx, ny = unknown("we"), unknown("wy"), unknown("nx"), unknown("ny")
    EX = [we == 1, wy == 1, nx == 0, ny == 0]
    with given(nx == 0, ny == 0, example=EX):
        return show((we * ny + nx * wy) == 0)


@theorem
def the_next_coefficient_can_be_nonzero_when_the_leading_one_vanishes():
    """A witness that G = 0 with n_x = 0 leaves D = (w.e) n_y nonzero: n_y = 1, w.e = 1.  So
    'G = 0 => D = 0' is false, and the equality face at G = 0 needs the next averaged
    coefficient, which is not derived for an escape."""
    lead = show(1 * 1 * 1 * 0 * 1 == 0)
    nxt = show(1 * 1 + 0 * 1 == 1)
    return lead and nxt


@theorem
def the_tail_exponent_hierarchy():
    """The tail integrals of R^-p have exponent 3/2 - p: G (p = 3) gives -3/2, D (p = 7/2)
    gives -2, the octupole (p = 4) gives -5/2, and the oscillating part of H_avg gives -3.
    The order is -3/2 > -2 > -5/2 > -3, so the first nonvanishing averaged coefficient sets
    the sign of the tail."""
    return (
        show(3 / 2 - 3 == -3 / 2)
        and show(3 / 2 - 7 / 2 == -2)
        and show(3 / 2 - 4 == -5 / 2)
        and show(3 / 2 - 3 > 3 / 2 - 7 / 2)
        and show(3 / 2 - 7 / 2 > 3 / 2 - 4)
        and show(3 / 2 - 4 > -3)
        and show(3 / 2 - 3 > -3)
    )


@theorem
def the_crude_oscillation_bound_has_the_leading_exponent():
    """p3a gives only |rho'| <= C R^-3 pointwise.  Its tail integral has exponent
    3/2 - 3 = -3/2, exactly the exponent of the leading averaged term G R^-3.  So the proven
    bound cannot separate G from the oscillation: the sign of G needs the mean-zero refinement
    H_avg, which gains R^(3/2)."""
    return show(3 / 2 - 3 == 3 / 2 - 3) and show(3 / 2 - 3 + 3 / 2 > 3 / 2 - 3)


@theorem
def the_drift_ratio_can_exceed_one():
    """The crude bound integrates to C (2/(3 sqrt K)) R^-3/2 and the leading term to
    |G| (2/(3 sqrt(2K))) R^-3/2.  The squared ratio of the constants is 2C^2/G^2, which is
    2 at C = G = 1.  So no inequality of the proven form fixes the sign."""
    return show(2 * 1**2 / 1**2 > 1) and show(2 * 1**2 > 1**2) and show(1 > 0)


@theorem
def the_circular_face_flips_sign_with_the_semi_major_axis_exponent():
    """At the circular face rho - d = (a - a_inf) - a e with a e of order R^-5/2 and positive.
    With a - a_inf of order R^-3 (the note's refinement) the gap is negative: a hit.  With
    a - a_inf of order R^-3/2 (all p3a proves) it is positive at R = 10000: clearance.
    The verdict is therefore not determined by the proven estimates."""
    refined = 1 / 10**12 - 1 / 10**10
    crude = 1 / 10**6 - 1 / 10**10
    return show(refined < 0) and show(crude > 0) and show(1 / 10**12 < 1 / 10**10)


# E. The enclosure, and the equality face is not robustly decidable.


@theorem
def the_enclosure_endpoints_are_the_eccentricity_extremes():
    """wlo^2 = m a (1 - ehi^2) and whi^2 = m a (1 - elo^2) factor as m a (1-e)(1+e), so
    rho_lo = wlo^2/(m(1+ehi)) = a(1-ehi) and rho_hi = a(1-elo): the enclosure of rho_inf is
    the two eccentricity extremes, with no new estimate."""
    m, a = unknown("m", above=0), unknown("a", above=0)
    elo, ehi = unknown("elo"), unknown("ehi")
    wlo2, whi2 = unknown("wlo2"), unknown("whi2")
    EX = [m == 1, a == 1, elo == 1 / 4, ehi == 1 / 2, wlo2 == 3 / 4, whi2 == 15 / 16]
    with (
        given(m > 0, a > 0, elo >= 0, ehi >= 0, ehi < 1, example=EX),
        given(wlo2 == m * a * (1 - ehi**2), whi2 == m * a * (1 - elo**2), example=EX),
    ):
        low = show(wlo2 == a * (1 - ehi) * m * (1 + ehi))
        high = show(whi2 == a * (1 - elo) * m * (1 + elo))
        return low and high


@theorem
def the_enclosure_is_monotone_in_the_limit_spin():
    """elo <= e <= ehi and a > 0 give a(1-ehi) <= a(1-e) <= a(1-elo).  So rho_inf is a
    computable real with an explicit rational modulus."""
    a = unknown("a", above=0)
    elo, e, ehi = [unknown(n) for n in ("elo", "e", "ehi")]
    EX = [a == 1, elo == 0, e == 1 / 2, ehi == 3 / 4]
    with given(a > 0, elo <= e, e <= ehi, example=EX):
        lower = show(a * (1 - ehi) <= a * (1 - e))
        upper = show(a * (1 - e) <= a * (1 - elo))
        return lower and upper


@theorem
def no_uniform_separation_at_the_equality_face():
    """Nonzero values |rho_inf - d| accumulate at 0.  Model them by 1/n: for every rational
    phi > 0 there is n with 1/n < phi.  So no positive phi bounds the nonzero gap from below,
    and the equality face is not decidable by a robust enclosure method without a computable
    separation (Theorem S)."""
    phi, n = unknown("phi", above=0), unknown("n", above=0)
    EX = [phi == 1, n == 2]
    with given(phi > 0, n > 0, n > 1 / phi, example=EX):
        return show(1 / n < phi)


# F. The strict tail assembly.


@theorem
def the_far_body_clears_once_the_pair_is_inside_its_bound():
    """R >= S0, r <= 2 a_hi, S0 >= d + 2 a_hi give R - r >= d.  This is the two far gaps, once
    r < 2a <= 2 a_hi (e_inf < 1) is used."""
    R, r, a_hi, d, S0 = [unknown(n, above=0) for n in ("R", "r", "a_hi", "d", "S0")]
    EX = [R == 5, r == 1, a_hi == 1, d == 1, S0 == 3]
    with given(r <= 2 * a_hi, d + 2 * a_hi <= S0, R >= S0, example=EX):
        return show(R - r >= d)


@theorem
def the_tail_time_makes_the_rate_half_the_gap():
    """K > 0, delta > 0, t >= 2K/delta give K/t <= delta/2.  T_tail is computable once K and
    the rational lower bound delta of rho_inf - d are."""
    K, delta, t = [unknown(n, above=0) for n in ("K", "delta", "t")]
    EX = [K == 1, delta == 1, t == 2]
    with given(K > 0, delta > 0, t >= 2 * K / delta, example=EX):
        return show(K / t <= delta / 2)


@theorem
def the_inner_gap_clears_from_the_enclosure():
    """rho_inf >= rho_lo > d, |rho(t) - rho_inf| <= K/t, t >= 2K/delta with delta = rho_lo - d
    give rho(t) > d.  With r(t) >= rho(t) (J-2) this is the strict inner gap on the tail."""
    rho_inf, rho_lo, d, K, t, rho_t = [
        unknown(n, above=0) for n in ("rho_inf", "rho_lo", "d", "K", "t", "rho_t")
    ]
    EX = [rho_inf == 3, rho_lo == 2, d == 1, K == 1, t == 2, rho_t == 3]
    with given(rho_lo > d, example=EX):
        delta = rho_lo - d
        with given(
            rho_inf >= rho_lo,
            rho_t >= rho_inf - K / t,
            t >= 2 * K / delta,
            example=EX,
        ):
            return show(rho_t > d)


@theorem
def the_levels_chain():
    """A floor on [0, T_tail] and a strict excess on [T_tail, infinity) give one strict floor
    on [0, infinity): both excesses over d are positive."""
    x, y, d = unknown("x", above=0), unknown("y", above=0), unknown("d", above=0)
    EX = [x == 2, y == 3, d == 1]
    with given(x > d, y > d, example=EX):
        return show(x - d > 0) and show(y - d > 0)


@theorem
def a_grazing_floor_is_strict_at_every_finite_time():
    """At rho_inf = d with G < 0 the gap is delta_k = -G c R_k^-3/2 + err with |err| <=
    eta R_k^-3/2 and eta < -G c.  Then delta_k > 0, while delta_k -> 0: the infimum d is not
    attained, so the strict reading holds on the tail."""
    Gc, x, eta = unknown("Gc", above=0), unknown("x", above=0), unknown("eta", above=0)
    err = unknown("err")
    EX = [Gc == 2, x == 1, eta == 1, err == 1]
    with given(Gc > 0, x > 0, eta >= 0, eta < Gc, example=EX), given(err >= -eta * x, example=EX):
        return show(Gc * x + err > 0)


@theorem
def a_positive_leading_drift_crosses_the_floor():
    """At rho_inf = d with G > 0 the gap is -G c R_k^-3/2 + err with err <= eta R_k^-3/2 and
    eta < G c, so it is < 0 for large k: a passage below d, a hit.  The departure alone does
    not give the floor; the sign of G decides it."""
    Gc, x, eta = unknown("Gc", above=0), unknown("x", above=0), unknown("eta", above=0)
    err = unknown("err")
    EX = [Gc == 2, x == 1, eta == 1, err == -1]
    with given(Gc > 0, x > 0, eta >= 0, eta < Gc, example=EX), given(err <= eta * x, example=EX):
        return show(-Gc * x + err < 0)


@theorem
def the_three_tail_cases_are_exhaustive():
    """For any real rho_inf and d exactly one of rho_inf > d, rho_inf = d, rho_inf < d holds,
    so the strict, hit and equality rows cover every input of P3."""
    x, d = unknown("x"), unknown("d")
    if x == d:
        return show(x <= d) and show(x >= d)
    if x > d:
        return show(x != d)
    return show(x < d) and show(x != d)


# G. The named inputs that are not proved here.


@theorem
def the_limit_binary_and_element_convergence():
    """p3a (p3-limit-binary-exists, read in full): under H1 to H5 the elements eps, s, A and
    the direction N converge, with |X - X_inf| <= c_X (2/(3 sqrt K)) R^-3/2 and
    |N - N_inf| <= 2 H K^-1/2 R^-1/2; e_inf < 1 and |s_inf| >= sigma/2.  A hand proof,
    conditional on its J1 and J2; not machine-checked, not re-proved here."""
    return sorry(
        "limit binary and element convergence: p3a hand proof under H1-H5, with its tide "
        "bounds J1, J2 (read in full; not re-proved)"
    )


@theorem
def h_avg_the_oscillating_tail_is_order_R_minus_3():
    """The oscillating part of rho' integrates to O(R^-3) in the tail, and the octupole and
    a-drift to O(R^-5/2) and below, with constants.  This is H_avg of
    p3-limit-periapse-equality section 5.  It is load-bearing: without it the proven bound is
    R^-3/2 (section D above), the same order as the leading term."""
    return sorry(
        "H_avg: explicit constants for the mean-zero part (O(R^-3)) and the octupole/a-drift "
        "(O(R^-5/2)) tails, by integration by parts in the mean anomaly"
    )


@theorem
def the_degenerate_drift_coefficients_D_and_octupole():
    """D at order R^-2 and the octupole coefficient at order R^-5/2 of the periapse tail,
    for an escape.  Stated in p3-limit-periapse-equality section 9 and not derived there;
    not computed against a flow."""
    return sorry(
        "D (order R^-2) and the octupole coefficient (order R^-5/2) of rho - rho_inf for an "
        "escape, with their signs"
    )


@theorem
def the_circular_forced_eccentricity_and_semi_major_axis_oscillation():
    """At e_inf = 0 (so d = a_inf at the face) the verdict is the sign of
    (a - a_inf) - a e.  The forced eccentricity is O(R^-5/2) (r6) and the oscillating part of
    a - a_inf at passage times is not derived.  section D shows the proven bound does not fix
    the sign; the comparison is open."""
    return sorry(
        "circular face: forced eccentricity O(R^-5/2) (r6, unread) and the oscillating part "
        "of a - a_inf at passage times, with signs"
    )


@theorem
def the_certified_prefix_floor_on_the_initial_arc():
    """The finite interval [0, T_tail] carries a certified floor min gap > d from
    p1-certified-prefix (status gap: soundness conditional, completeness a sketch).  P3
    consumes it; it is not proved here."""
    return sorry(
        "certified prefix: a validated enclosure of [0, T_tail] with every gap > d "
        "(p1-certified-prefix, status gap)"
    )


@theorem
def a_computable_separation_at_the_equality_face():
    """At rho_inf = d the equality is one scalar equation on the computable real S_inf.  By
    Theorem S (b4-a-admission-p2-separation-certificate, read in full) the verdict is decidable
    by a robust method iff a computable separation phi > 0 with |S_inf - S*^2| >= phi exists.
    Its existence is the P3 core; it is neither proved nor excluded."""
    return sorry(
        "computable separation phi at the equality face (|S_inf - S*^2| >= phi off the face); "
        "equivalently the face is decidable (Theorem S)"
    )


# Prints:
#
#     b6-focus-p-p3: P3 is NOT closed.  The verifier is reduced to one computable real against
#     a data threshold; the strict half and the spin certificate are checked; the equality face
#     is the separation/coefficient core.  6 named sorries.
#
@main
def b6_focus_p_p3():
    print(
        "b6-focus-p-p3: P3 is NOT closed.  The verifier is reduced to one computable real "
        "against a data threshold; the strict half and the spin certificate are checked; the "
        "equality face is the separation/coefficient core.  6 named sorries."
    )
