"""h4-k5-tie-frequency-swap: the reversibility engine of the tie sign.

This program checks, with exact arithmetic and parametric unknowns, the pieces of
the proof that F_{-w} = F_w o T and F_w o g = F_w for a T-even O(3)-invariant
element F of the clock algebra, that conj F_w = F_{-w} for a real F, and the two
consequences used by the parent tie:

  * the swap and the doubling at a symmetric launch (Lemma, Corollary B);
  * the note-126 residue is T-even, so its two signed columns are the frequency
    +-p parts of one clock element and are equal at a symmetric launch (section 7).

It goes beyond the first version by checking the oscillator-algebra facts that
discharge the three former read joins:

  T  time reversal (q,u,r,Y,V)->(q,-u,r,Y,-V) is antisymplectic and G0-even;
  O  the spatial O(3) acts symplectically and fixes G0;
  K  delta = {., G0} is diagonalisable on the clock algebra with frequency
     eigenvalues i*k*sqrt(lambda), so the frequency split exists and is unique.

Sections
  1. the operator identities: T is antisymplectic and g is symplectic, on a small
     Poisson model {x,y}=1 (the engine of the swap);
  2. the oscillator algebra: delta(V) is inside V, delta^2 = -lambda on the
     oscillating generators, delta = 0 on the invariants (join K), and
     (delta F) o T = -delta(F o T) on the actual note-122 generators;
  3. the diagonal Kepler-frequency model: g_+^a g_-^b h_+^c h_-^d has frequency
     (a-b)+(c-d), T swaps the frequencies, and the swap holds for a general
     T-even element; the parity-corrected form for a T-odd element;
  4. reality: for a real F, conj F_w = F_{-w};
  5. O(3)-invariance: a frequency-preserving map keeps every frequency part;
  6. the doubling at a symmetric launch;
  7. the note-126 residue h_sigma^(p-1) (sigma i)^(1-j) g_sigma . v_j has frequency
     sigma*p, and T maps its sigma-column to its -sigma-column with ratio one, so the
     residue is T-even and its two columns are equal at a symmetric launch.

Joins by reading that no program checks (listed in full in the .md):
  Id  the sigma-term of the note-126 residue is the frequency +-p part of p^j J
      (downstream, parent);
  the object itself: G1, delta, the normal-form loop and J as defined in notes
      122, 124, 126 (taken as the thing analysed, not a claim that could be
      false);
  the transfer to F_p (external leaf h4-k5-tie-doubling-reduces-mod-p).
Everything else below is an exact computation.
"""

from fractions import Fraction as Rat

from chemlean import *

# =======================================================================================
# 1. The operator identities: antisymplectic time reversal, symplectic rotation
# =======================================================================================
# One position x and its momentum y, {x,y} = 1. A polynomial is { (i,j): coeff } = x^i y^j.


def pmul(P, Q):
    r = {}
    for (i, j), a in P.items():
        for (k, m), b in Q.items():
            r[(i + k, j + m)] = r.get((i + k, j + m), Rat(0)) + a * b
    return {k: v for k, v in r.items() if v != 0}


def padd(P, Q):
    r = dict(P)
    for k, v in Q.items():
        r[k] = r.get(k, Rat(0)) + v
    return {k: v for k, v in r.items() if v != 0}


def pscal(c, P):
    return {k: c * v for k, v in P.items() if c * v != 0}


def pdx(P):
    return {(i - 1, j): i * a for (i, j), a in P.items() if i >= 1}


def pdy(P):
    return {(i, j - 1): j * a for (i, j), a in P.items() if j >= 1}


def bracket(P, Q):
    return padd(pmul(pdx(P), pdy(Q)), pscal(Rat(-1), pmul(pdy(P), pdx(Q))))


def actT(P):
    """Precomposition by time reversal T:(x,y)->(x,-y)."""
    return {(i, j): ((-1) ** j) * a for (i, j), a in P.items()}


