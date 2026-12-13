"""The clock J is T-even and O(3)-invariant: the finite algebra behind Lemma R.

The hand proof is in the .md file. This program checks, over exact rationals and
symbolic unknowns, the finite algebraic facts that proof uses:

  * O(3)-invariance of the scalar contractions;
  * the time-reversal parity of the note-122 generators (including z odd);
  * the parity rule {F,G} -> -e_F e_G of the note-122 bracket TABLE, on every
    entry of the table (the engine that makes delta flip parity);
  * delta = {., G0} as a derivation on the 15 nonconstant generators, that it
    flips the T-parity of every monomial, and that the split loop
    X = delta M/(lambda k^2), chi <- chi - X, M <- M + delta X keeps M even and
    chi odd on a concrete even input (Lemma 7);
  * the oscillator algebra delta^2 = -lambda and the k = 1 eigenvector;
  * the oddness of the note-124 preliminary generator;
  * the time-reversal algebra of the note-126 (3) residue for j = 1..4.

It does NOT check the outer-order rule (chemlean has no calculus): that is the
chain-rule proof of the .md, section 4. It does not check the schematic
inductions (Lemmas 8, 9) or the frequency-split linear algebra (Lemma 6); those
are hand arguments in the .md file.
"""

from fractions import Fraction

from chemlean import *

# ----------------------------------------------------------------------
# O(3) invariance of the scalar blocks (section 3 of the .md).
# ----------------------------------------------------------------------


def rot():
    return [unknown(n) for n in ("g11", "g12", "g13", "g21", "g22", "g23", "g31", "g32", "g33")]


def orth_facts(g):
    g11, g12, g13, g21, g22, g23, g31, g32, g33 = g
    return [
        g11 * g11 + g21 * g21 + g31 * g31 == 1,
        g12 * g12 + g22 * g22 + g32 * g32 == 1,
        g13 * g13 + g23 * g23 + g33 * g33 == 1,
        g11 * g12 + g21 * g22 + g31 * g32 == 0,
        g11 * g13 + g21 * g23 + g31 * g33 == 0,
        g12 * g13 + g22 * g23 + g32 * g33 == 0,
    ]


def orth_example(g):
    g11, g12, g13, g21, g22, g23, g31, g32, g33 = g
    return [
        g11 == 0,
        g12 == -1,
        g13 == 0,
        g21 == 1,
        g22 == 0,
        g23 == 0,
        g31 == 0,
        g32 == 0,
        g33 == 1,
    ]


def apply(g, vx, vy, vz):
    g11, g12, g13, g21, g22, g23, g31, g32, g33 = g
    return (
        g11 * vx + g12 * vy + g13 * vz,
        g21 * vx + g22 * vy + g23 * vz,
        g31 * vx + g32 * vy + g33 * vz,
    )


@theorem
def o3_preserves_squared_length():
    """g in O(3) (symbolic, g^T g = I): |g v|^2 = |v|^2. Covers |q|^2, |V|^2,
    |Y+bq|^2 and R^2 = |Y|^2."""
    g = rot()
    vx, vy, vz = [unknown(n) for n in ("vx", "vy", "vz")]
    ex = orth_example(g) + [v == 0 for v in (vx, vy, vz)]
    gv = apply(g, vx, vy, vz)
    with given(*orth_facts(g), example=ex):
        return show(gv[0] ** 2 + gv[1] ** 2 + gv[2] ** 2 == vx**2 + vy**2 + vz**2)


@theorem
def o3_preserves_dot_product():
    """g in O(3): (g v).(g w) = v.w. Covers q.u, Y.q, e.q = Y.q/R."""
    g = rot()
    vx, vy, vz, wx, wy, wz = [unknown(n) for n in ("vx", "vy", "vz", "wx", "wy", "wz")]
    ex = orth_example(g) + [v == 0 for v in (vx, vy, vz, wx, wy, wz)]
    gv = apply(g, vx, vy, vz)
    gw = apply(g, wx, wy, wz)
    with given(*orth_facts(g), example=ex):
        return show(gv[0] * gw[0] + gv[1] * gw[1] + gv[2] * gw[2] == vx * wx + vy * wy + vz * wz)


# ----------------------------------------------------------------------
# Time reversal T: u -> -u, V -> -V, q, Y fixed (section 3).
# ----------------------------------------------------------------------


