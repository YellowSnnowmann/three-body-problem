"""h4-k5-tie-reversible-sign-radial: time reversal, the frequency swap, and the radial parity.

Three structural facts are used. They are hand proofs in the .md; the checks here are the
algebra those proofs rest on.

  (R)  The clock J_N is real, O(3)-invariant and time-reversal even. This is Lemma R: from the
       regularised Hamiltonian G1 = G0 + f r B + r U of note 122 sec 2 / note 124 sec 1 (read), the
       homological split keeps the mean M even and the generator chi odd, so the composite transform
       commutes with T and Z (and J = lambda T^-1 Z/(f m)) is even.
  (A)  Time reversal swaps the Kepler frequencies: for a T-even F, F_{-w}(x) = F_w(T x). This is
       Theorem A, and the checks below are the frequency bookkeeping.
  (B)  Reality: for a real state, conj F_w(x) = F_{-w}(x). At a symmetric launch T x0 = g x0 with
       g in O(3); O(3)-invariance gives F_{-w}(x0) = F_w(x0); with reality F_w(x0) is real and the
       sigma-pair is 2 F_w(x0). Doubling, never cancellation, for a T-even quantity.

The radial row is special: its real-time function B0^m(1/R) carries no sigma (R is even), so the
two columns of one sign are equal as functions and the signed-time scalar DIFFERENCE is the
Frobenius series -i c (M_p/p) e_1(t^p). That difference is present at t-degree 0 or absent below
t^p: the optional-column dichotomy. It is not a nonzero T-even column that cancels.

Joins by reading / quoted (named sorries at the end; each is in the .md):
  T   reversibility: T:(q,u,r,Y,V)->(q,-u,r,Y,-V) is an antisymplectic involution, G1 is T-even and
      O(3)-invariant, and T Phi^theta = Phi^{-theta} T. Textbook + note 122/124.
  K   the Kepler frequency decomposition: delta = {.,G0} is diagonalisable with integer frequencies
      on bounded-degree polynomials, and g_sigma, h_sigma have frequency sigma. Textbook + note 122.
  Id  the sigma-term is the frequency sigma p part of p^j J (note 126 sec 1, note 181 sec 2).
  W   complex arcs only: Witt's theorem and Zariski density. Textbook, quoted.
  K2  the descent imposes the Gram-symmetry equations (S) as identities on the arc (note 187 sec 2).
  I   per-row form only: the row functions of note 181 sec 2 (both signs) are independent.
  The radial count also reads NF, OR, ID, AR, W0 of leaf r3-k5-tie-radial-scalar-frobenius-join.
A float run is evidence only. Checks over sign/exponent windows are exact, not proofs for all cases;
where a statement is unconditional the .md gives the hand proof.
"""

from fractions import Fraction

from chemlean import *

# --- complex helpers (Gaussian rationals as pairs)


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def csub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def cscale(a, k):
    return (a[0] * k, a[1] * k)


def cconj(a):
    return (a[0], -a[1])


# --- 1. time reversal swaps the signed generators


@theorem
def delta_of_signed_generator_is_i_sigma_times_it():
    """delta q = P, delta P = C - q (lambda = 1), delta C = 0. So
    delta g_sigma = (P - sigma i (C - q))/2 = i sigma (q - C - sigma i P)/2 = i sigma g_sigma.
    Hence g_sigma, h_sigma carry Kepler frequency sigma. Complex samples, both sigma."""
    ok = True
    samples = (((1, 2), (3, -1), (5, 4)), ((0, 0), (0, 0), (0, 0)), ((2, 1), (-1, 3), (4, 2)))
    for s in (1, -1):
        for q, C, P in samples:
            g = cscale(csub(csub(q, C), cmul((0, s), P)), Fraction(1, 2))  # (q - C - s i P)/2
            dg = cscale(
                csub(P, cmul((0, s), csub(C, q))), Fraction(1, 2)
            )  # (delta q - s i delta P)/2
            isg = cmul((0, s), g)  # i s g_sigma
            ok = ok and dg == isg
    return show(ok)


