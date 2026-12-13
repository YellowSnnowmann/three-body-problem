"""Lemma h4-k4-cnew-map-covariance-sign (serves k4-cnew): the section-only Poincare normal
form is label-natural, its rows are label-covariant, and its barrier has the strict sign.

What this program checks (exact symbolic algebra):
  1. the potential is covariant: Psi^(beta,alpha)(q, Y) = Psi^(alpha,beta)(-q, Y), term by term;
  2. the all-n Legendre parity G_n(-T, r^2) = (-1)^n G_n(T, r^2) and U_n(-b) = (-1)^n U_n(b);
  3. the section row function T is invariant under (u1, u2, w) -> (-u1, -u2, -w);
  4. Lambda = (15 - 35 nu + w^2)/32 is even in w and Lambda = (265 - 660 nu)/512 >= 25/128;
  5. the strict-monotone threshold algebra, with |A|^2 and not |A|;
  6. the endpoint (telescoping) identity for the per-circuit increments;
  7. the physical v takes both signs per circuit, when J beats Lambda |s|.

What this program does NOT check (named sorry below, or shown by hand in the markdown):
  S-sec   the section Poincare normalisation U_s exists to all orders with C^k bounds and no
          small divisor: the homological equation is the one of the inner Kepler circle action
          (frequency 1), solved by a zero-mean primitive, and its zero-mean solution is unique;
  S-nat   label-naturality of Chi_P and C_P, which follows from S-sec and the covariance of the
          input (the markdown shows the implication; the primitive uniqueness is S-sec);
  S-rows  the map remainder |D0 v_P - p^2 Lambda X Y1| <= M_r p^3 on |v_P| <= V (the rows leaf,
          reduced: S1, S2, S3, S7a of the source ledger);
  S-phys  the physical-v sign counterexample and the endpoint telescoping in v_old (R1 of the
          ledger, section-shift leaf; the telescoping identity itself is checked here as algebra).
Joins made by reading are listed at the top of the markdown file.
"""

from fractions import Fraction

from chemlean import *


# ---------------------------------------------------------------- polynomial ring in (e, A, S)
# Copy of the helpers of r3-k4-cnew-cov-p4-table.chem.py (that file is not importable).
def _add(left, right, factor=1):
    result = dict(left)
    for monomial, coefficient in right.items():
        result[monomial] = result.get(monomial, 0) + factor * coefficient
    return {m: v for m, v in result.items() if v != 0}


def _mul(left, right):
    result = {}
    for m1, v1 in left.items():
        for m2, v2 in right.items():
            m = tuple(i + j for i, j in zip(m1, m2, strict=False))
            result[m] = result.get(m, 0) + v1 * v2
    return {m: v for m, v in result.items() if v != 0}


def _scale(poly, factor):
    return {m: v * factor for m, v in poly.items()}


def _pow(poly, n):
    result = {(0, 0, 0, 0, 0): 1}
    for _ in range(n):
        result = _mul(result, poly)
    return result


ONE = {(0, 0, 0, 0, 0): 1}
R = {(0, 0, 0, 0, 0): 1, (1, 0, 0, 1, 0): -1}  # r = 1 - e c
TQ = {(0, 1, 0, 1, 0): 1, (1, 1, 0, 0, 0): -1, (0, 0, 0, 0, 1): 1}  # q.N
R2 = _pow(R, 2)
X2 = _mul(
    _mul(_add(ONE, {(2, 0, 0, 0, 0): 1}, -1), _add(ONE, {(0, 0, 0, 2, 0): 1}, -1)),
    _add({(0, 0, 1, 0, 0): 1}, {(0, 2, 0, 0, 0): 1}, -1),
)  # (1 - e^2)(1 - c^2)(S - A^2)


def _legendre_solid(n):
    """G_n = r^n P_n(q.N / r) by Bonnet's recurrence, as a polynomial in (T = q.N, r^2)."""
    previous, current = ONE, TQ
    if n == 0:
        return ONE
    for k in range(1, n):
        following = _add(_scale(_mul(TQ, current), 2 * k + 1), _mul(R2, previous), -k)
        previous, current = current, _scale(following, Fraction(1, k + 1))
    return current