@theorem
def t_parity_of_the_generators():
    """A=r(u^2+lambda)/2, C=(lambda-u^2)q/2+Du, B=V^2/2-K/R, s=R^-1/2, and the
    inner kinetic |u|^2 are T-even; D=q.u, P=r u, L=q x u, u, V are T-odd.
    q, Y, e=Y/R are fixed by T. z=V/s is T-ODD (V odd, s even); only z^2 is
    even. The C check uses D u -> (-D)(-u) = +D u, so C is even."""
    r, qx, ux, uy, K = (unknown(n) for n in ("r", "qx", "ux", "uy", "K"))
    lam, Rx = unknown("lam", above=0), unknown("R", above=0)
    Vx, Vy, kk = unknown("Vx"), unknown("Vy"), unknown("k")
    A = r * (ux**2 + uy**2 + lam) / 2
    B = (Vx**2 + Vy**2) / 2 - K / Rx
    D = qx * ux
    P = r * ux
    C = (lam - ux**2 - uy**2) * qx / 2 + D * ux
    ok = True
    ok = show(r * ((-ux) ** 2 + (-uy) ** 2 + lam) / 2 == A)
    ok = ok and show(((-Vx) ** 2 + (-Vy) ** 2) / 2 - K / Rx == B)
    ok = ok and show(qx * (-ux) == -D)
    ok = ok and show(r * (-ux) == -P)
    ok = ok and show((lam - (-ux) ** 2 - (-uy) ** 2) * qx / 2 + (qx * (-ux)) * (-ux) == C)
    ok = ok and show((-kk) ** 2 == kk**2)
    return ok


@theorem
def t_parity_of_the_scaled_velocity_is_odd():
    """z = V/s with s = R^(-1/2) T-even and V T-odd is T-ODD: z o T = -z. G1
    depends on z only through z^2, which is even, so the parity of G1 is
    unaffected; the record is stated anyway."""
    s = unknown("s", above=0)  # s is T-even (a function of Y alone)
    Vx = unknown("Vx")  # a component of V, which is T-odd
    z = Vx / s
    z_at_T = (-Vx) / s
    ok = show(z_at_T == -z)  # odd
    ok = ok and show(z_at_T * z_at_T == z * z)  # z^2 even
    return ok


@theorem
def angular_momentum_is_odd():
    """L_ij = q_i u_j - q_j u_i is T-odd: T fixes q and negates u."""
    qi, qj, ui, uj = (unknown(n) for n in ("qi", "qj", "ui", "uj"))
    L = qi * uj - qj * ui
    return show((qi * (-uj)) - (qj * (-ui)) == -L)


# ----------------------------------------------------------------------
# The bracket TABLE parity rule on every entry (section 3 engine).
# ----------------------------------------------------------------------

# T-parity of each nonconstant generator letter (section 3).
GENERATOR_PARITY = {
    "r": 1,
    "D": -1,
    "A": 1,
    "q0": 1,
    "q1": 1,
    "q2": 1,
    "P0": -1,
    "P1": -1,
    "P2": -1,
    "C0": 1,
    "C1": 1,
    "C2": 1,
    "L01": -1,
    "L02": -1,
    "L12": -1,
}

# Every nonzero bracket type of note 122, as (left, right, [terms]). A term is a
# single generator letter; a left/right entry may be a list meaning "all these
# letters". The rule to check: every term has parity -par(left)*par(right).
TABLE = [
    (["r"], ["D"], ["r"]),
    (["r"], ["A"], ["D"]),
    (["D"], ["A"], ["A", "r"]),  # A - lambda r ; both even
    (["r"], ["P0", "P1", "P2"], ["q0", "q1", "q2"]),
    (["r"], ["C0", "C1", "C2"], ["P0", "P1", "P2"]),
    (["D"], ["q0", "q1", "q2"], ["q0", "q1", "q2"]),
    (["D"], ["C0", "C1", "C2"], ["C0", "C1", "C2", "q0", "q1", "q2"]),
    (["q0", "q1", "q2"], ["A"], ["P0", "P1", "P2"]),
    (["P0", "P1", "P2"], ["A"], ["C0", "C1", "C2", "q0", "q1", "q2"]),
    (["q0", "q1", "q2"], ["P0", "P1", "P2"], ["r"]),
    (["q0", "q1", "q2"], ["C0", "C1", "C2"], ["D", "L01", "L02", "L12"]),
    (["P0", "P1", "P2"], ["P0", "P1", "P2"], ["L01", "L02", "L12"]),
    (["P0", "P1", "P2"], ["C0", "C1", "C2"], ["A", "r"]),
    (["C0", "C1", "C2"], ["C0", "C1", "C2"], ["L01", "L02", "L12"]),
    # The action of an angular generator L_ij replaces i by j and j by -i.
    (["L01", "L02", "L12"], ["q0", "q1", "q2"], ["q0", "q1", "q2"]),
    (["L01", "L02", "L12"], ["P0", "P1", "P2"], ["P0", "P1", "P2"]),
    (["L01", "L02", "L12"], ["C0", "C1", "C2"], ["C0", "C1", "C2"]),
    (["L01", "L02", "L12"], ["L01", "L02", "L12"], ["L01", "L02", "L12"]),
    # L is invariant under the delta field: [L, A] = [L, r] = [L, D] = 0.
    (["L01", "L02", "L12"], ["A"], []),
    (["L01", "L02", "L12"], ["r"], []),
    (["L01", "L02", "L12"], ["D"], []),
]