@theorem
def time_reversal_swaps_the_signed_generators():
    """T fixes X = q - C and r - A, and negates P = r u and D = q.u. Writing
    g_sigma = (X - sigma i P)/2 and h_sigma = ((r-A) - sigma i D)/2, then
    g_sigma(T x) = g_{-sigma}(x) and h_sigma(T x) = h_{-sigma}(x) at every state."""
    X, P, rA, D = (unknown(n) for n in ("X", "P", "rA", "D"))
    ok = True
    for s in (1, -1):
        # under T: P -> -P, D -> -D, X and r-A fixed
        g_s_Tx = (X / 2, (-s * (-P)) / 2)
        g_ms = (X / 2, (s * P) / 2)
        h_s_Tx = (rA / 2, (-s * (-D)) / 2)
        h_ms = (rA / 2, (s * D) / 2)
        ok = ok and show(g_s_Tx[0] == g_ms[0]) and show(g_s_Tx[1] == g_ms[1])
        ok = ok and show(h_s_Tx[0] == h_ms[0]) and show(h_s_Tx[1] == h_ms[1])
    return ok


@theorem
def reversal_reflects_the_frequency_of_a_monomial():
    """A monomial g_+^a g_-^b h_+^c h_-^d has frequency a-b+c-d. T sends it to
    g_-^a g_+^b h_-^c h_+^d, of frequency -(a-b+c-d). So T is a reflection of the frequency."""

    def freq(a, b, c, d):
        return a - b + c - d

    ok = True
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    ok = ok and freq(b, a, d, c) == -freq(a, b, c, d)
    return show(ok)


@theorem
def delta_anticommutes_with_time_reversal():
    """delta acts on the monomial (a,b,c,d) by i(a-b+c-d) and T by (a,b,c,d)->(b,a,d,c).
    Because freq(T m) = -freq(m), delta(F o T) = -(delta F) o T for every monomial F.
    (Both sides carry the same i; only the integer frequency is compared.)"""

    def freq(m):
        return m[0] - m[1] + m[2] - m[3]

    def T(m):
        return (m[1], m[0], m[3], m[2])

    ok = True
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    m = (a, b, c, d)
                    ok = ok and freq(m) == -freq(T(m))  # delta(F o T)
                    ok = ok and -freq(T(m)) == freq(m)  # -(delta F) o T
    return ok


# --- 2. reality and the doubling / cancelling criterion


@theorem
def even_quantity_doubles():
    """Theorem A at a symmetric point: N_- = N_+. Reality: N_- = conj N_+. With N_+ = x + i y this
    forces y = 0 (a T-even quantity is real there) and the pair sums to 2x."""
    x, y = unknown("x"), unknown("y")
    with given(-y == y):
        return show(y == 0) and show(x + x == 2 * x)


@theorem
def odd_quantity_cancels():
    """The only way a tie can cancel at a symmetric point is a T-odd quantity: N_- = -N_+ with
    reality N_- = conj N_+ gives x = 0 and the pair sums to 0."""
    x = unknown("x")
    with given(x == -x):
        return show(x == 0) and show(x + (-x) == 0)


@theorem
def dropping_the_sigma_of_the_division_factor_breaks_reality():
    """A T-even clock cannot have a purely imaginary residue. For j = 2, if the division factor
    lost its sigma, (s i)^(-1) -> i^(-1), the sum over s of -i (a - s i b)/2 would be -i a:
    imaginary part -a. Reality rules that reading out."""
    s, a, b = unknown("s"), unknown("a"), unknown("b")
    t_plus = cmul((0, -1), (a / 2, -s * b / 2))
    t_minus = cmul((0, -1), (a / 2, s * b / 2))
    return show(t_plus[0] + t_minus[0] == 0) and show(t_plus[1] + t_minus[1] == -a)


# --- 3. the residue of note 126 (3) is T-even
# and the leading term of the clock is T-even


def _note126_power(j, s):
    """(s i)^(1-j) for j = 1..4 as (re, im): 1, -s i, -1, s i (uses 1/s = s)."""
    return [(1, 0), (0, -s), (-1, 0), (0, s)][j - 1]


def _note126_term(j, s, a, b):
    """(s i)^(1-j) g_s . v_j with g_s = (X - s i P)/2, a = X.v_j, b = P.v_j."""
    return cmul(_note126_power(j, s), (a / 2, -s * b / 2))


