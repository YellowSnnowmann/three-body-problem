"""Algebra behind b4-r-return-regularized-omega-limit.md.

Checks: the Lagrange-Jacobi identity for I (section 2), the Sundman-slack
lower bound and the uniform-convexity consequence (section 3), the
dip-depth and dip-width arithmetic, the Jacobi split / Cauchy-Schwarz
bounds behind the entry-speed obstruction (section 4), and the exact
rational arithmetic of the forward-stability counterexample (section 7).

Everything about regularisation, the time change, the invariant measure,
the omega-limit set and the total-collision theorem (sections 1, 5, 6)
is by hand, and the two textbook inputs are named `sorry`s.
"""

from chemlean import *

# ---------------------------------------------------------------- section 2

@theorem
def inertia_second_derivative_is_two_T_minus_two_W():
    """With W = -E > 0 and Lagrange-Jacobi I'' = 4T - 2U, and T = U - W,
    we get I'' = 2T - 2W exactly."""
    t, u, w, ipp = (unknown(name) for name in ("T", "U", "W", "Ipp"))
    with given(t == u - w, ipp == 4 * t - 2 * u):
        return show(ipp == 2 * t - 2 * w)


@theorem
def jacobi_split_of_I_and_of_I_prime():
    """I = n q^2 + f Y^2 and I' = 2 (n q u + f Y V) (Jacobi variables).
    Checked as the algebraic identity I' = 2 n q u + 2 f Y V."""
    n, q, u, f, y, v = (unknown(name) for name in ("n", "q", "u", "f", "Y", "V"))
    return show(2 * (n * q * u + f * y * v) == 2 * n * q * u + 2 * f * y * v)


# ---------------------------------------------------------------- section 3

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
    with given(big_i > 0, w > 0, 4 * w * big_i <= l2,
               big_i * ipp >= l2 + p**2 / 4 - 2 * w * big_i):
        return show(big_i * ipp >= l2 / 2 + p**2 / 4)


@theorem
def uniform_convexity_below_the_spin_threshold():
    """If I Ipp >= L2 - 2 W I, I > 0, W > 0 and 4 W I <= L2, then Ipp >= 2W.
    (The hypothesis is the multiplication form of Ipp >= L2/I - 2W, which holds
    on {I <= L2/(4W)} in particular.)"""
    big_i, w, l2, ipp = (unknown(name) for name in ("I", "W", "L2", "Ipp"))
    with given(big_i > 0, w > 0, 4 * w * big_i <= l2, big_i * ipp >= l2 - 2 * w * big_i):
        return show(ipp >= 2 * w)


@theorem
def i_to_the_three_quarters_is_convex_when_i_i2_beats_a_quarter_of_i1_squared():
    """With s = I^(1/4), p = I', q = I'' and u = I^(3/4):
    u'' * s^5 = (3/4) (I q - p^2 / 4), where I = s^4."""
    s, p, q = (unknown(name) for name in ("s", "p", "q"))
    with given(s > 0):
        u2 = (3 / 4) * q / s - (3 / 16) * p**2 / s**5
        return show(u2 * s**5 == (3 / 4) * (s**4 * q - p**2 / 4))


@theorem
def dip_depth_bound_from_the_decreasing_energy_like_sum():
    """If (3k/2) m <= a^2/2 + (3k/2) n and k > 0 then m <= n + a^2/(3k).
    Here m = u_min^(-2/3), n = u0^(-2/3), a = |u'| at entry."""
    k, m, n, a = (unknown(name) for name in ("k", "m", "n", "a"))
    with given(k > 0, 3 * k / 2 * m <= a**2 / 2 + 3 * k / 2 * n):
        return show(m <= n + a**2 / (3 * k))


@theorem
def the_dip_half_width_is_at_most_the_quadratic_estimate():
    """On a dip with I'' >= c > 0, I(t_m) = I_min, I(entry) = I0 and the entry
    at distance w from the minimum: c w^2 <= I0 - I_min. Solving for the width,
    w^2 <= (I0 - I_min)/c."""
    c, w, i0, imin = (unknown(name) for name in ("c", "w", "I0", "Imin"))
    with given(c > 0, i0 - imin >= c * w**2):
        return show(w**2 <= (i0 - imin) / c)


# ---------------------------------------------------------------- section 4

@theorem
def jacobi_cauchy_schwarz_for_the_entry_speed():
    """(n q u + f Y V)^2 <= (n q^2 + f Y^2)(n u^2 + f V^2) for n, f > 0.
    This is the weighted Cauchy-Schwarz behind |I'|^2 <= 4 I T = 4 I (nq^2+fY^2)."""
    n, q, u, f, y, v = (unknown(name) for name in ("n", "q", "u", "f", "Y", "V"))
    with given(n > 0, f > 0):
        return show((n * q * u + f * y * v)**2 <= (n * q**2 + f * y**2) * (n * u**2 + f * v**2))