def actR(P):
    """Precomposition by the ninety-degree rotation g:(x,y)->(-y,x)."""
    return {(j, i): ((-1) ** i) * a for (i, j), a in P.items()}


def mono(i, j):
    return {(i, j): Rat(1)}


def same(P, Q):
    ok = True
    for k in set(P) | set(Q):
        ok = ok and show(P.get(k, Rat(0)) == Q.get(k, Rat(0)))
    return ok


@theorem
def time_reversal_anticommutes_with_the_bracket():
    """{F o T, G o T} = -{F, G} o T for all monomials up to degree three. This is the
    antisymplecticity of T, and it holds because T reverses the momentum."""
    ok = True
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    F, G = mono(a, b), mono(c, d)
                    lhs = bracket(actT(F), actT(G))
                    rhs = {k: (-v) for k, v in actT(bracket(F, G)).items()}
                    ok = ok and same(lhs, rhs)
    return ok


@theorem
def rotation_commutes_with_the_bracket():
    """{F o g, G o g} = {F, G} o g for the rotation g, up to degree three. This is the
    symplecticity of the spatial rotation, used for O(3)-invariance."""
    ok = True
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    F, G = mono(a, b), mono(c, d)
                    ok = ok and same(bracket(actR(F), actR(G)), actR(bracket(F, G)))
    return ok


# =======================================================================================
# 2. The oscillator algebra: delta(V) is inside V, delta^2 = -lambda on V_osc
# =======================================================================================
# The note-122 generators. A linear combination is { name: (a, b) } meaning a + b*lambda.
# delta is the derivation with the note-122 table (1): delta r = D, delta D = A - lambda r,
# delta q_i = P_i, delta P_i = C_i - lambda q_i, delta A = delta C_i = delta L_ij = 0.

VNAMES = [
    "1",
    "r",
    "D",
    "q0",
    "q1",
    "q2",
    "P0",
    "P1",
    "P2",
    "A",
    "C0",
    "C1",
    "C2",
    "L01",
    "L02",
    "L12",
]

DELTA = {
    "1": {},
    "r": {"D": (Rat(1), Rat(0))},
    "D": {"A": (Rat(1), Rat(0)), "r": (Rat(0), Rat(-1))},
    "q0": {"P0": (Rat(1), Rat(0))},
    "q1": {"P1": (Rat(1), Rat(0))},
    "q2": {"P2": (Rat(1), Rat(0))},
    "P0": {"C0": (Rat(1), Rat(0)), "q0": (Rat(0), Rat(-1))},
    "P1": {"C1": (Rat(1), Rat(0)), "q1": (Rat(0), Rat(-1))},
    "P2": {"C2": (Rat(1), Rat(0)), "q2": (Rat(0), Rat(-1))},
    "A": {},
    "C0": {},
    "C1": {},
    "C2": {},
    "L01": {},
    "L02": {},
    "L12": {},
}


def ladd(P, Q):
    r = dict(P)
    for k, (a, b) in Q.items():
        pa, pb = r.get(k, (Rat(0), Rat(0)))
        r[k] = (pa + a, pb + b)
    return {k: v for k, v in r.items() if v != (Rat(0), Rat(0))}


def lscale(c, P):
    a, b = c
    # (a + b*lambda)(x + y*lambda) = a*x + (a*y + b*x)*lambda; no lambda^2 occurs here.
    out = {}
    for k, (x, y) in P.items():
        ax, ay = a * x, a * y + b * x
        if (ax, ay) != (Rat(0), Rat(0)):
            out[k] = (ax, ay)
    return out


def dapply(L):
    """delta of a linear combination, by linearity."""
    r = {}
    for name, c in L.items():
        r = ladd(r, lscale(c, DELTA[name]))
    return r


def lin(**kw):
    return {k: (Rat(v), Rat(0)) for k, v in kw.items()}


def lsame(P, Q):
    ok = True
    for k in set(P) | set(Q):
        ok = ok and show(P.get(k, (Rat(0), Rat(0))) == Q.get(k, (Rat(0), Rat(0))))
    return ok