@theorem
def note126_residue_is_time_reversal_even():
    """Note 126 (3): T fixes X = q - C, negates P = r u, and v_j = B0^j V = Y^(j+1)(0) picks up
    (-1)^(j+1). So a -> (-1)^(j+1) a and b -> (-1)^j b, and term_s(T x) = term_{-s}(x) for
    j = 1..4, at every state. This is Theorem A on the one formula where sigma is explicit."""
    s, a, b = unknown("s"), unknown("a"), unknown("b")
    ok = True
    with given(s * s == 1):
        for j in range(1, 5):
            at_tx = _note126_term(j, s, (-1) ** (j + 1) * a, (-1) ** j * b)
            minus = _note126_term(j, -s, a, b)
            ok = ok and show(at_tx[0] == minus[0]) and show(at_tx[1] == minus[1])
    return ok


@theorem
def note126_pairs_are_equal_and_real_at_a_symmetric_point():
    """At a symmetric launch gamma fixes X, negates P, and gamma v_j = (-1)^(j+1) v_j, so
    a = (-1)^(j+1) a and b = (-1)^j b. Then term_+ = term_- and both are real: the pair doubles,
    for j = 1..4 (and the imaginary part is 0)."""
    s, a, b = unknown("s"), unknown("a"), unknown("b")
    ok = True
    for j in range(1, 5):
        with given(s * s == 1, a == (-1) ** (j + 1) * a, b == (-1) ** j * b):
            plus = _note126_term(j, s, a, b)
            minus = _note126_term(j, -s, a, b)
            ok = ok and show(plus[0] == minus[0]) and show(plus[1] == minus[1])
            ok = ok and show(plus[1] == 0)
    return ok


@theorem
def leading_term_of_the_clock_is_time_reversal_even():
    """The leading term of J is s^2 (A/m)(z^2/2 - K) (note 122 (2)). T fixes A, K, s and negates
    z, so z^2/2 - K is even: the whole leading term is T-even."""
    z, K = unknown("z"), unknown("K")
    even = z * z / 2 - K
    at_t = (-z) * (-z) / 2 - K
    return show((-z) * (-z) - z * z == 0) and show(even == at_t)


# --- 4. the radial row: parity of B0^m(1/R)
# Gaussian rationals for polynomials in u = 1/R, h = Y.V, v = V.V, K.


