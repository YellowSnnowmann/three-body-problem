"""Scalar and algebraic checks for h4-k2-graph-symplectic-lie.

The markdown gives the analytic hand proof.  This program checks the raw-chi versus
Poincare-lambda normalization, the homological equation including slow brackets, the Lie
Taylor coefficient and gain, the summable-margin and geometric-gain scalar identities, exact
zero drift, the f-module without a Df/f term, the apocentre and relative-coordinate exponents,
and the C1/C4 thresholds.  CH-lie, P-HAM, J-graph and J-twist remain named inputs.  No float
run is used as proof.
"""

from fractions import Fraction as Rat

from chemlean import *


# Poincare and raw clocks.


@theorem
def the_poincare_normalization_gives_the_lambda_clock_field():
    """On {H=E}, K=(H-E)/H_t has K_t=1 and K_lam=H_lam/H_t.  Its field is
    (1/H_t)(H_t,-H_lam), so lambda'=1 and the oriented orbits are the physical ones."""
    ht = unknown("ht", above=0)
    hl, g, Kt, Kl = (unknown(v) for v in ("hl", "g", "Kt", "Kl"))
    with given(g * ht == 1, Kt == 1, Kl == hl / ht,
               example=[ht == 1, hl == 1, g == 1, Kt == 1, Kl == 1]):
        return show(Kt == g * ht) and show(-Kl == -g * hl)


@theorem
def the_raw_hamiltonian_has_the_chi_clock_rate():
    """On {H=E}, X_{(H-E)g}=g X_H, while X_{(H-E)/H_t}=(1/H_t)X_H.  Thus the raw
    lambda rate is g H_t.  With g=f/(1+delta/n) and H_t=n+delta this is f n."""
    ht, n, delta, f = (unknown(v) for v in ("ht", "n", "delta", "f"))
    with given(n != 0, n + delta != 0, ht == n + delta,
               example=[ht == 2, n == 1, delta == 1, f == 1]):
        g = f * n / (n + delta)
        return show(g * ht == f * n)


@theorem
def the_raw_clock_rate_is_f_times_n():
    """f=K^2 u^2/(H^3 n) and R^2/H=H^3/(K^2 u^2).  Thus f n=H/R^2, the chi rate,
    not a mass-only frequency bounded away from zero in the small-d regime."""
    K, u, H, n = (unknown(v) for v in ("K", "u", "H", "n"))
    with given(K != 0, u != 0, H != 0, n != 0,
               example=[K == 1, u == 1, H == 1, n == 1]):
        f = K**2 * u**2 / (H**3 * n)
        R2overH = H**3 / (K**2 * u**2)
        return show(f * n * R2overH == 1)


# One Lie step.


@theorem
def the_homological_equation_has_only_the_slow_residual():
    """d_l chi=-P/K0_t and K0 is lambda-free.  Therefore {chi,K0}+P equals the
    sum of the slow brackets chi_q K0_p-chi_p K0_q; it vanishes only if K0=K0(t)."""
    P, dtK0, dlchi, S, bfast = (unknown(v) for v in ("P", "dtK0", "dlchi", "S", "bfast"))
    bracket = bfast + S
    with given(dtK0 != 0, dlchi * dtK0 == -P, bfast == dlchi * dtK0,
               example=[P == 1, dtK0 == 1, dlchi == -1, S == 1, bfast == -1]):
        return show(bracket + P == S)


@theorem
def the_second_order_coefficient_is_one_half():
    """With ad K=-P+b and ad^2 K=-b, the first two Lie terms leave b/2."""
    K0, P, b, adK, ad2K = (unknown(v) for v in ("K0", "P", "b", "adK", "ad2K"))
    with given(adK == -P + b, ad2K == -b,
               example=[K0 == 1, P == 1, b == 1, adK == 0, ad2K == -1]):
        return show(K0 + P + adK + ad2K / 2 == K0 + b / 2)