@theorem
def bracket_table_obeys_the_parity_rule():
    """For every entry of the note-122 bracket table, every term of {a,b} has
    T-parity -par(a)*par(b). This is the concrete form of {F,G} o T =
    -e_F e_G {F,G}, and is the engine of the whole parity argument."""
    ok = True
    for lefts, rights, terms in TABLE:
        for a in lefts:
            for b in rights:
                want = -GENERATOR_PARITY[a] * GENERATOR_PARITY[b]
                for term in terms:
                    ok = ok and show(GENERATOR_PARITY[term] == want)
    return ok


# ----------------------------------------------------------------------
# The split loop preserves the parity (Lemma 7), by exact computation.
# ----------------------------------------------------------------------

LETTERS = [
    "r",
    "D",
    "A",
    "q0",
    "q1",
    "q2",
    "P0",
    "P1",
    "P2",
    "C0",
    "C1",
    "C2",
    "L01",
    "L02",
    "L12",
]
INDEX = {name: i for i, name in enumerate(LETTERS)}
PARITY = [GENERATOR_PARITY[name] for name in LETTERS]

# delta = {., G0} (the note-122 field), with the note-122 table (1): delta r = D,
# delta D = A - lam r, delta q_i = P_i, delta P_i = C_i - lam q_i, delta A = 0,
# delta C_i = delta L = 0. (delta = {., A-m} = {., G0}/n is the same derivation
# up to the positive constant n; parity and eigenvectors are unchanged, so the
# finite parity checks below are valid for either normalisation.)
# Take lam = 1; the parity is independent of its positive value.
DELTA_RULES = {
    "r": {"D": Fraction(1)},
    "D": {"A": Fraction(1), "r": Fraction(-1)},
    "A": {},
    "q0": {"P0": Fraction(1)},
    "q1": {"P1": Fraction(1)},
    "q2": {"P2": Fraction(1)},
    "P0": {"C0": Fraction(1), "q0": Fraction(-1)},
    "P1": {"C1": Fraction(1), "q1": Fraction(-1)},
    "P2": {"C2": Fraction(1), "q2": Fraction(-1)},
    "C0": {},
    "C1": {},
    "C2": {},
    "L01": {},
    "L02": {},
    "L12": {},
}


def _one(name):
    powers = [0] * len(LETTERS)
    powers[INDEX[name]] = 1
    return {tuple(powers): Fraction(1)}


def _add(a, b):
    out = dict(a)
    for m, c in b.items():
        out[m] = out.get(m, Fraction(0)) + c
    return {m: c for m, c in out.items() if c}


def _scale(a, c):
    return {m: v * c for m, v in a.items() if v * c}


def _mul(a, b):
    out = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            m = tuple(x + y for x, y in zip(ma, mb, strict=True))
            out[m] = out.get(m, Fraction(0)) + ca * cb
    return {m: c for m, c in out.items() if c}


def _delta(poly):
    """The derivation delta of the note-122 table, on a polynomial."""
    out = {}
    for monomial, coeff in poly.items():
        for i, power in enumerate(monomial):
            if not power:
                continue
            rest = list(monomial)
            rest[i] -= 1
            # monomial = letter_i * rest; delta(letter_i) * rest, times power.
            for m2, c2 in DELTA_RULES[LETTERS[i]].items():
                target = list(rest)
                target[INDEX[m2]] += 1
                key = tuple(target)
                out[key] = out.get(key, Fraction(0)) + coeff * power * c2
    return {m: c for m, c in out.items() if c}