@theorem
def tight_pair_inner_contribution_is_bounded_by_the_root_of_q():
    """n^2 q^2 u^2 = 2 n q^2 E_in + 2 n m1 m2 q with E_in = n u^2/2 - m1 m2/q.
    Since E_in <= T (the pair energy is part of the kinetic energy T >= n u^2/2),
    n^2 q^2 u^2 <= 2 n q^2 T + 2 n m1 m2 q, whose square root tends to 0 as q -> 0."""
    t, n, q, u, m1, m2 = (unknown(name) for name in ("T", "n", "q", "u", "m1", "m2"))
    with given(n > 0, q > 0, m1 > 0, m2 > 0, t >= n * u**2 / 2):
        return show(n**2 * q**2 * u**2 <= 2 * n * q**2 * t + 2 * n * m1 * m2 * q)


@theorem
def outer_contribution_squared_is_two_outer_kinetic_energy_times_the_outer_inertia():
    """With f |Y|^2 = A > 0 and 2 T_out = f |V|^2, we have (f |Y| |V|)^2 = 2 T_out A.
    So the outer part of |I'|/2 is exactly sqrt(2 T_out A), which grows with T_out."""
    f, y, v, t_out, a = (unknown(name) for name in ("f", "Y", "V", "Tout", "A"))
    with given(f * y**2 == a, f * v**2 == 2 * t_out):
        return show((f * y * v)**2 == 2 * t_out * a)


@theorem
def entry_speed_grows_when_the_outer_body_carries_the_tight_pair_energy():
    """Sample of the divergence: A = I0 - n q^2 fixed positive, T_out = m1 m2 / q.
    Then 2 T_out A = 2 m1 m2 (I0 - n q^2)/q grows without bound as q -> 0.
    Checked here at one exact rational sample: the value exceeds a fixed bound."""
    m1, m2, i0, n = (unknown(name) for name in ("m1", "m2", "I0", "n"))
    q = 1 / 64
    with given(m1 == 1, m2 == 1, i0 == 1, n == 1):
        return show(2 * m1 * m2 * (i0 - n * q**2) / q > 100)


# ---------------------------------------------------------------- section 7

@theorem
def the_squared_flow_zero_is_not_stable_when_x0_is_positive():
    """For x' = x^2 the orbit is x(t) = x0/(1 - x0 t). With x0 > 0 and 0 < x0 t < 1,
    the orbit grows: x0/(1 - x0 t) > x0. So every neighbourhood of the fixed point 0
    contains a start that leaves it."""
    x0, t = (unknown(name) for name in ("x0", "t"))
    with given(x0 > 0, t > 0, x0 * t < 1):
        return show(x0 / (1 - x0 * t) > x0)


@theorem
def the_squared_flow_zero_is_reached_from_below():
    """For x' = x^2 with x0 < 0, the orbit x(t) = x0/(1 - x0 t) -> 0 as t -> infinity.
    Sample: the value decreases in magnitude. Checked at one exact rational sample."""
    x0, t = (unknown(name) for name in ("x0", "t"))
    with given(x0 == -1, t == 1):
        return show(x0 / (1 - x0 * t) == -1 / 2)


# ---------------------------------------------------------------- named sorries

@theorem
def regularised_space_facts():
    return sorry(
        "the phase space regularised at binary collisions (Levi-Civita/KS) and "
        "compactified at triple collision (McGehee) is a smooth manifold with boundary, "
        "the regularised flow is smooth and complete, the physical time is a "
        "reparametrisation t = int ds / g^(...) with t -> infinity iff s -> infinity, "
        "and the time-changed flow keeps a smooth measure "
        "(Levi-Civita/KS, McGehee; quoted from memory, NOT read)"
    )


@theorem
def total_collision_needs_zero_angular_momentum():
    return sorry(
        "H_I: for E < 0, L != 0 and a bounded orbit (R <= S1), inf_t I(t) > 0; "
        "equivalently the orbit has no asymptotic total collision. Follows from the "
        "strong form of Sundman's theorem / the McGehee blow-up, in which the "
        "centrifugal energy L^2/(2I) rules out I -> 0 when L != 0. "
        "Quoted from memory, NOT read. Section 4 shows the elementary Lemma-3 route "
        "cannot prove it, because |I'| at downward entries to {I < I0} is unbounded."
    )


@theorem
def existence_for_c_prime():
    return sorry(
        "(c'): an orbit with E < 0, L != 0, bounded (R <= S1), no hit, and "
        "liminf_t g(t) = 0, or a proof that none exists. Equivalent (Section 6) to an "
        "omega-limit set that meets the binary-collision set Z. Open; the restricted "
        "(Sitnikov) model realises it, the full problem does not follow from that."
    )


@main
def main():
    print("b4-r-return-regularized-omega-limit: algebra checked; "
          "H_I, the regularised facts and (c') are sorries.")