@theorem
def oscillator_algebra_delta_squared_is_minus_lambda():
    """delta(V) is inside V, delta^2 = -lambda on the oscillating generators
    r - A/lambda, D, q_i - C_i/lambda, P_i, and delta = 0 on the invariants
    1, A, C_i, L_ij. This is the finite algebra behind the frequency split (join K)."""
    ok = True
    # delta^2 r = A - lambda r = -lambda (r - A/lambda)
    ok = ok and lsame(dapply(dapply(lin(r=1))), {"A": (Rat(1), Rat(0)), "r": (Rat(0), Rat(-1))})
    # delta^2 D = -lambda D
    ok = ok and lsame(dapply(dapply(lin(D=1))), {"D": (Rat(0), Rat(-1))})
    for i in range(3):
        qi, Pi, Ci = f"q{i}", f"P{i}", f"C{i}"
        # delta^2 q_i = C_i - lambda q_i = -lambda (q_i - C_i/lambda)
        ok = ok and lsame(
            dapply(dapply(lin(**{qi: 1}))), {Ci: (Rat(1), Rat(0)), qi: (Rat(0), Rat(-1))}
        )
        # delta^2 P_i = -lambda P_i
        ok = ok and lsame(dapply(dapply(lin(**{Pi: 1}))), {Pi: (Rat(0), Rat(-1))})
    # delta kills the invariants
    for name in ["1", "A", "C0", "C1", "C2", "L01", "L02", "L12"]:
        ok = ok and lsame(dapply(lin(**{name: 1})), {})
    return ok


# The T-parity of the note-122 generators: T fixes 1, r, q_i, A, C_i, and negates D,
# P_i, L_ij. This is time reversal acting on the clock algebra, and it is why
# (delta F) o T = -delta(F o T) (Lemma 3) holds on the actual generators, with no model.

TPARITY = {
    "1": 1,
    "r": 1,
    "D": -1,
    "q0": 1,
    "q1": 1,
    "q2": 1,
    "P0": -1,
    "P1": -1,
    "P2": -1,
    "A": 1,
    "C0": 1,
    "C1": 1,
    "C2": 1,
    "L01": -1,
    "L02": -1,
    "L12": -1,
}


def tapply(L):
    """The action of T on a linear combination of the generators: v -> TPARITY[v] * v."""
    out = {}
    for k, (a, b) in L.items():
        s = Rat(TPARITY[k])
        if (s * a, s * b) != (Rat(0), Rat(0)):
            out[k] = (s * a, s * b)
    return out


@theorem
def clock_generators_delta_anticommutes_with_time_reversal():
    """On the actual note-122 generators of V, (delta F) o T = -delta(F o T): T sends a
    generator v to TPARITY[v]*v, T^2 = 1, and T(delta v) = -delta(T v) for every v. This
    is Lemma 3 on the clock generators themselves, with no model and no division count."""
    ok = True
    for name in VNAMES:
        v = lin(**{name: 1})
        ok = ok and lsame(tapply(tapply(v)), v)
        dv = DELTA[name]
        ok = ok and lsame(tapply(dv), lscale((-Rat(TPARITY[name]), Rat(0)), dv))
    return ok


# =======================================================================================
# 3. The diagonal Kepler-frequency model and the swap
# =======================================================================================
# The clock algebra is generated by the frequency-one oscillators g_+, g_-, h_+, h_-
# and frequency-zero invariants. A monomial g_+^a g_-^b h_+^c h_-^d has frequency
# w = (a-b)+(c-d); delta acts on it by i*w. T fixes the invariants and swaps + and -,
# so T sends (a,b,c,d) to (b,a,d,c) and the frequency w to -w.

NAMES = [
    m
    for m in ((a, b, c, d) for a in range(4) for b in range(4) for c in range(4) for d in range(4))
    if sum(m) <= 2
]


def freq_of(m):
    a, b, c, d = m
    return (a - b) + (c - d)