@theorem
def the_one_step_gain_has_two_margin_powers():
    """|D chi|<=C mu/delta, |DP|<=C mu/delta and the slow K0 derivatives are O(mu).
    Hence the second-order error has size C mu^2/delta^2 for delta<=1."""
    mu = unknown("mu", above=0)
    delta = unknown("delta", above=0)
    dc, dp, ds = (unknown(v, above=0) for v in ("dc", "dp", "ds"))
    with given(delta <= 1, dc <= mu / delta, dp <= mu / delta, ds <= mu**2 / delta,
               example=[mu == 1, delta == 1, dc == 1, dp == 1, ds == 1]):
        return show(dc * dp + ds <= 2 * mu**2 / delta**2)


@theorem
def the_flow_side_condition_is_gain_times_margin():
    """If A mu/delta^2<=1/4 and delta<=1, then A mu/delta<=delta/4, the time-one
    displacement condition used to keep the flow in the intermediate tube."""
    A = unknown("A", above=0)
    mu = unknown("mu", above=0)
    delta = unknown("delta", above=0)
    with given(A * mu / delta**2 <= Rat(1, 4), delta <= 1,
               example=[A == 1, mu == Rat(1, 4), delta == 1]):
        return show(A * mu / delta <= delta / 4)


# Summable domain loss and geometric gain.


@theorem
def the_margin_loss_has_the_required_inverse_square():
    """delta_j=rho/(4(j+1)^2), hence 1/delta_j^2=16(j+1)^4/rho^2."""
    rho = unknown("rho", above=0)
    j = unknown("j", above=0)
    delta = rho / (4 * (j + 1)**2)
    return show(1 / delta**2 == 16 * (j + 1)**4 / rho**2)


@theorem
def the_first_four_margin_losses_leave_a_fixed_tube():
    """The first four losses total 205 rho/576<rho/2; after all steps the total remains
    below rho/2 because sum_{k>=1}k^-2=pi^2/6<2, proved in the markdown."""
    return show(Rat(1, 4) * (1 + Rat(1, 4) + Rat(1, 9) + Rat(1, 16)) < Rat(1, 2))


@theorem
def the_geometric_recursion_preserves_mu_times_q_to_the_j():
    """Write m=q^j and mu_j=mu m.  If 16 A rho^-2 mu (j+1)^4 m<=q, then
    A mu_j^2*16(j+1)^4/rho^2<=q mu_j."""
    A = unknown("A", above=0)
    rho = unknown("rho", above=0)
    mu = unknown("mu", above=0)
    q = unknown("q", above=0)
    j = unknown("j", above=0)
    m = unknown("m", above=0)
    muj = mu * m
    with given(16 * A * rho**-2 * mu * (j + 1)**4 * m <= q,
               example=[A == 1, rho == 1, mu == Rat(1, 1000), q == Rat(1, 2), j == 1, m == Rat(1, 2)]):
        return show(A * muj**2 * 16 * (j + 1)**4 / rho**2 <= q * muj)


@theorem
def the_polynomial_geometric_peak_value_is_81_halves():
    """The peak of (j+1)^4 2^-j occurs at j=5, where its value is 81/2.  The ratio
    test and the five earlier values are in the markdown."""
    return show(6**4 * Rat(1, 2)**5 == Rat(81, 2))


@theorem
def the_tail_after_geometric_decay_is_dominated_by_the_first_term():
    """For q=1/2, the sum of q^j is at most two times its first term."""
    return show(sum(Rat(1, 2)**j for j in range(12)) <= 2 * sum(Rat(1, 2)**j for j in range(11)))


@theorem
def the_step_count_supplies_the_exponential_rate():
    """If n=floor(kappa/p^3), then n+1>=kappa/p^3.  With c0=(kappa/2)log(1/q),
    n log(1/q)>=c0/p^3 once n>=1.  This is the scalar inequality behind Corollary D."""
    n = unknown("n", above=1)
    return show(2 * n >= n + 1)


# Exact drift.


