"""Lemma h4-k4-cnew-covariance-and-sign (serves core k4-cnew): label-naturality of the
C_new construction, all-n Legendre parity, and the per-circuit sign of v_new with the v_old
contrast.

What this program checks (exact algebra only):
  1. the swap S = (q,u,Y,V) -> (-q,-u,Y,V) is a symplectic involution on each inner pair;
  2. Legendre parity P_n(-t) = (-1)^n P_n(t) through Bonnet's recurrence, and the algebra of
     the induction step, for n up to twelve (the all-n step is the hand induction, J-par);
  3. the mass moment c_n(beta,alpha) = (-1)^n c_n(alpha,beta), and the product c_n U_n is
     invariant under the swap-and-flip;
  4. the four rows and the graph point are covariant under (u1,u2,w) -> (-u1,-u2,-w);
  5. from |D0 v* - p^2 Lambda X Y1| <= M_r p^3 on |v*| <= V: the strict sign above the
     threshold, and the threshold on |delta| with |A|^2 (not |A|);
  6. the v_old contrast: with a second term p^2 J of size J0, both signs occur; and the sum
     of the per-circuit J terms telescopes to the end values.

It does NOT check: the rows themselves (hypothesis (R), the leaf r3-k4-cnew-rows), the
normal-form construction (note 183 (1)), the exact ripple R1 (r3-k4-cnew-section-shift), the
Legendre recurrence itself (textbook; the all-n induction is by hand, J-par), and Jordan's
bound sin x >= 2x/pi on [0,pi/2] (shown by hand in the markdown).  Every join made by reading
is listed at the top of the markdown.
"""

from fractions import Fraction

from chemlean import *

# ---------------------------------------------------------------- 1. the swap is symplectic