def _gm(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def _add(P, mono, c):
    old = P.get(mono, (Fraction(0), Fraction(0)))
    new = (old[0] + c[0], old[1] + c[1])
    if new == (0, 0):
        P.pop(mono, None)
    else:
        P[mono] = new


_ONE = (Fraction(1), Fraction(0))


def _D(P):
    """The outer Kepler flow derivation B0 = D on u = 1/R, h = Y.V, v = V.V:
    D u = -h u^3, D h = v - K u, D v = -2 K h u^3, D K = 0. Monomial key (a,b,c,d)."""
    out = {}
    for (a, b, c, d), co in P.items():
        if a:
            _add(out, (a + 2, b + 1, c, d), _gm(co, (Fraction(-a), Fraction(0))))
        if b:
            _add(out, (a, b - 1, c + 1, d), _gm(co, (Fraction(b), Fraction(0))))
            _add(out, (a + 1, b - 1, c, d + 1), _gm(co, (Fraction(-b), Fraction(0))))
        if c:
            _add(out, (a + 3, b + 1, c - 1, d + 1), _gm(co, (Fraction(-2 * c), Fraction(0))))
    return out


def _Dint(P):
    out = {}
    for mono, c in P.items():
        out[mono] = c if type(c) is tuple else (Fraction(c), Fraction(0))
    res = _D(out)
    return {m: c[0] for m, c in res.items()}


@theorem
def radial_derivative_parity():
    """D flips the h-parity of every monomial (u -> h u^3, v -> K h u^3, h -> v and K u both weight
    but h^1->h^0 for the K u part, so the parity flips). Hence every monomial
    of D^m(1/R) has h-degree == m mod 2: D^m(1/R) = 0 on h = Y.V = 0 for m odd, nonzero there for
    m even (m <= 12)."""
    P = {(1, 0, 0, 0): 1}
    ok = True
    for m in range(1, 13):
        P = _Dint(P)
        ok = ok and all(mono[1] % 2 == m % 2 for mono in P)
        at_h0 = {mono: c for mono, c in P.items() if mono[1] == 0}
        ok = ok and ((not at_h0) if m % 2 else bool(at_h0))
    return show(ok)


@theorem
def second_and_third_radial_derivatives_match_note_129():
    """At R = 1, V.V = 2K, h = w: D^2(1/R) = 3w^2 - K and D^3(1/R) = 5w(2K - 3w^2) (note 129
    sec 5). Exact, 20 points. These are the even-row values at the constant point."""
    u = {(1, 0, 0, 0): 1}
    d2, d3 = _Dint(_Dint(u)), _Dint(_Dint(_Dint(u)))

    def ev(P, K, w):
        return sum(c * (w**b) * ((2 * K) ** cc) * (K**d) for (a, b, cc, d), c in P.items())

    ok = True
    for K in range(1, 5):
        for w in range(-2, 3):
            ok = ok and ev(d2, K, w) == 3 * w * w - K
            ok = ok and ev(d3, K, w) == 5 * w * (2 * K - 3 * w * w)
    return show(ok)


# --- 5. the signed-time scalar difference and Frobenius


def _sqrt_minus_one(p):
    return next(x for x in range(2, p) if x * x % p == p - 1)


@theorem
def signed_time_scalar_difference_is_the_sum_of_the_projections():
    """c_sigma = kappa i sigma h_sigma. Then c_+ - c_- = kappa i (h_+ + h_-). When f is even,
    f'(sigma T) = sigma f'(T), so c_+ f'(T) + c_- f'(-T) = (c_+ - c_-) f'(T). Exact in F_p,
    p = 1 mod 4, all kappa and h_+,-."""
    ok = True
    for p in (13, 17, 29):
        i = _sqrt_minus_one(p)
        for kappa in range(1, p):
            for hp in (1, 3, 7):
                for hm in (0, 2, 5):
                    cp = kappa * i * hp % p
                    cm = -kappa * i * hm % p
                    ok = ok and (cp - cm) % p == kappa * i * (hp + hm) % p
                    # even f: f'(+T)=f'(T), f'(-T) = -f'(T); sum = (c_+ - c_-) f'(T)
                    fprime = 4
                    total = (cp * fprime + cm * (-fprime)) % p
                    ok = ok and total == (cp - cm) * fprime % p
    return show(ok)


@theorem
def two_projections_add_to_the_first_component():
    """g_sigma = (1, -sigma i, 0)/2 gives e.g_+ + e.g_- = e_1, e.g_+ - e.g_- = -i e_2, and
    (e.g_+)(e.g_-) = (e_1^2 + e_2^2)/4. Hence h_+ + h_- = (e.g_+ + e.g_-)(t^p) = e_1(t^p) after
    Frobenius. Exact in F_p, p = 1 mod 4."""
    ok = True
    for p in (13, 17, 29):
        i = _sqrt_minus_one(p)
        inv2 = pow(2, -1, p)
        for e1 in range(p):
            for e2 in range(0, p, 2):
                gp = (e1 - i * e2) * inv2 % p
                gm = (e1 + i * e2) * inv2 % p
                ok = ok and (gp + gm) % p == e1
                ok = ok and (gp - gm) % p == (-i * e2) % p
                ok = ok and gp * gm % p == (e1 * e1 + e2 * e2) * pow(4, -1, p) % p
    return show(ok)


def _series_pow(coeffs, p, n):
    out = [1] + [0] * n
    for _ in range(p):
        new = [0] * (n + 1)
        for a, x in enumerate(out):
            if x:
                for b, y in enumerate(coeffs):
                    if a + b <= n and y:
                        new[a + b] = (new[a + b] + x * y) % p
        out = new
    return out


@theorem
def pth_power_of_a_prime_field_series_is_its_value_at_t_to_the_p():
    """h(t)^p = h(t^p) in F_p[[t]] (Fermat on each coefficient and (x+y)^p = x^p + y^p). Exact,
    p in 5, 7, 11, 13, to t^(4p)."""
    ok = True
    for p in (5, 7, 11, 13):
        for seed in range(6):
            h = [(3 * seed + 2 * k * k + 1) % p for k in range(5)]
            rhs = [0] * (4 * p + 1)
            for k, c in enumerate(h):
                rhs[p * k] = c
            ok = ok and _series_pow(h, p, 4 * p) == rhs
    return show(ok)


@theorem
def optional_column_dichotomy():
    """A series supported on t-degrees 0, p, 2p, ... is present at t-degree 0, or absent below t^p
    (a difference of 5, or none below 5 + p/l > 6 for p > l). It is never 'cancelled' at an
    intermediate even degree."""
    ok = True
    for p in (7, 11, 13, 101):
        for e0 in (0, 3):
            ser = [0] * (5 * p)
            for k, c in enumerate([e0, 0, 5, 0, 2]):
                ser[p * k] = c
            first = next(k for k, c in enumerate(ser) if c)
            ok = ok and (first == 0) == (e0 != 0)
            ok = ok and first in (0, 2 * p)
            for ell in (1, 2, 3, 5, 6):
                if p > ell:
                    ok = ok and 5 + Fraction(p, ell) > 6
    return show(ok)


# --- 6. the Gram / Witt finite reduction


@theorem
def gram_equality_for_the_reversal_is_the_four_orthogonality_conditions():
    """Lists (q,u,Y,V) and (q,-u,Y,-V) have equal Gram matrices iff their cross terms vanish:
    q.u = 0, Y.u = 0, q.V = 0, Y.V = 0. This is (S) of the Sigma leaf. Exact on small integer
    vectors in R^3."""
    ok = True
    vecs = [(x, y, z) for x in (-2, -1, 0, 1, 2) for y in (-1, 0, 1) for z in (-1, 0, 1)]

    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]

    def gram_equal(L1, L2):
        return all(dot(L1[r], L1[c]) == dot(L2[r], L2[c]) for r in range(4) for c in range(4))

    for q in vecs:
        for u in vecs:
            for Y in vecs:
                for V in vecs:
                    L1 = (q, u, Y, V)
                    L2 = (q, (-u[0], -u[1], -u[2]), Y, (-V[0], -V[1], -V[2]))
                    cond = dot(q, u) == 0 and dot(Y, u) == 0 and dot(q, V) == 0 and dot(Y, V) == 0
                    ok = ok and gram_equal(L1, L2) == cond
    return show(ok)