def _monomial_parity(monomial):
    p = 1
    for i, power in enumerate(monomial):
        if power % 2:
            p *= PARITY[i]
    return p


def _parities(poly):
    return {_monomial_parity(m) for m in poly}


def _is_even(poly):
    return _parities(poly) <= {1}


def _is_odd(poly):
    return _parities(poly) <= {-1}


@theorem
def delta_flips_the_parity_of_every_generator():
    """delta maps each generator letter to a polynomial of the opposite T-parity
    (r->D, D->A-r, q->P, P->C-q, A,C,L->0). Hence delta maps every monomial of
    parity e to a sum of monomials of parity -e, and even to odd, odd to even."""
    ok = True
    for name in LETTERS:
        d = _delta(_one(name))
        want = -PARITY[INDEX[name]]
        ok = ok and all(_monomial_parity(m) == want for m in d)
    # and on every monomial up to degree two:
    for i in range(len(LETTERS)):
        for j in range(i, len(LETTERS)):
            powers = [0] * len(LETTERS)
            powers[i] += 1
            powers[j] += 1
            monomial = {tuple(powers): Fraction(1)}
            d = _delta(monomial)
            want = -_monomial_parity(tuple(powers))
            ok = ok and all(_monomial_parity(m) == want for m in d)
    return ok


@theorem
def the_split_loop_keeps_M_even_and_chi_odd():
    """Run the note-122 split loop on a concrete even input
    F = (r-A)^2 + (q1-C1)^2 + (q2-C2)^2, with k = 1, 2, 3:
    X = delta M/(lambda k^2), chi <- chi - X, M <- M + delta X. After every step
    M is T-even and chi is T-odd, and the loop is not the identity on F. This is
    Lemma 7, checked by exact algebra."""
    # F = (r-A)^2 + (q1-C1)^2 + (q2-C2)^2 : even, with delta F != 0 (so the loop
    # really moves; the oscillator energies (r-A)^2+D^2 and (q-C)^2+P^2 would be
    # delta-invariant and the loop would do nothing).
    F = {}
    for x, c in (("r", "A"), ("q1", "C1"), ("q2", "C2")):
        t = _add(_one(x), _scale(_one(c), -1))
        F = _add(F, _mul(t, t))
    ok = _is_even(F) and _delta(F) != {}
    M, chi = F, {}
    for k in (1, 2, 3):
        dM = _delta(M)
        X = _scale(dM, Fraction(1, k * k))  # lambda = 1
        chi = _add(chi, _scale(X, -1))
        M = _add(M, _delta(X))
        ok = ok and _is_even(M)
        ok = ok and _is_odd(chi)
    # the loop actually does something: it is not the identity on F.
    ok = ok and (M != F)
    return ok


# ----------------------------------------------------------------------
# Frequency split (section 5): delta^2 = -lambda and one eigenvector.
# ----------------------------------------------------------------------


@theorem
def oscillator_algebra_delta_squared_is_minus_lambda():
    """With s = r - A/lambda and q~ = q - C/lambda, the note-122 system
    delta r = D, delta D = A - lambda r, delta q = P, delta P = C - lambda q gives
    delta s = D, delta D = -lambda s, delta q~ = P, delta P = -lambda q~. Hence
    delta^2 = -lambda on the oscillating generators and delta = 0 on A, C, L."""
    r, A, q, C = (unknown(n) for n in ("r", "A", "q", "C"))
    lam = unknown("lam", above=0)
    s = r - A / lam
    qt = q - C / lam
    ok = show(A - lam * r == -lam * s)
    ok = ok and show(C - lam * q == -lam * qt)
    ok = ok and show(-lam * s == -lam * r + A)
    return ok


@theorem
def delta_eigenvector_has_eigenvalue_i_sqrt_lambda():
    """delta acts on one oscillator coordinate by delta x = D, delta D = -lambda x.
    With rt = sqrt(lambda) > 0 (rt^2 = lambda) the complex combination
    e = x + i D/rt, modelled as the pair (x, D/rt), is a delta-eigenvector with
    eigenvalue -i sqrt(lambda) = (0, -rt). The same derivation argument gives
    eigenvalue i k sqrt(lambda) on every monomial, k in Z (Lemma 6(b))."""
    x, D = unknown("x"), unknown("D")
    rt = unknown("rt", above=0)
    lam = unknown("lam", above=0)
    delta_e = (D, -lam * x / rt)
    eig = (0 * x - (-rt) * (D / rt), 0 * (D / rt) + (-rt) * x)
    with given(rt * rt == lam, example=[x == 1, D == 2, rt == 1, lam == 1]):
        return show(delta_e[0] == eig[0]) and show(delta_e[1] == eig[1])


