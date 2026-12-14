"""Leaf b4-p-parabolic-a9-strict-clearance-hypotheses: the three P3 clearance hypotheses
H_conv, H_R and H_prefix of `p3-strict-limit-clearance`.

Covers inventory residuals p-parabolic-r33 (H_conv), p-parabolic-r34 (H_R) and p-parabolic-r36
(H_prefix). The hand proof is in the .md of the same stem; this program checks the exact rational
and polynomial steps.

This file carries NO sorry. Against the first version of the leaf it:

  (i)  discharges H_conv by citing the complete hand proof of the P3a limit binary in
       b4-p-parabolic-a7 (a full proof under H1-H5, itself with no sorry) instead of naming
       `A7_the_limit_binary` a sorry, and adds the mean-value bound on the semi-major axis;
  (ii) STATES H_R AS A RESTATEMENT of the last-crossing clause of H2, not a proof: once t_c is the
       last crossing of S0 - which H2 assumes and R -> infinity only guarantees for SOME last
       crossing - the radius is above S0 for t >= t_c. The program checks the scalar core (the
       level inequality, the no-return interval, the negative-curvature crossing); it cannot and
       does not check that the parent's t_c is that last crossing, which is open (a10 section 3);
  (iii) REDUCES H_prefix to a prefix margin: it proves margin => floor via A2 soundness and A3
       completeness, but the margin is a strengthened form of the conclusion and A2/A3 do not
       supply it. The older p1-certified-prefix is no longer cited.

What this program checks exactly (no float, all integer/rational coefficients):
  * H_R: the crossing-level inequality; that a return after a crossing would force a later
    crossing (the interval core R1 < S0 < R2); and that a crossing with R'' < 0 cannot be
    tangential (the next value is below S0);
  * H_conv: the rate conversion R^(-3/2) -> K/t (r^3 >= b^3 s^3); the tail-constant product;
    0 < a <= a_hi; e^2 < 1; the semi-major-axis mean-value bound |a - a_inf| <= m dEps/(2 E2^2);
    the periapse Lipschitz expansion; the constant arithmetic 2/(3 sk) * 4/(3 sk) = 8/(9 K);
    and the limit periapse spin floor. (The a7 (d) energy rate is R^-3 with c_V = 8 m3 a_max^2;
    since R >= 1 it is also an R^(-3/2) rate, with c_eps = (3/2) sqrt(K) c_V.)
  * H_prefix: that T_tail is finite and after the crossing; that a positive margin makes the
    floor certifiable; and that a certified enclosure above d is a real floor above d.

Joins made by reading (no program checks them). Numbered as in the .md:
  J1  A7 = b4-p-parabolic-a7 (read in full). Under H1 to H5 the elements eps, s, A converge with
      |X - X_inf| <= c_X (2/(3 sqrt K)) R^(-3/2), R' > 0 with sqrt(K) R^(-1/2) <= R' <=
      sqrt(5K/2) R^(-1/2), R = (9K/2)^(1/3) t^(2/3)(1 + O(t^(-2/3))), eps <= -E2, a <= a_max,
      e_inf < 1, rho_inf >= sigma^2/(8m). That leaf proves this by hand, no sorry. Cited, not
      re-proved; used as the source of every limit and rate below.
  J2  A2 = b4-p-parabolic-a2 (read in full). Soundness of the validated prefix: every CERT is
      correct. Its ONE named sorry is completeness_of_the_real_numbers, from which its Banach,
      mean-value, intermediate-value and Newton-isolation theorems are derived (a2 --sorries
      lists only that one). No H16 dependency.
  J3  A3 = b4-p-parabolic-a3 (read in full). Completeness under a margin and transversality: CERT
      is returned, from the corrected Taylor recursion (Route A) or the interval-Picard width
      (Route B) and seven named textbook sorries. It removes the older method hypothesis H-width
      but does NOT supply the margin (all true gaps >= d + delta); that margin is H_prefix's open
      input, not a result of a2/a3.
  J4  The bound-pair lemma (Jacobi split of the total energy, a7 section 3.2) and the H_R
      last-crossing identification (continuity and the limit R -> infinity; the intermediate
      value theorem).
  J5  H_prefix = A2/A3 for the finite horizon T_tail (the interface, not the two books of proof).
Sources: p3-strict-limit-clearance, b4-p-parabolic-a7, b4-p-parabolic-a2, b4-p-parabolic-a3,
b4-a-admission-p3-limit-clearance-total, b4-p-parabolic-a8, b4-p-parabolic-a10 (all read). No
external paper read (this leaf needs none). No float run is used as proof.
"""