@theorem
def the_mirror_realizes_the_reversal_and_swaps_the_signed_vectors():
    """On Sigma_l, gamma = diag(1,-1,1): it fixes X = q - C (q, C parallel to e_1), negates
    P = r u (u along e_2), and sends g_sigma = (X - sigma i P)/2 to (X + sigma i P)/2 = g_{-sigma}.
    This is why O(3)-invariance compares the two frequency parts at the same point."""
    X, P = unknown("X"), unknown("P")
    ok = True
    mP = -P
    for s in (1, -1):
        gamma_g_s = (X / 2, (-s * mP) / 2)  # gamma negates P: -sigma i (-P)
        g_ms = (X / 2, (s * P) / 2)  # g_{-sigma} = (X + sigma i P)/2
        ok = ok and show(gamma_g_s[0] == g_ms[0]) and show(gamma_g_s[1] == g_ms[1])
    return ok


# --- 7. the joins that no program checks here


@theorem
def reversibility_is_textbook_and_read():
    """T: (q,u,r,Y,V) -> (q,-u,r,Y,-V) is an antisymplectic linear involution,
    {F o T, H o T} = -{F, H} o T; the regularised G1 of note 124 sec 1 (read) is T-even and
    O(3)-invariant (each term a polynomial in r, A, z^2, e.q, q^2 and dot products); the Kepler
    flow obeys T Phi^theta = Phi^{-theta} T. Textbook, read in notes 122 sec 2, 124 sec 1."""
    return sorry(
        "T: antisymplectic time reversal, G1 T-even and O(3)-invariant, T Phi = Phi^{-1} T; "
        "textbook and read in notes 122 sec 2 and 124 sec 1"
    )


