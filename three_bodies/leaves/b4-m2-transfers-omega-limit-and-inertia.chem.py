"""Algebra behind b4-m2-transfers-omega-limit-and-inertia.md.

Group m2-transfers; residual m2-transfers-r26 (the omega-limit set and H_I).
Checks the exact scalar algebra of sections 2, 3, 4 and 8 of the markdown:

  * the Lagrange-Jacobi identity and the Sundman slack (section 2);
  * the {I <= I0} consequences and the u = I^(3/4) convexity (section 2);
  * the dip-depth and dip-width arithmetic (section 3);
  * the universal potential bound U >= C' / sqrt(I) and the energy
    identity I'' = 4E + 2U that follows (section 4);
  * the pair angular-momentum energy budget that excludes the large-entry-speed
    case with pair spin bounded below (section 4, Case 1);
  * the exact rational sample of the entry-speed divergence that the residual
    Case 2 would have to avoid (section 4);
  * the forward-stability counterexample for the naive omega-limit reading
    (section 8).

Everything about regularisation, the time change, the invariant measure, the
omega-limit set and the total-collision theorem is by hand; the three textbook
or open inputs are named `sorry`s: `regularised_space_facts`,
`inertia_stays_away_from_zero` (H_I) and `existence_for_c_prime` ((c')).

No float decides anything: the only numbers are exact rationals.
"""

from chemlean import *

# ------------------------------------------------------------------ section 2


@theorem
def inertia_second_derivative_is_two_T_minus_two_W():
    """With W = -E > 0 and Lagrange-Jacobi I'' = 4T - 2U, and T = U - W,
    we get I'' = 2T - 2W exactly."""
    t, u, w, ipp = (unknown(name) for name in ("T", "U", "W", "Ipp"))
    with given(t == u - w, ipp == 4 * t - 2 * u):
        return show(ipp == 2 * t - 2 * w)


@theorem
def the_energy_identity_for_the_second_derivative():
    """I'' = 4T - 2U and T = E + U give I'' = 4E + 2U."""
    t, u, e, ipp = (unknown(name) for name in ("T", "U", "E", "Ipp"))
    with given(t == e + u, ipp == 4 * t - 2 * u):
        return show(ipp == 4 * e + 2 * u)


@theorem
def sundman_slack_gives_the_lower_bound():
    """If L2 + p^2/4 <= 2 I T (Sundman) and Ipp = 2 T - 2 W, W > 0,
    then I Ipp >= L2 + p^2/4 - 2 W I."""
    big_i, t, w, l2, p, ipp = (unknown(name) for name in ("I", "T", "W", "L2", "p", "Ipp"))
    with given(ipp == 2 * t - 2 * w, l2 + p**2 / 4 <= 2 * big_i * t):
        return show(big_i * ipp >= l2 + p**2 / 4 - 2 * w * big_i)


@theorem
def half_spin_term_on_a_small_I():
    """If 4 W I <= L2 and I Ipp >= L2 + p^2/4 - 2 W I then I Ipp >= L2/2 + p^2/4."""
    big_i, w, l2, p, ipp = (unknown(name) for name in ("I", "W", "L2", "p", "Ipp"))
    with given(big_i > 0, w > 0, 4 * w * big_i <= l2, big_i * ipp >= l2 + p**2 / 4 - 2 * w * big_i):
        return show(big_i * ipp >= l2 / 2 + p**2 / 4)


@theorem
def uniform_convexity_below_the_spin_threshold():
    """If I Ipp >= L2 - 2 W I, I > 0, W > 0 and 4 W I <= L2, then Ipp >= 2W."""
    big_i, w, l2, ipp = (unknown(name) for name in ("I", "W", "L2", "Ipp"))
    with given(big_i > 0, w > 0, 4 * w * big_i <= l2, big_i * ipp >= l2 - 2 * w * big_i):
        return show(ipp >= 2 * w)


@theorem
def i_to_the_three_quarters_is_convex_when_I_I2_beats_a_quarter_of_I1_squared():
    """With s = I^(1/4), p = I', q = I'' and u = I^(3/4):
    u'' * s^5 = (3/4) (I q - p^2 / 4), where I = s^4."""
    s, p, q = (unknown(name) for name in ("s", "p", "q"))
    with given(s > 0):
        u2 = (3 / 4) * q / s - (3 / 16) * p**2 / s**5
        return show(u2 * s**5 == (3 / 4) * (s**4 * q - p**2 / 4))


# ------------------------------------------------------------------ section 3


@theorem
def dip_depth_bound_from_the_decreasing_energy_like_sum():
    """If (3k/2) m <= a^2/2 + (3k/2) n and k > 0 then m <= n + a^2/(3k).
    Here m = u_min^(-2/3), n = u0^(-2/3), a = |u'| at entry."""
    k, m, n, a = (unknown(name) for name in ("k", "m", "n", "a"))
    with given(k > 0, 3 * k / 2 * m <= a**2 / 2 + 3 * k / 2 * n):
        return show(m <= n + a**2 / (3 * k))


