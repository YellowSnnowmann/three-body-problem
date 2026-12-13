"""Lemma b6-focus-p-p3-a2: independent attempt 2 on child p3 of parent P.

The child (P3 of LEAF_B.md): given a zero-speed departure (H1 to H5 of
p3-limit-binary-exists), verify the floor on the whole tail, including equality at the
limiting periapse rho_inf = d.

What this program proves, self-contained and with no sorry:

  A. The floor is one scalar threshold.  With a = a_inf, e = e_inf, S = |s_inf|^2,
     Sstar = m d (2 - d / a), the periapse rho = a(1-e) is at least d exactly when
     S is at least Sstar, and equals d exactly when S equals Sstar.  This unifies the
     strict case and the equality face into one comparison of a computable real with
     fixed algebraic data.

  B. An effective two-sided enclosure of rho_inf from an enclosure of |s_inf|:
     S/(2m) <= rho <= S/m, so S in [w_lo^2, w_hi^2] gives rho in [w_lo^2/(2m), w_hi^2/m],
     and the threshold form of the same.

  C. The hypotheses H1 to H5 do NOT by themselves force the floor: a limit binary with
     |s_inf| = sigma and sigma^2 < m d has rho_inf < d (a hit).  So the floor is an
     extra scalar condition, not a consequence of the departure.

  D. At exact limiting-periapse equality the leading averaged drift sets the verdict, and
     its sign is odd under a reflection that fixes (a, e, S) and therefore fixes the
     limit binary: G > 0 gives a hit, G < 0 gives grazing clearance.  The limit binary
     does not determine the floor verdict on the equality face.

  E. The circular limit e = 0 kills the leading drift identically; the next orders are the
     named, un-derived coefficients, so the equality face at e = 0 is not finitely closed.

  F. No uniform positive separation exists at the face (model 1/n).

It does NOT check the analytic inputs: the convergence of the limit binary (P3a), the
averaged-drift expansion H_avg, the R^-2 and octupole coefficients for an escape, the
circular forced eccentricity, or the certified prefix.  Those are named as the precise
blockers in the .md, not hidden as steps of these theorems.  No float is used.

Joins made by reading (no program checks them), numbered as in the .md:
  J-1  p3-limit-binary-exists: under H1 to H5 the elements converge, rho(t) -> rho_inf,
       |s_inf| >= sigma/2, rho_inf >= sigma^2/(8m).  A hand proof; not re-proved here.
  J-2  p3-limit-periapse-equality Lemma 1: at a periapse passage r(t_k) = rho(t_k).
  J-3  The averaged drift G = (15/2) m3 a^(5/2) m^(-1/2) e sqrt(1-e^2) n_x n_y is the
       leading R^-3 coefficient of rho' (its section 5).  Used as a model C e sqrt(1-e^2) n_x n_y.
  J-4  The next coefficients D (order R^-2) and the octupole (order R^(-5/2)) are stated,
       not derived, for an escape (its section 9).  Not checked here.
  J-5  H_prefix (p1-certified-prefix): the floor on the finite prefix.  Status gap.

Sources read: b4-x-integration-p-node, b4-x-integration-fix-poq-assembly,
b4-a-admission-p2-separation-certificate, b4-a-admission-p3-limit-clearance-total,
p3-limit-binary-exists, p3-strict-limit-clearance, p3-limit-periapse-equality,
p1-certified-prefix (headers), b6-focus-p-p3-a1, LEAF_B.  No paper was read.
"""

from chemlean import *

# A. The floor is one scalar threshold on the limit spin.


@theorem
def the_floor_in_the_eccentricity_form():
    """a > 0, e <= 1 - d/a give a(1-e) >= d. The strict-face floor is linear in e."""
    a, d, e = unknown("a", above=0), unknown("d", above=0), unknown("e")
    EX = [a == 4, d == 1, e == 3 / 4]
    with given(a > 0, d > 0, e <= 1 - d / a, example=EX):
        return show(a * (1 - e) >= d)