from chemlean import *

# -------------------------------------------------------------------------------------------------
# Part 1. H_R: the radius stays above S0 once t_c is the LAST crossing.
# -------------------------------------------------------------------------------------------------


@theorem
def the_radius_stays_above_the_level_after_the_last_crossing():
    """R(t) >= R(t_c) and R(t_c) == S0 give R(t) >= S0. With t_c the last crossing of S0 (R(t_c)
    = S0 and R(t) != S0 for every t > t_c, which exists because R -> infinity) continuity gives
    R(t) > S0 for t > t_c. This is the whole of H_R: it is a fact about the last crossing, not a
    dynamical estimate."""
    R, Rc, S0 = [unknown(n) for n in ("R t", "R t_c", "S0")]
    with given(Rc <= R, Rc == S0, example=[R == 10, Rc == 8, S0 == 8]):
        return show(R >= S0)


@theorem
def a_return_after_a_crossing_forces_a_later_outward_crossing():
    """R(t_1) < S0 < R(t_2) with R continuous forces a root of R - S0 in (t_1, t_2). So if R
    returns below S0 after a crossing, there is a later crossing: H_R holds only when t_c is the
    LAST crossing. Scalar core is R(t_1) < R(t_2); the root is the intermediate value theorem
    (J4)."""
    R1, R2, S0 = [unknown(n) for n in ("R t_1", "R t_2", "S0")]
    with given(R1 < S0, S0 < R2, example=[R1 == 1, S0 == 2, R2 == 3]):
        return show(R1 < R2)


@theorem
def a_level_crossing_with_negative_curvature_is_outward():
    """R(t_c) == S0, R'(t_c) == 0 and R'' <= -c < 0 give R(t_c + h) <= S0 - c h^2/2 < S0 for
    h > 0. So a last crossing, where the radius cannot fall below S0 just after, is not a
    tangential touch: R'(t_c) > 0. This is why the last crossing is an outward crossing (a7 (b)
    supplies R'' <= -3K/(4R^2) < 0 on the floor R >= S0)."""
    S0, c, h = [unknown(n) for n in ("S0", "c", "h")]
    with given(c > 0, h > 0, example=[S0 == 1, c == 2, h == 1]):
        return show(S0 - c * h**2 / 2 < S0) and show(S0 - c * h**2 / 2 <= S0)


# -------------------------------------------------------------------------------------------------
# Part 2. H_conv: the elements converge at rate K/t, proved from A7 (J1).
# -------------------------------------------------------------------------------------------------


@theorem
def the_R_minus_three_halves_rate_is_the_inverse_time_rate():
    """R = r^2, t = s^3, beta = b^2, b > 0, r >= b s, s >= 0 give R^(3/2) = r^3 >= b^3 s^3 =
    beta^(3/2) t, i.e. R^(-3/2) <= beta^(-3/2)/t. This is the conversion of A7's R^(-3/2) element
    rate into the K/t rate of H_conv, in the clean form R^(3/2) = r^3 and t = s^3."""
    r, s, b = unknown("r"), unknown("s"), unknown("b")
    with given(b > 0, r >= b * s, s >= 0, example=[b == 2, s == 1, r == 2]):
        return show(r**3 >= b**3 * s**3)


@theorem
def the_growth_clock_gives_an_explicit_inverse_time_constant():
    """R^(3/2) >= (3/4) sk t with sk^2 = K, sk > 0, t > 0 give R^(-3/2) <= 1/((3/4) sk t).
    With the A7 element rate c_max (2/(3 sk)) R^(-3/2) the constant is then
    c_max (2/(3 sk))(4/(3 sk)) = 8 c_max/(9 K). The arithmetic is checked exactly."""
    sk, K = unknown("sk"), unknown("K")
    R3, t = unknown("R^ 3 over 2"), unknown("t")
    with given(
        sk**2 == K,
        sk > 0,
        K > 0,
        3 / 4 * sk * t <= R3,
        t > 0,
        example=[sk == 2, K == 4, t == 1, R3 == 2],
    ):
        return show(1 / (3 / 4 * sk * t) >= 1 / R3) and show(
            2 / (3 * sk) * (4 / (3 * sk)) == 8 / (9 * K)
        )