@theorem
def the_dip_half_width_is_at_most_the_quadratic_estimate():
    """On a dip with I'' >= c > 0, entry at I0 and minimum I_min a distance w away:
    c w^2 <= I0 - I_min gives w^2 <= (I0 - I_min)/c."""
    c, w, i0, imin = (unknown(name) for name in ("c", "w", "I0", "Imin"))
    with given(c > 0, i0 - imin >= c * w**2):
        return show(w**2 <= (i0 - imin) / c)


@theorem
def the_quadratic_drag_eventually_beats_a_linear_drag():
    """Lemma 3.3 sample: the Taylor bound I(T+s) >= I(T) + I'(T) s + (c/2) s^2 with
    I(T) = 1, I'(T) = -10, c = 1, s = 100 equals 1 - 1000 + 5000 = 4001 > 0. So a dip
    of curvature >= c > 0 cannot keep I bounded for all large time."""
    it, ip, c, s = (unknown(name) for name in ("IT", "IpT", "c", "s"))
    with given(it == 1, ip == -10, c == 1, s == 100):
        return show(it + ip * s + c / 2 * s**2 == 4001)


# ------------------------------------------------------------------ section 4


@theorem
def the_body_distance_bound_from_the_moment_of_inertia():
    """With mi = si^2, I = sI^2 and |x_i| = a: a^2 <= I/mi gives a*si <= sI."""
    a, si, sI = (unknown(name) for name in ("a", "si", "sI"))
    with given(a > 0, si > 0, sI > 0, a**2 * si**2 <= sI**2):
        return show(a * si <= sI)


@theorem
def the_gap_is_bounded_by_root_I_times_the_mass_constant():
    """r <= a+b and a*si <= sI, b*sj <= sI give r*si*sj <= sI*(si+sj),
    i.e. r <= sI*(1/si + 1/sj). This is the geometric step of U >= C'/sqrt(I)."""
    a, b, si, sj, sI, r = (unknown(name) for name in ("a", "b", "si", "sj", "sI", "r"))
    with given(a > 0, b > 0, si > 0, sj > 0, sI > 0, a * si <= sI, b * sj <= sI, r <= a + b):
        return show(r * si * sj <= sI * (si + sj))


@theorem
def the_pair_potential_term_is_at_least_the_mass_over_root_I():
    """With mi = si^2, mj = sj^2, I = sI^2 and the geometric bound r*si*sj <= sI*(si+sj):
    mi mj / r >= (mi mj)^(3/2) / (sqrt(I) (sqrt(mi) + sqrt(mj)))."""
    si, sj, sI, r = (unknown(name) for name in ("si", "sj", "sI", "r"))
    with given(si > 0, sj > 0, sI > 0, r > 0, r * si * sj <= sI * (si + sj)):
        return show(si**2 * sj**2 / r >= si**3 * sj**3 / (sI * (si + sj)))


@theorem
def the_universal_lower_bound_on_the_second_derivative():
    """I'' >= 4E + 2U and U >= C/sI (written U sI >= C, sI > 0) give
    I'' >= 4E + 2 C/sI, i.e. (I'' - 4E) sI >= 2 C."""
    u, e, c, sI, ipp = (unknown(name) for name in ("U", "E", "C", "sI", "Ipp"))
    with given(sI > 0, c > 0, u * sI >= c, ipp >= 4 * e + 2 * u):
        return show((ipp - 4 * e) * sI >= 2 * c)


@theorem
def the_pair_kinetic_energy_beats_its_angular_momentum():
    """|q x q.|^2 <= |q|^2 |q.|^2; with l = n|q x q.| and T_pair = (n/2)|q.|^2,
    this is l^2 <= 2 n T_pair |q|^2."""
    n, qx, qy, vx, vy = (unknown(name) for name in ("n", "qx", "qy", "vx", "vy"))
    lp = n * (qx * vy - qy * vx)
    tpair = n * (vx**2 + vy**2) / 2
    s2 = qx**2 + qy**2
    return show(lp**2 <= 2 * n * tpair * s2)


@theorem
def the_pair_angular_momentum_is_at_most_the_energy_budget():
    """T_pair >= l2/(2 n eps^2) (written T_pair * 2 n eps^2 >= l2) and
    T_pair <= E + mi mj/eps + U3 (written T_pair eps <= eps E + mi mj + eps U3) give
    l2 <= 2 n eps (eps E + mi mj + eps U3)."""
    n, eps, l2, w, e, mimj, u3 = (
        unknown(name) for name in ("n", "eps", "l2", "Tpair", "E", "mimj", "U3")
    )
    with given(
        n > 0, eps > 0, l2 >= 0, w * (2 * n * eps**2) >= l2, w * eps <= e * eps + mimj + u3 * eps
    ):
        return show(l2 <= 2 * n * eps * (eps * e + mimj + u3 * eps))