@theorem
def the_eccentricity_form_from_the_floor():
    """a > 0 and a(1-e) >= d give e <= 1 - d/a. The floor condition is exactly an upper
    bound on the limit eccentricity."""
    a, d, e = unknown("a", above=0), unknown("d", above=0), unknown("e")
    EX = [a == 4, d == 1, e == 3 / 4]
    with given(a > 0, a * (1 - e) >= d, example=EX):
        return show(e <= 1 - d / a)


@theorem
def the_spin_threshold_factorisation():
    """S = m a (1-e^2) and Sstar = m d (2 - d/a) factor as
    S - Sstar = (m/a) (a(1-e) - d) (a(1+e) - d). This is the algebraic identity that
    turns the periapse comparison into the spin comparison, with no square root."""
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
def the_floor_holds_above_the_spin_threshold():
    """S = m a (1-e^2), Sstar = m d (2 - d/a), and S >= Sstar, with e >= 0 and d <= a, give
    a(1-e) >= d. So the strict clearance rho_inf >= d is exactly the spin comparison
    |s_inf|^2 >= m d (2 - d/a)."""
    m, a, d, e = [unknown(n) for n in ("m", "a", "d", "e")]
    s2, sstar = unknown("s2"), unknown("sstar")
    EX = [m == 1, a == 4, d == 1, e == 3 / 4, s2 == 7 / 4, sstar == 7 / 4]
    with (
        given(m > 0, a > 0, d > 0, d <= a, e >= 0, example=EX),
        given(s2 == m * a * (1 - e**2), sstar == m * d * (2 - d / a), example=EX),
        given(s2 >= sstar, example=EX),
    ):
        return show(a * (1 - e) >= d)


@theorem
def the_floor_fails_below_the_spin_threshold():
    """The other side: S <= Sstar gives a(1-e) <= d. Together with the forward theorem this is
    the equivalence floor <=> spin threshold, so the equality rho_inf = d is exactly S = Sstar."""
    m, a, d, e = [unknown(n) for n in ("m", "a", "d", "e")]
    s2, sstar = unknown("s2"), unknown("sstar")
    EX = [m == 1, a == 4, d == 1, e == 9 / 10, s2 == 19 / 25, sstar == 7 / 4]
    with (
        given(m > 0, a > 0, d > 0, d <= a, e >= 0, example=EX),
        given(s2 == m * a * (1 - e**2), sstar == m * d * (2 - d / a), example=EX),
        given(s2 <= sstar, example=EX),
    ):
        return show(a * (1 - e) <= d)


@theorem
def the_spin_threshold_follows_from_the_floor():
    """The converse: a(1-e) >= d gives S >= Sstar. With the forward theorem this is
    floor <=> spin threshold. The two factors are a(1-e)-d >= 0 and a(1+e)-d >= 0."""
    m, a, d, e = [unknown(n) for n in ("m", "a", "d", "e")]
    s2, sstar = unknown("s2"), unknown("sstar")
    EX = [m == 1, a == 4, d == 1, e == 1 / 2, s2 == 3, sstar == 7 / 4]
    with (
        given(m > 0, a > 0, d > 0, d <= a, e >= 0, example=EX),
        given(s2 == m * a * (1 - e**2), sstar == m * d * (2 - d / a), example=EX),
        given(a * (1 - e) >= d, example=EX),
    ):
        return show(s2 >= sstar)


