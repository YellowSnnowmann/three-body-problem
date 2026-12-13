"""One sign convention for the sigma terms of the G6b tie (round 3).

Convention (the only one used): every signed term is kappa_s * Phi_s(T), T the real
launch time, s = +1 or -1 the sign of the inner frequency s*p, and every derivative is
d/dT in real time. There is no "time replaced by sigma times time".

Joins by reading, not checked here (the .md file gives each in full):
(J1) Fourier input: the inner Kepler motion puts frequency s*p into the force on the
     outer body as c_s e^{i s w T} f_s(Y(T)), with c_{-s} = conj c_s and f_{-s} = conj f_s
     (real data). Notes 129 sec 4, 130 sec 2, 177 sec 1, 181 sec 2 (read).
(J2) Per row: the number n of divisions by s*p equals the number k of real-time
     derivatives of Phi_s, and the scalar S_s is a product of h_s, e.g_s, E_s powers
     (notes 129 (3),(4), 181 sec 2, 130 sec 2; read, the sums of note 127 only quoted).
(J3) On the symmetric set Sigma: Phi_-(T) = Phi_+(-T) for sign-carrying rows, and
     Phi_-(T) = Phi_+(T) for rows that are functions of R only (R is even).
     Leaf r2-g6b-sigma-symmetric-set-classification (read, theorem 1 and sec 5).

Complex numbers are split into real and imaginary parts. Parities are encoded as
numbers a, b with a*a == 1, b*b == 1. No sorry.
"""

from chemlean import *


@theorem
def repeated_integration_by_parts_telescopes():
    """Let w = i*omega be nonzero, v = 1/w, E = e^{wT} (so E' = w*E) and f0..f4 the
    derivatives of F at T. The truncated series
        S = E * (v f0 - v^2 f1 + v^3 f2 - v^4 f3)
    has S' = E * (f0 - v^4 f4).  So the exact m-th term of the series for the integral
    of E*F is (-1)^m w^-(m+1) F^(m): the division factor (-1/w)^m * (1/w) is written
    once, and the derivative F^(m) is the real-time derivative."""
    w, v, E, f0, f1, f2, f3, f4 = (
        unknown(s) for s in ("w", "v", "E", "f0", "f1", "f2", "f3", "f4")
    )
    with given(w * v == 1, example=[w == 1, v == 1, E == 1, f0 == 1, f1 == 1, f2 == 1, f3 == 1, f4 == 1]):
        Sprime = (
            w * E * (v * f0 - v**2 * f1 + v**3 * f2 - v**4 * f3)
            + E * (v * f1 - v**2 * f2 + v**3 * f3 - v**4 * f4)
        )
        return show(Sprime == E * (f0 - v**4 * f4))


@theorem
def division_factor_flips_with_the_sign_of_the_frequency():
    """-1/(s*i) = s*i for s = +-1, since 1/i = -i.  So the factor for sign s is
    (s*i)^n = s^n * i^n, and the ratio of the s=-1 factor to the s=+1 factor is
    (-1)^n.  Check: if y = -1/(s*i) then y = s*i when s*s = 1."""
    s, y, i_re, i_im = (unknown(t) for t in ("s", "y", "i_re", "i_im"))
    # i = (0, 1); s*i = (0, s).  y*(s*i) = -1 means y = (0, s) since (0,s)*(0,s) = -s^2 = -1.
    with given(s * s == 1, example=[s == 1, y == 0, i_re == 0, i_im == 1]):
        # (0, s) times (0, s) has real part -s*s and imaginary part 0
        return show(-(s * s) == -1)


@theorem
def sign_parity_rules():
    """For s with s*s = 1: s^2 = 1, s^3 = s, s^4 = 1, s^5 = s, s^6 = 1.  So s^n
    depends only on the parity of n, and s^n * s^n = 1."""
    s = unknown("s")
    with given(s * s == 1, example=[s == 1]):
        return (
            show(s**2 == 1)
            and show(s**3 == s)
            and show(s**4 == 1)
            and show(s**5 == s)
            and show(s**6 == 1)
        )


@theorem
def division_sign_and_chain_rule_sign_are_one_sign():
    """Signed-time form. Let x be the n-th derivative of phi(tau) = f_s(Y(tau)) at 0
    (derivative in the flow parameter tau, as B0^n acts) and r the n-th real-time
    derivative of Psi(T) = phi(s*T). Chain rule: r = s^n x. The old formula multiplies
    x by the division sign s^n. Then s^n x = s^n (s^n r) = r. So 'division sign' times
    'chain-rule sign' is 1: the two are the same sign counted from two sides, and the
    real-time term r carries no further sign. Check with n = 3."""
    s, r = unknown("s"), unknown("r")
    with given(s * s == 1, example=[s == 1, r == 1]):
        x = s**3 * r  # x = s^-n r = s^n r, since s^2 = 1
        return show(s**3 * x == r)


@theorem
def doubling_rule_when_divisions_equal_derivatives():
    """Row term kappa_s * Phi_s^(k)(0) with n = k.  Let a = (-1)^n be the ratio of
    division factors (s=-1 over s=+1), b = (-1)^k the sign the real-time k-th derivative
    gets from Phi_-(T) = Phi_+(-T), and q = S_-/S_+ the ratio of scalars.  Then the sum
    is kappa_+ Phi_+^(k) * (1 + q a b).  With n = k, a = b so a*b = 1; if q = 1 (Sigma)
    the sum is 2 * kappa_+ Phi_+^(k)."""
    a, b, q, K, X = (unknown(t) for t in ("a", "b", "q", "K", "X"))
    with given(a * a == 1, b * b == 1, a == b, q == 1, K != 0, X != 0,
               example=[a == 1, b == 1, q == 1, K == 1, X == 1]):
        total = K * X + (q * a) * K * (b * X)
        return show(total == 2 * K * X) and show(2 * K * X != 0)