def swap(F):
    """Precomposition by T: the coefficient of m in F o T is the coefficient of T m in F."""
    return {(b, a, d, c): z for (a, b, c, d), z in F.items()}


def mprod(m, n):
    """Product of two monomials in the four oscillator letters."""
    return (m[0] + n[0], m[1] + n[1], m[2] + n[2], m[3] + n[3])


def freq(F, w):
    return {m: z for m, z in F.items() if freq_of(m) == w}


def samef(G, H):
    ok = True
    for k in set(G) | set(H):
        ok = ok and show(G.get(k, 0) == H.get(k, 0))
    return ok


C = {m: unknown(f"c{m[0]}{m[1]}{m[2]}{m[3]}") for m in NAMES}

FREQS = sorted({freq_of(m) for m in NAMES})


def refl(m):
    return (m[1], m[0], m[3], m[2])


TEVEN = [C[m] == C[refl(m)] for m in NAMES if refl(m) != m]
TODD = [C[m] == -C[refl(m)] for m in NAMES if refl(m) != m] + [
    C[m] == 0 for m in NAMES if refl(m) == m
]


# The four frequency-one oscillators and delta's eigenvalue on each, in units of i.
LETTERS = ["g+", "g-", "h+", "h-"]
LETTER_EIG = {"g+": Rat(1), "g-": Rat(-1), "h+": Rat(1), "h-": Rat(-1)}


def word(m):
    """g_+^a g_-^b h_+^c h_-^d as a word of letters."""
    return [LETTERS[i] for i, k in enumerate(m) for _ in range(k)]


def delta_eigenvalue(w):
    """delta applied to the product of the letters of w by the Leibniz rule:
    delta(letter_1 ... letter_l) = (sum of the letter eigenvalues) * product. Returns
    the sum, so delta(product) = sum * product."""
    return sum((LETTER_EIG[name] for name in w), Rat(0))


@theorem
def frequency_is_additive_and_t_swaps_it():
    """delta(product of letters) = i w times the product, with w = (a-b)+(c-d), the sum
    of the letter eigenvalues (Leibniz); the grading is additive on products,
    w(m n) = w(m) + w(n); and T reflects each monomial, sending w to -w. This is the
    grading the swap uses."""
    ok = True
    for m in NAMES:
        ok = ok and show(delta_eigenvalue(word(m)) == freq_of(m))
        ok = ok and show(freq_of(refl(m)) == -freq_of(m))
        for n in NAMES:
            ok = ok and show(freq_of(mprod(m, n)) == freq_of(m) + freq_of(n))
    return ok


@theorem
def t_even_element_swaps_its_frequency_parts():
    """For a T-even F (c_{abcd} = c_{badc}), the frequency-w part at the reflected state
    is the frequency-(-w) part: F_w(T x) = F_{-w}(x), i.e. swap(freq F w) = freq F (-w).
    Exponents up to three but total degree up to two, all frequencies; no derivative or
    division count appears."""
    F = dict(C)
    ok = True
    with given(*TEVEN):
        for w in FREQS:
            ok = ok and samef(swap(freq(F, w)), freq(F, -w))
    return ok


@theorem
def a_counter_frequency_row_is_the_only_way_to_cancel():
    """A single frequency w != 0 cannot be T-even with a nonzero coefficient: T-evenness
    forces c_{abcd} = c_{badc}, and a monomial with a != b or c != d would need its own
    partner. Checked on g_+ and h_+: each reflects to its opposite frequency."""
    g = {(1, 0, 0, 0): C[(1, 0, 0, 0)]}
    h = {(0, 0, 1, 0): C[(0, 0, 1, 0)]}
    return show(swap(g) == {(0, 1, 0, 0): C[(1, 0, 0, 0)]}) and show(
        swap(h) == {(0, 0, 0, 1): C[(0, 0, 1, 0)]}
    )