@theorem
def the_tail_constant_is_the_product_of_the_rate_and_the_time_law():
    """L > 0, E <= L * R3, R3 <= 1 / (b^3 * t), b > 0, t > 0 give E <= L / (b^3 * t). With
    L = c_max (2/(3 sqrt K)) and R3 = R^(-3/2) this is |rho - rho_inf| <= K_conv / t, with
    K_conv = L / b^3 = L (4/(3 sqrt K)) = 8 L /(9 K)."""
    L, E, R3, b3, t = [unknown(n) for n in ("L", "E", "R3", "b^3", "t")]
    with (
        given(L > 0, b3 > 0, t > 0),
        given(E <= L * R3, 1 / (b3 * t) >= R3, example=[L == 1, b3 == 1, t == 1, R3 == 1, E == 1]),
    ):
        return show(L / (b3 * t) >= E)


@theorem
def a_bound_pair_has_a_semi_major_axis_at_most_the_maximum():
    """eps = -ae, ae >= E2, E2 > 0, m > 0, a == m/(2 ae) give 0 < a <= m/(2 E2). This is the
    a_hi clause of H_conv, with a_hi = m/(2 E2), E2 = |E|/(2 M_in), supplied by J1 (a7 (a))."""
    E2, m, a = unknown("E2"), unknown("m"), unknown("a")
    ae = unknown("minus eps", above=0)
    with given(
        E2 > 0, m > 0, ae >= E2, a == m / (2 * ae), example=[E2 == 1, m == 2, ae == 1, a == 1]
    ):
        return show(a > 0) and show(a <= m / (2 * E2))


@theorem
def the_semi_major_axis_error_is_bounded_by_the_energy_error():
    """a == m/(2 ae), a_inf == m/(2 aei), ae, aei >= E2 > 0, |ae - aei| <= dEps give
    |a - a_inf| <= m dEps/(2 E2^2). This is the derivative bound d a/d|eps| = m/(2 eps^2) <=
    m/(2 E2^2) on |eps| >= E2, as an exact mean-value inequality: a - a_inf =
    (m/2)(aei - ae)/(ae aei)."""
    m, a, ai, d = [unknown(n) for n in ("m", "a", "a_inf", "dEps")]
    ae = unknown("ae", above=0)
    aei = unknown("aei", above=0)
    E2 = unknown("E2")
    with given(
        m > 0,
        E2 > 0,
        ae >= E2,
        aei >= E2,
        a == m / (2 * ae),
        ai == m / (2 * aei),
        ae - aei <= d,
        aei - ae <= d,
        example=[m == 2, E2 == 1, ae == 3, aei == 3, a == 1 / 3, ai == 1 / 3, d == 0],
    ):
        return show(a - ai <= m * d / (2 * E2**2)) and show(ai - a <= m * d / (2 * E2**2))


@theorem
def the_bound_pair_eccentricity_stays_below_one():
    """e2 == 1 + 2 eps S / m^2, eps <= -E2, E2 > 0, S >= s2, s2 > 0, m > 0 give e2 < 1. This is
    the "0 <= e < 1" clause of H_conv, with S = |s|^2 >= sigma^2/4 (J1 (a),(e))."""
    e2, eps, S, E2, s2, m = [unknown(n) for n in ("e^2", "eps", "S", "E2", "s2", "m")]
    m2 = unknown("m^2", above=0)
    with given(
        E2 > 0,
        m > 0,
        m2 == m**2,
        eps <= -E2,
        s2 <= S,
        s2 > 0,
        e2 == 1 + 2 * eps * S / m2,
        example=[E2 == 1, m == 2, m2 == 4, eps == -1, S == 1, s2 == 1, e2 == 1 - 2 / 4],
    ):
        return show(e2 < 1)