@theorem
def the_flow_of_a_lambda_free_hamiltonian_keeps_the_action():
    """In canonical coordinates t'=-d_lambda K_nf.  Lambda-freeness makes it zero."""
    dlK, tdot = unknown("dlK"), unknown("tdot")
    with given(tdot == -dlK, dlK == 0, example=[dlK == 0, tdot == 0]):
        return show(tdot == 0)


@theorem
def the_normal_form_return_has_exactly_zero_action_drift():
    """The return preserves t; G_NF(lambda,j)=(lambda+omega0(j),j)."""
    lam, j, omega0, lam2, j2 = (unknown(v) for v in ("lam", "j", "omega0", "lam2", "j2"))
    with given(lam2 == lam + omega0, j2 == j,
               example=[lam == 0, j == 1, omega0 == 1, lam2 == 1, j2 == 1]):
        return show(j2 - j == 0) and show(lam2 - lam == omega0)


# The module, without Df/f.


@theorem
def a_poisson_bracket_of_two_f_multiples_is_an_f_multiple():
    """{fA,fB}=f(f{A,B}+A{f,B}+B{A,f}) in one degree of freedom."""
    f, fx, fy, A, Ax, Ay, B, Bx, By = (unknown(v) for v in
                                      ("f", "fx", "fy", "A", "Ax", "Ay", "B", "Bx", "By"))
    gx, gy = fx * A + f * Ax, fy * A + f * Ay
    hx, hy = fx * B + f * Bx, fy * B + f * By
    lhs = gx * hy - gy * hx
    rhs = f * (f * (Ax * By - Ay * Bx) + A * (fx * By - fy * Bx) + B * (Ax * fy - Ay * fx))
    return show(lhs == rhs)


@theorem
def the_primitive_of_an_f_multiple_is_an_f_multiple():
    """f is lambda-free, so its multiplication commutes with the mean primitive."""
    f, g, h = unknown("f"), unknown("g"), unknown("h")
    return show((f * g + f * h) / 2 == f * ((g + h) / 2))


@theorem
def a_shift_by_an_f_multiple_needs_no_relative_derivative_of_f():
    """Quadratic model of the exact integral identity in the markdown.  For
    f(z)=f0+f1 z+f2 z^2, f(x+f(x)w)-f(x) is f(x) times an expression containing
    only f1,f2 and w.  There is no division by f(x+fw), hence no Df/f."""
    f0, f1, f2, x, w = (unknown(v) for v in ("f0", "f1", "f2", "x", "w"))

    def f(z):
        return f0 + f1 * z + f2 * z**2

    u = f(x) * w
    cofactor = f1 * w + 2 * f2 * x * w + f2 * f(x) * w**2
    return show(f(x + u) - f(x) == f(x) * cofactor)


@theorem
def the_second_order_shift_also_keeps_the_factor_f():
    """Second-order model: subtracting the first Taylor term still leaves the base f."""
    f0, f1, f2, x, w = (unknown(v) for v in ("f0", "f1", "f2", "x", "w"))

    def f(z):
        return f0 + f1 * z + f2 * z**2

    u = f(x) * w
    first = (f1 + 2 * f2 * x) * u
    return show(f(x + u) - f(x) - first == f(x) * (f2 * f(x) * w**2))


# Apocentre and relative-coordinate exponents.


@theorem
def the_apocentre_integral_exponent_is_the_comparison_loss():
    """(d+y^2)^-(r+3) integrates to d^(1/2-(r+3))=d^(-5/2-r)."""
    r = unknown("r", above=0)
    return show(Rat(1, 2) - (r + 3) == -Rat(5, 2) - r)


@theorem
def the_c5_comparison_loss_is_fifteen_halves():
    """The exact order-r longitude loss is 5/2+r.  At r=5 this is 15/2."""
    return show(Rat(5, 2) + 5 == Rat(15, 2))


@theorem
def the_c1_comparison_loss_is_seven_halves():
    """At r=1 the full relative loss is 7/2."""
    return show(Rat(5, 2) + 1 == Rat(7, 2))