@theorem
def the_bounded_spin_entry_is_impossible_at_small_eps():
    """Case 1: if the pair's spin l is bounded below by l2 = 1 while the gap eps -> 0,
    the budget l^2/(2 n eps^2) <= E + mi mj/eps + U3 fails. Exact sample:
    eps = 1/100, n = 1, E = -1, mi mj = 1, U3 = 1 gives 1/(2 eps^2) = 5000 > 100."""
    e, mimj, u3, n, l2 = (unknown(name) for name in ("E", "mimj", "U3", "n", "l2"))
    eps = 1 / 100
    with given(e == -1, mimj == 1, u3 == 1, n == 1, l2 == 1):
        return show(l2 / (2 * n * eps**2) > e + mimj / eps + u3)


@theorem
def the_outer_entry_term_is_two_outer_energy_times_the_outer_inertia():
    """With f |Y|^2 = A > 0 and 2 T_out = f |V|^2, the outer part of |I'|/2 is
    f |Y| |V| = sqrt(2 T_out A). It grows with T_out."""
    f, y, v, t_out, a = (unknown(name) for name in ("f", "Y", "V", "Tout", "A"))
    with given(f * y**2 == a, f * v**2 == 2 * t_out):
        return show((f * y * v) ** 2 == 2 * t_out * a)


@theorem
def the_outer_entry_term_is_large_when_the_outer_body_carries_the_binding_energy():
    """Residual Case 2 sample: A = I0 - n q^2 with I0 = n = 1, q = 1/64, and
    T_out = mi mj/q with mi mj = 1. Then 2 T_out A = 2 (1 - q^2)/q > 120.
    So a state on {I = I0} with a tight pair has |I'|/2 > sqrt(120)."""
    m1, m2, i0, n = (unknown(name) for name in ("m1", "m2", "I0", "n"))
    q = 1 / 64
    with given(m1 == 1, m2 == 1, i0 == 1, n == 1):
        return show(2 * m1 * m2 * (i0 - n * q**2) / q > 120)


# ------------------------------------------------------------------ section 8


@theorem
def the_squared_flow_zero_is_not_stable_when_x0_is_positive():
    """For x' = x^2 the orbit is x(t) = x0/(1 - x0 t). With x0 > 0 and 0 < x0 t < 1,
    the orbit grows: x0/(1 - x0 t) > x0."""
    x0, t = (unknown(name) for name in ("x0", "t"))
    with given(x0 > 0, t > 0, x0 * t < 1):
        return show(x0 / (1 - x0 * t) > x0)


@theorem
def the_squared_flow_zero_is_reached_from_below():
    """For x' = x^2 with x0 < 0, x(t) = x0/(1 - x0 t) -> 0 as t -> infinity.
    Sample: x0 = -1, t = 1 gives -1/2, closer to 0 than -1."""
    x0, t = (unknown(name) for name in ("x0", "t"))
    with given(x0 == -1, t == 1):
        return show(x0 / (1 - x0 * t) == -1 / 2)


# ----------------------------------------------------------- named sorries


@theorem
def regularised_space_facts():
    return sorry(
        "the phase space regularised at binary collisions (Levi-Civita/KS), with "
        "triple collision removed, is a smooth manifold X; the regularised flow phi_s "
        "is smooth and complete; the physical time is the reparametrisation "
        "t = int S(s) ds with S -> 0 only at collision, so t -> infinity iff s -> infinity "
        "along a hit-free orbit; g_min is continuous on X; the binary-collision set Z is "
        "a smooth submanifold of codimension 2 (Levi-Civita/KS, McGehee; quoted from "
        "memory, NOT read)"
    )


@theorem
def inertia_stays_away_from_zero():
    return sorry(
        "H_I: for E < 0, L != 0 and a bounded hit-free orbit (R <= S1), inf_t I(t) > 0. "
        "Equivalently, the orbit has no asymptotic total collision. Section 4 reduces it "
        "to (EB), a uniform bound on |I'| at downward entries to {I < I0}; shows (EB) "
        "holds except possibly on entries whose tight pair has both its spin and its "
        "kinetic energy small (residual Case 2); and shows the state-level bound fails "
        "(the sample the_outer_entry_term_is_large_...). The honest route is the strong "
        "form of Sundman / McGehee, NOT read. NOT proved here."
    )


@theorem
def existence_for_c_prime():
    return sorry(
        "(c'): an orbit with E < 0, L != 0, bounded (R <= S1), no hit, and "
        "liminf_t g(t) = 0, or a proof that none exists. Equivalent (section 6) to an "
        "omega-limit set that meets the binary-collision set Z. Open; the restricted "
        "(Sitnikov) model realises it, the full problem does not follow from that."
    )


@main
def report():
    print(
        "b4-m2-transfers-omega-limit-and-inertia: algebra checked; "
        "regularised_space_facts, inertia_stays_away_from_zero (H_I) and "
        "existence_for_c_prime ((c')) are sorries."
    )