@theorem
def the_swap_is_a_symplectic_involution_on_one_pair():
    """For M = [[-1,0],[0,-1]] and J = [[0,1],[-1,0]]: M^T J M = J and M M = I.

    So the point reflection (q,u) -> (-q,-u) on one inner pair is canonical.  Checked
    entrywise with exact integers."""
    J = [[0, 1], [-1, 0]]
    M = [[-1, 0], [0, -1]]
    Mt = [[M[j][i] for j in range(2)] for i in range(2)]
    prod = [[sum(Mt[i][k] * J[k][b] for k in range(2)) for b in range(2)] for i in range(2)]
    conj = [[sum(prod[i][k] * M[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    sq = [[sum(M[i][k] * M[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    return conj == J and sq == [[1, 0], [0, 1]]


# ---------------------------------------------------------------- 2. Legendre parity, all n


def _poly_mul(a, b):
    r = {}
    for i, ai in a.items():
        for j, bj in b.items():
            r[i + j] = r.get(i + j, 0) + ai * bj
    return {k: v for k, v in r.items() if v != 0}


def _poly_add(a, b):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v != 0}


def _poly_scale(a, c):
    return {k: v * c for k, v in a.items() if v * c != 0}


def _legendre(n):
    """P_n(t) as a polynomial in t, by Bonnet's recurrence
    (n+1) P_{n+1} = (2n+1) t P_n - n P_{n-1}, with P_0 = 1, P_1 = t."""
    if n == 0:
        return {0: 1}
    if n == 1:
        return {1: 1}
    prev, cur = {0: 1}, {1: 1}
    for k in range(1, n):
        nxt = _poly_scale(
            _poly_add(
                _poly_scale(_poly_mul({1: 1}, cur), 2 * k + 1),
                _poly_scale(prev, -k),
            ),
            Fraction(1, k + 1),
        )
        prev, cur = cur, nxt
    return cur


def _flip_t(poly):
    """t -> -t on the polynomial."""
    return {k: ((-1) ** k) * v for k, v in poly.items()}


@theorem
def legendre_parity_through_bonnet_up_to_twelve():
    """P_n(-t) = (-1)^n P_n(t) for n = 0..12, each from the recurrence."""
    return all(_flip_t(_legendre(n)) == _poly_scale(_legendre(n), (-1) ** n) for n in range(0, 13))


@theorem
def the_induction_step_of_the_recurrence():
    """Let P_n(-t) = (-1)^n P_n(t) and P_{n-1}(-t) = (-1)^(n-1) P_{n-1}(t).  Evaluating
    Bonnet's recurrence at -t gives P_{n+1}(-t) = (-1)^(n+1) P_{n+1}(t).  Checked as a
    polynomial identity in (t, P_n, P_{n-1}) for n = 1..11; the all-n step is the same algebra."""
    ok = True
    for n in range(1, 12):
        t = unknown(f"t_{n}")
        pn = unknown(f"pn_{n}")
        pm = unknown(f"pm_{n}")
        lhs = (2 * n + 1) * (-t) * (((-1) ** n) * pn) - n * (((-1) ** (n - 1)) * pm)
        rhs = ((-1) ** (n + 1)) * ((2 * n + 1) * t * pn - n * pm)
        ok = ok and show(lhs == rhs)
    return ok


# ---------------------------------------------------------------- 3. mass moments c_n and U_n


def c_n(n, alpha):
    """c_n / nu = beta^(n-1) + (-1)^n alpha^(n-1), beta = 1 - alpha (the n-th mass moment)."""
    beta = 1 - alpha
    return beta ** (n - 1) + (-1) ** n * alpha ** (n - 1)


@theorem
def c_n_reverses_by_the_parity_for_every_n_the_program_checks():
    """c_n(beta,alpha) = (-1)^n c_n(alpha,beta), a polynomial identity in alpha, n = 2..12."""
    a = unknown("alpha")
    return all(show(c_n(n, 1 - a) == ((-1) ** n) * c_n(n, a)) for n in range(2, 13))


@theorem
def the_mass_moment_identity_is_beta_power_plus_alpha_power():
    """Offsets (mass beta at -alpha q, mass alpha at +beta q): the n-th moment is
    beta (-alpha)^n + alpha beta^n = nu (beta^(n-1) + (-1)^n alpha^(n-1)), n = 2..12."""
    a = unknown("alpha")
    beta = 1 - a
    nu = a * beta
    return all(
        show(beta * (-a) ** n + a * beta**n == nu * (beta ** (n - 1) + (-1) ** n * a ** (n - 1)))
        for n in range(2, 13)
    )


@theorem
def the_swap_reverses_c_3_and_fixes_c_2_c_4():
    """c_2 and c_4 are fixed, c_3 reverses: kappa = c_3/c_2 reverses, c_4/c_2 is fixed."""
    a = unknown("alpha")
    return (
        show(c_n(2, 1 - a) == c_n(2, a))
        and show(c_n(4, 1 - a) == c_n(4, a))
        and show(c_n(3, 1 - a) == -c_n(3, a))
    )


@theorem
def the_product_c_n_U_n_is_invariant_for_every_n_the_program_checks():
    """c_n(beta) U_n(-b) = c_n(alpha) U_n(b): with c_n(beta) = (-1)^n c_n(alpha) and
    U_n(-b) = (-1)^n U_n(b) the two signs cancel.  Checked in the c-part, n = 2..12."""
    a = unknown("alpha")
    un = unknown("Un")
    return all(show(c_n(n, 1 - a) * (((-1) ** n) * un) == c_n(n, a) * un) for n in range(2, 13))


@theorem
def every_allowed_degree_has_even_total_parity():
    """For j = n mod 2, (-1)^(n+j) = +1: c_n gets (-1)^n from the swap, P_{n,j} gets (-1)^j."""
    return all(
        (-1) ** (n + j) == 1 for n in range(2, 13) for j in range(0, n + 1) if (j - n) % 2 == 0
    )


# ---------------------------------------------------------------- 4. covariance of the rows


@theorem
def the_two_fast_rows_are_odd_and_the_slow_potential_is_even():
    """Under (u1,u2,w) -> (-u1,-u2,-w) with X, Y1 fixed:
    row1 = 2 u2 + w Y1/4 is odd, row2 = 3 u1 is odd, U = -(3/2) u1^2 + u2^2 + w Y1 u2/4 is even."""
    u1 = unknown("u1")
    u2 = unknown("u2")
    w = unknown("w")
    Y1 = unknown("Y1")
    row1 = 2 * u2 + w * Y1 / 4
    row1f = 2 * (-u2) + (-w) * Y1 / 4
    row2 = 3 * u1
    row2f = 3 * (-u1)
    U = -(3 * u1**2) / 2 + u2**2 + w * Y1 * u2 / 4
    Uf = -(3 * (-u1) ** 2) / 2 + (-u2) ** 2 + (-w) * Y1 * (-u2) / 4
    z = -w * Y1 / 8
    zf = w * Y1 / 8
    return show(row1f == -row1) and show(row2f == -row2) and show(Uf == U) and show(zf == -z)


@theorem
def the_p4_coefficient_T_is_invariant():
    """T(u1,u2,X,Y1;w) = 5 nu X Y1/16 + 15 (1-3 nu) X Y1/32 - w X u2/4 satisfies
    T(-u1,-u2,X,Y1;-w) = T(u1,u2,X,Y1;w); on the graph u2 = -w Y1/8, T = Lambda X Y1 with
    Lambda = (15 - 35 nu + w^2)/32, even in w."""
    nu = unknown("nu")
    X = unknown("X")
    Y1 = unknown("Y1")
    u2 = unknown("u2")
    w = unknown("w")

    def T(x, u2v, z):
        return 5 * nu * x * Y1 / 16 + 15 * (1 - 3 * nu) * x * Y1 / 32 - z * x * u2v / 4

    swapped = T(X, -u2, -w) - T(X, u2, w)
    graph_T = 5 * nu * X * Y1 / 16 + 15 * (1 - 3 * nu) * X * Y1 / 32 - w * X * (-w * Y1 / 8) / 4
    Lambda_times = ((15 - 35 * nu + w * w) / 32) * X * Y1
    return show(swapped == 0) and show(graph_T == Lambda_times)


# ---------------------------------------------------------------- 5. sign and monotonicity


@theorem
def product_of_nonnegatives_is_nonnegative():
    """The one nonlinear step: a >= 0 and b >= 0 give a b >= 0."""
    a = unknown("a")
    b = unknown("b")
    with given(a >= 0, b >= 0):
        return show(a * b >= 0)


@theorem
def increment_has_the_sign_of_Lambda_s_above_the_threshold():
    """Lambda > 0, |D - p^2 t| <= M p^3 with t = Lambda s >= 2 M p: D >= p^2 t / 2 > 0."""
    t = unknown("t")
    M = unknown("M")
    p = unknown("p")
    D = unknown("D")
    with given(p > 0, M > 0, D - p**2 * t >= -M * p**3, t >= 2 * M * p):
        step = show(p**2 * (t / 2 - M * p) >= 0)
        return step and show(p**2 * t / 2 <= D) and show(D > 0)


@theorem
def increment_has_the_sign_of_Lambda_s_below_minus_threshold():
    """Same with t <= -2 M p: D <= p^2 t / 2 < 0."""
    t = unknown("t")
    M = unknown("M")
    p = unknown("p")
    D = unknown("D")
    with given(p > 0, M > 0, D - p**2 * t <= M * p**3, t <= -2 * M * p):
        step = show(p**2 * (-t / 2 - M * p) >= 0)
        return step and show(p**2 * t / 2 >= D) and show(D < 0)


@theorem
def X_Y1_is_A_squared_sin_cos():
    """With r = |A|, X = r cos phi, Y1 = r sin phi and c^2 + s^2 = 1: X Y1 = r^2 c s."""
    r = unknown("r")
    c = unknown("c")
    s = unknown("s")
    with given(c**2 + s**2 == 1):
        return show(r * c * r * s == r**2 * c * s)


@theorem
def threshold_on_phase_distance_gives_threshold_on_X_Y1():
    """|X Y1| >= r2 d / 2 (Jordan, |delta| <= pi/4) and d >= 4 M p / (Lambda r2) give
    Lambda |X Y1| >= 2 M p; r2 = |A|^2."""
    L = unknown("L")
    r2 = unknown("r2")
    d = unknown("d")
    M = unknown("M")
    p = unknown("p")
    a = unknown("a")
    with given(L > 0, r2 > 0, d > 0, M > 0, p > 0, a >= r2 * d / 2, L * r2 * d >= 4 * M * p):
        return show(L * a >= 2 * M * p)


@theorem
def with_A_in_place_of_A_squared_the_threshold_is_too_weak():
    """The missed hypothesis: at |A| = 1/2, the threshold K p/(Lambda |A|) = 2 K p/Lambda is
    half of what is needed, 4 K p/(Lambda |A|^2) = 8 K p/Lambda."""
    K = unknown("K")
    L = unknown("L")
    p = unknown("p")
    with given(K > 0, L > 0, p > 0):
        a = exact("1/2")
        d_stated = K * p / (L * a)
        d_needed = K * p / (L * a**2)
        return show(d_needed == 2 * d_stated) and show(d_needed > d_stated)


@theorem
def the_old_variable_takes_both_signs_when_J_beats_Lambda_s():
    """D_old = p^2 (t + J) + e, |e| <= M p^3, t = Lambda s.  If J0 > |t| + M p, then J = +J0
    gives D > 0 and J = -J0 gives D < 0."""
    t = unknown("t")
    J0 = unknown("J0")
    M = unknown("M")
    p = unknown("p")
    Dp = unknown("Dp")
    Dm = unknown("Dm")
    with given(
        p > 0,
        M > 0,
        J0 + t - M * p > 0,
        J0 - t - M * p > 0,
        Dp - p**2 * (t + J0) >= -M * p**3,
        Dm - p**2 * (t - J0) <= M * p**3,
    ):
        return (
            show(p**2 * (J0 + t - M * p) > 0)
            and show(p**2 * (J0 - t - M * p) > 0)
            and show(Dp > 0)
            and show(Dm < 0)
        )


@theorem
def the_per_circuit_ripple_terms_telescope_to_the_end_values():
    """sum_{n<N} [d(n+1) - d(n)] = d(N) - d(0): the p^2 J per circuit adds up to the two ends."""
    d0 = unknown("d0")
    d1 = unknown("d1")
    d2 = unknown("d2")
    d3 = unknown("d3")
    return show((d1 - d0) + (d2 - d1) + (d3 - d2) == d3 - d0)


@theorem
def the_rows_are_a_hypothesis():
    return sorry(
        "R-rows: (R) |D0 v* - p^2 Lambda X Y1| <= M_r p^3, and rows 1..4 with their O(p) "
        "remainders, on B(d,V).  Supplied by r3-k4-cnew-rows (reduced: its S1, S2, S3, S7a and "
        "J-row3 read from note 183 and the source ledger)."
    )


@theorem
def the_normal_form_is_built_from_zero_mean_primitives():
    return sorry(
        "J-pipe: the change of note 183 (1) is a finite composition of maps exp(X_G) whose "
        "generators G are zero-mean primitives along the inner Kepler flow, and the frame, the "
        "W-weights, the second averaging and the finite-circuit averages are built from S-fixed "
        "outer data and inner-orbit means.  Read from note 183 (1) and the h24/H21 pipeline."
    )


@theorem
def the_exact_ripple_of_the_physical_v():
    return sorry(
        "R1: C_old - C_new = (3 nu sqrt K/8) W^3 p^7 cos 2 lam (1+O(p)) + O(p^8) at the sections, "
        "hence D0 C_old - D0 C_new = p^4 J + O(p^5) with J of both signs.  "
        "r3-k4-cnew-section-shift, its sorries S-torque, S-ripple, S-other, S-spin, S-cross."
    )


@main
def report():
    print(
        "C_new covariance and sign: swap symplectic, Legendre parity through Bonnet, mass moments, "
        "row covariance and the per-circuit sign of v_new all checked; the rows, the normal form "
        "and R1 are named sorries (joins read from note 183 and the k4 leaves)."
    )