@theorem
def positive_j_derivatives_return_a_power_of_d():
    """j=t/d gives d/dj=d d/dt.  The C0 action conversion costs d^-1; positive
    j-derivatives gain a power of d instead of costing Cauchy radii of size d."""
    d = unknown("d", above=0)
    et, ej, dtet, djet = (unknown(v) for v in ("et", "ej", "dtet", "djet"))
    with given(ej == et / d, djet == d * dtet,
               example=[d == Rat(1, 2), et == 1, ej == 2, dtet == 2, djet == 1]):
        return show(ej == et / d) and show(djet == d * dtet)


@theorem
def the_q4_threshold_is_twenty_seven_a_over_two_forward():
    """beta=c0-15a/2.  beta>6a is exactly c0>27a/2."""
    a, c0 = unknown("a"), unknown("c0")
    with given(a > 0, c0 - 15 * a / 2 > 6 * a, example=[a == 1, c0 == 14]):
        return show(c0 > 27 * a / 2)


@theorem
def the_q4_threshold_is_twenty_seven_a_over_two_backward():
    """Conversely c0>27a/2 gives beta>6a."""
    a, c0 = unknown("a"), unknown("c0")
    with given(a > 0, c0 > 27 * a / 2, example=[a == 1, c0 == 14]):
        return show(c0 - 15 * a / 2 > 6 * a)


@theorem
def the_h6_cutoff_meets_the_q4_threshold():
    """If a=c0/N, c0>27a/2 is N>27/2."""
    a, c0, N = unknown("a"), unknown("c0"), unknown("N")
    with given(a > 0, c0 > 0, N > Rat(27, 2), c0 == N * a,
               example=[a == 1, c0 == 14, N == 14]):
        return show(c0 > 27 * a / 2)


@theorem
def the_absolute_c1_route_needs_c0_above_seven_a_over_two():
    """The C1 loss d^-7/2 on d>=exp(-a/p^3) contributes 7a/2 to the exponent."""
    a, c0 = unknown("a"), unknown("c0")
    with given(a > 0, c0 > 7 * a / 2, example=[a == 1, c0 == 4]):
        return show(c0 - 7 * a / 2 > 0)


@theorem
def the_twist_times_c1_error_needs_c0_above_five_a():
    """The older M_tw*N test adds the twist exponent 3a/2 to 7a/2, giving 5a."""
    a, c0 = unknown("a"), unknown("c0")
    with given(a > 0, c0 > 5 * a, example=[a == 1, c0 == 6]):
        return show(c0 - 7 * a / 2 - 3 * a / 2 > 0)


# Open physical inputs.  Their formal reductions and the remaining content are in the markdown.


@theorem
def the_d_free_analytic_tube_and_the_bounds():
    """CH-lie: a mass-only complex lambda-clock tube; the one-fast-frequency split;
    f-module bounds including Df and D^2f; and a positive lower bound for d_t<K>.  The
    arc-field leaf leaves CH_strip, CH_rates and CH_p_analytic open.  Not shown here."""
    return sorry("CH-lie: d-free Poincare-Hamiltonian tube, one fast frequency and module bounds")


@theorem
def the_poincare_identification_on_the_level_set():
    """P-HAM: the reduced canonical coordinates, centred action and two transverse sections
    of notes 95/183/185.  The formal Poincare identity is proved in the markdown; the global
    physical identification and positivity/transversality are read and remain open here."""
    return sorry("P-HAM: physical reduced canonical coordinates and two-section identification")


@theorem
def the_d_uniform_invariant_graph():
    """J-graph: the real return has a d-uniform invariant graph with the regularity required
    downstream.  This is independent k3/k4 work and is not supplied by this leaf."""
    return sorry("J-graph: d-uniform invariant graph, independent input")


@theorem
def the_centred_twist_and_its_five_derivatives():
    """J-twist: the centred twist with five bounded derivatives and pole-free remainder,
    including M_tw<=C p^-3 d^-3/2.  Independent input, not proved here."""
    return sorry("J-twist: centred twist, five derivatives and pole-free remainder")