@theorem
def kepler_frequency_decomposition():
    """delta = {., G0} acts on bounded-degree polynomials as a diagonalisable operator with integer
    eigenvalues i k; g_sigma, h_sigma have frequency sigma; the Laplace/excess argument of note 122
    sec 2 ('no frequencies above the degree') bounds the frequencies by the degree. Read in note 122
    sec 2, note 124 secs 2-3, note 126 sec 1; textbook (periodic Kepler flow)."""
    return sorry(
        "K: integer Kepler frequencies, finite-dimensional eigenspaces, frequency bound by "
        "degree; textbook and read in notes 122 sec 2, 124 secs 2-3, 126 sec 1"
    )


@theorem
def sigma_term_is_the_frequency_sigma_p_part():
    """Id: the residue that the descent reads is the frequency sigma p part of p^j J; other
    frequencies give no denominator p. Read in note 126 sec 1 ('only +-p need be followed') and the
    row table of note 181 sec 2."""
    return sorry(
        "Id: the sigma-term is the frequency sigma p part of p^j J (note 126 sec 1, note 181 "
        "sec 2); read"
    )


@theorem
def witt_and_zariski_density_for_complex_arcs():
    """W: two lists of vectors in C^3 with equal Gram matrices and a nondegenerate span differ by an
    element of O(3,C) (Witt); a polynomial invariant under O(3,R) is invariant under O(3,C)
    (Zariski density). Textbook, quoted; used only for complex arcs."""
    return sorry("W: Witt's theorem and Zariski density for O(3,R) vs O(3,C); textbook, quoted")


@theorem
def descent_imposes_the_gram_symmetry_as_an_identity():
    """K2: the descent of notes 186 and 187 can impose the equations (S) of the Sigma leaf as
    identities on the arc (as note 187 sec 2 imposes w = 0). Read, not rederived."""
    return sorry(
        "K2: the Sigma equations hold identically on the descent arc (note 187 sec 2); read"
    )


@theorem
def per_row_split_needs_row_independence():
    """I: the six row functions of note 181 sec 2 (all three rows, both signs) are linearly
    independent on states, so a T-even total splits row by row. Read from note 181 sec 5; the total
    per degree does not need it."""
    return sorry(
        "I: the row functions of note 181 sec 2 (both signs) are independent (note 181 "
        "sec 5); read, not rederived"
    )


@theorem
def normal_form_scheme_and_integrality_below_the_cutoff():
    """NF: after the exact normalisation below 7p/6 the Hamiltonian is H_i + Z0 + H1, all
    coefficients integral at p through order N, Z0 = f B + tide terms, and high generators do not
    interact. Read in note 129 sec 2, note 126 sec 1, note 74 sec 2."""
    return sorry(
        "NF: normal-form scheme and integrality below the cutoff (notes 74 sec 2, 126 sec 1, "
        "129 sec 2); read, not rederived"
    )


@theorem
def order_rules_and_rotation_frequency_bound():
    """OR: tide l has order 2l+2; an inner bracket adds 0 orders, an outer bracket 1, an f B bracket
    3; Taylor degree a costs 5a; jet degree k <= b+a; the frequency bound |h| <= (angular degree)+k
    of note 74 (2). Read in note 74 secs 1, 3 and note 129 sec 2."""
    return sorry(
        "OR: order rules and the rotation frequency bound (note 74 secs 1 and 3, note 129 "
        "sec 2); read"
    )


@theorem
def mean_quadrupole_ideal_kills_the_b_positive_row():
    """ID: the row r = 2, b = 1, L = p-1, k = 1 vanishes on evaluation at the circle (the mean
    quadrupole preserves the ideal of functions vanishing at zero eccentricity). Read in note 129
    sec 3, last paragraph, and note 74 sec 4."""
    return sorry(
        "ID: mean-quadrupole ideal kills the b > 0 row at order N-1 (note 129 sec 3, note 74 "
        "sec 4); read, not rederived"
    )


@theorem
def descent_arc_is_algebraic_over_a_number_field_with_i():
    """AR: the descent arc e(t), z(t) is an algebraic power series over a number field containing i,
    with finitely many denominator primes. Read in note 124 sec 4 and note 187 sec 2."""
    return sorry(
        "AR: descent arc algebraic over a number field with i (notes 124 sec 4, 74 sec 6, 187 "
        "sec 2); read"
    )