@theorem
def the_equality_face_is_the_spin_threshold():
    """S = Sstar gives a(1-e) = d, and conversely a(1-e) = d gives S = Sstar. So the equality
    rho_inf = d is exactly the spin equality |s_inf|^2 = m d (2 - d/a): one comparison of a
    computable real with fixed algebraic data, with no extra case."""
    m, a, d, e = [unknown(n) for n in ("m", "a", "d", "e")]
    s2, sstar = unknown("s2"), unknown("sstar")
    EX = [m == 1, a == 4, d == 1, e == 3 / 4, s2 == 7 / 4, sstar == 7 / 4]
    with (
        given(m > 0, a > 0, d > 0, d <= a, e >= 0, example=EX),
        given(s2 == m * a * (1 - e**2), sstar == m * d * (2 - d / a), example=EX),
        given(s2 == sstar, example=EX),
    ):
        return show(a * (1 - e) == d)


# B. An effective enclosure of rho_inf from an enclosure of |s_inf|.


@theorem
def the_limit_periapse_is_bracketed_by_the_limit_spin():
    """With S = |s_inf|^2 = m a (1-e^2) and 0 <= e < 1, rho_inf = S/(m(1+e)) satisfies
    S/(2m) <= rho_inf <= S/m. So an enclosure of |s_inf| gives an effective enclosure of
    rho_inf with the explicit factors 1/2 and 1. No separation is needed for the enclosure."""
    m, e, s2 = unknown("m", above=0), unknown("e"), unknown("s2", above=0)
    rho = unknown("rho")
    EX = [m == 1, e == 1 / 2, s2 == 3, rho == 2]
    with (
        given(m > 0, e >= 0, e < 1, s2 > 0, example=EX),
        given(rho == s2 / (m * (1 + e)), example=EX),
    ):
        lower = show(s2 / (2 * m) <= rho)
        upper = show(rho <= s2 / m)
        return lower and upper


@theorem
def an_enclosure_of_the_spin_above_the_threshold_decides_clearance():
    """If the lower end S_lo of a rational enclosure of S = |s_inf|^2 already exceeds the
    threshold Sstar, then rho_inf > d. This is the strict case of P3, decided by a finite
    enclosure and needing no separation."""
    m, a, d, e = [unknown(n) for n in ("m", "a", "d", "e")]
    s2, sstar, slo = unknown("s2"), unknown("sstar"), unknown("slo")
    EX = [m == 1, a == 4, d == 1, e == 1 / 2, s2 == 3, sstar == 7 / 4, slo == 5 / 2]
    with (
        given(m > 0, a > 0, d > 0, d <= a, e >= 0, example=EX),
        given(s2 == m * a * (1 - e**2), sstar == m * d * (2 - d / a), example=EX),
        given(slo <= s2, slo > sstar, example=EX),
    ):
        return show(a * (1 - e) > d)


@theorem
def the_floor_fails_when_the_floor_exceeds_the_semi_major_axis():
    """If d > a_inf then rho_inf = a(1-e) <= a < d for every 0 <= e < 1, so the floor fails: the
    clearance branch requires d <= a_inf. This decides the d > a_inf input as a hit, so the
    d <= a_inf hypothesis of the threshold theorems is not a loss of a case."""
    a, d, e = unknown("a", above=0), unknown("d", above=0), unknown("e")
    rho = unknown("rho")
    EX = [a == 1, d == 2, e == 1 / 2, rho == 1 / 2]
    with (
        given(a > 0, d > 0, e >= 0, e < 1, d > a, example=EX),
        given(rho == a * (1 - e), example=EX),
    ):
        return show(rho < d)


# C. The departure hypotheses do not force the floor.


@theorem
def the_departure_bounds_do_not_force_the_floor():
    """H4 gives only |s_inf| >= sigma. A limit binary with |s_inf| = sigma and sigma^2 < m d has
    rho_inf = sigma^2/(m(1+e)) <= sigma^2/m < d: the inner pair reaches the floor and hits. So
    the floor is an extra scalar condition, not a consequence of H1 to H5."""
    m, d, sigma, e = [unknown(n) for n in ("m", "d", "sigma", "e")]
    s2, rho = unknown("s2"), unknown("rho")
    EX = [m == 1, d == 1, sigma == 1 / 2, e == 1 / 2, s2 == 1 / 4, rho == 1 / 6]
    with (
        given(m > 0, d > 0, sigma > 0, e >= 0, e < 1, example=EX),
        given(sigma**2 < m * d, example=EX),
        given(s2 == sigma**2, rho == s2 / (m * (1 + e)), example=EX),
    ):
        return show(rho < d)