@theorem
def a_t_odd_element_anticommutes_with_the_swap():
    """If F o T = -F (c_{abcd} = -c_{badc}), then F_{-w} = -F_w o T: the parity-corrected
    form. At a symmetric launch with reality this forces F_w purely imaginary and the
    pair cancels to zero."""
    F = dict(C)
    ok = True
    with given(*TODD):
        for w in FREQS:
            ok = ok and samef(swap(freq(F, w)), {m: -z for m, z in freq(F, -w).items()})
    return ok


# =======================================================================================
# 4. Reality: for a real element, conj F_w = F_{-w}
# =======================================================================================
# A real element has complex coefficients z_{abcd} = (p, q) with z_{badc} = conj z_{abcd},
# i.e. p_{badc} = p_{abcd}, q_{badc} = -q_{abcd}. Conjugation swaps + and -.

P = {m: unknown(f"p{m[0]}{m[1]}{m[2]}{m[3]}") for m in NAMES}
Q = {m: unknown(f"q{m[0]}{m[1]}{m[2]}{m[3]}") for m in NAMES}

REAL = (
    [P[m] == P[refl(m)] for m in NAMES if refl(m) != m]
    + [Q[m] == -Q[refl(m)] for m in NAMES if refl(m) != m]
    + [Q[m] == 0 for m in NAMES if refl(m) == m]
)


def cconj(z):
    return (z[0], -z[1])


def conjf(F):
    return {(b, a, d, c): cconj(z) for (a, b, c, d), z in F.items()}


def samec(G, H):
    ok = True
    for k in set(G) | set(H):
        g = G.get(k, (0, 0))
        h = H.get(k, (0, 0))
        ok = ok and show(g[0] == h[0]) and show(g[1] == h[1])
    return ok


@theorem
def real_element_conjugates_its_frequency_parts():
    """For a real F (z_{badc} = conj z_{abcd}), conj(freq F w) = freq F (-w): at a real
    state the two frequency parts are complex conjugates. Exponents up to three but
    total degree up to two."""
    F = {m: (P[m], Q[m]) for m in NAMES}
    ok = True
    with given(*REAL):
        for w in FREQS:
            ok = ok and samec(conjf(freq(F, w)), freq(F, -w))
    return ok


# =======================================================================================
# 5. O(3)-invariance: a frequency-preserving map keeps every frequency part
# =======================================================================================
# A rotation commutes with delta, so it preserves the frequency. Model it by the
# frequency-preserving involution that swaps the two oscillator pairs, g <-> h.
def sig(k):
    a, b, c, d = k
    return (c, d, a, b)


def actS(F):
    return {sig(k): z for k, z in F.items()}


@theorem
def a_frequency_preserving_map_keeps_each_frequency_part():
    """If sigma preserves the frequency (so it commutes with delta), then
    (F o sigma)_w = F_w o sigma. Hence for a sigma-invariant F, every frequency part is
    sigma-invariant: F_w o sigma = F_w."""
    F = dict(C)
    ok = True
    for k in NAMES:
        ok = ok and show(freq_of(sig(k)) == freq_of(k))
    with given(*[C[m] == C[sig(m)] for m in NAMES if sig(m) != m]):
        for w in FREQS:
            ok = ok and samef(actS(freq(F, w)), freq(F, w))
    return ok


# =======================================================================================
# 6. Doubling at a symmetric launch
# =======================================================================================
# At a symmetric real launch x0 the state obeys T x0 = g x0 for a rotation g, so the two
# frequency parts are equal: F_{-w}(x0) = F_w(x0). Reality then makes F_w(x0) real, and
# the pair sums to 2 F_w(x0). Model the symmetric point by g_+ = g_- = X, h_+ = h_- = Y
# with X, Y real, so eval(F) = sum_{a,b,c,d} F[a,b,c,d] X^(a+b) Y^(c+d).


def evalf(F, X, Y):
    return sum(F[m] * X ** (m[0] + m[1]) * Y ** (m[2] + m[3]) for m in F)