@theorem
def delta_squared_is_minus_lambda_on_the_oscillators():
    """With the exact delta of the table (lambda = 1), delta^2 = -1 on the
    oscillator coordinates r - A and D, and on q_i and C_i... : checked by
    running the derivation twice. This is Lemma 6(a) on the algebra itself."""
    one = Fraction(1)
    osc_r = _add(_one("r"), _scale(_one("A"), -1))  # r - A
    d_osc_r = _delta(osc_r)  # = D
    dd_osc_r = _delta(d_osc_r)  # = A - r
    ok = d_osc_r == _one("D")
    ok = ok and dd_osc_r == _scale(osc_r, -one)
    d_D = _delta(_one("D"))  # = A - r
    dd_D = _delta(d_D)  # = -D
    ok = ok and dd_D == _scale(_one("D"), -one)
    osc_q = _add(_one("q0"), _scale(_one("C0"), -1))  # q0 - C0
    d_q = _delta(osc_q)  # = P0
    dd_q = _delta(d_q)  # = C0 - q0
    ok = ok and d_q == _one("P0")
    ok = ok and dd_q == _scale(osc_q, -one)
    return ok


# ----------------------------------------------------------------------
# The preliminary transform of note 124 is generated by an odd generator.
# ----------------------------------------------------------------------


@theorem
def preliminary_clock_generator_is_T_odd():
    """chi0 = D tau(B): D = q.u is T-odd (T sends u -> -u), and tau(B) is a
    function of B = V^2/2 - K/R, which is T-even, so tau(B) is T-even. Hence
    chi0 is T-odd and exp({., chi0}) commutes with o T (Lemma 8)."""
    qx, ux, wb = (unknown(n) for n in ("qx", "ux", "wb"))
    D = qx * ux
    chi0 = D * wb
    return show((qx * (-ux)) * wb == -chi0)


# ----------------------------------------------------------------------
# T-parity of the note-126 (3) residue for j = 1..4.
# ----------------------------------------------------------------------


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def sigma_power(j, s):
    return [(1, 0), (0, -s), (-1, 0), (0, s)][j - 1]


def note126_term(j, s, a, b):
    return cmul(sigma_power(j, s), (a / 2, -s * b / 2))


@theorem
def note126_residue_is_time_reversal_even():
    """Under T, X = q - C is fixed, P = r u is negated, v_j = B0^j V picks up
    (-1)^(j+1), so a = X.v_j -> (-1)^(j+1) a and b = P.v_j -> (-1)^j b. Then
    term_s(T x) = term_{-s}(x) for j = 1..4, at every state."""
    s, a, b = unknown("s"), unknown("a"), unknown("b")
    ok = True
    with given(s * s == 1):
        for j in range(1, 5):
            at_tx = note126_term(j, s, (-1) ** (j + 1) * a, (-1) ** j * b)
            minus = note126_term(j, -s, a, b)
            ok = ok and show(at_tx[0] == minus[0]) and show(at_tx[1] == minus[1])
    return ok


@theorem
def note126_pairs_are_equal_and_real_at_a_symmetric_point():
    """On Sigma, gamma fixes X, negates P, gamma v_j = (-1)^(j+1) v_j, so
    a -> (-1)^(j+1) a and b -> (-1)^j b. Then term_+ = term_- and both are real:
    the pair doubles."""
    s, a, b = unknown("s"), unknown("a"), unknown("b")
    ok = True
    for j in range(1, 5):
        with given(s * s == 1, a == (-1) ** (j + 1) * a, b == (-1) ** j * b):
            plus = note126_term(j, s, a, b)
            minus = note126_term(j, -s, a, b)
            ok = ok and show(plus[0] == minus[0]) and show(plus[1] == minus[1])
            ok = ok and show(plus[1] == 0)
    return ok


# Prints:
#
#     H4 k5 clock T-even intrinsic: scalar and table algebra checked.
@main
def report():
    print("H4 k5 clock T-even intrinsic: scalar and table algebra checked.")