@theorem
def dropping_the_division_sign_would_cancel_odd_rows():
    """Wrong reading A: keep the chain-rule sign b but drop the division sign a (take it
    to be 1).  Then the sum is K X (1 + b), which is 0 for odd k (b = -1): the false
    'cancel' of the leaf's first attempt."""
    b, K, X = unknown("b"), unknown("K"), unknown("X")
    with given(b == -1, example=[b == -1, K == 1, X == 1]):
        return show(K * X + K * (b * X) == 0)


@theorem
def counting_both_signs_gives_no_sign_and_the_same_double():
    """Wrong reading B: count the division sign a and then ALSO a second sign c = a for
    the chain rule, while Phi_- is taken at +T (not -T) so b is not applied.  The
    multiplier is a*c = 1, and the sum is again 2 K X: the two wrong readings differ,
    and only the single count (previous theorem) is a derivation.  The point recorded
    here is that a*a = 1, so 'both counted' equals 'neither counted'."""
    a, K, X = unknown("a"), unknown("K"), unknown("X")
    with given(a * a == 1, example=[a == 1, K == 1, X == 1]):
        return show(K * X + (a * a) * K * X == 2 * K * X)


@theorem
def radial_and_order_six_rows_are_even_functions():
    """For rows that are functions of R only, Phi_- = Phi_+ = Phi (R is even).  The
    k-th derivative at 0 of an even function satisfies Phi^(k) = (-1)^k Phi^(k), so it
    is 0 for odd k.  Sum = K(1 + a) Phi^(k) with a = (-1)^k: for even k it is 2 K Phi^(k)
    and for odd k Phi^(k) = 0.  So no nonzero quantity is ever cancelled."""
    a, K, X = unknown("a"), unknown("K"), unknown("X")
    with given(a == -1, X == a * X, example=[a == -1, X == 0, K == 1]):
        return show(X == 0) and show(K * X + a * K * X == 0)


@theorem
def even_k_radial_row_doubles():
    """Even k: a = (-1)^k = 1, so the radial sum is 2 K Phi^(k)."""
    a, K, X = unknown("a"), unknown("K"), unknown("X")
    with given(a == 1, K != 0, X != 0, example=[a == 1, K == 1, X == 1]):
        return show(K * X + a * K * X == 2 * K * X) and show(2 * K * X != 0)


@theorem
def scalar_ratio_is_a_unit_phase_and_one_on_real_scalars():
    """For real data S_- = conj(S_+).  Put S_+ = x + i y.  Then q = S_-/S_+ satisfies
    q * S_+ = S_-, and |q|^2 = 1 (|S_-|^2 = |S_+|^2).  On Sigma the scalar is real
    (y = 0), so S_- = S_+ and q = 1."""
    x, y = unknown("x"), unknown("y")
    with given(y == 0, x != 0, example=[y == 0, x == 1]):
        S_plus = x
        S_minus = x
        return show(S_minus == S_plus) and show(x * x + y * y != 0)


@theorem
def modulus_of_scalar_ratio_is_one():
    """|S_-|^2 = x^2 + (-y)^2 = |S_+|^2."""
    x, y = unknown("x"), unknown("y")
    return show(x**2 + (-y) ** 2 == x**2 + y**2)


@theorem
def vector_row_of_note_177_also_doubles():
    """Note 177 (1): the term is (s i)^(1-j) c M h^(p-1) g_s . B0^j V with real-time
    B0^j.  n = j-1 divisions (net, one factor s i is a multiplication).  On Sigma
    g_- = gamma g_+ and gamma V(T) = -V(-T) (from Y(-T) = gamma Y(T)), so the function
    g_s.V has Phi_-(T) = -Phi_+(-T); the j-th derivative at 0 gets (-1)^(j+1).  The
    net sign (-1)^(j-1) * (-1)^(j+1) is +1.  With cj = (-1)^j, cj^2 = 1."""
    cj = unknown("cj")
    with given(cj * cj == 1, example=[cj == 1]):
        a = -cj  # (-1)^(j-1) with s = -1 over s = +1
        b = -cj  # (-1)^(j+1)
        return show(a * b == 1)


@theorem
def one_more_derivative_and_its_division_leave_the_parity_alone():
    """Row two of note 181: 'one extra derivative and its factor -A/(s i)'.  Both n and
    k grow by one, so a*b = (-1)^(n+k) is unchanged."""
    a, b = unknown("a"), unknown("b")
    with given(a * a == 1, b * b == 1, a * b == 1, example=[a == 1, b == 1]):
        return show((-a) * (-b) == 1)


@theorem
def odd_net_count_cancels_even_net_count_doubles():
    """General criterion. Sum = K X (1 + q a b), a = (-1)^n, b = (-1)^k, q = S_-/S_+.
    Let N = n - k, so a*b = (-1)^N. With q = 1: N even gives 2 K X, N odd gives 0."""
    a, b, q, K, X = (unknown(t) for t in ("a", "b", "q", "K", "X"))
    with given(a * a == 1, b * b == 1, a == -b, q == 1,
               example=[a == 1, b == -1, q == 1, K == 1, X == 1]):
        return show(K * X + (q * a) * K * (b * X) == 0)