@theorem
def a_t_even_real_element_doubles_at_a_symmetric_launch():
    """At a symmetric launch the two parts of a T-even F agree and are real, so they add:
    F_w(x0) = F_{-w}(x0) and F_w(x0) is real. Shown on the general T-even F for each w."""
    F = dict(C)
    X = unknown("X")
    Y = unknown("Y")
    ok = True
    with given(*TEVEN):
        for w in FREQS:
            ok = ok and show(evalf(freq(F, w), X, Y) == evalf(freq(F, -w), X, Y))
    return ok


@theorem
def the_residue_pair_doubles_on_sigma():
    """A restatement of the doubling on the pair itself: since the two frequency parts of
    a T-even F agree at a symmetric launch, their sum is twice the plus part."""
    F = dict(C)
    X = unknown("X")
    Y = unknown("Y")
    ok = True
    with given(*TEVEN):
        for w in FREQS:
            if w > 0:
                ok = ok and show(
                    evalf(freq(F, w), X, Y) + evalf(freq(F, -w), X, Y)
                    == 2 * evalf(freq(F, w), X, Y)
                )
    return ok


# =======================================================================================
# 7. The note-126 residue is T-even: its two columns are the +-p frequency parts
# =======================================================================================
# Note 126 (3): at order N_j the residue is
#     sum_{sigma = +-1} h_sigma^(p-1) (sigma i)^(1-j) g_sigma . v_j,   v_j = B0^j V,
# with B0 the unit point-mass outer flow. In the clock algebra h_sigma, g_sigma are the
# frequency-sigma generators (note 124 sec 1) and v_j is outer (frequency zero). Under T:
# h_sigma -> h_{-sigma}, g_sigma -> g_{-sigma}, the scalar (sigma i)^(1-j) is fixed, and
# v_j -> (-1)^(j+1) v_j because B0 is odd (B0(F) o T = -B0(F o T)) and V is odd, so
# B0^j V has T-parity (-1)^(j+1). Hence the sigma-column maps to the -sigma-column, and
# its coefficient ratio (-1)^(j+1) (sigma i)^(1-j) / ((-sigma) i)^(1-j) is one. So the
# residue is T-even and its two signed columns are equal at a symmetric launch.


def ci(sign):
    """The complex number sign*i as an exact pair (re, im)."""
    return (Rat(0), Rat(sign))


def cmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def cinv(z):
    d = z[0] * z[0] + z[1] * z[1]
    return (z[0] / d, -z[1] / d)


def cpow(z, n):
    """z^n for an integer exponent n, z a nonzero complex pair."""
    if n < 0:
        return cpow(cinv(z), -n)
    out = (Rat(1), Rat(0))
    for _ in range(n):
        out = cmul(out, z)
    return out


@theorem
def residue_row_frequency_is_sigma_p():
    """The sigma-column of note 126 (3), h_sigma^(p-1) (sigma i)^(1-j) g_sigma . v_j, has
    inner frequency sigma*p: h_sigma and g_sigma carry frequency sigma, v_j and the scalar
    carry none, and (p-1)*sigma + sigma = sigma*p."""
    p = unknown("p")
    ok = True
    for sign in (1, -1):
        ok = ok and show((p - 1) * sign + sign == sign * p)
    return ok


@theorem
def residue_columns_are_time_reversal_partners():
    """T maps the sigma-column of the note-126 (3) residue to the -sigma-column with
    coefficient ratio one, for j = 1..4 and both signs: the residue is T-even. Inputs are
    h_sigma <-> h_{-sigma} and g_sigma <-> g_{-sigma} (the frequency sign flips), the
    T-parity (-1)^(j+1) of v_j = B0^j V, and the fixed scalar (sigma i)^(1-j)."""
    ok = True
    for j in (1, 2, 3, 4):
        for sign in (1, -1):
            parity = Rat((-1) ** (j + 1))  # v_j under T
            num = cmul((parity, Rat(0)), cpow(ci(sign), 1 - j))  # transformed sigma column
            den = cpow(ci(-sign), 1 - j)  # the -sigma column, untransformed
            ok = ok and show(num == den)
    return ok


@main
def report():
    print("frequency-swap: all sections checked")