# D. The equality face is decided by the leading averaged drift, and its sign is not in (a,e,S).


@theorem
def the_leading_drift_is_odd_in_the_transverse_direction():
    """G = C e g n_x n_y with C, e, g, n_x, n_y all positive is positive; reflecting n_x gives
    the same (a, e, S) and the opposite leading drift. The sign of the drift is orientation
    data that the limit binary does not carry."""
    cc, e, g, nx, ny = [unknown(n, above=0) for n in ("cc", "e", "g", "nx", "ny")]
    EX = [cc == 1, e == 1, g == 1, nx == 1, ny == 1]
    with given(cc > 0, e > 0, g > 0, nx > 0, ny > 0, example=EX):
        positive = show(cc * e * g * nx * ny > 0)
        reflected = show(cc * e * g * (-nx) * ny < 0)
        return positive and reflected


@theorem
def a_positive_leading_drift_at_equality_is_a_hit():
    """At exact equality the gap at the k-th passage is -G x_k + err with x_k > 0, err <= eta x_k
    and eta < G. G > 0 makes the gap negative: a periapse below d, hence a hit."""
    gg, x, eta = [unknown(n, above=0) for n in ("gg", "x", "eta")]
    err = unknown("err")
    EX = [gg == 2, x == 1, eta == 1, err == 1]
    with given(gg > 0, x > 0, eta >= 0, eta < gg, example=EX), given(err <= eta * x, example=EX):
        return show(-gg * x + err < 0)


@theorem
def a_negative_leading_drift_at_equality_is_a_grazing_floor():
    """At exact equality, G < 0 with err >= -eta x and eta < -G makes every later gap positive:
    the periapse approaches d from above and never attains it. Clearance, infimum d, not met."""
    gg = unknown("gg")
    x, eta = unknown("x", above=0), unknown("eta", above=0)
    err = unknown("err")
    EX = [gg == -2, x == 1, eta == 1, err == -1]
    with given(gg < 0, x > 0, eta >= 0, eta < -gg, example=EX), given(err >= -eta * x, example=EX):
        return show(-gg * x + err > 0)


# E. The circular limit and the degenerate coefficients.


@theorem
def the_circular_limit_kills_the_leading_drift():
    """G = C e g n_x n_y vanishes identically at e = 0. The circular equality face e = 0 is
    d = a_inf, where the leading R^-3 drift is absent and the verdict is carried by the
    R^(-5/2) forced eccentricity, which is not derived for an escape."""
    cc, g, nx, ny = [unknown(n, above=0) for n in ("cc", "g", "nx", "ny")]
    EX = [cc == 1, g == 1, nx == 1, ny == 1]
    with given(cc > 0, g > 0, nx > 0, ny > 0, example=EX):
        return show(cc * 0 * g * nx * ny == 0)


@theorem
def the_circular_equality_face_is_the_semi_major_axis_equality():
    """At e = 0 the threshold Sstar = m d (2 - d/a) equals S = m a exactly when d = a. So the
    circular equality face is the data equality d = a_inf."""
    m, a, d = [unknown(n) for n in ("m", "a", "d")]
    s2, sstar = unknown("s2"), unknown("sstar")
    EX = [m == 1, a == 4, d == 4, s2 == 4, sstar == 4]
    with given(m > 0, a > 0, example=EX), given(s2 == m * a, example=EX), given(d == a, example=EX):
        return show(s2 == m * d * (2 - d / a))