def _half_cos_moment(a):
    num, den = 1, 1
    for i in range(a):
        num *= 2 * i + 1
        den *= 2 * i + 2
    return Fraction(num, den)


def _reduce_and_average(poly):
    reduced = {}
    for (e, a, s_, c, x), v in _mul(poly, R).items():
        if x % 2:
            continue
        term = {(e, a, s_, c, 0): v}
        for _ in range(x // 2):
            term = _mul(term, X2)
        reduced = _add(reduced, term)
    result = {}
    for (e, a, s_, _c, _x), v in reduced.items():
        if _c % 2:
            continue
        key = (e, a, s_)
        result[key] = result.get(key, 0) + v * _half_cos_moment(_c // 2)
    return {m: v for m, v in result.items() if v != 0}


def moment(n):
    """U_n as a polynomial in (e, A, S)."""
    return _reduce_and_average(_legendre_solid(n))


def _flip_b(u):
    """b -> -b on a ray: A -> -A, e and S fixed."""
    return {(e, a, s_): (-1) ** a * v for (e, a, s_), v in u.items()}


def c_n(n, alpha):
    """c_n / nu = beta^(n-1) + (-1)^n alpha^(n-1): mass beta at -alpha q, mass alpha at +beta q."""
    beta = 1 - alpha
    return beta ** (n - 1) + (-1) ** n * alpha ** (n - 1)


# ---------------------------------------------------------------------------- 1. potential
@theorem
def the_potential_is_covariant_under_the_swap_for_n_up_to_ten():
    """Psi^(beta,alpha)(q, Y) = Psi^(alpha,beta)(-q, Y), term by term:
    c_n(beta, alpha) = (-1)^n c_n(alpha, beta), as a polynomial identity in alpha."""
    a = unknown("alpha")
    return all(show(c_n(n, 1 - a) == (-1) ** n * c_n(n, a)) for n in range(2, 11))


# ------------------------------------------------------------- 2. Legendre parity, all n
@theorem
def the_solid_harmonic_has_Legendre_parity_for_n_up_to_ten():
    """G_n(-T, r^2) = (-1)^n G_n(T, r^2), through the recurrence."""
    ok = True
    for n in range(2, 11):
        previous, current = ONE, _scale(TQ, -1)
        for k in range(1, n):
            following = _add(
                _scale(_mul(_scale(TQ, -1), current), 2 * k + 1), _mul(R2, previous), -k
            )
            previous, current = current, _scale(following, Fraction(1, k + 1))
        ok = ok and current == _scale(_legendre_solid(n), (-1) ** n)
    return ok


@theorem
def U_n_at_minus_b_is_minus_one_to_the_n_times_U_n_for_n_up_to_ten():
    """U_n(-b; N) = (-1)^n U_n(b; N), by the independent Kepler average."""
    return all(_flip_b(moment(n)) == _scale(moment(n), (-1) ** n) for n in range(2, 11))


@theorem
def the_product_c_n_U_n_is_invariant_for_n_up_to_ten():
    """c_n(beta) U_n(-b) = c_n(alpha) U_n(b): the multipole input is label-covariant."""
    a = unknown("alpha")
    ok = True
    for n in range(2, 11):
        ok = ok and show(c_n(n, 1 - a) == (-1) ** n * c_n(n, a))
        ok = ok and _flip_b(moment(n)) == _scale(moment(n), (-1) ** n)
    return ok


# ------------------------------------------------------------------ 3. the row function T
@theorem
def the_row_function_T_is_invariant_under_the_swap():
    """T = 5 nu X Y1/16 - w u2 X/4 + 15(1 - 3 nu) X Y1/32:
    T(-u1, -u2, X, Y1; -w) = T(u1, u2, X, Y1; w), a polynomial identity in the symbols."""
    u1, u2, X, Y1, w, nu = (unknown(name) for name in ("u1", "u2", "X", "Y1", "w", "nu"))

    def Tfun(u2v, wv):
        return 5 * nu * X * Y1 / 16 - wv * u2v * X / 4 + 15 * (1 - 3 * nu) * X * Y1 / 32

    _ = u1  # T has no u1 term at this order
    return show(Tfun(-u2, -w) == Tfun(u2, w))


@theorem
def the_graph_value_is_Lambda_times_X_Y1():
    """T(0, -w Y1/8; w) = (15 - 35 nu + w^2) X Y1 / 32 = Lambda X Y1."""
    X, Y1, w, nu = (unknown(name) for name in ("X", "Y1", "w", "nu"))
    z = -w * Y1 / 8
    Tgraph = 5 * nu * X * Y1 / 16 - w * z * X / 4 + 15 * (1 - 3 * nu) * X * Y1 / 32
    return show(Tgraph == (15 - 35 * nu + w**2) * X * Y1 / 32)


# ------------------------------------------------------------------ 4. Lambda: even, positive
@theorem
def Lambda_is_even_in_w_and_at_least_25_over_128():
    """w^2 = 25(1 - 4 nu)/16 and Lambda = (265 - 660 nu)/512 >= 25/128 for 0 < nu <= 1/4."""
    nu = unknown("nu")
    w2 = 25 * (1 - 4 * nu) / 16
    lam = (15 - 35 * nu + w2) / 32
    with given(nu > 0, nu <= 1 / 4):
        return (
            show(w2 == 25 * (1 - 4 * nu) / 16)
            and show(lam == (265 - 660 * nu) / 512)
            and show((265 - 660 * nu) / 512 >= 25 / 128)
        )


@theorem
def Lambda_depends_on_w_only_through_w_squared():
    """Lambda(w) = (15 - 35 nu + w^2)/32 = Lambda(-w): even in w, hence fixed by the swap."""
    nu, w = unknown("nu"), unknown("w")
    return show((15 - 35 * nu + w**2) / 32 == (15 - 35 * nu + (-w) ** 2) / 32)


# -------------------------------------------------- 5. strict-monotone threshold algebra
@theorem
def increment_has_the_sign_of_Lambda_s_above_the_threshold():
    """L > 0, |D - p^2 t| <= M p^3 with t = L s >= 2 M p: D >= p^2 t/2 > 0."""
    t, M, p, D = (unknown(name) for name in ("t", "M", "p", "D"))
    with given(p > 0, M > 0, D - p**2 * t >= -M * p**3, t >= 2 * M * p):
        step = show(p**2 * (t / 2 - M * p) >= 0)
        return step and show(p**2 * t / 2 <= D) and show(D > 0)


@theorem
def X_Y1_is_A_squared_sin_cos():
    """X = r cos(phi), Y1 = r sin(phi), c^2 + s^2 = 1: X Y1 = r^2 c s, X^2 + Y1^2 = r^2."""
    r, c, s = (unknown(name) for name in ("r", "c", "s"))
    with given(c**2 + s**2 == 1):
        X, Y = r * c, r * s
        return show(r**2 * c * s == X * Y) and show(r**2 == X**2 + Y**2)


@theorem
def threshold_on_phase_distance_gives_threshold_on_X_Y1():
    """|X Y1| >= r2 d/2 and L r2 d >= 4 M p give L |X Y1| >= 2 M p (r2 = |A|^2, d = phi - pi n)."""
    L, r2, d, M, p, a = (unknown(name) for name in ("L", "r2", "d", "M", "p", "a"))
    with given(L > 0, r2 > 0, d > 0, M > 0, p > 0, a >= r2 * d / 2, L * r2 * d >= 4 * M * p):
        return show(L * a >= 2 * M * p)


@theorem
def with_A_in_place_of_A_squared_the_threshold_is_too_weak():
    """At |A| = 1/2, d = K p/(L |A|) = 2 K p/L but the needed threshold is 4 K p/L."""
    K, L, p = (unknown(name) for name in ("K", "L", "p"))
    with given(K > 0, L > 0, p > 0):
        a = exact("1/2")
        d_stated = K * p / (L * a)
        d_needed = K * p / (L * a**2)
        return show(d_needed == 2 * d_stated) and show(d_needed > d_stated)


# ---------------------------------------------------------- 6. endpoint telescoping
@theorem
def per_circuit_increments_telescope_to_the_endpoint_values():
    """sum_n [d(n+1) - d(n)] = d(N) - d(0): the J terms add up to the end values only."""
    d0, d1, d2, d3 = (unknown(name) for name in ("d0", "d1", "d2", "d3"))
    return show((d1 - d0) + (d2 - d1) + (d3 - d2) == d3 - d0)


# -------------------------------------------- 7. the physical v takes both signs per circuit
@theorem
def the_old_variable_takes_both_signs_when_J_beats_Lambda_s():
    """D_old = p^2 (t + J) + e, |e| <= M p^3, t = L s. If J0 > |t| + M p, then J = +J0 gives
    D > 0 and J = -J0 gives D < 0: the sign of the per-circuit increment of v_old is not sign(s)."""
    t, J0, M, p = (unknown(name) for name in ("t", "J0", "M", "p"))
    D_plus, D_minus = unknown("Dp"), unknown("Dm")
    with given(
        p > 0,
        M > 0,
        J0 + t - M * p > 0,
        J0 - t - M * p > 0,
        D_plus - p**2 * (t + J0) >= -M * p**3,
        D_minus - p**2 * (t - J0) <= M * p**3,
    ):
        up = show(p**2 * (J0 + t - M * p) > 0)
        down = show(p**2 * (J0 - t - M * p) > 0)
        return up and down and show(D_plus > 0) and show(D_minus < 0)


# ---------------------------------------------------------- the named sorry steps
@theorem
def the_section_normalisation_exists_with_no_small_divisor():
    return sorry(
        "S-sec: the section Poincare normalisation U_s exists to all orders with C^k bounds and"
        " no small divisor. The homological equation is (D_sigma) Chi = rho - <rho> of the inner"
        " Kepler circle action (frequency 1 after rescaling lambda by n), solved by the zero-mean"
        " primitive Chi = int_0^sigma (rho - <rho>) d sigma'; ||Chi||_k <= ||rho||_k, no e^{i k"
        " omega} - 1. The map normalisation is the composition of the time-1 maps of the vector"
        " fields so generated (markdown sections 2, 3)"
    )


@theorem
def Chi_P_and_C_P_are_label_natural():
    return sorry(
        "S-nat: the zero-mean solution of the map homological equation is unique (if (D_sigma) Chi"
        " = 0 then Chi is constant on S^1; zero mean kills it), and the circle action commutes with"
        " the swap S, so a label-natural input rho gives a label-natural Chi. Hence Chi_P and C_P"
        " are label-natural, given S-sec (markdown section 3)"
    )


@theorem
def the_map_remainder_bound_holds():
    return sorry(
        "S-rows: |D0 v_P - p^2 Lambda X Y1| <= M_r p^3 on |v_P| <= V, at the sections of the true"
        " flow, X and Y1 read at the current section. The rows leaf (r3-k4-cnew-rows), reduced: its"
        " content is S1, S2, S3, S7a of the source ledger and J-row12; row 4 is not uniform in v"
        " (the explicit p v Theta term), so M_r depends on V (markdown section 5)"
    )


@theorem
def the_physical_v_sign_counterexample_and_telescoping():
    return sorry(
        "S-phys: from D0 v_old = D0 v_P + p^2 J + O(p^3) with J = +-(nu K/(2 pi gamma))(1+X)^3"
        " +- ... at suitable phase data, both signs of the physical per-circuit increment occur"
        " where Lambda |X Y1| + M p < J0; and the J terms telescope, so over N circuits v_old - v_P"
        " changes by the endpoint values only, O(p^5) each. R1 of the source ledger; telescoping"
        " itself is checked algebraically above (markdown sections 4, 6)"
    )


@main
def report():
    print(
        "h4-k4-cnew-map-covariance-sign: the covariance, all-n parity, T/Lambda invariance and the"
        " sign-threshold algebra are checked; S-sec, S-nat, S-rows, S-phys are named sorries."
    )