@theorem
def w_is_zero_on_the_whole_apsidal_arc():
    """W0: the apsidal family imposes Y.V = 0 as an identity in t (note 187 sec 2). Read."""
    return sorry("W0: identity w = Y.V = 0 on the apsidal arc (note 187 sec 2); read")


# --- 8. assembly


@theorem
def time_reversal_doubling_on_sigma():
    """Total statement (no join I). J_N is T-even (Lemma R, joins T and K), so its frequency-p and
    frequency-(-p) parts are equal at a real symmetric launch (Theorem A + Corollary B, joins Id,
    W): the residue is twice the plus column, and the pair is real. This is rows one, two and radial
    together at each degree."""
    return (
        delta_of_signed_generator_is_i_sigma_times_it()
        and time_reversal_swaps_the_signed_generators()
        and reversal_reflects_the_frequency_of_a_monomial()
        and delta_anticommutes_with_time_reversal()
        and even_quantity_doubles()
        and odd_quantity_cancels()
        and note126_residue_is_time_reversal_even()
        and note126_pairs_are_equal_and_real_at_a_symmetric_point()
        and leading_term_of_the_clock_is_time_reversal_even()
        and reversibility_is_textbook_and_read()
        and kepler_frequency_decomposition()
        and sigma_term_is_the_frequency_sigma_p_part()
    )


@theorem
def radial_row_doubles_or_vanishes_by_parity():
    """The radial row (function B0^m(1/R), no sigma): D^m(1/R) = 0 on the apsidal arc for m odd
    (h-parity), and doubles for m even (h_+ + h_- = e_1(t^p)). The signed-time scalar DIFFERENCE
    c_+ - c_- = -i c (M_p/p) e_1(t^p) is the Frobenius series, present at difference 5 or absent
    below 5 + p/l: the optional-column dichotomy. It is not a nonzero even column that cancels."""
    return (
        radial_derivative_parity()
        and second_and_third_radial_derivatives_match_note_129()
        and signed_time_scalar_difference_is_the_sum_of_the_projections()
        and two_projections_add_to_the_first_component()
        and pth_power_of_a_prime_field_series_is_its_value_at_t_to_the_p()
        and optional_column_dichotomy()
        and normal_form_scheme_and_integrality_below_the_cutoff()
        and order_rules_and_rotation_frequency_bound()
        and mean_quadrupole_ideal_kills_the_b_positive_row()
    )


@theorem
def gram_symmetry_gives_the_frequency_swap_on_arcs():
    """Witt / Zariski reduction: on a real or complex algebraic arc with the Gram symmetry (S)
    (join K2), a nondegenerate span gives g(t) in O(3) with T x(t) = g(t) x(t) (join W), and
    O(3)-invariance of J_N turns Theorem A into J_{N,-p} = J_{N,p} as series. The planar corner
    n = l = 0 is handled in the .md."""
    return (
        gram_equality_for_the_reversal_is_the_four_orthogonality_conditions()
        and the_mirror_realizes_the_reversal_and_swaps_the_signed_vectors()
        and witt_and_zariski_density_for_complex_arcs()
        and descent_imposes_the_gram_symmetry_as_an_identity()
        and descent_arc_is_algebraic_over_a_number_field_with_i()
        and w_is_zero_on_the_whole_apsidal_arc()
    )


@theorem
def reversible_sign_radial_lemma():
    """h4-k5-tie-reversible-sign-radial, as far as it is shown. The clock J_N is real,
    O(3)-invariant and T-even (Lemma R), so its two Kepler-frequency parts are equal at a real
    symmetric launch and on an algebraic arc in the symmetric set (Theorem A, Corollaries B and C).
    Rows one and two double; the radial row doubles (even m) or vanishes (odd m), and its
    signed-time difference is the Frobenius series -i c (M_p/p) e_1(t^p), the optional-column
    dichotomy. Per-row conclusion needs join I; the radial count needs NF, OR, ID."""
    return (
        time_reversal_doubling_on_sigma()
        and radial_row_doubles_or_vanishes_by_parity()
        and gram_symmetry_gives_the_frequency_swap_on_arcs()
        and per_row_split_needs_row_independence()
    )