@theorem
def a_degenerate_leading_drift_reduces_the_next_coefficient():
    """With n_x = 0 the leading drift G = C e g n_x n_y vanishes and the next coefficient
    D = (w.e) n_y + n_x (w.y) reduces to (w.e) n_y. This is why a vanishing G does not end the
    ladder: the next coefficient is a different scalar, not a consequence of G = 0."""
    cc, e, g, ny, we, wy = [unknown(n, above=0) for n in ("cc", "e", "g", "ny", "we", "wy")]
    gg, dd, nx = unknown("gg"), unknown("dd"), unknown("nx")
    EX = [cc == 1, e == 1, g == 1, ny == 1, we == 1, wy == 1, nx == 0, gg == 0, dd == 1]
    with (
        given(cc > 0, e > 0, g > 0, ny > 0, we > 0, wy > 0, nx == 0, example=EX),
        given(gg == cc * e * g * nx * ny, dd == we * ny + nx * wy, example=EX),
    ):
        lead = show(gg == 0)
        nxt = show(dd == we * ny)
        return lead and nxt


@theorem
def the_next_coefficient_can_be_nonzero_when_the_leading_one_vanishes():
    """A concrete witness that G = 0 with n_x = 0 leaves D = (w.e) n_y nonzero: take n_y = 1,
    w.e = 1. So the implication 'G = 0 => D = 0' is false, and the equality face at G = 0 needs
    the next averaged coefficient, which is not derived for an escape."""
    lead = show(1 * 1 * 1 * 0 * 1 == 0)
    nxt = show(1 * 1 + 0 * 1 == 1)
    return lead and nxt


# F. No uniform separation at the equality face.


@theorem
def no_uniform_separation_exists_at_the_equality_face():
    """Nonzero values of |rho_inf - d| accumulate at 0 on the closure of the family: model them
    by 1/n. For every rational phi > 0 there is n with 1/n < phi. So no positive uniform phi
    bounds the gap, and the equality test is not decidable by any robust enclosure without a
    computable separation (the P2 barrier, Theorem S of
    b4-a-admission-p2-separation-certificate)."""
    phi, n = unknown("phi", above=0), unknown("n", above=0)
    EX = [phi == 1, n == 2]
    with given(phi > 0, n > 0, n > 1 / phi, example=EX):
        return show(1 / n < phi)


@theorem
def the_spin_threshold_below_follows_from_the_floor():
    """The missing direction of the <= half: a(1-e) <= d gives S <= Sstar. With
    the_floor_fails_below_the_spin_threshold this makes a(1-e) <= d <=> S <= Sstar."""
    m, a, d, e = [unknown(n) for n in ("m", "a", "d", "e")]
    s2, sstar = unknown("s2"), unknown("sstar")
    EX = [m == 1, a == 4, d == 1, e == 9 / 10, s2 == 19 / 25, sstar == 7 / 4]
    with (
        given(m > 0, a > 0, d > 0, d <= a, e >= 0, example=EX),
        given(s2 == m * a * (1 - e**2), sstar == m * d * (2 - d / a), example=EX),
        given(a * (1 - e) <= d, example=EX),
    ):
        return show(s2 <= sstar)


@theorem
def the_spin_threshold_from_periapse_equality():
    """The converse of the_equality_face_is_the_spin_threshold: a(1-e) = d gives S = Sstar.
    So the equality face rho_inf = d is exactly |s_inf|^2 = m d (2 - d/a), both ways."""
    m, a, d, e = [unknown(n) for n in ("m", "a", "d", "e")]
    s2, sstar = unknown("s2"), unknown("sstar")
    EX = [m == 1, a == 4, d == 1, e == 3 / 4, s2 == 7 / 4, sstar == 7 / 4]
    with (
        given(m > 0, a > 0, d > 0, d <= a, e >= 0, example=EX),
        given(s2 == m * a * (1 - e**2), sstar == m * d * (2 - d / a), example=EX),
        given(a * (1 - e) == d, example=EX),
    ):
        return show(s2 == sstar)