@theorem
def the_periapse_error_is_bounded_by_the_element_errors():
    """rho == a(1-e), rho_inf == a_inf(1-e_inf), a - a_inf <= dA, -(a - a_inf) <= dA,
    e - e_inf <= dE, -(e - e_inf) <= dE, 0 <= e_inf <= 1, 0 <= a <= a_max give
    |rho - rho_inf| <= dA + a_max dE. The identity
    rho - rho_inf = (a - a_inf)(1 - e_inf) - a (e - e_inf) is the expansion used."""
    rho, rho_inf, a, a_inf, e, e_inf, dA, dE, a_max = [
        unknown(n) for n in ("rho", "rho_inf", "a", "a_inf", "e", "e_inf", "dA", "dE", "a_max")
    ]
    EX = [
        a == 2,
        a_inf == 2,
        e == 1 / 2,
        e_inf == 1 / 2,
        rho == 1,
        rho_inf == 1,
        dA == 0,
        dE == 0,
        a_max == 2,
    ]
    with (
        given(rho == a * (1 - e), rho_inf == a_inf * (1 - e_inf), example=EX),
        given(
            a - a_inf <= dA,
            -(a - a_inf) <= dA,
            e - e_inf <= dE,
            -(e - e_inf) <= dE,
            e_inf >= 0,
            e_inf <= 1,
            a >= 0,
            a <= a_max,
            example=EX,
        ),
    ):
        return show(rho - rho_inf <= dA + a_max * dE) and show(rho_inf - rho <= dA + a_max * dE)


@theorem
def the_limit_periapse_clears_the_spin_floor():
    """e_inf^2 = 1 - 2 ae S_inf / m^2, ae = -eps_inf, ae >= E2, E2 > 0, S_inf >= s2, s2 > 0,
    m > 0, rho_inf == a_inf (1 - e_inf), a_inf == m/(2 ae), e_inf >= 0 give
    rho_inf >= s2 / (2 m). With s2 = sigma^2/4 this is rho_inf >= sigma^2/(8m) (J1 (e))."""
    e_inf, S_inf, E2, s2, m, rho_inf, a_inf = [
        unknown(n) for n in ("e_inf", "S_inf", "E2", "s2", "m", "rho_inf", "a_inf")
    ]
    ae = unknown("minus eps_inf", above=0)
    EX = [ae == 1, E2 == 1, S_inf == 2, s2 == 1, m == 2, e_inf == 0, a_inf == 1, rho_inf == 1]
    with (
        given(E2 > 0, m > 0, s2 > 0, e_inf >= 0, example=EX),
        given(
            ae >= E2,
            S_inf >= s2,
            e_inf**2 == 1 - 2 * ae * S_inf / m**2,
            a_inf == m / (2 * ae),
            rho_inf == a_inf * (1 - e_inf),
            example=EX,
        ),
    ):
        return show(rho_inf >= s2 / (2 * m))


# -------------------------------------------------------------------------------------------------
# Part 3. H_prefix: the finite interval [0, T_tail] is certified by A2/A3 (J2, J3, J5).
# -------------------------------------------------------------------------------------------------


@theorem
def the_tail_time_is_finite_and_after_the_crossing():
    """T_tail = max(T0, 2 K/delta) is a computable rational once T0, K, delta are rationals, and
    T_tail >= T0; with T0 >= t_c this gives T_tail >= t_c. So the prefix interval [0, T_tail] is
    finite and starts at or after the crossing."""
    Tt, T0, t_c = [unknown(n) for n in ("T_tail", "T0", "t_c")]
    with given(Tt >= T0, t_c <= T0, example=[Tt == 3, T0 == 2, t_c == 1]):
        return show(Tt >= t_c)


@theorem
def a_certified_enclosure_above_d_is_a_real_floor_above_d():
    """The true gap g lies in [lo, hi] with lo > d: then g > d. This is the soundness (A2, J2) of
    the prefix floor on [0, T_tail]."""
    g, lo, hi, d = [unknown(n) for n in ("g", "lo", "hi", "d")]
    with given(g >= lo, g <= hi, lo > d, example=[g == 3, lo == 2, hi == 3, d == 1]):
        return show(g > d)


@theorem
def a_margin_on_the_prefix_makes_the_floor_certifiable():
    """If the true prefix has min gap >= d + delta with delta > 0, then the floor min gap > d
    holds. This is the hypothesis under which A3 (completeness, J3) returns a CERT."""
    gmin, d, delta = [unknown(n) for n in ("gmin", "d", "delta")]
    with given(gmin >= d + delta, delta > 0, example=[gmin == 3, d == 1, delta == 1]):
        return show(gmin > d)
